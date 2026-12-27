
import hashlib
import json

import streamlit as st

from services.ai_engine import generate_ai_insights

from services.analytics_engine import apply_filters

from services.context_builder import (
    build_analytics_context,
    context_to_json,
)


# ----------------------------------------
# Context fingerprint
# ----------------------------------------

def generate_context_id(context):

    context_json = context_to_json(context)

    return hashlib.sha256(
        context_json.encode("utf-8")
    ).hexdigest()


# ----------------------------------------
# Retrieve active analysis scope
# ----------------------------------------

def get_analysis_scope(df):

    filters = st.session_state.get(
        "active_dashboard_filters"
    )

    if not filters:

        filters = {
            "start_date": (
                df["order_date"].min()
                .date().isoformat()
            ),
            "end_date": (
                df["order_date"].max()
                .date().isoformat()
            ),
            "regions": [],
            "categories": [],
            "products": [],
        }

    if filters.get("incomplete"):
        return None, filters

    filtered_df = apply_filters(
        df,
        start_date=filters.get("start_date"),
        end_date=filters.get("end_date"),
        regions=filters.get("regions"),
        categories=filters.get("categories"),
        products=filters.get("products"),
    )

    return filtered_df, filters


# ----------------------------------------
# Metric formatting
# ----------------------------------------

def format_metric(value, decimals=0, suffix=""):

    if value is None:
        return "N/A"

    return f"{value:,.{decimals}f}{suffix}"


# ----------------------------------------
# Severity and priority indicators
# ----------------------------------------

def render_priority(value, label="Priority"):

    colors = {
        "High": "red",
        "Medium": "orange",
        "Low": "green",
    }

    color = colors.get(value, "gray")

    st.markdown(
        f"**{label}:** :{color}[{value}]"
    )


# ----------------------------------------
# Display analytical scope
# ----------------------------------------

def render_scope(context):

    dataset = context["dataset"]

    filters = context.get(
        "active_filters"
    ) or {}

    st.caption(
        f"Analysis period: "
        f"{dataset['start_date']} to "
        f"{dataset['end_date']} | "
        f"{dataset['total_records']:,} records"
    )

    with st.expander(
        "Active analysis filters"
    ):

        st.write(
            "Regions:",
            ", ".join(
                filters.get("regions") or []
            ) or "All regions"
        )

        st.write(
            "Categories:",
            ", ".join(
                filters.get("categories") or []
            ) or "All categories"
        )

        st.write(
            "Products:",
            ", ".join(
                filters.get("products") or []
            ) or "All products"
        )

        st.write(
            "Currency:",
            dataset.get(
                "currency", "unspecified"
            )
        )

        st.caption(
            "AI insights use the most recently "
            "selected dashboard filters."
        )


# ----------------------------------------
# Display verified KPIs
# ----------------------------------------

def render_context_kpis(context):

    kpis = context["kpis"]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Revenue",
        format_metric(
            kpis.get("total_revenue"), 2
        )
    )

    col2.metric(
        "Total Profit",
        format_metric(
            kpis.get("total_profit"), 2
        )
    )

    col3.metric(
        "Profit Margin",
        format_metric(
            kpis.get("profit_margin"),
            2,
            "%"
        )
    )

    col4, col5, col6 = st.columns(3)

    col4.metric(
        "Total Orders",
        format_metric(
            kpis.get("total_orders")
        )
    )

    col5.metric(
        "Average Order Value",
        format_metric(
            kpis.get("average_order_value"), 2
        )
    )

    col6.metric(
        "Units Sold",
        format_metric(
            kpis.get("units_sold"), 2
        )
    )


# ----------------------------------------
# Display executive summary
# ----------------------------------------

def render_executive_summary(report):

    st.subheader("Executive Summary")

    with st.container(border=True):

        st.text(
            report["executive_summary"]
        )


# ----------------------------------------
# Display key insights
# ----------------------------------------

def render_business_insights(report):

    st.subheader("Key Business Insights")

    insights = report.get(
        "key_insights", []
    )

    if not insights:

        st.info(
            "No supported business insights "
            "were generated."
        )

        return

    for index, insight in enumerate(
        insights, start=1
    ):

        with st.container(border=True):

            st.write(
                f"{index}.",
                insight["title"]
            )

            st.markdown("**Observation**")

            st.text(
                insight["observation"]
            )

            st.markdown("**Evidence**")

            st.text(
                insight["evidence"]
            )

            st.markdown("**Business impact**")

            st.text(
                insight["business_impact"]
            )


# ----------------------------------------
# Display business risks
# ----------------------------------------

def render_business_risks(report):

    st.subheader("Business Risks")

    risks = report.get("risks", [])

    if not risks:

        st.info(
            "No supported risks were identified."
        )

        return

    severity_order = {
        "High": 0,
        "Medium": 1,
        "Low": 2,
    }

    sorted_risks = sorted(
        risks,
        key=lambda risk: severity_order.get(
            risk["severity"], 3
        )
    )

    for risk in sorted_risks:

        with st.container(border=True):

            st.text(risk["title"])

            render_priority(
                risk["severity"],
                label="Severity"
            )

            st.text(
                risk["description"]
            )

            st.markdown("**Supporting evidence**")

            st.text(
                risk["evidence"]
            )


# ----------------------------------------
# Display recommendations
# ----------------------------------------

def render_recommendations(report):

    st.subheader("Business Recommendations")

    recommendations = report.get(
        "recommendations", []
    )

    if not recommendations:

        st.info(
            "No supported recommendations "
            "were generated."
        )

        return

    priority_order = {
        "High": 0,
        "Medium": 1,
        "Low": 2,
    }

    sorted_recommendations = sorted(
        recommendations,
        key=lambda item: priority_order.get(
            item["priority"], 3
        )
    )

    for item in sorted_recommendations:

        with st.container(border=True):

            st.text(item["title"])

            render_priority(
                item["priority"]
            )

            st.markdown("**Recommended action**")

            st.text(
                item["action"]
            )

            st.markdown("**Business rationale**")

            st.text(
                item["rationale"]
            )

            st.markdown("**Expected impact**")

            st.text(
                item["expected_impact"]
            )


# ----------------------------------------
# Display analytical limitations
# ----------------------------------------

def render_limitations(report):

    with st.expander(
        "Analytical Limitations",
        expanded=True
    ):

        limitations = report.get(
            "limitations", []
        )

        if not limitations:

            st.caption(
                "No additional limitations "
                "were reported by the model."
            )

        for limitation in limitations:

            st.text(f"• {limitation}")

        st.warning(
            "AI-generated insights support "
            "decision-making but require "
            "human verification."
        )


# ----------------------------------------
# Display performance metadata
# ----------------------------------------

def render_metadata(metadata):

    with st.expander(
        "AI Performance and Model Details"
    ):

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Latency",
            format_metric(
                metadata.get("latency_seconds"),
                2,
                "s"
            )
        )

        col2.metric(
            "Total Tokens",
            format_metric(
                metadata.get("total_tokens")
            )
        )

        col3.metric(
            "Attempts",
            format_metric(
                metadata.get("attempts")
            )
        )

        st.write(
            "Requested model:",
            metadata.get("model")
        )

        st.write(
            "Reported model version:",
            metadata.get("model_version")
        )

        st.write(
            "Prompt version:",
            metadata.get("prompt_version")
        )

        st.write(
            "Input tokens:",
            metadata.get("input_tokens")
        )

        st.write(
            "Output tokens:",
            metadata.get("output_tokens")
        )

        st.write(
            "Generated at (UTC):",
            metadata.get("generated_at")
        )


# ----------------------------------------
# Main AI Insights page
# ----------------------------------------

def render_ai_dashboard(
    df,
    unavailable_metrics=None,
    validation_report=None,
):

    st.header("AI Business Insights")

    st.caption(
        "Transform verified business metrics "
        "into actionable AI-generated insights."
    )

    unavailable_metrics = (
        unavailable_metrics or []
    )

    if df is None or df.empty:

        st.warning(
            "Upload and validate a dataset "
            "before generating AI insights."
        )

        return

    # 1. Apply the dashboard filters

    filtered_df, filters = get_analysis_scope(
        df
    )

    if filtered_df is None or filtered_df.empty:

        st.session_state.pop(
            "ai_insights", None
        )

        st.session_state.pop(
            "ai_context_id", None
        )

        st.warning(
            "No valid records are available "
            "for the selected analysis scope. "
            "Review your dashboard filters."
        )

        return

    # 2. Build analytical context

    try:

        context = build_analytics_context(
            filtered_df,
            unavailable_metrics=unavailable_metrics,
            validation_report=validation_report,
            filters=filters,
        )

        current_context_id = (
            generate_context_id(context)
        )

    except (TypeError, ValueError):

        st.error(
            "The analytical context could "
            "not be prepared."
        )

        return

    # 3. Invalidate stale AI reports

    previous_context_id = (
        st.session_state.get("ai_context_id")
    )

    if (
        previous_context_id is not None
        and previous_context_id
        != current_context_id
    ):

        st.session_state.pop(
            "ai_insights", None
        )

        st.session_state.pop(
            "ai_context_id", None
        )

        st.info(
            "The analysis scope has changed. "
            "Generate a new AI report."
        )

    # 4. Display scope and verified KPIs

    render_scope(context)

    render_context_kpis(context)

    st.divider()

    # 5. Generate or regenerate report

    existing_result = (
        st.session_state.get("ai_insights")
    )

    has_report = (
        existing_result is not None
        and existing_result.get("status")
        == "success"
    )

    button_label = (
        "Regenerate AI Insights"
        if has_report
        else "Generate AI Insights"
    )

    st.caption(
        "Generation sends aggregated business "
        "metrics and dimension labels to Gemini. "
        "Avoid uploading confidential data "
        "without appropriate authorization."
    )

    if st.button(
        button_label,
        type="primary",
        key="generate_ai_insights",
    ):

        with st.spinner(
            "Analyzing business performance..."
        ):

            result = generate_ai_insights(
                context
            )

        st.session_state["ai_insights"] = (
            result
        )

        st.session_state["ai_context_id"] = (
            current_context_id
        )
        st.rerun()

    # 6. Retrieve saved result

    result = st.session_state.get(
        "ai_insights"
    )

    if result is None:

        st.info(
            "Select Generate AI Insights "
            "to create your business report."
        )

        return

    # 7. Handle AI service errors

    if result["status"] == "error":

        error = result["error"]

        st.error(error["message"])

        if error.get("retryable"):

            st.info(
                "You can try generating "
                "the report again."
            )

        return

    # 8. Render successful report

    report = result["report"]

    metadata = result["metadata"]

    st.success(
        "AI business report generated."
    )

    render_executive_summary(report)

    render_business_insights(report)

    render_business_risks(report)

    render_recommendations(report)

    render_limitations(report)

    render_metadata(metadata)

    # 9. Export report and analytical scope

    export_data = {
        "analysis_scope": context["dataset"],
        "active_filters": filters,
        "verified_kpis": context["kpis"],
        "ai_result": result,
    }

    st.download_button(
        label="Download AI Report (JSON)",
        data=json.dumps(
            export_data,
            indent=2,
            ensure_ascii=False,
            allow_nan=False,
        ),
        file_name="bizinsight_ai_report.json",
        mime="application/json",
    )
