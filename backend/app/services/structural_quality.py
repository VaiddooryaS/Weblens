"""
WebLens Structural Quality Service.
Analyzes HTML structure, heading hierarchy, semantic elements, and organization.
"""
from typing import Dict, Any, List
from bs4 import BeautifulSoup, Tag
from collections import Counter


class StructuralQualityService:
    """Evaluates HTML structural quality and organization."""

    SEMANTIC_ELEMENTS = [
        "header", "nav", "main", "article", "section", "aside",
        "footer", "figure", "figcaption", "details", "summary", "mark", "time",
    ]

    def analyze(self, soup: BeautifulSoup, html: str = "") -> Dict[str, Any]:
        """Analyze structural quality of the page."""
        if not soup:
            return self._empty_result()

        # Heading hierarchy
        heading_hierarchy = self._analyze_headings(soup)

        # H1 check
        h1_tags = soup.find_all("h1")
        has_proper_h1 = len(h1_tags) == 1

        # Total heading count
        all_headings = soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"])
        heading_count = len(all_headings)

        # Navigation elements
        nav_elements = len(soup.find_all("nav"))

        # Forms
        form_count = len(soup.find_all("form"))

        # Tables
        table_count = len(soup.find_all("table"))

        # Lists
        list_count = len(soup.find_all(["ul", "ol", "dl"]))

        # Semantic elements analysis
        semantic = self._analyze_semantic_elements(soup)

        # Content sections
        content_sections = len(soup.find_all(["section", "article"]))

        # DOM depth
        dom_depth = self._calculate_dom_depth(soup)

        # Structure score
        structure_score = self._calculate_structure_score(
            heading_hierarchy, has_proper_h1, heading_count,
            nav_elements, semantic, content_sections, dom_depth
        )

        # Organization signal
        organization = self._organization_signal(structure_score)

        # Validity hints
        hints = self._html_validity_hints(soup, html)

        # Insight
        insight = self._generate_insight(
            structure_score, has_proper_h1, heading_count,
            semantic, content_sections, organization
        )

        return {
            "heading_hierarchy": heading_hierarchy,
            "has_proper_h1": has_proper_h1,
            "heading_count": heading_count,
            "structure_score": round(structure_score, 1),
            "nav_elements": nav_elements,
            "form_count": form_count,
            "table_count": table_count,
            "list_count": list_count,
            "semantic_elements": semantic,
            "content_sections": content_sections,
            "organization_signal": organization,
            "dom_depth": dom_depth,
            "html_validity_hints": hints,
            "insight": insight,
        }

    def _analyze_headings(self, soup: BeautifulSoup) -> Dict[str, int]:
        """Count headings by level."""
        hierarchy = {}
        for level in range(1, 7):
            tag = f"h{level}"
            count = len(soup.find_all(tag))
            if count > 0:
                hierarchy[tag] = count
        return hierarchy

    def _analyze_semantic_elements(self, soup: BeautifulSoup) -> Dict[str, int]:
        """Count semantic HTML5 elements."""
        result = {}
        for elem in self.SEMANTIC_ELEMENTS:
            count = len(soup.find_all(elem))
            if count > 0:
                result[elem] = count
        return result

    def _calculate_dom_depth(self, soup: BeautifulSoup) -> int:
        """Estimate maximum DOM nesting depth."""
        max_depth = 0

        def _depth(element, current_depth):
            nonlocal max_depth
            if current_depth > max_depth:
                max_depth = current_depth
            if current_depth > 50:  # Safety limit
                return
            if hasattr(element, 'children'):
                for child in element.children:
                    if isinstance(child, Tag):
                        _depth(child, current_depth + 1)

        try:
            body = soup.find("body")
            if body:
                _depth(body, 0)
            else:
                _depth(soup, 0)
        except RecursionError:
            max_depth = 50

        return min(max_depth, 50)

    def _calculate_structure_score(
        self, hierarchy: Dict, has_h1: bool, heading_count: int,
        nav_count: int, semantic: Dict, sections: int, dom_depth: int
    ) -> float:
        """Calculate composite structure score (0-100)."""
        score = 0.0

        # H1 tag presence and uniqueness (0-15)
        if has_h1:
            score += 15
        elif "h1" in hierarchy:
            score += 8

        # Heading hierarchy quality (0-20)
        if heading_count >= 3:
            score += 15
            if "h2" in hierarchy and "h3" in hierarchy:
                score += 5
        elif heading_count >= 1:
            score += 8

        # Navigation (0-10)
        if nav_count >= 1:
            score += 10

        # Semantic HTML5 usage (0-25)
        semantic_count = sum(semantic.values())
        score += min(semantic_count * 3, 25)

        # Content sections (0-15)
        if sections >= 3:
            score += 15
        elif sections >= 1:
            score += 8

        # DOM depth (penalize excessive depth) (0-15)
        if 5 <= dom_depth <= 15:
            score += 15
        elif dom_depth < 5:
            score += 8
        elif dom_depth <= 25:
            score += 10
        else:
            score += 3

        return min(score, 100)

    def _organization_signal(self, score: float) -> str:
        """Convert score to organization signal."""
        if score >= 80:
            return "Excellent"
        elif score >= 60:
            return "Good"
        elif score >= 40:
            return "Average"
        elif score >= 20:
            return "Below Average"
        else:
            return "Poor"

    def _html_validity_hints(self, soup: BeautifulSoup, html: str) -> List[str]:
        """Check for common HTML issues."""
        hints = []

        # DOCTYPE check
        if html and not html.strip().lower().startswith("<!doctype"):
            hints.append("Missing DOCTYPE declaration")

        # Check for viewport meta
        if not soup.find("meta", {"name": "viewport"}):
            hints.append("Missing viewport meta tag (affects mobile rendering)")

        # Check for charset
        if not soup.find("meta", {"charset": True}):
            meta_equiv = soup.find("meta", {"http-equiv": "Content-Type"})
            if not meta_equiv:
                hints.append("Missing charset declaration")

        # Check for lang attribute
        html_tag = soup.find("html")
        if html_tag and not html_tag.get("lang"):
            hints.append("Missing lang attribute on <html> tag")

        # Multiple H1
        h1s = soup.find_all("h1")
        if len(h1s) > 1:
            hints.append(f"Multiple H1 tags found ({len(h1s)}). Best practice is one per page.")
        elif len(h1s) == 0:
            hints.append("No H1 tag found. Every page should have exactly one H1.")

        # Images without alt
        imgs_no_alt = [img for img in soup.find_all("img") if not img.get("alt")]
        if imgs_no_alt:
            hints.append(f"{len(imgs_no_alt)} image(s) missing alt attributes")

        return hints

    def _generate_insight(
        self, score: float, has_h1: bool, heading_count: int,
        semantic: Dict, sections: int, organization: str
    ) -> str:
        """Generate actionable insight."""
        parts = []

        parts.append(
            f"The page structure is {organization.lower()} "
            f"(score: {score:.0f}/100). "
        )

        if not has_h1:
            parts.append(
                "Missing a proper single H1 tag hurts SEO — search engines use H1 "
                "as a primary content signal."
            )

        if sum(semantic.values()) < 3:
            parts.append(
                "Limited use of semantic HTML5 elements. Using <article>, <section>, "
                "<nav>, and <main> improves accessibility and search engine understanding."
            )
        else:
            parts.append(
                "Good use of semantic HTML5 elements — this improves accessibility "
                "and helps search engines understand content structure."
            )

        if heading_count < 3:
            parts.append(
                "More headings would improve readability and SEO. Break content into "
                "scannable sections."
            )

        return " ".join(parts)

    def _empty_result(self) -> Dict[str, Any]:
        return {
            "heading_hierarchy": {},
            "has_proper_h1": False,
            "heading_count": 0,
            "structure_score": 0.0,
            "nav_elements": 0,
            "form_count": 0,
            "table_count": 0,
            "list_count": 0,
            "semantic_elements": {},
            "content_sections": 0,
            "organization_signal": "Unknown",
            "dom_depth": 0,
            "html_validity_hints": [],
            "insight": "Unable to analyze page structure.",
        }
