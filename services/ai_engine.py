
import time
from datetime import datetime, timezone

from google import genai
from google.genai import types, errors
from pydantic import ValidationError

from config import (
    GEMINI_API_KEY,
    GEMINI_MODEL,
    AI_TEMPERATURE,
    AI_MAX_OUTPUT_TOKENS,
    AI_TIMEOUT_MS,
    AI_MAX_RETRIES,
    AI_RETRY_DELAY_SECONDS,
    AI_MAX_CONTEXT_CHARS,
    validate_ai_config,
)

from services.ai_schemas import AIInsightReport

from services.context_builder import (
    context_to_json,
)

from utils.prompts import (
    SYSTEM_INSTRUCTION,
    PROMPT_VERSION,
    build_insight_prompt,
)


# ----------------------------------------
# Error response
# ----------------------------------------

def build_error_response(
    error_type: str,
    message: str,
    retryable: bool = False,
):

    return {
        "status": "error",
        "report": None,
        "metadata": None,
        "error": {
            "type": error_type,
            "message": message,
            "retryable": retryable,
        },
    }


# ----------------------------------------
# Gemini client
# ----------------------------------------

def create_gemini_client():

    validate_ai_config()

    return genai.Client(
        api_key=GEMINI_API_KEY,
        http_options=types.HttpOptions(
            timeout=AI_TIMEOUT_MS
        ),
    )


# ----------------------------------------
# API error classification
# ----------------------------------------

def classify_api_error(error):

    status_code = getattr(
        error, "code", None
    )

    error_mapping = {
        400: (
            "invalid_request",
            "The AI request is invalid.",
            False,
        ),
        401: (
            "authentication_error",
            "Gemini authentication failed.",
            False,
        ),
        403: (
            "permission_error",
            "Gemini API access was denied.",
            False,
        ),
        404: (
            "model_not_found",
            "The configured Gemini model "
            "is unavailable.",
            False,
        ),
        408: (
            "timeout",
            "The AI request timed out.",
            True,
        ),
        429: (
            "rate_limit",
            "Gemini rate or quota limit reached. "
            "Please try again later.",
            True,
        ),
        500: (
            "server_error",
            "Gemini encountered a server error.",
            True,
        ),
        502: (
            "gateway_error",
            "The AI service is temporarily "
            "unavailable.",
            True,
        ),
        503: (
            "service_unavailable",
            "Gemini is temporarily unavailable.",
            True,
        ),
        504: (
            "timeout",
            "The AI service timed out.",
            True,
        ),
    }

    return error_mapping.get(
        status_code,
        (
            "api_error",
            "An unexpected Gemini API error occurred.",
            False,
        ),
    )


# ----------------------------------------
# Response metadata
# ----------------------------------------

def extract_metadata(
    response,
    elapsed_time,
    attempts,
):

    usage = getattr(
        response, "usage_metadata", None
    )

    return {
        "model": GEMINI_MODEL,
        "model_version": getattr(
            response, "model_version", None
        ),
        "prompt_version": PROMPT_VERSION,
        "temperature": AI_TEMPERATURE,
        "latency_seconds": round(
            elapsed_time, 2
        ),
        "input_tokens": getattr(
            usage, "prompt_token_count", None
        ),
        "output_tokens": getattr(
            usage, "candidates_token_count", None
        ),
        "thinking_tokens": getattr(
            usage, "thoughts_token_count", None
        ),
        "total_tokens": getattr(
            usage, "total_token_count", None
        ),
        "attempts": attempts,
        "generated_at": datetime.now(
            timezone.utc
        ).isoformat(),
    }


# ----------------------------------------
# Main AI insights generation
# ----------------------------------------

def generate_ai_insights(
    context: dict,
) -> dict:

    start_time = time.perf_counter()

    # 1. Validate analytical context

    if not isinstance(context, dict):

        return build_error_response(
            "invalid_context",
            "Analytical context must be a dictionary.",
        )

    if context.get("status") != "success":

        return build_error_response(
            "invalid_context",
            "No valid analytical context is available.",
        )

    if not context.get("kpis"):

        return build_error_response(
            "missing_kpis",
            "Business KPIs are missing.",
        )

    # 2. Serialize analytical context

    try:

        context_json = context_to_json(
            context
        )

    except (TypeError, ValueError):

        return build_error_response(
            "serialization_error",
            "The analytical context could not "
            "be converted to JSON.",
        )

    if len(context_json) > AI_MAX_CONTEXT_CHARS:

        return build_error_response(
            "context_too_large",
            "The analytical context exceeds "
            "the configured size limit.",
        )

    # 3. Initialize Gemini client

    try:

        client = create_gemini_client()

    except ValueError:

        return build_error_response(
            "configuration_error",
            "Gemini configuration is missing "
            "or invalid.",
        )

    except Exception:

        return build_error_response(
            "client_error",
            "The Gemini client could not "
            "be initialized.",
        )

    # 4. Construct prompt

    prompt = build_insight_prompt(
        context_json
    )

    # 5. Configure structured output

    generation_config = (
        types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            temperature=AI_TEMPERATURE,
            max_output_tokens=AI_MAX_OUTPUT_TOKENS,
            response_mime_type="application/json",
            response_schema=AIInsightReport,
        )
    )

    # 6. Execute API request with limited retries

    total_attempts = AI_MAX_RETRIES + 1

    try:

        for attempt in range(
            1, total_attempts + 1
        ):

            try:

                response = (
                    client.models.generate_content(
                        model=GEMINI_MODEL,
                        contents=prompt,
                        config=generation_config,
                    )
                )

                # 7. Validate response

                response_text = response.text

                if not response_text:

                    return build_error_response(
                        "empty_response",
                        "Gemini returned no usable "
                        "analytical response.",
                        retryable=True,
                    )

                report = (
                    AIInsightReport.model_validate_json(
                        response_text
                    )
                )

                # 8. Capture metadata

                elapsed_time = (
                    time.perf_counter() - start_time
                )

                metadata = extract_metadata(
                    response,
                    elapsed_time,
                    attempt,
                )

                # 9. Return successful result

                return {
                    "status": "success",
                    "report": report.model_dump(),
                    "metadata": metadata,
                    "error": None,
                }

            except ValidationError:

                return build_error_response(
                    "invalid_ai_response",
                    "The AI response did not match "
                    "the required report structure.",
                    retryable=True,
                )

            except errors.APIError as error:

                (
                    error_type,
                    message,
                    retryable,
                ) = classify_api_error(error)

                # Quota exhaustion may not be
                # resolved by an immediate retry.

                auto_retry = (
                    retryable
                    and error_type != "rate_limit"
                )

                if (
                    auto_retry
                    and attempt < total_attempts
                ):

                    time.sleep(
                        AI_RETRY_DELAY_SECONDS
                        * (2 ** (attempt - 1))
                    )

                    continue

                return build_error_response(
                    error_type,
                    message,
                    retryable,
                )

            except (TimeoutError, ConnectionError):

                if attempt < total_attempts:

                    time.sleep(
                        AI_RETRY_DELAY_SECONDS
                    )

                    continue

                return build_error_response(
                    "connection_error",
                    "The AI service could not "
                    "be reached.",
                    retryable=True,
                )

            except Exception:

                return build_error_response(
                    "unexpected_error",
                    "An unexpected error occurred "
                    "during AI insight generation.",
                )

    finally:

        try:
            client.close()
        except Exception:
            pass

    return build_error_response(
        "generation_failed",
        "AI insight generation was unsuccessful.",
    )
