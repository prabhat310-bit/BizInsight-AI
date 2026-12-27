
# BizInsight AI — Risk Register

## Risk Assessment Method

Likelihood and impact are scored from 1 to 5.

Risk Score = Likelihood x Impact

- Low: 1-4
- Medium: 5-9
- High: 10-16
- Critical: 17-25

## Risk Register

| ID | Risk | Likelihood | Impact | Score | Rating | Mitigation | Status |
|---|---|---:|---:|---:|---|---|---|
| RISK-001 | AI generates unsupported business claims | 3 | 4 | 12 | High | Grounded context, evaluation and human review | Open |
| RISK-002 | Gemini API becomes unavailable | 2 | 4 | 8 | Medium | Retry handling and graceful degradation | Open |
| RISK-003 | API quota exhausted during demonstration | 2 | 3 | 6 | Medium | Monitor quota and retain sample reports | Open |
| RISK-004 | Conflicting API credentials recur | 3 | 3 | 9 | Medium | Pre-release environment checks | Open |
| RISK-005 | Malicious categorical data distorts analysis | 2 | 4 | 8 | Medium | Data quality review and AI guardrails | Open |
| RISK-006 | Requested model differs from reported version | 3 | 3 | 9 | Medium | Record both model identifiers and investigate | Open |
| RISK-007 | User misinterprets limited-data insights | 3 | 4 | 12 | High | Explicit limitations and human validation | Open |
| RISK-008 | Production workload exceeds tested capacity | 2 | 4 | 8 | Medium | Future load and memory testing | Open |

## Risk Ownership

For the portfolio MVP, the project owner is responsible
for monitoring and reviewing all identified risks.

Independent production risk ownership has not been
assigned.

## Risk Acceptance

Outstanding risks may be considered for acceptance
within a controlled portfolio demonstration.

No production risk acceptance has been granted.

## Review Triggers

- Changes to model or prompt version
- New data sources
- New application functionality
- Failed regression or acceptance tests
- Deployment to a shared or production environment
