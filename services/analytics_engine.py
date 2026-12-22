
import pandas as pd


def is_metric_available(df, column, unavailable_metrics=None):
    """Check whether a field is available for analysis."""
    unavailable_metrics = unavailable_metrics or []

    return (
        column in df.columns
        and column not in unavailable_metrics
    )


def calculate_kpis(df, unavailable_metrics=None):
    """Calculate core business KPIs."""

    unavailable_metrics = unavailable_metrics or []

    total_revenue = float(df["revenue"].sum())

    total_profit = None
    profit_margin = None
    total_orders = None
    average_order_value = None
    units_sold = None

    if is_metric_available(df, "profit", unavailable_metrics):
        total_profit = float(df["profit"].sum())

        if total_revenue != 0:
            profit_margin = round(
                total_profit / total_revenue * 100, 2
            )

    if is_metric_available(df, "order_id", unavailable_metrics):
        total_orders = int(df["order_id"].nunique())

        if total_orders > 0:
            average_order_value = round(
                total_revenue / total_orders, 2
            )

    if is_metric_available(df, "quantity", unavailable_metrics):
        units_sold = float(df["quantity"].sum())

    return {
        "total_revenue": total_revenue,
        "total_profit": total_profit,
        "profit_margin": profit_margin,
        "total_orders": total_orders,
        "average_order_value": average_order_value,
        "units_sold": units_sold,
        "total_records": len(df),
    }



def get_revenue_trend(df):
    """Calculate revenue trends with adaptive granularity."""

    if df.empty:
        return pd.DataFrame(
            columns=["period", "revenue"]
        ), "Daily"

    data = df.copy()

    min_date = data["order_date"].min()
    max_date = data["order_date"].max()

    date_range = (
        max_date.normalize() - min_date.normalize()
    ).days + 1

    # Select appropriate time granularity.
    if date_range <= 31:

        frequency = "D"
        granularity = "Daily"

    elif date_range <= 90:

        frequency = "W-SUN"
        granularity = "Weekly"

    else:

        frequency = "M"
        granularity = "Monthly"

    # Convert transaction dates into time periods.
    data["period"] = (
        data["order_date"]
        .dt.to_period(frequency)
        .dt.start_time
    )

    # Aggregate revenue for each period.
    trend = (
        data.groupby("period", as_index=False)["revenue"]
        .sum()
        .sort_values("period")
        .reset_index(drop=True)
    )

    return trend, granularity



def get_dimension_performance(
    df, dimension, unavailable_metrics=None
):
    """Analyze performance across a business dimension."""

    unavailable_metrics = unavailable_metrics or []

    if not is_metric_available(
        df, dimension, unavailable_metrics
    ):
        return pd.DataFrame()

    metrics = ["revenue"]

    if is_metric_available(
        df, "profit", unavailable_metrics
    ):
        metrics.append("profit")

    if is_metric_available(
        df, "quantity", unavailable_metrics
    ):
        metrics.append("quantity")

    performance = (
        df.groupby(
            dimension,
            as_index=False,
            dropna=False
        )[metrics]
        .sum()
        .sort_values("revenue", ascending=False)
        .reset_index(drop=True)
    )

    return performance


def apply_filters(
    df,
    start_date=None,
    end_date=None,
    regions=None,
    categories=None,
    products=None,
):
    """Apply selected dashboard filters."""

    filtered = df.copy()

    if start_date is not None:
        filtered = filtered[
            filtered["order_date"] >= pd.Timestamp(start_date)
        ]

    if end_date is not None:
        end_exclusive = (
            pd.Timestamp(end_date).normalize()
            + pd.Timedelta(days=1)
        )

        filtered = filtered[
            filtered["order_date"] < end_exclusive
        ]

    filters = {
        "region": regions,
        "category": categories,
        "product": products,
    }

    for column, selected_values in filters.items():
        if selected_values and column in filtered.columns:
            filtered = filtered[
                filtered[column].isin(selected_values)
            ]

    return filtered
