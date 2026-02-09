"""
WebLens Engagement Proxies Service.
Analyzes links, media, interactive elements, and CTAs.
"""
import re
from typing import Dict, Any, List
from urllib.parse import urlparse, urljoin
from bs4 import BeautifulSoup


class EngagementProxiesService:
    """Evaluates engagement signals and user interaction potential."""

    SOCIAL_DOMAINS = [
        "facebook.com", "twitter.com", "x.com", "linkedin.com", "instagram.com",
        "youtube.com", "tiktok.com", "pinterest.com", "reddit.com", "github.com",
        "medium.com", "discord.gg", "discord.com", "t.me", "telegram.me",
    ]

    CTA_PATTERNS = [
        r"sign\s*up", r"get\s*started", r"try\s*(it\s*)?free", r"buy\s*now",
        r"subscribe", r"download", r"start\s*(your\s*)?trial", r"learn\s*more",
        r"contact\s*us", r"book\s*(a\s*)?demo", r"request\s*(a\s*)?quote",
        r"add\s*to\s*cart", r"join\s*(us|now|today)", r"create\s*(your\s*)?account",
        r"free\s*trial", r"schedule", r"register",
    ]

    def analyze(self, soup: BeautifulSoup, url: str, text: str = "") -> Dict[str, Any]:
        """Analyze engagement signals."""
        if not soup:
            return self._empty_result()

        domain = urlparse(url).netloc
        base_url = f"{urlparse(url).scheme}://{domain}"

        # Link analysis
        links = soup.find_all("a", href=True)
        internal, external, social = self._categorize_links(links, domain)

        total_links = len(links)
        word_count = max(len(text.split()), 1)
        link_density = total_links / word_count if word_count > 0 else 0

        # Media analysis
        images = soup.find_all("img")
        videos = soup.find_all(["video", "iframe"])
        audio = soup.find_all("audio")

        video_count = self._count_videos(videos)
        image_count = len(images)
        audio_count = len(audio)
        total_media = image_count + video_count + audio_count
        media_ratio = total_media / max(word_count / 100, 1)

        # Interactive elements
        interactive = self._count_interactive(soup)

        # CTAs
        cta_count = self._count_ctas(soup)

        # Social links
        social_links = list(set(social))

        # Engagement score
        engagement_score = self._calculate_engagement_score(
            total_links, internal, external, image_count, video_count,
            interactive, cta_count, social_links
        )

        # Media optimization
        media_opt = self._analyze_media_optimization(images, soup)

        # Insight
        insight = self._generate_insight(
            total_links, len(internal), len(external), image_count,
            video_count, cta_count, engagement_score, social_links
        )

        return {
            "total_links": total_links,
            "internal_links": len(internal),
            "external_links": len(external),
            "link_density": round(link_density, 4),
            "image_count": image_count,
            "video_count": video_count,
            "audio_count": audio_count,
            "media_to_text_ratio": round(media_ratio, 2),
            "interactive_elements": interactive,
            "cta_count": cta_count,
            "social_links": social_links[:10],
            "engagement_score": round(engagement_score, 1),
            "media_optimization": media_opt,
            "insight": insight,
        }

    def _categorize_links(self, links, domain: str):
        """Categorize links as internal, external, or social."""
        internal = []
        external = []
        social = []

        for link in links:
            href = link.get("href", "")
            if not href or href.startswith(("#", "javascript:", "mailto:", "tel:")):
                continue

            parsed = urlparse(href)
            link_domain = parsed.netloc.lower()

            if not link_domain or link_domain == domain:
                internal.append(href)
            else:
                external.append(href)
                for sd in self.SOCIAL_DOMAINS:
                    if sd in link_domain:
                        social.append(sd.split(".")[0].title())
                        break

        return internal, external, social

    def _count_videos(self, elements) -> int:
        """Count video elements including YouTube/Vimeo embeds."""
        count = 0
        for el in elements:
            if el.name == "video":
                count += 1
            elif el.name == "iframe":
                src = el.get("src", "")
                if any(v in src for v in ["youtube", "vimeo", "dailymotion", "wistia"]):
                    count += 1
        return count

    def _count_interactive(self, soup: BeautifulSoup) -> int:
        """Count interactive elements."""
        count = 0
        count += len(soup.find_all("button"))
        count += len(soup.find_all("input"))
        count += len(soup.find_all("select"))
        count += len(soup.find_all("textarea"))
        count += len(soup.find_all(attrs={"onclick": True}))
        count += len(soup.find_all(attrs={"role": "button"}))
        return count

    def _count_ctas(self, soup: BeautifulSoup) -> int:
        """Count call-to-action elements."""
        cta_count = 0
        elements = soup.find_all(["a", "button"])

        for el in elements:
            text = el.get_text(strip=True).lower()
            for pattern in self.CTA_PATTERNS:
                if re.search(pattern, text):
                    cta_count += 1
                    break

        return cta_count

    def _calculate_engagement_score(
        self, total_links, internal, external, images, videos,
        interactive, ctas, social
    ) -> float:
        """Calculate composite engagement score (0-100)."""
        score = 0.0

        # Links (0-20)
        if total_links >= 10:
            score += 15
        elif total_links >= 3:
            score += 10
        if len(internal) >= 5:
            score += 5

        # Media (0-25)
        if images >= 5:
            score += 15
        elif images >= 1:
            score += 8
        if videos >= 1:
            score += 10

        # Interactive (0-20)
        if interactive >= 5:
            score += 20
        elif interactive >= 2:
            score += 12
        elif interactive >= 1:
            score += 5

        # CTAs (0-20)
        if ctas >= 3:
            score += 20
        elif ctas >= 1:
            score += 12

        # Social (0-15)
        if len(social) >= 3:
            score += 15
        elif len(social) >= 1:
            score += 8

        return min(score, 100)

    def _analyze_media_optimization(self, images, soup: BeautifulSoup) -> Dict[str, Any]:
        """Analyze image optimization signals."""
        total = len(images)
        with_alt = sum(1 for img in images if img.get("alt"))
        with_lazy = sum(1 for img in images if img.get("loading") == "lazy")
        with_srcset = sum(1 for img in images if img.get("srcset"))
        webp_count = sum(1 for img in images if ".webp" in (img.get("src", "") + img.get("srcset", "")))

        return {
            "total_images": total,
            "with_alt_text": with_alt,
            "with_lazy_loading": with_lazy,
            "with_srcset": with_srcset,
            "webp_format": webp_count,
            "alt_coverage": round(with_alt / max(total, 1) * 100, 1),
            "optimization_score": round(
                (with_alt + with_lazy + with_srcset) / max(total * 3, 1) * 100, 1
            ),
        }

    def _generate_insight(
        self, total_links, internal, external, images,
        videos, ctas, score, social
    ) -> str:
        """Generate actionable engagement insight."""
        parts = []

        parts.append(
            f"Engagement score: {score:.0f}/100. "
        )

        if ctas >= 3:
            parts.append(
                "Strong CTA presence — the site is actively driving user action. "
                "This signals a conversion-optimized page."
            )
        elif ctas == 0:
            parts.append(
                "No clear CTAs detected. Adding call-to-action buttons like "
                "'Get Started' or 'Learn More' dramatically improves conversion."
            )

        if images >= 5 and videos >= 1:
            parts.append(
                "Rich media content signals high engagement investment. "
                "Visual content increases time-on-page by up to 80%."
            )
        elif images < 2:
            parts.append(
                "Low media content. Adding relevant images and videos "
                "significantly boosts user engagement."
            )

        if internal >= 10:
            parts.append(
                "Strong internal linking — good for SEO and user navigation. "
                "This helps search engines discover more pages."
            )

        if social:
            parts.append(
                f"Social presence on: {', '.join(social[:5])}. "
                "Active social links indicate community engagement strategy."
            )

        return " ".join(parts)

    def _empty_result(self) -> Dict[str, Any]:
        return {
            "total_links": 0, "internal_links": 0, "external_links": 0,
            "link_density": 0, "image_count": 0, "video_count": 0,
            "audio_count": 0, "media_to_text_ratio": 0, "interactive_elements": 0,
            "cta_count": 0, "social_links": [], "engagement_score": 0,
            "media_optimization": {},
            "insight": "Unable to analyze engagement signals.",
        }
