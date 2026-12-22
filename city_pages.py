"""Generates one page per city plus the city directory. Content is driven by each city's
climate normals, heating type, humidity, local notes and state licensing rules.

Most sections have several hand-written versions. Each city gets its own mix (chosen
deterministically from the city name), so pages don't read like copies of each other."""
import hashlib
import html
from tempcolor import city_tone, temp_color
from skyline import skyline_svg
from collections import OrderedDict
from local_content import LOCAL as _HAND
from local_south import S as _S
from local_north import N as _N

# Short tokens used in local_south.py / local_north.py
_TOK = {
    '[cap]': ('ac-capacitor-replacement-cost.html', 'What a capacitor repair costs'),
    '[drain]': ('ac-leaking-water.html', 'How to deal with a leaking AC'),
    '[ice]': ('ac-frozen.html', 'How to thaw a frozen AC'),
    '[out]': ('outside-ac-unit-not-running.html', 'What to check when the outdoor unit won\'t run'),
    '[comp]': ('ac-compressor-replacement-cost.html', 'Compressor replacement costs'),
    '[hp]': ('heat-pump-repair.html', 'Heat pump repair guide'),
    '[furn]': ('furnace-blowing-cold-air.html', 'More on furnaces that blow cold air'),
    '[emerg]': ('emergency-ac-repair.html', 'When it\'s an emergency'),
    '[rr]': ('repair-or-replace-ac.html', 'Repair or replace?'),
    '[age]': ('hvac-serial-number-lookup.html', 'Look up your unit\'s age'),
}


def _local(c):
    """Local sections for this city, or {} to fall back to the shared template."""
    if c['key'] in _HAND:
        return _HAND[c['key']]
    d = _S.get(c['key']) or _N.get(c['key'])
    if not d:
        return {}
    n = c['name']
    num = {k: c[k] for k in ('jh', 'jl', 'wh', 'wl')}

    def tx(s):
        s = s.format(**num)
        for k, (u, t) in _TOK.items():
            s = s.replace(k, f'<a href="{u}">{t}</a>' + ('' if t.endswith('?') else '.'))
        return s

    def block(items):
        return ''.join(f'<h3>{h}</h3><p>{tx(p)}</p>' for h, p in items)

    gas = d['g'] or 'your gas company'
    return {
        'updated': ('2026-12-22', 'December 22, 2026'), 'title': d['t'], 'tldr': d['q'],
        'climate_h': _pick(c, 'lh1', [f'What {n} weather does to your system', f'{n} homes, {n} weather', f'Heating and cooling a {n} home']),
        'climate': ''.join(f'<p>{tx(p)}</p>' for p in d['w']),
        'ac': block(d['ac']), 'heat': block(d['ht']),
        'heat_h': _pick(c, 'lh2', [f'Heating repair in {n}', f'When the heat goes out in {n}', f'Common heating problems in {n}']),
        'safety': _pick(c, 'lsafe', [
            f'<strong>Smell gas?</strong> Get everyone out first. Then, from a safe distance, call 911 or {gas}. If a carbon monoxide alarm goes off, get out and call 911.',
            f'<strong>If you smell gas</strong>, leave right away and don\'t touch any switches. Once you\'re well away, call 911 or {gas}. Do the same with 911 if a carbon monoxide alarm sounds.']),
        'lfaqs': [(q, a.format(**num)) for q, a in d['f']],
    }


def _pick(c, salt, options):
    h = int(hashlib.md5((c["key"] + salt).encode()).hexdigest(), 16)
    return options[h % len(options)]


def _cool_level(c):
    h = c["jh"]
    if h >= 100: return "extreme"
    if h >= 93: return "very hot"
    if h >= 89: return "hot"
    return "warm"


def _heat_level(c):
    l = c["wl"]
    if l <= 15: return "severe"
    if l <= 23: return "cold"
    if l <= 32: return "freezing"
    if l <= 45: return "mild"
    return "minimal"


def _ac_season(c):
    return {"extreme": "April through October", "very hot": "May through September",
            "hot": "June through September", "warm": "late June through August"}[_cool_level(c)]


def _heat_season(c):
    return {"severe": "November through March", "cold": "December through February",
            "freezing": "December through February", "mild": "in short cold snaps between December and February",
            "minimal": ""}[_heat_level(c)]


# ---------------------------------------------------------------- climate
def _climate_para(c):
    n, lvl, hl = c["name"], _cool_level(c), _heat_level(c)
    jh, jl, wh, wl = c["jh"], c["jl"], c["wh"], c["wl"]
    swing = jh - jl
    first = _pick(c, "clim1", [
        f"A typical July day in {n} tops out around <strong>{jh}°F</strong> and cools to about <strong>{jl}°F</strong> overnight. In January, expect highs near <strong>{wh}°F</strong> and lows around <strong>{wl}°F</strong>.",
        f"{n} averages <strong>{jh}°F</strong> on July afternoons and <strong>{jl}°F</strong> at night. January brings highs of about <strong>{wh}°F</strong> and lows near <strong>{wl}°F</strong>.",
        f"Here are the numbers that matter for your HVAC system: July in {n} averages a high of <strong>{jh}°F</strong> and a low of <strong>{jl}°F</strong>, and January averages <strong>{wh}°F</strong> by day and <strong>{wl}°F</strong> at night.",
    ])
    p = [first]
    if jl >= 75:
        p.append(_pick(c, "clim2", [
            "With nights that warm, your AC never really gets a break, so parts that run hot, like capacitors, contactors and the compressor, wear out sooner.",
            "Summer nights barely cool off, which means the air conditioner keeps running long after sunset. That constant duty is hard on the electrical parts and the compressor.",
        ]))
    elif swing >= 28:
        p.append(f"Dry air means a big gap between day and night, about {swing} degrees in July. Systems run flat out in the afternoon and coast after dark.")
    if hl in ("severe", "cold") and lvl in ("warm", "hot"):
        p.append(_pick(c, "clim3a", [
            "Over a full year, the furnace or boiler does more work than the AC.",
            "Heating is the bigger job here. Your furnace or boiler logs far more hours than the air conditioner.",
        ]))
    elif hl == "minimal" or (hl == "mild" and lvl in ("extreme", "very hot")):
        p.append(_pick(c, "clim3b", [
            "Cooling is the main job here. Heating needs are light.",
            "Most of the wear on your system comes from cooling. Winter is easy by comparison.",
        ]))
    else:
        p.append(_pick(c, "clim3c", [
            "You'll lean on both heating and cooling, so it pays to have the AC checked in spring and the heat checked in fall.",
            "Neither season gets a pass, which is why a spring AC tune-up and a fall heating check make sense.",
            "Both the AC and the heat get a real workout over the year.",
        ]))
    return " ".join(p)


# ---------------------------------------------------------------- AC problems
_AC = {
    "cap": ("Capacitors and contactors", [
        "These cheap electrical parts take a beating from long run times in the heat. The giveaway is an outdoor unit that hums while the fan sits still.",
        "Heat and long run times wear these parts out. If the outdoor unit buzzes but the fan won't turn, this is the first thing a tech will check.",
    ]),
    "dust": ("Dusty coils and filters", [
        "Dust coats the outdoor coil and fills up filters fast, which makes the system run hotter and cool less. A gentle rinse of the outdoor unit and frequent filter changes help a lot.",
        "Blowing dust packs into the fins of the outdoor unit. Once that happens, pressures climb and cooling drops off. Change filters more often than the package says.",
    ]),
    "drain": ("Clogged condensate drains", [
        "Your AC pulls a lot of water out of humid air. Slime builds up in the drain line until it clogs, then the float switch shuts the system off or water ends up on the floor.",
        "All that humidity becomes water in the drain line, and algae loves it. A clogged line is one of the most common summer calls here.",
    ]),
    "ice": ("Frozen coils", [
        "Weak airflow or low refrigerant can freeze the indoor coil on long, muggy days. Switch the system off, run just the fan, and call for service if it ices up again.",
        "Ice on the copper lines usually means a dirty filter, blocked return or a refrigerant leak. Let it thaw with the fan on before anyone works on it.",
    ]),
    "first": ("Trouble on the first hot day", [
        "A system that sits all winter often fails the first time it's needed. Seized fan motors, nests in the outdoor unit and slow leaks all show up then. A spring check catches them first.",
        "Many breakdowns happen on the first warm week of the year, after months of sitting idle. Book a tune-up in April or May to get ahead of it.",
    ]),
    "leak": ("Refrigerant leaks", [
        "An AC doesn't use up refrigerant. If yours is low, there's a leak, and it should be found and fixed rather than topped off every summer.",
        "Being told you need a refrigerant 'top-off' every year is a red flag. Low refrigerant means a leak somewhere in the system.",
    ]),
    "comp": ("Compressor strain", [
        "Weeks above 100°F push compressors hard. Clean coils, the right refrigerant charge and a hard-start kit on older units all help them last.",
    ]),
}


def _ac_problems(c):
    keys = []
    lvl = _cool_level(c)
    if lvl in ("extreme", "very hot"): keys.append("cap")
    if c["dry"]: keys.append("dust")
    if c["humid"]: keys += ["drain", "ice"]
    if lvl in ("warm", "hot") and _heat_level(c) in ("severe", "cold"): keys.insert(0, "first")
    keys.append("leak")
    if lvl == "extreme": keys.append("comp")
    links = {"cap": ("ac-capacitor-replacement-cost.html", "What a capacitor repair costs"),
             "ice": ("ac-frozen.html", "How to thaw a frozen AC"),
             "drain": ("ac-leaking-water.html", "Fixing a leaking AC"),
             "comp": ("ac-compressor-replacement-cost.html", "Compressor replacement costs"),
             "first": ("outside-ac-unit-not-running.html", "If the outdoor unit won't start")}
    out = []
    for k in keys[:3]:
        title, opts = _AC[k]
        d = _pick(c, "ac" + k, opts)
        if k in links:
            d += f' <a href="{links[k][0]}">{links[k][1]}</a>.'
        out.append((title, d))
    return out


# ---------------------------------------------------------------- heating problems
_HEAT = {
    "rv": ("Heat pump blowing cold air", ["A stuck reversing valve or a thermostat set wrong can leave a heat pump cooling when it should heat.",
                                          "If the vents feel cool in heat mode, check the thermostat first. A failing reversing valve is the usual culprit after that."]),
    "hpice": ("Ice on the outdoor unit", ["A little frost is normal in winter. A unit buried in ice means the defrost cycle has quit.",
                                          "Light frost comes and goes. A solid block of ice that doesn't melt off needs a technician."]),
    "strips": ("Backup heat running nonstop", ["If the 'aux' or 'emergency heat' light stays on, the heat pump itself probably isn't doing its job, and your power bill will show it.",
                                               "Electric backup heat is expensive to run. When it kicks on all the time, something's wrong with the heat pump."]),
    "ign": ("Furnace won't light", ["A dirty flame sensor or a worn igniter causes most no-heat calls, and both are fairly cheap to fix.",
                                    "If the furnace clicks, tries to start and gives up, the flame sensor or igniter is the most likely cause."]),
    "rad": ("Cold radiators", ["Low boiler pressure, a failed circulator pump or trapped air can leave radiators cold. Boiler work is a job for a pro.",
                               "When some radiators heat and others don't, air in the lines or a pump problem is usually to blame."]),
    "hx": ("Cracked heat exchanger", ["On older furnaces, a crack here can leak carbon monoxide into the house. It's the best reason to get a yearly inspection, and to keep CO alarms working.",
                                      "This is the repair nobody wants to hear about, because a cracked heat exchanger can leak carbon monoxide. Make sure your CO alarms work."]),
    "oil": ("Oil burner upkeep", ["Oil heat needs yearly cleaning plus new nozzles and filters to run safely and cleanly."]),
    "vent": ("Snow over the vent pipes", ["High-efficiency furnaces vent through two plastic pipes on the side of the house. Bury them in snow and the furnace shuts itself off. Keep them clear after every storm.",
                                          "After a big snow, check the white PVC pipes where your furnace vents outside. If they're covered, the furnace will stop running."]),
    "ind": ("Inducer and pressure switch trouble", ["A blocked vent, a clogged condensate trap or a failing inducer motor will stop the furnace before it lights.",
                                                    "A loud whine at startup, followed by no heat, often points to the draft inducer motor."]),
    "blow": ("Weak airflow", ["If the burners light but barely any air comes out of the vents, the blower motor or its capacitor may be going.",
                              "Warm but weak airflow usually means a clogged filter, or a blower motor on its way out."]),
}


def _heat_problems(c):
    h, hl = c["heat"], _heat_level(c)
    if h == "hp":
        keys = ["rv", "hpice", "strips"]
        if hl in ("freezing", "mild"): keys = ["rv", "strips", "ign"]
    elif h == "boiler":
        keys = ["rad", "ign", "hx", "oil"]
    else:
        keys = ["ign", "vent", "ind", "hx"] if hl in ("severe", "cold") else ["ign", "ind", "blow", "hx"]
    keys = keys[:3]
    links = {"rv": ("heat-pump-repair.html", "Heat pump repair guide"),
             "hpice": ("heat-pump-repair.html", "What's normal for a heat pump in winter"),
             "ign": ("furnace-blowing-cold-air.html", "Furnace blowing cold air?"),
             "blow": ("furnace-blowing-cold-air.html", "More causes of weak or cold airflow")}
    out = []
    for k in keys:
        d = _pick(c, "ht" + k, _HEAT[k][1])
        if k in links:
            d += f' <a href="{links[k][0]}">{links[k][1]}</a>'
            d += "" if links[k][1].endswith("?") else "."
        out.append((_HEAT[k][0], d))
    return out


def _heat_intro(c):
    n = c["name"]
    word = {"hp": "a heat pump", "boiler": "a boiler or a gas furnace", "gas": "a gas furnace"}[c["heat"]]
    return _pick(c, "hint", [
        f"Most {n}-area homes heat with {word}. Here's what tends to go wrong:",
        f"In {n}, the usual setup is {word}. These are the winter calls technicians get most:",
        f"Expect {word} in most {n} homes. The common problems:",
    ])


# ---------------------------------------------------------------- costs
def _cost_para(c):
    n = c["name"]; lvl = _cool_level(c); hl = _heat_level(c)
    parts = []
    if lvl in ("extreme", "very hot"):
        parts.append(_pick(c, "cost1", [
            f"Most AC bills in {n} come from heat-worn electrical parts: a capacitor usually runs $100 to $400, a contactor $100 to $450 and a fan motor $200 to $700.",
            f"In {n}, the repairs people pay for most are capacitors ($100 to $400), contactors ($100 to $450) and fan motors ($200 to $700). All of them wear faster in the heat.",
        ]))
    elif c["humid"]:
        parts.append(_pick(c, "cost1", [
            f"Common AC bills in {n} include clearing a clogged drain ($75 to $250), a new capacitor ($100 to $400) and fixing a refrigerant leak ($200 to $1,500).",
            f"For AC, {n} homeowners most often pay for drain-line clearing ($75 to $250), capacitors ($100 to $400) or leak repairs ($200 to $1,500).",
        ]))
    else:
        parts.append(f"AC repairs in {n} track national prices: a capacitor is usually $100 to $400, and a refrigerant leak repair $200 to $1,500.")
    if c["heat"] == "hp":
        parts.append("Heat pump repairs cost about the same, since one outdoor unit does both jobs.")
    elif hl in ("severe", "cold"):
        parts.append(_pick(c, "cost2", [
            "In winter, flame sensors and igniters ($75 to $450) are the everyday fixes. A blower motor runs $300 to $900, and a heat exchanger $1,000 to $3,000.",
            "Furnace calls usually end with a new flame sensor or igniter ($75 to $450). Bigger jobs like a blower motor ($300 to $900) or heat exchanger ($1,000 to $3,000) are less common.",
        ]))
    else:
        parts.append("On the heating side, a flame sensor or igniter ($75 to $450) is the most common fix.")
    if c["jh"] >= 95:
        parts.append("Calls during a heat wave, at night or on weekends usually cost extra.")
    elif c["wl"] <= 15:
        parts.append("Calls during a deep freeze, at night or on weekends usually cost extra.")
    return " ".join(parts)


# ---------------------------------------------------------------- FAQ
def _faqs(c):
    n, lvl = c["name"], _cool_level(c)
    when = "a heat wave" if lvl != "warm" else "the summer rush"
    f = [
        (f"How do I find AC repair near me in {n}?", _pick(c, "fq0", [
            f"Call {c['phone_display']} to reach an HVAC technician who works in the {n} area. Before you book, ask about the diagnostic fee and check the company's license (see the {c['state']} section above).",
            f"The quickest way is to call {c['phone_display']}, which connects you with a local technician serving {n} and nearby towns. Ask about the service fee and whether same-day visits are available.",
        ])),
        (f"How much does AC repair cost in {n}?", _pick(c, "fq1", [
            f"Most AC repairs in {n} cost somewhere between $150 and $650. A capacitor or a clogged drain sits at the low end. Refrigerant leaks, coils and compressors can reach $1,000 to $3,000 or more. Calls during {when} or after hours cost extra, so ask about the service fee first.",
            f"Plan on $150 to $650 for a typical fix in {n}, like a capacitor, contactor or drain line. Big repairs such as a compressor or coil can run $1,000 to $3,000+. Ask what the diagnostic fee is before the tech comes out.",
            f"A routine AC repair in {n} usually lands between $150 and $650. If the compressor or a coil has failed, the bill can climb past $1,000. Prices go up during {when} and after hours.",
        ])),
        (f"What kind of heating do most {n} homes have?",
         {"hp": _pick(c, "fq2", [
             f"Lots of {n}-area homes have a heat pump, which heats and cools with the same outdoor unit. Gas furnaces are common too. In a cold snap, heat pumps lean on electric backup heat, so a sudden jump in your bill can mean something's wrong.",
             f"Heat pumps are common around {n}, though plenty of homes have gas furnaces. If your heat pump keeps switching to backup heat, have it checked.",
          ]),
          "boiler": f"It's a mix. Many older homes and apartment buildings in {n} use boilers and radiators. Newer and suburban homes usually have a gas furnace or heat pump with central air.",
          "gas": _pick(c, "fq2", [
             f"Most {n}-area homes have a gas furnace paired with central air.",
             f"A gas furnace with central AC is the standard setup in {n}. One check in fall and one in spring covers the whole system.",
          ])}[c["heat"]]),
        (f"When should I get my AC and heat serviced in {n}?", _pick(c, "fq3", [
            f"Have the AC looked at in early spring, before the cooling season ({_ac_season(c)}) picks up, and the heat checked in early fall. Technicians have more openings then.",
            f"Spring for the AC, fall for the heat. Book before the rush and you'll get an appointment faster, and small problems get fixed before they leave you without cooling in {_ac_season(c).split(' through ')[-1]}.",
        ])),
        (f"Do HVAC contractors need a license in {c['state']}?", c["licensing"]),
    ]
    if c["jh"] >= 95 or c["wl"] <= 15:
        f.insert(2, (f"Is a broken AC or furnace an emergency in {n}?", _pick(c, "fq4", [
            f"It can be. July highs here average {c['jh']}°F and January lows average {c['wl']}°F. Going without cooling or heat at those temperatures is risky, especially for older adults, babies and anyone with a health condition. Call right away and ask for a same-day visit.",
            f"Often, yes. At {c['jh']}°F in summer or {c['wl']}°F on a winter night, a house heats up or cools down fast. If someone at home is elderly, very young or unwell, treat it as urgent.",
        ])))
    return f


# ---------------------------------------------------------------- page
def _companies_link(c):
    import company_profiles as cp
    if not cp.has_directory(c):
        return ""
    k = len(cp.COMPANIES[c["key"]])
    return (f'<p><strong>Want to compare local companies?</strong> See our list of <a href="{cp.directory_slug(c)}">'
            f'{k} HVAC companies in {c["name"]}</a>, with each company\'s address, services and license details.</p>')


def _page_faqs(c, L):
    if "faqs" in L:
        return [(q, a.format(disp=c["phone_display"])) for q, a in L["faqs"]]
    base = _faqs(c)
    if "lfaqs" in L:
        return L["lfaqs"] + [f for f in base if f[0].startswith(("How much", "Do HVAC"))]
    return base


def city_page(c, all_cities, article_shell, finder):
    n, st = c["name"], c["st"]
    lic = html.escape(c["licensing"])
    subs = ", ".join(c["suburbs"][:-1]) + " and " + c["suburbs"][-1]
    ac = "".join(f"<h3>{t}</h3><p>{d}</p>" for t, d in _ac_problems(c))
    ht = "".join(f"<h3>{t}</h3><p>{d}</p>" for t, d in _heat_problems(c))

    nearby = [x for x in all_cities if x["key"] != c["key"] and (x["st"] == st or x["region"] == c["region"])][:6]
    anchors = ["{n} AC repair", "HVAC repair in {n}, {st}", "{n}, {st}", "AC and heating repair in {n}", "{n} furnace and AC repair"]
    nearby_html = "".join(
        f'<li><a href="{x["slug"]}">{_pick(x, "anc" + c["key"], anchors).format(n=x["name"], st=x["st"])}</a></li>' for x in nearby)

    phone = f'<a href="tel:{c["phone_tel"]}" data-call="tldr"><strong>{c["phone_display"]}</strong></a>'
    s3 = ", ".join(c["suburbs"][:3])
    heat_bit = "heating is rarely needed." if _heat_level(c) == "minimal" else f"heating calls peak {_heat_season(c)}."
    tldr = " " + _pick(c, "tldr", [
        f"Call {phone} to reach an AC and furnace technician who works in {n} and nearby towns like {s3}. AC season here runs {_ac_season(c)}, and {heat_bit}",
        f"For AC or heating repair in {n}, {s3} and the surrounding area, call {phone}. Expect the busiest AC stretch from {_ac_season(c)}; {heat_bit}",
        f"Need your AC or heat fixed in {n}? Call {phone}. We connect callers in {n}, {s3} and nearby with local technicians. Cooling season runs {_ac_season(c)}, and {heat_bit}",
    ])

    areas = _pick(c, "areas", [
        f"Our {n} number connects you with technicians who cover {n} and nearby communities, including {subs}. Availability depends on where you are and the time of day.",
        f"Besides {n} itself, calls to this line reach technicians who work in {subs}. Response times vary with location and how busy it is.",
        f"Technicians reached through this number serve {n} plus {subs}. Exact coverage and wait times depend on your address and the season.",
    ])

    near_me = _pick(c, "nearme", [
        f"Searched \"AC repair near me\" from somewhere around {n}? You're in the right place.",
        f"If you're searching for AC repair near me in {n}, this is the line to call.",
        f"Typing \"AC repair near me\" into your phone in {n} turns up dozens of companies. Calling this number gets you to a local technician without the guesswork.",
    ])

    safety = _pick(c, "safe", [
        "<strong>If you smell gas</strong>, get out of the house and call your gas company or 911 from outside. If the carbon monoxide alarm goes off, get everyone out and call 911. Leave the electrical panels on your AC and furnace closed.",
        "<strong>Gas smell or CO alarm?</strong> Leave the house first, then call 911 or your gas company from outside. And don't open up the electrical panels on your AC or furnace yourself.",
    ])

    before = _pick(c, "before", [
        f"<strong>Before you call:</strong> check the thermostat, the breakers and the air filter{', and brush snow off the furnace vent pipes' if _heat_level(c) in ('severe', 'cold') else ''}. Our <a href=\"ac-not-cooling.html\">8-step AC checklist</a> has the rest.",
        f"<strong>Quick checks first:</strong> is the thermostat set right? Any tripped breakers? Is the filter clogged?{' Are the furnace vent pipes outside clear of snow?' if _heat_level(c) in ('severe', 'cold') else ''} See our <a href=\"ac-not-cooling.html\">troubleshooting checklist</a> for more.",
    ])

    L = _local(c)
    if L:
        tldr = " " + L["tldr"].format(phone=phone)
        near_me, areas, safety = "", L.get("areas", areas), L["safety"]
    climate = L.get("climate") or f"<p>{_climate_para(c)}</p>\n<p>{c['note']}</p>"
    climate_h = L.get("climate_h") or f"{n}'s climate and your HVAC system"
    ac = L.get("ac", ac)
    ht = L.get("heat") or f"<p>{_heat_intro(c)}</p>\n{ht}"
    heat_h = L.get("heat_h") or f"Common heating problems in {n}"
    cost = L.get("cost") or _cost_para(c)
    local_sources = "".join(f'<li><a href="{u}" rel="nofollow noopener" target="_blank">{t}</a></li>\n' for t, u in L.get("sources", []))

    content = f"""
{finder("c", c['phone_display'], c['phone_tel'], f"Talk to an HVAC pro in {n}")}

<h2>{climate_h}</h2>
{climate}
<div class="table-scroll"><table>
<tr><th></th><th>Avg high</th><th>Avg low</th></tr>
<tr><td>July</td><td>{c['jh']}°F</td><td>{c['jl']}°F</td></tr>
<tr><td>January</td><td>{c['wh']}°F</td><td>{c['wl']}°F</td></tr>
</table></div>

<h2>Common AC problems in {n}</h2>
{ac}
{L.get('extra', '')}

<h2>{heat_h}</h2>
{ht}

<div class="warn">{safety}</div>

<h2>What AC and furnace repair costs in {n}</h2>
<p>{cost} For more detail, see our <a href="ac-repair-cost.html">AC repair price guide</a> and <a href="furnace-repair.html">what furnace repairs cost</a>.</p>

<h2>Checking an HVAC contractor's license in {c['state']}</h2>
<p>{lic}</p>
<p>Anyone who works with refrigerant also needs federal EPA Section 608 certification. Get the diagnostic fee, a written estimate and the warranty terms before work starts. Our guide to <a href="how-to-choose-an-ac-repair-company.html">vetting an HVAC company</a> has more on this.</p>

{L.get('permit', '')}
{_companies_link(c)}
<h2>Areas served near {n}</h2>
<p>{near_me} {areas}</p>

<p>{before}</p>

<!--FAQ-->

<h3>Nearby cities</h3>
<ul>{nearby_html}</ul>

<h3>Sources</h3>
<ul class="sources">
<li>Climate figures: NOAA 1991 to 2020 U.S. Climate Normals, via <a href="https://currentresults.com/Weather/US/average-city-temperatures-in-july.php" rel="nofollow noopener" target="_blank">Current Results</a> and the National Weather Service.</li>
<li>Repair costs: national cost surveys cited in our <a href="ac-repair-cost.html">AC</a> and <a href="furnace-repair.html">furnace</a> cost guides.</li>
{local_sources}</ul>
"""
    lo, hi = c["wl"] / 110 * 100, c["jh"] / 110 * 100
    w = hi - lo
    climate_bar = f"""<div class="climate" aria-label="Average range from {c['wl']}°F in January to {c['jh']}°F in July">
<div class="climate-wrap"><div class="climate-track"></div>
<div class="climate-range" style="left:{lo:.1f}%;width:{w:.1f}%;--bgw:{100 / w * 100:.1f}%;--bgx:{lo / (100 - w) * 100:.1f}%"></div>
<span class="climate-mark" style="left:{lo:.1f}%"></span><span class="climate-mark" style="left:{hi:.1f}%"></span></div>
<div class="climate-labels"><span class="lo" style="left:{lo:.1f}%">{c['wl']}°F<small>January low</small></span><span class="hi" style="left:{hi:.1f}%">{c['jh']}°F<small>July high</small></span></div>
</div>"""
    body = article_shell(f'<a href="ac-repair-cities.html">Cities</a> › {n}, {st}', f"AC &amp; furnace repair in {n}, {st}", tldr, content, faqs=False, head_extra=skyline_svg(c) + climate_bar,
                         cta_phone=(c["phone_display"], c["phone_tel"]),
                         cta_text=_pick(c, "cta", [f"Call to reach a licensed HVAC technician in the {n} area.",
                                                   f"One call connects you with a licensed technician who works in {n}.",
                                                   f"Get connected with a licensed {n}-area HVAC technician."]))
    return {
        "slug": c["slug"], "article": True, "crumb": f"{n}, {st}",
        "crumb_parent": ("ac-repair-cities.html", "Cities"),
        "title": L.get("title") or f"AC Repair Near Me in {n}, {st} | AC & Furnace Repair",
        "updated": L.get("updated"),
        "description": _pick(c, "meta", [
            f"Looking for AC repair near you in {n}? Call {c['phone_display']} to reach a local HVAC technician. Common {n} problems, 2026 repair costs and {c['state']} license checks.",
            f"Need AC or furnace repair near you in {n}, {st}? Call {c['phone_display']}. Local climate tips, what repairs cost in 2026, and how to check a contractor's license.",
            f"AC out in {n}? Call {c['phone_display']} for AC and furnace repair near you. See common local problems, 2026 prices and {c['state']} licensing rules.",
        ]),
        "h1": f"AC & furnace repair in {n}, {st}",
        "faqs": _page_faqs(c, L),
        "phone_display": c["phone_display"], "phone_tel": c["phone_tel"],
        "city": c, "tone": city_tone(c),
        "body": body,
    }


def directory_page(all_cities, finder, site):
    by_state = OrderedDict()
    for c in sorted(all_cities, key=lambda x: (x["state"], x["name"])):
        by_state.setdefault(c["state"], []).append(c)
    blocks = "".join(
        f'<h3>{s}</h3><ul class="city-list">' +
        "".join(f'<li><a href="{c["slug"]}">{c["name"]}, {c["st"]}</a> <span class="temp-chip" style="background:{temp_color(c["wl"])}">{c["wl"]}°</span><span class="temp-chip" style="background:{temp_color(c["jh"])}">{c["jh"]}°</span></li>' for c in cs) +
        "</ul>" for s, cs in by_state.items())
    body = f"""<article class="article">
<div class="crumbs"><a href="index.html">Home</a> › Cities</div>
<h1>AC &amp; furnace repair by city</h1>
<div class="meta">Updated {site['updated_human']}</div>
<p>Want the rankings? See <a href="where-ac-works-hardest.html">where air conditioners and furnaces work hardest</a>.</p>
<p>Pick your city to see what the local climate does to your AC and furnace, which repairs come up most, what they cost, how to check a contractor's license in your state, and a direct number for a technician nearby.</p>
<p>We started with 50 big metros where HVAC systems work the hardest: the hottest summers (Phoenix, Las Vegas, Houston) and the coldest winters (Minneapolis, Milwaukee, Buffalo). The two chips next to each city show its average January low and average July high.</p>
{blocks}
<div class="cta-box"><h3>Don't see your city?</h3><p>Call our main line and we'll try to connect you with a technician in your area.</p>{finder("b")}</div>
</article>"""
    return {"slug": "ac-repair-cities.html", "article": True, "crumb": "Cities",
            "title": "AC & Furnace Repair by City: 50 U.S. Metros",
            "description": "Find AC and furnace repair in 50 major U.S. cities. Local climate, common HVAC problems, repair costs and licensing checks, plus a direct line to a local technician.",
            "h1": "AC & furnace repair by city", "body": body}
