#!/usr/bin/env python3
"""Driver.in static site generator.

Renders every page from pages.py, the guides in _build/content/guides, and data/*.json into plain
HTML that runs on GitHub Pages (free plan, main branch, root folder). No third-party dependencies.

    python3 _build/build.py
"""
import datetime as dt
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import signs  # noqa: E402
import questions  # noqa: E402

SITE = "Driver.in"
BASE = "https://driver.in"
ADSENSE = "ca-pub-6620975821265271"
TODAY = dt.date.today()
CONTACT_URL = "https://web.works/contact"
SALE_TEXT = "contact, if you are interested in this website/development/Sponsorship/Advertisement/Partnership"

PAGES = []  # dicts: path, title, desc, body, opts


def esc(s):
    return html.escape(str(s), quote=True)


def load(name, default):
    try:
        with open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def add(path, title, desc, body, **opts):
    PAGES.append({"path": path, "title": title, "desc": desc, "body": body, "opts": opts})


# ---------------------------------------------------------------- layout
NAV = [
    ("Hire a driver", [("hire/", "Hire a driver", "Full-time, on-call or outstation"), ("hire/#fleet", "Drivers for business", "Fleets, offices, schools"),
                       ("tools/driver-salary/", "Driver salary calculator", "What is fair pay in your city"), ("guides/hire-a-trustworthy-driver/", "Hiring safely", "Verification checklist"),
                       ("cities/", "Cities", "Pay and hiring tips by city")]),
    ("Drive and earn", [("drive/", "Register as a driver", "Get matched with employers"), ("jobs/", "Driver jobs", "Post a job or get job alerts"),
                        ("drive/#platforms", "Cab, bike-taxi and goods apps", "What each one asks for"), ("guides/truck-driver-career/", "Truck driving career", "Licences, loads and pay")]),
    ("Licence", [("ll-test/", "LL mock test", "Sarathi pattern, English and हिंदी"), ("road-signs/", "Road signs", "All signs with meanings"),
                 ("licence/", "Driving licence guide", "LL, DL, fees, renewal"), ("fines/", "Traffic fines", "Penalties and fine estimator"),
                 ("guides/international-driving-permit/", "International Driving Permit", "Drive abroad legally")]),
    ("Tools", "tools/"),
    ("Safety", "safety/"),
    ("More", [("guides/", "Guides", "Step-by-step help"), ("videos/", "Videos", "Watch and learn"), ("news/", "News", "Updated daily"),
              ("fuel-prices/", "Fuel prices", "Petrol and diesel by city"), ("contests/", "Contests", "Win prizes for safe driving"),
              ("support/", "Support Driver.in", "Help keep it free"), ("careers/", "Careers", "Work with us"), ("partners/", "Partner with us", "Advertise and sponsor")]),
]


def plate(r):
    return '<a class="plate" href="%s" aria-label="Driver.in home"><span class="ind" aria-hidden="true">IND</span><span class="txt">DRIVER.IN</span></a>' % (r or "./")


def header(r, path):
    items = []
    for label, target in NAV:
        if isinstance(target, str):
            cur = ' aria-current="page"' if path.startswith(target) else ""
            items.append('<a href="%s%s"%s>%s</a>' % (r, target, cur, label))
        else:
            links = "".join('<a href="%s%s">%s<span>%s</span></a>' % (r, h, t, d) for h, t, d in target)
            items.append('<div class="dd"><button type="button" aria-expanded="false">%s</button><div class="dd-menu">%s</div></div>' % (label, links))
    return ('<div class="topstrip"><a href="%s" target="_blank" rel="noopener">%s</a></div>'
            '<header class="site-header"><div class="wrap">%s'
            '<nav class="nav" aria-label="Main"><div class="close-row">%s<button type="button" class="icon-btn" data-menu-close aria-label="Close menu">✕</button></div>%s'
            '<a class="btn btn-sm" href="%shire/" style="margin-top:.6rem" data-mobile-only>Hire a driver</a></nav>'
            '<div class="header-actions"><button type="button" class="icon-btn" data-theme-toggle aria-label="Switch to dark theme">☾</button>'
            '<a class="btn btn-sm btn-hire-top" href="%shire/">Hire a driver</a>'
            '<button type="button" class="icon-btn menu-btn" data-menu aria-expanded="false" aria-label="Open menu">☰</button></div></div>'
            '<div class="nav-scrim"></div></header>') % (CONTACT_URL, SALE_TEXT, plate(r), plate(r), "".join(items), r, r)


FOOT = [
    ("Hire", [("hire/", "Hire a driver"), ("hire/#fleet", "Drivers for business"), ("tools/driver-salary/", "Driver salary calculator"), ("tools/driver-agreement/", "Driver agreement template"), ("cities/", "Cities")]),
    ("Drive", [("drive/", "Register as a driver"), ("jobs/", "Driver jobs"), ("drive/#platforms", "Driving apps compared"), ("guides/driver-salary-guide/", "Driver salary guide")]),
    ("Learn", [("ll-test/", "LL mock test"), ("road-signs/", "Road signs"), ("licence/", "Licence guide"), ("fines/", "Traffic fines"), ("guides/", "All guides"), ("videos/", "Videos")]),
    ("Driver.in", [("about/", "About"), ("contact/", "Contact"), ("partners/", "Advertise and partner"), ("support/", "Support us"), ("contests/", "Contests"), ("careers/", "Careers"), ("news/", "News")]),
    ("Policies", [("privacy/", "Privacy"), ("terms/", "Terms"), ("disclaimer/", "Disclaimer"), ("cookies/", "Cookies"), ("trademark/", "Trademark and copyright"), ("editorial-policy/", "Editorial policy"), ("affiliate-disclosure/", "Advertising disclosure"), ("accessibility/", "Accessibility"), ("sitemap/", "Sitemap")]),
]


def footer(r):
    cols = "".join("<div><h4>%s</h4><ul>%s</ul></div>" % (h, "".join('<li><a href="%s%s">%s</a></li>' % (r, u, t) for u, t in links)) for h, links in FOOT)
    return ('<footer class="site-footer"><div class="wrap"><div class="fgrid"><div class="fbrand">%s<p>Hire a driver, drive for a living, or get your licence. Built for Indian roads.</p></div>%s</div>'
            '<div class="fnote"><p>Driver.in is an independent information and matching service. It is not affiliated with the Ministry of Road Transport &amp; Highways, Parivahan, any RTO, state transport department, or any company named on this site. Always complete official applications and payments on government portals.</p>'
            '<p>All product names, logos and brands are property of their respective owners and are used for identification only. Road-sign illustrations are original Driver.in drawings of public standard signs. <a href="%strademark/">Trademark and copyright notice</a>.</p>'
            '<p><a href="%s" target="_blank" rel="noopener">Interested in this website, the domain name, sponsorship, advertising or a partnership? Get in touch.</a></p>'
            '<p>© <span data-year>%d</span> Driver.in. Content updated %s. <a href="#" data-cookie-settings>Cookie settings</a></p></div></div></footer>') % (plate(r), cols, r, CONTACT_URL, TODAY.year, TODAY.strftime("%d %b %Y"))


COOKIE = ('<div class="cookie" role="dialog" aria-label="Cookie choice"><p>We use cookies for ads (Google AdSense) and to remember your test progress on this device. '
          '<a href="{r}cookies/">Cookie policy</a></p><div class="btn-row"><button type="button" class="btn btn-sm" data-consent="all">Accept all</button>'
          '<button type="button" class="btn btn-sm btn-white" data-consent="essential">Essential only</button></div></div>')

EXIT = ('<div class="modal" id="exit-modal" role="dialog" aria-modal="true" aria-labelledby="exit-t"><div class="modal-box">'
        '<button type="button" class="icon-btn x" data-close aria-label="Close">✕</button><h2 id="exit-t" style="font-size:var(--step-2)">Still need a driver?</h2>'
        '<p>Tell us the city and the duty. It takes a minute, it is free, and we reply within one working day.</p>'
        '<a class="btn btn-block" href="{r}hire/">Request a driver</a></div></div>')


def jsonld_breadcrumb(path, title):
    parts = [p for p in path.strip("/").split("/") if p]
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"}]
    acc = ""
    for i, p in enumerate(parts):
        acc += p + "/"
        items.append({"@type": "ListItem", "position": i + 2, "name": title if i == len(parts) - 1 else p.replace("-", " ").title(), "item": BASE + "/" + acc})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


def render(p):
    path = p["path"]
    depth = 0 if path in ("", "404.html") else path.strip("/").count("/") + 1
    r = "../" * depth
    base_tag = ""
    if path == "404.html":
        # 404 is served at any depth: set <base> to the site root on github.io (/Driver-in/) or the custom domain (/)
        r = ""
        base_tag = '<script>document.write(\'<base href="\'+(/^\\/driver-in\\//i.test(location.pathname)?location.pathname.slice(0,11):"/")+\'">\')</script>'
    o = p["opts"]
    canonical = BASE + "/" + (path if path != "404.html" else "")
    title = p["title"] if p["title"].endswith(SITE) or path == "" else p["title"] + " | " + SITE
    ld = o.get("jsonld", [])
    if path and path != "404.html":
        ld = [jsonld_breadcrumb(path, p["title"])] + ld
    ld_html = "".join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in ld)
    ads = "" if o.get("noads") else '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=%s" crossorigin="anonymous"></script>' % ADSENSE
    robots = '<meta name="robots" content="noindex,follow">' if o.get("noindex") else '<meta name="robots" content="index,follow,max-image-preview:large">'
    scripts = ["assets/js/config.js"] + o.get("scripts", []) + ["assets/js/site.js"] + o.get("after", [])
    pre = o.get("inline_pre", "")
    script_html = pre + "".join('<script defer src="%s%s?v=%s"></script>' % (r, s, TODAY.strftime("%Y%m%d")) for s in scripts)
    head = ('<!DOCTYPE html><html lang="en-IN" class="no-js" data-root="%s"><head><meta charset="utf-8">{BASE_TAG}'
            '<meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title>'
            '<meta name="description" content="%s">%s<link rel="canonical" href="%s">'
            '<meta name="theme-color" content="#0F5C3A"><meta property="og:type" content="%s"><meta property="og:site_name" content="Driver.in">'
            '<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s">'
            '<meta property="og:image" content="%s/assets/img/og.png"><meta property="og:locale" content="en_IN"><meta name="twitter:card" content="summary_large_image">'
            '<link rel="icon" href="%sassets/img/favicon.svg" type="image/svg+xml"><link rel="manifest" href="%smanifest.webmanifest">'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hind:wght@400;500;600;700&family=Overpass:wght@400;600;700;800;900&display=swap">'
            '<link rel="stylesheet" href="%sassets/css/site.css?v=%s">%s%s</head>') % (
        r, esc(title), esc(p["desc"]), robots, canonical, o.get("ogtype", "website"), esc(title), esc(p["desc"]), canonical, BASE, r, r, r, TODAY.strftime("%Y%m%d"), ads, ld_html)
    head = head.replace("{BASE_TAG}", base_tag)
    body = ('<body><a class="skip" href="#main">Skip to content</a>%s<main id="main">%s</main>%s%s'
            '<div class="sticky-cta"><a class="btn" href="%shire/">Hire a driver</a><a class="btn btn-ghost" href="%sll-test/">LL mock test</a></div>%s%s</body></html>') % (
        header(r, path), p["body"].replace("{r}", r), footer(r), COOKIE.replace("{r}", r), r, r,
        EXIT.replace("{r}", r) if o.get("exit") else "", script_html)
    return head + body


# ---------------------------------------------------------------- shared components
def page_head(title, lead, crumbs=None, actions=""):
    c = ""
    if crumbs:
        c = '<nav class="crumbs" aria-label="Breadcrumb"><a href="{r}">Home</a>' + "".join(" / " + ('<a href="{r}%s">%s</a>' % (u, t) if u else esc(t)) for u, t in crumbs) + "</nav>"
    return '<section class="page-head"><div class="wrap">%s<h1>%s</h1><p>%s</p>%s</div></section>' % (c, esc(title), lead, actions)


def faq_block(items, heading="Questions people ask"):
    h = '<div class="faq"><h2>%s</h2>' % heading
    for q, a in items:
        h += "<details><summary>%s</summary><div><p>%s</p></div></details>" % (esc(q), a)
    return h + "</div>"


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in items]}


def phone_field(label="Mobile number", name="Mobile"):
    return ('<div class="field"><label for="f-%s">%s</label><div class="phone-row"><span class="cc">+91</span>'
            '<input id="f-%s" type="tel" name="%s" inputmode="numeric" autocomplete="tel-national" pattern="[6-9][0-9]{9}" maxlength="10" required placeholder="10-digit mobile"></div>'
            '<span class="hint">Used only to reply to this request.</span></div>') % (name, label, name, name)


def honey():
    return '<div class="hp" aria-hidden="true"><label>Leave empty<input type="text" name="_honey" tabindex="-1" autocomplete="off"></label></div>'


def consent(text):
    return '<label class="check consent"><input type="checkbox" name="Consent" value="Yes" required><span>%s See our <a href="{r}privacy/">privacy policy</a>.</span></label>' % text


def opts(values, sel=None):
    return "".join('<option%s>%s</option>' % (" selected" if v == sel else "", esc(v)) for v in values)


def pills(name, values, kind="checkbox", required=False):
    return '<div class="pills">' + "".join('<label class="pill"><input type="%s" name="%s" value="%s"%s><span>%s</span></label>' % (kind, name, esc(v), " required" if required and kind == "radio" else "", esc(v)) for v in values) + "</div>"


def tiles(name, items, autonext=False):
    return '<div class="choices">' + "".join(
        '<label class="choice"><input type="radio" name="%s" value="%s" required%s><span><b>%s</b><small>%s</small></span></label>' % (name, esc(v), " data-autonext" if autonext else "", esc(v), esc(d))
        for v, d in items) + "</div>"


def ad(kind="incontent"):
    return '<div class="ad-slot" data-ad="%s" aria-label="Advertisement"></div>' % kind


def video(v):
    return ('<div class="vcard"><div class="video" data-yt="%s" data-title="%s"></div><h3>%s</h3><p>%s</p></div>'
            % (esc(v["id"]), esc(v["title"]), esc(v["title"]), esc(v.get("channel") or v.get("note") or "")))


def rows(items):
    """items: (href, icon_sign_id_or_svg, title, desc)"""
    out = '<div class="rows">'
    for href, icon, title, desc in items:
        ic = signs.BY_ID[icon]["svg"] if icon in signs.BY_ID else icon
        out += '<a class="row-link" href="{r}%s"><span class="ic" aria-hidden="true">%s</span><span><strong>%s</strong><span>%s</span></span><i class="chev" aria-hidden="true"></i></a>' % (href, ic, esc(title), esc(desc))
    return out + "</div>"


CITIES = ["Delhi", "Mumbai", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad", "Gurugram", "Noida", "Jaipur", "Lucknow", "Chandigarh", "Indore", "Kochi", "Bhubaneswar", "Patna", "Thiruvananthapuram", "Other"]


def salary_estimate(city, hours=10, days=6, car="", night=False, stay=False):
    """Python twin of DI_SALARY.estimate in assets/js/tools.js."""
    tier = {"Delhi": 1, "Mumbai": 1, "Bengaluru": 1, "Gurugram": 1, "Noida": 1, "Hyderabad": 2, "Chennai": 2, "Pune": 2, "Kolkata": 2, "Ahmedabad": 2,
            "Jaipur": 3, "Lucknow": 3, "Chandigarh": 3, "Indore": 3, "Kochi": 3, "Bhubaneswar": 3, "Patna": 3, "Thiruvananthapuram": 3}.get(city, 4)
    mid = {1: 18000, 2: 16000, 3: 13500, 4: 12000}[tier]
    if hours > 10:
        mid *= 1 + 0.06 * (hours - 10)
    elif hours < 10:
        mid *= 1 - 0.05 * (10 - hours)
    if days >= 7:
        mid *= 1.12
    if "automatic" in car.lower():
        mid *= 1.05
    if "luxury" in car.lower():
        mid *= 1.28
    if night:
        mid *= 1.1
    if stay:
        mid *= 0.9
    mid = round(mid / 250) * 250
    return round(mid * .88 / 250) * 250, mid, round(mid * 1.15 / 250) * 250


def inr(n):
    s = str(int(round(n)))
    if len(s) <= 3:
        return "₹" + s
    return "₹" + _lakh(s[:-3]) + "," + s[-3:]


def _lakh(h):
    parts = []
    while len(h) > 2:
        parts.insert(0, h[-2:])
        h = h[:-2]
    if h:
        parts.insert(0, h)
    return ",".join(parts)


# ---------------------------------------------------------------- guides
def load_guides():
    gdir = os.path.join(HERE, "content", "guides")
    out = []
    for fn in sorted(os.listdir(gdir)):
        if not fn.endswith(".html"):
            continue
        raw = open(os.path.join(gdir, fn), encoding="utf-8").read()
        m = re.match(r"\s*<!--(.*?)-->(.*)", raw, re.S)
        meta = json.loads(m.group(1))
        meta["body"] = m.group(2).strip()
        meta["slug"] = fn[:-5]
        out.append(meta)
    out.sort(key=lambda g: g.get("order", 99))
    return out


# ---------------------------------------------------------------- write
def write(rel, content):
    full = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(full) or ROOT, exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


def main():
    import pages  # noqa: E402  (registers pages via add())
    pages.register(sys.modules[__name__])

    # data files consumed by the browser
    qb = questions.build()
    write("data/questions.json", json.dumps(qb, ensure_ascii=False, separators=(",", ":")))
    write("assets/js/signs-data.js", "window.DI_SIGNS=" + json.dumps({s["id"]: s["svg"] for s in signs.SIGNS}, ensure_ascii=False, separators=(",", ":")) + ";")

    seen = set()
    for p in PAGES:
        if p["path"] in seen:
            raise SystemExit("duplicate path " + p["path"])
        seen.add(p["path"])
        out = render(p)
        rel = p["path"] if p["path"].endswith(".html") else os.path.join(p["path"], "index.html")
        write(rel, out)

    # sitemap
    urls = [p for p in PAGES if not p["opts"].get("noindex") and p["path"] != "404.html"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p in urls:
        pr = "1.0" if p["path"] == "" else "0.9" if p["path"] in ("hire/", "ll-test/", "drive/", "licence/", "road-signs/") else "0.7"
        sm.append("<url><loc>%s/%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>" % (BASE, p["path"], TODAY.isoformat(), pr))
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm) + "\n")
    write("robots.txt", "User-agent: *\nAllow: /\nDisallow: /_build/\n\nSitemap: %s/sitemap.xml\n" % BASE)
    write("ads.txt", "google.com, pub-6620975821265271, DIRECT, f08c47fec0942fa0\n")
    write(".nojekyll", "")
    write("manifest.webmanifest", json.dumps({
        "name": "Driver.in", "short_name": "Driver.in", "start_url": "./", "display": "standalone",
        "background_color": "#FFFFFF", "theme_color": "#0F5C3A", "lang": "en-IN",
        "description": "Hire a driver, drive for a living, or get your licence in India.",
        "icons": [{"src": "assets/img/favicon.svg", "sizes": "any", "type": "image/svg+xml"}]}, indent=1))
    print("Built %d pages, %d questions, %d signs." % (len(PAGES), len(qb["questions"]), len(signs.SIGNS)))


if __name__ == "__main__":
    main()
