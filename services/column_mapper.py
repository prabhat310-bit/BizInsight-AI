import re

import pandas as pd


REQUIRED_FIELDS = ["revenue", "order_date"]

OPTIONAL_FIELDS = [
    "profit",
    "order_id",
    "region",
    "category",
    "product",
    "quantity",
    "discount"
]

COLUMN_ALIASES = {
    "revenue": [
        "revenue", "sales", "total sales",
        "total amount", "sales amount"
    ],
    "order_date": [
        "order date", "date", "transaction date",
        "sale date", "invoice date"
    ],
    "profit": [
        "profit", "net profit", "earnings"
    ],
    "order_id": [
        "order id", "transaction id",
        "invoice no", "order number"
    ],
    "region": [
        "region", "territory", "zone"
    ],
    "category": [
        "category", "product category"
    ],
    "product": [
        "product", "product name", "item", "sku"
    ],
    "quantity": [
        "quantity", "qty", "units", "units sold"
    ],
    "discount": [
        "discount", "discount percentage",
        "discount rate"
    ]
}


def normalize_column_name(name: str) -> str:
    """Normalize column names for comparison."""

    return re.sub(
        r"[^a-z0-9]",
        "",
        str(name).lower()
    )


def suggest_column_mapping(columns: list) -> dict:
    """Suggest mappings using predefined column aliases."""

    mapping = {}
    used_columns = set()

    for field, aliases in COLUMN_ALIASES.items():

        normalized_aliases = {
            normalize_column_name(alias)
            for alias in aliases
        }

        candidates = [
            column for column in columns
            if normalize_column_name(column)
            in normalized_aliases
            and column not in used_columns
        ]

        if len(candidates) == 1:
            mapping[field] = candidates[0]
            used_columns.add(candidates[0])
        else:
            mapping[field] = None

    return mapping


def validate_mapping(
    mapping: dict,
    available_columns: list
) -> list:
    """Validate mandatory fields and mapping conflicts."""

    errors = []

    for field in REQUIRED_FIELDS:

        if mapping.get(field) is None:
            errors.append(
                f"Required field '{field}' is not mapped."
            )

    selected_columns = [
        column
        for column in mapping.values()
        if column is not None
    ]

    if len(selected_columns) != len(set(selected_columns)):
        errors.append(
            "A source column cannot map to multiple fields."
        )

    for column in selected_columns:

        if column not in available_columns:
            errors.append(
                f"Source column '{column}' does not exist."
            )

    return errors


def apply_column_mapping(
    df: pd.DataFrame,
    mapping: dict
) -> pd.DataFrame:
    """Create a standardized dataset."""

    errors = validate_mapping(
        mapping,
        df.columns.tolist()
    )

    if errors:
        raise ValueError(" ".join(errors))

    selected_mapping = {
        source: target
        for target, source in mapping.items()
        if source is not None
    }

    standardized_df = df[
        list(selected_mapping.keys())
    ].copy()

    standardized_df = standardized_df.rename(
        columns=selected_mapping
    )

    return standardized_df