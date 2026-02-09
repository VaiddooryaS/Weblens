"""
WebLens Extra Analyzers - Security, Accessibility, Content Patterns, Social.
Grouped into one module for additional analysis dimensions.
"""
import re
import json
from typing import Dict, Any, List
from bs4 import BeautifulSoup
from urllib.parse import urlparse


class SecurityAnalysisService:
    """Analyzes security posture of a website from public signals."""

    def analyze(self, headers: Dict, url: str, soup: BeautifulSoup = None) -> Dict[str, Any]:
        if not headers:
            return self._empty_result()

        h = {k.lower(): v for k, v in headers.items()}
        is_https = url.startswith("https://")

        hsts = "strict-transport-security" in h
        csp = "content-security-policy" in h
        xfo = "x-frame-options" in h
        xcto = "x-content-type-options" in h
        rp = h.get("referrer-policy", "Not Set")
        pp = "permissions-policy" in h

        # Score
        checks = [is_https, hsts, csp, xfo, xcto, rp != "Not Set", pp]
        score = sum(checks) / len(checks) * 100

        vulns = []
        recs = []

        if not is_https:
            vulns.append("Site not using HTTPS")
            recs.append("Migrate to HTTPS immediately — browsers flag HTTP as 'Not Secure'.")
        if not hsts:
            recs.append("Enable HSTS to prevent protocol downgrade attacks.")
        if not csp:
            recs.append("Implement Content-Security-Policy to prevent XSS attacks.")
        if not xfo:
            recs.append("Add X-Frame-Options to prevent clickjacking.")
        if not xcto:
            recs.append("Add X-Content-Type-Options: nosniff to prevent MIME sniffing.")
        if rp == "Not Set":
            recs.append("Set a Referrer-Policy to control information leakage.")

        insight = (
            f"Security score: {score:.0f}/100. "
            f"{'HTTPS enabled' if is_https else 'WARNING: No HTTPS'}. "
            f"{sum(checks)}/{len(checks)} security headers present. "
            "Strong security headers protect users and build trust — "
            "a weakness here is a competitive advantage for you."
        )

        return {
            "https": is_https, "hsts": hsts, "content_security_policy": csp,
            "x_frame_options": xfo, "x_content_type_options": xcto,
            "referrer_policy": rp, "permissions_policy": pp,
            "security_score": round(score, 1),
            "vulnerabilities": vulns, "recommendations": recs, "insight": insight,
        }

    def _empty_result(self):
        return {
            "https": False, "hsts": False, "content_security_policy": False,
            "x_frame_options": False, "x_content_type_options": False,
            "referrer_policy": "Not Set", "permissions_policy": False,
            "security_score": 0, "vulnerabilities": [], "recommendations": [],
            "insight": "Unable to analyze security.",
        }


class AccessibilityAnalysisService:
    """Analyzes basic accessibility signals from HTML."""

    def analyze(self, soup: BeautifulSoup) -> Dict[str, Any]:
        if not soup:
            return self._empty_result()

        html_tag = soup.find("html")
        has_lang = bool(html_tag and html_tag.get("lang"))

        imgs = soup.find_all("img")
        with_alt = sum(1 for img in imgs if img.get("alt"))
        without_alt = len(imgs) - with_alt

        forms = soup.find_all("form")
        labels = len(soup.find_all("label"))

        aria = len(soup.find_all(attrs={"role": True}))
        skip = bool(soup.find("a", href="#content") or soup.find("a", href="#main") or
                     soup.find("a", {"class": re.compile(r"skip", re.I)}))

        total = 5
        passed = sum([has_lang, with_alt > without_alt, labels > 0, aria > 0, skip])
        score = passed / total * 100

        recs = []
        if not has_lang:
            recs.append("Add lang attribute to <html> tag for screen readers.")
        if without_alt > 0:
            recs.append(f"{without_alt} images missing alt text.")
        if not skip:
            recs.append("Add a skip navigation link for keyboard users.")
        if aria == 0:
            recs.append("Add ARIA landmarks for better screen reader navigation.")

        insight = (
            f"Accessibility score: {score:.0f}/100. "
            f"{'Has' if has_lang else 'Missing'} language declaration. "
            f"{with_alt}/{len(imgs)} images with alt text. "
            "Accessibility is both a legal requirement and SEO ranking factor."
        )

        return {
            "has_lang_attribute": has_lang,
            "images_with_alt": with_alt, "images_without_alt": without_alt,
            "form_labels": labels, "aria_landmarks": aria,
            "skip_navigation": skip, "color_contrast_hints": [],
            "accessibility_score": round(score, 1),
            "recommendations": recs, "insight": insight,
        }

    def _empty_result(self):
        return {
            "has_lang_attribute": False, "images_with_alt": 0,
            "images_without_alt": 0, "form_labels": 0, "aria_landmarks": 0,
            "skip_navigation": False, "color_contrast_hints": [],
            "accessibility_score": 0, "recommendations": [],
            "insight": "Unable to analyze accessibility.",
        }


class ContentPatternsService:
    """Analyzes content patterns, freshness, and strategy signals."""

    def analyze(self, soup: BeautifulSoup, text: str, url: str) -> Dict[str, Any]:
        if not soup:
            return self._empty_result()

        freshness = self._detect_freshness(soup)
        frequency = self._detect_update_frequency(soup)
        categories = self._detect_categories(soup, text)
        popular = self._detect_popular_content(soup)
        length_cat = self._categorize_length(text)
        media_strategy = self._analyze_media_strategy(soup)
        monetization = self._detect_monetization(soup, str(soup).lower())

        insight = (
            f"Content freshness: {freshness}. "
            f"Update frequency: {frequency}. "
            f"Content length: {length_cat}. "
            f"Media strategy: {media_strategy}. "
            "Understanding content patterns reveals the competitor's content strategy "
            "and publishing cadence."
        )

        return {
            "content_freshness": freshness,
            "update_frequency_hints": frequency,
            "content_categories": categories,
            "popular_content_signals": popular,
            "content_length_category": length_cat,
            "multimedia_strategy": media_strategy,
            "content_monetization": monetization,
            "insight": insight,
        }

    def _detect_freshness(self, soup: BeautifulSoup) -> str:
        time_tags = soup.find_all("time")
        meta_modified = soup.find("meta", {"property": "article:modified_time"})
        meta_published = soup.find("meta", {"property": "article:published_time"})

        if meta_modified:
            return f"Last modified: {meta_modified.get('content', 'Unknown')}"
        elif meta_published:
            return f"Published: {meta_published.get('content', 'Unknown')}"
        elif time_tags:
            return f"Has {len(time_tags)} timestamps"
        return "Unknown"

    def _detect_update_frequency(self, soup: BeautifulSoup) -> str:
        dates = soup.find_all("time", datetime=True)
        if len(dates) > 5:
            return "Frequent updates (many dated entries)"
        elif len(dates) > 1:
            return "Regular updates"
        elif len(dates) == 1:
            return "Single dated entry"
        return "Unknown"

    def _detect_categories(self, soup: BeautifulSoup, text: str) -> List[str]:
        cats = set()
        for a in soup.find_all("a", href=True):
            href = a["href"].lower()
            for cat in ["blog", "news", "product", "docs", "pricing", "about",
                        "contact", "faq", "support", "careers", "api"]:
                if f"/{cat}" in href:
                    cats.add(cat.title())
        return list(cats)[:10]

    def _detect_popular_content(self, soup: BeautifulSoup) -> List[Dict]:
        signals = []
        for article in soup.find_all("article")[:5]:
            title = article.find(["h1", "h2", "h3"])
            link = article.find("a", href=True)
            if title:
                signals.append({
                    "title": title.get_text(strip=True)[:100],
                    "url": link["href"][:200] if link else "",
                    "type": "Article",
                })

        # Also check for popular/trending sections
        for section in soup.find_all(["section", "div"]):
            cls = " ".join(section.get("class", []))
            if any(w in cls.lower() for w in ["popular", "trending", "featured", "recent"]):
                items = section.find_all(["a", "h3", "h4"])[:3]
                for item in items:
                    text = item.get_text(strip=True)[:100]
                    if text and len(text) > 10:
                        signals.append({"title": text, "url": "", "type": "Featured"})

        return signals[:10]

    def _categorize_length(self, text: str) -> str:
        words = len(text.split())
        if words > 3000:
            return "Long-form (3000+ words)"
        elif words > 1500:
            return "Standard (1500-3000 words)"
        elif words > 500:
            return "Medium (500-1500 words)"
        elif words > 100:
            return "Short (100-500 words)"
        return "Minimal (< 100 words)"

    def _analyze_media_strategy(self, soup: BeautifulSoup) -> str:
        imgs = len(soup.find_all("img"))
        videos = len(soup.find_all(["video", "iframe"]))

        if videos > 2 and imgs > 5:
            return "Rich multimedia (images + videos)"
        elif videos > 0:
            return "Video-enhanced"
        elif imgs > 10:
            return "Image-heavy"
        elif imgs > 3:
            return "Moderate visual content"
        return "Text-focused"

    def _detect_monetization(self, soup: BeautifulSoup, html: str) -> List[str]:
        methods = []
        if any(s in html for s in ["adsense", "adsbygoogle", "doubleclick"]):
            methods.append("Display Advertising (Google)")
        if any(s in html for s in ["affiliate", "amzn.to", "partner-link"]):
            methods.append("Affiliate Marketing")
        if any(s in html for s in ["paywall", "premium", "subscriber"]):
            methods.append("Subscription/Paywall")
        if any(s in html for s in ["donate", "patreon", "ko-fi", "buymeacoffee"]):
            methods.append("Donations")
        if any(s in html for s in ["sponsor", "sponsored"]):
            methods.append("Sponsorships")
        return methods if methods else ["None detected"]

    def _empty_result(self):
        return {
            "content_freshness": "Unknown", "update_frequency_hints": "Unknown",
            "content_categories": [], "popular_content_signals": [],
            "content_length_category": "Unknown", "multimedia_strategy": "Unknown",
            "content_monetization": [], "insight": "Unable to analyze content patterns.",
        }


class SocialSignalsService:
    """Analyzes social media presence and sharing signals."""

    SOCIAL_PLATFORMS = {
        "facebook.com": "Facebook", "twitter.com": "Twitter", "x.com": "X (Twitter)",
        "linkedin.com": "LinkedIn", "instagram.com": "Instagram",
        "youtube.com": "YouTube", "tiktok.com": "TikTok",
        "pinterest.com": "Pinterest", "github.com": "GitHub",
        "discord.gg": "Discord", "discord.com": "Discord",
        "t.me": "Telegram", "reddit.com": "Reddit", "medium.com": "Medium",
    }

    def analyze(self, soup: BeautifulSoup, url: str) -> Dict[str, Any]:
        if not soup:
            return self._empty_result()

        platforms = self._detect_platforms(soup)
        share_buttons = self._detect_share_buttons(soup)
        og = bool(soup.find("meta", {"property": "og:title"}))
        tc = bool(soup.find("meta", {"name": "twitter:card"}))

        social_proof = self._detect_social_proof(soup)
        community = self._detect_community(soup)

        insight = (
            f"Found {len(platforms)} social platform links. "
            f"{'Share buttons present' if share_buttons else 'No share buttons detected'}. "
            f"OG tags: {'Complete' if og else 'Missing'}. "
            "Social presence indicates audience engagement strategy and brand maturity."
        )

        return {
            "social_platforms": platforms,
            "share_buttons": share_buttons,
            "open_graph_complete": og,
            "twitter_card_complete": tc,
            "social_proof_elements": social_proof,
            "community_signals": community,
            "insight": insight,
        }

    def _detect_platforms(self, soup: BeautifulSoup) -> List[Dict[str, str]]:
        results = []
        seen = set()
        for a in soup.find_all("a", href=True):
            href = a["href"].lower()
            for domain, name in self.SOCIAL_PLATFORMS.items():
                if domain in href and name not in seen:
                    seen.add(name)
                    results.append({"platform": name, "url": a["href"][:200]})
        return results

    def _detect_share_buttons(self, soup: BeautifulSoup) -> bool:
        html = str(soup).lower()
        share_indicators = [
            "share", "addtoany", "sharethis", "social-share",
            "share-button", "shareaholic", "addthis",
        ]
        return any(s in html for s in share_indicators)

    def _detect_social_proof(self, soup: BeautifulSoup) -> List[str]:
        proofs = []
        html = str(soup).lower()
        if any(w in html for w in ["testimonial", "review", "rating"]):
            proofs.append("Customer testimonials/reviews")
        if any(w in html for w in ["trust-badge", "trusted by", "as seen"]):
            proofs.append("Trust badges / press mentions")
        if any(w in html for w in ["client-logo", "partner-logo", "featured in"]):
            proofs.append("Client/partner logos")
        if any(w in html for w in ["case-study", "success-story"]):
            proofs.append("Case studies / success stories")
        return proofs

    def _detect_community(self, soup: BeautifulSoup) -> List[str]:
        signals = []
        html = str(soup).lower()
        if "comment" in html:
            signals.append("Comments section")
        if any(w in html for w in ["newsletter", "subscribe", "mailing"]):
            signals.append("Newsletter signup")
        if any(w in html for w in ["forum", "community", "discussion"]):
            signals.append("Community/Forum")
        if any(w in html for w in ["slack", "discord"]):
            signals.append("Real-time community (Slack/Discord)")
        return signals

    def _empty_result(self):
        return {
            "social_platforms": [], "share_buttons": False,
            "open_graph_complete": False, "twitter_card_complete": False,
            "social_proof_elements": [], "community_signals": [],
            "insight": "Unable to analyze social signals.",
        }
