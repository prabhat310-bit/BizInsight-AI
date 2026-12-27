
import hashlib

import streamlit as st

from services.data_loader import (
    load_dataset,
    profile_dataset,
)

from services.column_mapper import (
    REQUIRED_FIELDS,
    OPTIONAL_FIELDS,
    suggest_column_mapping,
    validate_mapping,
    apply_column_mapping,
)

from services.data_validator import validate_dataset

from services.dashboard import render_dashboard

from services.ai_dashboard import render_ai_dashboard


# ----------------------------------------
# APPLICATION CONFIGURATION
# ----------------------------------------

st.set_page_config(
    page_title="BizInsight AI",
    page_icon="📊",
    layout="wide",
)


# ----------------------------------------
# SESSION STATE CONFIGURATION
# ----------------------------------------

RESULT_KEYS = (
    "column_mapping",
    "standardized_data",
    "validated_data",
    "validation_report",
    "ai_insights",
    "ai_context_id",
    "active_dashboard_filters",
    "dashboard_dataset_id",
    "dashboard_dates",
    "dashboard_region",
    "dashboard_category",
    "dashboard_product",
)


# ----------------------------------------
# INVALIDATE DOWNSTREAM RESULTS
# ----------------------------------------

def invalidate_results():
    """Clear analytical and AI results when source data changes."""

    for key in RESULT_KEYS:

        st.session_state.pop(key, None)


# ----------------------------------------
# CLEAR DATASET
# ----------------------------------------

def clear_dataset():
    """Reset uploaded data and all dependent application state."""

    invalidate_results()

    for key in (
        "file_id",
        "raw_data",
        "file_name",
        "draft_mapping",
    ):

        st.session_state.pop(key, None)

    st.session_state["upload_version"] = (
        st.session_state.get("upload_version", 0) + 1
    )


# ----------------------------------------
# SIDEBAR NAVIGATION
# ----------------------------------------

st.sidebar.title("BizInsight AI")

st.sidebar.caption(
    "AI-Powered Business Analytics"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "Data Manager",
        "Dashboard",
        "AI Insights",
        "Ask Your Data",
    ],
)


# ========================================
# PAGE 1: DATA MANAGER
# ========================================

if page == "Data Manager":

    st.title("Data Management")

    st.caption(
        "Upload, inspect and prepare your business dataset."
    )

    st.button(
        "Clear dataset",
        on_click=clear_dataset,
    )

    # ------------------------------------
    # FILE UPLOAD
    # ------------------------------------

    uploaded_file = st.file_uploader(
        "Upload Your Business Data",
        type=["csv", "xlsx"],
        key=(
            f"upload_"
            f"{st.session_state.get('upload_version', 0)}"
        ),
    )

    if uploaded_file is not None:

        file_id = hashlib.sha256(
            uploaded_file.name.encode()
            + b"\x00"
            + uploaded_file.getvalue()
        ).hexdigest()

        # Detect a new or modified dataset.

        if file_id != st.session_state.get("file_id"):

            invalidate_results()

            for key in (
                "raw_data",
                "file_id",
                "file_name",
                "draft_mapping",
            ):

                st.session_state.pop(key, None)

            try:

                df = load_dataset(uploaded_file)

            except Exception as exc:

                st.error(
                    f"Unable to load dataset: {exc}"
                )

            else:

                st.session_state.update(
                    raw_data=df,
                    file_id=file_id,
                    file_name=uploaded_file.name,
                )

    # ------------------------------------
    # DATASET AVAILABILITY
    # ------------------------------------

    if "raw_data" not in st.session_state:

        st.info(
            "Upload a CSV or Excel file to get started."
        )

    else:

        df = st.session_state["raw_data"]

        file_id = st.session_state["file_id"]

        profile = profile_dataset(df)

        st.success(
            f"Dataset loaded: "
            f"{st.session_state['file_name']}"
        )

        # --------------------------------
        # DATASET OVERVIEW
        # --------------------------------

        st.subheader("Dataset Overview")

        overview_metrics = [
            ("Total Rows", "total_rows"),
            ("Total Columns", "total_columns"),
            ("Missing Values", "missing_values"),
            ("Duplicate Rows", "duplicate_rows"),
        ]

        for col, (label, key) in zip(
            st.columns(4),
            overview_metrics,
        ):

            col.metric(
                label,
                profile[key],
            )

        # --------------------------------
        # DATASET PREVIEW
        # --------------------------------

        st.subheader("Dataset Preview")

        st.dataframe(
            df.head(10),
            width="stretch",
        )

        with st.expander("Column Information"):

            st.write(
                profile["data_types"]
            )

        st.divider()

        # --------------------------------
        # COLUMN MAPPING
        # --------------------------------

        st.subheader("Column Mapping")

        columns = df.columns.tolist()

        options = [None] + columns

        defaults = st.session_state.get(
            "draft_mapping",
            suggest_column_mapping(columns),
        )

        mapping = {}

        for field in REQUIRED_FIELDS + OPTIONAL_FIELDS:

            label = (
                field.replace("_", " ").title()
                + (
                    " *"
                    if field in REQUIRED_FIELDS
                    else " (Optional)"
                )
            )

            default_value = defaults.get(field)

            default_index = (
                options.index(default_value)
                if default_value in options
                else 0
            )

            mapping[field] = st.selectbox(
                label,
                options,
                index=default_index,
                format_func=lambda value: (
                    "-- Select Column --"
                    if value is None
                    else value
                ),
                key=(
                    f"mapping_"
                    f"{st.session_state.get('upload_version', 0)}"
                    f"_{file_id}_{field}"
                ),
            )

        st.session_state["draft_mapping"] = (
            mapping.copy()
        )

        # --------------------------------
        # DETECT MAPPING CHANGES
        # --------------------------------

        if (
            "column_mapping" in st.session_state
            and mapping != st.session_state["column_mapping"]
        ):

            invalidate_results()

            st.info(
                "Mapping changed. Confirm and validate again."
            )

        st.caption("* Mandatory fields")

        # --------------------------------
        # CONFIRM MAPPING AND VALIDATE
        # --------------------------------

        if st.button(
            "Confirm Mapping and Validate",
            type="primary",
        ):

            invalidate_results()

            errors = validate_mapping(
                mapping,
                columns,
            )

            if errors:

                for error in errors:

                    st.error(error)

            else:

                try:

                    standardized = apply_column_mapping(
                        df,
                        mapping,
                    )

                    report = validate_dataset(
                        standardized
                    )

                except Exception as exc:

                    st.error(
                        f"Validation could not complete: {exc}"
                    )

                else:

                    st.session_state.update(
                        column_mapping=mapping.copy(),
                        standardized_data=standardized,
                        validation_report=report,
                    )

                    if report["is_valid"]:

                        st.session_state["validated_data"] = (
                            report["cleaned_data"]
                        )

        # --------------------------------
        # DATA QUALITY REPORT
        # --------------------------------

        if "validation_report" in st.session_state:

            report = st.session_state[
                "validation_report"
            ]

            st.subheader(
                "Standardized Dataset Preview"
            )

            st.dataframe(
                st.session_state[
                    "standardized_data"
                ].head(10),
                width="stretch",
            )

            st.subheader("Data Quality Report")

            quality_metrics = [
                (
                    "Records",
                    report["total_records"],
                ),
                (
                    "Critical issues",
                    len(report["errors"]),
                ),
                (
                    "Warnings",
                    len(report["warnings"]),
                ),
                (
                    "Potential duplicates",
                    report["duplicate_rows"],
                ),
            ]

            for col, (label, value) in zip(
                st.columns(4),
                quality_metrics,
            ):

                col.metric(label, value)

            # Display critical errors.

            for message in report["errors"]:

                st.error(message)

            # Display warnings.

            for message in report["warnings"]:

                st.warning(message)

            # Display informational messages.

            for message in report["information"]:

                st.info(message)

            # --------------------------------
            # VALIDATION STATUS
            # --------------------------------

            if not report["is_valid"]:

                st.error(
                    "Validation failed. Correct the data "
                    "or mapping before proceeding."
                )

            elif report["warnings"]:

                st.warning(
                    "Passed with warnings. Review issues "
                    "before using analytics."
                )

            else:

                st.success(
                    "Validation passed. "
                    "Dataset ready for analytics."
                )

            if report["is_valid"]:

                st.caption(
                    "Select Dashboard to explore business "
                    "performance or AI Insights to generate "
                    "AI-powered business recommendations."
                )


# ========================================
# PAGE 2: BUSINESS ANALYTICS DASHBOARD
# ========================================

elif page == "Dashboard":

    validated_data = st.session_state.get(
        "validated_data"
    )

    if validated_data is None:

        st.title(
            "Business Analytics Dashboard"
        )

        st.warning(
            "Upload and validate a dataset "
            "in Data Manager first."
        )

    else:

        validation_report = (
            st.session_state.get(
                "validation_report"
            ) or {}
        )

        unavailable_metrics = (
            validation_report.get(
                "unavailable_metrics",
                [],
            )
        )

        render_dashboard(
            validated_data,
            unavailable_metrics=unavailable_metrics,
        )


# ========================================
# PAGE 3: AI BUSINESS INSIGHTS
# ========================================

elif page == "AI Insights":

    validated_data = st.session_state.get(
        "validated_data"
    )

    if validated_data is None:

        st.title("AI Business Insights")

        st.warning(
            "Upload and validate a dataset "
            "in Data Manager first."
        )

    else:

        validation_report = (
            st.session_state.get(
                "validation_report"
            ) or {}
        )

        unavailable_metrics = (
            validation_report.get(
                "unavailable_metrics",
                [],
            )
        )

        render_ai_dashboard(
            validated_data,
            unavailable_metrics=unavailable_metrics,
            validation_report=validation_report,
        )


# ========================================
# PAGE 4: ASK YOUR DATA
# ========================================

elif page == "Ask Your Data":

    st.title("Ask Your Data")

    st.caption(
        "Ask natural-language questions "
        "about your business performance."
    )

    validated_data = st.session_state.get(
        "validated_data"
    )

    if validated_data is None:

        st.warning(
            "Upload and validate a dataset "
            "in Data Manager first."
        )

    else:

        st.info(
            "Your validated dataset is ready. "
            "Natural-language business Q&A "
            "is planned as an upcoming enhancement."
        )
