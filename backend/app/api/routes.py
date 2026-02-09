"""
WebLens API Routes - All REST endpoints for the analytics platform.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
import json

from app.models.database import get_db, AnalysisRecord
from app.models.schemas import (
    AnalyzeRequest,
    AnalysisResponse,
    SessionHistoryResponse,
    HealthResponse,
)
from app.services.analytics_engine import AnalyticsEngine

router = APIRouter()
engine = AnalyticsEngine()
_start_time = datetime.utcnow()


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    uptime = str(datetime.utcnow() - _start_time)
    return HealthResponse(status="ok", version="1.0.0", uptime=uptime)


@router.post("/analyze", response_model=AnalysisResponse)
async def analyze_url(request: AnalyzeRequest, db: Session = Depends(get_db)):
    """
    Analyze a public website URL and return comprehensive analytics.
    This is the primary endpoint of the platform.
    """
    try:
        # Run the analytics pipeline
        result = engine.analyze_url(request.url, request.session_id)

        # Store in database
        record = AnalysisRecord(
            id=result["id"],
            session_id=result["session_id"],
            url=result["url"],
            domain=result["domain"],
            analyzed_at=datetime.fromisoformat(result["analyzed_at"]),
            status=result["status"],
            page_title=result.get("page_title", ""),
            meta_description=result.get("meta_description", ""),
            status_code=result.get("status_code", 0),
            response_time_ms=result.get("response_time_ms", 0),
            content_intelligence=result.get("content_intelligence"),
            sentiment_analysis=result.get("sentiment_analysis"),
            topic_modeling=result.get("topic_modeling"),
            structural_quality=result.get("structural_quality"),
            engagement_proxies=result.get("engagement_proxies"),
            backend_exposure=result.get("backend_exposure"),
            domain_classification=result.get("domain_classification"),
            seo_analysis=result.get("seo_analysis"),
            technology_stack=result.get("technology_stack"),
            performance_metrics=result.get("performance_metrics"),
            security_analysis=result.get("security_analysis"),
            accessibility_hints=result.get("accessibility_hints"),
            content_patterns=result.get("content_patterns"),
        )

        db.add(record)
        db.commit()

        return AnalysisResponse(**result)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {str(e)[:200]}"
        )


@router.get("/history/{session_id}", response_model=SessionHistoryResponse)
async def get_session_history(session_id: str, db: Session = Depends(get_db)):
    """Retrieve all analyses for a session."""
    records = (
        db.query(AnalysisRecord)
        .filter(AnalysisRecord.session_id == session_id)
        .order_by(AnalysisRecord.analyzed_at.desc())
        .limit(50)
        .all()
    )

    analyses = []
    for r in records:
        analyses.append(AnalysisResponse(
            id=r.id,
            session_id=r.session_id,
            url=r.url,
            domain=r.domain,
            analyzed_at=r.analyzed_at.isoformat() if r.analyzed_at else "",
            status=r.status or "unknown",
            page_title=r.page_title or "",
            meta_description=r.meta_description or "",
            status_code=r.status_code or 0,
            response_time_ms=r.response_time_ms or 0,
            content_intelligence=r.content_intelligence or {},
            sentiment_analysis=r.sentiment_analysis or {},
            topic_modeling=r.topic_modeling or {},
            structural_quality=r.structural_quality or {},
            engagement_proxies=r.engagement_proxies or {},
            backend_exposure=r.backend_exposure or {},
            domain_classification=r.domain_classification or {},
            seo_analysis=r.seo_analysis or {},
            technology_stack=r.technology_stack or {},
            performance_metrics=r.performance_metrics or {},
            security_analysis=r.security_analysis or {},
            accessibility_hints=r.accessibility_hints or {},
            content_patterns=r.content_patterns or {},
            social_signals=r.social_signals if hasattr(r, 'social_signals') and r.social_signals else {},
        ))

    return SessionHistoryResponse(
        session_id=session_id,
        analyses=analyses,
        total_count=len(analyses),
    )


@router.get("/analysis/{analysis_id}", response_model=AnalysisResponse)
async def get_analysis(analysis_id: str, db: Session = Depends(get_db)):
    """Retrieve a specific analysis by ID."""
    record = db.query(AnalysisRecord).filter(AnalysisRecord.id == analysis_id).first()

    if not record:
        raise HTTPException(status_code=404, detail="Analysis not found")

    return AnalysisResponse(
        id=record.id,
        session_id=record.session_id,
        url=record.url,
        domain=record.domain,
        analyzed_at=record.analyzed_at.isoformat() if record.analyzed_at else "",
        status=record.status or "unknown",
        page_title=record.page_title or "",
        meta_description=record.meta_description or "",
        status_code=record.status_code or 0,
        response_time_ms=record.response_time_ms or 0,
        content_intelligence=record.content_intelligence or {},
        sentiment_analysis=record.sentiment_analysis or {},
        topic_modeling=record.topic_modeling or {},
        structural_quality=record.structural_quality or {},
        engagement_proxies=record.engagement_proxies or {},
        backend_exposure=record.backend_exposure or {},
        domain_classification=record.domain_classification or {},
        seo_analysis=record.seo_analysis or {},
        technology_stack=record.technology_stack or {},
        performance_metrics=record.performance_metrics or {},
        security_analysis=record.security_analysis or {},
        accessibility_hints=record.accessibility_hints or {},
        content_patterns=record.content_patterns or {},
        social_signals={},
    )
