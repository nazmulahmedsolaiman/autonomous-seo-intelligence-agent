from fastapi import FastAPI
from src.agents import run_seo_intelligence_pipeline
from src.config import settings
from src.models import SEOAuditRequest, SEOIntelligenceReport

app = FastAPI(
    title="Autonomous Growth & SEO Intelligence Agent",
    version="1.0.0",
    description="AutoGen + Playwright + GA4 multi-agent SEO intelligence API",
)


@app.get("/health")
def health_check():
    return {"status": "ok", "service": settings.app_name}


@app.post("/api/v1/seo-audit", response_model=SEOIntelligenceReport)
def run_seo_audit(req: SEOAuditRequest):
    return run_seo_intelligence_pipeline(req)
