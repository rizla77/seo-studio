
# SEO Studio v1.0

A visually appealing web app to generate:
- **Topical Authority clusters** (pillar + cluster pages, internal links)
- **Comparison hubs** ("X vs Y vs Z" pages with tables + verdicts)
- **Review Schema booster** (review pages with Product/Review/FAQ schema)
- **Local service pages** (city × service combinator with unique content)

## Quick Start
1. Install Python 3.11+
2. Copy env: `cp .env.example .env` (optional: set OPENAI_API_KEY for AI content; without it, demo content renders)
3. Install deps:
   ```bash
   pip install fastapi uvicorn jinja2 "pydantic<3" requests python-multipart beautifulsoup4 bleach redis rq
   ```
4. Run:
   ```bash
   uvicorn app.main:app --reload --port 8080
   ```
5. Open the web UI: http://localhost:8080

## Docker
```bash
cp .env.example .env
docker build -t seo-studio:latest .
docker run -p 8080:8080 --env-file .env seo-studio:latest
```

## Deploy
- **Railway/Render/Fly.io**: use Dockerfile.
- **VPS**: run `uvicorn` behind Nginx.
- Generated static sites live under `out/<module>/` and can be hosted on Netlify/Vercel/S3/Cloudflare Pages.

Enjoy!
