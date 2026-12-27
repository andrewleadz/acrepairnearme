"""Paid-traffic landing pages (Google Ads / Microsoft Ads): one per city plus a general page.
Built into dist/lp/. They are noindex and left out of the sitemap so they don't compete with SEO pages.
Each page has one goal (a phone call), uses the city's own number, and states the referral
disclosure near the call button, as Google Ads' misrepresentation policy expects."""
import html

CSS = """
.lp-top{background:var(--ink);color:#fff}
.lp-top .wrap{display:flex;align-items:center;justify-content:space-between;min-height:62px;gap:12px}
.lp-hero{background:var(--ink);color:#fff;padding:30px 0 40px}
.lp-hero h1{color:#fff;font-size:clamp(40px,7vw,78px);font-stretch:62%;line-height:.95;margin:0 0 14px}
.lp-hero p{color:#D6D4F0;font-size:20px;max-width:620px}
.lp-call{display:flex;flex-direction:column;align-items:flex-start;gap:8px;margin:22px 0 10px}
.lp-call .btn{font-size:clamp(24px,4.4vw,34px);padding:18px 30px}
.lp-call small{color:#B9B6E0;font-size:15px}
.lp-disclose{font-size:14px;color:#B9B6E0;max-width:620px;margin:8px 0 0}
.lp-points{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin:34px 0}
.lp-points div{background:var(--white);border-radius:16px;padding:18px;border-top:6px solid var(--tone)}
.lp-points h3{margin:0 0 6px;font-size:22px}
.lp-points p{margin:0;font-size:16px;color:var(--ink-2)}
.lp-body{max-width:760px;margin:0 auto;padding:10px 22px 30px}
.lp-foot{color:var(--muted);font-size:13px;text-align:center;padding:20px 22px 40px}
.lp-foot a{color:var(--muted)}
@media(max-width:720px){.lp-points{grid-template-columns:1fr}.lp-top .btn{display:none}}
"""


def _page(title, desc, h1, lead, disp, tel, tone, extra, canonical_url, ga_place, base="../"):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="{canonical_url}">
<meta name="theme-color" content="#1C1A4A">
<link rel="icon" href="{base}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{base}styles.css">
<style>{CSS}</style>
</head>
<body style="--tone:{tone}">
<header class="lp-top"><div class="wrap">
  <a class="logo" aria-label="AC Repair Near Me, home" href="{base}index.html"><svg class="logo-roof" width="46" height="27" viewBox="0 0 140 80" aria-hidden="true"><defs><linearGradient id="lgRoof" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2B6BFF"/><stop offset=".5" stop-color="#8A5CF6"/><stop offset="1" stop-color="#F0352B"/></linearGradient></defs><rect x="97" y="6" width="14" height="44" rx="7" fill="#F0352B"/><rect x="102" y="12" width="4" height="22" rx="2" fill="#FFFFFF"/><path d="M12 70 L70 18 L128 70" fill="none" stroke="url(#lgRoof)" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="logo-words"><span class="logo-name">AC Repair</span><span class="logo-sub">NEAR ME</span></span></a>
  <a class="btn btn-call head-call" href="tel:{tel}" data-call="lp-header">📞 {disp}</a>
</div></header>
<main>
<section class="lp-hero"><div class="wrap">
  <h1>{h1}</h1>
  <p>{lead}</p>
  <div class="lp-call">
    <a class="btn btn-call" href="tel:{tel}" data-call="lp-hero">📞 Call {disp}</a>
    <small>Free to call. Same-day visits are often available.</small>
  </div>
  <p class="lp-disclose">AC Repair Near Me is a free referral service, not an HVAC contractor. Your call is answered by or forwarded to an independent, licensed HVAC provider in your area. We may be paid for referrals.</p>
</div></section>
<div class="lp-body">
  <div class="lp-points">
    <div><h3>Local technicians</h3><p>Connect with a provider who works in your area, not a national call center.</p></div>
    <div><h3>AC and heating</h3><p>No cooling, no heat, strange noises, leaks or a unit that won't start.</p></div>
    <div><h3>Know the cost first</h3><p>Ask about the diagnostic fee on the phone, and get a written estimate before work starts.</p></div>
  </div>
  {extra}
  <p><strong>Before you call:</strong> check that the thermostat is set to Cool or Heat, and that the breakers for your system haven't tripped. If you smell gas or burning, leave the house and call 911 or your gas company first.</p>
  <p style="margin-top:28px"><a class="btn btn-call" href="tel:{tel}" data-call="lp-bottom">📞 Call {disp}</a></p>
</div>
</main>
<footer class="lp-foot">
  <p>AC Repair Near Me is an independent referral service. Calls are answered by or forwarded to independent, licensed HVAC service providers; we may be paid for referrals. Repair prices are set by the provider.</p>
  <p><a href="{base}privacy.html">Privacy policy</a> &nbsp; <a href="{base}about.html">About us</a></p>
</footer>
<a class="sticky-call" href="tel:{tel}" data-call="lp-sticky">📞 Call {disp}</a>
<script>
document.addEventListener('click',function(e){{var a=e.target.closest('a[href^="tel:"]');if(!a)return;
if(window.gtag)gtag('event','click_to_call',{{placement:a.getAttribute('data-call'),page_type:'paid_lp',lp:'{ga_place}'}});}});
</script>
</body>
</html>
"""


def city_lp(c, site, tone):
    n, st = c["name"], c["st"]
    subs = ", ".join(c["suburbs"][:2]) + " and " + c["suburbs"][2]
    hot = c["jh"] >= 93
    cold = c["wl"] <= 22
    h1 = f"AC or heat out in {n}?"
    lead = f"Call now to reach a licensed HVAC technician serving {n} and nearby areas like {subs}."
    if hot:
        climate = f"In {n}, July averages {c['jh']}°F with nights near {c['jl']}°F, so a broken AC can make a home dangerous quickly, especially for older adults, babies and pets."
    elif cold:
        climate = f"In {n}, January nights average {c['wl']}°F, so a furnace that quits overnight needs attention fast."
    else:
        climate = f"{n} summers average {c['jh']}°F and winter nights {c['wl']}°F, so both your AC and heat work hard."
    extra = (f"<h2>{n} AC and furnace repair</h2><p>{climate}</p>"
             "<p>Common repairs include capacitors and contactors ($100 to $400), clogged drain lines ($75 to $250) and furnace igniters or flame sensors ($75 to $450). "
             "Bigger jobs like compressors cost more, so ask for a written estimate.</p>")
    return _page(
        title=f"AC Repair {n}, {st} | Call {c['phone_display']}",
        desc=f"AC or heating repair in {n}. Call {c['phone_display']} to reach a licensed local HVAC technician.",
        h1=h1, lead=lead, disp=c["phone_display"], tel=c["phone_tel"], tone=tone, extra=extra,
        canonical_url=f"{site['domain']}/{c['slug']}", ga_place=c["key"])


def general_lp(site):
    extra = ("<h2>What we can help with</h2><ul class=\"checklist\">"
             "<li>AC blowing warm air or not turning on</li><li>Outdoor unit humming or not running</li>"
             "<li>Water leaking or ice on the lines</li><li>Furnace not heating or blowing cold air</li>"
             "<li>Heat pump problems</li></ul>")
    return _page(
        title=f"AC Repair Near You | Call {site['phone_display']}",
        desc=f"Need AC or heating repair? Call {site['phone_display']} to reach a licensed HVAC technician near you.",
        h1="AC broken? Talk to a local tech today.",
        lead="One call connects you with a licensed HVAC technician in your area for AC and heating repair.",
        disp=site["phone_display"], tel=site["phone_tel"], tone="var(--warm)", extra=extra,
        canonical_url=f"{site['domain']}/", ga_place="general")
