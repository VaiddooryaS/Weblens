/**
 * Metric Definitions - Frontend mirror of backend metric definitions
 * Used for quick access to help content without API calls
 */

export interface MetricDefinition {
    name: string;
    description: string;
    interpretation: {
        ranges: { [key: string]: string };
        low_means: string;
        high_means: string;
    };
    actionable: string;
}

export interface SectionHelp {
    title: string;
    description: string;
    what_to_look_for: string[];
}

export const METRIC_DEFINITIONS: { [key: string]: MetricDefinition } = {
    content_quality_score: {
        name: 'Content Quality Score',
        description:
            'Overall assessment of content depth, richness, and comprehensiveness based on word count, readability, and structural elements.',
        interpretation: {
            ranges: {
                '80-100': 'Excellent - Rich, comprehensive content',
                '60-79': 'Good - Adequate content depth',
                '40-59': 'Fair - Limited content depth',
                '0-39': 'Poor - Thin or minimal content',
            },
            low_means:
                'The page has minimal or thin content. Consider adding more detailed information, examples, or explanatory text.',
            high_means: 'The page has rich, comprehensive content that thoroughly covers the topic.',
        },
        actionable:
            'For low scores: Add more detailed content, break down complex topics, include examples and use cases.',
    },

    flesch_reading_ease: {
        name: 'Flesch Reading Ease',
        description: 'Measures how easy the text is to read. Higher scores mean easier to read. Scale: 0-100',
        interpretation: {
            ranges: {
                '90-100': 'Very Easy - 5th grade level',
                '80-89': 'Easy - 6th grade level',
                '70-79': 'Fairly Easy - 7th grade level',
                '60-69': 'Standard - 8th-9th grade level',
                '50-59': 'Fairly Difficult - High school level',
                '30-49': 'Difficult - College level',
                '0-29': 'Very Difficult - Graduate level',
            },
            low_means: 'Text is complex and difficult to read. May alienate general audiences.',
            high_means: 'Text is easy to understand and accessible to most readers.',
        },
        actionable:
            'For low scores: Use shorter sentences, simpler words, break up paragraphs, add headings.',
    },

    overall_seo_score: {
        name: 'SEO Score',
        description:
            'Comprehensive SEO health score based on title tags, meta descriptions, headings, structured data, and image optimization.',
        interpretation: {
            ranges: {
                '80-100': 'Excellent - Well-optimized for search engines',
                '60-79': 'Good - Minor improvements needed',
                '40-59': 'Fair - Several SEO issues to address',
                '0-39': 'Poor - Major SEO problems',
            },
            low_means: 'Page has significant SEO issues that may hurt search rankings.',
            high_means: 'Page is well-optimized and follows SEO best practices.',
        },
        actionable:
            'Check title length (50-60 chars), meta description (150-160 chars), use H1 tags, add alt text to images.',
    },

    optimization_score: {
        name: 'Performance Optimization Score',
        description:
            'Overall page performance based on response time, resource count, caching, and compression.',
        interpretation: {
            ranges: {
                '80-100': 'Excellent - Highly optimized',
                '60-79': 'Good - Room for improvement',
                '40-59': 'Fair - Performance issues present',
                '0-39': 'Poor - Significant optimization needed',
            },
            low_means: 'Page may load slowly, hurting user experience and SEO.',
            high_means: 'Page is well-optimized for fast loading.',
        },
        actionable:
            'Enable compression, minimize resources, use CDN, optimize images, enable caching.',
    },

    security_score: {
        name: 'Security Score',
        description: 'Assessment of security headers, HTTPS usage, and security best practices.',
        interpretation: {
            ranges: {
                '80-100': 'Excellent - Strong security posture',
                '60-79': 'Good - Basic security in place',
                '40-59': 'Fair - Missing important security headers',
                '0-39': 'Poor - Significant security vulnerabilities',
            },
            low_means: 'Site may be vulnerable to attacks like XSS, clickjacking, or data theft.',
            high_means: 'Site follows security best practices and protects users.',
        },
        actionable:
            'Add security headers: CSP, X-Frame-Options, HSTS, X-Content-Type-Options.',
    },

    accessibility_score: {
        name: 'Accessibility Score',
        description: 'How accessible the page is to users with disabilities (WCAG compliance).',
        interpretation: {
            ranges: {
                '80-100': 'Excellent - Highly accessible',
                '60-79': 'Good - Most accessibility features present',
                '40-59': 'Fair - Some accessibility issues',
                '0-39': 'Poor - Major accessibility barriers',
            },
            low_means: 'Page may be difficult or impossible for disabled users to access.',
            high_means: 'Page is accessible to users with various disabilities.',
        },
        actionable:
            'Add alt text to images, use semantic HTML, ensure keyboard navigation, maintain color contrast, use ARIA labels.',
    },

    sentiment_polarity: {
        name: 'Sentiment Polarity',
        description: 'Emotional tone of the content. Range: -1 (very negative) to +1 (very positive)',
        interpretation: {
            ranges: {
                '0.5 to 1.0': 'Very Positive - Uplifting, enthusiastic tone',
                '0.1 to 0.49': 'Positive - Optimistic tone',
                '-0.1 to 0.1': 'Neutral - Balanced, factual tone',
                '-0.49 to -0.11': 'Negative - Critical or pessimistic',
                '-1.0 to -0.5': 'Very Negative - Highly critical',
            },
            low_means: 'Content has negative emotional tone which may discourage engagement.',
            high_means: 'Content has positive emotional tone which encourages engagement.',
        },
        actionable:
            'Match sentiment to purpose: Positive for marketing, neutral for news/documentation, negative only when appropriate (reviews, warnings).',
    },
};

export const SECTION_HELP: { [key: string]: SectionHelp } = {
    overview: {
        title: 'Overview Analytics',
        description: "High-level snapshot of your website's performance across all key metrics.",
        what_to_look_for: [
            "Overall score and grade - Your site's general health",
            'Radar chart - Visual representation of strengths and weaknesses',
            'Sentiment analysis - Emotional tone of your content',
            'Domain classification - How the site is categorized',
        ],
    },

    content: {
        title: 'Content Intelligence',
        description: 'Deep analysis of your content quality, readability, and topic coverage.',
        what_to_look_for: [
            'Word count - Ensure sufficient content depth for SEO',
            'Readability scores - Match complexity to your target audience',
            'Top keywords - Verify important terms appear frequently',
            'Topics - Confirm detected topics align with your intent',
        ],
    },

    seo: {
        title: 'SEO Analysis',
        description:
            'Search engine optimization assessment covering technical and on-page factors.',
        what_to_look_for: [
            'Title and meta description lengths - Should be optimal for search results',
            'Structured data - Rich snippets improve click-through rates',
            'Open Graph tags - Essential for social media sharing',
            'Recommendations - Prioritize high-impact fixes first',
        ],
    },

    tech: {
        title: 'Technology Stack',
        description: 'Detected frameworks, libraries, and technologies powering the website.',
        what_to_look_for: [
            'Frameworks - Core technologies used to build the site',
            'Libraries - JavaScript libraries and dependencies',
            'Analytics tools - Tracking and measurement platforms',
            'Infrastructure - CDN, hosting, and server details',
        ],
    },

    security: {
        title: 'Security Analysis',
        description: 'Security posture assessment including headers, HTTPS, and vulnerabilities.',
        what_to_look_for: [
            'Security score - Overall security health',
            'Security headers - Protection against common attacks',
            'HTTPS usage - Encrypted connection status',
            'Vulnerabilities - Any known security issues',
        ],
    },

    engagement: {
        title: 'Engagement Proxies',
        description: 'Indicators of user engagement potential based on interactive elements.',
        what_to_look_for: [
            'Internal links - Site navigation and structure',
            'External links - References and citations',
            'Media elements - Images and videos enhance engagement',
            'Interactive elements - Forms, buttons, and CTAs',
        ],
    },

    exposure: {
        title: 'Backend Exposure',
        description: 'Server and backend technology information revealed through headers and responses.',
        what_to_look_for: [
            'Server information - Web server software in use',
            'Security headers - HTTP security header configuration',
            'CDN usage - Content delivery network detection',
            'Technology fingerprints - Backend tech stack indicators',
        ],
    },
};

export function getMetricHelp(key: string): MetricDefinition | null {
    return METRIC_DEFINITIONS[key] || null;
}

export function getSectionHelp(key: string): SectionHelp | null {
    return SECTION_HELP[key] || null;
}
