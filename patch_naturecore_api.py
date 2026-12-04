import sys

path = 'core/api.py'
try:
    s = open(path).read()
except FileNotFoundError:
    print("MISSING core/api.py"); sys.exit(1)

changed = False

# Add imports at the top
if 'import glob' not in s:
    s = 'import os\nimport glob\n' + s
    changed = True; print("api: added os/glob imports")

# Add endpoints before the first @app.post
marker = '@app.post("/chat"'
if marker in s and '"/naturecore/list"' not in s:
    endpoints = '''
@app.get("/naturecore/list")
def naturecore_list():
    base = "content/naturecore/modules"
    if not os.path.exists(base): return {"modules": []}
    files = sorted(glob.glob(os.path.join(base, "*.md")))
    modules = []
    for f in files:
        name = os.path.basename(f).replace(".md", "")
        with open(f, 'r', encoding='utf-8') as file:
            first_line = file.readline().strip().lstrip("# ")
        modules.append({"slug": name, "title": first_line})
    return {"modules": modules}

@app.get("/naturecore/module/{slug}")
def naturecore_module(slug: str):
    path = f"content/naturecore/modules/{slug}.md"
    if not os.path.exists(path):
        return {"error": "Module not found"}
    with open(path, 'r', encoding='utf-8') as f:
        return {"slug": slug, "content": f.read()}

'''
    s = s.replace(marker, endpoints + marker)
    changed = True; print("api: added /naturecore endpoints")

if changed:
    open(path, 'w').write(s)
    print("api.py updated successfully")
else:
    print("api.py already up to date")
