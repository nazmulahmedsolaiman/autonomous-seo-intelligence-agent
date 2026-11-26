from typing import List, Literal
from pydantic import BaseModel, Field


class SEOAuditRequest(BaseModel):
    domain: str = Field(..., examples=["example.com"])
    target_keywords: List[str] = Field(
        default_factory=lambda: ["agentic ai platform", "buy ai workflow tool", "how to build langgraph agent"]
    )
    has_meta_description: bool = True
    has_canonical_tag: bool = True
    lcp_seconds: float = Field(2.1, ge=0.0)
    organic_bounce_rate: float = Field(48.0, ge=0.0, le=100.0)


class PageAuditIssue(BaseModel):
    check_name: str
    severity: Literal["High", "Medium", "Low"]
    recommendation: str


class KeywordCluster(BaseModel):
    intent: Literal["Informational", "Commercial", "Transactional"]
    keywords: List[str]


class SEOIntelligenceReport(BaseModel):
    domain: str
    health_score: int
    issues: List[PageAuditIssue]
    keyword_clusters: List[KeywordCluster]
    summary: str
