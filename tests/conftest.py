
import pytest
import pandas as pd

from services.context_builder import (
    build_analytics_context,
)


@pytest.fixture
def sample_ai_dataset():
    """Provide a small validated business dataset."""

    return pd.DataFrame({
        "order_id": ["1001", "1002", "1003"],
        "order_date": pd.to_datetime([
            "2026-01-01",
            "2026-01-02",
            "2026-01-03",
        ]),
        "region": ["North", "South", "West"],
        "category": [
            "Electronics",
            "Furniture",
            "Electronics",
        ],
        "product": ["Laptop", "Chair", "Mobile"],
        "revenue": [50000, 5000, 25000],
        "profit": [8000, 1000, 4000],
        "quantity": [1, 2, 1],
    })


@pytest.fixture
def sample_ai_context(sample_ai_dataset):
    """Provide valid structured analytical context."""

    return build_analytics_context(
        sample_ai_dataset
    )


@pytest.fixture
def sample_ai_report():
    """Provide a valid simulated AI report."""

    return {
        "executive_summary": (
            "The business generated total revenue "
            "of 80000 and profit of 13000."
        ),

        "key_insights": [
            {
                "title": "Electronics contribution",
                "observation": (
                    "Electronics generated the "
                    "majority of revenue."
                ),
                "evidence": (
                    "Electronics revenue was 75000 "
                    "out of 80000 total revenue."
                ),
                "business_impact": (
                    "Revenue is concentrated in "
                    "the Electronics category."
                ),
            }
        ],

        "risks": [
            {
                "title": "Category concentration",
                "description": (
                    "Revenue is concentrated "
                    "in one category."
                ),
                "evidence": (
                    "Electronics contributed "
                    "75000 in revenue."
                ),
                "severity": "Medium",
            }
        ],

        "recommendations": [
            {
                "title": "Monitor category performance",
                "action": (
                    "Track category-level sales "
                    "over a longer period."
                ),
                "rationale": (
                    "Electronics contributes "
                    "most of the revenue."
                ),
                "expected_impact": (
                    "Improved visibility into "
                    "category concentration."
                ),
                "priority": "Medium",
            }
        ],

        "limitations": [
            "Only three records are available.",
            "Currency is unspecified.",
        ],
    }
