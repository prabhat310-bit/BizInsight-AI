
# BizInsight AI — Performance Evaluation Report

## 1. Objective

Evaluate analytical processing performance, KPI consistency,
data-volume scalability and AI context efficiency.

## 2. Test Environment

- Operating System: Windows 10
- Processor: Intel64 Family 6 Model 78
- Python: 3.12.3
- Pandas: 2.3.3
- NumPy: 2.4.3
- Dataset Format: CSV
- Benchmark Repetitions: 3 per dataset
- Total Benchmark Runs: 9
- Dataset Type: Reproducible synthetic retail transactions
- Random Seed: 42

## 3. Performance Acceptance Criteria

AC-03: Process 10,000 records in under 5 seconds.

All three measured runs must satisfy the threshold.

The benchmark includes:

- Data ingestion and profiling
- Column mapping
- Data validation
- KPI and dimensional analytics
- Revenue trend aggregation
- AI context generation and serialization

## 4. Benchmark Results

| Records | File Size | Minimum | Median | Maximum |
|---|---|---|---|---|
| 1,000 | 0.07 MB | 0.0948s | 0.1195s | 0.1274s |
| 10,000 | 0.69 MB | 0.1510s | 0.2342s | 0.2458s |
| 50,000 | 3.43 MB | 0.6938s | 0.7168s | 0.7175s |

## 5. Component Performance

All values represent median execution time in seconds.

| Component | 1,000 | 10,000 | 50,000 |
|---|---|---|---|
| Ingestion and Profiling | 0.0317 | 0.1283 | 0.4246 |
| Column Mapping | 0.0025 | 0.0053 | 0.0126 |
| Data Validation | 0.0284 | 0.0481 | 0.1484 |
| Analytics Engine | 0.0263 | 0.0258 | 0.0610 |
| AI Context Generation | 0.0263 | 0.0247 | 0.0649 |

Data ingestion and profiling was the slowest stage
across all tested dataset sizes.

Individual stage medians may not sum to the total median.

## 6. KPI Verification

All seven KPI and record-count checks passed across
all nine benchmark runs.

- Total revenue
- Total profit
- Profit margin
- Distinct order count
- Average order value
- Units sold
- Total records

Total verification checks: 63
Passed: 63
Failed: 0

The checks establish consistency with independently
calculated expected values for the tested datasets.

## 7. Scalability Analysis

- Dataset volume increased from 1,000 to 50,000 records.
- Data volume increased by a factor of 50.
- Median processing time increased by approximately 6 times.
- All 50,000-record runs completed in under one second.

The results demonstrate favourable data-volume scaling
within the tested range and environment.

## 8. AI Context Efficiency

| Records | Context Characters |
|---|---|
| 1,000 | 5,347 |
| 10,000 | 5,418 |
| 50,000 | 5,474 |

Dataset volume increased by 4,900%, while AI context
size increased by approximately 2.38%.

This demonstrates the effectiveness of aggregated and
bounded analytical context generation for these datasets.

Character counts are not equivalent to token counts.
Actual API cost savings have not been measured.

## 9. Acceptance Result

| Metric | Result |
|---|---|
| Target Dataset | 10,000 records |
| Maximum Permitted Latency | 5 seconds |
| Actual Median Latency | 0.2342 seconds |
| Actual Maximum Latency | 0.2458 seconds |
| Median Budget Utilization | 4.68% |
| Median Latency Below Target | 95.32% |
| Acceptance Status | PASSED |

## 10. Optimization Recommendations

Potential future improvements:

- Evaluate faster CSV parsing methods.
- Profile ingestion and profiling operations separately.
- Evaluate memory consumption.
- Benchmark high-cardinality business datasets.
- Conduct larger dataset and concurrent-user testing.

Immediate performance optimization is not required
because the defined MVP performance target is satisfied.

## 11. Evaluation Limitations

- Local single-user benchmark.
- Three repetitions per dataset.
- Synthetic datasets with limited product cardinality.
- No concurrent-user load testing.
- No browser or dashboard rendering measurements.
- No external AI API latency included.
- No memory consumption measurements.
- No Excel ingestion performance benchmark.
- KPI checks use Pandas-based reference calculations.
- Results are specific to the tested environment.
- No production scalability guarantees.

## 12. Conclusion

BizInsight AI satisfies its defined 10,000-record
analytical processing performance requirement.

The application maintained KPI consistency across
all benchmark runs and demonstrated favourable
scaling behaviour up to 50,000 records.

The context engineering pipeline maintained a
relatively stable AI input size despite substantial
growth in transaction volume.

## 13. Supporting Evidence

- scripts/generate_benchmark_data.py
- scripts/benchmark_pipeline.py
- docs/performance_benchmark.json

Status: PASSED
Development Stage: MVP

