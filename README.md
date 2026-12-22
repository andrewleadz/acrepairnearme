# acrepairnearme.com

Static site generator for acrepairnearme.com. Netlify runs `python3 build.py` on every push and publishes `dist/`.

Plain HTML/CSS, no build step needed to host. Upload the contents of this folder to any static host
(Netlify, Cloudflare Pages, Vercel, GitHub Pages, or your current host's public_html).

## Before launch
1. Edit `about.html` and `privacy.html`: search for `EDIT:` and fill in your contact email and business model.
2. Point the domain at your host and force HTTPS, and redirect `www` to the bare domain (or the reverse, but pick one).
3. Add Google Search Console, verify the domain, and submit `https://acrepairnearme.com/sitemap.xml`.
4. Set your number in `build.py` (SITE phone_display / phone_tel) and run `python3 build.py`. Optional: add Google Analytics; every call button fires a `click_to_call` event if `gtag` is present.

## Page addresses
Public addresses have no `.html` (for example `/ac-repair-cost`). Keep writing `.html` in the source files;
`clean_urls()` in `build.py` converts links, canonical tags and the sitemap, and redirects the old addresses.

## City phone numbers
Each of the 50 city pages has its own click-to-call number. Open `city_phones.csv` (in the source folder),
fill in the `phone` column for each city (any format, e.g. 602-555-1234), then run `python3 build.py`.
Cities left blank use a fictional (555) 555-01xx placeholder, and the build prints a reminder.
The main site number is set in `build.py` (SITE phone_display / phone_tel).

## Serial number lookup
`hvac-serial-number-lookup.html` runs entirely in the visitor's browser using `decoder.js` (no server needed).
To add brands, add a rule in `decoder.js` and a guide entry in `brands.py`.

## To regenerate
The source is in the parent folder: `pages.py` (guides), `cities.py` (city data, climate and licensing), `city_pages.py` (city page template), `city_phones.csv` (numbers), `styles.css`. Edit, then run `python3 build.py`.
