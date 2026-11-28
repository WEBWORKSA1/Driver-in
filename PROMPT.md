# Driver.in — phase-wise build prompt

Use these phases in order. Each phase is a self-contained prompt you can hand to a developer or an AI builder. The site in this repo was built from them.

---

## The idea (why this one wins)

**Driver.in = India's neutral driver hub: hire a driver, drive for work, pass the licence test.**

Three audiences type the word "driver" into Google in India, and today each is served by a different single-purpose site (DriveU for trips, apna/WorkIndia for jobs, BankBazaar/Cars24 for LL questions, Policybazaar for challans). An exact-match .in domain can own the hub that joins them.

| Revenue line | Mechanism | Unit economics (assumptions, verify with partners) |
|---|---|---|
| Hire-a-driver leads (primary) | Multi-step lead form → sell to vetted driver agencies or place directly | Household drivers earn ~₹15–25k/month (Helpers Near Me: ₹17–18k Delhi, ₹22–25k luxury/expat). Agencies commonly charge a placement fee near one month's salary. 20 placements/month ≈ ₹3–4 lakh. Lead resale alternative: ₹300–800 per qualified lead. |
| B2B fleet & corporate drivers | Bulk requests (offices, schools, hospitals, logistics) | One contract = many placements; Driver Hire UK built a 100-office business on this. |
| AdSense (floor) | High-volume informational traffic: LL mock test, road signs, fines, licence fees, fuel cost | Indian auto/insurance-adjacent pages: assume ₹60–200 RPM. 3 lakh monthly pageviews ≈ ₹18k–60k/month. |
| Partner leads | Driving schools (courses ₹4,000–9,000 + GST), motor insurance, FASTag, dashcams, EV charging | ₹100–500 per enquiry; insurance pays the most. |
| Sponsorships | Contest prize sponsors, "Safe Driver Challenge" title sponsor, newsletter | Flat monthly fee. |
| Supporters | Donations (PayPal) + pledges (UPI/bank/CSR on request) | Covers operations, promotion, contests. |

Bold path: run placements in-house in 3 metros (Delhi NCR, Mumbai, Bengaluru) and keep the fee. Safe path: resell leads to 3–5 agencies per city and never touch operations.

---

## Phase 1 — Foundation and compliance

> Build a fully static, mobile-first website for **Driver.in** that runs on GitHub Pages (free plan, `main` branch, root folder). No server, no build step required at view time. Every page must work when the site is served from a sub-path (`/Driver-in/`) and from the custom domain, so use only relative links.
>
> On every page:
> 1. In `<head>`: `<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6620975821265271" crossorigin="anonymous"></script>`, canonical URL on `https://driver.in/`, meta description, Open Graph tags, JSON-LD.
> 2. A top strip reading exactly: "contact, if you are interested in this website/domain name/Sponsorship/Advertisement/Partnership", linked to the owner's contact page. The destination domain must never be shown as text.
> 3. Header with logo, navigation, and a primary "Hire a driver" button. Footer with legal links and the trademark/copyright notice.
> 4. Cookie consent with "Accept all" and "Essential only" (essential → non-personalised ads).
>
> Ship `ads.txt` (`google.com, pub-6620975821265271, DIRECT, f08c47fec0942fa0`), `robots.txt`, `sitemap.xml`, `manifest.webmanifest`, `404.html`.
>
> AdSense approval checklist: original content on every page (no thin or copied text), About, Contact, Privacy (with Google advertising cookies and opt-out), Terms, Disclaimer (not a government site), Editorial policy, clear navigation, no pop-ups that block content, no misleading buttons near ads, no ads on thank-you/error pages.

## Phase 2 — Brand and design system

> Visual language comes from Indian roads, not from a template:
> - Highway green `#0F5C3A` (NH direction boards) for primary surfaces.
> - Commercial-plate yellow `#F5C518` for the main call to action (yellow plate = vehicle for hire).
> - Tarmac `#1E2326` for text and dark bands; concrete `#EEF0EC` for quiet sections.
> - Signal red `#C8202F` only for prohibitions and errors; information blue `#1F4E9E` for links and informatory signs.
> - Type: Overpass (open-source, derived from highway signage lettering) for Latin; Hind for Devanagari.
> - The one bold element: the home hero is a green gantry sign with three destinations (Hire a driver, Find driving work, Pass your LL test). Everything else stays quiet.
> - Logo: a yellow number plate reading DRIVER.IN with a blue IND strip.
> - Accessibility: 4.5:1 contrast, visible focus, 44 px tap targets, `prefers-reduced-motion`, works without JavaScript for reading.

## Phase 3 — Lead generation (the money pages)

> **/hire/** — "Hire a driver" multi-step form, the most prominent conversion on the site:
> - Step 1: need type tiles (full-time personal/family, on-call/hourly, outstation trip, corporate/fleet, commercial/goods, temporary cover).
> - Step 2: city, area, car type (manual/automatic, hatch/sedan/SUV/luxury/EV), duty hours, start date, duration, preferred language, budget (pre-filled from the salary calculator), accommodation/food.
> - Step 3: name, mobile (+91), WhatsApp opt-in, optional email, notes, explicit consent checkbox.
> - Progress bar, back/next, honeypot spam trap, success state, exit-intent reminder (desktop, once a week), sticky mobile CTA.
> - Trust block: how matching works, verification checklist (ID, licence check on Parivahan, police verification, references, trial day), FAQ.
> - B2B section for fleets with its own short form.
>
> **/drive/** — "Register as a driver": licence class, transport badge, years, vehicles driven, role (personal, cab, goods, bus, ambulance), availability, city, expected salary, languages, police verification status, contact + consent.
>
> **/jobs/** — "Post a driver job" (employer form) + "Get job alerts" (driver form) + sourced pay table + directory of platforms with their stated requirements. No invented job listings.
>
> **Driving school / corporate training enquiry** on /licence/ and /partners/.
>
> All forms post to FormSubmit via AJAX. Use one owner inbox for the whole site; store it encoded in `assets/js/config.js` and assemble it only at submit time so it never appears in HTML, text, or link labels.

## Phase 4 — Traffic engines (tools and tests)

> - **LL mock test** (/ll-test/): Sarathi pattern (15 questions, 9 to pass, 30 s each), practice (untimed, instant explanations), signs-only, Challenge Bank (only questions you missed), marathon (all). English/हिंदी toggle. Topic readiness meter, attempt history (localStorage), review screen, share score.
> - **Road signs** (/road-signs/): every sign drawn as original SVG, grouped mandatory/cautionary/informatory, search, flashcards, Hindi names.
> - **Traffic fines** (/fines/): Motor Vehicles (Amendment) Act 2019 amounts, searchable, multi-select fine estimator, how to check and contest challans on the official portal, scam warning.
> - **Tools** (/tools/…): trip fuel cost, driver salary calculator, hire vs drive vs cab, EV vs petrol vs CNG, car loan EMI, licence eligibility checker, DL validity calculator, licence journey planner (LL date → earliest DL test → LL expiry), stopping distance, fatigue/break planner, household driver agreement generator (printable).
> - **Fuel prices** (/fuel-prices/): city table with date and source.

## Phase 5 — Content (what gets the site approved and ranked)

> 18 original long-form guides (600–1,200 words, each with a summary box, steps, table where useful, FAQ, "last reviewed" date, sources): learner's licence online, permanent DL test, renewal, IDP, transport badge, hiring a trustworthy driver, driver salary guide, cab driving, bike-taxi captain, truck driving career, defensive driving, night and highway driving, monsoon driving, after an accident (Good Samaritan law, golden hour), e-challan, documents to carry (DigiLocker/mParivahan), LL test tips, EV driving basics.
> Road safety hub with MoRTH 2023 data and emergency numbers (112, 108, NHAI 1033). Video academy (YouTube, privacy-enhanced, click-to-load). City hubs for the top 10 hiring cities.

## Phase 6 — Self-updating automation

> `.github/workflows/auto-refresh.yml` runs daily and on demand:
> 1. `_build/refresh.py` pulls India road/licence/fuel/driver-job headlines from Google News RSS into `data/news.json`; validates every YouTube video through oEmbed (drops removed videos, refreshes titles) in `data/videos.json`; attempts a fuel-price update with strict validation, keeping the last good data on any failure.
> 2. `_build/build.py` re-renders every page (news page, home "latest" strip, sitemap `lastmod`).
> 3. Commits only when something changed and mirrors `main` to `gh-pages`.

## Phase 7 — Community revenue

> - **/support/**: one-time and monthly support (PayPal), suggested amounts, what support pays for (operations, promotion and marketing, hiring, contests and prizes), pledge form for UPI/bank/CSR so no payment details are published.
> - **/contests/**: Safe Driver Challenge (monthly quiz), Driver of the Month nominations, Road Safety Reel contest, with official rules, eligibility, judging, prize policy (sponsor-funded; confirmed prizes listed on the card), and "sponsor this contest".
> - **/careers/**: open roles (Hindi/regional content writers, road-safety educator, video creator, city partnerships, verification partners, interns) with an application form.
> - **/partners/**: advertising and sponsorship packages, partner types, enquiry form, plus the owner's domain/sponsorship contact link.

## Phase 8 — Legal and trust

> About, Contact, Privacy, Cookies, Terms, Disclaimer ("Driver.in is not affiliated with the Ministry of Road Transport & Highways, Parivahan, any RTO or any app named on the site"), Editorial policy, Affiliate disclosure, Accessibility, Trademark & copyright disclosure (all third-party names belong to their owners and are used only to identify them; road-sign drawings are original renderings of public standard signs; "Driver.in" is used as a domain name and descriptive mark, no claim over the generic word "driver").

## Phase 9 — Launch

> 1. Push to `WEBWORKSA1/Driver-in`, enable Pages from `main` / root.
> 2. Point `driver.in` DNS at GitHub Pages (A records 185.199.108–111.153, `www` CNAME to `webworksa1.github.io`), add the domain in Settings → Pages, enforce HTTPS.
> 3. Submit one form to activate FormSubmit.
> 4. Add the site in AdSense, enable Auto ads and the consent message; submit the sitemap in Search Console.
