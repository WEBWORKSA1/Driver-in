/* Driver.in — core site script (no dependencies) */
(function () {
  "use strict";
  var C = window.DI_CONFIG || {};
  var DI = (window.DI = window.DI || {});
  var doc = document;
  doc.documentElement.classList.remove("no-js");

  /* ---------- helpers ---------- */
  DI.$ = function (s, r) { return (r || doc).querySelector(s); };
  DI.$$ = function (s, r) { return Array.prototype.slice.call((r || doc).querySelectorAll(s)); };
  DI.store = {
    get: function (k, d) { try { var v = localStorage.getItem("di_" + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem("di_" + k, JSON.stringify(v)); } catch (e) {} }
  };
  DI.inr = function (n, dec) {
    if (!isFinite(n)) return "—";
    try { return new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR", maximumFractionDigits: dec == null ? 0 : dec }).format(n); }
    catch (e) { return "₹" + Math.round(n); }
  };
  DI.num = function (n, dec) { try { return new Intl.NumberFormat("en-IN", { maximumFractionDigits: dec == null ? 0 : dec }).format(n); } catch (e) { return String(n); } };
  DI.esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); };
  DI.param = function (k) { try { return new URLSearchParams(location.search).get(k); } catch (e) { return null; } };
  DI.root = doc.documentElement.getAttribute("data-root") || "";
  DI.toast = function (msg) {
    var t = DI.$(".toast");
    if (!t) { t = doc.createElement("div"); t.className = "toast"; t.setAttribute("role", "status"); doc.body.appendChild(t); }
    t.textContent = msg; t.classList.add("show");
    clearTimeout(t._h); t._h = setTimeout(function () { t.classList.remove("show"); }, 2600);
  };
  DI.copy = function (text) {
    function fallback() { var ta = doc.createElement("textarea"); ta.value = text; doc.body.appendChild(ta); ta.select(); try { doc.execCommand("copy"); DI.toast("Copied"); } catch (e) {} doc.body.removeChild(ta); }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(function () { DI.toast("Copied"); }, fallback); else fallback();
  };
  DI.share = function (title, text, url) {
    url = url || location.href;
    if (navigator.share) { navigator.share({ title: title, text: text, url: url }).catch(function () {}); }
    else DI.copy(text + " " + url);
  };
  DI.loadJSON = function (path) {
    return fetch(DI.root + path, { cache: "no-cache" }).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); });
  };

  /* ---------- theme ---------- */
  var themeBtn = DI.$("[data-theme-toggle]");
  function applyTheme(t) {
    doc.documentElement.setAttribute("data-theme", t);
    if (themeBtn) { themeBtn.setAttribute("aria-label", t === "dark" ? "Switch to light theme" : "Switch to dark theme"); themeBtn.textContent = t === "dark" ? "☀" : "☾"; }
  }
  applyTheme(DI.store.get("theme", "light"));
  if (themeBtn) themeBtn.addEventListener("click", function () { var t = doc.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark"; DI.store.set("theme", t); applyTheme(t); });

  /* ---------- navigation ---------- */
  var menuBtn = DI.$("[data-menu]");
  function closeNav() { doc.body.classList.remove("nav-open"); if (menuBtn) menuBtn.setAttribute("aria-expanded", "false"); }
  if (menuBtn) menuBtn.addEventListener("click", function () { var o = doc.body.classList.toggle("nav-open"); menuBtn.setAttribute("aria-expanded", o ? "true" : "false"); });
  var scrim = DI.$(".nav-scrim"); if (scrim) scrim.addEventListener("click", closeNav);
  DI.$$("[data-menu-close]").forEach(function (b) { b.addEventListener("click", closeNav); });
  function closeDds() { DI.$$(".dd.open").forEach(function (d) { d.classList.remove("open"); d.firstElementChild.setAttribute("aria-expanded", "false"); }); }
  DI.$$(".dd>button").forEach(function (b) {
    b.addEventListener("click", function (e) {
      e.stopPropagation();
      var dd = b.parentNode, open = !dd.classList.contains("open");
      closeDds();
      if (open) { dd.classList.add("open"); b.setAttribute("aria-expanded", "true"); }
    });
  });
  doc.addEventListener("click", function (e) { if (!e.target.closest(".dd")) closeDds(); });
  doc.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { closeDds(); closeNav(); DI.$$(".modal.show").forEach(function (m) { m.classList.remove("show"); }); }
  });

  /* ---------- consent ---------- */
  var consent = DI.store.get("consent", null);
  var ck = DI.$(".cookie");
  function npa() { (window.adsbygoogle = window.adsbygoogle || []).requestNonPersonalizedAds = 1; }
  if (consent === "essential") npa();
  if (ck && !consent) ck.classList.add("show");
  DI.$$("[data-consent]").forEach(function (b) {
    b.addEventListener("click", function () {
      var v = b.getAttribute("data-consent"); DI.store.set("consent", v);
      if (v === "essential") npa();
      if (ck) ck.classList.remove("show");
    });
  });
  DI.$$("[data-cookie-settings]").forEach(function (b) { b.addEventListener("click", function (e) { e.preventDefault(); if (ck) ck.classList.add("show"); }); });

  /* ---------- fixed ad units (only when slot IDs are configured) ---------- */
  DI.$$(".ad-slot").forEach(function (el) {
    var slot = C.adSlots && C.adSlots[el.getAttribute("data-ad") || "incontent"];
    if (!slot) return;
    el.innerHTML = '<ins class="adsbygoogle" style="display:block" data-ad-client="' + C.adsenseClient + '" data-ad-slot="' + slot + '" data-ad-format="auto" data-full-width-responsive="true"></ins>';
    el.classList.add("filled");
    try { (window.adsbygoogle = window.adsbygoogle || []).push({}); } catch (e) {}
  });

  /* ---------- privacy-enhanced YouTube, click to load ---------- */
  DI.initVideos = function (scope) {
    DI.$$(".video[data-yt]", scope).forEach(function (v) {
      if (v._ready) return; v._ready = true;
      var id = v.getAttribute("data-yt");
      if (!v.querySelector("img")) v.innerHTML = '<img loading="lazy" alt="" src="https://i.ytimg.com/vi/' + id + '/hqdefault.jpg"><div class="play"><span></span></div>';
      function load() { v.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&rel=0" title="' + DI.esc(v.getAttribute("data-title") || "Video") + '" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>'; }
      v.setAttribute("tabindex", "0"); v.setAttribute("role", "button"); v.setAttribute("aria-label", "Play video: " + (v.getAttribute("data-title") || ""));
      v.addEventListener("click", load);
      v.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); load(); } });
    });
  };
  DI.initVideos();

  /* ---------- prefill form fields from the URL ---------- */
  try {
    new URLSearchParams(location.search).forEach(function (val, key) {
      DI.$$('form [name="' + key.replace(/"/g, "") + '"]').forEach(function (f) {
        if (f.type === "radio" || f.type === "checkbox") { if (f.value === val) f.checked = true; }
        else if (!f.value) f.value = val;
      });
    });
  } catch (e) {}

  /* ---------- range outputs ---------- */
  DI.$$("input[type=range][data-out]").forEach(function (r) {
    var out = doc.getElementById(r.getAttribute("data-out"));
    function upd() { if (out) out.textContent = r.getAttribute("data-money") ? DI.inr(+r.value) : r.value; }
    r.addEventListener("input", upd); upd();
  });

  /* ---------- forms → FormSubmit (inbox assembled at submit time) ---------- */
  function setStatus(form, ok, msg) {
    var s = form.querySelector(".form-status");
    if (!s) { s = doc.createElement("div"); s.className = "form-status"; s.setAttribute("role", "status"); s.setAttribute("aria-live", "polite"); form.appendChild(s); }
    s.className = "form-status show " + (ok ? "ok" : "err"); s.textContent = msg;
    if (ok) s.scrollIntoView({ behavior: "smooth", block: "center" });
  }
  function validate(scope) {
    var ok = true, first = null;
    DI.$$("input,select,textarea", scope).forEach(function (f) {
      if (f.closest(".hp") || f.type === "hidden" || f.disabled) return;
      var bad;
      if (f.type === "radio") {
        if (!f.required) return;
        bad = !DI.$$('input[name="' + f.name + '"]', scope).some(function (g) { return g.checked; });
        DI.$$('input[name="' + f.name + '"]', scope).forEach(function (g) { var sp = g.nextElementSibling; if (sp) sp.style.borderColor = bad ? "var(--red)" : ""; });
      } else {
        if (f.type === "tel" && f.value) f.value = f.value.replace(/[^\d+]/g, "");
        bad = !f.checkValidity();
        f.setAttribute("aria-invalid", bad ? "true" : "false");
      }
      if (bad) { ok = false; if (!first) first = f; }
    });
    if (first) { try { first.focus({ preventScroll: false }); } catch (e) { first.focus(); } }
    return ok;
  }
  DI.validate = validate;
  DI.submitData = function (data) {
    return fetch(C.formEndpoint(true), { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(data) })
      .then(function (r) { return r.json().catch(function () { return {}; }); });
  };
  DI.$$("form.js-form").forEach(function (form) {
    form.setAttribute("novalidate", "novalidate");
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!validate(form)) { setStatus(form, false, "Please complete the highlighted fields."); return; }
      var hp = form.querySelector('[name="_honey"]'); if (hp && hp.value) return;
      var data = {};
      new FormData(form).forEach(function (v, k) { if (k === "_honey" || v === "") return; data[k] = data[k] ? data[k] + ", " + v : v; });
      var kind = form.getAttribute("data-kind") || "General enquiry";
      data._subject = "Driver.in — " + kind + (data.City || data.city ? " (" + (data.City || data.city) + ")" : "");
      data._template = "table"; data._captcha = "false";
      data["Form type"] = kind;
      data["Submitted from"] = location.href.split("?")[0];
      data["Submitted at"] = new Date().toISOString();
      var btn = form.querySelector('[type="submit"]');
      if (btn) { btn.disabled = true; btn._t = btn.textContent; btn.textContent = "Sending…"; }
      DI.submitData(data)
        .then(function (j) {
          var msg = form.getAttribute("data-success") || "Received. We'll reply within one working day.";
          if (j && (j.success === "true" || j.success === true)) setStatus(form, true, msg);
          else setStatus(form, true, msg + " (If this is the first message to our inbox, delivery starts once the inbox is confirmed.)");
          form.reset();
          DI.$$(".step", form).forEach(function (s, i) { s.classList.toggle("active", i === 0); });
          var pr = form.querySelector(".progress i"); if (pr) pr.style.width = Math.round(100 / Math.max(1, DI.$$(".step", form).length)) + "%";
          var lbl = form.querySelector("[data-step-label]"); if (lbl) lbl.textContent = "Step 1 of " + DI.$$(".step", form).length;
          DI.store.set("lead_sent", Date.now());
          if (window.gtag) try { gtag("event", "generate_lead", { form: kind }); } catch (x) {}
        })
        .catch(function () { setStatus(form, false, "That didn't send. Check your connection and press the button again."); })
        .finally(function () { if (btn) { btn.disabled = false; btn.textContent = btn._t; } });
    });
  });

  /* ---------- multi-step forms ---------- */
  DI.$$("[data-stepper]").forEach(function (st) {
    var steps = DI.$$(".step", st), bar = st.querySelector(".progress i"), lbl = st.querySelector("[data-step-label]");
    function go(i) {
      steps.forEach(function (s, j) { s.classList.toggle("active", j === i); });
      if (bar) bar.style.width = Math.round(((i + 1) / steps.length) * 100) + "%";
      if (lbl) lbl.textContent = "Step " + (i + 1) + " of " + steps.length;
      var f = steps[i].querySelector("input:not([type=hidden]),select,textarea"); if (f && i > 0) try { f.focus({ preventScroll: true }); } catch (e) {}
      var top = st.getBoundingClientRect().top + window.scrollY - 90;
      if (Math.abs(window.scrollY - top) > 200) window.scrollTo({ top: top, behavior: "smooth" });
    }
    if (bar) bar.style.width = Math.round(100 / steps.length) + "%";
    st.addEventListener("click", function (e) {
      var n = e.target.closest("[data-next]"), p = e.target.closest("[data-prev]");
      var cur = steps.findIndex(function (s) { return s.classList.contains("active"); });
      if (n) { e.preventDefault(); if (validate(steps[cur])) go(Math.min(cur + 1, steps.length - 1)); }
      if (p) { e.preventDefault(); go(Math.max(cur - 1, 0)); }
    });
    // auto-advance when a required tile choice is picked on step 1
    st.addEventListener("change", function (e) {
      if (e.target.matches("[data-autonext]")) {
        var cur = steps.findIndex(function (s) { return s.classList.contains("active"); });
        if (cur === 0) setTimeout(function () { go(1); }, 180);
      }
    });
  });

  /* ---------- support buttons (PayPal; inbox assembled on click) ---------- */
  DI.$$("[data-donate]").forEach(function (b) {
    b.addEventListener("click", function (e) {
      e.preventDefault();
      var scope = b.closest("form") || doc;
      var amt = b.getAttribute("data-amount");
      if (!amt) { var sel = scope.querySelector('input[name="amount"]:checked'); var custom = scope.querySelector('input[name="custom_amount"]'); amt = (custom && custom.value) || (sel && sel.value) || ""; }
      window.open(C.donateUrl(amt, b.getAttribute("data-donate") === "monthly"), "_blank", "noopener");
    });
  });

  /* ---------- modals + exit-intent reminder (desktop, once a week, not after a lead) ---------- */
  DI.$$("[data-close]").forEach(function (b) { b.addEventListener("click", function () { b.closest(".modal").classList.remove("show"); }); });
  DI.$$(".modal").forEach(function (m) { m.addEventListener("click", function (e) { if (e.target === m) m.classList.remove("show"); }); });
  var exitModal = DI.$("#exit-modal");
  if (exitModal && window.matchMedia && matchMedia("(pointer:fine)").matches) {
    var last = DI.store.get("exit_seen", 0), sent = DI.store.get("lead_sent", 0);
    if (Date.now() - last > 7 * 864e5 && Date.now() - sent > 30 * 864e5) {
      doc.addEventListener("mouseout", function h(e) {
        if (!e.relatedTarget && e.clientY < 8) { exitModal.classList.add("show"); DI.store.set("exit_seen", Date.now()); doc.removeEventListener("mouseout", h); }
      });
    }
  }

  /* ---------- tabs ---------- */
  DI.$$("[data-tabs]").forEach(function (wrap) {
    var tabs = DI.$$('[role="tab"]', wrap);
    tabs.forEach(function (t) {
      t.addEventListener("click", function () {
        tabs.forEach(function (x) {
          x.setAttribute("aria-selected", x === t ? "true" : "false");
          var p = doc.getElementById(x.getAttribute("aria-controls")); if (p) p.hidden = x !== t;
        });
      });
    });
  });

  /* ---------- hire form: suggest a fair salary for the chosen duty ---------- */
  var hire = DI.$("#hire-form");
  if (hire && window.DI_SALARY) {
    var budget = hire.querySelector('[name="Monthly budget"]');
    function suggest() {
      var city = (hire.querySelector('[name="City"]') || {}).value || "";
      var hours = +((hire.querySelector('[name="Duty hours per day"]') || {}).value || 10);
      var car = (hire.querySelector('[name="Car type"]:checked') || {}).value || "";
      var need = (hire.querySelector('[name="Driver needed for"]:checked') || {}).value || "";
      var hint = DI.$("#budget-hint");
      if (!/full-time|Corporate|Commercial/i.test(need)) { if (hint) hint.textContent = "For on-call and outstation duty, drivers usually quote per hour or per day. Leave blank if unsure."; return; }
      var r = window.DI_SALARY.estimate({ city: city, hours: hours, days: 6, car: car, night: false, stay: false });
      if (hint) hint.textContent = "Fair range for this duty: " + DI.inr(r.low) + " – " + DI.inr(r.high) + " a month (Driver.in estimate).";
      if (budget && !budget.value) budget.placeholder = "e.g. " + Math.round(r.mid / 500) * 500;
    }
    hire.addEventListener("change", suggest); suggest();
  }

  /* ---------- live news strip (falls back to the server-rendered list) ---------- */
  var nl = DI.$("[data-news-live]");
  if (nl) {
    DI.loadJSON("data/news.json").then(function (d) {
      var items = (d.items || []).slice(0, +(nl.getAttribute("data-news-live") || 6));
      if (!items.length) return;
      nl.innerHTML = items.map(function (n) {
        return '<li><a href="' + DI.esc(n.url) + '" rel="noopener nofollow" target="_blank">' + DI.esc(n.title) + '</a><small>' + DI.esc(n.source || "") + (n.date ? ", " + DI.esc(n.date) : "") + "</small></li>";
      }).join("");
    }).catch(function () {});
  }

  /* ---------- year ---------- */
  DI.$$("[data-year]").forEach(function (y) { y.textContent = new Date().getFullYear(); });
})();
