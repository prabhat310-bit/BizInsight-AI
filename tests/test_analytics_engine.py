
import pandas as pd
import pytest

from services.analytics_engine import (
    calculate_kpis,
    get_revenue_trend,
    get_dimension_performance,
    apply_filters,
)


@pytest.fixture
def sample_data():

    return pd.DataFrame({
        "order_id": [1001, 1002, 1003, 1004, 1005],

        "order_date": pd.to_datetime([
            "2026-01-01",
            "2026-01-02",
            "2026-01-03",
            "2026-01-04",
            "2026-01-05",
        ]),

        "region": [
            "North", "South", "West", "East", "North"
        ],

        "category": [
            "Electronics", "Furniture",
            "Electronics", "Furniture", "Electronics"
        ],

        "product": [
            "Laptop", "Chair", "Mobile",
            "Table", "Monitor"
        ],

        "revenue": [50000, 5000, 25000, 12000, 15000],

        "profit": [8000, 1000, 4000, 2000, 3000],

        "quantity": [1, 2, 1, 1, 2],
    })


def test_total_revenue(sample_data):

    result = calculate_kpis(sample_data)

    assert result["total_revenue"] == 107000


def test_total_profit(sample_data):

    result = calculate_kpis(sample_data)

    assert result["total_profit"] == 18000


def test_profit_margin(sample_data):

    result = calculate_kpis(sample_data)

    assert result["profit_margin"] == pytest.approx(
        16.82, abs=0.01
    )


def test_average_order_value(sample_data):

    result = calculate_kpis(sample_data)

    assert result["average_order_value"] == 21400


def test_units_sold(sample_data):

    result = calculate_kpis(sample_data)

    assert result["units_sold"] == 7


def test_distinct_order_count(sample_data):

    df = pd.concat(
        [sample_data, sample_data.iloc[[0]]],
        ignore_index=True
    )

    result = calculate_kpis(df)

    assert result["total_orders"] == 5
    assert result["total_records"] == 6


def test_missing_profit(sample_data):

    df = sample_data.drop(columns=["profit"])

    result = calculate_kpis(df)

    assert result["total_profit"] is None
    assert result["profit_margin"] is None
    assert result["total_revenue"] == 107000


def test_unavailable_profit(sample_data):

    result = calculate_kpis(
        sample_data,
        unavailable_metrics=["profit"]
    )

    assert result["total_profit"] is None
    assert result["profit_margin"] is None


def test_zero_revenue(sample_data):

    df = sample_data.copy()
    df["revenue"] = 0

    result = calculate_kpis(df)

    assert result["total_revenue"] == 0
    assert result["profit_margin"] is None


def test_negative_revenue(sample_data):

    df = sample_data.copy()
    df.loc[0, "revenue"] = -50000

    result = calculate_kpis(df)

    assert result["total_revenue"] == 7000


def test_region_filter(sample_data):

    filtered = apply_filters(
        sample_data,
        regions=["North"]
    )

    result = calculate_kpis(filtered)

    assert len(filtered) == 2
    assert result["total_revenue"] == 65000


def test_combined_filters(sample_data):

    filtered = apply_filters(
        sample_data,
        regions=["East", "South"],
        categories=["Furniture"]
    )

    assert len(filtered) == 2
    assert filtered["revenue"].sum() == 17000


def test_date_range_filter(sample_data):

    filtered = apply_filters(
        sample_data,
        start_date="2026-01-01",
        end_date="2026-01-03"
    )

    assert len(filtered) == 3
    assert filtered["revenue"].sum() == 80000


def test_empty_filter_result(sample_data):

    filtered = apply_filters(
        sample_data,
        regions=["North"],
        categories=["Furniture"]
    )

    assert filtered.empty


def test_daily_revenue_trend(sample_data):

    trend, granularity = get_revenue_trend(sample_data)

    assert granularity == "Daily"
    assert len(trend) == 5
    assert trend["revenue"].sum() == 107000


def test_product_ranking(sample_data):

    result = get_dimension_performance(
        sample_data, "product"
    )

    assert result.iloc[0]["product"] == "Laptop"
    assert result.iloc[0]["revenue"] == 50000
