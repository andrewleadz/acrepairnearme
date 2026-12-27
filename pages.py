"""Page content for acrepairnearme.com. Each page is a dict consumed by build.py."""


def build_pages(SITE, article, finder, CITIES=()):
    pages = []
    from collections import OrderedDict
    regions = OrderedDict()
    for c in CITIES:
        regions.setdefault(c["region"], []).append(c)
    def city_links(sel, fmt="{n}, {st}"):
        return "<ul class=\"city-list\">" + "".join(
            f'<li><a href="{c["slug"]}">' + fmt.format(n=c["name"], st=c["st"]) + "</a></li>" for c in sel) + "</ul>"
    hottest = sorted(CITIES, key=lambda c: -c["jh"])[:8]
    coldest = sorted(CITIES, key=lambda c: c["wl"])[:8]
    humid_hot = [c for c in sorted(CITIES, key=lambda c: -c["jl"]) if c["humid"]][:8]
    big = [c for c in CITIES if c["key"] in ("phoenix","houston","dallas","miami","atlanta","chicago","new-york","denver","las-vegas","minneapolis")]
    from tempcolor import temp_color
    def _strip_row(label, key):
        vals = sorted(CITIES, key=lambda c: c[key])
        dots = "".join(
            f'<a class="ts-dot" href="{c["slug"]}" style="left:{c[key]/110*100:.1f}%;background:{temp_color(c[key])}" '
            f'title="{c["name"]}: {c[key]}°F" aria-label="{c["name"]}, average {label.lower()} {c[key]}°F"></a>' for c in vals)
        lo, hi = vals[0], vals[-1]
        tags = (f'<span class="ts-tag" style="left:{lo[key]/110*100:.1f}%">{lo["name"]} {lo[key]}°</span>'
                f'<span class="ts-tag" style="left:{hi[key]/110*100:.1f}%">{hi["name"]} {hi[key]}°</span>')
        return f'<div class="ts-row"><span class="ts-name">{label}</span><div class="ts-track"></div>{dots}{tags}</div>'
    strip_html = (
        '<div class="tempstrip"><div class="wrap">'
        '<h2>50 cities, from frozen to scorching</h2>'
        '<p class="sub">Each dot is a city we cover, placed by its average January low and July high. Tap one to open that city\'s guide, or see <a href="where-ac-works-hardest.html" style="color:#FFD23F">all 50 cities ranked</a>.</p>'
        '<div class="ts">' + _strip_row("January lows", "wl") + _strip_row("July highs", "jh") +
        '<div class="ts-axis"><span>0°F</span><span>30°F</span><span>60°F</span><span>90°F</span><span>110°F</span></div></div>'
        '</div></div>') if CITIES else ""
    hero_thermo = (
        '<svg viewBox="0 0 120 360" width="120" height="360" role="img" aria-label="Thermometer from cold to hot" style="margin:0 auto;display:block">'
        '<defs><linearGradient id="tg" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#2B6BFF"/><stop offset=".4" stop-color="#8A5CF6"/>'
        '<stop offset=".7" stop-color="#FF7A2F"/><stop offset="1" stop-color="#F0352B"/></linearGradient></defs>'
        '<rect x="42" y="10" width="36" height="290" rx="18" fill="#2A2766"/>'
        '<rect x="50" y="22" width="20" height="282" rx="10" fill="url(#tg)"/>'
        '<circle cx="60" cy="318" r="34" fill="#2A2766"/><circle cx="60" cy="318" r="24" fill="#2B6BFF"/>'
        '<g fill="#8E8BBE" font-size="13" font-family="Archivo,sans-serif" font-weight="700">'
        '<text x="86" y="40">110°</text><text x="86" y="120">80°</text><text x="86" y="200">50°</text><text x="86" y="280">20°</text></g>'
        '<g stroke="#8E8BBE" stroke-width="2"><line x1="80" y1="36" x2="84" y2="36"/><line x1="80" y1="116" x2="84" y2="116"/>'
        '<line x1="80" y1="196" x2="84" y2="196"/><line x1="80" y1="276" x2="84" y2="276"/></g></svg>')
    US_COORDS = {'phoenix': (33.45, -112.07), 'tucson': (32.22, -110.97), 'las-vegas': (36.17, -115.14), 'el-paso': (31.76, -106.49), 'albuquerque': (35.08, -106.65), 'houston': (29.76, -95.37), 'san-antonio': (29.42, -98.49), 'dallas': (32.78, -96.8), 'austin': (30.27, -97.74), 'miami': (25.76, -80.19), 'tampa': (27.95, -82.46), 'orlando': (28.54, -81.38), 'jacksonville': (30.33, -81.66), 'atlanta': (33.75, -84.39), 'new-orleans': (29.95, -90.07), 'memphis': (35.15, -90.05), 'nashville': (36.16, -86.78), 'oklahoma-city': (35.47, -97.52), 'tulsa': (36.15, -95.99), 'birmingham': (33.52, -86.8), 'charlotte': (35.23, -80.84), 'raleigh': (35.78, -78.64), 'richmond': (37.54, -77.44), 'virginia-beach': (36.85, -75.98), 'washington': (38.91, -77.04), 'baltimore': (39.29, -76.61), 'philadelphia': (39.95, -75.17), 'new-york': (40.71, -74.01), 'boston': (42.36, -71.06), 'providence': (41.82, -71.41), 'hartford': (41.76, -72.68), 'buffalo': (42.89, -78.88), 'rochester': (43.16, -77.61), 'pittsburgh': (40.44, -80.0), 'cleveland': (41.5, -81.69), 'columbus': (39.96, -83.0), 'cincinnati': (39.1, -84.51), 'detroit': (42.33, -83.05), 'chicago': (41.88, -87.63), 'milwaukee': (43.04, -87.91), 'minneapolis': (44.98, -93.27), 'indianapolis': (39.77, -86.16), 'louisville': (38.25, -85.76), 'st-louis': (38.63, -90.2), 'kansas-city': (39.1, -94.58), 'denver': (39.74, -104.99), 'salt-lake-city': (40.76, -111.89), 'sacramento': (38.58, -121.49), 'fresno': (36.74, -119.79), 'riverside': (33.95, -117.4)}
    def _xy(key):
        lat, lon = US_COORDS[key]
        return (lon + 124.7) / 57.7 * 738 + 4, (49 - lat) / 24 * 388 + 10
    LABEL = {"phoenix", "miami", "chicago", "new-york", "denver", "houston", "sacramento", "minneapolis", "atlanta", "dallas"}
    def _dot(c):
        x, y = _xy(c["key"])
        left = c["key"] in ("houston",)
        lab = (f'<text x="{x + (-11 if left else 11):.0f}" y="{y + 5:.0f}"' + (' text-anchor="end"' if left else '') + f'>{c["name"]}</text>') if c["key"] in LABEL else ""
        return (f'<a href="{c["slug"]}" aria-label="{c["name"]}, {c["st"]}: average July high {c["jh"]}°F">'
                f'<title>{c["name"]}, {c["st"]}: July high {c["jh"]}°F</title>'
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{temp_color(c["jh"])}"/>{lab}</a>')
    usmap = ('<svg class="usmap" viewBox="0 0 760 410" role="group" aria-label="Map of the 50 cities we cover">'
             + '<path class="land" d="M4 26L26 16L381 16L381 10L387 19L429 30L453 32L421 51L442 54L481 56L512 53L520 56L516 67L532 80L526 98L543 96L545 112L536 128L544 134L579 125L589 114L589 107L608 107L625 104L623 93L644 80L685 80L700 66L714 42L730 43L732 69L742 83L719 90L701 102L694 114L691 123L704 131L698 136L680 139L658 144L653 150L652 163L641 178L639 186L627 210L634 235L621 245L603 258L586 269L564 286L558 309L563 331L570 352L575 376L571 397L562 398L553 382L543 360L540 338L529 322L513 325L493 314L474 310L456 317L456 336L442 334L422 326L399 325L387 331L365 346L353 363L356 386L332 378L326 360L302 323L289 323L280 336L262 326L237 291L215 291L215 299L178 299L131 280L101 280L84 256L56 246L40 214L32 195L17 178L8 154L10 128L13 59Z"/><path class="lake" d="M479 133L489 133L497 115L494 99L504 80L512 67L499 65L486 70L479 83L475 104L475 120Z"/>' + "".join(_dot(c) for c in CITIES if c["key"] in US_COORDS) + '</svg>') if CITIES else ""
    proof_html = '<div class="proof"><div class="wrap">\n  <h2>Why people call us first</h2>\n  <div class="proof-grid">\n    <div><span class="proof-big">24/7</span><p>Nights, weekends and holidays. A person picks up, not a contact form.</p></div>\n    <div><span class="proof-big">Same day</span><p>Visits are often available the day you call, especially if you call in the morning. <a href="ac-repair-cities.html">Find your city\'s line</a>.</p></div>\n    <div><span class="proof-big">$0</span><p>To call. Ask the diagnostic fee up front and whether it counts toward the repair.</p></div>\n    <div><span class="proof-big">Licensed</span><p>Independent, licensed HVAC pros. Ask for the license number on the phone; a good company gives it right away.</p></div>\n  </div>\n  <p class="proof-src">Our repair prices are checked against Angi, HomeAdvisor and This Old House, and city climate figures come from NOAA. <a href="about.html">How we research</a></p>\n  <!-- EDIT: paste real customer reviews here once you have them, then delete these comment markers. Never publish invented reviews.\n  <div class="reviews">\n    <figure class="review"><blockquote>"Quote from a real customer."</blockquote><figcaption>First name, City</figcaption></figure>\n    <figure class="review"><blockquote>"Quote from a real customer."</blockquote><figcaption>First name, City</figcaption></figure>\n    <figure class="review"><blockquote>"Quote from a real customer."</blockquote><figcaption>First name, City</figcaption></figure>\n  </div>\n  -->\n</div></div>'
    hero_art = '<svg viewBox="0 0 320 360" width="320" height="360" role="img" aria-label="AC repair technician working on an outdoor unit" style="margin:0 auto;display:block;max-width:100%;height:auto"><ellipse cx="175" cy="326" rx="150" ry="10" fill="#2A2766"/><path d="M150 290 C130 290 130 300 130 322" fill="none" stroke="#FF7A2F" stroke-width="5" stroke-linecap="round"/><path d="M150 302 C138 302 140 310 140 322" fill="none" stroke="#FF7A2F" stroke-width="4" stroke-linecap="round"/><rect x="160" y="312" width="14" height="10" fill="#2A2766"/><rect x="276" y="312" width="14" height="10" fill="#2A2766"/><rect x="150" y="168" width="150" height="146" rx="8" fill="#2A2766"/><rect x="144" y="158" width="162" height="16" rx="5" fill="#3A3680"/><ellipse cx="225" cy="158" rx="52" ry="7" fill="#1C1A4A"/><g stroke="#8E8BBE" stroke-width="2" opacity=".55"><line x1="206" y1="190" x2="288" y2="190"/><line x1="206" y1="202" x2="288" y2="202"/><line x1="206" y1="214" x2="288" y2="214"/><line x1="206" y1="226" x2="288" y2="226"/><line x1="206" y1="238" x2="288" y2="238"/><line x1="206" y1="250" x2="288" y2="250"/><line x1="206" y1="262" x2="288" y2="262"/><line x1="206" y1="274" x2="288" y2="274"/><line x1="206" y1="286" x2="288" y2="286"/><line x1="206" y1="298" x2="288" y2="298"/></g><rect x="160" y="186" width="36" height="70" rx="4" fill="#34307A" stroke="#8E8BBE" stroke-width="1.5"/><circle cx="166" cy="192" r="2" fill="#8E8BBE"/><circle cx="190" cy="250" r="2" fill="#8E8BBE"/><path d="M88 216 L80 314" stroke="#4A46A0" stroke-width="18" stroke-linecap="round"/><path d="M104 216 L118 314" stroke="#4A46A0" stroke-width="18" stroke-linecap="round"/><ellipse cx="84" cy="320" rx="14" ry="6" fill="#8E8BBE"/><ellipse cx="124" cy="320" rx="14" ry="6" fill="#8E8BBE"/><path d="M78 134 Q95 126 112 134 L118 218 L74 218 Z" fill="#2B6BFF"/><rect x="72" y="208" width="48" height="9" rx="2" fill="#FFD23F"/><rect x="76" y="217" width="10" height="14" rx="2" fill="#FFD23F"/><path d="M86 142 L80 190" stroke="#2B6BFF" stroke-width="12" stroke-linecap="round"/><circle cx="80" cy="196" r="6" fill="#F2B48C"/><circle cx="80" cy="206" r="10" fill="#fff" stroke="#1C1A4A" stroke-width="2"/><path d="M80 206 L85 201" stroke="#F0352B" stroke-width="2" stroke-linecap="round"/><path d="M108 142 L136 176 L156 200" fill="none" stroke="#2B6BFF" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/><circle cx="158" cy="202" r="6" fill="#F2B48C"/><path d="M160 198 L176 212" stroke="#FFD23F" stroke-width="4" stroke-linecap="round"/><path d="M176 212 L184 219" stroke="#8E8BBE" stroke-width="2" stroke-linecap="round"/><rect x="89" y="120" width="12" height="12" fill="#F2B48C"/><circle cx="96" cy="108" r="17" fill="#F2B48C"/><circle cx="105" cy="106" r="1.8" fill="#1C1A4A"/><path d="M79 104 Q80 87 96 87 Q112 87 113 102 Z" fill="#F0352B"/><path d="M108 100 L126 103 L108 105 Z" fill="#F0352B"/></svg>'
    city_grid = "".join(
        f'<div><h3>{r}</h3><ul>' + "".join(f'<li><a href="{c["slug"]}">{c["name"]}, {c["st"]}</a></li>' for c in cs) + '</ul></div>'
        for r, cs in regions.items())

    # ------------------------------------------------------------------ HOME (pillar)
    home_faqs = [
        ("How do I find reliable AC repair near me?",
         "Call the number on this page to reach a local technician, or shortlist three companies with a strong recent review history, confirm each holds a current HVAC/mechanical license and liability insurance, and ask for the diagnostic fee up front. Choose based on a clear written estimate, not the lowest phone quote."),
        ("How much does AC repair cost?",
         "Most common central AC repairs cost roughly $150 to $650, and national averages from cost surveys sit around $350 to $430. Small fixes like a capacitor or clogged drain line are at the low end; refrigerant leaks, coils and compressors can run $1,000 to $3,000 or more. See our <a href=\"ac-repair-cost.html\">full AC repair cost guide</a>."),
        ("Can I get same-day AC repair?",
         "Often, yes. Many HVAC companies keep same-day slots in summer, and some run 24/7 emergency service at a higher after-hours rate. Calling early in the morning gives you the best chance of a same-day visit."),
        ("What should I check before calling an AC repair company?",
         "Confirm the thermostat is set to Cool and below room temperature, check the breakers for the indoor and outdoor units, replace a dirty air filter, and make sure the outdoor unit isn't blocked. Our <a href=\"ac-not-cooling.html\">AC not cooling checklist</a> walks through each step safely."),
        ("Is it worth repairing an old air conditioner?",
         "A common rule of thumb is to multiply the system's age by the repair cost. If the result is over about $5,000, replacement usually makes more sense. Read <a href=\"repair-or-replace-ac.html\">repair or replace</a> for the full decision guide."),
        ("Do AC repair companies charge for an estimate?",
         "Most charge a service call or diagnostic fee, typically around $75 to $200, and many apply it to the repair if you go ahead. Ask about this on the phone before booking."),
    ]
    pages.append({
        "slug": "index.html",
        "title": "AC Repair Near Me: Find Fast, Fair Air Conditioner Repair (2026 Guide)",
        "description": "Need AC repair near you? Find licensed local HVAC technicians, see 2026 repair costs, try a 5-minute safety checklist, and learn how to avoid overpaying.",
        "h1": "AC Repair Near Me",
        "faqs": home_faqs,
        "head_247": True,
        "body": f"""
<section class="hero"><div class="wrap">
  <div>
    <h1>AC repair near me, without the runaround</h1>
    <p class="lead">One call connects you with a licensed technician in your area. Before you dial, see what a fair price looks like and try the simple checks. Some "broken" ACs are fixed in five minutes.</p>
    {finder("a")}
  </div>
  <div class="hero-side">
    {hero_art}
  </div>
</div>
{proof_html}
</section>

<section class="section"><div class="wrap">
  <h2>What's going on with your system?</h2>
  <p class="sub">Red-orange guides are about cooling, blue ones about heating, and violet ones cover both.</p>
  <div class="topics">
    <a class="topic cool" href="ac-not-cooling.html"><h3>My AC runs but won't cool</h3><p>A safe 8-step checklist to try before you pay for a service call.</p></a>
    <a class="topic cool" href="emergency-ac-repair.html"><h3>I need emergency AC repair</h3><p>When to call right now, what after-hours visits cost, and how to stay safe in the heat.</p></a>
    <a class="topic heat" href="furnace-repair.html"><h3>My furnace isn't working</h3><p>Safe checks, common causes and what furnace repairs cost.</p></a>
    <a class="topic cool" href="ac-repair-cost.html"><h3>How much will this cost?</h3><p>2026 prices for capacitors, refrigerant, motors, coils and compressors.</p></a>
    <a class="topic" href="how-to-choose-an-ac-repair-company.html"><h3>Who should I call?</h3><p>How to vet an HVAC company in 10 minutes, plus red flags to avoid.</p></a>
    <a class="topic" href="repair-or-replace-ac.html"><h3>Repair or replace?</h3><p>Use the $5,000 rule and a few other checks to decide.</p></a>
    <a class="topic" href="diy-ac-furnace-repair.html"><h3>Can I fix it myself?</h3><p>Filters, drain lines, flame sensors and resets you can safely do in under an hour.</p></a>
    <a class="topic" href="hvac-serial-number-lookup.html"><h3>How old is my AC?</h3><p>Type in the serial number from the label and see the year it was made.</p></a>
  </div>
</div></section>

<section class="section alt"><div class="wrap">
  <h2>AC &amp; furnace repair by city</h2>
  <p class="sub">Local guides for 50 U.S. metros where air conditioners and furnaces work hardest, each with a direct line to a technician in that area. Tap a city to open its guide; dot color shows the average July high.</p>
  {usmap}
  <div class="region-grid">{city_grid}</div>
  <p><a href="ac-repair-cities.html">See all 50 cities with their climate data</a></p>
</div></section>

<section class="section"><div class="wrap prose">
  <h2>How to get AC repair near you, step by step</h2>
  <ol class="steps">
    <li>Rule out the easy stuff. Look at the thermostat, the breakers and the air filter, and walk out to the outdoor unit. Our <a href="ac-not-cooling.html">no-cooling checklist</a> takes about five minutes and is safe for anyone.</li>
    <li>If that doesn't fix it, call. The button on this page connects you with an AC repair technician near you. Local companies usually arrive faster and stand behind their work.</li>
    <li>Whoever you hire, you want a steady stream of recent reviews, a current state contractor license, and proof of insurance. See <a href="how-to-choose-an-ac-repair-company.html">how to choose an AC repair company</a>.</li>
    <li>On the phone, ask four things. What's the diagnostic fee? Is it credited toward the repair? Do you charge flat-rate or hourly? When is your first opening?</li>
    <li>Get the diagnosis and the price in writing before any work starts. For anything over about $1,000, it's reasonable to get a second opinion.</li>
  </ol>
</div></section>

<section class="section"><div class="wrap prose">
  <h2>Typical AC repair costs at a glance</h2>
  <p>A typical repair runs somewhere around $150 to $650. What actually broke matters more than anything else:</p>
  <div class="table-scroll"><table>
    <tr><th>Repair</th><th>Typical range</th></tr>
    <tr><td>Service call / diagnostic</td><td>$75 to $200</td></tr>
    <tr><td>Capacitor replacement</td><td>$100 to $400</td></tr>
    <tr><td>Clogged condensate drain line</td><td>$75 to $250</td></tr>
    <tr><td>Refrigerant recharge (after a leak is fixed)</td><td>$100 to $600</td></tr>
    <tr><td>Fan motor</td><td>$200 to $700</td></tr>
    <tr><td>Compressor replacement</td><td>$1,000 to $3,000+</td></tr>
  </table></div>
  <p>Full breakdown with sources: <a href="ac-repair-cost.html">AC repair costs</a></p>

  <h2>Signs you need AC repair</h2>
  <ul class="checklist">
    <li>Air from the vents is warm or only slightly cool</li>
    <li>The outdoor unit hums but the fan doesn't spin</li>
    <li>Ice on the refrigerant lines or indoor coil</li>
    <li>Water pooling around the indoor unit or furnace</li>
    <li>Breaker trips repeatedly when the AC starts</li>
    <li>Short cycling: the system turns on and off every few minutes</li>
    <li>Grinding, squealing, banging or clicking noises</li>
    <li>A burning or electrical smell (turn the system off and call a pro)</li>
  </ul>

  <div class="warn"><strong>A word on safety:</strong> air conditioners run on high-voltage power, and the capacitor inside the outdoor unit can hold a dangerous charge even with the power off. Leave anything behind a panel, plus all refrigerant work, to a licensed technician.</div>

  <h2>Why "near me" matters for AC repair</h2>
  <p>A company down the road can usually be at your door today or tomorrow. They've worked on the same kinds of systems your neighbors have, and they can't afford a bad name in a town where word gets around. They also know the local climate: a system in Phoenix works far harder than one in Portland, and that affects which parts wear out first.</p>
  <p>That said, closest isn't always best. If a shop 20 minutes further out has better reviews and straighter answers on price, the extra drive is usually worth it.</p>

  <!--FAQ-->
</div></section>
""",
    })

    # ------------------------------------------------------------------ COST
    cost_faqs = [
        ("What is the average cost of AC repair in 2026?",
         "Published cost surveys put the national average for a common central AC repair at roughly $350 to $430, with most jobs landing between about $150 and $650."),
        ("Why is my AC repair quote so high?",
         "Large quotes usually involve the compressor, an evaporator or condenser coil, or a refrigerant leak, which need expensive parts plus several hours of skilled labor. Ask for the part name and price in writing, and get a second opinion for anything above $1,000."),
        ("Does a warranty cover AC repair?",
         "Manufacturer warranties usually cover parts (often 5 to 10 years if the unit was registered) but not labor. Check your paperwork or the manufacturer's website with your model and serial number before the technician arrives."),
        ("Is refrigerant recharge a sign of a leak?",
         "Yes. A working AC is a sealed system and shouldn't need topping up. If a company offers to 'just add refrigerant' every summer without finding the leak, you'll keep paying for the same problem."),
        ("Is AC repair cheaper in the off-season?",
         "Often. Companies are less busy in spring and fall, so you're less likely to pay overtime or emergency rates, and many run tune-up specials then."),
    ]
    pages.append({
        "slug": "ac-repair-cost.html", "tone": "var(--warm)",
        "article": True, "crumb": "AC Repair Cost",
        "title": "AC Repair Cost (2026): Prices for Every Common Repair",
        "description": "How much does AC repair cost in 2026? See price ranges for capacitors, refrigerant, fan motors, coils and compressors, plus what raises the bill and how to save.",
        "h1": "How much does AC repair cost in 2026?",
        "faqs": cost_faqs,
        "body": article("AC Repair Cost", "How much does AC repair cost in 2026?",
            "Figure on <strong>$150 to $650</strong> for most central AC repairs. The big cost surveys put the national average somewhere around <strong>$350 to $430</strong>. A capacitor swap often comes in under $300. A compressor or coil is the bad news end of the scale, at $1,000 to $3,000 or more.",
            """
<nav class="toc" aria-label="Contents"><strong>On this page</strong><ol>
<li><a href="#by-repair">Cost by type of repair</a></li>
<li><a href="#by-system">Cost by type of AC</a></li>
<li><a href="#factors">What raises (or lowers) the price</a></li>
<li><a href="#save">How to save on AC repair</a></li>
<li><a href="#faq">FAQ</a></li></ol></nav>

<h2 id="by-repair">AC repair cost by type of repair</h2>
<p>These ranges include parts and labor and combine figures from several national cost surveys (listed at the bottom of this page). Your local price may be higher or lower.</p>
<div class="table-scroll"><table>
<tr><th>Repair</th><th>Typical cost</th><th>Notes</th></tr>
<tr><td>Service call / diagnostic</td><td>$75 to $200</td><td>Often credited toward the repair.</td></tr>
<tr><td>Tune-up / maintenance visit</td><td>$70 to $200</td><td>Cleaning, checks and minor adjustments.</td></tr>
<tr><td>Clogged condensate drain line</td><td>$75 to $250</td><td>Common cause of water leaks and shut-offs.</td></tr>
<tr><td><a href="ac-capacitor-replacement-cost.html">Capacitor replacement</a></td><td>$100 to $400</td><td>One of the most frequent repairs; the part itself is cheap.</td></tr>
<tr><td>Contactor or relay</td><td>$100 to $450</td><td>Switches the compressor and fan on and off.</td></tr>
<tr><td>Thermostat repair or replacement</td><td>$100 to $500</td><td>Smart thermostats sit at the high end.</td></tr>
<tr><td>Circuit board</td><td>$150 to $700</td><td>More common on newer, variable-speed systems.</td></tr>
<tr><td>Refrigerant recharge</td><td>$100 to $600</td><td>Older R-22 systems cost much more to recharge.</td></tr>
<tr><td>Refrigerant leak repair</td><td>$200 to $1,500</td><td>Includes finding and fixing the leak.</td></tr>
<tr><td>Condenser fan motor</td><td>$200 to $700</td><td>Outdoor fan that won't spin.</td></tr>
<tr><td>Blower motor</td><td>$300 to $900</td><td>Indoor fan that moves air through your ducts.</td></tr>
<tr><td>Evaporator coil</td><td>$1,000 to $2,900</td><td>Labor-heavy; check your parts warranty.</td></tr>
<tr><td><a href="ac-compressor-replacement-cost.html">Compressor replacement</a></td><td>$1,000 to $3,000+</td><td>The most expensive repair. Often triggers a replace decision.</td></tr>
</table></div>

<h2 id="by-system">AC repair cost by type of system</h2>
<div class="table-scroll"><table>
<tr><th>System</th><th>Typical repair cost</th></tr>
<tr><td>Central air conditioner</td><td>$150 to $650 for common repairs</td></tr>
<tr><td>Ductless mini-split</td><td>$250 to $900 for common repairs</td></tr>
<tr><td>Window unit</td><td>$75 to $350 (often cheaper to replace)</td></tr>
<tr><td>Portable AC</td><td>$80 to $350</td></tr>
</table></div>

<h2 id="factors">What raises or lowers the price</h2>
<h3>The part that failed</h3>
<p>Nothing moves the price more. A capacitor costs a tech a few dollars. A compressor can be over a thousand before anyone picks up a wrench.</p>
<h3>When you call</h3>
<p>Nights, weekends, holidays and peak heat waves often carry an after-hours or emergency premium. If your home is safe, booking the next regular appointment can save a meaningful amount.</p>
<h3>Where you live</h3>
<p>Labor rates are higher in expensive metro areas and in states with long cooling seasons, where technicians are in demand.</p>
<h3>Refrigerant type</h3>
<p>Systems that use R-22 (generally installed before 2010) are costly to recharge because that refrigerant is no longer produced. Newer systems use R-410A or lower-impact refrigerants such as R-454B and R-32.</p>
<h3>Warranty status</h3>
<p>If the manufacturer's parts warranty still applies, you may only pay for labor and refrigerant, which can cut a major repair bill substantially.</p>

<h2 id="save">How to save on AC repair</h2>
<ul class="checklist">
<li>Run through the <a href="ac-not-cooling.html">no-cooling checklist</a> first. A tripped breaker or clogged filter costs nothing to fix.</li>
<li>Ask whether the diagnostic fee is credited toward the repair.</li>
<li>Get the diagnosis, part name and price in writing before approving work.</li>
<li>For repairs over about $1,000, get a second quote.</li>
<li>Find your model and serial number and check the warranty before the visit.</li>
<li>Book an annual tune-up in spring, when companies are less busy.</li>
</ul>
<p>If the quote is large and your system is older, read <a href="repair-or-replace-ac.html">repair or replace</a> before deciding.</p>

<h2>Repair costs in your city</h2>
<p>Prices shift with local labor rates and climate. In desert cities, heat-worn capacitors and fan motors make up most bills. Along the Gulf Coast, it's more often clogged drains and frozen coils. Our city guides break this down locally:</p>
""" + city_links(big, "AC repair costs in {n}") + """
<p><a href="ac-repair-cities.html">See all 50 cities</a></p>

<h3>Sources</h3>
<ul class="sources">
<li><a href="https://www.fixr.com/costs/central-air-conditioner-repair" rel="nofollow noopener" target="_blank">Fixr: Central air conditioner repair cost</a></li>
<li><a href="https://homeguide.com/costs/ac-repair-cost" rel="nofollow noopener" target="_blank">HomeGuide: AC repair cost</a></li>
<li><a href="https://www.thisoldhouse.com/heating-cooling/air-conditioner-repair-cost" rel="nofollow noopener" target="_blank">This Old House: Air conditioner repair cost</a></li>
<li><a href="https://www.trane.com/residential/en/resources/blog/air-conditioning-repair-cost/" rel="nofollow noopener" target="_blank">Trane: Air conditioning repair cost</a></li>
<li><a href="https://www.thumbtack.com/p/air-conditioner-repair-cost" rel="nofollow noopener" target="_blank">Thumbtack: Central AC repair cost</a></li>
<li><a href="https://www.angi.com/cost/heating-and-cooling/repair-an-ac-unit" rel="nofollow noopener" target="_blank">Angi: AC repair cost</a></li>
</ul>
"""),
    })

    # ------------------------------------------------------------------ NOT COOLING
    nc_faqs = [
        ("Why is my AC running but not cooling?",
         "The most common causes are a thermostat set wrong, a dirty air filter, a tripped breaker on the outdoor unit, a blocked or dirty outdoor coil, a frozen indoor coil, a failed capacitor, or low refrigerant from a leak. The first four you can check yourself."),
        ("How long should my AC take to cool the house?",
         "A healthy system usually lowers the indoor temperature by about 1 degree every 20 to 30 minutes. On very hot afternoons it may only hold steady, which can be normal if the house is staying around 15 to 20 degrees below the outdoor temperature."),
        ("Why is there ice on my AC lines?",
         "Ice usually means restricted airflow (a dirty filter or closed vents) or low refrigerant. Turn cooling off and run the fan only so it thaws, replace the filter, and call a technician if it ices up again."),
        ("Can I add refrigerant to my AC myself?",
         "No. In the US, handling refrigerant requires EPA Section 608 certification, and low refrigerant means there's a leak that needs to be found and repaired."),
    ]
    pages.append({
        "slug": "ac-not-cooling.html", "tone": "var(--hot)",
        "article": True, "crumb": "AC Not Cooling",
        "title": "AC Running But Not Cooling? 8 Safe Checks Before You Call for Repair",
        "description": "AC blowing warm air? Try these 8 safe, 5-minute checks: thermostat, breakers, filter, outdoor unit, frozen coil and drain switch. Learn when to call a pro.",
        "h1": "AC running but not cooling? Try these 8 checks first",
        "faqs": nc_faqs,
        "body": article("AC Not Cooling", "AC running but not cooling? Try these 8 checks first",
            "Start with the boring stuff: thermostat, breakers, filter, outdoor unit. A lot of no-cooling calls end right there. If the fan on the outdoor unit won't spin, there's ice on the lines, or something smells burnt, stop and call a licensed tech.",
            """
<div class="warn"><strong>Stay safe.</strong> Don't open electrical panels on the indoor or outdoor unit. The capacitor can store a dangerous charge even when the power is off. Everything below is safe for a homeowner to do.</div>

<ol class="steps">
<li>Start at the thermostat. Make sure it's set to <em>Cool</em> (not Fan or Heat), the set temperature is a few degrees below the room temperature, and the fan is on <em>Auto</em>. Replace the batteries if the screen is blank or dim.</li>
<li>Next, the breakers. Your AC usually has two: one for the indoor air handler or furnace and a double breaker for the outdoor unit. If one has tripped, reset it once. If it trips again, leave it off and call a pro.</li>
<li>Then the outdoor disconnect. Near the outdoor unit there's a small box with a pull-out block or switch. Make sure it's fully seated or switched on.</li>
<li>Pull the air filter. A clogged one chokes airflow, which reduces cooling and can freeze the indoor coil. If you can't see light through it, replace it.</li>
<li>Go look at the outdoor unit. Is the fan on top spinning when the AC runs? Clear away leaves, grass and anything within about two feet. If the unit hums but the fan doesn't turn, switch it off. That's often a failed capacitor or motor.</li>
<li>Look for ice. Frost on the copper lines or indoor coil means the system is struggling. Set the thermostat to Off and the fan to On for a few hours to thaw it, then try again with a fresh filter.</li>
<li>Check the drain. Many systems have a float switch that shuts the AC off if the drain backs up. If there's water in the drain pan, the line may be clogged.</li>
<li>Open up the vents. Closing too many supply vents or blocking return grilles reduces airflow and cooling.</li>
</ol>

<p>In humid cities, clogged drains and frozen coils cause a big share of no-cooling calls. See local tips for <a href="ac-repair-houston-tx.html">Houston</a>, <a href="ac-repair-new-orleans-la.html">New Orleans</a>, <a href="ac-repair-miami-fl.html">Miami</a> and <a href="ac-repair-tampa-fl.html">Tampa</a>.</p>

<h2>When to stop and call for AC repair</h2>
<ul class="checklist">
<li>The breaker trips again after one reset</li>
<li>The outdoor unit hums, buzzes or clicks but the fan won't spin</li>
<li>Ice returns after thawing with a clean filter</li>
<li>You smell burning or see scorch marks</li>
<li>You hear grinding, banging or loud squealing</li>
<li>The system is running but air is warm after all checks</li>
</ul>
<p>Not sure what it might cost? See typical prices in our <a href="ac-repair-cost.html">AC repair cost guide</a>.</p>

<h2>Common causes a technician will look for</h2>
<div class="table-scroll"><table>
<tr><th>Symptom</th><th>Likely cause</th></tr>
<tr><td>Outdoor fan not spinning, unit humming</td><td>Failed capacitor or condenser fan motor (see <a href="ac-capacitor-replacement-cost.html">capacitor costs</a>)</td></tr>
<tr><td>Nothing outside runs at all</td><td>Contactor, low-voltage wiring, or blown fuse (see <a href="outside-ac-unit-not-running.html">outside unit not running</a>)</td></tr>
<tr><td>Ice on lines, weak cooling</td><td>Restricted airflow or low refrigerant (see <a href="ac-frozen.html">AC frozen</a>)</td></tr>
<tr><td>Cools a little, runs constantly</td><td>Dirty coils, low refrigerant, or undersized system</td></tr>
<tr><td>Turns on and off every few minutes</td><td>Short cycling: thermostat, oversizing, or overheating</td></tr>
<tr><td>Water around indoor unit</td><td>Clogged condensate line or failed condensate pump (see <a href="ac-leaking-water.html">AC leaking water</a>)</td></tr>
</table></div>
"""),
    })

    # ------------------------------------------------------------------ EMERGENCY
    em_faqs = [
        ("Is a broken AC an emergency?",
         "It can be. Treat it as urgent when indoor temperatures are rising into the high 80s or above and someone in the home is elderly, an infant, pregnant, or has a health condition, or when you smell burning or see sparks."),
        ("How much does emergency AC repair cost?",
         "Expect the normal repair price plus an after-hours premium. Many companies charge a higher service call fee, sometimes double, for nights, weekends and holidays. Ask for the after-hours fee before you book."),
        ("Are there 24-hour AC repair companies near me?",
         "In most metro areas, yes. Search for '24 hour AC repair' plus your city, and confirm on the phone that a technician, not just an answering service, is available tonight."),
    ]
    pages.append({
        "slug": "emergency-ac-repair.html", "tone": "var(--hot)",
        "article": True, "crumb": "Emergency AC Repair",
        "title": "Emergency AC Repair Near Me: 24/7 Help, Costs & What to Do Now",
        "description": "AC out in a heat wave? Learn when it's a true emergency, how to find 24-hour AC repair near you, what after-hours service costs, and how to stay cool meanwhile.",
        "h1": "Emergency AC repair: what to do right now",
        "faqs": em_faqs,
        "body": article("Emergency AC Repair", "Emergency AC repair: what to do right now",
            "Smell burning or see sparks? Shut the system off at the thermostat and the breaker. If the house is getting dangerously hot, get kids, older relatives and anyone with health problems somewhere cool first. Then find a 24-hour HVAC company. If someone is showing signs of heat illness, call 911.",
            """
<h2>Is it a true emergency?</h2>
<p>Call for same-day or after-hours service if any of these apply:</p>
<ul class="checklist">
<li>Burning smell, smoke, sparks or a breaker that won't stay on</li>
<li>Indoor temperature climbing into the high 80s °F or higher</li>
<li>Someone at home who is elderly, an infant, pregnant, or medically vulnerable</li>
<li>Water leaking onto ceilings or floors</li>
</ul>
<p>If none apply, booking the first regular appointment usually saves you the after-hours premium.</p>

<div class="warn"><strong>Heat illness warning signs</strong> include heavy sweating, dizziness, nausea, headache, confusion and a fast pulse. Move the person somewhere cool and call 911 if symptoms are severe or include confusion or fainting.</div>

<h2>How to find emergency AC repair near you</h2>
<ol class="steps">
<li>Tap the call button on this page, or search "24 hour AC repair" with your city.</li>
<li>Ask: "Can a technician come today, and what's your after-hours service fee?"</li>
<li>Confirm they're licensed and insured. Emergencies are when low-quality operators get hired in a hurry.</li>
<li>Have your system's make, model and age ready, plus a short description of what's happening.</li>
</ol>

<h2>Staying cool until the technician arrives</h2>
<ul class="checklist">
<li>Close blinds and curtains on sun-facing windows.</li>
<li>Use fans to move air, and spend time in the lowest, coolest room.</li>
<li>Drink water regularly and avoid using the oven or dryer.</li>
<li>Take a cool shower, or go to a cooling center, library or mall in extreme heat.</li>
<li>Run a window or portable unit in one room if you have one.</li>
</ul>

<h2>What emergency AC repair costs</h2>
<p>You'll pay the normal price of the repair (see our <a href="ac-repair-cost.html">AC repair cost guide</a>) plus a higher after-hours service fee. Ask for that fee up front, and ask whether it's credited toward the repair.</p>
<p>In a dry climate with cool nights, you can sometimes wait for regular hours. See our tips for <a href="ac-repair-albuquerque-nm.html#emergency">emergency AC repair in Albuquerque</a>.</p>

<h2>Where a dead AC is most dangerous</h2>
<p>In the hottest metros, summer nights barely cool off, so a house without AC keeps heating up overnight. Each of these guides has a local number and tips for that area:</p>
""" + city_links(hottest, "Emergency AC repair in {n}, {st}") + """
"""),
    })

    # ------------------------------------------------------------------ CHOOSE
    ch_faqs = [
        ("Should an AC repair technician be licensed?",
         "In most US states, HVAC contractors must hold a state or local license, and anyone handling refrigerant needs EPA Section 608 certification. You can usually verify a license on your state's contractor licensing board website."),
        ("Should I pay upfront for AC repair?",
         "Paying a modest diagnostic fee at the visit is normal. Be wary of large upfront payments for ordinary repairs. Pay when the work is done, by card if possible, against a written invoice."),
        ("How many quotes should I get?",
         "For small repairs under a few hundred dollars, one reputable company is fine. For anything over about $1,000, or any recommendation to replace the system, get at least two quotes."),
    ]
    pages.append({
        "slug": "how-to-choose-an-ac-repair-company.html", "tone": "var(--mild)",
        "article": True, "crumb": "Choosing an AC Repair Company",
        "title": "How to Choose an AC Repair Company Near You (Checklist + Red Flags)",
        "description": "How to pick a trustworthy AC repair company: what to check in 10 minutes, the questions to ask on the phone, and the red flags that signal overcharging.",
        "h1": "How to choose an AC repair company you can trust",
        "faqs": ch_faqs,
        "body": article("Choosing an AC Repair Company", "How to choose an AC repair company you can trust",
            "Pick three local companies with plenty of recent reviews. Check that each one is licensed and insured. On the phone, ask what the diagnostic fee is and how they price the work. Then don't okay anything until you have a written estimate.",
            """
<h2>The 10-minute vetting checklist</h2>
<ul class="checklist">
<li><strong>License:</strong> Look the company up on your state contractor licensing board.</li>
<li><strong>Insurance:</strong> Ask for proof of general liability and workers' comp.</li>
<li><strong>Reviews:</strong> Look for many reviews over several years, and read the negative ones to see how the company responded.</li>
<li><strong>Real address:</strong> A physical local address and a working phone line.</li>
<li><strong>Clear pricing:</strong> They explain the diagnostic fee and whether they charge flat-rate or hourly.</li>
<li><strong>Warranty:</strong> They guarantee their labor, typically for at least 30 to 90 days, sometimes a year.</li>
</ul>

<h2>Questions to ask on the phone</h2>
<ol class="steps">
<li>What is your service call or diagnostic fee, and is it credited toward the repair?</li>
<li>Do you use flat-rate pricing or charge by the hour?</li>
<li>Do you work on my brand and type of system?</li>
<li>What warranty do you give on parts and labor?</li>
<li>When is your first available appointment, and is there an after-hours fee?</li>
</ol>

<h2>Red flags</h2>
<ul>
<li>Pressure to replace the whole system before a proper diagnosis.</li>
<li>Offering to "top off" refrigerant every year without finding the leak.</li>
<li>No written estimate, or a price that changes after the work starts.</li>
<li>Can't or won't provide a license number.</li>
<li>Cash-only, or a large deposit for a routine repair.</li>
<li>Scare tactics such as "this unit could explode" without a clear explanation.</li>
</ul>

<h2>Big-name franchise or local independent?</h2>
<p>Both can be excellent. Franchises often offer longer hours and standardized pricing; independent shops may be more flexible and less sales-driven. Judge each company on reviews, licensing and how clearly they explain the problem.</p>
"""),
    })

    # ------------------------------------------------------------------ REPAIR OR REPLACE
    rr_faqs = [
        ("How long does a central air conditioner last?",
         "Typically 12 to 17 years with regular maintenance, and less in hot, humid or coastal climates where systems run more."),
        ("What is the $5,000 rule for AC repair?",
         "Multiply the age of the system in years by the repair cost. If the result is over $5,000, replacing the system usually makes more financial sense than repairing it."),
        ("How much does a new AC cost?",
         "Replacing a central air conditioner, including installation, commonly costs around $3,000 to $7,500 or more depending on size, efficiency and region. Larger homes and high-efficiency systems can cost considerably more."),
    ]
    pages.append({
        "slug": "repair-or-replace-ac.html", "tone": "var(--mild)",
        "article": True, "crumb": "Repair or Replace",
        "title": "Repair or Replace Your AC? The $5,000 Rule and 5 Other Checks",
        "description": "Should you repair or replace your air conditioner? Use the $5,000 rule, check age, refrigerant type and efficiency, and see what a new AC costs in 2026.",
        "h1": "Should you repair or replace your AC?",
        "faqs": rr_faqs,
        "body": article("Repair or Replace", "Should you repair or replace your AC?",
            "Take the age of the system and multiply it by the repair quote. If you land over <strong>$5,000</strong>, replacing usually makes more sense. Same goes if the unit is 12 to 15 years old or older, runs on R-22, or needs a new compressor or coil.",
            """
<h2>The $5,000 rule</h2>
<p><strong>Age of system (years) × repair cost = your number.</strong></p>
<div class="table-scroll"><table>
<tr><th>Example</th><th>Math</th><th>Verdict</th></tr>
<tr><td>6-year-old AC, $300 capacitor</td><td>6 × $300 = $1,800</td><td>Repair</td></tr>
<tr><td>11-year-old AC, $450 fan motor</td><td>11 × $450 = $4,950</td><td>Borderline; consider the checks below</td></tr>
<tr><td>14-year-old AC, $1,800 compressor</td><td>14 × $1,800 = $25,200</td><td>Replace</td></tr>
</table></div>

<h2>Five more checks</h2>
<ol class="steps">
<li><strong>Age.</strong> Most central ACs last about 12 to 17 years. Past that, more repairs are likely. Not sure how old yours is? Use our <a href="hvac-serial-number-lookup.html">serial number lookup</a>.</li>
<li><strong>Refrigerant.</strong> If your system uses R-22, recharges are expensive and getting harder to source.</li>
<li><strong>Repair history.</strong> Two or more significant repairs in two years is a sign the system is wearing out.</li>
<li><strong>Energy bills.</strong> Rising bills with no change in use suggest falling efficiency. A newer, higher-SEER2 system can cut cooling costs.</li>
<li><strong>Comfort.</strong> Uneven temperatures, humidity problems or constant running can point to a system that's undersized or worn out.</li>
</ol>

<h2>Before you replace</h2>
<ul class="checklist">
<li>Get at least two replacement quotes, each with a load calculation (often called a Manual J).</li>
<li>Ask about federal tax credits, utility rebates and manufacturer promotions for efficient equipment, and check current eligibility, since these programs change.</li>
<li>Check the warranty on your current unit. A covered compressor can change the math.</li>
</ul>
<p>Cities often require a permit for a new system. See the local rules for <a href="ac-repair-raleigh-nc.html">Raleigh</a> and <a href="ac-repair-albuquerque-nm.html">Albuquerque</a>, including swapping a swamp cooler for refrigerated air.</p>
<p>See what individual repairs usually cost in our <a href="ac-repair-cost.html">AC repair cost guide</a>.</p>
"""),
    })


    # ------------------------------------------------------------------ FURNACE
    fu_faqs = [
        ("How much does furnace repair cost?",
         "Most furnace repairs cost roughly $125 to $500, with a national average around $300. A flame sensor or igniter is at the low end; a blower motor, inducer motor or control board costs more; and a heat exchanger can run $1,000 to $3,000."),
        ("Why does my furnace turn on and then shut off?",
         "A furnace that lights and then shuts down within seconds often has a dirty flame sensor. Other causes include a clogged filter that makes it overheat, or a blocked vent or condensate drain on high-efficiency models."),
        ("Is a cracked heat exchanger dangerous?",
         "Yes. A cracked heat exchanger can let carbon monoxide into your home. If a technician confirms one, stop using the furnace, and on an older unit replacement usually makes more sense than repair. Make sure you have working CO alarms."),
        ("How often should a furnace be serviced?",
         "Once a year, ideally in early fall before the heating season. A tune-up typically includes checking the igniter, flame sensor, heat exchanger, venting and safety controls."),
    ]
    pages.append({
        "slug": "furnace-repair.html", "tone": "var(--cold)",
        "article": True, "crumb": "Furnace Repair",
        "title": "Furnace Repair Near Me: Costs, Problems & Safe Checks (2026)",
        "description": "Furnace not heating? Try 6 safe checks, learn the most common causes, and see 2026 furnace repair costs for igniters, flame sensors, blower motors and heat exchangers.",
        "h1": "Furnace repair: what's wrong and what it costs",
        "faqs": fu_faqs,
        "body": article("Furnace Repair", "Furnace repair: what's wrong and what it costs",
            "Most furnace repairs land around <strong>$125 to $500</strong>. Before you call anyone, check the thermostat, the breaker and furnace switch, the filter and the vent pipes outside. If you smell gas or the CO alarm goes off, get out of the house first and call from outside.",
            """
<div class="warn"><strong>Gas or carbon monoxide?</strong> If you smell gas (rotten eggs), don't flip switches. Leave the house and call your gas utility or 911 from outside. If your CO alarm sounds, get everyone outside and call 911.</div>

<h2>6 safe checks before you call</h2>
<ol class="steps">
<li><strong>Thermostat:</strong> set to Heat, a few degrees above room temperature, with fresh batteries.</li>
<li><strong>Power:</strong> check the breaker, and the light-style switch on or near the furnace, which is easy to bump off by mistake.</li>
<li><strong>Filter:</strong> a clogged filter can make the furnace overheat and shut itself off. Replace it.</li>
<li><strong>Vent pipes:</strong> on high-efficiency furnaces, make sure the two PVC pipes outside aren't blocked by snow, ice or debris.</li>
<li><strong>Gas supply:</strong> if other gas appliances work, the supply is likely fine. Never try to relight a furnace that uses a hot-surface igniter by hand.</li>
<li><strong>Panel door:</strong> the furnace won't run if the blower door isn't seated properly on its safety switch.</li>
</ol>

<h2>Furnace repair costs by part</h2>
<div class="table-scroll"><table>
<tr><th>Repair</th><th>Typical cost</th><th>Common symptom</th></tr>
<tr><td>Flame sensor (clean or replace)</td><td>$75 to $300</td><td>Lights, then shuts off within seconds</td></tr>
<tr><td>Hot-surface igniter</td><td>$150 to $450</td><td>Clicks or hums but never lights</td></tr>
<tr><td>Thermostat</td><td>$100 to $450</td><td>Doesn't call for heat or reads wrong</td></tr>
<tr><td>Control board</td><td>$300 to $800</td><td>Erratic behavior, error codes</td></tr>
<tr><td>Draft inducer motor</td><td>$400 to $1,100</td><td>Whine or rattle at startup</td></tr>
<tr><td>Blower motor</td><td>$300 to $900 (variable-speed motors cost more)</td><td>Burners light but little air at the vents</td></tr>
<tr><td>Gas valve</td><td>$300 to $1,000</td><td>No gas to burners</td></tr>
<tr><td>Heat exchanger</td><td>$1,000 to $3,000+</td><td>Found during inspection; CO risk</td></tr>
</table></div>
<p>After-hours and emergency calls cost more. Ask about the service fee before you book.</p>

<h2>Furnace or heat pump?</h2>
<p>In much of the South and West, homes heat with a <strong>heat pump</strong>, the same outdoor unit that cools in summer. Common heat pump problems include a unit that blows cool air in heat mode, an outdoor unit encased in ice, or backup heat strips that run constantly and drive up bills. Gas furnaces are more common in colder regions. See our <a href="heat-pump-repair.html">heat pump repair guide</a>, or your <a href="ac-repair-cities.html">city's page</a> for what's typical where you live.</p>
<p>Furnace running but the air is cold? See <a href="furnace-blowing-cold-air.html">furnace blowing cold air</a>.</p>

<h2>Furnace repair in cold-weather cities</h2>
<p>Where January nights average below 20°F, a furnace failure can't wait. These city guides cover the problems that show up most in each one, like snow-blocked vents in the Great Lakes and old boilers in Chicago and the Northeast:</p>
""" + city_links(coldest, "Furnace repair in {n}") + """

<h2>Repair or replace your furnace?</h2>
<p>The same <a href="repair-or-replace-ac.html">$5,000 rule</a> applies: multiply the furnace's age by the repair cost. Over $5,000, replacement usually makes more sense. A cracked heat exchanger on an older furnace almost always means replacement.</p>

<h3>Sources</h3>
<ul class="sources">
<li><a href="https://filterbuy.com/resources/winter/furnace-repair-cost" rel="nofollow noopener" target="_blank">Filterbuy: Furnace repair cost</a></li>
<li><a href="https://www.angi.com/articles/how-much-does-common-furnace-repair-cost.htm" rel="nofollow noopener" target="_blank">Angi: Average furnace repair cost</a></li>
<li><a href="https://modernize.com/hvac/furnace/repair-cost" rel="nofollow noopener" target="_blank">Modernize: Furnace repair cost</a></li>
<li><a href="https://www.inchcalculator.com/furnace-repair-cost-guide/" rel="nofollow noopener" target="_blank">Inch Calculator: Furnace repair cost guide</a></li>
</ul>
""", cta_text="Call now to be connected with a licensed heating technician in your area."),
    })

    # ------------------------------------------------------------------ ABOUT / PRIVACY / 404
    pages.append({
        "slug": "about.html", "article": True, "crumb": "About",
        "title": "About AC Repair Near Me & Our Editorial Policy",
        "description": "Who we are, how we research AC repair prices and advice, and how this site is funded.",
        "h1": "About AC Repair Near Me",
        "body": """<article class="article"><div class="crumbs"><a href="index.html">Home</a> › About</div>
<h1>About AC Repair Near Me</h1>
<p>AC Repair Near Me is an independent guide for homeowners and renters whose air conditioning has stopped working. We aren't an HVAC contractor. Our job is to help you understand the problem, know what a fair price looks like, and connect you with a qualified local technician quickly. Calls to our number are answered by or forwarded to independent, licensed HVAC providers.</p>
<h2>How we research</h2>
<p>Cost ranges are compiled from multiple published national cost surveys and manufacturer resources, which we cite on each page. We review prices at least once a year and note the update date at the top of every guide.</p>
<h2>Safety</h2>
<p>We only recommend do-it-yourself steps that don't involve opening electrical panels or handling refrigerant. Anything beyond that should be done by a licensed, insured professional.</p>
<h2>How we're funded</h2>
<p><!-- EDIT: describe your business model here, e.g. advertising, lead referrals or affiliate partners. Search engines and readers trust sites that are clear about this. -->This site may earn money from advertising or referral partnerships. That never changes the cost data or advice we publish.</p>
<h2>Contact</h2>
<p><!-- EDIT: add a real contact email -->Email: hello@acrepairnearme.com</p>
</article>""",
    })
    pages.append({
        "slug": "privacy.html", "article": True, "crumb": "Privacy",
        "title": "Privacy Policy | AC Repair Near Me",
        "description": "Privacy policy for acrepairnearme.com.",
        "h1": "Privacy policy",
        "robots": "noindex,follow",
        "body": f"""<article class="article"><div class="crumbs"><a href="index.html">Home</a> › Privacy</div>
<h1>Privacy policy</h1>
<p>Last updated {SITE["updated_human"]}.</p>
<p>This site doesn't ask you to create an account or collect form data. When you tap a call button, your phone places a call to the number shown. That call may be answered by or forwarded to an independent HVAC service provider, and call details (such as your phone number, time and duration) may be recorded by our call-tracking provider and shared with that provider so they can help you.</p>
<p>Our page footer shows Google's "Add to favorites" button, which loads a small script from Google (news.google.com) so you can add this site to your preferred sources in Google Search. Google may receive standard technical information, such as your IP address and browser details, when the button loads. Google's own <a href="https://policies.google.com/privacy" rel="noopener" target="_blank">privacy policy</a> covers how it uses that information.</p>
<p><!-- EDIT: list any analytics, advertising or lead-form tools you add (e.g. Google Analytics), what they collect, and how visitors can opt out. Have this reviewed for your situation. --></p>
<p>Questions: hello@acrepairnearme.com</p>
</article>""",
    })
    pages.append({
        "slug": "404.html", "crumb": "Not found",
        "title": "Page not found | AC Repair Near Me",
        "description": "This page could not be found.",
        "h1": "Page not found",
        "robots": "noindex,follow",
        "body": f"""<section class="hero"><div class="wrap"><h1>That page has melted away.</h1>
<p class="lead">Try one of our guides from the menu, or call now to reach AC repair near you.</p>{finder("a")}</div></section>""",
    })
    return pages
