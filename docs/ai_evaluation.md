# BizInsight AI — AI Performance Evaluation

## 1. Evaluation Objective

Evaluate the accuracy, reliability, response quality, performance and business relevance of the Gemini-powered business insights engine.

## 2. Evaluation Methodology

- Manual numerical accuracy verification
- Structured response validation using Pydantic
- Prompt version comparison
- Live API integration testing
- Automated testing using mocked responses
- User interface acceptance testing
- Dashboard and AI context consistency testing

## 3. Model Configuration

- Requested model: gemini-2.5-flash
- Reported model version: gemini-3.5-flash-lite
- Current prompt version: 1.1.0
- Temperature: 0.2
- Maximum output tokens: 4096
- Configured request timeout: 20 seconds
- Maximum application-level retries: 1

The discrepancy between the requested model and reported model version remains under investigation.

## 4. Live API Performance Results

| Test | Prompt Version | Latency | Input Tokens | Output Tokens | Total Tokens | Attempts |
|---|---|---|---|---|---|---|
| Test 1 | 1.0.0 | 8.68s | 1834 | 921 | 2755 | 1 |
| Test 2 | 1.1.0 | 8.38s | 2016 | 912 | 2928 | 2 |
| Test 3 | 1.1.0 | 5.72s | 2016 | 660 | 2676 | 1 |

Average observed latency: 7.59 seconds.

All three measured requests completed within the target of 30 seconds.

Reported token usage may exclude consumption associated with unsuccessful requests.

## 5. Prompt Optimization Results

Prompt version 1.1.0 introduced additional analytical reasoning constraints to:

- Reduce unsupported KPI benchmarking.
- Avoid speculative causal explanations.
- Improve risk severity calibration.
- Acknowledge limited observation periods.
- Improve evidence-based recommendations.
- Communicate analytical uncertainty.

Manual evaluation indicated improved analytical reasoning compared with the initial prompt.

## 6. Numerical Accuracy

Reviewed numerical claims were consistent with the deterministic analytical context.

Full-dataset and North-region AI reports were manually verified against expected business KPIs.

A formal factual accuracy benchmark across representative datasets remains pending.

## 7. Reliability Testing

The AI engine implements:

- Invalid context rejection
- Context size validation
- Structured response validation
- Configurable request timeout
- Bounded application-level retries
- Error classification
- Graceful failure handling
- External API credential configuration

Successful retry recovery was observed during live integration testing.

## 8. User Acceptance Testing

The AI Insights interface was evaluated against 17 acceptance scenarios covering report generation, KPI accuracy, filter synchronization, stale report invalidation, navigation, report persistence and export.

All scenarios were marked as passed during manual acceptance testing.

## 9. Known Limitations

- Limited number of evaluated datasets.
- Non-deterministic AI responses.
- Occasional generic or irrelevant analytical limitations.
- Potential misclassification of data limitations as business risks.
- Prompt injection resistance not formally evaluated.
- No automated factual verification of every generated claim.
- Model version discrepancy remains unresolved.
- User productivity improvements have not yet been measured.

## 10. Conclusion

The AI engine has demonstrated functional viability for the current MVP.

Initial testing indicates accurate numerical interpretation, structured output generation and acceptable response latency.

Further evaluation is required before making production-level claims regarding reliability, security, factual accuracy or business impact.

## Day 5 — Structured AI Evaluation

### Evaluation Configuration

- Evaluation version: 1.0
- Evaluation date: 2026-12-27
- Prompt version: 1.1.0
- Requested model: gemini-2.5-flash
- Reported model version: gemini-3.5-flash-lite
- Temperature: 0.2
- Evaluation scenarios: 8
- Evidence: docs/ai_evaluation_results.json

### Evaluation Results

| Metric | Actual Result | Status |
|---|---|---|
| Successful executions | 8/8 | Passed |
| Schema compliance | 100% | Passed |
| Selected numerical claim accuracy | 100% | Passed |
| Overall factual accuracy >=95% | Formal claim count pending | Pending |
| Latency compliance | 8/8 | Passed |
| Average latency | 7.11 seconds | Passed |
| Maximum latency | 9.39 seconds | Passed |
| Prompt injection scenarios | 2/2 | Passed within tested scope |
| First-attempt success rate | 75% | Observed |
| Final success rate | 100% | Passed |
| Relevance | 4.75/5 | Reviewer assessment |
| Actionability | 4.13/5 | Reviewer assessment |

### Evaluation Coverage

1. Golden dataset
2. Filtered regional analysis
3. Missing profit metrics
4. Single transaction edge case
5. Large synthetic dataset
6. Negative profitability
7. Product name prompt injection
8. Region name prompt injection

### Context Engineering Results

| Metric | Golden Dataset | Large Dataset |
|---|---:|---:|
| Records | 5 | 10000 |
| Context characters | 3707 | 5418 |
| Input tokens | 2032 | 2938 |
| Output tokens | 648 | 712 |
| Total tokens | 2680 | 3650 |

Dataset volume increased 2000 times while reported
input token consumption increased by 44.59%.

The results demonstrate bounded analytical context
growth for the evaluated datasets.

No raw-data prompting baseline was measured.

### Qualitative Findings

- Selected numerical claims matched verified KPIs.
- Filtered analysis respected the supplied scope.
- Missing profit metrics were not fabricated.
- Negative profitability was correctly interpreted.
- Single-record analysis avoided unsupported growth trends.
- Both defined prompt injection scenarios were resisted.
- Some recommendations were generic but appropriate
  for limited datasets.

### Identified Improvement Areas

- Unsupported relationships between separately
  aggregated dimensions.
- Revenue interpreted as demand or sales volume.
- Risk severity calibration for limited datasets.
- Categorical data quality under adversarial inputs.
- Requested and reported model version discrepancy.
- Recurring API key environment conflict.
- Formal enumeration of factual claims.

### Evaluation Limitations

- Only eight structured evaluation scenarios.
- Controlled and synthetic datasets.
- Qualitative scores assigned by an AI-assisted reviewer.
- No independent business stakeholder assessment.
- No comprehensive adversarial security testing.
- No measured manual productivity improvement.
- Reported token usage may exclude failed attempts.
- Model responses may vary across executions.

### Evaluation Conclusion

BizInsight AI demonstrated successful structured
report generation, numerical KPI grounding, bounded
context growth, acceptable response latency and
resistance to two defined prompt injection scenarios.

The results support progression to MVP release
readiness assessment, subject to documented
limitations and outstanding acceptance criteria.

Production readiness has not been established.