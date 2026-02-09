# WebLens Project Deep-Dive Report

---

## Directory Structure

```
weblens/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app entry
│   │   ├── config.py            # Configuration
│   │   ├── api/
│   │   │   └── routes.py        # API endpoints
│   │   ├── models/
│   │   │   ├── database.py      # SQLAlchemy models
│   │   │   └── schemas.py       # Pydantic schemas
│   │   ├── services/            # Analytics modules
│   │   │   ├── analytics_engine.py
│   │   │   ├── fetcher.py
│   │   │   ├── content_intelligence.py
│   │   │   ├── sentiment_analysis.py
│   │   │   ├── topic_modeling.py
│   │   │   ├── structural_quality.py
│   │   │   ├── engagement_proxies.py
│   │   │   ├── backend_exposure.py
│   │   │   ├── domain_classifier.py
│   │   │   ├── seo_analyzer.py
│   │   │   ├── technology_detector.py
│   │   │   ├── performance_analyzer.py
│   │   │   ├── security_analysis.py
│   │   │   └── extra_analyzers.py
│   │   └── utils/
│   │       └── helpers.py
│   ├── run.py                   # Server entry point
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── App.tsx              # Main app
│   │   ├── main.tsx             # Entry point
│   │   ├── index.css            # Global styles
│   │   ├── api/
│   │   │   └── client.ts        # API client
│   │   ├── components/
│   │   │   ├── Dashboard.tsx    # Main dashboard
│   │   │   ├── Layout.tsx       # Header/footer
│   │   │   ├── URLInput.tsx     # URL input form
│   │   │   ├── LoadingState.tsx # Loading skeleton
│   │   │   └── InsightTooltip.tsx
│   │   ├── context/
│   │   │   └── ThemeContext.tsx # Dark mode
│   │   ├── hooks/
│   │   │   └── useAnalytics.ts  # Analytics hook
│   │   └── types/
│   │       └── analytics.ts     # TypeScript types
│   ├── index.html
│   ├── package.json
│   ├── vite.config.ts
│   ├── tailwind.config.js
│   └── tsconfig.json
```

---

## Project Overview

WebLens is a universal web analytics platform that analyzes any public website without authentication. It provides deep insights into content, SEO, technology stack, performance, security, accessibility, and more. The platform is production-ready, deployable on Vercel (frontend) and Render/Railway/Fly.io (backend).

### Backend
- **Framework:** FastAPI (async)
- **Database:** SQLite (session-scoped)
- **ORM:** SQLAlchemy
- **Parsing:** BeautifulSoup4
- **NLP:** TextBlob, VADER, Scikit-learn
- **Async Server:** Uvicorn

### Frontend
- **Framework:** React 18 + TypeScript
- **Styling:** Tailwind CSS + Dark Mode
- **Charts:** Recharts
- **API Client:** Axios
- **Build:** Vite

---

## Analytics Pipeline & Metric Calculation

### Central Orchestration
- `analytics_engine.py` orchestrates all modules.
- Each module runs independently and fails gracefully.
- Steps:
  1. Fetch page (HTML, headers, cookies)
  2. Extract metadata (title, description, favicon)
  3. Run analytics modules:
     - Content Intelligence
     - Sentiment Analysis
     - Topic Modeling
     - Structural Quality
     - Engagement Proxies
     - Backend Exposure
     - Domain Classification
     - SEO Analysis
     - Technology Stack Detection
     - Performance Metrics
     - Security Analysis
     - Accessibility Analysis
     - Content Patterns
     - Social Signals
  4. Calculate overall score (weighted)
  5. Assign grade (A+, A, B, C, D, F)
  6. Generate executive summary

### Module Details

#### 1. Content Intelligence
- Word, sentence, paragraph count
- Reading time estimation
- Vocabulary richness (type-token ratio)
- Flesch Reading Ease, Kincaid Grade, Gunning Fog Index
- SEO depth scoring
- Top keywords extraction

#### 2. Sentiment Analysis
- Uses VADER and TextBlob
- Polarity (-1 to +1), subjectivity (0-1)
- Emotional tone classification
- Business interpretation & trust signals
- Persuasion level assessment
- Key phrase sentiment extraction

#### 3. Topic Modeling
- TF-IDF, NMF/LDA for topic extraction
- 5 dominant topics with keywords
- Topic diversity scoring
- Content focus classification

#### 4. Structural Quality
- Heading hierarchy analysis
- H1 tag validation
- List, form, table detection
- Semantic HTML elements analysis
- DOM depth measurement

#### 5. Engagement Proxies
- Link density calculation
- Internal vs external links
- Media counts (images, videos, audio)
- Media-to-text ratio
- CTA element detection
- Interactive elements scoring

#### 6. Backend Exposure
- Embedded JSON discovery
- API references detection
- GraphQL hints
- Robots.txt parsing
- Sitemap.xml analysis
- HTTP headers inspection
- Security headers validation
- Cookie analysis
- Infrastructure signal detection

#### 7. Domain Classification
- Primary domain type (Blog, E-commerce, SaaS, Docs, Media, etc.)
- Secondary classifications
- Industry hints
- Monetization model detection
- Target audience inference

#### 8. SEO Analysis
- Title tag optimization
- Meta description analysis
- Keyword extraction
- Canonical URL detection
- Open Graph (OG) tags
- Twitter Card metadata
- Structured data detection
- Image alt text coverage
- Header tag hierarchy
- URL structure scoring

#### 9. Technology Stack Detection
- Frontend frameworks (React, Vue, Angular, etc.)
- JavaScript libraries
- CSS frameworks
- CMS platforms
- Analytics tools
- Ad networks
- Payment processors
- Tag managers
- Hosting hints
- CDN detection

#### 10. Performance Metrics
- Page load time
- Page size analysis
- Response time measurement
- Compression detection
- Resource counting
- Caching header analysis
- Inline styles/scripts detection
- Optimization scoring

#### 11. Security Analysis
- SSL/TLS certificate validation
- Security header detection
- Known vulnerability detection
- HTTPS enforcement
- Server information exposure

#### 12. Accessibility Analysis
- ARIA attributes check
- Keyboard navigation hints
- Color contrast analysis signals
- Image alt text coverage
- Form label association
- Semantic HTML usage
- Accessibility score

#### 13. Content Patterns
- Schema.org patterns
- Microdata detection
- Rich snippet potential
- Duplicate content signals
- Auto-play detection
- JavaScript dependency analysis

#### 14. Social Signals
- Social media links detection
- Open Graph metadata
- Schema.org social profiles
- Twitter/LinkedIn/Facebook presence

---

## Scoring & Grading

- **Overall Score:** Weighted sum of module scores (content, sentiment, structure, engagement, SEO, performance, security, accessibility)
- **Grade Assignment:**
  - A+ (90+)
  - A (80+)
  - B+ (70+)
  - B (60+)
  - C+ (50+)
  - C (40+)
  - D (30+)
  - F (<30)

---

## API Endpoints

- `POST /api/analyze` — Analyze a URL
- `GET /api/health` — Health check
- `GET /api/history/{session_id}` — Session history

---

## UI Components

- **Dashboard Tabs:** Overview, Content, SEO, Tech Stack, Security, Backend, Engagement
- **KPI Cards:** Quick metric overview
- **Interactive Charts:** Data visualization
- **Tooltips:** Insights on each metric
- **Responsive:** Desktop, tablet, mobile
- **Dark Mode:** Toggle
- **History:** Browse previous analyses

---

## Development Steps

1. **Backend:**
   - Designed FastAPI app structure
   - Created modular analytics services
   - Implemented robust error handling
   - Used BeautifulSoup for parsing, TextBlob/VADER for NLP
   - Built scoring and grading logic
   - Added SQLite for session storage
   - Developed API endpoints

2. **Frontend:**
   - Built React app with TypeScript
   - Designed dashboard UI with Tailwind CSS
   - Integrated Recharts for visualizations
   - Created API client with Axios
   - Implemented dark mode and responsive design
   - Added session/history features

3. **Deployment:**
   - Backend: Deployable on Render/Railway/Fly.io
   - Frontend: Deployable on Vercel

---

## Production Flow

- User enters URL in frontend
- Frontend sends request to backend `/api/analyze`
- Backend fetches, parses, and analyzes site
- All modules run, results aggregated
- Score and grade calculated
- Executive summary generated
- Frontend displays results in dashboard
- Session tracked for history

---

## Privacy & Security

- No authentication or user accounts
- No cookies or tracking
- No PII stored
- Session-based isolation (UUIDs)
- Only public, legally accessible data used
- SSL/HTTPS ready
- CORS configured securely

---

## Performance

- Backend response time: < 15 seconds per URL
- Page load time: < 2 seconds
- Database: SQLite (session-scoped, no persistence)
- Caching: HTTP headers analyzed, not stored

---

## Example Analysis

- Analyze sites like github.com, amazon.com, wikipedia.org, stripe.com, or any public site

---

## License & Contribution

- MIT License
- Contributions welcome (GitHub Issues, Discussions)

---

## Support

- GitHub Issues for bugs
- Discussions for features
- Documentation in README.md

---

**WebLens** — Deep intelligence for every website. No login required.

Built for web analytics enthusiasts and developers seeking production-ready insights.
