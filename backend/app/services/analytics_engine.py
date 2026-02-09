"""
WebLens Analytics Engine - Orchestrates all analysis modules.
This is the central pipeline that coordinates all analytics services.
"""
import uuid
import traceback
from typing import Dict, Any
from datetime import datetime
from urllib.parse import urlparse

from app.services.fetcher import WebFetcher
from app.services.content_intelligence import ContentIntelligenceService
from app.services.sentiment_analysis import SentimentAnalysisService
from app.services.topic_modeling import TopicModelingService
from app.services.structural_quality import StructuralQualityService
from app.services.engagement_proxies import EngagementProxiesService
from app.services.backend_exposure import BackendExposureService
from app.services.domain_classifier import DomainClassifierService
from app.services.technology_detector import TechnologyDetectorService
from app.services.seo_analyzer import SEOAnalysisService
from app.services.performance_analyzer import PerformanceAnalysisService
from app.services.extra_analyzers import (
    SecurityAnalysisService,
    AccessibilityAnalysisService,
    ContentPatternsService,
    SocialSignalsService,
)


class AnalyticsEngine:
    """
    Orchestrates the full analytics pipeline.
    Each module runs independently and fails gracefully.
    """

    def __init__(self):
        self.fetcher = WebFetcher()
        self.content_intel = ContentIntelligenceService()
        self.sentiment = SentimentAnalysisService()
        self.topics = TopicModelingService()
        self.structure = StructuralQualityService()
        self.engagement = EngagementProxiesService()
        self.backend = BackendExposureService()
        self.domain_class = DomainClassifierService()
        self.tech_detect = TechnologyDetectorService()
        self.seo = SEOAnalysisService()
        self.performance = PerformanceAnalysisService()
        self.security = SecurityAnalysisService()
        self.accessibility = AccessibilityAnalysisService()
        self.content_patterns = ContentPatternsService()
        self.social = SocialSignalsService()

    def analyze_url(self, url: str, session_id: str) -> Dict[str, Any]:
        """
        Execute the complete analytics pipeline for a URL.
        Returns a comprehensive analysis dictionary.
        """
        analysis_id = str(uuid.uuid4())
        domain = urlparse(url).netloc
        started_at = datetime.utcnow()

        result = {
            "id": analysis_id,
            "session_id": session_id,
            "url": url,
            "domain": domain,
            "analyzed_at": started_at.isoformat(),
            "status": "pending",
            "page_title": "",
            "meta_description": "",
            "status_code": 0,
            "response_time_ms": 0,
            "favicon_url": "",
        }

        # Step 1: Fetch the page
        fetch_result = self.fetcher.fetch_url(url)

        if fetch_result.get("error"):
            result["status"] = "failed"
            result["error_message"] = fetch_result["error"]
            result.update(self._empty_analytics())
            return result

        soup = fetch_result["soup"]
        html = fetch_result["html"]
        headers = fetch_result["headers"]
        cookies = fetch_result.get("cookies", [])

        result["status_code"] = fetch_result["status_code"]
        result["response_time_ms"] = fetch_result["response_time_ms"]

        # Extract basic metadata
        if soup:
            title_tag = soup.find("title")
            result["page_title"] = title_tag.get_text(strip=True)[:200] if title_tag else ""

            meta_desc = soup.find("meta", {"name": "description"})
            result["meta_description"] = meta_desc.get("content", "")[:300] if meta_desc else ""

            # Favicon
            icon = soup.find("link", rel=lambda x: x and "icon" in x)
            if icon and icon.get("href"):
                href = icon["href"]
                if href.startswith("//"):
                    href = "https:" + href
                elif href.startswith("/"):
                    href = f"{urlparse(url).scheme}://{domain}{href}"
                result["favicon_url"] = href

        # Extract text
        text = self.fetcher.extract_text(soup)

        # Step 2: Fetch robots.txt and sitemap
        robots_data = self._safe_execute(
            lambda: self.fetcher.check_robots_txt(url), {}
        )
        sitemap_data = self._safe_execute(
            lambda: self.fetcher.fetch_sitemap(url), {}
        )

        # Step 3: Run all analytics modules in sequence (each with error isolation)
        result["content_intelligence"] = self._safe_execute(
            lambda: self.content_intel.analyze(text, soup), {}
        )

        result["sentiment_analysis"] = self._safe_execute(
            lambda: self.sentiment.analyze(text), {}
        )

        result["topic_modeling"] = self._safe_execute(
            lambda: self.topics.analyze(text), {}
        )

        result["structural_quality"] = self._safe_execute(
            lambda: self.structure.analyze(soup, html), {}
        )

        result["engagement_proxies"] = self._safe_execute(
            lambda: self.engagement.analyze(soup, url, text), {}
        )

        result["backend_exposure"] = self._safe_execute(
            lambda: self.backend.analyze(
                soup, html, headers, url, robots_data, sitemap_data, cookies
            ), {}
        )

        result["domain_classification"] = self._safe_execute(
            lambda: self.domain_class.analyze(soup, url, text, headers), {}
        )

        result["seo_analysis"] = self._safe_execute(
            lambda: self.seo.analyze(soup, url, text), {}
        )

        result["technology_stack"] = self._safe_execute(
            lambda: self.tech_detect.analyze(soup, html, headers), {}
        )

        result["performance_metrics"] = self._safe_execute(
            lambda: self.performance.analyze(
                soup, html, headers,
                fetch_result["response_time_ms"],
                fetch_result["content_length"]
            ), {}
        )

        result["security_analysis"] = self._safe_execute(
            lambda: self.security.analyze(headers, url, soup), {}
        )

        result["accessibility_hints"] = self._safe_execute(
            lambda: self.accessibility.analyze(soup), {}
        )

        result["content_patterns"] = self._safe_execute(
            lambda: self.content_patterns.analyze(soup, text, url), {}
        )

        result["social_signals"] = self._safe_execute(
            lambda: self.social.analyze(soup, url), {}
        )

        # Step 4: Calculate overall score and grade
        result["overall_score"] = self._calculate_overall_score(result)
        result["grade"] = self._score_to_grade(result["overall_score"])
        result["executive_summary"] = self._generate_executive_summary(result)
        result["status"] = "completed"

        return result

    def _safe_execute(self, func, default):
        """Execute a function with error isolation."""
        try:
            return func()
        except Exception as e:
            print(f"[WebLens] Analytics module error: {e}")
            traceback.print_exc()
            return default

    def _calculate_overall_score(self, result: Dict) -> float:
        """Calculate weighted overall website score."""
        weights = {
            "content_intelligence": ("content_quality_score", 0.15),
            "sentiment_analysis": ("confidence", 0.05),
            "structural_quality": ("structure_score", 0.15),
            "engagement_proxies": ("engagement_score", 0.10),
            "seo_analysis": ("overall_seo_score", 0.20),
            "performance_metrics": ("optimization_score", 0.15),
            "security_analysis": ("security_score", 0.10),
            "accessibility_hints": ("accessibility_score", 0.10),
        }

        total_score = 0.0
        total_weight = 0.0

        for module_key, (score_key, weight) in weights.items():
            module_data = result.get(module_key, {})
            if isinstance(module_data, dict):
                score = module_data.get(score_key, 0)
                if isinstance(score, (int, float)):
                    total_score += score * weight
                    total_weight += weight

        if total_weight > 0:
            return round(total_score / total_weight * (total_weight), 1)
        return 0.0

    def _score_to_grade(self, score: float) -> str:
        """Convert score to letter grade."""
        if score >= 90:
            return "A+"
        elif score >= 80:
            return "A"
        elif score >= 70:
            return "B+"
        elif score >= 60:
            return "B"
        elif score >= 50:
            return "C+"
        elif score >= 40:
            return "C"
        elif score >= 30:
            return "D"
        else:
            return "F"

    def _generate_executive_summary(self, result: Dict) -> str:
        """Generate a high-level executive summary."""
        parts = []
        domain = result.get("domain", "Unknown")
        score = result.get("overall_score", 0)
        grade = result.get("grade", "N/A")

        parts.append(f"{domain} scores {score:.0f}/100 (Grade: {grade}). ")

        # Domain type
        dc = result.get("domain_classification", {})
        if dc.get("primary_type"):
            parts.append(f"Classified as: {dc['primary_type']}. ")

        # Top strengths
        strengths = []
        seo = result.get("seo_analysis", {})
        if seo.get("overall_seo_score", 0) >= 70:
            strengths.append("Strong SEO")
        perf = result.get("performance_metrics", {})
        if perf.get("optimization_score", 0) >= 70:
            strengths.append("Good performance")
        sec = result.get("security_analysis", {})
        if sec.get("security_score", 0) >= 70:
            strengths.append("Strong security")
        struct = result.get("structural_quality", {})
        if struct.get("structure_score", 0) >= 70:
            strengths.append("Well-structured")

        if strengths:
            parts.append(f"Strengths: {', '.join(strengths)}. ")

        # Tech stack
        tech = result.get("technology_stack", {})
        if tech.get("frameworks"):
            parts.append(f"Built with: {', '.join(tech['frameworks'][:3])}. ")

        return " ".join(parts)

    def _empty_analytics(self) -> Dict:
        """Return empty analytics for failed analyses."""
        return {
            "content_intelligence": {},
            "sentiment_analysis": {},
            "topic_modeling": {},
            "structural_quality": {},
            "engagement_proxies": {},
            "backend_exposure": {},
            "domain_classification": {},
            "seo_analysis": {},
            "technology_stack": {},
            "performance_metrics": {},
            "security_analysis": {},
            "accessibility_hints": {},
            "content_patterns": {},
            "social_signals": {},
            "overall_score": 0,
            "grade": "N/A",
            "executive_summary": "Analysis failed. Please check the URL and try again.",
        }
