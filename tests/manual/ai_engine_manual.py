
import json
from pathlib import Path

from services.ai_engine import (
    generate_ai_insights,
)


def main():

    project_root = (
        Path(__file__).resolve().parents[2]
    )

    context_path = (
        project_root
        / "docs"
        / "sample_ai_context.json"
    )

    context = json.loads(
        context_path.read_text(
            encoding="utf-8"
        )
    )

    # TEST 1: Invalid context

    print("\n--- TEST 1: INVALID CONTEXT ---")

    invalid_result = generate_ai_insights(
        {"status": "no_data"}
    )

    assert invalid_result["status"] == "error"

    print(
        invalid_result["error"]["message"]
    )

    print("Invalid context correctly rejected.")

    # TEST 2: Live AI insight generation

    print("\n--- TEST 2: LIVE AI GENERATION ---")

    result = generate_ai_insights(
        context
    )

    if result["status"] != "success":

        print("\nAI generation failed.")

        print(
            json.dumps(
                result["error"],
                indent=2
            )
        )

        raise SystemExit(1)

    report = result["report"]
    metadata = result["metadata"]

    # TEST 3: Executive summary

    print("\n--- EXECUTIVE SUMMARY ---")

    print(
        report["executive_summary"]
    )

    # TEST 4: Key insights

    print("\n--- KEY BUSINESS INSIGHTS ---")

    for index, insight in enumerate(
        report["key_insights"], start=1
    ):

        print(
            f"\n{index}. {insight['title']}"
        )

        print(
            "Observation:",
            insight["observation"]
        )

        print(
            "Evidence:",
            insight["evidence"]
        )

        print(
            "Business impact:",
            insight["business_impact"]
        )

    # TEST 5: Business risks

    print("\n--- BUSINESS RISKS ---")

    for risk in report["risks"]:

        print("\nTitle:", risk["title"])
        print("Description:", risk["description"])
        print("Evidence:", risk["evidence"])
        print("Severity:", risk["severity"])

    # TEST 6: Recommendations

    print("\n--- RECOMMENDATIONS ---")

    for recommendation in report[
        "recommendations"
    ]:

        print(
            "\nTitle:",
            recommendation["title"]
        )

        print(
            "Action:",
            recommendation["action"]
        )

        print(
            "Rationale:",
            recommendation["rationale"]
        )

        print(
            "Expected impact:",
            recommendation["expected_impact"]
        )

        print(
            "Priority:",
            recommendation["priority"]
        )

    # TEST 7: Limitations

    print("\n--- LIMITATIONS ---")

    for limitation in report["limitations"]:

        print("-", limitation)

    # TEST 8: Metadata

    print("\n--- AI PERFORMANCE METADATA ---")

    print(
        json.dumps(
            metadata,
            indent=2
        )
    )

    # Save sample AI output

    output_path = (
        project_root
        / "docs"
        / "sample_ai_report.json"
    )

    output_path.write_text(
        json.dumps(
            result,
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    print(
        "\nSample AI report saved:",
        output_path.name
    )

    print(
        "\nAI engine integration test completed."
    )


if __name__ == "__main__":
    main()
