
import os
from app.llm.provider import complete
from app.utils.html import sanitize
from app.site.builder import write_site
from app.utils.pack import pack

def generate_topical(topic: str, product: str, affiliate: str, keywords: str, pages: int, theme: str):
    ctx = {"brand": os.getenv("SITE_BRAND","SEO Studio"), "tagline": os.getenv("SITE_TAGLINE","Rank with quality at scale"),
           "affiliate": affiliate, "product": product, "topic": topic}
    # Pillar
    pillar = complete(f"Write a comprehensive pillar page for '{topic}' linking to {pages} supporting articles. "
                      f"Include TL;DR, steps, mistakes, and a CTA to {affiliate}. Keywords: {keywords}.")
    pages_map = {"index": sanitize(pillar)}
    # Cluster
    for i in range(1, pages+1):
        c = complete(f"Write supporting article #{i} for '{topic}'. Include cross-links suggestions and a CTA to {affiliate}. "
                     f"Target long-tail with Keywords: {keywords}.")
        pages_map[f"p{i:02d}"] = sanitize(c)
    out_dir = os.path.abspath("out/topical")
    write_site(pages_map, theme, ctx, out_dir)
    zip_path = pack(out_dir, "out/topical.zip")
    return out_dir, zip_path
