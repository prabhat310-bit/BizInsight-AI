import pandas as pd
import pytest

from services.data_validator import validate_dataset


@pytest.fixture
def sample_data():
    return pd.DataFrame({
        "revenue": [50000, 5000, 25000],
        "order_date": [
            "2026-01-01",
            "2026-01-02",
            "2026-01-03"
        ],
        "profit": [8000, 1000, 4000]
    })


def test_valid_dataset(sample_data):
    report = validate_dataset(sample_data)

    assert report["is_valid"] is True
    assert report["status"] == "Passed"
    assert len(report["errors"]) == 0


def test_invalid_revenue(sample_data):
    sample_data["revenue"] = ["Invalid", 5000, 25000]

    report = validate_dataset(sample_data)

    assert report["is_valid"] is False
    assert len(report["errors"]) > 0


def test_invalid_date(sample_data):
    sample_data.loc[0, "order_date"] = "Unknown"

    report = validate_dataset(sample_data)

    assert report["is_valid"] is False


def test_negative_revenue(sample_data):
    sample_data.loc[0, "revenue"] = -5000

    report = validate_dataset(sample_data)

    assert report["is_valid"] is True
    assert report["status"] == "Passed with warnings"


def test_duplicate_records(sample_data):
    sample_data = pd.concat(
        [sample_data, sample_data.iloc[[0]]],
        ignore_index=True
    )

    report = validate_dataset(sample_data)

    assert report["duplicate_rows"] == 1
    assert report["is_valid"] is True


def test_missing_required_column(sample_data):
    sample_data = sample_data.drop(columns=["revenue"])

    report = validate_dataset(sample_data)

    assert report["is_valid"] is False


def test_invalid_optional_profit(sample_data):
    sample_data["profit"] = ["Invalid", 1000, 4000]

    report = validate_dataset(sample_data)

    assert report["is_valid"] is True
    assert "profit" in report["unavailable_metrics"]


def test_original_data_preserved(sample_data):
    original = sample_data.copy(deep=True)

    validate_dataset(sample_data)

    pd.testing.assert_frame_equal(sample_data, original)