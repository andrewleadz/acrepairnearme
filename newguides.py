"""Seven problem- and cost-specific guides, each aimed at one search."""


def _src(items):
    return '<h3>Sources</h3><ul class="sources">' + "".join(
        f'<li><a href="{u}" rel="nofollow noopener" target="_blank">{t}</a></li>' for t, u in items) + "</ul>"


SAFETY = ('<div class="warn"><strong>Stay safe:</strong> leave the panels on your outdoor unit and furnace closed. '
          'AC units run on high voltage, and the capacitor inside can hold a dangerous charge even with the power off. '
          'If you smell gas, leave the house and call your gas company or 911 from outside.</div>')

GUIDES = []

# ---------------------------------------------------------------- 1. AC frozen
GUIDES.append(dict(
    slug="ac-frozen.html", tone="var(--cold)", crumb="AC frozen",
    title="AC Frozen? Why There's Ice on Your AC Lines and How to Thaw It",
    description="Ice on your AC lines or indoor coil? Here's how to thaw a frozen air conditioner safely, the 5 most common causes, and when you need a technician.",
    h1="AC frozen? How to thaw it and stop it happening again",
    tldr=" Turn cooling off, set the fan to On, and let the ice melt for 2 to 4 hours. Replace the air filter, open every vent, then try again. If it freezes a second time, the likely cause is a refrigerant leak or a blower problem, and you need a technician.",
    faqs=[
        ("How long does it take a frozen AC to thaw?", "Usually 2 to 4 hours with the cooling off and the fan running. Heavy ice can take most of a day. Running the fan speeds it up by moving warm house air over the coil."),
        ("Can I run my AC if it's frozen?", "No. Running a frozen system can push liquid refrigerant back to the compressor and damage it. Turn cooling off until the ice is completely gone."),
        ("Can I chip the ice off?", "Don't. The coil's fins and copper tubing are thin and easy to puncture, which would turn a cheap fix into a refrigerant leak. Let it melt."),
        ("Why does my AC freeze up at night?", "Cool nights plus a low thermostat setting can drop the coil temperature below freezing, especially if airflow is already weak from a dirty filter. Raise the setting a few degrees overnight."),
    ],
    content="""
<h2>How to thaw a frozen AC</h2>
<ol class="steps">
<li><strong>Turn cooling off</strong> at the thermostat. Leave the system power on.</li>
<li><strong>Set the fan to On</strong> (not Auto). Moving warm air over the coil melts the ice faster.</li>
<li><strong>Put towels down</strong> around the indoor unit. A lot of water comes off as the ice melts, and the drain pan can overflow.</li>
<li><strong>Replace the air filter.</strong> A clogged filter is the most common cause of icing.</li>
<li><strong>Open every supply vent</strong> and clear anything blocking the return grilles.</li>
<li><strong>Wait until all the ice is gone</strong>, usually 2 to 4 hours, then switch back to cooling and watch it for an hour.</li>
</ol>

<h2>Why ACs freeze</h2>
<p>An evaporator coil runs cold by design, but warm air flowing across it keeps it above freezing. When too little air reaches the coil, or the refrigerant pressure drops too low, the coil gets colder than 32°F and the moisture in the air turns to ice. The ice blocks even more airflow, so it spreads.</p>
<h3>1. Dirty air filter</h3>
<p>By far the most common cause, and the cheapest to fix. If you can't see light through the filter, replace it.</p>
<h3>2. Closed vents or blocked returns</h3>
<p>Closing vents in unused rooms seems like it saves energy, but it starves the coil of air. Furniture or rugs over return grilles do the same.</p>
<h3>3. Low refrigerant from a leak</h3>
<p>Low refrigerant lowers the pressure in the coil, which drops its temperature below freezing. An AC doesn't use up refrigerant, so low means leaking. A technician needs to find and fix the leak, not just add more. Leak repairs typically cost $200 to $1,500.</p>
<h3>4. Blower motor or fan problems</h3>
<p>If the indoor blower runs slowly or not at all, air stops crossing the coil. A failing blower motor or its capacitor are common culprits.</p>
<h3>5. Dirty evaporator coil</h3>
<p>Dust that gets past the filter coats the coil over the years and acts like insulation. A technician can clean it during a tune-up.</p>

<h2>When to call a technician</h2>
<ul class="checklist">
<li>It freezes again after you've thawed it and replaced the filter</li>
<li>The outdoor unit's copper lines are iced too, which often points to low refrigerant</li>
<li>You hear hissing or bubbling near the indoor or outdoor unit</li>
<li>The indoor fan isn't blowing even when set to On</li>
</ul>
<p>Water pooling during the thaw is normal. Water that keeps leaking after the ice is gone is a separate problem: see <a href="ac-leaking-water.html">AC leaking water</a>.</p>
""" + SAFETY + _src([("Carrier: Heat pump repair troubleshooting", "https://www.carrier.com/us/en/residential/hvac-resources/heat-pumps/repairs.html"),
                     ("Fixr: Heat pump and AC repair costs (2026)", "https://www.fixr.com/costs/heat-pump-repair")]),
))

# ---------------------------------------------------------------- 2. leaking water
GUIDES.append(dict(
    slug="ac-leaking-water.html", tone="var(--cold)", crumb="AC leaking water",
    title="AC Leaking Water Inside? Causes and Fixes for a Leaking AC Unit",
    description="Water leaking from your indoor AC unit? Most leaks come from a clogged condensate drain. Here's how to find the cause, clear the drain line, and what repairs cost.",
    h1="AC leaking water inside? Here's what's causing it",
    tldr=" Most indoor AC leaks come from a clogged condensate drain line, which backs water up until the pan overflows. Turn the system off, dry the area, and clear the line from its outdoor end. If the pan is cracked or the condensate pump has failed, you'll need a technician.",
    faqs=[
        ("Is it normal for my AC to drip water?", "Yes, outside. On a humid day, a working AC can drain several gallons through its condensate line, usually out near the foundation. Water dripping inside the house is not normal."),
        ("Can I keep running my AC if it's leaking?", "Turn it off until you find the cause. Leaking water can damage ceilings and floors, grow mold, and reach electrical parts. Many systems have a float switch that shuts the AC off automatically when the pan fills."),
        ("How much does it cost to fix a leaking AC?", "Clearing a clogged drain line usually costs $75 to $250. A new condensate pump runs about $100 to $165 at the low end and more for harder installs, and a new drain pan can cost $200 to $800."),
        ("Should I put vinegar in my AC drain line?", "Many technicians recommend pouring a cup of distilled white vinegar into the drain line's access port every few months to slow algae growth. Check your system's manual first, since some manufacturers specify what to use."),
    ],
    content="""
<h2>First, stop the damage</h2>
<ol class="steps">
<li><strong>Turn the AC off</strong> at the thermostat. If water is near any wiring, also switch off the breaker for the indoor unit.</li>
<li><strong>Soak up the water</strong> and move anything that could get damaged.</li>
<li><strong>Check the drain pan</strong> under the indoor coil. If it's full, use a wet/dry vac or towels to empty it.</li>
</ol>

<h2>Common causes</h2>
<h3>1. Clogged condensate drain line (most common)</h3>
<p>Your AC pulls moisture out of the air, and that water drains through a PVC line. Over time, algae and sludge clog it. Water backs up, the pan overflows, and you get a leak.</p>
<p><strong>The fix:</strong> find where the line exits outside, usually a small pipe near the outdoor unit or foundation. Seal a wet/dry vac hose over the end and run it for a minute or two to pull out the clog. If there's an access port (a capped "T" on the line near the indoor unit), flushing it afterward helps.</p>
<p>Muggy cities see this most. Here's what to watch for with <a href="ac-repair-raleigh-nc.html">AC repair in Raleigh</a>, where many air handlers sit in the attic.</p>
<h3>2. Frozen coil melting</h3>
<p>If your AC iced up, the melting ice can overwhelm the pan. Fix the icing first: see <a href="ac-frozen.html">AC frozen</a>.</p>
<h3>3. Cracked or rusted drain pan</h3>
<p>Older metal pans rust through, and plastic pans can crack. If the line drains fine but water still drips, the pan is the next suspect.</p>
<h3>4. Failed condensate pump</h3>
<p>Units in basements or interior closets often use a small pump to push water out. If it stops working, the reservoir overflows. Listen for it running, and check whether its float moves freely.</p>
<h3>5. Disconnected or damaged line</h3>
<p>A drain line that slipped loose, or one that was installed without enough slope, can leak at the joints.</p>

<h2>What repairs cost</h2>
<div class="table-scroll"><table>
<tr><th>Repair</th><th>Typical cost</th></tr>
<tr><td>Clear a clogged drain line</td><td>$75 to $250</td></tr>
<tr><td>Replace condensate drain tubing</td><td>$100 to $195</td></tr>
<tr><td>Replace condensate pump</td><td>$100 to $165, more for difficult installs</td></tr>
<tr><td>Replace drain pan</td><td>$200 to $800</td></tr>
</table></div>

<h2>Preventing leaks</h2>
<ul class="checklist">
<li>Change the air filter on schedule so the coil doesn't freeze</li>
<li>Flush the drain line every few months during cooling season</li>
<li>Ask for the drain to be cleared during your yearly tune-up</li>
<li>In humid climates, consider having a technician add a float safety switch if your system doesn't have one</li>
</ul>
""" + SAFETY + _src([("Trane: HVAC repair guide for homeowners", "https://www.trane.com/residential/en/products/air-conditioners/hvac-repair/"),
                     ("Fixr: Heat pump repair cost (drain pan)", "https://www.fixr.com/costs/heat-pump-repair"),
                     ("Fixr: AC repair cost (2026)", "https://www.fixr.com/costs/air-conditioner-repair")]),
))

# ---------------------------------------------------------------- 3. outside unit not running
GUIDES.append(dict(
    slug="outside-ac-unit-not-running.html", tone="var(--hot)", crumb="Outside AC unit not running",
    title="Outside AC Unit Not Running but Inside Is? 7 Causes and Fixes",
    description="Indoor fan blowing but the outdoor AC unit won't turn on? Check these safe fixes first, then learn the likely failed part (capacitor, contactor, fan motor) and what it costs.",
    h1="Outside AC unit not running? Start with these checks",
    tldr=" If the indoor fan runs but the outdoor unit is silent, check the thermostat, the outdoor breaker and the disconnect box first. If the unit hums but the fan won't spin, turn it off: that's usually a failed capacitor, a $80 to $400 repair.",
    faqs=[
        ("Why is my outside AC unit humming but not running?", "A hum with no fan movement usually means the motor is getting power but can't start, most often because the capacitor has failed. Turn the system off so the compressor doesn't overheat, and call a technician."),
        ("Can I push the fan blades to start my AC?", "Don't. It's an old trick, but it means reaching into a unit that's powered and can start suddenly. It also only hides the real problem, which is usually a failing capacitor."),
        ("Why does my outside unit turn off after a few seconds?", "That can be a safety switch tripping, a failing capacitor, an overheating compressor, or a dirty outdoor coil. If it keeps happening, have it checked before the compressor is damaged."),
    ],
    content="""
<h2>Safe checks first</h2>
<ol class="steps">
<li><strong>Thermostat:</strong> set to Cool, at least 3 to 5 degrees below room temperature. Many systems wait a few minutes after a change before the outdoor unit starts.</li>
<li><strong>Breaker:</strong> the outdoor unit has its own double breaker in your main panel. If it's tripped, reset it once. If it trips again, leave it off and call a technician.</li>
<li><strong>Disconnect box:</strong> the small gray box on the wall near the outdoor unit. Make sure the pull-out block is fully seated or the switch is on.</li>
<li><strong>Condensate safety switch:</strong> on many systems, a clogged drain trips a float switch that shuts off the outdoor unit. If the drain pan inside is full, see <a href="ac-leaking-water.html">AC leaking water</a>.</li>
<li><strong>Look and listen:</strong> is it silent, humming, or clicking? That tells a technician a lot.</li>
</ol>

<h2>What's probably wrong</h2>
<div class="table-scroll"><table>
<tr><th>What you notice</th><th>Likely cause</th><th>Typical cost</th></tr>
<tr><td>Hums, fan doesn't spin</td><td>Failed capacitor</td><td>$80 to $400</td></tr>
<tr><td>Completely silent, breaker is fine</td><td>Failed contactor, blown fuse in the disconnect, or a broken thermostat wire</td><td>$100 to $450</td></tr>
<tr><td>Fan spins slowly or stops when hot</td><td>Failing fan motor or its capacitor</td><td>$200 to $700</td></tr>
<tr><td>Clicks, then nothing</td><td>Contactor, control board, or a compressor trying to start</td><td>Varies; get it diagnosed</td></tr>
<tr><td>Fan runs, but no cool air inside</td><td>Compressor problem or low refrigerant</td><td>$200 to $3,000+</td></tr>
</table></div>

<h3>Capacitor</h3>
<p>The capacitor gives the fan motor and compressor the jolt they need to start. It's the most common reason an outdoor unit won't run, especially after a heat wave. The part itself is cheap, and the repair usually takes under an hour. Details: <a href="ac-capacitor-replacement-cost.html">AC capacitor replacement cost</a>.</p>
<h3>Contactor</h3>
<p>The contactor is a switch that sends power to the outdoor unit when the thermostat calls for cooling. Its contacts can burn or pit, or insects can get stuck in it. Rooftop units, like many in <a href="ac-repair-albuquerque-nm.html">Albuquerque</a>, take extra sun and wind.</p>
<h3>Thermostat wire</h3>
<p>A thin low-voltage wire runs from the indoor unit to the outdoor unit. Lawn trimmers, pets and rodents can cut it, and the outdoor unit never gets the signal to start.</p>
<h3>Compressor</h3>
<p>If the fan runs but the air inside stays warm, the compressor may not be starting. That can be a capacitor or hard-start problem, which is cheap, or a failed compressor, which isn't. See <a href="ac-compressor-replacement-cost.html">AC compressor replacement cost</a>.</p>
""" + SAFETY + _src([("This Old House: AC capacitor cost (2026)", "https://www.thisoldhouse.com/heating-cooling/ac-capacitor-cost"),
                     ("Fixr: AC repair cost (2026)", "https://www.fixr.com/costs/air-conditioner-repair")]),
))

# ---------------------------------------------------------------- 4. capacitor cost
GUIDES.append(dict(
    slug="ac-capacitor-replacement-cost.html", tone="var(--warm)", crumb="AC capacitor replacement cost",
    title="AC Capacitor Replacement Cost (2026): Prices, Signs & What's Fair",
    description="AC capacitor replacement usually costs $80 to $400, about $175 on average. See what drives the price, the warning signs of a bad capacitor, and when a quote is too high.",
    h1="How much does AC capacitor replacement cost?",
    tldr=" Most homeowners pay <strong>$80 to $400</strong>, with an average around $175. The capacitor itself costs under $50; the rest is the service call and labor. Nights, weekends and peak heat can push it to $250 to $600.",
    faqs=[
        ("How much does an AC capacitor cost?", "The part costs about $8 to $50. Installed by a technician, the total is usually $80 to $400, around $175 on average."),
        ("How long do AC capacitors last?", "Typically 5 to 15 years. Heat shortens their life, so they fail sooner in hot climates and in units that sit in direct sun."),
        ("Can I replace an AC capacitor myself?", "We don't recommend it. Capacitors store a high-voltage charge even after the power is off and can cause a serious shock. Installing the wrong rating can also damage the motor or compressor."),
        ("Is $500 too much for a capacitor replacement?", "For a standard capacitor during regular hours, that's high. Ask what's included. A premium part, a hard-start kit or an emergency visit can explain some of it, and a second quote is reasonable."),
    ],
    content="""
<h2>AC capacitor replacement cost at a glance</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Typical cost</th></tr>
<tr><td>Capacitor part only</td><td>$8 to $50</td></tr>
<tr><td>Installed, regular hours</td><td>$80 to $400 (about $175 average)</td></tr>
<tr><td>Installed, nights, weekends or peak season</td><td>$250 to $600</td></tr>
<tr><td>Labor rate</td><td>$60 to $150 per hour</td></tr>
</table></div>
<p>Estimates vary between cost surveys. This Old House puts the range at $80 to $400 with a $175 average, while Angi and HomeAdvisor report a normal range of $200 to $400. Expect the higher end in expensive metro areas and during a heat wave.</p>

<h2>What a capacitor does</h2>
<p>Motors need a big push to start. The capacitor stores electricity and releases it in a burst to start the compressor and the outdoor fan, then helps keep them running smoothly. Most outdoor units have a dual run capacitor that serves both. When it weakens, the motors struggle or won't start at all.</p>

<h2>Signs your capacitor is going bad</h2>
<ul class="checklist">
<li>The outdoor unit hums but the fan doesn't spin</li>
<li>The AC takes a while to start, or clicks without starting</li>
<li>The fan starts only after a nudge (don't do this yourself)</li>
<li>The system shuts off on its own, especially on the hottest afternoons</li>
<li>A technician sees a swollen or leaking capacitor top</li>
</ul>

<h2>What affects the price</h2>
<h3>Type of capacitor</h3>
<p>Single run, dual run, and start capacitors are priced differently. A dual run capacitor, the most common in home systems, sits in the middle. Adding a hard-start kit for an older compressor costs more.</p>
<h3>Timing</h3>
<p>After-hours and holiday rates can double the bill. If your home is safe, waiting for a regular appointment usually saves money.</p>
<h3>What else they find</h3>
<p>A failed capacitor sometimes takes a contactor or fan motor with it. Ask the technician to explain any extra parts on the invoice.</p>

<h2>How not to overpay</h2>
<ul class="checklist">
<li>Ask for the diagnostic fee up front, and whether it's credited toward the repair</li>
<li>Ask for the capacitor's rating (in µF or MFD) on the invoice</li>
<li>Check whether your unit is still under its parts warranty with our <a href="hvac-serial-number-lookup.html">serial number lookup</a></li>
<li>For anything well above $400 during regular hours, get a second quote</li>
</ul>
<p>Not sure it's the capacitor? See <a href="outside-ac-unit-not-running.html">outside AC unit not running</a> for other causes.</p>
<p>In the Triangle? See our local notes on <a href="ac-repair-raleigh-nc.html#capacitor">AC capacitor replacement in Raleigh</a>.</p>
""" + SAFETY + _src([("This Old House: AC capacitor replacement cost (2026)", "https://www.thisoldhouse.com/heating-cooling/ac-capacitor-cost"),
                     ("Angi: AC capacitor replacement cost", "https://angi.com/articles/how-much-does-it-cost-replace-ac-capacitor.htm"),
                     ("HomeAdvisor: AC capacitor replacement cost", "https://www.homeadvisor.com/cost/heating-and-cooling/replace-ac-capacitor"),
                     ("Smart Service: AC capacitor cost (2026)", "https://www.smartservice.com/blog/ac-capacitor-cost-how-much-to-replace")]),
))

# ---------------------------------------------------------------- 5. compressor cost
GUIDES.append(dict(
    slug="ac-compressor-replacement-cost.html", tone="var(--hot)", crumb="AC compressor replacement cost",
    title="AC Compressor Replacement Cost (2026): Under Warranty vs. Not",
    description="AC compressor replacement costs about $1,200 to $1,600 on average, and $600 to $1,200 if the part is under warranty. Learn when replacing the whole AC makes more sense.",
    h1="How much does AC compressor replacement cost?",
    tldr=" Expect about <strong>$1,200 to $1,600</strong> on average for a central AC, with most jobs between <strong>$800 and $2,500</strong>. If the compressor is under warranty, you usually pay only labor and refrigerant, around $600 to $1,200. On a system older than about 10 years, replacing the whole AC is often the better deal.",
    faqs=[
        ("How much does it cost to replace an AC compressor?", "National averages from 2026 cost surveys range from about $1,200 (Angi) to $1,550 (This Old House) for a central AC, with most jobs between $800 and $2,500. Large or two-stage units out of warranty can cost more."),
        ("Is it worth replacing the compressor or the whole AC?", "Replacing just the compressor usually makes sense on a newer unit under warranty. On a system over about 10 years old, especially one using R-22 or R-410A refrigerant, replacing the AC is often the smarter investment."),
        ("Does a warranty cover compressor replacement?", "Most manufacturers' parts warranties cover the compressor for 5 to 10 years or more if the unit was registered, but usually not labor or refrigerant. That can still cut the bill roughly in half."),
        ("How long does a compressor replacement take?", "Usually 4 to 6 hours for a central AC, sometimes longer for hard-to-reach or larger units."),
    ],
    content="""
<h2>AC compressor replacement cost at a glance</h2>
<div class="table-scroll"><table>
<tr><th>Situation</th><th>Typical cost</th></tr>
<tr><td>Under warranty (labor, refrigerant, materials)</td><td>$600 to $1,200</td></tr>
<tr><td>Out of warranty, typical central AC</td><td>$1,300 to $2,500</td></tr>
<tr><td>Out of warranty, larger or two-stage system</td><td>$2,500 to $4,500</td></tr>
<tr><td>Labor alone (4 to 6 hours)</td><td>$300 to $1,200</td></tr>
</table></div>
<p>Surveys differ: Angi puts the 2026 national average at $1,200, while This Old House's 2026 homeowner survey found $1,550. Some installer estimates for out-of-warranty jobs run higher, so get written quotes.</p>

<h2>Signs the compressor is failing</h2>
<ul class="checklist">
<li>The outdoor fan runs but the air inside stays warm</li>
<li>Loud clanking, grinding or screeching from the outdoor unit</li>
<li>The breaker trips every time the compressor tries to start</li>
<li>The unit starts, runs briefly and shuts off over and over</li>
</ul>
<p><strong>Get the diagnosis confirmed.</strong> A bad capacitor, contactor or hard-start problem can look like a dead compressor, and those cost a fraction as much. If you're quoted a compressor, ask how they tested it. On a big bill, a second opinion is worth the diagnostic fee.</p>

<h2>Compressor, condenser, or whole system?</h2>
<div class="table-scroll"><table>
<tr><th>Your situation</th><th>Usually the better choice</th></tr>
<tr><td>Under 8 years old, compressor under warranty</td><td>Replace the compressor</td></tr>
<tr><td>8 to 12 years old, out of warranty</td><td>Compare a compressor quote with a new outdoor unit quote</td></tr>
<tr><td>Over 12 years old, or uses R-22</td><td>Replace the system</td></tr>
</table></div>
<p>Use the <a href="repair-or-replace-ac.html">$5,000 rule</a>: multiply the system's age by the repair cost. A 12-year-old AC with a $1,800 compressor quote scores $21,600, far past the point where replacement makes sense. Not sure how old yours is? Try our <a href="hvac-serial-number-lookup.html">serial number lookup</a>.</p>

<h2>What affects the price</h2>
<ul>
<li><strong>Size:</strong> bigger systems (4 to 5 tons) need bigger, more expensive compressors and more refrigerant.</li>
<li><strong>Type:</strong> two-stage and variable-speed compressors cost more than single-stage.</li>
<li><strong>Refrigerant:</strong> the whole charge usually has to be replaced, and refrigerant prices have risen.</li>
<li><strong>Warranty:</strong> the single biggest factor. Check registration status before you agree to anything.</li>
<li><strong>Season:</strong> rates are often lower from fall through early spring.</li>
</ul>
""" + SAFETY + _src([("Angi: AC compressor cost (2026)", "https://www.angi.com/articles/ac-compressor-cost.htm"),
                     ("This Old House: AC compressor cost (2026)", "https://www.thisoldhouse.com/heating-cooling/ac-compressor-cost"),
                     ("HomeGuide: Home AC compressor replacement cost", "https://www.homeguide.com/costs/ac-compressor-cost"),
                     ("Carrier: What is an AC compressor?", "https://www.carrier.com/us/en/residential/hvac-resources/air-conditioners/ac-compressor/"),
                     ("HomeAdvisor: AC compressor replacement cost", "https://www.homeadvisor.com/cost/heating-and-cooling/home-ac-compressor-replacement-repair")]),
))

# ---------------------------------------------------------------- 6. furnace blowing cold air
GUIDES.append(dict(
    slug="furnace-blowing-cold-air.html", tone="var(--cold)", crumb="Furnace blowing cold air",
    title="Furnace Blowing Cold Air? 8 Causes and What to Check First",
    description="Furnace running but blowing cold air? Check the thermostat fan setting, filter and vent pipes first. Then learn the likely causes, from a dirty flame sensor to a failed igniter.",
    h1="Furnace blowing cold air? Check these first",
    tldr=" First, make sure the thermostat fan is set to Auto, not On. With On, the blower runs even when the burners are off. Then check the filter and, on high-efficiency furnaces, the vent pipes outside. If it still blows cold, a dirty flame sensor or failed igniter is the most likely cause.",
    faqs=[
        ("Why is my furnace blowing cold air?", "The most common reasons are a thermostat fan set to On, a dirty filter causing the furnace to overheat and shut off its burners, a dirty flame sensor, a failed igniter, or a blocked vent or condensate drain on high-efficiency models."),
        ("Is it normal for a furnace to blow cold air at first?", "Yes, briefly. Many furnaces run the burners for 30 to 90 seconds before the blower starts, but some air that's been sitting in the ducts will feel cool for a moment. It should turn warm within a minute or two."),
        ("How much does it cost to fix a furnace blowing cold air?", "Cleaning or replacing a flame sensor usually costs $75 to $300, and an igniter $150 to $450. Bigger repairs like a gas valve or control board cost more."),
        ("My heat pump is blowing cool air. Is that the same problem?", "Not necessarily. Heat pump air feels cooler than furnace air, and it briefly blows cool air during defrost cycles. See our heat pump repair guide for what's normal."),
    ],
    content="""
<h2>Check these first</h2>
<ol class="steps">
<li><strong>Thermostat fan setting:</strong> set it to Auto. On runs the blower nonstop, so you feel cold air between heating cycles.</li>
<li><strong>Thermostat mode and batteries:</strong> set to Heat, a few degrees above room temperature. Replace weak batteries.</li>
<li><strong>Air filter:</strong> a clogged filter makes the furnace overheat. A safety switch then shuts off the burners while the blower keeps running, which feels like cold air.</li>
<li><strong>Vent pipes:</strong> on high-efficiency furnaces, check the two white PVC pipes outside for snow, ice, leaves or nests.</li>
<li><strong>Furnace switch and door:</strong> make sure the light-style switch near the furnace is on, and the blower door is fully closed. It presses a safety switch.</li>
<li><strong>Gas supply:</strong> if other gas appliances work, the supply is probably fine. If you smell gas, leave and call for help from outside.</li>
</ol>

<h2>What's likely wrong</h2>
<h3>Dirty flame sensor</h3>
<p>The burners light, then shut off after a few seconds because the sensor can't confirm a flame. The blower keeps running and pushes cold air. It's one of the most common, and cheapest, furnace repairs: about $75 to $300.</p>
<h3>Failed igniter or pilot</h3>
<p>The furnace tries to start, you may hear clicking, but the burners never light. Hot-surface igniters wear out over time. Replacing one usually costs $150 to $450.</p>
<h3>Overheating</h3>
<p>Beyond a dirty filter, closed vents or a failing blower can make the furnace overheat and cycle its burners off. If it keeps happening after a new filter, have it checked.</p>
<h3>Clogged condensate line</h3>
<p>High-efficiency furnaces produce water that drains through a line and trap. When it clogs, a safety switch stops the burners.</p>
<h3>Leaky ducts</h3>
<p>If some rooms get warm air and others don't, ducts in an attic or crawlspace may have come apart, dumping heated air where you can't feel it.</p>
<h3>Control board or gas valve</h3>
<p>Less common, and more expensive. A technician can usually read a flashing error code on the furnace's control board to narrow it down.</p>

<div class="warn"><strong>Carbon monoxide:</strong> if your CO alarm sounds, or anyone feels dizzy, nauseous or headachy when the heat is on, get everyone outside and call 911.</div>

<p>For full furnace repair prices, see our <a href="furnace-repair.html">furnace repair guide</a>. If your system is a heat pump, see <a href="heat-pump-repair.html">heat pump repair</a>.</p>
""" + SAFETY + _src([("Filterbuy: Furnace repair cost", "https://filterbuy.com/resources/winter/furnace-repair-cost"),
                     ("Angi: Average furnace repair cost", "https://www.angi.com/articles/how-much-does-common-furnace-repair-cost.htm")]),
))

# ---------------------------------------------------------------- 7. heat pump repair
GUIDES.append(dict(
    slug="heat-pump-repair.html", tone="var(--mild)", crumb="Heat pump repair",
    title="Heat Pump Repair: Common Problems and Costs (2026)",
    description="Heat pump not heating, iced over, or running backup heat nonstop? Learn what's normal, the most common problems, and 2026 heat pump repair costs by part.",
    h1="Heat pump repair: common problems and what they cost",
    tldr=" Most heat pump repairs cost <strong>$150 to $650</strong>, about $400 on average. Some cool air and a 'whoosh' during defrost cycles are normal in winter. Constant ice, cold air for long stretches, or backup heat running nonstop mean something's wrong.",
    faqs=[
        ("How much does heat pump repair cost?", "Most repairs cost $150 to $650, around $400 on average. Small parts like capacitors and contactors are at the low end; reversing valves, coils and compressors cost much more."),
        ("Why is my heat pump blowing cold air in heat mode?", "It may be in a defrost cycle, which is normal and lasts a few minutes. If it continues, likely causes are a stuck reversing valve, low refrigerant, or a thermostat that isn't set up for a heat pump."),
        ("Is it normal for a heat pump to have ice on it?", "Light frost in cold, damp weather is normal, and the defrost cycle clears it regularly. A unit encased in thick ice that doesn't melt off has a problem with its defrost controls or airflow."),
        ("Should I repair or replace my heat pump?", "Most heat pumps last about 10 to 15 years. For an older unit facing a compressor or coil repair, replacement often makes more sense. Use the $5,000 rule: age times repair cost."),
    ],
    content="""
<h2>How a heat pump works</h2>
<p>A heat pump is an air conditioner that can run in reverse. In summer it moves heat out of your home. In winter, a reversing valve flips the refrigerant flow so it pulls heat from the outdoor air and brings it inside. Many homes in the South and West use heat pumps instead of furnaces, often with electric backup heat strips for the coldest days.</p>

<h2>What's normal</h2>
<ul class="checklist">
<li>Air from the vents feels warm but not hot. Heat pump air is cooler than furnace air.</li>
<li>Light frost on the outdoor unit in cold, damp weather</li>
<li>A defrost cycle every so often: the outdoor fan stops, you hear a whoosh, and you may see steam. It usually lasts a few minutes.</li>
<li>Backup heat comes on briefly in very cold weather or when you raise the thermostat a lot</li>
</ul>

<h2>Common problems</h2>
<h3>Blowing cold air in heat mode</h3>
<p>If it lasts longer than a defrost cycle, a stuck reversing valve, low refrigerant, or a thermostat configured for the wrong type of system are the usual causes.</p>
<h3>Iced over and not defrosting</h3>
<p>A faulty defrost control board, sensor or reversing valve can stop the defrost cycle. Defrost repairs typically cost $90 to $650.</p>
<h3>Backup heat running all the time</h3>
<p>Electric backup heat is expensive to run. If the "aux" or "emergency heat" light stays on and your bill jumps, the heat pump may not be doing its share.</p>
<h3>Won't turn on</h3>
<p>Check the thermostat, breakers and outdoor disconnect first. After that, a failed capacitor, contactor or control board is likely.</p>
<h3>Short cycling</h3>
<p>Turning on and off every few minutes can come from a thermostat in a bad spot, a dirty filter, low refrigerant, or a system that's too big for the house.</p>

<h2>Heat pump repair costs by part</h2>
<div class="table-scroll"><table>
<tr><th>Repair</th><th>Typical cost</th></tr>
<tr><td>Capacitor</td><td>$120 to $400</td></tr>
<tr><td>Contactor</td><td>$120 to $400</td></tr>
<tr><td>Thermostat</td><td>$80 to $350</td></tr>
<tr><td>Defrost or control board</td><td>$200 to $650</td></tr>
<tr><td>Outdoor fan motor</td><td>$250 to $900</td></tr>
<tr><td>Refrigerant leak repair and recharge</td><td>$200 to $1,500</td></tr>
<tr><td>Reversing valve</td><td>$350 to $1,250, more on hard-to-reach systems</td></tr>
<tr><td>Coil</td><td>$650 to $2,500</td></tr>
<tr><td>Compressor</td><td>$800 to $3,500</td></tr>
</table></div>
<p>Figures are from Carrier's published repair ranges and 2026 cost surveys. Reversing valve estimates vary the most; some sources put complex jobs well above $1,500.</p>

<h2>Repair or replace?</h2>
<p>Heat pumps typically last 10 to 15 years. For an older unit facing a compressor, coil or reversing valve repair, compare the quote with a new system using the <a href="repair-or-replace-ac.html">$5,000 rule</a>. Check its age with our <a href="hvac-serial-number-lookup.html">serial number lookup</a>.</p>
<p>Heat pumps are common in many of our warm-weather cities, including <a href="ac-repair-atlanta-ga.html">Atlanta</a>, <a href="ac-repair-nashville-tn.html">Nashville</a>, <a href="ac-repair-charlotte-nc.html">Charlotte</a>, <a href="ac-repair-raleigh-nc.html">Raleigh</a> and <a href="ac-repair-houston-tx.html">Houston</a>.</p>
""" + SAFETY + _src([("Carrier: Heat pump repair and troubleshooting", "https://www.carrier.com/us/en/residential/hvac-resources/heat-pumps/repairs.html"),
                     ("Fixr: Heat pump repair cost (2026)", "https://www.fixr.com/costs/heat-pump-repair"),
                     ("HomeAdvisor: Heat pump repair cost", "https://www.homeadvisor.com/cost/heating-and-cooling/repair-a-heat-pump"),
                     ("Trane: Heat pump repair guide", "https://www.trane.com/residential/en/products/heat-pumps/heat-pump-repair-guide/")]),
))
