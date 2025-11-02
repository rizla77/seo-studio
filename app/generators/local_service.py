
import os
from app.llm.provider import complete
from app.utils.html import sanitize
from app.site.builder import write_site
from app.utils.pack import pack

def generate_local_pages(business: str, services_csv: str, cities_csv: str, affiliate: str, theme: str):
    services = [s.strip() for s in services_csv.split(",") if s.strip()]
    cities = [c.strip() for c in cities_csv.split(",") if c.strip()]
    ctx = {"brand": business, "tagline": "Local experts you can trust", "affiliate": affiliate, "business": business}
    # Home
    home = complete(f"Write a local business homepage for '{business}'. Highlight services: {', '.join(services)} and service areas: {', '.join(cities)}. "
                    f"Include CTA to {affiliate or 'booking/contact'} and a friendly guarantee.")
    pages_map = {"index": sanitize(home)}
    # Service × City pages
    for s in services:
        for c in cities:
            html = complete(f"Write a unique local service page for '{business}' offering '{s}' in '{c}'. "
                            f"Include intro, why choose us, 5-step process, 5 FAQs, and CTA to {affiliate or 'booking/contact'}.
"
                            f"Make it specific to {c} with landmarks/neighborhood notes.")
            pages_map[f"{s.replace(' ','-')}-{c.replace(' ','-')}"] = sanitize(html)
    out_dir = os.path.abspath("out/local")
    write_site(pages_map, theme, ctx, out_dir)
    zip_path = pack(out_dir, "out/local.zip")
    return out_dir, zip_path
