"""Make a page self-contained: replace every <link ... data-inline> stylesheet and every
<script src=... data-inline></script> with the file's contents.

    python3 -I inline.py SOURCE.html OUTPUT.html

Paths in href/src are resolved relative to SOURCE.html. Renderers write the page with link tags
(see template.html) and run this; they never copy the base64 font data by hand. Standard library
only. Exits non-zero if a referenced file is missing or if anything external is left (http:, https:,
or protocol-relative URLs in src/href, or @import).
"""
import os
import re
import sys

LINK = re.compile(r'<link\b[^>]*\bhref\s*=\s*"[^"]+"[^>]*\bdata-inline\b[^>]*>', re.I)
SCRIPT = re.compile(r'<script\b[^>]*\bsrc\s*=\s*"[^"]+"[^>]*\bdata-inline\b[^>]*>\s*</script>', re.I)
ATTR = lambda name: re.compile(r'\b' + name + r'\s*=\s*"([^"]+)"', re.I)


def main(src, out):
    base = os.path.dirname(os.path.abspath(src))
    html = open(src, encoding="utf-8").read()

    def read(path):
        full = os.path.normpath(os.path.join(base, path))
        if not os.path.isfile(full):
            sys.exit(f"inline.py: missing file {full}")
        return open(full, encoding="utf-8").read()

    def css(m):
        href = ATTR("href").search(m.group(0)).group(1)
        return f"<style>/* inlined: {os.path.basename(href)} */\n{read(href)}\n</style>"

    def js(m):
        path = ATTR("src").search(m.group(0)).group(1)
        return f"<script>/* inlined: {os.path.basename(path)} */\n{read(path)}\n</script>"

    html = LINK.sub(css, html)
    html = SCRIPT.sub(js, html)
    # Anything the browser would load from the network. Plain <a href="https://..."> links to
    # sources are allowed: they are not loaded.
    external = re.findall(r'\bsrc\s*=\s*"(?:https?:)?//[^"]*"', html, re.I)
    external += re.findall(r'<link\b[^>]*\bhref\s*=\s*"(?:https?:)?//[^"]*"', html, re.I)
    external += re.findall(r'@import\b|url\(\s*["\']?(?:https?:)?//', html, re.I)
    external += re.findall(r'<link\b[^>]*\bstylesheet\b[^>]*>', html, re.I)  # not inlined
    if external:
        sys.exit(f"inline.py: external resources left: {external[:5]}")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(html)
    print(f"{out}: {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
