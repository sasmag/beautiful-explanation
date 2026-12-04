"""Build the kit's pages and check every local link.

    python3 -I build/build_pages.py

1. lektion.src.html -> lektion.html and arbeitshilfe.src.html -> arbeitshilfe.html (fonts and page system inlined
   by the shared inline.py).
2. trainer-pruefbogen.md -> trainer-pruefbogen.html (build_pruefbogen.py).
3. Link check over every HTML page of the kit: each local href must name an existing file, and each #fragment must
   name an id in that file. Exits non-zero on any dead link (review 1 found 27 dead links in v1).
"""
import os
import re
import subprocess
import sys

KIT = "/home/user/beautiful-explanation/experiments/2026-12-action-kit-1"
SHARED = "/home/user/beautiful-explanation/experiments/2026-12-first-four/shared"
HERE = os.path.dirname(os.path.abspath(__file__))

for src, out in [("lektion.src.html", "lektion.html"), ("arbeitshilfe.src.html", "arbeitshilfe.html"),
                 ("pruefung.src.html", "pruefung.html")]:
    if os.path.exists(f"{KIT}/{src}"):
        subprocess.run([sys.executable, "-I", f"{SHARED}/inline.py", f"{KIT}/{src}", f"{KIT}/{out}"], check=True)
subprocess.run([sys.executable, "-I", f"{HERE}/build_pruefbogen.py"], check=True)

HREF = re.compile(r'\bhref\s*=\s*"([^"]*)"')
ID = re.compile(r'\bid\s*=\s*"([^"]+)"')
pages = sorted(p for p in os.listdir(KIT) if p.endswith(".html") and not p.endswith(".src.html"))
ids = {}
dead = []
checked = 0
for p in pages:
    html = open(f"{KIT}/{p}", encoding="utf-8").read()
    html = re.sub(r"<style>.*?</style>", "", html, flags=re.S)
    html = re.sub(r"<!--.*?-->", "", html, flags=re.S)
    for href in HREF.findall(html):
        if re.match(r"^(https?:|mailto:|data:|javascript:)", href) or href == "":
            continue
        path, _, frag = href.partition("#")
        target = os.path.normpath(os.path.join(KIT, path)) if path else f"{KIT}/{p}"
        checked += 1
        if not os.path.exists(target):
            dead.append(f"{p}: {href} (file missing)")
            continue
        if frag and target.endswith(".html"):
            if target not in ids:
                ids[target] = set(ID.findall(open(target, encoding="utf-8").read()))
            if frag not in ids[target]:
                dead.append(f"{p}: {href} (no id '{frag}')")
print(f"link check: {checked} local links in {len(pages)} pages, {len(dead)} dead")
for d in dead:
    print("  DEAD", d)
sys.exit(1 if dead else 0)
