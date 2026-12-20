import numpy as np
import pandas as pd


def validate_dataset(df: pd.DataFrame) -> dict:
    """
    Validate standardized business data and
    return a structured data quality report.
    """

    cleaned_df = df.copy()

    errors = []
    warnings = []
    information = []

    required_fields = ["revenue", "order_date"]

    optional_fields = [
        "profit",
        "order_id",
        "region",
        "category",
        "product",
        "quantity",
        "discount"
    ]

    unavailable_metrics = []

    # 1. Required field validation

    for field in required_fields:

        if field not in cleaned_df.columns:

            errors.append(
                f"Required field '{field}' is missing."
            )

    if cleaned_df.empty:
        errors.append("Dataset contains no records.")

    # 2. Revenue validation

    if "revenue" in cleaned_df.columns:

        cleaned_df["revenue"] = pd.to_numeric(
            cleaned_df["revenue"],
            errors="coerce"
        ).replace([np.inf, -np.inf], np.nan)

        invalid_revenue = int(
            cleaned_df["revenue"].isna().sum()
        )

        if invalid_revenue > 0:

            errors.append(
                f"{invalid_revenue} records contain "
                "invalid or missing revenue values."
            )

        negative_revenue = int(
            (cleaned_df["revenue"] < 0).sum()
        )

        if negative_revenue > 0:

            warnings.append(
                f"{negative_revenue} records contain "
                "negative revenue. Review possible refunds."
            )

    # 3. Date validation

    if "order_date" in cleaned_df.columns:

        cleaned_df["order_date"] = pd.to_datetime(
            cleaned_df["order_date"],
            errors="coerce",
            format="mixed"
        )

        invalid_dates = int(
            cleaned_df["order_date"].isna().sum()
        )

        if invalid_dates > 0:

            errors.append(
                f"{invalid_dates} records contain "
                "invalid or missing order dates."
            )

    # 4. Optional numeric field validation

    for field in ["profit", "quantity", "discount"]:

        if field in cleaned_df.columns:

            cleaned_df[field] = pd.to_numeric(
                cleaned_df[field],
                errors="coerce"
            ).replace([np.inf, -np.inf], np.nan)

            invalid_values = int(
                cleaned_df[field].isna().sum()
            )

            if invalid_values > 0:

                warnings.append(
                    f"{invalid_values} records contain "
                    f"invalid or missing {field} values. "
                    f"{field.title()} analytics will be unavailable."
                )

                unavailable_metrics.append(field)

        else:
            unavailable_metrics.append(field)

    # 5. Duplicate detection

    duplicate_rows = int(df.duplicated().sum())

    if duplicate_rows > 0:

        warnings.append(
            f"{duplicate_rows} potential duplicate rows detected."
        )

    # 6. Optional categorical field validation

    for field in [
        "order_id", "region", "category", "product"
    ]:

        if field in cleaned_df.columns:

            cleaned_df[field] = (
                cleaned_df[field]
                .astype("string")
                .str.strip()
                .replace("", pd.NA)
            )

            missing_count = int(
                cleaned_df[field].isna().sum()
            )

            if missing_count > 0:

                warnings.append(
                    f"{missing_count} records contain "
                    f"missing {field} values."
                )

                if field == "order_id":
                    unavailable_metrics.append("order_id")

        else:
            unavailable_metrics.append(field)

    # 7. Missing optional fields

    missing_optional = [
        field for field in optional_fields
        if field not in cleaned_df.columns
    ]

    if missing_optional:

        information.append(
            "Optional fields not mapped: "
            + ", ".join(missing_optional)
        )

    # 8. Determine validation status

    if errors:
        status = "Failed"

    elif warnings:
        status = "Passed with warnings"

    else:
        status = "Passed"

    # 9. Structured validation response

    return {
        "is_valid": len(errors) == 0,
        "status": status,
        "errors": errors,
        "warnings": warnings,
        "information": information,
        "total_records": len(cleaned_df),
        "duplicate_rows": duplicate_rows,
        "missing_optional_fields": missing_optional,
        "unavailable_metrics": unavailable_metrics,
        "cleaned_data": cleaned_df
    }