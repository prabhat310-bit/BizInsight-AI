
import io
import json
import math
import platform
import statistics
import time

from pathlib import Path
from datetime import datetime, timezone

import pandas as pd
import numpy as np

from services.data_loader import (
    load_dataset,
    profile_dataset,
)

from services.column_mapper import (
    suggest_column_mapping,
    validate_mapping,
    apply_column_mapping,
)

from services.data_validator import validate_dataset

from services.analytics_engine import (
    calculate_kpis,
    get_revenue_trend,
    get_dimension_performance,
)

from services.context_builder import (
    build_analytics_context,
    context_to_json,
)


BASE_DIR = Path(__file__).resolve().parents[1]

BENCHMARK_DIR = BASE_DIR / "data" / "benchmark"

DOCS_DIR = BASE_DIR / "docs"

DATASET_SIZES = [1000, 10000, 50000]

REPEAT_COUNT = 3

TARGET_SECONDS = 5.0


class BenchmarkUpload(io.BytesIO):
    """Simulate a Streamlit uploaded CSV file."""

    def __init__(self, file_path):

        super().__init__(file_path.read_bytes())

        self.name = file_path.name


def benchmark_once(file_path, expected_kpis):

    total_start = time.perf_counter()

    # -------------------------------------
    # 1. Data ingestion and profiling
    # -------------------------------------

    start = time.perf_counter()

    uploaded_file = BenchmarkUpload(file_path)

    raw_df = load_dataset(uploaded_file)

    profile = profile_dataset(raw_df)

    ingestion_time = time.perf_counter() - start

    # -------------------------------------
    # 2. Column mapping
    # -------------------------------------

    start = time.perf_counter()

    mapping = suggest_column_mapping(
        raw_df.columns.tolist()
    )

    standardized_df = apply_column_mapping(
        raw_df,
        mapping,
    )

    mapping_time = time.perf_counter() - start

    # -------------------------------------
    # 3. Data validation
    # -------------------------------------

    start = time.perf_counter()

    validation_report = validate_dataset(
        standardized_df
    )

    if not validation_report["is_valid"]:

        raise ValueError(
            validation_report["errors"]
        )

    validated_df = validation_report[
        "cleaned_data"
    ]

    unavailable_metrics = validation_report.get(
        "unavailable_metrics", []
    )

    validation_time = time.perf_counter() - start

    # -------------------------------------
    # 4. Business analytics
    # -------------------------------------

    start = time.perf_counter()

    kpis = calculate_kpis(
        validated_df,
        unavailable_metrics,
    )

    trend, granularity = get_revenue_trend(
        validated_df
    )

    for dimension in [
        "region",
        "category",
        "product",
    ]:

        get_dimension_performance(
            validated_df,
            dimension,
            unavailable_metrics,
        )

    analytics_time = time.perf_counter() - start

    # -------------------------------------
    # 5. AI context generation
    # -------------------------------------

    start = time.perf_counter()

    context = build_analytics_context(
        validated_df,
        unavailable_metrics,
        validation_report,
    )

    context_json = context_to_json(context)

    context_time = time.perf_counter() - start

    total_time = time.perf_counter() - total_start

    # -------------------------------------
    # 6. Independent KPI verification
    # Excluded from processing latency.
    # -------------------------------------

    kpi_checks = {}

    for metric, expected in expected_kpis.items():

        actual = kpis.get(metric)

        kpi_checks[metric] = (
            actual is not None
            and math.isclose(
                actual,
                expected,
                rel_tol=1e-9,
                abs_tol=0.011,
            )
        )

    return {
        "records": len(validated_df),
        "columns": len(raw_df.columns),
        "ingestion_seconds": ingestion_time,
        "mapping_seconds": mapping_time,
        "validation_seconds": validation_time,
        "analytics_seconds": analytics_time,
        "context_seconds": context_time,
        "total_seconds": total_time,
        "context_characters": len(context_json),
        "trend_granularity": granularity,
        "trend_periods": len(trend),
        "validation_status": validation_report[
            "status"
        ],
        "kpi_checks": kpi_checks,
        "all_kpis_correct": all(
            kpi_checks.values()
        ),
    }


def get_expected_kpis(file_path):

    """Calculate expected KPIs from source data."""

    df = pd.read_csv(file_path)

    revenue = float(df["Sales"].sum())

    profit = float(df["Profit"].sum())

    orders = int(df["Order ID"].nunique())

    return {
        "total_revenue": revenue,
        "total_profit": profit,
        "profit_margin": round(
            profit / revenue * 100, 2
        ) if revenue != 0 else None,
        "total_orders": orders,
        "average_order_value": round(
            revenue / orders, 2
        ) if orders > 0 else None,
        "units_sold": float(
            df["Quantity"].sum()
        ),
        "total_records": len(df),
    }


def benchmark_dataset(file_path):

    expected_kpis = get_expected_kpis(
        file_path
    )

    runs = []

    for run_number in range(
        1, REPEAT_COUNT + 1
    ):

        result = benchmark_once(
            file_path,
            expected_kpis,
        )

        runs.append(result)

        print(
            f"Run {run_number}: "
            f"{result['total_seconds']:.4f}s"
        )

    time_fields = [
        "ingestion_seconds",
        "mapping_seconds",
        "validation_seconds",
        "analytics_seconds",
        "context_seconds",
        "total_seconds",
    ]

    median_times = {
        field: round(
            statistics.median(
                run[field] for run in runs
            ),
            6,
        )
        for field in time_fields
    }

    stage_fields = time_fields[:-1]

    slowest_stage = max(
        stage_fields,
        key=lambda field: median_times[field],
    )

    records = runs[0]["records"]

    median_total = median_times["total_seconds"]

    return {
        "dataset": file_path.name,
        "records": records,
        "columns": runs[0]["columns"],
        "repeat_count": REPEAT_COUNT,
        "median_times": median_times,
        "min_total_seconds": round(
            min(
                run["total_seconds"]
                for run in runs
            ),
            6,
        ),
        "max_total_seconds": round(
            max(
                run["total_seconds"]
                for run in runs
            ),
            6,
        ),
        "records_per_second": round(
            records / median_total, 2
        ) if median_total > 0 else None,
        "slowest_stage": slowest_stage,
        "context_characters": runs[0][
            "context_characters"
        ],
        "trend_granularity": runs[0][
            "trend_granularity"
        ],
        "trend_periods": runs[0]["trend_periods"],
        "validation_status": runs[0][
            "validation_status"
        ],
        "all_kpis_correct": all(
            run["all_kpis_correct"]
            for run in runs
        ),
        "performance_target": (
            "Passed"
            if all(
                run["total_seconds"] < TARGET_SECONDS
                for run in runs
            )
            else "Failed"
        ) if records == 10000 else "Exploratory",
        "individual_runs": runs,
    }


def main():

    DOCS_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    results = []

    print("=" * 60)
    print("BIZINSIGHT AI — PERFORMANCE BENCHMARK")
    print("=" * 60)

    print(f"Python: {platform.python_version()}")
    print(f"Platform: {platform.platform()}")
    print(f"Processor: {platform.processor()}")
    print(f"Pandas: {pd.__version__}")
    print(f"NumPy: {np.__version__}")

    for size in DATASET_SIZES:

        file_path = (
            BENCHMARK_DIR
            / f"benchmark_{size}.csv"
        )

        if not file_path.exists():

            print(
                f"\nDataset not found: {file_path}"
            )

            continue

        print("\n" + "-" * 60)
        print(f"Benchmarking {size:,} records")
        print("-" * 60)

        result = benchmark_dataset(file_path)

        results.append(result)

        for stage, elapsed in result[
            "median_times"
        ].items():

            print(f"{stage}: {elapsed:.4f}s")

        print(
            f"KPI accuracy: "
            f"{result['all_kpis_correct']}"
        )

        print(
            f"Trend: "
            f"{result['trend_granularity']}"
        )

        print(
            f"Context size: "
            f"{result['context_characters']:,} chars"
        )

        print(
            f"Slowest stage: "
            f"{result['slowest_stage']}"
        )

        print(
            f"Performance target: "
            f"{result['performance_target']}"
        )

    report = {
        "generated_at": datetime.now(
            timezone.utc
        ).isoformat(),
        "environment": {
            "python": platform.python_version(),
            "platform": platform.platform(),
            "processor": platform.processor(),
            "pandas": pd.__version__,
            "numpy": np.__version__,
        },
        "repeat_count": REPEAT_COUNT,
        "target_records": 10000,
        "target_seconds": TARGET_SECONDS,
        "benchmark_results": results,
    }

    output_path = (
        DOCS_DIR / "performance_benchmark.json"
    )

    output_path.write_text(
        json.dumps(
            report,
            indent=2,
            allow_nan=False,
        ),
        encoding="utf-8",
    )

    print("\n" + "=" * 60)
    print("BENCHMARK SUMMARY")
    print("=" * 60)

    for result in results:

        print(
            f"{result['records']:>7,} records | "
            f"{result['median_times']['total_seconds']:.4f}s | "
            f"KPI checks: {result['all_kpis_correct']} | "
            f"{result['performance_target']}"
        )

    print(f"\nResults saved to: {output_path}")


if __name__ == "__main__":

    main()
