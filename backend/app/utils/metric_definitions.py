"""
WebLens Metric Definitions - Comprehensive explanations and interpretations
for all analytics metrics shown in the UI.
"""

METRIC_DEFINITIONS = {
    # Content Intelligence Metrics
    "content_quality_score": {
        "name": "Content Quality Score",
        "description": "Overall assessment of content depth, richness, and comprehensiveness based on word count, readability, and structural elements.",
        "interpretation": {
            "ranges": {
                "80-100": "Excellent - Rich, comprehensive content",
                "60-79": "Good - Adequate content depth",
                "40-59": "Fair - Limited content depth",
                "0-39": "Poor - Thin or minimal content"
            },
            "low_means": "The page has minimal or thin content. Consider adding more detailed information, examples, or explanatory text.",
            "high_means": "The page has rich, comprehensive content that thoroughly covers the topic."
        },
        "actionable": "For low scores: Add more detailed content, break down complex topics, include examples and use cases."
    },
    
    "flesch_reading_ease": {
        "name": "Flesch Reading Ease",
        "description": "Measures how easy the text is to read. Higher scores mean easier to read. Scale: 0-100",
        "interpretation": {
            "ranges": {
                "90-100": "Very Easy - 5th grade level",
                "80-89": "Easy - 6th grade level",
                "70-79": "Fairly Easy - 7th grade level",
                "60-69": "Standard - 8th-9th grade level",
                "50-59": "Fairly Difficult - High school level",
                "30-49": "Difficult - College level",
                "0-29": "Very Difficult - Graduate level"
            },
            "low_means": "Text is complex and difficult to read. May alienate general audiences.",
            "high_means": "Text is easy to understand and accessible to most readers."
        },
        "actionable": "For low scores: Use shorter sentences, simpler words, break up paragraphs, add headings."
    },
    
    "flesch_kincaid_grade": {
        "name": "Flesch-Kincaid Grade Level",
        "description": "Indicates the US school grade level needed to understand the text.",
        "interpretation": {
            "ranges": {
                "0-6": "Elementary school level",
                "7-9": "Middle school level",
                "10-12": "High school level",
                "13-16": "College level",
                "17+": "Graduate level"
            },
            "low_means": "Content is accessible to younger audiences or general public.",
            "high_means": "Content requires advanced education or expertise to understand."
        },
        "actionable": "Match grade level to your target audience. Lower for general audiences, higher for technical/academic content."
    },
    
    "word_count": {
        "name": "Word Count",
        "description": "Total number of words on the page.",
        "interpretation": {
            "ranges": {
                "2000+": "Long-form content - Great for SEO and comprehensive coverage",
                "1000-1999": "Medium-form - Good depth",
                "500-999": "Short-form - Basic coverage",
                "0-499": "Very short - May lack depth"
            },
            "low_means": "Limited content may hurt SEO and user engagement.",
            "high_means": "Comprehensive content good for SEO and user value."
        },
        "actionable": "Blog posts: 1500-2000 words. Product pages: 300-500 words. Landing pages: 500-1000 words."
    },
    
    # SEO Metrics
    "overall_seo_score": {
        "name": "SEO Score",
        "description": "Comprehensive SEO health score based on title tags, meta descriptions, headings, structured data, and image optimization.",
        "interpretation": {
            "ranges": {
                "80-100": "Excellent - Well-optimized for search engines",
                "60-79": "Good - Minor improvements needed",
                "40-59": "Fair - Several SEO issues to address",
                "0-39": "Poor - Major SEO problems"
            },
            "low_means": "Page has significant SEO issues that may hurt search rankings.",
            "high_means": "Page is well-optimized and follows SEO best practices."
        },
        "actionable": "Check title length (50-60 chars), meta description (150-160 chars), use H1 tags, add alt text to images."
    },
    
    "title_length": {
        "name": "Title Tag Length",
        "description": "Character count of the page title. Optimal: 50-60 characters.",
        "interpretation": {
            "ranges": {
                "50-60": "Perfect - Displays fully in search results",
                "30-49": "Short - May not be descriptive enough",
                "61-70": "Slightly long - May be truncated",
                "70+": "Too long - Will be cut off in search results"
            },
            "low_means": "Title may be too short and not descriptive enough.",
            "high_means": "Title may be truncated in search results, losing important keywords."
        },
        "actionable": "Keep titles between 50-60 characters, include primary keyword near the beginning."
    },
    
    # Performance Metrics
    "optimization_score": {
        "name": "Performance Optimization Score",
        "description": "Overall page performance based on response time, resource count, caching, and compression.",
        "interpretation": {
            "ranges": {
                "80-100": "Excellent - Highly optimized",
                "60-79": "Good - Room for improvement",
                "40-59": "Fair - Performance issues present",
                "0-39": "Poor - Significant optimization needed"
            },
            "low_means": "Page may load slowly, hurting user experience and SEO.",
            "high_means": "Page is well-optimized for fast loading."
        },
        "actionable": "Enable compression, minimize resources, use CDN, optimize images, enable caching."
    },
    
    "response_time_ms": {
        "name": "Server Response Time",
        "description": "Time taken for server to respond, measured in milliseconds.",
        "interpretation": {
            "ranges": {
                "0-200": "Excellent - Very fast",
                "201-500": "Good - Acceptable",
                "501-1000": "Fair - Slow",
                "1000+": "Poor - Very slow"
            },
            "low_means": "Server responds quickly, providing good user experience.",
            "high_means": "Slow server response may frustrate users and hurt conversions."
        },
        "actionable": "Optimize server configuration, use caching, upgrade hosting, use CDN."
    },
    
    # Security Metrics
    "security_score": {
        "name": "Security Score",
        "description": "Assessment of security headers, HTTPS usage, and security best practices.",
        "interpretation": {
            "ranges": {
                "80-100": "Excellent - Strong security posture",
                "60-79": "Good - Basic security in place",
                "40-59": "Fair - Missing important security headers",
                "0-39": "Poor - Significant security vulnerabilities"
            },
            "low_means": "Site may be vulnerable to attacks like XSS, clickjacking, or data theft.",
            "high_means": "Site follows security best practices and protects users."
        },
        "actionable": "Add security headers: CSP, X-Frame-Options, HSTS, X-Content-Type-Options."
    },
    
    # Sentiment Analysis
    "sentiment_polarity": {
        "name": "Sentiment Polarity",
        "description": "Emotional tone of the content. Range: -1 (very negative) to +1 (very positive)",
        "interpretation": {
            "ranges": {
                "0.5 to 1.0": "Very Positive - Uplifting, enthusiastic tone",
                "0.1 to 0.49": "Positive - Optimistic tone",
                "-0.1 to 0.1": "Neutral - Balanced, factual tone",
                "-0.49 to -0.11": "Negative - Critical or pessimistic",
                "-1.0 to -0.5": "Very Negative - Highly critical"
            },
            "low_means": "Content has negative emotional tone which may discourage engagement.",
            "high_means": "Content has positive emotional tone which encourages engagement."
        },
        "actionable": "Match sentiment to purpose: Positive for marketing, neutral for news/documentation, negative only when appropriate (reviews, warnings)."
    },
    
    # Engagement Metrics
    "internal_links": {
        "name": "Internal Links",
        "description": "Number of links pointing to other pages on the same website.",
        "interpretation": {
            "ranges": {
                "20+": "Excellent - Strong internal linking",
                "10-19": "Good - Adequate linking",
                "5-9": "Fair - Limited linking",
                "0-4": "Poor - Weak site structure"
            },
            "low_means": "Poor internal navigation may hurt SEO and user experience.",
            "high_means": "Good internal linking helps SEO and keeps users engaged."
        },
        "actionable": "Add contextual links to related pages, create hub pages, link to important content."
    },
    
    "external_links": {
        "name": "External Links",
        "description": "Number of links pointing to other websites.",
        "interpretation": {
            "ranges": {
                "5-15": "Good - Balanced external references",
                "1-4": "Low - Few external references",
                "16+": "High - Many outbound links",
                "0": "None - No external references"
            },
            "low_means": "Few external references may indicate isolated content.",
            "high_means": "Many external links provide context but may lead users away."
        },
        "actionable": "Link to authoritative sources, use rel='nofollow' for untrusted links."
    },
    
    # Accessibility
    "accessibility_score": {
        "name": "Accessibility Score",
        "description": "How accessible the page is to users with disabilities (WCAG compliance).",
        "interpretation": {
            "ranges": {
                "80-100": "Excellent - Highly accessible",
                "60-79": "Good - Most accessibility features present",
                "40-59": "Fair - Some accessibility issues",
                "0-39": "Poor - Major accessibility barriers"
            },
            "low_means": "Page may be difficult or impossible for disabled users to access.",
            "high_means": "Page is accessible to users with various disabilities."
        },
        "actionable": "Add alt text to images, use semantic HTML, ensure keyboard navigation, maintain color contrast, use ARIA labels."
    },
    
    # Structural Quality
    "structure_score": {
        "name": "HTML Structure Score",
        "description": "Quality of HTML structure, semantic markup, and code organization.",
        "interpretation": {
            "ranges": {
                "80-100": "Excellent - Clean, semantic HTML",
                "60-79": "Good - Well-structured",
                "40-59": "Fair - Some structural issues",
                "0-39": "Poor - Poorly organized HTML"
            },
            "low_means": "Poor HTML structure may hurt SEO, accessibility, and maintainability.",
            "high_means": "Clean, semantic HTML improves SEO and accessibility."
        },
        "actionable": "Use semantic HTML5 tags, maintain proper heading hierarchy, validate HTML."
    }
}

# Section-level help content
SECTION_HELP = {
    "overview": {
        "title": "Overview Analytics",
        "description": "High-level snapshot of your website's performance across all key metrics.",
        "what_to_look_for": [
            "Overall score and grade - Your site's general health",
            "Radar chart - Visual representation of strengths and weaknesses",
            "Sentiment analysis - Emotional tone of your content",
            "Domain classification - How the site is categorized"
        ]
    },
    
    "content": {
        "title": "Content Intelligence",
        "description": "Deep analysis of your content quality, readability, and topic coverage.",
        "what_to_look_for": [
            "Word count - Ensure sufficient content depth for SEO",
            "Readability scores - Match complexity to your target audience",
            "Top keywords - Verify important terms appear frequently",
            "Topics - Confirm detected topics align with your intent"
        ]
    },
    
    "seo": {
        "title": "SEO Analysis",
        "description": "Search engine optimization assessment covering technical and on-page factors.",
        "what_to_look_for": [
            "Title and meta description lengths - Should be optimal for search results",
            "Structured data - Rich snippets improve click-through rates",
            "Open Graph tags - Essential for social media sharing",
            "Recommendations - Prioritize high-impact fixes first"
        ]
    },
    
    "tech": {
        "title": "Technology Stack",
        "description": "Detected frameworks, libraries, and technologies powering the website.",
        "what_to_look_for": [
            "Frameworks - Core technologies used to build the site",
            "Libraries - JavaScript libraries and dependencies",
            "Analytics tools - Tracking and measurement platforms",
            "Infrastructure - CDN, hosting, and server details"
        ]
    },
    
    "security": {
        "title": "Security Analysis",
        "description": "Security posture assessment including headers, HTTPS, and vulnerabilities.",
        "what_to_look_for": [
            "Security score - Overall security health",
            "Security headers - Protection against common attacks",
            "HTTPS usage - Encrypted connection status",
            "Vulnerabilities - Any known security issues"
        ]
    },
    
    "engagement": {
        "title": "Engagement Proxies",
        "description": "Indicators of user engagement potential based on interactive elements.",
        "what_to_look_for": [
            "Internal links - Site navigation and structure",
            "External links - References and citations",
            "Media elements - Images and videos enhance engagement",
            "Interactive elements - Forms, buttons, and CTAs"
        ]
    }
}


def get_metric_help(metric_key: str) -> dict:
    """Get help information for a specific metric."""
    return METRIC_DEFINITIONS.get(metric_key, {
        "name": metric_key,
        "description": "No description available",
        "interpretation": {"ranges": {}, "low_means": "", "high_means": ""},
        "actionable": ""
    })


def get_section_help(section_key: str) -> dict:
    """Get help information for a dashboard section."""
    return SECTION_HELP.get(section_key, {
        "title": section_key,
        "description": "No description available",
        "what_to_look_for": []
    })


def get_all_metrics() -> dict:
    """Get all metric definitions."""
    return METRIC_DEFINITIONS


def get_value_interpretation(metric_key: str, value: float) -> dict:
    """
    Get specific interpretation for a metric value.
    Returns dict with status, label, and explanation.
    """
    metric = get_metric_help(metric_key)
    ranges = metric.get("interpretation", {}).get("ranges", {})
    
    # Determine which range the value falls into
    for range_str, description in ranges.items():
        if "-" in range_str:
            parts = range_str.split("-")
            low = float(parts[0].replace("+", "").strip())
            high = float(parts[1].replace("+", "").strip()) if "+" not in parts[1] else 999999
            
            if low <= value <= high:
                status = "excellent" if "Excellent" in description or "Perfect" in description else \
                         "good" if "Good" in description else \
                         "fair" if "Fair" in description or "Standard" in description else "poor"
                
                return {
                    "status": status,
                    "label": description.split("-")[0].strip(),
                    "explanation": description,
                    "color": {
                        "excellent": "green",
                        "good": "blue",
                        "fair": "yellow",
                        "poor": "red"
                    }.get(status, "gray")
                }
    
    return {
        "status": "unknown",
        "label": "Value",
        "explanation": f"Value: {value}",
        "color": "gray"
    }
