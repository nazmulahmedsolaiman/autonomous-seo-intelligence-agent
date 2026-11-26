# Autonomous Growth & SEO Intelligence Agent

[![Python 3.11+](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![AutoGen](https://img.shields.io/badge/AutoGen-Multi--Agent-0078D4?style=flat-square)](https://microsoft.github.io/autogen/)
[![Playwright](https://img.shields.io/badge/Playwright-Browser%20Audit-2EAD33?style=flat-square)](https://playwright.dev/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)

A multi-agent **Autonomous Growth & SEO Intelligence Agent** built with **AutoGen**, **Playwright**, **Google Analytics (GA4) API** integration patterns, and **FastAPI**. It automates technical site health audits, semantic keyword clustering, and executive organic growth reporting.

---

## Architecture

```mermaid
flowchart LR
    A[Target Domain / FastAPI] --> B[Technical Crawler Agent - Playwright]
    B --> C[Keyword Clustering Agent]
    A --> D[(GA4 Organic Metrics)]
    C --> E[Growth Reporter Agent - AutoGen]
    D --> E
    E --> F[Actionable SEO & Growth Report]
```

## Key Features

- **Technical Site Health Auditing:** Detects missing meta descriptions, broken canonicals, slow LCP pages, and indexability gaps.
- **Intent-Based Keyword Clustering:** Groups target keywords into informational, commercial, and transactional clusters.
- **GA4 Organic Performance Synthesis:** Combines crawl diagnostics with organic traffic/bounce-rate signals for prioritized fixes.
- **Containerized & CI-Ready:** FastAPI `/docs`, Docker Compose, and GitHub Actions CI.

## Project Structure

```text
autonomous-seo-intelligence-agent/
├── .github/workflows/ci.yml   # Automated pytest CI
├── src/
│   ├── __init__.py
│   ├── config.py              # App & GA4 settings
│   ├── models.py              # Pydantic SEO & clustering schemas
│   ├── agents.py              # Multi-agent crawler, clusterer & reporter
│   └── main.py                # FastAPI entrypoint
├── tests/
│   └── test_seo_agent.py      # Unit tests for SEO & clustering agents
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── LICENSE
└── requirements.txt
```

## Quickstart

### 1. Local Setup
```bash
git clone https://github.com/nazmulahmedsolaiman/autonomous-seo-intelligence-agent.git
cd autonomous-seo-intelligence-agent
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn src.main:app --reload
```

### 2. Docker Compose
```bash
docker compose up --build
```
Open Swagger UI at `http://localhost:8000/docs`.

## Running Tests
```bash
python -m pytest -v
```
