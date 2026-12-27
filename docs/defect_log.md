
# BizInsight AI — Defect Log

## 1. Purpose

This document maintains a centralized record of defects identified
during the development and testing of BizInsight AI.

The objectives are to:

- Track defects throughout their lifecycle.
- Document root causes and corrective actions.
- Assess business and technical impact.
- Maintain traceability between defects and testing.
- Prevent recurrence through regression testing.
- Support product quality and release readiness.

## 2. Defect Summary

| Defect ID | Module | Defect Description | Severity | Priority | Status |
|---|---|---|---|---|---|
| BUG-001 | Data Ingestion | CSV parsed as a single column | High | High | Closed for tested sample |
| BUG-002 | Analytics Dashboard | Revenue trend displayed as a single point | Medium | High | Closed |
| BUG-003 | AI Insights | Incorrect AI generation button label | Low | Low | Closed |

## 3. Severity Classification

| Severity | Definition |
|---|---|
| Critical | Application failure, major security issue or data loss |
| High | Core business functionality is unavailable or incorrect |
| Medium | Functionality is partially affected, but a workaround exists |
| Low | Minor usability, visual or non-critical functional issue |

## 4. Priority Classification

| Priority | Definition |
|---|---|
| Critical | Requires immediate resolution |
| High | Must be resolved before the next release |
| Medium | Should be resolved within a planned development cycle |
| Low | Can be addressed in a future enhancement |

---

## 5. Detailed Defect Records

### BUG-001 — CSV Parsed as a Single Column

**Module:** Data Ingestion

**Identified During:** Day 2

**Defect Type:** Functional / Data Quality

**Severity:** High

**Priority:** High

**Status:** Closed for tested sample

#### Description

The uploaded CSV dataset was parsed as a single column instead
of multiple business fields.

#### Steps to Reproduce

1. Open the Data Manager page.
2. Upload the affected CSV dataset.
3. Review the dataset overview and preview.
4. Observe the number of detected columns.

#### Expected Result

The application should correctly identify the CSV structure
and display all eight business columns.

#### Actual Result

The dataset was parsed as a single column, preventing
successful column mapping and downstream analysis.

#### Root Cause Analysis

The sample CSV structure or delimiter formatting was incorrect.
The ingestion process also required stronger structural validation.

#### Business Impact

- Incorrect dataset profiling.
- Column mapping could not be completed.
- Business analytics could not be generated.
- Increased manual data preparation effort.

#### Corrective Action

- Corrected the sample CSV structure.
- Implemented automatic delimiter detection.
- Added UTF-8 BOM-compatible encoding.
- Added minimum column-count validation.
- Added empty dataset validation.

#### Preventive Action

- Validate dataset structure immediately after ingestion.
- Maintain representative sample datasets.
- Add automated ingestion tests for malformed files.

#### Retest Result

The corrected sample dataset successfully loaded with
five records and eight columns.

#### Regression Testing

- Dataset profiling.
- Automatic column mapping.
- Manual column mapping.
- Data validation.
- Downstream analytics.

Malformed file rejection requires additional verification.

---

### BUG-002 — Revenue Trend Displays a Single Point

**Module:** Analytics Dashboard

**Identified During:** Day 3

**Defect Type:** Functional / Data Visualization

**Severity:** Medium

**Priority:** High

**Status:** Closed

#### Description

The revenue trend chart displayed only one data point
when the selected dataset contained transactions within
a single month.

Changing dashboard filters did not provide sufficient
visibility into daily revenue fluctuations.

#### Steps to Reproduce

1. Upload and validate the sample business dataset.
2. Navigate to the Dashboard.
3. Review the revenue trend chart.
4. Apply regional or category filters.
5. Observe the revenue trend visualization.

#### Expected Result

The revenue trend should provide meaningful time-series
visualization based on the selected observation period.

#### Actual Result

All transactions were aggregated into a single monthly
data point, reducing analytical usefulness.

#### Root Cause Analysis

The analytics engine used fixed monthly aggregation
regardless of the dataset's observation period.

#### Business Impact

- Reduced visibility into daily revenue fluctuations.
- Limited ability to identify short-term performance patterns.
- Reduced usefulness of interactive dashboard filters.
- Poor data storytelling for short observation periods.

#### Corrective Action

Implemented adaptive time-series aggregation:

| Observation Period | Aggregation |
|---|---|
| Up to 31 days | Daily |
| 32 to 90 days | Weekly |
| More than 90 days | Monthly |

Additional improvements:

- Display a bar chart when only one time period is available.
- Display a line chart when multiple time periods are available.
- Dynamically update chart titles and date formatting.
- Preserve existing KPI calculations.

#### Preventive Action

- Consider dataset granularity during analytical requirements.
- Test visualizations across different observation periods.
- Include boundary-value testing for aggregation thresholds.
- Verify charts after applying dashboard filters.

#### Retest Result

The revenue trend correctly displayed daily observations
for the five-day sample dataset.

Single-period filtered results displayed a bar chart.

#### Regression Testing

- Full dataset revenue trend.
- Regional filters.
- Category filters.
- Product filters.
- Single-period visualization.
- Filter reset.
- Existing KPI accuracy.

Daily aggregation and the tested filter scenarios passed.
Dedicated weekly and monthly boundary tests remain pending.

---

### BUG-003 — Incorrect AI Generation Button Label

**Module:** AI Insights

**Identified During:** Day 4

**Defect Type:** UI / State Synchronization

**Severity:** Low

**Priority:** Low

**Status:** Closed

#### Description

After successfully generating an AI business report,
the action button continued displaying "Generate AI Insights"
instead of "Regenerate AI Insights".

#### Steps to Reproduce

1. Upload and validate a business dataset.
2. Navigate to the AI Insights page.
3. Click Generate AI Insights.
4. Wait for successful report generation.
5. Observe the action button label.

#### Expected Result

The button should display "Regenerate AI Insights"
after a successful report has been generated.

#### Actual Result

The button continued displaying "Generate AI Insights"
despite the successful generation of an AI report.

#### Root Cause Analysis

Streamlit rendered the button before the AI generation
process updated the application session state.

The updated report state was therefore not reflected
in the button label during the same execution cycle.

#### Business Impact

- Inconsistent user interface state.
- Reduced clarity regarding report generation status.
- Potential confusion about whether a report already exists.

#### Corrective Action

Added a Streamlit rerun after storing the generated AI
report and its analytical context identifier.

```python
st.session_state["ai_insights"] = result

st.session_state["ai_context_id"] = current_context_id

st.rerun()
```

The application reruns and retrieves the stored report,
allowing the button label to reflect the updated state.

#### Preventive Action

- Verify UI state after asynchronous or long-running operations.
- Test session state changes after report generation.
- Include navigation and regeneration scenarios in acceptance tests.
- Verify that application reruns do not trigger unintended API calls.

#### Retest Result

The button correctly displayed "Regenerate AI Insights"
after successful filtered AI report generation.

The North-region report displayed the expected revenue,
profit, profit margin and order metrics.

#### Regression Testing

- AI report generation.
- Filtered AI report generation.
- Executive summary rendering.
- Dashboard and AI KPI consistency.

Additional verification of API call counts during reruns
is recommended.

---

## 6. Open Technical Issues and Improvement Backlog

The following items require additional investigation,
testing or implementation.

They are not all confirmed software defects.

| Issue ID | Description | Type | Priority | Status |
|---|---|---|---|---|
| TECH-001 | Requested Gemini model differs from reported model version | Investigation | Medium | Open |
| TECH-002 | AI occasionally produces generic analytical limitations | AI Quality | Medium | Open |
| TECH-003 | Formal factual accuracy evaluation is pending | Quality Assurance | High | Open |
| TECH-004 | Prompt injection resistance requires evaluation | Security Testing | High | Open |
| TECH-005 | Preserve previous successful report if regeneration fails | Enhancement | Medium | Open |
| TECH-006 | Weekly and monthly aggregation boundary tests | Test Coverage | Medium | Open |
| TECH-007 | Large dataset performance testing | Performance Testing | High | Open |
| TECH-008 | Automated Streamlit interface testing | Test Coverage | Medium | Open |
| TECH-009 | AI-first navigation and report retention edge case | Verification | Medium | Open |

---

## 7. Defect Lifecycle

The following defect lifecycle is followed:

1. New
2. Triaged
3. Assigned
4. In Progress
5. Fixed
6. Retesting
7. Closed

If a defect fails retesting, it is reopened and returned
to the development stage.

---

## 8. Defect Metrics

| Metric | Current Value |
|---|---|
| Total registered defects | 3 |
| Resolved for tested scenarios | 3 |
| Open registered defects | 0 |
| Critical defects identified | 0 |
| High severity defects | 1 |
| Medium severity defects | 1 |
| Low severity defects | 1 |
| Registered defect resolution rate | 100% |
| Open technical backlog items | 9 |

The defect resolution rate applies only to the three
registered defects and their tested scenarios.

It does not indicate that the application is defect-free
or production-ready.

---

## 9. Lessons Learned

- Data ingestion requires structural and business validation.
- Visualization granularity should reflect business requirements.
- Application state must remain synchronized with the user interface.
- AI-generated reports must remain consistent with analytical scope.
- Defect resolution should include corrective and preventive actions.
- Regression testing is necessary after every significant change.
- AI quality evaluation requires more than traditional functional testing.
- Known limitations should be documented transparently.

---

## 10. Document Control

| Attribute | Details |
|---|---|
| Project | BizInsight AI |
| Document | Defect Log |
| Version | 1.0 |
| Author | Prabhat Singh |
| Development Stage | MVP |
| Last Updated | Day 4 |
| Document Status | Active |
