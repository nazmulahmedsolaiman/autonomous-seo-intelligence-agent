from src.agents import run_seo_intelligence_pipeline
from src.models import SEOAuditRequest


def test_healthy_domain():
    req = SEOAuditRequest(
        domain="example.com",
        has_meta_description=True,
        has_canonical_tag=True,
        lcp_seconds=1.8,
        organic_bounce_rate=42.0,
    )
    report = run_seo_intelligence_pipeline(req)
    assert report.health_score == 100
    assert len(report.issues) == 0


def test_issues_and_clustering():
    req = SEOAuditRequest(
        domain="example.com",
        target_keywords=["how to build ai agent", "buy ai tool", "langgraph framework"],
        has_meta_description=False,
        has_canonical_tag=False,
        lcp_seconds=3.4,
        organic_bounce_rate=72.0,
    )
    report = run_seo_intelligence_pipeline(req)
    assert report.health_score < 50
    assert len(report.issues) == 4
    assert len(report.keyword_clusters) == 3
