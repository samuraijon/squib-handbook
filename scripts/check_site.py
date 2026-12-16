#!/usr/bin/env python3
"""Check the built site. Usage: check_site.py [DIR] (default: site)."""
import html
import os
import re
import sys

DIR = sys.argv[1] if len(sys.argv) > 1 else "site"
BASE = "https://samuraijon.github.io/squib-handbook/"
REQUIRED = ["index.html", "bullet.html", "handbook.html", "preface.html", "on-set.html", "portfolio.html", "about.html", "404.html",
            "robots.txt", "sitemap.xml", "style.css", "site.js"]
FORBIDDEN = ["wiring", "circuit", "shunted", "two-hand", "arm, countdown",
             "0.5 to 2.5", "licensed crews", "clear words", "order of a take",
             "mounting and wiring"]
errors = []


def err(msg):
    errors.append(msg)


if not os.path.isdir(DIR):
    print(f"FAIL: {DIR} is not a directory")
    sys.exit(1)

for name in REQUIRED:
    if not os.path.exists(os.path.join(DIR, name)):
        err(f"missing required file: {name}")

pages = sorted(f for f in os.listdir(DIR) if f.endswith(".html") and f != "404.html")
if len(pages) < 13:
    err(f"expected at least 13 pages, found {len(pages)}")

for fname in pages + (["404.html"] if os.path.exists(os.path.join(DIR, "404.html")) else []):
    path = os.path.join(DIR, fname)
    s = open(path, encoding="utf-8").read()
    if 'lang="en-GB"' not in s:
        err(f"{fname}: html lang is not en-GB")
    if not re.search(r"<title>[^<]+</title>", s):
        err(f"{fname}: missing or empty title")
    if not re.search(r'<meta name="description" content="[^"]+"', s):
        err(f"{fname}: missing or empty description")
    if '<main id="main">' not in s:
        err(f"{fname}: missing main id=main")
    h1s = len(re.findall(r"<h1[ >]", s))
    if h1s != 1:
        err(f"{fname}: expected 1 h1, found {h1s}")
    ids = re.findall(r'id="([^"]+)"', s)
    dupes = sorted({i for i in ids if ids.count(i) > 1})
    if dupes:
        err(f"{fname}: duplicate ids: {', '.join(dupes)}")
    idset = set(ids)
    for href in re.findall(r'<a\b[^>]*href="([^"]+)"', s):
        href = html.unescape(href)
        if href.startswith(("http://", "https://", "mailto:", "tel:")):
            continue
        target, _, anchor = href.partition("#")
        target = target.split("?")[0]
        if not target:
            if anchor and anchor not in idset:
                err(f"{fname}: missing same-page anchor #{anchor}")
            continue
        target_path = os.path.join(DIR, target)
        if not os.path.exists(target_path):
            err(f"{fname}: link target missing: {href}")
            continue
        if anchor and f'id="{anchor}"' not in open(target_path, encoding="utf-8").read():
            err(f"{fname}: anchor missing in {target}: #{anchor}")
    for tag in re.findall(r"<img\b[^>]*>", s):
        if "alt=" not in tag:
            err(f"{fname}: image without alt attribute: {tag[:80]}")
        src = re.search(r'src="([^"]+)"', tag)
        if src and not src.group(1).startswith(("http", "data:")):
            if not os.path.exists(os.path.join(DIR, src.group(1))):
                err(f"{fname}: image missing: {src.group(1)}")

# Held-back terms: no firing or wiring detail on any handbook chapter page.
CHAPTER_PAGES = [p for p in pages if p.startswith(("bullet", "arrow", "blade", "on-set", "blood", "faq", "preface", "handbook"))]
for fname in CHAPTER_PAGES:
    b = open(os.path.join(DIR, fname), encoding="utf-8").read().lower()
    for term in FORBIDDEN:
        if term in b:
            err(f"{fname}: held-back term found: {term}")

hist_path = os.path.join(DIR, "bullet-history.html")
if not os.path.exists(hist_path):
    err("missing bullet-history.html (patent list)")
else:
    b = open(hist_path, encoding="utf-8").read().lower()
    if b.count('class="pstat"') != 9:
        err(f"bullet-history.html: expected 9 patent status rows, found {b.count('class=\"pstat\"')}")
    if '<p class="sources"><b>reviewed.</b>' not in b:
        err("bullet-history.html: missing reviewed date")

if os.path.exists(os.path.join(DIR, "sitemap.xml")):
    sm = open(os.path.join(DIR, "sitemap.xml"), encoding="utf-8").read()
    locs = re.findall(r"<loc>([^<]+)</loc>", sm)
    if not locs:
        err("sitemap.xml: no locations")
    for loc in locs:
        rel = loc.replace(BASE, "")
        rel = "index.html" if rel in ("", "/") else rel
        if not os.path.exists(os.path.join(DIR, rel)):
            err(f"sitemap.xml: missing page: {loc}")

if os.path.exists(os.path.join(DIR, "robots.txt")):
    robots = open(os.path.join(DIR, "robots.txt"), encoding="utf-8").read()
    if "Sitemap: " + BASE + "sitemap.xml" not in robots:
        err("robots.txt: sitemap line missing or wrong")

if os.path.exists(os.path.join(DIR, "404.html")):
    if 'name="robots" content="noindex"' not in open(os.path.join(DIR, "404.html"), encoding="utf-8").read():
        err("404.html: missing noindex")

if errors:
    print(f"FAIL: {len(errors)} error(s)")
    for e in errors:
        print(" -", e)
    sys.exit(1)

print(f"OK: {len(pages)} pages; links, anchors, images, required files and held-back terms checked")
