"""
WebLens Pydantic Schemas - Strong typing and validation for all API contracts.
"""
from __future__ import annotations
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field, HttpUrl, validator
from datetime import datetime
import re


# ─── Request Schemas ───────────────────────────────────────────────────────────

class AnalyzeRequest(BaseModel):
    """Request schema for URL analysis."""
    url: str = Field(..., description="Public website URL to analyze")
    session_id: str = Field(..., description="Client-generated session UUID")

    @validator("url")
    def validate_url(cls, v):
        """Ensure URL is well-formed and uses http/https."""
        v = v.strip()
        if not v.startswith(("http://", "https://")):
            v = "https://" + v
        pattern = re.compile(
            r'^https?://'
            r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,63}\.?|'
            r'localhost|'
            r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'
            r'(?::\d+)?'
            r'(?:/?|[/?]\S+)$', re.IGNORECASE
        )
        if not pattern.match(v):
            raise ValueError("Invalid URL format")
        return v


class SessionHistoryRequest(BaseModel):
    """Request schema for session history lookup."""
    session_id: str


# ─── Content Intelligence ──────────────────────────────────────────────────────

class ContentIntelligence(BaseModel):
    word_count: int = 0
    sentence_count: int = 0
    paragraph_count: int = 0
    avg_sentence_length: float = 0.0
    avg_word_length: float = 0.0
    vocabulary_richness: float = 0.0
    reading_difficulty: str = "Unknown"
    flesch_reading_ease: float = 0.0
    flesch_kincaid_grade: float = 0.0
    gunning_fog_index: float = 0.0
    estimated_reading_time_min: float = 0.0
    seo_depth_score: float = 0.0
    content_quality_score: float = 0.0
    language_detected: str = "Unknown"
    top_words: List[Dict[str, Any]] = []
    content_summary: str = ""
    insight: str = ""


# ─── Sentiment Analysis ───────────────────────────────────────────────────────

class SentimentAnalysis(BaseModel):
    polarity: float = 0.0
    subjectivity: float = 0.0
    sentiment_label: str = "Neutral"
    confidence: float = 0.0
    emotional_tone: str = "Neutral"
    business_interpretation: str = ""
    trust_signal: str = "Neutral"
    persuasion_level: str = "Low"
    sentiment_distribution: Dict[str, float] = {}
    key_phrases: List[Dict[str, Any]] = []
    insight: str = ""


# ─── Topic Modeling ────────────────────────────────────────────────────────────

class TopicCluster(BaseModel):
    topic_id: int = 0
    label: str = ""
    keywords: List[str] = []
    weight: float = 0.0
    coherence: float = 0.0


class TopicModeling(BaseModel):
    topics: List[TopicCluster] = []
    dominant_topic: str = "Unknown"
    content_focus: str = "General"
    topic_diversity: float = 0.0
    keyword_cloud: List[Dict[str, Any]] = []
    insight: str = ""


# ─── Structural Quality ───────────────────────────────────────────────────────

class StructuralQuality(BaseModel):
    heading_hierarchy: Dict[str, int] = {}
    has_proper_h1: bool = False
    heading_count: int = 0
    structure_score: float = 0.0
    nav_elements: int = 0
    form_count: int = 0
    table_count: int = 0
    list_count: int = 0
    semantic_elements: Dict[str, int] = {}
    content_sections: int = 0
    organization_signal: str = "Poor"
    dom_depth: int = 0
    html_validity_hints: List[str] = []
    insight: str = ""


# ─── Engagement Proxies ───────────────────────────────────────────────────────

class EngagementProxies(BaseModel):
    total_links: int = 0
    internal_links: int = 0
    external_links: int = 0
    link_density: float = 0.0
    image_count: int = 0
    video_count: int = 0
    audio_count: int = 0
    media_to_text_ratio: float = 0.0
    interactive_elements: int = 0
    cta_count: int = 0
    social_links: List[str] = []
    engagement_score: float = 0.0
    media_optimization: Dict[str, Any] = {}
    insight: str = ""


# ─── Backend Exposure ─────────────────────────────────────────────────────────

class BackendExposure(BaseModel):
    embedded_json: List[Dict[str, Any]] = []
    api_references: List[Dict[str, Any]] = []
    graphql_hints: List[str] = []
    robots_txt: Optional[Dict[str, Any]] = None
    sitemap_info: Optional[Dict[str, Any]] = None
    http_headers: Dict[str, str] = {}
    security_headers: Dict[str, Any] = {}
    server_info: str = "Unknown"
    cdn_detected: str = "Unknown"
    infrastructure_signals: List[str] = []
    cookies_analysis: List[Dict[str, Any]] = []
    exposed_endpoints: List[str] = []
    insight: str = ""


# ─── Domain Classification ────────────────────────────────────────────────────

class DomainClassification(BaseModel):
    primary_type: str = "Unknown"
    confidence: float = 0.0
    secondary_types: List[str] = []
    signals: List[str] = []
    industry_hints: List[str] = []
    monetization_model: str = "Unknown"
    target_audience: str = "General"
    insight: str = ""


# ─── SEO Analysis ─────────────────────────────────────────────────────────────

class SEOAnalysis(BaseModel):
    title_tag: str = ""
    title_length: int = 0
    title_score: float = 0.0
    meta_description: str = ""
    meta_description_length: int = 0
    meta_keywords: List[str] = []
    canonical_url: str = ""
    og_tags: Dict[str, str] = {}
    twitter_cards: Dict[str, str] = {}
    structured_data: List[Dict[str, Any]] = []
    h1_tags: List[str] = []
    img_alt_coverage: float = 0.0
    internal_link_score: float = 0.0
    url_structure_score: float = 0.0
    mobile_hints: Dict[str, Any] = {}
    overall_seo_score: float = 0.0
    recommendations: List[str] = []
    insight: str = ""


# ─── Technology Stack ──────────────────────────────────────────────────────────

class TechnologyStack(BaseModel):
    frameworks: List[str] = []
    cms: str = "Unknown"
    javascript_libraries: List[str] = []
    css_frameworks: List[str] = []
    analytics_tools: List[str] = []
    advertising: List[str] = []
    hosting_hints: List[str] = []
    cdn: str = "Unknown"
    server_technology: str = "Unknown"
    programming_language_hints: List[str] = []
    tag_managers: List[str] = []
    payment_processors: List[str] = []
    detected_technologies: List[Dict[str, Any]] = []
    insight: str = ""


# ─── Performance Metrics ──────────────────────────────────────────────────────

class PerformanceMetrics(BaseModel):
    response_time_ms: float = 0.0
    page_size_bytes: int = 0
    page_size_human: str = "0 KB"
    compression_enabled: bool = False
    compression_type: str = "None"
    resource_counts: Dict[str, int] = {}
    estimated_load_time: str = "Unknown"
    optimization_score: float = 0.0
    caching_headers: Dict[str, str] = {}
    render_blocking_resources: int = 0
    inline_styles: int = 0
    inline_scripts: int = 0
    recommendations: List[str] = []
    insight: str = ""


# ─── Security Analysis ────────────────────────────────────────────────────────

class SecurityAnalysis(BaseModel):
    https: bool = False
    hsts: bool = False
    content_security_policy: bool = False
    x_frame_options: bool = False
    x_content_type_options: bool = False
    referrer_policy: str = "Not Set"
    permissions_policy: bool = False
    security_score: float = 0.0
    vulnerabilities: List[str] = []
    recommendations: List[str] = []
    insight: str = ""


# ─── Accessibility Hints ──────────────────────────────────────────────────────

class AccessibilityHints(BaseModel):
    has_lang_attribute: bool = False
    images_with_alt: int = 0
    images_without_alt: int = 0
    form_labels: int = 0
    aria_landmarks: int = 0
    skip_navigation: bool = False
    color_contrast_hints: List[str] = []
    accessibility_score: float = 0.0
    recommendations: List[str] = []
    insight: str = ""


# ─── Content Patterns ─────────────────────────────────────────────────────────

class ContentPatterns(BaseModel):
    content_freshness: str = "Unknown"
    update_frequency_hints: str = "Unknown"
    content_categories: List[str] = []
    popular_content_signals: List[Dict[str, Any]] = []
    content_length_category: str = "Unknown"
    multimedia_strategy: str = "Unknown"
    content_monetization: List[str] = []
    insight: str = ""


# ─── Social Signals ───────────────────────────────────────────────────────────

class SocialSignals(BaseModel):
    social_platforms: List[Dict[str, str]] = []
    share_buttons: bool = False
    open_graph_complete: bool = False
    twitter_card_complete: bool = False
    social_proof_elements: List[str] = []
    community_signals: List[str] = []
    insight: str = ""


# ─── Complete Analysis Response ────────────────────────────────────────────────

class AnalysisResponse(BaseModel):
    id: str
    session_id: str
    url: str
    domain: str
    analyzed_at: str
    status: str
    page_title: str = ""
    meta_description: str = ""
    status_code: int = 0
    response_time_ms: float = 0.0
    favicon_url: str = ""

    content_intelligence: ContentIntelligence = ContentIntelligence()
    sentiment_analysis: SentimentAnalysis = SentimentAnalysis()
    topic_modeling: TopicModeling = TopicModeling()
    structural_quality: StructuralQuality = StructuralQuality()
    engagement_proxies: EngagementProxies = EngagementProxies()
    backend_exposure: BackendExposure = BackendExposure()
    domain_classification: DomainClassification = DomainClassification()
    seo_analysis: SEOAnalysis = SEOAnalysis()
    technology_stack: TechnologyStack = TechnologyStack()
    performance_metrics: PerformanceMetrics = PerformanceMetrics()
    security_analysis: SecurityAnalysis = SecurityAnalysis()
    accessibility_hints: AccessibilityHints = AccessibilityHints()
    content_patterns: ContentPatterns = ContentPatterns()
    social_signals: SocialSignals = SocialSignals()

    overall_score: float = 0.0
    grade: str = "N/A"
    executive_summary: str = ""

    class Config:
        from_attributes = True


class SessionHistoryResponse(BaseModel):
    session_id: str
    analyses: List[AnalysisResponse] = []
    total_count: int = 0


class HealthResponse(BaseModel):
    status: str = "ok"
    version: str = "1.0.0"
    uptime: str = ""
