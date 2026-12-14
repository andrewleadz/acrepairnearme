"""Local HVAC company profiles plus a per-city directory page.

Rules for these pages (keep them when adding companies or cities):
- Facts only, taken from the company's own website, with the source linked on the page.
- The company's own phone number and website are shown in full and work as normal links.
- The yellow "Find an HVAC pro" button goes to OUR referral line. It is styled differently from the
  company's contact card, and the note beside it says the call does not go to the company.
- No ratings, no reviews, no rankings. Companies are listed alphabetically. No paid placement.
- Companies can ask for corrections or removal at the contact email.
"""
import html

CHECKED = "December 14, 2026"
CONTACT = "hello@acrepairnearme.com"
CIB = "https://cib.ok.gov"

# Each entry: facts as stated on the company's own site. "source" is the page they came from.
COMPANIES = {
    "tulsa": [
        {
            "key": "airco-service",
            "name": "Airco Service",
            "since": "1961",
            "phone": "(918) 205-4788",
            "address": "4444 S 91st E Ave, Tulsa, OK 74145",
            "website": "https://www.aircoservice.com/tulsa/",
            "source": "https://www.aircoservice.com/tulsa/",
            "services": ["Heating", "Air conditioning", "Plumbing", "Electrical", "Home generators",
                         "Attic insulation", "Air purification", "Duct cleaning", "Water filtration"],
            "area": "Tulsa and the surrounding area. Airco also has locations elsewhere in Oklahoma and in Arkansas.",
            "license": "Oklahoma Mechanical license 596, as listed on the company's website.",
            "hours": "The company's website says it offers 24/7 service.",
            "about": ("Airco Service is a family-owned company that has worked in Tulsa since 1961. Its website says "
                      "the business is now in its third generation of family ownership. Along with heating and air "
                      "conditioning, Airco handles plumbing and electrical work, so it can be one call for a home "
                      "that needs more than one trade."),
        },
        {
            "key": "dowd-heat-and-air",
            "name": "Dowd Heat and Air",
            "since": "1995",
            "phone": "(918) 437-3721",
            "address": "7666 E 46th Pl, Tulsa, OK 74145",
            "website": "https://www.dowdheatandair.com/",
            "source": "https://www.dowdheatandair.com/",
            "services": ["AC repair", "Furnace and heater repair", "AC installation and replacement",
                         "Furnace replacement", "Heat pumps", "Ductless mini-splits", "Maintenance plans",
                         "Commercial HVAC"],
            "area": ("Tulsa, Broken Arrow, Bixby, Jenks, Sapulpa, Coweta, Owasso, Sand Springs and Glenpool, "
                     "with service further out in Claremore, Skiatook, Collinsville and Bristow."),
            "license": "Oklahoma Mechanical Contractor #006570, as listed on the company's website.",
            "hours": "Monday to Friday 8am to 7pm, Saturday 8am to 5pm, closed Sunday (per the company's website).",
            "about": ("Dowd Heat and Air is a family-owned heating and air company that has served Tulsa since 1995. "
                      "Its website says it works on every major brand, and it lists Rheem, Carrier, Trane, Bryant, "
                      "Goodman and Lennox among them. It also installs ductless mini-splits."),
        },
        {
            "key": "paschal-formerly-robison-air",
            "name": "Paschal Air, Plumbing & Electric (formerly Robison Air)",
            "short": "Paschal (formerly Robison Air)",
            "since": None,
            "phone": "833-704-5264",
            "address": None,
            "website": "https://gopaschal.com/robison/",
            "source": "https://gopaschal.com/robison/",
            "services": ["Cooling", "Heating", "Plumbing", "Electrical", "Indoor air quality", "Water quality",
                         "Commercial service"],
            "area": "The Tulsa area, as part of Paschal's wider service region.",
            "license": "Oklahoma HVACR license 068145, as listed on Paschal's Robison page.",
            "hours": "Not stated on the page we checked. Call to ask.",
            "about": ("Robison Air was a family-run Tulsa heating and air company for more than 60 years. "
                      "According to Paschal's website, Robison is now part of Paschal Air, Plumbing & Electric, "
                      "and the Robison team has joined Paschal. If you used Robison before, this is who now "
                      "handles that work."),
        },
        {
            "key": "prothermal-heating-and-cooling",
            "name": "ProThermal Heating and Cooling",
            "since": "2019",
            "phone": "(918) 807-8364",
            "address": "9529 E 55th Pl, Suite A, Tulsa, OK 74145",
            "website": "https://www.prothermalhvac.com/",
            "source": "https://www.prothermalhvac.com/",
            "services": ["Furnace and heat pump repair", "Heating installation and replacement", "AC repair",
                         "AC installation and replacement", "Ductless mini-splits", "Ductwork",
                         "Indoor air quality", "Maintenance membership"],
            "area": "Tulsa, Bixby, Broken Arrow, Claremore, Jenks, Owasso, Sand Springs and Mannford.",
            "license": ("The website says the company is licensed and insured, and its footer shows "
                        "\"OK #088817\". Confirm the license number with the CIB."),
            "hours": "The company's website says it offers 24/7 service.",
            "about": ("ProThermal Heating and Cooling is a Tulsa company that started in 2019. It "
                      "focuses on residential heating and cooling, and its website offers online booking, "
                      "financing and a maintenance membership."),
        },
        {
            "key": "service-experts-tulsa",
            "name": "Service Experts Tulsa",
            "since": "1979",
            "phone": "(918) 387-8397",
            "address": "108 S 109th E Pl, Tulsa, OK 74128",
            "website": "https://www.serviceexperts.com/tulsa-ok/",
            "source": "https://www.serviceexperts.com/tulsa-ok/",
            "services": ["Heating", "Cooling", "Heat pumps", "Air quality", "Ductwork", "Water heaters",
                         "Plumbing", "Electrical"],
            "area": "Tulsa and a wide stretch of northeast Oklahoma.",
            "license": "HVAC license #92664 and plumbing license #PL 095317, as listed on the company's website.",
            "hours": "The website says it is open 24 hours, with scheduling available 24/7.",
            "about": ("Service Experts Tulsa is the local branch of Service Experts, a national heating, cooling and "
                      "plumbing company. The Tulsa location has served the area since 1979 and also offers "
                      "plumbing and electrical work."),
        },
        {
            "key": "temperaturepro-tulsa",
            "name": "TemperaturePro Tulsa",
            "since": None,
            "phone": "(918) 215-2643",
            "address": "10404 E 55th Pl, Suite Y, Tulsa, OK 74146",
            "website": "https://temperaturepro.com/tulsa-ok/",
            "source": "https://temperaturepro.com/tulsa-ok/",
            "services": ["AC and heating repair", "AC and heating installation", "Heat pumps",
                         "Duct repair, cleaning and sealing", "Indoor air quality", "Commercial HVAC",
                         "Maintenance plans"],
            "area": "Tulsa, Jenks, Broken Arrow and Bixby. A second office is at 6304 E 102nd St, Suite A.",
            "license": "License 00119759, as listed on the company's website.",
            "hours": ("The website lists hours of 7am to 7pm, Monday to Saturday, and also says it is available "
                      "24/7 for emergencies. Call to confirm after-hours service."),
            "about": ("TemperaturePro Tulsa is the Tulsa location of TemperaturePro, a heating and air brand that "
                      "operates through local owners. The website describes this location as locally owned and "
                      "family operated, and says technicians quote repairs from a set pricing manual."),
        },
    ],
}


def directory_slug(c):
    return f"hvac-companies-{c['key']}-{c['st'].lower()}.html"


def profile_slug(c, co):
    return f"hvac-company-{c['key']}-{co['key']}.html"


def has_directory(c):
    return c["key"] in COMPANIES


def _e(s):
    return html.escape(s, quote=True)


def _tel(phone):
    d = "".join(ch for ch in phone if ch.isdigit())
    return "+1" + d[-10:]


def _short(co):
    return co.get("short", co["name"])


def referral_box(c, co_name=None):
    who = _e(co_name) if co_name else "any company listed here"
    return f"""<div class="referral-box">
<div class="referral-head">Not sure who to call? We can help.</div>
<a class="btn btn-call" href="tel:{c['phone_tel']}" data-call="find-pro"><span aria-hidden="true">📞</span> Find an HVAC pro</a>
<p class="referral-note"><strong>Calls go to AC Repair Near Me's free referral line, not {who}.</strong>
We connect you with an independent, licensed HVAC company that serves {_e(c['name'])}. It may or may not be a
company on this page. We may be paid for referrals. Line: {c['phone_display']}.</p>
</div>"""


def _contact_card(co):
    rows = []
    rows.append(f'<a class="co-phone" href="tel:{_tel(co["phone"])}" data-call="company">Call {_e(_short(co))}: <span class="nowrap">{_e(co["phone"])}</span></a>')
    rows.append(f'<a class="co-web" href="{_e(co["website"])}" target="_blank" rel="noopener nofollow">Visit the company\'s website</a>')
    if co.get("address"):
        rows.append(f'<div class="co-addr">{_e(co["address"])}</div>')
    return f"""<div class="co-card">
<div class="co-card-label">Contact {_e(_short(co))} directly</div>
{"".join(rows)}
<small>This is the company's own number and website, as shown on its site on {CHECKED}.</small>
</div>"""


def _facts(co):
    rows = [("Serving Tulsa since" if co.get("since") else "Founded", co["since"] or "Not stated on the page we checked"),
            ("Services", ", ".join(co["services"])),
            ("Service area", co["area"]),
            ("License", co["license"]),
            ("Hours", co["hours"])]
    return '<div class="table-scroll"><table class="co-facts">' + "".join(
        f"<tr><th>{_e(k)}</th><td>{_e(v)}</td></tr>" for k, v in rows) + "</table></div>"


def _head(crumb, h1, meta):
    return f"""<header class="page-head"><div class="inner">
<div class="crumbs"><a href="index.html">Home</a> › {crumb}</div>
<h1>{h1}</h1>
<div class="meta">{meta}</div>
</div></header>"""


def _independence():
    return (f'<p class="co-indep">AC Repair Near Me is not affiliated with the companies on this page, and this '
            f'is not a review or an endorsement. Details come from each company\'s own website and were checked on '
            f'{CHECKED}. Companies are listed alphabetically and nobody pays to be included. If you run one of these '
            f'companies and something is wrong or you want your profile removed, email '
            f'<a href="mailto:{CONTACT}">{CONTACT}</a>.</p>')


def _checklist(c):
    return f"""<h2>Before you hire any HVAC company in {_e(c['name'])}</h2>
<ul>
<li>Look up the license on the <a href="{CIB}" target="_blank" rel="noopener nofollow">Oklahoma Construction Industries Board</a> website. Oklahoma licenses mechanical (HVAC) contractors through the CIB.</li>
<li>Ask what the service call or diagnostic fee is, and whether it goes toward the repair.</li>
<li>Get a written estimate and the warranty terms on parts and labor before work starts.</li>
<li>Ask if the technician holds EPA Section 608 certification for refrigerant work.</li>
</ul>
<p>Our guide to <a href="how-to-choose-an-ac-repair-company.html">vetting an AC repair company</a> goes into more detail, and our <a href="ac-repair-cost.html">repair cost guide</a> shows what common jobs usually cost.</p>"""


def profile_page(c, co, others, site):
    n = c["name"]
    dslug = directory_slug(c)
    crumb = (f'<a href="{c["slug"]}">{_e(n)}</a> › <a href="{dslug}">HVAC companies</a> › {_e(_short(co))}')
    since = f" since {co['since']}" if co.get("since") else ""
    others_html = "".join(f'<li><a href="{profile_slug(c, o)}">{_e(o["name"])}</a></li>' for o in others)
    body = _head(crumb, f"{_e(co['name'])}: {_e(n)}, {c['st']}",
                 f"Company profile. Facts from the company's website, checked {CHECKED}.") + f"""
<article class="article co-page">
<div class="co-top">
{_contact_card(co)}
{referral_box(c, _short(co))}
</div>

<h2>About {_e(_short(co))}</h2>
<p>{_e(co['about'])}</p>

<h2>At a glance</h2>
{_facts(co)}

{_checklist(c)}

<h2>Other HVAC companies in {_e(n)}</h2>
<ul>{others_html}</ul>
<p>See them side by side in our <a href="{dslug}">list of {_e(n)} HVAC companies</a>, or read our <a href="{c['slug']}">{_e(n)} AC and furnace repair guide</a> for local climate problems and costs.</p>

{_independence()}

<h3>Sources</h3>
<ul class="sources"><li>{_e(co['name'])}: <a href="{_e(co['source'])}" target="_blank" rel="noopener nofollow">{_e(co['source'])}</a>, checked {CHECKED}.</li></ul>
</article>"""
    where = c["st"] if _short(co).endswith(n) else f"{n}, {c['st']}"
    title = f"{_short(co)}, {where}: Phone, Services & License"
    desc = (f"{co['name']} in {n}, {c['st']}{since}: phone {co['phone']}, services, service area and license "
            f"details from the company's own website. Plus how to check any {c['state']} HVAC license.")
    return {
        "slug": profile_slug(c, co), "article": True, "crumb": _short(co),
        "crumb_parent": (dslug, f"HVAC companies in {n}"),
        "title": title, "description": desc, "h1": f"{co['name']}: {n}, {c['st']}",
        "body": body, "tone": None,
        "phone_display": c["phone_display"], "phone_tel": c["phone_tel"],
        "head_call_text": "Find an HVAC pro", "sticky_text": "Find an HVAC pro (referral line)",
    }


def directory_page(c, cos, site):
    n = c["name"]
    cards = []
    for co in cos:
        since = f"Serving {n} since {co['since']}. " if co.get("since") else ""
        addr = f'<div class="co-addr">{_e(co["address"])}</div>' if co.get("address") else ""
        cards.append(f"""<div class="co-list-item">
<h3><a href="{profile_slug(c, co)}">{_e(co['name'])}</a></h3>
<p>{_e(since)}{_e(", ".join(co['services'][:5]))}.</p>
{addr}
<p class="co-list-links"><a href="tel:{_tel(co['phone'])}" data-call="company">{_e(co['phone'])}</a> <span class="sep">|</span> <a href="{_e(co['website'])}" target="_blank" rel="noopener nofollow">Website</a> <span class="sep">|</span> <a href="{profile_slug(c, co)}">Full profile</a></p>
</div>""")
    count = len(cos)
    body = _head(f'<a href="{c["slug"]}">{_e(n)}</a> › HVAC companies',
                 f"HVAC companies in {_e(n)}, {c['st']}",
                 f"{count} local heating and air companies. Checked {CHECKED}.") + f"""
<article class="article co-page">
<div class="tldr"><strong>Quick answer</strong>Below are {count} heating and air companies that serve {_e(n)}, with each company's own phone number, address and license details. They are listed alphabetically, not ranked. If you'd rather not call around, the <strong>Find an HVAC pro</strong> button connects you with a licensed local company through our free referral line.</div>

{referral_box(c)}

<h2>{_e(n)} heating and air companies</h2>
<div class="co-list">{"".join(cards)}</div>

{_checklist(c)}

<h2>How this list was put together</h2>
<p>We included companies that have a working website listing a {_e(n)}-area address or phone number, the services they offer and license information we could check against. Each fact on a profile comes from that company's own site, and the source is linked at the bottom of the profile. We don't use ratings or reviews, and companies can't pay to be added or moved up.</p>

{_independence()}

<p>For local climate problems and repair prices, see our <a href="{c['slug']}">{_e(n)} AC and furnace repair guide</a>.</p>
</article>"""
    return {
        "slug": directory_slug(c), "article": True, "crumb": "HVAC companies",
        "crumb_parent": (c["slug"], f"{n}, {c['st']}"),
        "title": f"HVAC Companies in {n}, {c['st']}: {count} Local AC & Furnace Contractors",
        "description": (f"{count} heating and air companies that serve {n}, {c['st']}, with phone numbers, addresses, "
                        f"services and license details from each company's website. Plus how to check a license."),
        "h1": f"HVAC companies in {n}, {c['st']}", "body": body, "tone": None,
        "phone_display": c["phone_display"], "phone_tel": c["phone_tel"],
        "head_call_text": "Find an HVAC pro", "sticky_text": "Find an HVAC pro (referral line)",
    }


def build(cities, site):
    from tempcolor import city_tone
    pages = []
    for c in cities:
        cos = sorted(COMPANIES.get(c["key"], []), key=lambda x: x["name"].lower())
        if not cos:
            continue
        tone = city_tone(c)
        d = directory_page(c, cos, site)
        d["tone"] = tone
        pages.append(d)
        for co in cos:
            p = profile_page(c, co, [o for o in cos if o is not co], site)
            p["tone"] = tone
            pages.append(p)
    return pages
