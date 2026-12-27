
from typing import Literal

from pydantic import BaseModel, Field


Priority = Literal["High", "Medium", "Low"]


class BusinessInsight(BaseModel):

    title: str = Field(
        description="Concise title of the insight"
    )

    observation: str = Field(
        description="Explanation of the finding"
    )

    evidence: str = Field(
        description="Supporting business metrics"
    )

    business_impact: str = Field(
        description="Potential business implications"
    )


class BusinessRisk(BaseModel):

    title: str = Field(
        description="Concise title of the risk"
    )

    description: str = Field(
        description="Explanation of the potential risk"
    )

    evidence: str = Field(
        description="Supporting business metrics"
    )

    severity: Priority = Field(
        description="Risk severity"
    )


class BusinessRecommendation(BaseModel):

    title: str = Field(
        description="Concise recommendation title"
    )

    action: str = Field(
        description="Specific recommended action"
    )

    rationale: str = Field(
        description="Evidence-based business rationale"
    )

    expected_impact: str = Field(
        description="Potential benefit, not a guarantee"
    )

    priority: Priority = Field(
        description="Recommended action priority"
    )


class AIInsightReport(BaseModel):

    executive_summary: str = Field(
        description="Concise business performance summary"
    )

    key_insights: list[BusinessInsight] = Field(
        description="Evidence-based business insights"
    )

    risks: list[BusinessRisk] = Field(
        description="Potential business risks"
    )

    recommendations: list[BusinessRecommendation] = Field(
        description="Actionable business recommendations"
    )

    limitations: list[str] = Field(
        description="Data and analytical limitations"
    )
