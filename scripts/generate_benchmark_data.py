
from pathlib import Path

import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]

OUTPUT_DIR = BASE_DIR / "data" / "benchmark"

DATASET_SIZES = [1000, 10000, 50000]


def generate_dataset(num_records, seed=42):

    rng = np.random.default_rng(seed)

    product_catalog = pd.DataFrame({
        "Product Name": [
            "Laptop",
            "Mobile",
            "Monitor",
            "Keyboard",
            "Chair",
            "Table",
            "Desk",
            "Cabinet",
            "Notebook",
            "Printer Paper",
            "Pen Set",
            "File Organizer",
        ],
        "Category": [
            "Electronics",
            "Electronics",
            "Electronics",
            "Electronics",
            "Furniture",
            "Furniture",
            "Furniture",
            "Furniture",
            "Office Supplies",
            "Office Supplies",
            "Office Supplies",
            "Office Supplies",
        ],
        "Unit Price": [
            50000, 25000, 15000, 2000,
            5000, 12000, 10000, 8000,
            200, 500, 300, 800,
        ],
    })

    product_indices = rng.integers(
        0,
        len(product_catalog),
        size=num_records,
    )

    selected_products = product_catalog.iloc[
        product_indices
    ].reset_index(drop=True)

    quantity = rng.integers(
        1, 6, size=num_records
    )

    discount = rng.choice(
        [0, 0.05, 0.10, 0.15, 0.20],
        size=num_records,
    )

    unit_price = selected_products[
        "Unit Price"
    ].to_numpy()

    sales = np.round(
        unit_price * quantity * (1 - discount),
        2,
    )

    cost_ratio = rng.uniform(
        0.65, 0.95, size=num_records
    )

    cost = unit_price * quantity * cost_ratio

    profit = np.round(sales - cost, 2)

    dates = (
        pd.Timestamp("2025-01-01")
        + pd.to_timedelta(
            rng.integers(
                0, 365, size=num_records
            ),
            unit="D",
        )
    )

    df = pd.DataFrame({
        "Order ID": [
            f"ORD-{i + 1:07d}"
            for i in range(num_records)
        ],
        "Order Date": dates,
        "Region": rng.choice(
            ["North", "South", "East", "West"],
            size=num_records,
        ),
        "Category": selected_products[
            "Category"
        ].to_numpy(),
        "Product Name": selected_products[
            "Product Name"
        ].to_numpy(),
        "Sales": sales,
        "Profit": profit,
        "Quantity": quantity,
        "Discount": discount,
    })

    return df


def main():

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    for size in DATASET_SIZES:

        df = generate_dataset(size)

        output_path = (
            OUTPUT_DIR / f"benchmark_{size}.csv"
        )

        df.to_csv(output_path, index=False)

        file_size_mb = (
            output_path.stat().st_size
            / (1024 ** 2)
        )

        print("-" * 50)
        print(f"Dataset: {output_path.name}")
        print(f"Records: {len(df):,}")
        print(f"Columns: {len(df.columns)}")
        print(f"File size: {file_size_mb:.2f} MB")
        print(
            f"Revenue: {df['Sales'].sum():,.2f}"
        )
        print(
            f"Profit: {df['Profit'].sum():,.2f}"
        )

    print("\nBenchmark datasets generated successfully.")


if __name__ == "__main__":

    main()
