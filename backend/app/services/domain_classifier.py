"""
WebLens Domain Classification Service.
Classifies websites by type, industry, audience, and monetization.
"""
import re
from typing import Dict, Any, List
from urllib.parse import urlparse
from bs4 import BeautifulSoup


class DomainClassifierService:
    """Classifies domains by type and industry using heuristics."""

    CLASSIFICATION_SIGNALS = {
        "E-commerce": {
            "html_signals": [
                "add-to-cart", "add_to_cart", "buy-now", "checkout", "shopping-cart",
                "product-price", "price", "cart", "shop", "store",
            ],
            "meta_signals": ["shop", "store", "buy", "product", "price", "ecommerce"],
            "element_signals": [
                ("button", {"class": re.compile(r"cart|buy|add.*cart", re.I)}),
            ],
        },
        "Blog": {
            "html_signals": [
                "blog", "article", "post", "author", "published", "reading-time",
                "categories", "tags", "comments",
            ],
            "meta_signals": ["blog", "article", "post", "author", "published"],
            "element_signals": [
                ("article", {}),
                ("time", {"datetime": True}),
            ],
        },
        "SaaS": {
            "html_signals": [
                "pricing", "free-trial", "sign-up", "signup", "dashboard",
                "features", "enterprise", "api", "integration", "demo",
            ],
            "meta_signals": ["saas", "platform", "solution", "pricing", "trial", "software"],
            "element_signals": [],
        },
        "Documentation": {
            "html_signals": [
                "docs", "documentation", "api-reference", "getting-started",
                "installation", "tutorial", "guide", "reference",
            ],
            "meta_signals": ["documentation", "docs", "api", "reference", "guide"],
            "element_signals": [
                ("code", {}),
                ("pre", {}),
            ],
        },
        "News / Media": {
            "html_signals": [
                "article", "news", "breaking", "reporter", "journalism",
                "editorial", "headline", "press", "latest",
            ],
            "meta_signals": ["news", "media", "press", "article", "journalist"],
            "element_signals": [
                ("article", {}),
                ("time", {}),
            ],
        },
        "Portfolio": {
            "html_signals": [
                "portfolio", "projects", "work", "case-study", "resume", "cv",
                "hire", "freelance",
            ],
            "meta_signals": ["portfolio", "designer", "developer", "freelance", "work"],
            "element_signals": [],
        },
        "Corporate": {
            "html_signals": [
                "about-us", "our-team", "careers", "investors", "annual-report",
                "press-release", "corporate", "leadership",
            ],
            "meta_signals": ["company", "corporate", "about", "careers", "team"],
            "element_signals": [],
        },
        "Community / Forum": {
            "html_signals": [
                "forum", "community", "discussion", "thread", "reply",
                "member", "topic", "board",
            ],
            "meta_signals": ["forum", "community", "discussion", "member"],
            "element_signals": [],
        },
        "Landing Page": {
            "html_signals": [
                "hero", "cta", "call-to-action", "get-started", "waitlist",
                "launch", "coming-soon",
            ],
            "meta_signals": ["launch", "waitlist", "beta", "coming soon"],
            "element_signals": [],
        },
    }

    def analyze(self, soup: BeautifulSoup, url: str, text: str = "", headers: Dict = None) -> Dict[str, Any]:
        """Classify the domain/website type."""
        if not soup:
            return self._empty_result()

        html_text = str(soup).lower()
        scores = {}

        for domain_type, signals in self.CLASSIFICATION_SIGNALS.items():
            score = 0

            # HTML text signals
            for signal in signals["html_signals"]:
                count = html_text.count(signal)
                score += min(count, 5) * 2

            # Meta signals
            meta_text = self._get_meta_text(soup).lower()
            for signal in signals["meta_signals"]:
                if signal in meta_text:
                    score += 5

            # Element signals
            for tag, attrs in signals["element_signals"]:
                elements = soup.find_all(tag, attrs) if attrs else soup.find_all(tag)
                score += min(len(elements), 5) * 3

            scores[domain_type] = score

        # Determine primary and secondary types
        sorted_types = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        primary = sorted_types[0] if sorted_types else ("Unknown", 0)
        max_score = max(scores.values()) if scores else 1

        confidence = min(primary[1] / max(max_score + 10, 1), 1.0)

        secondary = [
            t for t, s in sorted_types[1:4]
            if s > max_score * 0.3
        ]

        # Signals used for classification
        signals_used = [
            f"{t}: {s} signals"
            for t, s in sorted_types[:3]
            if s > 0
        ]

        # Industry hints
        industry = self._detect_industry(text, soup)

        # Monetization model
        monetization = self._detect_monetization(soup, html_text, primary[0])

        # Target audience
        audience = self._detect_audience(primary[0], text)

        # Insight
        insight = self._generate_insight(
            primary[0], confidence, secondary, industry, monetization, audience
        )

        return {
            "primary_type": primary[0],
            "confidence": round(confidence, 2),
            "secondary_types": secondary,
            "signals": signals_used,
            "industry_hints": industry,
            "monetization_model": monetization,
            "target_audience": audience,
            "insight": insight,
        }

    def _get_meta_text(self, soup: BeautifulSoup) -> str:
        """Get combined text from meta tags."""
        parts = []
        title = soup.find("title")
        if title:
            parts.append(title.get_text())

        for meta in soup.find_all("meta"):
            content = meta.get("content", "")
            if content:
                parts.append(content)

        return " ".join(parts)

    def _detect_industry(self, text: str, soup: BeautifulSoup) -> List[str]:
        """Detect industry from content."""
        industries = []
        text_lower = text[:5000].lower()

        industry_keywords = {
            "Technology": ["software", "technology", "tech", "digital", "cloud", "ai", "machine learning"],
            "Healthcare": ["health", "medical", "patient", "clinical", "therapy", "wellness"],
            "Finance": ["financial", "banking", "investment", "insurance", "fintech", "stock"],
            "Education": ["education", "learning", "course", "university", "academy", "training"],
            "Real Estate": ["property", "real estate", "listing", "apartment", "housing"],
            "Food & Beverage": ["restaurant", "recipe", "food", "cuisine", "cooking", "menu"],
            "Travel": ["travel", "hotel", "flight", "booking", "destination", "tourism"],
            "Fashion": ["fashion", "clothing", "style", "apparel", "wear", "outfit"],
            "Automotive": ["automotive", "car", "vehicle", "driving", "motor"],
            "Entertainment": ["entertainment", "movie", "music", "game", "streaming"],
        }

        for industry, keywords in industry_keywords.items():
            count = sum(1 for k in keywords if k in text_lower)
            if count >= 2:
                industries.append(industry)

        return industries[:3] if industries else ["General"]

    def _detect_monetization(self, soup: BeautifulSoup, html: str, primary_type: str) -> str:
        """Detect monetization model."""
        signals = []

        # Ads
        ad_patterns = ["google_ad", "adsense", "doubleclick", "adsbygoogle", "ad-slot"]
        if any(p in html for p in ad_patterns):
            signals.append("Advertising")

        # Subscription
        sub_patterns = ["subscribe", "subscription", "premium", "membership", "plan"]
        if any(p in html for p in sub_patterns):
            signals.append("Subscription")

        # E-commerce
        if primary_type == "E-commerce":
            signals.append("Product Sales")

        # Affiliate
        affiliate_patterns = ["affiliate", "referral", "partner-link"]
        if any(p in html for p in affiliate_patterns):
            signals.append("Affiliate Marketing")

        # Freemium
        if "free" in html and ("pricing" in html or "premium" in html):
            signals.append("Freemium")

        return " + ".join(signals) if signals else "Unknown"

    def _detect_audience(self, primary_type: str, text: str) -> str:
        """Detect target audience."""
        text_lower = text[:3000].lower()

        if "enterprise" in text_lower or "business" in text_lower:
            return "B2B / Enterprise"
        elif "developer" in text_lower or "api" in text_lower:
            return "Developers"
        elif primary_type == "E-commerce":
            return "Consumers (B2C)"
        elif primary_type in ["Documentation", "SaaS"]:
            return "Technical Users"
        elif primary_type == "Blog":
            return "Content Consumers"
        elif primary_type == "News / Media":
            return "General Public"
        else:
            return "General"

    def _generate_insight(
        self, primary: str, confidence: float,
        secondary: List, industry: List, monetization: str, audience: str
    ) -> str:
        """Generate classification insight."""
        parts = []

        parts.append(
            f"This website is classified as '{primary}' "
            f"with {confidence:.0%} confidence. "
        )

        if secondary:
            parts.append(
                f"It also shows characteristics of: {', '.join(secondary)}. "
            )

        if industry and industry != ["General"]:
            parts.append(f"Industry: {', '.join(industry)}. ")

        parts.append(
            f"Target audience appears to be: {audience}. "
            f"Monetization: {monetization}. "
        )

        parts.append(
            "Understanding a competitor's site type helps you position your product "
            "and identify their strategic priorities."
        )

        return " ".join(parts)

    def _empty_result(self) -> Dict[str, Any]:
        return {
            "primary_type": "Unknown", "confidence": 0.0, "secondary_types": [],
            "signals": [], "industry_hints": [], "monetization_model": "Unknown",
            "target_audience": "Unknown",
            "insight": "Unable to classify domain.",
        }
