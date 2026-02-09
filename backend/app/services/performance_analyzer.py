"""
WebLens Performance Analysis Service.
Analyzes page size, compression, resources, and optimization signals.
"""
import re
from typing import Dict, Any, List
from bs4 import BeautifulSoup


class PerformanceAnalysisService:
    """Analyzes website performance signals from page content and headers."""

    def analyze(
        self, soup: BeautifulSoup, html: str, headers: Dict,
        response_time_ms: float, content_length: int
    ) -> Dict[str, Any]:
        """Analyze performance metrics."""
        if not soup and not html:
            return self._empty_result()

        # Page size
        page_size = content_length or len(html.encode("utf-8"))
        page_size_human = self._human_readable_size(page_size)

        # Compression
        compression_enabled = bool(headers.get("content-encoding")) if headers else False
        compression_type = headers.get("content-encoding", "None") if headers else "None"

        # Resource counts
        resources = self._count_resources(soup) if soup else {}

        # Load time estimate
        load_time = self._estimate_load_time(page_size, resources, response_time_ms)

        # Optimization score
        opt_score = self._optimization_score(
            compression_enabled, page_size, resources,
            response_time_ms, soup
        )

        # Caching headers
        caching = self._analyze_caching(headers)

        # Render-blocking resources
        render_blocking = self._count_render_blocking(soup) if soup else 0

        # Inline resources
        inline_styles = len(soup.find_all("style")) if soup else 0
        inline_scripts = len([
            s for s in (soup.find_all("script") if soup else [])
            if not s.get("src") and s.string
        ])

        # Recommendations
        recommendations = self._generate_recommendations(
            page_size, compression_enabled, resources,
            render_blocking, inline_styles, response_time_ms
        )

        # Insight
        insight = self._generate_insight(
            opt_score, response_time_ms, page_size_human,
            compression_enabled, render_blocking
        )

        return {
            "response_time_ms": round(response_time_ms, 2),
            "page_size_bytes": page_size,
            "page_size_human": page_size_human,
            "compression_enabled": compression_enabled,
            "compression_type": str(compression_type),
            "resource_counts": resources,
            "estimated_load_time": load_time,
            "optimization_score": round(opt_score, 1),
            "caching_headers": caching,
            "render_blocking_resources": render_blocking,
            "inline_styles": inline_styles,
            "inline_scripts": inline_scripts,
            "recommendations": recommendations,
            "insight": insight,
        }

    def _human_readable_size(self, size_bytes: int) -> str:
        """Convert bytes to human-readable format."""
        for unit in ["B", "KB", "MB", "GB"]:
            if size_bytes < 1024:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024
        return f"{size_bytes:.1f} TB"

    def _count_resources(self, soup: BeautifulSoup) -> Dict[str, int]:
        """Count external resources."""
        return {
            "scripts": len(soup.find_all("script", src=True)),
            "stylesheets": len(soup.find_all("link", rel="stylesheet")),
            "images": len(soup.find_all("img")),
            "videos": len(soup.find_all(["video", "iframe"])),
            "fonts": len([
                l for l in soup.find_all("link")
                if "font" in (l.get("href", "") + l.get("rel", [""])[0] if l.get("rel") else "")
            ]),
            "total": (
                len(soup.find_all("script", src=True)) +
                len(soup.find_all("link", rel="stylesheet")) +
                len(soup.find_all("img"))
            ),
        }

    def _estimate_load_time(self, page_size: int, resources: Dict, response_time: float) -> str:
        """Estimate page load time."""
        # Very rough estimate based on page size and resource count
        base_time = response_time / 1000  # Convert to seconds
        resource_time = resources.get("total", 0) * 0.05  # ~50ms per resource
        size_time = page_size / (1024 * 1024 * 2)  # ~2MB/s assumed speed

        total = base_time + resource_time + size_time

        if total < 1:
            return "Very Fast (< 1s)"
        elif total < 2.5:
            return f"Fast (~{total:.1f}s)"
        elif total < 5:
            return f"Moderate (~{total:.1f}s)"
        else:
            return f"Slow (~{total:.1f}s)"

    def _optimization_score(
        self, compressed: bool, page_size: int,
        resources: Dict, response_time: float, soup: BeautifulSoup
    ) -> float:
        """Calculate performance optimization score (0-100)."""
        score = 0.0

        # Compression (0-20)
        if compressed:
            score += 20
        else:
            score += 5

        # Page size (0-20)
        if page_size < 100_000:
            score += 20
        elif page_size < 500_000:
            score += 15
        elif page_size < 1_000_000:
            score += 8
        else:
            score += 3

        # Response time (0-25)
        if response_time < 500:
            score += 25
        elif response_time < 1000:
            score += 18
        elif response_time < 2000:
            score += 10
        else:
            score += 3

        # Resource count (0-20)
        total_resources = resources.get("total", 0)
        if total_resources < 20:
            score += 20
        elif total_resources < 40:
            score += 13
        elif total_resources < 80:
            score += 7
        else:
            score += 2

        # Lazy loading (0-15)
        if soup:
            lazy_imgs = len(soup.find_all("img", loading="lazy"))
            total_imgs = len(soup.find_all("img"))
            if total_imgs > 0 and lazy_imgs / total_imgs > 0.5:
                score += 15
            elif lazy_imgs > 0:
                score += 8

        return min(score, 100)

    def _analyze_caching(self, headers: Dict) -> Dict[str, str]:
        """Analyze caching headers."""
        if not headers:
            return {}

        result = {}
        headers_lower = {k.lower(): v for k, v in headers.items()}

        for header in ["cache-control", "expires", "etag", "last-modified", "age", "vary"]:
            if header in headers_lower:
                result[header] = headers_lower[header][:200]

        return result

    def _count_render_blocking(self, soup: BeautifulSoup) -> int:
        """Count render-blocking resources."""
        count = 0

        # Synchronous scripts in head
        head = soup.find("head")
        if head:
            for script in head.find_all("script", src=True):
                if not script.get("async") and not script.get("defer"):
                    count += 1

        # Stylesheets without media query
        for link in soup.find_all("link", rel="stylesheet"):
            media = link.get("media", "all")
            if media == "all" or not media:
                count += 1

        return count

    def _generate_recommendations(
        self, page_size, compressed, resources, render_blocking, inline_styles, response_time
    ) -> List[str]:
        """Generate performance recommendations."""
        recs = []

        if not compressed:
            recs.append("Enable gzip/brotli compression to reduce transfer size by 70-90%.")

        if page_size > 500_000:
            recs.append(f"Page size ({self._human_readable_size(page_size)}) is large. Consider optimizing images and minifying CSS/JS.")

        if resources.get("total", 0) > 40:
            recs.append(f"High resource count ({resources['total']}). Bundle and minimize HTTP requests.")

        if render_blocking > 3:
            recs.append(f"{render_blocking} render-blocking resources found. Use async/defer for scripts.")

        if response_time > 2000:
            recs.append("Server response time exceeds 2 seconds. Consider CDN or server optimization.")

        if inline_styles > 5:
            recs.append("Multiple inline styles detected. Consider consolidating into external stylesheets.")

        if resources.get("images", 0) > 20:
            recs.append("Many images loaded. Implement lazy loading and use modern formats (WebP/AVIF).")

        return recs

    def _generate_insight(self, score, response_time, size, compressed, blocking):
        """Generate performance insight."""
        parts = []

        if score >= 70:
            parts.append(f"Good performance optimization (score: {score:.0f}/100). ")
        elif score >= 40:
            parts.append(f"Average performance (score: {score:.0f}/100). Room for significant improvement. ")
        else:
            parts.append(f"Poor performance (score: {score:.0f}/100). Major optimization needed. ")

        parts.append(f"Server responded in {response_time:.0f}ms, serving {size}. ")

        if not compressed:
            parts.append(
                "Compression is disabled — enabling it is the single biggest performance win "
                "most sites can achieve."
            )

        parts.append(
            "Page speed directly impacts SEO ranking, user satisfaction, and conversion rates. "
            "Every 100ms delay loses ~1% revenue."
        )

        return " ".join(parts)

    def _empty_result(self) -> Dict[str, Any]:
        return {
            "response_time_ms": 0, "page_size_bytes": 0, "page_size_human": "0 B",
            "compression_enabled": False, "compression_type": "None",
            "resource_counts": {}, "estimated_load_time": "Unknown",
            "optimization_score": 0, "caching_headers": {},
            "render_blocking_resources": 0, "inline_styles": 0, "inline_scripts": 0,
            "recommendations": [], "insight": "Unable to analyze performance.",
        }
