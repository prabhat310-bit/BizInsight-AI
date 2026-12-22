
import json
import pandas as pd
import pytest

from services.context_builder import (
    build_analytics_context,
    context_to_json,
)


@pytest.fixture
def sample_data():

    return pd.DataFrame({
        "order_id": [1001, 1002, 1003],

        "order_date": pd.to_datetime([
            "2026-01-01",
            "2026-01-02",
            "2026-01-03",
        ]),

        "region": ["North", "South", "West"],

        "category": [
            "Electronics", "Furniture", "Electronics"
        ],

        "product": ["Laptop", "Chair", "Mobile"],

        "revenue": [50000, 5000, 25000],

        "profit": [8000, 1000, 4000],

        "quantity": [1, 2, 1],
    })


def test_context_generation(sample_data):

    context = build_analytics_context(sample_data)

    assert context["status"] == "success"
    assert context["context_version"] == "1.0"


def test_context_kpi_accuracy(sample_data):

    context = build_analytics_context(sample_data)

    assert context["kpis"]["total_revenue"] == 80000
    assert context["kpis"]["total_profit"] == 13000
    assert context["kpis"]["total_orders"] == 3


def test_json_serialization(sample_data):

    context = build_analytics_context(sample_data)

    json_output = context_to_json(context)

    parsed = json.loads(json_output)

    assert parsed["status"] == "success"
    assert parsed["dataset"]["total_records"] == 3


def test_missing_profit_context(sample_data):

    df = sample_data.drop(columns=["profit"])

    context = build_analytics_context(
        df,
        unavailable_metrics=["profit"]
    )

    assert context["kpis"]["total_profit"] is None
    assert context["kpis"]["profit_margin"] is None


def test_empty_dataset_context(sample_data):

    context = build_analytics_context(
        sample_data.iloc[0:0]
    )

    assert context["status"] == "no_data"


def test_context_truncation(sample_data):

    context = build_analytics_context(
        sample_data,
        top_n=2
    )

    products = context["performance"]["product"]

    assert products["total_groups"] == 3
    assert products["truncated"] is True
    assert len(products["top_performers"]) == 2


def test_validation_metadata(sample_data):

    report = {
        "status": "Passed with warnings",
        "duplicate_rows": 1,
        "warnings": ["Duplicate records detected"],
        "missing_optional_fields": ["discount"],
    }

    context = build_analytics_context(
        sample_data,
        validation_report=report
    )

    quality = context["data_quality"]

    assert quality["duplicate_records"] == 1

    assert quality["validation_status"] == (
        "Passed with warnings"
    )


def test_filter_metadata(sample_data):

    filters = {
        "region": ["North"],
        "category": ["Electronics"],
    }

    filtered = sample_data[
        (sample_data["region"] == "North")
        & (sample_data["category"] == "Electronics")
    ]

    context = build_analytics_context(
        filtered,
        filters=filters
    )

    assert context["active_filters"] == filters
    assert context["dataset"]["total_records"] == 1
    assert context["kpis"]["total_revenue"] == 50000
