#!/usr/bin/env python3
"""The Squib Handbook v4. Usage: build_v4.py OUT_DIR  (images in OUT_DIR/img; fonts copied server-side to fonts/dinish/)
Optional hero loop video: put a muted mp4 at OUT_DIR/img/hero-loop.mp4 and it is used automatically."""
import os, sys, math, random, re, time, html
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
    """Chapter pages are separate now; nothing to rewrite."""
    return html
    def one(m):
        dest, pre = LINK_MAP[m.group(1) + ".html"]
        return f'{dest}#{pre}-{m.group(2)}'
    html = re.sub(r'(history|device|digital|costume|on-set)\.html#([\w-]+)', one, html)
    return re.sub(r'(history|device|digital|costume|on-set)\.html(?!\w)', lambda m: LINK_MAP[m.group(1) + ".html"][0], html)
os.makedirs(OUT, exist_ok=True)
for stale in ("history.html", "device.html", "digital.html", "costume.html"):
    f = os.path.join(OUT, stale)
    if os.path.exists(f):
        os.remove(f)

HERO_VIDEO = os.path.exists(os.path.join(OUT, "img/hero-loop.mp4"))

HB = [  # handbook entry points: file, short, title, accent, one-liner
    ("preface.html", "Preface", "Preface", "#418FDE", "Why this handbook exists."),
    ("bullet.html", "Bullets", "Bullet hits", "#ff6f8f", "History, the device, digital hits, costume prep."),
    ("arrows.html", "Arrows", "Arrow hits and stabbings", "#8e5cf0", "Prop arrows, blades and prepared costumes."),
    ("on-set.html", "On set", "On set and safety", "#e0a21b", "Planning, the day, licences."),
    ("blood.html", "Blood", "Fake blood", "#e0345a", "What it is made of, and how it gets out."),
    ("faq.html", "Questions", "Questions", "#2bc0ad", "Short answers."),
]
HB_ICON = {'preface.html':'q','bullet.html':'drip','arrows.html':'arrow','on-set.html':'clap','blood.html':'drop','faq.html':'q'}
NAV = [("handbook.html", "Handbook", True), ("portfolio.html", "Portfolio", False),
       ("kit.html", "Kits", False), ("about.html", "About", False), ("get-it-done.html", "Get it done", False), ("support.html", "160 squib challenge", False)]
MENU = [(h[0], h[2], h[3], h[4]) for h in HB]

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

LOGO_INNER = '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#418FDE"/><stop offset=".4" stop-color="#8e5cf0"/><stop offset=".75" stop-color="#ff6fae"/><stop offset="1" stop-color="#FF8A3D"/></linearGradient></defs><rect x="2" y="2" width="44" height="44" rx="12" fill="url(#g)"/><polygon points="24.0,7.0 26.5,15.2 33.2,11.1 30.2,18.4 37.3,19.7 31.1,23.3 35.2,28.4 28.6,27.5 29.1,36.1 24.0,29.2 18.9,36.1 19.4,27.5 11.7,29.1 16.9,23.3 10.7,19.7 17.8,18.4 15.7,12.1 21.5,15.2" fill="#fff"/><path d="M24 15.5c0 0-5.2 6-5.2 9.4a5.2 5.2 0 0 0 10.4 0C29.2 21.5 24 15.5 24 15.5Z" fill="#c8102e"/>'
def logo_svg(size=34):
    """Gradient tile with a white burst and a blood drop."""
    gid = next_id("lg")
    return (f'<svg viewBox="0 0 48 48" width="{size}" height="{size}" aria-hidden="true">' + LOGO_INNER.replace('id="g"', f'id="{gid}"').replace("url(#g)", f"url(#{gid})") + "</svg>")

def write_favicon(out):
    open(os.path.join(out, "favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48">' + LOGO_INNER + "</svg>")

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
def own_credit(file_page):
    return ('Photo: Jon (Samurai ESFX) &middot; <a href="https://commons.wikimedia.org/wiki/File:'
            + file_page.replace(' ', '_') + '">Wikimedia Commons</a> &middot; '
            '<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>')
CREDIT_STUNT_CAR = 'Photo: Paul Brennan &middot; <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0</a> &middot; <a href="https://commons.wikimedia.org/wiki/File:Stunt-car.jpg">Wikimedia Commons</a>'
CREDIT_UNDER_SHIRT = 'Photo: Antony Marcano &middot; <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a> &middot; <a href="https://commons.wikimedia.org/wiki/File:Under_his_t-shirt_lurks_an_array_of_squibs..._which_explode_to_create_blood_effects_of_being_shot..._looked_awesome!.jpg">Wikimedia Commons</a>'
CREDIT_NCIS = 'Photo: Sharon &middot; <a href="https://creativecommons.org/licenses/by-sa/2.0/">CC BY-SA 2.0</a> &middot; <a href="https://commons.wikimedia.org/wiki/File:NCIS_television_prop_(19_September_2008)_34.jpg">Wikimedia Commons</a>'
CREDIT_SCRUBS_STOCK = 'Photo: Adenosine Triphosphate &middot; <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a> &middot; <a href="https://commons.wikimedia.org/wiki/File:A_set_of_light_blue_scrubs.jpg">Wikimedia Commons</a>'
def fig(srcf, cap, cls="", alt=None, credit=None, href=None, video=False):
    alt_text = alt or re.sub(r"<[^>]+>", "", cap)
    alt_attr = html.escape(alt_text, quote=True)
    if video:
        media = (f'<video autoplay loop muted playsinline poster="img/{srcf}-poster.jpg" aria-label="{alt_attr}">'
                 f'<source src="img/{srcf}.mp4" type="video/mp4"></video>')
    else:
        src = srcf if srcf.startswith(("http://", "https://")) else f"img/{srcf}"
        media = f'<img src="{src}" alt="{alt_attr}" loading="lazy">'
    if href:
        media = f'<a href="{href}">{media}</a>'
    cr = f'<small class="credit">{credit}</small>' if credit else ''
    klass = ("fig " + cls).strip()
    return f'<figure class="{klass}">{media}<figcaption>{cap}{cr}</figcaption></figure>'
def efig(url, cap, credit):
    alt = html.escape(re.sub(r"<[^>]+>", "", cap), quote=True)
    return f'<figure class="fig"><img src="{url}" alt="{alt}" loading="lazy"><figcaption>{cap} <small>{credit}</small></figcaption></figure>'
def slot(title, note):
    return f'<figure class="fig"><div class="slot"><b>{title}</b>{note}</div></figure>'
def steps(items, note=""):
    out = '<ol class="steps">'
    for n, item in enumerate(items, 1):
        t, txt, ph = item[:3]
        pic = item[3] if len(item) > 3 else f'<div class="slot"><b>Photo to add</b>{ph}</div>'
        out += (f'<li><div class="stx"><span class="stn">Step {n}</span><b>{t}</b><p>{txt}</p></div>{pic}</li>')
    return (f'<p class="stnote">{note}</p>' if note else '') + out + '</ol>'
def take(text, title="Jon's take"):
    return f'<aside class="take"><img src="img/jon.jpg" alt=""><div><span class="tlabel">{title}</span>{text}</div></aside>'
def tldr(items):
    return '<div class="tldr"><span class="badge">TL;DR</span><ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul></div>'
# Video metadata, from the tracker sheet (Videos + Rigs tabs). (format, method, garment, hits, summary, priority)
VMETA = {
 'V01': ('Long', 'Pyro squib', 'White Apex Flex jacket', 3, 'How a hit works, part by part, with three real hits.', 'Next'),
 'V02': ('Long', 'Pyro squib', 'Navy Arctic Swirl parka', 6, 'Six variables tested one at a time: blood volume, pack position, grain, scoring and more.', 'Next'),
 'V03': ('Long', 'Prep', 'Jackets, gilets, jerseys', 0, 'Choosing, buying, labelling and preparing the costumes; why closed jackets work best.', 'Now'),
 'V04': ('Long', 'Pyro, air, CGI', 'Several', 0, 'Three ways to make a bullet hit, with the cost per hit of each.', 'Next'),
 'V07': ('Long', 'Air', 'Navy parka, navy shell', 30, 'A reusable compressed-air hit: build, test and reload.', 'Next'),
 'V08': ('Long', 'Firecracker (R&D)', 'Navy Arctic Swirl parka', 20, 'The phone-controlled firing box, ending in a 20-hit sequence.', 'Next'),
 'V10': ('Short', 'Blood', '', 0, 'Mixing fake blood that flows and reads on camera.', 'Next'),
 'V12': ('Long', 'Firecracker (R&D)', 'Navy Arctic Swirl parka', 0, 'A record attempt: 200 hits on one costume.', 'Later'),
 'V13': ('Short film', 'Firecracker (R&D)', 'Cycling jerseys', 16, 'Eight hits on a rider on a trainer, ending with a fall.', 'Next'),
 'V14': ('Stills and GIF', 'Firecracker (R&D)', 'Parkas, ski jacket, gilet', 21, 'New lead image and GIF for the encyclopedia article.', 'Now'),
 'V17': ('Test', 'Firecracker (R&D)', 'Parka, shell, white ski jackets', 12, 'Four hits on a mannequin first, then on me. Hand cut against laser burst.', 'Now'),
 'V18': ('Test', 'Firecracker (R&D)', 'Navy Arctic Swirl parka', 20, 'Twenty hits on one costume, once the four-hit test works.', 'Next'),
 'V19': ('Test', 'Firecracker (R&D)', 'Two cycling jerseys', 8, 'Does a thin jersey need perforating? Two jerseys, four hits each.', 'Now'),
 'V20': ('Long', 'Air vs CGI', 'Two navy parkas', 10, 'Modified against unmodified jacket: practical hits next to digital ones.', 'Next'),
 'V21': ('Test', 'Pyro squib', 'Parka, cycling jersey', 0, 'A day of real squib tests with a Belgian effects company.', 'Done'),
 'V22': ('Short', 'Air', 'Leftover jacket', 10, 'Ten hits, reset in five minutes.', 'Next'),
 'V23': ('Long', 'On set', '', 0, 'Fitting, checks, firing and reset on a real shoot day.', 'Next'),
 'V24': ('Test', 'Firecracker (R&D)', 'Two shells', 10, 'Pack above or below, centre or bottom, grain size, scored or not.', 'Next'),
 'V27': ('Test', 'Pyro squib', 'Scrubs, shell', 9, 'Blood volume against single, double and triple hits.', 'Later'),
 'V28': ('Short film', 'Firecracker (R&D)', 'Navy Arctic Swirl parkas', 25, 'One stunt parka, twenty hits, in the woods.', 'Next'),
 'V30': ('Short', 'Firecracker (R&D)', '', 0, 'What a bullet hit squib is, in under a minute.', 'Now'),
 'V31': ('Short', 'Firecracker (R&D)', 'Navy parka', 0, 'The rigged parka before and after.', 'Next'),
 'V35': ('Short', 'Prep', '', 0, 'Cutting the costume and making the hole.', 'Now'),
 'V38': ('Long', 'Craft', 'White ski jackets', 0, 'Why squib holes look fake, and how a laser burst fixes it.', 'Now'),
 'V39': ('Long', 'Licensing', '', 0, 'The route to becoming a licensed squib technician in the EU.', 'Later'),
 'V40': ('Short', 'Story', '', 0, 'I wrote the encyclopedia article on squibs.', 'Now'),
 'V41': ('Short', 'Craft', 'White ski jackets', 0, 'Cross tear against laser burst, split screen.', 'Now'),
 'V42': ('Short', 'Safety', '', 0, 'A safety check in fifteen seconds.', 'Next'),
 'V43': ('Short', 'Blood', '', 0, 'Guess how much blood is in the pack.', 'Next'),
 'V44': ('Short', 'Pyro squib', '', 0, 'What a professional effects day costs: about €100 a squib.', 'Now'),
 'V45': ('Long', 'Air', 'Navy shell', 4, 'Air hits, part 2: burst discs and the pneumatic firing mode.', 'Next'),
 'V46': ('Short film', 'Firecracker (R&D)', 'Two navy parkas', 24, 'Twelve hits each in the forest, a rehearsal for the woods film.', 'Next'),
 'V47': ('Long', 'Air', 'Black down jacket', 6, 'Arrows landing in sequence, each with its own blood.', 'Next'),
 'V49': ('Short', 'Firecracker (R&D)', '', 0, 'What getting squibbed feels like, from a chest camera.', 'Now'),
 'V50': ('Short', 'Costume', '', 0, 'How a jacket ages through a scene: the aftermath pieces.', 'Now'),
}
VT = {'V01': 'Blood squibs 101: how a hit works', 'V02': 'What makes a hit look real', 'V03': 'Costume prep and selection',
 'V04': 'Three ways to make a bullet hit, priced', 'V07': 'DIY compressed-air squibs', 'V08': 'Getting shot 20 times: the firing box',
 'V10': 'Fake blood for squibs', 'V12': 'The 160 squib challenge', 'V13': 'Cycling jersey short film', 'V14': 'Encyclopedia image and GIF',
 'V17': 'Test day 1: a four-hit jacket', 'V18': 'Test day 2: a 20-hit jacket', 'V19': 'Test day 3: a cycling jersey',
 'V20': 'Practical squibs vs CGI blood', 'V21': 'Squib day with an effects company', 'V22': 'Air squibs: 10 hits, reset in 5 minutes',
 'V23': 'A squib day on set', 'V24': 'Test day 4: pack position, grain, scoring', 'V27': 'Disc test: blood volume',
 'V28': 'Art film: the woods', 'V30': 'What is a bullet hit squib', 'V31': 'Before and after: a rigged parka',
 'V35': 'Cutting the costume and making the hole', 'V38': 'Why squib holes look fake', 'V39': 'Becoming a licensed squib technician',
 'V40': 'I wrote the encyclopedia squib article', 'V41': 'Cross tear vs laser burst', 'V42': 'Safety check in 15 seconds',
 'V43': 'Guess the ml', 'V44': '€100 a squib: a pro effects day', 'V45': 'Air squibs, part 2: burst discs', 'V46': 'Test film: 12 hits in the forest',
 'V47': 'Arrow hits', 'V49': 'What getting squibbed feels like', 'V50': 'Aftermath costumes'}
def video(vid, title, sub=None, thumb=None, dim=None):
    m = VMETA.get(vid)
    bg = f' style="background-image:linear-gradient(0deg,rgb(8 12 24/.75),rgb(8 12 24/.15)),url(img/{thumb})"' if thumb else ''
    tags, desc, later = '', sub or '', False
    if m:
        fmt, meth, gar, hits, summ, pri = m
        bits = [fmt, meth] + ([gar] if gar else []) + ([f'{hits} hits'] if hits else [])
        tags = '<span class="vtags">' + ''.join(f'<i>{b}</i>' for b in bits) + '</span>'
        desc = summ
        later = pri in ('Later', 'Hold')
    if dim is not None:
        later = dim
    badge = 'Later' if later else 'Coming soon'
    return (f'<div class="video{" dim" if later else ""}"><div class="vthumb"{bg}><span class="play" aria-hidden="true">&#9654;</span><span class="vid">{vid}</span>'
            f'<span class="soon">{badge}</span></div><div><b>{title}</b>{tags}<span>{desc}</span></div></div>')
def vids(*items):
    out = ''
    for it in items:
        it = (it,) if isinstance(it, str) else it
        out += video(it[0], it[1] if len(it) > 1 else VT[it[0]], None, *it[2:])
    return '<div class="vlist">' + out + '</div>'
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

RELATED = {}

def nextprev(fname):
    rel = RELATED.get(fname)
    if not rel:
        return ""
    return ('<div class="w"><div class="related"><b>Related topics</b>'
            + ''.join(f'<a href="{u}">{t}</a>' for u, t in rel) + '</div></div>')

BRAND = ('<span class="brand" aria-label="Samurai Engineered Special Effects">'
         '<span class="bw">Samurai </span><span class="bk">E</span><span class="bc">ngineered </span>'
         '<span class="bk">S</span><span class="bc">pecial </span><span class="bc">Effects</span><span class="bx">FX</span></span>')

def header(cur):
    items = []
    for f, t, dd in NAV:
        ac = ' aria-current="page"' if f == cur or (dd and (cur in [m[0] for m in MENU] or cur in CH)) else ''
        if dd:
            sub = ''
            for u, tt, a, d in MENU:
                link = f'<a href="{u}" style="--a:{a}"><i>{icon(HB_ICON.get(u, "q"), 18)}</i><span>{tt}<small>{d}</small></span></a>'
                g = next((x[0] for x in GROUPS if x[2] == u), None)
                kids = [c for c in CHAPTERS if g and c[1] == g and g != "pre"]
                if kids:
                    fly = ''.join(f'<a class="subl" href="{c[0]}">{c[3]}. {c[4]}</a>' for c in kids)
                    sub += f'<div class="sdd" style="--a:{a}"><div class="srow">{link}<button class="stog" aria-expanded="false" aria-label="Show chapters"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg></button></div><div class="sfly">{fly}</div></div>'
                else:
                    sub += link
            items.append(f'<div class="dd"><a href="{f}"{ac}>{t} <span class="car" aria-hidden="true">&#9662;</span></a><div class="ddm"><div class="ddin">{sub}</div></div></div>')
        elif f == "support.html":
            items.append(f'<a class="btn navbtn" href="{f}"{ac}>{t}</a>')
        else:
            items.append(f'<a href="{f}"{ac}>{t}</a>')
    return (f'<header class="site"><div class="w"><a class="logo" href="index.html">{logo_svg()}{BRAND}</a>'
            f'<a class="btn mchal" href="support.html">160 squib challenge</a><button class="mtog" aria-label="Menu" aria-expanded="false">&#9776;</button><nav class="main">{"".join(items)}</nav></div></header>'
            '<div class="wip"><div class="w">Under construction: I am building this site right now. More videos and photos are coming, bit by bit.</div></div>')

def footer():
    hb = '<a href="handbook.html">All chapters</a>' + ''.join(f'<a href="{h[0]}">{h[2]}</a>' for h in HB)
    bills = ('<div class="bills">' + billing("where", "Engineering", "meets art")
             + billing("shot", "In camera", "real fabric, fake blood") + billing("questions?", "Ask me anything") + '</div>')
    return (f'<footer><div class="w">{bills}</div><div class="w fgrid"><div><a class="logo" href="index.html">{logo_svg()}{BRAND}</a>'
            '<p class="fcap">Engineering for film: blood squibs, arrow hits and stabbings.</p></div>'
            f'<div><b>Handbook</b>{hb}</div><div><b>Site</b><a href="portfolio.html">Portfolio</a><a href="kit.html">Kits</a><a href="support.html">160 squib challenge</a>'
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
    html = f'''<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><link rel="icon" href="favicon.svg" type="image/svg+xml"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · {NAME}</title><meta name="description" content="{desc}">{meta}{canon}{robots}
<link rel="stylesheet" href="fonts/dinish/dinish.css"><link rel="stylesheet" href="style.css?v={VER}"></head>
<body><a class="skip" href="#main">Skip to content</a>{header(fname)}<main id="main">{body}</main>{nextprev(fname)}{footer()}<script src="site.js?v={VER}"></script></body></html>'''
    open(os.path.join(OUT, fname), "w").write(html)

# ================================================================ HANDBOOK: chapter registry
# Each chapter is one page with the same structure: directory bar, document header (version, last updated,
# author), title, subtitle, TL;DR corner, introduction, body, sources, previous/next.
UPDATED = "16 December 2026"
AUTHOR = "Jon"

GROUPS = [
 ("pre", "Preface", "preface.html", "#418FDE", "q"),
 ("bul", "Bullet hits", "bullet.html", "#ff6f8f", "drip"),
 ("arr", "Arrow hits and stabbings", "arrows.html", "#8e5cf0", "arrow"),
 ("sh", "On set, blood and questions", "handbook.html#shared", "#2bc0ad", "clap"),
]
# file, group, doc id, number shown, title, subtitle, icon
CHAPTERS = [
 ("preface.html", "pre", "HB-00", "0", "Preface", "Why this handbook exists, and who it is for.", "q"),
 ("bullet-history.html", "bul", "HB-B1", "1", "Background and history", "From war films in the 1940s to air rigs and AI.", "clock"),
 ("bullet-device.html", "bul", "HB-B2", "2", "The device: what is a squib?", "What sits under the costume, and the two ways to make it go.", "layers"),
 ("bullet-digital.html", "bul", "HB-B3", "3", "Digital hits", "Blood added after the shoot: 2D, 3D, AI and hybrids.", "screen"),
 ("bullet-costume.html", "bul", "HB-B4", "4", "Costume prep and rigging", "Choosing the garment, how many to buy, and preparing each one.", "jacket"),
 ("arrow-history.html", "arr", "HB-A1", "1", "Background and history", "How films have staged arrows and blades.", "clock"),
 ("arrow-device.html", "arr", "HB-A2", "2", "The device", "The arrow hit first, then the knife and sword.", "arrow"),
 ("arrow-digital.html", "arr", "HB-A3", "3", "Digital arrows and blades", "When the arrow or the wound is added in post.", "screen"),
 ("arrow-costume.html", "arr", "HB-A4", "4", "Costume prep and rigging", "Preparing a costume for an arrow or a blade.", "jacket"),
 ("on-set.html", "sh", "HB-S1", "1", "On set and safety", "From a year out to the seconds after “cut”.", "clap"),
 ("blood.html", "sh", "HB-S2", "2", "Fake blood", "What it is made of, and how it gets out of the costume.", "drop"),
 ("faq.html", "sh", "HB-S3", "3", "Questions", "Short answers, with links to the long ones.", "q"),
]
CH = {c[0]: c for c in CHAPTERS}
GR = {g[0]: g for g in GROUPS}
CH_VERSION = {}   # file -> version; default 1.0

def chapter_list(group, cls="chlist"):
    rows = ''.join(f'<a href="{f}"><span class="cn">{n}</span><span class="ct"><b>{t}</b><em>{s}</em></span></a>'
                   for f, g, _, n, t, s, _ in CHAPTERS if g == group)
    return f'<div class="{cls}">{rows}</div>'

def dirbar(fname):
    f, g, did, n, t, s, ic = CH[fname]
    gname, gurl = GR[g][1], GR[g][2]
    crumbs = (f'<a href="handbook.html">Handbook</a><span class="sep">/</span>'
              + ('' if g == "pre" else f'<a href="{gurl}">{gname}</a><span class="sep">/</span>')
              + f'<span aria-current="page">{t}</span>')
    groups = ''
    for gid, gn, gu, ga, _ in GROUPS:
        links = ''.join(f'<a href="{cf}"{" aria-current=\"page\"" if cf == fname else ""}><span class="cn">{cn}</span>{ct}</a>'
                        for cf, cg, _, cn, ct, _, _ in CHAPTERS if cg == gid)
        groups += f'<div class="dgrp" style="--a:{ga}"><b>{gn}</b>{links}</div>'
    return (f'<div class="dirbar"><div class="w"><nav class="crumbs" aria-label="Breadcrumb">{crumbs}</nav>'
            '</div></div>')

def docmeta(fname):
    f, g, did, n, t, s, ic = CH[fname]
    return (f'<dl class="docmeta"><div><dt>Document</dt><dd>{did}</dd></div><div><dt>Version</dt><dd>{CH_VERSION.get(fname, "1.0")}</dd></div>'
            f'<div><dt>Last updated</dt><dd>{UPDATED}</dd></div><div><dt>Written by</dt><dd>{AUTHOR}</dd></div></dl>')

def prevnext_ch(fname):
    i = [c[0] for c in CHAPTERS].index(fname)
    out = '<nav class="chnp" aria-label="Previous and next chapter">'
    if i > 0:
        p = CHAPTERS[i - 1]
        out += f'<a href="{p[0]}"><small>Previous</small>{p[4]}</a>'
    if i < len(CHAPTERS) - 1:
        q = CHAPTERS[i + 1]
        out += f'<a class="r" href="{q[0]}"><small>Next</small>{q[4]}</a>'
    return out + '</nav>'

def op(text, title="Opinion"):
    """Jon's opinion box. Everything outside these boxes is meant as general practice."""
    return take(text, title)

def tip(text):
    return f'<aside class="tipbox"><span class="tlabel2">Tip</span>{text}</aside>'

def example(text, title="From a production"):
    return f'<aside class="exbox"><span class="tlabel2">{title}</span>{text}</aside>'

def sources(items):
    return '<div class="chsrc"><h2 id="sources">Sources and further reading</h2><ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul></div>'

# Image slots to fill: own photos or openly licensed images (CC or public domain, credited).
PAGE_SLOTS = {
 'arrow-history.html': fig('ph-arrows.jpg', 'Placeholder until I have my own: arrows in a target. Photo: Jack Soley, CC BY-SA 4.0.', 'wideimg'),
 'blood.html': fig('cc-fake-blood-hand.jpg', 'Fake blood on a hand: thick enough to hold its shape, runny at the edges. Photo: Tatyanapopova, CC BY-SA 4.0, via Wikimedia Commons.', 'wideimg'),
 'faq.html': slot('Image to add', 'My own photo: a finished hit on a costume, before and after the take.'),
 'arrow-device.html': slot('Image to add', 'My own photo: a prop arrow with a soft tip next to a ruler (no base plate details).'),
 'arrow-digital.html': slot('Image to add', 'An openly licensed behind-the-scenes still of a green-screen or tracking-marker shoot.'),
}
PAGE_SLOTS.update({
 'preface.html': fig('hit-river.jpg', 'A rain jacket hit by the river: larger than life, and convincing.', 'wideimg'),
 'bullet-history.html': slot('Image to add', 'Public-domain still: the bandit firing at the camera in The Great Train Robbery (1903).'),
 'bullet-device.html': fig("wiki/multiple-blood-squib-demo", "Several hits fired through a jacket in one take: smoke first, then blood.", "wideimg", alt="A man in a dark blue jacket outdoors as several squibs fire through his jacket, with smoke and fake blood on his chest.", credit=own_credit("Multiple blood squib demonstration.gif"), video=True),
 'bullet-digital.html': slot('Image to add', 'My own frame pair: the same shot with a practical hit and with a digital one.'),
 'bullet-costume.html': fig('scrubs-before.jpg', 'Scrubs prepared for six hits, before the take.', 'wideimg'),
 'arrow-costume.html': slot('Image to add', 'My own photo: a costume with an arrow hit after the take (no rig details).'),
 'on-set.html': fig('ph-crew.jpg', 'Placeholder until I have my own: a film crew on set. Photo: Cecimercy Wanza, CC0.', 'wideimg'),
})
BMC_CARD = '<p>Did you find the handbook helpful? You can support it by buying me a coffee. Any amount helps. Thank you.</p><p style="text-align:center"><script type="text/javascript" src="https://cdnjs.buymeacoffee.com/1.0.0/button.prod.min.js" data-name="bmc-button" data-slug="samuraijon" data-color="#FFDD00" data-emoji="" data-font="Cookie" data-text="Buy me a coffee" data-outline-color="#000000" data-font-color="#000000" data-coffee-color="#ffffff"></script></p>'
CONTRIB = '<aside class="exbox"><span class="tlabel2">Contribute</span><p>Do you have something to add that would make the handbook even better? Whether you are an actor, director, stunt coordinator, AD, technician or just watch a lot of films, <a href="get-it-done.html#ask">get in touch</a>. I would be thrilled to hear from you.</p></aside>'
def chapter(fname, tl, intro, body, srcs, desc):
    f, g, did, n, t, s, ic = CH[fname]
    acc = GR[g][3]
    kick = "Handbook" if g == "pre" else f'{GR[g][1]} &middot; Chapter {n}'
    html = (dirbar(fname)
            + f'<section class="chap" style="--a:{acc}"><div class="w chgrid">'
            + f'<header class="chhead">{docmeta(fname)}<p class="chkick">{kick}</p><h1>{t}</h1><p class="chsub">{s}</p></header>'
            + f'<aside class="tlstack"><div class="tlcard"><span class="badge">TL;DR</span><ul>' + ''.join(f'<li>{x}</li>' for x in tl) + '</ul></div><div class="tlcard">' + BMC_CARD + '</div></aside>'
            + f'<div class="chtext prose"><div class="intro">{intro}</div>{PAGE_SLOTS.get(fname, "")}{body}'
            + CONTRIB + (sources(srcs) if srcs else '') + prevnext_ch(fname) + '</div></div></section>')
    page(fname, t if g == "pre" else f'{t} ({GR[g][1].split(",")[0]})', html, desc)

import random as _r
HIT_ORDER = list(range(1, 201)); _r.Random(160).shuffle(HIT_ORDER)
def hitmap(zones, color="#ff3b5c", start=1, h=125):
    """SVG overlay of numbered hit dots. zones: list of (x0, y0, x1, y1, cols, rows, skip_fn) in % of the image."""
    pts = []
    if zones and len(zones[0]) == 5:  # random: (x0, y0, x1, y1, n), seeded, with a minimum spacing
        import random
        rnd = random.Random(sum(int(z[0] * 7 + z[1] * 13 + z[4]) for z in zones))
        for x0, y0, x1, y1, n in zones:
            d = ((x1 - x0) * (y1 - y0) / n) ** .5 * .62
            got, tries = [], 0
            while len(got) < n and tries < 20000:
                tries += 1
                x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
                if all((x - a) ** 2 + (y - b) ** 2 >= d * d for a, b in got + pts):
                    got.append((x, y))
            pts += got
        zones = []
    for x0, y0, x1, y1, cols, rows in zones:
        for r in range(rows):
            for c in range(cols):
                x = x0 + (x1 - x0) * (c + .5) / cols + (((x1 - x0) / cols) * .25 if r % 2 else 0)
                y = y0 + (y1 - y0) * (r + .5) / rows
                if x <= x1:
                    pts.append((x, y))
    dots = ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.1"><title>Hit {HIT_ORDER[i - 1] if i <= len(HIT_ORDER) else i}</title></circle>' for i, (x, y) in enumerate(pts, start))
    return (f'<svg class="hitmap" viewBox="0 0 100 {h}" style="aspect-ratio:100/{h}" preserveAspectRatio="none" aria-hidden="true"><g fill="{color}" fill-opacity=".85" stroke="#fff" stroke-width=".35" stroke-opacity=".1">{dots}</g></svg>', len(pts))

TNF_TR_F = "https://assets.thenorthface.eu/images/t_img/c_pad,b_gen_fill,f_auto,h_1140,e_sharpen:60,w_912/dpr_2.0/v1774279771/NF0A87Y7BOM-HERO/Mens-Chakal-Trousers-TNF-Dusk-Blue-HERO.jpg"
TNF_TR_B = "https://assets.thenorthface.eu/images/t_img/c_pad,b_gen_fill,f_auto,h_1140,e_sharpen:60,w_912/dpr_2.0/v1774279765/NF0A87Y7BOM-ALT1/Mens-Chakal-Trousers-TNF-Dusk-Blue-ALT1.jpg"

def hitcards():
    """Swipeable cards of the four hit maps, one card per hit count."""
    sets = [("200 hits", 32, 64, 6, 5, 13, 12), ("160 hits", 25, 50, 5, 5, 10, 10)]
    cards = ""
    for label, half, back, sl, sr, tl, tr in sets:
        pf = hitmap([(32,25,46,120,half),(54,25,68,120,half),(23,34,27,86,sl),(73,34,77,86,sr)], h=131)
        pb = hitmap([(32,25,68,120,back),(23,34,27,86,sl),(73,34,77,86,sr)], h=131)
        tf = hitmap([(33,61,47,100,tl),(53,61,67,100,tr)])
        tb = hitmap([(33,55,47,100,tl),(53,55,67,100,tr)])
        trs = 'style="background:#fff;object-fit:contain;aspect-ratio:4/5"'
        cards += (f'<div class="hitcard" data-label="{label}"><div class="duo">'
                  f'<figure class="fig hitfig">{pf[0]}<img loading="lazy" src="img/parka-front.jpg" alt="The North Face long down parka, front" style="background:#fff"><figcaption>Parka, front: {pf[1]} hits. Image: The North Face.</figcaption></figure>'
                  f'<figure class="fig hitfig">{pb[0]}<img loading="lazy" src="img/parka-back.jpg" alt="The North Face long down parka, back" style="background:#fff"><figcaption>Parka, back: {pb[1]} hits. Image: The North Face.</figcaption></figure>'
                  f'<figure class="fig hitfig">{tf[0]}<img loading="lazy" src="{TNF_TR_F}" alt="The North Face Chakal trousers" {trs}><figcaption>Trousers, front: {tf[1]} hits. Image: The North Face.</figcaption></figure>'
                  f'<figure class="fig hitfig">{tb[0]}<img loading="lazy" src="{TNF_TR_B}" alt="The North Face Chakal trousers, back" {trs}><figcaption>Trousers, back: {tb[1]} hits. Image: The North Face.</figcaption></figure>'
                  '</div></div>')
    return ('<div class="hitcar"><div class="hittrack">' + cards + '</div></div>'
            '<div class="hitnav"><button class="btn hprev" type="button" aria-label="Previous">&lsaquo;</button>'
            f'<span id="hitlbl">{sets[0][0]}</span><button class="btn hnext" type="button" aria-label="Next">&rsaquo;</button></div>')

def docpage(fname, kicker, title, sub, side, body, did, desc, acc="#8e5cf0", version="1.0", img=None, pos="center"):
    """Same layout as a chapter: doc header, side panel, text column."""
    meta = (f'<dl class="docmeta"><div><dt>Document</dt><dd>{did}</dd></div><div><dt>Version</dt><dd>{version}</dd></div>'
            f'<div><dt>Last updated</dt><dd>{UPDATED}</dd></div><div><dt>Written by</dt><dd>{AUTHOR}</dd></div></dl>')
    if fname != "support.html": side = side + '<!--card-->' + BMC_CARD
    html = (hero(title, kicker, sub, img=img, accent=acc, pos=pos) + f'<section class="chap" style="--a:{acc}"><div class="w chgrid">'
            f'<header class="chhead">{meta}</header>'
            + (f'<aside class="tlcorner">{side}</aside>' if '<!--card-->' not in side else
               '<aside class="tlstack">' + ''.join(f'<div class="tlcard">{c}</div>' for c in side.split('<!--card-->')) + '</aside>')
            + f'<div class="chtext prose">{body}</div></div></section>')
    page(fname, title, html, desc)

def safetynote(t="This page explains how the effect works. It is not a build guide. Live charges are work for trained and certified technicians, following the rules where you film."):
    return f'<p class="safetynote"><b>Safety.</b> {t}</p>'

# ================================================================ HOME
NUTSHELL_WAYS = [
 ("Pyro", "#ff6f8f", "A small charge under the costume bursts a blood pack and tears the fabric."),
 ("Air", "#2bc0ad", "A short puff of compressed air pushes the blood out through a prepared hole."),
 ("Digital", "#6a7dff", "The blood is not there on the day. It is added afterwards."),
]
ways = ''.join(f'<li style="--a:{a}"><b>{t}</b><span>{d}</span></li>' for t, a, d in NUTSHELL_WAYS)

def hbgroup_block(gid):
    _, gn, gu, ga, ic = GR[gid]
    return (f'<div class="hbgroup" style="--a:{ga}"><h3><span class="q">{icon(ic, 22)}</span>'
            f'<a href="{gu}">{gn}</a></h3>{chapter_list(gid)}</div>')

HB_DIRECTORY = ('<div class="hbdir">'
   '<a class="prefcard" href="preface.html"><span class="badge">Start here</span><b>Preface</b>'
   '<em>Why this handbook exists: the costume as a canvas, and keeping the craft going.</em></a>'
   + hbgroup_block("bul") + hbgroup_block("arr")
   + f'<div class="hbgroup" id="shared" style="--a:#2bc0ad"><h3><span class="q">{icon("clap", 22)}</span>On set, blood and questions</h3>{chapter_list("sh")}</div>'
   '</div>')

KITS = [
 ("pneumatic-squib-kit.html", "Pneumatic Squib Kit", "#2bc0ad", "ph-tools.jpg",
  "Bullet hits pushed by air. Hooks onto any costume, fired from your phone."),
 ("retractable-blade-effects-kit.html", "Retractable Blade Effects Kit", "#ff6fae", "ph-knife.jpg",
  "A retractable knife and a base hit, so the stab bleeds on camera."),
 ("arrow-base-plate-kit.html", "Arrow Base Plate Kit", "#8e5cf0", "ph-arrows.jpg",
  "A base plate that holds a prop arrow on a costume, with a blood hit."),
]

def kcard(fname, t, a, im, d):
    return (f'<a class="ocard" href="{fname}" style="--a:{a}">'
            f'<span class="oimg"><img src="img/{im}" alt="" loading="lazy"><span class="tag">Collecting interest</span></span>'
            f'<span class="otx"><b>{t}</b><em>{d}</em><span class="kgo">Register interest &#8594;</span></span></a>')

kits_html = ''.join(kcard(*k) for k in KITS)

BMC_URL = 'https://buymeacoffee.com/samuraijon'  # set to the Buy Me a Coffee page once it exists
def bmc_btn():
    return (f'<a class="btn" href="{BMC_URL}">Buy me a coffee</a>' if BMC_URL else '<span class="btn off">Buy me a coffee (link coming soon)</span>')
home = (hero("Three ways to kill someone (in a movie)", "Behind the scenes",
   "A comprehensive guide to blood squibs, arrow hits, stabbings, and how the effects are made.",
   img="hit-river.jpg", pos="30% 40%", video_ok=True, full=True)
 + sec('<div class="nutshell"><div class="nstext"><p class="eyebrow">In a nutshell</p><h2>How do people get shot in movies?</h2>'
   '<p class="lead2">Every person shot in a movie is one of three things. Very simply, there is usually something hidden under the costume: '
   'either a small charge or a puff of air pushes out fake blood. Or the blood isn\'t there at all, and gets added afterwards. Either way, a film hit is larger than life: exaggerated on purpose so it reads in a split second and convinces, rather than copying a real wound.</p>'
   f'<ul class="ways">{ways}</ul></div>'
   + fig("four-hits-after.jpg", "Four hits, one take: a jacket just after the squibs went off.", "nsfig") + '</div>', id_="start")
 + sec('<div class="paths">'
   f'<a class="path" href="#handbook" style="--a:#8e5cf0"><span class="q">{icon("gear", 30)}</span><b>I want to nerd out</b><em>How is it made? Open the handbook: every chapter, from the history to the day of the shoot.</em><span class="kgo">See the chapters &#8595;</span></a>'
   f'<a class="path" href="get-it-done.html" style="--a:#FF8A3D"><span class="q">{icon("clap", 30)}</span><b>Help me get practical effects in my film</b><em>The options for your shoot: someone local, air, digital, or a question for me.</em><span class="kgo">Get it done &#8594;</span></a>'
   '</div>', "pathsec")
 + sec('<p class="eyebrow">The handbook</p><h2>Everything, chapter by chapter</h2>'
   '<p class="lead2">One page per chapter. Facts first, my opinions clearly marked, sources at the end of each page.</p>'
   + HB_DIRECTORY, "tint hbsec", id_="handbook")
 + sec('<div class="nutshell"><div class="nstext"><p class="eyebrow">160 squib challenge</p><h2>Help me break the 160 squib record</h2>'
   '<p class="lead2">The Guinness World Records title for the most squibs set off on one person stands at 157 of 160. I aim for 200 to top it, on one costume, filmed properly, with every hit counted.</p>'
   '<p>This handbook is free. It brings together what I have learnt over the years and the best of what is scattered across books and the internet. '
   'I am also the main contributor to several Wikipedia articles on the subject, including the one on bullet hit squibs. A coffee helps keep it going and goes towards the attempt.</p>'
   '<p class="ctarow"><a class="btn" href="support.html">Support the challenge</a></p></div>'
   + fig("scrubs-after.jpg", "Six hits so far. The goal: 200 on one costume.", "nsfig") + '</div>')
 + sec('<p class="eyebrow">Portfolio</p><h2>Selected work</h2>'
   '<p class="lead2">Pictures and videos from demos, tests, and films.</p>'
   + fig("wiki/multiple-blood-squib-demo", "Several hits fired through a jacket in one take: smoke first, then blood.", "wideimg", alt="A man in a dark blue jacket outdoors as several squibs fire through his jacket, with smoke and fake blood on his chest.", credit=own_credit("Multiple blood squib demonstration.gif"), video=True)
   + '<div class="duo">'
   + fig("wiki/blood-squib-demo.jpg", "Two hits on the chest. The pre-cut holes open cleanly.", "", alt="A person in a black jacket with two blood hits and smoke on the chest.", credit=own_credit("Blood squib demonstration.jpg"))
   + fig("four-hits-after.jpg", "Four hits, one take.")
   + '</div><div class="g3">'
   + fig("scrubs-after.jpg", "Six hits on scrubs.")
   + fig("hit-river.jpg", "A rain jacket hit by the river.")
   + fig("scrubs-before.jpg", "The same scrubs, before the hits.") + '</div>'
   '<p class="center ctarow"><a class="btn" href="portfolio.html">See the portfolio</a></p>', "tint")
 + sec('<p class="eyebrow">Kits</p><h2>Three kits. Is there enough interest?</h2>'
   '<p class="lead2">Off-the-shelf kits for small crews. Nothing is for sale yet: register your interest and I\'ll see if they\'re worth making.</p>'
   f'<div class="kgrid">{kits_html}</div>')
 + sec('<div class="nutshell"><div class="nstext"><p class="eyebrow">Your film</p><h2>Help me get practical effects in my film</h2>'
   '<p class="lead2">Tell me about the scene, the costume and the schedule, and I\'ll point you to the right route.</p>'
   '<p class="ctarow"><a class="btn" href="get-it-done.html">Get it done</a></p></div>'
   + fig("ph-crew.jpg", "Film crew on set. Photo: Cecimercy Wanza, CC0.", "nsfig") + '</div>', "tint"))
page("index.html", "Blood squibs behind the scenes", home, "Samurai Engineered Special Effects: a comprehensive guide to blood squibs, arrow hits, stabbings, and how the effects are made.", search=True)

# ================================================================ HANDBOOK DIRECTORY + GROUP PAGES
hbp = (hero("The handbook", "Handbook", "A reference for blood squibs, arrow hits and stabbings: how they are made, planned and shot.", accent="#8e5cf0")
 + sec('<p class="lead2">Start with the preface, or jump to the effect you are curious about. Each chapter is one page with the same layout: '
   'a TL;DR corner, an introduction, the detail, and sources at the end. My opinions are marked as opinion.</p>' + HB_DIRECTORY))
page("handbook.html", "The handbook", hbp, "The Squib Handbook: all chapters on bullet hits, arrow hits and stabbings, on-set safety, fake blood and questions.")

def group_page(gid, fname, title, lead, intro, img=None):
    _, gn, gu, ga, ic = GR[gid]
    body = (hero(title, "Handbook", lead, accent=ga, img=img, pos="center 40%")
      + sec(f'<div class="narrow">{intro}</div><h2 class="mt">Chapters</h2>{chapter_list(gid, "chlist big")}'
            '<h2 class="mt">Shared chapters</h2>' + chapter_list("sh", "chlist big")))
    page(fname, title, body, f"{title}: the chapters of the handbook.")

group_page("bul", "bullet.html", "Bullet hits",
  "Squibs, air rigs and digital blood: how a character gets shot on screen.",
  '<p class="lead2">A bullet hit is the moment a character is shot, made for the camera. A small device hidden under the costume bursts a blood pack '
  'and opens the fabric, or the blood is added in post. These four chapters cover where the effect came from, what the device is, '
  'the digital route, and how the costume is prepared. On-set safety, fake blood and questions are shared with the other effects.</p>',
  img="four-hits-after.jpg")
group_page("arr", "arrows.html", "Arrow hits and stabbings",
  "Prop arrows, retractable blades and prepared costumes.",
  '<p class="lead2">An arrow seems to land in a body, or a blade seems to go in. Both are staged: the weapon is a prop, the costume is prepared, '
  'and the camera sees one side for a moment. These chapters are shorter for now; I will expand them.</p>',
  img="ph-arrows.jpg")

# ================================================================ PREFACE
ROLES = [
 ("director", "Director", "<p>Decide early whether the hit will be practical, air or digital, because that choice drives the costume budget and the schedule. Plan the hits with stickers on the costume and agree the number, the order and the timing with the effects technician. "
  "The camera sees one side for a second or two, so design the shot around that. Expect one or two takes per costume set, and decide in advance what the second take is for.</p>"),
 ("producer", "Producer and funders", "<p>The cost drivers are the squibs, the technician's days, the duplicate costumes, a test day, insurance and permits, cleaning, and a contingency for cleanup work in post. The wardrobe is a small part. "
  "Schedule the hit with time for resets, ideally on private property. Managed properly, the risk is low and well understood. A practical hit can also be part of the film's marketing, since audiences and press respond to effects that were done for real.</p>"),
 ("ad", "First assistant director", "<p>The first AD runs the set and works with the technician on timing. Build the briefing into the call sheet, keep the area around the actor clear, and make sure everyone knows the cue and the stop signal. "
  "Allow five to ten minutes per reset, more indoors, and schedule the hit so that a delay does not push it into the last light of the day.</p>"),
 ("stunts", "Stunt coordinator", "<p>The reaction, the fall and the hits have to agree with each other. Keep back hits away from where the performer lands, check that pads for the fall do not cover hits, and rehearse the reaction in the rigged costume where possible. "
  "The extra weight of many hits changes how a costume moves and how a performer falls.</p>"),
 ("costume", "Costume department", "<p>Buy duplicates early, label each one by character, role and number, and keep a register linked to the shot list. Take reference photos before any garment is cut. "
  "After the take, photograph the aftermath for continuity, keep every costume until the edit is locked, and plan how bloodied costumes are stored, cleaned or disposed of. An aftermath costume avoids keeping the actor in cold blood for hours.</p>"),
 ("actor", "Actor", "<p>Ask for a walk-through and, if possible, a single test hit. Prepare the reaction rather than the moment of impact, keep your expression ready before \"action\", do not look down until every hit has gone, and keep your arms clear. "
  "Tell the technician about any health concerns in confidence. You can stop at any time.</p>"),
 ("camera", "Director of photography and camera", "<p>Backlight makes the spray visible, and a side key gives the tear volume. Shoot at a higher frame rate if the edit will slow it down, run several cameras on one take, and protect lenses that are within reach of the spray. "
  "Test the blood colour under the real lighting, because what reads in the workshop can disappear on set.</p>"),
 ("makeup", "Makeup", "<p>Blood on skin, hands and face has to match the blood in the hits in colour and thickness. Agree the blood mix with the effects technician and keep wounds consistent between takes and scenes.</p>"),
 ("post", "Editor, VFX and sound", "<p>Practical hits usually need only light cleanup, such as a visible bulge, a prepared hole or a hit that fired early. Removing something is easier than adding it. "
  "The on-set bang is replaced with gunshot, body-hit and fabric sounds. Multiple cameras on one take give the editor room to stretch the moment.</p>"),
 ("tech", "Effects technicians", "<p>Methods differ between technicians and countries, and this handbook describes how I work rather than the only way. If you do things differently, or disagree with something here, tell me and I will consider adding it.</p>"),
 ("audience", "Audiences and the curious", "<p>Nobody is hurt, and nothing is real except the fabric tearing. The effect exists to tell the story in a second. If you have ever paused a film to see how a hit was done, this handbook is for you.</p>"),
]
RD = {i: (t, b) for i, t, b in ROLES}
def RH(*ids):
    return ''.join(f'<div class="rolebox"><b>For the {RD[i][0].lower() if i not in ("tech","audience") else RD[i][0].lower()}</b>{RD[i][1]}</div>' for i in ids)

chapter("preface.html",
 ["I have been fascinated by film hits since I was a kid; I am an engineer, trained and certified in stage pyrotechnics.",
  "A film hit is larger than life: exaggerated to convince, not to be realistic.",
  "The costume is the canvas, the fake blood is the paint, and the actor and crew are the brush.",
  "Practical effects are making a comeback, and today's technology can make them work on budget and on time.",
  "This is a reference: insider and public knowledge in one place, plus my take, marked as opinion.",
  "It explains how the effect is made. It is not a build guide, and it shows the proper route: training and certification."],
 '<p class="big">As a kid I watched films from the 80s, 90s and early 2000s and kept asking the same question: how did they do that? '
 'A character gets shot, the clothing bursts open and blood runs down. No visual effects, just something real happening in front of the camera. '
 'I wanted to know how it worked, and I wanted to do it myself. What I learned is that a film hit is larger than life. It is exaggerated on purpose, to convince an audience in a fraction of a second, not to look like a real wound.</p>',
 '<p>Eventually I learnt how it is made, and that there is a proper way to do it. I trained as an engineer, got trained and certified in stage pyrotechnics, '
 'and have been building and wearing these effects for more than ten years. I have been both behind the camera and in front of it, '
 'wearing the costume when it goes off. This handbook is what I have learnt along the way.</p>'
 '<h2 id="canvas">The canvas, the paint and the brush</h2>'
 '<p>Costumes are often an afterthought in the planning of a death scene, yet the costume is the canvas that paints the demise of the character. '
 'The fake blood is the paint. The brush is the artist: the actor who performs the moment, and the crew who set everything up behind it. '
 'The three only work together. A perfect squib in the wrong garment reads badly; a beautiful costume with a hit that bulges gives the game away before it fires.</p>'
 '<p>That is why I care about the aesthetics as much as the engineering. The best hit is one nobody notices until it goes, and then nobody forgets.</p>'
 '<h2 id="why-now">Why now</h2>'
 '<p>Audiences can tell the difference between real fabric tearing and blood painted on afterwards. With so much AI-generated imagery around, '
 'there is a growing appetite for practical effects that actually happened on set. At the same time, the technology to make them '
 'simpler, safer and cheaper is finally here: 3D printing, small electronics, phones as controllers. Practical effects can fit the workflow of a modern production, '
 'on budget and on time, and be easy to use.</p>'
 + op('<p>I want to keep this craft going for the next decade or two, and I think the way to do that is to make it accessible: from indie productions to '
      'blockbusters, anyone with the right training, qualifications and equipment should be able to use it. The more people who understand it, the more it gets used.</p>',
      "Opinion: keeping the craft going")
 + '' + RH('tech','audience') + '<h2 id="what-it-is">What this handbook is, and what it is not</h2>'
 '<p>It is a reference. It brings together what insiders know and what is public, and adds my take, clearly marked as opinion. '
 'It covers bullet hits first, then arrow hits and stabbings, and shared chapters on the shoot, fake blood and common questions.</p>'
 '<p>It is not a set of instructions. Anything with a charge on a person needs training and certification, and if you are untrained, do not try it. '
 'What I hope is that seeing how it is made satisfies the curiosity, takes away the fear for actors who have never worn a squib, '
 'and shows the route to doing it properly: get trained, get certified, and work with people who know the craft. '
 'The chapter <a href="on-set.html#licence">On set and safety</a> explains where to start.</p>',
 [],
 "Preface to the Squib Handbook: why it exists, the costume as a canvas, and the route to doing it properly.")

# ================================================================ BULLET HITS 1: HISTORY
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

chapter("bullet-history.html",
 ["Film hits have always been larger than life: exaggerated to convince, not to be realistic.",
  "Small charges were used for bullet hits in war films from 1943, and blood-filled condoms from 1955.",
  "Late-1960s films made the bloody, slow-motion hit famous. The final shootout of The Wild Bunch alone used thousands of squibs.",
  "Digital blood came in waves, with flat 2D in the 2000s, 3D simulation in the 2010s and AI in the 2020s.",
  "Air-driven hits grew out of garden-sprayer experiments in the early 2000s and are still developing.",
  "Practical hits are becoming a selling point again, especially in independent film."],
 '<p>The bullet hit is almost as old as the action film. Each generation solved the same problem with the materials it had. '
 'First a small charge and a rubber pouch, then plastic packs and better electronics, then compressed air and software. This chapter tells that story briefly. Throughout it, the goal stayed the same: a hit that is larger than life, exaggerated so it convinces on screen, not a realistic wound.</p>',
 '<h2 id="practical-era">The practical era, 1940s to 1990s</h2>' + op('<p>Hong Kong action films of the 1980s and 1990s have a style of their own. Their hits often look like firecrackers: a flash of sparks, then a puff of smoke. Nobody is fooled into thinking it is real, and it does not need to be. It tells the audience in a frame that someone has been hit. I like a mix: no sparks, but a little smoke adds some of that cinematic magic, even though it is completely unreal.</p>', 'Opinion: the Hong Kong look') + ''
 + fig("https://upload.wikimedia.org/wikipedia/en/thumb/4/45/Bullet_hit_squib_Bataan_1943.png/330px-Bullet_hit_squib_Bataan_1943.png", "<i>Bataan</i> (1943): a squib puff on Thomas Mitchell's helmet, one of the earliest hits on an actor on screen.", "thumbfig", alt="Black-and-white film still from Bataan: Thomas Mitchell in a steel helmet, with a small squib puff on it.", credit="Film still, © rights holder; shown for commentary", href="https://en.wikipedia.org/wiki/File:Bullet_hit_squib_Bataan_1943.png")
 + '<p>The word squib is old and means a small firework. In film, small charges were used to show bullets striking in war films of the 1940s, '
 'and <i>Bataan</i> (1943) is often named as the first, although what it shows is a squib on a helmet, not a wound on the body (Prince 2003, p. 160). Two years later <i>Pride of the Marines</i> (1945) has a squib blow out a uniform with a bloody wound (p. 157). '
 'For decades the Production Code kept bullets entering bodies off screen: squibs struck walls, furniture, mirrors and windscreens, while hits on the body were rarely shown before 1967 (p. 153). In the Polish film <i>Pokolenie</i> (1955), a condom filled with fake blood was placed over the charge so that the hit bled. '
 'That trick stayed standard for decades, and a sealed pouch over a small charge is still the basis of the effect today.</p><div class="clear"></div>'
 '<p>The late 1960s made the bloody, slow-motion bullet hit famous. <i>Bonnie and Clyde</i> (1967) ends with a shootout that changed what audiences expected. '
 'The new rating system of 1968 made graphic hits possible, and Sam Peckinpah did not invent the exploding squib but made it normal (Prince 1998, p. xix). '
 'The final shootout of <i>The Wild Bunch</i> (1969) used more than 3,000 squibs over eleven days of shooting. '
 'From the 1970s to the 1990s squibs were standard equipment in action cinema, from <i>The Terminator</i> (1984) and <i>Goodfellas</i> (1990) to <i>The Matrix</i> (1999), '
 'and they spread to television and music videos. The effect is still used on a large scale: the makers of a pre-assembled hit told CBC they estimate about 130,000 squibs are fired in the film industry each year.</p>'
 + example('<p>The record for the most squibs fired on one person is held by Daugherty, who in 2005 set off 157 of 160 squibs rigged on his body. '
   '<a href="https://www.youtube.com/watch?v=KZIq77tfdNM">Video of the record attempt</a>.</p>', "A record")
 + op('<p>I would love to beat that record one day, but only if it can be done properly, with the planning, crew and safety it deserves.</p>', "Opinion: the record")
 + '<p>Patents go back further than you might think: a 1960 US patent (US2942246, Lombardi) covers firing squibs as bullet strikes, and a 1990 one (US4917372, Zeitlin) an actor\'s bullet-hit illusion. Over the following decades people patented improvements. Pre-assembled hits promised faster rigging, and later patents cover lead-free compositions and pneumatic designs. '
 'The patents are listed at the end of this chapter.</p>'
 + op('<p>The films I grew up with, from the 80s, 90s and early 2000s, are where this started for me. Costumes torn open from the inside and blood bursting out, all of it happening in front of the camera. '
      'Knowing how much preparation sits behind those few seconds only adds to my respect for the people who made them.</p>', "Opinion: where it started for me")
 + '' + example('<p>Older books are a reminder that the vocabulary has always been loose. Clark\'s 1966 manual on mechanical effects notes that bullet hits are often wrongly called squibs, and describes the backing plate as protecting the actor while focusing the force outwards. Corbould, quoted by Rickitt, calls keeping track of hits a logistical job in itself.</p>', "From the books") + '' + video('V12', 'The 160 squib challenge', 'A record attempt, done properly') + vids('V40', 'V14') + '' + example('<p>Before squibs, a hit was sold by the actor clutching the wound and falling, helped by editing and sound, and some early productions even used real gunfire. Cecil B. DeMille recalled a fatal accident in 1915 on <i>The Captive</i>, when a live round was fired by mistake. Later craft went the other way: for <i>The Wild Bunch</i> raw meat was added to exit wounds, and for <i>The Godfather</i> Dick Smith built more than a hundred tear-away wounds pulled off on invisible lines. Film School Rejects sums it up: squib hits are stylised rather than realistic, and they depend on costume and effects working closely together.</p>', "From the sources") + example('<p>The books fill in the names. Danny Lee rigged the hits for <i>Bonnie and Clyde</i> (Netzley 2000, p. 128; the book dates the film 1968, it is 1967), and its success fed into the 1968 ratings system (Prince 2003, p. 30). A. D. Flowers handled the squibs on <i>The Godfather</i> (Netzley, p. 86). Prince traces the slow-motion hit from 1967 onwards and follows it into John Woo\'s Hong Kong films (Prince 1998, pp. 17, 71, 230). The 3,000 squibs for <i>The Wild Bunch</i> come from Kendrick (2009); I have not yet checked the page myself.</p>', 'From the books') + example('<figure class="fig" style="max-width:380px"><img src="img/99-problems-2004.jpg" alt="Press still from the 99 Problems music video: spark hits on railings and a wall around Jay-Z." loading="lazy"><figcaption>Press still from <i>99 Problems</i> (Jay-Z, directed by Mark Romanek, 2004), as printed in the <i>New York Times</i> (Jeffrey Rotter, 9 May 2004, <a href="https://web.archive.org/web/20101012171630/http://www.markromanek.com/press/nytimesd.html">archived</a>). Quoted for analysis; rights remain with the rights holders.</figcaption></figure><p>My reading of the still: the finale is staged with practical bullet strikes. Three spark hits burst off the iron railings and the wall around him, at shoulder height to his left and low on both sides. No hit shows on his body: the jacket is intact and there is no blood. That matches Keazor (2008), who notes the absence of blood and the picturesque sparks of the strikes around Jay-Z. A scene where someone is shot to death can be sold mostly with strikes on the set around the actor, plus the actor\'s reaction, rather than body hits.</p>', 'Frame analysis') + '<h2 id="where-used">Where squibs are used</h2>' '<ul class="t"><li><b>Film and television.</b> The main use, covered throughout this handbook.</li><li><b>Music videos.</b> Madonna\'s <i>God Control</i> (2019) uses squibs in its nightclub massacre (<a href="https://variety.com/2019/music/news/madonna-god-control-video-massacre-1203254022"><i>Variety</i>, 26 June 2019</a>), and the director of Benjamin Earl Turner\'s <i>Headspace</i> (2023) describes blood hits and squibs (<a href="https://shots.net/news/view/how-abteen-bagheri-found-life-in-benjamin-earl-turners-headspace"><i>Shots</i>, 22 September 2023</a>). Green Day\'s <i>21 Guns</i> reportedly used squibs in the walls.</li><li><b>Theatre and stage.</b> Squibs are fired in front of a live audience, with stricter rules on distance and rehearsal (Inouye 2014, pp. 235–240; <a href="https://actorsequity.org/resources/producers/safe-and-sanitary/pyrotechnics">Actors\' Equity</a>). The EU category for these articles, T1 and T2, is literally theatrical pyrotechnics.</li><li><b>Live shows and theme parks.</b> Stunt shows use bullet strikes on set pieces. Open-air war re-enactment shows at Chinese film-studio parks, such as Hengdian, are said to use them on a large scale (not yet verified).</li><li><b>Training.</b> Medical, first-responder and active-shooter training use hidden blood hits, usually air or mechanical rather than pyro (<a href="https://www.healthysimulation.com/">HealthySimulation</a>; <a href="https://www.monstermakeupfx.com/active-shooter-safety-training">Monster Makeup FX</a>).</li></ul>' + '<ul class="t"><li><b>Hidden-camera and entertainment TV.</b> Staged pranks, where the target and the audience are not told in advance, have been done on television. They are run by a licensed crew in a controlled setting, with the risk worked out beforehand. Not something to try at home: squibs are licensed explosives, and firing one on someone who has not been briefed and protected is illegal and dangerous.</li></ul>' + '<h2 id="digital-era">The digital era, 2000s to today</h2>'
 '<p>In the 2000s CGI blood arrived as flat 2D sprays composited over the shot. It was cheap on the day and needed no licence, '
 'but it rarely followed the body or the light. In the 2010s blood simulated in 3D, in tools such as Houdini and Blender, came much closer to the real thing, '
 'at the cost of skilled work on every shot. In the 2020s AI tools began to generate hits, wounds and blood directly from footage. '
 'Many productions now mix methods, with a practical hit for the close-up and digital work on the wider and background shots.</p>'
 '<p>Air-driven hits are not new either. Hobbyists were pushing blood out with modified garden sprayers, and a pneumatic blood-hit patent by Warshaw has a 2006 priority date (US20080070476A1). Tolin designed his rig in 2007 and launched Squib FX in 2014 (NEXTpittsburgh, 6 October 2015). The tubing has to be hidden (Inouye 2014, p. 240), and one supplier caps air rigs at two or three simultaneous hits (HitFX). '
 'Commercial systems followed in the 2010s. Most are still bulky, tethered to tubes and gas, slow to reset, and hard to hide under thin clothing. '
 'They also lack the sharp initial burst of a charge, which is why they are rarely used for multiple hits on one person.</p>'
 + op('<p>To my eye, much of the 2D blood of the 2000s looks flat and pasted on, and it is easy to spot. 3D simulation is far better, but it still struggles with fast movement and with fabric. '
      'What I want to do is bring current technology to the practical side, so that air and pyro hits become easier, safer and cheaper over the next decade or two.</p>'
      '<p>From what I hear, practical hits are becoming a selling point again, particularly in independent film. Audiences notice the difference, and a production that did it for real has a story to tell in its marketing.</p>',
      "Opinion: where it goes next")
 + '<h2 id="patents">Patents</h2>'
 '<p>A selection of published patents that show how people have approached the problem. All are public records, and each entry links to the full record.</p>'
 f'<ul class="refs pats">{pat_items}</ul>'
 '<p class="sources"><b>Reviewed.</b> 13 December 2026.</p>',
 ["Bender, <a href='https://doi.org/10.3167/proj.2014.080202'><i>Blood Splats and Bodily Collapse</i></a>, Projections (2014)",
  "<a href='https://filmschoolrejects.com/how-squibs-work/'>Film School Rejects, A Brief, Bloody History of How Gunshot Squibs Work</a> (2023)",
  "<a href='https://web.archive.org/web/20120603131345/http://wyborcza.pl/1,75475,3197176.html'>Gazeta Wyborcza</a> (6 March 2006) on <i>A Generation</i> (1955) and the blood-filled condom",
  "Short and Badger (2013), The Chemistry behind Special Effects in Film and Television, <i>School Science Review</i>",
  "<a href='https://web.archive.org/web/20240818082132/https://www.guinnessworldrecords.com/world-records/most-explosives-(squibs)-on-an-individual'>Guinness World Records</a>, most squibs on an individual",
  "<a href='https://web.archive.org/web/20120603131345/http://wyborcza.pl/1,75475,3197176.html'>Gazeta Wyborcza</a> on <i>Pokolenie</i>",
  "<a href='https://www.tcm.com/articles/467447/pop-culture-101-the-wild-bunch'>TCM</a> on <i>The Wild Bunch</i>",
  "Rickitt, R. (2000). <i>Special Effects: The History and Technique</i>. Billboard Books, pp. 260–261, 312. ISBN <a href='https://openlibrary.org/isbn/9780823077335'>9780823077335</a>",
  "Prince, S. (2003). <i>Classical Film Violence</i>. Rutgers University Press, pp. 30, 153, 157, 160. ISBN <a href='https://openlibrary.org/isbn/9780813532806'>9780813532806</a>",
  "Prince, S. (1998). <i>Savage Cinema: Sam Peckinpah and the Rise of Ultraviolent Movies</i>. University of Texas Press, pp. xix, 17, 71, 230. ISBN <a href='https://openlibrary.org/isbn/9780292765825'>9780292765825</a>",
  "Netzley, P. D. (2000). <i>Encyclopedia of Movie Special Effects</i>. Oryx Press, pp. 86, 128. ISBN <a href='https://openlibrary.org/isbn/9781573561679'>9781573561679</a>",
  "Lambie, R. (2026). On digital bullet hits. <i>Film Stories</i>.",
  "<a href='https://www.cbc.ca/'>CBC</a>, Direct Hit pre-assembled squibs (130,000 squibs a year; cost of a ten-squib take)",
  "Kawin, B. F. (1992). <i>How Movies Work</i>. University of California Press, p. 358. ISBN <a href='https://openlibrary.org/isbn/9780520076969'>9780520076969</a>",
  "Kendrick, J. (2009). <i>Hollywood Bloodshed: Violence in 1980s American Cinema</i>. Southern Illinois University Press, p. 47 (page not yet verified). ISBN <a href='https://openlibrary.org/isbn/9780809328888'>9780809328888</a>",
  "Clark, F. P. (1966). <i>Special Effects in Motion Pictures: Some Methods for Producing Mechanical Special Effects</i>. SMPTE, p. 250. ISBN <a href='https://openlibrary.org/isbn/9780940690004'>9780940690004</a>",
  "Patent records via Google Patents",
  "<a href='http://www.postnukecomic.com/drespage/bodyhits.html'>Fan list of body hits in films</a>",
  "<a href='https://www.monstermakeupfx.com/active-shooter-safety-training'>Monster Makeup FX</a> on squibs in active-shooter training"],
 "The history of the bullet hit squib: 1940s war films, the slow-motion era, CGI blood, air rigs and AI.")

chapter("bullet-device.html",
 ["“Bullet hit” is the older name and “blood squib” is common now. Strictly, the squib is only the small charge.",
  "A hit is a stack of padding, a plate, the push (a charge or air) and a blood pack, under a prepared costume.",
  "Film hits are larger than life on purpose. They are meant to convince, not to be realistic.",
  "The craft lies in making the stack thin and flat, so nothing shows through the fabric.",
  "Pyro tears its own hole. Air needs the hole prepared in advance, but uses no explosive and needs no pyrotechnic licence."],
 '<p>A real bullet makes a small hole and often little visible blood. On screen that reads as nothing. A film hit is bigger. The fabric bursts, '
 'blood catches the light and a stream runs down. It is an exaggeration, and it is meant to be one. The audience reads it in a fraction of a second, '
 'almost subconsciously, and the story moves on.</p>',
 '<h2 id="names">Bullet hit, blood squib, squib</h2>'
 '<p><i>Bullet hit</i> is the earlier name for the effect and is still used. <i>Blood squib</i> has become more common. Strictly speaking, '
 'the squib is only the small electrically fired charge, but on set people use the word for the whole assembly. In this handbook the hit is the assembly '
 'and the squib is the charge. Squibs are also used without blood, for bullets striking walls, cars and ground, where a hole is drilled, filled and painted over so that the squib can blow it out.</p>'
 + op('<p>A costume torn open from the inside still fascinates me. It is close to performance art within the performance, with weeks of preparation for a moment that lasts a second or two and often only one take to get it right. '
      'So my advice to any production is to budget for at least one more take than you plan. There is more on that in <a href="bullet-costume.html#how-many">Costume prep and rigging</a>.</p>',
      "Opinion: budget an extra take")
 + '<h2 id="parts">The parts</h2>'
 + fig("G01_squib_layers.png", "What is under the costume: padding, the plate, the push and the blood pack. Illustration, not to scale.")
 + '<p>Every hit, pyro or air, is built as the same stack. From the body outwards there is padding, a plate, the push, the blood pack and the costume.</p>'
 '<ul class="t"><li><b>Padding.</b> Foam behind the plate, often in two densities, for comfort and protection. A padded or down jacket provides some of this already.</li>'
 '<li><b>The plate.</b> A small metal shield, usually with a dimple that seats the charge. It protects the wearer and directs the energy outwards.</li>'
 '<li><b>The push.</b> A squib, bought ready-made, or the outlet of an air line.</li>'
 '<li><b>The blood pack.</b> A sealed plastic pouch of fake blood. Condoms were the traditional choice, and flat pouches lie flatter. Gels, dust and other simulants are used too; see <a href="blood.html#simulants">Fake blood and other simulants</a>.</li>'
 '<li><b>The connection</b> back to the firing system, a thin cable or an air tube hidden in the costume.</li>'
 '<li><b>The costume,</b> weakened from the inside where the hit lands so that it opens on cue.</li></ul>'
 + '<div class="duo">'
 + fig("wiki/blood-pack-and-squib.jpg", "The parts: a 15&thinsp;g blood pack and a half-grain squib on a polycarbonate shield.", "", alt="A small plastic bag of fake blood beside a half-grain squib and a round metal shield, with a ruler.", credit=own_credit("Blood pack and bullet hit squib.jpg"))
 + fig("wiki/squib-assembly.jpg", "Assembled: about 25&thinsp;g of blood in a pouch, taped to the squib and shield.", "", alt="A squib assembly wrapped in black duct tape, with a blood pouch and a lead, beside a ruler.", credit=own_credit("Bullet hit squib assembly.jpg"))
 + '</div>'
 '<table><tr><th>Typical numbers</th><th></th></tr>'
 '<tr><td>Blood per hit</td><td>10 to 30 ml is common in my work, around 40 to 50 ml for a big hit with a long run. For comparison, the Direct Hit FX kit uses a 28 ml bag, with custom bags of 15 to 35 ml</td></tr>'
 '<tr><td>Size of a finished hit</td><td>Around 100 × 50 mm and traditionally 2 to 3 cm thick with padding. My own standard pyro assembly is about 100 × 50 × 25 mm and weighs about 50 g</td></tr>'
 '<tr><td>Weight</td><td>About 50 to 100 g each, so ten hits add about 1 kg and twenty add 1.5 to 2 kg</td></tr>'
 '<tr><td>Prep time</td><td>10 to 20 minutes per hit, plus the costume (CBC <i>Dragons\' Den</i>, 2015, which also quotes the makers\' pitch figures of about C$40 a squib or C$350 for ten). In my experience, a day to assemble the hits and another to set up the costumes</td></tr>'
 '<tr><td>Cost</td><td>About €20 to €60 per squib and around €150 per finished hit, including labour (prices quoted publicly online, not mine)</td></tr></table>'
 '<h2 id="thin">The challenge of thin and flat</h2>'
 '<p>The costume presses against the body and against everything fixed inside it. Any lump, hard edge or sudden step in thickness shows through the fabric, '
 'especially on thin or tight clothes, and the audience notices it before the hit fires. Every layer is therefore kept as thin and flat as possible, with soft edges that fade into the body, '
 'while still protecting the wearer and getting the blood out.</p>'
 + op('<p>This is the part I enjoy most. It is where engineering and art meet. Every millimetre counts, and the best hit is the one nobody sees until it goes.</p>')
 + '<h2 id="pyro">The pyro hit</h2>'
 '<p>The squib sits in the dimple of the plate, behind the blood pack. A short electrical pulse fires it. The plate sends the energy outwards, the pack bursts, '
 'the fabric opens at its weakened spot, and the blood sprays and then keeps running. Squibs are bought ready-made from licensed suppliers, and nobody on a set makes their own.</p>'
 '<p>Squibs come in standard sizes, rated in grains, and the rule is always the smallest that does the job. For a body hit under a jacket the common size is 1 grain. '
 'Thin costumes such as a cycling jersey can work with half a grain, and below that there is too little energy to push the blood out. '
 'For scale: a grain is about 65 mg, so the common sizes of half and one grain are about 33 and 65 mg. In the US a party popper may hold at most a quarter of a grain, about 16 mg (16 CFR 1507.11), and consumer firecrackers are capped at 50 mg (16 CFR 1500.17(a)(8)). '
 'In my experience half and one grain are the common sizes. Bigger, bloodier hits use more, with more padding and protection. The charge size, the blood volume and the fabric preparation are tuned together on a test costume.</p>'
 '<p>Where the squib sits against the pack changes the look. Behind the pack, it turns the blood into a mist. A long pack gives a burst followed by a stream, because only the part near the squib bursts and the rest runs out. '
 'Rickitt (2000, p. 261) puts it simply: a bag next to the squib gives a trickle, a bag directly over it gives a spurt. With the squib between the pack and the fabric, the blood shoots out in a concentrated jet. Once you know this, you can often tell from a film how its hits were built.</p>'
 + tip('<p>Filming below freezing? Store squibs above zero but never heat them, keep rigged costumes in a heated space, and brine the blood so the packs cannot freeze: about 10% salt by weight is good to roughly −6 °C. A frozen pack blocks the squib so the force cannot exit cleanly. More in <a href="on-set.html#day">On set</a>.</p>') + tip('<p>My rule of thumb: the blood volume follows the wound and how much the fabric soaks up. An entry wound reads best as a stream, an exit wound as a mist.</p>') + tip('<p>My own method: stand the pack vertically and align the squib with its bottom end. You get a burst first, then a stream as the rest of the pack empties down the costume.</p>') + tip('<p>If you want more run after the burst, make the pack longer rather than adding charge. The squib stays seated in its plate and pushes in one direction only.</p>')
 + op('<p>Online you will find many videos of people using firecrackers off-label, lit by hand or with an electric match. I have tried it myself for research and development, but only because I know the composition and the energy I am dealing with, and only on myself. I cannot recommend it to anyone else. It looks all right, and you can get 80 or 90% of the look of a real film squib for a fraction of the price, but a proper film squib is made, tested and classified for the job and behaves the same way every time. On a production, or on anyone else, use proper squibs.</p>',
      "Opinion: firecrackers")
 + video("V17", "Test day 1: a four-hit jacket", "Mannequin first, then me", "four-hits-after.jpg")
 + '<h2 id="air">The pneumatic hit</h2>'
 + fig("wiki/under-shirt-pyro.jpg", "Pyro hits, not air: a row of squibs taped under a shirt, with smoke rising after they fire.", "thumbfig", alt="A person lifts a shirt to show a row of squibs taped across the torso, with smoke around them.", credit=CREDIT_UNDER_SHIRT)
 + '<p>An air supply, such as a small CO<sub>2</sub> cartridge, a tank or a compressor, feeds a regulator that sets the pressure. A valve opens for a fraction of a second, and a thin tube '
 'carries the pulse under the costume to the hit, where it pushes the blood out. Air has far less energy than a charge. It cannot tear the costume, so the hole has to be '
 'cut in advance and disguised. With too little blood and too much air, the hit comes out as a fine mist instead of a spurt (Inouye 2014, p. 238). That is its weak spot, and it is covered in <a href="bullet-costume.html#tear">preparing the tear</a>.</p><div class="clear"></div>'
 + fig("G20_air_squib_principle.png", "How an air hit works: a pulse of air pushes the blood through a prepared hole. Diagram, not to scale.")
 + '<table><tr><th></th><th>Pyro</th><th>Air</th></tr><tr><td>Makes its own hole</td><td>Yes</td><td>No, the hole is prepared in advance</td></tr>'
 '<tr><td>Licence</td><td>Yes</td><td>No pyrotechnic licence</td></tr><tr><td>Costume afterwards</td><td>Torn, used once</td><td>May be reused for another take if it\'s e.g. a waterproof jacket</td></tr>'
 '<tr><td>Cost per hit</td><td>High</td><td>Low</td></tr><tr><td>The actor feels</td><td>A firm clap on the chest</td><td>Softer</td></tr>'
 '<tr><td>Freedom of movement</td><td>Self-contained in the costume</td><td>Usually tethered to tubes and gas</td></tr></table>'
 + op('<p>Air is the second-best option, and for many small productions it is the right one. It is safer, needs no licence and allows several takes in an afternoon. '
      'I still prefer pyro though, because nothing beats that visceral look of fabric tearing open and blood bursting through it with no edits. You\'ve also got more freedom to act as everything is light and self-contained, unlike pneumatics that are often tethered to tubes and gas canisters.</p>')
 + '' + '<h2 id="build-pyro">Building a pyro hit, step by step</h2>' + steps([('Plan the hit', 'Agree with the director where each hit goes, how big it should be and how much blood. Mark the spots on the costume with stickers.', 'Costume on a hanger or the actor, with stickers marking the hits.'), ('Cut the padding', 'Cut a foam pad slightly larger than the plate. It spreads the push over a wider area of the body.', 'Foam pads cut to size next to a plate.'), ('Prepare the plate', 'The plate sits between the pad and the squib and sends the blast outwards, away from the body. Check it is clean and undamaged.', 'The plate, front and back.'), ('Seat the squib', 'A certified, bought-in squib is seated in the plate and secured, with its leads led towards the waist.', 'Squib seated in the plate.'), ('Make the blood pack', 'Fill a thin plastic pack with blood, squeeze out the air and seal it. Check for leaks over a paper towel. Make packs no more than a few days to a few weeks ahead.', 'Filled and sealed packs lined up, with a ruler for size.'), ('Stack and tape', 'Lay the pack over the squib so the burst goes through it, and tape the stack together flat and smooth so nothing catches or bulges.', 'Finished assembly from the front and the side, showing how thin it is.'), ('Fit it in the costume', 'Spray-glue the front of the hit to the inside of the shell behind the weakened spot, then tape over its back onto the shell. The leads run under the costume to a connection point at the waist or back.', 'Assembly fitted inside the costume, lining open.'), ('Dress and check on camera', 'Dress the actor, close the lining and look through the camera. Nothing should show: no bulge, no edge, no lead.', 'Actor in costume, framed as the camera sees it.'), ('Checks by the technician', 'The licensed technician checks every hit and the firing system before anything is connected, then briefs the actor and crew.', 'Technician checking hits, with the actor briefed.'), ('Fire and record', 'After the take, photograph the aftermath front and back for continuity, then make the costume safe and bag it with its label.', 'Aftermath, front and back.')], 'Draft steps, to be checked against my own builds. Photos are still to come. This shows how a hit is put together, not how to make or fire a charge: the squib is a certified, commercially made article, and fitting and firing it is the job of a licensed technician.') + video('V01', 'Blood squibs 101', 'How a hit is built, step by step', 'thumb-how-made.jpg') + vids('V08', 'V30') + '<h2 id="build-air">Building an air hit, step by step</h2>' + steps([('Prepare the hole', 'Air does not tear fabric, so the hole is cut in advance from the inside and kept as small as the effect allows.', 'The prepared hole from inside and outside.'), ('Hide the hole', 'Cover the hole so it is invisible until the hit, for example with red tissue glued behind it, which bursts easily and reads as blood if it shows.', 'Hole covered with red tissue, seen from outside.'), ('Fit the air outlet', 'A flat air outlet sits behind the hole, taped or held in a pocket, with the tube led along a seam towards the back.', 'Outlet and tube fitted inside the costume.'), ('Add the blood', 'Fill a small pack or reservoir and place it so the air pushes the blood through the hole.', 'Blood pack in place over the outlet.'), ('Connect to the rig', 'The tube runs to the valves and the air supply, usually on a belt or vest under the costume, away from the hits.', 'Tubes leading to the rig under the costume.'), ('Test with water', 'Fire once with water on a test garment to check the spray and the timing before using blood.', 'Test with water, mid-burst.'), ('Reset', 'Clean the area, refill the blood, re-cover the hole and check the tube. On a suitable garment this takes minutes.', 'Reset in progress.')], 'Draft steps, to be checked against my own builds. Photos are still to come.') + video('V07', 'DIY compressed air squibs', 'Building a reusable air hit') + video('V22', 'Air squibs: 10 hits, reset in 5 minutes', 'Short') + ('<h2 id="problems">Common problems</h2>'
 '<table><tr><th>Problem</th><th>Usual cause</th><th>What helps</th></tr>'
 '<tr><td>A bulge shows through the costume</td><td>Stack too thick, hard edges, tight garment</td><td>Thinner, flatter stack with soft edges; a looser garment; check through the camera before the take</td></tr>'
 '<tr><td>Blood does not read on camera</td><td>Dark fabric, front light only, blood too thin or too dark</td><td>Backlight the spray, thicker or more opaque blood, test under the real lighting</td></tr>'
 '<tr><td>Mist where a stream was wanted, or the reverse</td><td>Squib and pack in the wrong order, pack too short</td><td>Change the stack order or pack length on the test garment, not the charge</td></tr>'
 '<tr><td>The fabric does not open, or opens too neatly</td><td>Fabric not weakened enough, or a plain cut</td><td>A denser, irregular perforation, tested on a hidden spot</td></tr>'
 '<tr><td>Resets take far longer than planned</td><td>Indoor clean-up, no prepared spare, blood on the set</td><td>Prepared spares, floor protection, a reset time agreed with the AD in advance</td></tr>'
 '<tr><td>Slippery floor after the take</td><td>Blood volume from several hits</td><td>Floor protection, towels ready, clean before anyone moves</td></tr>'
 '<tr><td>A hit does not fire</td><td>Many possible causes</td><td>Follow the misfire procedure; nobody approaches until the technician says so</td></tr>'
 '</table>') + '' + video('V04', 'Three ways to make a bullet hit, priced', 'Pyro, air and CGI side by side') + '' + example('<p>Squibs are not only for film. HealthySimulation describes their use in medical and military training, where hidden blood packs and pumps simulate heavy bleeding. Trainers prefer mechanically or pneumatically triggered hits that the role player can set off, because pyrotechnic squibs need a trained, licensed technician.</p>', "From the sources") + example('<p>Rickitt (2000, pp. 260–261) describes the classic kit: a metal plate backed with leather, the blood bag beside the squib for a trickle or over it for a spurt, battery-fired squibs, and nailboards that fire hits in a machine-gun rhythm by running a contact across a row of nails. Prop hits are drilled into plaster or wood, primed and disguised, and on one production 1,800 squibs were wired overnight for a single scene. Kawin (1992, p. 358) describes a gelatin-capsule squib inside the blood bag, a backing plate, fabric sanded thin, and a pre-squibbed duplicate costume.</p>', 'From the books') + '<h2 id="prop-vehicle">Prop and vehicle hits</h2>'
 + fig("wiki/stunt-car.jpg", "A stunt car with bullet holes along its side, cordoned off with caution tape.", "thumbfig", alt="A black classic stunt car with yellow caution tape and a row of bullet holes along its side.", credit=CREDIT_STUNT_CAR)
 + '<p>Bullet strikes on vehicles and props use the same idea without blood. A panel is drilled, filled and painted over, then the hit is blown out on cue. Here the staged holes run along the side of the car, behind the caution tape.</p><div class="clear"></div>'
 + '<h2 id="other">Other methods</h2>'
 '<p>Low-budget alternatives exist. A fishing line can pull a washer through a pre-cut hole. In my experience it lacks the initial burst and usually gives only a stream of blood. A pneumatic system built into a costume also needs a separate system for each setup. '
 'None of them has the initial burst of a squib. Pre-assembled hits, sold ready to fit, save time on set but leave less room to tune the effect.</p>'
 + op('<p>A pre-assembled hit fixes the blood volume, the pack shape and the squib position for you. That is fine for a background extra. For a hero hit I want to choose how much blood, whether it mists or jets, and how long it runs, and that means building it. In their CBC pitch, the makers of a pre-assembled hit claimed C$10,000 to C$60,000 in savings on a set (their figures, not mine). Even so, saving a few minutes per hit matters less than getting the take.</p>', 'Opinion: kits versus building')
 + '<a class="buyone" href="pneumatic-squib-kit.html"><span class="badge warm">Collecting interest</span><b>Rather buy one?</b><span>The Pneumatic Squib Kit, if enough people want one.</span></a>'
 + safetynote(),
 ["My craft notes and test logs. Costs and weights are working figures, not a quote.",
  "<a href='https://www.treffresno.org/wp-content/uploads/2019/11/Myths-and-misinformation-about-gunshot-wounds-may-adversely-affect-proper-treatment.pdf'>Hafertepen et al., World Journal of Surgery</a> on film wounds versus real gunshot wounds",
  "<a href='https://patents.google.com/patent/DE10164381B4'>DE10164381B4</a> (Köhler), low-signature pyrotechnic body",
  "<a href='http://directhitspfx.com/rapid-reload/'>Direct Hit FX, Rapid Reload</a> (glycerine for night scenes)",
  "<a href='https://www.bloodystuff.co.uk/hitfx'>HitFX</a> on dust and solid fills",
  "<a href='https://directhitfx.com/rapid-reload-bullet-hit-squib-kit/'>Direct Hit FX, Rapid Reload kit</a> (a pre-assembled hit)",
  "<a href='http://www.exposure.co.uk/eejit/blood/'>Exposure, Blood &amp; Bullets for No-Budget Movies</a> (air hits from garden sprayers)",
  "<a href='https://www.theblackandblue.com/2011/07/29/squib-splatter/'>The Black and Blue</a> on the limits of air hits",
  "<a href='https://patents.google.com/patent/US20080070476A1'>US20080070476A1</a> (Warshaw), pneumatic blood-hit effect",
  "<a href='https://www.healthysimulation.com/5840/theatrical-blood-effects-part-4-from-militarymoulage-com/'>HealthySimulation, Theatrical blood effects part 4</a> (squibs in training)"],
 "What a blood squib is: the parts of a bullet hit, why it has to be thin and flat, and how pyro and air hits differ.")


# ================================================================ BULLET HITS 3: DIGITAL
chapter("bullet-digital.html",
 ["2D: filmed or stock blood composited on top. Cheap and common, often flat.",
  "3D: blood simulated and lit to match. Close to real, slow and skilled, and fast movement is hard.",
  "AI tools now generate hits and blood; consistency and cost per shot are the catch.",
  "Hybrid is common: a practical hit on set, digital to add blood or remove a giveaway.",
  "Removing something in post is easier than adding it."],
 '<p>A digital hit adds the blood after the shoot. Sometimes that is exactly the right call: no licence, no duplicate costumes, no mess on location. '
 'What it misses is the physics: the fabric tearing, the spray catching a backlight, the actor actually jolting.</p>',
 '<h2 id="kinds">2D, 3D and AI</h2>'
 '<p><b>2D composite.</b> Libraries of filmed blood sprays layered over the shot. Fast and affordable, and the main digital technique of the 2000s. '
 'Unless an artist works on it, the blood does not follow the body or the light, so it often looks pasted on.</p>'
 '<p><b>3D simulation.</b> Blood simulated as a fluid and rendered to match the camera, in tools such as Blender or Houdini. Excellent when done well, '
 'but expensive per shot. It has to track the body, and someone being shot jerks and moves fast, which makes the tracking and the interaction with the fabric hard.</p>'
 '<p><b>AI.</b> Generative tools can add hits, wounds and torn fabric to footage. Quick to try; keeping every shot consistent is the hard part.</p>'
 + fig("G19_cgi_vs_practical.png", "Practical blood compared with two kinds of CGI blood.")
 + '<h2 id="hybrid">Hybrid hits, and how to spot them</h2>'
 '<p>Many films use squibs and then supplement them in the edit when the blood looks too modest: a bigger digital spray on top of the practical hit. '
 'The giveaways are easy to see once you look: the next shot shows fewer holes or less blood than the hit implied, or a composite that does not track with the body.</p>'
 '<p>Digital also works the other way round. Post can remove a hole that is visible before the hit, a bulge, or a cut in a costume prepared for an air hit. '
 'Some editors simply cut to the frame just before the burst, so the prepared hole is never seen whole.</p>'
 + op('<p>I love pausing a film and stepping through frame by frame to decode a hit: was the fabric pre-cut, can I see the squib\'s outline, how did it burst? '
      'My rule of thumb: it is always easier to remove something in post than to add it.</p>', "Opinion: decoding hits")
 + video('V20', 'Practical squibs vs CGI blood', 'Side by side') + RH('post') + '' + example('<p>On <i>No Time to Die</i> (2021), the effects team put bullet-hit decals on five stunt Aston Martin DB5s, because real hits on safety glass would endanger the drivers. ILM then tracked those decals and added digital glass fractures, with some shots using fully digital cars (<a href="https://beforesandafters.com/2022/01/19/you-wont-believe-the-incredible-visual-effects-work-that-went-into-the-bullet-hits-on-the-aston-martin-db5-in-no-time-to-die/">befores &amp; afters</a>).</p>', 'From a film') + example('<p><i>The Highwaymen</i> (2019) restages the Bonnie and Clyde ambush, and its hits are well done (<a href="https://www.youtube.com/watch?v=DJ0XhE2AduY">clip</a>). It is a blend: the hits on the clothes look practical, while some, such as those on the faces and the windscreen, look composited, and others appear enhanced with CGI. That is my reading from the footage.</p>', "From a film") + example('<p>Adobe describes how Java Post cleaned up <i>A Score to Settle</i>: squib bulges under Nicolas Cage\'s jacket caught the sunlight, so the editor painted a clean reference frame and let Content-Aware Fill in After Effects carry the fix across the shot (<a href="https://blog.adobe.com/en/publish/2019/04/03/java-post-adds-to-its-invisible-effects-toolbox-with-content-aware-fill-in-adobe-after-effects">Adobe Blog</a>). It is a good example of the light clean-up a practical hit sometimes needs.</p>', "From the sources") + example('<p>Ryan Lambie, writing in <i>Film Stories</i> (13 July 2026), sums up the trade-off: digital hits are safer and cheaper than squibs, but they often look unconvincing.</p>', 'From the press') + '<h2 id="when">When digital makes sense</h2>'
 '<ul class="t"><li>No budget or time for duplicate costumes.</li><li>Locations where no charge or mess is allowed.</li>'
 '<li>Many background hits nobody looks at closely.</li><li>Shots where the actor cannot safely wear a hit.</li></ul>'
 + op('<p>I\'m not anti-CGI. If digital gets you 80% of the story for 20% of the cost, that is a fair choice. But you lose the physics: how the fabric tears, how the blood ricochets off it, '
      'how the actor reacts, how the mist catches the light and the blood runs down. Audiences notice that, even if they cannot say why.</p>'
      '<p>And AI is not free. A convincing generated hit can cost a few hundred dollars in compute per scene (my estimate). We are getting close to the point where doing it for real is the cheaper option.</p>',
      "Opinion: practical versus digital")
 + video("V02", "What makes a hit look real", "Six variables, side by side"),
 ["My notes and frame-by-frame viewing; general industry practice. Cost estimates are mine.",
  "<a href='https://blog.adobe.com/en/publish/2019/04/03/java-post-adds-to-its-invisible-effects-toolbox-with-content-aware-fill-in-adobe-after-effects'>Adobe Blog</a> on removing visible prepared holes in post"],
 "Digital bullet hits: 2D composites, 3D blood simulation, AI, hybrid hits, and when digital makes sense.")

# ================================================================ BULLET HITS 4: COSTUME
COUNT_ROWS = [
 ("Bare minimum", "2", "One hero to act in and one rigged for a single take. Only for a simple shot with the blocking rehearsed."),
 ("Typical production", "5", "One hero, three rigged (first take, second take, and a spare that ideally stays unused) and one untouched backup."),
 ("Full set, big budget", "8", "Hero, test, rehearsal, three rigged, a distressed aftermath piece and an untouched backup. The rehearsal costume lets the actor do a full dress rehearsal. Only worth it for a complex setup."),
 ("My optimised set for budget", "3 and 1 returnable", "A hero, not modified, worn for the scenes before the hit. Two rigged. A new spare kept for return if unused. The test is done on a hidden spot of take 1 or 2 instead of a look-alike."),
 ("My optimised set for balance", "4 and 1 optional", "A hero, not modified, worn for all the scenes before the hit. Two rigged. A spare opened and weakened without hits, ready to become a third take. Test on an optional extra or a similar piece, or on the back of the stunt costumes."),
]
count_table = ('<table><tr><th>Option</th><th>Garments</th><th>What they are for</th></tr>'
               + ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in COUNT_ROWS) + '</table>')

chapter("bullet-costume.html",
 ["Jackets are the easiest garment to rig. They hide hits, swap quickly and support more squibs. They also keep the actor warm: the jacket still does its normal job before and after it becomes the canvas.",
  "One costume on screen is several in real life. Label each by character, role and duplicate number.",
  "For a main character, four new garments, plus an optional one for the test, is an efficient set.",
  "Even pyro needs the fabric weakened. Air needs the hole cut through and disguised.",
  "Spray-glue the whole front of the pack to the fabric so the blood goes out and not down the inside."],
 '<p>The costume is the canvas. Long before the shoot, the garments are chosen, bought in duplicate and quietly taken apart from the inside so they open on cue. '
 'A prepared garment feels different when you put it on. It is no longer clothing, it is part of the effect.</p>'
 '<p>The key step is weakening the fabric where each hit lands, so that it rips easily and in a predetermined shape when the hit goes off. Weaker fabric also means a smaller charge can do the job, which is safer for the actor. There are several ways to do it: cutting, sanding, grating or perforating, with a blade, a scoring tool or a laser. How it is done is covered in <a href="#tear">Preparing the tear</a>.</p>',
 '<h2 id="script">From script to wardrobe</h2>'
 '<p>It starts with the script. The writer and director decide who gets shot and when, and the costume designer chooses what the character wears for the story. '
 'Wardrobe and the effects team then source duplicates of that exact garment. Each duplicate is labelled inside, usually on the back label, with the character, '
 'its role (hero, stunt, test, backup) and its number. That label is linked to the shot list, the costume inventory and the call sheet, '
 'so everyone knows which garment goes into which shot.</p>'
 '<p>I keep the same register in a spreadsheet, with every duplicate, its label, its state (new, prepared, rigged, fired) and the take it was used for. '
 'Details matter on screen too. A female character in the same jacket gets the women\'s model, which fits differently and closes on the other side.</p>'
 + op('<p>As an actor I want a say in the costume. It is my canvas and I am the one painting it, so I want to feel right in it and want it to look right. '
      'If a jacket suits the scene, I will always suggest one.</p>', "Opinion: the actor and the costume")
 + '<h2 id="garments">Choosing the garment</h2>'
 '<p>Jackets are the easiest garment for hits. They hide the hits and the cabling, go on and off quickly between takes, and their stiffer fabric supports more squibs '
 'without bulging. A jacket can carry the whole system self-contained. Padded and down jackets add comfort behind each hit, and a jacket with a separate shell and inner layer, '
 'such as a three-in-one, lets you rig the outer shell while the inner jacket pads the actor.</p>'
 '<p>Colour matters. Dark garments need good lighting for the blood to read, although black works well in sunlight. White shows blood best, and in films it often signals that a character is about to be shot. Avoid red for blood hits, because the blood disappears into it. Red is fine for a dry hit such as a dust or debris puff. '
 'Avoid red. A waterproof shell keeps the blood on the outside, so with an air hit you can wipe it clean and go again, and a waterproofing spray on other fabrics makes the blood soak in more slowly and run further. '
 'Thin, tight garments such as cycling jerseys need the flattest possible hit and little blood, because the fabric soaks it up. There the aim is a burst and a mist rather than a run.</p>'
 '<p>Real brands read as real. For an independent film, incidental use of a branded garment is usually fine, while larger productions clear brands or remove logos in post. '
 'Clearance deserves more thought when the brand is a sponsor logo on a team kit and the scene is violent.</p>'
 + op('<p>Jackets are my first choice, as a technician and as an actor. Parkas and padded jackets are comfortable to wear for hours, give the hole depth and volume, and pad the hit. '
      'An expensive jacket adds shock value too. People always ask why anyone would blow up a North Face jacket, and that reaction is part of the effect. '
      'I use the brand because I wear it and know the products, not because I am sponsored, and it suits a certain kind of character.</p>'
      '<p>Cycling kit is my niche. I ride a lot, so I have plenty of kit to sacrifice, and I have worked on a few cycling productions. Ex-pro team kits can be bought in identical batches for around a fifth of the new price. '
      'They are tight and thin, which makes them the hardest garments to hide a hit under, and I enjoy that.</p>',
      "Opinion: jackets and cycling kit")
 + ''
 + op('<p>For the test, use a second-hand look-alike to save further. With luck you find the exact same garment. Known brands are common on second-hand marketplaces, and I often find several identical North Face jackets listed at once. Budget ski jackets from Decathlon, for example, sell for next to nothing on Vinted.</p>', 'Opinion: the test garment') + '<p>On camera, the costume carries the wound. The audience reads a hit from the hole, the frayed edges and the stain spreading round it, so the garment matters as much as the charge behind it.</p>' + '<h2 id="thin-fabric">Thin fabric</h2>'
 + fig("wiki/cyclist-jersey.jpg", "A cyclist ready for a stunt: three hits hidden under the jersey, fabric left intact.", "", alt="A cyclist in a blue jersey, black shorts and a helmet stands with his hands on his hips.", credit=own_credit("Actor portraying a road cyclist wearing a cycling jersey with bullet hit squibs beneath.jpg"))
 + '<p>Thin, tight fabric has nowhere to hide a hit. A cycling jersey shows every edge, so each pack has to sit flat and use little blood. The fabric is still weakened at each spot; an unused jersey can sometimes be salvaged if the tear stays small.</p>'
 + '<div class="duo">'
 + fig("wiki/cyclist-jersey-cropped.jpg", "Three hits under a cycling jersey. The packs show as faint bulges; each opening sits at the lower edge, where the blood should come out.", "", alt="Close-up of a blue cycling jersey with three faint horizontal bulges from hidden blood packs.", credit=own_credit("Actor portraying a road cyclist wearing a cycling jersey with bullet hit squibs beneath (cropped).jpg"))
 + fig("wiki/jersey-hidden-arrows.jpg", "Cycling jersey: 15&thinsp;g per hit. Arrows mark where they sit.", "", alt="A blue cycling jersey with six red arrows pointing to slight bulges from hidden packs.", credit=own_credit("Bullet hit squibs hidden beneath the wardrobe (cycling jersey, with arrows).jpg"))
 + '</div>'
 + '<h3 id="three-states">One costume, three states</h3>'
 + '<p>Scrubs show the three states of a rigged copy: clean, ready for the take, and after the hits.</p>'
 + '<div class="g3">'
 + fig("wiki/light-blue-scrubs.jpg", "(a) A matching clean set, never rigged. Stock photo; not necessarily the same garment.", "", alt="A person wearing a clean set of light-blue scrubs, arms at their sides.", credit=CREDIT_SCRUBS_STOCK)
 + fig("wiki/scrubs-hidden-arrows.jpg", "(b) A rigged copy, six hits of 15&thinsp;g; look for the slight bulges.", "", alt="Light-blue scrubs with six red arrows pointing to slight bulges from hidden packs.", credit=own_credit("Bullet hit squibs hidden beneath the wardrobe (scrubs, with arrows).jpg"))
 + fig("wiki/scrubs-after.jpg", "(c) The same copy after the take.", "", alt="A person in light-blue scrubs with six fresh blood hits and streaks of fake blood down the front.", credit=own_credit("Bullet hit squibs on wardrobe (scrubs, after).jpg"))
 + '</div>'
 + '<h2 id="how-many">How many costumes you need</h2>'
 '<p>A character who gets shot needs several copies of the same outfit, because a hit destroys the garment it fires through and the story still needs a clean version. The clean one is the hero costume: never damaged, worn for the scenes before the shooting, for close-ups and for reshoots. The copies that get rigged and destroyed are doubles, and crews name them by job. Distress doubles are made to be damaged with blood and bullet holes. Stunt doubles fit the stunt performer, often a size or two up to hide the rig. Photo doubles dress a stand-in for non-stunt shots. Prepared outfits already carry the damage from earlier scenes, so continuity holds after the shooting. Costume departments call the whole set multiples, and on set people simply say repeats (Cole and Burke 2005, pp. 152–153, 211–213; A24, 2017).</p>'

 + '<p>Every rigged garment is one take, because a pyro hit destroys the spot it fires through. A typical plan for a main character is three rigged duplicates for up to two takes plus a spare. '
 'The first take is the shot you must have. The second gives the actor and the camera more freedom. The third rigged garment is insurance and ideally stays unused. '
 'Add a hero costume for every other scene and an untouched backup in case of spilt coffee or a torn seam. The usual rule is to plan for one take, shoot two and keep the rest as insurance, '
 'because the value of each further take drops quickly.</p>'
 + count_table
 + fig("wiki/six-jackets.jpg", "Six matching jackets for one scene, colours aside: clean copy, rigged copies, spares.", "", alt="Six matching North Face down jackets hanging side by side in dark colours.", credit=own_credit("6x The North Face Mountain Light Gore-tex Triclimate Down Jacket.jpg"))
 + fig("G02_four_jackets.png", "The hero is not modified and is worn for the scenes before the hit. The spare is opened and weakened without hits, and becomes the third take if needed.")
 + example('<p><i>Costuming for Film</i> by Holly Cole and Kristin Burke (2005) is written from the costume side, and it calls these garments distress doubles. Their example is six copies of an outfit, with eight for safety. '
   'They advise at least two distressed doubles for retakes, a copy of each major stage of damage for possible reshoots, and duplicates for the stunt double whenever a stunt double does the destructive action. '
   'A prepared second stage, with fully defined holes, damage and blood, is worn for the action that follows the shooting. '
   'They warn that pinching pennies on multiples puts the production at risk, because a hold-up frays tempers, and that squib-happy effects crews and production glitches cause more takes than anyone planned. '
   'They also recommend thrift stores as a substitute for rental stock that will be destroyed.</p>'
   '<p>Methods differ between crews. In their description the hit is taped to the actor and the costume goes over it, and the fabric is sanded thin or scored in a crosshatch without cutting through. Natural fibres are preferred because synthetics can melt.</p>', "From a book")
 + op('<p>Much of this matches how I work, and the differences mostly come down to preference. I perforate rather than sand, because I find it easier to repeat from one hit to the next, but sanding works well too. The advice on natural fibres is a sensible starting point, and synthetic garments can also work once you have tested them and included them in the risk assessment.</p>'
      '<p>The thrift-store tip still holds, and today Vinted and other second-hand marketplaces make it easier still. With modern film squibs, actors often take the hits themselves, so a stunt double is not always needed.</p>'
      '<p>I especially like the point that costume can lift a low-budget film. It is one reason I choose expensive-looking jackets: they are believable on screen and add production value.</p>',
      "Opinion: comparing notes")
 + example('<p>More from <i>Costuming for Film</i> (Cole and Burke 2005), with page numbers:</p><ul class="t"><li>Stunts that need padding or rigging need duplicates in sizes that fit it (p. 152). Designer Madeline Kozlowski makes three copies per stunt phase: one for the actor, one a size up and one two sizes up, to cover padding and a double (p. 153).</li><li>Each take of a bullet hit needs a new costume or costume piece (p. 153).</li><li>For a character who is blown away (killed in a big shooting or blast), plan three to four copies: one for the day plus backups. Keep both the blown-away copy and a clean copy for reshoots, and return an unused stunt-double copy to the shop (p. 212).</li><li>Buy on terms that allow returns, which is especially useful for multiples (p. 232).</li><li>Unfired backups can become pre-damaged outfits for later scenes, but squib holes can look wrong and scored cuts too clean (p. 213).</li><li>Blood may not read on dark garments, so a lighter tone may be needed (p. 134).</li><li>The stunt double usually wears the hit; natural fibres are preferred because synthetics melt, and the fabric over the hit is sanded thin from the back (p. 178).</li></ul>', 'From the book, page by page')
 + tip('<p>Size up the rigged duplicates. One or two sizes larger hides the padding and the hits, and means a stunt double, who is often a different build from the actor, can wear them too. Buy from shops that take returns, so the spare you never fire comes back as money.</p>')
 + op('<p>Productions often return unused costumes to the shop to save money, which is reasonable for a garment nobody has worn. Returning one that has been worn on set, sometimes with the tags still attached, is another matter, and I do not agree with it.</p>', 'Opinion: returning costumes')
 + '<p>The squibs, not the garments, are the expensive part. A €400 jacket costs about as much as three squibs once labour and time are counted, and a set costs money by the minute, '
 'so an extra garment is cheap insurance. Productions destroy cars without anyone complaining, and a jacket is no different.</p>'
 '<table><tr><th>Worked example: one character, four hits, two takes</th><th></th></tr>'
 '<tr><td>Four garments (hero, two rigged, spare) at €400</td><td>€1,600</td></tr>'
 '<tr><td>Eight squibs at €60</td><td>€480</td></tr>'
 '<tr><td>Packs, tape, padding, blood</td><td>€80</td></tr>'
 '<tr><td>Prep, about 20 minutes per hit plus two hours per garment</td><td>about 9 hours</td></tr>'
 '<tr><td>Technician on the day</td><td>one day rate</td></tr></table>'
 '<p>With second-hand garments at €80 each, the garments drop to €320 and the squibs and the technician\'s time become most of the bill. The figures are my own estimates, not quotes.</p>'
 '<p>With many people being shot, the numbers grow quickly. Twenty people with five hits each, over three takes, means three hundred squibs. A more efficient approach is to do the same for everyone: the third garment, which is the spare, '
 'is cut open and weakened but has no hits, and a bank of finished hits is kept on set. If a third take is needed, the hits go into the prepared garments of the people who need it, which takes far less time than preparing a garment from scratch. '
 'Not everyone will need a third take, and those who do rarely need every hit again, because parts of the first two takes are usually usable. The production still pays for every hit that is built, fired or not, so the size of the bank is a budget decision.</p>'
 '<p>Duplicates force a trade-off between character deaths, takes (each one a costume copy) and hits per take. As one costume designer told <i>Variety</i> (5 March 2021), more back-ups for the effects means fewer resources for the costume department. Budget is always a trade-off between hits, takes and people. One character shot twenty times over three takes costs about as much as sixty characters shot once each. '
 'Decide which gives the scene the most impact before anything is bought. Extras with two to five hits usually need two or three garments each, one to act in and one or two rigged. '
 'Since the wardrobe is a small part of the cost, it is worth choosing garments the actors are happy to wear and that look good on camera.</p>'
 + op('<p>My optimised route gets eight garments down to four. The hero is not modified and is worn for all the scenes before the hit. Two costumes are rigged for the first two takes. The third, the spare, is opened and weakened in advance but gets no hits, because a fully prepared third costume usually goes unused. If a third take is needed, the hits go in quickly.</p><p>The spare can also replace the hero. With no clean backup, a damaged hero means acting in a rigged costume a little earlier, or wearing the spare, whose cuts can be removed in post if they show. If it is never used, it still looks perfect outside and would be disposed of anyway, so it makes a good present for the actor.</p>', 'Opinion: four instead of eight')
 + op('<p>On a tighter budget, you can leave the spare untouched instead of opening and weakening it in advance. If the first two takes are good, it goes back to the shop unworn and the production gets its money back. You are betting that a third take will not be needed. If it is, the spare is opened, weakened and rigged on set, which means a much longer reset.</p>', 'Opinion: on a tighter budget')
 + '' + video('V18', 'Test day 2: a 20-hit jacket', 'Many hits on one costume') + video('V19', 'Test day 3: a cycling jersey', 'Four to six hits on thin kit') + '<h2 id="placing">Planning and placing the hits</h2>'
 '<p>Plan the hits with the director before anything is built. Put stickers or dots on the costume where each hit goes, on the actor if possible, and decide whether it reads well or is too much. '
 'For one or two hits the upper chest reads best, because the shot can be framed tightly on the face and chest, or at half or full body. From about five to ten hits, '
 'the whole body becomes the canvas, including the arms and the back. Keep hits away from the face, seams, stitching and where the hood hangs, and space them so they look random and leave room for the blood to run.</p>'
 '<div class="g3">' + fig("G14a_hit_map_4.png", "Four hits.") + fig("G14b_hit_map_8_jersey.png", "Eight on a jersey.") + fig("G14c_hit_map_20.png", "Twenty.") + '</div>'
 '<p>Back hits usually come on top of the front hits, and you can get away with fewer of them. Around five is enough for a back-angle cut. '
 'With smart planning the back looks as shot up as the front: insert one shot of the back hits, then cut between front and back angles. The actor can fall onto back hits, but it is better to go down slowly onto the knees and cut there. '
 'Sleeves suit light wounds or when you run out of space. Avoid the lower abdomen.</p>'
 + example('<p><i>Homefront</i> (2013) has an impressive example of around twenty hits on one person, front and back, in a single shot (<a href="https://www.youtube.com/watch?v=-Kml5lgaHjM">clip 1</a>, <a href="https://www.youtube.com/watch?v=tP15ybJd3m0">clip 2</a>). From the making-of it looks as if there was only one take. The actor is still smiling and looking off camera at the crew when the hits go off a split second too early, and the final cut trims that moment. If you pause on the frames before the hits, you can see the costume bulging. It is still very impressive, and it shows what you are dealing with at that scale.</p>', "From a film")
 + op('<p>With that many hits, I would prepare for two takes and cap it there because a third take would not make financial sense. You still need four costumes: the hero, two rigged, and a last spare kept clean for normal acting in case the hero gets dirty. It depends on the scene and what it needs, so every case should be optimised on its own.</p>', "Opinion: a twenty-hit shot")
 + '<p>The more hits, the more technical it gets, with more to hide, more to connect and more weight. Twenty hits add 1.5 to 2 kg, and the costume moves less naturally. '
 'For a complex sequence, build a test garment, have the actor wear it, and fire it on the actor or on a dummy to check the sequence and the timing before the real duplicates are built.</p>'
 + op('<p>I start with one hit on each side of the chest and build out from there.</p>')
 + example('<p>In <a href="https://www.youtube.com/watch?v=SOMCkxP2Qk4">this behind-the-scenes video</a> the crew label each squib by size, half a grain or one grain, and test-fire behind the shirt at its bottom hem, where it will not be seen. '
 'Both are smart habits. The right size depends on the amount of blood and on the fabric, so labelling avoids mix-ups on the day.</p>')
 + '' + RH('stunts') + '' + '<h2 id="tear">Preparing the tear</h2>'
 '<p>Even with pyro, the fabric is weakened where each hit lands. It is perforated from the inside rather than cut open, so the outside still looks untouched. '
 'A plain cut opens into a neat cross, which looks fake. Small hand perforations in a cross, an X or a star give the tear a starting point, but on woven fabric the tear still tends to follow the weave into a cross shape. '
 'A dense, irregular perforation pattern, for example cut with a laser, tears into a ragged hole. Laser perforation does not suit every fabric, so test it first. Sanding and scoring are other ways of weakening the fabric.</p>'
 + fig("G04_tear_types.png", "Three ways to prepare a hole. A plain cut opens in a cross. Small hand perforations give a starting point but often still tear along the weave. A dense, irregular pattern tears into a ragged hole.")
 + tip('<p>Test the tear on a hidden area of the same garment first, such as the bottom hem at the back, beneath the hood, or the back if the back will not be seen. The same spots work for test-firing a hit on the take 1 or take 2 garment itself, before committing to the visible spots. If a back shot comes up later, frame it a little tighter so the tested spot stays out of frame. '
       'Thin fabrics such as jerseys still need perforating. Thick shells and down jackets need more weakening. Otherwise you need a bigger charge, which usually blows a large hole that looks nothing like a bullet hit, unless that is the aesthetic you are going for.</p>')
 + '<p>Air is the hard case. A pneumatic hit does not have the energy to tear fabric, so the hole is usually cut through completely, and a cut is hard to hide before the shot, '
 'especially with frayed edges. From a few metres away nobody sees it. In a close-up you will, and the cuts may need removing in post. '
 'Some editors cut in on the frame just before the burst, so the prepared hole is never seen whole.</p>'
 + op('<p>A waterproof shell, parka or down jacket can be used again if the holes are cut cleanly in advance: wipe it, reset the packs and go for another take. That is how I reuse my demonstration jackets. The catch is the one <i>Costuming for Film</i> warns about (Cole and Burke 2005, p. 213): scored holes can look implausibly clean. For a demo or a wide shot I accept that. For a hero close-up I would rather use a fresh garment and let pyro tear it.</p>', 'Opinion: reusing a jacket')
 + '<p>Spares are not always lost either. A thin fabric such as a cycling jersey normally still needs perforating, but with a slightly larger squib it can be left unweakened, and then an unused rigged jersey can be salvaged. Durable jackets can be reused across takes the same way as with air: the holes are cut fully open, loosely glued or taped shut, the hits replaced and the jacket wiped down between takes.</p>'
 + op('<p>Jackets are my favourite garment for hits. The insulation doubles as padding, a jacket suits a lot of scripts, it hides several hits and their connections, it looks polished on camera, and it is comfortable over a long shoot day. The main drawback is a longer reset between takes.</p>', 'Opinion: why jackets')
 + tip('<p>Glue red tissue paper behind a pre-cut hole. It is strong enough to hold the edges closed during the scene and weak enough to burst easily, and if any shows, it reads as blood. '
       'A thin, pre-frayed cotton pad behind the hole gives a frayed look.</p>')
 + op('<p>That is why I still think pyro gives the best result. The fabric is only perforated from inside, so nothing shows before the hit, and the shot rarely needs work in post. With air the hole is cut in advance, and if it shows in the frames before the hit, it has to be painted out in post, which is a shame.</p>')
 + '<h2 id="fixing">Fixing the hit inside</h2>'
 '<p>To reach the outer shell, the garment is opened from the inside, usually through the lining. Each hit is then fixed firmly to the inside of the outer shell so that it cannot shift or come loose. '
 'The front of the pack is coloured red so that the open hole reads as a wound, and the packs are made only days to a few weeks before the shoot, because water slowly permeates through plastic film and the packs lose volume and can stain.</p>'
 + tip('<p>Spray-glue the entire front of the pack to the fabric. Otherwise the blood can run down the inside of the costume instead of coming out, and nobody sees it. It has happened to me, and it happens often. Then tape over the back of the hit onto the shell. Use fabric tape rather than duct tape. I learnt this from another technician. Flexible surgical or sports tape bends with the fabric, whereas duct tape is stiff and its outline can show through the costume.</p>')
 + '<p>Without a padded garment, a foam pad behind each hit adds comfort. The cabling is then routed and tidied, and the costume is tried on. Stand, walk, check the fit and see whether anything shows. '
 'Rigged costumes are packed and transported securely, with the same care as the squibs inside them.</p>'
 + op('<p>A prepared jacket is a strange object. To the character it is an ordinary jacket that fits the scene. To the crew it is already damaged, cut open inside and weakened where every hit will land. It is a canvas waiting to be painted.</p>', "Opinion: the prepared jacket")
 + '' + '<h2 id="build-costume">Preparing a costume, step by step</h2>' + steps([('Buy and label', 'Buy every duplicate at once, wash them the same way, and label each with character, role and number.', 'Duplicates laid out with their labels.'), ('Photograph first', 'Photograph every garment inside and out before anything is cut, for continuity and returns.', 'Reference photos of an untouched garment.'), ('Mark the hits', 'Transfer the agreed positions from the test fitting to every rigged duplicate, inside and out.', 'Stickers on the outside, marks on the inside.', fig("wiki/step-mark-hits.jpg", "Mark each hit with a sticker, then hold a finished unit in place to check size and angle.", "stepfig", alt="A black jacket laid out with white stickers marking hit spots and a finished unit resting on the chest.", credit=own_credit("Step 1- marking out the bullet hit squib locations.jpg"))), ('Open the lining', 'Cut the lining open on the inside where the hits go, so you can reach them. The outer shell stays untouched.', 'Lining opened, shell intact.'), ('Weaken the fabric', 'Perforate the shell from the inside at each spot so it tears into a ragged hole. Test the method on a hidden area first.', 'Perforation pattern seen from inside.'), ('Test the tear', 'Fire a test hit at a hidden spot, such as the lower back hem or under the hood, and check how the fabric opens.', 'Test tear on a hidden spot.'), ('Align and tape', 'Line each unit up with the weakened spot on the inside of the shell, then tape it in place so it cannot move.', 'Unit lined up and taped inside the opened lining.', fig("wiki/step-align-tape.jpg", "Lining opened from inside; the unit is lined up with the weakened spot and taped.", "stepfig", alt="Inside an opened jacket lining, a taped squib unit is lined up against the outer fabric.", credit=own_credit("Step 4 - aligning and attaching the squib device.jpg"))), ('Check from outside', 'Close the lining and look at the costume from outside. The only sign should be a faint scored cross.', 'Faint scored cross on the outside of the costume.', fig("wiki/step-installed-chest.jpg", "From outside, the only sign is a faint scored cross.", "stepfig", alt="The outside of a black jacket worn by a man, with a faint scored cross on the left chest.", credit=own_credit("Bullet hit squib installed on the left chest of the costume.jpg"))), ('Protect the rest', 'Waterproof trousers and shoes, and prepare a spare pair, because blood ends up everywhere.', 'Trousers treated, spares ready.'), ('Bag and register', 'Bag each costume with its label and update the costume register and shot list.', 'Bagged costumes with labels.')], 'Draft steps, to be checked against my own builds.') + RH('costume') + '' + '' + example('<p>Costume designer Diana Haberstick, writing for ProductionHUB, describes hiding a sleeve hit on <i>Do No Harm</i>: a nearly invisible opening backed by a pocket, loose enough to hide the pack and snug enough to hold it in place. It took two takes. She stresses matching age and distress across duplicates, fittings for both the actor and the stunt double, and constant contact between costume, effects and makeup on blood type, amount and placement. Rental houses can charge up to ten times a garment\'s cost for loss and damage, so her team adds detergent to the blood and cleans straight away.</p>', "From the sources") + '<h2 id="fit">Fit, trousers and shoes</h2>' + tip('<p>For the firing-squad scene in <i>Valkyrie</i> (2008), the costumer added a rear zip to the uniform so the actor could put it on from the back, leaving the squibs in the front undisturbed (<a href="https://www.propbay.com/original/colonel-claus-von-stauffenberg-tom-cruise-firing-squad-uniform-valkyrie-2008-wardrobe-4670.html">Prop Bay listing</a>). Trim lining or filling behind each hit to cut bulk, and remember the weight changes how the actor moves.</p>') + tip('<p>A rigged costume is bulkier and heavier, so dress and move with care. For safety, change into it just before the shot, unless there is a practical reason to switch earlier.</p>') + ''
 '<p>Hits add volume. With one or two hits, the actor\'s normal size is fine. With ten or twenty, a size up can hang better, but those duplicates then cannot double as the backup, '
 'and longer sleeves can look odd. Some productions add a rear zip to stunt jackets so the actor can put them on without disturbing the hits. Tight garments such as jerseys must be the right size, or the wrinkles give it away.</p>'
 '<p>Think about the rest of the outfit too. Blood ends up on trousers and shoes. Have a spare pair of trousers, or treat them with a waterproofing spray so the blood runs off between takes.</p>'
 + op('<p>I usually stay in my normal size and fit everything in. A jacket is already bulky, so a slightly puffier look does not stand out.</p>', "Opinion: sizing")
 + '<h2 id="camera">Light and camera</h2>'
 '<p>Backlight makes the mist glow and outlines the burst. A soft key from the side gives the tear volume instead of a flat look. Test under the real lights, because blood that reads in the workshop can disappear on set. '
 'The hit itself lasts a second or two, so productions stretch it. Several cameras on one take, plus slow motion, can turn two or three seconds into ten or fifteen on screen. '
 'Cover it wide, mid, tight on the hit and on the face, and protect lenses within reach of the spray. The bang is replaced in post with gunshot, body-hit and fabric-tear sounds.</p>'
 + example('<p>Andrew Lane writes that squibs on people start with pre-production meetings with wardrobe and the producers. If the costume and lighting would hide rather than show the hits, he would rather cancel them (<i>Movie Stunts &amp; Special Effects</i>, 2015).</p>', "From a book")
 + video("V03", "Costume prep and selection", "Why a two-second shot needs several jackets", "scrubs-before.jpg")
 + '<h2 id="aftermath">Aftermath</h2>'
 + fig("wiki/ncis-shirt.jpg", "A worn shirt from an <i>NCIS</i> death scene: what a costume looks like after the hits.", "thumbfig", alt="A bloodied light-blue NCIS shirt on a hanger, with several torn bullet holes.", credit=CREDIT_NCIS)
 + fig("wiki/scrubs-after-washed.jpg", "After washing, the stains fade but the holes stay. That's why fired copies can't go back into continuity.", "thumbfig", alt="Washed light-blue scrubs on a hanger with six bullet holes and faint stains.", credit=own_credit("Bullet hit squibs on wardrobe (scrubs, after 2).jpg"))
 + '<p>Fired copies are kept as a record of what appeared on camera. The blood can be washed out, but the holes stay, so a fired copy cannot go back into continuity for a later scene. Photograph the damage before cleaning, and keep the pieces labelled with the take they came from.</p><div class="clear"></div>'
 + '<h2 id="jacket-gallery">Jacket: clean and rigged</h2>'
 + '<div class="g3">'
 + fig("wiki/clean-jacket.jpg", "(a) The clean jacket, used in every shot before the hits.", "", alt="A man wearing a clean black North Face triclimate jacket against a plain wall.", credit=own_credit("The North Face Mountain Light Triclimate Down Jacket.jpg"))
 + fig("wiki/jacket-hidden-arrow.jpg", "(b) First rigged copy: six hits of 25&thinsp;g, a modest bulge.", "", alt="A black padded jacket with six red arrows pointing to hidden squib bulges.", credit=own_credit("Bullet hit squibs on costume (jacket, with arrow).jpg"))
 + fig("wiki/blood-squib-demo.jpg", "(c) Second rigged copy firing two hits.", "", alt="A person in a black jacket with two blood hits and smoke on the chest.", credit=own_credit("Blood squib demonstration.jpg"))
 + '</div>'
 + safetynote(),
 ["My craft notes and shoots. Costume counts and costs are working figures.",
  "<a href='https://www.productionhub.com/blog/post/working-with-blood-on-costumes'>Haberstick, Working with blood on costumes</a>, ProductionHUB (2018)",
  "<a href='https://www.racked.com/2018/3/16/17072356/movie-and-tv-wardrobes-after'>Racked, The Afterlife of Movie Wardrobes</a> (2018)",
  "<a href='https://dontshootthecostumer.wordpress.com/2013/04/14/b-is-for/'>Don't Shoot the Costumer</a> on identical stunt pieces",
  "<a href='https://rogergeorge.com/products/bullet-hit-kit'>Roger George, The Hit Kit</a> and <a href='https://rogergeorge.com/products/wardrobe-stippler'>wardrobe stippler</a> for weakening fabric",
  "<a href='https://www.bbc.com/news/av/entertainment-arts-33705521'>BBC News, How to blow up a car (in the movies)</a>",
  "<a href='https://www.productionhub.com/blog/post/working-with-blood-on-costumes'>ProductionHUB, Working with blood on costumes</a> (lining and filling)",
  "<a href='https://sfxdepartment-berlin.de/effekte/effekte-einschuesse'>SFX Department Berlin, Einschüsse</a> (most costumes are single-use)",
  "<a href='http://www.dsfx.dk/services/bullethits/body-squibs'>DSFX, Body hits</a> (aftermath photos for continuity)",
  "<a href='https://www.youtube.com/watch?v=SOMCkxP2Qk4'>Street Kings: What are squibs?</a> (2008)",
  "Lane, A. (2015). <i>Movie Stunts &amp; Special Effects: A Comprehensive Guide to Planning and Execution</i>. Bloomsbury Academic, p. 302. ISBN <a href='https://openlibrary.org/isbn/9781623561765'>9781623561765</a>",
  "Cole, H. and Burke, K. (2005). <i>Costuming for Film: The Art and the Craft</i>. Silman-James Press, pp. 134, 152–153, 178, 207, 212–213, 232. ISBN <a href='https://openlibrary.org/isbn/9781879505803'>9781879505803</a>",
  "Gill, L. (2012). <i>Running the Show: The Essential Guide to Being a First Assistant Director</i>. Focal Press, p. 72. ISBN <a href='https://openlibrary.org/isbn/9780240821467'>9780240821467</a>",
  "<a href='https://www.youtube.com/watch?v=UtCR3g0CFEQ'>Video on holding pre-cut holes closed with tissue paper</a>",
  "<a href='https://www.youtube.com/watch?v=nihd3wO2SSY'>The Vetala, behind the scenes</a> (preparing a squibbed costume)",
  "<a href='https://dontshootthecostumer.wordpress.com/2013/04/14/b-is-for/'>Don't Shoot the Costumer, B is for…</a> (three copies is typical)",
  "<a href='https://www.youtube.com/watch?v=SOMCkxP2Qk4'>Behind the scenes: squibs labelled by grain size, tested at the bottom of the shirt</a>"],
 "Costume prep for bullet hits: choosing garments, how many duplicates, labelling, planning hits, preparing the tear and fixing the hit.")

# ================================================================ ARROWS AND BLADES
chapter("arrow-history.html",
 ["Arrow hits and knife stabs are as old as action cinema.",
  "The effect has always been a team effort: prop, costume and camera angle.",
  "Wire rigs and digital cleanup now give productions more options."],
 '<p>Arrows and blades were on screen long before the squib. Early films used a prop arrow tucked under the arm and a cut in the fabric, '
 'or a cut away from the actor at the right moment.</p>',
 '<h2 id="then-now">Then and now</h2>'
 '<p>The trick has always relied on three things: a safe prop, a prepared costume, and a shot that hides the join. The camera sees one side, for a few seconds, '
 'and the effect only has to work from there.</p>'
 '<p>Today the same three things still do the work. Wire-guided arrows, retractable blades, hidden plates and digital cleanup give productions more options than before, '
 'and blood can be part of the hit itself rather than added later.</p>'
 '<p class="small mut">This chapter will grow. I will add examples and the history of specific techniques.</p>',
 [], "The history of arrow hits and stabbings on screen.")

chapter("arrow-device.html",
 ["The arrow is a prop: blunt or soft tip, a shaft that bends, breaks or slides.",
  "It is fixed to a plate on the costume, or guided by a wire, so it stands in the shot.",
  "Knives retract, break away or are soft; swords are short or blunted, with the contact off camera.",
  "Blood for a stab is its own effect, often a small hit in the costume, or added in post."],
 '<p>An arrow seems to pass into a body, or a blade seems to go in. The camera sees one side and a few seconds, so the effect only has to read from that angle. This chapter covers the arrow hit first, then the knife and sword.</p>',
 '<h2 id="arrow">Arrow hits</h2>'
 '<h3 id="prop">The arrow</h3>'
 '<p>The arrow is a prop, not a weapon. The tip is blunt or soft, and the shaft is often built to bend, break or slide back, so it cannot push into the actor. '
 'Fletching and paint make it read on camera.</p>'
 '<h3 id="hit">The hit</h3>'
 '<p>The arrow is fixed so it stands in the shot, usually on a base plate hidden under the costume. A wire or other controlled rigging can guide an arrow in flight to its mark. '
 'Some costumes have a hole prepared where the arrow lands; others have none, and the arrow is hidden or added in post. '
 'Setups vary from one production to the next, and a stunt coordinator fixes the move.</p>'
 + fig("ph-arrows.jpg", "Placeholder image: arrows in a target. Photo: Jack Soley, CC BY-SA 4.0.", "wideimg")
 + '<a class="buyone" href="arrow-base-plate-kit.html"><span class="badge warm">Collecting interest</span><b>Arrow Base Plate Kit</b><span>A base plate for prop arrows, if enough people want one.</span></a>'
 '<h2 id="blades">Knives and swords</h2>'
 '<h3 id="knife">Knives</h3>'
 '<p>Retractable knives are common: the blade slides back into the handle as the actor presses, and a spring or a hand brings it out again. '
 'Breakaway blades are made in pieces that give way on contact. Soft blades, in rubber or foam, are used where contact is unavoidable.</p>'
 '<h3 id="sword">Swords</h3>'
 '<p>Swords are handled the same way: short or blunted, with the contact kept off camera and the move fixed by a stunt coordinator. '
 'A run-through needs two shots: the blade going in, and the blade coming out of the back.</p>'
 '<h3 id="blood">The blood</h3>'
 '<p>Blood for a stab is set up as its own effect, often a small hit in the costume where the blade lands, or added in post. '
 'The chapter <a href="blood.html">Fake blood</a> covers what it is made of.</p>'
 + '<a class="buyone" href="retractable-blade-effects-kit.html"><span class="badge warm">Collecting interest</span><b>Retractable Blade Effects Kit</b><span>A retractable knife with a base hit, if enough people want one.</span></a>'
 + safetynote("Arrows and blades are props for camera. Any arrow in flight near a person, and every blade move, is planned and rehearsed with a stunt coordinator, following the rules where you film."),
 [], "How arrow hits and knife or sword stabs work on film: prop arrows, base plates, retractable and breakaway blades.")

chapter("arrow-digital.html",
 ["The arrow can be added in post and tracked to the costume.",
  "Wide shots often stay practical; close shots often mix the two.",
  "A digital wound or blood can finish a practical stab."],
 '<p>Sometimes the arrow or the blade is added after the shoot. The practical part can be only the impact, or nothing at all.</p>',
 '<h2 id="how">How it is done</h2>'
 '<p>A digital arrow is tracked to the actor\'s costume: the shaft and the fletching are rendered and composited, and the actor reacts to a cue. '
 'For blades, post can add the wound and the blood, or remove a retracting blade that shows. Wide shots often stay practical; close shots often mix the two.</p>'
 + op('<p>The same rule as for bullet hits applies: removing something in post is easier than adding it. A real arrow on a plate and a little cleanup usually beats a fully digital arrow.</p>'),
 [], "Digital arrows and blades: tracking, compositing and hybrid shots.")

chapter("arrow-costume.html",
 ["A hole may be prepared where the arrow or blade lands, with backing so it does not tear further.",
  "The plate is hidden under the costume and fixed firmly.",
  "Costume, effects and stunt crews agree the placement before the day."],
 '<p>Both effects start at the costume, just like a bullet hit. Much of <a href="bullet-costume.html">Costume prep and rigging for bullet hits</a> applies here too: duplicates, labels and testing.</p>',
 '' + '<h2 id="build-arrow">Building an arrow hit, step by step</h2>' + steps([('Plan the arrow', 'Coming soon.', 'Coming soon.'), ('Prepare the costume', 'Coming soon.', 'Coming soon.'), ('Fit the base and blood', 'Coming soon.', 'Coming soon.'), ('Place the arrow', 'Coming soon.', 'Coming soon.'), ('Reset', 'Coming soon.', 'Coming soon.')], 'Coming soon.') + '' + '<h2 id="prep">Preparing the costume</h2>'
 '<p>A hole may be prepared where the arrow or the blade lands, and the fabric around it is backed so it does not tear further. The plate that holds an arrow is hidden under the costume and fixed firmly, '
 'so it cannot move when the arrow arrives. Where blood is a practical effect, it is planned as its own setup. Costume, effects and stunt crews agree the placement before the day.</p>'
 '<p class="small mut">This chapter will grow with photos from my arrow and knife tests.</p>',
 [], "Costume prep for arrow hits and stabbings.")

# ================================================================ SHARED: ON SET AND SAFETY
TIMELINE = [
 ("6 to 12 months out", "Bring in an effects technician. Start from the result the director wants and work backwards. Is it feasible, and what will it cost in squibs, costumes, time and crew?"),
 ("2 to 6 months out", "Approval and contracts. Risk assessment, the production's insurance checked for stunts and effects, location clearance, and the local authorities informed where required."),
 ("1 to 2 months out", "Wardrobe decided and bought. A test costume is built, fired and filmed, and the director approves the look."),
 ("1 to 4 weeks out", "A rehearsal for camera angles and timing if needed. The rigged costumes are built as late as possible, in case anything changes, but without rushing."),
 ("The day", "Briefing, rehearsal and blocking, checks, the take, continuity photos and the reset."),
]
tl_html = '<ol class="flow">' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in TIMELINE) + '</ol>'

chapter("on-set.html",
 ["Planning starts months ahead. Work backwards from the result you want.",
  "Every job starts with a risk assessment, and the actor can stop at any time.",
  "On the day there is a briefing, blocking and checks, and then a few seconds that everything has built up to.",
  "After “cut”, everyone stays put until the technician has checked every hit.",
  "In the EU, film squibs are theatrical pyrotechnics, usually category T2. Get certified where you work."],
 '<p>A good squib day is calm and predictable. The work that matters happens in the weeks before, with the plan, the paperwork and the tests. '
 'This chapter follows a hit from a year out to the seconds after “cut”. It then covers what is specific to bullet hits and to arrows and blades, and how to get certified.</p>',
 '<h2 id="plan">From a year out to the day</h2>'
 + tl_html
 + '<p>The production is responsible for the paperwork. That covers insurance, clearance to film at the location and any permits, as well as informing the local authorities where squibs are fired off private property. '
 'The technician supplies the risk assessment and their certification and checks that the production\'s insurance covers stunts and effects. '
 'Shooting on private property makes all of this considerably simpler. Hits can be scheduled at any point in the shoot, first, last or in the middle, but they need a realistic slot with time for resets.</p>'
 + example('<p>On one production we had ten hits per jacket and three takes. A test about two months before settled the charge size, the blood volume and mix, the firing sequence and the equipment, and the risk assessment was updated. '
           'A short rehearsal about a month before was mainly for the camera team to refine angles and timing. The hits were built and the jackets prepared a few weeks before. '
           'On the day we shot the scenes without hits in the morning, broke for lunch, then blocked the stunt and ran the safety checks again.</p>')
 + '' + RH('director','producer') + '' + example('<p>Canada\'s <i>Special Effect Pyrotechnics Manual</i> (Natural Resources Canada, 2014) gives a useful outside view. It describes a body hit as a charge set in a protective receptacle that directs the blast away from the performer, with the covering clothing cut or weakened. It asks for meetings with everyone involved, repeated whenever a change raises the risk, dry runs for timing, and a demonstration for inexperienced performers. If performers fire their own hits, it requires a two-step ignition. The pyrotechnician in charge has the final say and must stop an effect when a hazard develops, whatever the pressure from production, and every misfire goes in the logbook.</p>', "From a manual") + '' + ('<h2 id="day-sheet">A one-page squib day sheet</h2>'
 '<p>A short sheet for the AD and the producer, agreed with the effects technician. It covers who, what and when, not how the hits are fired.</p>'
 '<ul><li>Scenes, shots and the number of hits per costume, with the costume numbers from the register</li>'
 '<li>Who is responsible for the effect, and who can stop it</li>'
 '<li>Rigging time per costume, and the reset time agreed for a second and third take</li>'
 '<li>When the hit scenes are scheduled, with time to spare before the light goes</li>'
 '<li>Briefing time for cast and crew, and a demonstration for anyone new to it</li>'
 '<li>First aider, fire extinguisher and the nearest hospital</li>'
 '<li>Who may be near the actor during the take, and where everyone else stands</li>'
 '<li>Floor protection, towels and clean-up time after each take</li>'
 '<li>Costume aftermath photos and who keeps the used costumes</li></ul>'
 '<h3>A sample budget</h3>'
 '<p>Working figures for one character with four hits over two takes, to show the shape of a budget rather than a quote. They vary by country, supplier and scale.</p>'
 '<table><tr><th>Item</th><th>What it covers</th></tr>'
 '<tr><td>Effects technician</td><td>Prep days, test day and shoot day</td></tr>'
 '<tr><td>Hits</td><td>Every hit built, fired or not, plus a test</td></tr>'
 '<tr><td>Costumes</td><td>Hero, rigged duplicates, spare and a test look-alike</td></tr>'
 '<tr><td>Test day</td><td>Time, space and a camera to check the look</td></tr>'
 '<tr><td>Permits and insurance</td><td>Local notifications and the production&#39;s own cover</td></tr>'
 '<tr><td>Clean-up</td><td>Set protection, cleaning and costume disposal</td></tr>'
 '<tr><td>Post contingency</td><td>Small digital fixes such as a visible bulge</td></tr>'
 '<tr><td>Schedule contingency</td><td>Longer resets and a possible extra take</td></tr></table>') + ''
 + tip('<p>In any case, a third take always takes a bit longer because of the extra work. Let the AD know in advance how long it might take, so it can be planned around a lunch break or a set change.</p>') + '' + slot('Photo to come', 'Making-of shot: crew checking a rigged costume before a take.') + '<h2 id="risk">The risk assessment</h2>'
 '<p>Every job starts with one, at the proposal stage. You think through what could go wrong, reduce each risk, and check that what remains is acceptable. It typically covers the following.</p>'
 '<ul class="t two"><li>The smallest charge that does the job</li><li>Distance from the face, eyes and ears</li><li>Ear protection and padding</li><li>Hits fixed firmly in the costume</li>'
 '<li>Slippery floors, as twenty hits leave a few hundred millilitres of blood</li><li>The actor\'s health, comfort and consent</li><li>Crew and camera positions</li>'
 '<li>Misfires and the contingency plan</li><li>Storage and transport</li><li>Weather and location rules</li><li>Noise, neighbours and animals nearby</li><li>First aid and emergency contacts</li></ul>'
 '<p>The actor can stop at any time, so cast actors who are genuinely willing, and ask about relevant health conditions in confidence. For actors who have never worn a squib, a short session helps. '
 'Walk the group through the process and, with insurance in place, let them feel a single hit. Most of the nerves go once people know what to expect. Rules for minors are stricter and vary by country.</p>'
 '<p>I keep templates for the risk assessment, checklists and forms. If you are a filmmaker or technician and would like to see them, <a href="get-it-done.html#ask">ask</a>.</p>'
 + example('<p>What the safety documents ask for, in short:</p><ul class="t"><li>A walk-through or dry run with the squibs disconnected before the rigged costume goes on (<a href="https://www.iatse412.com/html/safety-articles/SftyBull16.pdf">Industry-Wide Safety Bulletin #16</a>, 1994; <a href="https://www.ontario.ca/document/safety-guidelines-live-performance-industry/pyrotechnic-special-effects">Ontario live performance guideline</a>, 2022).</li><li>Checks before the performance and a final check just before firing (NRCan, <i>Special Effect Pyrotechnics Manual</i>, 2014, pp. 21, 35).</li><li>Ear and eye protection. Ontario\'s film and TV guideline also says no child under 16 should be body-squibbed (<a href="https://www.ontario.ca/document/safety-guidelines-film-and-television-industry/guideline-no-7-explosives-andor">Ontario, Guideline No. 7</a>); this is guidance, not a legal ban. Hands and arms kept clear of the charges (Gill 2012, p. 72; Rickitt 2000, p. 261).</li><li>The manufacturer\'s minimum distance for bullet hits, with the exact figure agreed with the safety officer (Köhler instructions, 2017, p. 2).</li><li>No radio transmitters near electric squibs (Bulletin #16).</li><li>A two-step keyed firing control when performers fire their own hits: a key or arm switch first, then a separate fire button, so a single slip cannot set it off (NRCan, pp. 28, 31).</li><li>A plate, shield or other solid protection between the performer and the charge (<a href="https://actorsequity.org/resources/producers/safe-and-sanitary/pyrotechnics">Actors\' Equity</a>).</li></ul>', 'From the safety documents') + safetynote('These summaries are high level and not an official guide. Follow the current documents, the manufacturer\'s instructions and the authorities where you film.') + tip('<p>Write an injury and contingency plan before the day: who gives first aid, where the nearest emergency department is, who calls, who stops the shoot and how the set is cleared. Brief it with the rest of the safety talk.</p>') + op('<p>None of this is bureaucracy for its own sake. A dry run catches most problems before anything is live, and it costs ten minutes.</p>', 'Opinion: the dry run') + '' + efig('https://commons.wikimedia.org/wiki/Special:FilePath/Stunt_Pyrotechnics_Luc_Viatour.jpg?width=1200', 'A stunt with pyrotechnics on a large set.', 'Photo: Luc Viatour, <a href="https://commons.wikimedia.org/wiki/File:Stunt_Pyrotechnics_Luc_Viatour.jpg">CC BY-SA 3.0</a>') + '<h2 id="day">On the day</h2>'
 '<p>Everyone is briefed, and the hit happens at the time agreed. The actor rehearses in the clean costume. For the final blocking it helps to wear the rigged costume, with the system off, so they know how it feels and how the hits sit. Otherwise the actor changes into it as late as practical, and the hits are checked before and after. Once in it, they sit on a stool rather than lean back, and can cover it with a coat against coffee and rain.</p>'
 + '<div class="duo">'
 + fig("wiki/actor-checks-hit.jpg", "A last look before the take: the actor checks where a hit sits under the jacket.", "", alt="A woman in a black North Face jacket looks down and holds the front of the jacket at her chest.", credit=own_credit("An actor shows a bullet hit squib embedded in his jacket 2.jpg"))
 + fig("wiki/actor-shows-hit.jpg", "Inside the jacket: the packs taped behind the lining, with the outlines of others showing on the chest.", "", alt="An actor in a black jacket opens it to show a blood pack taped behind the lining, with more hit outlines on the chest.", credit=own_credit("An actor shows a bullet hit squib embedded in his jacket.jpg"))
 + '</div>'
 + tip('<p>Plans slip. If there is no time to change, the actor may end up acting in the rigged costume for half the day. It is not ideal, but it is workable: keep the system off, check the hits again before the shot, and keep the costume covered between setups.</p>')
 + tip('<p>Below freezing, keep the squibs above zero but never heat them. Rigged costumes belong in a heated space too. Outside, body heat helps keep the blood packs warm, but for reliability wear another coat over the rigged jacket until the shot. A few degrees below zero, dissolve enough salt in the blood to make a brine: about 10% salt by weight lowers the freezing point to roughly −6 °C, and about 20% to roughly −16 °C (the lowest possible is −21 °C at 23%). Test a sample in the freezer first. A frozen pack blocks the squib, and the force cannot exit cleanly, which is dangerous.</p>') + ''
 '<p>Rehearsals make the day faster, and good camera planning cuts the number of takes. Methods vary between technicians: as the CBC pitch put it, technicians around the world make their own type of hit.</p>'
 + tip('<p>Test the effects in advance and film the tests, because adjusting them on set is costly and dangerous (Gill 2012, pp. 70–72). Gill also warns that effects crews tend to overdo charges rather than risk a damp squib, so tests belong in a controlled space where nobody can get hurt (p. 71).</p>') + ''
 '<p>The blocking fixes where to stand, how far to lean back and how much to jerk. Two rules come with it. Do not look down until every hit has gone, and do not cover the hits with your arms, because those hits are what the production is paying for. '
 'Then cameras and angles are checked, makeup is finished, the system is switched on and checked, and when everyone is ready it is armed. '
 'Depending on the production, a crew member fires on a cue such as a line or a mark, the hits are programmed, or the actor fires them. With several people being shot, the hits can be synchronised. '
 'Months of planning come down to a few seconds.</p>'
 + op('<p>Most importantly, have fun. You do not get to do this every day. Whether I am behind the camera or in front of it, it is always a bit nerve-racking and exciting, and it takes a lot of concentration and focus.</p>', "Opinion: have fun")
 + '<p>A first take done exactly to plan can look a little choreographed. It is the take you must have. For the second, the brief can be much looser, and the actor can simply sell it.</p>'
 + op('<p>I will describe it from my own experience. You change from the clean hero jacket into the rigged one and can feel the blood packs pressing against your chest. People stand a little further away, '
      'and the set becomes tense, because there are only so many takes. You may wait an hour or two in it while others get ready. Some people even keep it on over lunch. I am not against that if it is unavoidable, for example with many actors already rigged, but it needs its own line in the risk assessment and everything must be switched off and disarmed. Practically it is a risk too, because a hit set off by accident costs a take, and an expensive costume with several hits on it. '
      'Avoid leaning on anything if there are hits on your back.</p>'
      '<p>Have your facial expression ready before "action", not after. The hits may come twenty or thirty seconds into the shot, and you need to be acting the whole time '
      'in a costume that may be two kilos heavier. When it goes, it feels like a light clap on the chest. It is not uncomfortable, but it is very physical. '
      'You react and go down, and only then do you glance down and see the costume ripped open as planned and the blood pouring out. That is when you know the take has worked.</p>'
      '<p>Before the shot I like to ask people whether they can spot the hits. If they cannot, the costume is well made.</p>',
      "Opinion: what it feels like to wear it")
 + '' + example('<p>First AD Liz Gill tells of a lead actor rigged with a row of chest hits before a lunch break. While he ate in the studio canteen, the effects coordinator demonstrated his firing panel to the director and set the hits off. '
   'The actor screamed, blood went everywhere and the canteen erupted. The same book advises asking for a demonstration in a safe, controlled area before the shoot day, '
   'and having the effects team at any stunt rehearsal that involves them (Gill, <i>Running the Show</i>).</p>', "From a production") + '' + tip('<p>Long days in a rigged costume are tiring. The hits add weight, and sitting or leaning can press on the packs. '
 'Give the actor a chair without arms where they can sit upright, and agree a simple way to call the technician at any time. '
 'Blood on skin and hair washes off with warm water and soap; tell the makeup team about any skin allergies in advance.</p>') + '' + RH('ad','actor','camera') + '' + vids('V21', 'V46') + '' + efig('https://commons.wikimedia.org/wiki/Special:FilePath/Blood_squib_demonstration.jpg?width=1200', 'Blood squibs firing through a jacket in a demonstration.', 'Photo: Jon, <a href="https://commons.wikimedia.org/wiki/File:Blood_squib_demonstration.jpg">CC BY-SA 4.0</a>') + '<h2 id="cut">After “cut”</h2>'
 '<p>Stay where you are. A thumbs up is fine, but wait for the technician to confirm that every planned hit has fired. Sometimes a costume fires in two sections, '
 'some hits for one shot and the rest for the next set-up. Then the costume department takes continuity photos, full body and close-ups, for matching takes and later scenes, and the footage from every camera is reviewed.</p>'
 '<p>If there is a second take, the used costume comes off and is laid flat so the blood stops running down it. If there is no room, hang it. '
 'The next rigged costume goes on and is connected and checked, and the floor is cleaned. A reset should take five to ten minutes, and outdoors the clean-up is much quicker. '
 'All costumes, fired and unfired, are kept until the edit is locked, because reshoots happen.</p>'
 + op('<p>If that was the last shot of the scene, I keep the bloodied costume on for as long as the schedule allows. The crew always wants to see it up close, and it makes for good group photos with the other performers who were hit.</p>',
      "Opinion: wear it with pride")
 + ''
 
 + op('<p>As an actor, I negotiate to keep the costumes, or to buy them from my fee. The fired ones are often thrown away anyway. To me they are art pieces. The clean ones I can still wear, and so can a spare that was opened but never fired. It will be less waterproof with the weakened spots, but it is still worth salvaging.</p>', 'Opinion: keeping the costumes') + '' + example('<p>Racked describes what happens to costumes after a shoot. Nothing is sold or given away until the edit and any reshoots are finished, and costly items are tracked as assets. Leftovers usually go to rental houses first, then to crew, then to charities and theatre programmes, or to auction. Duplicates are reused for repeated stunts or background roles, and squib-damaged pieces are sometimes repaired and donated. Independent productions are looser, and crews are sometimes allowed to keep what they want.</p>', "From the sources") + example('<p>Cole and Burke (2005, p. 178) describe the hit on a brass saucer, fired with a two-step button so it cannot go off by accident, and worn by the stunt double rather than the actor.</p>', 'From a book') + '' + slot('Photo to come', 'A big set during a shootout, from behind the camera.') + '<h2 id="misfire">If a hit does not fire</h2>'
 '<p>The actor stays still. The system is made safe first, and then the crew follows the set procedure. Often the cause is a connection or a weak signal, and the hit can be tried again once it has been checked. '
 'If it still does not fire, the hardware is inspected and the hit removed. Nobody approaches until the technician says so.</p>'
 + example('<p>Wait at least 10 minutes before approaching an electric misfire, and 30 for a fused one (NRCan 2014, p. 45). A fuse can smoulder and fire late, which is why the wait is longer. On a performer, the first step is to make the hit safe by disconnecting it from the firing system; only then is the performer helped clear and the hit removed. The pyrotechnician can abort any effect at any time (Ontario guideline).</p>', 'From the safety documents') + example('<p>Squib injuries are rare but documented. Stuntman Kevin Page wore about 200 squibs for <i>RoboCop</i> and was hurt by the last one (<i>Hollywood Reporter</i>, 14 July 2017). In 2004 a lawsuit alleged that a projectile from a squib hit Bruce Willis on the forehead (<i>Deseret News</i>, 25 November 2004). Lead is the quieter risk: the <i>Los Angeles Times</i> (Daniel Miller, 10 May 2016) reported on Monona Rossol\'s report, whose figures are hypothetical calculations rather than measurements: more than 20 times the OSHA limit in a 100 sq ft room and 572 times in one cubic metre for older lead-based squibs, cleared by good ventilation. De La Mare\'s D60 and D80 squibs now come in lead-free versions, in sizes from 1/8 to 2, and in 2026 the Academy honoured De La Mare, Köhler and Sterling for lead-free bullet-effect devices (<a href="https://variety.com/2026/film/awards/academy-scitech-awards-recipients-2026-1236666627"><i>Variety</i>, 18 February 2026</a>).</p>', 'Incidents') + '<h2 id="specific">Specific to each effect</h2>'
 '<p><b>Bullet hits.</b> Ear protection for the actor, hits kept away from the face, the smallest squib that works, and padding behind every hit. '
 'Older squibs used lead-based compositions, and some common types still do, although lead-free squibs are now widely available. Check what you are using, wash your hands after handling, and dispose of waste properly. '
 'Squibs are stored and transported according to the rules for pyrotechnics where you work.</p>'
 '<p><b>Arrow hits and stabbings.</b> The prop is checked before every take, the move is rehearsed and marked, and the distances and the camera line are fixed. '
 'Anything in flight, and any charge in the costume, is planned and supervised by qualified people.</p>'
 '<p><b>Weapons.</b> I focus on the engineered effects rather than on weapons. A gun firing can be synchronised with the hits, but usually the hits are filmed on their own, with the shooter out of shot, and the two are cut together. '
 'Prop firearms on set are the responsibility of a qualified armourer.</p>'
 '' + video('V39', 'How to become a licensed squib technician', 'EU route') + example('<p>SFX Department Berlin lists what a German job needs before any hit near people: official approval (working without it is a criminal offence), at least two weeks for the paperwork, written agreement from the location owner, fire alarms checked and switched off, breakaway versions of anything that could splinter, and remote camera heads where possible (<a href="https://sfxdepartment-berlin.de/en/effects-2/bullet-hits">SFX Department Berlin</a>).</p>', 'From a production company') + example('<p>In North America, local fire and police departments ask for the effects in advance. Los Angeles County Fire asks for the squib and spark products by model, the smoke, powders and lifters, the state licence numbers and class of the pyrotechnician in charge and the assistant, and charges a fee per permit (<a href="https://fire.lacounty.gov/wp-content/uploads/2025/03/SFX-Permit-Request.pdf">LA County SFX permit request</a>). Hamilton, Ontario, has a separate squib-only form for the film office and the police explosives unit: location, dates and times, the pyrotechnician\'s certificate, whether anything else such as black powder is used, paid-duty police and the planned number of resets (<a href="https://hamilton.ca/sites/default/files/2022-06/film-hps-edu-squibs-form.pdf">Hamilton squib form</a>). Other examples: <a href="https://santabarbaraca.gov/sites/default/files/documents/Fire/Film%20Permit%20Forms/Special%20Effects%20Permit%20Application.pdf">Santa Barbara</a>, <a href="https://www.mass.gov/doc/fp-027a-application-permit-for-special-effects/download">Massachusetts FP-027A</a>, <a href="https://www.calgary.ca/content/dam/www/programs-services/public-and-personal-safety/fire-safety/event-safety/pyrotechnics-special-effects-application-calgary-fire.pdf">Calgary</a>.</p>', 'From the authorities') + '<h2 id="licence">Licences and certification</h2>' + safetynote('This section is a high-level overview, not an official or legal guide. Rules change and differ by country and region, and nothing here is guaranteed to be correct or complete. Always check with the authorities where you work.') +
 '<p>The rules differ by country, and the EU, the UK and the US each have their own system, with further rules by state, province or city. The first step is to find out what is required where you work and to get certified for that. On a production, a locally licensed technician is not optional. In the EU, pyrotechnic articles for stage and film '
 'are classed T1 or T2, and other pyrotechnic articles P1 or P2. The film squibs made by De La Mare and Köhler are sold as T2, so you need the matching certification to buy and use them. '
 'Suppliers will ask for your licence before they sell. Getting certified can involve a course, an exam, supervised experience logged in a logbook, or a combination of these.</p>' + example('<p>T1 and T2 are product categories under EU Directive 2013/29/EU (art. 7), not licences; the licence comes from the national system. Germany requires a permit under §7 SprengG to buy. In the US, 27 CFR 555.11 lists squibs as explosives, and California adds its own special effects licence from the State Fire Marshal (IB 21-006). In the UK, assembling explosives for film effects needs no separate licence (SI 2014/1638).</p>', 'From the regulations') + example('<p>Some national routes, from official sources (December 2026):</p><ul class="t"><li><b>France.</b> The prefect issues a certificate of qualification at level 1 or 2 after approved training and an assessment. Level 1 also needs three shows with category 4, K4 or T2 articles in the past five years (<a href="https://www.legifrance.gouv.fr/jorf/article_jo/JORFARTI000022289517">Arrêté du 31 mai 2010, art. 30</a>). Training is in French.</li><li><b>Netherlands and Belgium.</b> A pyro-pass is needed to buy T1 and T2 articles. The rules apply from 1 October 2024, and Dutch sellers check the pass from 1 January 2025. It is valid in the Netherlands and Belgium, and also in Luxembourg once in force there. It is issued to a named responsible person holding a Hobéon vuurwerkdeskundige certificate (<a href="https://iplo.nl/thema/externe-veiligheid/vuurwerk-0/pyro-pass/">IPLO</a>). The Dutch exam is in Dutch and expects supervised practical work. Belgium is drafting its own rules: a licence from FOD Economie backed by an accredited certificate, with authorisations from other EU countries treated as equivalent.</li><li><b>Czechia.</b> The Czech Mining Authority (ČBÚ) issues a competence certificate for F4, T2 and P2 after training that ends in an exam. Applicants must be 18 or over and hold a maturita, with a clean record and medical fitness. The fee is CZK 1,000 (<a href="https://portal.gov.cz/sluzby-vs/S1636">portal.gov.cz</a>). Courses are in Czech or Slovak.</li></ul>', 'Training by country')
 + op('<p>Squib training is usually grouped with fireworks and larger stage pyrotechnics. I understand why: a squib is fired on a person, so the rules have to be strict. But we are talking about less than a gram of charge. A shorter route for people who only do squibs would be safer, because it would concentrate on what matters for this work, and a simpler approval process with one point of contact would help without lowering the standard.</p>'
      '<p>I do not think anyone designed it this way on purpose. Squibs fall under explosives law written for fireworks and blasting. The effect is gatekeeping all the same. A big production hires an effects company that spreads its licences, insurance and paperwork over many jobs. An independent filmmaker carries the same overhead for a handful of hits, and turns to air or CGI.</p>'
      '<p>That is a shame. Real squibs cost €50 to €60 each, and a few shots can cost a production thousands of euros. Squibs should be cheap as chips, and the bill should mostly be the technician\'s labour, not everyone\'s overheads and paperwork. The effect deserves to be within reach of every filmmaker.</p>',
      "Opinion: training and cost")
 + video("V23", "A squib day on set", "From the night before to wrap", "hit-river.jpg")
 + safetynote("This page describes how a shoot is run. It is not legal advice or a procedure to follow. Use your own risk assessment, your certification and the rules where you film."),
 ["My craft notes and shoots",
  "<a href='https://www.racked.com/2018/3/16/17072356/movie-and-tv-wardrobes-after'>Racked, The Afterlife of Movie Wardrobes</a> (2018)",
  "<a href='https://www.tvandfilmsupplies.co.uk/images//pdfs/JK%20All.pdf'>Josef Köhler squib instructions</a> (safe distances)",
  "<a href='https://lemaitreltd.com/safety-faqs/faqs/what-is-the-new-ce-directive-for-pyrotechnics-and-the-t1-and-t2-categories/'>Le Maitre on T1 and T2 categories</a>",
  "<a href='https://sterlingpyrotechnics.com/'>Sterling Pyrotechnics</a> (lead-free squibs)",
  "<a href='https://www.filmla.com/wp-content/uploads/2017/04/LAFD-FILM-SPFX-Permit-Request-2017.pdf'>LAFD special effects permit request</a> and <a href='https://www.toronto.ca/business-economy/industry-sector-support/film/plan-your-shoot/'>City of Toronto, Plan your shoot</a>",
  "<a href='https://www.hollywoodreporter.com/movies/movie-news/robocop-actors-x-rated-death-wasnt-gory-director-paul-verhoeven-1011525/'>The Hollywood Reporter</a> on <i>RoboCop</i>",
  "Gill, L. (2012). <i>Running the Show: The Essential Guide to Being a First Assistant Director</i>. Focal Press, p. 72. ISBN <a href='https://openlibrary.org/isbn/9780240821467'>9780240821467</a>",
  "Irving, D. K. and Rea, P. W. (2013). <i>Producing and Directing the Short Film and Video</i>. CRC Press, p. 132.",
  "Inouye, K. (2014). <i>The Theatrical Firearms Handbook</i>. Focal Press.",
  "Duerr, S. and Kirby, J. (2021). <i>Staging Shakespeare's Violence: My Cue to Fight</i>. Pen and Sword History, p. 276.",
  "<a href='https://natural-resources.canada.ca/sites/www.nrcan.gc.ca/files/mineralsmetals/pdf/mms-smm/expl-expl/pdf/Pyrotechnics_Manual-Edition3_e.pdf'>Natural Resources Canada (2014). <i>Special Effect Pyrotechnics Manual</i>, 3rd edition</a>, sections 4.7, 4.25, 5.6 and 5.16.",
  "Brouwer, A. and Wright, T. L. (1990). <i>Working in Hollywood</i>. Crown Publishers.",
  "<a href='https://eur-lex.europa.eu/eli/dir/2013/29'>Directive 2013/29/EU</a> on pyrotechnic articles (categories T1, T2, P1, P2)",
  "<a href='https://www.latimes.com/entertainment/envelope/cotown/la-et-ct-gun-smoke-lead-safety-20160510-snap-story.html'>LA Times</a> on lead in squibs"],
 "On set and safety for blood squibs, arrow hits and stabbings: planning, risk assessment, the day, misfires and licences.")


# ================================================================ SHARED: FAKE BLOOD
chapter("blood.html",
 ["Stage blood is mostly water, colouring and a thickener, with a little white pigment so it reads on dark clothes.",
  "Thin blood makes a fine spray. Thick blood runs slowly down the costume.",
  "10 to 30 ml per hit is common, up to about 40 ml.",
  "Light costumes show every drop. It stains, so plan the clean-up."],
 '<p>If the costume is the canvas, the blood is the paint. Thin and bright for a mist, thick and dark for a run, and a pack that lets it out at the right moment.</p>',
 '<h2 id="recipe">What it is made of</h2>'
 '<p>Stage blood usually starts with water and red food colouring, a touch of other colours for shade, a thickener, and a little white pigment so it reads dense on dark fabric. '
 'Thin, bright blood mists in backlight; thick, dark blood strings and looks heavy. Salt stops it freezing in the cold.</p>'
 '<div class="recipes"><div class="recipe" style="--a:#ff6f8f"><b>Thin squib blood</b><span>For a mist and a fast run</span><ul><li>250 ml water</li><li>2 to 3 tsp red food colouring</li><li>1 drop blue or green, to darken</li><li>A few drops of washing-up liquid, helps it flow and wash out</li></ul></div>'
 '<div class="recipe" style="--a:#e0345a"><b>Thick running blood</b><span>Heavier, strings and runs down</span><ul><li>200 ml water</li><li>100 ml glucose or corn syrup</li><li>Red food colouring to taste, 1 drop blue</li><li>A pinch of cocoa, or a tiny bit of white pigment, for an opaque look on dark fabric</li></ul></div></div>'
 '<p class="small mut">Test every batch on a scrap of the real costume, under the real light. Quantities are starting points. For cold shoots add salt, roughly 20 to 30% by weight. Sugar-based blood is sticky; plan for wipes.</p>'
 '<h2 id="simulants">Other simulants</h2>' + '<figure class="fig" style="max-width:400px"><a href="https://en.wikipedia.org/wiki/File:Bullet_hit_squib_Sara_1997.png"><img src="img/sara-1997-frames.jpg" alt="Six numbered frames from the film Sara (1997): the same down jacket before and during the shooting." loading="lazy"></a><figcaption>Frames from <i>Sara</i> (1997, directed by Maciej Ślesicki), quoted for analysis; rights remain with the film\'s rights holders. Hits through a down jacket throw out feathers rather than blood. <a href="https://en.wikipedia.org/wiki/File:Bullet_hit_squib_Sara_1997.png">Full image</a>.<small class="credit">Film still, © rights holder; shown for commentary</small></figcaption></figure>' + '' '<p>Blood is the usual payload, but not the only one. Gels and thicker blood give a slower, heavier run. Dust and powders give a dry puff, which one supplier offers as a fill for its hits (HitFX). On a down jacket, the hit itself throws out feathers, a look that has been used on screen for decades. Cotton wadding and pieces of meat have been added for a messier wound (Rickitt 2000, p. 261). Water stands in for blood at rehearsals.</p>' + op('<p>Each simulant changes the read of the hit. Blood says wound, dust says impact, feathers say the shot went through something soft. Pick the one that tells the story, and test it on the actual fabric.</p>', 'Opinion: choosing the payload') + '<h2 id="pack">The pack</h2>'
 '<p>The blood travels in a sealed pouch under the costume, prepared ahead of the shoot. A long pack gives a burst and then a run; a short one mostly a mist. '
 'Glue the whole front of the pack to the costume so the blood goes out, not down the inside: see <a href="bullet-costume.html#fixing">Fixing the hit inside</a>.</p>'
 '' + RH('makeup') + '' + video('V10', 'Fake blood for squibs', 'Short') + video('V43', 'Guess the ml', 'Short') + vids(('V27', VT['V27'], None, True)) + '<h2 id="show">Does it show?</h2>'
 '<p>Light colours show every drop. Dark fabrics need backlight or more opaque blood. Avoid red costumes for blood hits; red is fine for dry dust or debris hits. On waterproof shells, use it thicker. '
 'And plan the clean-up: it stains skin, base layers and floors.</p>'
 '<p>Film hits are not anatomically correct. A real bullet leaves a small entry hole and a large crater only where it exits, which film hits rarely copy (Rickitt 2000, p. 260).</p>' '<h2 id="wet">The aftermath look</h2>'
 '<p>For scenes after the shooting, a distressed duplicate of the costume can be prepared with detailed holes and painted blood, then given a high-gloss topcoat so it looks wet and fresh while being dry and clean to wear. '
 'I have tried acrylic paint and silicone-based products; results depend on the material, so test on a sample of the real costume first.</p>'
 + tip('<p>A clear, glossy coating brushed over dried painted blood keeps it looking wet under lights, and because it is dry it does not transfer to the set or other costumes. '
   'Rosco describes building the blood on nylon tulle with tinted CrystalGel and a clear topcoat, which also lets the patch be sewn on and moved during rehearsals. Wet CrystalGel looks lighter and pinker and dries darker, so test a swatch first.</p>') + fig("ph-blood.jpg", "Placeholder image: fake blood. Photo: U.S. Air Force, public domain.", "wideimg")
 + example('<p>Lab researchers build blood analogues too, for flow studies and bloodstain pattern analysis. Rubio and colleagues made one from a viscoelastic artificial plasma with soft microparticles standing in for red cells at a normal haematocrit (about 42 per cent). '
   'Real blood thins as it flows faster and stretches slightly before it breaks into drops, which is why a plain syrup mix can look wrong in slow motion.</p>', "From the sources")
 + video("V02", "What makes a hit look real", "Six variables, side by side"),
 ["My craft notes and tests",
  "Rubio, A., López, M., Rodrigues, T., Campo-Deaño, L. and Vega, E. J. (2022). <a href='https://pubs.rsc.org/en/content/articlehtml/2022/sm/d2sm00947a'>A particulate blood analogue based on artificial viscoelastic blood plasma and RBC-like microparticles</a>. <i>Soft Matter</i> 18, 7510-7523",
  "<a href='https://www.rosco.com/spectrum/index.php/2018/10/how-to-make-convincing-bloody-costumes-that-wont-stain-everything-else/'>Rosco Spectrum</a> on bloody costumes that will not stain"],
 "Fake blood for squibs and stabbings: recipes, thin and thick blood, packs, and how it reads on camera.")

# ================================================================ SHARED: QUESTIONS
QA = [
 ("The effect", "effect", [
  ("What is a blood squib, exactly?",
   "Strictly, the squib is only the small electrically fired charge. On set the word is used for the whole assembly: padding, a metal plate, the charge, a sealed pack of fake blood, and a costume weakened from the inside where the hit lands. When the charge fires, the plate sends the energy outwards, the pack bursts, the fabric tears open and the blood sprays and then runs. The older name for the effect is a bullet hit. See <a href=\"bullet-device.html\">The device</a>."),
  ("Why do movie hits look so much bigger than real gunshot wounds?",
   "Because a real hit is hard to read on screen. A bullet usually makes a small hole and, at first, little visible blood. A film hit is deliberately larger than life: the fabric bursts, the blood catches the light, and a stream runs down, so the audience understands in a fraction of a second that the character has been shot. It is not meant to be realistic; it is meant to be convincing and to carry the story."),
  ("What is the difference between pyro, air and digital hits?",
   "A pyro hit uses a small charge, which tears its own hole in the costume and gives the actor a physical jolt. An air hit uses a short pulse of compressed air; it needs no explosive and no pyrotechnic licence, but it cannot tear fabric, so the hole has to be cut in advance and disguised. A digital hit adds the blood, and sometimes the hole, in post. Many productions combine them: a practical hit for the close-up and digital help for the rest. See <a href=\"bullet-device.html#air\">the pneumatic hit</a> and <a href=\"bullet-digital.html\">Digital hits</a>."),
  ("Why not simply use CGI?",
   "Sometimes you should. If digital blood gets you most of the effect for a fraction of the cost, it is a fair choice, especially for background hits, difficult locations or when there is no budget for duplicate costumes. What it struggles with is the physics: fabric tearing, blood ricocheting off it, mist catching a backlight, the actor genuinely reacting. In my opinion, practical on the close-ups and digital on the rest is usually the best balance."),
 ]),
 ("Safety and comfort", "safety", [
  ("Does it hurt?",
   "It should not. With the right charge, a plate and enough padding, it feels like a light clap on the chest: you feel it, but it is not painful. Stories of squibs hurting mostly come from older practice or from hits built without enough protection. A technician who builds hits that hurt should not be hired in the first place, which is why experience matters."),
  ("Is it dangerous?",
   "Done properly, the risk is low and well understood: the smallest charge that does the job, a plate and padding, hits kept away from the face, ear protection, a risk assessment and the same procedure every take. Done badly, it can injure someone. The less obvious hazards matter too: a floor covered in a few hundred millilitres of blood is slippery, and lead-based initiators need careful handling and disposal. See <a href=\"on-set.html\">On set and safety</a>."),
  ("What happens if a hit does not fire?",
   "The actor stays still and waits. The system is made safe before anyone approaches. Often the cause is a connection or a weak signal and the hit can be tried again once it has been checked; if it still does not fire, the hardware is inspected and the hit is removed. Nobody approaches until the technician says so. Every plan includes this contingency in advance."),
 ]),
 ("For actors", "actors", [
  ("Does the actor know when it goes?",
   "Yes, always. The cue is agreed and rehearsed in the blocking: a line, a mark, a count, or the actor fires it themselves. Surprising an actor is never part of it. What the actor should prepare is the performance: the facial expression ready before \"action\", and the reaction already rehearsed, because the hits may come twenty or thirty seconds into the shot."),
  ("What does it feel like to wear a rigged costume?",
   "Heavier and stiffer than the normal one: twenty hits can add 1.5 to 2 kg, and you can feel the packs pressing against your chest. You may wear it for an hour or two while others get ready, so you avoid leaning on anything if there are hits on your back. I describe it in detail in <a href=\"on-set.html#day\">On the day</a>."),
  ("I have never worn a squib. How do I prepare?",
   "Ask for a walk-through before the shoot day: how the hits are built, how they feel, the order they fire in, and what you should and should not do. With the right insurance in place, a short session to feel a single hit takes away most of the nerves. During the take, two rules: do not look down until every hit has gone, and do not cover the hits with your arms. You can always say stop."),
 ]),
 ("Planning and cost", "cost", [
  ("How far ahead should I plan?",
   "For a production of any size, start talking to an effects technician six to twelve months out. Work backwards from the result you want, then fit it to budget and schedule. Paperwork, insurance and location clearance follow; the wardrobe is bought one to two months out, the test costume is fired and approved, and the rigged costumes are built a week or two before the shoot. See <a href=\"on-set.html#plan\">From a year out to the day</a>."),
  ("What does it cost?",
   "Going by prices quoted publicly online (these are not my prices), film squibs cost roughly €20 to €60 each, and a finished hit around €150, give or take, including labour. The materials are the smaller part: labour, testing, duplicate costumes, paperwork, insurance and a certified technician make up the rest. A scene with a few shots typically costs a production from the low to the high thousands of euros. That cost is the main reason many productions turn to air or digital."),
  ("How many takes should I plan for?",
   "Plan for one take, shoot two, and treat the rest as insurance. The first take is the shot you must have; the second gives the actor and camera more freedom. The value of each further take drops quickly. My advice is to budget for at least one more take than you plan, because every take needs a freshly rigged costume."),
  ("How long does it take to rig?",
   "Roughly 10 to 20 minutes per hit, plus opening the costume, preparing the fabric and testing. A ten-hit costume is a good part of a day's work. The reset between takes, swapping into the next rigged costume and cleaning up, should take five to ten minutes."),
 ]),
 ("Costumes and blood", "costumes", [
  ("How many costumes do I need?",
   "At the bare minimum two: one to act in and one rigged for a single take. A typical production has a hero costume for the other scenes, three rigged duplicates and an untouched backup. A full set can reach eight, including a test piece, a rehearsal costume and a distressed aftermath piece. My own optimised route uses four new garments, optionally with a used look-alike for the test. Extras with a few hits usually need two or three each. See <a href=\"bullet-costume.html#how-many\">How many costumes you need</a>."),
  ("Which garments work best?",
   "Jackets, by a distance: they hide hits and cabling, go on and off quickly, and their stiffer fabric supports more hits without bulging. Waterproof shells keep the blood on the outside and can be wiped between takes with air hits. Padded and down jackets add comfort behind the hit. Thin, tight garments such as cycling jerseys are the hardest: the hit must be as flat as possible and the blood is used sparingly."),
  ("Can a costume be reused?",
   "A pyro hit destroys that spot, so each take needs its own prepared garment. With air hits, a waterproof jacket can often be wiped clean and fired again, because the hole was cut in advance. Unused but prepared garments keep their value as backups until the edit is locked."),
  ("Does fake blood stain?",
   "Yes: skin, base layers, sets and floors. Test every batch on a scrap of the real costume under the real light, cover what you can, and plan the clean-up. Shooting outdoors makes cleaning far easier. See <a href=\"blood.html\">Fake blood</a>."),
 ]),
 ("Doing it yourself and certification", "diy", [
  ("Can I do pyro squibs myself?",
   "Not legally without the right certification in most countries, and not safely without training. Air hits and digital blood need no pyrotechnic licence, so they are the routes open to anyone. If you want to do pyro properly, the handbook explains the route: find out what your country requires and get certified. See <a href=\"on-set.html#licence\">Licences and certification</a>."),
  ("Can I use firecrackers?",
   "You will find many videos of people doing it. I have tried it myself for research, knowing the composition and energy, and only on myself. I cannot recommend it to anyone else. It can get close to the look of a real film squib, but on a production, or on anyone else, use proper film squibs, which are made, tested and classified for the job and behave the same way every time."),
  ("How do I get certified?",
   "It depends on the country. In the EU, pyrotechnic articles for stage and film are classed T1 or T2, and film squibs are typically T2, so you need the matching certification to buy and use them. Getting certified can involve a course, an exam, supervised experience logged in a logbook, or a combination. Suppliers ask for your licence before they sell."),
 ]),
 ("Arrows and blades", "arrows", [
  ("How are arrow hits done safely?",
   "The arrow is a prop with a blunt or soft tip and a shaft that bends, breaks or slides. It is usually fixed to a base plate hidden under the costume, or guided by a wire to its mark, and every move near a person is planned with a stunt coordinator. See <a href=\"arrow-device.html\">The device</a>."),
  ("Where does the blood come from in a stab?",
   "Usually from its own effect: a small hit in the costume where the blade lands, timed with the move, or blood added in post. The blade itself is a prop that retracts, breaks away or is soft."),
 ]),
 ("About this site", "site", [
  ("Do you sell anything?",
   "Not yet. I am collecting interest for three kits: a pneumatic squib kit, a retractable blade kit and an arrow base plate kit. <a href=\"kit.html\">See the kits</a> and register if you would use one."),
  ("Are you taking jobs?",
   "Not at the moment, but I am happy to point you in the right direction and can recommend people I know or have worked with. See <a href=\"get-it-done.html\">Get it done</a>."),
 ]),
]
faq_html = ''.join(f'<h2 id="{tid}">{t}</h2><div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>' for t, tid, items in QA)
chapter("faq.html",
 ["Built properly, a hit does not hurt: it feels like a light clap on the chest.",
  "Pyro needs training and certification; air and digital do not.",
  "Plan for one take, shoot two, keep the rest as insurance.",
  "Answers are grouped by topic, each linking to the chapter with the detail."],
 '<p>The questions I am asked most, grouped by topic. The answers are fuller than a one-liner, and each points to the chapter where the subject is covered in depth.</p>',
 faq_html
 + '' + ('<h2 id="glossary">Glossary</h2><dl class="gloss">'
 '<dt>Bullet hit</dt><dd>The whole effect of a bullet striking a person or object. In this handbook, the assembly worn under the costume.</dd>'
 '<dt>Blood squib</dt><dd>Common modern name for a bullet hit with blood.</dd>'
 '<dt>Squib</dt><dd>Strictly, the small electrically fired charge only.</dd>'
 '<dt>Plate</dt><dd>The protective backing that sends the blast away from the body.</dd>'
 '<dt>Pack</dt><dd>The sealed bag of fake blood in front of the squib.</dd>'
 '<dt>Air hit</dt><dd>A pneumatic hit driven by compressed air instead of a charge.</dd>'
 '<dt>Hero costume</dt><dd>The untouched costume worn for the scenes before the hit.</dd>'
 '<dt>Distress double</dt><dd>A duplicate costume that is prepared, rigged or pre-damaged.</dd>'
 '<dt>Aftermath piece</dt><dd>A costume pre-distressed with holes and blood for the scenes after the shooting.</dd>'
 '<dt>Reset</dt><dd>Everything needed to go again: costume change, clean-up, new hits.</dd>'
 '<dt>T1, T2</dt><dd>EU categories of pyrotechnic articles for stage and film. Film squibs are typically T2.</dd>'
 '</dl>') + '<h2 id="ask-more">What should I cover next?</h2><p>Is there something you would like me to go deeper on? Tell me and I will add it.</p>'
 '<form class="interest" data-subject="Feedback for the site"><label>What would you like to know more about?<textarea name="topic"></textarea></label><label>Email (optional)<input name="email" type="email"></label><button class="btn">Send</button>'
 '<p class="small mut">Preview: this shows a ready-made email. Nothing is stored.</p><div class="sent"><p>Copy this into an email:</p><pre></pre></div></form>',
 [], "Questions about movie bullet hits, arrow hits and stabbings, grouped by topic.")

# ================================================================ PORTFOLIO
vids = [("V07", "DIY compressed air squibs", "Pneumatic", None), ("V20", "Practical squibs vs CGI blood", "Side by side", None), ("V02", "What makes a hit look real", "Six variables", None), ("V04", "Three ways, priced", "Pyro, air, CGI", None), ("V18", "Test day 2: a 20-hit jacket", "Many hits", None), ("V39", "Becoming a licensed squib technician", "EU route", None), ("V12", "The 160 squib challenge", "Record attempt", None),
        ("V01", "Blood squibs 101", "Overview", "thumb-how-made.jpg"), ("V17", "Test day 1: a four-hit jacket", "Mannequin first, then me", "four-hits-after.jpg"),
        ("V08", "Getting shot 20 times", "The firing box", None), ("V22", "Air squibs, part 1", "Pneumatic", None),
        ("V03", "Costume prep and selection", "Behind the scenes", "scrubs-before.jpg"), ("V38", "Why squib holes look fake", "Laser burst tests", None),
        ("V23", "A squib day on set", "Long form", "hit-river.jpg"), ("V19", "Test day 3: cycling jersey", "Does a jersey need scoring?", None),
        ("V13", "Kill the cyclist now", "Short film", None), ("V28", "Art film: the woods", "One jacket, twenty hits", None)]
shorts = [("V30", "What is a bullet hit squib"), ("V35", "Cutting the costume and making the hole"), ("V43", "Guess the ml"), ("V40", "I wrote Wikipedia's squib article"), ("V10", "Fake blood for squibs"), ("V50", "One jacket on screen is four"), ("V41", "Cross tear vs laser burst"),
          ("V49", "What getting squibbed feels like"), ("V42", "Safety check in 15 seconds"), ("V44", "€100 a squib")]
pf = (hero("Portfolio", "Photos and videos", "Everything shot so far, and what's coming. Videos also sit inside each chapter.", img="four-hits-after.jpg", accent="#ff6fae", pos="center 35%")
 + sec('<h2>Photos</h2><div class="masonry">' + fig("hit-river.jpg", "Rain jacket hit by a river, golden hour.")
       + fig("four-hits-after.jpg", "Four hits, navy jacket, just after the take.") + fig("scrubs-after.jpg", "Six hits on scrubs.")
       + fig("scrubs-before.jpg", "Same scrubs, before.") + fig("thumb-how-made.jpg", "Thumbnail for the how-it's-made video.")
       + slot("Photo slot", "Test day 1 stills go here") + '</div>')
 + sec('<h2>Videos</h2><div class="vgrid">' + ''.join(video(*v) for v in vids) + '</div>'
       + '<h2 class="mt">Shorts</h2><div class="vgrid sm">' + ''.join(video(v, t, "Short") for v, t in shorts) + '</div>', "tint"))
page("portfolio.html", "Portfolio", pf, "Photos and videos of practical bullet hits.")

# ================================================================ SUPPORT
sp_body = ('<div class="intro"><p>The 160 squib challenge is a passion project, not a life goal. I have wanted to do it for a long time: set off more squibs on one person than anyone has before, on one costume, in one take, filmed properly and with every hit counted.</p></div>'
 + '<h2 id="what">What it is</h2><p>The current Guinness World Records title for the most squibs set off on one person stands at 157 of 160, set by Daugherty in 2005. Let\'s break it with a margin: I am planning for 200 hits.</p>'
 '<p>Everything else in this handbook says to buy duplicates and plan for several takes. This is the exception. Two hundred hits can only go off once, so it is a one-shot attempt, and all the care goes into testing and rehearsal before the day.</p>'
 + '<h2 id="maths">The maths</h2><p>Some quick numbers before anything gets built.</p>'
 '<ul><li><b>Blood.</b> At 30 ml per hit, 200 hits need 6 litres. That is too much. At 20 ml per hit it is 4 litres. With the fabric weakened well, a half-grain squib should be enough to burst 20 ml out, but that needs testing.</li>'
 '<li><b>Weight.</b> 4 kg of blood alone. Add at least a kilo for the plates, padding and shielding, and about 2 kg for the cables, tape and fittings: around 7 kg, like wearing a loaded backpack. Spreading the hits over the jacket and trousers spreads the weight, and stops the hits being packed too densely.</li>'
 '<li><b>Fun fact.</b> An adult has about 4.5 to 5.5 litres of blood, roughly 5 kg. The rig will weigh more than all the real blood in the body wearing it, and the fake blood alone is nearly as much.</li>'
 '<li><b>Area.</b> A long parka plus trousers gives roughly 2 m&sup2; of canvas. At 200 hits that is about 100 cm&sup2; each, so a hit roughly every 10 cm.</li>'
 '<li><b>Build time.</b> At 10 minutes per hit, preparing 200 takes over 30 hours, before the tests.</li></ul>'
 + '<h2 id="costume">The costume</h2><p>A long down Triclimate parka: the longest canvas I can find. The outer shell is easy to reach from the inside because the down liner zips out, and the storm flap sits on the right side for the rig. I am looking at The North Face range (the exact model is to confirm). Three of them: one for the attempt, two for tests and rehearsal. Under it, a pair of ski or snowboard trousers carries the rest of the hits.</p>'
 + '<p><button class="btn" id="hitplay" type="button">Play the firing sequence</button></p>' + hitcards()
 + '<h3>The firing plan</h3><p>The 200 hits are split three to one between parka and trousers. The parka takes 150, from the waist up to the shoulders and down both sleeves. The trousers take 50, starting about halfway down the leg and running into the lower leg. Every hit on the front has a partner at roughly the same spot on the back, and the two fire together, as if one round passed straight through. That makes 100 cues.</p><p>The first round lands on the left chest. Each one after that lands somewhere in the same area, always in a different part of the body from the previous hit (left or right, upper, middle or lower), so it reads like machine-gun fire working across the body. Hits on the legs come in at random between the chest hits. There is a full second between the first and second cue. The gaps then close from 0.5 s towards 0.1 s, so the rate builds to 10 cues a second and holds there. It starts slowly, then turns into a burst. The whole run takes 12.5 seconds.</p><p>Positions are random with a minimum spacing, so the hits read as a spray rather than a grid. They stay clear of the face, neck, groin, spine, joints, zip, storm flap, pockets and reinforced cuffs. The gap down the centre also carries the cable runs. Hover a dot to see its cue: 1A is the front hit of cue 1, 1B its partner on the back, or press play to watch the sequence. This is a draft and will change once the rig is tested.</p>' + '<script>(function(){function setup(card){var m=[].slice.call(card.querySelectorAll(\'.hitmap\'));function pts(s){return[].slice.call(s.querySelectorAll(\'circle\')).map(function(e){return{e:e,x:+e.getAttribute(\'cx\'),y:+e.getAttribute(\'cy\')}})}var rs=11;function rnd(){rs=(rs*16807)%2147483647;return rs/2147483647}function chain(c,p){var o=[],f=1;while(c.length){var b=0;if(!f){var ys=c.map(function(q){return q.y}),y0=Math.min.apply(0,ys),y1=Math.max.apply(0,ys)+.01,cell=function(q){return (q.x<50?0:1)+2*Math.floor(3*(q.y-y0)/(y1-y0))},pc=cell(p),ok=[];c.forEach(function(q,i){if(cell(q)!==pc&&Math.hypot(q.x-p.x,q.y-p.y)>=10)ok.push(i)});b=ok.length?ok[Math.floor(rnd()*ok.length)]:Math.floor(rnd()*c.length)}else{c.sort(function(u,v){return Math.hypot(u.x-p.x,u.y-p.y)-Math.hypot(v.x-p.x,v.y-p.y)})}f=0;p=c.splice(b,1)[0];o.push(p)}return o}var pf=chain(pts(m[0]),{x:63.1,y:48.5}),tf=chain(pts(m[2]),{x:60,y:50}),pb=pts(m[1]),tb=pts(m[3]),seq=[];function pair(f,B){f.forEach(function(q){var b=0,bd=1e9;B.forEach(function(r,i){var d=(r.x-(100-q.x))*(r.x-(100-q.x))+(r.y-q.y)*(r.y-q.y);if(d<bd){bd=d;b=i}});seq.push([q,B.splice(b,1)[0]])})}pair(pf,pb);var P=seq;seq=[];pair(tf,tb);var T=seq,r=7;seq=[P.shift()];while(P.length||T.length){r=(r*16807)%2147483647;seq.push(T.length&&(!P.length||r%(P.length+T.length)<T.length)?T.shift():P.shift())}seq.forEach(function(s,i){s[0].e.dataset.n=(i+1)+\'A\';s[1].e.dataset.n=(i+1)+\'B\';s[0].e.querySelector(\'title\').textContent=\'Hit \'+(i+1)+\'A (front)\';s[1].e.querySelector(\'title\').textContent=\'Hit \'+(i+1)+\'B (back)\'});m.forEach(function(v){var f=v.parentNode,t=document.createElement(\'span\');t.className=\'hittip\';f.appendChild(t);v.addEventListener(\'mouseover\',function(e){var c=e.target.closest(\'circle\');if(!c)return;var r=f.getBoundingClientRect(),q=c.getBoundingClientRect();t.textContent=c.dataset.n;t.style.left=(q.left-r.left+q.width/2)+\'px\';t.style.top=(q.top-r.top)+\'px\';t.style.opacity=1});v.addEventListener(\'mouseleave\',function(){t.style.opacity=0})});var NS=\'http://www.w3.org/2000/svg\';function el(n,a){var e=document.createElementNS(NS,n);for(var k in a)e.setAttribute(k,a[k]);return e}function fx(q){var g=q.e.ownerSVGElement.querySelector(\'.fx\'),x=q.x,y=q.y;var mist=el(\'circle\',{cx:x,cy:y,r:3.2,\'class\':\'mist\'});g.appendChild(mist);for(var j=0;j<5;j++){var a=Math.random()*6.283,d=2+Math.random()*3,sp=el(\'circle\',{cx:x,cy:y,r:.35+Math.random()*.3,\'class\':\'spray\'});sp.style.setProperty(\'--dx\',(Math.cos(a)*d).toFixed(2)+\'px\');sp.style.setProperty(\'--dy\',(Math.sin(a)*d).toFixed(2)+\'px\');g.appendChild(sp)}var L=8+Math.random()*18,w=.45+Math.random()*.35,dr=el(\'path\',{d:\'M\'+x+\' \'+y+\' q \'+((Math.random()-.5)*1.2).toFixed(2)+\' \'+(L/2).toFixed(1)+\' \'+((Math.random()-.5)*.8).toFixed(2)+\' \'+L.toFixed(1),\'class\':\'drip\',\'stroke-width\':w.toFixed(2),\'pathLength\':1});dr.style.animationDuration=(1.6+Math.random()*1.6).toFixed(2)+\'s\';var sk=el(\'g\',{\'class\':\'soak\'});sk.appendChild(el(\'path\',{d:dr.getAttribute(\'d\'),\'stroke-width\':(w*3.2).toFixed(2)}));sk.appendChild(el(\'ellipse\',{cx:x,cy:y+1,rx:3+Math.random()*1.5,ry:3.5+Math.random()*2}));sk.style.animationDelay=(parseFloat(dr.style.animationDuration)+.3).toFixed(2)+\'s\';g.appendChild(sk);g.appendChild(dr);var n=9+Math.floor(Math.random()*5),pt=[],fr=\'\';for(var j=0;j<n;j++){var a2=j/n*6.283+Math.random()*.4,rr=(j%2?.85:1.55)+Math.random()*1.25;pt.push((x+Math.cos(a2)*rr).toFixed(2)+\',\'+(y+Math.sin(a2)*rr).toFixed(2));if(j%2==0){var r2=rr+.4+Math.random()*.7;fr+=\'M\'+(x+Math.cos(a2)*rr*.8).toFixed(2)+\' \'+(y+Math.sin(a2)*rr*.8).toFixed(2)+\'L\'+(x+Math.cos(a2+(Math.random()-.5)*.5)*r2).toFixed(2)+\' \'+(y+Math.sin(a2+(Math.random()-.5)*.5)*r2).toFixed(2)}}var hole=el(\'g\',{\'class\':\'tear\'});hole.appendChild(el(\'path\',{d:fr,\'class\':\'fray\'}));hole.appendChild(el(\'polygon\',{points:pt.join(\' \'),\'class\':\'hole\'}));g.appendChild(hole);setTimeout(function(){mist.remove()},900)}var run=0;function reset(){m.forEach(function(v){var g=v.querySelector(\'.fx\');if(g)g.innerHTML=\'\'});seq.forEach(function(s){s.forEach(function(q){q.e.classList.remove(\'bang\',\'idle\')})})}function play(done){var id=++run,i=0,k=0,gap=1000;m.forEach(function(v){var g=v.querySelector(\'.fx\');if(!g){g=document.createElementNS(NS,\'g\');g.setAttribute(\'class\',\'fx\');v.insertBefore(g,v.firstChild)}g.innerHTML=\'\'});seq.forEach(function(s){s.forEach(function(q){q.e.classList.remove(\'bang\');q.e.classList.add(\'idle\')})});(function f(){if(id!==run)return;if(i>=seq.length){done();return}seq[i++].forEach(function(q){q.e.classList.remove(\'idle\');void q.e.getBBox();q.e.classList.add(\'bang\');fx(q)});setTimeout(f,gap);gap=100+400*Math.pow(.765,k++)})()}return{play:play,reset:reset,stop:function(){run++}}}var cards=[].slice.call(document.querySelectorAll(\'.hitcard\'));if(!cards.length)return;var H=cards.map(setup),cur=0,btn=document.getElementById(\'hitplay\'),st=0;function fin(){st=1;btn.textContent=\'Reset\'}btn.onclick=function(){if(st==1){H[cur].stop();H[cur].reset();st=0;btn.textContent=\'Replay the firing sequence\'}else{st=2;H[cur].play(fin)}};function go(d){H[cur].stop();H[cur].reset();cur=(cur+d+cards.length)%cards.length;document.querySelector(\'.hittrack\').style.transform=\'translateX(\'+(-100*cur)+\'%)\';st=0;btn.textContent=\'Play the firing sequence\';document.getElementById(\'hitlbl\').textContent=cards[cur].dataset.label}document.querySelector(\'.hprev\').onclick=function(){go(-1)};document.querySelector(\'.hnext\').onclick=function(){go(1)};if(\'IntersectionObserver\'in window){var o=new IntersectionObserver(function(x){if(x[0].isIntersecting){o.disconnect();if(!st){st=2;H[cur].play(fin)}}},{threshold:.3});o.observe(cards[0])}})();</script>'
 + '<h2 id="firing">Firing 200 hits</h2><p>Every hit is wired. Wireless is not sensible at this scale. The controlled way is a programmed controller driving banks of relays, which lets me set the order and timing exactly. '
 'The old-fashioned way still works too: a contact board where the technician runs a rod across a row of contacts, like a xylophone. Keep it simple; I would still like to program it.</p>'
 + '<h2 id="budget">The budget</h2><p>My working estimate, with every hit bought in. Lines marked guess or to check are not quoted yet.</p>' + 
 '<figure class="bchart"><figcaption><b>About €15,500 in total.</b> Squibs and plates are 58%. Firing system, insurance, camera, location and record fees are guesses.</figcaption><div class="bar" title="Squibs (250): €7,500"><span class="bl">Squibs (250)</span><span class="bt"><span class="tr"><i style="width:100.0%;background:#ff6fae"></i></span><em>€7,500</em></span></div><div class="bar" title="Back plates (250, CNC): €1,500"><span class="bl">Back plates (250, CNC)</span><span class="bt"><span class="tr"><i style="width:20.0%;background:#FF8A3D"></i></span><em>€1,500</em></span></div><div class="bar" title="Parkas (3): €1,200"><span class="bl">Parkas (3)</span><span class="bt"><span class="tr"><i style="width:16.0%;background:#8e5cf0"></i></span><em>€1,200</em></span></div><div class="bar" title="Technician: €1,000"><span class="bl">Technician</span><span class="bt"><span class="tr"><i style="width:13.3%;background:#8e5cf0"></i></span><em>€1,000</em></span></div><div class="bar" title="Trousers (3): €600"><span class="bl">Trousers (3)</span><span class="bt"><span class="tr"><i style="width:8.0%;background:#8e5cf0"></i></span><em>€600</em></span></div><div class="bar" title="Camera, lighting, sound: €500"><span class="bl">Camera, lighting, sound</span><span class="bt"><span class="tr"><i style="width:6.7%;background:#8e5cf0"></i></span><em>€500</em></span></div><div class="bar" title="Location, permits, travel: €500"><span class="bl">Location, permits, travel</span><span class="bt"><span class="tr"><i style="width:6.7%;background:#8e5cf0"></i></span><em>€500</em></span></div><div class="bar" title="Insurance: €500"><span class="bl">Insurance</span><span class="bt"><span class="tr"><i style="width:6.7%;background:#8e5cf0"></i></span><em>€500</em></span></div><div class="bar" title="Firing system and cables: €400"><span class="bl">Firing system and cables</span><span class="bt"><span class="tr"><i style="width:5.3%;background:#8e5cf0"></i></span><em>€400</em></span></div><div class="bar" title="Independent witnesses: €200"><span class="bl">Independent witnesses</span><span class="bt"><span class="tr"><i style="width:2.7%;background:#8e5cf0"></i></span><em>€200</em></span></div><div class="bar" title="Blood, bags, tape, foam: €185"><span class="bl">Blood, bags, tape, foam</span><span class="bt"><span class="tr"><i style="width:2.5%;background:#8e5cf0"></i></span><em>€185</em></span></div><div class="bar" title="Contingency 10%: €1,408"><span class="bl">Contingency 10%</span><span class="bt"><span class="tr"><i style="width:18.8%;background:#c8cfdb"></i></span><em>€1,408</em></span></div></figure>'
 + '<details class="more"><summary>Show the full budget table</summary><div class="tablewrap"><table class="budget"><thead><tr><th>Item</th><th>Basis</th><th class="num">Cost</th></tr></thead><tbody><tr><td><b>Parkas</b><br><span class=small>3 long down Triclimate parkas: 1 for the attempt, 2 for tests and rehearsal</span></td><td>3 &times; €400</td><td class="num">€1,200</td></tr><tr><td><b>Trousers</b><br><span class=small>3 pairs of The North Face Chakal ski trousers, matching the parkas</span></td><td>3 &times; €200</td><td class="num">€600</td></tr><tr><td><b>Squibs</b><br><span class=small>Half-grain hits, 200 for the attempt plus 50 for tests and rehearsal (bulk price, conservative)</span></td><td>250 &times; €30</td><td class="num">€7,500</td></tr><tr><td><b>Back plates</b><br><span class=small>Machined plate behind every hit</span></td><td>250, CNC machined</td><td class="num">€1,500</td></tr><tr><td><b>Fake blood</b><br><span class=small>20 ml per hit, plus extra for tests and spillage: 6 litres</span></td><td>3 &times; 2 litres at €20</td><td class="num">€60</td></tr><tr><td><b>Blood bags</b><br><span class=small>One sealed bag per hit</span></td><td>250 &times; €0.10</td><td class="num">€25</td></tr><tr><td><b>Tape, foam and small parts</b></td><td></td><td class="num">€100</td></tr><tr><td><b>Firing system</b><br><span class=small>At least 200 wired channels: relay boards and a controller, or a contact board</span></td><td>guess</td><td class="num">€200</td></tr><tr><td><b>Cables and connectors</b><br><span class=small>Wired, not wireless, for every hit</span></td><td>guess</td><td class="num">€200</td></tr><tr><td><b>Insurance</b><br><span class=small>Event liability for the day</span></td><td>guess</td><td class="num">€500</td></tr><tr><td><b>Technician or stunt coordinator</b><br><span class=small>One day</span></td><td>day rate</td><td class="num">€1,000</td></tr><tr><td><b>Camera, lighting and sound</b><br><span class=small>Basic rental; friends and family behind the cameras</span></td><td>guess</td><td class="num">€500</td></tr><tr><td><b>Location, permits and travel</b><br><span class=small>Firing notification, location fee, transport</span></td><td>guess</td><td class="num">€500</td></tr>'
 '<tr><td><b>Independent witnesses</b><br><span class=small>Two people not involved in the attempt, travel and expenses</span></td><td>guess</td><td class="num">€200</td></tr><tr><td><b>Subtotal</b></td><td></td><td class="num"><b>€14,085</b></td></tr>'
 '<tr><td><b>Contingency, 10%</b></td><td></td><td class="num">€1,408</td></tr>'
 '<tr><td><b>Total</b></td><td></td><td class="num"><b>€15,493</b></td></tr></tbody></table></div></details>'
 '<p>A bulk discount on the squibs would make the biggest difference. Squibs and plates together are nearly 60 per cent of the cost.</p>'
 + '<h2 id="process">How it will get made</h2><ol class="flow">'
 '<li><b>Design</b><span>Hit map over the parka and trousers, firing order, weight check.</span></li>'
 '<li><b>Small tests</b><span>A few hits at a time on a test parka: blood volume, spacing, how the fabric opens.</span></li>'
 '<li><b>Rehearsal</b><span>A larger section on the second parka, fired in sequence, filmed and reviewed.</span></li>'
 '<li><b>Paperwork</b><span>Record application, insurance, firing notification, location agreement, risk assessment.</span></li>'
 '<li><b>Build</b><span>Several days preparing 200 hits, then checking every line.</span></li>'
 '<li><b>The day</b><span>Witnesses, briefing, safety checks, then one go.</span></li>'
 '<li><b>After</b><span>Count every hit on the footage, submit the evidence, publish the film.</span></li></ol>'
 + video('V12', VT['V12'], None, None, False)
 + '<h2 id="vote">Vote on the attempt</h2><p>If you buy me a coffee, leave your vote in the message:</p>'
 '<ul><li><b>The costume.</b> My current pick is a long North Face Triclimate parka. Suggest another if you have a better idea.</li>'
 '<li><b>The simulant.</b> Fake blood, down feathers, dust or red powder.</li></ul>'
 '<h2 id="coffee">Support with any amount</h2><p>What your support pays for: the costumes, blood and squibs for the tests, and the time it takes to write the handbook and make the videos. '
 'Any amount helps, and you can leave your vote in the message.</p>'
 '<p class="ctarow"><b>Use the coffee button here or in the side panel:</b></p><p><script type="text/javascript" src="https://cdnjs.buymeacoffee.com/1.0.0/button.prod.min.js" data-name="bmc-button" data-slug="samuraijon" data-color="#FFDD00" data-emoji="" data-font="Cookie" data-text="Buy me a coffee" data-outline-color="#000000" data-font-color="#000000" data-coffee-color="#ffffff"></script></p>')
docpage("support.html", "Support", "The 160 squib challenge", "Help me break the record for the most squibs set off on one person.",
 '<span class="badge">TL;DR</span><ul><li>Record to beat: 157 of 160 squibs on one person.</li><li>Target: 200 hits, one costume, one take.</li><li>20 ml a hit: 4 litres of blood, about 7 kg of rig.</li><li>Budget: about €15,500, mostly squibs and plates.</li><li>Buy me a coffee and vote on the costume and simulant.</li></ul><!--card--><span class="badge warm" style="color:#fff">Buy me a coffee</span><p style="margin:10px 0 0">A coffee costs €5, each squib €50, and a good North Face parka €500.</p>'
 '<div class="bmcwrap"><iframe class="bmcframe" src="https://www.buymeacoffee.com/widget/page/samuraijon?description=A%20coffee%20costs%20%E2%82%AC5%2C%20each%20squib%20%E2%82%AC50%2C%20and%20a%20good%20North%20Face%20parka%20%E2%82%AC500.&amp;color=%23FF813F" title="Buy me a coffee" loading="lazy"></iframe></div>',
 sp_body, "SE-160", "The 160 squib challenge: a record attempt, its maths, budget and plan.", acc="#FF8A3D", img="four-hits-after.jpg", pos="center 35%")

# ================================================================ GET IT DONE

KITDATA = [
 ("pneumatic-squib-kit.html", "Pneumatic Squib Kit", "#2bc0ad", "ph-tools.jpg",
  "Bullet hits pushed by air, for small crews.",
  ["An off-the-shelf, ready-to-use kit for bullet hits. Fake blood, real spray, in camera.",
   "Nothing is for sale yet. I'm checking whether there is enough interest to make it."],
  ["Pneumatic: no explosive, no pyrotechnic licence.", "Hooks onto any costume.", "Fire from your phone.",
   "Made for small crews.", "Thin to thick fabrics, with the hole prepared in advance."]),
 ("retractable-blade-effects-kit.html", "Retractable Blade Effects Kit", "#ff6fae", "ph-knife.jpg",
  "A retractable knife and a base hit, so the stab bleeds on camera.",
  ["A ready-to-use kit for stabbing scenes: a retractable knife prop and a base hit in the costume for the blood.",
   "Nothing is for sale yet. I'm checking whether there is enough interest to make it."],
  ["A retractable blade: a prop for camera, not a weapon.", "A base hit that hooks onto the costume.",
   "Fake blood on cue.", "Made for small crews."]),
 ("arrow-base-plate-kit.html", "Arrow Base Plate Kit", "#8e5cf0", "ph-arrows.jpg",
  "A base plate that holds a prop arrow on a costume, with a blood hit.",
  ["A ready-to-use kit for arrow hits: a base plate under the costume that holds a prop arrow, with a blood hit.",
   "Nothing is for sale yet. I'm checking whether there is enough interest to make it."],
  ["A base plate that hooks onto the costume.", "Holds a prop arrow in the shot.", "Fake blood on cue.", "Made for small crews."]),
]

def klink(fname, name, accent, im):
    return (f'<a class="ocard" href="{fname}" style="--a:{accent}">'
            f'<span class="oimg"><img src="img/{im}" alt="" loading="lazy"><span class="tag">Collecting interest</span></span>'
            f'<span class="otx"><b>{name}</b><em>Register interest</em></span></a>')

def kitcards(except_fname=""):
    return ''.join(klink(f, n, a, im) for f, n, a, im, *_ in KITDATA if f != except_fname)

gd = (hero("Get it done", "Blood hits in your film", "A few options, depending on your shoot and budget.", img="hit-river.jpg", accent="#FF8A3D", pos="30% 40%")
 + sec('<div class="three">'
   f'<div class="way" style="--a:#418FDE"><span class="q">{icon("pin")}</span><h3>Someone near you</h3><p>For pyro you need a licensed technician where you shoot. Ask your national film commission or a local special effects company, and check their licence and insurance. I can also recommend people I know or have worked with: <a href="#ask">ask me</a>.</p></div>'
   f'<div class="way" style="--a:#2bc0ad"><span class="q">{icon("wrench")}</span><h3>Air, props or digital</h3><p>These routes need no pyrotechnic licence.</p><ul class="t"><li><a href="bullet-device.html#air">How air hits work</a></li><li><a href="bullet-digital.html">Add blood in post</a></li><li><a href="arrow-digital.html">Digital arrows and blades</a></li><li><a href="#kits">A ready-made kit</a> (register interest)</li></ul></div>'
   f'<div class="way" style="--a:#ff6fae"><span class="q">{icon("chat")}</span><h3>Ask a question</h3><p>Stuck on a scene or not sure which route fits? Send me a question. I\'m not taking jobs at the moment, but I\'m happy to point you in the right direction.</p><a class="btn sm" href="#ask">Ask</a></div></div>')
 + sec('<p class="eyebrow">Kits</p><h2>Rather use a kit?</h2>'
   '<p class="lead2">I plan to sell three ready-to-use kits. For now I\'m collecting interest: if you\'d use one, register on its page.</p>'
   f'<div class="kgrid">{kitcards()}</div>', "tint", id_="kits")
 + sec('<div class="split"><div><h2 id="ask">Ask a question</h2><p>What\'s the scene, what are they wearing, and what have you tried? I\'ll answer when I can.</p></div>'
   '<form class="interest" data-subject="Question"><label>Name<input name="name" required></label><label>Email<input name="email" type="email" required></label>'
   '<label>Your question<textarea name="question"></textarea></label><button class="btn">Send</button>'
   '<p class="small mut">Preview: this shows a ready-made email. Nothing is stored.</p><div class="sent"><p>Copy this into an email:</p><pre></pre></div></form></div>'))
page("get-it-done.html", "Get it done", gd, "Options for getting blood hits in your film.")

# ================================================================ KITS (overview and three pages)
kit = (hero("Kits", "Collecting interest", "Off-the-shelf effects kits for small crews. Is there enough interest?", accent="#8e5cf0")
 + sec('<p class="eyebrow">Three kits</p><h2>Is there enough interest?</h2>'
   '<p class="lead2">I\'m thinking of making three ready-to-use kits. Nothing is for sale yet, and there is no price or date. '
   'If you would use one, register your interest on its page: that tells me whether it is worth making.</p>'
   f'<div class="kgrid">{kitcards()}</div>'
   '<h2 class="mt">Pneumatic Squib Kit</h2><ul class="tick"><li>Pneumatic based</li><li>Hooks onto any costume</li><li>Fire from your phone</li>'
   '<li>Made for small crews</li><li>Thin to thick fabrics, with the hole prepared in advance</li><li>Fake blood, real spray, in camera</li></ul>'))
page("kit.html", "Kits", kit, "Three proposed kits: Pneumatic Squib Kit, Retractable Blade Effects Kit and Arrow Base Plate Kit.")

KITFORM = ('<form class="interest" data-subject="{subject}"><label>Name<input name="name" required></label>'
           '<label>Email<input name="email" type="email" required></label>'
           '<label>What would you use it for?<select name="use"><option>Student film</option><option>Indie film</option>'
           '<option>Theatre or live</option><option>YouTube / content</option><option>Other</option></select></label>'
           '<label>Country<input name="country"></label><button class="btn">Register interest</button>'
           '<p class="small mut">Preview: this shows a ready-made email. Nothing is stored.</p>'
           '<div class="sent"><p>Copy this into an email:</p><pre></pre></div></form>')

for kf, kn, ka, kim, klead, kparas, kuses in KITDATA:
    kbody = (hero(kn, "Collecting interest", klead, accent=ka, img=kim, pos="center 40%")
      + '<section><div class="w"><article class="prose guide">'
      + '<p class="safetynote"><b>Status.</b> Collecting interest. There is no price and no date yet. Nothing is for sale.</p>'
      + ''.join(f'<p>{p}</p>' for p in kparas)
      + '<h2>Features</h2><ul class="tick">' + ''.join(f'<li>{u}</li>' for u in kuses) + '</ul>'
      + '<h2 id="register">Register interest</h2><p>Register interest and I will let you know if the kit happens.</p>'
      + KITFORM.format(subject=kn + ": register interest")
      + '<h2>Other kits</h2><div class="kgrid">' + kitcards(kf) + '</div>'
      + ('<p class="safetynote"><b>Safety.</b> Prop arrows are for camera. Follow the rules where you film.</p>'
         if kf == "arrow-base-plate-kit.html" else
         '<p class="safetynote"><b>Safety.</b> Use any effect on a person with a proper risk assessment and the rules where you film.</p>')
      + '</article></div></section>')
    kdesc = ("Arrow Base Plate Kit: a proposed kit with a conventional base plate for prop arrows. Coming soon."
             if kf == "arrow-base-plate-kit.html" else
             f"{kn}: a proposed kit, coming soon. Register interest.")
    page(kf, kn, kbody, kdesc)

# ================================================================ ABOUT
abt_body = ('<p class="big">I\'ve been fascinated by practical film effects since I was a child. My engineering background led me to explore how the effect, costume and camera work together to create a convincing moment on screen. I\'m trained and certified in stage pyrotechnics.</p>'
   '<p>This handbook shares what I\'ve learnt about the craft; <a href="portfolio.html">my portfolio</a> shows some of the tests and projects behind it.</p>'
   '<h2>How it started</h2>'
   '<p>My first test was a clean set of scrubs and a six-hit rig. I wanted to see how the costume and the effect would read on camera. We filmed several takes to get different angles and refine the timing. That test showed me how much the costume, the performance and the camera shape the impact.</p>'
   '<div class="duo">'
   + fig("scrubs-before.jpg", "Before: a clean set of scrubs, with six hits rigged underneath.", "tallimg")
   + fig("scrubs-after.jpg", "After: the pre-scored holes torn open, with blood still running down from each hit.", "tallimg") + '</div>'
   + '<p class="ctarow"><a class="btn" href="https://samuraijon.com/project#six-hits">Read the full story</a></p>'
   + take('<p>This effect is where engineering and art meet. A few grams of hardware, a bit of chemistry, a sabotaged costume and an actor who sells it. I find that endlessly fun.</p>', "Why I do this")
   + '<h2>How I work</h2><ol class="flow"><li><b>Talk</b><span>What the scene needs.</span></li><li><b>Test</b><span>A filmed test hit on a matching costume.</span></li>'
   '<li><b>Plan</b><span>Hit map, costume list, risk assessment, permits.</span></li><li><b>Shoot</b><span>The same safety order every take.</span></li><li><b>Wrap</b><span>Everything counted and photographed.</span></li></ol>'
   '<p>I keep written procedures for building, testing, the shoot day and publishing, with checklists and logs.</p>')
docpage("about.html", "About", "Hey, I'm Jon", "I do engineering for special effects.",
 '<span class="badge">TL;DR</span><ul><li>Engineer, trained pyrotechnician, film fan.</li><li>Main contributor to the Wikipedia articles on bullet hit squibs and dead-character costumes.</li><li>Not taking jobs at the moment, but happy to point you the right way.</li></ul>',
 abt_body, "SE-AB", "About Jon: engineering for special effects.", img="jon.jpg", pos="center 25%")

lg = (hero("Privacy and terms", "Legal", "Short and readable.", accent="#418FDE")
 + prose('<h2>Privacy</h2><p>No cookies or tracking. Forms only prepare an email; nothing is stored here.</p>'
   '<h2>Terms</h2><p>This site explains how effects work. It isn\'t a build guide for pyrotechnics. Follow the law and your licence where you live.</p>'
   '<h2>Credits</h2><p>Text and photos are my own unless stated. Font: DINish (SIL Open Font License).</p>'
   '<h3>Placeholder images</h3><p>These photos stand in for shots still to be made, all from Wikimedia Commons. '
   'Archery arrows in a paper target: Jack Soley, CC BY-SA 4.0. Chef knife: user WLU, public domain. '
   'Fake blood: U.S. Air Force photo by Staff Sgt. Kristin Ruleau, public domain. '
   'Film crew on set: Cecimercy Wanza, CC0. Fake blood on a hand: Tatyanapopova, CC BY-SA 4.0. Woodworking tools: &#1051;&#1072;&#1087;&#1086;&#1090;&#1100;, CC0. '
   'Camera operator: Panelxf, CC0.</p>'))
page("legal.html", "Privacy and terms", lg, "Privacy, terms and credits.")

# ================================================================ CSS + JS
CSS = r"""
:root{--bg:#f5f7fb;--bg2:#e9eff8;--card:#fff;--card2:#f0f4fa;--ink:#0E1D33;--mut:#55617a;--line:rgb(14 29 51/.11);
--blue:#418FDE;--purple:#8e5cf0;--pink:#ff6fae;--orange:#FF8A3D;--glow:linear-gradient(135deg,#418FDE,#8e5cf0 33%,#ff6fae 67%,#FF8A3D);
--font:"DINish","D-DIN","Barlow",system-ui,sans-serif;color-scheme:light}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:var(--hdr,66px);scroll-behavior:smooth}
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
.rolebox{border-left:3px solid var(--line);padding:4px 0 4px 16px;margin:18px 0}.rolebox>b{display:block;font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:var(--mut);margin-bottom:4px}.rolebox p{margin:0}
.wip{background:linear-gradient(90deg,#418FDE,#8e5cf0,#ff6fae,#FF8A3D);color:#fff;font-weight:600;font-size:13.5px;padding:7px 0;text-align:center;text-shadow:0 1px 2px rgb(0 0 0/.25)}
.srow{display:flex;align-items:center;gap:4px}.srow>a{flex:1}.stog{flex:none;width:34px;height:34px;border:0;border-radius:8px;background:none;color:var(--mut);cursor:pointer;display:grid;place-items:center}.stog:hover{background:var(--bg2);color:var(--ink)}.stog svg{transition:transform .2s}.sdd.open .stog svg{transform:rotate(180deg)}.sfly{display:none;gap:2px;margin:0 0 6px 52px}.sdd.open .sfly{display:grid}.sfly a.subl{padding:6px 10px;font-size:14px;color:var(--ink)}.car{display:inline-block;transition:transform .2s}.dd:hover .car,.dd:focus-within .car{transform:rotate(180deg)}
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
.fig{margin:22px 0}.fig img,.fig video{border-radius:14px;width:100%;display:block}.fig video{background:#000}.fig figcaption{font-size:13.5px;color:var(--mut);margin-top:8px}.fig .credit{display:block;font-size:11.5px;line-height:1.45;color:var(--mut);margin-top:4px}.fig .credit a{color:inherit;text-decoration:underline}.fig.thumbfig{float:right;width:38%;max-width:400px;clear:right;margin:4px 0 18px 24px}.fig.thumbfig img{width:100%}.clear{clear:both}.g3,.duo{align-items:start}@media (max-width:700px){.fig.thumbfig{float:none;width:100%;max-width:400px;margin:20px 0}.g3{grid-template-columns:1fr}}
.tallimg img{aspect-ratio:3/4;object-fit:cover}
.navbtn.alt{background:linear-gradient(135deg,#418FDE,#8e5cf0);color:#fff}.vslot{aspect-ratio:9/16;border-radius:14px;background:var(--glow);color:#fff;display:flex;flex-direction:column;justify-content:flex-end;padding:16px;font-size:13.5px;margin-bottom:16px}.vslot span{font-weight:800;font-size:15px}table.budget td.num,table.budget th.num{text-align:right;white-space:nowrap}details.more{margin:12px 0 20px}details.more summary{cursor:pointer;font-weight:700;color:var(--blue)}.bchart{margin:20px 0;padding:18px 20px;border-radius:16px;background:var(--card);border:1px solid var(--line)}.bchart figcaption{font-size:14.5px;margin-bottom:12px}.bar{display:grid;grid-template-columns:190px 1fr;gap:12px;align-items:center;font-size:13.5px;padding:3px 0}.bar .bt{display:flex;align-items:center;gap:8px;width:100%}.bar i{display:block;height:16px;border-radius:4px;min-width:3px;transition:filter .2s}.bar:hover i{filter:brightness(1.15)}.bar .tr{flex:1;display:block}.bar em{width:56px;font-style:normal;font-weight:700;white-space:nowrap}@media (max-width:600px){.bar{grid-template-columns:1fr;gap:2px}}.bmcwrap{overflow:hidden;height:380px;border-radius:12px;margin-top:12px;background:#fff}.bmcframe{display:block;width:100%;height:900px;border:0;margin-top:-95px}.tlstack{grid-area:side;position:sticky;top:90px;display:grid;gap:16px}.tlcard{background:linear-gradient(var(--card),var(--card)) padding-box,var(--glow) border-box;border:2px solid transparent;border-radius:18px;padding:18px 20px 14px;font-size:14.5px}.tlcard ul{margin:10px 0 0;padding-left:1.1em}.tlcard li{margin:.4em 0}@media (max-width:900px){.tlstack{position:static;margin:0 0 28px}}.btn.mchal{display:none}@media (max-width:1180px){.btn.mchal{display:inline-flex;margin-left:auto;margin-right:10px;min-height:36px;padding:6px 0;font-size:13.5px;white-space:nowrap;background:var(--glow);color:#fff;font-weight:700;max-width:0;overflow:hidden;opacity:0;transform:translateX(24px);pointer-events:none;transition:max-width .35s ease,padding .35s ease,opacity .3s ease,transform .35s ease}header.site.shrink .btn.mchal{max-width:220px;padding:6px 14px;opacity:1;transform:none;pointer-events:auto}}@media (max-width:420px){.mchal{padding:6px 10px;font-size:12.5px}}.hitfig{position:relative}.hitcar{overflow:hidden;margin:0 -19px;border-radius:18px;border:1px solid var(--line);background:var(--card)}.hittrack{display:flex;transition:transform .45s ease}.hitcard{flex:0 0 100%;min-width:0;padding:18px}.hitcard .duo{margin:0}.hitnav{display:flex;align-items:center;justify-content:center;gap:16px;margin:12px 0 24px;font-weight:700}.hitnav .btn{min-height:40px;width:40px;padding:0;font-size:22px}.hitmap .soak{opacity:0;animation:soak 4s ease-in forwards;filter:blur(.9px)}.hitmap .soak path{fill:none;stroke:#5a0010;stroke-linecap:round}.hitmap .soak ellipse{fill:#5a0010}@keyframes soak{to{opacity:.38}}.hitmap .tear{transform-box:fill-box;transform-origin:center;animation:tear .25s ease-out both}@keyframes tear{from{transform:scale(.2)}to{transform:scale(1)}}.hitmap .hole{fill:#2a0008;stroke:#8a0020;stroke-width:.25}.hitmap .fray{stroke:#e9d8c8;stroke-width:.18;stroke-linecap:round;fill:none;opacity:.85}.hitmap .fx{pointer-events:none}.hitmap .mist{fill:#ff3b5c;transform-box:fill-box;transform-origin:center;animation:mist .9s ease-out forwards;filter:blur(.6px)}@keyframes mist{0%{transform:scale(.2);opacity:.75}100%{transform:scale(1.6);opacity:0}}.hitmap .spray{fill:#c3002f;animation:spray .5s ease-out forwards}@keyframes spray{0%{transform:translate(0,0);opacity:1}100%{transform:translate(var(--dx),var(--dy));opacity:.9}}.hitmap .drip{fill:none;stroke:#9e0020;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;animation:drip 2s cubic-bezier(.4,0,.6,1) .25s forwards;opacity:.9}@keyframes drip{to{stroke-dashoffset:0}}.hitmap circle.bang{fill:#b0002a}.hittip{position:absolute;z-index:3;transform:translate(-50%,-120%);background:#111;color:#fff;font:700 12px var(--font);padding:2px 7px;border-radius:6px;pointer-events:none;opacity:0;transition:opacity .15s}.hitmap circle{transform-box:fill-box;transform-origin:center}.hitmap circle.idle{fill-opacity:.15}.hitmap circle.bang{animation:bang .45s cubic-bezier(.2,.8,.3,1) both}@keyframes bang{0%{transform:scale(0);fill-opacity:1}45%{transform:scale(2.4);fill-opacity:1}100%{transform:scale(1);fill-opacity:0;stroke-opacity:0}}.hitfig .hitmap{position:absolute;left:0;top:0;width:100%;height:auto;z-index:2;pointer-events:auto}.btn.off{opacity:.55;cursor:default}.btn{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:10px 22px;border-radius:999px;background:linear-gradient(135deg,#ff6fae,#FF8A3D);color:#1a0d14;text-decoration:none;border:0;cursor:pointer;font:700 15px var(--font);white-space:nowrap}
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
.video b{display:block;font-size:16px}.video span{color:var(--mut);font-size:14px}.vtags{display:flex;flex-wrap:wrap;gap:5px;margin:5px 0 4px}.vtags i{font-style:normal;font-size:12px;font-weight:600;padding:2px 8px;border-radius:999px;background:#eef1f7;color:#3a4a63}.video.dim{opacity:.5;filter:grayscale(1)}.video.dim:hover{opacity:.8}.vlist{margin:18px 0}
.vgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:8px 24px}.vgrid .video{flex-direction:column;align-items:stretch}.vgrid .vthumb{flex:none;width:100%}
.vgrid.sm{grid-template-columns:repeat(auto-fill,minmax(170px,1fr))}.vgrid.sm .vthumb{aspect-ratio:9/16}
.masonry{columns:3 280px;column-gap:18px}.masonry .fig{break-inside:avoid;margin:0 0 18px}
.steps{list-style:none;padding:0;margin:20px 0;display:grid;gap:14px}.steps li{display:grid;grid-template-columns:1.3fr 1fr;gap:16px;align-items:center;border:1px solid var(--line);border-radius:14px;padding:14px;background:#fff}.stn{display:block;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--mut)}.stx p{margin:4px 0 0}.steps .slot{aspect-ratio:4/3}.stnote{font-size:14px;color:var(--mut)}.steps li{padding:0!important;margin:0!important;overflow:hidden;gap:0!important;align-items:stretch;counter-increment:none}.steps li::before,.steps li::marker{display:none!important;content:none!important}.stx{padding:18px 22px}.steps .slot{border:0;border-left:1px dashed var(--line);border-radius:0;background:var(--bg2);min-height:200px;aspect-ratio:auto}.steps .stepfig{margin:0;padding:14px;border-left:1px dashed var(--line);border-radius:0;background:var(--bg2);display:flex;flex-direction:column;justify-content:center}.steps .stepfig img{width:100%;height:auto;max-height:420px;object-fit:contain}.steps .stepfig figcaption{margin-top:8px}@media(max-width:700px){.steps li{grid-template-columns:1fr}.steps .slot{border-left:0;border-top:1px dashed var(--line)}.steps .stepfig{border-left:0;border-top:1px dashed var(--line);padding:14px 18px 18px}}
.gloss dt{font-weight:700;margin-top:10px}.gloss dd{margin:2px 0 0}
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
.filmcta{flex-direction:column;align-items:flex-start}
.video{flex-direction:column;align-items:stretch}.vthumb{flex:none;width:100%}.bills{grid-template-columns:1fr;gap:10px}.ptab{aspect-ratio:16/9}}
@media (max-width:1180px){.mtog{display:grid}
nav.main{display:flex;position:fixed;top:64px;left:0;right:0;box-sizing:border-box;max-height:calc(100dvh - 64px);overflow:auto;overscroll-behavior:contain;background:#f5f7fb;flex-direction:column;align-items:stretch;padding:8px 22px 16px;border-bottom:1px solid var(--line);box-shadow:0 18px 40px rgb(14 29 51/.14);visibility:hidden;opacity:0;transform:translateY(-10px);transition:opacity .2s ease,transform .2s ease,visibility 0s .2s}
nav.main.open{visibility:visible;opacity:1;transform:none;transition:opacity .2s ease,transform .2s ease}
nav.main{align-items:flex-start}nav.main>a,.dd>a{padding:12px 0}.dd{width:100%}
nav.main>a::after,.dd>a::after{bottom:4px}.ddm{position:static;opacity:1;visibility:inherit;transform:none}.ddin{width:auto;box-shadow:none;background:transparent;border:0;padding:0 0 0 8px}.sfly{margin-left:44px}.sfly a.subl{color:var(--mut)}}
nav.main>a,.dd>a{white-space:nowrap}
/* home photo strip: three across on a tablet, two on a phone. The fourth photo fills the phone's second row, so it is hidden from 701px up. */
@media (min-width:701px){.phoneonly{display:none}}
@media (max-width:900px){.homegal{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:700px){.homegal{grid-template-columns:repeat(2,minmax(0,1fr))}}
/* brand: on scroll the full name shrinks to "Samurai ESFX": each word slides left into its initial */
.brand{display:inline-flex;align-items:baseline;white-space:nowrap}.brand>span{white-space:pre}
.brand .bc,.brand .bx{display:inline-block;overflow:hidden;vertical-align:bottom;white-space:pre;transition:max-width .5s cubic-bezier(.4,0,.2,1),opacity .35s ease}
.brand .bc{max-width:12em;opacity:1}
.brand .bx{max-width:0;opacity:0}
.brand .bk,.brand .bx{font-weight:800}
header.site.shrink .brand .bc{max-width:0;opacity:0}
header.site.shrink .brand .bx{max-width:2em;opacity:1}
footer .brand .bc{max-width:12em}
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
/* home: nutshell, two paths, handbook directory */
.nutshell{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:48px;align-items:center}
.nutshell .lead2{font-size:clamp(18px,1.7vw,21px);line-height:1.6}
.nutshell .nsfig{margin:0}.nutshell .nsfig img{aspect-ratio:4/5;object-fit:cover}
ul.ways{list-style:none;padding:0;margin:22px 0 0;display:grid;gap:12px}
ul.ways li{display:grid;grid-template-columns:96px 1fr;gap:14px;align-items:baseline;padding:14px 18px;background:var(--card);border:1px solid var(--line);border-left:4px solid var(--a);border-radius:12px}
ul.ways b{font-size:15px;letter-spacing:.12em;text-transform:uppercase;color:var(--a)}ul.ways span{color:#2b3852}
section.pathsec{padding-top:0}
.paths{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
.path{display:flex;flex-direction:column;gap:6px;padding:34px 32px;border-radius:22px;text-decoration:none;color:inherit;border:2px solid transparent;background:linear-gradient(var(--card),var(--card)) padding-box,var(--line) border-box;transition:transform .2s,box-shadow .2s,background .2s}
.path:hover,.path:focus-visible{transform:translateY(-3px);box-shadow:0 20px 44px rgb(14 29 51/.14);background:linear-gradient(var(--card),var(--card)) padding-box,var(--glow) border-box}
.path .q{display:grid;place-items:center;width:58px;height:58px;border-radius:16px;background:color-mix(in srgb,var(--a) 14%,#fff);color:var(--a);margin-bottom:8px}
.path b{font-size:clamp(22px,2.2vw,28px);line-height:1.15}.path em{font-style:normal;color:var(--mut);font-size:16px}
.hbsec h2{font-size:clamp(28px,3.4vw,44px)}
.hbdir{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin-top:30px;align-items:start}
.prefcard{grid-column:1/-1;display:grid;gap:4px;padding:24px 28px;border-radius:18px;text-decoration:none;color:inherit;background:linear-gradient(var(--card),var(--card)) padding-box,var(--glow) border-box;border:2px solid transparent}
.prefcard .badge{justify-self:start}.prefcard b{font-size:24px}.prefcard em{font-style:normal;color:var(--mut)}
.hbgroup{background:var(--card);border:1px solid var(--line);border-top:4px solid var(--a);border-radius:18px;padding:22px 20px 14px}
.hbgroup h3{display:flex;align-items:center;gap:10px;font-size:20px;margin:0 0 10px}.hbgroup h3 a{color:inherit;text-decoration:none}.hbgroup h3 a:hover{color:#2463ad}
.hbgroup .q{display:grid;place-items:center;width:36px;height:36px;border-radius:10px;background:color-mix(in srgb,var(--a) 14%,#fff);color:var(--a)}
.chlist{display:grid;gap:2px}
.chlist a{display:grid;grid-template-columns:34px 1fr;gap:10px;padding:9px 8px;border-radius:10px;text-decoration:none;color:var(--ink)}
.chlist a:hover{background:var(--bg2)}
.chlist .cn{font-weight:800;color:var(--mut);font-size:14px;padding-top:2px}
.chlist .ct b{display:block;font-size:16px;line-height:1.3}.chlist .ct em{display:block;font-style:normal;color:var(--mut);font-size:14px;line-height:1.4}
.chlist.big{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-top:16px}
.chlist.big a{background:var(--card);border:1px solid var(--line);padding:16px 16px}
@media (max-width:1000px){.hbdir{grid-template-columns:1fr 1fr}}
@media (max-width:800px){.nutshell,.paths,.hbdir,.chlist.big{grid-template-columns:1fr}.nutshell{gap:26px}}
.tipbox,.exbox{margin:24px 0;padding:16px 20px;border-radius:14px;background:#eef6ff;border-left:5px solid var(--blue)}
.exbox{background:#f3effd;border-left-color:var(--purple)}
.tipbox p:last-child,.exbox p:last-child{margin:0}
.tlabel2{display:block;font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#2463ad;margin-bottom:6px}.exbox .tlabel2{color:#6a3fd0}
/* chapter pages */
.dirbar{background:#fff;border-bottom:1px solid var(--line);position:relative;z-index:50}
.dirbar .w{display:flex;justify-content:space-between;align-items:center;gap:14px;min-height:48px;font-size:14px}
.crumbs{display:flex;flex-wrap:wrap;gap:4px 8px;align-items:center}.crumbs a{color:var(--mut);text-decoration:none}.crumbs a:hover{color:#2463ad}
.crumbs .sep{color:#b3bccb}.crumbs [aria-current]{font-weight:700}
.alldir{position:relative}.alldir summary{cursor:pointer;font-weight:700;list-style:none;padding:6px 14px;border:1px solid var(--line);border-radius:999px;white-space:nowrap}
.alldir summary::-webkit-details-marker{display:none}.alldir summary::after{content:" \25BE";opacity:.6}
.alldir[open] summary{border-color:#2463ad;color:#2463ad}
.dirpanel{position:absolute;right:0;top:calc(100% + 8px);width:min(760px,calc(100vw - 32px));display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:18px;box-shadow:0 24px 50px rgb(14 29 51/.18)}
.dgrp{display:grid;gap:2px;align-content:start}.dgrp b{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--a);margin-bottom:4px}
.dgrp a{text-decoration:none;color:var(--ink);padding:4px 6px;border-radius:8px;font-size:14px;line-height:1.3}.dgrp a:hover{background:var(--bg2)}
.dgrp a[aria-current]{background:color-mix(in srgb,var(--a) 14%,#fff);font-weight:700}
.dgrp .cn{display:inline-block;min-width:26px;color:var(--mut);font-weight:700;font-size:12px}
section.chap{padding:44px 0 80px}
.chgrid{display:grid;grid-template-columns:minmax(0,1fr) 290px;grid-template-areas:"head side" "text side";gap:0 56px;align-items:start}
.chhead{grid-area:head;max-width:760px}.tlcorner{grid-area:side;position:sticky;top:90px}.chtext{grid-area:text;max-width:760px}
.docmeta{display:flex;flex-wrap:wrap;gap:6px 22px;margin:0 0 26px;padding:10px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line);font-size:13px}
.docmeta div{display:flex;gap:6px}.docmeta dt{color:var(--mut)}.docmeta dd{margin:0;font-weight:700}
.chkick{font-size:13px;letter-spacing:.16em;text-transform:uppercase;font-weight:700;color:var(--a);margin:0 0 8px}
.chhead h1{font-size:clamp(34px,4.6vw,58px);text-transform:none;letter-spacing:0;margin:0 0 .2em}
.chsub{font-size:clamp(18px,1.8vw,22px);color:var(--mut);margin:0 0 26px}
.tlcorner{background:linear-gradient(var(--card),var(--card)) padding-box,var(--glow) border-box;border:2px solid transparent;border-radius:18px;padding:18px 20px 10px;font-size:14.5px}
.tlcorner ul{margin:10px 0 0;padding-left:1.1em}.tlcorner li{margin:.4em 0}
.chtext .intro p{font-size:19px;line-height:1.6}.chtext .intro p.big{font-size:21px}
.chtext h2{margin-top:52px}
.chsrc{margin-top:56px;padding-top:8px;border-top:1px solid var(--line);font-size:14px;color:var(--mut)}.chsrc h2{font-size:18px;margin-top:20px}.chsrc li{margin:.3em 0}
.chnp{display:flex;justify-content:space-between;gap:16px;margin-top:44px}
.chnp a{display:grid;text-decoration:none;color:var(--ink);font-weight:700;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 18px;max-width:48%}
.chnp a:hover{border-color:#2463ad}.chnp a.r{text-align:right;margin-left:auto}.chnp small{font-weight:500;color:var(--mut);font-size:12px;letter-spacing:.12em;text-transform:uppercase}
@media (max-width:900px){.chgrid{grid-template-columns:1fr;grid-template-areas:"head" "side" "text"}.tlcorner{position:static;margin:0 0 28px}.dirpanel{grid-template-columns:1fr 1fr}}
@media (max-width:560px){.dirpanel{grid-template-columns:1fr;max-height:70vh;overflow:auto}.crumbs a:not(:first-child),.crumbs .sep:not(:first-of-type){display:none}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}.layer{transform:none!important;animation:none!important}.rv{opacity:1;transform:none;transition:none}*{transition:none!important;animation:none!important}}
"""
JS = r"""
(function(){
function hdr(){var h=document.querySelector('header.site');if(h)document.documentElement.style.setProperty('--hdr',h.offsetHeight+'px')}hdr();addEventListener('resize',hdr);addEventListener('load',hdr);

var L=[].slice.call(document.querySelectorAll('[data-px]'));var rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
function px(){var y=scrollY;L.forEach(function(e){e.style.transform='translate3d(0,'+(y*parseFloat(e.dataset.px))+'px,0)'})}
if(!rm){addEventListener('scroll',function(){requestAnimationFrame(px)},{passive:true});px()}
document.querySelectorAll('.sdd').forEach(function(d){var b=d.querySelector('.stog');d.querySelector('.srow').onclick=function(e){e.preventDefault();e.stopPropagation();var o=d.classList.toggle('open');b.setAttribute('aria-expanded',o)}});var t=document.querySelector('.mtog'),n=document.querySelector('nav.main');if(t)t.onclick=function(){var o=n.classList.toggle('open');t.setAttribute('aria-expanded',o)};
/* docked header: the brand shrinks to the short name */
var hd=document.querySelector('header.site');
function brand(){if(hd)hd.classList.toggle('shrink',scrollY>40)}
if(hd){addEventListener('scroll',brand,{passive:true});brand()}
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
write_favicon(OUT)
