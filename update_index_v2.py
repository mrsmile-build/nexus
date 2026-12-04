import os, re, glob, datetime

REPO = os.path.expanduser("~/ai-business")
OUT_DIR = os.path.join(REPO, "public", "resources")
INDEX_PATH = os.path.join(OUT_DIR, "index.html")

def get_meta(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            c = f.read()
        t_m = re.search(r'<title>(.*?) \| AI Business</title>', c)
        d_m = re.search(r'<meta name="description" content="(.*?)">', c)
        return (t_m.group(1) if t_m else ""), (d_m.group(1)[:150]+"..." if d_m else "")
    except: return "", ""

files = sorted(glob.glob(os.path.join(OUT_DIR, "*.html")))
files = [f for f in files if os.path.basename(f) != "index.html"]

seen_titles = set()
cards = []
for fp in files:
    slug = os.path.basename(fp).replace(".html","")
    title, desc = get_meta(fp)
    if not title or title in seen_titles: continue
    seen_titles.add(title)
    cards.append((slug, title, desc))

cards.sort(key=lambda x: x[1])  # Sort by title alphabetically

html_out = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Free Business Growth Resources | AI Business</title>
<meta name="description" content="Practical guides for African entrepreneurs: find customers, follow up, invoice, book appointments. Written with Nigerian examples, applicable globally.">
<style>body{{font-family:system-ui,-apple-system,sans-serif;background:#f8fafc;color:#334155;margin:0;padding:0}}header{{background:#0f172a;color:white;padding:40px 20px;text-align:center}}main{{max-width:800px;margin:0 auto;padding:20px}}footer{{text-align:center;padding:40px;font-size:12px;color:#94a3b8}}.card{{display:block;background:#fff;border:1px solid #e2e8f0;border-radius:12px;padding:20px;margin-bottom:16px;box-shadow:0 2px 4px rgba(0,0,0,.05);transition:.2s;text-decoration:none;color:inherit}}.card:hover{{transform:translateY(-2px);box-shadow:0 4px 8px rgba(0,0,0,.1)}}h3{{margin:0 0 8px;font-size:18px;color:#1e293b}}p{{margin:0;font-size:14px;color:#64748b;line-height:1.5}}</style>
</head>
<body>
<header>
  <h1 style="margin:0 0 10px">📚 Free Business Growth Resources</h1>
  <p style="opacity:0.8;margin:0">Guides for African SMEs • Using Nigeria as case study • Applicable across continent</p>
</header>
<main>
'''

for slug, title, desc in cards:
    url = f"/resources/{slug}.html"
    html_out += f'''<a href="{url}" class="card">
  <h3>{title}</h3>
  <p>{desc}</p>
</a>\n'''

html_out += f'''</main>
<footer>© {datetime.date.today().year} AI Business. Built for African Entrepreneurs.</footer>
</body></html>'''

with open(INDEX_PATH, 'w', encoding='utf-8') as f:
    f.write(html_out)

print(f"✅ Rebuilt index with {len(cards)} unique articles.")
