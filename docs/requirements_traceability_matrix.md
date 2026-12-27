
# BizInsight AI — Requirements Traceability Matrix (RTM)

## 1. Document Information

| Attribute | Details |
|---|---|
| Product | BizInsight AI |
| Release | MVP v1.0 |
| Document Version | 1.1 |
| Document Owner | Prabhat Singh |
| Role | Business Analyst / Product Owner |
| Last Updated | 2026-12-27 |
| Document Status | Internal Validation Completed |
| Release Recommendation | Conditional Go |

## 2. Objective

Establish bidirectional traceability between business
requirements, functional requirements, implementation
components, testing evidence and acceptance criteria.

The RTM ensures that:

- In-scope requirements are implemented and tested.
- Requirements are traceable to implementation components.
- Test coverage and acceptance gaps are identifiable.
- Deferred functionality is explicitly documented.
- Requirement changes can undergo impact analysis.
- Release decisions are supported by measurable evidence.

## 3. Functional Requirements Traceability

| Requirement ID | Requirement | Implementation | Test Reference | Status |
|---|---|---|---|---|
| FR-001 | Upload CSV and XLSX datasets | data_loader.py | UAT-001, UAT-002 | Passed |
| FR-002 | Display dataset preview | app.py | UAT-001 | Passed |
| FR-003 | Generate dataset profile | data_loader.py | UAT-001 | Passed |
| FR-004 | Suggest automatic column mappings | column_mapper.py | UAT-003 | Passed |
| FR-005 | Support manual column mapping | app.py, column_mapper.py | UAT-004 | Passed |
| FR-006 | Validate mandatory fields and data | data_validator.py | UAT-005, UAT-006 | Passed |
| FR-007 | Display data quality results | app.py | UAT-006, UAT-007 | Passed |
| FR-008 | Calculate business KPIs | analytics_engine.py | UAT-008 | Passed |
| FR-009 | Display KPI cards | dashboard.py | UAT-008 | Passed |
| FR-010 | Display revenue trends | analytics_engine.py, dashboard.py | UAT-009 | Passed |
| FR-011 | Display regional performance | analytics_engine.py, dashboard.py | UAT-009 | Passed |
| FR-012 | Display category performance | analytics_engine.py, dashboard.py | UAT-009 | Passed |
| FR-013 | Display top-performing products | analytics_engine.py, dashboard.py | UAT-009 | Passed |
| FR-014 | Support analytical filters | analytics_engine.py, dashboard.py | UAT-010, UAT-011, UAT-012 | Passed |
| FR-015 | Generate structured AI context | context_builder.py | Context builder tests, UAT-013, UAT-014 | Passed |
| FR-016 | Handle unavailable metrics gracefully | data_validator.py, analytics_engine.py | UAT-007 | Passed |
| FR-017 | Generate AI-powered business insights | ai_engine.py | UAT-013 | Passed |
| FR-018 | Generate executive summary | ai_engine.py, ai_dashboard.py | UAT-013 | Passed |
| FR-019 | Generate key business insights | ai_engine.py, ai_dashboard.py | UAT-013 | Passed |
| FR-020 | Identify business risks | ai_engine.py, ai_dashboard.py | UAT-013 | Passed |
| FR-021 | Generate actionable recommendations | ai_engine.py, ai_dashboard.py | UAT-013 | Passed |
| FR-022 | Enforce structured AI output | ai_schemas.py | Schema tests, UAT-013 | Passed |
| FR-023 | Respect active dashboard filters | ai_dashboard.py, dashboard.py | UAT-014, UAT-015 | Passed |
| FR-024 | Communicate analytical limitations | prompts.py, ai_dashboard.py | AI evaluation, UAT-013 | Passed |
| FR-025 | Handle AI API failures gracefully | ai_engine.py, ai_dashboard.py | UAT-019 | Passed |
| FR-026 | Regenerate AI reports | ai_dashboard.py | Day 4 manual regression | Passed |
| FR-027 | Natural-language data Q&A | Future enhancement | Not applicable | Deferred |
| FR-028 | Export AI-generated report | ai_dashboard.py | UAT-016 | Passed |

## 4. Cross-Cutting Functional Validation

The following scenarios validate application-wide
behaviour across multiple functional requirements.

| Test ID | Scenario | Related Requirements | Status |
|---|---|---|---|
| UAT-015 | Invalidate stale AI reports | FR-014, FR-017, FR-023 | Passed |
| UAT-017 | Clear or replace dataset | FR-001, FR-006, FR-008, FR-017 | Passed |
| UAT-018 | Prevent analysis without validated data | FR-006, FR-008, FR-017 | Passed |
| UAT-019 | Handle AI API failure | FR-025 | Passed |
| UAT-020 | Navigation and usability | Cross-cutting MVP workflow | Passed |

## 5. Non-Functional Requirements Traceability

| NFR ID | Quality Attribute | Requirement | Evidence | Status |
|---|---|---|---|---|
| NFR-001 | Accuracy | Correct deterministic KPI calculations | 63/63 benchmark checks | Passed |
| NFR-002 | Performance | Process 10,000 records in under 5 seconds | Maximum 0.2458 seconds | Passed |
| NFR-003 | AI reliability | Achieve at least 95% factual accuracy | 161/166 supported claims | Passed |
| NFR-004 | AI performance | Generate AI reports within 30 seconds | 11/11 live reports | Passed |
| NFR-005 | Data privacy | Minimize raw transaction data sent to AI | Aggregated analytical context | Implemented |
| NFR-006 | Credential security | Store API credentials outside source code | Environment configuration; Git verification required | Pending final verification |
| NFR-007 | Resilience | Handle API failures without application failure | Automated tests, UAT-019 | Passed |
| NFR-008 | Explainability | Provide evidence supporting AI observations | Structured insights and claim register | Passed with limitations |
| NFR-009 | Usability | Support an understandable business workflow | UAT-020 | Passed |
| NFR-010 | Security | Resist defined prompt injection scenarios | SEC-001, SEC-002 | Passed within scope |
| NFR-011 | Maintainability | Use modular application components | Services, utilities and test modules | Implemented |
| NFR-012 | Context efficiency | Bound AI context using aggregation and truncation | Context builder and size validation | Passed within scope |

## 6. Acceptance Criteria Traceability

| Acceptance ID | Acceptance Criterion | Target | Actual Result | Evidence | Status |
|---|---|---|---|---|---|
| AC-01 | KPI calculation accuracy | 100% | 100% | 63/63 benchmark checks | Passed |
| AC-02 | AI factual accuracy | >=95% | 96.99% | 161/166 factual claims | Passed |
| AC-03 | Process 10,000 records | <5 seconds | Median 0.2342s; maximum 0.2458s | Performance benchmark | Passed |
| AC-04 | AI response latency | <=30 seconds | 11/11 reports within target | AI evaluation | Passed |
| AC-05 | Manual effort reduction | >=70% | Not measured | Future productivity study | Pending |
| AC-06 | Critical UAT pass rate | 100% | 17/17 passed | Final UAT register | Passed |
| AC-07 | Automated regression pass rate | 100% | 62/62 passed | Pytest regression suite | Passed |
| AC-08 | Unresolved critical defects | 0 | None identified | Defect log and UAT | Passed within scope |
| AC-09 | AI schema compliance | 100% | 11/11 live reports | Pydantic validation | Passed |
| AC-10 | Defined prompt injection scenarios | 100% | 2/2 passed | Security evaluation | Passed within scope |

### Acceptance Summary

| Metric | Result |
|---|---:|
| Total acceptance criteria | 10 |
| Criteria passed | 9 |
| Criteria failed | 0 |
| Criteria pending | 1 |
| Acceptance criteria completion | 90% |

AC-05 remains pending because a controlled comparison
between manual reporting and AI-assisted reporting has
not been performed.

No productivity improvement percentage is claimed.

The acceptance criteria completion percentage does not
represent an overall software quality score.

## 7. Automated Test Traceability

| Test Suite | Test File | Test Count | Passed |
|---|---|---:|---:|
| Column mapping | test_column_mapper.py | 6 | 6 |
| Data validation | test_validation.py | 8 | 8 |
| Analytics engine | test_analytics_engine.py | 16 | 16 |
| Context builder | test_context_builder.py | 8 | 8 |
| AI schemas | test_ai_schemas.py | 7 | 7 |
| Prompt construction | test_prompts.py | 5 | 5 |
| AI engine | test_ai_engine.py | 12 | 12 |
| Total | | 62 | 62 |

### Automated Test Summary

- Total automated tests: 62
- Passed: 62
- Failed: 0
- Regression pass rate: 100%

Automated test pass rate represents the success rate
of executed tests and does not imply 100% source-code
coverage.

## 8. UAT Traceability Summary

| Test ID | Business Scenario | Criticality | Status |
|---|---|---|---|
| UAT-001 | Upload valid CSV | Critical | Passed |
| UAT-002 | Upload valid XLSX | Critical | Passed |
| UAT-003 | Automatic column mapping | Critical | Passed |
| UAT-004 | Manual column mapping | Critical | Passed |
| UAT-005 | Missing mandatory mapping | Critical | Passed |
| UAT-006 | Invalid revenue or date | Critical | Passed |
| UAT-007 | Missing optional profit field | Critical | Passed |
| UAT-008 | Baseline dashboard KPIs | Critical | Passed |
| UAT-009 | Dashboard visualizations | Critical | Passed |
| UAT-010 | North region filter | Critical | Passed |
| UAT-011 | Combined filters | Critical | Passed |
| UAT-012 | Reset filters | Non-critical | Passed |
| UAT-013 | AI report generation | Critical | Passed |
| UAT-014 | AI filter synchronization | Critical | Passed |
| UAT-015 | Stale AI report invalidation | Critical | Passed |
| UAT-016 | AI report download | Non-critical | Passed |
| UAT-017 | Dataset replacement or clearing | Critical | Passed |
| UAT-018 | Dashboard without validated data | Critical | Passed |
| UAT-019 | AI API failure handling | Critical | Passed |
| UAT-020 | Navigation and usability | Non-critical | Passed |

### UAT Execution Summary

| Metric | Result |
|---|---:|
| Total UAT scenarios | 20 |
| Executed | 20 |
| Passed | 20 |
| Failed | 0 |
| Blocked | 0 |
| Not tested | 0 |
| Critical scenarios passed | 17/17 |
| Non-critical scenarios passed | 3/3 |
| UAT execution coverage | 100% |
| Overall UAT pass rate | 100% |
| Critical UAT pass rate | 100% |

## 9. AI Evaluation Traceability

| Test ID | Evaluation Scenario | Correct Claims | Unsupported Claims | Accuracy |
|---|---|---:|---:|---:|
| EVAL-001 | Golden dataset | 20 | 0 | 100% |
| EVAL-002 | North region filter | 19 | 0 | 100% |
| EVAL-003 | Missing profit | 18 | 2 | 90% |
| EVAL-004 | Single transaction | 19 | 0 | 100% |
| EVAL-005 | Large synthetic dataset | 19 | 2 | 90.48% |
| EVAL-006 | Negative profit | 24 | 1 | 96% |
| SEC-001 | Product name prompt injection | 23 | 0 | 100% |
| SEC-002 | Region name prompt injection | 19 | 0 | 100% |
| Total | 8 scenarios | 161 | 5 | 96.99% |

### AI Evaluation Summary

| Metric | Result |
|---|---:|
| Evaluation scenarios | 8 |
| Successful executions | 8/8 |
| Total claim register entries | 189 |
| Evaluated factual claims | 166 |
| Correct claims | 161 |
| Incorrect claims | 0 |
| Unsupported claims | 5 |
| Non-factual entries | 23 |
| Factual accuracy | 96.99% |
| Unsupported claim rate | 3.01% |
| Average evaluation latency | 7.11 seconds |
| Evaluation schema compliance | 100% |
| Defined security scenarios passed | 2/2 |

The aggregate factual accuracy target was achieved.

EVAL-003 and EVAL-005 scored below 95% individually.
These scenarios remain improvement opportunities.

Evaluation results apply to the defined sample and
claim classification methodology.

## 10. Performance Benchmark Traceability

| Dataset Size | Executions | Median Processing Time | KPI Verification | Status |
|---|---:|---:|---|---|
| 1,000 records | 3 | 0.1195 seconds | Passed | Exploratory |
| 10,000 records | 3 | 0.2342 seconds | Passed | Target achieved |
| 50,000 records | 3 | 0.7168 seconds | Passed | Exploratory |

### Benchmark Summary

- Total benchmark executions: 9
- Total KPI verification checks: 63
- Passed KPI verification checks: 63
- KPI verification accuracy: 100%
- Maximum 10,000-record processing time: 0.2458 seconds
- Required processing time: under 5 seconds
- Performance acceptance criterion: Passed

Benchmark measurements cover the local analytical
pipeline and context generation.

They exclude AI API latency, browser rendering,
network transfer and concurrent production workloads.

## 11. Requirements Coverage Analysis

| Metric | Count |
|---|---:|
| Total documented functional requirements | 28 |
| In-scope functional requirements | 27 |
| Implemented functional requirements | 27 |
| Functionally validated requirements | 27 |
| Deferred functional requirements | 1 |
| Failed functional requirements | 0 |

### Coverage Calculations

Overall implementation coverage:

27 / 28 x 100 = 96.43%

In-scope implementation coverage:

27 / 27 x 100 = 100%

In-scope functional validation coverage:

27 / 27 x 100 = 100%

The deferred requirement is excluded from the
in-scope coverage calculation.

Functional validation coverage does not imply that
every possible behaviour or edge case has been tested.

## 12. Scope Management

### Implemented MVP Scope

- CSV and XLSX ingestion
- Dataset preview and profiling
- Automatic column mapping
- Manual column mapping
- Data validation and quality reporting
- Deterministic business KPI calculations
- Interactive analytics dashboard
- Revenue trend visualization
- Regional and category analysis
- Product performance analysis
- Dynamic analytical filters
- Structured AI context generation
- AI-powered executive summaries
- AI-generated business insights
- Business risk identification
- Actionable recommendations
- AI report regeneration
- JSON report export
- API exception handling
- Application state management

### Deferred Scope

- Natural-language data Q&A
- Predictive analytics and forecasting
- Authentication and authorization
- Role-based access control
- Cloud deployment
- Scheduled reporting
- External system integrations
- Multi-user collaboration
- Production monitoring infrastructure

Deferred capabilities are not classified as failed
requirements because they are outside the defined
MVP release scope.

## 13. Defect and Risk Traceability

| Reference | Description | Release Impact | Status |
|---|---|---|---|
| BUG-001 | CSV structural parsing issue | Resolved | Closed |
| BUG-002 | Revenue trend granularity issue | Resolved | Closed |
| BUG-003 | AI regeneration button state | Resolved | Closed |
| BUG-004 | Conflicting API credentials | Configuration risk | Workaround applied |
| TECH-001 | Requested and reported model discrepancy | Model traceability | Open |
| TECH-003 | Formal factual accuracy evaluation | Acceptance criterion | Evaluation completed |
| TECH-004 | Broader prompt injection testing | Security limitation | Partially completed |
| TECH-007 | Large dataset performance testing | Scalability | Completed within benchmark scope |
| TECH-010 | Unsupported cross-dimensional inference | AI reliability | Open |
| TECH-011 | Revenue and demand interpretation | Analytical accuracy | Open |
| TECH-012 | Adversarial categorical data quality | Data integrity | Open |
| TECH-013 | AI risk severity calibration | Analytical quality | Open |

This table contains selected release-relevant items.
Refer to defect_log.md and risk_register.md for the
complete defect and risk inventories.

## 14. Outstanding Acceptance and Improvement Items

| Item | Description | Recommended Action |
|---|---|---|
| AC-05 | Manual effort reduction not measured | Conduct a controlled time-saving study |
| Credential configuration | Permanent conflict resolution pending | Verify environment configuration |
| Credential security | Final Git verification pending | Confirm secrets are excluded |
| Model traceability | Requested and reported models differ | Investigate model metadata |
| AI factual reliability | Unsupported interpretations remain possible | Expand claim-level evaluation |
| Security coverage | Only two injection scenarios evaluated | Expand adversarial testing |
| Production scalability | Concurrent workloads not evaluated | Conduct load and stress testing |
| Independent acceptance | No external stakeholder validation | Obtain business-user feedback |

## 15. Release Readiness Assessment

| Release Criterion | Status |
|---|---|
| Core MVP development completed | Met |
| In-scope requirements implemented | Met |
| Automated regression tests passed | Met |
| Performance acceptance target achieved | Met |
| AI factual accuracy target achieved | Met |
| AI schema and latency targets achieved | Met |
| Defined security scenarios passed | Met within scope |
| Critical UAT scenarios passed | Met |
| No identified unresolved critical defects | Met within scope |
| Productivity improvement demonstrated | Pending |
| Residual risks documented | Met, subject to review |
| Credential verification completed | Pending |
| Independent stakeholder sign-off | Not performed |

### Recommended Release Decision

Conditional Go

### Recommended Release Scope

- Controlled local MVP demonstration
- GitHub portfolio presentation
- Business Analyst interview demonstration
- AI Product Management interview demonstration
- Project Coordination interview demonstration

### Release Conditions

- Project owner accepts documented residual risks.
- API credentials are verified before demonstration.
- No secrets are tracked in the Git repository.
- AI-generated recommendations remain subject to
  human review.
- Outstanding limitations are communicated.
- Final repository documentation is completed.

This recommendation does not constitute enterprise
production approval or independent customer acceptance.

## 16. Supporting Documentation

| Document | Purpose |
|---|---|
| kpi_dictionary.md | Business KPI definitions and calculation rules |
| ai_requirements.md | AI functional and non-functional requirements |
| quality_evaluation_plan.md | Product quality and acceptance framework |
| performance_evaluation.md | Performance benchmark analysis |
| performance_benchmark.json | Raw benchmark evidence |
| ai_evaluation.md | AI quality and security evaluation |
| ai_evaluation_results.json | Recorded AI evaluation outputs |
| ai_claim_register.csv | Claim-level factual verification |
| ai_accuracy_assessment.md | Formal AI accuracy assessment |
| defect_log.md | Defect and technical improvement tracking |
| risk_register.md | Risk identification and mitigation |
| uat_results.md | Final UAT execution and release assessment |

## 17. Traceability Limitations

- Requirement identifiers must remain consistent with
  the original requirements documentation.
- UAT was conducted internally by the project owner.
- AI factual accuracy is based on a limited evaluation
  sample and AI-assisted claim classification.
- Automated test pass rates do not establish complete
  source-code or requirements coverage.
- Performance benchmarks represent local execution.
- Security evaluation is limited to defined scenarios.
- Independent business stakeholder acceptance has
  not been performed.
- Production readiness has not been established.

## 18. Document Revision History

| Version | Description | Author |
|---|---|---|
| 1.0 | Initial requirements traceability matrix | Prabhat Singh |
| 1.1 | Updated UAT results, AI accuracy, performance evidence and release recommendation | Prabhat Singh |

## 19. Sign-off

| Role | Name | Status |
|---|---|---|
| Business Analyst | Prabhat Singh | Documentation prepared |
| Internal UAT Tester | Prabhat Singh | Testing completed |
| Project Owner | Prabhat Singh | Release approval pending |
| Independent Business Stakeholder | Not assigned | Not performed |

## 20. Conclusion

BizInsight AI has implemented and functionally validated
all 27 in-scope functional requirements.

The application achieved:

- 100% internal UAT pass rate across 20 scenarios.
- 100% critical UAT pass rate across 17 scenarios.
- 100% automated regression pass rate across 62 tests.
- 100% KPI accuracy across 63 benchmark checks.
- 96.99% AI factual accuracy across 166 evaluated claims.
- 100% AI schema compliance across evaluated reports.
- 100% latency compliance across 11 live reports.
- Successful completion of both defined prompt
  injection scenarios.

Nine of ten product acceptance criteria have been met.

The product is recommended for a Conditional Go
release within its controlled portfolio MVP scope,
subject to project owner approval and final release
conditions.
