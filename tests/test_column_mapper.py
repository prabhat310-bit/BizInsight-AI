import pandas as pd

from services.column_mapper import (
    suggest_column_mapping,
    validate_mapping,
    apply_column_mapping
)


def test_automatic_mapping():
    columns = ["Sales", "Order Date", "Profit"]

    mapping = suggest_column_mapping(columns)

    assert mapping["revenue"] == "Sales"
    assert mapping["order_date"] == "Order Date"
    assert mapping["profit"] == "Profit"


def test_missing_required_mapping():
    mapping = {
        "revenue": None,
        "order_date": "Date"
    }

    errors = validate_mapping(mapping, ["Date"])

    assert len(errors) > 0


def test_duplicate_mapping():
    mapping = {
        "revenue": "Sales",
        "order_date": "Date",
        "profit": "Sales"
    }

    errors = validate_mapping(
        mapping,
        ["Sales", "Date"]
    )

    assert len(errors) > 0


def test_alias_detection():
    mapping = suggest_column_mapping([
        "Total Amount",
        "Transaction Date"
    ])

    assert mapping["revenue"] == "Total Amount"
    assert mapping["order_date"] == "Transaction Date"


def test_ambiguous_mapping():
    mapping = suggest_column_mapping([
        "Sales",
        "Revenue",
        "Date"
    ])

    assert mapping["revenue"] is None


def test_schema_standardization():
    df = pd.DataFrame({
        "Sales": [1000],
        "Date": ["2026-01-01"]
    })

    mapping = {
        "revenue": "Sales",
        "order_date": "Date"
    }

    result = apply_column_mapping(df, mapping)

    assert list(result.columns) == [
        "revenue",
        "order_date"
    ]

    assert result["revenue"].iloc[0] == 1000