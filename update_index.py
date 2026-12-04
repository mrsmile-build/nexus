import os, re, glob, datetime

REPO = os.path.expanduser("~/ai-business")
OUT_DIR = os.path.join(REPO, "public", "resources")
INDEX_PATH = os.path.join(OUT_DIR, "index.html")

def get_title_and_desc(filepath):
    """Extract title and meta description from HTML file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Extract Title
        title_match = re.search(r'<title>(.*?) \| AI Business</title>', content)
        title = title_match.group(1) if title_match else os.path.basename(filepath).replace('.html','').replace('-',' ').title()
        
        # Extract Meta Description
        desc_match = re.search(r'<meta name="description" content="(.*?)">', content)
        desc = desc_match.group(1)[:150] + "..." if desc_match else "Practical guide for Nigerian businesses."
        
        return title, desc
    except Exception as e:
        return "Unknown Guide", "Error loading details."

def main():
    files = sorted(glob.glob(os.path.join(OUT_DIR, "*.html")))
    # Exclude index.html itself
    files = [f for f in files if os.path.basename(f) != "index.html"]
    
    cards_html = ""
    for filepath in files:
        slug = os.path.basename(filepath).replace(".html", "")
        title, desc = get_title_and_desc(filepath)
        url = f"/resources/{slug}.html"
        
        cards_html += f'''
        <a href="{url}" style="text-decoration:none;color:inherit;display:block;background:#ffffff;border:1px solid #e2e8f0;border-radius:12px;padding:20px;margin-bottom:16px;box-shadow:0 2px 4px rgba(0,0,0,0.05);transition:transform 0.2s">
          <h3 style="margin:0 0 8px;font-size:18px;color:#1e293b">{title}</h3>
          <p style="margin:0;font-size:14px;color:#64748b;line-height:1.5">{desc}</p>
        </a>'''

    html_content = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Free Business Growth Resources | AI Business</title>
<meta name="description" content="Practical, no-fluff guides to help African entrepreneurs find customers, win them, and never lose them.">
<style>body{{font-family:system-ui,-apple-system,sans-serif;background:#f8fafc;color:#334155;margin:0;padding:0}}header{{background:#0f172a;color:white;padding:40px 20px;text-align:center}}main{{max-width:800px;margin:0 auto;padding:20px}}footer{{text-align:center;padding:40px;font-size:12px;color:#94a3b8}}</style>
</head>
<body>
<header>
  <h1 style="margin:0 0 10px">📚 Free Business Growth Resources</h1>
  <p style="opacity:0.8;margin:0">Practical, no-fluff guides to help you find customers, win them, and never lose them.</p>
</header>
<main>
  {cards_html}
</main>
<footer>
  © {datetime.date.today().year} AI Business. Built for African Entrepreneurs.
</footer>
</body>
</html>'''
    
    with open(INDEX_PATH, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"✅ Updated index.html with {len(files)} articles.")

if __name__ == "__main__":
    main()
