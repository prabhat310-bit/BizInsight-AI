
# BizInsight AI

### AI-Powered Business Analytics & Decision Support Platform

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Application-red)
![AI](https://img.shields.io/badge/AI-Google%20Gemini-blueviolet)
![Tests](https://img.shields.io/badge/Tests-62%20Passed-brightgreen)
![UAT](https://img.shields.io/badge/UAT-20%2F20%20Passed-brightgreen)
![Release](https://img.shields.io/badge/Release-MVP%20v1.0-blue)

## 1. Product Overview

BizInsight AI is an AI-powered business intelligence
and decision-support application designed for retail
and e-commerce business managers and analysts.

The platform transforms raw transactional datasets
into interactive dashboards, verified business KPIs,
AI-generated insights, business risks and actionable
recommendations.

It combines deterministic analytics with generative
AI to support reliable data-driven decision-making.

## 2. Business Problem

Business teams frequently depend on manual Excel
reporting, repetitive data cleaning and time-consuming
analysis to understand business performance.

Key challenges include:

- Inconsistent dataset structures
- Manual data preparation and validation
- Repetitive KPI calculations
- Fragmented business reporting
- Difficulty identifying actionable insights
- Unsupported claims from generic AI tools

## 3. Proposed Solution

BizInsight AI provides an integrated workflow:

1. Upload business datasets.
2. Automatically identify relevant business fields.
3. Validate data quality.
4. Calculate verified business KPIs.
5. Explore interactive dashboards and filters.
6. Generate grounded AI business insights.
7. Review and export structured AI reports.

The application is designed to reduce repetitive
analytical effort. Actual productivity improvement
has not yet been measured.

## 4. Key Product Features

### Data Management

- CSV and XLSX ingestion
- Dataset preview and profiling
- Dynamic column mapping
- Mandatory and optional field validation
- Missing value and duplicate detection
- Data quality reporting

### Business Analytics

- Total revenue
- Total profit
- Profit margin
- Total orders
- Average order value
- Units sold
- Adaptive revenue trend visualization
- Regional and category performance
- Product performance analysis
- Interactive analytical filters

### AI-Powered Insights

- Executive business summaries
- Evidence-based observations
- Business risk identification
- Prioritized recommendations
- Analytical limitations
- Filter-aware AI generation
- Structured JSON report export
- AI generation metadata

### Reliability and Quality

- Deterministic KPI calculations
- Structured AI context
- Pydantic response validation
- API exception and retry handling
- Stale report invalidation
- Automated regression testing
- Claim-level AI evaluation

## 5. Solution Architecture

```mermaid
flowchart TD
    A[Business User] --> B[Streamlit UI]
    B --> C[CSV and XLSX Ingestion]
    C --> D[Dataset Profiling]
    D --> E[Dynamic Column Mapping]
    E --> F[Data Quality Validation]
    F --> G[Deterministic Analytics Engine]
    G --> H[Interactive BI Dashboard]
    G --> I[Structured Context Builder]
    I --> J[Prompt Construction]
    J --> K[Gemini API]
    K --> L[Pydantic Response Validation]
    L --> M[AI Insights and Recommendations]
    M --> N[JSON Report Export]
```

The analytics engine is responsible for numerical
calculations. The AI layer interprets verified
analytical context rather than independently
calculating business metrics.

## 6. Technology Stack

| Layer | Technology |
|---|---|
| Programming language | Python 3.12 |
| Application interface | Streamlit |
| Data processing | Pandas, NumPy |
| Visualization | Plotly |
| AI integration | Google GenAI SDK |
| Response validation | Pydantic |
| Configuration | python-dotenv |
| Excel ingestion | openpyxl |
| Automated testing | Pytest |
| Version control | Git |
| Wireframing | Figma |

## 7. Product Quality and Evaluation

| Metric | Result |
|---|---|
| Automated regression tests | 62/62 passed |
| Internal UAT scenarios | 20/20 passed |
| Critical UAT scenarios | 17/17 passed |
| KPI benchmark checks | 63/63 passed |
| AI factual accuracy | 96.99% |
| Evaluated factual claims | 166 |
| AI schema compliance | 100% |
| Average AI evaluation latency | 7.11 seconds |
| Defined prompt injection scenarios | 2/2 passed |
| Product acceptance criteria | 9/10 met |

AI factual accuracy was measured through an
AI-assisted claim-level review of eight recorded
evaluation reports.

161 claims were supported, five were unsupported,
and no evaluated claims were classified as incorrect.

These results apply to the defined evaluation sample.

## 8. Performance Benchmarks

| Dataset Size | Median Processing Time |
|---|---:|
| 1,000 records | 0.1195 seconds |
| 10,000 records | 0.2342 seconds |
| 50,000 records | 0.7168 seconds |

The benchmark includes local data ingestion,
profiling, mapping, validation, analytics and
AI context generation.

AI API latency, browser rendering, network transfer
and concurrent production workloads are excluded.

## 9. Project Structure

```text
BizInsight-AI/
├── app.py
├── config.py
├── services/
│   ├── data_loader.py
│   ├── column_mapper.py
│   ├── data_validator.py
│   ├── analytics_engine.py
│   ├── dashboard.py
│   ├── context_builder.py
│   ├── ai_engine.py
│   ├── ai_schemas.py
│   └── ai_dashboard.py
├── utils/
│   └── prompts.py
├── tests/
│   ├── conftest.py
│   ├── test_column_mapper.py
│   ├── test_validation.py
│   ├── test_analytics_engine.py
│   ├── test_context_builder.py
│   ├── test_ai_schemas.py
│   ├── test_prompts.py
│   ├── test_ai_engine.py
│   └── manual/
├── scripts/
│   ├── generate_benchmark_data.py
│   ├── benchmark_pipeline.py
│   └── evaluate_ai.py
├── data/
├── docs/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 10. Installation and Setup

### Prerequisites

- Python 3.12
- Git
- Gemini API key for AI functionality

### Clone the Repository

```bash
git clone https://github.com/prabhat310-bit/BizInsight-AI.git
cd BizInsight-AI
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a local `.env` file using `.env.example`
as a reference.

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-2.5-flash
```

Never commit actual API credentials.

Ensure conflicting GOOGLE_API_KEY environment
variables are not present when running the
application.

### Run the Application

```bash
streamlit run app.py
```

## 11. Running Automated Tests

```bash
python -m pytest tests/ -v -p no:cacheprovider
```

The automated suite covers:

- Column mapping
- Data validation
- KPI calculations
- Analytical filtering
- AI context generation
- Response schemas
- Prompt construction
- AI exception handling

## 12. Running Performance Benchmarks

```bash
python -m scripts.generate_benchmark_data
python -m scripts.benchmark_pipeline
```

To execute the live AI evaluation:

```bash
python -m scripts.evaluate_ai
```

Live evaluation requires valid API credentials
and may consume API quota.

## 13. Business Analysis and Product Management

This project was developed using an end-to-end
product development lifecycle.

My responsibilities included:

- Business problem identification
- Product vision and scope definition
- Functional and non-functional requirements
- User stories and acceptance criteria
- MVP prioritization
- Figma wireframing
- KPI definition and business rules
- Solution architecture design
- Data quality requirements
- AI prompt and context engineering
- AI quality evaluation
- Defect identification and triage
- Requirements traceability
- User acceptance testing
- Risk management
- Release readiness assessment

## 14. Project Documentation

| Document | Purpose |
|---|---|
| [KPI Dictionary](docs/kpi_dictionary.md) | KPI definitions and calculation rules |
| [AI Requirements](docs/ai_requirements.md) | AI functional and quality requirements |
| [Quality Evaluation Plan](docs/quality_evaluation_plan.md) | Product acceptance framework |
| [Performance Evaluation](docs/performance_evaluation.md) | Analytical pipeline benchmarks |
| [AI Evaluation](docs/ai_evaluation.md) | AI quality and security assessment |
| [Claim Register](docs/ai_claim_register.csv) | Claim-level verification |
| [AI Accuracy Assessment](docs/ai_accuracy_assessment.md) | Factual accuracy evaluation |
| [Defect Log](docs/defect_log.md) | Defects and technical improvements |
| [RTM](docs/requirements_traceability_matrix.md) | Requirements and test traceability |
| [Risk Register](docs/risk_register.md) | Project risk management |
| [UAT Results](docs/uat_results.md) | Internal acceptance testing |
| [Product Case Study](docs/product_case_study.md) | Business problem and product outcomes |


## Application Screenshots

### Data Management

![Data Manager](docs/screenshots/01_data_manager.png)

### Data Quality Validation

![Data Validation](docs/screenshots/02_data_validation.png)

### Business Analytics Dashboard

![Analytics Dashboard](docs/screenshots/03_dashboard.png)

### Filtered Business Analysis

![Filtered Dashboard](docs/screenshots/04_filtered_dashboard.png)

### AI-Powered Business Insights

![AI Insights](docs/screenshots/05_ai_insights.png)

### Automated Test Results

![Test Results](docs/screenshots/06_test_results.png)


## 15. Known Limitations

- AI-generated insights require human review.
- Factual accuracy is based on a limited evaluation.
- Two evaluated scenarios scored below 95% individually.
- Prompt injection testing is limited in scope.
- Manual productivity improvement has not been measured.
- Requested and reported model identifiers differ.
- Legacy XLS files are not currently supported.
- Production scalability and security are not established.
- Independent customer acceptance has not been performed.

## 16. Product Roadmap

Potential future enhancements:

- Natural-language data Q&A
- Predictive analytics and forecasting
- Additional business domain support
- Automated factual claim verification
- Enhanced adversarial input detection
- PDF and Excel report exports
- User authentication
- Cloud deployment
- Scheduled business reporting
- Production AI observability

## 17. Release Status

MVP v1.0 — Conditional Go

The project has completed internal functional
acceptance testing and is approved by the project
owner for a controlled portfolio demonstration,
subject to documented release conditions.

It is not an enterprise production-ready product.

## 18. Author

Prabhat Singh

Business Analyst | AI Product Management |
Product Analytics | Project Coordination

Developed as an end-to-end portfolio project
demonstrating business analysis, product management,
analytical engineering, AI integration and
software delivery practices.

## Copyright and Usage

Copyright © 2026 Prabhat Singh. All rights reserved.

BizInsight AI is an independent portfolio project
developed to demonstrate Business Analysis,
AI Product Management, Business Analytics,
and Project Coordination capabilities.

This repository is publicly available for portfolio
review, educational reference, and professional
evaluation.

No permission is granted to reuse, modify,
redistribute, or commercially exploit the original
source code or documentation without prior
written consent from the author, except as permitted
by applicable law or GitHub's Terms of Service.

Third-party datasets and dependencies remain
subject to their respective licenses.

