"""Page bodies for Driver.in. Every page is registered through B.add()."""
import json

import signs
from signs import BY_ID

B = None


def register(build):
    global B
    B = build
    fuel = B.load("fuel.json", {"cities": {}, "date": "", "source": ""})
    news = B.load("news.json", {"items": []})
    vids = B.load("videos.json", {"items": []})
    guides = B.load_guides()
    home(fuel, news, guides)
    hire()
    drive()
    jobs()
    licence()
    lltest()
    road_signs()
    fines()
    tools(fuel)
    fuel_page(fuel)
    safety(vids)
    guides_pages(guides)
    videos_page(vids)
    news_page(news)
    cities(fuel)
    community()
    legal()


def sign(i, size=None):
    s = BY_ID[i]["svg"]
    return '<span style="display:inline-block;width:%spx;height:%spx">%s</span>' % (size, size, s) if size else s


# =====================================================================================  HOME
def home(fuel, news, guides):
    E = B.esc
    exits = [
        ("hire/", '<svg class="arrow" viewBox="0 0 56 56" aria-hidden="true"><path d="M28 6 L48 28 H35 V50 H21 V28 H8 Z" fill="#fff"/></svg>',
         "Hire a driver", "ड्राइवर चाहिए", "Full-time, on-call or outstation. Tell us the duty; we shortlist drivers for you.", "Request a driver"),
        ("drive/", '<svg class="arrow" viewBox="0 0 56 56" aria-hidden="true"><path d="M6 28 L28 8 V21 H50 V35 H28 V48 Z" fill="#fff"/></svg>',
         "Find driving work", "ड्राइविंग की नौकरी", "Register once. Families, offices and fleets looking for drivers can reach you.", "Register free"),
        ("ll-test/", '<svg class="arrow" viewBox="0 0 56 56" aria-hidden="true"><path d="M50 28 L28 48 V35 H6 V21 H28 V8 Z" fill="#fff"/></svg>',
         "Pass your LL test", "लर्निंग लाइसेंस टेस्ट", "Mock test in the Sarathi pattern, all road signs, English and हिंदी.", "Start the test"),
    ]
    ex = "".join('<a class="exit" href="{r}%s">%s<strong>%s</strong><span class="hi" lang="hi">%s</span><span class="desc">%s</span><span class="go">%s</span></a>' % x for x in exits)
    city_opts = B.opts(B.CITIES)
    need_opts = B.opts(["Full-time personal or family driver", "On-call or hourly driver", "Outstation trip driver", "Corporate or fleet drivers", "Commercial or goods vehicle driver", "Temporary cover"])
    hero = ('<section class="hero"><div class="wrap"><div class="gantry"><div class="gantry-top"><h1>Driver.in</h1>'
            '<p>Hire a driver, drive for a living, or get your licence. Built for Indian roads.</p></div><div class="exits">%s</div></div>'
            '<form class="quickhire" action="{r}hire/" method="get" aria-label="Quick driver request">'
            '<div class="field"><label for="qh-need">I need</label><select id="qh-need" name="Driver needed for">%s</select></div>'
            '<div class="field"><label for="qh-city">City</label><select id="qh-city" name="City">%s</select></div>'
            '<div class="field"><label for="qh-date">From</label><input id="qh-date" type="date" name="Start date"></div>'
            '<button class="btn btn-green" type="submit">Continue</button></form>'
            '<div class="hero-meta"><span><b>Free</b> to request a driver</span><span>Reply within <b>one working day</b></span><span>Mock test in <b>English and हिंदी</b></span><span><b>%d</b> road signs explained</span></div>'
            '</div></section>') % (ex, need_opts, city_opts, len(signs.SIGNS))

    # LL test teaser with live sign cards
    teaser_signs = ["no-entry", "school-ahead", "keep-left", "u-turn-prohibited", "narrow-bridge", "hospital"]
    sc = "".join('<a class="sign-card tile-link" href="{r}road-signs/#%s"><div class="sv">%s</div><b>%s</b><span class="hi" lang="hi">%s</span></a>' % (i, BY_ID[i]["svg"], E(BY_ID[i]["en"]), BY_ID[i]["hi"]) for i in teaser_signs)
    ll = ('<section class="band"><div class="wrap split"><div><h2>Pass the learner\'s licence test the first time</h2>'
          '<p>The online LL test asks about road signs, rules of the road and safe driving. Most states use 15 questions and ask for 9 right answers. '
          'Our mock test copies that pattern, times each question, and keeps a list of what you got wrong so you can fix it before the real test.</p>'
          '<ul class="checklist"><li>Sarathi-pattern test: 15 questions, 30 seconds each</li><li>Every question in English and हिंदी</li><li>Readiness score for each topic</li><li>Challenge bank of the questions you missed</li></ul>'
          '<div class="btn-row"><a class="btn" href="{r}ll-test/?mode=sarathi">Take the 15-question test</a><a class="btn btn-ghost" href="{r}road-signs/">Learn the signs first</a></div></div>'
          '<div><div class="signs-grid" style="grid-template-columns:repeat(3,1fr)">%s</div></div></div></section>') % sc

    tool_rows = B.rows([
        ("tools/driver-salary/", "parking", "Driver salary calculator", "Fair monthly pay for your city, hours and car"),
        ("tools/trip-cost/", "fuel", "Trip fuel and toll cost", "What a drive will cost, split per person"),
        ("tools/hire-vs-drive-vs-cab/", "turn-right", "Hire a driver, drive yourself, or take cabs?", "Monthly cost of each option side by side"),
        ("tools/licence-journey/", "ahead-only", "Licence journey planner", "From LL date to your earliest driving test"),
        ("tools/dl-validity/", "restriction-ends", "Driving licence validity", "When your DL expires and when to renew"),
        ("fines/", "no-parking", "Traffic fine estimator", "Penalties under the Motor Vehicles Act"),
    ])
    tools_band = ('<section class="band band-concrete"><div class="wrap"><div class="section-head"><div><h2>Tools for drivers and car owners</h2>'
                  '<p>Quick answers with Indian numbers: rupees, lakhs, km and your city\'s fuel price.</p></div><a class="btn btn-ghost" href="{r}tools/">All 11 tools</a></div>%s</div></section>') % tool_rows

    facts = ('<section class="band band-dark"><div class="wrap"><div class="section-head"><div><h2>Why driving well matters here</h2>'
             '<p>India recorded its highest-ever road deaths in 2023. Most of them come down to how we drive.</p></div><a class="btn" href="{r}safety/">Road safety hub</a></div>'
             '<div class="kpis"><div class="kpi"><b>4,80,583</b><span>road crashes in 2023</span></div><div class="kpi"><b>1,72,890</b><span>people killed, about 20 every hour</span></div>'
             '<div class="kpi"><b>68.1%</b><span>of deaths linked to over-speeding</span></div><div class="kpi"><b>16,025</b><span>killed while not wearing a seat belt</span></div></div>'
             '<p class="small" style="margin-top:1.4rem;color:#AEB6B1">Source: Ministry of Road Transport &amp; Highways, Road Accidents in India 2023 (released August 2025).</p></div></section>')

    drivers = ('<section class="band"><div class="wrap split rev"><div class="panel panel-strong"><h3>What drivers earn (average monthly pay)</h3>'
               '<div class="table-wrap"><table><thead><tr><th>Role</th><th class="num">Average pay</th></tr></thead><tbody>'
               '<tr><td>Delivery person</td><td class="num">₹33,726</td></tr><tr><td>Delivery driver</td><td class="num">₹22,867</td></tr><tr><td>Truck driver</td><td class="num">₹17,999</td></tr>'
               '<tr><td>Bus driver</td><td class="num">₹16,248</td></tr><tr><td>Ambulance driver</td><td class="num">₹16,126</td></tr><tr><td>Driver (general)</td><td class="num">₹15,299</td></tr></tbody>'
               '<caption>Indeed India, high-paying driving jobs, updated 27 January 2026.</caption></table></div></div>'
               '<div><h2>Driving is your work? Get found by the people who need you.</h2><p>Families and businesses ask us for drivers every day: full-time for a household, on-call for an evening, '
               'outstation for a wedding trip, or a team for an office fleet. Register once with your licence, experience and the duty you want. Registration is free, and we never charge drivers to be listed.</p>'
               '<div class="btn-row"><a class="btn" href="{r}drive/">Register as a driver</a><a class="btn btn-ghost" href="{r}drive/#platforms">Compare driving apps</a></div></div></div></section>')

    feat = [g for g in guides if g.get("featured")][:6] or guides[:6]
    glist = "".join('<li><a href="{r}guides/%s/">%s</a><small>%s</small></li>' % (g["slug"], E(g["title"]), E(g["summary"])) for g in feat)
    nitems = news.get("items", [])[:6]
    nlist = "".join('<li><a href="%s" rel="noopener nofollow" target="_blank">%s</a><small>%s%s</small></li>' % (E(n["url"]), E(n["title"]), E(n.get("source", "")), (", " + E(n["date"])) if n.get("date") else "") for n in nitems) or '<li>Headlines refresh every morning. <a href="{r}news/">Open the news page</a>.</li>'
    reading = ('<section class="band band-concrete"><div class="wrap grid g2"><div><h2>Guides</h2><ul class="news-list">%s</ul><p style="margin-top:1rem"><a href="{r}guides/">All guides</a></p></div>'
               '<div><h2>Road and licence news</h2><ul class="news-list" data-news-live="6">%s</ul><p style="margin-top:1rem"><a href="{r}news/">More news, updated daily</a></p></div></div></section>') % (glist, nlist)

    fc = fuel.get("cities", {})
    frows = "".join('<tr><td>%s</td><td class="num">₹%.2f</td><td class="num">₹%.2f</td></tr>' % (c, fc[c]["petrol"], fc[c]["diesel"]) for c in ["Delhi", "Mumbai", "Kolkata", "Chennai", "Bengaluru", "Hyderabad"] if c in fc)
    fuel_band = ('<section class="band"><div class="wrap split"><div><h2>Petrol and diesel prices</h2><p>Prices differ by state because of VAT and local levies. Use them in the trip calculator to see what a drive really costs.</p>'
                 '<div class="btn-row"><a class="btn btn-ghost" href="{r}fuel-prices/">All cities</a><a class="btn btn-ghost" href="{r}tools/trip-cost/">Trip cost calculator</a></div></div>'
                 '<div class="table-wrap"><table><thead><tr><th>City</th><th class="num">Petrol (₹/litre)</th><th class="num">Diesel (₹/litre)</th></tr></thead><tbody>%s</tbody>'
                 '<caption>As reported %s. Source: %s. Check the price at your pump.</caption></table></div></div></section>') % (frows, E(fuel.get("date_label", fuel.get("date", ""))), E(fuel.get("source", "")))

    community = ('<section class="band band-concrete"><div class="wrap"><div class="section-head"><div><h2>Be part of Driver.in</h2><p>Free tools stay free because people chip in, enter, apply and sponsor.</p></div></div>'
                 '<div class="grid g4">'
                 '<a class="panel tile-link" href="{r}contests/"><h3>Win in the Safe Driver Challenge</h3><p>A monthly road-rules quiz and Driver of the Month nominations, with sponsor prizes.</p></a>'
                 '<a class="panel tile-link" href="{r}support/"><h3>Support the site</h3><p>One-time or monthly support pays for operations, promotion, new tools and contest prizes.</p></a>'
                 '<a class="panel tile-link" href="{r}careers/"><h3>Work with us</h3><p>Hindi and regional writers, road-safety educators, video creators and city partners.</p></a>'
                 '<a class="panel tile-link" href="{r}partners/"><h3>Advertise or sponsor</h3><p>Driving schools, insurers, fleets and agencies reach people at the moment they need you.</p></a>'
                 '</div></div></section>')

    faqs = [
        ("How does Driver.in find me a driver?", "You tell us the city, the duty and your budget. We check the request and share it with verified drivers and driver agencies in that city, then send you a shortlist to interview. You hire the driver directly and agree pay with them."),
        ("Is the learner's licence mock test the same as the real one?", "It follows the same pattern used by most states on the Sarathi portal (15 questions, 9 to pass) and covers the same topics. The questions are our own practice questions, not the official ones, so read the explanations as well as the answers."),
        ("Is Driver.in a government website?", "No. Driver.in is an independent service. Licence applications, fees and challan payments must be done on the official Parivahan and Sarathi portals, which we link to."),
        ("Do drivers pay to register?", "No. Registering as a driver is free and stays free."),
    ]
    news_sign = ('<section class="band"><div class="wrap narrow"><h2>Driver.in weekly</h2><p>One email a week: rule changes, fuel prices, new tools and contest results. No spam.</p>'
                 '<form class="js-form f2" data-kind="Newsletter signup" data-success="Subscribed. The next issue goes out on Monday.">%s'
                 '<div class="field"><label for="nl-e">Email</label><input id="nl-e" type="email" name="Email" required autocomplete="email"></div>'
                 '<div class="field"><label for="nl-w">I am</label><select id="nl-w" name="Reader type">%s</select></div>'
                 '<div class="field" style="align-self:end"><button class="btn" type="submit">Subscribe</button></div></form></div></section>') % (B.honey(), B.opts(["A car owner", "A driver", "A learner", "A business or fleet", "Other"]))
    body = hero + ll + tools_band + facts + drivers + reading + fuel_band + community + '<section class="band"><div class="wrap narrow">' + B.faq_block(faqs) + "</div></section>" + news_sign
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": "Driver.in", "url": B.BASE + "/", "inLanguage": "en-IN"},
          {"@context": "https://schema.org", "@type": "Organization", "name": "Driver.in", "url": B.BASE + "/", "logo": B.BASE + "/assets/img/favicon.svg"}, B.faq_ld(faqs)]
    B.add("", "Driver.in: Hire a Driver, Find Driver Jobs, Pass Your LL Test",
          "Hire a verified driver in your city, register for driver jobs, and practise the learner's licence test in English and Hindi. Free tools for Indian drivers.",
          body, jsonld=ld, exit=True, scripts=["assets/js/tools.js"])


# =====================================================================================  HIRE (lead gen)
def hire():
    need = [("Full-time personal or family driver", "Daily duty on a monthly salary"), ("On-call or hourly driver", "A few hours, an evening out, an errand"),
            ("Outstation trip driver", "Drive your car to another city and back"), ("Corporate or fleet drivers", "Several drivers for a business"),
            ("Commercial or goods vehicle driver", "Truck, tempo, van or bus"), ("Temporary cover", "Your regular driver is on leave")]
    form = ('<form id="hire-form" class="formcard js-form stepper" data-stepper data-kind="Hire a driver request" '
            'data-success="Request received. We will call or WhatsApp you within one working day with next steps.">'
            '<h2>Request a driver</h2><span class="step-label" data-step-label>Step 1 of 3</span><div class="progress"><i></i></div>' + B.honey() +
            '<div class="step active"><fieldset style="border:0;padding:0;margin:0"><legend class="label" style="font-weight:800;margin-bottom:.6rem">What do you need?</legend>' + B.tiles("Driver needed for", need, True) + '</fieldset>'
            '<div class="step-nav"><span></span><button class="btn" type="button" data-next>Next</button></div></div>'
            '<div class="step"><div class="f2"><div class="field"><label for="h-city">City</label><select id="h-city" name="City" required><option value="">Select city</option>' + B.opts(B.CITIES) + '</select></div>'
            '<div class="field"><label for="h-area">Area or locality</label><input id="h-area" type="text" name="Area" required placeholder="e.g. Andheri West"></div></div>'
            '<div class="field"><span class="label">Car type</span>' + B.pills("Car type", ["Manual hatchback or sedan", "Automatic", "SUV or 7-seater", "Luxury", "Electric", "Commercial vehicle"], "radio") + '</div>'
            '<div class="f2"><div class="field"><label for="h-hours">Duty hours per day</label><select id="h-hours" name="Duty hours per day">' + B.opts([str(x) for x in range(4, 15)], "10") + '</select></div>'
            '<div class="field"><label for="h-start">Start date</label><input id="h-start" type="date" name="Start date" required></div>'
            '<div class="field"><label for="h-dur">For how long</label><select id="h-dur" name="Duration">' + B.opts(["Ongoing", "One trip", "1 week", "1 month", "3 months", "6 months or more"]) + '</select></div>'
            '<div class="field"><label for="h-stay">Food or stay provided</label><select id="h-stay" name="Food or stay">' + B.opts(["No", "Food only", "Stay and food"]) + '</select></div></div>'
            '<div class="field"><span class="label">Languages the driver should speak</span>' + B.pills("Languages", ["Hindi", "English", "Marathi", "Kannada", "Tamil", "Telugu", "Bengali", "Gujarati", "Malayalam", "Punjabi"]) + '</div>'
            '<div class="field"><label for="h-budget">Monthly budget (₹, optional)</label><input id="h-budget" type="number" name="Monthly budget" min="0" step="500" inputmode="numeric"><span class="hint" id="budget-hint"></span></div>'
            '<div class="step-nav"><button class="btn btn-ghost" type="button" data-prev>Back</button><button class="btn" type="button" data-next>Next</button></div></div>'
            '<div class="step"><div class="f2"><div class="field"><label for="h-name">Your name</label><input id="h-name" type="text" name="Name" required autocomplete="name"></div>' + B.phone_field() + '</div>'
            '<label class="check"><input type="checkbox" name="WhatsApp updates" value="Yes" checked><span>Send updates on WhatsApp</span></label>'
            '<div class="field"><label for="h-email">Email (optional)</label><input id="h-email" type="email" name="Email" autocomplete="email"></div>'
            '<div class="field"><label for="h-notes">Anything else? (optional)</label><textarea id="h-notes" name="Notes" placeholder="e.g. Need someone who can also drive a manual SUV on hill roads"></textarea></div>'
            + B.consent("I agree that Driver.in may share this request with verified drivers and driver agencies, and contact me by phone, SMS, WhatsApp or email about it.") +
            '<div class="step-nav"><button class="btn btn-ghost" type="button" data-prev>Back</button><button class="btn btn-green" type="submit">Find my driver</button></div></div>'
            '<noscript><p class="callout warn">This form needs JavaScript. You can also reach us through the <a href="{r}contact/">contact page</a>.</p></noscript></form>')
    how = ('<div class="aside-stick"><div class="panel"><h3>What happens next</h3><ol class="prose" style="padding-left:1.2rem;margin:0">'
           '<li>We read your request and call or WhatsApp you within one working day.</li><li>We share it with verified drivers and partner agencies in your city.</li>'
           '<li>You get a shortlist, speak to each driver and run a paid trial day.</li><li>You hire the driver you trust and agree pay directly.</li></ol></div>'
           '<div class="panel"><h3>What it costs</h3><p>Sending a request is free. If a partner agency handles placement, it tells you its fee before you commit. You never pay Driver.in to send a request.</p></div>'
           '<div class="panel"><h3>Not sure what to pay?</h3><p>Use the <a href="{r}tools/driver-salary/">salary calculator</a> or read the <a href="{r}guides/driver-salary-guide/">driver salary guide</a>.</p></div></div>')
    verify = ('<section class="band band-concrete"><div class="wrap"><h2>Before anyone drives your family: the verification checklist</h2><div class="grid g3">'
              '<div class="panel"><h3>Licence check</h3><p>Match the name, photo and vehicle class on the driving licence. Check its status on the Parivahan portal or ask the driver to show it in DigiLocker or mParivahan.</p></div>'
              '<div class="panel"><h3>Police verification</h3><p>Most city police run tenant and servant verification online or at the local station. Ask the driver to complete it; keep the acknowledgement.</p></div>'
              '<div class="panel"><h3>Two references</h3><p>Call two previous employers. Ask how long the driver worked, why they left, and whether they would hire them again.</p></div>'
              '<div class="panel"><h3>Identity and address</h3><p>Keep copies of Aadhaar or another ID and current address proof, with the driver\'s consent.</p></div>'
              '<div class="panel"><h3>A paid trial day</h3><p>Ride along on your usual routes, including a busy road and a tight parking spot. Watch mirrors, speed and phone habits.</p></div>'
              '<div class="panel"><h3>A written agreement</h3><p>Hours, weekly off, salary, overtime and notice in writing. Use our <a href="{r}tools/driver-agreement/">free agreement template</a>.</p></div>'
              '</div></div></section>')
    fleet = ('<section class="band" id="fleet"><div class="wrap split"><div><h2>Drivers for your business</h2><p>Staff transport, school vans, hospital vehicles, delivery vans, trucks and executive cars. '
             'Tell us how many drivers you need, for which vehicles and shifts. We coordinate with driver agencies and training partners in your city and come back with a plan and timelines.</p>'
             '<ul class="checklist"><li>Permanent, contract or temporary drivers</li><li>Transport-badge holders for commercial vehicles</li><li>Licence checks and defensive-driving refreshers on request</li><li>One point of contact for every site</li></ul></div>'
             '<form class="formcard js-form" data-kind="Fleet and corporate drivers" data-success="Thank you. Our business team will contact you within one working day.">' + B.honey() +
             '<h2 style="font-size:var(--step-1)">Business enquiry</h2><div class="f2"><div class="field"><label for="b-co">Company</label><input id="b-co" name="Company" required></div>'
             '<div class="field"><label for="b-city">City or cities</label><input id="b-city" name="City" required></div>'
             '<div class="field"><label for="b-n">Drivers needed</label><input id="b-n" type="number" min="1" name="Drivers needed" required></div>'
             '<div class="field"><label for="b-v">Vehicle type</label><select id="b-v" name="Vehicle type">' + B.opts(["Cars or SUVs", "Vans or school buses", "Light goods vehicles", "Trucks (HGV)", "Buses", "Ambulances", "Mixed"]) + '</select></div>'
             '<div class="field"><label for="b-s">Shift pattern</label><select id="b-s" name="Shift pattern">' + B.opts(["Day shift", "Night shift", "Rotating shifts", "On demand"]) + '</select></div>'
             '<div class="field"><label for="b-name">Your name</label><input id="b-name" name="Name" required autocomplete="name"></div></div>' + B.phone_field("Phone", "Phone") +
             '<div class="field"><label for="b-e">Work email</label><input id="b-e" type="email" name="Email" required autocomplete="email"></div>' +
             B.consent("I agree that Driver.in may contact me about this enquiry.") + '<button class="btn btn-green" type="submit">Send enquiry</button></form></div></section>')
    faqs = [("How fast can I get a driver?", "On-call and outstation requests can often be matched in a day or two. A full-time driver usually takes a week including interviews and a trial day."),
            ("Do you employ the drivers?", "No. Drivers are independent or work through partner agencies. You hire and pay your driver directly, or through the agency if you choose one."),
            ("What should I pay a full-time driver?", "In metros, household drivers commonly earn ₹15,000–25,000 a month depending on hours, car and experience. The salary calculator gives a range for your city."),
            ("What if the driver doesn't work out?", "Agree a trial period and notice in writing. If a placement through a partner agency fails early, ask the agency about a replacement before you sign."),
            ("Is my phone number shared publicly?", "No. Your request goes only to drivers or agencies we work with for that city, and only so they can contact you about it.")]
    body = B.page_head("Hire a driver", "Full-time, on-call, outstation or a whole fleet. Tell us what you need in three short steps and get a shortlist of drivers to interview.", [(None, "Hire a driver")]) + \
        '<section class="band"><div class="wrap article-layout"><div>' + form + '</div>' + how + '</div></section>' + verify + fleet + \
        '<section class="band band-concrete"><div class="wrap narrow">' + B.faq_block(faqs) + '</div></section>'
    B.add("hire/", "Hire a Driver: Full-time, On-call, Outstation and Fleet Drivers",
          "Request a driver in Delhi, Mumbai, Bengaluru and other cities. Full-time family drivers, on-call and outstation drivers, and drivers for businesses. Free to request.",
          body, jsonld=[B.faq_ld(faqs)], exit=True, scripts=["assets/js/tools.js"])


# =====================================================================================  DRIVE (register)
def drive():
    work = [("Personal or family driver", "Monthly salary, one household"), ("Cab or taxi driver", "App-based or travel agency"), ("Goods vehicle or truck driver", "Tempo, LCV, truck, trailer"),
            ("Bus or school van driver", "Staff buses, schools, tourism"), ("Ambulance driver", "Hospitals and emergency services"), ("Delivery rider or driver", "Two-wheeler or van")]
    form = ('<form class="formcard js-form stepper" data-stepper data-kind="Driver registration" data-success="You are registered. We will contact you when an employer near you needs a driver like you.">'
            '<h2>Register as a driver</h2><span class="step-label" data-step-label>Step 1 of 3</span><div class="progress"><i></i></div>' + B.honey() +
            '<div class="step active"><fieldset style="border:0;padding:0;margin:0"><legend class="label" style="font-weight:800;margin-bottom:.6rem">What work do you want?</legend>' + B.tiles("Work type", work, True) + '</fieldset>'
            '<div class="step-nav"><span></span><button class="btn" type="button" data-next>Next</button></div></div>'
            '<div class="step"><div class="field"><span class="label">Licence classes you hold</span>' + B.pills("Licence class", ["Two-wheeler (MCWG)", "Car (LMV)", "LMV transport", "Heavy goods (HGMV)", "Heavy passenger (HPMV / bus)"]) + '</div>'
            '<div class="f2"><div class="field"><label for="d-badge">Transport badge</label><select id="d-badge" name="Transport badge">' + B.opts(["Not needed", "Yes", "Applied"]) + '</select></div>'
            '<div class="field"><label for="d-exp">Driving experience</label><select id="d-exp" name="Experience" required><option value="">Select</option>' + B.opts(["Less than 1 year", "1–2 years", "3–5 years", "6–10 years", "More than 10 years"]) + '</select></div>'
            '<div class="field"><label for="d-city">City</label><select id="d-city" name="City" required><option value="">Select city</option>' + B.opts(B.CITIES) + '</select></div>'
            '<div class="field"><label for="d-area">Areas you can work in</label><input id="d-area" name="Areas" placeholder="e.g. Whitefield, Marathahalli"></div></div>'
            '<div class="field"><span class="label">Vehicles you can drive</span>' + B.pills("Vehicles", ["Manual car", "Automatic car", "SUV", "Luxury car", "Electric car", "Tempo or LCV", "Truck", "Bus"]) + '</div>'
            '<div class="field"><span class="label">Availability</span>' + B.pills("Availability", ["Full-time", "Part-time", "On-call", "Night duty", "Outstation trips"]) + '</div>'
            '<div class="f2"><div class="field"><label for="d-sal">Expected monthly salary (₹)</label><input id="d-sal" type="number" name="Expected salary" min="0" step="500" inputmode="numeric"></div>'
            '<div class="field"><label for="d-pv">Police verification</label><select id="d-pv" name="Police verification">' + B.opts(["Done", "Ready to do it", "Not yet"]) + '</select></div></div>'
            '<div class="field"><span class="label">Languages you speak</span>' + B.pills("Languages", ["Hindi", "English", "Marathi", "Kannada", "Tamil", "Telugu", "Bengali", "Gujarati", "Malayalam", "Punjabi", "Odia"]) + '</div>'
            '<div class="step-nav"><button class="btn btn-ghost" type="button" data-prev>Back</button><button class="btn" type="button" data-next>Next</button></div></div>'
            '<div class="step"><div class="f2"><div class="field"><label for="d-name">Full name</label><input id="d-name" name="Name" required autocomplete="name"></div>' + B.phone_field() +
            '<div class="field"><label for="d-age">Age</label><input id="d-age" type="number" name="Age" min="18" max="70" required inputmode="numeric"></div></div>'
            '<label class="check"><input type="checkbox" name="WhatsApp updates" value="Yes" checked><span>Send job updates on WhatsApp</span></label>'
            '<div class="field"><label for="d-notes">About you (optional)</label><textarea id="d-notes" name="About" placeholder="e.g. 8 years with one family in Bandra, know Mumbai–Pune expressway well"></textarea></div>'
            + B.consent("I agree that Driver.in may share my profile with employers and agencies looking for drivers and contact me about jobs. Registration is free.") +
            '<div class="step-nav"><button class="btn btn-ghost" type="button" data-prev>Back</button><button class="btn btn-green" type="submit">Register as a driver</button></div></div></form>')
    side = ('<div class="aside-stick"><div class="panel"><h3>Free, always</h3><p>We never charge drivers to register or to be put forward. If anyone asks you for money in Driver.in\'s name, report it on the <a href="{r}contact/">contact page</a>.</p></div>'
            '<div class="panel"><h3>Get hired faster</h3><ul class="checklist" style="margin:0"><li>Keep your DL in DigiLocker or mParivahan</li><li>Finish police verification</li><li>Have two employer references ready</li><li>Know the fair pay for your city: <a href="{r}tools/driver-salary/">salary calculator</a></li></ul></div></div>')
    plat = [
        ("Ride-hailing (cars)", "Example: Uber", "Driver-cum-owner: driving licence, vehicle registration, insurance and permit. Driver under a fleet partner: driving licence. The car must be commercial (yellow plate); Uber's New Delhi page puts conversion at roughly ₹4,000–24,000 depending on city and model.", "Uber says activation takes 7 to 30 days depending on the city."),
        ("Bike taxi and auto", "Example: Rapido", "Driving licence, RC, insurance, Aadhaar or PAN, a smartphone and two helmets are commonly listed. Registration is free.", "Rapido's app listing advertises earnings up to ₹25,000 a month; actual income depends on hours and city."),
        ("Goods vehicles (intracity)", "Example: Porter", "Vehicle RC, fitness certificate, insurance and PUC, plus the owner/driver's licence, PAN, bank details and address proof. Porter lists a ₹500 registration fee.", "Porter's partner page shows 1, 2 and 3 tonne vehicles and earnings claims of up to ₹12,000–15,000 a week."),
        ("Truck loads (intercity)", "Examples: BlackBuck, Vahak", "Truck owners and transporters find full-truck loads, track trucks and pay tolls. Vahak advertises 0% commission on load booking.", "Useful if you own or run a truck; not a salaried job."),
        ("On-demand personal drivers", "Example: DriveU", "Drives customers' own cars by the hour, for outstation trips or as daily drivers. DriveU promotes a driver-partner programme with no investment needed.", "Customer prices start around ₹129 an hour in DriveU's published rates."),
        ("Job apps and boards", "Examples: apna, WorkIndia, Indeed", "Salaried driver jobs from companies, fleets and households. Free for job seekers.", "Watch for anyone asking for a 'registration' or 'uniform' deposit; genuine employers do not."),
    ]
    prow = "".join('<tr><td><b>%s</b><br><small class="muted">%s</small></td><td>%s</td><td>%s</td></tr>' % tuple(B.esc(x) for x in p) for p in plat)
    platforms = ('<section class="band band-concrete" id="platforms"><div class="wrap"><h2>Driving apps and platforms: what each asks for</h2>'
                 '<p class="narrow">Summarised from each platform\'s own published pages in November 2026. Requirements change by city; confirm on the platform before you spend money on conversion or deposits.</p>'
                 '<div class="table-wrap"><table><thead><tr><th>Type</th><th>What they ask for</th><th>Good to know</th></tr></thead><tbody>%s</tbody>'
                 '<caption>Names are trademarks of their owners. Driver.in is not affiliated with any of these companies.</caption></table></div></div></section>') % prow
    body = B.page_head("Register as a driver", "Personal, cab, truck, bus, ambulance or delivery. Register once and get put forward to people who need a driver like you.", [(None, "Register as a driver")]) + \
        '<section class="band"><div class="wrap article-layout"><div>' + form + '</div>' + side + '</div></section>' + platforms + \
        '<section class="band"><div class="wrap grid g3"><a class="panel tile-link" href="{r}guides/commercial-licence-transport-badge/"><h3>Commercial licence and badge</h3><p>What you need to drive a taxi, goods vehicle or bus.</p></a>' \
        '<a class="panel tile-link" href="{r}guides/become-a-cab-driver/"><h3>Become a cab driver</h3><p>Yellow plate, documents, costs and what to expect.</p></a>' \
        '<a class="panel tile-link" href="{r}guides/truck-driver-career/"><h3>Truck driving career</h3><p>HMV licence, loads platforms and long-haul pay.</p></a></div></section>'
    B.add("drive/", "Register as a Driver: Personal, Cab, Truck, Bus and Delivery Jobs",
          "Free driver registration. Get matched with families, companies and fleets that need drivers, and compare what Uber, Rapido, Porter and job apps ask for.",
          body)


# =====================================================================================  JOBS
def jobs():
    post = ('<form class="formcard js-form" data-kind="Driver job posted by employer" data-success="Job received. We will share matching drivers with you; most posts get first calls within two working days.">' + B.honey() +
            '<h2>Post a driver job</h2><p class="muted">Free for households and businesses.</p><div class="f2">'
            '<div class="field"><label for="j-co">Household or company name</label><input id="j-co" name="Employer" required></div>'
            '<div class="field"><label for="j-city">City</label><select id="j-city" name="City" required><option value="">Select city</option>' + B.opts(B.CITIES) + '</select></div>'
            '<div class="field"><label for="j-area">Area</label><input id="j-area" name="Area" required></div>'
            '<div class="field"><label for="j-role">Role</label><select id="j-role" name="Role">' + B.opts(["Personal or family driver", "Company car driver", "Cab driver", "Goods vehicle driver", "Truck driver (HGV)", "Bus or van driver", "Ambulance driver", "Delivery rider"]) + '</select></div>'
            '<div class="field"><label for="j-hrs">Hours and days</label><input id="j-hrs" name="Hours and days" placeholder="e.g. 8 am–8 pm, 6 days"></div>'
            '<div class="field"><label for="j-sal">Salary offered (₹ per month)</label><input id="j-sal" type="number" name="Salary offered" min="0" step="500" required></div>'
            '<div class="field"><label for="j-n">Openings</label><input id="j-n" type="number" name="Openings" min="1" value="1"></div>'
            '<div class="field"><label for="j-name">Contact name</label><input id="j-name" name="Name" required autocomplete="name"></div></div>' + B.phone_field() +
            B.consent("I confirm this is a genuine vacancy and agree that Driver.in may share it with registered drivers.") + '<button class="btn btn-green" type="submit">Post the job</button></form>')
    alerts = ('<form class="formcard js-form" data-kind="Driver job alerts" data-success="Done. We will message you when a matching job comes in.">' + B.honey() +
              '<h2>Get driver job alerts</h2><p class="muted">For drivers. Free.</p>'
              '<div class="field"><label for="a-name">Name</label><input id="a-name" name="Name" required autocomplete="name"></div>' + B.phone_field() +
              '<div class="field"><label for="a-city">City</label><select id="a-city" name="City" required><option value="">Select city</option>' + B.opts(B.CITIES) + '</select></div>'
              '<div class="field"><span class="label">Jobs you want</span>' + B.pills("Job type", ["Personal driver", "Company car", "Cab", "Goods vehicle", "Truck", "Bus", "Delivery"]) + '</div>' +
              B.consent("I agree to receive job alerts from Driver.in by SMS or WhatsApp.") + '<button class="btn" type="submit">Get alerts</button>'
              '<p class="small muted" style="margin-top:.8rem">Want employers to find you too? <a href="{r}drive/">Register your full profile</a>.</p></form>')
    pay = ('<section class="band band-concrete"><div class="wrap split"><div><h2>What driving jobs pay</h2>'
           '<div class="table-wrap"><table><thead><tr><th>Role</th><th class="num">Average monthly pay</th><th class="num">Open jobs on Indeed</th></tr></thead><tbody>'
           '<tr><td>Delivery person</td><td class="num">₹33,726</td><td class="num">45</td></tr><tr><td>Delivery driver</td><td class="num">₹22,867</td><td class="num">29</td></tr>'
           '<tr><td>Truck driver</td><td class="num">₹17,999</td><td class="num">14</td></tr><tr><td>Bus driver</td><td class="num">₹16,248</td><td class="num">7</td></tr>'
           '<tr><td>Ambulance driver</td><td class="num">₹16,126</td><td class="num">6</td></tr><tr><td>Driver</td><td class="num">₹15,299</td><td class="num">175</td></tr></tbody>'
           '<caption>Indeed India career explorer, "High-paying driving jobs", updated 27 January 2026.</caption></table></div></div>'
           '<div><h2>Spot a fake driver job</h2><ul class="checklist"><li>Real employers do not charge a registration, uniform or "verification" fee.</li><li>Never share an OTP or your bank PIN to "confirm" a job.</li>'
           '<li>Meet at a public place or the employer\'s office, not a random address.</li><li>Get the salary, hours and weekly off in writing before you start.</li>'
           '<li>Report suspicious posts to the platform and on the national cyber-crime portal or helpline 1930.</li></ul>'
           '<p><a href="{r}guides/driver-salary-guide/">Read the driver salary guide</a></p></div></div></section>')
    body = B.page_head("Driver jobs", "Employers: post a driver vacancy free. Drivers: get alerts for jobs in your city. No fees, no fake listings.", [(None, "Driver jobs")]) + \
        '<section class="band"><div class="wrap grid g2">' + post + alerts + '</div></section>' + pay + \
        '<section class="band"><div class="wrap narrow"><h2>Where else to look</h2><p>Driver.in matches people directly; we do not copy listings from other sites. Salaried driver jobs are also posted on job apps such as apna, WorkIndia and Indeed, and ride-hailing and delivery platforms run their own partner sign-ups. ' \
        'Before you sign up anywhere, compare what each asks for in our <a href="{r}drive/#platforms">platform table</a>.</p></div></section>'
    B.add("jobs/", "Driver Jobs: Post a Vacancy or Get Job Alerts",
          "Post a driver job free, or get alerts for personal, cab, truck, bus and delivery driver jobs in your city. Average driver pay data and fake-job warnings.", body)


# =====================================================================================  LICENCE
def licence():
    fees = [("Learner's licence (per class)", "₹150"), ("Learner's licence test or retest", "₹50"), ("Driving test or retest (per class)", "₹300"),
            ("Issue of driving licence", "₹200"), ("Renewal of driving licence", "₹200"), ("International Driving Permit", "₹1,000")]
    ages = [("Gearless two-wheeler up to 50 cc", "16 (with guardian consent)"), ("Motorcycle or scooter (MCWG / MCWOG)", "18"), ("Car, jeep (LMV, non-transport)", "18"), ("Transport vehicles: taxi, goods, bus", "20")]
    validity = [("Issued before age 30", "Until your 40th birthday"), ("Issued at 30–50", "10 years"), ("Issued at 50–55", "Until your 60th birthday"), ("Issued after 55", "5 years"), ("Transport licence", "5 years"), ("Hazardous goods endorsement", "3 years")]
    t1 = "".join("<tr><td>%s</td><td class='num'>%s</td></tr>" % f for f in fees)
    t2 = "".join("<tr><td>%s</td><td>%s</td></tr>" % a for a in ages)
    t3 = "".join("<tr><td>%s</td><td>%s</td></tr>" % v for v in validity)
    school = ('<form class="formcard js-form" id="school" data-kind="Driving school enquiry" data-success="Thanks. A driving school partner near you will call with course options and fees.">' + B.honey() +
              '<h2>Find a driving school near you</h2><p class="muted">Tell us where and what you want to learn. Partner schools call you with timings and fees.</p><div class="f2">'
              '<div class="field"><label for="s-name">Name</label><input id="s-name" name="Name" required autocomplete="name"></div>' + B.phone_field() +
              '<div class="field"><label for="s-city">City</label><select id="s-city" name="City" required><option value="">Select city</option>' + B.opts(B.CITIES) + '</select></div>'
              '<div class="field"><label for="s-area">Area</label><input id="s-area" name="Area" required></div>'
              '<div class="field"><label for="s-c">Course</label><select id="s-c" name="Course">' + B.opts(["Car, complete beginner", "Car, refresher", "Automatic car", "Two-wheeler", "Heavy vehicle (HMV)", "Defensive driving"]) + '</select></div>'
              '<div class="field"><label for="s-t">Preferred time</label><select id="s-t" name="Preferred time">' + B.opts(["Early morning", "Morning", "Afternoon", "Evening", "Weekends"]) + '</select></div></div>'
              '<label class="check"><input type="checkbox" name="Woman instructor preferred" value="Yes"><span>I would prefer a woman instructor</span></label>' +
              B.consent("I agree that Driver.in may share this enquiry with driving schools near me.") + '<button class="btn btn-green" type="submit">Get course options</button></form>')
    body = B.page_head("Driving licence guide for India", "Learner's licence, driving test, fees, documents, renewal and the International Driving Permit, in plain language.", [(None, "Licence guide")],
                       '<div class="btn-row"><a class="btn" href="{r}ll-test/">Practise the LL test</a><a class="btn btn-white" href="https://sarathi.parivahan.gov.in/" target="_blank" rel="noopener">Open the Sarathi portal</a></div>') + \
        '<section class="band"><div class="wrap article-layout"><div class="prose">' \
        '<div class="summary-box"><h2>The short version</h2><ul><li>Apply for a learner\'s licence (LL) on Sarathi and pass the online test on signs and rules.</li><li>Practise for at least 30 days with an L-plate and a licensed driver beside you.</li>' \
        '<li>Book and pass the driving test at the RTO (or get a Form 5B certificate from an accredited training centre).</li><li>Your smart-card licence arrives by post; the digital copy works in DigiLocker and mParivahan.</li></ul></div>' \
        '<h2 id="steps">Step by step</h2><ol class="steps"><li><b>Check your age and class.</b> See the table below, or use the <a href="{r}tools/licence-eligibility/">eligibility checker</a>.</li>' \
        '<li><b>Apply for a learner\'s licence on Sarathi.</b> Choose your state, fill the form, upload documents and photo, and pay the fee. With Aadhaar e-KYC many states let you take the LL test online from home.</li>' \
        '<li><b>Pass the LL test.</b> Usually 15 multiple-choice questions on signs and rules; you need 9 right in most states. Failed? You can retake it after 7 days.</li>' \
        '<li><b>Practise for 30 days or more.</b> The LL is valid for six months. Plan with the <a href="{r}tools/licence-journey/">licence journey planner</a>.</li>' \
        '<li><b>Apply for the driving licence and book a slot.</b> Pay the test and issue fees on Sarathi and pick a date at your RTO.</li>' \
        '<li><b>Take the driving test.</b> Expect a track test (figure-of-8 for two-wheelers, reversing and parking for cars) and a short road drive. Carry your LL, application slip and the vehicle\'s RC, insurance and PUC.</li>' \
        '<li><b>Receive your licence.</b> Download it in DigiLocker or mParivahan; the smart card follows by post.</li></ol>' \
        + B.ad() + \
        '<h2 id="fees">Licence fees</h2><div class="table-wrap"><table><thead><tr><th>Service</th><th class="num">Central fee</th></tr></thead><tbody>' + t1 + '</tbody><caption>Indicative fees under the Central Motor Vehicles Rules. States add smart-card and service charges; always pay the amount shown on Sarathi.</caption></table></div>' \
        '<h2 id="age">Minimum age by vehicle</h2><div class="table-wrap"><table><thead><tr><th>Vehicle</th><th>Minimum age</th></tr></thead><tbody>' + t2 + '</tbody></table></div>' \
        '<h2 id="documents">Documents</h2><ul class="checklist"><li>Proof of age: birth certificate, school leaving certificate, passport, PAN or Aadhaar</li><li>Proof of address: Aadhaar, passport, voter ID, utility bill (recent) or registered rent agreement</li>' \
        '<li>Passport-size photo and signature (uploaded)</li><li>Form 1 self-declaration of fitness; Form 1A medical certificate for transport licences and for applicants above 40</li><li>For the driving test: your learner\'s licence and a vehicle of the right class with valid papers</li></ul>' \
        '<h2 id="validity">How long a licence lasts</h2><div class="table-wrap"><table><thead><tr><th>When issued</th><th>Valid for</th></tr></thead><tbody>' + t3 + '</tbody></table></div>' \
        '<p>Renew online on Sarathi up to a year before expiry. Leave it more than a year after expiry and you may be asked to take the test again. <a href="{r}tools/dl-validity/">Work out your expiry date</a>.</p>' \
        '<h2 id="other">Other licence services</h2><ul><li><b>Duplicate licence</b> if lost or damaged: apply on Sarathi; keep a police report number if it was stolen.</li><li><b>Change of address</b> on your licence: apply on Sarathi with new address proof.</li>' \
        '<li><b>Add a class</b> (for example a car to a two-wheeler licence): you need a new learner\'s licence and test for that class.</li><li><b>International Driving Permit</b>: see the <a href="{r}guides/international-driving-permit/">IDP guide</a>.</li></ul>' \
        '<div class="callout"><p>Official portals: <a href="https://sarathi.parivahan.gov.in/" target="_blank" rel="noopener">Sarathi</a> for licences, <a href="https://parivahan.gov.in/" target="_blank" rel="noopener">Parivahan</a> for all transport services, <a href="https://echallan.parivahan.gov.in/" target="_blank" rel="noopener">e-Challan</a> for fines and <a href="https://www.digilocker.gov.in/" target="_blank" rel="noopener">DigiLocker</a> for digital documents.</p></div>' \
        '</div><div class="aside-stick"><div class="panel toc"><h3>On this page</h3><a href="#steps">Step by step</a><a href="#fees">Fees</a><a href="#age">Minimum age</a><a href="#documents">Documents</a><a href="#validity">Validity</a><a href="#other">Other services</a><a href="#school">Driving schools</a></div>' \
        '<div class="panel"><h3>Practise first</h3><p>Take a timed 15-question test and see your readiness by topic.</p><a class="btn btn-block" href="{r}ll-test/?mode=sarathi">Start the mock test</a></div></div></div></section>' \
        '<section class="band band-concrete"><div class="wrap narrow">' + school + '</div></section>'
    B.add("licence/", "Driving Licence in India: LL, DL Test, Fees, Documents and Renewal",
          "How to get a learner's licence and driving licence in India: steps on Sarathi, fees, documents, minimum age, validity, renewal and the International Driving Permit.", body)


# =====================================================================================  LL TEST
def lltest():
    faqs = [("How many questions are in the learner's licence test?", "Most states on the Sarathi portal ask 15 multiple-choice questions and need 9 correct answers. A few states use 20 questions. Check the instructions on your state's portal before you start."),
            ("Can I take the LL test from home?", "Many states allow the online LL test from home with Aadhaar-based authentication and webcam proctoring. You need a computer with a webcam, a stable connection and a quiet room on your own."),
            ("What if I fail the LL test?", "You can retake it after 7 days by paying the retest fee (₹50 centrally, plus any state charges)."),
            ("Are these the official questions?", "No. These are Driver.in's own practice questions written from the Motor Vehicles Act, the Rules of the Road and the standard road signs. They cover the same topics as the real test.")]
    body = B.page_head("Learner's licence mock test", "Practise the RTO LL test in the Sarathi pattern. Timed questions, road signs, explanations and a readiness score. English and हिंदी.", [(None, "LL mock test")]) + \
        '<section class="band"><div class="wrap"><div id="lltest" class="quiz" style="max-width:820px"><div data-stage><p>Loading the question bank…</p></div>' \
        '<noscript><p class="callout warn">The mock test needs JavaScript. You can still study every sign on the <a href="{r}road-signs/">road signs page</a>.</p></noscript></div></div></section>' + \
        '<section class="band band-concrete"><div class="wrap split"><div class="prose"><h2>How the real LL test works</h2><p>The learner\'s licence test checks that you know the road signs, the rules of the road and basic safe driving. On the Sarathi portal you first watch a short road-safety tutorial, then answer multiple-choice questions against a timer. Signs make up a large share of the questions, so learn the three shapes first: red circles forbid, blue discs instruct and red triangles warn.</p>' \
        '<h3>Tips that actually help</h3><ul><li>Read every option before answering; distractors often differ by one word.</li><li>Learn signs by shape and colour, then by symbol.</li><li>Use the Challenge bank until it is empty.</li><li>For the home test, sit alone, face the webcam and keep your phone away. Looking away repeatedly can end the session.</li></ul>' \
        '<p>Read the full <a href="{r}guides/ll-test-tips/">LL test tips guide</a> and the <a href="{r}guides/learners-licence-online/">online LL application walkthrough</a>.</p></div><div>' + B.faq_block(faqs) + '</div></div></section>'
    B.add("ll-test/", "Learner's Licence Mock Test (RTO LL Test) in English and Hindi",
          "Free RTO learner's licence mock test: Sarathi pattern with 15 timed questions, road signs, explanations, Hindi translation and topic readiness score.",
          body, jsonld=[B.faq_ld(faqs)], scripts=[], after=["assets/js/signs-data.js", "assets/js/lltest.js"])


# =====================================================================================  ROAD SIGNS
def road_signs():
    E = B.esc
    sections = ""
    for cat in ("mandatory", "cautionary", "informatory"):
        lbl, hi, desc = signs.CAT_LABEL[cat]
        cards = "".join('<div class="sign-card" id="%s" data-sign data-text="%s"><div class="sv">%s</div><b>%s</b><span class="hi" lang="hi">%s</span><small>%s</small></div>'
                        % (s["id"], E((s["en"] + " " + s["hi"] + " " + s["note"]).lower()), s["svg"], E(s["en"]), s["hi"], E(s["note"])) for s in signs.SIGNS if s["cat"] == cat)
        sections += '<section class="band%s" data-cat="%s"><div class="wrap"><div class="section-head"><div><h2>%s <span lang="hi" class="muted" style="font-weight:600">%s</span></h2><p>%s</p></div></div><div class="signs-grid">%s</div></div></section>' % (
            " band-concrete" if cat == "cautionary" else "", cat, lbl, hi, desc, cards)
    tools = ('<section class="band"><div class="wrap"><div class="filterbar"><label class="sr-only" for="sign-q">Search signs</label><input id="sign-q" type="search" placeholder="Search signs, e.g. parking, school, horn">'
             '<button class="btn btn-ghost btn-sm" type="button" id="flash-start">Flashcards</button><a class="btn btn-sm" href="{r}ll-test/?mode=signs">Sign quiz</a></div>'
             '<div id="flash" hidden></div><p class="muted">%d signs in three families. Shapes carry meaning: a circle gives an order, a triangle warns, a rectangle informs.</p></div></section>') % len(signs.SIGNS)
    js = ('<script>document.addEventListener("DOMContentLoaded",function(){var q=document.getElementById("sign-q"),cards=[].slice.call(document.querySelectorAll("[data-sign]"));'
          'q&&q.addEventListener("input",function(){var v=q.value.trim().toLowerCase();cards.forEach(function(c){c.hidden=v&&c.getAttribute("data-text").indexOf(v)<0;});});'
          'var fb=document.getElementById("flash-start"),box=document.getElementById("flash"),i=0,order=[],shown=false;'
          'function show(){var c=cards[order[i]];box.innerHTML=\'<div class="flash"><div class="sv">\'+c.querySelector(".sv").innerHTML+\'</div><div id="fl-a" hidden><b style="font-size:1.2rem">\'+c.querySelector("b").textContent+\'</b><p lang="hi">\'+c.querySelector(".hi").textContent+\'</p><p class="small muted">\'+c.querySelector("small").textContent+\'</p></div><div class="btn-row" style="justify-content:center;margin-top:1rem"><button class="btn btn-ghost btn-sm" type="button" data-f="reveal">Show meaning</button><button class="btn btn-sm" type="button" data-f="next">Next sign</button></div><p class="small muted">\'+(i+1)+" / "+order.length+\'</p></div>\';}'
          'fb&&fb.addEventListener("click",function(){order=cards.map(function(_,k){return k;}).sort(function(){return Math.random()-.5;});i=0;box.hidden=false;show();box.scrollIntoView({behavior:"smooth",block:"center"});});'
          'box&&box.addEventListener("click",function(e){var b=e.target.closest("[data-f]");if(!b)return;if(b.getAttribute("data-f")==="reveal"){document.getElementById("fl-a").hidden=false;}else{i=(i+1)%order.length;show();}});});</script>')
    body = B.page_head("Indian road signs and their meanings", "Every mandatory, cautionary and informatory sign you need for the learner's licence test, with Hindi names and what to do when you see it.", [(None, "Road signs")]) + tools + sections + \
        '<section class="band band-dark"><div class="wrap split"><div><h2>Know them? Prove it.</h2><p>Take the 15-question sign quiz. About half of the real LL test is road signs.</p></div><div class="btn-row"><a class="btn" href="{r}ll-test/?mode=signs">Start the sign quiz</a><a class="btn btn-white" href="{r}ll-test/">Full mock test</a></div></div></section>' + js
    B.add("road-signs/", "Road Signs in India with Meanings (Hindi and English)",
          "All Indian road signs explained: mandatory, cautionary and informatory signs with Hindi names, meanings and what to do. Flashcards and a sign quiz for the LL test.", body)


# =====================================================================================  FINES
FINES = [
    ("Driving without a valid licence", "181", 5000, 5000, "₹5,000"),
    ("Letting someone without a licence drive your vehicle", "180", 5000, 5000, "₹5,000"),
    ("Driving while disqualified", "182", 10000, 10000, "₹10,000"),
    ("Over-speeding: car or other light vehicle", "183", 1000, 2000, "₹1,000–2,000"),
    ("Over-speeding: medium or heavy vehicle", "183", 2000, 4000, "₹2,000–4,000"),
    ("Dangerous driving, including jumping a red light or using a hand-held phone", "184", 1000, 5000, "₹1,000–5,000 and/or 6–12 months; repeat up to ₹10,000 and/or 2 years"),
    ("Drunk driving", "185", 10000, 10000, "Up to ₹10,000 and/or 6 months; repeat up to ₹15,000 and/or 2 years"),
    ("Driving when mentally or physically unfit", "186", 1000, 1000, "₹1,000; repeat ₹2,000"),
    ("Racing or speed trials on public roads", "189", 5000, 5000, "₹5,000 and/or 3 months; repeat ₹10,000 and/or 1 year"),
    ("Breaking pollution or noise standards", "190(2)", 10000, 10000, "₹10,000 and/or 6 months, plus 3 months' licence disqualification"),
    ("Vehicle not registered", "192", 5000, 10000, "₹5,000–10,000; repeat ₹10,000"),
    ("Vehicle without a valid permit", "192A", 10000, 10000, "Up to ₹10,000 and/or 6 months"),
    ("Not wearing a seat belt", "194B", 1000, 1000, "₹1,000"),
    ("Child not secured as required", "194B", 1000, 1000, "₹1,000"),
    ("More than one pillion on a two-wheeler", "194C", 2000, 2000, "₹2,000 and 3 months' disqualification"),
    ("Riding without a helmet", "194D", 1000, 1000, "₹1,000 and 3 months' disqualification"),
    ("Not giving way to an ambulance or fire engine", "194E", 10000, 10000, "₹10,000 and/or 6 months"),
    ("Using the horn needlessly or in a silence zone", "194F", 1000, 1000, "₹1,000; repeat ₹2,000"),
    ("Driving without insurance", "196", 2000, 2000, "₹2,000 and/or 3 months; repeat ₹4,000"),
    ("Overloading a goods vehicle", "194", 20000, 20000, "₹20,000 plus ₹2,000 per extra tonne"),
    ("Carrying extra passengers", "194A", 200, 200, "₹200 per extra passenger"),
    ("General offence with no specific penalty", "177", 500, 500, "₹500; repeat ₹1,500"),
    ("Disobeying orders of authorities or refusing information", "179", 2000, 2000, "₹2,000"),
    ("Offence by a juvenile (guardian or owner liable)", "199A", 25000, 25000, "₹25,000 and up to 3 years for the guardian/owner; vehicle registration cancelled for 12 months"),
]


def fines():
    E = B.esc
    rows = "".join('<tr data-fine data-text="%s"><td>%s</td><td>%s</td><td>%s</td></tr>' % (E(f[0].lower()), E(f[0]), f[1], E(f[4])) for f in FINES)
    checks = "".join('<label class="check"><input type="checkbox" data-min="%d" data-max="%d"><span>%s</span></label>' % (f[2], f[3], E(f[0])) for f in FINES[:20])
    body = B.page_head("Traffic fines in India", "Penalties under the Motor Vehicles Act as amended in 2019, a fine estimator, and how to check, pay or contest an e-challan safely.", [(None, "Traffic fines")]) + \
        '<section class="band"><div class="wrap"><div class="filterbar"><label class="sr-only" for="fine-q">Search offences</label><input id="fine-q" type="search" placeholder="Search, e.g. helmet, insurance, phone"></div>' \
        '<div class="table-wrap"><table><thead><tr><th>Offence</th><th>Section</th><th>Penalty (central amount)</th></tr></thead><tbody>' + rows + '</tbody>' \
        '<caption>Motor Vehicles Act 1988 as amended by the Motor Vehicles (Amendment) Act 2019. States can compound many offences at different amounts; courts decide imprisonment. Enforcement officers who break these rules pay twice the penalty (Section 210B).</caption></table></div></div></section>' + \
        '<section class="band band-concrete"><div class="wrap tool"><form class="panel" data-tool="fines"><h2 style="font-size:var(--step-2)">Fine estimator</h2><p class="muted">Tick each offence on a challan to see the total for a first offence.</p>' + checks + '</form>' \
        '<div><div class="out" data-out="fines" aria-live="polite"></div><div class="panel" style="margin-top:1rem"><h3>Check and pay safely</h3><ol><li>Open the official <a href="https://echallan.parivahan.gov.in/" target="_blank" rel="noopener">e-Challan portal</a> and choose Check challan status.</li>' \
        '<li>Search by challan number, vehicle number or driving licence number.</li><li>View the photo evidence for camera challans.</li><li>Pay online, or contest it through the grievance option or the virtual court shown for that challan.</li></ol>' \
        '<div class="callout warn"><p>Scam alert: fake "challan pending" messages link to look-alike sites that steal card details. Real challan links end in <b>.gov.in</b>. Never pay through a link from an unknown number.</p></div></div></div></div></section>' + \
        '<section class="band"><div class="wrap narrow"><h2>Why the 2019 amendment matters</h2><p>The Motor Vehicles (Amendment) Act 2019 raised most fines five to ten times, added offences such as not giving way to emergency vehicles, made guardians liable for juvenile drivers, and protected Good Samaritans who help crash victims. Some states notified lower compounding amounts for certain offences, so the amount on your challan can differ from the central figure.</p>' \
        '<p>More: <a href="{r}guides/e-challan-guide/">e-challan guide</a>, <a href="{r}guides/documents-to-carry/">documents every driver must carry</a>.</p></div></section>' + \
        '<script>document.addEventListener("DOMContentLoaded",function(){var q=document.getElementById("fine-q"),r=[].slice.call(document.querySelectorAll("[data-fine]"));q&&q.addEventListener("input",function(){var v=q.value.toLowerCase();r.forEach(function(x){x.hidden=v&&x.getAttribute("data-text").indexOf(v)<0;});});});</script>'
    B.add("fines/", "Traffic Fines in India (Motor Vehicles Act 2019) and Fine Estimator",
          "Latest traffic fines under the Motor Vehicles (Amendment) Act 2019: licence, helmet, seat belt, drunk driving, over-speeding and more. Estimate a challan and pay safely.",
          body, scripts=["assets/js/tools.js"])


# =====================================================================================  TOOLS
def fuel_city_select(fuel, name="fuelCity"):
    cs = sorted(fuel.get("cities", {}).keys())
    return '<div class="field"><label for="t-fc">City (fills today\'s price)</label><select id="t-fc" name="%s">%s</select></div>' % (name, B.opts(cs, "Delhi"))


def tools(fuel):
    fc = fuel.get("cities", {})
    delhi = fc.get("Delhi", {"petrol": 102.12, "diesel": 95.20})
    inline = '<script>window.DI_FUEL=%s;</script>' % json.dumps({"cities": fc}, separators=(",", ":"))
    T = []

    def tool(slug, title, desc, lead, form_html, explain, kind, icon):
        T.append((slug, icon, title, desc))
        body = B.page_head(title, lead, [("tools/", "Tools"), (None, title)]) + \
            '<section class="band"><div class="wrap tool"><form class="panel panel-strong" data-tool="%s">%s<button class="btn" type="submit">Calculate</button></form><div><div class="out" data-out="%s" aria-live="polite"></div>%s</div></div></section>' % (kind, form_html, kind, B.ad("sidebar")) + \
            '<section class="band band-concrete"><div class="wrap narrow prose">%s</div></section>' % explain
        B.add("tools/%s/" % slug, title, desc, body, scripts=["assets/js/tools.js"], inline_pre=inline)

    num = lambda n, l, v, step="1", extra="": '<div class="field"><label for="t-%s">%s</label><input id="t-%s" type="number" name="%s" value="%s" step="%s" min="0" inputmode="decimal"%s></div>' % (n, l, n, n, v, step, extra)
    tool("trip-cost", "Trip fuel and toll cost calculator", "Calculate the fuel, toll, parking and driver cost of a road trip in India, split per person.",
         "Fuel, tolls, parking and driver charges for any drive, with today's fuel price for your city.",
         '<div class="f2">' + num("distance", "Distance one way (km)", 150) + '<div class="field"><label for="t-fuel">Fuel</label><select id="t-fuel" name="fuel"><option value="petrol">Petrol</option><option value="diesel">Diesel</option><option value="cng">CNG</option><option value="ev">Electric</option></select></div>' +
         fuel_city_select(fuel) + num("price", "Fuel price (₹ per litre, kg or kWh)", delhi["petrol"], "0.01") + num("mileage", "Mileage (km per litre, kg or kWh)", 15, "0.1") + num("tolls", "Tolls one way (₹)", 0) + num("parking", "Parking (₹)", 0) + num("people", "People sharing", 1) +
         num("driverDays", "Driver days (if hiring)", 0) + num("driverRate", "Driver charge per day (₹)", 1200) + '</div><label class="check"><input type="checkbox" name="round" checked><span>Round trip</span></label>',
         "<h2>How the estimate works</h2><p>Fuel used is distance divided by mileage; cost is fuel used times the price. Tolls are counted twice for a round trip. For tolls on a specific route, use the official NHAI or FASTag issuer's toll information and enter the total here.</p><p>Hiring an outstation driver? Drivers usually charge per day plus food and stay or a night allowance. See the <a href=\"../../guides/driver-salary-guide/\">driver salary guide</a>.</p>",
         "trip", "fuel")
    tool("driver-salary", "Driver salary calculator", "What is a fair salary for a personal driver in your city? Monthly pay, overtime rate and annual cost by hours and car type.",
         "A fair monthly salary range for a personal driver, based on city, hours, car type and duty.",
         '<div class="f2"><div class="field"><label for="t-city">City</label><select id="t-city" name="city">' + B.opts(B.CITIES, "Delhi") + '</select></div>' + num("hours", "Duty hours per day", 10) + num("days", "Days per week", 6) +
         '<div class="field"><label for="t-car">Car</label><select id="t-car" name="car">' + B.opts(["Manual hatchback or sedan", "Automatic", "SUV or 7-seater", "Luxury", "Electric"]) + '</select></div>' + num("outstation", "Outstation allowance per night (₹)", 500) + '</div>'
         '<label class="check"><input type="checkbox" name="night"><span>Regular night duty</span></label><label class="check"><input type="checkbox" name="stay"><span>Stay and food provided</span></label>',
         "<h2>Where these numbers come from</h2><p>The model starts from published salary data: household drivers in Delhi commonly earn about ₹17,000–18,000 a month and ₹22,000–25,000 for automatic or luxury cars or expatriate employers (Helpers Near Me); experienced drivers in Lucknow earn about ₹11,500–15,000 (WorkIndia); Indeed India's average for \"Driver\" was ₹15,299 a month in January 2026. It assumes a 10-hour day and six days a week, then adjusts for longer hours, a seven-day week, car type, night duty and whether stay and food are provided.</p><p>Treat the result as a starting point for a fair conversation, not a rule. Experience, a clean record, references and knowledge of your city justify more.</p>",
         "salary", "parking")
    tool("hire-vs-drive-vs-cab", "Hire a driver, drive yourself, or use cabs?", "Compare the monthly cost of hiring a driver, driving yourself and using app cabs in Indian cities.",
         "Put the three options side by side for your monthly distance and see which costs least.",
         '<div class="f2">' + num("km", "Distance per month (km)", 1200) + num("days", "Days you travel per month", 24) + num("price", "Fuel price (₹/litre)", delhi["petrol"], "0.01") + num("mileage", "Car mileage (km/litre)", 14, "0.1") +
         num("parking", "Parking per month (₹)", 1500) + num("salary", "Driver salary (₹/month)", 18000, "500") + num("cabRate", "Average cab fare (₹ per km)", 18, "0.5") + num("hoursDriving", "Hours you drive per day", 2, "0.5") + num("timeValue", "Value of your time (₹ per hour)", 300, "50") + '</div>',
         "<h2>Reading the result</h2><p>App cabs usually win at low monthly distance; a hired driver wins when you travel a lot, need several stops, or value the hours back. Cab fares vary with surge and car class, so enter what you actually pay per km on your common routes.</p>",
         "compare", "turn-right")
    tool("ev-vs-petrol-vs-cng", "EV vs petrol vs CNG running cost", "Compare monthly and multi-year running costs of electric, petrol and CNG cars in India, with EV payback time.",
         "Running cost per month and over the years you plan to keep the car, plus how long an EV takes to pay back its higher price.",
         '<div class="f2">' + num("km", "Distance per month (km)", 1200) + num("years", "Years you will keep the car", 6) + num("pPrice", "Petrol price (₹/litre)", delhi["petrol"], "0.01") + num("pMileage", "Petrol mileage (km/litre)", 15, "0.1") +
         num("cPrice", "CNG price (₹/kg)", 80, "0.5") + num("cMileage", "CNG mileage (km/kg)", 22, "0.1") + num("eTariff", "Electricity (₹/kWh)", 8, "0.1") + num("eEff", "EV efficiency (km/kWh)", 7, "0.1") + num("evPremium", "Extra price of the EV (₹)", 300000, "10000") + '</div>',
         "<h2>What this leaves out</h2><p>Insurance, servicing, battery warranty, resale value and charging installation all matter. EVs usually cost less to service; CNG cars lose some boot space. Home charging is cheapest; public fast chargers can cost two to three times as much per kWh, so enter a blended tariff if you fast-charge often.</p>",
         "ev", "fuel")
    tool("car-loan-emi", "Car loan EMI calculator", "Calculate your car loan EMI, total interest and total repayment.",
         "Monthly instalment, total interest and total repayment for any car loan.",
         '<div class="f2">' + num("amount", "Loan amount (₹)", 600000, "10000") + num("rate", "Interest rate (% per year)", 9.5, "0.05") + num("years", "Tenure (years)", 5, "0.5") + '</div>',
         "<h2>Lower the cost</h2><p>A bigger down payment and a shorter tenure cut total interest sharply. Compare the annual percentage rate including processing fees, not just the headline rate.</p>",
         "emi", "ahead-only")
    tool("licence-eligibility", "Driving licence eligibility checker", "Check if you are old enough for a two-wheeler, car or transport licence in India and what documents you need.",
         "Enter your date of birth and the vehicle to see if you can apply now and what to keep ready.",
         '<div class="field"><label for="t-dob">Date of birth</label><input id="t-dob" type="date" name="dob" value="2008-01-15"></div><div class="field"><label for="t-cls">Vehicle</label><select id="t-cls" name="class">'
         '<option value="mcwog50">Gearless two-wheeler up to 50 cc</option><option value="mcwg">Motorcycle or scooter</option><option value="lmv" selected>Car (LMV)</option><option value="transport">Transport vehicle</option></select></div>',
         "<h2>About the age rules</h2><p>Section 4 of the Motor Vehicles Act sets the minimum ages: 16 for gearless two-wheelers up to 50 cc (with a guardian's consent), 18 for other private vehicles and 20 for transport vehicles. The 2019 amendment removed the old minimum education requirement for transport licences, but states may still require training at an accredited school.</p>",
         "eligibility", "school-ahead")
    tool("dl-validity", "Driving licence validity and renewal calculator", "Find out when your Indian driving licence expires and when you can renew it.",
         "Find your licence's expiry date and the date your renewal window opens.",
         '<div class="field"><label for="t-dob2">Date of birth</label><input id="t-dob2" type="date" name="dob" value="1990-06-01"></div><div class="field"><label for="t-iss">Licence issued on</label><input id="t-iss" type="date" name="issued" value="2012-08-10"></div>'
         '<div class="field"><label for="t-type">Licence type</label><select id="t-type" name="type"><option value="private">Private (non-transport)</option><option value="transport">Transport</option><option value="hazardous">Hazardous goods</option></select></div>',
         "<h2>Renewing your licence</h2><p>Apply on Sarathi with Form 9, your current licence and, if you are over 40, a medical certificate (Form 1A). The central renewal fee is ₹200; states add service charges. Renew in time: if you apply more than a year after expiry you may be asked to pass the driving test again. Read the <a href=\"../../guides/driving-licence-renewal/\">renewal guide</a>.</p>",
         "validity", "restriction-ends")
    tool("licence-journey", "Licence journey planner", "From learner's licence to driving test: your earliest test date, LL expiry and when to book a slot.",
         "Enter the date your learner's licence was issued to see your test window.",
         '<div class="field"><label for="t-ll">Learner\'s licence issued on</label><input id="t-ll" type="date" name="llDate"></div>',
         "<h2>The timeline</h2><p>You must hold a learner's licence for at least 30 days before the driving test, and it is valid for six months. Slots at busy RTOs fill up, so start looking a week before your window opens. If you fail, you can retest after seven days.</p>",
         "journey", "ahead-only")
    tool("stopping-distance", "Stopping distance calculator", "How far does a car travel before it stops? Thinking and braking distance at any speed on dry or wet roads.",
         "See how speed, reaction time and road surface change the distance you need to stop.",
         '<div class="f2">' + num("speed", "Speed (km/h)", 60) + num("reaction", "Reaction time (seconds)", 1.5, "0.1") + '<div class="field"><label for="t-surf">Road surface</label><select id="t-surf" name="surface"><option value="0.7">Dry tarmac</option><option value="0.4">Wet tarmac</option><option value="0.35">Gravel</option><option value="0.15">Mud or oil</option></select></div></div>',
         "<h2>Why ten more km/h matters</h2><p>Braking distance grows with the square of speed: double the speed and you need four times the braking distance. That is why MoRTH links over two-thirds of road deaths to over-speeding. A tired or distracted driver can take two seconds or more to react.</p>",
         "stopping", "slippery-road")
    tool("break-planner", "Long-drive break and fatigue planner", "Plan breaks for a long drive and get an arrival time. Warns when a trip is too long for one driver.",
         "Plan rest stops for a long drive and see when you will arrive.",
         '<div class="f2">' + num("distance", "Distance (km)", 520) + num("speed", "Average speed incl. traffic (km/h)", 55) + '<div class="field"><label for="t-st">Start time</label><input id="t-st" type="time" name="start" value="06:00"></div>' + num("every", "Break every (hours)", 2, "0.5") + num("breakMin", "Break length (minutes)", 15) + '</div>',
         "<h2>Stay sharp</h2><p>Take a 15-minute break every two hours, swap drivers if you can, and avoid driving between midnight and 6 am when the body is most sleepy. Coffee buys minutes, not hours. If you nod off even for a second, stop at the next safe place and sleep for 20 minutes.</p>",
         "fatigue", "resting-place")
    tool("driver-agreement", "Personal driver agreement template", "Free printable employment agreement for a personal or family driver in India: hours, salary, leave, notice and verification.",
         "Fill in the details and print a clear agreement for hiring a personal driver.",
         '<div class="f2"><div class="field"><label for="ag1">Employer name</label><input id="ag1" name="employer"></div><div class="field"><label for="ag2">Driver name</label><input id="ag2" name="driver"></div>'
         '<div class="field"><label for="ag3">Address</label><input id="ag3" name="address"></div><div class="field"><label for="ag4">Driver\'s licence number</label><input id="ag4" name="licence"></div>'
         '<div class="field"><label for="ag5">Vehicle(s)</label><input id="ag5" name="vehicles"></div><div class="field"><label for="ag6">Start date</label><input id="ag6" type="date" name="startDate"></div>' +
         num("salary", "Monthly salary (₹)", 18000, "500") + num("hours", "Hours per day", 10) + num("days", "Days per week", 6) + '<div class="field"><label for="ag7">Weekly off</label><input id="ag7" name="weeklyOff" value="Sunday"></div>' +
         num("ot", "Overtime per hour (₹)", 100) + num("allowance", "Outstation allowance per night (₹)", 500) + num("leave", "Paid leave days per year", 12) + num("trial", "Trial period (days)", 15) + num("notice", "Notice period (days)", 15) +
         '<div class="field"><label for="ag8">Salary paid by</label><input id="ag8" name="payDay" value="5th"></div></div>',
         "<h2>Why put it in writing</h2><p>Most disputes with drivers are about hours, weekly offs, overtime and notice. A one-page agreement signed on day one prevents them. Keep a copy each, and attach copies of the driver's licence, ID, police verification acknowledgement and references.</p>",
         "agreement", "first-aid")
    T.append(("fines/", "no-parking", "Traffic fine estimator", "Add up penalties for offences on a challan"))
    hub_rows = B.rows([(("tools/%s/" % s) if not s.endswith("/") else s, ic, t, d) for s, ic, t, d in T])
    body = B.page_head("Tools for drivers and car owners", "Free calculators and planners with Indian numbers. Nothing to install, nothing stored on our servers.", [(None, "Tools")]) + \
        '<section class="band"><div class="wrap">' + hub_rows + '</div></section>'
    B.add("tools/", "Driver Tools: Salary, Trip Cost, EV vs Petrol, EMI, Licence Planners",
          "Free calculators for Indian drivers and car owners: driver salary, trip fuel and toll cost, hire vs cab, EV vs petrol vs CNG, EMI, licence validity and more.", body)


# =====================================================================================  FUEL
def fuel_page(fuel):
    E = B.esc
    fc = fuel.get("cities", {})
    rows = "".join('<tr><td><a href="{r}tools/trip-cost/">%s</a></td><td class="num">₹%.2f</td><td class="num">₹%.2f</td></tr>' % (c, fc[c]["petrol"], fc[c]["diesel"]) for c in sorted(fc))
    body = B.page_head("Petrol and diesel prices today", "City-wise retail fuel prices, refreshed automatically. Prices change by state because of VAT and local charges.", [(None, "Fuel prices")]) + \
        '<section class="band"><div class="wrap split"><div><div class="table-wrap"><table><thead><tr><th>City</th><th class="num">Petrol (₹/litre)</th><th class="num">Diesel (₹/litre)</th></tr></thead><tbody>' + rows + \
        '</tbody><caption>As reported %s. Source: %s. Prices at your pump may differ slightly; oil companies revise them daily.</caption></table></div></div>' % (E(fuel.get("date_label", fuel.get("date", ""))), E(fuel.get("source", ""))) + \
        '<div class="prose"><h2>Why prices differ by city</h2><p>The refinery price and central excise are the same across India. States then add their own VAT or sales tax, and dealers add freight and commission, which is why petrol in Hyderabad costs more than in Delhi.</p>' \
        '<h2>Spend less on fuel</h2><ul><li>Keep tyres at the pressure on the door sticker.</li><li>Drive smoothly; hard acceleration and braking burn fuel.</li><li>Cruise at 50–70 km/h in top gear where safe.</li><li>Switch the engine off at long signals and in jams.</li><li>Remove roof carriers and extra weight.</li></ul>' \
        '<p><a class="btn" href="{r}tools/trip-cost/">Calculate a trip cost</a></p></div></div></section>'
    B.add("fuel-prices/", "Petrol and Diesel Price Today in Delhi, Mumbai, Bengaluru and Other Cities",
          "Today's petrol and diesel prices in major Indian cities, why they differ by state, and how to calculate your trip fuel cost.", body)


# =====================================================================================  SAFETY
def safety(vids):
    pledge = ('<div class="panel panel-strong" id="pledge"><h2 style="font-size:var(--step-2)">Take the safe driver pledge</h2><ul class="checklist"><li>I will wear a seat belt or helmet on every trip, and make my passengers do the same.</li>'
              '<li>I will not drink and drive or use a hand-held phone while driving.</li><li>I will keep to the speed limit and give way to ambulances.</li><li>I will stop and help, or call 112, if I see a crash.</li></ul>'
              '<div class="field"><label for="pl-n">Your first name</label><input id="pl-n" type="text" maxlength="40"></div><button type="button" class="btn" id="pl-b">I pledge</button><p id="pl-out" class="small" style="margin-top:.8rem"></p></div>'
              '<script>document.addEventListener("DOMContentLoaded",function(){var b=document.getElementById("pl-b"),o=document.getElementById("pl-out"),n=document.getElementById("pl-n");'
              'function show(name){o.innerHTML="<b>"+(name?name.replace(/[<>&]/g,"")+", t":"T")+"hank you.</b> You pledged to drive safely. <a href=\\"#\\" id=\\"pl-s\\">Share the pledge</a>";var s=document.getElementById("pl-s");s&&s.addEventListener("click",function(e){e.preventDefault();DI.share("Safe driver pledge","I took the safe driver pledge on Driver.in.");});}'
              'var p=DI.store.get("pledge",null);if(p)show(p);b.addEventListener("click",function(){DI.store.set("pledge",n.value||"");show(n.value);});});</script>')
    steps = ('<ol class="steps"><li><b>Make the scene safe.</b> Park well away, switch on hazard lights and set out a warning triangle if you have one.</li><li><b>Call 112</b> (or 108 for an ambulance; 1033 on national highways). Give the exact location and the number of injured.</li>'
             '<li><b>Do not move an injured person</b> unless there is fire or other immediate danger; support the head and neck if you must.</li><li><b>Stop heavy bleeding</b> with firm pressure using a clean cloth.</li>'
             '<li><b>Keep them warm and talking</b> until help arrives. Do not give food or water.</li><li><b>Take them to hospital if no ambulance is coming.</b> Hospitals must treat crash victims immediately and cannot demand payment from a Good Samaritan.</li></ol>')
    vs = [v for v in vids.get("items", []) if v.get("topic") == "safety"][:3]
    vhtml = ('<section class="band band-concrete"><div class="wrap"><h2>Watch</h2><div class="grid g3">%s</div><p style="margin-top:1rem"><a href="{r}videos/">All videos</a></p></div></section>' % "".join(B.video(v) for v in vs)) if vs else ""
    body = B.page_head("Road safety in India", "The numbers, the habits that save lives, what to do at a crash, and the law that protects people who help.", [(None, "Road safety")]) + \
        '<section class="band band-dark"><div class="wrap"><div class="kpis"><div class="kpi"><b>1,72,890</b><span>people killed on Indian roads in 2023</span></div><div class="kpi"><b>35,221</b><span>of them were pedestrians</span></div>' \
        '<div class="kpi"><b>66.4%</b><span>were aged 18–45</span></div><div class="kpi"><b>55</b><span>crashes every hour</span></div></div><p class="small" style="margin-top:1.2rem;color:#AEB6B1">Source: MoRTH, Road Accidents in India 2023.</p></div></section>' + \
        '<section class="band"><div class="wrap article-layout"><div class="prose"><h2>Five habits that prevent most deaths</h2><ol><li><b>Slow down.</b> Over-speeding is linked to 68.1% of road deaths. Ten km/h less can turn a fatal crash into a survivable one.</li>' \
        '<li><b>Buckle up, front and back.</b> 16,025 people died in 2023 without a seat belt.</li><li><b>Helmet on, strapped.</b> Two-wheeler riders are the largest group of road deaths; an unbuckled helmet comes off in a crash.</li>' \
        '<li><b>Phone away.</b> A two-second glance at 60 km/h means 33 metres driven blind.</li><li><b>Never drink and drive.</b> Book a driver or a cab; it costs less than a ₹10,000 fine.</li></ol>' \
        '<h2 id="crash">At a crash: what to do</h2>' + steps + \
        '<h2 id="good-samaritan">The Good Samaritan law</h2><p>Section 134A of the Motor Vehicles Act protects anyone who helps a crash victim in good faith. You cannot be held liable for the victim\'s injury or death, you do not have to give your name, and police cannot force you to be a witness. Hospitals cannot detain you or ask you to pay. The "golden hour" after a crash is when help saves the most lives, so do not hesitate.</p>' \
        '<h2>Emergency numbers</h2><div class="table-wrap"><table><tbody><tr><td>All emergencies</td><td><b>112</b></td></tr><tr><td>Ambulance (most states)</td><td><b>108</b></td></tr><tr><td>National highway helpline (NHAI)</td><td><b>1033</b></td></tr><tr><td>Cyber-crime (fake challan or job scams)</td><td><b>1930</b></td></tr></tbody></table></div>' \
        '<p>Go deeper: <a href="{r}guides/defensive-driving-india/">defensive driving</a>, <a href="{r}guides/night-and-highway-driving/">night and highway driving</a>, <a href="{r}guides/monsoon-driving/">monsoon driving</a>, <a href="{r}guides/after-a-road-accident/">after an accident</a>.</p></div>' \
        '<div class="aside-stick">' + pledge + '</div></div></section>' + vhtml
    B.add("safety/", "Road Safety in India: Facts, Habits, Crash First Aid and Good Samaritan Law",
          "India's road-crash numbers for 2023, the five habits that prevent most deaths, what to do at a crash scene, emergency numbers and the Good Samaritan law.", body)


# =====================================================================================  GUIDES
def guides_pages(guides):
    E = B.esc
    cats = {}
    for g in guides:
        cats.setdefault(g["category"], []).append(g)
    idx = ""
    for c, gs in cats.items():
        idx += '<h2 style="margin-top:2rem">%s</h2>' % E(c) + B.rows([("guides/%s/" % g["slug"], g.get("icon", "ahead-only"), g["title"], g["summary"]) for g in gs])
    body = B.page_head("Guides", "Plain-language help for learners, car owners and professional drivers. Written for India, checked against official sources.", [(None, "Guides")]) + \
        '<section class="band"><div class="wrap">' + idx + '</div></section>'
    B.add("guides/", "Driving Guides for India: Licence, Hiring a Driver, Safety, Careers",
          "Step-by-step guides on learner's and driving licences, hiring and paying a driver, driving careers, e-challans, defensive driving and road safety in India.", body)
    for g in guides:
        rel = [x for x in guides if x["slug"] != g["slug"] and x["category"] == g["category"]][:3] or [x for x in guides if x["slug"] != g["slug"]][:3]
        relh = "".join('<a href="{r}guides/%s/">%s</a>' % (x["slug"], E(x["title"])) for x in rel)
        cta = {"hire": ('Need a driver?', 'Tell us the city and the duty. It is free to request.', 'hire/', 'Request a driver'),
               "drive": ('Looking for driving work?', 'Register free and get put forward to employers near you.', 'drive/', 'Register as a driver'),
               "learn": ('Practise before the real test', '15 timed questions in the Sarathi pattern, in English and हिंदी.', 'll-test/', 'Start the mock test')}.get(g.get("cta", "learn"))
        faqs = g.get("faq", [])
        srcs = "".join("<li>%s</li>" % s for s in g.get("sources", []))
        body = B.page_head(g["title"], E(g["summary"]), [("guides/", "Guides"), (None, g["title"])]) + \
            '<section class="band"><div class="wrap article-layout"><article class="prose"><p class="meta-line">By the Driver.in editorial team. Last reviewed %s.</p>%s%s%s</article>' % (
                g.get("reviewed", B.TODAY.strftime("%d %B %Y")), g["body"], (B.faq_block(faqs) if faqs else ""), ('<h2>Sources</h2><ul class="sources">%s</ul>' % srcs if srcs else "")) + \
            '<aside class="aside-stick"><div class="panel panel-strong"><h3>%s</h3><p>%s</p><a class="btn btn-block" href="{r}%s">%s</a></div>%s<div class="panel toc"><h3>Related guides</h3>%s</div></aside></div></section>' % (cta[0], cta[1], cta[2], cta[3], B.ad("sidebar"), relh)
        ld = [{"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["summary"], "inLanguage": "en-IN",
               "author": {"@type": "Organization", "name": "Driver.in"}, "publisher": {"@type": "Organization", "name": "Driver.in"}, "dateModified": B.TODAY.isoformat(),
               "mainEntityOfPage": B.BASE + "/guides/%s/" % g["slug"]}]
        if faqs:
            ld.append(B.faq_ld(faqs))
        B.add("guides/%s/" % g["slug"], g["title"], g["summary"], body, jsonld=ld, ogtype="article", exit=g.get("cta") == "hire")


# =====================================================================================  VIDEOS
def videos_page(vids):
    E = B.esc
    items = vids.get("items", [])
    groups = [("safety", "Road safety"), ("driving", "Driving skills"), ("licence", "Licence and tests")]
    body = B.page_head("Videos", "Short videos on road safety, driving skills and the licence process. Videos load from YouTube only when you press play.", [(None, "Videos")])
    for k, label in groups:
        vs = [v for v in items if v.get("topic") == k]
        if vs:
            body += '<section class="band%s"><div class="wrap"><h2>%s</h2><div class="grid g3">%s</div></div></section>' % (" band-concrete" if k == "driving" else "", label, "".join(B.video(v) for v in vs))
    searches = [("How to apply for a learner's licence online", "learner licence apply online sarathi"), ("LL test questions in Hindi", "LL test questions hindi RTO"), ("Car parking and reversing practice", "car reverse parking tips india"),
                ("Defensive driving in India", "defensive driving india tips"), ("Driving in the hills", "ghat road driving tips"), ("First aid at a road crash", "road accident first aid golden hour")]
    sl = "".join('<li><a href="https://www.youtube.com/results?search_query=%s" target="_blank" rel="noopener nofollow">%s</a></li>' % (q.replace(" ", "+"), E(t)) for t, q in searches)
    body += '<section class="band"><div class="wrap narrow"><h2>Find more on YouTube</h2><ul>%s</ul><p class="small muted">Videos belong to their creators and are embedded with YouTube\'s privacy-enhanced player. This list is checked automatically every day and removed videos are dropped. Make a road-safety video? <a href="{r}contests/">Enter the Reel contest</a>.</p></div></section>' % sl
    B.add("videos/", "Driving and Road Safety Videos", "Road safety, defensive driving and licence videos in one place, loaded with YouTube's privacy-enhanced player.", body)


# =====================================================================================  NEWS
def news_page(news):
    E = B.esc
    items = news.get("items", [])
    lis = "".join('<li><a href="%s" target="_blank" rel="noopener nofollow">%s</a><small>%s%s</small></li>' % (E(n["url"]), E(n["title"]), E(n.get("source", "")), (", " + E(n["date"])) if n.get("date") else "") for n in items[:60])
    if not lis:
        lis = "<li>Headlines are collected every morning. Check back shortly.</li>"
    body = B.page_head("Road, licence and driver news", "Headlines on traffic rules, licences, challans, fuel prices, road safety and driving jobs in India, collected every morning.", [(None, "News")]) + \
        '<section class="band"><div class="wrap article-layout"><div><p class="muted">Last updated %s. Links open the original publisher.</p><ul class="news-list">%s</ul></div>' % (E(news.get("updated", "")), lis) + \
        '<aside class="aside-stick"><div class="panel"><h3>Rules changed?</h3><p>When a rule changes, we update the <a href="{r}fines/">fines table</a>, <a href="{r}licence/">licence guide</a> and <a href="{r}ll-test/">mock test</a>. Spot something outdated? <a href="{r}contact/">Tell us</a>.</p></div>' + B.ad("sidebar") + '</aside></div></section>'
    B.add("news/", "Road, Licence and Driver News India (Updated Daily)", "Daily headlines on traffic rules, driving licences, e-challans, fuel prices, road safety and driver jobs in India.", body)


# =====================================================================================  CITIES
CITY_INFO = [
    ("delhi", "Delhi", "Delhi", "Delhi's wide arterial roads, ring roads and expressway links to Gurugram and Noida mean long commutes; many families hire drivers for office runs and school pickups. Winter fog and summer heat make an experienced driver valuable."),
    ("mumbai", "Mumbai", "Maharashtra", "Mumbai traffic is slow and dense, parking is scarce, and monsoon flooding from June to September tests every driver. Drivers who know the sea link, the Eastern and Western Express Highways and the Mumbai–Pune Expressway are in demand."),
    ("bengaluru", "Bengaluru", "Karnataka", "Bengaluru's tech corridors (Outer Ring Road, Whitefield, Electronic City) create long, stop-start commutes, so automatic cars and drivers comfortable with them are common."),
    ("hyderabad", "Hyderabad", "Telangana", "Hyderabad's Outer Ring Road and the HITEC City and Gachibowli office belt drive demand for office-commute drivers and corporate fleets."),
    ("chennai", "Chennai", "Tamil Nadu", "Chennai's OMR IT corridor and the East Coast Road see heavy commuter traffic; Tamil-speaking drivers are preferred by most households."),
    ("kolkata", "Kolkata", "West Bengal", "Kolkata has a long tradition of driver centres for daily and one-way hire, and Salt Lake and New Town office areas add corporate demand."),
    ("pune", "Pune", "Maharashtra", "Pune's Hinjewadi and Kharadi IT parks and frequent Mumbai trips on the expressway keep both daily and outstation drivers busy."),
    ("ahmedabad", "Ahmedabad", "Gujarat", "Ahmedabad's SG Highway and GIFT City corridor mean longer commutes; Gujarati- and Hindi-speaking drivers are commonly requested."),
    ("gurugram", "Gurugram", "Haryana", "Gurugram's corporate offices and the Delhi–Gurugram expressway create strong demand for full-time drivers, often with automatic or luxury cars."),
    ("noida", "Noida", "Uttar Pradesh", "Noida and Greater Noida's expressway and sector roads are long and fast; families often need drivers who can also handle Delhi traffic."),
    ("jaipur", "Jaipur", "Rajasthan", "Jaipur households hire drivers for city duty and for frequent highway trips to Delhi and across Rajasthan."),
    ("lucknow", "Lucknow", "Uttar Pradesh", "Lucknow's growing Gomti Nagar and Shaheed Path areas and expressway trips to Agra and Kanpur keep demand steady."),
]


def cities(fuel):
    E = B.esc
    fc = fuel.get("cities", {})
    listing = []
    for slug, city, state, note in CITY_INFO:
        lo, mid, hi = B.salary_estimate(city)
        lo12, mid12, hi12 = B.salary_estimate(city, hours=12)
        loA, midA, hiA = B.salary_estimate(city, car="automatic")
        loL, midL, hiL = B.salary_estimate(city, car="luxury")
        loN, midN, hiN = B.salary_estimate(city, night=True)
        f = fc.get(city) or fc.get({"Gurugram": "Gurgaon"}.get(city, ""))
        fuel_line = ('<p>Fuel today in %s: petrol <b>₹%.2f</b>, diesel <b>₹%.2f</b> per litre (%s). <a href="{r}fuel-prices/">All cities</a>.</p>' % (city, f["petrol"], f["diesel"], E(fuel.get("date_label", ""))) if f else
                     '<p>See <a href="{r}fuel-prices/">fuel prices in nearby cities</a>.</p>')
        table = "".join("<tr><td>%s</td><td class='num'>%s – %s</td></tr>" % (a, B.inr(b), B.inr(c)) for a, b, c in [
            ("Full-time, 10 hours, 6 days, manual car", lo, hi), ("Full-time, 12 hours, 6 days", lo12, hi12), ("Automatic car", loA, hiA), ("Luxury car or expatriate employer", loL, hiL), ("Regular night duty", loN, hiN)])
        faqs = [("How much does a driver cost in %s?" % city, "A full-time personal driver working 10 hours a day, six days a week, typically costs %s–%s a month in %s by our estimate. Longer hours, automatic or luxury cars and night duty cost more." % (B.inr(lo), B.inr(hi), city)),
                ("Can I hire a driver for a few hours in %s?" % city, "Yes. Choose 'On-call or hourly driver' in the request form. On-call drivers usually charge by the hour with a minimum booking, plus a night charge after 10 pm."),
                ("Where do I get my licence or renew it in %s?" % city, "All licence services in %s are applied for online on the Sarathi portal (choose %s), with tests at your local RTO." % (state, state))]
        body = B.page_head("Hire a driver in %s" % city, "Full-time, on-call and outstation drivers in %s, with what to pay and how to check them." % city, [("cities/", "Cities"), (None, city)],
                           '<div class="btn-row"><a class="btn" href="{r}hire/?City=%s">Request a driver in %s</a></div>' % (city, city)) + \
            '<section class="band"><div class="wrap article-layout"><div class="prose"><p>%s</p><h2>What drivers earn in %s</h2><div class="table-wrap"><table><thead><tr><th>Duty</th><th class="num">Monthly salary</th></tr></thead><tbody>%s</tbody><caption>Driver.in estimate for %s. Use the <a href="{r}tools/driver-salary/">salary calculator</a> for your exact hours.</caption></table></div>' % (E(note), city, table, city) + \
            '<h2>Hiring checklist for %s</h2><ul class="checklist"><li>Check the driving licence class and status on Parivahan or in DigiLocker.</li><li>Ask for police verification through the %s police\'s tenant/servant verification service.</li><li>Call two previous employers.</li><li>Run a paid trial day on your real routes.</li><li>Sign a simple agreement: <a href="{r}tools/driver-agreement/">free template</a>.</li></ul>' % (city, city) + \
            '<h2>Driving in %s</h2>%s<p>Licence services for %s residents run through the <a href="https://sarathi.parivahan.gov.in/" target="_blank" rel="noopener">Sarathi portal</a> (select %s). Practise the <a href="{r}ll-test/">LL mock test</a> before you book.</p>' % (city, fuel_line, city, state) + \
            B.faq_block(faqs) + '</div><aside class="aside-stick"><div class="panel panel-strong"><h3>Need a driver in %s?</h3><p>Free to request. We reply within one working day.</p><a class="btn btn-block" href="{r}hire/?City=%s">Request a driver</a></div>' % (city, city) + \
            '<div class="panel"><h3>Are you a driver in %s?</h3><p>Register free and get put forward to employers here.</p><a class="btn btn-ghost btn-block" href="{r}drive/?City=%s">Register</a></div></aside></div></section>' % (city, city)
        B.add("cities/%s/" % slug, "Hire a Driver in %s: Salary, Hourly and Outstation Drivers" % city,
              "Hire a personal, on-call or outstation driver in %s. What drivers earn in %s, a hiring checklist and free driver request." % (city, city),
              body, jsonld=[B.faq_ld(faqs)], exit=True)
        listing.append(("cities/%s/" % slug, "parking", "Hire a driver in %s" % city, "%s – %s a month for a full-time driver (estimate)" % (B.inr(lo), B.inr(hi))))
    body = B.page_head("Drivers by city", "Pay, hiring tips and driver requests for India's biggest cities.", [(None, "Cities")]) + '<section class="band"><div class="wrap">' + B.rows(listing) + \
        '<p style="margin-top:1.5rem">Your city is not listed? <a href="{r}hire/">Send a request anyway</a>; we work with partners across India.</p></div></section>'
    B.add("cities/", "Hire a Driver by City: Delhi, Mumbai, Bengaluru, Hyderabad and More",
          "Driver salaries and hiring tips for 12 Indian cities, with free requests for full-time, on-call and outstation drivers.", body)


# =====================================================================================  COMMUNITY: support, contests, careers, partners, contact
def community():
    amounts = [5, 10, 25, 50, 100]
    am = "".join('<label class="pill"><input type="radio" name="amount" value="%d"%s><span>$%d</span></label>' % (a, " checked" if a == 10 else "", a) for a in amounts)
    support = B.page_head("Support Driver.in", "Driver.in keeps its mock test, signs, tools and guides free. Your support pays for running it, promoting it, paying contributors and funding contest prizes.", [(None, "Support")]) + \
        '<section class="band"><div class="wrap split"><form class="formcard" onsubmit="return false"><h2>Give once or monthly</h2><p class="muted">Payments are processed securely by PayPal in US dollars. You do not need a PayPal account to pay by card.</p>' \
        '<div class="field"><span class="label">Amount</span><div class="pills">' + am + '</div></div><div class="field"><label for="sp-c">Or enter an amount (USD)</label><input id="sp-c" type="number" min="1" name="custom_amount" inputmode="decimal"></div>' \
        '<div class="btn-row"><button class="btn btn-green" type="button" data-donate="once">Give once</button><button class="btn" type="button" data-donate="monthly">Give monthly</button></div>' \
        '<p class="small muted" style="margin-top:.8rem">Support is a voluntary contribution, not a donation to a registered charity, and is not tax-deductible.</p></form>' \
        '<div class="prose"><h2>Where your support goes</h2><div class="table-wrap"><table><tbody><tr><td><b>Operations</b></td><td>Hosting, form handling, data updates and keeping every tool free</td></tr>' \
        '<tr><td><b>Promotion and marketing</b></td><td>Reaching learners and drivers in smaller cities and in their own languages</td></tr><tr><td><b>Hiring talent</b></td><td>Paying Hindi and regional writers, road-safety educators and video creators</td></tr>' \
        '<tr><td><b>Contests and prizes</b></td><td>Prizes for the Safe Driver Challenge, Driver of the Month and the Reel contest</td></tr></tbody></table></div>' \
        '<h2>Prefer UPI, bank transfer or CSR?</h2><p>Leave your details and we will send payment instructions and, for companies, a sponsorship proposal.</p></div></div></section>' + \
        '<section class="band band-concrete"><div class="wrap narrow"><form class="formcard js-form" data-kind="Support pledge" data-success="Thank you. We will email payment details within one working day.">' + B.honey() + \
        '<h2>Pledge support</h2><div class="f2"><div class="field"><label for="pg-n">Name or company</label><input id="pg-n" name="Name" required></div><div class="field"><label for="pg-e">Email</label><input id="pg-e" type="email" name="Email" required></div>' \
        '<div class="field"><label for="pg-t">How you would like to support</label><select id="pg-t" name="Support type">' + B.opts(["UPI", "Bank transfer", "CSR or company sponsorship", "Sponsor a contest prize", "In-kind (dashcams, helmets, vouchers)"]) + '</select></div>' \
        '<div class="field"><label for="pg-a">Amount (₹, optional)</label><input id="pg-a" type="number" name="Amount INR" min="0" step="100"></div></div>' \
        '<div class="field"><label for="pg-m">Message (optional)</label><textarea id="pg-m" name="Message"></textarea></div>' + B.consent("I agree that Driver.in may email me about this pledge.") + '<button class="btn" type="submit">Send pledge</button></form></div></section>'
    B.add("support/", "Support Driver.in", "Help keep Driver.in's mock test, road signs, tools and guides free. Give once or monthly, or pledge via UPI, bank transfer or CSR.", support)

    contests = [("Safe Driver Challenge", "Monthly", "Score 15/15 on the timed Sarathi-pattern mock test, then submit your result. Ties are decided by a 5-question bonus round by phone.", "ll-test/?mode=sarathi", "Take the test"),
                ("Driver of the Month", "Monthly", "Nominate a professional driver (yours, your company's, or a cab driver who went the extra mile). Tell us what they did. Our panel picks one story a month.", None, None),
                ("Road Safety Reel", "Quarterly", "Make a 30–60 second reel or short video on one safe-driving habit. Original work only, no real crash footage. Judged on message, creativity and accuracy.", None, None)]
    cards = "".join('<div class="panel"><span class="badge">%s</span><h3 style="margin-top:.5rem">%s</h3><p>%s</p>%s</div>' % (f, t, d, ('<a class="btn btn-sm" href="{r}%s">%s</a>' % (u, b)) if u else "") for t, f, d, u, b in contests)
    entry = ('<form class="formcard js-form" data-kind="Contest entry" data-success="Entry received. Winners are announced on this page and contacted by email.">' + B.honey() +
             '<h2>Enter or nominate</h2><div class="f2"><div class="field"><label for="c-c">Contest</label><select id="c-c" name="Contest" required>' + B.opts(["Safe Driver Challenge", "Driver of the Month (nomination)", "Road Safety Reel"]) + '</select></div>'
             '<div class="field"><label for="c-n">Your name</label><input id="c-n" name="Name" required></div><div class="field"><label for="c-e">Email</label><input id="c-e" type="email" name="Email" required></div>'
             '<div class="field"><label for="c-city">City</label><input id="c-city" name="City" required></div><div class="field"><label for="c-s">Test score or video link (if applicable)</label><input id="c-s" name="Score or link" placeholder="e.g. 15/15 or https://"></div>'
             '<div class="field"><label for="c-dn">Nominee name (Driver of the Month)</label><input id="c-dn" name="Nominee"></div></div>'
             '<div class="field"><label for="c-st">Your story or caption</label><textarea id="c-st" name="Story"></textarea></div>'
             '<label class="check"><input type="checkbox" name="Age 18 or over" value="Yes" required><span>I am 18 or over and resident in India.</span></label>' +
             B.consent("I accept the contest rules below and agree that Driver.in may publish my first name, city and entry if I win.") + '<button class="btn btn-green" type="submit">Submit entry</button></form>')
    rules = ('<div class="prose"><h2 id="rules">Official rules (summary)</h2><ol><li><b>Who can enter:</b> residents of India aged 18 or over. Employees of Driver.in and contest sponsors cannot win.</li><li><b>Free to enter:</b> no purchase or payment is needed and paying does not improve your chance.</li>'
             '<li><b>Prizes:</b> every monthly winner gets a Driver.in certificate and a feature on the site. Sponsored prizes (such as fuel vouchers, dashcams or helmets) are listed on the contest card once a sponsor confirms them, and are given only as listed. No cash alternative unless stated.</li>'
             '<li><b>Judging:</b> the Safe Driver Challenge is decided on score then bonus round; Driver of the Month and the Reel contest by a panel on the published criteria. Decisions are final.</li><li><b>Entries:</b> must be your own work, lawful, and not show dangerous driving. We may remove any entry that breaks these rules.</li>'
             '<li><b>Winners:</b> contacted by email within 14 days of the period closing; unclaimed prizes after 30 days may be re-awarded.</li><li><b>Privacy:</b> entries are handled under our <a href="{r}privacy/">privacy policy</a>. We publish only first name and city.</li></ol>'
             '<h2>Sponsor a contest</h2><p>Put your brand in front of learners and drivers who care about safety. <a href="{r}partners/">See sponsorship options</a>.</p></div>')
    body = B.page_head("Contests", "Win recognition and sponsor prizes for knowing the rules, driving well and spreading road safety.", [(None, "Contests")]) + \
        '<section class="band"><div class="wrap grid g3">' + cards + '</div></section><section class="band band-concrete"><div class="wrap split">' + entry + rules + '</div></section>'
    B.add("contests/", "Contests: Safe Driver Challenge, Driver of the Month, Road Safety Reel",
          "Enter Driver.in's monthly Safe Driver Challenge, nominate a Driver of the Month, or make a road-safety reel. Free to enter, sponsor prizes.", body)

    roles = [("Hindi content writer", "Remote, part-time", "Write and translate guides and test questions in clear Hindi."),
             ("Regional language writers", "Remote, freelance", "Marathi, Tamil, Telugu, Kannada, Bengali, Gujarati, Malayalam and Odia."),
             ("Road-safety educator", "Remote or field", "Ex-driving instructors, traffic wardens or trainers to review content and run sessions."),
             ("Short video creator", "Remote, per video", "30–90 second explainers on signs, rules and driving skills."),
             ("City partnerships lead", "Delhi NCR, Mumbai, Bengaluru", "Sign up driver agencies, driving schools and fleet partners."),
             ("Driver verification partners", "Any city, contract", "Agencies that run licence checks, references and police-verification support."),
             ("Interns", "Remote, 3 months", "Marketing, data and community roles for students.")]
    rl = "".join('<div class="panel"><h3>%s</h3><p class="muted small">%s</p><p>%s</p></div>' % (B.esc(a), B.esc(b), B.esc(c)) for a, b, c in roles)
    form = ('<form class="formcard js-form" data-kind="Job application" data-success="Application received. If your profile fits, we will email you within a week.">' + B.honey() +
            '<h2>Apply</h2><div class="f2"><div class="field"><label for="cr-n">Name</label><input id="cr-n" name="Name" required></div><div class="field"><label for="cr-e">Email</label><input id="cr-e" type="email" name="Email" required></div>'
            '<div class="field"><label for="cr-p">Phone</label><input id="cr-p" type="tel" name="Phone"></div><div class="field"><label for="cr-c">City</label><input id="cr-c" name="City" required></div>'
            '<div class="field"><label for="cr-r">Role</label><select id="cr-r" name="Role" required>' + B.opts([r[0] for r in roles]) + '</select></div><div class="field"><label for="cr-l">Languages</label><input id="cr-l" name="Languages"></div></div>'
            '<div class="field"><label for="cr-u">Portfolio, LinkedIn or sample link</label><input id="cr-u" type="url" name="Link" placeholder="https://"></div>'
            '<div class="field"><label for="cr-w">Why you?</label><textarea id="cr-w" name="Why you" required></textarea></div>' + B.consent("I agree that Driver.in may keep my application for 12 months.") + '<button class="btn btn-green" type="submit">Send application</button></form>')
    body = B.page_head("Careers at Driver.in", "Help make Indian roads safer and driving work fairer. Remote-first, paid roles and partnerships.", [(None, "Careers")]) + \
        '<section class="band"><div class="wrap grid g3">' + rl + '</div></section><section class="band band-concrete"><div class="wrap narrow">' + form + '</div></section>'
    B.add("careers/", "Careers at Driver.in", "Open roles at Driver.in: Hindi and regional writers, road-safety educators, video creators, city partnerships and interns.", body)

    packs = [("Sponsored tool", "Your brand on one calculator page (e.g. EMI, trip cost)", "Driving schools, lenders, insurers"),
             ("Contest title sponsor", "Prize partner for the Safe Driver Challenge, with credit on every entry page", "Helmet, dashcam, tyre and fuel brands"),
             ("City partner", "Receive qualified hire-a-driver or driving-school requests in your city", "Driver agencies, driving schools"),
             ("Newsletter feature", "One placement in Driver.in weekly", "Any driver or car-owner brand")]
    pk = "".join('<div class="price"><h3>%s</h3><p>%s</p><p class="small muted">Best for: %s</p></div>' % (B.esc(a), B.esc(b), B.esc(c)) for a, b, c in packs)
    form = ('<form class="formcard js-form" data-kind="Partnership or advertising enquiry" data-success="Thanks. We will send a proposal within two working days.">' + B.honey() +
            '<h2>Partnership enquiry</h2><div class="f2"><div class="field"><label for="pt-c">Company</label><input id="pt-c" name="Company" required></div><div class="field"><label for="pt-n">Your name</label><input id="pt-n" name="Name" required></div>'
            '<div class="field"><label for="pt-e">Work email</label><input id="pt-e" type="email" name="Email" required></div><div class="field"><label for="pt-p">Phone</label><input id="pt-p" type="tel" name="Phone"></div>'
            '<div class="field"><label for="pt-t">Interested in</label><select id="pt-t" name="Interest">' + B.opts(["City partner (leads)", "Sponsored tool", "Contest sponsorship", "Newsletter", "Content partnership", "Buying or investing in Driver.in", "Other"]) + '</select></div>'
            '<div class="field"><label for="pt-b">Monthly budget</label><select id="pt-b" name="Budget">' + B.opts(["Not sure yet", "Under ₹25,000", "₹25,000–1 lakh", "₹1–5 lakh", "Above ₹5 lakh"]) + '</select></div></div>'
            '<div class="field"><label for="pt-m">Message</label><textarea id="pt-m" name="Message"></textarea></div>' + B.consent("I agree that Driver.in may contact me about this enquiry.") + '<button class="btn btn-green" type="submit">Send enquiry</button></form>')
    body = B.page_head("Advertise and partner with Driver.in", "Reach car owners who are hiring, drivers who are looking for work, and learners about to buy their first vehicle.", [(None, "Partners")],
                       '<div class="btn-row"><a class="btn" href="%s" target="_blank" rel="noopener">Domain, sponsorship and acquisition enquiries</a></div>' % B.CONTACT_URL) + \
        '<section class="band"><div class="wrap"><h2>Ways to work together</h2><div class="price-cards">' + pk + '</div><div class="callout" style="margin-top:1.5rem"><p>Advertising on Driver.in is always labelled. Partners never influence test answers, fines, licence guidance or rankings. See our <a href="{r}affiliate-disclosure/">advertising disclosure</a>.</p></div></div></section>' + \
        '<section class="band band-concrete"><div class="wrap narrow">' + form + '</div></section>'
    B.add("partners/", "Advertise and Partner with Driver.in", "Sponsorship, city partner leads, sponsored tools, contest sponsorship and newsletter advertising on Driver.in.", body)

    form = ('<form class="formcard js-form" data-kind="Contact message" data-success="Message received. We reply within one working day.">' + B.honey() +
            '<div class="f2"><div class="field"><label for="ct-n">Name</label><input id="ct-n" name="Name" required autocomplete="name"></div><div class="field"><label for="ct-e">Email</label><input id="ct-e" type="email" name="Email" required autocomplete="email"></div>'
            '<div class="field"><label for="ct-p">Phone (optional)</label><input id="ct-p" type="tel" name="Phone"></div><div class="field"><label for="ct-t">Topic</label><select id="ct-t" name="Topic">' +
            B.opts(["General question", "My driver request", "My driver registration", "Advertising or partnership", "Media", "Report an error", "Report a scam using our name", "Privacy request", "Other"]) + '</select></div></div>'
            '<div class="field"><label for="ct-m">Message</label><textarea id="ct-m" name="Message" required></textarea></div>' + B.consent("I agree that Driver.in may use these details to reply to me.") + '<button class="btn btn-green" type="submit">Send message</button></form>')
    body = B.page_head("Contact Driver.in", "Questions, corrections, partnerships or privacy requests. We read every message.", [(None, "Contact")]) + \
        '<section class="band"><div class="wrap article-layout"><div>' + form + '</div><aside class="aside-stick"><div class="panel"><h3>Quicker routes</h3><p><a href="{r}hire/">Request a driver</a><br><a href="{r}drive/">Register as a driver</a><br><a href="{r}partners/">Advertise or partner</a></p></div>' \
        '<div class="panel"><h3>Interested in this website or domain?</h3><p>For acquisition, sponsorship, advertising or partnership of Driver.in, <a href="' + B.CONTACT_URL + '" target="_blank" rel="noopener">contact the owner here</a>.</p></div>' \
        '<div class="panel"><h3>Not for emergencies</h3><p>For a road emergency call <b>112</b>. For licence or challan problems, use the official Parivahan grievance system.</p></div></aside></div></section>'
    B.add("contact/", "Contact Driver.in", "Contact Driver.in about driver requests, registrations, partnerships, corrections or privacy.", body)


# =====================================================================================  LEGAL + about
def legal():
    def simple(path, title, desc, html_body, **kw):
        B.add(path, title, desc, B.page_head(title, desc, [(None, title)]) + '<section class="band"><div class="wrap prose">%s</div></section>' % html_body, **kw)

    upd = B.TODAY.strftime("%d %B %Y")
    simple("about/", "About Driver.in", "Who we are, what Driver.in does and how it is funded.",
           "<p>Driver.in brings together three groups who all search for the same word: people who need a driver, people who drive for a living, and people learning to drive. It started from a simple observation: each of these groups is served today by a different single-purpose app or website, and none of them helps the others.</p>"
           "<h2>What we do</h2><ul><li><b>Match:</b> households and businesses tell us what driver they need; registered drivers and partner agencies in that city respond.</li><li><b>Teach:</b> a learner's licence mock test, every standard road sign, licence and fines guides, all free.</li><li><b>Equip:</b> calculators for salaries, trip costs, EVs and licence dates, using Indian numbers.</li></ul>"
           "<h2>How we are funded</h2><p>Advertising (Google AdSense), clearly labelled partner placements, fees from partner agencies when they place a driver, sponsorships and voluntary support from readers. Money never decides what our guides say. Read our <a href=\"../editorial-policy/\">editorial policy</a>.</p>"
           "<h2>What we are not</h2><p>Driver.in is not a government website, does not issue licences or collect challans, and does not employ drivers. We link to the official Parivahan and Sarathi portals for anything official.</p>"
           "<p><a class=\"btn\" href=\"../contact/\">Contact us</a></p>")
    simple("privacy/", "Privacy policy", "How Driver.in collects, uses and protects personal data, including advertising cookies.",
           "<p class=\"meta-line\">Last updated " + upd + ".</p><p>This policy explains what personal data Driver.in collects and why. It is written to meet India's Digital Personal Data Protection Act, 2023 and Google's publisher policies.</p>"
           "<h2>What we collect</h2><ul><li><b>Forms you submit:</b> name, phone, email, city and the details you type (for example the driver you need or your licence class). Forms are delivered to our inbox by FormSubmit, a form-handling service.</li><li>Since December 2026, form messages first go to our own form service, which runs on Cloudflare and keeps a copy of each message so none is lost; FormSubmit is used only as a backup if that service is unavailable.</li>"
           "<li><b>On your device only:</b> your mock-test progress, theme and cookie choice are stored in your browser's local storage and never sent to us.</li><li><b>Advertising and analytics:</b> Google and its partners use cookies to show and measure ads (see below).</li></ul>"
           "<h2>Why we use it</h2><p>To answer your request, match you with drivers, employers, driving schools or partner agencies you asked us to contact, send newsletters you subscribed to, and keep the site secure. Your consent, given when you tick the box on a form, is the legal basis. You can withdraw it at any time.</p>"
           "<h2>Who we share it with</h2><p>Only the verified drivers, agencies, schools or partners relevant to your request, and service providers that help us run the site (form delivery, email). We never sell your data and never publish your phone number.</p>"
           "<h2>Google advertising</h2><p>Third-party vendors, including Google, use cookies to serve ads based on your prior visits to this and other websites. Google's use of advertising cookies enables it and its partners to serve ads based on your visits. You can opt out of personalised advertising in <a href=\"https://adssettings.google.com/\" target=\"_blank\" rel=\"noopener\">Google Ads Settings</a> or at <a href=\"https://www.aboutads.info/\" target=\"_blank\" rel=\"noopener\">aboutads.info</a>. Choosing \"Essential only\" in our cookie banner requests non-personalised ads. See <a href=\"https://policies.google.com/technologies/partner-sites\" target=\"_blank\" rel=\"noopener\">how Google uses data from partner sites</a>.</p>"
           "<h2>How long we keep it</h2><p>Requests and registrations: up to 12 months after your last contact. Job applications: 12 months. Newsletter: until you unsubscribe.</p>"
           "<h2>Your rights</h2><p>You can ask to see, correct or delete your data, or withdraw consent, using the <a href=\"../contact/\">contact form</a> (topic: Privacy request). We reply within 30 days.</p>"
           "<h2>Children</h2><p>Our forms are for adults. The mock test can be used by learners of any age without sharing personal data.</p>")
    simple("cookies/", "Cookie policy", "Which cookies and browser storage Driver.in uses and how to control them.",
           "<p class=\"meta-line\">Last updated " + upd + ".</p><h2>Essential storage</h2><p>We store your cookie choice, theme, language and mock-test progress in your browser's local storage. This stays on your device.</p>"
           "<h2>Advertising cookies</h2><p>Google AdSense sets cookies to show ads, limit how often you see them, and measure performance. If you choose \"Essential only\", we request non-personalised ads, which still use cookies for frequency capping and fraud prevention.</p>"
           "<h2>Fonts and videos</h2><p>Fonts load from Google Fonts. YouTube videos load from youtube-nocookie.com only when you press play.</p>"
           "<h2>Change your choice</h2><p><a href=\"#\" data-cookie-settings>Open cookie settings</a>, or clear this site's data in your browser.</p>")
    simple("terms/", "Terms of use", "The terms for using Driver.in, its tools, tests and matching service.",
           "<p class=\"meta-line\">Last updated " + upd + ".</p><ol><li><b>The service.</b> Driver.in provides information, free tools, practice tests and a request-matching service between people who need drivers, drivers, and partner agencies or schools.</li>"
           "<li><b>No employment relationship.</b> Driver.in does not employ drivers and is not party to any agreement between you and a driver, agency or school. You are responsible for checking a driver's licence, identity, references and police verification before hiring.</li>"
           "<li><b>Information only.</b> Guides, fines, fees and test questions are general information and may change. They are not legal advice. Official requirements are those published by the Ministry of Road Transport & Highways, your state transport department and the Parivahan portals.</li>"
           "<li><b>Your submissions.</b> You confirm that information you submit is true and that you have the right to share it. Do not submit someone else's details without their permission.</li>"
           "<li><b>Acceptable use.</b> Do not misuse forms, scrape the site at scale, post fake jobs, or use Driver.in's name to ask anyone for money.</li>"
           "<li><b>Liability.</b> To the extent the law allows, Driver.in is not liable for losses arising from use of the site or from any engagement with a driver, agency or school found through it.</li>"
           "<li><b>Changes.</b> We may update these terms; the date above shows the latest version. Indian law applies.</li></ol>")
    simple("disclaimer/", "Disclaimer", "Driver.in is an independent website and is not affiliated with any government body or company named on it.",
           "<div class=\"callout warn\"><p><b>Driver.in is not a government website.</b> It is not affiliated with, endorsed by or connected to the Ministry of Road Transport & Highways, Parivahan Sewa, Sarathi, Vahan, any Regional Transport Office, state transport department, police department, or any company named on this site.</p></div>"
           "<p>We do not issue learner's or driving licences, conduct tests, register vehicles, or collect challans or fees. Apply and pay only on official .gov.in portals. Our mock-test questions are original practice questions, not official exam questions.</p>"
           "<p>Fines, fees, prices and salary figures are summarised from the sources cited on each page, may vary by state, and can change without notice. Salary ranges marked \"Driver.in estimate\" come from our own model. Check figures with the relevant authority or employer before relying on them.</p>")
    simple("trademark/", "Trademark and copyright disclosure", "How Driver.in uses third-party names and its own content.",
           "<h2>Third-party names</h2><p>Names such as Uber, Rapido, Porter, DriveU, BlackBuck, Vahak, apna, WorkIndia, Indeed, Maruti Suzuki, Google, YouTube, PayPal, DigiLocker, Parivahan and Sarathi are trademarks or names of their respective owners. They appear on Driver.in only to identify those services and to report what they publicly state (nominative fair use). Their mention does not imply any affiliation, sponsorship or endorsement.</p>"
           "<h2>The Driver.in name</h2><p>\"Driver.in\" is used as a domain name and a descriptive brand for this website. No claim is made to exclusive rights over the generic word \"driver\". Driver.in is not connected with any company or product that uses \"driver\" in its name.</p>"
           "<h2>Road signs</h2><p>Road signs follow public standard shapes and colours (IRC:67). Every sign illustration on this site is an original vector drawing made by Driver.in.</p>"
           "<h2>Our content</h2><p>Text, test questions, tools, code and illustrations on Driver.in are © Driver.in unless stated otherwise. You may quote short extracts with a link back. Do not republish whole pages or the question bank without written permission.</p>"
           "<h2>Data and quotations</h2><p>Statistics are cited to their sources (for example MoRTH's Road Accidents in India 2023). Government data is used under its open terms. News headlines link to the original publishers; we do not republish their articles.</p>"
           "<h2>Videos</h2><p>Embedded videos belong to their creators and are shown through YouTube's embedded player under YouTube's terms.</p>"
           "<h2>Report a concern</h2><p>If you believe content on Driver.in infringes your rights, <a href=\"../contact/\">contact us</a> and we will review it promptly.</p>")
    simple("editorial-policy/", "Editorial policy", "How Driver.in researches, writes, reviews and corrects its content.",
           "<ul><li><b>Sources first.</b> Rules, fees and fines are checked against the Motor Vehicles Act, the Central Motor Vehicles Rules, MoRTH publications and official portals. Each guide lists its sources.</li><li><b>Dated.</b> Every guide shows when it was last reviewed. Prices and statistics show the date they refer to.</li>"
           "<li><b>Estimates labelled.</b> Where we model numbers (such as driver salaries), we say so and explain the method.</li><li><b>Independent of advertisers.</b> Advertisers and partners never see or change content before publication and cannot buy answers, rankings or reviews.</li>"
           "<li><b>Corrections.</b> Found a mistake? <a href=\"../contact/\">Report it</a>. We fix confirmed errors within two working days and note significant changes.</li></ul>")
    simple("affiliate-disclosure/", "Advertising and partner disclosure", "How Driver.in makes money and how paid placements are labelled.",
           "<p>Driver.in earns money from Google AdSense ads, labelled sponsor placements, fees from partner agencies and schools when they serve a request you sent, and voluntary support. Ads are placed by Google and are not endorsements. Sponsored items are always marked as sponsored. Partners never influence test answers, legal information, fines or our guides.</p>")
    simple("accessibility/", "Accessibility", "Driver.in's accessibility commitment and how to report a barrier.",
           "<p>We aim to meet WCAG 2.1 AA. The site works with keyboards and screen readers, uses high-contrast colours, respects reduced-motion settings, offers a dark theme, and provides the mock test in English and Hindi. Videos load only on request and road signs carry text descriptions.</p><p>Found a barrier? <a href=\"../contact/\">Tell us</a> and we will fix it.</p>")
    simple("thank-you/", "Thank you", "Your message has been received.", "<p>Thanks. We have received your message and will reply within one working day.</p><p><a class=\"btn\" href=\"../\">Back to home</a></p>", noindex=True, noads=True)
    # HTML sitemap
    links = sorted([p for p in B.PAGES if not p["opts"].get("noindex")], key=lambda p: p["path"])
    lis = "".join('<li><a href="{r}%s">%s</a></li>' % (p["path"], B.esc(p["title"])) for p in links)
    B.add("sitemap/", "Sitemap", "Every page on Driver.in.", B.page_head("Sitemap", "Every page on Driver.in.", [(None, "Sitemap")]) + '<section class="band"><div class="wrap"><ul style="columns:2;column-gap:2rem">%s<li><a href="{r}sitemap/">Sitemap</a></li></ul></div></section>' % lis)
    B.add("404.html", "Page not found", "This page does not exist.",
          '<section class="page-head"><div class="wrap"><h1>Wrong turn</h1><p>This page does not exist or has moved. Try one of these instead.</p></div></section>'
          '<section class="band"><div class="wrap">' + B.rows([("", "ahead-only", "Home", "Start again"), ("hire/", "parking", "Hire a driver", "Request a driver in your city"), ("ll-test/", "school-ahead", "LL mock test", "Practise for the learner's licence"), ("road-signs/", "give-way", "Road signs", "All signs with meanings")]) + '</div></section>',
          noindex=True, noads=True)
