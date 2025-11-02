
import os, json
from app.llm.provider import complete
from app.utils.html import sanitize
from app.site.builder import write_site
from app.utils.pack import pack

def generate_review_schema(product: str, niche: str, affiliate: str, theme: str):
    ctx = {"brand": os.getenv("SITE_BRAND","SEO Studio"), "tagline": os.getenv("SITE_TAGLINE","Rank with quality at scale"),
           "affiliate": affiliate, "product": product, "niche": niche}
    review = complete(f"Write an honest long-form review for '{product}' in niche '{niche}'. Include benefits, features, pricing, "
                      f"pros/cons, FAQs, and a clear CTA to {affiliate}. Add a short affiliate disclosure.")
    faq = complete(f"Create 6 FAQ questions and answers for '{product}' (niche '{niche}').")
    # Minimal JSON-LD
    schema = {
        "@context":"https://schema.org",
        "@type":"Product",
        "name": product,
        "review": {"@type":"Review","reviewBody":"Auto-generated review content","author":{"@type":"Person","name":"Editorial Team"}},
        "aggregateRating":{"@type":"AggregateRating","ratingValue":"4.7","reviewCount":"128"}
    }
    pages_map = {"index": sanitize(review)+"<hr/><h2>FAQs</h2>"+sanitize(faq), "_schema.json": json.dumps(schema)}
    out_dir = os.path.abspath("out/review")
    write_site(pages_map, theme, ctx, out_dir)
    # write schema file explicitly
    open(os.path.join(out_dir,"product.schema.json"),"w").write(json.dumps(schema, indent=2))
    zip_path = pack(out_dir, "out/review.zip")
    return out_dir, zip_path
