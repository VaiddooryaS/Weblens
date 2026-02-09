# 🚀 WebLens Quick Start Guide

## ⚡ 5-Minute Setup

### On Windows

1. **Open PowerShell** in the project root directory
2. **Run setup**:
   ```powershell
   .\setup.bat
   ```
3. **Start Backend** (in one PowerShell window):
   ```powershell
   cd backend
   python run.py
   ```
4. **Start Frontend** (in another PowerShell window):
   ```powershell
   cd frontend
   npm run dev
   ```
5. **Open Browser**: `http://localhost:5173`

### On Mac/Linux

1. **Open Terminal** in project root
2. **Setup**:
   ```bash
   cd backend
   pip install -r requirements.txt
   
   cd ../frontend
   npm install
   ```
3. **Start Backend**:
   ```bash
   cd backend
   python run.py
   ```
4. **Start Frontend** (new terminal):
   ```bash
   cd frontend
   npm run dev
   ```
5. **Open**: `http://localhost:5173`

## 📊 First Analysis

1. **Visit** http://localhost:5173
2. **Enter URL**: `github.com`
3. **Click "Analyze"**
4. **Watch** the analytics load in real-time
5. **Explore** 7 different tabs for different insights

### Example Websites to Analyze

| Website | Type | Expected Insights |
|---------|------|-------------------|
| `github.com` | Developer Platform | Frameworks, APIs, Tech stack |
| `amazon.com` | E-commerce | Performance, SEO, Media analysis |
| `wikipedia.org` | Encyclopedia | Content depth, structure |
| `stripe.com` | SaaS | Security headers, APIs |
| `medium.com` | Blog | Readability, sentiment, topics |
| `airbnb.com` | Marketplace | Technology, engagement |

## 🎯 Dashboard Overview

### 1️⃣ Overview Tab
- **Radar Chart**: 5 main metrics (Content, SEO, Performance, Security, Accessibility)
- **Sentiment Pie Chart**: Emotional tone of website
- **Domain Classification**: Type of website (Blog, SaaS, E-commerce, etc.)
- **Key Insights**: What the site is about

### 2️⃣ Content Tab
- **Word Count**: Total words on page
- **Reading Time**: Estimated minutes to read
- **Readability Charts**: 4 different readability metrics
- **Top Keywords**: Most frequently used words
- **Content Topics**: What topics are discussed

### 3️⃣ SEO Tab
- **Title & Description**: Meta information
- **Structured Data**: JSON-LD / Schema.org markup
- **Open Graph Tags**: Social sharing metadata
- **Recommendations**: Specific SEO improvements

### 4️⃣ Tech Stack Tab
- **Frameworks**: React, Vue, Angular, etc.
- **Libraries**: jQuery, Lodash, etc.
- **Analytics Tools**: Google Analytics, Mixpanel, etc.
- **Infrastructure**: CDN, Hosting, Server type
- **All Technologies**: Complete list with confidence

### 5️⃣ Security Tab
- **Security Score**: 0-100 overall security rating
- **Security Headers**: CMS, X-Frame, HSTS, etc.
- **SSL Certificate**: HTTPS status
- **Known Vulnerabilities**: If any detected

### 6️⃣ Backend Tab
- **Embedded JSON**: Data structures found (LD+JSON, etc.)
- **API References**: Detected API endpoints
- **Cookies**: Tracking cookies analysis
- **Infrastructure Signals**: CloudFlare, AWS, etc.
- **robots.txt & sitemap**: SEO files

### 7️⃣ Engagement Tab
- **Link Density**: Internal vs external links
- **Media Analysis**: Images, videos, audio
- **CTAs**: Call-to-action buttons
- **Social Links**: Facebook, Twitter, etc.
- **Media-to-Text Ratio**: Engagement score

## 💡 Hover for Insights

**Every metric card has a tooltip!** Hover over any metric to see:
- What the metric means
- Why it matters
- How to improve it
- Real-world impact

```
Example: Hover over "Content Quality" score
↓
"Content Quality (78/100)
This measures vocabulary richness, reading ease,
and structural organization. Higher scores indicate
more sophisticated, well-organized content that
professionals and users find valuable. Improve by
using varied vocabulary and clear section breaks."
```

## 🌙 Dark Mode

Use the **🌙 Dark** button in the top-right to toggle:
- Dark theme (easier on eyes)
- Light theme (better printing)
- Preference saved to browser

## 📋 History

Click **📋 History** button to:
- See all previous analyses
- Quick-jump between websites
- View grades and timestamps
- Re-analyze previous URLs

## 🔧 Troubleshooting

### "Cannot connect to backend"
```
✓ Check backend is running on port 8000
✓ See terminal for error messages
✓ Try http://localhost:8000/docs in browser
```

### "Blank dashboard loading"
```
✓ Wait 15-30 seconds (first analysis is slower)
✓ Check browser console (F12) for errors
✓ Try a different URL
```

### "Page analysis failed"
```
✓ Check if website is public/accessible
✓ Some sites block automated requests
✓ Try another URL to test
```

## 📊 Sample Analysis Output

When analyzing `github.com`, you'll see:

```
OVERALL SCORE: 87/100 | GRADE: A-

Content Intelligence:
  • Words: 12,543
  • Reading Time: 52 minutes
  • Readability: College level
  • Top Keywords: code, github, repository, project

Sentiment Analysis:
  • Polarity: 0.65 (positive)
  • Tone: Professional, encouraging
  • Trust Signal: High

Technology Detected:
  • Framework: Rails, React
  • Analytics: Google Analytics
  • CDN: CloudFlare
  • Hosting: AWS

Performance:
  • Load Time: 1.2 seconds
  • Page Size: 2.3 MB
  • Optimization Score: 82/100

Security:
  • SSL: Valid & modern
  • Security Headers: 8/9 present
  • Known Vulnerabilities: None

SEO:
  • Title Length: Perfect (55 chars)
  • Meta Description: Excellent (158 chars)
  • H1 Tags: Proper (1 found)
  • Structured Data: Schema.org present
```

## 🔍 Advanced Features

### Session Persistence
- Every analysis is saved to your session
- Browser history stored in `localStorage`
- Sessions cleared when browser cache is cleared

### API Direct Access
```bash
# Test API directly
curl -X POST http://localhost:8000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://example.com",
    "session_id": "test-session"
  }'
```

### View API Documentation
Visit: `http://localhost:8000/docs`
- Interactive API explorer
- Try endpoints directly
- See request/response schemas

## 📚 What's Happening Behind the Scenes

### When you submit a URL:

```
1. Frontend sends HTTPS request to backend
2. Backend fetches public HTML/CSS/JS
3. BeautifulSoup parses the DOM
4. Algorithms analyze in parallel:
   ✓ Text analysis (readability, sentiment)
   ✓ Structure analysis (headings, layout)
   ✓ Link analysis (internal, external)
   ✓ Tech detection (frameworks, tools)
   ✓ Security scanning (headers, certificates)
   ✓ SEO analysis (metadata, structured data)
5. Results calculated (overall score)
6. Data stored in SQLite database
7. Results sent back to frontend
8. Dashboard updates with visualizations
```

## 💾 Data Storage

- **Frontend**: Browser `localStorage` only
- **Backend**: SQLite database (local file)
- **No Cloud**: Everything is local
- **Privacy**: No external tracking

## 🚀 Next Steps

1. **Analyze Multiple Websites**: Compare insights
2. **Study Different Domains**: See patterns
3. **Check Your Own Site**: Find improvement areas
4. **Review Code**: Understand analytics modules
5. **Contribute Features**: Fork & improve!

## 📖 Documentation

- **README.md** - Full feature documentation
- **DEVELOPMENT.md** - Architecture & development guide
- **API Docs** - `http://localhost:8000/docs`
- **Frontend Code** - Well-commented components
- **Backend Code** - Detailed module documentation

## 🎓 Learning Resources

### Concepts Used
- **NLP**: TextBlob, VADER sentiment
- **ML**: Scikit-learn topic modeling
- **Web Scraping**: BeautifulSoup parsing
- **REST API**: FastAPI async framework
- **React**: Hooks, context, state management
- **Tailwind**: Utility-first CSS

### Technologies Deep-Dive
- FastAPI: `https://fastapi.tiangolo.com/`
- React: `https://react.dev/`
- Tailwind: `https://tailwindcss.com/`
- BeautifulSoup: `https://www.crummy.com/software/BeautifulSoup/`

## 🤝 Help & Support

### Common Issues

| Issue | Solution |
|-------|----------|
| "Address already in use" | Kill port: `Get-Process python \| Stop-Process` |
| CORS error | Ensure `http://localhost:5173` in CORS origins |
| Database locked | Delete `app/data/weblens.db` and restart |
| Slow analysis | Normal first time - cached after |
| Memory error | Some large sites may timeout (browser limit) |

### Questions?
- Check **DEVELOPMENT.md** for deep dives
- Review **backend/app/services/** for code
- Check **README.md** for feature details

---

**You're ready! Start analyzing! 🎉**

## 🎯 What to Explore

### For Developers
- Open DevTools (F12) → Console
- Watch network requests to API
- Inspect React component hierarchy
- Try API endpoints in `/docs`

### For Product Managers
- Note which metrics are most valuable
- Think about export features (PDF, CSV)
- Consider API tier system
- Plan competitive analysis features

### For Security Enthusiasts
- Check Security headers detected
- Review vulnerability scanning
- Test on intentionally vulnerable sites
- Compare security across domains

### For Data Scientists
- Export analysis data (future feature)
- Train ML models on insights
- Analyze trends over time
- Build predictive models

---

Happy analyzing! 🌐✨
