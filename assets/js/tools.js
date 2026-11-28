/* Driver.in — calculators and planners (run entirely in the browser) */
(function () {
  "use strict";
  var DI = window.DI = window.DI || {};
  function inr(n) { if (DI.inr) return DI.inr(n); return "₹" + Math.round(n).toLocaleString("en-IN"); }
  function num(n, d) { return isFinite(n) ? Number(n).toLocaleString("en-IN", { maximumFractionDigits: d == null ? 1 : d }) : "—"; }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }

  /* ---------- driver salary model (Driver.in estimate) ----------
     Anchors: Delhi household drivers ~₹17–18k/month and ₹22–25k for automatic/luxury/expat duty
     (Helpers Near Me); Lucknow ₹11.5–15k for experienced drivers (WorkIndia); Indeed India average
     ₹15,299/month for "Driver" (Jan 2026). Base = 10 hours a day, 6 days a week. */
  var TIER = {
    "Delhi": 1, "Mumbai": 1, "Bengaluru": 1, "Gurugram": 1, "Noida": 1,
    "Hyderabad": 2, "Chennai": 2, "Pune": 2, "Kolkata": 2, "Ahmedabad": 2,
    "Jaipur": 3, "Lucknow": 3, "Chandigarh": 3, "Indore": 3, "Kochi": 3, "Bhubaneswar": 3, "Patna": 3, "Thiruvananthapuram": 3
  };
  var BASE = { 1: 18000, 2: 16000, 3: 13500, 4: 12000 };
  window.DI_SALARY = {
    tier: function (city) { return TIER[city] || 4; },
    estimate: function (o) {
      var mid = BASE[TIER[o.city] || 4];
      var h = Math.max(4, Math.min(16, +o.hours || 10));
      if (h > 10) mid *= 1 + 0.06 * (h - 10); else if (h < 10) mid *= 1 - 0.05 * (10 - h);
      if (+o.days >= 7) mid *= 1.12; else if (+o.days <= 5) mid *= 0.9;
      if (/automatic/i.test(o.car)) mid *= 1.05;
      if (/SUV|7-seater/i.test(o.car)) mid *= 1.05;
      if (/luxury/i.test(o.car)) mid *= 1.28;
      if (o.night) mid *= 1.1;
      if (o.stay) mid *= 0.9;
      mid = Math.round(mid / 250) * 250;
      return { mid: mid, low: Math.round(mid * 0.88 / 250) * 250, high: Math.round(mid * 1.15 / 250) * 250, ot: Math.round(mid / (26 * h) * 1.25 / 5) * 5 };
    }
  };

  var FUEL = window.DI_FUEL || { cities: {} };

  function val(f, n) { var el = f.querySelector('[name="' + n + '"]'); if (!el) return ""; if (el.type === "checkbox") return el.checked; return el.value; }
  function nv(f, n) { var v = parseFloat(val(f, n)); return isFinite(v) ? v : 0; }
  function addDays(d, n) { var x = new Date(d.getTime()); x.setDate(x.getDate() + n); return x; }
  function addMonths(d, n) { var x = new Date(d.getTime()); x.setMonth(x.getMonth() + n); return x; }
  function addYears(d, n) { var x = new Date(d.getTime()); x.setFullYear(x.getFullYear() + n); return x; }
  function fmt(d) { return d ? d.toLocaleDateString("en-IN", { day: "numeric", month: "long", year: "numeric" }) : "—"; }
  function dl(rows) { return "<dl>" + rows.map(function (r) { return "<dt>" + r[0] + "</dt><dd>" + r[1] + "</dd>"; }).join("") + "</dl>"; }
  function bars(items) {
    var max = Math.max.apply(null, items.map(function (i) { return i.v; })) || 1;
    var min = Math.min.apply(null, items.map(function (i) { return i.v; }));
    return '<div class="bars">' + items.map(function (i) {
      return '<div class="bar' + (i.v === min ? " best" : "") + '"><span>' + esc(i.k) + '</span><span class="t"><i style="width:' + Math.max(3, 100 * i.v / max) + '%"></i></span><b>' + inr(i.v) + "</b></div>";
    }).join("") + "</div>";
  }

  var TOOLS = {
    trip: function (f) {
      var d = nv(f, "distance") * (val(f, "round") ? 2 : 1), mil = nv(f, "mileage"), price = nv(f, "price");
      var fuelUsed = mil ? d / mil : 0, fuelCost = fuelUsed * price;
      var tolls = nv(f, "tolls") * (val(f, "round") ? 2 : 1), parking = nv(f, "parking"), drv = nv(f, "driverDays") * nv(f, "driverRate");
      var total = fuelCost + tolls + parking + drv, ppl = Math.max(1, nv(f, "people"));
      var unit = { petrol: "litres", diesel: "litres", cng: "kg", ev: "kWh" }[val(f, "fuel")] || "litres";
      return '<p class="muted" style="margin:0">Estimated trip cost</p><p class="big">' + inr(total) + '</p><p style="margin:.3rem 0 0">' + inr(total / ppl) + " per person for " + ppl + (ppl > 1 ? " people" : " person") + "</p>" +
        dl([["Distance", num(d, 0) + " km"], ["Fuel used", num(fuelUsed, 1) + " " + unit], ["Fuel cost", inr(fuelCost)], ["Tolls", inr(tolls)], ["Parking", inr(parking)], ["Driver charges", inr(drv)], ["Cost per km", inr(d ? total / d : 0)]]);
    },
    salary: function (f) {
      var r = window.DI_SALARY.estimate({ city: val(f, "city"), hours: nv(f, "hours"), days: nv(f, "days"), car: val(f, "car"), night: val(f, "night"), stay: val(f, "stay") });
      var allowance = nv(f, "outstation");
      return '<p class="muted" style="margin:0">Fair monthly salary</p><p class="big">' + inr(r.low) + " – " + inr(r.high) + "</p>" +
        dl([["Typical offer", inr(r.mid)], ["Overtime (per extra hour)", inr(r.ot)], ["Outstation allowance (per night)", allowance ? inr(allowance) : "Agree in advance"], ["Annual cost (incl. one month bonus)", inr(r.mid * 13)]]) +
        '<p class="small muted" style="margin:.8rem 0 0">Driver.in estimate based on published salary data for ' + esc(val(f, "city") || "your city") + '. Experience, references and language skills move pay up or down.</p>';
    },
    compare: function (f) {
      var km = nv(f, "km"), days = Math.max(1, nv(f, "days")), fuel = nv(f, "price") / Math.max(1, nv(f, "mileage")) * km;
      var parking = nv(f, "parking"), driver = nv(f, "salary"), cab = km * nv(f, "cabRate");
      var self = fuel + parking + nv(f, "hoursDriving") * days * nv(f, "timeValue");
      var hire = fuel + parking + driver;
      return '<p class="muted" style="margin:0">Monthly cost of each option</p>' + bars([{ k: "Drive yourself", v: self }, { k: "Own car + driver", v: hire }, { k: "App cabs", v: cab }]) +
        '<p class="small muted" style="margin:.8rem 0 0">"Drive yourself" counts your time at the hourly value you entered. Fuel, parking and maintenance-free comparison; add your own insurance and service costs to both car options.</p>';
    },
    ev: function (f) {
      var km = nv(f, "km"), yrs = Math.max(1, nv(f, "years"));
      var p = km / Math.max(1, nv(f, "pMileage")) * nv(f, "pPrice");
      var c = km / Math.max(1, nv(f, "cMileage")) * nv(f, "cPrice");
      var e = km / Math.max(1, nv(f, "eEff")) * nv(f, "eTariff");
      var premium = nv(f, "evPremium"), save = (p - e) * 12;
      var be = save > 0 ? premium / save : Infinity;
      return '<p class="muted" style="margin:0">Running cost per month</p>' + bars([{ k: "Petrol", v: p }, { k: "CNG", v: c }, { k: "Electric", v: e }]) +
        dl([["Over " + yrs + " years: petrol", inr(p * 12 * yrs)], ["Over " + yrs + " years: CNG", inr(c * 12 * yrs)], ["Over " + yrs + " years: electric", inr(e * 12 * yrs)], ["EV price premium paid back in", isFinite(be) ? num(be, 1) + " years" : "Not at this mileage"]]);
    },
    emi: function (f) {
      var P = nv(f, "amount"), r = nv(f, "rate") / 1200, n = Math.round(nv(f, "years") * 12);
      var emi = r ? P * r * Math.pow(1 + r, n) / (Math.pow(1 + r, n) - 1) : P / Math.max(1, n);
      return '<p class="muted" style="margin:0">Monthly EMI</p><p class="big">' + inr(emi) + "</p>" + dl([["Loan amount", inr(P)], ["Total interest", inr(emi * n - P)], ["Total repayment", inr(emi * n)], ["Tenure", n + " months"]]);
    },
    eligibility: function (f) {
      var dob = val(f, "dob") ? new Date(val(f, "dob")) : null, cls = val(f, "class");
      var MIN = { "mcwog50": 16, "mcwg": 18, "lmv": 18, "transport": 20 };
      var NAME = { "mcwog50": "Gearless two-wheeler up to 50 cc", "mcwg": "Motorcycle or scooter (with or without gear)", "lmv": "Car / jeep (LMV, non-transport)", "transport": "Transport vehicle (taxi, goods, bus, truck)" };
      if (!dob || isNaN(dob)) return '<p>Enter your date of birth.</p>';
      var when = addYears(dob, MIN[cls]), now = new Date(), ok = now >= when;
      var docs = ["Proof of age (birth certificate, school certificate, passport, Aadhaar or PAN)", "Proof of address (Aadhaar, passport, utility bill under 3 months old, rent agreement)", "Passport-size photo and signature (uploaded on Sarathi)"];
      if (cls === "mcwog50") docs.push("Written consent of parent or guardian");
      if (cls === "transport") docs.push("Form 1A medical certificate", "Usually a valid LMV licence first; training certificate from a driving school as required by your state");
      return '<p class="big" style="font-size:var(--step-2)">' + (ok ? "Eligible now" : "Eligible from " + fmt(when)) + "</p><p>" + esc(NAME[cls]) + ": minimum age " + MIN[cls] + ".</p><h4>Documents to keep ready</h4><ul>" + docs.map(function (d) { return "<li>" + esc(d) + "</li>"; }).join("") + "</ul>" +
        (ok ? '<p class="small">Next: apply for a learner\'s licence on the Sarathi portal and practise with the <a href="../../ll-test/">mock test</a>.</p>' : "");
    },
    validity: function (f) {
      var dob = new Date(val(f, "dob")), iss = new Date(val(f, "issued")), type = val(f, "type");
      if (isNaN(dob) || isNaN(iss)) return "<p>Enter both dates.</p>";
      var age = (iss - dob) / (365.25 * 864e5), exp, rule;
      if (type === "transport") { exp = addYears(iss, 5); rule = "Transport licences are valid for 5 years."; }
      else if (type === "hazardous") { exp = addYears(iss, 3); rule = "Licences to drive vehicles carrying hazardous goods are valid for 3 years."; }
      else if (age < 30) { exp = addYears(dob, 40); rule = "Issued before age 30: valid until your 40th birthday."; }
      else if (age < 50) { exp = addYears(iss, 10); rule = "Issued between 30 and 50: valid for 10 years."; }
      else if (age < 55) { exp = addYears(dob, 60); rule = "Issued between 50 and 55: valid until your 60th birthday."; }
      else { exp = addYears(iss, 5); rule = "Issued after 55: valid for 5 years."; }
      var renew = addYears(exp, -1), left = Math.round((exp - new Date()) / 864e5);
      return '<p class="muted" style="margin:0">Your licence is valid until</p><p class="big" style="font-size:var(--step-2)">' + fmt(exp) + "</p><p>" + esc(rule) + "</p>" +
        dl([["You can apply for renewal from", fmt(renew)], ["Days left", left >= 0 ? num(left, 0) : "Expired " + num(-left, 0) + " days ago"]]) +
        '<p class="small muted" style="margin:.8rem 0 0">Non-transport licence rules as summarised from the Central Motor Vehicles Rules. If you apply more than a year after expiry you may have to pass the driving test again.</p>';
    },
    journey: function (f) {
      var ll = new Date(val(f, "llDate"));
      if (isNaN(ll)) return "<p>Enter the date your learner's licence was issued.</p>";
      var earliest = addDays(ll, 30), expiry = addDays(addMonths(ll, 6), -1), book = addDays(earliest, -7), today = new Date();
      var status = today < earliest ? "Practise now. Your test window opens on " + fmt(earliest) + "." : today <= expiry ? "Your test window is open. Book a slot now." : "Your learner's licence has expired. Apply for a new one.";
      return '<p class="big" style="font-size:var(--step-2)">' + esc(status) + "</p>" +
        dl([["Learner's licence issued", fmt(ll)], ["Start looking for test slots", fmt(book)], ["Earliest driving test date", fmt(earliest)], ["Learner's licence expires", fmt(expiry)], ["If you fail, retest after", "7 days"]]);
    },
    stopping: function (f) {
      var v = nv(f, "speed"), rt = nv(f, "reaction") || 1.5, mu = parseFloat(val(f, "surface")) || 0.7;
      function calc(s) { var ms = s / 3.6; return { r: ms * rt, b: ms * ms / (2 * mu * 9.81) }; }
      var a = calc(v), b = calc(v + 10);
      return '<p class="muted" style="margin:0">Total stopping distance</p><p class="big">' + num(a.r + a.b, 0) + " m</p>" +
        dl([["Thinking distance", num(a.r, 1) + " m"], ["Braking distance", num(a.b, 1) + " m"], ["At " + (v + 10) + " km/h it becomes", num(b.r + b.b, 0) + " m"], ["Roughly this many car lengths", num((a.r + a.b) / 4.2, 0)]]) +
        '<p class="small muted" style="margin:.8rem 0 0">Physics estimate for a car with good tyres and brakes. Real distances are longer with worn tyres, heavy loads or downhill roads.</p>';
    },
    fatigue: function (f) {
      var d = nv(f, "distance"), sp = Math.max(10, nv(f, "speed")), every = Math.max(1, nv(f, "every") || 2), brk = nv(f, "breakMin") || 15;
      var drive = d / sp, breaks = Math.max(0, Math.ceil(drive / every) - 1), total = drive + breaks * brk / 60;
      var st = val(f, "start") || "06:00", p = st.split(":"), s = new Date(); s.setHours(+p[0], +p[1], 0, 0);
      var eta = new Date(s.getTime() + total * 3600e3);
      var warn = drive > 8 ? '<div class="callout warn"><p>That is more than 8 hours at the wheel. Split the trip, share the driving, or stay overnight. Transport workers are limited to 8 hours a day under the Motor Transport Workers Act.</p></div>' : "";
      var night = (eta.getHours() >= 0 && eta.getHours() < 6) || (s.getHours() < 5) ? '<div class="callout tip"><p>Part of this drive falls between midnight and 6 am, when drowsiness peaks. Plan a longer rest before it.</p></div>' : "";
      return '<p class="muted" style="margin:0">Arrival estimate</p><p class="big" style="font-size:var(--step-2)">' + eta.toLocaleTimeString("en-IN", { hour: "2-digit", minute: "2-digit" }) + (eta.getDate() !== s.getDate() ? " (next day)" : "") + "</p>" +
        dl([["Time at the wheel", num(drive, 1) + " hours"], ["Breaks", breaks + " × " + brk + " min"], ["Total journey", num(total, 1) + " hours"]]) + warn + night;
    },
    agreement: function (f) {
      var g = function (n, d) { return esc(val(f, n) || d); };
      var html = '<div class="prose" id="agreement-text"><h2 style="margin-top:0">Employment agreement for a personal driver</h2>' +
        "<p>This agreement is made on " + g("startDate", "[date]") + " between <b>" + g("employer", "[Employer name]") + "</b> (the Employer), residing at " + g("address", "[address]") + ", and <b>" + g("driver", "[Driver name]") + "</b> (the Driver), holding driving licence number " + g("licence", "[DL number]") + ".</p>" +
        "<ol><li><b>Duties.</b> The Driver will drive and look after the Employer's vehicle(s): " + g("vehicles", "[vehicle make/model and registration]") + ". Duties include safe driving, basic cleaning, checking fuel, tyre pressure and documents, and informing the Employer of any defect.</li>" +
        "<li><b>Working hours.</b> " + g("hours", "10") + " hours a day, " + g("days", "6") + " days a week, with " + g("weeklyOff", "Sunday") + " as the weekly off. Work beyond these hours is paid at " + inr(nv(f, "ot") || 0) + " per hour or as agreed in writing.</li>" +
        "<li><b>Salary.</b> " + inr(nv(f, "salary")) + " per month, paid by the " + g("payDay", "5th") + " of each month by bank transfer or UPI. Outstation trips include an allowance of " + inr(nv(f, "allowance") || 0) + " per night plus food and stay, or stay arranged by the Employer.</li>" +
        "<li><b>Leave.</b> " + g("leave", "12") + " days of paid leave a year in addition to weekly offs, to be requested in advance except in emergencies.</li>" +
        "<li><b>Safety and conduct.</b> The Driver will follow the Motor Vehicles Act and traffic rules, will not drive under the influence of alcohol or drugs, will not use a hand-held phone while driving, and will keep the vehicle's documents current. Traffic fines caused by the Driver's own violations are the Driver's responsibility unless agreed otherwise.</li>" +
        "<li><b>Verification.</b> The Driver consents to police verification and has shared copies of identity proof, driving licence and two references.</li>" +
        "<li><b>Trial and notice.</b> The first " + g("trial", "15") + " days are a trial period. After that, either party may end this agreement with " + g("notice", "15") + " days' notice or salary in lieu of notice.</li>" +
        "<li><b>Confidentiality.</b> The Driver will keep the Employer's personal and family information private.</li></ol>" +
        '<p style="margin-top:2.5rem">Employer signature: ____________________ &nbsp;&nbsp; Driver signature: ____________________</p><p class="small muted">Template from Driver.in for general use. It is not legal advice; adapt it to your state\'s rules and have it reviewed if needed.</p></div>' +
        '<div class="btn-row no-print" style="margin-top:1rem"><button type="button" class="btn" onclick="window.print()">Print or save as PDF</button><button type="button" class="btn btn-ghost" data-copy-agreement>Copy text</button></div>';
      return html;
    },
    fines: function (f) {
      var lo = 0, hi = 0, n = 0;
      f.querySelectorAll("input[type=checkbox]:checked").forEach(function (c) { lo += +c.getAttribute("data-min"); hi += +c.getAttribute("data-max"); n++; });
      if (!n) return '<p class="muted" style="margin:0">Tick one or more offences to see the total.</p>';
      return '<p class="muted" style="margin:0">Fine for ' + n + (n > 1 ? " offences" : " offence") + ' (first offence, central amounts)</p><p class="big">' + (lo === hi ? inr(lo) : inr(lo) + " – " + inr(hi)) + '</p><p class="small muted" style="margin:0">States may compound some offences at different amounts. Courts decide imprisonment. Check and pay only on the official e-challan portal.</p>';
    }
  };

  function run(f) {
    var k = f.getAttribute("data-tool"), out = document.querySelector('[data-out="' + k + '"]');
    if (!TOOLS[k] || !out) return;
    try { out.innerHTML = TOOLS[k](f); } catch (e) { out.innerHTML = "<p>Check the values you entered.</p>"; }
  }
  document.querySelectorAll("form[data-tool]").forEach(function (f) {
    f.addEventListener("input", function () { run(f); });
    f.addEventListener("change", function () { run(f); });
    f.addEventListener("submit", function (e) { e.preventDefault(); run(f); var o = document.querySelector('[data-out="' + f.getAttribute("data-tool") + '"]'); if (o && window.innerWidth < 900) o.scrollIntoView({ behavior: "smooth", block: "start" }); });
    // city → fuel price prefill
    var city = f.querySelector('[name="fuelCity"]'), fuel = f.querySelector('[name="fuel"]'), price = f.querySelector('[name="price"]');
    function pre() {
      if (!city || !price) return;
      var c = FUEL.cities[city.value], ft = fuel ? fuel.value : "petrol";
      if (c && (ft === "petrol" || ft === "diesel") && c[ft]) price.value = c[ft];
      if (ft === "cng" && !c) price.value = price.value || 80;
    }
    if (city) { city.addEventListener("change", function () { pre(); run(f); }); }
    if (fuel) fuel.addEventListener("change", function () {
      var defaults = { cng: [80, 22], ev: [8, 7] }, mil = f.querySelector('[name="mileage"]');
      if (defaults[fuel.value]) { price.value = defaults[fuel.value][0]; if (mil) mil.value = defaults[fuel.value][1]; }
      else { pre(); if (mil && +mil.value > 30) mil.value = 15; }
      run(f);
    });
    pre(); run(f);
  });
  document.addEventListener("click", function (e) {
    if (e.target.closest("[data-copy-agreement]")) { var t = document.getElementById("agreement-text"); if (t && DI.copy) DI.copy(t.innerText); }
  });
})();
