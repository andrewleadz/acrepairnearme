"""Hand-written local sections for priority cities. city_pages.py uses these in place of the
shared template text. Only add facts that are true for that city, and list the source."""

LOCAL = {
"raleigh": dict(
    updated=("2026-12-22", "December 22, 2026"),
    title="AC Repair in Raleigh, NC | Heat Pump & Furnace Repair",
    tldr="AC, heat pump or furnace out in Raleigh? Call {phone} to reach a technician who works inside the Beltline, in North Raleigh and out to Cary, Apex, Garner and Wake Forest. If the outdoor unit hums but won't start, a bad capacitor is a likely cause, usually a $100 to $400 repair.",
    climate_h="What Raleigh weather does to your system",
    climate="""<p>Around here, the trouble starts with the yellow stuff. Each spring, pine pollen coats cars, porches and the outdoor half of your AC, right before the first hot week. By July it's 91°F in the afternoon and still about 70°F overnight, so the system rarely gets a real break. January lows sit near 32°F, right around the point where rain turns to ice.</p>
<p>The house matters too. Older places inside the Beltline, in neighborhoods like Oakwood, Mordecai and Five Points, often had central air added long after they were built, with ducts squeezed into a crawlspace. Two-story homes in North Raleigh, Cary and Apex often have a second system or an air handler in the attic, which is why the upstairs is usually the first part to get hot.</p>""",
    ac="""<h3>Pollen-packed outdoor units</h3><p>When pollen mats the coil, the unit can't shed heat, so it runs longer and cools less. Once the worst has passed, usually by late April, switch the unit off and rinse the coil gently with a garden hose. Check your indoor filter monthly until then.</p>
<h3>Clogged drain lines</h3><p>A muggy Raleigh day puts a lot of water through your condensate line, and algae grows in it. If your air handler is in the attic, a clog can show up as a stain on the ceiling below, so don't wait on it. <a href="ac-leaking-water.html">How to clear a leaking AC</a>.</p>
<h3>Leaky crawlspace ducts</h3><p>If one room never cools, the AC itself may be fine. Ducts in a damp crawlspace can sag, sweat or come apart at the joints. Ask the technician to look at them before you agree to a bigger unit.</p>
<h3>Storm damage</h3><p>After a summer thunderstorm or a power flicker, check the breaker first. If it trips again after one reset, leave it off and call.</p>""",
    extra="""<h2 id="capacitor">AC capacitor replacement in Raleigh</h2>
<p>If the outdoor unit hums but the fan isn't turning, or the AC quits on the first 90-degree afternoon, suspect the capacitor. It's a small part that gives the fan and compressor the jolt to start, and heat wears it out.</p>
<ul class="checklist">
<li><strong>Typical price:</strong> $100 to $400 installed during regular hours. Nights and weekends cost more.</li>
<li><strong>Time:</strong> usually under an hour once the technician is there.</li>
<li><strong>Ask for:</strong> the rating in µF on your invoice, and a look at the contactor while the panel is open.</li>
</ul>
<p>Don't replace it yourself. A capacitor can hold a dangerous charge even with the power off. See <a href="ac-capacitor-replacement-cost.html">what a capacitor replacement should cost</a>.</p>""",
    heat_h="Heating repair in Raleigh: heat pumps and furnaces",
    heat="""<p>Many Raleigh-area homes heat with a heat pump, and plenty of others have a gas furnace. What goes wrong depends on which one you have.</p>
<h3>Heat pump running but the house is cold</h3><p>Air from a heat pump feels cooler than furnace air, and that's normal. A house that keeps losing degrees isn't. Low refrigerant, a stuck reversing valve or a failed defrost control are common reasons. <a href="heat-pump-repair.html">Heat pump repair guide</a>.</p>
<h3>Ice on the outdoor unit</h3><p>A little frost on a cold morning is fine, and the unit should melt it off. After an ice storm, or if it's a solid block, switch to emergency heat and call. Don't chip at it.</p>
<h3>"Aux heat" that never turns off</h3><p>Backup electric heat should help on the coldest nights only. If it stays on when it's 45°F outside, your power bill will show it.</p>
<h3>Gas furnace won't light</h3><p>A dirty flame sensor or worn igniter is the usual cause, and both are fairly cheap repairs. <a href="furnace-blowing-cold-air.html">Furnace blowing cold air?</a></p>""",
    safety="""<strong>Smell gas?</strong> Get everyone out first. Then, from a safe distance, call 911 or Enbridge Gas North Carolina (the old PSNC and Dominion gas company) at 1-877-776-2427. If a carbon monoxide alarm goes off, get out and call 911.""",
    cost="For AC, common Raleigh repairs are drain-line clearing ($75 to $250), capacitors ($100 to $400) and refrigerant leaks ($200 to $1,500). Heat pump repairs cost about the same, since one outdoor unit does both jobs. These are national price ranges, so use them to check a quote.",
    permit="""<h3>Replacing the whole system? Ask about the permit</h3>
<p>The City of Raleigh has a specific <a href="https://raleighnc.gov/node/40186" rel="noopener" target="_blank">permit for HVAC changeouts</a>, even when you swap like for like. Ask who is pulling it before you sign. If a contractor offers to skip it, find another one.</p>
<p>Before you buy, look up current heat pump rebates from Duke Energy and the state's <a href="https://www.deq.nc.gov/energy-climate/state-energy-office/energy-saver-north-carolina" rel="noopener" target="_blank">Energy Saver North Carolina</a> program, which has income limits. Both change, so check before you count on the money.</p>""",
    areas="Technicians reached through this number cover Raleigh, from downtown and inside the Beltline to North Raleigh and Brier Creek, plus Durham, Cary, Apex, Wake Forest, Garner, Holly Springs, Morrisville and Knightdale. Wait times are longest in the first real heat wave, so call early in the day if you can.",
    faqs=[
        ("Why won't my outdoor AC unit start in Raleigh?", "If it hums but the fan doesn't spin, a failed capacitor is the likely cause, and replacing one usually costs $100 to $400. If it's silent, check the breaker and the thermostat first. If the breaker trips again after one reset, leave it off and call a technician."),
        ("How much does AC repair cost in Raleigh?", "Most repairs land between $150 and $650. Drain clogs and capacitors are at the low end. Coils and compressors can run $1,000 to $3,000 or more. Ask for the diagnostic fee before anyone comes out."),
        ("When should I clean pollen off my AC in Raleigh?", "Wait until the heavy yellow pollen has passed, usually by late April. Turn the unit off, then rinse the outdoor coil gently with a garden hose. Don't use a pressure washer, because it bends the fins."),
        ("Do I need a permit to replace my HVAC system in Raleigh?", "Yes, plan on one. The City of Raleigh lists a permit for HVAC changeouts, including like-for-like replacements. Your contractor normally pulls it. If you live outside city limits, check with your own town or Wake County."),
        ("Is my heat pump broken if the air feels cool?", "Not always. Heat pump air is cooler than furnace air, so it can feel lukewarm even when all is well. If the house keeps getting colder or backup heat runs all day, have it checked."),
    ],
    sources=[("City of Raleigh: residential permit directory", "https://raleighnc.gov/node/40186"),
             ("Enbridge Gas North Carolina: gas safety", "https://www.enbridgegas.com/north-carolina/safety"),
             ("N.C. DEQ: Energy Saver North Carolina", "https://www.deq.nc.gov/energy-climate/state-energy-office/energy-saver-north-carolina"),
             ("Aire Serv of Wake County: pollen and HVAC filters", "https://www.aireserv.com/wake-county/about/blog/spring-allergies-how-ac-and-heat-pumps-filter-allergens-in-wake-county/")],
),
"albuquerque": dict(
    updated=("2026-12-22", "December 22, 2026"),
    title="AC Repair in Albuquerque, NM | Refrigerated Air & Swamp Coolers",
    tldr="Refrigerated air, swamp cooler or furnace acting up in Albuquerque? Call {phone} to reach a technician who works from the Westside to the Northeast Heights, plus Rio Rancho, Corrales and Los Lunas. Tell them which kind of cooling you have, and whether it's on the roof, so they bring the right parts.",
    climate_h="What the high desert does to your system",
    climate="""<p>At more than 5,000 feet, Albuquerque asks a lot of both your cooling and your heat. July afternoons average 92°F, January nights drop to about 26°F, and spring wind blows grit into everything in between. Then the monsoon shows up in July, and a swamp cooler that kept up fine in June suddenly can't.</p>
<p>Altitude matters too. The air is thinner here, so cooling equipment moves less heat and gas furnaces have to be set up for the elevation. If you're getting a new system, ask how the contractor sized it for Albuquerque.</p>""",
    ac="""<h3>Dust and cottonwood fluff</h3><p>Grit packs the outdoor coil all year. Near the bosque and in the North Valley, cottonwood fluff can blanket it in early summer. A coated coil makes the unit run hot. Turn the power off and rinse it gently with a garden hose.</p>
<h3>Rooftop units</h3><p>Plenty of homes here have the cooling on a flat roof, in full sun and wind. That's hard on capacitors, belts and wiring. It also isn't a safe place to troubleshoot in the heat, so check the thermostat, filter and breaker, then leave the roof to a technician.</p>
<h3>Low refrigerant</h3><p>Refrigerated air doesn't use up refrigerant. If someone says you need a top-off every summer, there's a leak, and it should be found and fixed.</p>""",
    extra="""<h2 id="swamp-cooler">Swamp cooler repair in Albuquerque</h2>
<p>Evaporative coolers do well in our dry May and June heat. When one quits cooling, it's usually one of these:</p>
<ul class="checklist">
<li><strong>Dry or crusted pads.</strong> Our hard water leaves scale that blocks water and air.</li>
<li><strong>A dead pump or stuck float.</strong> If the fan blows but the pads stay dry, look here first.</li>
<li><strong>A slipping belt.</strong> You'll hear a squeal or feel weak airflow.</li>
<li><strong>Monsoon humidity.</strong> If it worked in June and struggles in late July, the cooler may be fine. Damp air just can't take on much more water.</li>
<li><strong>Closed windows.</strong> A swamp cooler needs a window cracked open so air can leave.</li>
</ul>
<p><strong>Fall shutdown matters.</strong> Shut off the water and drain the pan and supply line before the first hard freeze, usually around late October or early November. A frozen line can split and leak onto your roof or into the house.</p>
<p><strong>Thinking of switching to refrigerated air?</strong> Get at least two quotes, and make sure each covers ductwork, electrical work and patching the roof. Swamp cooler ducts aren't always right for refrigerated air.</p>
<h2 id="emergency">Emergency AC repair in Albuquerque</h2>
<p>Call right away, day or night, if the house is getting dangerously hot and someone inside is older, very young or sick. Also call if you smell burning or the breaker keeps tripping. Turn the system off while you wait.</p>
<p>If everyone is safe, our dry air gives you some help. July nights average 67°F, so open up after dark, close the blinds in the morning, and you may be able to wait for a regular appointment and skip the after-hours fee. Here's <a href="emergency-ac-repair.html">when an AC problem is a real emergency</a>.</p>""",
    heat_h="Furnace and heating repair in Albuquerque",
    heat="""<p>Most homes here heat with gas, and a 26°F night is no time to find out the furnace won't start.</p>
<h3>Clicks but won't light</h3><p>The flame sensor or igniter is the first suspect. Dust makes this more common, and both are fairly cheap repairs. <a href="furnace-blowing-cold-air.html">Furnace blowing cold air?</a></p>
<h3>Starts, then shuts off</h3><p>A clogged filter, blocked vent or pressure switch can all do this. Change the filter first, especially after a windy spring.</p>
<h3>Cold drafts from the vents</h3><p>If your swamp cooler shares ducts with the furnace, check that the cooler's damper is closed for winter. Otherwise you're heating the roof.</p>""",
    safety="""<strong>Smell gas?</strong> Get everyone out first, then call 911 or New Mexico Gas Company from a safe distance. If a carbon monoxide alarm goes off, get out and call 911.""",
    cost="""Angi puts the <a href="https://match.angi.com/tloc/Albuquerque-NM/Central-A-C-Service-or-Repair" rel="nofollow noopener" target="_blank">average AC repair in Albuquerque</a> at $327, with most between $133 and $557. Nationally, a capacitor runs $100 to $400 and a refrigerant leak $200 to $1,500. On the furnace side, a flame sensor or igniter is usually $75 to $450. Ask if there's an extra charge for rooftop work.""",
    permit="""<h3>Replacing a system? Ask about the permit</h3>
<p>Albuquerque issues <a href="https://www.cabq.gov/planning/example/permits" rel="noopener" target="_blank">mechanical permits</a> to licensed contractors. Homeowners can apply too, but have to pass a city exam first. For a new furnace, refrigerated air or a swamp cooler conversion, ask your contractor who is pulling the permit. Rio Rancho runs its own permit office.</p>
<p>If you're buying a new evaporative cooler, check <a href="https://www.pnm.com/coolrebate" rel="noopener" target="_blank">PNM's cooler rebates</a> before you order, since only certain models qualify.</p>""",
    areas="Technicians reached through this number cover Albuquerque, including the Northeast Heights, Nob Hill, the North and South Valley and the Westside, plus Rio Rancho, Corrales, Los Ranchos, Bernalillo, Los Lunas and Placitas. The first hot week and the start of the monsoon are the busiest times, so call early in the day if you can.",
    faqs=[
        ("How much does AC repair cost in Albuquerque?", "Angi puts the Albuquerque average at $327, with most repairs between $133 and $557. A failed compressor or coil can cost well over $1,000. Ask about the diagnostic fee, and any extra charge for rooftop units, before you book."),
        ("Why does my swamp cooler stop working during monsoon season?", "It cools by evaporating water, and humid air can't take on much more. If it worked well in June and struggles in late July, the weather is the likely reason. If it's also blowing dry air, check the pump and pads."),
        ("When should I shut down my swamp cooler in Albuquerque?", "Before the first hard freeze, usually around late October or early November. Shut off the water, drain the pan and supply line, cover the cooler and close the damper."),
        ("Can I get emergency AC repair in Albuquerque?", "Call {disp} and say it's urgent, especially if someone at home is older, very young or sick. After-hours visits cost more, so ask for the fee up front. If it's a medical emergency, call 911."),
        ("Do I need a permit to replace my AC or furnace in Albuquerque?", "Plan on needing a mechanical permit, and ask your contractor to show you it. Homeowners can apply for their own, but they have to pass a city exam first. Rio Rancho and other towns have their own rules."),
    ],
    sources=[("City of Albuquerque: permits", "https://www.cabq.gov/planning/example/permits"),
             ("New Mexico Office of the State Engineer: evaporative cooler guide", "https://www.ose.nm.gov/WUC/Brochures/evap_coolers_brochure.pdf"),
             ("PNM: evaporative cooling rebates", "https://www.pnm.com/coolrebate"),
             ("Angi: AC repair prices in Albuquerque", "https://match.angi.com/tloc/Albuquerque-NM/Central-A-C-Service-or-Repair")],
),
}
