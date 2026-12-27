
import json

import pytest

from unittest.mock import Mock

from services import ai_engine


# ----------------------------------------
# MOCK GEMINI CLIENT
# ----------------------------------------

@pytest.fixture
def mock_gemini_client(monkeypatch):

    client = Mock()

    monkeypatch.setattr(
        ai_engine,
        "create_gemini_client",
        lambda: client,
    )

    # Avoid actual waiting during retry tests.

    monkeypatch.setattr(
        ai_engine.time,
        "sleep",
        lambda seconds: None,
    )

    monkeypatch.setattr(
        ai_engine,
        "AI_MAX_RETRIES",
        1,
    )

    return client


# ----------------------------------------
# MOCK SUCCESSFUL GEMINI RESPONSE
# ----------------------------------------

@pytest.fixture
def mock_success_response(sample_ai_report):

    response = Mock()

    response.text = json.dumps(
        sample_ai_report
    )

    response.model_version = "mock-gemini-model"

    response.usage_metadata = Mock(
        prompt_token_count=1000,
        candidates_token_count=500,
        thoughts_token_count=None,
        total_token_count=1500,
    )

    return response


# ----------------------------------------
# SUCCESSFUL GENERATION
# ----------------------------------------

def test_successful_ai_generation(
    sample_ai_context,
    mock_gemini_client,
    mock_success_response,
):

    mock_gemini_client.models.generate_content.return_value = (
        mock_success_response
    )

    result = ai_engine.generate_ai_insights(
        sample_ai_context
    )

    assert result["status"] == "success"
    assert result["report"] is not None
    assert result["error"] is None

    assert (
        result["metadata"]["total_tokens"]
        == 1500
    )

    assert result["metadata"]["attempts"] == 1

    mock_gemini_client.models.generate_content.assert_called_once()

    mock_gemini_client.close.assert_called_once()


# ----------------------------------------
# INVALID CONTEXT
# ----------------------------------------

def test_invalid_context_rejected(
    mock_gemini_client,
):

    result = ai_engine.generate_ai_insights({
        "status": "no_data",
    })

    assert result["status"] == "error"

    assert (
        result["error"]["type"]
        == "invalid_context"
    )

    mock_gemini_client.models.generate_content.assert_not_called()


# ----------------------------------------
# MISSING KPI DATA
# ----------------------------------------

def test_missing_kpis_rejected(
    mock_gemini_client,
):

    result = ai_engine.generate_ai_insights({
        "status": "success",
    })

    assert result["status"] == "error"

    assert (
        result["error"]["type"]
        == "missing_kpis"
    )

    mock_gemini_client.models.generate_content.assert_not_called()


# ----------------------------------------
# EMPTY MODEL RESPONSE
# ----------------------------------------

def test_empty_ai_response(
    sample_ai_context,
    mock_gemini_client,
):

    response = Mock()

    response.text = ""

    mock_gemini_client.models.generate_content.return_value = (
        response
    )

    result = ai_engine.generate_ai_insights(
        sample_ai_context
    )

    assert result["status"] == "error"

    assert (
        result["error"]["type"]
        == "empty_response"
    )

    assert result["error"]["retryable"] is True


# ----------------------------------------
# INVALID JSON RESPONSE
# ----------------------------------------

def test_invalid_json_response(
    sample_ai_context,
    mock_gemini_client,
):

    response = Mock()

    response.text = "This is not valid JSON."

    mock_gemini_client.models.generate_content.return_value = (
        response
    )

    result = ai_engine.generate_ai_insights(
        sample_ai_context
    )

    assert result["status"] == "error"

    assert (
        result["error"]["type"]
        == "invalid_ai_response"
    )


# ----------------------------------------
# INVALID RESPONSE SCHEMA
# ----------------------------------------

def test_invalid_response_schema(
    sample_ai_context,
    mock_gemini_client,
):

    response = Mock()

    response.text = json.dumps({
        "executive_summary": "Incomplete report",
    })

    mock_gemini_client.models.generate_content.return_value = (
        response
    )

    result = ai_engine.generate_ai_insights(
        sample_ai_context
    )

    assert result["status"] == "error"

    assert (
        result["error"]["type"]
        == "invalid_ai_response"
    )


# ----------------------------------------
# RETRY RECOVERY
# ----------------------------------------

def test_retry_after_timeout(
    sample_ai_context,
    mock_gemini_client,
    mock_success_response,
):

    mock_gemini_client.models.generate_content.side_effect = [
        TimeoutError("Simulated timeout"),
        mock_success_response,
    ]

    result = ai_engine.generate_ai_insights(
        sample_ai_context
    )

    assert result["status"] == "success"

    assert result["metadata"]["attempts"] == 2

    assert (
        mock_gemini_client.models.generate_content.call_count
        == 2
    )


# ----------------------------------------
# RETRY EXHAUSTION
# ----------------------------------------

def test_retry_exhaustion(
    sample_ai_context,
    mock_gemini_client,
):

    mock_gemini_client.models.generate_content.side_effect = (
        TimeoutError("Simulated timeout")
    )

    result = ai_engine.generate_ai_insights(
        sample_ai_context
    )

    assert result["status"] == "error"

    assert result["error"]["retryable"] is True

    assert (
        mock_gemini_client.models.generate_content.call_count
        == 2
    )

    mock_gemini_client.close.assert_called_once()


# ----------------------------------------
# UNEXPECTED EXCEPTION
# ----------------------------------------

def test_unexpected_exception(
    sample_ai_context,
    mock_gemini_client,
):

    mock_gemini_client.models.generate_content.side_effect = (
        RuntimeError("Simulated internal error")
    )

    result = ai_engine.generate_ai_insights(
        sample_ai_context
    )

    assert result["status"] == "error"

    assert (
        result["error"]["type"]
        == "unexpected_error"
    )

    assert result["error"]["retryable"] is False

    mock_gemini_client.models.generate_content.assert_called_once()


# ----------------------------------------
# MISSING API CONFIGURATION
# ----------------------------------------

def test_configuration_error(
    sample_ai_context,
    monkeypatch,
):

    def raise_config_error():

        raise ValueError(
            "Missing API configuration"
        )

    monkeypatch.setattr(
        ai_engine,
        "create_gemini_client",
        raise_config_error,
    )

    result = ai_engine.generate_ai_insights(
        sample_ai_context
    )

    assert result["status"] == "error"

    assert (
        result["error"]["type"]
        == "configuration_error"
    )


# ----------------------------------------
# CONTEXT SIZE LIMIT
# ----------------------------------------

def test_context_size_limit(
    sample_ai_context,
    mock_gemini_client,
    monkeypatch,
):

    monkeypatch.setattr(
        ai_engine,
        "AI_MAX_CONTEXT_CHARS",
        10,
    )

    result = ai_engine.generate_ai_insights(
        sample_ai_context
    )

    assert result["status"] == "error"

    assert (
        result["error"]["type"]
        == "context_too_large"
    )

    mock_gemini_client.models.generate_content.assert_not_called()


# ----------------------------------------
# CONTEXT SERIALIZATION FAILURE
# ----------------------------------------

def test_context_serialization_failure(
    sample_ai_context,
    mock_gemini_client,
):

    sample_ai_context["invalid_object"] = object()

    result = ai_engine.generate_ai_insights(
        sample_ai_context
    )

    assert result["status"] == "error"

    assert (
        result["error"]["type"]
        == "serialization_error"
    )

    mock_gemini_client.models.generate_content.assert_not_called()
