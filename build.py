#!/usr/bin/env python3
"""Builds the static site for acrepairnearme.com into ./dist.
Edit SITE / PAGES below, then run:  python3 build.py
"""
import json, os, shutil, html
from pathlib import Path

SITE = {
    "domain": "https://acrepairnearme.com",
    "name": "AC Repair Near Me",
    "updated": "2026-12-11",
    "updated_human": "December 11, 2026",
    # >>> PUT YOUR CALL NUMBER HERE (e.g. your pay-per-call tracking number) <<<
    "phone_display": "(555) 555-0100",
    "phone_tel": "+15555550100",
    "hours": "Available 24/7",
}
SRC = Path(__file__).parent
OUT = SRC / "dist"

NAV = [
    ("ac-repair-cities.html", "Cities"),
    ("ac-repair-cost.html", "Repair Costs"),
    ("ac-not-cooling.html", "AC Not Cooling?"),
    ("furnace-repair.html", "Furnace Repair"),
    ("hvac-serial-number-lookup.html", "How Old Is My AC?"),
]
GUIDES = [
    ("ac-repair-cost.html", "AC repair costs"),
    ("ac-not-cooling.html", "AC not cooling?"),
    ("furnace-repair.html", "Furnace repair"),
    ("emergency-ac-repair.html", "Emergency AC repair"),
    ("how-to-choose-an-ac-repair-company.html", "Choosing a pro"),
    ("repair-or-replace-ac.html", "Repair or replace"),
    ("diy-ac-furnace-repair.html", "DIY repair guides"),
    ("hvac-serial-number-lookup.html", "AC serial number lookup"),
    ("where-ac-works-hardest.html", "Where ACs work hardest"),
    ("ac-repair-cities.html", "All 50 cities"),
]

CALL = """
<div class="finder call-box">
  <div class="call-label">{label}</div>
  <a class="btn btn-call" href="tel:{tel}" data-call="{id}"><span aria-hidden="true">📞</span> Call {disp}</a>
  <small>{hours}. Free to call, and same-day visits are often available.</small>
</div>"""

CALL_JS = """<script>
document.addEventListener('click',function(e){var a=e.target.closest('a[href^="tel:"]');if(!a)return;
if(window.gtag)gtag('event','click_to_call',{placement:a.getAttribute('data-call')||'link'});});
</script>"""


def finder(i="a", disp=None, tel=None, label="Talk to a local AC repair pro now"):
    return (CALL.replace("{id}", i).replace("{tel}", tel or SITE["phone_tel"])
            .replace("{disp}", disp or SITE["phone_display"]).replace("{hours}", SITE["hours"])
            .replace("{label}", label))


def faq_html(faqs):
    out = ['<h2 id="faq">Frequently asked questions</h2>']
    for q, a in faqs:
        out.append(f"<details><summary>{html.escape(q)}</summary><p>{a}</p></details>")
    return "\n".join(out)


def faq_schema(faqs):
    import re
    strip = lambda s: re.sub(r"<[^>]+>", "", s)
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": strip(a)}}
            for q, a in faqs
        ],
    }


def layout(page):
    d = SITE["domain"]
    pdisp = page.get("phone_display", SITE["phone_display"])
    ptel = page.get("phone_tel", SITE["phone_tel"])
    url = d + "/" + ("" if page["slug"] == "index.html" else page["slug"])
    graph = [
        {"@type": "WebSite", "@id": d + "/#website", "url": d + "/", "name": SITE["name"]},
        {"@type": "Organization", "@id": d + "/#org", "name": SITE["name"], "url": d + "/",
         "logo": d + "/favicon.svg"},
    ]
    if page.get("article"):
        graph.append({
            "@type": "Article", "headline": page["h1"], "description": page["description"],
            "mainEntityOfPage": url, "datePublished": SITE["updated"], "dateModified": (page.get("updated") or [SITE["updated"]])[0],
            "author": {"@id": d + "/#org"}, "publisher": {"@id": d + "/#org"},
        })
        crumbs = [("Home", d + "/")]
        if page.get("crumb_parent"):
            crumbs.append((page["crumb_parent"][1], d + "/" + page["crumb_parent"][0]))
        crumbs.append((page["crumb"], url))
        graph.append({
            "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                for i, (n, u) in enumerate(crumbs)]})
    if page.get("faqs"):
        graph.append(faq_schema(page["faqs"]))
    schema = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1)

    nav = "".join(
        f'<a href="{s}"{" aria-current=page" if s == page["slug"] else ""}>{t}</a>' for s, t in NAV)
    body = page["body"]
    import re as _re
    body = _re.sub(r'<article class="article">\s*<div class="crumbs">(.*?)</div>\s*<h1>(.*?)</h1>\s*(<div class="meta">.*?</div>)?',
                   r'<header class="page-head"><div class="inner"><div class="crumbs">\1</div><h1>\2</h1>\3</div></header><article class="article">',
                   body, count=1, flags=_re.S)
    if page.get("faqs"):
        body = body.replace("<!--FAQ-->", faq_html(page["faqs"]))
    robots = page.get("robots", "index,follow,max-image-preview:large")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(page["title"])}</title>
<meta name="description" content="{html.escape(page["description"])}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{"article" if page.get("article") else "website"}">
<meta property="og:site_name" content="{SITE["name"]}">
<meta property="og:title" content="{html.escape(page["title"])}">
<meta property="og:description" content="{html.escape(page["description"])}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#1C1A4A">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="styles.css">
<script type="application/ld+json">
{schema}
</script>
<script async src="https://news.google.com/swg/js/v1/publisher.js"></script>
</head>
<body style="--tone:{page.get("tone", "var(--mild)")}">
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap">
  <a class="logo" aria-label="AC Repair Near Me, home" href="index.html"><svg class="logo-roof" width="46" height="27" viewBox="0 0 140 80" aria-hidden="true"><defs><linearGradient id="lgRoof" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2B6BFF"/><stop offset=".5" stop-color="#8A5CF6"/><stop offset="1" stop-color="#F0352B"/></linearGradient></defs><rect x="97" y="6" width="14" height="44" rx="7" fill="#F0352B"/><rect x="102" y="12" width="4" height="22" rx="2" fill="#FFFFFF"/><path d="M12 70 L70 18 L128 70" fill="none" stroke="url(#lgRoof)" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="logo-words"><span class="logo-name">AC Repair</span><span class="logo-sub">NEAR ME</span></span></a>
  <nav class="nav" aria-label="Main">{nav}</nav>
  {('<a class="btn btn-call head-call head-247" href="tel:' + ptel + '" data-call="header"><span class="badge-247">24/7</span><span aria-hidden="true">📞</span> ' + pdisp + '</a>') if page.get("head_247") else ('<a class="btn btn-call head-call" href="tel:' + ptel + '" data-call="header">📞 ' + page.get("head_call_text", pdisp) + '</a>')}
</div></header>
<main id="main">
{body}
</main>
<footer class="site-footer"><div class="wrap">
  <div class="foot-grid">
    <div><h4>AC Repair Near Me</h4>
      <p>Independent, plain-English guides to getting your air conditioner fixed quickly and fairly: what things cost, what you can check yourself, and how to hire a technician you can trust.</p></div>
    <div><h4>Guides</h4><ul>{"".join(f'<li><a href="{s}">{t}</a></li>' for s, t in GUIDES)}</ul></div>
    <div><h4>Common problems</h4><ul>
      <li><a href="ac-frozen.html">AC frozen</a></li>
      <li><a href="ac-leaking-water.html">AC leaking water</a></li>
      <li><a href="outside-ac-unit-not-running.html">Outside unit not running</a></li>
      <li><a href="furnace-blowing-cold-air.html">Furnace blowing cold air</a></li>
      <li><a href="heat-pump-repair.html">Heat pump repair</a></li>
      <li><a href="ac-capacitor-replacement-cost.html">Capacitor replacement cost</a></li>
      <li><a href="ac-compressor-replacement-cost.html">Compressor replacement cost</a></li></ul></div>
    <div><h4>Site</h4><ul>
      <li><a href="about.html">About &amp; editorial policy</a></li>
      <li><a href="privacy.html">Privacy policy</a></li>
      <li><a href="sitemap.xml">Sitemap</a></li></ul></div>
  </div>
  <div class="foot-fav"><p>Want to see more of our guides when you search on Google?</p><div google-favorites-btn data-theme="dark" data-lang="en"></div>
  <noscript><a href="https://www.google.com/preferences/favorites?q=acrepairnearme.com" rel="noopener" target="_blank">Add AC Repair Near Me to your Google favorites</a></noscript></div>
  <p class="fine">AC Repair Near Me is an independent information site, not an HVAC contractor. Prices shown are national ranges from published cost surveys and will vary in your area. Calls to the number on this site are answered by or forwarded to independent, licensed HVAC service providers in your area; we may be paid for referrals. Always use a licensed, insured technician for electrical and refrigerant work. Last updated {SITE["updated_human"]}.</p>
</div></footer>
<a class="sticky-call" href="tel:{ptel}" data-call="sticky">📞 {page.get("sticky_text", "Call " + pdisp)}</a>
{CALL_JS}
</body>
</html>
"""


def article(crumb, h1, intro_tldr, content, faqs=True, cta_phone=None, cta_text=None, head_extra=""):
    return f"""<header class="page-head"><div class="inner">
<div class="crumbs"><a href="index.html">Home</a> › {crumb}</div>
<h1>{h1}</h1>
<div class="meta">Updated {SITE["updated_human"]} by the AC Repair Near Me editorial team</div>
{head_extra}
</div></header>
<article class="article">
<div class="tldr"><strong>Quick answer</strong>{intro_tldr}</div>
{content}
{"<!--FAQ-->" if faqs else ""}
<div class="cta-box">
<h3>Ready to get it fixed?</h3>
<p>{cta_text or "Call now to be connected with a licensed AC repair technician in your area."} Ask about the diagnostic fee before you book.</p>
{finder("b", *(cta_phone or (None, None)))}
</div>
</article>"""


PAGES = []
from pages import build_pages  # noqa: E402
from cities import cities as load_cities  # noqa: E402
from city_pages import city_page, directory_page  # noqa: E402
CITIES = load_cities()
PAGES = build_pages(SITE, article, finder, CITIES)
PAGES.append(directory_page(CITIES, finder, SITE))
PAGES += [city_page(c, CITIES, article, finder) for c in CITIES]
for _p in PAGES:
    if _p.get("updated"):
        _p["body"] = _p["body"].replace("Updated " + SITE["updated_human"], "Updated " + _p["updated"][1], 1)
import newguides as _ng  # noqa: E402
for _g in _ng.GUIDES:
    PAGES.append({"slug": _g["slug"], "article": True, "crumb": _g["crumb"], "tone": _g["tone"],
                  "title": _g["title"], "description": _g["description"], "h1": _g["h1"], "faqs": _g["faqs"],
                  "body": article(_g["crumb"], _g["h1"], _g["tldr"], _g["content"])})
import diyguides as _diy  # noqa: E402
for _g in _diy.GUIDES + [_diy.HUB_PAGE]:
    PAGES.append({"slug": _g["slug"], "article": True, "crumb": _g["crumb"], "tone": _g["tone"],
                  "title": _g["title"], "description": _g["description"], "h1": _g["h1"], "faqs": _g["faqs"],
                  "body": article(_g["crumb"], _g["h1"], _g["tldr"], _g["content"],
                                  cta_text="Tried the safe fixes and it still isn't right? Call to reach a licensed HVAC technician near you.").replace(
                                      "Updated " + SITE["updated_human"], "Updated December 26, 2026", 1),
                  "updated": ("2026-12-26", "December 26, 2026")})
import company_profiles as _cp  # noqa: E402
PAGES += _cp.build(CITIES, SITE)
from study import study_page  # noqa: E402
PAGES.append(study_page(CITIES, SITE))
import brands as _brands  # noqa: E402
for _p in [_brands.lookup_page(finder)] + [_brands.brand_page(b, finder) for b in _brands.BRANDS]:
    PAGES.append({
        "slug": _p["slug"], "article": True, "crumb": _p["crumb"], "tone": "var(--mild)",
        "title": _p["title"], "description": _p["description"], "h1": _p["h1"], "faqs": _p["faqs"],
        "body": article(_p["crumb"], _p["h1"], _p["tldr"], _p["content"],
                        cta_text="Ready to have it looked at? Call to reach a licensed HVAC technician near you."),
    })


def sitemap():
    rows = []
    for p in PAGES:
        if p.get("robots", "").startswith("noindex"):
            continue
        loc = SITE["domain"] + "/" + ("" if p["slug"] == "index.html" else p["slug"])
        pr = "1.0" if p["slug"] == "index.html" else "0.8"
        rows.append(f"  <url><loc>{loc}</loc><lastmod>{(p.get('updated') or [SITE['updated']])[0]}</lastmod><priority>{pr}</priority></url>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(rows) + "\n</urlset>\n")


def clean_urls():
    """Give every page one public address, without .html.
    Slugs keep .html in the source because they are also the file names. This rewrites
    links, canonical tags, schema and the sitemap, and writes 301s from the .html addresses."""
    import re
    slugs = [p["slug"][:-5] for p in PAGES if p["slug"] != "404.html"]
    names = "|".join(sorted(map(re.escape, slugs), key=len, reverse=True))
    absolute = re.compile(re.escape(SITE["domain"]) + rf"/({names})\.html(?![\w.])")
    relative = re.compile(rf"""(?<=["'])(?:\.\./|/)?({names})\.html(?=["'?#])""")
    path = lambda m: "/" + ("" if m[1] == "index" else m[1])
    for f in [*OUT.rglob("*.html"), OUT / "sitemap.xml"]:
        t = f.read_text(encoding="utf-8")
        t = absolute.sub(lambda m: SITE["domain"] + path(m), t)
        f.write_text(relative.sub(path, t), encoding="utf-8")
    # "!" forces the redirect even though the .html file exists
    (OUT / "_redirects").write_text(
        "".join(f"/{s}.html /{s} 301!\n" for s in slugs if s != "index"))


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for p in PAGES:
        (OUT / p["slug"]).write_text(layout(p), encoding="utf-8")
    shutil.copy(SRC / "styles.css", OUT / "styles.css")
    shutil.copytree(SRC / "fonts", OUT / "fonts")
    shutil.copy(SRC / "decoder.js", OUT / "decoder.js")
    (OUT / "favicon.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1C1A4A"/>'
        '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2B6BFF"/><stop offset=".5" stop-color="#8A5CF6"/><stop offset="1" stop-color="#F0352B"/></linearGradient></defs>'
        '<rect x="41" y="12" width="8" height="22" rx="4" fill="#F0352B"/>'
        '<path d="M12 44 L32 25 L52 44" fill="none" stroke="url(#g)" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    (OUT / "sitemap.xml").write_text(sitemap())
    # paid landing pages (noindex, not in sitemap)
    import landing
    from tempcolor import city_tone
    (OUT / "lp").mkdir()
    (OUT / "lp" / "index.html").write_text(landing.general_lp(SITE), encoding="utf-8")
    for c in CITIES:
        (OUT / "lp" / f"ac-repair-{c['key']}.html").write_text(landing.city_lp(c, SITE, city_tone(c)), encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE['domain']}/sitemap.xml\n")
    clean_urls()
    print("Built", len(PAGES), "pages into", OUT)
    ph = [c["name"] for c in CITIES if c["phone_is_placeholder"]]
    if ph:
        print(f"NOTE: {len(ph)} cities still use placeholder numbers. Fill in city_phones.csv.")


if __name__ == "__main__":
    main()
