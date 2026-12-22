
import json

from services.analytics_engine import (
    calculate_kpis,
    get_revenue_trend,
    get_dimension_performance,
)


def dataframe_to_records(df):
    """Convert a DataFrame into JSON-compatible records."""

    if df.empty:
        return []

    return json.loads(
        df.to_json(
            orient="records",
            date_format="iso"
        )
    )


def build_analytics_context(
    df,
    unavailable_metrics=None,
    validation_report=None,
    top_n=10,
    filters=None,
):
    """Prepare structured business context for the LLM."""

    unavailable_metrics = unavailable_metrics or []
    validation_report = validation_report or {}

    if df.empty:
        return {
            "status": "no_data",
            "message": "No records available for analysis."
        }

    # -------------------------
    # DATASET INFORMATION
    # -------------------------

    dataset_info = {
        "total_records": len(df),
        "start_date": (
            df["order_date"].min().date().isoformat()
        ),
        "end_date": (
            df["order_date"].max().date().isoformat()
        ),
        "available_fields": df.columns.tolist(),
        "unavailable_metrics": unavailable_metrics,
        "currency": "unspecified",
    }

    # -------------------------
    # CORE BUSINESS KPIs
    # -------------------------

    kpis = calculate_kpis(
        df, unavailable_metrics
    )

    # -------------------------
    # REVENUE TREND
    # -------------------------

    trend, granularity = get_revenue_trend(df)

    # Limit trend context to recent periods.
    recent_trend = trend.tail(24)

    revenue_trend = {
        "granularity": granularity,
        "total_periods": len(trend),
        "included_periods": len(recent_trend),
        "truncated": len(trend) > 24,
        "data": dataframe_to_records(recent_trend),
    }

    # -------------------------
    # DIMENSIONAL ANALYSIS
    # -------------------------

    performance = {}

    for dimension in [
        "region", "category", "product"
    ]:

        result = get_dimension_performance(
            df,
            dimension,
            unavailable_metrics
        )

        performance[dimension] = {
            "available": not result.empty,
            "total_groups": len(result),
            "truncated": len(result) > top_n,
            "top_performers": dataframe_to_records(
                result.head(top_n)
            ),
        }

    # -------------------------
    # DATA QUALITY INFORMATION
    # -------------------------

    data_quality = {
        "scope": "original validated dataset",
        "validation_status": validation_report.get(
            "status", "Not provided"
        ),
        "duplicate_records": validation_report.get(
            "duplicate_rows"
        ),
        "warnings": validation_report.get(
            "warnings", []
        ),
        "missing_optional_fields": validation_report.get(
            "missing_optional_fields", []
        ),
    }

    # -------------------------
    # FINAL STRUCTURED CONTEXT
    # -------------------------

    context = {
        "context_version": "1.0",
        "status": "success",
        "business_domain": "Retail and E-commerce",
        "dataset": dataset_info,
        "active_filters": filters,
        "kpis": kpis,
        "revenue_trend": revenue_trend,
        "performance": performance,
        "data_quality": data_quality,
        "analysis_limitations": [
            "Metrics are calculated from supplied records.",
            "Unavailable metrics must not be invented.",
            "Currency is not specified.",
            "Correlation does not establish causation.",
            "Recommendations require business validation.",
            "Performance rankings may be truncated.",
            "Missing time periods are not assumed to be zero.",
        ],
    }

    return context


def context_to_json(context):
    """Serialize analytics context into valid JSON."""

    return json.dumps(
        context,
        indent=2,
        ensure_ascii=False,
        allow_nan=False
    )
