"""
WebLens Database Models & Session Management.
Uses SQLAlchemy ORM with SQLite for session-scoped storage.
"""
from datetime import datetime
from sqlalchemy import create_engine, Column, String, Text, DateTime, Float, Integer, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.config import DATABASE_URL

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class AnalysisRecord(Base):
    """Stores complete analysis results for a URL within a user session."""
    __tablename__ = "analysis_records"

    id = Column(String, primary_key=True, index=True)
    session_id = Column(String, index=True, nullable=False)
    url = Column(String, nullable=False)
    domain = Column(String, nullable=False)
    analyzed_at = Column(DateTime, default=datetime.utcnow)
    status = Column(String, default="pending")  # pending, completed, failed
    error_message = Column(Text, nullable=True)

    # Raw metadata
    page_title = Column(String, nullable=True)
    meta_description = Column(Text, nullable=True)
    status_code = Column(Integer, nullable=True)
    response_time_ms = Column(Float, nullable=True)
    content_length = Column(Integer, nullable=True)
    content_type = Column(String, nullable=True)

    # Analytics results stored as JSON blobs
    content_intelligence = Column(JSON, nullable=True)
    sentiment_analysis = Column(JSON, nullable=True)
    topic_modeling = Column(JSON, nullable=True)
    structural_quality = Column(JSON, nullable=True)
    engagement_proxies = Column(JSON, nullable=True)
    backend_exposure = Column(JSON, nullable=True)
    domain_classification = Column(JSON, nullable=True)
    seo_analysis = Column(JSON, nullable=True)
    technology_stack = Column(JSON, nullable=True)
    performance_metrics = Column(JSON, nullable=True)
    social_signals = Column(JSON, nullable=True)
    security_analysis = Column(JSON, nullable=True)
    accessibility_hints = Column(JSON, nullable=True)
    content_patterns = Column(JSON, nullable=True)


# Create all tables
Base.metadata.create_all(bind=engine)


def get_db():
    """Dependency injection for database sessions."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
