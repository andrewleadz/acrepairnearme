"""Serial number lookup tool + brand guides (Carrier, Trane, Goodman, Lennox)."""

LOOKUP = "hvac-serial-number-lookup.html"

BRANDS = [
    dict(key="carrier", name="Carrier", slug="carrier-ac-serial-number-age.html",
         family="Carrier Global, which also makes Bryant and Payne. Those brands, along with older Day &amp; Night units, use the same serial number format, so this guide works for them too.",
         sister=["Bryant", "Payne", "Day &amp; Night"],
         fmt_rows=[("1-2", "Week made (01 to 52)", "32"), ("3-4", "Year made", "16 = 2016"), ("5", "Plant letter", "E"), ("6-10", "Production number", "54321")],
         example="3216E54321", example_out="the 32nd week of 2016, which is August",
         older="Carrier units built before the 1980s used other formats, some with letters for the year. If your serial doesn't start with four digits and a letter, the unit is probably more than 40 years old.",
         caution="Carrier and Lennox serials can look alike (four digits, a letter, five digits). Always go by the brand on the label: on a Carrier, the first two digits are the week, not a plant code.",
         label="On the outdoor unit, the data plate is usually on a side panel near the electrical connections. On a furnace or air handler, look inside the front access door.",
         lines="Carrier's residential equipment is sold in tiers. Infinity is the top line, Performance sits in the middle, and Comfort is the value line. Bryant and Payne units are built in the same factories with their own model names.",
         sources=[("Building Intelligence Center: Carrier HVAC age", "https://www.building-center.org/carrier/"),
                  ("HVAC School: Nomenclature and how to use it", "https://hvacrschool.com/nomenclature-and-how-to-use-it/")]),
    dict(key="trane", name="Trane", slug="trane-ac-serial-number-age.html",
         family="Trane Technologies, which also sells the American Standard brand. Trane and American Standard units share serial formats, so this guide works for both.",
         sister=["American Standard"],
         fmt_rows=[("1-2", "Year made (2010 and later)", "11 = 2011"), ("3-4", "Week made (01 to 52)", "24"), ("5-10", "Plant and production code", "1KADBB")],
         example="11241KADBB", example_out="the 24th week of 2011, which is June",
         older="From 2002 to 2009, Trane serials were 9 characters and started with a single digit for the year (8 = 2008), followed by two digits for the week. Before 2002, serials started with a letter that stood for the year. If yours starts with a letter, the unit is more than 24 years old.",
         caution="Trane's order is year first, then week. That's the reverse of Carrier, so a 2016 Trane and a 2016 Carrier have their date digits in opposite order.",
         label="Look for the nameplate on a side panel of the outdoor unit. Many newer Trane and American Standard labels also print the manufacture date directly, which saves you decoding anything.",
         lines="Trane's air conditioners are grouped into XV (variable-speed), XR and XL series, with higher numbers generally meaning higher efficiency. American Standard sells comparable equipment under its own names.",
         sources=[("Parts Town: Trane serial number lookup", "https://partstown.com/cm/resource-center/guides/gd2/trane-serial-number-lookup"),
                  ("Building Intelligence Center: Trane HVAC age", "https://www.building-center.org/trane/")]),
    dict(key="goodman", name="Goodman", slug="goodman-ac-serial-number-age.html",
         family="Goodman, which is owned by Daikin and also builds Amana and Janitrol equipment. Amana units made since the early 2000s use the same year-and-month format.",
         sister=["Amana", "Janitrol"],
         fmt_rows=[("1-2", "Year made", "16 = 2016"), ("3-4", "Month made (01 to 12)", "09 = September"), ("5-10", "Production number", "123456")],
         example="1609123456", example_out="September 2016",
         older="Older Amana equipment from before Goodman bought the brand used a different letter-based code. If your Amana serial starts with letters, the unit likely dates from the 1990s or earlier.",
         caution="A few online guides say digits 3-4 are the week. Goodman's own dealers and most references read them as the month, which is also why they never go above 12.",
         label="On outdoor units, the rating plate is usually on the side near the service valves or electrical panel. On furnaces and air handlers, it's inside the blower or burner door.",
         lines="Goodman is known as a value brand sold through independent contractors. Its air conditioners carry model names starting with GS (such as GSX), and Amana units are often positioned a step up with longer warranties.",
         sources=[("HVACDirect: How do I find my date of manufacture?", "https://hvacdirect.com/knowledge-base/how-do-i-find-my-date-of-manufacture-/"),
                  ("Building Intelligence Center: Goodman HVAC age", "https://www.building-center.org/goodman/")]),
    dict(key="lennox", name="Lennox", slug="lennox-ac-serial-number-age.html",
         family="Lennox International, which sells Lennox equipment mainly through its own dealer network.",
         sister=[],
         fmt_rows=[("1-2", "Plant code", "58"), ("3-4", "Year made", "93 = 1993"), ("5", "Month letter (A = January, no I)", "A = January"), ("6-10", "Production number", "12930")],
         example="5893A12930", example_out="January 1993",
         older="Lennox has used this format since 1973. Older units used short 3- or 4-digit codes.",
         caution="The first two digits on a Lennox are a plant code, not a date. The month letters skip I, so J is September, K is October, L is November and M is December.",
         label="The data tag on a Lennox outdoor unit is usually on the side panel by the electrical connections. Indoor units have it inside the access panel.",
         lines="Lennox sells three main tiers: the Dave Lennox Signature Collection at the top, then Elite, then Merit. Model names usually start with SL, EL or ML to match.",
         sources=[("Building Intelligence Center: Lennox HVAC age", "https://www.building-center.org/lennox/"),
                  ("Hunker: How to determine the month and year of manufacture on a Lennox AC", "https://www.hunker.com/13407247/how-to-determine-the-month-year-of-manufacture-on-a-lennox-ac-unit/")]),
]

MONTH_TABLE = "".join(f"<tr><td>{l}</td><td>{m}</td></tr>" for l, m in zip("ABCDEFGHJKLM", ["January","February","March","April","May","June","July","August","September","October","November","December"]))


def _age_section(name):
    return f"""<h2>What your {name}'s age tells you</h2>
<div class="table-scroll"><table>
<tr><th>Age</th><th>What it usually means</th></tr>
<tr><td>Under 10 years</td><td>Most repairs are worth doing. Check whether parts are still under warranty before you pay.</td></tr>
<tr><td>10 to 15 years</td><td>Repair smaller problems. For a big bill, use the <a href="repair-or-replace-ac.html">$5,000 rule</a> to decide.</td></tr>
<tr><td>15+ years</td><td>Past the typical lifespan of a central AC. Replacement usually makes more sense than a major repair.</td></tr>
</table></div>
<p>Units built before 2010 often use R-22 refrigerant, which is no longer made. Topping up an R-22 system is expensive, which pushes older units toward replacement.</p>"""


def _tldr(b):
    d = [r for r in b["fmt_rows"] if any(w in r[1] for w in ("Year", "Week", "Month"))][:2]
    pos = lambda r: ("digit " if "-" not in r[0] else "digits ") + r[0]
    what = lambda r: r[1].split(" (")[0].lower().replace(" made", "").replace("month letter", "a letter for the month")
    return (f" You can read the build date right off the serial number on most {b['name']} units: {what(d[0])} in {pos(d[0])}, "
            f"then {what(d[1])} in {pos(d[1])}. Example: <strong>{b['example']}</strong> = {b['example_out']}.")


def brand_page(b, finder):
    rows = "".join(f"<tr><td>{p}</td><td>{m}</td><td>{e}</td></tr>" for p, m, e in b["fmt_rows"])
    sis = ""
    if b["sister"]:
        sis = f"<p>The same format works for {', '.join(b['sister'][:-1]) + ' and ' + b['sister'][-1] if len(b['sister']) > 1 else b['sister'][0]} units.</p>"
    lennox_months = f"<h3>Lennox month letters</h3><div class=\"table-scroll\"><table><tr><th>Letter</th><th>Month</th></tr>{MONTH_TABLE}</table></div>" if b["key"] == "lennox" else ""
    faqs = [
        (f"How do I tell how old my {b['name']} AC is?",
         f"Find the serial number on the unit's data plate and decode it. For example, {b['example']} means {b['example_out']}. Or enter it in our <a href=\"{LOOKUP}?brand={b['key']}\">serial number lookup</a>."),
        (f"Where is the serial number on a {b['name']} unit?", b["label"]),
        (f"Is my {b['name']} still under warranty?",
         f"Most major brands, {b['name']} included, give a longer parts warranty (often 10 years) only if the unit was registered within a set time after installation, commonly 60 to 90 days. Labor usually isn't covered. Check {b['name']}'s warranty lookup on its website with your serial number."),
        (f"How long does a {b['name']} air conditioner last?",
         "Most central air conditioners last about 12 to 17 years with regular maintenance, regardless of brand. Hot, humid and coastal climates shorten that."),
    ]
    content = f"""
<h2>How to read a {b['name']} serial number</h2>
<p>{b['name']} is made by {b['family']}</p>
<div class="table-scroll"><table><tr><th>Digits</th><th>Meaning</th><th>Example ({b['example']})</th></tr>{rows}</table></div>
<p>So <strong>{b['example']}</strong> was made in <strong>{b['example_out']}</strong>.</p>
{sis}
{lennox_months}
<div class="warn"><strong>Watch out:</strong> {b['caution']}</div>

<div class="cta-box"><h3>Skip the decoding</h3><p>Type your serial number into our lookup and get the year it was made.</p>
<p><a class="btn" href="{LOOKUP}?brand={b['key']}">Look up my {b['name']} serial number</a></p></div>

<h3>Older {b['name']} units</h3>
<p>{b['older']}</p>

<h2>Finding the label</h2>
<p>{b['label']} The plate lists the model number, the serial number, the refrigerant type and electrical ratings. Take a photo of it before you call for service. It saves time on the phone and helps the technician bring the right parts.</p>

<h2>What the model number tells you</h2>
<p>The serial number gives you the date. The model number tells you what the unit is. On most brands, including {b['name']}, a two- or three-digit number inside the model shows the cooling capacity in thousands of BTUs: 24 or 024 is 2 tons, 36 or 036 is 3 tons, and 60 or 060 is 5 tons.</p>
<p>{b['lines']}</p>

{_age_section(b['name'])}

<h2>Getting your {b['name']} fixed</h2>
<p>Any licensed HVAC technician can work on {b['name']} equipment, though some dealers specialize in one brand and stock its parts. When you call, have the model and serial number ready, and ask whether the company works on {b['name']} systems often. For local help, see our <a href="ac-repair-cities.html">city guides</a>, or check our <a href="ac-not-cooling.html">troubleshooting checklist</a> first.</p>

<h2>Manuals and documents</h2>
<p>{b['name']} posts owner's manuals and product literature on its website. Search by the full model number from the data plate, since manuals differ between product versions.</p>

<!--FAQ-->

<h3>Other brands</h3>
<ul>{''.join(f'<li><a href="{o["slug"]}">{o["name"]} serial number and age guide</a></li>' for o in BRANDS if o['key'] != b['key'])}</ul>

<h3>Sources</h3>
<ul class="sources">{''.join(f'<li><a href="{u}" rel="nofollow noopener" target="_blank">{t}</a></li>' for t, u in b['sources'])}</ul>
"""
    return dict(slug=b["slug"], content=content, faqs=faqs,
                title=f"{b['name']} AC Serial Number Lookup: How Old Is My {b['name']}?",
                description=f"Decode a {b['name']} serial number to find the year your AC, heat pump or furnace was made. Format explained with examples, plus warranty and repair tips.",
                h1=f"How old is my {b['name']}? Reading {b['name']} serial numbers",
                tldr=_tldr(b),
                crumb=f"{b['name']} serial numbers")


LOOKUP_FAQS = [
    ("How do I find out how old my AC is?",
     "Read the serial number on the outdoor unit's data plate and decode the date digits for your brand, or enter it in the lookup above. Some newer labels print the manufacture date directly."),
    ("Where is the serial number on my air conditioner?",
     "On the metal or sticker data plate, usually on a side panel of the outdoor unit near the electrical connections. Indoor furnaces and air handlers have one inside the access door."),
    ("Why doesn't my serial number work in the lookup?",
     "Brands have changed formats over the years, and very old units use codes this tool doesn't read. Check the label for a printed manufacture date, or look at the brand guides on this page."),
    ("How old is too old for an air conditioner?",
     "Most central ACs last 12 to 17 years. Past about 15 years, replacing the unit usually makes more sense than a major repair."),
]


def lookup_page(finder):
    opts = ("<option value=\"\">Choose a brand</option>"
            "<option value=\"carrier\">Carrier</option><option value=\"bryant\">Bryant</option><option value=\"payne\">Payne</option>"
            "<option value=\"trane\">Trane</option><option value=\"american-standard\">American Standard</option>"
            "<option value=\"goodman\">Goodman</option><option value=\"amana\">Amana</option><option value=\"janitrol\">Janitrol</option>"
            "<option value=\"lennox\">Lennox</option>")
    tool = f"""
<form class="lookup" id="lookup" onsubmit="return runLookup()">
  <label for="lk-brand">Brand on the label</label>
  <select id="lk-brand" required>{opts}</select>
  <label for="lk-serial">Serial number</label>
  <input id="lk-serial" autocomplete="off" autocapitalize="characters" spellcheck="false" placeholder="e.g. 3216E54321" required>
  <button class="btn" type="submit">Find the year</button>
  <div id="lk-out" class="lookup-out" role="status" aria-live="polite"></div>
</form>
<script src="decoder.js"></script>
<script>
(function(){{var p=new URLSearchParams(location.search),b=p.get('brand');if(b){{var s=document.getElementById('lk-brand');s.value=b;}}}})();
var GUIDES={{carrier:'{BRANDS[0]['slug']}',bryant:'{BRANDS[0]['slug']}',payne:'{BRANDS[0]['slug']}',trane:'{BRANDS[1]['slug']}','american-standard':'{BRANDS[1]['slug']}',goodman:'{BRANDS[2]['slug']}',amana:'{BRANDS[2]['slug']}',janitrol:'{BRANDS[2]['slug']}',lennox:'{BRANDS[3]['slug']}'}};
function runLookup(){{
  var b=document.getElementById('lk-brand').value, s=document.getElementById('lk-serial').value, o=document.getElementById('lk-out');
  var r=decodeSerial(b,s), g=GUIDES[b]?' <a href="'+GUIDES[b]+'">See the full guide for this brand.</a>':'';
  if(!r.ok){{o.className='lookup-out bad';o.innerHTML='<strong>We couldn\\'t read that one.</strong> '+r.message+g;return false;}}
  var when=r.week?('week '+r.week+' of '+r.year+' (around '+r.month+')'):(r.month+' '+r.year);
  var verdict=r.age<10?'At this age, most repairs are worth doing. Check whether parts are still under warranty.':
              r.age<=15?'At this age, smaller repairs make sense. For a big bill, weigh <a href="repair-or-replace-ac.html">repair vs. replace</a>.':
              'That\\'s past the typical 12 to 17 year lifespan. For a major repair, replacement usually makes more sense.';
  var r22=r.year<2010?' Units built before 2010 often use R-22 refrigerant, which is no longer made and is expensive to recharge.':'';
  o.className='lookup-out good';
  o.innerHTML='<div class="lk-year">'+r.year+'</div><p><strong>Made in '+when+'</strong>, so it\\'s about <strong>'+r.age+' year'+(r.age===1?'':'s')+' old</strong>.</p><p class="lk-how">'+r.how+'</p><p>'+verdict+r22+'</p>'+g;
  if(window.gtag)gtag('event','serial_lookup',{{brand:b,year:r.year}});
  return false;
}}
</script>"""
    brand_rows = "".join(
        f"<tr><td><a href=\"{b['slug']}\">{b['name']}</a>{(' (also ' + ', '.join(b['sister']) + ')') if b['sister'] else ''}</td><td>{b['example']}</td><td>{b['example_out'][0].upper() + b['example_out'][1:]}</td></tr>"
        for b in BRANDS)
    content = f"""
{tool}

<h2>How serial number dates work, by brand</h2>
<p>Every major manufacturer hides the build date in the serial number, but each one does it differently. Here's an example for each brand the lookup supports:</p>
<div class="table-scroll"><table><tr><th>Brand</th><th>Example serial</th><th>Made in</th></tr>{brand_rows}</table></div>
<ul>
<li><strong>Carrier, Bryant, Payne:</strong> digits 1-2 are the week, digits 3-4 the year.</li>
<li><strong>Trane, American Standard:</strong> since 2010, digits 1-2 are the year and 3-4 the week. From 2002 to 2009, digit 1 is the year.</li>
<li><strong>Goodman, Amana, Janitrol:</strong> digits 1-2 are the year, 3-4 the month.</li>
<li><strong>Lennox:</strong> digits 1-2 are a plant code, 3-4 the year, and the 5th character is a letter for the month.</li>
</ul>

{_age_section("AC")}

<h2>Tips for reading the label</h2>
<ul class="checklist">
<li>Use the serial number, not the model number. The model number describes the unit's type and size.</li>
<li>Read it off the outdoor unit if you can. The indoor and outdoor parts are often different ages if one was replaced.</li>
<li>Check for a printed "MFG date" first. Many newer labels show it outright.</li>
<li>Take a photo of the whole plate before you call a technician.</li>
</ul>
<p>More brands are coming. If yours isn't listed, the date is usually printed somewhere on the label, or in the first four or five characters of the serial number.</p>

<!--FAQ-->
"""
    return dict(slug=LOOKUP, content=content, faqs=LOOKUP_FAQS,
                title="AC Serial Number Lookup: How Old Is My Air Conditioner?",
                description="Free AC serial number lookup. Enter a Carrier, Trane, Goodman, Lennox, Bryant, American Standard or Amana serial number to see the year your unit was made.",
                h1="How old is my AC? Serial number lookup",
                tldr=" Pick your brand, type the serial number from the unit's data plate, and the lookup tells you when it was made and what that age means for repairs.",
                crumb="Serial number lookup")
