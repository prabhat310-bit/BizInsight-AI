from pathlib import Path

import pandas as pd


def load_dataset(uploaded_file) -> pd.DataFrame:
    """Load and perform basic structural validation."""

    extension = Path(uploaded_file.name).suffix.lower()

    uploaded_file.seek(0)

    if extension == ".csv":
        df = pd.read_csv(
            uploaded_file,
            sep=None,
            engine="python",
            encoding="utf-8-sig"
        )

    elif extension == ".xlsx":
        df = pd.read_excel(
            uploaded_file,
            engine="openpyxl"
        )

    else:
        raise ValueError("Unsupported file format.")

    if df.empty:
        raise ValueError("The uploaded dataset is empty.")

    if len(df.columns) < 2:
        raise ValueError(
            "Only one column detected. "
            "Please check the CSV delimiter or file format."
        )

    df.columns = df.columns.astype(str).str.strip()

    return df


def profile_dataset(df: pd.DataFrame) -> dict:
    """Generate a basic data profiling summary."""

    return {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "missing_values": int(df.isna().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "column_names": df.columns.tolist(),
        "data_types": df.dtypes.astype(str).to_dict(),
    }