"""Helper utilities for WebLens."""
import re
from urllib.parse import urlparse


def sanitize_url(url: str) -> str:
    """Sanitize and normalize a URL."""
    url = url.strip()
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    return url


def extract_domain(url: str) -> str:
    """Extract domain from URL."""
    return urlparse(url).netloc


def truncate_text(text: str, max_length: int = 500) -> str:
    """Truncate text to max_length with ellipsis."""
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."
