
import os, io, zipfile, glob, shutil
from fastapi import FastAPI, Request, Form, UploadFile
from fastapi.responses import HTMLResponse, FileResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.generators.topical import generate_topical
from app.generators.comparison import generate_comparison_hub
from app.generators.review_schema import generate_review_schema
from app.generators.local_service import generate_local_pages

app = FastAPI(title="SEO Studio v1.0")
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/generate/topical", response_class=HTMLResponse)
async def gen_topical(request: Request,
                      topic: str = Form(...),
                      product: str = Form(...),
                      affiliate: str = Form(...),
                      keywords: str = Form(""),
                      pages: int = Form(8),
                      theme: str = Form("clean")):
    out_dir, zip_path = generate_topical(topic, product, affiliate, keywords, pages, theme)
    return templates.TemplateResponse("done.html", {"request": request, "title": "Topical Cluster Ready", "out_dir": out_dir, "zip_path": zip_path})

@app.post("/generate/comparison", response_class=HTMLResponse)
async def gen_comparison(request: Request,
                         niche: str = Form(...),
                         products: str = Form(...),
                         affiliate: str = Form(...),
                         theme: str = Form("clean")):
    out_dir, zip_path = generate_comparison_hub(niche, products, affiliate, theme)
    return templates.TemplateResponse("done.html", {"request": request, "title": "Comparison Hub Ready", "out_dir": out_dir, "zip_path": zip_path})

@app.post("/generate/review", response_class=HTMLResponse)
async def gen_review(request: Request,
                     product: str = Form(...),
                     niche: str = Form(...),
                     affiliate: str = Form(...),
                     theme: str = Form("clean")):
    out_dir, zip_path = generate_review_schema(product, niche, affiliate, theme)
    return templates.TemplateResponse("done.html", {"request": request, "title": "Review Schema Site Ready", "out_dir": out_dir, "zip_path": zip_path})

@app.post("/generate/local", response_class=HTMLResponse)
async def gen_local(request: Request,
                    business: str = Form(...),
                    services: str = Form(...),
                    cities: str = Form(...),
                    affiliate: str = Form(""),
                    theme: str = Form("clean")):
    out_dir, zip_path = generate_local_pages(business, services, cities, affiliate, theme)
    return templates.TemplateResponse("done.html", {"request": request, "title": "Local Pages Ready", "out_dir": out_dir, "zip_path": zip_path})

@app.get("/download")
def download(zip_path: str):
    return FileResponse(zip_path, filename=os.path.basename(zip_path))
