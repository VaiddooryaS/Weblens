# 🔧 WebLens Development Guide

## Table of Contents
1. [Getting Started](#getting-started)
2. [Architecture](#architecture)
3. [Frontend Development](#frontend-development)
4. [Backend Development](#backend-development)
5. [Testing](#testing)
6. [Troubleshooting](#troubleshooting)
7. [Performance Optimization](#performance-optimization)
8. [Deployment](#deployment)

## Getting Started

### Prerequisites
- Python 3.9+ (3.11 recommended)
- Node.js 18+ (20 LTS recommended)
- npm 9+
- Git
- Code editor (VS Code recommended)

### Initial Setup

```bash
# Clone/setup project
cd weblens

# Run setup script (Windows)
./setup.bat

# Or manual setup:

# Backend
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux
pip install -r requirements.txt

# Frontend
cd ../frontend
npm install

# Start servers in separate terminals
# Terminal 1:
cd backend
python run.py

# Terminal 2:
cd frontend
npm run dev
```

## Architecture

### Data Flow

```
User Browser (React + TypeScript)
    ↓
Vite Dev Server (Port 5173)
    ↓ [HTTP/REST]
Proxy to ↓
FastAPI Backend (Port 8000)
    ↓
Analytics Engine
    ├→ WebFetcher (HTTP requests)
    ├→ ContentIntelligence
    ├→ SentimentAnalysis  
    ├→ TopicModeling
    ├→ StructuralQuality
    ├→ EngagementProxies
    ├→ BackendExposure
    ├→ DomainClassifier
    ├→ SEOAnalyzer
    ├→ TechnologyDetector
    ├→ PerformanceAnalyzer
    ├→ SecurityAnalysis
    ├→ Accessibility Analysis
    ├→ ContentPatterns
    └→ SocialSignals
    ↓
SQLAlchemy ORM
    ↓
SQLite Database (./app/data/weblens.db)
```

### Component Responsibilities

#### Frontend
- **App.tsx**: Main router & state
- **Layout.tsx**: Header, footer, navigation
- **Dashboard.tsx**: Tabbed analytics display
- **URLInput.tsx**: Search/analysis form
- **InsightTooltip.tsx**: Hover explanations
- **useAnalytics.ts**: State management hook
- **ThemeContext.tsx**: Dark mode management

#### Backend
- **main.py**: FastAPI app setup
- **config.py**: Configuration management
- **routes.py**: API endpoints
- **analytics_engine.py**: Orchestration
- **fetcher.py**: Web content retrieval
- **services/*.py**: 14 analytics modules
- **models/**: Database & Pydantic schemas

## Frontend Development

### Development Server

```bash
cd frontend
npm run dev

# TypeScript checking
npm run build  # Builds production version
```

### File Structure

```
frontend/src/
├── App.tsx              # Main component
├── main.tsx             # Entry point
├── index.css            # Global styles
├── api/
│   └── client.ts        # Axios instance + methods
├── components/
│   ├── Dashboard.tsx    # Main dashboard (600+ lines)
│   ├── Layout.tsx       # Layout wrapper
│   ├── URLInput.tsx     # Form component
│   ├── LoadingState.tsx # Skeleton loaders
│   └── InsightTooltip.tsx # Tooltip component
├── context/
│   └── ThemeContext.tsx # Dark mode state
├── hooks/
│   └── useAnalytics.ts  # Custom hook for data fetching
└── types/
    └── analytics.ts     # TypeScript interfaces
```

### Adding New Dashboard Features

1. **Create new component** in `src/components/`
2. **Define types** in `src/types/analytics.ts`
3. **Add API methods** in `src/api/client.ts`
4. **Use hook** in component with `useAnalytics()`
5. **Add styling** with Tailwind classes

### Styling

- **Framework**: Tailwind CSS 3.3
- **Dark Mode**: Class-based (`dark:`)
- **Colors**: Custom `brand` color (indigo)
- **Responsive**: Mobile-first design
- **Glass Effect**: `.glass-card` utility class

```tsx
// Example component with Tailwind
<div className="glass-card p-4 hover:shadow-lg dark:bg-gray-800">
  <h3 className="text-lg font-bold text-gray-900 dark:text-white">
    Title
  </h3>
</div>
```

### TypeScript

- **Strict mode**: Enabled in `tsconfig.json`
- **No implicit any**: All types must be explicit
- **Response types**: Pydantic models match TypeScript interfaces

```typescript
interface AnalysisResponse {
  id: string;
  overall_score: number;
  grade: string;
  // ... other properties
}
```

### Charts (Recharts)

All charts use Recharts library with custom styling:

```tsx
<ResponsiveContainer width="100%" height={300}>
  <BarChart data={data}>
    <CartesianGrid strokeDasharray="3 3" />
    <XAxis dataKey="name" />
    <YAxis />
    <Tooltip />
    <Bar dataKey="value" fill="#6366f1" radius={[8, 8, 0, 0]} />
  </BarChart>
</ResponsiveContainer>
```

## Backend Development

### Development Server

```bash
cd backend
python run.py

# Or with reload and debug:
python -m uvicorn app.main:app --reload --log-level debug --port 8000
```

### Project Structure

```
backend/
├── app/
│   ├── main.py                 # FastAPI app
│   ├── config.py               # Settings
│   ├── api/
│   │   └── routes.py           # Endpoints
│   ├── models/
│   │   ├── database.py         # SQLAlchemy models
│   │   └── schemas.py          # Pydantic schemas
│   ├── services/               # 14 Analytics modules
│   │   ├── __init__.py
│   │   ├── analytics_engine.py # Orchestrator
│   │   ├── fetcher.py          # Web fetching
│   │   ├── content_intelligence.py
│   │   ├── sentiment_analysis.py
│   │   ├── topic_modeling.py
│   │   ├── structural_quality.py
│   │   ├── engagement_proxies.py
│   │   ├── backend_exposure.py
│   │   ├── domain_classifier.py
│   │   ├── seo_analyzer.py
│   │   ├── technology_detector.py
│   │   ├── performance_analyzer.py
│   │   ├── extra_analyzers.py
│   │   └── security_analysis.py
│   ├── utils/
│   │   └── helpers.py
│   └── data/                   # Database file
├── run.py                      # Entry point
└── requirements.txt
```

### Adding New Analytics Module

1. **Create service file** in `app/services/`
2. **Implement class** with `analyze()` method
3. **Add to engine** in `analytics_engine.py`
4. **Create schema** in `models/schemas.py`
5. **Add response field** in `models/schemas.py`

```python
# app/services/my_analyzer.py
class MyAnalyzerService:
    def analyze(self, soup, text) -> Dict[str, Any]:
        return {
            "metric1": value1,
            "metric2": value2,
            "insight": "Human-readable insight"
        }

# app/services/analytics_engine.py
self.my_analyzer = MyAnalyzerService()
result["my_analysis"] = self._safe_execute(
    lambda: self.my_analyzer.analyze(soup, text), {}
)
```

### Error Handling

All services use `_safe_execute()` to prevent one failure from breaking the pipeline:

```python
def _safe_execute(self, func, default):
    try:
        return func()
    except Exception as e:
        print(f"[WebLens] Error: {e}")
        return default  # Return empty dict instead of failing
```

### Database

**ORM**: SQLAlchemy  
**Database**: SQLite (local file)  
**Location**: `./app/data/weblens.db`

```python
# Database models use SQLAlchemy
class AnalysisRecord(Base):
    __tablename__ = "analysis_records"
    
    id = Column(String, primary_key=True)
    session_id = Column(String, index=True)
    url = Column(String)
    # ... other fields
    content_intelligence = Column(JSON)  # Store JSON blobs
```

### API Endpoints

**Base URL**: `http://localhost:8000/api`

#### 1. Analyze URL
```
POST /api/analyze
Content-Type: application/json

{
  "url": "https://example.com",
  "session_id": "user-session-uuid"
}

Response: AnalysisResponse (all analytics)
```

#### 2. Health Check
```
GET /api/health

Response: {
  "status": "ok",
  "version": "1.0.0",
  "uptime": "0:05:23.123456"
}
```

#### 3. Session History
```
GET /api/history/{session_id}

Response: SessionHistoryResponse {
  "session_id": "...",
  "analyses": [...]
}
```

### Testing API Endpoints

Using PowerShell:

```powershell
# Test health endpoint
$response = Invoke-WebRequest -Uri "http://localhost:8000/api/health"
$response.Content | ConvertFrom-Json

# Test analysis (submit URL)
$body = @{
    url = "https://example.com"
    session_id = "test-session"
} | ConvertTo-Json

$response = Invoke-WebRequest -Uri "http://localhost:8000/api/analyze" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body

$response.Content | ConvertFrom-Json | Format-List
```

## Testing

### Frontend Testing

```bash
cd frontend

# Type checking
npm run build

# No automated tests yet - create with Jest/Vitest
```

### Backend Testing

```bash
cd backend

# Manual API testing with FastAPI docs
# Visit: http://localhost:8000/docs

# Or use curl/PowerShell as shown above
```

### Test URLs

Try analyzing different site types:

```
# Blog
https://techcrunch.com

# Documentation
https://docs.python.org

# E-commerce  
https://www.etsy.com

# News
https://bbc.com

# SaaS
https://stripe.com
```

## Troubleshooting

### Backend Won't Start

**Problem**: `Address already in use`
```bash
# Port 8000 is taken
# Kill process:
Get-Process python | Stop-Process
# Or use different port:
python -m uvicorn app.main:app --port 8001
```

**Problem**: `No module named 'app'`
```bash
cd backend  # Must be in backend directory
python run.py
```

**Problem**: Database permission error
```bash
# Ensure data directory exists:
mkdir app\data
# Or delete .db file:
del app\data\weblens.db
```

### Frontend Won't Load

**Problem**: Blank page, console errors
```bash
# Check API is running
Invoke-WebRequest http://localhost:8000/api/health

# Rebuild vite
cd frontend
npm run build

# Clear cache
rm -r node_modules package-lock.json
npm install
npm run dev
```

**Problem**: Styles not loading
```bash
# Rebuild Tailwind
npm run build

# Clear browser cache (F12 → Application → Clear Site Data)
```

**Problem**: API call fails (`CORS error`)
```
# Ensure backend is running on 8000
# Check vite.config.ts proxy settings
# Add frontend origin to CORS in config.py
```

### Slow Analysis

**Problem**: Analysis takes > 30 seconds
```
# Possible causes:
1. Network connection to target website
2. Large HTML file to parse
3. Many elements on page

# Solution:
1. Check RequestTimeout in config.py
2. Increase MAX_CONTENT_LENGTH limit
3. Optimize parsing in services
```

### Database Issues

**Problem**: SQLite database corrupted
```bash
# Delete and recreate:
rm app/data/weblens.db

# Restart backend (creates tables):
python run.py
```

**Problem**: History not saving
```
# Check database path in config.py
# Ensure data/ directory is writable
# Check SQLAlchemy logs for errors
```

## Performance Optimization

### Frontend

1. **Lazy Loading**: Components loaded on demand
2. **Memoization**: `React.memo` for chart components
3. **Code Splitting**: Vite handles automatically
4. **Image Optimization**: Resize favicons
5. **CSS**: Purge unused styles with Tailwind

```typescript
// Memoized component
const ChartComponent = React.memo(({ data }) => {
  return <ResponsiveContainer>...</ResponsiveContainer>;
});
```

### Backend

1. **Async/Await**: FastAPI use async routes
2. **Connection Pooling**: Requests/SQLAlchemy handle pooling
3. **Caching**: Cache robots.txt, sitemap responses
4. **Batch Processing**: Process multiple metrics in parallel

```python
# Example async route
@router.post("/analyze")
async def analyze_url(request: AnalyzeRequest, db: Session = Depends(get_db)):
    # FastAPI processes async code
    result = await engine.analyze_url(request.url)
    return result
```

### Database

1. **Indexing**: Index `session_id` and `analyzed_at`
2. **Pagination**: Limit history results to 50
3. **JSON Column**: Store complex objects as JSON
4. **Cleanup**: Remove old analyses periodically

```python
# In database.py
session_id = Column(String, index=True)  # Indexed for queries
```

## Deployment

### Production Checklist

- [ ] Update CORS origins in `config.py`
- [ ] Set `DEBUG = False` in FastAPI
- [ ] Use production WSGI server (Gunicorn)
- [ ] Set frontend API URL environment variable
- [ ] Use PostgreSQL instead of SQLite
- [ ] Implement rate limiting
- [ ] Add request validation
- [ ] Enable HTTPS
- [ ] Set up monitoring/logging
- [ ] Create database backups

### Deploy to Render (Free Tier)

**Backend**:
```bash
# Create new Web Service
# Repository: your-github-repo
# Build command: pip install -r requirements.txt
# Start command: python -m uvicorn app.main:app --host 0.0.0.0 --port $PORT
# Connect database (PostgreSQL)
```

**Frontend**:
```bash
# Create new Site
# Repository: your-github-repo
# Framework: Vite
# Build command: npm run build
# Publish directory: dist
# Environment: VITE_API_URL = https://your-backend.onrender.com/api
```

### Deploy with Docker

```bash
# Build images
docker-compose build

# Run containers
docker-compose up

# Or production:
docker-compose -f docker-compose.prod.yml up
```

## Contributing

### Code Style

- **Python**: PEP 8, max line length 100
- **TypeScript**: Prettier, ESLint
- **Components**: Functional, hooks-based
- **Error Handling**: Try-catch with logging

### Git Workflow

```bash
git checkout -b feature/new-analysis
# ... make changes ...
git commit -m "feat: add new analytics module"
git push origin feature/new-analysis
# Create Pull Request
```

## Resources

- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [React Docs](https://reactjs.org/)
- [Tailwind CSS](https://tailwindcss.com/)
- [Pydantic](https://docs.pydantic.dev/)
- [SQLAlchemy](https://docs.sqlalchemy.org/)
- [Recharts](https://recharts.org/)
- [Beautiful Soup](https://www.crummy.com/software/BeautifulSoup/)

---

Happy coding! 🚀
