# Driver.in

India's driver hub: **hire a driver, drive for a living, pass your licence test.** A fast, fully static site for GitHub Pages (free plan, `main` branch, root folder).

## What's inside

- **Lead generation**: 3-step *Hire a driver* funnel (with live fair-salary hint), fleet/business enquiry, driver registration, employer job posts, job alerts, driving-school enquiries, partner enquiries.
- **Traffic engines**: learner's licence mock test (Sarathi pattern, 131 bilingual questions, readiness meter, challenge bank, history), 61 original SVG road signs with Hindi names and flashcards, traffic fines table + estimator, fuel prices.
- **11 tools**: trip cost, driver salary, hire vs drive vs cab, EV vs petrol vs CNG, EMI, licence eligibility, DL validity, licence journey, stopping distance, break planner, driver agreement generator.
- **Content**: 18 guides, 12 city hubs, road-safety hub, video academy, daily news.
- **Revenue**: AdSense (`ca-pub-6620975821265271`) on every content page + `ads.txt`; lead forms; Support (PayPal + pledge form); Contests; Careers; Partners.
- **Privacy of the inbox**: every form posts to FormSubmit; the inbox is stored encoded in `assets/js/config.js` and assembled only at submit time. It never appears in page text or links. The sale/sponsorship strip on every page links to the owner's contact page without showing the domain.

## Build

```bash
python3 _build/build.py      # renders all pages, data/questions.json, assets/js/signs-data.js, sitemap
python3 _build/refresh.py    # news + video check + fuel prices (needs internet)
```

No dependencies. Pages live in `_build/pages.py`, guides in `_build/content/guides/*.html` (JSON meta header + HTML body), signs in `_build/signs.py`, questions in `_build/questions.py`, data in `data/*.json`.

## Automation

`.github/workflows/auto-refresh.yml` runs daily (06:11 IST), on every push to `main` and on demand: refreshes headlines, validates YouTube videos through oEmbed (drops removed ones, fixes titles), updates fuel prices with strict validation (keeps the last good data on failure), rebuilds every page and the sitemap, commits, mirrors `main` to `gh-pages`, and asks Pages to rebuild.

## Launch checklist

1. **Pages**: Settings → Pages → Deploy from a branch → `main` / `(root)`. The workflow also mirrors `main` to `gh-pages` after every run, so the live site stays identical whichever branch Pages serves.
2. **Forms**: submit any form once on the live site, then click **Activate** in the FormSubmit email. Optional: paste the random alias FormSubmit gives you into `formAlias` in `assets/js/config.js`.
3. **Custom domain `driver.in`**: DNS A records `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`; `www` CNAME → `webworksa1.github.io`. Add the domain in Settings → Pages and tick *Enforce HTTPS*. (`ads.txt` is read from the domain root, so AdSense needs the custom domain.)
4. **AdSense**: add `driver.in` under Sites, enable Auto ads and the Google consent message for EEA/UK. Optional fixed units: paste slot IDs into `adSlots` in `config.js`.
5. **Search Console**: verify the domain and submit `https://driver.in/sitemap.xml`.
6. **Support**: the Support page opens a PayPal payment for the site inbox; that inbox needs a PayPal account to receive funds.

See `PROMPT.md` for the phase-wise build prompt and `RESEARCH.md` for the 39-site competitive research.
