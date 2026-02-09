"""
WebLens SEO Analysis Service.
Analyzes meta tags, Open Graph, structured data, and SEO signals.
"""
import re
import json
from typing import Dict, Any, List
from urllib.parse import urlparse
from bs4 import BeautifulSoup


class SEOAnalysisService:
    """Comprehensive SEO analysis of web pages."""

    def analyze(self, soup: BeautifulSoup, url: str, text: str = "") -> Dict[str, Any]:
        """Perform full SEO analysis."""
        if not soup:
            return self._empty_result()

        # Title tag
        title = self._analyze_title(soup)

        # Meta description
        meta_desc = self._analyze_meta_description(soup)

        # Meta keywords
        meta_keywords = self._extract_meta_keywords(soup)

        # Canonical
        canonical = self._get_canonical(soup)

        # Open Graph
        og_tags = self._extract_og_tags(soup)

        # Twitter Cards
        twitter_cards = self._extract_twitter_cards(soup)

        # Structured data
        structured_data = self._extract_structured_data(soup)

        # H1 tags
        h1_tags = [h.get_text(strip=True)[:100] for h in soup.find_all("h1")]

        # Image alt coverage
        img_alt = self._img_alt_coverage(soup)

        # Internal link score
        internal_score = self._internal_link_score(soup, url)

        # URL structure
        url_score = self._url_structure_score(url)

        # Mobile hints
        mobile = self._mobile_hints(soup)

        # Overall SEO score
        overall = self._calculate_overall_score(
            title, meta_desc, og_tags, twitter_cards,
            structured_data, h1_tags, img_alt, internal_score, url_score, mobile
        )

        # Recommendations
        recommendations = self._generate_recommendations(
            title, meta_desc, og_tags, twitter_cards,
            h1_tags, img_alt, mobile
        )

        # Insight
        insight = self._generate_insight(overall, title, meta_desc, structured_data)

        return {
            "title_tag": title["text"],
            "title_length": title["length"],
            "title_score": title["score"],
            "meta_description": meta_desc["text"],
            "meta_description_length": meta_desc["length"],
            "meta_keywords": meta_keywords,
            "canonical_url": canonical,
            "og_tags": og_tags,
            "twitter_cards": twitter_cards,
            "structured_data": structured_data,
            "h1_tags": h1_tags,
            "img_alt_coverage": img_alt,
            "internal_link_score": internal_score,
            "url_structure_score": url_score,
            "mobile_hints": mobile,
            "overall_seo_score": overall,
            "recommendations": recommendations,
            "insight": insight,
        }

    def _analyze_title(self, soup: BeautifulSoup) -> Dict:
        """Analyze title tag."""
        title_tag = soup.find("title")
        text = title_tag.get_text(strip=True) if title_tag else ""
        length = len(text)

        score = 0.0
        if text:
            score += 30
            if 30 <= length <= 60:
                score += 40
            elif 20 <= length <= 70:
                score += 25
            else:
                score += 10
            # Contains meaningful words
            if len(text.split()) >= 3:
                score += 30

        return {"text": text[:200], "length": length, "score": min(score, 100)}

    def _analyze_meta_description(self, soup: BeautifulSoup) -> Dict:
        """Analyze meta description."""
        meta = soup.find("meta", {"name": "description"})
        text = meta.get("content", "") if meta else ""
        length = len(text)

        return {"text": text[:300], "length": length}

    def _extract_meta_keywords(self, soup: BeautifulSoup) -> List[str]:
        """Extract meta keywords."""
        meta = soup.find("meta", {"name": "keywords"})
        if meta:
            content = meta.get("content", "")
            return [k.strip() for k in content.split(",") if k.strip()][:15]
        return []

    def _get_canonical(self, soup: BeautifulSoup) -> str:
        """Get canonical URL."""
        link = soup.find("link", {"rel": "canonical"})
        return link.get("href", "") if link else ""

    def _extract_og_tags(self, soup: BeautifulSoup) -> Dict[str, str]:
        """Extract Open Graph tags."""
        og = {}
        for meta in soup.find_all("meta", {"property": re.compile(r'^og:')}):
            prop = meta.get("property", "")
            content = meta.get("content", "")
            if prop and content:
                og[prop] = content[:200]
        return og

    def _extract_twitter_cards(self, soup: BeautifulSoup) -> Dict[str, str]:
        """Extract Twitter Card tags."""
        tc = {}
        for meta in soup.find_all("meta", {"name": re.compile(r'^twitter:')}):
            name = meta.get("name", "")
            content = meta.get("content", "")
            if name and content:
                tc[name] = content[:200]
        return tc

    def _extract_structured_data(self, soup: BeautifulSoup) -> List[Dict]:
        """Extract JSON-LD structured data."""
        results = []
        for script in soup.find_all("script", type="application/ld+json"):
            try:
                data = json.loads(script.string or "{}")
                results.append({
                    "type": data.get("@type", "Unknown"),
                    "name": data.get("name", ""),
                    "description": str(data.get("description", ""))[:150],
                })
            except (json.JSONDecodeError, TypeError):
                pass
        return results

    def _img_alt_coverage(self, soup: BeautifulSoup) -> float:
        """Calculate image alt text coverage."""
        images = soup.find_all("img")
        if not images:
            return 100.0
        with_alt = sum(1 for img in images if img.get("alt"))
        return round(with_alt / len(images) * 100, 1)

    def _internal_link_score(self, soup: BeautifulSoup, url: str) -> float:
        """Score internal linking."""
        domain = urlparse(url).netloc
        links = soup.find_all("a", href=True)
        internal = sum(
            1 for l in links
            if not urlparse(l["href"]).netloc or urlparse(l["href"]).netloc == domain
        )
        # Good internal linking: 5-50 links
        if 5 <= internal <= 50:
            return min(internal * 2, 100)
        elif internal > 50:
            return 80.0
        return max(internal * 10, 0)

    def _url_structure_score(self, url: str) -> float:
        """Score URL structure for SEO."""
        parsed = urlparse(url)
        path = parsed.path
        score = 50.0

        # Shorter paths are better
        if len(path) < 50:
            score += 15
        if path == "/" or len(path) < 20:
            score += 10

        # Hyphens vs underscores
        if "_" not in path:
            score += 10

        # No numbers
        if not re.search(r'\d{5,}', path):
            score += 5

        # HTTPS
        if parsed.scheme == "https":
            score += 10

        return min(score, 100)

    def _mobile_hints(self, soup: BeautifulSoup) -> Dict[str, Any]:
        """Detect mobile optimization signals."""
        viewport = soup.find("meta", {"name": "viewport"})
        has_viewport = viewport is not None

        # Responsive images
        responsive_imgs = len(soup.find_all("img", {"srcset": True}))

        # Media queries (basic check in inline styles)
        styles = soup.find_all("style")
        has_media_queries = any("@media" in (s.string or "") for s in styles)

        return {
            "has_viewport": has_viewport,
            "viewport_content": viewport.get("content", "") if viewport else "",
            "responsive_images": responsive_imgs,
            "has_media_queries": has_media_queries,
            "mobile_score": 100 if has_viewport else 30,
        }

    def _calculate_overall_score(
        self, title, meta_desc, og, twitter, structured, h1_tags,
        img_alt, internal_score, url_score, mobile
    ) -> float:
        """Calculate overall SEO score."""
        score = 0.0

        # Title (0-20)
        score += title["score"] * 0.2

        # Meta description (0-15)
        if meta_desc["text"]:
            if 120 <= meta_desc["length"] <= 160:
                score += 15
            elif meta_desc["length"] > 0:
                score += 8

        # OG tags (0-10)
        if len(og) >= 3:
            score += 10
        elif og:
            score += 5

        # Twitter cards (0-5)
        if twitter:
            score += 5

        # Structured data (0-15)
        if structured:
            score += min(len(structured) * 5, 15)

        # H1 (0-10)
        if len(h1_tags) == 1:
            score += 10
        elif h1_tags:
            score += 5

        # Image alt (0-10)
        score += img_alt * 0.1

        # Internal links (0-10)
        score += internal_score * 0.1

        # URL (0-5)
        score += url_score * 0.05

        return min(round(score, 1), 100)

    def _generate_recommendations(
        self, title, meta_desc, og, twitter, h1_tags, img_alt, mobile
    ) -> List[str]:
        """Generate SEO recommendations."""
        recs = []

        if not title["text"]:
            recs.append("Add a title tag — it's the most important on-page SEO element.")
        elif title["length"] > 60:
            recs.append("Title tag is too long. Keep it under 60 characters for best display in search results.")
        elif title["length"] < 30:
            recs.append("Title tag is too short. Aim for 30-60 characters with relevant keywords.")

        if not meta_desc["text"]:
            recs.append("Add a meta description to improve click-through rates from search results.")
        elif meta_desc["length"] > 160:
            recs.append("Meta description is too long. Keep it under 160 characters.")

        if not og:
            recs.append("Add Open Graph tags for better social media sharing.")

        if not twitter:
            recs.append("Add Twitter Card tags for enhanced Twitter sharing.")

        if len(h1_tags) == 0:
            recs.append("Add an H1 tag — every page should have exactly one.")
        elif len(h1_tags) > 1:
            recs.append(f"Multiple H1 tags ({len(h1_tags)}) found. Use only one per page.")

        if img_alt < 80:
            recs.append(f"Only {img_alt:.0f}% of images have alt text. Add descriptive alt attributes.")

        if not mobile.get("has_viewport"):
            recs.append("Add a viewport meta tag for mobile responsiveness.")

        return recs

    def _generate_insight(self, overall, title, meta_desc, structured):
        """Generate SEO insight."""
        parts = []

        if overall >= 70:
            parts.append(
                f"Strong SEO foundation (score: {overall:.0f}/100). "
                "The page implements key on-page SEO best practices."
            )
        elif overall >= 40:
            parts.append(
                f"Moderate SEO implementation (score: {overall:.0f}/100). "
                "There are opportunities to improve visibility in search results."
            )
        else:
            parts.append(
                f"Weak SEO implementation (score: {overall:.0f}/100). "
                "Significant SEO improvements needed for search visibility."
            )

        if structured:
            parts.append(
                f"Has {len(structured)} structured data item(s) — "
                "this can earn rich snippets in Google search results, increasing CTR."
            )

        parts.append(
            "SEO analysis helps you understand how competitors rank and where "
            "your own pages can gain an advantage."
        )

        return " ".join(parts)

    def _empty_result(self) -> Dict[str, Any]:
        return {
            "title_tag": "", "title_length": 0, "title_score": 0, "meta_description": "",
            "meta_description_length": 0, "meta_keywords": [], "canonical_url": "",
            "og_tags": {}, "twitter_cards": {}, "structured_data": [], "h1_tags": [],
            "img_alt_coverage": 0, "internal_link_score": 0, "url_structure_score": 0,
            "mobile_hints": {}, "overall_seo_score": 0, "recommendations": [],
            "insight": "Unable to perform SEO analysis.",
        }
