"""
WebLens URL Fetcher - Responsible for fetching and parsing web content.
Handles robots.txt checking, HTTP headers, and content extraction.
"""
import time
import re
from typing import Optional, Dict, Any, Tuple
from urllib.parse import urlparse, urljoin, parse_qs, urlunparse
import requests
from bs4 import BeautifulSoup
from app.config import REQUEST_TIMEOUT, MAX_CONTENT_LENGTH, USER_AGENT


class WebFetcher:
    """Fetches and parses web content with safety checks."""

    # Common tracking parameters to strip from URLs
    TRACKING_PARAMS = {
        'utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content',
        'gclid', 'fbclid', 'msclkid', 'mc_cid', 'mc_eid',
        'gbraid', 'wbraid', '_ga', 'gad_source', 'gad_campaignid',
        'dclid', 'zanpid', 'affiliate_id', 'campaign_id', 'ad_id',
    }

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
            "Accept-Encoding": "gzip, deflate",
            "Connection": "keep-alive",
        })

    def normalize_url(self, url: str) -> str:
        """
        Normalize URL by removing tracking parameters and cleaning up.
        This ensures consistent analysis regardless of marketing parameters.
        """
        try:
            # Parse the URL
            parsed = urlparse(url)
            
            # Ensure scheme is present
            if not parsed.scheme:
                url = 'https://' + url
                parsed = urlparse(url)
            
            # Parse query parameters
            query_params = parse_qs(parsed.query, keep_blank_values=True)
            
            # Remove tracking parameters
            cleaned_params = {
                k: v for k, v in query_params.items() 
                if k.lower() not in self.TRACKING_PARAMS
            }
            
            # Reconstruct query string
            if cleaned_params:
                # Flatten the query params (parse_qs returns lists)
                query_pairs = []
                for k, v_list in cleaned_params.items():
                    for v in v_list:
                        query_pairs.append(f"{k}={v}" if v else k)
                new_query = '&'.join(query_pairs)
            else:
                new_query = ''
            
            # Reconstruct URL
            normalized = urlunparse((
                parsed.scheme,
                parsed.netloc,
                parsed.path or '/',
                parsed.params,
                new_query,
                ''  # Remove fragment
            ))
            
            return normalized
            
        except Exception as e:
            # If normalization fails, return original URL
            print(f"[WebLens] URL normalization failed: {e}")
            return url

    def validate_url(self, url: str) -> Tuple[bool, str]:
        """
        Validate URL format and accessibility.
        Returns (is_valid, error_message)
        """
        try:
            parsed = urlparse(url)
            
            # Check for scheme
            if not parsed.scheme:
                return False, "URL must start with http:// or https://"
            
            if parsed.scheme not in ['http', 'https']:
                return False, "Only HTTP and HTTPS protocols are supported"
            
            # Check for domain
            if not parsed.netloc:
                return False, "Invalid URL format - missing domain"
            
            # Basic domain validation
            if '.' not in parsed.netloc:
                return False, "Invalid domain format"
            
            return True, ""
            
        except Exception as e:
            return False, f"Invalid URL format: {str(e)}"


    def fetch_url(self, url: str) -> Dict[str, Any]:
        """
        Fetch a URL and return structured content data.
        Returns dict with html, headers, status_code, response_time, etc.
        """
        # Validate URL first
        is_valid, error_msg = self.validate_url(url)
        if not is_valid:
            return {
                "url": url,
                "html": "",
                "soup": None,
                "headers": {},
                "status_code": 0,
                "response_time_ms": 0,
                "content_length": 0,
                "content_type": "",
                "error": error_msg,
                "final_url": url,
                "cookies": [],
            }
        
        # Normalize URL (remove tracking parameters)
        original_url = url
        normalized_url = self.normalize_url(url)
        
        print(f"[WebLens] Original URL: {original_url}")
        print(f"[WebLens] Normalized URL: {normalized_url}")
        
        result = {
            "url": normalized_url,
            "original_url": original_url,
            "html": "",
            "soup": None,
            "headers": {},
            "status_code": 0,
            "response_time_ms": 0,
            "content_length": 0,
            "content_type": "",
            "error": None,
            "final_url": normalized_url,
            "cookies": [],
        }

        try:
            start = time.time()
            response = self.session.get(
                normalized_url,
                timeout=REQUEST_TIMEOUT,
                allow_redirects=True,
                stream=True,
            )
            elapsed = (time.time() - start) * 1000

            # Check content length before reading
            content_length = int(response.headers.get("content-length", 0))
            if content_length > MAX_CONTENT_LENGTH:
                result["error"] = "Page too large to analyze"
                return result

            html = response.text
            if len(html) > MAX_CONTENT_LENGTH:
                html = html[:MAX_CONTENT_LENGTH]

            soup = BeautifulSoup(html, "html.parser")

            result.update({
                "html": html,
                "soup": soup,
                "headers": dict(response.headers),
                "status_code": response.status_code,
                "response_time_ms": round(elapsed, 2),
                "content_length": len(html),
                "content_type": response.headers.get("content-type", ""),
                "final_url": str(response.url),
                "cookies": [
                    {"name": c.name, "domain": c.domain, "path": c.path, "secure": c.secure}
                    for c in response.cookies
                ],
            })

        except requests.exceptions.Timeout:
            result["error"] = "Request timed out. The website may be slow or unreachable."
        except requests.exceptions.ConnectionError:
            result["error"] = "Could not connect to the website. Please check the URL."
        except requests.exceptions.TooManyRedirects:
            result["error"] = "Too many redirects. The URL may be misconfigured."
        except requests.exceptions.SSLError:
            result["error"] = "SSL certificate error. The website's certificate may be invalid."
        except Exception as e:
            result["error"] = f"Unexpected error: {str(e)[:200]}"

        return result

    def check_robots_txt(self, url: str) -> Dict[str, Any]:
        """Check robots.txt for the domain."""
        parsed = urlparse(url)
        robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"
        result = {
            "exists": False,
            "url": robots_url,
            "allows_crawling": True,
            "sitemaps": [],
            "disallowed_paths": [],
            "crawl_delay": None,
            "raw_content": "",
        }

        try:
            resp = self.session.get(robots_url, timeout=5)
            if resp.status_code == 200:
                content = resp.text
                result["exists"] = True
                result["raw_content"] = content[:2000]

                for line in content.split("\n"):
                    line = line.strip().lower()
                    if line.startswith("sitemap:"):
                        result["sitemaps"].append(line.split(":", 1)[1].strip())
                    elif line.startswith("disallow:"):
                        path = line.split(":", 1)[1].strip()
                        if path:
                            result["disallowed_paths"].append(path)
                    elif line.startswith("crawl-delay:"):
                        try:
                            result["crawl_delay"] = int(line.split(":", 1)[1].strip())
                        except ValueError:
                            pass

                # Check if root is allowed
                if "disallow: /" in content.lower():
                    result["allows_crawling"] = False

        except Exception:
            pass

        return result

    def fetch_sitemap(self, url: str) -> Dict[str, Any]:
        """Fetch and parse sitemap.xml."""
        parsed = urlparse(url)
        sitemap_url = f"{parsed.scheme}://{parsed.netloc}/sitemap.xml"
        result = {
            "exists": False,
            "url": sitemap_url,
            "url_count": 0,
            "sample_urls": [],
            "last_modified_dates": [],
            "content_types": [],
        }

        try:
            resp = self.session.get(sitemap_url, timeout=5)
            if resp.status_code == 200 and "xml" in resp.headers.get("content-type", "").lower():
                soup = BeautifulSoup(resp.text, "xml")
                urls = soup.find_all("url")
                result["exists"] = True
                result["url_count"] = len(urls)
                result["sample_urls"] = [
                    u.find("loc").text for u in urls[:10] if u.find("loc")
                ]
                result["last_modified_dates"] = [
                    u.find("lastmod").text for u in urls[:5]
                    if u.find("lastmod")
                ]
        except Exception:
            pass

        return result

    def extract_text(self, soup: BeautifulSoup) -> str:
        """Extract clean text from parsed HTML."""
        if not soup:
            return ""

        # Remove script and style elements
        for element in soup(["script", "style", "noscript", "iframe", "svg"]):
            element.decompose()

        text = soup.get_text(separator=" ", strip=True)
        # Normalize whitespace
        text = re.sub(r"\s+", " ", text).strip()
        return text

    def get_domain(self, url: str) -> str:
        """Extract domain from URL."""
        parsed = urlparse(url)
        return parsed.netloc

    def get_base_url(self, url: str) -> str:
        """Get base URL (scheme + netloc)."""
        parsed = urlparse(url)
        return f"{parsed.scheme}://{parsed.netloc}"
