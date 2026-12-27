"""DIY repair hub plus seven homeowner-safe guides.

Scope rule: only jobs a homeowner can do without opening electrical compartments or touching refrigerant.
Every guide has a "Stop and call a pro" box. Capacitors, contactors, refrigerant, gas valves and wiring
inside the outdoor unit are deliberately not covered step by step.
"""

HUB = "diy-ac-furnace-repair.html"


def _src(items):
    return '<h3>Sources</h3><ul class="sources">' + "".join(
        f'<li><a href="{u}" rel="nofollow noopener" target="_blank">{t}</a></li>' for t, u in items) + "</ul>"


def _meta(time, level, tools):
    return (f'<div class="diy-meta"><div><span>Time</span>{time}</div><div><span>Difficulty</span>{level}</div>'
            f'<div><span>You need</span>{tools}</div></div>')


def _stop(items):
    return ('<div class="stop"><strong>Stop and call a pro if:</strong><ul>' +
            "".join(f"<li>{i}</li>" for i in items) + "</ul></div>")


def _back():
    return f'<p class="diy-back">More fixes you can safely do yourself: <a href="{HUB}">DIY AC and furnace repair</a>.</p>'


GAS = ('<div class="warn"><strong>Smell gas?</strong> Don\'t touch the furnace, light switches or the thermostat. '
       'Leave the house and call your gas company or 911 from outside.</div>')

# ------------------------------------------------------------------ diagrams (simple inline SVG)
SVG_FILTER = '''<figure class="diy-fig"><svg viewBox="0 0 520 190" role="img" aria-label="Diagram: the arrow on the filter frame points toward the furnace, in the direction the air flows">
<rect x="20" y="40" width="130" height="110" rx="10" fill="#E9EDFF" stroke="#1C1A4A" stroke-width="2"/>
<text x="85" y="100" text-anchor="middle" font-size="15" font-weight="700" fill="#1C1A4A">Return duct</text>
<rect x="200" y="30" width="34" height="130" rx="4" fill="#FFD23F" stroke="#1C1A4A" stroke-width="2"/>
<g stroke="#1C1A4A" stroke-width="1" opacity=".5"><line x1="206" y1="40" x2="206" y2="150"/><line x1="213" y1="40" x2="213" y2="150"/><line x1="220" y1="40" x2="220" y2="150"/><line x1="227" y1="40" x2="227" y2="150"/></g>
<text x="217" y="182" text-anchor="middle" font-size="14" font-weight="700" fill="#1C1A4A">Filter</text>
<rect x="290" y="30" width="200" height="130" rx="10" fill="#1C1A4A"/>
<text x="390" y="100" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">Furnace / air handler</text>
<path d="M150 95 H275" stroke="#2B6BFF" stroke-width="6" fill="none"/><path d="M275 82 L292 95 L275 108 Z" fill="#2B6BFF"/>
<text x="245" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="#2B6BFF">Arrow on filter points this way</text>
</svg><figcaption>Air flows from the return duct, through the filter, into the furnace. The arrow printed on the filter frame should point toward the furnace.</figcaption></figure>'''

SVG_DRAIN = '''<figure class="diy-fig"><svg viewBox="0 0 560 210" role="img" aria-label="Diagram of an AC condensate drain: indoor coil, drain pan, float switch, access port, and the drain line running outside">
<rect x="30" y="20" width="170" height="110" rx="10" fill="#1C1A4A"/>
<text x="115" y="70" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">Indoor coil</text>
<rect x="22" y="130" width="186" height="20" rx="4" fill="#8A5CF6"/>
<text x="115" y="145" text-anchor="middle" font-size="12" font-weight="700" fill="#fff">Drain pan</text>
<path d="M208 140 H330 V170 H520" stroke="#2B6BFF" stroke-width="10" fill="none" stroke-linecap="round"/>
<rect x="250" y="112" width="22" height="30" rx="3" fill="#FFD23F" stroke="#1C1A4A" stroke-width="2"/>
<text x="261" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#1C1A4A">Float switch</text>
<rect x="318" y="108" width="24" height="26" rx="3" fill="#fff" stroke="#1C1A4A" stroke-width="2"/>
<text x="330" y="100" text-anchor="middle" font-size="12" font-weight="700" fill="#1C1A4A">Access port (T, capped)</text>
<line x1="440" y1="20" x2="440" y2="200" stroke="#1C1A4A" stroke-width="3" stroke-dasharray="6 6"/>
<text x="400" y="40" text-anchor="end" font-size="13" font-weight="700" fill="#1C1A4A">Inside</text>
<text x="452" y="40" font-size="13" font-weight="700" fill="#1C1A4A">Outside</text>
<text x="500" y="195" text-anchor="middle" font-size="12" font-weight="700" fill="#1C1A4A">Drain exit</text>
</svg><figcaption>A typical layout. Yours may differ: some systems use a condensate pump, and the float switch can sit in the pan or on the line.</figcaption></figure>'''

SVG_CLEAR = '''<figure class="diy-fig"><svg viewBox="0 0 520 220" role="img" aria-label="Top-down diagram: keep two feet of clear space around the outdoor AC unit">
<rect x="20" y="20" width="480" height="180" rx="14" fill="#EAF6EA"/>
<rect x="150" y="50" width="220" height="120" rx="12" fill="none" stroke="#2B6BFF" stroke-width="3" stroke-dasharray="8 7"/>
<rect x="215" y="85" width="90" height="50" rx="8" fill="#1C1A4A"/>
<text x="260" y="115" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">AC unit</text>
<text x="260" y="44" text-anchor="middle" font-size="14" font-weight="700" fill="#2B6BFF">2 ft clear on every side</text>
<circle cx="70" cy="70" r="26" fill="#6BBF6B"/><circle cx="450" cy="160" r="30" fill="#6BBF6B"/><circle cx="455" cy="62" r="18" fill="#6BBF6B"/>
<text x="70" y="120" text-anchor="middle" font-size="12" font-weight="700" fill="#1C1A4A">Trim shrubs back</text>
</svg><figcaption>The Department of Energy suggests trimming plants back at least 2 feet so the coil can breathe.</figcaption></figure>'''

SVG_SENSOR = '''<figure class="diy-fig"><svg viewBox="0 0 520 170" role="img" aria-label="Diagram of a furnace flame sensor: a thin metal rod on a white ceramic base, held by one screw, with a single wire">
<rect x="40" y="60" width="60" height="50" rx="6" fill="#9AA3B8"/>
<circle cx="70" cy="85" r="7" fill="#5B6478"/>
<text x="70" y="140" text-anchor="middle" font-size="12" font-weight="700" fill="#1C1A4A">Mounting screw</text>
<rect x="100" y="72" width="70" height="26" rx="6" fill="#F5F5F0" stroke="#1C1A4A" stroke-width="2"/>
<text x="135" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="#1C1A4A">Ceramic base</text>
<line x1="170" y1="85" x2="420" y2="85" stroke="#7A6E62" stroke-width="7" stroke-linecap="round"/>
<text x="300" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="#1C1A4A">Metal rod: clean this part only</text>
<path d="M40 85 C10 85 10 130 30 150" stroke="#F0352B" stroke-width="3" fill="none"/>
<text x="16" y="165" font-size="12" font-weight="700" fill="#1C1A4A">Wire</text>
<path d="M420 85 h40" stroke="#FF7A2F" stroke-width="14" stroke-linecap="round" opacity=".35"/>
<text x="470" y="115" text-anchor="middle" font-size="12" font-weight="700" fill="#1C1A4A">Burner flame</text>
</svg><figcaption>The flame sensor sits in front of a burner. If the ceramic base is cracked, the sensor needs replacing, not cleaning.</figcaption></figure>'''

GUIDES = []

# ------------------------------------------------------------------ 1. Air filter
GUIDES.append(dict(
    slug="how-to-change-hvac-air-filter.html", tone="var(--mild)", crumb="Change your air filter",
    title="How to Change Your HVAC Air Filter (Size, Direction & How Often)",
    description="Change your furnace or AC filter in 5 minutes: how to find the size, which way the arrow points, and how often ENERGY STAR says to replace it.",
    h1="How to change your HVAC air filter",
    tldr=" Turn the system off, slide out the old filter, and put in a new one of the same size with the arrow pointing toward the furnace. ENERGY STAR says to check it monthly and replace it at least every 3 months, sooner if it looks dirty.",
    faqs=[
        ("How often should I change my air filter?", "ENERGY STAR recommends checking it every month, especially in summer and winter, and changing it at least every 3 months or whenever it looks dirty. Homes with pets, allergies or construction dust usually need it more often. Thick 4 to 5 inch media filters last longer; follow the label."),
        ("Which way does the arrow go on an air filter?", "Toward the furnace or air handler, in the direction the air is moving. In a ceiling or wall return grille, that usually means the arrow points into the wall or ceiling, away from the room."),
        ("Does a higher MERV filter work better?", "A higher MERV rating catches smaller particles, but very dense filters can choke airflow on systems that weren't designed for them. If you're not sure, a MERV 8 to 11 pleated filter is a common middle ground. Check your furnace manual for its limit."),
    ],
    content=_meta("5 minutes", "Easy", "A new filter of the same size") + """
<p>A clogged filter is behind more "my AC isn't cooling" and "my furnace keeps shutting off" calls than almost anything else. It's also the easiest fix in this whole guide. The Department of Energy says a clean filter can cut an air conditioner's energy use by 5 to 15 percent.</p>

<h2>Find your filter</h2>
<p>Look in one of two places:</p>
<ul>
<li><strong>At the furnace or air handler.</strong> A slot on the side, top or bottom where the big return duct connects, sometimes behind a small cover.</li>
<li><strong>Behind a return grille</strong> in a wall or ceiling. These grilles are larger than normal vents and usually swing open with two latches.</li>
</ul>
<p>Some homes have both, or more than one return grille with a filter in each. Check them all.</p>

<h2>Find the size</h2>
<p>The size is printed on the edge of the old filter, like 16x25x1. The last number is the thickness. Buy the exact same size. A filter that's too small lets dirty air slip around it.</p>
""" + SVG_FILTER + """
<h2>Step by step</h2>
<ol class="steps">
<li><strong>Turn the system off</strong> at the thermostat so it isn't pulling air while the slot is open.</li>
<li><strong>Slide the old filter out</strong> and note which way its arrow pointed. Drop it straight into a trash bag to keep the dust in.</li>
<li><strong>Check the slot</strong> for loose dust or debris and wipe it out.</li>
<li><strong>Slide the new filter in</strong> with the arrow pointing toward the furnace, the direction the air flows.</li>
<li><strong>Close any cover</strong> and turn the system back on.</li>
<li><strong>Write the date</strong> on the filter frame so you know when it went in.</li>
</ol>
""" + _stop([
        "The filter was soaked, moldy or matted with ice. That points to a drain or freezing problem: see <a href=\"how-to-clean-ac-drain-line.html\">clearing the drain line</a> and <a href=\"ac-frozen.html\">AC frozen</a>.",
        "A new filter gets filthy within a week or two, which can mean leaky return ducts pulling in attic or crawlspace dust.",
        "The system still won't cool or heat properly with a clean filter in.",
    ]) + _back() + _src([
        ("ENERGY STAR: Maintenance checklist", "https://www.energystar.gov/saveathome/heating-cooling/maintenance-checklist"),
        ("U.S. Department of Energy: Air conditioner maintenance", "https://www.energy.gov/energysaver/air-conditioner-maintenance"),
        ("Carrier: Furnace not turning on (filter replacement steps)", "https://www.carrier.com/us/en/residential/hvac-resources/furnaces/furnace-not-turning-on/"),
    ]),
))

# ------------------------------------------------------------------ 2. Drain line
GUIDES.append(dict(
    slug="how-to-clean-ac-drain-line.html", tone="var(--cold)", crumb="Clear the AC drain line",
    title="How to Clean an AC Drain Line and Reset the Float Switch",
    description="AC shut off or leaking water? How to find and clear a clogged condensate drain line, when vinegar is OK, and why you should never bypass the float switch.",
    h1="How to clear a clogged AC drain line",
    tldr=" Turn the AC off at the thermostat and breaker, find where the drain line exits outside, and pull the clog out with a wet/dry vacuum. Once water drains, the float switch resets and the AC can run again. Only pour vinegar or cleaner in if your manual or technician says your system allows it.",
    faqs=[
        ("Why did my AC shut off when the drain clogged?", "Many systems have a float switch (also called a condensate safety switch) in the drain pan or on the line. When water backs up, it cuts power to the cooling so the pan doesn't overflow onto your ceiling or floor. Clear the clog and it usually resets on its own."),
        ("Can I pour vinegar down my AC drain line?", "Often yes, but not always. Trane suggests asking your technician to show you how to pour a cup of distilled vinegar down the line to help prevent clogs, and Carrier says to flush only if your equipment instructions or technician confirm it suits your drain system. Some systems use pumps or traps that need a different method. Avoid bleach unless your manual says it's fine, since it can be hard on some parts."),
        ("How often should I clean the drain line?", "If yours clogs every summer, a preventive flush every few months during cooling season (if your system allows it) and a yearly tune-up usually keep it clear. Humid climates like Houston, Florida and the Gulf Coast clog more often."),
    ],
    content=_meta("20 to 30 minutes", "Easy", "Wet/dry vacuum, towels, flashlight, duct tape or a rag") + """
<p>Your air conditioner pulls water out of the air as it cools. That water drips into a pan under the indoor coil and runs out through a small pipe, usually white PVC about 3/4 inch wide. Over a summer, algae and sludge grow inside that pipe. When it clogs, water backs up, and either it leaks or the float switch shuts your AC off.</p>

<h2>Signs your drain line is clogged</h2>
<ul class="checklist">
<li>The AC shut off on its own and the thermostat looks normal</li>
<li>Water is pooling around the indoor unit or furnace</li>
<li>The drain pan under the coil is full of standing water</li>
<li>A musty smell near the indoor unit</li>
<li>No water dripping from the drain exit outside on a hot, humid day</li>
</ul>
""" + SVG_DRAIN + """
<h2>Step by step</h2>
<ol class="steps">
<li><strong>Turn the AC off</strong> at the thermostat, then switch off its breaker. You'll be working around water near electrical parts.</li>
<li><strong>Soak up standing water.</strong> If the pan under the coil is full and you can reach it without opening any panels, sop it up with towels or the shop vac.</li>
<li><strong>Find the drain exit outside.</strong> Follow the pipe from the indoor unit. It usually ends near the outdoor unit or the foundation, sometimes into a floor drain or a pump.</li>
<li><strong>Vacuum the clog out.</strong> Hold the wet/dry vacuum hose over the end of the pipe and seal the gap with duct tape or a rag wrapped around it. Run it for a minute or two. You'll often hear the clog break loose, and you may see slime in the canister.</li>
<li><strong>Check the access port.</strong> Many lines have a T-shaped fitting with a cap near the indoor unit. Open it and look for standing water. If it's still full, vacuum again.</li>
<li><strong>Flush only if your system allows it.</strong> If your manual or technician has confirmed it, pour about a cup of distilled white vinegar into the access port, wait 30 minutes, then follow with plain water and make sure it runs out the exit.</li>
<li><strong>Turn the power back on</strong> and set the thermostat to cool. Once the pan drains, the float switch should reset and cooling should start within a few minutes.</li>
<li><strong>Check the exit an hour later.</strong> On a warm day you should see a steady drip.</li>
</ol>

<h2>Never bypass the float switch</h2>
<p>If the AC keeps shutting off, it can be tempting to unplug or jumper the float switch. Don't. It's the only thing standing between a clogged drain and a water-stained ceiling, and a technician will have to undo it anyway. If it trips again, the clog is back or the drain has a deeper problem.</p>
""" + _stop([
        "The float switch keeps tripping after you've cleared the line",
        "Water is coming from inside the furnace cabinet, or from a ceiling below an attic unit",
        "Your system uses a condensate pump and the pump isn't running",
        "The line is cracked, sagging or disconnected inside a wall or attic",
        "The coil is iced over. Thaw it first: see <a href=\"ac-frozen.html\">AC frozen</a>",
    ]) + """
<p>Still leaking after the drain runs clear? Our <a href="ac-leaking-water.html">AC leaking water</a> guide covers the other causes.</p>
""" + _back() + _src([
        ("Carrier: How to clean an AC drain line", "https://www.carrier.com/us/en/residential/hvac-resources/air-conditioners/how-to-clean-ac-drain-line/"),
        ("Trane: AC drain line clogged", "https://www.trane.com/residential/en/resources/troubleshooting/air-conditioners/ac-drain-line-clogged/"),
        ("Sears PartsDirect: How to unclog the air conditioner drain line", "https://searspartsdirect.com/diy/repair-guide/how-to-unclog-the-air-conditioner-drain-line"),
    ]),
))

# ------------------------------------------------------------------ 3. Condenser coil
GUIDES.append(dict(
    slug="how-to-clean-ac-condenser-coil.html", tone="var(--warm)", crumb="Clean the outdoor unit",
    title="How to Clean Your Outdoor AC Unit (Condenser Coil) Safely",
    description="A dirty outdoor AC unit cools worse and costs more to run. Here's the homeowner-safe way to clear and rinse the condenser coil, plus what to leave to a pro.",
    h1="How to clean your outdoor AC unit safely",
    tldr=" Shut off power at the outdoor disconnect and the breaker, clear leaves and debris, trim plants back at least 2 feet, and gently rinse the outside of the coil with a garden hose if your manual allows it. Never use a pressure washer, and leave opening the cabinet to a technician.",
    faqs=[
        ("Can I hose off my AC unit?", "Usually, with the power off and a gentle garden-hose stream on the outside of the coil. Carrier warns against pressure washers, which crush the thin fins, and says to follow your manufacturer's instructions before putting water on the coil. Check your owner's manual first."),
        ("How often should I clean the outdoor unit?", "Clear debris whenever you see it, and check it at the start of cooling season. Units near cottonwood trees, dryer vents, dusty roads or lawn clippings get dirty fast. A yearly professional tune-up includes a deeper coil cleaning."),
        ("Should I straighten bent fins myself?", "The Department of Energy describes fin straightening as a job for a qualified contractor with a fin comb. The fins are soft aluminum and easy to make worse. If a large area is flattened, have it looked at."),
    ],
    content=_meta("30 minutes", "Easy", "Garden hose with a gentle nozzle, gloves, pruning shears, soft brush") + """
<p>Your outdoor unit's job is to dump the heat it pulled out of your house. It does that by blowing air across a coil wrapped in thin aluminum fins. When the fins are packed with cottonwood fluff, grass clippings or dust, the heat has nowhere to go. The system runs longer, cools worse and works the compressor harder.</p>

<h2>Before you start: power off, twice</h2>
<p>Turn the thermostat to off. Then find the <strong>disconnect box</strong>, a small gray box on the wall near the outdoor unit, and pull the handle or flip the switch to off. Also switch off the AC breaker in your main panel. Don't open any panels on the unit itself.</p>

<h2>Step by step</h2>
<ol class="steps">
<li><strong>Clear the top and sides.</strong> Pick leaves, sticks and trash off the top grille and away from the base by hand.</li>
<li><strong>Trim plants back.</strong> Cut shrubs, grass and vines back at least 2 feet on every side so air can flow freely.</li>
<li><strong>Brush loose fluff</strong> off the outside of the fins with a soft brush, stroking up and down in the same direction as the fins, never across them.</li>
<li><strong>Rinse gently, if your manual allows it.</strong> With a garden hose on a soft spray, rinse the outside of the coil from top to bottom. No pressure washer and no jet setting.</li>
<li><strong>Check the base</strong> for standing water or debris that could rust the bottom of the cabinet.</li>
<li><strong>Let it dry for 15 to 20 minutes,</strong> then restore power at the breaker and disconnect, and set the thermostat back to cool.</li>
</ol>
""" + SVG_CLEAR + """
<h2>Leave these to a technician</h2>
<ul>
<li>Removing the top grille and fan to clean from the inside out (the fan is wired to the unit)</li>
<li>Chemical coil cleaners, which need the right product, contact time and rinsing</li>
<li>Straightening flattened fins with a fin comb</li>
<li>Anything inside the electrical panel on the side of the unit</li>
</ul>
""" + _stop([
        "The fan on top isn't spinning while the AC is running: see <a href=\"outside-ac-unit-not-running.html\">outside AC unit not running</a>",
        "You hear buzzing, humming or clicking but nothing starts",
        "There's ice on the copper lines or the coil",
        "Large areas of fins are crushed, or you find oily residue on the coil or the base",
    ]) + _back() + _src([
        ("U.S. Department of Energy: Air conditioner maintenance", "https://www.energy.gov/energysaver/air-conditioner-maintenance"),
        ("Carrier: How to clean an AC unit", "https://www.carrier.com/us/en/residential/hvac-resources/air-conditioners/how-to-clean-an-ac-unit.html"),
        ("ENERGY STAR: Maintenance checklist", "https://www.energystar.gov/saveathome/heating-cooling/maintenance-checklist"),
    ]),
))

# ------------------------------------------------------------------ 4. Reset after outage
GUIDES.append(dict(
    slug="reset-ac-after-power-outage.html", tone="var(--hot)", crumb="Reset your AC",
    title="AC Not Working After a Power Outage? How to Reset It",
    description="AC won't start after a storm or power outage? How to reset it safely: thermostat off, breakers, a 30-minute wait, and signs of surge damage that need a pro.",
    h1="How to reset your AC after a power outage",
    tldr=" Turn the thermostat off, switch the AC breakers off and back on, then leave everything alone for about 30 minutes before setting the thermostat back to cool. If it still won't start, or it trips the breaker again, call a technician.",
    faqs=[
        ("Why won't my AC turn back on after the power came back?", "The most common reasons are a tripped breaker, a thermostat that lost its settings, or a built-in delay that protects the compressor from restarting too soon. A power surge can also damage parts like the capacitor or control board."),
        ("How long should I wait before turning the AC back on?", "Many HVAC companies recommend about 30 minutes with the thermostat off, so any internal protection can reset. Even after you turn it back on, many systems wait several minutes before the compressor starts."),
        ("Is there a reset button on my AC?", "Some outdoor units and air handlers have one, but many don't. For most homes, turning the breaker off and back on does the same job. Don't hold down or repeatedly press buttons inside panels."),
    ],
    content=_meta("About 45 minutes, mostly waiting", "Easy", "A flashlight and access to your breaker panel") + """
<p>Storms, rolling blackouts and utility work can leave an AC that won't restart even after the lights come back. Most of the time nothing is broken. The system's protections just need a clean restart.</p>

<h2>Step by step</h2>
<ol class="steps">
<li><strong>Set the thermostat to off.</strong> If it's blank, replace its batteries (if it has them) and check that it powers up.</li>
<li><strong>Find the AC breakers</strong> in your main panel. Most homes have two: one for the outdoor unit (often a double-wide breaker) and one for the furnace or air handler.</li>
<li><strong>Reset them.</strong> A tripped breaker sits in the middle or looks out of line with the others. Push each AC breaker firmly to off, then back to on.</li>
<li><strong>Check the outdoor disconnect.</strong> Make sure the switch or handle in the gray box near the outdoor unit is on.</li>
<li><strong>Wait about 30 minutes</strong> with the thermostat still off.</li>
<li><strong>Set the thermostat to cool,</strong> a few degrees below room temperature.</li>
<li><strong>Give it 10 minutes.</strong> Many systems have a built-in delay before the compressor starts. Then check for cool air at a vent and the fan spinning on the outdoor unit.</li>
</ol>

<h2>Thermostat reset</h2>
<p>Some digital thermostats lose their schedule or switch to a default mode after an outage. Check the mode (cool, not heat or fan), the set temperature and the schedule. Smart thermostats may need to reconnect to Wi-Fi before they'll run the system.</p>
""" + _stop([
        "The breaker trips again as soon as the AC tries to start. Don't keep resetting it",
        "The outdoor unit hums or buzzes but the fan doesn't spin, which often points to a capacitor damaged by the surge: see <a href=\"ac-capacitor-replacement-cost.html\">capacitor replacement cost</a>",
        "You smell burning, see scorch marks or hear crackling",
        "The outdoor unit was flooded or hit by debris",
        "Nothing happens at all after 30 minutes and a reset",
    ]) + _back() + _src([
        ("Service Experts: How to reset an air conditioner", "https://www.serviceexperts.com/blog/how-to-reset-an-air-conditioner-when-its-not-working/"),
        ("Angi: AC not working after a power outage", "https://www.angi.com/articles/ac-not-working-after-power-outage.htm"),
    ]),
))

# ------------------------------------------------------------------ 5. Thermostat
GUIDES.append(dict(
    slug="thermostat-troubleshooting.html", tone="var(--mild)", crumb="Thermostat troubleshooting",
    title="Thermostat Not Working? Troubleshooting and How to Replace One",
    description="Blank screen, wrong temperature or no heat or cooling? Simple thermostat checks, how to tell if it's the thermostat, and how to replace one safely yourself.",
    h1="Thermostat troubleshooting, and how to replace one",
    tldr=" Check the mode, set temperature, batteries and breaker first. If the screen is blank or the system won't respond, a new thermostat is a beginner-level swap: power off at the breaker, photograph and label the wires, and move each one to the matching terminal. Smart thermostats usually need a C-wire.",
    faqs=[
        ("How do I know if my thermostat is bad?", "Signs include a blank or flickering screen with fresh batteries, the system not responding when you change the setting, a displayed temperature that's far off from a separate thermometer, or the system running nonstop or short cycling. Do the checks on this page first; many 'bad thermostats' are dead batteries or a tripped breaker."),
        ("What is a C-wire and do I need one?", "The C (common) wire gives a thermostat constant 24-volt power. Basic and battery-powered thermostats don't need it, but most smart Wi-Fi thermostats do. If you don't have one, some thermostats include a power adapter kit, or a technician can add a wire."),
        ("Can I replace a thermostat myself?", "Yes, most low-voltage thermostats are a beginner job of an hour or so. Skip DIY if your thermostat is labeled 120 or 240 volts (common with electric baseboard heat), or if you have a heat pump with wiring you can't match up."),
    ],
    content=_meta("10 minutes to check; about 1 hour to replace", "Easy to moderate", "Screwdriver, phone camera, masking tape and a pen, new thermostat") + """
<h2>Check these first</h2>
<ol class="steps">
<li><strong>Mode and setting.</strong> Cool should be set below room temperature; heat above it. The fan set to On instead of Auto runs the blower nonstop even when it isn't heating or cooling.</li>
<li><strong>Batteries.</strong> Many digital thermostats run on AA or AAA batteries even when they're wired in. A low-battery icon or a blank screen is the clue.</li>
<li><strong>Breaker and furnace switch.</strong> The thermostat gets its power from the furnace or air handler. Check the breaker and the light-switch-style switch on or near the furnace.</li>
<li><strong>Location.</strong> Direct sun, a lamp or a nearby vent can make it read wrong. So can a drafty hallway.</li>
<li><strong>Dust and level.</strong> On older dial and mercury thermostats, dust and a crooked mounting can throw readings off. Mercury thermostats should be recycled, not thrown away.</li>
</ol>

<h2>How to replace a thermostat</h2>
<ol class="steps">
<li><strong>Turn off power to the HVAC system at the breaker.</strong> Some homes have separate breakers for the furnace and the AC; turn off both.</li>
<li><strong>Pop the old thermostat off its base</strong> and take a clear photo of the wires and the letters they connect to.</li>
<li><strong>Label each wire</strong> with tape marked with its terminal letter: R, W, Y, G, C, and on heat pumps O/B and others.</li>
<li><strong>Disconnect the wires and remove the old base.</strong> Wrap the wires around a pencil so they can't slip back into the wall.</li>
<li><strong>Mount the new base,</strong> using a level, and feed the wires through.</li>
<li><strong>Connect each wire to the matching letter</strong> on the new thermostat. Follow its instructions if the letters differ.</li>
<li><strong>Attach the thermostat,</strong> turn the breaker back on, and run the setup. Test heat, cool and fan.</li>
</ol>
""" + _stop([
        "The old thermostat says 120V or 240V, or connects to thick household wires",
        "You only have two wires and want a smart thermostat that needs a C-wire",
        "You see burnt or melted wire ends behind the thermostat",
        "The system still doesn't respond correctly after a new thermostat is wired in",
    ]) + _back() + _src([
        ("Carrier: Thermostat installation guide", "https://www.carrier.com/us/en/residential/hvac-resources/smart-thermostats/thermostat-installation"),
        ("Honeywell Home: Can I replace my home thermostat myself?", "https://www.honeywellhome.com/blogs/comfort-blog/can-i-replace-my-home-thermostat-myself"),
        ("The Home Depot: How to install a thermostat", "https://www.homedepot.com/c/how_to_install_a_thermostat_HT_PG_EL"),
    ]),
))

# ------------------------------------------------------------------ 6. Flame sensor
GUIDES.append(dict(
    slug="how-to-clean-furnace-flame-sensor.html", tone="var(--cold)", crumb="Clean the flame sensor",
    title="How to Clean a Furnace Flame Sensor (Furnace Lights Then Shuts Off)",
    description="Gas furnace lights, then shuts off a few seconds later? A dirty flame sensor is a common cause. Here's how to clean it safely in about 20 minutes.",
    h1="How to clean a furnace flame sensor",
    tldr=" If your gas furnace lights and then shuts off within a few seconds, a dirty flame sensor is a common cause. Turn off the power (and the gas valve for extra safety), remove the sensor, rub the metal rod gently with fine steel wool or 200 to 400 grit emery cloth until it's bright, and put it back. Don't use sandpaper.",
    faqs=[
        ("What does a dirty flame sensor do?", "The flame sensor proves to the furnace that the burners actually lit. When it's coated with carbon, it can't detect the flame, so the furnace shuts the gas off a few seconds after lighting, then tries again. You may see it light and go out over and over."),
        ("What should I clean a flame sensor with?", "Carrier recommends fine steel wool or light-grit emery cloth (200 to 400 grit), rubbed gently until the rod is bright, and warns against sandpaper or heavy pressure."),
        ("How often should a flame sensor be cleaned?", "A technician usually checks it during a yearly furnace tune-up. If it fouls up again within weeks, there may be a combustion or venting problem worth having checked."),
    ],
    content=_meta("20 minutes", "Moderate", "1/4 inch nut driver or screwdriver, fine steel wool or 200 to 400 grit emery cloth, a clean cloth") + GAS + """
<h2>Is it the flame sensor?</h2>
<p>A typical gas furnace starts like this: the inducer fan hums, the igniter glows, the burners light. If the flame sensor is dirty, the burners go out again within a few seconds, and the furnace may repeat this a few times before locking out. If your furnace never lights at all, start with <a href="furnace-not-turning-on.html">furnace won't turn on</a> instead.</p>
""" + SVG_SENSOR + """
<h2>Step by step</h2>
<ol class="steps">
<li><strong>Turn off the power</strong> with the switch on or near the furnace, or at the breaker. For extra safety, also turn the gas valve on the furnace's supply pipe to off (handle crosswise to the pipe).</li>
<li><strong>Let it cool</strong> if it's been running. The burner area gets very hot.</li>
<li><strong>Remove the front panel(s).</strong> Most lift up and out. The burners are behind the upper panel.</li>
<li><strong>Find the flame sensor:</strong> a thin metal rod, usually bent, on a white ceramic base, held by one screw near the burners, with a single wire.</li>
<li><strong>Remove the screw and slide the sensor out.</strong> You can leave the wire attached if there's enough slack, or gently pull it off and remember where it goes.</li>
<li><strong>Clean the rod.</strong> Rub the metal part lightly with fine steel wool or emery cloth until it looks bright. Don't touch the ceramic with the abrasive, and don't use sandpaper.</li>
<li><strong>Wipe it with a clean, dry cloth</strong> and reinstall it exactly as it was.</li>
<li><strong>Replace the panels firmly.</strong> The front panel presses a safety switch; the furnace won't run if it isn't seated.</li>
<li><strong>Turn the gas and power back on</strong> and set the thermostat to heat. Watch a full start: the burners should light and stay lit.</li>
</ol>
""" + _stop([
        "You smell gas at any point",
        "The ceramic base is cracked, or the rod is pitted or bent badly",
        "The furnace still lights and shuts off after cleaning",
        "The status light on the control board is flashing a code you can't match to the chart on the panel",
        "You see scorching, soot outside the burner area, or the flames look yellow and lazy instead of mostly blue",
    ]) + """
<p>If the furnace runs but the air coming out is cold, see <a href="furnace-blowing-cold-air.html">furnace blowing cold air</a>.</p>
""" + _back() + _src([
        ("Carrier: Furnace flame sensor, what it is and how to fix it", "https://www.carrier.com/us/en/residential/hvac-resources/furnaces/furnace-flame-sensor/"),
        ("Ferguson: Furnace flame sensor troubleshooting guide", "https://www.ferguson.com/content/ideas-and-learning-center/trade-talk/furnace-flame-sensor-troubleshooting-guide/"),
    ]),
))

# ------------------------------------------------------------------ 7. Furnace won't turn on
GUIDES.append(dict(
    slug="furnace-not-turning-on.html", tone="var(--cold)", crumb="Furnace won't turn on",
    title="Furnace Won't Turn On? 7 Checks to Try Before Calling",
    description="Furnace not turning on at all? Work through these 7 safe checks: thermostat, power switch, breaker, front panel, filter, gas valve and the status light.",
    h1="Furnace won't turn on? 7 checks to try first",
    tldr=" Check the thermostat (heat mode, set above room temperature, fresh batteries), the furnace power switch, the breaker, that the front panel is fully closed, the air filter, and that the gas valve is open. Then reset the furnace by turning its power off for 30 seconds. If it still won't start, call a technician.",
    faqs=[
        ("Why is my furnace not turning on?", "Carrier lists a tripped breaker, incorrect thermostat settings, a dirty air filter and a furnace power switch that's been turned off as common causes. A loose front panel can also hold a safety switch open. Beyond those, it's usually an ignition, sensor or control problem that needs a technician."),
        ("How do I reset my furnace?", "Turn off the power switch on or near the furnace (or its breaker), wait about 30 seconds, and turn it back on. Some furnaces lock out for an hour after several failed starts; check your manual."),
        ("Where is the furnace power switch?", "Usually a regular light switch on the furnace itself or on a wall or ceiling joist nearby, often with a red cover plate. It's easy to flip off by mistake when someone reaches for a light."),
    ],
    content=_meta("15 minutes", "Easy", "Flashlight, fresh thermostat batteries, a new air filter") + GAS + """
<h2>Work through these in order</h2>
<ol class="steps">
<li><strong>Thermostat.</strong> Set it to heat, a few degrees above room temperature. Replace the batteries if it has them. If it's blank, see <a href="thermostat-troubleshooting.html">thermostat troubleshooting</a>.</li>
<li><strong>Furnace power switch.</strong> Find the light-style switch on or near the furnace and make sure it's on.</li>
<li><strong>Breaker.</strong> In the main panel, push the furnace breaker fully off, then on. If it trips again right away, stop and call a pro.</li>
<li><strong>Front panel.</strong> The panel over the blower presses a safety switch. If it's loose or crooked, the furnace won't run. Reseat it until it sits flat.</li>
<li><strong>Air filter.</strong> A badly clogged filter can make the furnace overheat and shut itself off. <a href="how-to-change-hvac-air-filter.html">Replace it</a> if it's dirty.</li>
<li><strong>Gas valve.</strong> On the gas pipe going into the furnace, the valve handle should run parallel to the pipe. If you have other gas appliances, check that they work too.</li>
<li><strong>Status light and reset.</strong> Many furnaces have a small window showing a blinking light on the control board, with a code chart on the panel. Note the pattern, then turn the power off for 30 seconds and back on.</li>
</ol>

<h2>Lights, then shuts off?</h2>
<p>If the burners light but go out within a few seconds, that's a different problem, often a dirty flame sensor: see <a href="how-to-clean-furnace-flame-sensor.html">how to clean a furnace flame sensor</a>.</p>

<h2>High-efficiency furnaces: check the drain</h2>
<p>Furnaces with white plastic vent pipes make water, and many have a float switch like an air conditioner. If the condensate line or trap is clogged, the furnace won't start. In winter, also check that the vent pipes outside aren't blocked by snow or ice.</p>
""" + _stop([
        "The breaker trips again as soon as the furnace tries to start",
        "The status light shows a code for a pressure switch, igniter, flame or limit failure that keeps coming back",
        "You hear a click and the inducer fan, but the igniter never glows",
        "Your carbon monoxide alarm goes off. Get everyone outside and call 911",
        "You've done all seven checks and it still won't start",
    ]) + """
<p>For costs and common furnace repairs, see our <a href="furnace-repair.html">furnace repair guide</a>.</p>
""" + _back() + _src([
        ("Carrier: Your guide to a furnace not turning on", "https://www.carrier.com/us/en/residential/hvac-resources/furnaces/furnace-not-turning-on/"),
        ("Carrier: Furnace troubleshooting guide", "https://www.carrier.com/us/en/residential/hvac-resources/furnaces/troubleshooting-a-furnace/"),
        ("Trane: Furnace not turning on", "https://www.trane.com/residential/en/resources/troubleshooting/gas-furnaces/furnace-not-turning-on/"),
    ]),
))

# ------------------------------------------------------------------ HUB
_SAFE = [
    ("how-to-change-hvac-air-filter.html", "Change the air filter", "5 minutes. The single most common fix for weak cooling and a furnace that keeps shutting off."),
    ("how-to-clean-ac-drain-line.html", "Clear a clogged AC drain line", "AC shut off or leaking water? Vacuum the clog out and let the float switch reset."),
    ("how-to-clean-ac-condenser-coil.html", "Clean the outdoor unit", "Clear debris, trim plants back and rinse the coil gently so it can shed heat."),
    ("ac-frozen.html", "Thaw a frozen AC", "Ice on the lines or coil? How to melt it without damaging anything."),
    ("reset-ac-after-power-outage.html", "Reset your AC after an outage", "Thermostat off, breakers reset, a 30-minute wait, then a clean restart."),
    ("thermostat-troubleshooting.html", "Troubleshoot or replace a thermostat", "Check the simple things, then swap it in about an hour if it's dead."),
    ("how-to-clean-furnace-flame-sensor.html", "Clean the furnace flame sensor", "Furnace lights, then shuts off? A 20-minute cleaning often fixes it."),
    ("furnace-not-turning-on.html", "Furnace won't turn on: 7 checks", "Switch, breaker, panel, filter, gas valve and status light, in order."),
    ("hvac-serial-number-lookup.html", "Find out how old your unit is", "Type in the serial number from the label and see the year it was made."),
]

HUB_PAGE = dict(
    slug=HUB, tone="var(--mild)", crumb="DIY repair",
    title="DIY AC & Furnace Repair: What You Can Safely Fix Yourself",
    description="Nine AC and furnace fixes most homeowners can safely do themselves, from air filters to drain lines and flame sensors, plus the jobs to always leave to a pro.",
    h1="DIY AC and furnace repair: what you can safely fix yourself",
    tldr=" A lot of no-cooling and no-heat problems come down to a dirty filter, a clogged drain line, a tripped breaker or a dirty flame sensor, and you can fix all of those yourself. Anything involving refrigerant, capacitors, wiring inside the units or the gas valve should go to a licensed technician.",
    faqs=[
        ("What AC repairs can I do myself?", "Changing the filter, clearing the condensate drain line, cleaning debris from the outdoor unit, thawing a frozen coil, resetting breakers and replacing a low-voltage thermostat are all reasonable homeowner jobs. Each guide on this page says where to stop."),
        ("Can I add refrigerant to my AC myself?", "No. Handling refrigerant requires EPA Section 608 certification, and low refrigerant means there's a leak that needs to be found and fixed anyway. Topping it off without fixing the leak just wastes money."),
        ("Is it safe to replace an AC capacitor myself?", "We don't recommend it. A capacitor can hold a dangerous electrical charge even after the power is off. A technician can test and replace one quickly, and the part is usually inexpensive."),
    ],
    content="""
<p>Before you pay for a service call, it's worth knowing which problems you can handle in a few minutes with basic tools. The guides below stick to jobs that don't involve opening electrical panels or touching refrigerant. Each one ends with a clear list of signs that it's time to call a pro.</p>

<h2>Fixes you can safely do yourself</h2>
<div class="topics diy-list">""" + "".join(
        f'<a class="topic" href="{s}"><h3>{t}</h3><p>{d}</p></a>' for s, t, d in _SAFE) + """</div>

<h2>Leave these to a licensed technician</h2>
<ul class="checklist no">
<li><strong>Refrigerant:</strong> recharging, leak repair or anything with gauges. It needs EPA 608 certification, and low refrigerant always means a leak.</li>
<li><strong>Capacitors and contactors:</strong> they sit in the outdoor unit's electrical panel, and a capacitor can hold a dangerous charge with the power off. Here's <a href="ac-capacitor-replacement-cost.html">what a capacitor replacement costs</a> and the symptoms to look for.</li>
<li><strong>Compressors, fan motors and control boards:</strong> expensive parts that need proper testing first. See <a href="ac-compressor-replacement-cost.html">compressor replacement cost</a>.</li>
<li><strong>Gas valves, burners and heat exchangers:</strong> a mistake here can cause a gas leak or carbon monoxide.</li>
<li><strong>Anything that keeps tripping a breaker.</strong> That's an electrical fault, not a nuisance.</li>
</ul>

<h2>Start here if your system just stopped</h2>
<ul>
<li>AC running but not cooling? Try the <a href="ac-not-cooling.html">8-step no-cooling checklist</a>.</li>
<li>Outdoor unit silent or humming? See <a href="outside-ac-unit-not-running.html">outside AC unit not running</a>.</li>
<li>Water on the floor? See <a href="ac-leaking-water.html">AC leaking water</a>.</li>
<li>Furnace blowing cold air? See <a href="furnace-blowing-cold-air.html">furnace blowing cold air</a>.</li>
</ul>

<div class="warn"><strong>Safety first:</strong> turn off power at the thermostat and breaker before working on any part of your system, and never remove panels from the outdoor unit. If you smell gas, leave the house and call your gas company or 911 from outside.</div>
""",
)
