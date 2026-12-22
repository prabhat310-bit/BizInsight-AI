
import pandas as pd

from services.analytics_engine import (
    calculate_kpis,
    get_revenue_trend,
    get_dimension_performance,
    apply_filters,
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
        "Electronics", "Furniture", "Electronics",
        "Furniture", "Electronics"
    ],
    "product": [
        "Laptop", "Chair", "Mobile", "Table", "Monitor"
    ],
    "revenue": [50000, 5000, 25000, 12000, 15000],
    "profit": [8000, 1000, 4000, 2000, 3000],
    "quantity": [1, 2, 1, 1, 2],
})

print("\n--- BUSINESS KPIs ---")
print(calculate_kpis(df))

print("\n--- REVENUE TREND ---")

trend, granularity = get_revenue_trend(df)

print("Granularity:", granularity)
print(trend)

print("\n--- REGIONAL PERFORMANCE ---")
print(get_dimension_performance(df, "region"))

print("\n--- CATEGORY PERFORMANCE ---")
print(get_dimension_performance(df, "category"))

print("\n--- PRODUCT PERFORMANCE ---")
print(get_dimension_performance(df, "product"))

print("\n--- NORTH REGION KPIs ---")
north_df = apply_filters(df, regions=["North"])
print(calculate_kpis(north_df))

print("\n--- MISSING PROFIT SCENARIO ---")
no_profit_df = df.drop(columns=["profit"])
print(calculate_kpis(no_profit_df))
