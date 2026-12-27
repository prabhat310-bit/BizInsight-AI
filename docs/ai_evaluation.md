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