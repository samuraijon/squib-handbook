#!/usr/bin/env python3
"""The Squib Handbook v4. Usage: build_v4.py OUT_DIR  (images in OUT_DIR/img; fonts copied server-side to fonts/dinish/)
Optional hero loop video: put a muted mp4 at OUT_DIR/img/hero-loop.mp4 and it is used automatically."""
import os, sys, math, random, re, time
OUT = sys.argv[1]
VER = time.strftime("%Y%m%d%H%M%S", time.gmtime())   # cache-buster: each build gets a new style.css and site.js address
NAME = "Samurai ESFX"      # working title: Samurai Engineering Special Effects
_uid = 0
def next_id(prefix):
    global _uid
    _uid += 1
    return f"{prefix}{_uid}"
LINK_MAP = {"history.html": ("bullet.html", "history"), "device.html": ("bullet.html", "device"),
            "digital.html": ("bullet.html", "digital"), "costume.html": ("bullet.html", "costume"),
            "on-set.html": ("bullet.html", "safety")}

def rewrite_links(html):
    """Old chapter links now point into the merged guides."""
    def one(m):
        dest, pre = LINK_MAP[m.group(1) + ".html"]
        return f'{dest}#{pre}-{m.group(2)}'
    html = re.sub(r'(history|device|digital|costume|on-set)\.html#([\w-]+)', one, html)
    return re.sub(r'(history|device|digital|costume|on-set)\.html(?!\w)', lambda m: LINK_MAP[m.group(1) + ".html"][0], html)
os.makedirs(OUT, exist_ok=True)
for stale in ("history.html", "device.html", "digital.html", "costume.html", "on-set.html"):
    f = os.path.join(OUT, stale)
    if os.path.exists(f):
        os.remove(f)

HERO_VIDEO = os.path.exists(os.path.join(OUT, "img/hero-loop.mp4"))

HB = [  # guides: file, short, title, accent, one-liner
    ("bullet.html", "Bullets", "Bullet hits", "#ff6f8f", "Squibs, air rigs and digital blood."),
    ("arrows.html", "Arrows", "Arrow hits and stabbings", "#8e5cf0", "Prop arrows, retractable blades and prepared costumes."),
    ("blood.html", "Blood", "Fake blood", "#e0345a", "What the blood is made of, and how it gets there."),
]
HB_ICON = {'bullet.html':'drip','arrows.html':'arrow','blood.html':'drop'}
NAV = [("index.html", "Effects", True), ("portfolio.html", "Portfolio", False),
       ("kit.html", "Kits", False), ("about.html", "About", False), ("get-it-done.html", "Get it done", False)]
MENU = [(h[0], h[2], h[3], h[4]) for h in HB] + [
    ("faq.html", "Frequently asked questions", "#2bc0ad", "Short answers about screen effects and production.")]

# ---------------------------------------------------------------- art

ICON = {
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "layers": '<path d="M12 3 3 8l9 5 9-5-9-5Z"/><path d="m3 13 9 5 9-5"/>',
 "screen": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
 "drop": '<path d="M12 3s6 7 6 11a6 6 0 0 1-12 0c0-4 6-11 6-11Z"/>',
 "jacket": '<path d="M8 3 4 6v15h5v-9M16 3l4 3v15h-5v-9M8 3l4 4 4-4M12 7v14"/>',
 "clap": '<path d="M3 10h18v10H3zM3 10l2-6 16 2-1 4"/><path d="M8 4.5 7 10M13 5l-1 5"/>',
 "q": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .8-1 1.5v.7"/><circle cx="12" cy="17" r=".6" fill="currentColor"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1"/>',
 "play": '<path d="M8 5v14l11-7z" fill="currentColor"/>',
 "pin": '<path d="M12 21s7-6.5 7-12a7 7 0 0 0-14 0c0 5.5 7 12 7 12Z"/><circle cx="12" cy="9" r="2.5"/>',
 "wrench": '<path d="M14.5 6.5a4 4 0 0 0 5 5L12 19a2.1 2.1 0 0 1-3-3l7.5-7.5"/><path d="M14.5 6.5 17 4l3 3-2.5 2.5"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/>',
 "arrow": '<path d="M4 20 20 4"/><path d="M12 4h8v8"/><path d="M3 15l4 4M6 12l4 4M9 9l4 4"/>',
 "drip": '<path d="M12 3c3.6 4.2 6 7.2 6 10.2a6 6 0 0 1-12 0C6 10.2 8.4 7.2 12 3Z"/><path d="M12 20v2"/>',
 "knife": '<path d="M15 3l6 6-8 8-6-6 8-8Z"/><path d="M7 11l-4 4v4h4l4-4"/>',
 "blade": '<path d="M18 3l3 3-9 9-4 1 1-4 9-9Z"/><path d="M6 18l-2 2"/>',
}
def icon(k, size=22):
    return f'<svg class="ico" viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[k]}</svg>'
def leaf(x, y, ang, s):
    return (f'<path d="M0 0 C{4*s:.1f} {-3.2*s:.1f} {10*s:.1f} {-3.4*s:.1f} {15*s:.1f} 0 C{10*s:.1f} {3.4*s:.1f} {4*s:.1f} {3.2*s:.1f} 0 0Z" '
            f'transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})"/>')

def laurel_branch():
    """Left branch: stem arcs from bottom centre up the left side; leaves alternate outward and inward."""
    out, cx, cy, r = [], 60, 58, 46
    a0, a1 = 100, 250                      # degrees around centre (90 = bottom)
    out.append(f'<path d="M{cx + r*math.cos(math.radians(a0)):.1f} {cy + r*math.sin(math.radians(a0)):.1f} '
               f'A{r} {r} 0 0 1 {cx + r*math.cos(math.radians(a1)):.1f} {cy + r*math.sin(math.radians(a1)):.1f}" fill="none" stroke="url(#gold)" stroke-width="1.6" stroke-linecap="round"/>')
    n = 9
    for i in range(n):
        t = i / (n - 1)
        a = math.radians(a0 + (a1 - a0) * t)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        tang = math.degrees(a) + 90          # direction of travel along the arc
        s = 1.25 - 0.55 * t
        out.append(leaf(x, y, tang - 38, s))            # outer leaf
        if i < n - 1:
            out.append(leaf(x, y, tang + 30, s * .85))  # inner leaf
    # berry tip
    a = math.radians(a1 + 4)
    out.append(leaf(cx + r*math.cos(a), cy + r*math.sin(a), math.degrees(a) + 90, .7))
    return ''.join(out)

LAUREL_DEFS = ('<defs><linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6dc8a"/>'
               '<stop offset=".55" stop-color="#d9a93f"/><stop offset="1" stop-color="#a8752a"/></linearGradient></defs>')

def laurel(side):
    gid = next_id("gold")
    tr = '' if side == 1 else ' transform="translate(120 0) scale(-1 1)"'
    defs = LAUREL_DEFS.replace('id="gold"', f'id="{gid}"')
    branch = laurel_branch().replace('url(#gold)', f'url(#{gid})')
    return (f'<svg class="laurel" viewBox="0 0 120 120" aria-hidden="true">{defs}'
            f'<g fill="url(#{gid})"{tr}>{branch}</g></svg>')

def billing(top, mid, bot=""):
    return (f'<div class="bill">{laurel(1)}<div class="bt"><small>{top}</small><b>{mid}</b>'
            + (f'<small>{bot}</small>' if bot else '') + f'</div>{laurel(-1)}</div>')

def logo_svg(size=34):
    """ECG electrode patch symbol: foam pad with tab, gel ring, snap stud."""
    gid = next_id("lg"); sid = next_id("stud")
    return (f'<svg viewBox="0 0 48 48" width="{size}" height="{size}" aria-hidden="true"><defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="#418FDE"/><stop offset=".33" stop-color="#8e5cf0"/><stop offset=".67" stop-color="#ff6fae"/>'
            f'<stop offset="1" stop-color="#FF8A3D"/></linearGradient><radialGradient id="{sid}" cx=".38" cy=".35" r=".7"><stop offset="0" stop-color="#ffffff"/>'
            '<stop offset=".5" stop-color="#c3cbd9"/><stop offset="1" stop-color="#7d889d"/></radialGradient></defs>'
            f'<path d="M24 3 C36 3 44 10 44 22 C44 34 36 42 26 43 L22 47 L20 43 C10 41 4 33 4 22 C4 10 12 3 24 3Z" fill="#fff" stroke="url(#{gid})" stroke-width="3"/>'
            f'<circle cx="24" cy="22" r="11.5" fill="none" stroke="url(#{gid})" stroke-width="1.6" stroke-dasharray="2.2 2.2" opacity=".8"/>'
            f'<circle cx="24" cy="22" r="7.5" fill="#e3eaf6"/><circle cx="24" cy="22" r="4.6" fill="url(#{sid})" stroke="#6f7a90" stroke-width=".8"/>'
            '<circle cx="24" cy="22" r="1.6" fill="#e0345a"/></svg>')

def burst_svg(seed=3, colour="#fff", n=11):
    random.seed(seed); parts = []
    for k in range(n):
        a = 2 * math.pi * k / n + random.uniform(-.2, .2); pts = [(200, 200)]; L = random.uniform(120, 190)
        for s in range(7):
            r = L * (s + 1) / 7; aa = a + random.uniform(-.25, .25); pts.append((200 + r * math.cos(aa), 200 + r * math.sin(aa)))
        parts.append('<path d="M' + " L".join(f"{p[0]:.0f} {p[1]:.0f}" for p in pts) + '"/>')
        bx, by = pts[3]; ba = a + random.choice([-1, 1]) * random.uniform(.5, .9)
        parts.append(f'<path d="M{bx:.0f} {by:.0f} L{bx + 50 * math.cos(ba):.0f} {by + 50 * math.sin(ba):.0f}"/>')
    return (f'<svg class="burst" viewBox="0 0 400 400" aria-hidden="true"><g fill="none" stroke="{colour}" stroke-width="3" stroke-linecap="round" '
            f'stroke-linejoin="round" stroke-dasharray="9 5">' + ''.join(parts) + f'</g><circle cx="200" cy="200" r="14" fill="{colour}"/></svg>')

KIT_SVG = ('<svg class="kitart" viewBox="0 0 640 420" aria-hidden="true"><defs>'
  '<linearGradient id="kg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#418FDE"/><stop offset=".4" stop-color="#8e5cf0"/><stop offset=".75" stop-color="#ff6fae"/><stop offset="1" stop-color="#FF8A3D"/></linearGradient>'
  '<linearGradient id="kb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#26324a"/><stop offset="1" stop-color="#121a2b"/></linearGradient></defs>'
  '<ellipse cx="320" cy="380" rx="250" ry="22" fill="#000" opacity=".35"/>'
  '<rect x="120" y="150" width="250" height="200" rx="28" fill="url(#kb)" stroke="#3a4866"/>'
  '<rect x="145" y="175" width="120" height="70" rx="10" fill="#0b1220" stroke="#2f3c58"/>'
  '<path d="M152 215 H178 L186 196 L196 232 L208 186 L218 222 L226 210 H258" fill="none" stroke="url(#kg)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
  '<circle cx="320" cy="200" r="22" fill="#ff6f8f"/><circle cx="320" cy="200" r="28" fill="none" stroke="#ff6f8f" opacity=".35" stroke-width="4"/>'
  '<g fill="#2f3c58">' + ''.join(f'<rect x="{150+i*34}" y="280" width="22" height="40" rx="6"/>' for i in range(6)) + '</g>'
  '<g fill="none" stroke="url(#kg)" stroke-width="4" stroke-linecap="round">'
  '<path d="M370 300 C430 300 430 120 520 120"/><path d="M370 315 C450 315 460 210 540 210"/><path d="M370 330 C470 330 480 300 550 300"/></g>'
  '<g fill="#e9eef8">' + ''.join(f'<circle cx="{x}" cy="{y}" r="15"/>' for x, y in [(530, 120), (550, 210), (560, 300)]) + '</g>'
  '<g fill="#ff6f8f">' + ''.join(f'<circle cx="{x}" cy="{y}" r="5"/>' for x, y in [(530, 120), (550, 210), (560, 300)]) + '</g></svg>')

# ---------------------------------------------------------------- content helpers
def fig(srcf, cap, cls=""):
    return f'<figure class="fig {cls}"><img src="img/{srcf}" alt="{cap}" loading="lazy"><figcaption>{cap}</figcaption></figure>'
def slot(title, note):
    return f'<figure class="fig"><div class="slot"><b>{title}</b>{note}</div></figure>'
def take(text, title="Jon's take"):
    return f'<aside class="take"><img src="img/jon.jpg" alt=""><div><span class="tlabel">{title} <em>opinion</em></span>{text}</div></aside>'
def tldr(items):
    return '<div class="tldr"><span class="badge">TL;DR</span><ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul></div>'
def video(vid, title, sub, thumb=None):
    bg = f' style="background-image:linear-gradient(0deg,rgb(8 12 24/.75),rgb(8 12 24/.15)),url(img/{thumb})"' if thumb else ''
    return (f'<div class="video"><div class="vthumb"{bg}><span class="play" aria-hidden="true">&#9654;</span><span class="vid">{vid}</span>'
            f'<span class="soon">Coming soon</span></div><div><b>{title}</b><span>{sub}</span></div></div>')
def guess(t="guess"):
    return f' <span class="guess">{t}</span>'
def facts(label="Facts"):
    return f'<span class="flabel">{label}</span>'
def src(t):
    return f'<p class="sources"><b>Sources.</b> {t}</p>'
def otp(items):
    return '<nav class="otp"><b>On this page</b>' + ''.join(f'<a href="#{a}">{t}</a>' for a, t in items) + '</nav>'
def sec(inner, cls="", id_=""):
    i = f' id="{id_}"' if id_ else ''
    x = (f'<button class="foldx" type="button" data-close="{id_}" aria-label="Close this section">'
         '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>'
         if id_ and 'fold' in cls else '')
    return f'<section class="{cls}"{i}>{x}<div class="w">{inner}</div></section>'
def prose(inner, aside=""):
    return f'<section><div class="w cols"><article class="prose">{inner}</article><aside class="side">{aside}</aside></div></section>'

RELATED = {"bullet.html": [("arrows.html", "Arrow hits and stabbings"), ("blood.html", "Fake blood"), ("kit.html", "Kits")],
           "arrows.html": [("bullet.html", "Bullet hits"), ("blood.html", "Fake blood"), ("faq.html", "Questions")],
           "blood.html": [("bullet.html", "Bullet hits"), ("arrows.html", "Arrow hits and stabbings")]}

def nextprev(fname):
    rel = RELATED.get(fname)
    if not rel:
        return ""
    return ('<div class="w"><div class="related"><b>Related topics</b>'
            + ''.join(f'<a href="{u}">{t}</a>' for u, t in rel) + '</div></div>')

BRAND = ('<span class="brand"><span class="bfull">Samurai Engineered Special Effects</span>'
         '<span class="bshort"><b>Samurai</b> ESFX</span></span>')

def header(cur):
    items = []
    for f, t, dd in NAV:
        ac = ' aria-current="page"' if f == cur or (dd and cur in [m[0] for m in MENU]) else ''
        if dd:
            sub = ''.join(f'<a href="{u}" style="--a:{a}"><i>{icon(HB_ICON.get(u, "q"), 18)}</i><span>{tt}<small>{d}</small></span></a>' for u, tt, a, d in MENU)
            items.append(f'<div class="dd"><a href="{f}"{ac}>{t} <span class="car" aria-hidden="true">&#9662;</span></a><div class="ddm"><div class="ddin">{sub}</div></div></div>')
        elif f == "get-it-done.html":
            items.append(f'<a class="btn navbtn" href="{f}"{ac}>{t}</a>')
        else:
            items.append(f'<a href="{f}"{ac}>{t}</a>')
    return (f'<header class="site"><div class="w"><a class="logo" href="index.html">{logo_svg()}{BRAND}</a>'
            f'<button class="mtog" aria-label="Menu" aria-expanded="false">&#9776;</button><nav class="main">{"".join(items)}</nav></div></header>')

def footer():
    hb = ''.join(f'<a href="{h[0]}">{h[2]}</a>' for h in HB) + '<a href="faq.html">Frequently asked questions</a>'
    bills = ('<div class="bills">' + billing("where", "Engineering", "meets art")
             + billing("shot", "In camera", "real fabric, fake blood") + billing("questions?", "Ask me anything") + '</div>')
    return (f'<footer><div class="w">{bills}</div><div class="w fgrid"><div><a class="logo" href="index.html">{logo_svg()}{BRAND}</a>'
            '<p class="fcap">Engineering for film: blood squibs, arrow hits and stabbings.</p></div>'
            f'<div><b>Effects</b>{hb}</div><div><b>Site</b><a href="portfolio.html">Portfolio</a><a href="kit.html">Kits</a>'
            '<a href="get-it-done.html">Get it done</a><a href="about.html">About</a>'
            '<a href="legal.html">Privacy and terms</a></div></div>'
            '<div class="w fine">&#169; 2026</div></footer>')

def hero(title, kicker, lead, img=None, accent="#418FDE", full=False, extra="", pos="center", video_ok=False):
    if video_ok and HERO_VIDEO:
        bg = f'<div class="layer img" data-px=".4"><video autoplay muted loop playsinline poster="img/{img}"><source src="img/hero-loop.mp4" type="video/mp4"></video></div>'
    elif img:
        bg = f'<div class="layer img zoom" data-px=".4" style="background-image:url(img/{img});background-position:{pos}"></div>'
    else:
        bg = f'<div class="layer grad" data-px=".25" style="--a:{accent}"></div>'
    art = '' if img else f'<div class="layer art" data-px=".55">{burst_svg(seed=len(title), colour=accent)}</div>'
    cue = ('<a class="cue" href="#start" aria-label="Scroll down">'
           '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.4" '
           'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 9l7 7 7-7"/></svg></a>') if full else ''
    return (f'<section class="hero{" full" if full else ""}" style="--a:{accent}">{bg}<div class="layer haze" data-px=".15"></div>{art}'
            f'<div class="shade"></div><div class="w hin"><p class="kicker">{kicker}</p><h1>{title}</h1><p class="lead">{lead}</p>{extra}</div>{cue}</section>')

def page(fname, title, body, desc, search=False):
    body = rewrite_links(body)
    meta = '<meta name="claude:search" content="Blood squibs behind the scenes: how movie bullet hits are made">' if search else ''
    is404 = fname == "404.html"
    slug = "" if fname == "index.html" else fname
    canon = "" if is404 else f'<link rel="canonical" href="https://samuraijon.github.io/squib-handbook/{slug}">'
    robots = '<meta name="robots" content="noindex">' if is404 else ''
    html = f'''<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · {NAME}</title><meta name="description" content="{desc}">{meta}{canon}{robots}
<link rel="stylesheet" href="fonts/dinish/dinish.css"><link rel="stylesheet" href="style.css?v={VER}"></head>
<body><a class="skip" href="#main">Skip to content</a>{header(fname)}<main id="main">{body}</main>{nextprev(fname)}{footer()}<script src="site.js?v={VER}"></script></body></html>'''
    open(os.path.join(OUT, fname), "w").write(html)

# ================================================================ HOME
TOPICS = [
 ("bullet.html", "Bullet hits", "Squibs, pneumatic effects, and digital hits.", "#ff6f8f", "drip"),
 ("arrows.html", "Arrow hits and stabbings", "Prop arrows, retractable or breakaway blades, and prepared costumes.", "#8e5cf0", "arrow"),
 ("blood.html", "Fake blood", "How colour, thickness, and movement change the effect.", "#e0345a", "drop"),
 ("faq.html", "Frequently asked questions", "Short answers about screen effects and production.", "#2bc0ad", "q"),
]
tiles = ''.join(f'<a class="tile" href="{u}" style="--a:{a}"><span class="q">{icon(ic, 28)}</span>'
                f'<b>{t}</b><span class="td">{d}</span></a>' for u, t, d, a, ic in TOPICS)

KITS = [
 ("pneumatic-squib-kit.html", "Pneumatic Squib Kit", "#2bc0ad", "ph-tools.jpg",
  "Blood hits pushed by air for thin and medium fabric, with the hole prepared in advance."),
 ("retractable-blade-effects-kit.html", "Retractable Blade Effects Kit", "#ff6fae", "ph-knife.jpg",
  "A safe blade prop that slides into its handle for stabbing scenes."),
 ("arrow-base-plate-kit.html", "Arrow Base Plate Kit", "#8e5cf0", "ph-arrows.jpg",
  "A conventional base plate that holds a prop arrow on a costume."),
]

def kcard(fname, t, a, im, d):
    return (f'<a class="ocard" href="{fname}" style="--a:{a}">'
            f'<span class="oimg"><img src="img/{im}" alt="" loading="lazy"><span class="tag">Coming soon</span></span>'
            f'<span class="otx"><b>{t}</b><em>{d}</em><span class="kgo">Register interest &#8594;</span></span></a>')

kits_html = ''.join(kcard(*k) for k in KITS)

home = (hero("Three ways to kill someone (in a movie)", "Behind the scenes",
   "Everything about blood squibs, arrow hits, stabbings, and how the effects are made.",
   img="hit-river.jpg", pos="30% 40%", video_ok=True, full=True)
 + sec('<p class="eyebrow">Handbook</p><h2>Explore the handbook</h2>'
   f'<div class="tgrid">{tiles}</div>', id_="start")
 + sec('<p class="eyebrow">Portfolio</p><h2>Selected work</h2>'
   '<p class="lead2">A selected collection of pictures and videos from demos, tests, and films.</p>'
   '<div class="selwork">'
   + fig("four-hits-after.jpg", "Four hits, one take.", "tallimg")
   + fig("scrubs-after.jpg", "Six hits on scrubs.", "tallimg")
   + fig("hit-river.jpg", "A rain jacket hit by the river.", "tallimg")
   + fig("scrubs-before.jpg", "The same scrubs, before the hits.", "tallimg widehide") + '</div>'
   '<p class="center ctarow"><a class="btn" href="portfolio.html">See the portfolio</a></p>', "tint")
 + sec('<p class="eyebrow">Kits</p><h2>Three kits in the plan</h2>'
   '<p class="lead2">All three are coming soon. None is for sale yet.</p>'
   f'<div class="kgrid">{kits_html}</div>')
 + sec('<div class="workblock"><p class="eyebrow">Work with me</p><h2>Help me get blood hits in your film</h2>'
   '<p class="lead2">Tell me about the scene, the costume, and the schedule. I\'ll tell you what\'s possible.</p>'
   '<p class="ctarow"><a class="btn" href="get-it-done.html">Get it done</a></p></div>', "worksec"))
page("index.html", "Blood squibs behind the scenes", home, "Samurai Engineered Special Effects: blood squibs, arrow hits and stabbings, and how the effects are made.", search=True)

# ================================================================ CHAPTER 1: BACKGROUND
hist = (hero("Background and history", "Guide", "From war films in the 1940s to today's mix of practical, air and digital.", accent="#418FDE")
 + prose(tldr(["Squib effects for bullet hits go back to the 1940s; condoms full of blood showed up in the 1950s.",
               "Late-1960s films made the bloody, slow-motion bullet hit famous, and action cinema ran on squibs for decades.",
               "CGI blood and air rigs both arrived around the 2000s; AI tools joined in the mid-2020s.",
               "Practical hits are a selling point again, especially in indie films."])
   + f'<h2 id="early">Early days</h2>{facts()}'
   '<p>The word squib is old: it means a small firework. In film, small charges were used for bullet hits in war films of the 1940s; the 1943 film <i>Bataan</i> is often named as an early example. In the 1955 Polish film <i>Pokolenie</i>, a condom filled with fake blood was reportedly used to make the hit bleed, a trick that stayed standard for decades.</p>'
   + fig("G11_history_timeline.png", "A short history of the effect.")
   + f'<h2 id="classic">The classic era</h2>{facts()}'
   '<p>The late 1960s made the bloody, slow-motion bullet hit famous. <i>Bonnie and Clyde</i> (1967) ends with a shootout that changed what audiences expected, and <i>The Wild Bunch</i> pushed the scale further. From the 1970s to the 1990s squibs were everywhere: <i>The Terminator</i>, <i>Goodfellas</i>, <i>The Matrix</i>, even music videos.</p>'
   + f'<h2 id="modern">Patents, packs and air</h2>{facts()}'
   '<p>From the 1990s people patented improvements: pre-assembled hits that rig faster, safer initiators, and pneumatic designs. Classic squibs use lead-based igniters, and lead-free versions now exist.</p>'
   '<p>Around the 2000s, two things arrived: CGI blood, cheap on the day and with no licence needed, and pneumatic rigs that push blood with compressed air. In the mid-2020s, AI tools started generating hits and blood too. Many productions now mix practical close-ups with digital background hits.</p>'
   + take('<p>From what I hear, practical hits are becoming a selling point again, especially in indie films. Audiences can tell, and "we did it for real" is a story in itself.</p>', "Jon\'s take: practical is back")
   + f'<h2 id="sources">Patents and further reading</h2>{facts("Sources")}'
   '<p>A few published patents that show how people have approached the problem over the years. All are public documents.</p>'
   '<ul class="t refs"><li><a href="https://patents.google.com/patent/US4917372A/en">US4917372A</a>, "Liquid-containing illusory device"</li>'
   '<li><a href="https://patents.google.com/patent/US6093475">US6093475A</a>, "Bleeding costume element"</li>'
   '<li><a href="https://patents.google.com/patent/US20080070476A1/en">US20080070476A1</a>, Warshaw, "Pneumatic blood-hit effect"</li>'
   '<li><a href="https://patents.google.com/patent/WO2015081447A1/en">WO2015081447A1</a> / US9533237B2, Testa, "Device for a special effect explosion or burst"</li>'
   '<li><a href="https://patents.google.com/patent/US20160169637A1/en">US20160169637A1</a>, Eng, "Impact activated explosion simulator"</li>'
   '<li><a href="https://patents.google.com/patent/US11359894B2/en">US11359894B2</a> (also EP3753917), Nefzer, "Bullet hit squib and method for manufacturing"</li>'
   '<li>RU2009443C1, RU2402740C1, DE10164381B4 (as cited on Wikipedia)</li>'
   '<li>Wikipedia: <a href="https://en.wikipedia.org/wiki/Bullet_hit_squib">Bullet hit squib</a> and <a href="https://en.wikipedia.org/wiki/Dead-character_costume">Dead-character costume</a></li></ul>'
   + take('<p>Every generation solved the same problem with what they had: condoms, then plastic pouches, then air, now 3D printing. That\'s the spirit of this site too.</p>')
   + src("Wikipedia, \"Bullet hit squib\" (paraphrased, CC BY-SA 4.0); patents via Google Patents. Record and usage figures as reported there; not independently checked."),
   otp([("early", "Early days"), ("classic", "The classic era"), ("modern", "Patents, packs and air"), ("sources", "Patents and reading")])))

# ================================================================ CHAPTER 2: DEVICE
dv = (hero("What is a squib: the device", "Guide", "A small sandwich hidden under the costume, and the two ways to make it go: a charge or a puff of air.", img="thumb-how-made.jpg", accent="#ff6f8f", pos="20% 40%")
 + prose(tldr(["Strictly, a squib is the small electrical charge. On set, people call the whole hit a squib.",
               "A hit is a sandwich: padding, a plate, something that pushes (a charge or air), a blood pack, under a weakened costume.",
               "Pyro tears its own hole, and the costume is destroyed afterwards.",
               "Air needs a hole prepared in the costume beforehand, but no explosive and no licence.",
               "The art is building it thin and flat, so nothing shows through the fabric."])
   + f'<h2 id="illusion">The illusion</h2>{facts()}'
   '<p>A real bullet makes a small, messy hole and often little visible blood. Films show something bigger: the fabric bursts, blood catches the light, and a stream runs down. It isn\'t realistic. It\'s readable, so the audience understands instantly.</p>'
   + fig("G01_squib_layers.png", "What's under the costume. Illustration, not to scale.")
   + f'<h2 id="parts">The parts</h2>{facts()}'
   '<ul class="t"><li><b>The push.</b> A small electrically fired charge (pyro), or a tube that delivers a pulse of air (pneumatic).</li>'
   '<li><b>A plate.</b> Between the push and the body. It protects the wearer and sends the energy outwards.</li>'
   '<li><b>Padding.</b> Foam behind the plate, often two densities.</li><li><b>The blood pack.</b> A sealed plastic pouch, traditionally a condom.</li>'
   '<li><b>Wiring or tubing</b> to the firing system.</li><li><b>The costume,</b> weakened from the inside.</li></ul>'
   '<table><tr><th>Typical numbers</th><th></th></tr><tr><td>Blood per hit</td><td>10 to 30 ml common; up to about 40 ml for a big hit</td></tr>'
   '<tr><td>Size of a finished hit</td><td>Around 100 × 50 × 25 mm, about 50 to 100 g</td></tr><tr><td>Prep time</td><td>10 to 20 minutes per hit</td></tr>'
   '<tr><td>Cost (pyro)</td><td>Roughly $20 to $60 per squib and $150 to $300 per finished hit; a take with ten hits can run from about $7,000 to $40,000 with crew and costumes</td></tr></table>'
   + f'<h2 id="challenge">The challenge: thin and flat</h2>{facts()}'
   '<p>The costume is pressed against the body, and against everything taped to it. Any lump, hard edge or step in thickness shows through the fabric as a bulge, especially on thin or tight clothes, and the audience reads it before the hit even fires. So the craft is in making the sandwich as thin and flat as possible, with soft edges that fade into the body, while still protecting the wearer and pushing the blood out.</p>'
   + take('<p>This is the part I enjoy most. It\'s where engineering and art meet: every millimetre counts, and the best hit is the one nobody sees until it goes.</p>')
   + f'<h3 id="other">Other ways people have done it</h3>{facts()}'
   '<p>Before and alongside squibs: hits pulled open with fishing line, electric matches instead of squibs for very small hits, and lead-free initiators such as silver azide in place of the classic lead compounds.</p>'
   + f'<h2 id="pyro">2.1 The pyro squib</h2>{facts()}'
   '<div class="note"><b>About the charge.</b> Squib charges are bought ready-made from licensed suppliers; nobody makes their own. This section is about everything built around it: the sandwich that turns a small pop into a bullet hit. Firing it is licensed work.</div>'
   '<p>The charge sits on the plate, behind the blood pack. A short pulse of current fires it; the plate sends the push outwards, the pack bursts, the fabric opens along its weak spot, and blood sprays, then keeps running. The rule is always the smallest charge that does the job.</p>'
   '<p>Where the charge sits against the pack changes the look. Under the pack: a fine mist. At the bottom of a long pack: a burst, then a stream. Pressed against the costume: a rip and a run.</p>'
   + '<p>The finished hit is a stack: padding, a plate, the charge, the pack, and the weakened fabric. Everything stays thin and flat, because every millimetre shows through the costume.</p>'
   + video("V17", "Test day 1: a four-hit jacket", "Mannequin first, then me", "four-hits-after.jpg")
   + f'<h2 id="pneumatic">2.2 The pneumatic squib</h2>{facts()}'
   '<p>An air supply (a small CO2 cartridge, a tank or a compressor) feeds a regulator that sets the pressure. An electric valve opens for a fraction of a second and a thin tube carries the pulse under the costume to the hit point, where it pushes the blood out through a pre-cut, disguised hole.</p>'
   + fig("G20_air_squib_principle.png", "How an air squib works.")
   + '<table><tr><th></th><th>Pyro</th><th>Air</th></tr><tr><td>Makes its own hole</td><td>Yes</td><td>No, needs a prepared hole</td></tr>'
   '<tr><td>Licence</td><td>Yes</td><td>No</td></tr><tr><td>Costume afterwards</td><td>Torn, used once</td><td>Pre-cut hole</td></tr>'
   '<tr><td>Cost per hit</td><td>High</td><td>Low</td></tr><tr><td>Actor feels</td><td>A real jolt</td><td>Softer</td></tr></table>'
      + take('<p>For most small productions air is the way to go: safer, anyone can use it, and you can do ten takes in an afternoon. I still love pyro for the tear.</p>')
   + video("V22", "Air squibs, part 1", "How they work and the first tests")
   + '<a class="buyone" href="pneumatic-squib-kit.html"><span class="badge warm">Coming soon</span><b>Rather buy one?</b><span>The Pneumatic Squib Kit, if enough people want one.</span></a>'
   + src("Wikipedia, \"Bullet hit squib\" (paraphrased); my craft notes and test logs. Costs are first estimates."),
   otp([("illusion", "The illusion"), ("parts", "The parts"), ("challenge", "Thin and flat"), ("pyro", "2.1 Pyro"), ("pneumatic", "2.2 Pneumatic")])
   + '<div class="sidecard"><b>Rather buy one?</b><a href="pneumatic-squib-kit.html">The kit (register interest)</a></div>'))

# ================================================================ CHAPTER 3: DIGITAL
dg = (hero("Digital hits", "Guide", "Blood added after the shoot. Sometimes exactly the right call.", accent="#6a7dff")
 + prose(tldr(["2D: real blood filmed separately and composited on top. Cheap and common.",
               "3D: blood simulated in software and lit to match. Close to real, but slow and skilled work.",
               "AI tools now generate blood and wounds too. Hybrid: a practical hit on set, digital extras later."])
   + f'<h2 id="kinds">The kinds</h2>{facts()}'
   '<p><b>2D composite.</b> Libraries of filmed blood sprays layered over the shot. Fast and affordable, but the blood doesn\'t follow the body or the light unless an artist works on it.</p>'
   '<p><b>3D simulation.</b> Blood simulated as a fluid and rendered to match the camera. Excellent when done well, expensive per shot.</p>'
   '<p><b>AI.</b> Generative tools can add hits, blood and torn fabric to footage. Quick to try; consistency between shots is the hard part.</p>'
   '<p><b>Hybrid.</b> A squib or air hit gives the real tear and reaction; post adds blood, or removes a hole that fired early or a bulge that shows.</p>'
   + fig("G19_cgi_vs_practical.png", "Practical vs two kinds of CGI blood.")
   + f'<h2 id="when">When digital makes sense</h2>{facts()}'
   '<ul class="t"><li>No budget or time for duplicate costumes.</li><li>Locations where no charge or mess is allowed.</li><li>Many background hits nobody looks at closely.</li><li>Shots where the actor can\'t safely wear a rig.</li></ul>'
   + take('<p>I\'m not anti-CGI. If digital gets you 80% of the effect for 20% of the cost, that\'s a fair choice. What I miss is the physics: real fabric tearing, the spray catching a backlight, the actor actually jumping. Practical on the close-ups, digital on the rest.</p>')
   + src("My notes; general industry practice."),
   otp([("kinds", "The kinds"), ("when", "When it makes sense")])))

# ================================================================ CHAPTER 4: ARROW AND BLADE HITS
ab = (hero("Arrow and blade hits", "Guide", "Prop arrows, retractable blades and how an arrow hit or a stabbing is made safe to film.", accent="#8e5cf0")
 + prose(tldr(["The arrow and the blade are props, with soft or breakaway parts.",
               "Setups vary: wire-guided arrows, retractable blades, hidden plates.",
               "A costume may carry a prepared hole, or none at all.",
               "Blood is often added in post, or made as its own separate effect.",
               "Any charge or firing device is licensed work, supervised by qualified crews."])
   + '<h2 id="arrow">Arrow hits</h2>'
   '<p>An arrow seems to pass into a body: the shaft stands proud and the fabric opens. The camera sees one side and a few seconds, so the effect only has to read from that angle.</p>'
   '<h3 id="arrow-prop">The arrow</h3>'
   '<p>The arrow is a prop, not a weapon. The tip is blunt or soft, and the shaft is often built to bend, break or slide back, so it cannot push into the actor. Feathers and paint make it read on camera.</p>'
   '<p>A wire or other controlled rigging can guide the arrow. Setups vary from one production to the next.</p>'
   '<h3 id="arrow-hit">The hit</h3>'
   '<p>The arrow is fixed so it stands in the shot. Some costumes have a hole prepared where the arrow lands. Others have none, and the arrow is hidden or added in post instead.</p>'
   '<h3 id="arrow-digital">Digital arrow hits</h3>'
   '<p>Sometimes the arrow is added in post. The shaft and the feathers are tracked to the actor\'s costume, and the practical part can be only the impact, or nothing at all. Wide shots often stay practical; close shots often mix the two.</p>'
   + fig("scrubs-after.jpg", "Fake blood on a costume. Arrow hits use the same idea.")
   + '<h2 id="blade">Knife and sword stabs</h2>'
   '<p>A blade goes in and the body reacts. The camera sees a short moment from one side, which is what makes the trick possible.</p>'
   '<h3 id="blade-prop">The prop</h3>'
   '<p>Retractable knives are common: the blade slides back into the handle as the actor presses, and a spring or a hand brings it out again. Breakaway blades are made in pieces that give way on contact. Soft blades are used where contact is unavoidable.</p>'
   '<p>Swords are handled the same way: short or blunted, with the contact kept off camera, and the move fixed by a stunt coordinator.</p>'
   '<h3 id="blade-blood">The blood</h3>'
   '<p>Blood for a stab is usually its own effect. It is added in post, or set up separately from the blade prop. The <a href="blood.html">fake blood chapter</a> covers what it is made of.</p>'
   + '<h2 id="costume">Costume prep and rigging</h2>'
   '<p>Both effects start at the costume. A hole may be prepared where the arrow or the blade lands, and the fabric around it is backed so it does not tear further. Where blood is a practical effect, it is planned as its own setup. Costume, effects and stunt crews agree the placement before the day. The costume chapter covers the bullet side of the same work.</p>'
   + '<h2 id="safety">On the day</h2>'
   '<p>Both effects are rehearsed and marked. The actor\'s movement, the camera line and the distances are fixed before the take, the prop is checked, and the crew agrees a stop signal. Where a firing device or a charge is used, qualified technicians plan and supervise it. This site does not give build instructions.</p>'
   + src("General craft practice for film effects. Methods vary by production; check any claim against your own crew and local rules."),
   otp([("arrow", "Arrow hits"), ("arrow-digital", "Digital arrow hits"), ("blade", "Knife and sword stabs"), ("costume", "Costume prep and rigging"), ("safety", "On the day")])))


# ================================================================ CHAPTER 4: BLOOD
bl = (hero("Fake blood", "Effects", "Thin and bright for a mist, thick and dark for a run. And a pack that lets it out at the right moment.", img="scrubs-after.jpg", accent="#e0345a", pos="center 45%")
 + prose(tldr(["Stage blood is mostly water, colouring and a thickener, with a little white pigment so it reads on dark clothes.",
               "Thin blood makes a fine spray. Thick blood runs slowly down the costume.",
               "10 to 30 ml per hit is common, up to about 40 ml. Test wet-look products on a costume sample.",
               "Light costumes show every drop; avoid red. It stains, so plan the clean-up."])
   + f'<h2 id="recipe">What it\'s made of</h2>{facts()}'
   '<p>Stage blood usually starts with water and red food colouring, a touch of other colours for shade, a thickener, and a little white pigment so it reads dense on dark fabric. Thin bright blood mists in backlight; thick dark blood strings and looks heavy. Salt stops it freezing in the cold. Hair gel gives a "wet" look that stays dry for aftermath costumes.</p>'
   + f'<h2 id="thin">Thin squib blood</h2>{facts()}'
   '<p>Thin blood gives a fine spray or a mist-like hit. It breaks into small drops in the air, so backlight catches the spray.</p>'
   '<div class="recipes one"><div class="recipe" style="--a:#ff6f8f"><b>Thin squib blood</b><span>For a mist and a fast run</span><ul><li>250 ml water</li><li>2 to 3 tsp red food colouring</li><li>1 drop blue or green, to darken</li><li>A few drops of washing-up liquid, helps it flow and wash out</li></ul></div></div>'
   '<p class="small mut">Test every batch on a scrap of the real costume, under the real light. Quantities are starting points: adjust them by test.</p>'
   + f'<h2 id="thick">Thick running blood</h2>{facts()}'
   '<p>Thick blood gives a visible stream that moves more slowly down the costume. The slower movement can read well in slow motion.</p>'
   '<div class="recipes one"><div class="recipe" style="--a:#e0345a"><b>Thick running blood</b><span>Heavier, strings and runs down</span><ul><li>200 ml water</li><li>100 ml glucose or corn syrup</li><li>Red food colouring to taste, 1 drop blue</li><li>A pinch of cocoa, or a tiny bit of white pigment, for an opaque look on dark fabric</li></ul></div></div>'
   '<p class="small mut">Cold shoots: add salt, roughly 20 to 30% by weight, so it does not freeze. Sugar-based blood is sticky; plan for wipes.</p>'
   + f'<h2 id="wet">Wet-look effects</h2>'
   '<p>For a wet look I have tried acrylic paint and silicone-based products. This is my own experience, not a universal result or a recipe.</p>'
   '<p>Results depend on the material. Test any product on a sample of the real costume first. A product may smudge or transfer, so do not assume it will stay put.</p>'
   f'<h2 id="packs">The pack</h2>{facts()}<p>The blood travels in a sealed pouch under the costume. The pouch is prepared ahead of the shoot, and its front can be coloured so the open hole reads as a wound.</p>'
   f'<h2 id="colour">Does it show?</h2>{facts()}<p>Light colours show every drop. Dark fabrics need backlight or more opaque blood. Avoid red costumes. On waterproof shells, use it thicker. And plan the clean-up: it stains skin, base layers and floors.</p>'
   + video("V02", "What makes a hit look real", "Six variables, side by side")
   + src("My craft notes and tests; Wikipedia \"Bullet hit squib\" for typical amounts."),
   otp([("recipe", "What it's made of"), ("thin", "Thin squib blood"), ("thick", "Thick running blood"), ("wet", "Wet-look effects"), ("packs", "The pack"), ("colour", "Does it show?")])))
page("blood.html", "Fake blood", bl.replace("</article>", fig("ph-blood.jpg", "Placeholder image: fake blood. Photo: U.S. Air Force, public domain.", "wideimg") + '<p class="safetynote"><b>Safety.</b> Blood mixes and any effect device are set up by trained crews.</p></article>', 1), "Fake blood for squibs: what it is, how much, packs, colours.")

# ================================================================ CHAPTER 5: COSTUME AND RIGGING
co = (hero("Costume prep and rigging", "Guide", "One jacket on screen is four or more in real life. Each one is quietly prepared from the inside, then checked before the take.", img="scrubs-before.jpg", accent="#FF8A3D", pos="center 30%")
 + prose(tldr(["Buy duplicates: hero, backup, test, rehearsal, stunt, spare. Six to ten for a main character.",
               "Thick fabric is prepared so it tears into a ragged hole, not a neat cross.",
               "Hits start on the chest and sit under the outer shell, with the bulk kept flat.",
               "Live firing is work for a trained and certified crew, with a proper safety brief."])
   + f'<h2 id="choose">Choosing garments</h2>{facts()}'
   '<p>It starts with the script and the character. The writer and director decide who gets shot and when; the costume designer picks what the character wears for the story. Then wardrobe and the effects team source duplicates of that exact garment and prepare them. When there\'s a choice, some garments make the effect much easier:</p>'
   '<p>Jackets are easiest: comfortable, they hide several hits and the rig, and they swap quickly. Waterproof shells keep blood on the outside so you can wipe and reuse them. Down jackets give the hole depth. Thin, tight clothes like cycling jerseys need the flattest possible hit and less blood. Real brands read as real; big productions may need clearance, and logos are easy to remove in post.</p>'
   + take('<p><b>Why I like down jackets:</b> the puff and the baffles give the hole real depth, and a bit of down in the air sells the hit. The downside is bulk and mess.</p>'
          '<p><b>Why I like cycling kits:</b> ex-pro team kits are cheap, you can get two dozen identical pieces, they\'re thin so they show everything, and they look fantastic on camera. They\'re also the hardest to hide a rig under, which I enjoy.</p>', "Jon's take: down jackets and cycling kits")
   + f'<h2 id="dupes">How many you need</h2>{facts()}' + fig("G02_four_jackets.png", "One jacket on screen = four jackets: clean, hit, aftermath, spare.")
   + '<p>Hero, hero backup, test, rehearsal, a few stunt pieces, plus spares and an aftermath piece. Extras with a few hits need two or three each. Plan for one take, do two, and treat the rest as insurance. Squibs cost far more than jackets, so buy plenty, secondhand, months ahead.</p>'
   + f'<h2 id="rehearse">Rehearsing without a hit</h2>{facts()}'
   '<p>Rehearsals happen in a clean duplicate with no live hits, sometimes with a dry stand-in such as powder so the actor and camera can time the moment. For quick, cheap wounds there is also the old trick of a painted tulle or mesh patch, glued on as a pre-made hole.</p>'
   + f'<h2 id="weaken">Preparing the tear</h2>{facts()}'
   '<p>Thick fabric is prepared so the outside still looks untouched. A plain cut opens like a neat plus sign, which reads as fake, so the opening is shaped to tear into a ragged hole.</p>'
   + fig("G04_cross_vs_burst.png", "A hand cut opens in a plus sign; a perforated burst tears into a ragged hole.")
   + f'<h2 id="place">Placing the hits</h2>{facts()}'
   '<p>The chest reads best. Then abdomen, torso and arms; keep away from the face. Avoid seams, stitching and where the hood hangs. Space hits so they look random and leave room for the blood to run.</p>'
   '<div class="g3">' + fig("G14a_hit_map_4.png", "Four hits.") + fig("G14b_hit_map_8_jersey.png", "Eight on a jersey.") + fig("G14c_hit_map_20.png", "Twenty.") + '</div>'
   + take('<p>My favourite: one each side of the chest first, then build out from there.</p>')
   + f'<h2 id="mount">Hiding the rig</h2>{facts()}'
   '<p>The hit sits under the outer shell, with the bulk kept as flat as possible so it does not show through the costume. The costume hangs as it will on camera.</p>'
   + f'<h2 id="camera">Light and camera</h2>{facts()}'
   '<p>Backlight catches the spray; a soft angled key makes tears look 3D. Cover it wide, mid, tight on the hit, and on the face. Several cameras on one take, plus slow motion, stretch a two-second moment. The bang is replaced in post with gunshot, body-hit and fabric-rip sounds.</p>'
   + video("V03", "Costume prep and selection", "Why a two-second shot needs ten jackets", "scrubs-before.jpg")
   + src("Wikipedia, \"Dead-character costume\" (paraphrased, CC BY-SA 4.0); my craft notes."),
   otp([("choose", "Choosing garments"), ("dupes", "How many"), ("rehearse", "Rehearsing"), ("weaken", "Preparing the tear"), ("place", "Placing hits"), ("mount", "Hiding the rig"), ("camera", "Light and camera")])))

# ================================================================ CHAPTER 5: ON SET
os_ = (hero("On set and safety", "Guide", "Calm, boring, and the same every time. That's what a good squib day looks like.", img="four-hits-after.jpg", accent="#e0a21b", pos="center 30%")
 + prose(tldr(["The pyrotechnician is the only one who touches live work; the 1st AD or safety officer runs the set.",
               "Every take follows the same safety brief and the rules where you work.",
               "If something doesn't fire, everyone stays put and waits. Keep every costume until the edit is locked."])
   + f'<h2 id="roles">Who does what</h2>{facts()}'
   '<p>A safety officer or 1st AD, the qualified pyrotechnician (the only authority on live work), wardrobe, a medic, camera, and the actor. Everyone knows the plan before the first take. Eye protection and earplugs for the actor, and a clear zone around them.</p>'
   + f'<h2 id="day">What a squib day looks like</h2>{facts("A typical shoot")}'
   '<div class="daybox"><div><b>Before the shoot</b><p>A test on a matching costume is filmed and checked with the director. The risk assessment, permits and costume preparation are done in advance.</p></div>'
   '<div><b>On the day</b><p>The crew briefs everyone on the plan, the actor rehearses in a clean costume, and the take follows the agreed safety procedure.</p></div>'
   '<div><b>After</b><p>Continuity photos, everything counted, the actor cleaned up, the next costume ready.</p></div></div>'
   + f'<h2 id="risk">The risk assessment</h2>{facts()}'
   '<p>Every job starts with one. It isn\'t paperwork for its own sake: it\'s where you think through what could go wrong and what you\'ll do about it. What gets considered:</p>'
   '<ul class="t two"><li>Charge size and the smallest that does the job</li><li>Distance from face, eyes and ears</li><li>Hearing and eye protection</li><li>Padding and plates for the wearer</li><li>Fire, sparks and debris</li><li>Slippery floors from blood</li><li>The actor\'s health, comfort and consent</li><li>Crew and camera positions</li><li>Misfires and how to make safe</li><li>Storage and transport</li><li>Weather and location rules</li><li>First aid and emergency plan</li></ul>'
   '<p>I keep templates for the risk assessment, checklists and forms. If you\'re a filmmaker or technician and want to see them, <a href="get-it-done.html#ask">ask</a>.</p>'
   + f'<h3 id="check">A quick checklist</h3>'
   '<ul class="checks"><li>Licence, permit and insurance in place</li><li>Risk assessment shared with the 1st AD</li><li>Rig checked by the responsible person</li><li>Actor briefed and happy</li><li>Eye and ear protection on</li><li>Set cleared, cameras in position</li><li>Emergency plan agreed</li><li>Spare costume ready</li></ul>'
   + '<p>The actor stays out of the live costume until the last moment, and the crew keeps them briefed and comfortable. The details of the take follow the set procedure and the rules where you work.</p>'
   + f'<h2 id="misfire">Misfires</h2>{facts()}<p>If a hit doesn\'t fire, the actor stays still, and the crew follows the set procedure and the rules where you work. The area is made safe before anyone approaches, then the hit is removed.</p>'
   + f'<h2 id="rules">Distances, permits, health</h2>{facts()}<p>Distances and charge sizes depend on the effect and the rules where you work. Many countries require permits and a certified operator on set; the rules differ. Classic squibs use lead-based igniters (lead styphnate or lead azide): wash hands and dispose of waste properly.</p>'
   + f'<h2 id="licence">Licences and certification</h2>{facts("General picture, not legal advice")}'
   '<p>The rules differ per country, so the first step is always to find out what\'s required where you work, and get certified for that. In the EU, theatrical pyrotechnics — including film and TV use — are classed T1 or T2, and other pyrotechnic articles P1 or P2. Check the rules for your own country.</p>'
   '<p>In practice, squib distributors usually want to see your licence and insurance before they sell to you, and studios and productions usually want to see your certification and insurance before you work. Getting certified can mean a course, a test, supervised work experience logged in a logbook, or a mix. I can\'t give qualified advice for your country, so do the research for your own jurisdiction.</p>'
   + take('<p>If you\'re looking into this, great. It\'s simpler than it sounds once you know what your country asks for.</p>')
   + f'<h2 id="after">After the shoot</h2>{facts()}<p>Continuity photos before anything comes off. Keep every costume until the edit is locked; reshoots happen. Remove unused hits. Damaged costumes are often binned, sold or given to the actor; clean ones can be repaired and donated.</p>'
   + take('<p>The best compliment on a squib day is that it was boring. Everyone knew what was happening, nothing surprised anyone, and we went home early. Afterwards I keep the best bloodied jackets; some get framed, the holed ones become practice jackets for air squibs.</p>')
   + video("V23", "A squib day on set", "From the night before to wrap", "hit-river.jpg")
   + src("My craft notes; <a href='https://en.wikipedia.org/wiki/Bullet_hit_squib'><i>Bullet hit squib</i></a> (paraphrased); <a href='https://eur-lex.europa.eu/eli/dir/2013/29'>Directive 2013/29/EU</a>; <a href='https://www.latimes.com/entertainment/envelope/cotown/la-et-ct-gun-smoke-lead-safety-20160510-snap-story.html'>LA Times</a> on lead in squibs. Rules differ by country: follow your licence."),
   otp([("roles", "Who does what"), ("day", "A squib day"), ("risk", "Risk assessment"), ("misfire", "Misfires"), ("rules", "Distances, permits, health"), ("licence", "Licences"), ("after", "After the shoot")])))

# ================================================================ CHAPTER 6: QUESTIONS
qa = [      ("Does it hurt?", "No, it shouldn't. You feel something move, like someone tapping your chest, and that's it. Stories online about squibs hurting a lot come from the old days. If it's built properly by someone who knows what they're doing, it doesn't hurt. That's exactly why you want someone with the know-how and experience."),
      ("Is it dangerous?", "Done properly, with the smallest charge, a plate, padding and a set that follows the same safety order every take, the risk is very low. Done badly it isn't. See <a href=\"on-set.html\">On set and safety</a>."),
      ("Can I do pyro squibs myself?", "Not legally without the right licence in most countries. Air squibs and digital blood are the routes that need no pyrotechnic licence: see <a href=\"bullet.html#approaches\">pneumatic</a> and <a href=\"bullet.html#approaches\">digital</a>. Interested in getting certified? See <a href=\"on-set.html#licence\">licences</a>."),
      ("Can I use firecrackers?", "Not as a shortcut, no. Anything with a charge on a person is licensed work. If you have no licence, go air or digital."),
      ("How long does it take to rig?", "Roughly 10 to 20 minutes per hit, plus costume prep and testing. A ten-hit jacket is a good part of a day."),
      ("Can a costume be reused?", "A pyro hit destroys that spot. Reusable jackets can be cut and repaired; most productions buy duplicates instead. See <a href=\"costume.html#dupes\">how many you need</a>."),
      ("Does fake blood stain?", "Yes: skin, base layers, sets and floors. Cover what you can and test on the real fabric. Methods on the <a href=\"blood.html#thin\">fake blood</a> page."),
      ("Why do movie hits look so big?", "Because real ones are hard to read on screen. Films make the hit bigger and bloodier so the audience gets it instantly."),
      ("Does the actor know when it goes?", "Yes. There's a countdown or a clear cue, and the actor rehearses the moment. Surprising an actor is never part of it."),
      ("What does a squib cost?", "Commercial squibs cost roughly $20 to $60 each, before costumes, crew and time. A take with ten hits easily costs thousands."),
      ("How many costumes do I need?", "Six to ten for a main character who gets shot; two or three for extras. See <a href=\"costume.html#dupes\">Costume prep and rigging</a>."),
      ("Why not just use CGI?", "Sometimes you should. <b>Jon's take:</b> practical on the close-ups, digital on the rest is usually the sweet spot."),
      ("Do you sell anything?", "Not yet. I'm collecting interest for the Pneumatic Squib Kit. <a href=\"pneumatic-squib-kit.html\">Register interest</a>."),
      ("Are you taking jobs?", "Not right now. See <a href=\"get-it-done.html\">Get it done</a> for other options.")]
fq = (hero("Questions", "Guide", "Short answers. Follow the links for the long ones.", accent="#8e5cf0")
 + sec('<div class="faq narrow">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in qa) + '</div>'
   '<p class="safetynote"><b>Safety.</b> Live charges and pneumatic devices are work for trained, licensed crews.</p>')
 + sec('<div class="split"><div><h2>What should I cover next?</h2><p>Anything you want me to go deeper on? Safety, a build, a scene you saw in a film? Tell me and I\'ll add it.</p></div>'
   '<form class="interest" data-subject="Feedback for the site"><label>What would you like to know more about?<textarea name="topic"></textarea></label><label>Email (optional)<input name="email" type="email"></label><button class="btn">Send</button>'
   '<p class="small mut">Preview: this shows a ready-made email. Nothing is stored.</p><div class="sent"><p>Copy this into an email:</p><pre></pre></div></form></div>', "tint"))
page("faq.html", "Questions", fq, "Questions about movie bullet hits.")

# ================================================================ PORTFOLIO
vids = [("V01", "Blood squibs 101", "Overview", "thumb-how-made.jpg"), ("V17", "Test day 1: a four-hit jacket", "Mannequin first, then me", "four-hits-after.jpg"),
        ("V08", "Getting shot 20 times", "The firing box", None), ("V22", "Air squibs, part 1", "Pneumatic", None),
        ("V03", "Costume prep and selection", "Behind the scenes", "scrubs-before.jpg"), ("V38", "Why squib holes look fake", "Laser burst tests", None),
        ("V23", "A squib day on set", "Long form", "hit-river.jpg"), ("V19", "Test day 3: cycling jersey", "Does a jersey need scoring?", None),
        ("V13", "Kill the cyclist now", "Short film", None), ("V28", "Art film: the woods", "One jacket, twenty hits", None)]
shorts = [("V30", "What is a bullet hit squib"), ("V50", "One jacket on screen is four"), ("V41", "Cross tear vs laser burst"),
          ("V49", "What getting squibbed feels like"), ("V42", "Safety check in 15 seconds"), ("V44", "€100 a squib")]
pf = (hero("Portfolio", "Photos and videos", "Everything shot so far, and what's coming. Videos also sit inside each chapter.", img="four-hits-after.jpg", accent="#ff6fae", pos="center 35%")
 + sec('<h2>Photos</h2><div class="masonry">' + fig("hit-river.jpg", "Rain jacket hit by a river, golden hour.")
       + fig("four-hits-after.jpg", "Four hits, navy jacket, just after the take.") + fig("scrubs-after.jpg", "Six hits on scrubs.")
       + fig("scrubs-before.jpg", "Same scrubs, before.") + fig("thumb-how-made.jpg", "Thumbnail for the how-it's-made video.")
       + slot("Photo slot", "Test day 1 stills go here") + '</div>')
 + sec('<h2>Videos</h2><div class="vgrid">' + ''.join(video(*v) for v in vids) + '</div>'
       + '<h2 class="mt">Shorts</h2><div class="vgrid sm">' + ''.join(video(v, t, "Short") for v, t in shorts) + '</div>', "tint"))
page("portfolio.html", "Portfolio", pf, "Photos and videos of practical bullet hits.")

# ================================================================ GET IT DONE
gd = (hero("Get it done", "Blood hits in your film", "A few options, depending on your shoot and budget.", img="hit-river.jpg", accent="#FF8A3D", pos="30% 40%")
 + sec('<div class="three">'
   f'<div class="way" style="--a:#418FDE"><span class="q">{icon("pin")}</span><h3>Someone near you</h3><p>For pyro you need a licensed technician where you shoot. Ask your national film commission or a local special effects company, and check their licence and insurance.</p></div>'
   f'<div class="way" style="--a:#2bc0ad"><span class="q">{icon("wrench")}</span><h3>Air or digital</h3><p>These routes need no pyrotechnic licence.</p><ul class="t"><li><a href="bullet.html#approaches">How air squibs work</a></li><li><a href="pneumatic-squib-kit.html">The Pneumatic Squib Kit</a> (register interest)</li><li><a href="bullet.html#approaches">Add blood in post</a></li></ul></div>'
   f'<div class="way" style="--a:#ff6fae"><span class="q">{icon("chat")}</span><h3>Ask a question</h3><p>Stuck on a scene or not sure which route fits? Send me a question. I\'m not taking jobs at the moment, but I\'m happy to point you in the right direction.</p><a class="btn sm" href="#ask">Ask</a></div></div>')
 + sec('<div class="kitband"><div><span class="badge warm">Coming soon</span><h2>Pneumatic Squib Kit</h2>'
   '<p>I\'m seeing if there\'s enough interest in an off-the-shelf, ready-to-use kit. If you\'d use one, let me know.</p>'
   '<a class="btn" href="pneumatic-squib-kit.html">See the kit and register interest</a></div>' + KIT_SVG + '</div>', "tint")
 + sec('<div class="split"><div><h2 id="ask">Ask a question</h2><p>What\'s the scene, what are they wearing, and what have you tried? I\'ll answer when I can.</p></div>'
   '<form class="interest" data-subject="Question"><label>Name<input name="name" required></label><label>Email<input name="email" type="email" required></label>'
   '<label>Your question<textarea name="question"></textarea></label><button class="btn">Send</button>'
   '<p class="small mut">Preview: this shows a ready-made email. Nothing is stored.</p><div class="sent"><p>Copy this into an email:</p><pre></pre></div></form></div>'))
page("get-it-done.html", "Get it done", gd, "Options for getting blood hits in your film.")

KITDATA = [
 ("pneumatic-squib-kit.html", "Pneumatic Squib Kit", "#2bc0ad", "ph-tools.jpg",
  "A proposed kit for air-driven blood hits on film costumes.",
  ["The kit is intended for thin and medium fabric, with the hole prepared in the costume in advance. It uses air rather than a pyrotechnic charge.",
   "It is still a proposal. There is no price and no date yet."],
  ["Student and indie films.", "Small crews that want a practical hit on camera.", "Productions that cannot use a pyrotechnic charge."]),
 ("retractable-blade-effects-kit.html", "Retractable Blade Effects Kit", "#ff6fae", "ph-knife.jpg",
  "A proposed kit for stabbing scenes.",
  ["The kit is built around a safe blade prop that slides into its handle as the actor moves.",
   "It is a prop for camera, not a weapon. It is still a proposal. There is no price and no date yet."],
  ["Student and indie films.", "Theatre and live scenes.", "Shots that need a blade to look real on camera."]),
 ("arrow-base-plate-kit.html", "Arrow Base Plate Kit", "#8e5cf0", "ph-arrows.jpg",
  "A proposed kit with a conventional base plate for prop arrows on costumes.",
  ["The kit uses a conventional base plate. The plate holds a prop arrow on a costume. Base plates are a standard prop technique, not a new invention.",
   "It is still a proposal. There is no price and no date yet."],
  ["Student and indie films.", "Productions that want a prop arrow to stay in place.", "Costume and effects crews."]),
]

def klink(fname, name, accent, im):
    return (f'<a class="ocard" href="{fname}" style="--a:{accent}">'
            f'<span class="oimg"><img src="img/{im}" alt="" loading="lazy"><span class="tag">Coming soon</span></span>'
            f'<span class="otx"><b>{name}</b><em>Register interest</em></span></a>')

def kitcards(except_fname=""):
    return ''.join(klink(f, n, a, im) for f, n, a, im, *_ in KITDATA if f != except_fname)

# ================================================================ KITS (overview and three pages)
kit = (hero("Kits", "Coming soon", "Three kits in the plan. None is for sale yet.", accent="#8e5cf0")
 + sec('<p class="eyebrow">Proposed kits</p><h2>Three kits in the plan</h2>'
   '<p class="lead2">These are proposals. There is no price and no date yet.</p>'
   f'<div class="kgrid">{kitcards()}</div>'
   '<p class="safetynote"><b>Safety.</b> Live charges and pneumatic devices are work for trained, licensed crews.</p>'))
page("kit.html", "Kits", kit, "Three proposed kits: Pneumatic Squib Kit, Retractable Blade Effects Kit and Arrow Base Plate Kit.")

KITFORM = ('<form class="interest" data-subject="{subject}"><label>Name<input name="name" required></label>'
           '<label>Email<input name="email" type="email" required></label>'
           '<label>What would you use it for?<select name="use"><option>Student film</option><option>Indie film</option>'
           '<option>Theatre or live</option><option>YouTube / content</option><option>Other</option></select></label>'
           '<label>Country<input name="country"></label><button class="btn">Register interest</button>'
           '<p class="small mut">Preview: this shows a ready-made email. Nothing is stored.</p>'
           '<div class="sent"><p>Copy this into an email:</p><pre></pre></div></form>')

for kf, kn, ka, kim, klead, kparas, kuses in KITDATA:
    kbody = (hero(kn, "Coming soon", klead, accent=ka, img=kim, pos="center 40%")
      + '<section><div class="w"><article class="prose guide">'
      + '<p class="safetynote"><b>Status.</b> This kit is a proposal. There is no price and no date yet. Nothing is for sale.</p>'
      + ''.join(f'<p>{p}</p>' for p in kparas)
      + '<h2>Who it is for</h2><ul class="t">' + ''.join(f'<li>{u}</li>' for u in kuses) + '</ul>'
      + '<h2 id="register">Register interest</h2><p>Register interest and I will let you know if the kit happens.</p>'
      + KITFORM.format(subject=kn + ": register interest")
      + '<h2>Other kits</h2><div class="kgrid">' + kitcards(kf) + '</div>'
      + ('<p class="safetynote"><b>Safety.</b> Prop arrows are for camera. Follow the rules where you film.</p>'
         if kf == "arrow-base-plate-kit.html" else
         '<p class="safetynote"><b>Safety.</b> Live charges and pneumatic devices are work for trained, licensed crews.</p>')
      + '</article></div></section>')
    kdesc = ("Arrow Base Plate Kit: a proposed kit with a conventional base plate for prop arrows. Coming soon."
             if kf == "arrow-base-plate-kit.html" else
             f"{kn}: a proposed kit, coming soon. Register interest.")
    page(kf, kn, kbody, kdesc)

# ================================================================ ABOUT
abt = (hero("Hey, I'm Jon", "About", "I do engineering for special effects.", img="jon.jpg", accent="#8e5cf0", pos="center 25%")
 + prose('<p class="big">I\'ve been fascinated by practical film effects since I was a child. My engineering background led me to explore how the effect, costume and camera work together to create a convincing moment on screen. I\'m trained and certified in stage pyrotechnics.</p>'
   '<p>This handbook shares what I\'ve learnt about the craft; <a href="portfolio.html">my portfolio</a> shows some of the tests and projects behind it.</p>'
   '<h2>How it started</h2>'
   '<p>My first test was a clean set of scrubs and a six-hit rig. I wanted to see how the costume and the effect would read on camera. We filmed several takes to get different angles and refine the timing. That test showed me how much the costume, the performance and the camera shape the impact.</p>'
   '<div class="duo">'
   + fig("scrubs-before.jpg", "Before: a clean set of scrubs, with six hits rigged underneath.", "tallimg")
   + fig("scrubs-after.jpg", "After: the pre-scored holes torn open, with blood still running down from each hit.", "tallimg") + '</div>'
   + '<p class="ctarow"><a class="btn" href="https://samuraijon.com/project#six-hits">Read the full story</a></p>'
   + take('<p>This effect is where engineering and art meet. A few grams of hardware, a bit of chemistry, a sabotaged jacket and an actor who sells it. I find that endlessly fun.</p>', "Why I do this")
   + '<h2>How I work</h2><ol class="steps"><li><b>Talk.</b> What the scene needs.</li><li><b>Test.</b> A filmed test hit on a matching costume.</li>'
   '<li><b>Plan.</b> Hit map, costume list, risk assessment, permits.</li><li><b>Shoot.</b> The same safety order every take.</li><li><b>Wrap.</b> Everything counted and photographed.</li></ol>'
   '<p>I keep written procedures for building, testing, the shoot day and publishing, with checklists and logs.</p>'))
page("about.html", "About", abt, "About Jon: engineering for special effects.")

lg = (hero("Privacy and terms", "Legal", "Short and readable.", accent="#418FDE")
 + prose('<h2>Privacy</h2><p>No cookies or tracking. Forms only prepare an email; nothing is stored here.</p>'
   '<h2>Terms</h2><p>This site explains how effects work. It isn\'t a build guide for pyrotechnics. Follow the law and your licence where you live.</p>'
   '<h2>Credits</h2><p>Some text is paraphrased from the Wikipedia articles "Bullet hit squib" and "Dead-character costume" (CC BY-SA 4.0). Photos are my own unless stated. Font: DINish (SIL Open Font License).</p>'
   '<h3>Placeholder images</h3><p>These photos stand in for shots still to be made, all from Wikimedia Commons. '
   'Archery arrows in a paper target: Jack Soley, CC BY-SA 4.0. Chef knife: user WLU, public domain. '
   'Fake blood: U.S. Air Force photo by Staff Sgt. Kristin Ruleau, public domain. '
   'Film crew on set: Cecimercy Wanza, CC0. Woodworking tools: &#1051;&#1072;&#1087;&#1086;&#1090;&#1100;, CC0. '
   'Camera operator: Panelxf, CC0.</p>'))
page("legal.html", "Privacy and terms", lg, "Privacy, terms and credits.")

# ================================================================ GUIDES (merged pages)
def body_of(p):
    if '<article class="prose">' not in p:
        return ''
    return p.split('<article class="prose">', 1)[1].rsplit('</article>', 1)[0]

def tidy(b):
    b = re.sub(r'<div class="tldr">.*?</ul></div>', '', b, flags=re.S)
    return re.sub(r'<nav class="otp">.*?</nav>', '', b, flags=re.S)

def shift_ids(b, pre):
    ids = {m: f'{pre}-{m}' for m in re.findall(r'id="([^"]+)"', b)}
    b = re.sub(r'id="([^"]+)"', lambda m: f'id="{ids.get(m.group(1), m.group(1))}"', b)
    return re.sub(r'href="#([^"]+)"', lambda m: f'href="#{ids[m.group(1)]}"' if m.group(1) in ids else m.group(0), b)

def demote(b):
    return re.sub(r'<h2( id="[^"]+")?>(.*?)</h2>',
                  lambda m: '<h3' + (m.group(1) or '') + '>' + m.group(2) + '</h3>', b, flags=re.S)

def gsec(pre, heading, raw):
    return f'<h2 id="{pre}">{heading}</h2>' + demote(shift_ids(tidy(raw), pre))

SAFETY = ('<p class="safetynote"><b>Safety.</b> Live charges are work for trained and certified crews. '
          'This guide explains how the effect reads on camera. It is not a build or firing guide.</p>')

def guide(fname, title, lead, accent, intro, parts, deep_from=2, title_tag=None, img=None):
    body = ''
    for k, (pre, heading, raw) in enumerate(parts):
        if k == deep_from:
            body += '<p class="deepnote">Deep dive: the sections below go further than the summary.</p>'
        body += gsec(pre, heading, raw)
    toc = ('<nav class="gtoc"><b>On this page</b>'
           + ''.join(f'<a href="#{p}">{h}</a>' for p, h, _ in parts) + '</nav>')
    page(fname, title_tag or title, hero(title, "Effects", lead, accent=accent, img=img, pos="center 40%")
         + '<section><div class="w"><article class="prose guide">' + toc + intro + SAFETY + body + '</article></div></section>',
         f"{title}: the short version first, then the detail.")

# ---------------------------------------------------------------- bullet hits
hist_raw = body_of(hist)
hist_only = hist_raw.split('<h2 id="sources">')[0] if '<h2 id="sources">' in hist_raw else hist_raw

PATENTS = [
 ("US4917372A", "Liquid-containing illusory device", ["Eric S. Zeitlin"], "Granted 17 April 1990",
  "Expired: lapsed 28 June 1994 (term would have ended 3 January 2009)"),
 ("RU2009443C1", "Pyrotechnical device for bullet-hitting-obstacle simulation",
  ["V. V. Gusev", "V. F. Lyudvigov", "S. P. Kanashin", "Yu. P. Kazakov"], "Granted 15 March 1994",
  "Term would have ended 8 July 2011; the public record shows no status line"),
 ("US6093475A", "Bleeding costume element", ["Alan Geller"], "Granted 25 July 2000",
  "Expired 19 October 2018"),
 ("DE10164381B4", "Low-signature and low-emission, pyrotechnic presentation body", ["Josef K\u00f6hler"],
  "Granted 23 June 2005", "Expired 28 December 2021"),
 ("US20080070476A1", "Pneumatic blood-hit effect", ["Waldo Ottoman Warshaw"], "Published 20 March 2008",
  "Application abandoned 19 March 2012"),
 ("RU2402740C1", "Device for imitation of bullet hitting against obstacle", ["Gleb Vladimirovich Lokshin"],
  "Granted 27 October 2010", "Status not shown; term would end 9 June 2029"),
 ("US20160169637A1", "Impact activated explosion simulator", ["Raymond Lee Eng"], "Published 16 June 2016",
  "Application abandoned 6 September 2017"),
 ("US9533237B2", "Device for a special effect explosion or burst", ["Martin Timothy Testa"],
  "Granted 3 January 2017", "Expired: lapsed 3 January 2025 (term would have ended 5 December 2034)"),
 ("US11359894B2", "Bullet hit squib and method for manufacturing",
  ["Gerd Nefzer", "Ulrich Nefzer", "Marcus Preu\u00dfing"], "Granted 14 June 2022",
  "Active: expires 17 June 2040"),
]
pat_items = ''
for num, t, inv, when, status in PATENTS:
    who = ("Inventor" if len(inv) == 1 else "Inventors") + ": " + ", ".join(inv)
    pat_items += (f'<li><a href="https://patents.google.com/patent/{num}/en"><b>{t}</b></a>'
                  f'<span>{who} &middot; {when} &middot; {num}</span>'
                  f'<span class="pstat">{status}</span></li>')
patents_body = ('<p>These are public patent records, listed separately with their title, inventor or inventors, '
                'date, number and status. Each entry links to the full record.</p>'
                f'<ul class="refs pats">{pat_items}</ul>'
                '<p class="sources"><b>Reviewed.</b> 13 December 2026.</p>'
                '<h3>Further reading</h3><p><a href="https://en.wikipedia.org/wiki/Bullet_hit_squib">Bullet hit squib</a> '
                'and <a href="https://en.wikipedia.org/wiki/Dead-character_costume">Dead-character costume</a> on Wikipedia.</p>')

TERM = ('<div class="note"><b>Terminology.</b> <i>Bullet hit</i> is a long-used name for the screen effect. '
        '<i>Blood squib</i> is also common. Usage varies between crews, productions and countries.</div>')

bullet_intro = ('<p class="lead2">A bullet hit is the core effect of this site. Here is the short version, '
                'then the detail for anyone who wants it.</p>'
                + tldr(["A bullet hit is a screen effect: a hidden device bursts a blood pack under the costume.",
                        "A practical squib uses a small charge; a pneumatic rig uses air.",
                        "Digital hits add the blood after the shoot.",
                        "Costume, performance and camera decide how the hit reads."]))

reads_raw = ('<p>A real bullet makes a small, messy hole and often very little visible blood. Films show '
             'something bigger: the fabric bursts, blood catches the light, and a run spreads down the costume. '
             'It is not realistic. It is readable, so the audience understands the moment at once.</p>'
             '<p>The camera sees one side, for a few seconds. That is what makes the effect possible: the costume, '
             'the performance and the angle all work together.</p>'
             + take('<p>I think practical hits still win on the close-up. The actor reacts to something real, the fabric '
                    'genuinely tears, and the spray catches a backlight. Digital blood is cheaper per take, but it can '
                    'look too clean. Practical for the close-up, digital for the rest, is usually the right mix.</p>',
                   "Jon's take: why practical"))

device_raw = ('<p>A bullet hit is a layered effect hidden under the costume. A push, either a small charge or a '
              'pulse of air, sends the blood out. A plate and padding sit between the push and the body. A sealed '
              'blood pack holds the blood, and the costume is prepared where the hit lands.</p>'
              + fig("G01_squib_layers.png", "What is under the costume: the push, the plate, the padding and the blood pack. Illustration, not to scale.")
              + '<ul class="t"><li><b>The push.</b> A small electrically fired charge, or a pulse of air.</li>'
              '<li><b>A plate.</b> Between the push and the body. It protects the wearer and sends the energy outwards.</li>'
              '<li><b>Padding.</b> Foam behind the plate.</li><li><b>The blood pack.</b> A sealed pouch.</li>'
              '<li><b>A connection</b> to the firing system.</li><li><b>The costume,</b> prepared where the hit lands.</li></ul>'
              '<p>The craft is in the thickness. The costume presses against the body and against everything inside it. '
              'A lump or a hard edge shows through thin fabric, and the audience sees it before the hit fires. So the '
              'layers stay as thin and flat as possible, with soft edges, while still protecting the wearer.</p>'
              + take('<p>This is the part I enjoy most. It is where engineering and art meet: every millimetre counts, '
                     'and the best hit is the one nobody sees until it goes.</p>'))

approaches_raw = ('<p><b>Practical (pyrotechnic).</b> A small charge bursts the pack and tears the costume from '
                  'the inside. The costume is used once. Live charges are work for trained and certified crews.</p>'
                  '<p><b>Pneumatic.</b> A pulse of air pushes the blood through a hole prepared in the costume. There '
                  'is no explosive and no pyrotechnic licence. The hit is softer than a charge, and a costume can be reused.</p>'
                  + fig("G20_air_squib_principle.png", "How an air squib works: air pushes the blood through a prepared hole. Diagram, not to scale.")
                  + '<table><tr><th></th><th>Pyro</th><th>Air</th></tr><tr><td>Makes its own hole</td><td>Yes</td><td>No, needs a prepared hole</td></tr>'
                  '<tr><td>Licence</td><td>Yes</td><td>No</td></tr><tr><td>Costume afterwards</td><td>Torn, used once</td><td>Pre-cut hole</td></tr>'
                  '<tr><td>Actor feels</td><td>A real jolt</td><td>Softer</td></tr></table>'
                  + take('<p>For most small productions air is the way to go: safer, anyone can use it, and you can do '
                         'ten takes in an afternoon. I still love pyro for the tear.</p>')
                  + body_of(dg))

BULLET_PARTS = [
 ("history", "Background and history", hist_only + src("Wikipedia, <a href='https://en.wikipedia.org/wiki/Bullet_hit_squib'><i>Bullet hit squib</i></a> (paraphrased, CC BY-SA 4.0); Bender, <a href='https://doi.org/10.3167/proj.2014.080202'><i>Blood Splats and Bodily Collapse</i></a> (2014); <a href='https://web.archive.org/web/20120603131345/http://wyborcza.pl/1,75475,3197176.html'>Gazeta Wyborcza</a> on <i>Pokolenie</i>; <a href='https://www.tcm.com/articles/467447/pop-culture-101-the-wild-bunch'>TCM</a> on <i>The Wild Bunch</i>.")),
 ("squib", "What is a bullet hit or blood squib?", TERM + '<p>A bullet hit is the moment a character is shot, '
   'made for the camera. A blood squib is the effect that creates it: a small device that bursts a blood pack '
   'under the costume when it fires.</p>'
   '<p>A technician fires it at the moment of the shot. The force tears the fabric and pushes the blood out, '
   'so the hit happens in camera, on the actor, at the right time.</p>'),
 ("reads", "How the effect reads on camera", reads_raw),
 ("device", "High-level device overview", device_raw),
 ("approaches", "Practical, pneumatic and digital approaches", approaches_raw),
 ("costume", "Costume and camera considerations", body_of(co)),
 ("safety", "On-set safety", fig("ph-crew.jpg", "Placeholder image: a film crew on set. Photo: Cecimercy Wanza, CC0.", "wideimg") + body_of(os_)),
 ("patents", "Patents and further reading", patents_body),
]
guide("bullet.html", "Everything about bullet hits",
      "How a bullet hit is made: squibs, air rigs, digital blood, and the day it is shot.",
      "#ff6f8f", bullet_intro, BULLET_PARTS, deep_from=3)

# ---------------------------------------------------------------- arrows and blades
ab_body = tidy(body_of(ab))
i_c = ab_body.find('<h2 id="costume">')
i_s = ab_body.find('<h2 id="safety">')
ab_head = ab_body[:i_c] if i_c > 0 else ab_body
costume_raw = ab_body[i_c + len('<h2 id="costume">'):i_s] if i_c > 0 and i_s > i_c else ''
safety_raw = ab_body[i_s + len('<h2 id="safety">'):] if i_s > 0 else ''
i_b = ab_head.find('<h2 id="blade">')
arrow_raw = ab_head[:i_b] if i_b > 0 else ab_head
blade_raw = ab_head[i_b + len('<h2 id="blade">'):] if i_b > 0 else ''

ARROW_INTRO = ('<p class="lead2">Arrow hits and stabbings are staged effects: the weapon is a prop, '
               'and the moment is built for the camera.</p><ul class="tick">'
               '<li>The arrow and the blade are soft, dulled or built to give way.</li>'
               '<li>Setups vary: wire-guided arrows, retractable blades, hidden plates.</li>'
               '<li>A costume may carry a prepared hole, or none at all.</li>'
               '<li>Blood is often its own effect, or added in post.</li></ul>')
ARROW_PARTS = [
 ("history", "Background and history", '<p>Arrow hits and knife stabs are as old as action cinema. '
   'Early films used a prop tucked under the arm and a cut in the fabric. The effect has always been a '
   'cooperation between the prop, the costume and the camera angle.</p>'
   '<p>Today the same three things still do the work: a safe prop, a prepared costume, and a shot that hides '
   'the join. Wire rigging and digital cleanup give productions more options than before.</p>'),
 ("arrow", "What is an arrow hit?", arrow_raw),
 ("blade", "How knife and sword stabs are staged", blade_raw),
 ("prop", "Prop and device overview", '<p>Both effects start with a prop that cannot hurt the actor. '
   'An arrow tip is blunt or soft, and the shaft bends, breaks or slides back. A knife blade slides into its '
   'handle, breaks away, or is made of rubber.</p>'
   '<p>The costume does the rest: a hole or a plate where the prop lands, and backing that keeps the fabric '
   'from tearing further. The camera sees one side, for a moment.</p>'),
 ("costume", "Costume prep and rigging", costume_raw),
 ("safety", "On-set safety", fig("ph-camera.jpg", "Placeholder image: a camera operator at work. Photo: Panelxf, CC0.", "wideimg") + safety_raw),
]
guide("arrows.html", "Arrow hits and stabbings",
      "Prop arrows, retractable blades, prepared costumes, and the day they are shot.",
      "#8e5cf0", ARROW_INTRO, ARROW_PARTS, img="ph-arrows.jpg")


# ================================================================ CSS + JS
CSS = r"""
:root{--bg:#f5f7fb;--bg2:#e9eff8;--card:#fff;--card2:#f0f4fa;--ink:#0E1D33;--mut:#55617a;--line:rgb(14 29 51/.11);
--blue:#418FDE;--purple:#8e5cf0;--pink:#ff6fae;--orange:#FF8A3D;--glow:linear-gradient(135deg,#418FDE,#8e5cf0 33%,#ff6fae 67%,#FF8A3D);
--font:"DINish","D-DIN","Barlow",system-ui,sans-serif;color-scheme:light}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:80px;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 16px/1.65 var(--font);overflow-x:clip}
.skip{position:absolute;left:-9999px;top:0;z-index:200;background:#fff;color:var(--ink);padding:12px 18px;border-radius:0 0 10px 0;font-weight:700;text-decoration:none}
.skip:focus{left:0}
a{color:#2463ad}img{max-width:100%;display:block}p{margin:0 0 1em}
h1,h2,h3{font-weight:700;line-height:1.1;margin:0 0 .5em;text-wrap:balance}
h1{font-size:clamp(40px,6.4vw,84px);font-weight:800;text-transform:uppercase;letter-spacing:.01em}
h2{font-size:clamp(24px,2.6vw,34px)}h3{font-size:19px}.mt{margin-top:44px}
.w{max-width:1160px;margin:0 auto;padding:0 22px}.narrow{max-width:760px}
.preview{background:#060c17;color:#7f8eaa;font-size:11.5px;text-align:center;padding:4px 10px;letter-spacing:.04em}
.guess{font:700 10px/1 var(--font);background:#ffd75e;color:#2a2200;padding:3px 6px;border-radius:3px;white-space:nowrap;vertical-align:middle;text-transform:uppercase;letter-spacing:.04em}
/* header */
header.site{position:sticky;top:0;z-index:100;background:rgb(245 247 251/.86);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px)}
header.site::after{content:"";position:absolute;left:0;right:0;bottom:0;height:2px;background:linear-gradient(90deg,#418FDE,#8e5cf0,#ff6fae,#FF8A3D)}
header.site .w{display:flex;align-items:center;gap:18px;min-height:64px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink);font-weight:700;font-size:16px;letter-spacing:.08em;text-transform:uppercase;margin-right:auto}
.logo b{font-weight:400}.logo span{white-space:nowrap}
nav.main{display:flex;gap:4px 24px;align-items:center;font-size:15px;font-weight:500}
nav.main>a,.dd>a{color:var(--ink);text-decoration:none;padding:21px 0;display:inline-block;position:relative}
nav.main>a::after,.dd>a::after{content:"";position:absolute;left:0;right:0;bottom:14px;height:2px;background:var(--glow);transform:scaleX(0);transition:transform .2s}
nav.main>a:hover::after,nav.main>a[aria-current]::after,.dd:hover>a::after,.dd>a[aria-current]::after{transform:none}
.car{font-size:11px;opacity:.7}
.dd{position:relative}
.ddm{position:absolute;top:100%;left:0;transform:translate(0,8px);opacity:0;visibility:hidden;transition:opacity .18s,transform .18s,visibility 0s .18s;z-index:110;padding-top:0}
.dd:hover .ddm,.dd:focus-within .ddm{opacity:1;visibility:visible;transform:translate(0,0);transition:opacity .18s,transform .18s}
.ddin{display:grid;gap:2px;width:min(400px,calc(100vw - 32px));background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px;box-shadow:0 24px 50px rgb(14 29 51/.18)}
.ddin a{display:flex;gap:12px;align-items:flex-start;padding:9px 10px;border-radius:10px;color:var(--ink);text-decoration:none}.ddin a:hover{background:var(--bg2)}.ddin a.subl{padding:5px 10px 5px 32px;font-size:14px;color:var(--mut)}
.ddin i{width:10px;height:10px;border-radius:50%;background:var(--a);flex:none;margin-top:6px;box-shadow:0 0 10px var(--a)}
.ddin span{display:grid;font-weight:600}.ddin small{font-weight:400;color:var(--mut);font-size:13px;line-height:1.35}
.mtog{display:none;place-items:center;width:42px;height:38px;padding:0;line-height:1;background:none;border:1px solid var(--line);color:var(--ink);border-radius:8px;font-size:20px;cursor:pointer}
/* hero */
.hero{position:relative;overflow:hidden;color:#fff;background:#0E1D33;min-height:min(70vh,640px);display:flex;align-items:flex-end;isolation:isolate}
.hero.full{min-height:calc(100vh - var(--hdr,64px));min-height:calc(100svh - var(--hdr,64px))}
.layer{position:absolute;inset:-14% 0;will-change:transform;z-index:-2}
.layer.img{background-size:cover;overflow:hidden}.layer.img video{width:100%;height:100%;object-fit:cover}
.layer.grad{background:radial-gradient(60% 80% at 80% 20%,color-mix(in srgb,var(--a) 65%,transparent),transparent 70%),radial-gradient(50% 70% at 10% 90%,rgb(142 92 240/.5),transparent 70%),linear-gradient(135deg,#0E1D33,#1a1747 60%,#2b1236)}
.layer.art{display:flex;justify-content:flex-end;align-items:center;padding-right:5vw;opacity:.85}
.layer.art .burst{width:min(50vw,520px);height:auto;filter:drop-shadow(0 0 22px color-mix(in srgb,var(--a) 60%,transparent))}
.layer.haze{background:radial-gradient(50% 70% at 75% 35%,rgb(65 143 222/.28),transparent 70%),radial-gradient(35% 50% at 92% 75%,rgb(142 92 240/.22),transparent 70%),radial-gradient(35% 45% at 60% 100%,rgb(255 111 174/.18),transparent 70%),radial-gradient(30% 40% at 100% 100%,rgb(255 138 61/.2),transparent 70%);mix-blend-mode:screen}
.shade{position:absolute;inset:0;z-index:-1;background:linear-gradient(0deg,rgb(11 21 37/.92),rgb(11 21 37/.4) 50%,rgb(11 21 37/.12))}
.hin{padding:112px 22px 56px;width:100%}
.hin .lead{font-size:clamp(17px,1.7vw,22px);max-width:46ch;color:#dfe6f3}
.kicker{display:inline-flex;align-items:center;gap:10px;font-size:13px;letter-spacing:.2em;text-transform:uppercase;font-weight:600;color:#fff;margin-bottom:14px}
.kicker::before{content:"";width:30px;height:3px;border-radius:2px;background:var(--glow)}
.hero h1{max-width:17ch;text-shadow:0 2px 30px rgb(0 0 0/.35)}
.cue{position:absolute;left:50%;bottom:26px;width:46px;height:46px;border:2px solid rgb(255 255 255/.75);border-radius:50%;transform:translateX(-50%);display:grid;place-items:center;color:#fff}
.cue:hover{border-color:#fff;background:rgb(255 255 255/.14)}
.cue svg{animation:cue 1.9s infinite}
@keyframes cue{0%,100%{transform:translateY(-2px);opacity:.9}50%{transform:translateY(4px);opacity:1}}
/* laurels */
.bills{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px 20px;margin-top:34px}
.bill{display:flex;align-items:center;justify-content:center;text-align:center;min-width:0}
.laurel{width:64px;height:64px;flex:none;margin:0 -6px}
.bt{display:grid;line-height:1.15;padding:0 4px;width:190px}
.bt small{font-size:9.5px;letter-spacing:.22em;text-transform:uppercase;color:#cdd6e6}.bt b{font-size:15px;letter-spacing:.08em;text-transform:uppercase;color:#fff;font-weight:700}
/* sections */
section{padding:80px 0}.startsec{padding:112px 0 104px}section.tint{background:linear-gradient(180deg,#eaf1fb,#efeafb 60%,#fbeef4)}
.eyebrow{font-size:13px;letter-spacing:.18em;text-transform:uppercase;font-weight:600;color:var(--mut);margin-bottom:8px}
.center{text-align:center}
.doors,.three{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:18px}
.chaps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:16px}
.door,.way,a.chap{position:relative;display:block;background:var(--card);border-radius:18px;padding:26px 24px 22px;text-decoration:none;color:inherit;border:1px solid var(--line);overflow:hidden;transition:transform .2s,box-shadow .2s,border-color .2s}
.door::before,.way::before,a.chap::before{content:"";position:absolute;inset:0 0 auto;height:4px;background:var(--a)}
.door::after{content:"";position:absolute;right:-60px;top:-60px;width:180px;height:180px;border-radius:50%;background:radial-gradient(color-mix(in srgb,var(--a) 18%,transparent),transparent 70%)}
.door:hover,a.chap:hover{transform:translateY(-3px);box-shadow:0 18px 40px rgb(14 29 51/.14);border-color:color-mix(in srgb,var(--a) 50%,transparent)}
/* house style: a card frame lights up with the gradient border on hover */
.door{border:2px solid transparent;background:linear-gradient(var(--card),var(--card)) padding-box,var(--line) border-box}
.door:hover,.door:focus-visible{border-color:transparent;background:linear-gradient(var(--card),var(--card)) padding-box,var(--glow) border-box;box-shadow:0 20px 44px rgb(14 29 51/.16)}
/* cards: image on top, white text below */
.ocard{display:block;text-decoration:none;color:inherit;border-radius:18px;overflow:hidden;border:2px solid transparent;background:linear-gradient(var(--card),var(--card)) padding-box,var(--line) border-box;transition:transform .2s,box-shadow .2s}
.ocard:hover,.ocard:focus-visible{transform:translateY(-3px);box-shadow:0 18px 40px rgb(14 29 51/.14);background:linear-gradient(var(--card),var(--card)) padding-box,var(--glow) border-box}
.ocard .oimg{display:grid;place-items:center;aspect-ratio:16/9;color:#fff;background:radial-gradient(80% 100% at 30% 15%,color-mix(in srgb,var(--a) 70%,#fff),var(--a) 55%,color-mix(in srgb,var(--a) 65%,#0E1D33))}
.ocard .oimg .ico{width:40px;height:40px;stroke-width:1.5;filter:drop-shadow(0 3px 8px rgb(0 0 0/.3))}
.ocard .oimg{position:relative;overflow:hidden}
.ocard .oimg img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.ocard .otx{display:block;padding:16px 18px 18px;background:var(--card)}
.ocard .otx b{display:block;font-size:18px;line-height:1.2}
.ocard .otx em{display:block;font-style:normal;color:var(--mut);font-size:14px;margin-top:4px}
.ocard.plain{cursor:default}
.ocard.plain:hover{transform:none;box-shadow:none;background:linear-gradient(var(--card),var(--card)) padding-box,var(--line) border-box}
.topics{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin:30px 0 0}
.topics .ocard .oimg{aspect-ratio:16/10}
/* home: four handbook tiles, then three kit cards */
.tgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-top:30px}
.tile{display:flex;flex-direction:column;align-items:flex-start;padding:24px 22px;border-radius:18px;text-decoration:none;color:inherit;border:2px solid transparent;background:linear-gradient(var(--card),var(--card)) padding-box,var(--line) border-box;transition:transform .2s,box-shadow .2s,background .2s}
.tile:hover,.tile:focus-visible{transform:translateY(-3px);box-shadow:0 18px 40px rgb(14 29 51/.14);background:linear-gradient(var(--card),var(--card)) padding-box,var(--glow) border-box}
.tile .q{display:grid;place-items:center;width:44px;height:44px;border-radius:12px;background:color-mix(in srgb,var(--a) 14%,#fff);color:var(--a);margin-bottom:14px}
.tile b{font-size:19px;line-height:1.25;margin-bottom:5px}
.tile .td{color:var(--mut);font-size:14.5px}
.kgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin:30px 0 0}
.kgrid .ocard .oimg{aspect-ratio:16/10}
.oimg .tag{position:absolute;top:12px;left:12px;z-index:2}
.kgo{display:inline-block;margin-top:10px;font-weight:700;font-size:14px;color:#2463ad}
.selwork{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:26px}
.selwork .fig{margin:0}
.duo{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;margin-top:26px}
.duo .fig{margin:0}
.recipes.one{grid-template-columns:minmax(0,520px)}
@media (max-width:1000px){.tgrid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:900px){.selwork{grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}}
@media (min-width:901px){.selwork .widehide{display:none}}
@media (max-width:700px){.kgrid{grid-template-columns:1fr}}
@media (max-width:560px){.tgrid{grid-template-columns:1fr}.duo{grid-template-columns:1fr}}
.ctarow{margin-top:56px}
.grp{margin-top:38px}.grp:first-child{margin-top:22px}
.grp>h3{font-size:19px;margin:0 0 12px;display:flex;align-items:center;gap:9px}
.grp>h3::before{content:"";width:9px;height:9px;border-radius:50%;background:var(--a)}
.ogrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.door .q{display:grid;place-items:center;width:46px;height:46px;border-radius:50%;background:color-mix(in srgb,var(--a) 14%,#fff);color:var(--a);font-size:22px;font-weight:800;margin-bottom:14px}
.door em{font-style:normal;font-weight:600;color:var(--a)}.door em::after{content:" \2193"}
.door p,.way p,a.chap p{color:var(--mut)}
a.chap .n{font-size:13px;font-weight:700;letter-spacing:.12em;color:var(--a)}
/* expandable panels */
.ptabs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:26px}
.ptab{position:relative;display:block;border:0;padding:0;border-radius:18px;overflow:hidden;cursor:pointer;aspect-ratio:4/3;background:#0E1D33;color:#fff;font:inherit;text-align:left;outline-offset:3px;box-shadow:0 0 0 1px var(--line)}
.pimg{position:absolute;inset:0;background-size:cover;background-position:center;transition:transform .5s}
.ptab::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgb(8 14 26/.9),rgb(8 14 26/.1) 60%)}
.ptab:hover .pimg{transform:scale(1.05)}
.pname{position:absolute;left:20px;bottom:16px;z-index:1;font-size:26px;font-weight:800;text-transform:uppercase;letter-spacing:.04em}
.pname::after{content:"+";display:inline-grid;place-items:center;width:28px;height:28px;margin-left:12px;border-radius:50%;background:var(--a);color:#0b1525;font-size:20px;vertical-align:3px}
.ptab[aria-expanded=true]{box-shadow:0 0 0 3px var(--a)}.ptab[aria-expanded=true] .pname::after{content:"\2212"}
.pbody{margin-top:18px;background:var(--card);border-radius:18px;padding:26px 28px;border-left:5px solid var(--a);box-shadow:0 10px 30px rgb(14 29 51/.08);animation:open .35s ease}
@keyframes open{from{opacity:0;transform:translateY(-8px)}to{opacity:1;transform:none}}
.pbody p{max-width:70ch}.plinks{font-weight:600}
/* flow */
ol.flow{list-style:none;padding:0;margin:12px 0 0;counter-reset:f}
ol.flow li{counter-increment:f;position:relative;padding:0 0 12px 40px;display:grid}
ol.flow li::before{content:counter(f);position:absolute;left:0;top:0;width:26px;height:26px;border-radius:50%;background:var(--glow);color:#fff;font-size:13px;font-weight:700;display:grid;place-items:center}
ol.flow li::after{content:"";position:absolute;left:12.5px;top:28px;bottom:2px;width:1px;background:var(--line)}ol.flow li:last-child::after{display:none}
ol.flow span{color:var(--mut);font-size:14.5px}
.split{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:start}
.behind{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);grid-template-areas:"text tldr" "fig tldr";gap:6px 48px;align-items:start}
.behind .btext{grid-area:text}.behind .bfig{grid-area:fig}.behind .btldr{grid-area:tldr}.behind .bfig .fig{margin-top:10px}
@media (max-width:1000px){.behind{grid-template-areas:"text text" "fig tldr";gap:6px 26px}}
@media (max-width:700px){.behind{grid-template-columns:1fr;grid-template-areas:"text" "fig" "tldr";gap:6px}}
.filmcta{display:flex;justify-content:space-between;align-items:center;gap:30px;background:radial-gradient(60% 120% at 100% 100%,rgb(255 138 61/.18),transparent),radial-gradient(60% 120% at 0 0,rgb(65 143 222/.14),transparent),var(--card);border-radius:22px;padding:34px 38px;border:1px solid var(--line)}
.filmcta p{color:var(--mut);margin:0}
.g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.fig{margin:22px 0}.fig img{border-radius:14px;width:100%}.fig figcaption{font-size:13.5px;color:var(--mut);margin-top:8px}
.tallimg img{aspect-ratio:3/4;object-fit:cover}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:10px 22px;border-radius:999px;background:linear-gradient(135deg,#ff6fae,#FF8A3D);color:#1a0d14;text-decoration:none;border:0;cursor:pointer;font:700 15px var(--font);white-space:nowrap}
.btn.ghost{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1.5px rgb(14 29 51/.35)}
.btn.sm{min-height:38px;padding:8px 18px;font-size:14px;margin-top:4px}
/* prose */
.cols{display:grid;grid-template-columns:minmax(0,1fr) 240px;gap:60px}
.prose{max-width:72ch}.prose.guide{max-width:760px}
.gtoc{display:flex;flex-wrap:wrap;gap:8px 10px;align-items:center;padding:18px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line);margin:0 0 28px;font-size:14.5px}
.gtoc b{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--mut);margin-right:6px}
.gtoc a{background:var(--card);border:1px solid var(--line);border-radius:999px;padding:6px 12px;text-decoration:none;color:var(--ink);font-weight:600}
.gtoc a:hover{border-color:#2463ad;color:#2463ad}.prose h2{margin-top:56px}.prose h3{margin-top:30px}.prose p.big{font-size:21px;line-height:1.5}
.side{position:sticky;top:96px;align-self:start}
.otp{display:grid;border-left:2px solid var(--line);font-size:14.5px}.otp b{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--mut);padding:0 0 8px 14px}
.otp a{color:var(--ink);text-decoration:none;padding:5px 14px;margin-left:-2px;border-left:2px solid transparent}.otp a:hover{border-color:var(--pink);color:var(--pink)}
.sidecard{margin-top:26px;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px;display:grid;gap:6px;font-size:14.5px}
.tldr{background:linear-gradient(var(--card),var(--card)) padding-box,var(--glow) border-box;border:2px solid transparent;border-radius:18px;padding:22px 24px 14px}
.tldr ul{margin:10px 0 0;padding-left:1.1em}.tldr li{margin:.35em 0}
.badge{display:inline-block;font-size:11.5px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;background:linear-gradient(135deg,#418FDE,#8e5cf0);color:#fff;padding:4px 10px;border-radius:999px}
.badge.warm{background:linear-gradient(135deg,#ff6fae,#FF8A3D);color:#1a0d14}
.flabel{display:inline-block;font-size:10.5px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#2463ad;background:rgb(65 143 222/.12);border-radius:4px;padding:3px 8px;margin-bottom:10px}
.take{display:flex;gap:16px;margin:28px 0;padding:20px 22px;border-radius:18px;background:linear-gradient(135deg,#fff1e6,#ffeef5);border-left:5px solid var(--orange)}
.take img{width:52px;height:52px;border-radius:50%;object-fit:cover;flex:none}.take p:last-child{margin:0}
.tlabel{display:block;font-weight:700;font-size:14px;color:#b24b12;margin-bottom:6px}.tlabel em{font-style:normal;font-size:10px;letter-spacing:.14em;text-transform:uppercase;background:var(--orange);color:#1a0d14;padding:2px 7px;border-radius:999px;margin-left:6px}
.note{background:rgb(142 92 240/.08);border-left:4px solid var(--purple);border-radius:0 12px 12px 0;padding:14px 18px;margin:20px 0}
.sources{font-size:13px;color:var(--mut);border-top:1px solid var(--line);padding-top:14px;margin-top:44px}
table{width:100%;border-collapse:collapse;font-size:15px;margin:12px 0 22px}th,td{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}th{font-size:13px;color:var(--mut)}
ol.steps{counter-reset:s;list-style:none;padding:0}ol.steps li{counter-increment:s;position:relative;padding:4px 0 12px 46px}
ol.steps li::before{content:counter(s);position:absolute;left:0;top:2px;width:32px;height:32px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(135deg,#418FDE,#8e5cf0);color:#fff;font-weight:700;font-size:14px}
.soonbox{border:2px dashed rgb(255 138 61/.5);border-radius:16px;padding:18px 22px;margin:22px 0;background:rgb(255 138 61/.06)}
form{display:grid;gap:12px}label{display:grid;gap:4px;font-size:14px;font-weight:600}
input,select,textarea{font:16px var(--font);padding:11px 13px;border:1px solid rgb(14 29 51/.18);border-radius:10px;background:#fff;color:var(--ink)}textarea{min-height:120px}
form.interest{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px}
.small{font-size:13px}.mut{color:var(--mut)}
.sent{display:none}.sent.on{display:block}.sent pre{white-space:pre-wrap;background:var(--bg2);padding:12px;border-radius:8px;font-size:13.5px}
/* video */
.video{display:flex;gap:16px;align-items:center;margin:18px 0}
.vthumb{position:relative;flex:0 0 min(300px,46%);aspect-ratio:16/9;border-radius:14px;overflow:hidden;background:var(--glow);background-size:cover;background-position:center}
.vthumb .play{position:absolute;inset:0;margin:auto;width:52px;height:52px;border-radius:50%;background:rgb(255 255 255/.92);color:#14182a;display:grid;place-items:center;font-size:18px;padding-left:4px}
.vthumb .vid{position:absolute;left:10px;top:8px;font-size:12px;font-weight:700;color:#fff;letter-spacing:.1em}
.vthumb .soon{position:absolute;right:10px;bottom:8px;font-size:11px;font-weight:700;color:#fff;background:rgb(0 0 0/.45);padding:2px 8px;border-radius:999px}
.video b{display:block;font-size:16px}.video span{color:var(--mut);font-size:14px}
.vgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:8px 24px}.vgrid .video{flex-direction:column;align-items:stretch}.vgrid .vthumb{flex:none;width:100%}
.vgrid.sm{grid-template-columns:repeat(auto-fill,minmax(170px,1fr))}.vgrid.sm .vthumb{aspect-ratio:9/16}
.masonry{columns:3 280px;column-gap:18px}.masonry .fig{break-inside:avoid;margin:0 0 18px}
.slot{aspect-ratio:4/3;border:2px dashed var(--line);border-radius:14px;display:grid;place-content:center;text-align:center;color:var(--mut);font-size:13px;padding:14px}.slot b{color:var(--ink)}
.faq details{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:15px 20px;margin:0 0 10px}.faq summary{font-weight:700;cursor:pointer}.faq p{margin:10px 0 0;color:#2b3852}
.np{display:flex;justify-content:space-between;gap:20px;padding-top:10px;padding-bottom:70px}
.np a{display:grid;text-decoration:none;color:var(--ink);font-weight:700;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 18px;max-width:48%}
.np a.r{text-align:right;margin-left:auto}.np small{font-weight:500;color:var(--mut);font-size:12px;letter-spacing:.12em;text-transform:uppercase}
/* kit */
.kitband{display:grid;grid-template-columns:1fr 1fr;gap:30px;align-items:center}.kitband p{color:var(--mut)}
.kitart{width:100%;height:auto;max-width:640px;margin:10px auto}.kitband .kitart{background:radial-gradient(60% 60% at 50% 45%,#22305a,#0b1220);border-radius:22px;padding:10px}
.phero{text-align:center;padding:110px 0 70px;background:radial-gradient(50% 60% at 50% 40%,rgb(142 92 240/.25),transparent 70%),radial-gradient(40% 50% at 70% 80%,rgb(255 138 61/.15),transparent 70%),#070d18}
.phero h1{font-size:clamp(48px,9vw,120px);text-transform:none;letter-spacing:-.01em;margin-bottom:.2em}
.phero{color:#fff}.phero .lead{font-size:clamp(18px,2vw,24px);color:#cdd6e6}.phero .kicker{justify-content:center}
.glow-text{background:linear-gradient(90deg,#7db5f0,#8e5cf0 40%,#ff6fae 70%,#FF8A3D);-webkit-background-clip:text;background-clip:text;color:transparent}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;text-align:center}
.stats b{display:block;font-size:clamp(40px,5vw,64px);font-weight:800;background:linear-gradient(90deg,#7db5f0,#8e5cf0 40%,#ff6fae 70%,#FF8A3D);-webkit-background-clip:text;background-clip:text;color:transparent;line-height:1.1}
.stats span{color:var(--mut)}
.feat{display:grid;grid-template-columns:1fr 1fr;gap:50px 60px}.feat p{color:var(--mut);font-size:17px}
footer{background:#060c17;color:#9fb0cc;padding:56px 0 30px;font-size:14.5px;position:relative}
footer::before{content:"";position:absolute;left:0;right:0;top:0;height:2px;background:linear-gradient(90deg,#418FDE,#8e5cf0,#ff6fae,#FF8A3D)}
.fgrid{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:30px}.fgrid b{display:block;color:#fff;margin-bottom:8px}.fgrid a{display:block;color:#dfe5f1;text-decoration:none;padding:2px 0}
footer .logo{margin-bottom:12px}.fine{margin-top:30px;font-size:12.5px;color:#6f7d98;border-top:1px solid rgb(255 255 255/.08);padding-top:16px}
.rv{opacity:0;transform:translateY(18px);transition:opacity .6s,transform .6s}.rv.in{opacity:1;transform:none}
:focus-visible{outline:3px solid var(--pink);outline-offset:2px}
.hero h1{margin-bottom:.12em}.hero .kicker{margin-bottom:10px}
.door,.way,a.chap{transition:transform .2s,box-shadow .2s,border-color .2s}
.door:hover,a.door:hover,a.chap:hover,.way:hover{transform:translateY(-3px);box-shadow:0 18px 40px rgb(14 29 51/.14);border-color:color-mix(in srgb,var(--a) 50%,transparent)}
.door .q,.way .q,a.chap .q{display:flex;align-items:center;justify-content:center;width:48px;height:48px;border-radius:50%;background:color-mix(in srgb,var(--a) 14%,#fff);color:var(--a);margin-bottom:14px;font-size:0;line-height:0}
.q .ico{display:block}
a.chap .q{width:40px;height:40px;margin-bottom:10px}
.ddin i{width:30px;height:30px;border-radius:9px;background:color-mix(in srgb,var(--a) 14%,#fff);color:var(--a);display:flex;align-items:center;justify-content:center;margin-top:0;box-shadow:none}
.fold{position:relative;display:grid;grid-template-rows:minmax(0,0fr);opacity:0;visibility:hidden;overflow:hidden;padding:0;transition:grid-template-rows .4s ease,opacity .3s ease,visibility 0s .4s}
.fold>.w{min-height:0;overflow:hidden;padding-top:80px;padding-bottom:80px}
.fold.open{grid-template-rows:minmax(0,1fr);opacity:1;visibility:visible;transition:grid-template-rows .4s ease,opacity .3s ease}
.foldx{position:absolute;top:22px;right:22px;z-index:6;width:44px;height:44px;padding:0;border-radius:50%;border:1px solid var(--line);background:var(--card);color:var(--ink);display:grid;place-items:center;cursor:pointer;box-shadow:0 8px 22px rgb(14 29 51/.14)}
.foldx svg{display:block}
.foldx:hover,.foldx:focus-visible{color:var(--pink);border-color:var(--pink)}
.filmcta{min-height:min(60vh,520px)}
.recipes{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin:16px 0}
.recipe{background:var(--card);border:1px solid var(--line);border-top:4px solid var(--a);border-radius:14px;padding:16px 18px}
.recipe b{display:block;font-size:17px}.recipe>span{color:var(--mut);font-size:13.5px}.recipe ul{padding-left:1.1em;margin:10px 0 0;font-size:14.5px}
.daybox{display:grid;gap:12px;margin:14px 0 6px}.daybox>div{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--purple);border-radius:12px;padding:14px 18px}
.daybox b{display:block;margin-bottom:4px}.daybox p{margin:0}
ul.two{columns:2;column-gap:30px}
ul.checks{list-style:none;padding:0;columns:2;column-gap:30px}ul.checks li{position:relative;padding:3px 0 3px 30px;break-inside:avoid}
ul.checks li::before{content:"";position:absolute;left:0;top:6px;width:18px;height:18px;border-radius:5px;border:2px solid var(--purple)}
.refs li{margin:.4em 0}.recs{margin:6px 0 10px}
.pats li{display:grid;gap:2px;margin:.6em 0}
.pats span{color:var(--mut);font-size:14px}.pats .pstat{font-size:13px}
.stats.three-s{grid-template-columns:repeat(3,1fr)}
@media (max-width:900px){.recipes{grid-template-columns:1fr}ul.two,ul.checks{columns:1}.stats.three-s{grid-template-columns:1fr}.fold.open{min-height:auto}}

.bigblock .lead2{font-size:19px;line-height:1.6}
.bigblock .sub{font-size:clamp(18px,1.8vw,22px);font-weight:700;margin:0 0 12px}
.pcards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin:30px 0}
.pcard{background:var(--card);border-radius:20px;overflow:hidden;border:1px solid var(--line);box-shadow:0 10px 30px rgb(14 29 51/.07)}
.pcard .pimg{position:relative;aspect-ratio:4/3;background-size:cover;background-position:center}
.pcard .pimg::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgb(8 14 26/.85),transparent 55%)}
.pcard .pname{position:absolute;left:20px;bottom:14px;z-index:1;color:#fff;font-size:26px;font-weight:800;text-transform:uppercase;letter-spacing:.04em}
.pcard .pname::before{content:"";display:block;width:34px;height:4px;border-radius:2px;background:var(--a);margin-bottom:8px}
.pcard p{padding:18px 22px 22px;margin:0;color:#2b3852}
.filmcta{padding:56px 52px!important;min-height:260px}
.wideimg img{aspect-ratio:16/10;object-fit:cover;object-position:center 30%}
.buyone{display:grid;gap:4px;margin:24px 0;padding:20px 24px;border-radius:18px;text-decoration:none;color:#fff;background:radial-gradient(60% 120% at 100% 100%,rgb(255 138 61/.35),transparent),linear-gradient(135deg,#0E1D33,#2a1a57)}
.buyone b{font-size:22px}.buyone span:last-child{color:#cdd6e6}.buyone .badge{justify-self:start}
@media (max-width:900px){.filmcta{padding:30px!important}.bt{width:auto;min-width:150px;max-width:210px}}
@media (max-width:900px){.ogrid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:700px){.pcards,.doors,.topics,.ogrid{grid-template-columns:1fr}.chaps{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.foldx{display:none}}
/* short laptop screens: make room for the title too */
@media (min-width:701px) and (max-height:820px){.hin{padding:62px 22px 44px}.hero h1{font-size:clamp(34px,4.8vw,64px)}}
/* phones: smaller type, small laurels, no scroll cue, so the whole hero fits one screen */
@media (max-width:700px){
 .hero .hin{padding:58px 18px 34px}
 .hero h1{font-size:clamp(27px,7.6vw,36px);max-width:100%;line-height:1.06}
 .hin .lead{font-size:16px;max-width:100%}
 .cue{display:none}
 .hero .bills{grid-template-columns:1fr;gap:7px;margin-top:12px}
 .bill{min-height:30px}
 .laurel{width:26px;height:26px;margin:0 3px}
 .bt{width:auto;padding:0 2px;line-height:1.12}.bt small{font-size:7.5px;letter-spacing:.15em}.bt b{font-size:11px;letter-spacing:.04em}
}

@media (max-width:900px){.cols{grid-template-columns:1fr}.side{display:none}.three,.g3,.split,.ptabs,.kitband,.feat,.fgrid{grid-template-columns:1fr}.stats{grid-template-columns:1fr 1fr}
.filmcta{flex-direction:column;align-items:flex-start}.mtog{display:grid}
nav.main{display:flex;position:fixed;top:64px;left:0;right:0;box-sizing:border-box;max-height:calc(100dvh - 64px);overflow:auto;overscroll-behavior:contain;background:#f5f7fb;flex-direction:column;align-items:stretch;padding:8px 22px 16px;border-bottom:1px solid var(--line);box-shadow:0 18px 40px rgb(14 29 51/.14);visibility:hidden;opacity:0;transform:translateY(-10px);transition:opacity .2s ease,transform .2s ease,visibility 0s .2s}
nav.main.open{visibility:visible;opacity:1;transform:none;transition:opacity .2s ease,transform .2s ease}
nav.main{align-items:flex-start}nav.main>a,.dd>a{padding:12px 0}.dd{width:100%}
nav.main>a::after,.dd>a::after{bottom:4px}.ddm{position:static;opacity:1;visibility:visible;transform:none}.ddin{width:auto;box-shadow:none;background:transparent;border:0;padding:0 0 0 8px}
.video{flex-direction:column;align-items:stretch}.vthumb{flex:none;width:100%}.bills{grid-template-columns:1fr;gap:10px}.ptab{aspect-ratio:16/9}}
/* home photo strip: three across on a tablet, two on a phone. The fourth photo fills the phone's second row, so it is hidden from 701px up. */
@media (min-width:701px){.phoneonly{display:none}}
@media (max-width:900px){.homegal{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:700px){.homegal{grid-template-columns:repeat(2,minmax(0,1fr))}}
/* brand: the full name fades and shrinks into the short name once the header is docked */
.brand{display:inline-block;position:relative;white-space:nowrap;transition:width .4s ease}
.brand .bfull{transition:opacity .3s ease}
.brand .bshort{position:absolute;left:0;top:0;font-weight:400;opacity:0;transition:opacity .3s ease}
.brand .bshort b{font-weight:800}
header.site.shrink .brand .bfull{opacity:0}
header.site.shrink .brand .bshort{opacity:1}
.logo{font-size:15px;letter-spacing:.05em}
.fgrid .logo{gap:18px}
footer .bills{margin:0 0 46px}
footer .fgrid .logo{display:flex;align-items:center;gap:18px}
@media (max-width:900px){.logo{font-size:12.5px;gap:8px}.logo svg{width:28px;height:28px}header.site .w{gap:12px}}
@media (max-width:700px){.logo{font-size:10.5px;letter-spacing:.02em;gap:7px}.logo svg{width:26px;height:26px}header.site .w{gap:10px}}
@media (max-width:380px){.logo{font-size:9.5px}}
.navbtn{display:inline-flex!important;align-items:center;justify-content:center;min-height:40px!important;line-height:1;padding:0 20px!important;border-radius:999px;color:#fff!important;font-weight:700;background:var(--glow)}
.navbtn::after{display:none!important}
/* home: hero caption and links */
.herocap{display:flex;align-items:center;gap:2px;margin:16px 0 20px;color:#e7ecf6;font-size:13px;letter-spacing:.18em;text-transform:uppercase;font-weight:700}
.herocap .laurel{width:52px;height:52px;margin:0 2px}
.hbtns{display:flex;flex-wrap:wrap;gap:12px}
/* home: alternating injury rows */
.rows{display:grid;gap:36px;margin-top:34px}
.rrow{display:grid;grid-template-columns:1fr 1fr;gap:30px;align-items:center}
.rrow .rimg{aspect-ratio:16/10;border-radius:18px;overflow:hidden;border:1px solid var(--line);background:var(--card)}
.rrow .rimg img{width:100%;height:100%;object-fit:cover}
.rrow .rimg.sym{display:grid;place-items:center;color:#fff;background:radial-gradient(80% 100% at 30% 15%,color-mix(in srgb,var(--a) 70%,#fff),var(--a) 55%,color-mix(in srgb,var(--a) 65%,#0E1D33))}
.rrow .rimg.sym .ico{width:64px;height:64px;stroke-width:1.4}
.rcopy h3{font-size:clamp(22px,2.2vw,28px);margin:0 0 8px}
.rcopy p{color:var(--mut);margin:0 0 12px}
.link{color:#2463ad;font-weight:700;text-decoration:none;border-bottom:2px solid transparent}
.link:hover{border-color:currentColor}
/* home: guide links, kits, work */
.guideduo{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:26px 0 16px}
.gcard{display:flex;gap:14px;align-items:flex-start;padding:20px 22px;border-radius:16px;text-decoration:none;color:inherit;border:2px solid transparent;background:linear-gradient(var(--card),var(--card)) padding-box,var(--line) border-box;transition:transform .2s,box-shadow .2s}
.gcard:hover{transform:translateY(-2px);box-shadow:0 16px 34px rgb(14 29 51/.12);background:linear-gradient(var(--card),var(--card)) padding-box,var(--glow) border-box}
.gcard .q{display:grid;place-items:center;width:42px;height:42px;border-radius:12px;background:color-mix(in srgb,var(--a) 14%,#fff);color:var(--a);flex:none}
.gcard b{display:block;font-size:17px}.gcard em{display:block;font-style:normal;color:var(--mut);font-size:14px;margin-top:2px}
.kitlist{display:grid;gap:12px;margin:26px 0 0;max-width:820px}
.kitrow{display:grid;grid-template-columns:1fr auto;gap:4px 12px;align-items:center;padding:18px 22px;border-radius:14px;background:var(--card);border:1px solid var(--line)}
.kitrow b{font-size:17px}.kitrow em{grid-column:1/-1;font-style:normal;color:var(--mut);font-size:14.5px}
.tag{font-size:11px;letter-spacing:.1em;text-transform:uppercase;font-weight:700;color:#8a5a00;background:#ffe9b8;border-radius:999px;padding:4px 10px;white-space:nowrap}
.worksec{padding:112px 0}
.workblock{max-width:720px;margin:0 auto;text-align:center}
/* guides */
.safetynote{background:#fff7e6;border:1px solid #f0d9a8;border-radius:12px;padding:12px 16px;font-size:14.5px;color:#5a4200}
.deepnote{font-size:13px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:var(--mut);border-top:1px solid var(--line);padding-top:28px;margin-top:48px}
.related{max-width:1160px;margin:0 auto;padding:28px 22px 48px;display:flex;flex-wrap:wrap;gap:8px 20px;align-items:center;font-size:15px}
.related b{font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--mut)}
.related a{font-weight:600}
.tick{list-style:none;padding:0;margin:16px 0 0;display:grid;gap:8px}
.tick li{position:relative;padding-left:26px}
.tick li::before{content:"";position:absolute;left:0;top:8px;width:10px;height:10px;border-radius:50%;background:var(--glow)}
@media (max-width:900px){.rrow{grid-template-columns:1fr;gap:16px}.rrow .rimg{order:-1}.guideduo{grid-template-columns:1fr}.worksec{padding:84px 0}.herocap .laurel{width:40px;height:40px}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}.layer{transform:none!important;animation:none!important}.rv{opacity:1;transform:none;transition:none}*{transition:none!important;animation:none!important}}
"""
JS = r"""
(function(){
function hdr(){var h=document.querySelector('header.site');if(h)document.documentElement.style.setProperty('--hdr',h.offsetHeight+'px')}hdr();addEventListener('resize',hdr);addEventListener('load',hdr);

var L=[].slice.call(document.querySelectorAll('[data-px]'));var rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
function px(){var y=scrollY;L.forEach(function(e){e.style.transform='translate3d(0,'+(y*parseFloat(e.dataset.px))+'px,0)'})}
if(!rm){addEventListener('scroll',function(){requestAnimationFrame(px)},{passive:true});px()}
var t=document.querySelector('.mtog'),n=document.querySelector('nav.main');if(t)t.onclick=function(){var o=n.classList.toggle('open');t.setAttribute('aria-expanded',o)};
/* docked header shows the short company name */
var hd=document.querySelector('header.site');
function brand(){
if(!hd)return;var b=hd.querySelector('.brand'),f=b&&b.querySelector('.bfull'),s=b&&b.querySelector('.bshort');
if(f&&s){b.style.width=(scrollY>40?s.offsetWidth:f.offsetWidth)+'px'}
hd.classList.toggle('shrink',scrollY>40)}
if(hd){addEventListener('scroll',brand,{passive:true});brand();addEventListener('resize',brand);addEventListener('load',brand);
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(brand)}
/* on a phone the menu is a panel: close it once a link is tapped, so it cannot hang over the next page or jump while the page scrolls */
if(n)n.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('a')){n.classList.remove('open');if(t)t.setAttribute('aria-expanded','false')}});
/* one panel open at a time. The closed panel collapses while the new one expands, so the move reverses smoothly. */
function openFold(id,scroll){var nx=document.getElementById(id);if(!nx)return;
document.querySelectorAll('.fold').forEach(function(f){if(f!==nx)f.classList.remove('open')});
nx.classList.add('open');nx.querySelectorAll('.rv').forEach(function(e){e.classList.add('in')});
/* scroll after the panels have resized, so the opened panel lands under the top nav line */
if(scroll){var go=function(){var y=nx.getBoundingClientRect().top+scrollY-64;window.scrollTo({top:y<0?0:y,behavior:rm?'auto':'smooth'})};
setTimeout(go,rm?0:480);
if(!rm)setTimeout(function(){var y=nx.getBoundingClientRect().top+scrollY-64;document.documentElement.scrollTop=y<0?0:y},1000)}}
function closeFold(f){if(!f)return;f.classList.remove('open');var s=document.getElementById('start');if(s)s.scrollIntoView({behavior:rm?'auto':'smooth',block:'start'});history.replaceState(null,'','#start')}
document.querySelectorAll('[data-open]').forEach(function(b){b.addEventListener('click',function(ev){ev.preventDefault();var id=b.dataset.open,t=document.getElementById(id);if(t&&t.classList.contains('open')){closeFold(t);return}openFold(id,true);history.replaceState(null,'','#'+id)})});
document.querySelectorAll('[data-close]').forEach(function(b){b.addEventListener('click',function(){closeFold(document.getElementById(b.dataset.close))})});
if(location.hash){var h=document.getElementById(location.hash.slice(1));if(h&&h.classList.contains('fold'))openFold(h.id,true)}
if('IntersectionObserver' in window&&!rm){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
document.querySelectorAll('.fig,.take,.tldr,.way,.chap,.video,.pcard').forEach(function(e){e.classList.add('rv');io.observe(e)})}
document.querySelectorAll('form.interest').forEach(function(f){f.addEventListener('submit',function(ev){ev.preventDefault();
var lines=[].slice.call(f.elements).filter(function(e){return e.name}).map(function(e){return e.name+': '+e.value});
var box=f.querySelector('.sent');box.querySelector('pre').textContent='Subject: '+f.dataset.subject+'\n\n'+lines.join('\n');box.classList.add('on')})});
})();
"""
page("404.html", "Page not found",
 hero("Page not found", "404", "That page is not here. Try the home page or the handbook.", accent="#418FDE")
 + '<section><div class="w"><p class="ctarow"><a class="btn" href="index.html">Home</a> <a class="btn" href="bullet.html">Bullet hits</a></p></div></section>',
 "Page not found.")

_pages = sorted(f for f in os.listdir(OUT) if f.endswith('.html') and f != '404.html')
_base = 'https://samuraijon.github.io/squib-handbook/'
_today = time.strftime('%Y-%m-%d', time.gmtime())
_urls = ''.join(f'<url><loc>{_base}{"" if f == "index.html" else f}</loc><lastmod>{_today}</lastmod></url>' for f in _pages)
open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + _urls + '</urlset>\n')
open(os.path.join(OUT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\nSitemap: ' + _base + 'sitemap.xml\n')

open(os.path.join(OUT, "style.css"), "w").write(CSS)
open(os.path.join(OUT, "site.js"), "w").write(JS)
print("built", sorted(f for f in os.listdir(OUT) if f.endswith('.html')))
