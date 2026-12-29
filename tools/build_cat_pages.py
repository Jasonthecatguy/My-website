"""Creates a real page for every individual cat (/cats/<breed>/<id>/) listed in BREED_CATS,
so Google gets a working page instead of "Not found (404)". Run after adding or removing cats:
    python3 tools/build_cat_pages.py
"""
import json, os, re, html, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
cats = json.loads(re.search(r"const BREED_CATS = (\{.*?\});\n", src).group(1))
slug = lambda n: re.sub(r"^-|-$", "", re.sub(r"[^a-z0-9]+", "-", n.lower()))
SITE = "https://jasonthecatguy.com"
made = []
for breed, items in cats.items():
    for c in items:
        path = f"/cats/{slug(breed)}/{c['id'].lower()}/"
        title = f"{breed} {c['id']} | Jasonthecatguy"
        bits = [c.get("sex"), f"born {c['born']}" if c.get("born") else None, "locally sourced" if c.get("o") == "local" else "imported" if c.get("o") == "imp" else None]
        desc = f"{breed} cat {c['id']} available in Nigeria" + (" (" + ", ".join(b for b in bits if b) + ")" if any(bits) else "") + ". Ask Jasonthecatguy on WhatsApp to confirm availability and delivery."
        img = f"{SITE}/img/cats/{c['imgs'][0]}.webp" if c.get("imgs") else f"{SITE}/img/hero-jason3.webp"
        t, d = html.escape(title, quote=True), html.escape(desc, quote=True)
        page = src
        page = re.sub(r"<title>.*?</title>", f"<title>{t}</title>", page, count=1)
        page = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{d}">', page, count=1)
        page = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{SITE}{path}">', page, count=1)
        page = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{t}">', page, count=1)
        page = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{d}">', page, count=1)
        page = re.sub(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{img}">', page, count=1)
        page = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{SITE}{path}">', page, count=1)
        os.makedirs(ROOT + path, exist_ok=True)
        open(ROOT + path + "index.html", "w", encoding="utf-8").write(page)
        made.append(path)
# remove pages of cats that are no longer listed
for breed_dir in os.listdir(os.path.join(ROOT, "cats")):
    bd = os.path.join(ROOT, "cats", breed_dir)
    if not os.path.isdir(bd): continue
    for sub in os.listdir(bd):
        p = f"/cats/{breed_dir}/{sub}/"
        if os.path.isdir(ROOT + p) and p not in made: shutil.rmtree(ROOT + p)
# sitemap
sm_path = os.path.join(ROOT, "sitemap.xml"); sm = open(sm_path, encoding="utf-8").read()
sm = re.sub(r"\s*<url><loc>https://jasonthecatguy\.com/cats/[^/<]+/[^/<]+/</loc>.*?</url>", "", sm)
add = "".join(f"\n  <url><loc>{SITE}{p}</loc></url>" for p in made)
sm = sm.replace("\n</urlset>", add + "\n</urlset>")
open(sm_path, "w", encoding="utf-8").write(sm)
print("cat pages:", made)
