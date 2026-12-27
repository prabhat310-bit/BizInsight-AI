
import json
from pathlib import Path

from pydantic import ValidationError

from services.ai_schemas import AIInsightReport
from utils.prompts import (
    SYSTEM_INSTRUCTION,
    PROMPT_VERSION,
    build_insight_prompt,
)


def main():

    print("\n--- TEST 1: PROMPT GENERATION ---")

    project_root = Path(__file__).resolve().parents[2]

    context_path = (
        project_root
        / "docs"
        / "sample_ai_context.json"
    )

    context_json = context_path.read_text(
        encoding="utf-8"
    )

    prompt = build_insight_prompt(context_json)

    assert context_json in prompt
    assert SYSTEM_INSTRUCTION.strip()

    print("Prompt version:", PROMPT_VERSION)
    print("System instruction length:",
          len(SYSTEM_INSTRUCTION))
    print("User prompt length:", len(prompt))

    print("\n--- TEST 2: VALID RESPONSE ---")

    sample_response = {

        "executive_summary":
            "The business generated revenue of "
            "107000 and profit of 18000.",

        "key_insights": [
            {
                "title": "North leads revenue",

                "observation":
                    "North is the highest-revenue region.",

                "evidence":
                    "North generated revenue of 65000 "
                    "out of 107000.",

                "business_impact":
                    "North is a major contributor "
                    "to business performance."
            }
        ],

        "risks": [
            {
                "title": "Revenue concentration",

                "description":
                    "Revenue is concentrated in "
                    "the Electronics category.",

                "evidence":
                    "Electronics contributes 90000 "
                    "out of 107000 in revenue.",

                "severity": "Medium"
            }
        ],

        "recommendations": [
            {
                "title": "Evaluate Furniture growth",

                "action":
                    "Investigate demand and margins "
                    "for Furniture products.",

                "rationale":
                    "Furniture has a slightly higher "
                    "profit margin than Electronics.",

                "expected_impact":
                    "Potential revenue diversification.",

                "priority": "Medium"
            }
        ],

        "limitations": [
            "Only five records are available.",
            "Currency is unspecified.",
            "Long-term trends cannot be established."
        ]
    }

    report = AIInsightReport.model_validate(
        sample_response
    )

    print("Valid response accepted.")

    print(
        report.model_dump_json(indent=2)
    )

    print("\n--- TEST 3: INVALID PRIORITY ---")

    invalid_response = report.model_dump()

    invalid_response["recommendations"][0][
        "priority"
    ] = "Urgent"

    try:

        AIInsightReport.model_validate(
            invalid_response
        )

    except ValidationError:

        print("Invalid priority correctly rejected.")

    else:

        raise AssertionError(
            "Invalid priority was accepted."
        )

    print("\n--- TEST 4: MISSING FIELD ---")

    missing_field = report.model_dump()

    del missing_field["executive_summary"]

    try:

        AIInsightReport.model_validate(
            missing_field
        )

    except ValidationError:

        print("Missing required field correctly rejected.")

    else:

        raise AssertionError(
            "Missing required field was accepted."
        )

    print("\n--- TEST 5: JSON SCHEMA ---")

    schema = AIInsightReport.model_json_schema()

    schema_path = (
        project_root
        / "docs"
        / "ai_response_schema.json"
    )

    schema_path.write_text(
        json.dumps(schema, indent=2),
        encoding="utf-8"
    )

    print("JSON schema exported successfully.")

    print("\nAll five manual tests completed.")


if __name__ == "__main__":
    main()
