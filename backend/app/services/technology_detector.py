"""
WebLens Technology Detection Service.
Detects frameworks, CMS, libraries, analytics, and hosting from HTML & headers.
"""
import re
from typing import Dict, Any, List
from bs4 import BeautifulSoup


class TechnologyDetectorService:
    """Detects technologies used by a website."""

    # Technology signatures
    TECH_SIGNATURES = {
        # JavaScript Frameworks
        "React": {
            "scripts": ["react", "react-dom", "reactjs"],
            "html": ["data-reactroot", "data-reactid", "__NEXT_DATA__", "_react"],
            "headers": [],
        },
        "Vue.js": {
            "scripts": ["vue.js", "vue.min.js", "vuejs", "vue@"],
            "html": ["data-v-", "__vue__", "v-cloak", "data-vue"],
            "headers": [],
        },
        "Angular": {
            "scripts": ["angular", "ng-"],
            "html": ["ng-app", "ng-controller", "ng-model", "_ngcontent", "ng-version"],
            "headers": [],
        },
        "Svelte": {
            "scripts": ["svelte"],
            "html": ["__svelte"],
            "headers": [],
        },
        "jQuery": {
            "scripts": ["jquery", "jquery.min.js"],
            "html": [],
            "headers": [],
        },
        # CSS Frameworks
        "Tailwind CSS": {
            "scripts": [],
            "html": ["tailwind", "tw-"],
            "headers": [],
        },
        "Bootstrap": {
            "scripts": ["bootstrap"],
            "html": ["bootstrap", "btn-primary", "container-fluid", "navbar-"],
            "headers": [],
        },
        "Material UI": {
            "scripts": ["material-ui", "mui"],
            "html": ["MuiButton", "MuiTypography", "makeStyles"],
            "headers": [],
        },
        # CMS
        "WordPress": {
            "scripts": ["wp-content", "wp-includes"],
            "html": ["wp-content", "wp-json", "wordpress"],
            "headers": ["x-powered-by: wordpress"],
        },
        "Shopify": {
            "scripts": ["shopify", "cdn.shopify.com"],
            "html": ["shopify", "myshopify"],
            "headers": ["x-shopify"],
        },
        "Wix": {
            "scripts": ["wix.com", "parastorage"],
            "html": ["wix", "static.wixstatic.com"],
            "headers": [],
        },
        "Squarespace": {
            "scripts": ["squarespace"],
            "html": ["squarespace", "sqs-"],
            "headers": [],
        },
        "Webflow": {
            "scripts": ["webflow"],
            "html": ["webflow", "w-"],
            "headers": [],
        },
        "Ghost": {
            "scripts": ["ghost"],
            "html": ["ghost", "ghost-"],
            "headers": ["x-ghost-"],
        },
        # Frameworks
        "Next.js": {
            "scripts": ["_next/"],
            "html": ["__NEXT_DATA__", "_next/static"],
            "headers": ["x-nextjs"],
        },
        "Nuxt.js": {
            "scripts": ["_nuxt/"],
            "html": ["__NUXT__", "_nuxt/"],
            "headers": [],
        },
        "Gatsby": {
            "scripts": ["gatsby"],
            "html": ["gatsby", "___gatsby"],
            "headers": ["x-gatsby"],
        },
        # Analytics
        "Google Analytics": {
            "scripts": ["google-analytics.com", "gtag", "googletagmanager", "ga.js", "analytics.js"],
            "html": ["google-analytics", "gtag", "UA-", "G-"],
            "headers": [],
        },
        "Google Tag Manager": {
            "scripts": ["googletagmanager.com"],
            "html": ["GTM-"],
            "headers": [],
        },
        "Facebook Pixel": {
            "scripts": ["facebook.net", "fbevents"],
            "html": ["fbq(", "facebook pixel"],
            "headers": [],
        },
        "Hotjar": {
            "scripts": ["hotjar"],
            "html": ["hotjar", "_hjSettings"],
            "headers": [],
        },
        "Mixpanel": {
            "scripts": ["mixpanel"],
            "html": ["mixpanel"],
            "headers": [],
        },
        # Hosting
        "Vercel": {
            "scripts": [],
            "html": [],
            "headers": ["x-vercel"],
        },
        "Netlify": {
            "scripts": [],
            "html": [],
            "headers": ["x-nf-request-id"],
        },
        "AWS": {
            "scripts": ["amazonaws.com"],
            "html": [],
            "headers": ["x-amz", "amazons3"],
        },
        "Heroku": {
            "scripts": [],
            "html": [],
            "headers": ["x-heroku"],
        },
    }

    def analyze(self, soup: BeautifulSoup, html: str, headers: Dict) -> Dict[str, Any]:
        """Detect technologies used by the website."""
        if not soup and not html:
            return self._empty_result()

        html_lower = html.lower() if html else ""
        headers_str = " ".join(f"{k}: {v}" for k, v in (headers or {}).items()).lower()

        detected = []
        frameworks = []
        cms = "Unknown"
        js_libs = []
        css_fw = []
        analytics = []
        advertising = []
        hosting = []
        tag_managers = []
        payment = []

        for tech_name, signatures in self.TECH_SIGNATURES.items():
            matched = False

            # Check scripts
            if soup:
                for script in soup.find_all("script", src=True):
                    src = script["src"].lower()
                    for sig in signatures["scripts"]:
                        if sig in src:
                            matched = True
                            break
                    if matched:
                        break

            # Check HTML content
            if not matched:
                for sig in signatures["html"]:
                    if sig.lower() in html_lower:
                        matched = True
                        break

            # Check headers
            if not matched:
                for sig in signatures["headers"]:
                    if sig in headers_str:
                        matched = True
                        break

            if matched:
                category = self._categorize_tech(tech_name)
                confidence = 0.8 if len([s for s in signatures["html"] if s.lower() in html_lower]) > 1 else 0.6

                detected.append({
                    "name": tech_name,
                    "category": category,
                    "confidence": confidence,
                })

                # Categorize
                if category == "CMS":
                    cms = tech_name
                elif category == "JavaScript Framework":
                    frameworks.append(tech_name)
                elif category == "JavaScript Library":
                    js_libs.append(tech_name)
                elif category == "CSS Framework":
                    css_fw.append(tech_name)
                elif category == "Analytics":
                    analytics.append(tech_name)
                elif category == "Advertising":
                    advertising.append(tech_name)
                elif category == "Hosting":
                    hosting.append(tech_name)
                elif category == "Tag Manager":
                    tag_managers.append(tech_name)

        # Detect payment processors
        payment = self._detect_payment(html_lower, soup)

        # Programming language hints
        lang_hints = self._detect_languages(html_lower, headers)

        # Server technology
        server = headers.get("server", headers.get("Server", "Unknown")) if headers else "Unknown"

        # CDN
        cdn = self._detect_cdn_from_resources(soup) if soup else "Unknown"

        # Insight
        insight = self._generate_insight(
            detected, frameworks, cms, analytics, hosting, server
        )

        return {
            "frameworks": frameworks,
            "cms": cms,
            "javascript_libraries": js_libs,
            "css_frameworks": css_fw,
            "analytics_tools": analytics,
            "advertising": advertising,
            "hosting_hints": hosting,
            "cdn": cdn,
            "server_technology": str(server)[:200],
            "programming_language_hints": lang_hints,
            "tag_managers": tag_managers,
            "payment_processors": payment,
            "detected_technologies": detected,
            "insight": insight,
        }

    def _categorize_tech(self, name: str) -> str:
        """Categorize a technology."""
        cms_names = ["WordPress", "Shopify", "Wix", "Squarespace", "Webflow", "Ghost"]
        frameworks = ["React", "Vue.js", "Angular", "Svelte", "Next.js", "Nuxt.js", "Gatsby"]
        css_names = ["Tailwind CSS", "Bootstrap", "Material UI"]
        analytics_names = ["Google Analytics", "Hotjar", "Mixpanel", "Facebook Pixel"]
        hosting_names = ["Vercel", "Netlify", "AWS", "Heroku"]
        tag_names = ["Google Tag Manager"]

        if name in cms_names:
            return "CMS"
        elif name in frameworks:
            return "JavaScript Framework"
        elif name == "jQuery":
            return "JavaScript Library"
        elif name in css_names:
            return "CSS Framework"
        elif name in analytics_names:
            return "Analytics"
        elif name in hosting_names:
            return "Hosting"
        elif name in tag_names:
            return "Tag Manager"
        else:
            return "Other"

    def _detect_payment(self, html: str, soup: BeautifulSoup) -> List[str]:
        """Detect payment processors."""
        payments = []
        signals = {
            "Stripe": ["stripe.com", "stripe.js", "stripe-"],
            "PayPal": ["paypal.com", "paypal-"],
            "Square": ["squareup.com", "square-"],
            "Razorpay": ["razorpay.com"],
            "Braintree": ["braintree"],
        }

        for name, sigs in signals.items():
            if any(s in html for s in sigs):
                payments.append(name)

        return payments

    def _detect_languages(self, html: str, headers: Dict) -> List[str]:
        """Detect programming language hints."""
        langs = []
        headers_lower = {k.lower(): v.lower() for k, v in (headers or {}).items()}
        powered = headers_lower.get("x-powered-by", "")

        if "php" in powered or "php" in html:
            langs.append("PHP")
        if "asp.net" in powered:
            langs.append("ASP.NET")
        if "express" in powered:
            langs.append("Node.js")
        if "python" in powered or "django" in html or "flask" in html:
            langs.append("Python")
        if "_next" in html:
            langs.append("Node.js (Next.js)")
        if "rails" in html or "ruby" in powered:
            langs.append("Ruby")

        return langs if langs else ["Unknown"]

    def _detect_cdn_from_resources(self, soup: BeautifulSoup) -> str:
        """Detect CDN from resource URLs."""
        cdn_patterns = {
            "Cloudflare": "cdnjs.cloudflare.com",
            "jsDelivr": "cdn.jsdelivr.net",
            "unpkg": "unpkg.com",
            "Google CDN": "ajax.googleapis.com",
            "AWS CloudFront": "cloudfront.net",
            "Akamai": "akamaized.net",
        }

        for script in soup.find_all(["script", "link"], src=True):
            src = script.get("src", "") or script.get("href", "")
            for cdn_name, pattern in cdn_patterns.items():
                if pattern in src:
                    return cdn_name

        for link in soup.find_all("link", href=True):
            href = link.get("href", "")
            for cdn_name, pattern in cdn_patterns.items():
                if pattern in href:
                    return cdn_name

        return "Unknown"

    def _generate_insight(
        self, detected, frameworks, cms, analytics, hosting, server
    ) -> str:
        """Generate technology insight."""
        parts = []

        if detected:
            parts.append(
                f"Detected {len(detected)} technologies. "
            )

        if frameworks:
            parts.append(
                f"Frontend built with: {', '.join(frameworks)}. "
                "Knowing a competitor's tech stack helps estimate their development "
                "velocity and hiring needs."
            )

        if cms != "Unknown":
            parts.append(
                f"Uses {cms} as CMS. "
                "This reveals their content management approach and potential limitations."
            )

        if analytics:
            parts.append(
                f"Analytics: {', '.join(analytics)}. "
                "This shows they're data-driven and tracking user behavior."
            )

        if not parts:
            parts.append("Limited technology signals detected. The site may use custom solutions.")

        return " ".join(parts)

    def _empty_result(self) -> Dict[str, Any]:
        return {
            "frameworks": [], "cms": "Unknown", "javascript_libraries": [],
            "css_frameworks": [], "analytics_tools": [], "advertising": [],
            "hosting_hints": [], "cdn": "Unknown", "server_technology": "Unknown",
            "programming_language_hints": [], "tag_managers": [],
            "payment_processors": [], "detected_technologies": [],
            "insight": "Unable to detect technologies.",
        }
