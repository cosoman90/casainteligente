from pathlib import Path
from html.parser import HTMLParser
import re
import sys

DIST = Path(__file__).resolve().parent / "dist"
html_files = list(DIST.rglob("*.html"))
print(f"HTML files: {len(html_files)}")

# 1) Unrendered template markers
bad = []
for f in html_files:
    t = f.read_text(encoding="utf-8")
    for pat in ("{{", "{%", "{#"):
        if pat in t:
            bad.append((f, pat))
print("Unrendered markers:", bad or "none")


# 2) Internal link check
class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for key in ("href", "src", "action"):
            v = a.get(key)
            if v:
                self.links.append(v)


missing = set()
checked = 0
for f in html_files:
    parser = LinkParser()
    parser.feed(f.read_text(encoding="utf-8"))
    for link in parser.links:
        if link.startswith(("http://", "https://", "mailto:", "tel:", "#", "data:")):
            continue
        path = link.split("#")[0].split("?")[0]
        if not path:
            continue
        checked += 1
        if path.startswith("/"):
            rel = path.strip("/")
            target = (DIST / "index.html") if not rel else (DIST / rel / "index.html")
            asset = DIST / rel
            if not (target.exists() or (rel and asset.exists())):
                missing.add((str(path), str(f.relative_to(DIST))))
print(f"Internal links checked: {checked}")
print("Missing targets:", sorted(missing) or "none")

# 3) Legal page sanity
for name in ("aviso-legal", "politica-privacidad", "politica-cookies", "afiliados"):
    p = DIST / name / "index.html"
    if p.exists():
        t = p.read_text(encoding="utf-8")
        has_md = bool(re.search(r"^#{1,3} ", t, re.MULTILINE))
        print(f"legal/{name}: {p.stat().st_size} bytes, raw-markdown-left={has_md}")
sys.exit(0)
