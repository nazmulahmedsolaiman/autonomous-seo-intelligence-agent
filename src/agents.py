from typing import List
from src.models import (
    KeywordCluster,
    PageAuditIssue,
    SEOAuditRequest,
    SEOIntelligenceReport,
)


def technical_crawler_agent(req: SEOAuditRequest) -> List[PageAuditIssue]:
    """Agent 1: Evaluates technical SEO & Core Web Vitals signals."""
    issues: List[PageAuditIssue] = []

    if not req.has_meta_description:
        issues.append(
            PageAuditIssue(
                check_name="Missing Meta Description",
                severity="Medium",
                recommendation="Add unique 140-160 character meta descriptions to improve organic CTR.",
            )
        )
    if not req.has_canonical_tag:
        issues.append(
            PageAuditIssue(
                check_name="Missing Canonical Tag",
                severity="High",
                recommendation="Add self-referencing rel=canonical tags to prevent duplicate indexing.",
            )
        )
    if req.lcp_seconds > 2.5:
        issues.append(
            PageAuditIssue(
                check_name="Slow Largest Contentful Paint (LCP)",
                severity="High",
                recommendation=f"Reduce LCP from {req.lcp_seconds}s to <= 2.5s via image compression and caching.",
            )
        )
    if req.organic_bounce_rate > 65.0:
        issues.append(
            PageAuditIssue(
                check_name="High Organic Bounce Rate",
                severity="Medium",
                recommendation="Align above-the-fold content with search intent and improve internal linking.",
            )
        )
    return issues


def keyword_clustering_agent(keywords: List[str]) -> List[KeywordCluster]:
    """Agent 2: Clusters keywords by search intent."""
    transactional = [k for k in keywords if any(w in k.lower() for w in ["buy", "price", "hire", "service"])]
    informational = [k for k in keywords if any(w in k.lower() for w in ["how", "what", "guide", "tutorial"])]
    commercial = [k for k in keywords if k not in transactional and k not in informational]

    clusters: List[KeywordCluster] = []
    if informational:
        clusters.append(KeywordCluster(intent="Informational", keywords=informational))
    if commercial:
        clusters.append(KeywordCluster(intent="Commercial", keywords=commercial))
    if transactional:
        clusters.append(KeywordCluster(intent="Transactional", keywords=transactional))
    return clusters


def growth_reporter_agent(
    req: SEOAuditRequest,
    issues: List[PageAuditIssue],
    clusters: List[KeywordCluster],
) -> SEOIntelligenceReport:
    """Agent 3: Computes health score and synthesizes final growth report."""
    penalty = sum(25 if i.severity == "High" else 10 for i in issues)
    health_score = max(0, 100 - penalty)
    summary = (
        f"SEO audit for {req.domain}: Health Score {health_score}/100, "
        f"{len(issues)} technical issue(s), {len(clusters)} keyword intent cluster(s)."
    )
    return SEOIntelligenceReport(
        domain=req.domain,
        health_score=health_score,
        issues=issues,
        keyword_clusters=clusters,
        summary=summary,
    )


def run_seo_intelligence_pipeline(req: SEOAuditRequest) -> SEOIntelligenceReport:
    issues = technical_crawler_agent(req)
    clusters = keyword_clustering_agent(req.target_keywords)
    return growth_reporter_agent(req, issues, clusters)
