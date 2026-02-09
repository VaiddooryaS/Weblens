# 🌐 WebLens - Universal Web Analytics & Intelligence Platform

A production-ready web analytics platform that analyzes any public website without authentication. Get deep insights into content, security, SEO, technology stack, performance, and much more.

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Node.js 18+ & npm
- Windows/Mac/Linux

### Backend Setup

```bash
cd backend
pip install -r requirements.txt
python run.py
```

Backend runs on `http://localhost:8000`  
API Docs: `http://localhost:8000/docs`

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on `http://localhost:5173`

## 📊 Features (14+ Analytics Modules)

### 1. **Content Intelligence**
- Word, sentence, paragraph count
- Reading time estimation  
- Vocabulary richness analysis
- Flesch Reading Ease & Kincaid Grade
- Gunning Fog Index
- SEO Depth Scoring
- Top keywords extraction

### 2. **Sentiment Analysis**
- Polarity (-1 to +1) and subjectivity (0-1)
- Emotional tone classification
- Business interpretation & trust signals
- Persuasion level assessment
- Key phrase sentiment extraction

### 3. **Topic Modeling**
- Latent Dirichlet Allocation (LDA)
- 5 dominant topics with keywords
- Topic diversity scoring
- Content focus classification

### 4. **Structural Quality**
- Heading hierarchy analysis
- H1 tag validation
- List, form, table detection
- Semantic HTML elements analysis
- DOM depth measurement

### 5. **Engagement Proxies**
- Link density calculation
- Internal vs external links
- Media counts (images, videos, audio)
- Media-to-text ratio
- CTA element detection
- Interactive elements scoring

### 6. **Backend Exposure Analysis**
- Embedded JSON discovery
- API references detection
- GraphQL hints
- Robots.txt parsing
- Sitemap.xml analysis
- HTTP headers inspection
- Security headers validation
- Cookie analysis
- Infrastructure signal detection

### 7. **Domain Classification**
- Primary domain type (Blog, E-commerce, SaaS, Docs, Media, etc.)
- Secondary classifications
- Industry hints
- Monetization model detection
- Target audience inference

### 8. **SEO Analysis**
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

### 9. **Technology Stack Detection**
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

### 10. **Performance Metrics**
- Page load time
- Page size analysis
- Response time measurement
- Compression detection
- Resource counting
- Caching header analysis
- Inline styles/scripts detection
- Optimization scoring

### 11. **Security Analysis**
- SSL/TLS certificate validation
- Security header detection:
  - Content-Security-Policy
  - X-Frame-Options
  - X-Content-Type-Options
  - Strict-Transport-Security
  - X-XSS-Protection
- Known vulnerability detection
- HTTPS enforcement
- Server information exposure

### 12. **Accessibility Analysis**
- ARIA attributes check
- Keyboard navigation hints
- Color contrast analysis signals
- Image alt text coverage
- Form label association  
- Semantic HTML usage
- Accessibility score

### 13. **Content Patterns**
- Schema.org patterns
- Microdata detection
- Rich snippet potential
- Duplicate content signals
- Auto-play detection
- JavaScript dependency analysis

### 14. **Social Signals**
- Social media links detection
- Open Graph metadata
- Schema.org social profiles
- Twitter/LinkedIn/Facebook presence

### Extra Features
- **Overall Scoring**: Composite score (0-100) based on all metrics
- **Grade Assignment**: A+, A, B, C, D, F based on score
- **Executive Summary**: AI-generated insight interpretation
- **Session Management**: UUID-based session isolation
- **History Tracking**: Browse previous analyses
- **Dark Mode**: Beautiful dark theme UI

## 🎯 Architecture

### Frontend
- **Framework**: React 18 + TypeScript
- **Styling**: Tailwind CSS + Dark Mode
- **Charts**: Recharts for visualizations
- **API Client**: Axios with session management
- **Build**: Vite (blazing fast)

### Backend
- **Framework**: FastAPI (async)
- **Database**: SQLite (session-scoped)
- **ORM**: SQLAlchemy
- **Parsing**: BeautifulSoup4
- **NLP**: TextBlob, VADER, Scikit-learn
- **Async**: Uvicorn

## 📁 Project Structure

```
weblens/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app
│   │   ├── config.py            # Configuration
│   │   ├── api/
│   │   │   └── routes.py        # API endpoints
│   │   ├── models/
│   │   │   ├── database.py      # SQLAlchemy models
│   │   │   └── schemas.py       # Pydantic schemas
│   │   ├── services/            # 14 Analytics modules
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

## 🔗 API Endpoints

### Analyze URL
```http
POST /api/analyze
Content-Type: application/json
X-Session-ID: your-session-uuid

{
  "url": "https://example.com",
  "session_id": "session_xxx"
}
```

**Response**: Complete `AnalysisResponse` object with all 14 modules

### Get Health Status
```http
GET /api/health
```

**Response**: Server status and version

### Get Session History
```http
GET /api/history/{session_id}
```

**Response**: List of previous analyses for session

## 🎨 UI Components

### Dashboard Tabs
1. **Overview**: Radar charts, sentiment, domain classification
2. **Content**: Word count, readability metrics, topics, keywords
3. **SEO**: Title, metadata, structured data, recommendations
4. **Tech Stack**: Frameworks, libraries, analytics, hosting
5. **Security**: Headers, SSL, vulnerabilities, recommendations
6. **Backend**: Embedded JSON, APIs, cookies, infrastructure
7. **Engagement**: Links, media, CTAs, social signals

### Key Features
- **KPI Cards**: Quick metric overview with color-coded scores
- **Interactive Charts**: Recharts for data visualization
- **Tooltips**: Hover for insights on each metric
- **Responsive**: Works on desktop, tablet, mobile
- **Dark Mode**: Eye-friendly dark theme toggle
- **History**: Browse and re-analyze previous URLs

## 🔐 Privacy & Security

- ✅ No authentication required
- ✅ No user accounts
- ✅ No cookies or tracking
- ✅ No PII stored
- ✅ Session-based isolation (UUIDs)
- ✅ Only uses public, legally accessible data
- ✅ SSL/HTTPS ready
- ✅ CORS configured securely

## 📈 Performance

- Backend response time: < 15 seconds per URL
- Page load time: < 2 seconds
- Database: SQLite (session-scoped, no persistence)
- Caching: HTTP headers analyzed but not stored

## 🚀 Deployment

### Backend (Render/Railway/Fly.io)
```bash
pip install -r requirements.txt
python -m uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

### Frontend (Vercel)
```bash
npm run build
# Deploy dist/ folder
```

## 📊 Example Analysis

Visit `http://localhost:5173` and analyze:
- `github.com` - Software repository
- `amazon.com` - E-commerce platform
- `wikipedia.org` - Encyclopedia
- `stripe.com` - SaaS fintech
- Your own website!

## 🛠️ Development

### Backend Debug
```bash
cd backend
python -m uvicorn app.main:app --reload --log-level debug
```

### Frontend Debug
```bash
cd frontend
npm run dev
# With TypeScript checking
npm run build
```

## 📝 License

MIT - Free for personal and commercial use

## 🤝 Contributing

Contributions welcome! This is a learning project showcasing:
- Production-grade architecture
- Strong typing
- Error handling
- Data analysis
- UI/UX design

## 📧 Support

- GitHub Issues: Report bugs
- Discussions: Feature requests
- Documentation: `/README.md`

---

**WebLens** - *Deep intelligence for every website. No login required.*

Built with ❤️ for web analytics enthusiasts and developers who want production-ready insights.
