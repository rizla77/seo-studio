
import os, shutil, json
from jinja2 import Environment, FileSystemLoader, select_autoescape

def env_for(theme: str):
    base_dir = os.path.dirname(__file__)
    template_dir = os.path.join(base_dir, 'themes', theme)
    return Environment(loader=FileSystemLoader(template_dir), autoescape=select_autoescape(['html','xml'])), template_dir

def write_site(pages: dict, theme: str, ctx: dict, out_dir: str):
    env, template_dir = env_for(theme)
    os.makedirs(out_dir, exist_ok=True)
    # Render known pages
    for name, body in pages.items():
        if name.startswith("_"):  # meta
            continue
        tpl = env.get_template(f"{name}.html") if os.path.exists(os.path.join(template_dir,f"{name}.html")) else env.get_template("page.html")
        html = tpl.render(content=body, **ctx)
        open(os.path.join(out_dir, f"{name}.html"), "w", encoding="utf-8").write(html)
    # assets
    assets_src = os.path.join(template_dir, "assets")
    assets_dst = os.path.join(out_dir, "assets")
    if os.path.isdir(assets_src):
        os.makedirs(assets_dst, exist_ok=True)
        for f in os.listdir(assets_src):
            shutil.copy(os.path.join(assets_src,f), os.path.join(assets_dst,f))
    # sitemap
    urls = [f for f in pages.keys() if not f.startswith("_")]
    sm = ["<?xml version='1.0' encoding='UTF-8'?>","<urlset xmlns='http://www.sitemaps.org/schemas/sitemap/0.9'>"]
    sm += [f"  <url><loc>/{u}.html</loc></url>" for u in urls]
    sm.append("</urlset>")
    open(os.path.join(out_dir,"sitemap.xml"),"w").write("\n".join(sm))
    # schema stub
    open(os.path.join(out_dir,"schema.json"),"w").write(json.dumps({"@context":"https://schema.org"}))
    return out_dir
