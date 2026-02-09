"""
WebLens Backend Exposure Service.
Discovers embedded JSON, APIs, infrastructure headers, robots.txt, sitemap.xml.
Attempts to reverse-engineer APIs and discover hidden endpoints.
"""
import re
import json
from typing import Dict, Any, List
from urllib.parse import urlparse
from bs4 import BeautifulSoup


class BackendExposureService:
    """Discovers backend technologies, APIs, and infrastructure signals."""

    # Patterns that hint at API endpoints
    API_PATTERNS = [
        r'["\'](?:https?:)?//[^"\']*?/api/[^"\']*?["\']',
        r'["\'](?:https?:)?//[^"\']*?/v[1-9]/[^"\']*?["\']',
        r'["\'](?:https?:)?//[^"\']*?/graphql[^"\']*?["\']',
        r'["\'](?:https?:)?//[^"\']*?/rest/[^"\']*?["\']',
        r'["\'](?:https?:)?//[^"\']*?/wp-json/[^"\']*?["\']',
        r'fetch\s*\(\s*["\'][^"\']+["\']',
        r'axios\.\w+\s*\(\s*["\'][^"\']+["\']',
        r'XMLHttpRequest.*?open\s*\([^,]+,\s*["\'][^"\']+["\']',
    ]

    SECURITY_HEADERS = [
        "strict-transport-security",
        "content-security-policy",
        "x-frame-options",
        "x-content-type-options",
        "x-xss-protection",
        "referrer-policy",
        "permissions-policy",
        "cross-origin-opener-policy",
        "cross-origin-embedder-policy",
    ]

    def analyze(
        self, soup: BeautifulSoup, html: str, headers: Dict,
        url: str, robots_data: Dict, sitemap_data: Dict, cookies: List
    ) -> Dict[str, Any]:
        """Perform comprehensive backend exposure analysis."""
        if not soup and not html:
            return self._empty_result()

        # Embedded JSON discovery
        embedded_json = self._discover_embedded_json(soup, html)

        # API references
        api_refs = self._discover_api_references(html, soup)

        # GraphQL hints
        graphql = self._discover_graphql(html, soup)

        # HTTP headers analysis
        http_headers = {k: v for k, v in headers.items()} if headers else {}

        # Security headers
        security = self._analyze_security_headers(headers)

        # Server info
        server = headers.get("server", headers.get("Server", "Unknown"))

        # CDN detection
        cdn = self._detect_cdn(headers)

        # Infrastructure signals
        infra = self._detect_infrastructure(headers, html, soup)

        # Cookies analysis
        cookies_analysis = self._analyze_cookies(cookies)

        # Exposed endpoints
        endpoints = self._extract_endpoints(html, url)

        # Insight
        insight = self._generate_insight(
            embedded_json, api_refs, graphql, robots_data,
            sitemap_data, security, server, cdn, endpoints
        )

        return {
            "embedded_json": embedded_json[:10],
            "api_references": api_refs[:15],
            "graphql_hints": graphql,
            "robots_txt": robots_data,
            "sitemap_info": sitemap_data,
            "http_headers": dict(list(http_headers.items())[:30]),
            "security_headers": security,
            "server_info": str(server)[:200],
            "cdn_detected": cdn,
            "infrastructure_signals": infra[:15],
            "cookies_analysis": cookies_analysis[:10],
            "exposed_endpoints": endpoints[:20],
            "insight": insight,
        }

    def _discover_embedded_json(self, soup: BeautifulSoup, html: str) -> List[Dict]:
        """Find embedded JSON-LD, application/json, and data attributes."""
        results = []

        if soup:
            # JSON-LD structured data
            for script in soup.find_all("script", type="application/ld+json"):
                try:
                    data = json.loads(script.string or "{}")
                    results.append({
                        "type": "JSON-LD",
                        "schema_type": data.get("@type", "Unknown"),
                        "preview": json.dumps(data)[:300],
                        "significance": "Structured data for rich search results",
                    })
                except (json.JSONDecodeError, TypeError):
                    pass

            # Next.js __NEXT_DATA__
            next_data = soup.find("script", id="__NEXT_DATA__")
            if next_data:
                try:
                    data = json.loads(next_data.string or "{}")
                    build_id = data.get("buildId", "Unknown")
                    props_keys = list(data.get("props", {}).get("pageProps", {}).keys())[:5]
                    results.append({
                        "type": "Next.js Data",
                        "schema_type": "Next.js SSR Props",
                        "preview": f"Build: {build_id}, Keys: {props_keys}",
                        "significance": "Server-side rendered React app — exposes build info and page props",
                    })
                except (json.JSONDecodeError, TypeError):
                    pass

            # Nuxt.js data
            nuxt_data = soup.find("script", id="__NUXT__") or soup.find("script", string=re.compile(r"window\.__NUXT__"))
            if nuxt_data:
                results.append({
                    "type": "Nuxt.js Data",
                    "schema_type": "Nuxt SSR State",
                    "preview": str(nuxt_data.string)[:300] if nuxt_data.string else "",
                    "significance": "Vue.js SSR framework — reveals app state hydration",
                })

            # Application JSON scripts
            for script in soup.find_all("script", type="application/json"):
                if script.get("id", "").startswith("__"):
                    continue
                try:
                    data = json.loads(script.string or "{}")
                    results.append({
                        "type": "Embedded JSON",
                        "schema_type": "App Data",
                        "preview": json.dumps(data)[:300],
                        "significance": "Application data embedded in page",
                    })
                except (json.JSONDecodeError, TypeError):
                    pass

        # State hydration patterns
        patterns = [
            (r'window\.__INITIAL_STATE__\s*=\s*({.+?});', "Initial State"),
            (r'window\.__APP_DATA__\s*=\s*({.+?});', "App Data"),
            (r'window\.initialData\s*=\s*({.+?});', "Initial Data"),
        ]
        for pattern, label in patterns:
            match = re.search(pattern, html[:50000], re.DOTALL)
            if match:
                try:
                    preview = match.group(1)[:300]
                    results.append({
                        "type": "State Hydration",
                        "schema_type": label,
                        "preview": preview,
                        "significance": f"Client state hydration — reveals {label.lower()} structure",
                    })
                except Exception:
                    pass

        return results

    def _discover_api_references(self, html: str, soup: BeautifulSoup) -> List[Dict]:
        """Discover API endpoints referenced in HTML/JS."""
        results = []
        seen = set()

        for pattern in self.API_PATTERNS:
            matches = re.findall(pattern, html[:100000])
            for match in matches:
                # Clean the match
                clean = re.sub(r'^["\']|["\']$', '', match)
                clean = re.sub(r'^(fetch|axios\.\w+)\s*\(\s*["\']', '', clean)
                clean = clean.strip("'\"")

                if clean not in seen and len(clean) < 200:
                    seen.add(clean)
                    api_type = "REST API"
                    if "graphql" in clean.lower():
                        api_type = "GraphQL"
                    elif "wp-json" in clean.lower():
                        api_type = "WordPress REST API"

                    results.append({
                        "endpoint": clean[:200],
                        "type": api_type,
                        "method": "GET (inferred)",
                        "significance": f"Discovered {api_type} endpoint",
                    })

        # Look for API base URLs in meta tags or script configs
        if soup:
            for meta in soup.find_all("meta"):
                content = meta.get("content", "")
                if "/api" in content or "api." in content:
                    if content not in seen:
                        seen.add(content)
                        results.append({
                            "endpoint": content[:200],
                            "type": "Meta-referenced API",
                            "method": "Unknown",
                            "significance": "API URL found in meta tags",
                        })

        return results

    def _discover_graphql(self, html: str, soup: BeautifulSoup) -> List[str]:
        """Detect GraphQL usage hints."""
        hints = []

        if "graphql" in html.lower():
            hints.append("GraphQL endpoint detected in page source")

        if "__typename" in html:
            hints.append("GraphQL __typename fields found — confirms GraphQL usage")

        if "query {" in html or "mutation {" in html:
            hints.append("GraphQL query/mutation patterns found in inline scripts")

        if soup:
            for script in soup.find_all("script", src=True):
                if "graphql" in script["src"].lower():
                    hints.append(f"GraphQL client library loaded: {script['src'][:100]}")

        return hints

    def _analyze_security_headers(self, headers: Dict) -> Dict[str, Any]:
        """Analyze security-related HTTP headers."""
        result = {}
        headers_lower = {k.lower(): v for k, v in (headers or {}).items()}

        for header in self.SECURITY_HEADERS:
            present = header in headers_lower
            result[header] = {
                "present": present,
                "value": headers_lower.get(header, "Not set")[:200] if present else "Not set",
            }

        # Calculate security score
        present_count = sum(1 for h in result.values() if h["present"])
        result["security_score"] = round(present_count / len(self.SECURITY_HEADERS) * 100, 1)

        return result

    def _detect_cdn(self, headers: Dict) -> str:
        """Detect CDN from headers."""
        headers_lower = {k.lower(): v.lower() for k, v in (headers or {}).items()}

        cdn_signals = {
            "cloudflare": ["cf-ray", "cf-cache-status"],
            "Cloudflare": ["server"],
            "Fastly": ["x-served-by", "x-cache"],
            "Akamai": ["x-akamai-transformed"],
            "AWS CloudFront": ["x-amz-cf-id", "x-amz-cf-pop"],
            "Vercel": ["x-vercel-id", "x-vercel-cache"],
            "Netlify": ["x-nf-request-id"],
            "Google Cloud CDN": ["x-goog-"],
            "Azure CDN": ["x-azure-ref"],
        }

        for cdn_name, signal_headers in cdn_signals.items():
            for sig in signal_headers:
                if sig in headers_lower:
                    return cdn_name
                for key in headers_lower:
                    if sig in key:
                        return cdn_name

        server = headers_lower.get("server", "")
        if "cloudflare" in server:
            return "Cloudflare"
        if "nginx" in server:
            return "Nginx (possibly self-hosted)"
        if "apache" in server:
            return "Apache (possibly self-hosted)"

        return "Unknown"

    def _detect_infrastructure(self, headers: Dict, html: str, soup: BeautifulSoup) -> List[str]:
        """Detect infrastructure signals."""
        signals = []
        headers_lower = {k.lower(): v for k, v in (headers or {}).items()}

        # Power headers
        powered = headers_lower.get("x-powered-by", "")
        if powered:
            signals.append(f"X-Powered-By: {powered}")

        # Server
        server = headers_lower.get("server", "")
        if server:
            signals.append(f"Server: {server}")

        # Generator meta
        if soup:
            gen = soup.find("meta", {"name": "generator"})
            if gen:
                signals.append(f"Generator: {gen.get('content', 'Unknown')}")

        # Caching
        cache_control = headers_lower.get("cache-control", "")
        if cache_control:
            signals.append(f"Cache-Control: {cache_control[:100]}")

        # Compression
        encoding = headers_lower.get("content-encoding", "")
        if encoding:
            signals.append(f"Compression: {encoding}")

        # HTTP/2 or HTTP/3 hints
        alt_svc = headers_lower.get("alt-svc", "")
        if "h3" in alt_svc:
            signals.append("HTTP/3 (QUIC) supported")
        elif "h2" in alt_svc:
            signals.append("HTTP/2 supported via Alt-Svc")

        return signals

    def _analyze_cookies(self, cookies: List) -> List[Dict]:
        """Analyze cookies for tracking and functionality signals."""
        results = []
        for cookie in (cookies or []):
            purpose = "Unknown"
            name = cookie.get("name", "").lower()

            if any(t in name for t in ["_ga", "_gid", "analytics", "_fbp"]):
                purpose = "Analytics/Tracking"
            elif any(t in name for t in ["session", "sess", "sid"]):
                purpose = "Session Management"
            elif any(t in name for t in ["auth", "token", "jwt"]):
                purpose = "Authentication"
            elif any(t in name for t in ["csrf", "xsrf"]):
                purpose = "Security (CSRF)"
            elif any(t in name for t in ["consent", "cookie", "gdpr"]):
                purpose = "Cookie Consent"

            results.append({
                "name": cookie.get("name", ""),
                "domain": cookie.get("domain", ""),
                "secure": cookie.get("secure", False),
                "purpose": purpose,
            })

        return results

    def _extract_endpoints(self, html: str, url: str) -> List[str]:
        """Extract potential API endpoints from JavaScript."""
        endpoints = set()
        base = urlparse(url).netloc

        # Look for fetch/axios calls
        patterns = [
            r'["\'](\/api\/[^"\'?\s]+)',
            r'["\'](\/v[1-9]\/[^"\'?\s]+)',
            r'["\'](\/graphql[^"\'?\s]*)',
            r'["\'](\/wp-json\/[^"\'?\s]+)',
            r'["\'](\/rest\/[^"\'?\s]+)',
            r'["\'](\/data\/[^"\'?\s]+)',
            r'["\'](\/_next\/data\/[^"\'?\s]+)',
        ]

        for pattern in patterns:
            matches = re.findall(pattern, html[:100000])
            for m in matches:
                if len(m) < 200:
                    endpoints.add(m)

        return sorted(list(endpoints))

    def _generate_insight(
        self, json_data, apis, graphql, robots, sitemap,
        security, server, cdn, endpoints
    ) -> str:
        """Generate backend exposure insight."""
        parts = []

        if json_data:
            parts.append(
                f"Found {len(json_data)} embedded data structure(s) — these reveal "
                "the site's internal data model and can be used to understand content structure. "
            )

        if apis:
            parts.append(
                f"Discovered {len(apis)} API reference(s). These endpoints can reveal "
                "the application's architecture and data flow patterns. "
            )

        if graphql:
            parts.append("GraphQL detected — the site uses a modern query-based API architecture. ")

        if endpoints:
            parts.append(
                f"{len(endpoints)} internal endpoint(s) found in JavaScript — "
                "these map the site's backend routes. "
            )

        if robots and robots.get("exists"):
            sitemap_count = len(robots.get("sitemaps", []))
            parts.append(
                f"robots.txt exists with {sitemap_count} sitemap(s). "
                "This reveals SEO strategy and crawling preferences. "
            )

        if sitemap and sitemap.get("exists"):
            parts.append(
                f"Sitemap has {sitemap.get('url_count', 0)} URLs — "
                "this reveals the site's content scale and structure. "
            )

        sec_score = security.get("security_score", 0)
        if sec_score >= 70:
            parts.append("Strong security headers — indicates security-conscious development. ")
        elif sec_score >= 40:
            parts.append("Moderate security headers — some protections in place. ")
        else:
            parts.append("Weak security headers — consider this a competitive advantage if yours are stronger. ")

        if cdn != "Unknown":
            parts.append(f"CDN: {cdn}. ")

        return " ".join(parts) if parts else "Limited backend exposure detected."

    def _empty_result(self) -> Dict[str, Any]:
        return {
            "embedded_json": [], "api_references": [], "graphql_hints": [],
            "robots_txt": None, "sitemap_info": None, "http_headers": {},
            "security_headers": {}, "server_info": "Unknown", "cdn_detected": "Unknown",
            "infrastructure_signals": [], "cookies_analysis": [], "exposed_endpoints": [],
            "insight": "Unable to analyze backend exposure.",
        }
