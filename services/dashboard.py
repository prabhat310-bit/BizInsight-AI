
import streamlit as st
import plotly.express as px

from datetime import date

from services.analytics_engine import (
    calculate_kpis,
    get_revenue_trend,
    get_dimension_performance,
    apply_filters,
)


# ----------------------------------------
# METRIC FORMATTING
# ----------------------------------------

def format_metric(value, decimals=0, suffix=""):
    """Format KPI values for display."""

    if value is None:
        return "N/A"

    return f"{value:,.{decimals}f}{suffix}"


# ----------------------------------------
# AI REPORT INVALIDATION
# ----------------------------------------

def invalidate_ai_report():
    """Clear AI reports when analytical scope changes."""

    st.session_state.pop("ai_insights", None)
    st.session_state.pop("ai_context_id", None)


# ----------------------------------------
# SAVE ACTIVE FILTERS
# ----------------------------------------

def save_active_filters(filters):
    """Persist filters and invalidate outdated AI reports."""

    previous_filters = st.session_state.get(
        "active_dashboard_filters"
    )

    if previous_filters != filters:
        invalidate_ai_report()

    st.session_state["active_dashboard_filters"] = filters


# ----------------------------------------
# DASHBOARD FILTERS
# ----------------------------------------

def render_filters(df):
    """Render dashboard filters and return filtered data."""

    min_date = df["order_date"].min().date()
    max_date = df["order_date"].max().date()

    filter_keys = [
        "dashboard_dates",
        "dashboard_region",
        "dashboard_category",
        "dashboard_product",
    ]

    default_filters = {
        "start_date": min_date.isoformat(),
        "end_date": max_date.isoformat(),
        "regions": [],
        "categories": [],
        "products": [],
    }

    # ------------------------------------
    # Reset filters for a new dataset
    # ------------------------------------

    dataset_id = id(df)

    if (
        st.session_state.get("dashboard_dataset_id")
        != dataset_id
    ):

        for key in filter_keys:
            st.session_state.pop(key, None)

        st.session_state["dashboard_dataset_id"] = (
            dataset_id
        )

        save_active_filters(default_filters)

        invalidate_ai_report()

    # ------------------------------------
    # Retrieve persistent filter state
    # ------------------------------------

    saved_filters = st.session_state.get(
        "active_dashboard_filters",
        default_filters,
    )

    # Restore date widget state when returning
    # from another application page.

    if "dashboard_dates" not in st.session_state:

        saved_dates = saved_filters.get(
            "selected_dates"
        )

        if saved_dates is not None:

            restored_dates = tuple(
                date.fromisoformat(value)
                for value in saved_dates
            )

        else:

            restored_dates = (
                date.fromisoformat(
                    saved_filters.get(
                        "start_date",
                        min_date.isoformat(),
                    )
                ),
                date.fromisoformat(
                    saved_filters.get(
                        "end_date",
                        max_date.isoformat(),
                    )
                ),
            )

        if all(
            min_date <= value <= max_date
            for value in restored_dates
        ):

            st.session_state["dashboard_dates"] = (
                restored_dates
            )

        else:

            st.session_state["dashboard_dates"] = (
                min_date,
                max_date,
            )

    # ------------------------------------
    # Reset callback
    # ------------------------------------

    def reset_filters():

        for key in filter_keys:
            st.session_state.pop(key, None)

        save_active_filters(default_filters)

        invalidate_ai_report()

    # ------------------------------------
    # Render filter widgets
    # ------------------------------------

    with st.expander(
        "Dashboard Filters",
        expanded=True
    ):

        st.button(
            "Reset Filters",
            on_click=reset_filters,
            key="reset_dashboard_filters",
        )

        date_range = st.date_input(
            "Order Date Range",
            min_value=min_date,
            max_value=max_date,
            key="dashboard_dates",
        )

        col1, col2, col3 = st.columns(3)

        selected = {}

        dimensions = [
            ("region", "Region", col1),
            ("category", "Category", col2),
            ("product", "Product", col3),
        ]

        filter_names = {
            "region": "regions",
            "category": "categories",
            "product": "products",
        }

        for field, label, container in dimensions:

            if field in df.columns:

                options = sorted(
                    df[field].dropna().unique().tolist()
                )

                widget_key = f"dashboard_{field}"

                # Restore previously selected filters
                # when returning to the Dashboard.

                if widget_key not in st.session_state:

                    previous_selection = (
                        saved_filters.get(
                            filter_names[field],
                            [],
                        )
                    )

                    st.session_state[widget_key] = [
                        value
                        for value in previous_selection
                        if value in options
                    ]

                selected[field] = container.multiselect(
                    label,
                    options=options,
                    key=widget_key,
                    placeholder=f"All {label.lower()}s",
                )

            else:

                selected[field] = []

                container.caption(
                    f"{label} unavailable"
                )

    # ------------------------------------
    # Validate date range
    # ------------------------------------

    if not isinstance(date_range, (tuple, list)):

        date_range = (
            (date_range,)
            if date_range is not None
            else ()
        )

    if len(date_range) != 2:

        incomplete_filters = {
            "incomplete": True,
            "selected_dates": [
                value.isoformat()
                for value in date_range
            ],
            "regions": sorted(selected["region"]),
            "categories": sorted(selected["category"]),
            "products": sorted(selected["product"]),
        }

        save_active_filters(incomplete_filters)

        invalidate_ai_report()

        st.info(
            "Please select a complete date range."
        )

        return None

    start_date, end_date = date_range

    # ------------------------------------
    # Save analytical scope for AI Insights
    # ------------------------------------

    active_filters = {
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
        "regions": sorted(selected["region"]),
        "categories": sorted(selected["category"]),
        "products": sorted(selected["product"]),
    }

    save_active_filters(active_filters)

    # ------------------------------------
    # Apply filters
    # ------------------------------------

    filtered_df = apply_filters(
        df,
        start_date=start_date,
        end_date=end_date,
        regions=selected["region"],
        categories=selected["category"],
        products=selected["product"],
    )

    return filtered_df


# ----------------------------------------
# MAIN DASHBOARD
# ----------------------------------------

def render_dashboard(df, unavailable_metrics=None):
    """Render the business analytics dashboard."""

    unavailable_metrics = unavailable_metrics or []

    st.header("Business Analytics Dashboard")

    if df.empty:

        st.warning(
            "No records available for analysis."
        )

        return

    total_records = len(df)

    filtered_df = render_filters(df)

    if filtered_df is None:
        return

    st.caption(
        f"Showing {len(filtered_df):,} "
        f"of {total_records:,} validated records"
    )

    if filtered_df.empty:

        st.warning(
            "No records match your selected filters. "
            "Change or reset your filters."
        )

        return

    df = filtered_df

    # ------------------------------------
    # KPI CARDS
    # ------------------------------------

    kpis = calculate_kpis(
        df,
        unavailable_metrics,
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Revenue",
        format_metric(kpis["total_revenue"], 2),
    )

    col2.metric(
        "Total Profit",
        format_metric(kpis["total_profit"], 2),
    )

    col3.metric(
        "Profit Margin",
        format_metric(kpis["profit_margin"], 2, "%"),
    )

    col4, col5, col6 = st.columns(3)

    col4.metric(
        "Total Orders",
        format_metric(kpis["total_orders"]),
    )

    col5.metric(
        "Average Order Value",
        format_metric(kpis["average_order_value"], 2),
    )

    col6.metric(
        "Units Sold",
        format_metric(kpis["units_sold"], 2),
    )

    st.divider()

    # ------------------------------------
    # ADAPTIVE REVENUE TREND
    # ------------------------------------

    trend, granularity = get_revenue_trend(df)

    st.subheader(
        f"{granularity} Revenue Trend"
    )

    if not trend.empty:

        if len(trend) == 1:

            fig_trend = px.bar(
                trend,
                x="period",
                y="revenue",
                labels={
                    "period": "Date",
                    "revenue": "Revenue",
                },
            )

            st.caption(
                "Only one time period is available "
                "for the selected filters."
            )

        else:

            fig_trend = px.line(
                trend,
                x="period",
                y="revenue",
                markers=True,
                labels={
                    "period": "Date",
                    "revenue": "Revenue",
                },
            )

        fig_trend.update_traces(
            hovertemplate=(
                "%{x|%d %b %Y}<br>"
                "Revenue: %{y:,.2f}"
                "<extra></extra>"
            )
        )

        fig_trend.update_layout(
            height=350,
            margin=dict(
                l=20,
                r=20,
                t=20,
                b=20,
            ),
        )

        fig_trend.update_xaxes(
            tickformat=(
                "%b %Y"
                if granularity == "Monthly"
                else "%d %b %Y"
            )
        )

        fig_trend.update_yaxes(
            rangemode="tozero"
        )

        st.plotly_chart(
            fig_trend,
            width="stretch",
        )

    else:

        st.info(
            "Revenue trend data unavailable."
        )

    # ------------------------------------
    # REGIONAL PERFORMANCE
    # ------------------------------------

    left, right = st.columns(2)

    with left:

        st.subheader(
            "Regional Performance"
        )

        regional = get_dimension_performance(
            df,
            "region",
            unavailable_metrics,
        )

        if not regional.empty:

            fig_region = px.bar(
                regional,
                x="region",
                y="revenue",
                color="region",
                labels={
                    "region": "Region",
                    "revenue": "Revenue",
                },
            )

            fig_region.update_layout(
                showlegend=False
            )

            st.plotly_chart(
                fig_region,
                width="stretch",
            )

        else:

            st.info(
                "Regional data unavailable."
            )

    # ------------------------------------
    # CATEGORY PERFORMANCE
    # ------------------------------------

    with right:

        st.subheader(
            "Category Performance"
        )

        category = get_dimension_performance(
            df,
            "category",
            unavailable_metrics,
        )

        if not category.empty:

            if (
                (category["revenue"] >= 0).all()
                and category["revenue"].sum() > 0
            ):

                fig_category = px.pie(
                    category,
                    names="category",
                    values="revenue",
                    hole=0.45,
                )

            else:

                fig_category = px.bar(
                    category,
                    x="category",
                    y="revenue",
                    color="category",
                )

            st.plotly_chart(
                fig_category,
                width="stretch",
            )

        else:

            st.info(
                "Category data unavailable."
            )

    st.divider()

    # ------------------------------------
    # PRODUCT PERFORMANCE
    # ------------------------------------

    st.subheader(
        "Top 10 Products by Revenue"
    )

    products = get_dimension_performance(
        df,
        "product",
        unavailable_metrics,
    )

    if not products.empty:

        top_products = products.head(10)

        fig_products = px.bar(
            top_products,
            x="revenue",
            y="product",
            orientation="h",
            color="revenue",
            color_continuous_scale="Blues",
            labels={
                "product": "Product",
                "revenue": "Revenue",
            },
        )

        fig_products.update_layout(
            yaxis={"autorange": "reversed"},
            coloraxis_showscale=False,
        )

        st.plotly_chart(
            fig_products,
            width="stretch",
        )

        st.subheader(
            "Product Performance Details"
        )

        st.dataframe(
            products,
            width="stretch",
            hide_index=True,
        )

    else:

        st.info(
            "Product data unavailable."
        )

    # ------------------------------------
    # DATA QUALITY INFORMATION
    # ------------------------------------

    if unavailable_metrics:

        with st.expander(
            "Analytics Limitations"
        ):

            st.write(
                "Some metrics are unavailable due to "
                "missing or invalid business fields."
            )

            st.write(
                ", ".join(
                    sorted(set(unavailable_metrics))
                )
            )
