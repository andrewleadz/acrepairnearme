"""Linkable data study: where ACs and furnaces work hardest (50 cities, NOAA 1991-2020 normals)."""
from tempcolor import temp_color

SLUG = "where-ac-works-hardest.html"


def _bar_chart(rows, key, label_fmt, vmax, color_fn, title, length=None):
    h_row, w_lab, w_bar = 30, 190, 560
    H = len(rows) * h_row + 10
    out = [f'<svg class="chart" viewBox="0 0 {w_lab + w_bar + 70} {H}" role="img" aria-label="{title}"><title>{title}</title>']
    for i, c in enumerate(rows):
        y = i * h_row + 4
        v = c[key]
        w = max(4, (length(v) if length else v) / vmax * w_bar)
        out.append(f'<text x="{w_lab - 10}" y="{y + 19}" text-anchor="end" font-size="15" font-weight="600" fill="#1C1A4A">{i + 1}. {c["name"]}, {c["st"]}</text>')
        out.append(f'<rect x="{w_lab}" y="{y + 3}" width="{w:.0f}" height="22" rx="5" fill="{color_fn(c)}"/>')
        out.append(f'<text x="{w_lab + w + 8:.0f}" y="{y + 19}" font-size="15" font-weight="800" fill="#1C1A4A">{label_fmt(v)}</text>')
    out.append("</svg>")
    return "".join(out)


def study_page(CITIES, site):
    for c in CITIES:
        c["july_avg"] = round((c["jh"] + c["jl"]) / 2, 1)
    hot = sorted(CITIES, key=lambda c: (-c["july_avg"], -c["jh"]))
    cold = sorted(CITIES, key=lambda c: (c["wl"], c["wh"]))
    hot_rank = {c["key"]: i + 1 for i, c in enumerate(hot)}
    cold_rank = {c["key"]: i + 1 for i, c in enumerate(cold)}

    hot_chart = _bar_chart(hot[:15], "july_avg", lambda v: f"{v:g}°F", 38, lambda c: temp_color(c["july_avg"]),
                           "Top 15 cities by average July temperature", length=lambda v: v - 60)
    cold_chart = _bar_chart(cold[:15], "wl", lambda v: f"{v}°F", 40, lambda c: temp_color(c["wl"]),
                            "Top 15 cities by coldest average January low", length=lambda v: 40 - v)
    full = "".join(
        f'<tr><td>{hot_rank[c["key"]]}</td><td><a href="{c["slug"]}">{c["name"]}, {c["st"]}</a></td>'
        f'<td>{c["jh"]}°F</td><td>{c["jl"]}°F</td><td><strong>{c["july_avg"]:g}°F</strong></td>'
        f'<td>{c["wl"]}°F</td><td>{cold_rank[c["key"]]}</td></tr>'
        for c in hot)
    p1, p2, p3 = hot[0], hot[1], hot[2]
    c1, c2, c3 = cold[0], cold[1], cold[2]
    warm_nights = [c for c in CITIES if c["jl"] >= 77]
    mild = sorted(CITIES, key=lambda c: c["july_avg"])[0]

    body = f"""<article class="article">
<div class="crumbs"><a href="index.html">Home</a> › Where ACs work hardest</div>
<h1>Where air conditioners and furnaces work hardest: 50 U.S. cities ranked</h1>
<div class="meta">Published {site['updated_human']} by the AC Repair Near Me editorial team</div>

<div class="tldr"><strong>Key findings</strong>
<ul>
<li><strong>{p1['name']}</strong> is the toughest place to be an air conditioner, with an average July temperature of {p1['july_avg']:g}°F (highs of {p1['jh']}°F, nights of {p1['jl']}°F). {p2['name']} ({p2['july_avg']:g}°F) and {p3['name']} ({p3['july_avg']:g}°F) follow.</li>
<li>In {len(warm_nights)} of the 50 cities, the average July night stays at 77°F or warmer, so ACs keep running long after sunset: {', '.join(c['name'] for c in sorted(warm_nights, key=lambda c: -c['jl']))}.</li>
<li><strong>{c1['name']}</strong> is hardest on furnaces, with an average January low of {c1['wl']}°F, ahead of {c2['name']} ({c2['wl']}°F) and {c3['name']} ({c3['wl']}°F).</li>
<li>The easiest summer on the list belongs to {mild['name']}, at an average July temperature of {mild['july_avg']:g}°F.</li>
</ul></div>

<p>Your air conditioner's workload depends less on the brand than on where you live. A unit in a city where July nights stay near 80°F runs almost around the clock, which wears out capacitors, fan motors and compressors years sooner. We ranked the 50 large metros covered on this site to show where cooling and heating equipment takes the most punishment.</p>

<h2>Where air conditioners work hardest</h2>
<p>Ranked by average July temperature: the midpoint of the normal July high and normal July low. We use the average instead of the high alone because warm nights matter. An AC that never gets to rest overnight works much harder than one that cools off after dark, even if the afternoon highs are similar.</p>
{hot_chart}
<p class="muted">Bars start at 60°F so the differences between cities are easier to see.</p>

<h2>Where furnaces work hardest</h2>
<p>Ranked by average January low, the coldest normal overnight temperature of the year. These are the cities where a furnace failure is most likely to become an emergency.</p>
{cold_chart}
<p class="muted">Longer bars mean colder nights. Bar length shows how far below 40°F the average January low falls.</p>

<h2>All 50 cities</h2>
<div class="table-scroll"><table>
<tr><th>AC rank</th><th>City</th><th>July high</th><th>July low</th><th>July avg</th><th>Jan low</th><th>Furnace rank</th></tr>
{full}
</table></div>

<h2>What this means for homeowners</h2>
<ul class="checklist">
<li><strong>In the top-ranked hot cities,</strong> expect parts like capacitors and contactors to fail sooner. A spring tune-up and clean outdoor coils matter more here than anywhere.</li>
<li><strong>Where nights stay warm,</strong> an undersized or aging system may never catch up on the hottest days. If yours runs nonstop and the house still warms up, have it checked.</li>
<li><strong>In the coldest cities,</strong> book a furnace inspection every fall, keep high-efficiency vent pipes clear of snow, and make sure carbon monoxide alarms work.</li>
<li><strong>Everywhere,</strong> knowing your system's age helps you decide between repairing and replacing. Use our <a href="hvac-serial-number-lookup.html">serial number lookup</a> to find out.</li>
</ul>

<h2>Methodology</h2>
<p>Temperatures are NOAA's official 1991 to 2020 U.S. Climate Normals for each city's primary weather station, compiled by Current Results, with El Paso and Albuquerque from National Weather Service climate data. "July avg" is the mean of the normal daily high and normal daily low for July. Cities were chosen from the largest U.S. metros, excluding mild Pacific Coast cities (Seattle, Portland, San Francisco, San Jose, Los Angeles, San Diego) and Honolulu. Ties are broken by the higher July high (AC ranking) or lower January high (furnace ranking). Normals describe typical conditions, not any single year, and heat waves can push real temperatures far above them.</p>

<h2>Use this data</h2>
<p>Journalists, bloggers and researchers are welcome to use these rankings and charts. Please credit <strong>AC Repair Near Me</strong> and link to this page:</p>
<pre class="cite-box">Source: AC Repair Near Me, "Where air conditioners and furnaces work hardest" (https://acrepairnearme.com/{SLUG})</pre>
<p>Questions about the data: hello@acrepairnearme.com</p>

<h3>Sources</h3>
<ul class="sources">
<li><a href="https://currentresults.com/Weather/US/average-city-temperatures-in-july.php" rel="noopener" target="_blank">Current Results: Average temperatures for large US cities in July (NOAA 1991 to 2020 normals)</a></li>
<li><a href="https://currentresults.com/Weather/US/average-city-temperatures-in-january.php" rel="noopener" target="_blank">Current Results: Average temperatures for large US cities in January</a></li>
<li><a href="https://www.ncei.noaa.gov/products/land-based-station/us-climate-normals" rel="noopener" target="_blank">NOAA NCEI: U.S. Climate Normals</a></li>
</ul>
</article>"""
    faqs = [
        ("Which U.S. city is hardest on air conditioners?",
         f"Among the 50 large cities we ranked, {p1['name']} is hardest on ACs, with an average July temperature of {p1['july_avg']:g}°F and July nights averaging {p1['jl']}°F."),
        ("Which U.S. city is hardest on furnaces?",
         f"{c1['name']}, where the average January low is {c1['wl']}°F, the coldest of the 50 cities we ranked."),
        ("Why do warm nights matter for air conditioners?",
         "When nights stay warm, the AC keeps running after sunset instead of resting. Longer run times mean more wear on the compressor, fan motors and electrical parts."),
    ]
    return {"slug": SLUG, "article": True, "crumb": "Where ACs work hardest", "tone": "var(--hot)",
            "title": "Where Air Conditioners Work Hardest: 50 U.S. Cities Ranked",
            "description": f"{p1['name']}, {p2['name']} and {p3['name']} top our ranking of where ACs work hardest, based on NOAA climate normals. Plus the 50 cities hardest on furnaces.",
            "h1": "Where air conditioners and furnaces work hardest", "faqs": faqs,
            "body": body.replace("</article>", "<!--FAQ--></article>")}
