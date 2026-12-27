
import time

from google import genai
from google.genai import types

from config import (
    GEMINI_API_KEY,
    GEMINI_MODEL,
    validate_ai_config,
)


def main():

    try:

        validate_ai_config()

        client = genai.Client(
            api_key=GEMINI_API_KEY
        )

        print("\n--- GEMINI CONNECTION TEST ---")
        print(f"Model: {GEMINI_MODEL}")

        prompt = """
        Act as a business analyst.

        A business has generated:
        Revenue: 107000
        Profit: 18000
        Profit margin: 16.82%

        Provide a concise business performance
        summary in two sentences.

        Do not assume a currency or invent metrics.
        """

        start_time = time.perf_counter()

        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.2
            )
        )

        elapsed_time = (
            time.perf_counter() - start_time
        )

        print("\n--- AI RESPONSE ---")
        print(response.text)

        print("\n--- PERFORMANCE METRICS ---")
        print(f"Latency: {elapsed_time:.2f} seconds")

        usage = response.usage_metadata

        if usage:

            print(
                f"Input tokens: "
                f"{usage.prompt_token_count}"
            )

            print(
                f"Output tokens: "
                f"{usage.candidates_token_count}"
            )

            print(
                f"Total tokens: "
                f"{usage.total_token_count}"
            )

        if not response.text:
            raise RuntimeError(
                "Gemini returned no text."
            )

        print("\nGemini API integration successful.")

    except Exception as error:

        print("\n--- API CONNECTION FAILED ---")
        print(f"Error type: {type(error).__name__}")
        print(str(error).replace(
            GEMINI_API_KEY, "[REDACTED]"
        ) if GEMINI_API_KEY else str(error))

        raise SystemExit(1)


if __name__ == "__main__":
    main()
