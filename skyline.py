"""Illustrated skyline banners for city pages (inline SVG, site palette).
Each city: a seeded row of generic buildings, plus simplified landmarks and scenery.
Sky colors follow the city's climate (warm for hot cities, cool for cold ones)."""
import hashlib
import random

W, H, G = 1200, 300, 262          # width, height, ground line
INK = "#1C1A4A"


# ---------------------------------------------------------------- shapes
def rect(x, y, w, h, fill=INK, op=None):
    o = f' opacity="{op}"' if op is not None else ""
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{fill}"{o}/>'


def stepped(x, w, h, steps=3, antenna=0):
    """Tower with setbacks (Willis, Empire State, Terminal Tower style)."""
    out, cx = [], x + w / 2
    for i in range(steps):
        sw = w * (1 - i * 0.22)
        sh = h * (1 - i * 0.18)
        out.append(rect(cx - sw / 2, G - sh, sw, sh))
    top = G - h * (1 - (steps - 1) * 0.18)
    if antenna:
        out.append(rect(cx - 2, top - antenna, 4, antenna))
    return "".join(out)


def twin_antenna(x, w, h, ant):
    return rect(x, G - h, w, h) + rect(x + w * .25 - 2, G - h - ant, 4, ant) + rect(x + w * .75 - 2, G - h - ant, 4, ant)


def tapered(x, w, h, spire=0):
    cx = x + w / 2
    p = f'<path d="M{x},{G} L{x + w * .12},{G - h} L{x + w * .88},{G - h} L{x + w},{G} Z" fill="{INK}"/>'
    if spire:
        p += rect(cx - 2, G - h - spire, 4, spire)
    return p


def needle_pod(x, h, pod=34, ball=False):
    cx = x
    s = rect(cx - 7, G - h, 14, h)
    if ball:
        s += f'<circle cx="{cx}" cy="{G - h}" r="{pod / 2}" fill="{INK}"/>'
    else:
        s += f'<path d="M{cx - pod},{G - h + 10} L{cx + pod},{G - h + 10} L{cx + pod * .6},{G - h - 14} L{cx - pod * .6},{G - h - 14} Z" fill="{INK}"/>'
        s += rect(cx - 2, G - h - 50, 4, 38)
    return s


def dome(x, w, h=70):
    cx = x + w / 2
    r = w * .32
    return (rect(x, G - h * .55, w, h * .55) + rect(cx - r * 1.05, G - h * .55 - 18, r * 2.1, 18) +
            f'<path d="M{cx - r},{G - h * .55 - 18} A{r},{r * 1.05} 0 0 1 {cx + r},{G - h * .55 - 18} Z" fill="{INK}"/>' +
            rect(cx - 5, G - h * .55 - 18 - r * 1.05 - 16, 10, 18))


def obelisk(x, h):
    return f'<path d="M{x - 9},{G} L{x - 6},{G - h} L{x},{G - h - 14} L{x + 6},{G - h} L{x + 9},{G} Z" fill="{INK}"/>'


def pyramid(x, w, h):
    return f'<path d="M{x},{G} L{x + w / 2},{G - h} L{x + w},{G} Z" fill="{INK}"/>'


def batman(x, w, h):
    """Two-spired tower (Nashville)."""
    return (rect(x, G - h, w, h) + f'<path d="M{x},{G - h} L{x + 3},{G - h - 46} L{x + 10},{G - h} Z" fill="{INK}"/>' +
            f'<path d="M{x + w - 10},{G - h} L{x + w - 3},{G - h - 46} L{x + w},{G - h} Z" fill="{INK}"/>' +
            f'<path d="M{x + 10},{G - h} L{x + w / 2},{G - h - 18} L{x + w - 10},{G - h} Z" fill="{INK}"/>')


def cylinders(x):
    s = ""
    for dx, w, h in [(0, 26, 120), (90, 26, 120), (30, 46, 190), (14, 22, 140), (76, 22, 140)]:
        s += f'<rect x="{x + dx}" y="{G - h}" width="{w}" height="{h}" rx="{w / 2 - 2}" fill="{INK}"/>'
    return s


def column(x, h):
    return rect(x - 22, G - 26, 44, 26) + rect(x - 8, G - h, 16, h) + f'<circle cx="{x}" cy="{G - h - 8}" r="9" fill="{INK}"/>'


def crown(x, w, h):
    s = rect(x, G - h, w, h)
    for i in range(5):
        cx = x + 4 + i * (w - 8) / 4
        s += rect(cx - 2, G - h - 18 - (10 if i == 2 else 0), 4, 18 + (10 if i == 2 else 0))
    return s


def superdome(x, w):
    return f'<path d="M{x},{G} L{x},{G - 30} Q{x + w / 2},{G - 92} {x + w},{G - 30} L{x + w},{G} Z" fill="{INK}"/>'


def arch(x, h=230, span=170):
    return (f'<path d="M{x - span / 2},{G} C{x - span / 2 + 18},{G - h * 1.25} {x + span / 2 - 18},{G - h * 1.25} {x + span / 2},{G}" '
            f'fill="none" stroke="{INK}" stroke-width="13" stroke-linecap="butt"/>')


def lighthouse(x, h=150):
    s = f'<path d="M{x - 16},{G} L{x - 9},{G - h} L{x + 9},{G - h} L{x + 16},{G} Z" fill="{INK}"/>'
    for i in range(1, 4):
        s += rect(x - 15 + i * 1.6, G - h * i / 4 - 6, 30 - i * 3.2, 12, "#FFFFFF", .35)
    s += rect(x - 12, G - h - 22, 24, 22) + f'<path d="M{x - 14},{G - h - 22} L{x},{G - h - 38} L{x + 14},{G - h - 22} Z" fill="{INK}"/>'
    s += f'<circle cx="{x}" cy="{G - h - 12}" r="5" fill="#FFD23F"/>'
    return s


def suspension(x1, x2, top=120, deck=40):
    t1, t2 = x1 + (x2 - x1) * .2, x1 + (x2 - x1) * .8
    s = rect(x1, G - deck, x2 - x1, 7)
    s += rect(t1 - 6, G - top, 12, top) + rect(t2 - 6, G - top, 12, top)
    s += (f'<path d="M{x1},{G - deck} Q{(x1 + t1) / 2},{G - deck - 10} {t1},{G - top} Q{(t1 + t2) / 2},{G - deck + 10} {t2},{G - top} '
          f'Q{(t2 + x2) / 2},{G - deck - 10} {x2},{G - deck}" fill="none" stroke="{INK}" stroke-width="3"/>')
    return s


def arch_bridge(x1, x2, h=70, color="#FFD23F"):
    return (rect(x1, G - 34, x2 - x1, 6, INK) +
            f'<path d="M{x1 + 10},{G - 28} Q{(x1 + x2) / 2},{G - 28 - h * 2} {x2 - 10},{G - 28}" fill="none" stroke="{color}" stroke-width="6"/>')


def mountains(seed, color, op, peaks=5, hmin=60, hmax=150):
    r = random.Random(seed)
    pts, x = [f"0,{G}"], 0
    while x < W:
        x += r.randint(120, 260)
        pts.append(f"{x - r.randint(50, 110)},{G - r.randint(hmin, hmax)}")
        pts.append(f"{x},{G - r.randint(10, hmin)}")
    pts.append(f"{W},{G}")
    return f'<polygon points="{" ".join(pts)}" fill="{color}" opacity="{op}"/>'


def palm(x, h=110, lean=10):
    tx, ty = x + lean, G - h
    s = f'<path d="M{x - 4},{G} Q{x + lean * .3},{G - h / 2} {tx - 2},{ty} L{tx + 2},{ty} Q{x + lean * .3 + 4},{G - h / 2} {x + 4},{G} Z" fill="{INK}"/>'
    for a, b in [(-46, 18), (-30, -6), (0, -14), (30, -6), (46, 18), (-20, 26), (22, 26)]:
        s += f'<path d="M{tx},{ty} Q{tx + a * .5},{ty + b * .5 - 14} {tx + a},{ty + b}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    return s


def saguaro(x, h=90):
    s = f'<rect x="{x - 8}" y="{G - h}" width="16" height="{h}" rx="8" fill="{INK}"/>'
    s += f'<path d="M{x - 8},{G - h * .45} L{x - 24},{G - h * .45} L{x - 24},{G - h * .75}" fill="none" stroke="{INK}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>'
    s += f'<path d="M{x + 8},{G - h * .35} L{x + 22},{G - h * .35} L{x + 22},{G - h * .62}" fill="none" stroke="{INK}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>'
    return s


def balloon(x, y, r, color):
    return (f'<path d="M{x},{y + r * 1.25} C{x - r * 1.3},{y + r * .2} {x - r},{y - r} {x},{y - r} C{x + r},{y - r} {x + r * 1.3},{y + r * .2} {x},{y + r * 1.25} Z" fill="{color}"/>' +
            rect(x - r * .25, y + r * 1.35, r * .5, r * .35))


def water(seed):
    r = random.Random(seed)
    s = rect(0, G, W, H - G, "#2B6BFF", .22)
    for _ in range(14):
        x, y = r.randint(0, W - 60), r.randint(G + 8, H - 6)
        s += f'<path d="M{x},{y} q10,-5 20,0 t20,0" fill="none" stroke="#FFFFFF" stroke-width="2" opacity=".55"/>'
    return s


# ---------------------------------------------------------------- city scenes
# Each value: list of (function, args) drawn in front of the generic buildings, plus scenery flags.
SCENES = {
    "phoenix":       dict(mtn=True, flora=[("saguaro", 120), ("saguaro", 1040), ("saguaro", 1110)], marks=[]),
    "tucson":        dict(mtn=True, flora=[("saguaro", 160), ("saguaro", 300), ("saguaro", 960), ("saguaro", 1090)], marks=[], sparse=True),
    "las-vegas":     dict(mtn=True, marks=[(needle_pod, (840, 220))], flora=[("palm", 980)]),
    "el-paso":       dict(mtn=True, marks=[], flora=[("saguaro", 1060)]),
    "albuquerque":   dict(mtn=True, marks=[], balloons=True, sparse=True),
    "houston":       dict(marks=[(tapered, (560, 60, 200, 0)), (stepped, (650, 56, 170, 2, 0))]),
    "san-antonio":   dict(marks=[(needle_pod, (760, 200))], flora=[("palm", 160)]),
    "dallas":        dict(marks=[(needle_pod, (720, 170, 46, True)), (tapered, (840, 50, 180, 30))]),
    "austin":        dict(marks=[(dome, (180, 120, 80)), (tapered, (760, 46, 190, 0))]),
    "miami":         dict(water=True, flora=[("palm", 90), ("palm", 170), ("palm", 1090)]),
    "tampa":         dict(water=True, flora=[("palm", 110), ("palm", 1060)]),
    "orlando":       dict(flora=[("palm", 130), ("palm", 210), ("palm", 1020)], marks=[]),
    "jacksonville":  dict(water=True, marks=[(suspension, (80, 520, 130, 46))], flora=[("palm", 1100)]),
    "atlanta":       dict(marks=[(tapered, (640, 52, 210, 44)), (stepped, (740, 60, 170, 3, 0))]),
    "new-orleans":   dict(water=True, marks=[(superdome, (260, 200))], flora=[("palm", 1080)]),
    "memphis":       dict(water=True, marks=[(pyramid, (120, 260, 170))]),
    "nashville":     dict(marks=[(batman, (620, 70, 170))]),
    "oklahoma-city": dict(marks=[(tapered, (620, 64, 230, 0))]),
    "tulsa":         dict(marks=[(stepped, (600, 70, 170, 3, 20))]),
    "birmingham":    dict(mtn=True, marks=[(column, (180, 130))]),
    "charlotte":     dict(marks=[(crown, (640, 64, 210))]),
    "raleigh":       dict(marks=[(dome, (220, 110, 70))]),
    "richmond":      dict(water=True, marks=[(dome, (240, 120, 72))]),
    "virginia-beach": dict(water=True, marks=[(lighthouse, (160, 150))], sparse=True),
    "washington":    dict(marks=[(dome, (380, 220, 110)), (obelisk, (780, 200))], sparse=True, low=True),
    "baltimore":     dict(water=True, marks=[(stepped, (640, 60, 160, 2, 30))]),
    "philadelphia":  dict(marks=[(tapered, (620, 56, 220, 20)), (stepped, (500, 60, 170, 3, 40))]),
    "new-york":      dict(water=True, marks=[(stepped, (480, 70, 210, 4, 46)), (tapered, (760, 64, 240, 56))], dense=True),
    "boston":        dict(water=True, marks=[(stepped, (560, 56, 190, 2, 30)), (suspension, (820, 1180, 150, 50))]),
    "providence":    dict(water=True, marks=[(dome, (520, 160, 84))]),
    "hartford":      dict(marks=[(dome, (260, 130, 80))]),
    "buffalo":       dict(water=True, marks=[(stepped, (600, 70, 180, 3, 0))]),
    "rochester":     dict(water=True, marks=[]),
    "pittsburgh":    dict(water=True, marks=[(arch_bridge, (20, 330)), (arch_bridge, (860, 1180))]),
    "cleveland":     dict(water=True, marks=[(stepped, (600, 64, 210, 4, 30))]),
    "columbus":      dict(water=True, marks=[(stepped, (600, 60, 200, 3, 20))]),
    "cincinnati":    dict(water=True, marks=[(suspension, (60, 560, 140, 44))]),
    "detroit":       dict(water=True, marks=[(cylinders, (560,))]),
    "chicago":       dict(water=True, marks=[(stepped, (480, 76, 240, 4, 40)), (tapered, (760, 56, 200, 0)), (twin_antenna, (760, 56, 200, 46))], dense=True),
    "milwaukee":     dict(water=True, marks=[]),
    "minneapolis":   dict(marks=[(stepped, (600, 70, 200, 3, 0))]),
    "indianapolis":  dict(marks=[(column, (600, 170))]),
    "louisville":    dict(water=True, marks=[(arch_bridge, (60, 420, 50, "#8A5CF6"))]),
    "st-louis":      dict(water=True, marks=[(arch, (360, 240, 190))]),
    "kansas-city":   dict(marks=[(column, (300, 160)), (stepped, (720, 60, 170, 3, 20))]),
    "denver":        dict(mtn=True, tall_mtn=True, marks=[(stepped, (640, 60, 170, 2, 0))]),
    "salt-lake-city": dict(mtn=True, tall_mtn=True, marks=[(dome, (240, 150, 86))]),
    "sacramento":    dict(water=True, marks=[(dome, (240, 150, 90))], flora=[("palm", 120), ("palm", 1060)]),
    "fresno":        dict(mtn=True, flora=[("palm", 140), ("palm", 1040)], marks=[], sparse=True),
    "riverside":     dict(mtn=True, flora=[("palm", 120), ("palm", 200), ("palm", 1080)], marks=[]),
}


def _sky(c):
    if c["jh"] >= 95 or (c["wl"] >= 40):
        return ("#FF9F5A", "#FFE3C6", "#FFD23F")      # hot: warm sky, yellow sun
    if c["wl"] <= 22:
        return ("#86AEFF", "#E6EEFF", "#FFFFFF")      # cold: cool sky, pale sun
    return ("#B79BFF", "#F1EBFF", "#FFD8A8")          # in between: violet sky


def skyline_svg(c):
    seed = int(hashlib.md5(c["key"].encode()).hexdigest(), 16)
    r = random.Random(seed)
    sc = SCENES.get(c["key"], dict(marks=[]))
    top, bot, sun = _sky(c)
    gid = "sky-" + c["key"]
    parts = [f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
             f'<stop offset="1" stop-color="{bot}"/></linearGradient></defs>',
             rect(0, 0, W, H, f"url(#{gid})")]
    parts.append(f'<circle cx="{r.randint(860, 1100)}" cy="{r.randint(60, 95)}" r="34" fill="{sun}" opacity=".9"/>')
    if sc.get("balloons"):
        for x, y, rr, col in [(300, 70, 20, "#F0352B"), (520, 110, 15, "#FFD23F"), (700, 60, 18, "#2B6BFF"), (930, 125, 13, "#8A5CF6")]:
            parts.append(balloon(x, y, rr, col))
    if sc.get("mtn"):
        hm = (110, 210) if sc.get("tall_mtn") else (60, 140)
        parts.append(mountains(seed, INK, .22, hmin=hm[0] // 2, hmax=hm[1]))
    # generic buildings: back row (light) and front row (solid)
    density = 0.45 if sc.get("sparse") else (1.0 if sc.get("dense") else 0.75)
    hmax = 110 if sc.get("low") else 170
    for row, op, hscale in [("back", .38, 1.0), ("front", .92, .72)]:
        x = r.randint(-20, 30)
        while x < W:
            w = r.randint(28, 62)
            if r.random() < density:
                h = r.randint(36, int(hmax * hscale))
                parts.append(rect(x, G - h, w, h, INK, op))
                if row == "front":
                    if r.random() < .25:
                        parts.append(rect(x + w / 2 - 2, G - h - r.randint(14, 30), 4, 30, INK, op))
                    for wy in range(int(G - h + 10), G - 10, 14):
                        for wx in range(int(x + 6), int(x + w - 8), 11):
                            if r.random() < .16:
                                parts.append(rect(wx, wy, 5, 6, "#FFD23F", .85))
            x += w + r.randint(0, 14)
    for fn, args in sc.get("marks", []):
        parts.append(fn(*args))
    for kind, x in sc.get("flora", []):
        parts.append(palm(x, r.randint(96, 128), r.choice([-12, 10, 14])) if kind == "palm" else saguaro(x, r.randint(80, 104)))
    parts.append(water(seed) if sc.get("water") else rect(0, G, W, H - G, INK, .9))
    label = f"Illustration of the {c['name']} skyline"
    return (f'<svg class="skyline" viewBox="0 0 {W} {H}" role="img" aria-label="{label}" preserveAspectRatio="xMidYMax slice">'
            f'<title>{label}</title>{"".join(parts)}</svg>')
