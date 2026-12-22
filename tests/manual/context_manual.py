
import pandas as pd

from services.context_builder import (
    build_analytics_context,
    context_to_json,
)

df = pd.DataFrame({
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

# Scenario 1: Complete dataset

context = build_analytics_context(df)

print("\n--- STRUCTURED AI CONTEXT ---")
print(context_to_json(context))

# Scenario 2: Missing profit

no_profit_df = df.drop(columns=["profit"])

missing_context = build_analytics_context(
    no_profit_df,
    unavailable_metrics=["profit"]
)

print("\n--- MISSING PROFIT KPIs ---")
print(missing_context["kpis"])

# Scenario 3: Empty dataset

empty_context = build_analytics_context(
    df.iloc[0:0]
)

print("\n--- EMPTY DATASET ---")
print(empty_context)

# Save context for inspection

with open(
    "docs/sample_ai_context.json",
    "w",
    encoding="utf-8"
) as file:

    file.write(context_to_json(context))

print("\nAI context saved successfully.")
