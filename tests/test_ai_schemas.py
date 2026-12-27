
import pytest

from pydantic import ValidationError

from services.ai_schemas import AIInsightReport


def test_valid_ai_report(sample_ai_report):

    report = AIInsightReport.model_validate(
        sample_ai_report
    )

    assert report.executive_summary
    assert len(report.key_insights) == 1
    assert len(report.recommendations) == 1


def test_missing_executive_summary(sample_ai_report):

    sample_ai_report.pop("executive_summary")

    with pytest.raises(ValidationError):

        AIInsightReport.model_validate(
            sample_ai_report
        )


def test_invalid_recommendation_priority(
    sample_ai_report,
):

    sample_ai_report["recommendations"][0][
        "priority"
    ] = "Urgent"

    with pytest.raises(ValidationError):

        AIInsightReport.model_validate(
            sample_ai_report
        )


def test_invalid_risk_severity(sample_ai_report):

    sample_ai_report["risks"][0][
        "severity"
    ] = "Critical"

    with pytest.raises(ValidationError):

        AIInsightReport.model_validate(
            sample_ai_report
        )


def test_missing_insight_evidence(sample_ai_report):

    sample_ai_report["key_insights"][0].pop(
        "evidence"
    )

    with pytest.raises(ValidationError):

        AIInsightReport.model_validate(
            sample_ai_report
        )


def test_empty_insight_lists_are_allowed(
    sample_ai_report,
):

    sample_ai_report["key_insights"] = []
    sample_ai_report["risks"] = []
    sample_ai_report["recommendations"] = []

    report = AIInsightReport.model_validate(
        sample_ai_report
    )

    assert report.key_insights == []
    assert report.risks == []
    assert report.recommendations == []


def test_ai_report_json_roundtrip(sample_ai_report):

    report = AIInsightReport.model_validate(
        sample_ai_report
    )

    json_output = report.model_dump_json()

    restored = AIInsightReport.model_validate_json(
        json_output
    )

    assert restored.model_dump() == report.model_dump()
