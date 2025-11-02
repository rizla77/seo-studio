
import os
from app.llm.provider import complete
from app.utils.html import sanitize
from app.site.builder import write_site
from app.utils.pack import pack

def generate_comparison_hub(niche: str, products_csv: str, affiliate: str, theme: str):
    products = [p.strip() for p in products_csv.split(",") if p.strip()][:6]
    ctx = {"brand": os.getenv("SITE_BRAND","SEO Studio"), "tagline": os.getenv("SITE_TAGLINE","Rank with quality at scale"),
           "affiliate": affiliate, "niche": niche}
    # Overview page
    overview = complete(f"Create a comparison hub intro for niche '{niche}'. Summarize {', '.join(products)} and explain criteria. "
                        f"Add CTA to {affiliate}.")
    pages_map = {"index": sanitize(overview)}
    # Each comparison page
    for i in range(len(products)):
        for j in range(i+1, len(products)):
            a, b = products[i], products[j]
            html = complete(f"Write a detailed comparison '{a} vs {b}' for niche '{niche}'. Include table, pros/cons, who should buy which, "
                            f"and a CTA to {affiliate}.")
            pages_map[f"{a.replace(' ','_')}-vs-{b.replace(' ','_')}"] = sanitize(html)
    out_dir = os.path.abspath("out/comparison")
    write_site(pages_map, theme, ctx, out_dir)
    zip_path = pack(out_dir, "out/comparison.zip")
    return out_dir, zip_path
