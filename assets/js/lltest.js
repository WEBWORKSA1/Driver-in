/* Driver.in — learner's licence mock test */
(function () {
  "use strict";
  var DI = window.DI || {};
  var root = document.getElementById("lltest");
  if (!root) return;
  var $ = function (s) { return root.querySelector(s); };
  var SIGNS = window.DI_SIGNS || {};
  var BANK = [], TOPICS = {};
  var lang = DI.store ? DI.store.get("lang", "en") : "en";
  var stats = DI.store ? DI.store.get("ll_stats", {}) : {};
  var history = DI.store ? DI.store.get("ll_history", []) : [];
  var state = null, timerH = null;

  var MODES = {
    sarathi: { n: 15, pass: 9, timer: 30, feedback: false, en: "Sarathi-pattern test", hi: "सारथी पैटर्न टेस्ट", d: "15 questions, 30 seconds each, 9 correct to pass. Results at the end, like the real test.", dh: "15 प्रश्न, हर प्रश्न 30 सेकंड, पास के लिए 9 सही।" },
    practice: { n: 20, pass: 12, timer: 0, feedback: true, en: "Practice", hi: "अभ्यास", d: "20 questions, no timer, explanation after every answer.", dh: "20 प्रश्न, बिना टाइमर, हर उत्तर के बाद व्याख्या।" },
    signs: { n: 15, pass: 9, timer: 0, feedback: true, signsOnly: true, en: "Road signs only", hi: "केवल सड़क चिन्ह", d: "15 sign questions. About half the real test is signs.", dh: "15 चिन्ह प्रश्न।" },
    challenge: { n: 15, pass: 9, timer: 0, feedback: true, missed: true, en: "Challenge bank", hi: "चैलेंज बैंक", d: "Only questions you got wrong before, until you get them right.", dh: "केवल वे प्रश्न जो आपने पहले गलत किए।" },
    marathon: { n: 999, pass: 0, timer: 0, feedback: true, en: "Marathon (all)", hi: "मैराथन (सभी)", d: "Every question in the bank, shuffled.", dh: "बैंक के सभी प्रश्न।" }
  };

  function T(en, hi) { return lang === "hi" && hi ? hi : en; }
  function save() { if (DI.store) { DI.store.set("ll_stats", stats); DI.store.set("ll_history", history.slice(-30)); DI.store.set("lang", lang); } }
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function esc(s) { return DI.esc ? DI.esc(s) : String(s); }

  function pick(modeKey) {
    var m = MODES[modeKey], pool;
    if (m.signsOnly) pool = BANK.filter(function (q) { return q.t === "signs"; });
    else if (m.missed) pool = BANK.filter(function (q) { var s = stats[q.id]; return s && s.last === 0; });
    else pool = BANK;
    if (modeKey === "sarathi") {
      var signs = shuffle(BANK.filter(function (q) { return q.t === "signs"; })).slice(0, 6);
      var rules = shuffle(BANK.filter(function (q) { return q.t !== "signs"; })).slice(0, 9);
      return shuffle(signs.concat(rules));
    }
    return shuffle(pool).slice(0, m.n);
  }

  function renderModes() {
    var missed = BANK.filter(function (q) { var s = stats[q.id]; return s && s.last === 0; }).length;
    var html = '<div class="btn-row" style="justify-content:space-between;margin-bottom:1rem"><h2 style="margin:0;font-size:var(--step-2)">' + T("Choose a test", "टेस्ट चुनें") + '</h2>' +
      '<div class="lang-toggle" role="group" aria-label="Language"><button type="button" data-lang="en" aria-pressed="' + (lang === "en") + '">English</button><button type="button" data-lang="hi" aria-pressed="' + (lang === "hi") + '" lang="hi">हिंदी</button></div></div>';
    html += '<div class="quiz-modes">';
    Object.keys(MODES).forEach(function (k) {
      var m = MODES[k];
      var extra = k === "challenge" ? " (" + missed + ")" : "";
      html += '<button type="button" class="mode" data-mode="' + k + '"' + (k === "challenge" && !missed ? " disabled title=\"No missed questions yet\"" : "") + '><b>' + T(m.en, m.hi) + extra + '</b><span>' + T(m.d, m.dh) + '</span></button>';
    });
    html += '</div>';
    html += renderReadiness();
    $("[data-stage]").innerHTML = html;
  }

  function topicScores() {
    var agg = {};
    BANK.forEach(function (q) {
      var s = stats[q.id]; if (!s) return;
      agg[q.t] = agg[q.t] || { seen: 0, ok: 0 };
      agg[q.t].seen += s.seen; agg[q.t].ok += s.ok;
    });
    return agg;
  }
  function renderReadiness() {
    var agg = topicScores(), keys = Object.keys(TOPICS);
    var seenAny = Object.keys(agg).length;
    var html = '<div class="panel" style="margin-top:1rem"><h3>' + T("Your readiness", "आपकी तैयारी") + '</h3>';
    if (!seenAny) return html + '<p class="muted" style="margin:0">' + T("Take any test and your score for each topic appears here. Aim for 80% in every topic before booking the real test.", "कोई भी टेस्ट दें, हर विषय का स्कोर यहाँ दिखेगा। असली टेस्ट से पहले हर विषय में 80% का लक्ष्य रखें।") + '</p></div>';
    var tot = 0, ok = 0;
    html += '<div class="readiness">';
    keys.forEach(function (k) {
      var a = agg[k]; if (!a) return;
      var p = Math.round(100 * a.ok / a.seen); tot += a.seen; ok += a.ok;
      html += '<div class="rbar"><span>' + esc(T(TOPICS[k].en, TOPICS[k].hi)) + '</span><span class="b"><i class="' + (p >= 80 ? "" : p >= 60 ? "mid" : "low") + '" style="width:' + p + '%"></i></span><b>' + p + '%</b></div>';
    });
    var overall = Math.round(100 * ok / tot);
    html += '</div><p style="margin:.9rem 0 0"><b>' + T("Overall: ", "कुल: ") + overall + '%</b> — ' +
      (overall >= 80 ? T("You look ready. Book your test on the Sarathi portal.", "आप तैयार लगते हैं। सारथी पोर्टल पर टेस्ट बुक करें।") : T("Keep practising your weakest topic first.", "पहले सबसे कमज़ोर विषय का अभ्यास करें।")) + '</p>';
    if (history.length) {
      html += '<details style="margin-top:.8rem"><summary>' + T("Attempt history", "प्रयास इतिहास") + ' (' + history.length + ')</summary><ul style="margin:.5rem 0 0">' +
        history.slice().reverse().slice(0, 10).map(function (h) { return '<li>' + esc(h.date) + ': ' + esc(T(MODES[h.mode] ? MODES[h.mode].en : h.mode, MODES[h.mode] ? MODES[h.mode].hi : "")) + ' ' + h.score + '/' + h.total + (h.pass === true ? " ✓" : h.pass === false ? " ✗" : "") + '</li>'; }).join("") +
        '</ul><button type="button" class="btn btn-ghost btn-sm" data-clear style="margin-top:.6rem">' + T("Clear my history", "इतिहास मिटाएँ") + '</button></details>';
    }
    return html + '</div>';
  }

  function start(modeKey) {
    var qs = pick(modeKey);
    if (!qs.length) { DI.toast && DI.toast(T("No questions in this set yet.", "अभी इस सेट में प्रश्न नहीं हैं।")); return; }
    state = { mode: modeKey, qs: qs, i: 0, answers: [], started: Date.now() };
    renderQ();
    root.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  function renderQ() {
    clearInterval(timerH);
    var m = MODES[state.mode], q = state.qs[state.i];
    var html = '<div class="qcard"><div class="qtop"><span>' + T("Question", "प्रश्न") + ' ' + (state.i + 1) + ' / ' + state.qs.length + '</span>' +
      '<span>' + esc(T(TOPICS[q.t] ? TOPICS[q.t].en : "", TOPICS[q.t] ? TOPICS[q.t].hi : "")) + '</span></div>';
    if (m.timer) html += '<div class="timer"><i></i></div>';
    if (q.s && SIGNS[q.s]) html += '<div class="qsign">' + SIGNS[q.s] + '</div>';
    html += '<p class="qtext"' + (lang === "hi" ? ' lang="hi"' : "") + '>' + esc(T(q.q, q.hq)) + '</p><div class="opts">';
    var opts = lang === "hi" && q.ho ? q.ho : q.o;
    opts.forEach(function (o, k) { html += '<button type="button" class="opt" data-opt="' + k + '"' + (lang === "hi" ? ' lang="hi"' : "") + '><span class="k">' + "ABC"[k] + '</span><span>' + esc(o) + '</span></button>'; });
    html += '</div><div class="explain" role="status" aria-live="polite"></div>';
    html += '<div class="step-nav"><button type="button" class="btn btn-ghost btn-sm" data-quit>' + T("End test", "टेस्ट समाप्त करें") + '</button>' +
      '<button type="button" class="btn btn-sm" data-nextq ' + (m.feedback ? "hidden" : "hidden") + '>' + (state.i + 1 === state.qs.length ? T("See result", "परिणाम देखें") : T("Next question", "अगला प्रश्न")) + '</button></div></div>';
    $("[data-stage]").innerHTML = html;
    if (m.timer) {
      var left = m.timer, bar = $(".timer i"), tw = $(".timer");
      timerH = setInterval(function () {
        left--; if (bar) bar.style.width = Math.max(0, 100 * left / m.timer) + "%";
        if (left <= 8 && tw) tw.classList.add("low");
        if (left <= 0) { clearInterval(timerH); answer(-1); }
      }, 1000);
    }
    var first = $(".opt"); if (first) first.focus({ preventScroll: true });
  }

  function record(q, ok) {
    var s = stats[q.id] || { seen: 0, ok: 0, last: 0 };
    s.seen++; if (ok) s.ok++; s.last = ok ? 1 : 0; stats[q.id] = s;
  }

  function answer(k) {
    clearInterval(timerH);
    var m = MODES[state.mode], q = state.qs[state.i], ok = k === q.a;
    state.answers[state.i] = k; record(q, ok); save();
    if (!m.feedback) { next(); return; }
    root.querySelectorAll(".opt").forEach(function (b, j) {
      b.disabled = true;
      if (j === q.a) b.classList.add("correct");
      else if (j === k) b.classList.add("wrong");
    });
    var ex = $(".explain");
    ex.innerHTML = '<b>' + (ok ? T("Correct. ", "सही। ") : (k < 0 ? T("Time up. ", "समय समाप्त। ") : T("Not quite. ", "गलत। "))) + '</b>' + esc(lang === "hi" ? (q.he || q.e) : q.e);
    ex.classList.add("show");
    var nb = $("[data-nextq]"); nb.hidden = false; nb.focus();
  }
  function next() {
    if (state.i + 1 < state.qs.length) { state.i++; renderQ(); } else result();
  }

  function result() {
    clearInterval(timerH);
    var m = MODES[state.mode], score = 0;
    state.qs.forEach(function (q, i) { if (state.answers[i] === q.a) score++; });
    var total = state.answers.length || state.qs.length;
    var pass = m.pass ? score >= Math.min(m.pass, Math.ceil(total * 0.6)) : null;
    history.push({ date: new Date().toISOString().slice(0, 10), mode: state.mode, score: score, total: total, pass: pass }); save();
    var html = '<div class="qcard"><p class="result-big">' + score + ' / ' + total + '</p>';
    if (pass !== null) html += '<p style="font-size:var(--step-1);font-weight:800;color:' + (pass ? "var(--green)" : "var(--red)") + '">' + (pass ? T("Pass. Well driven.", "पास। बहुत बढ़िया।") : T("Not a pass yet. You need " + m.pass + " correct.", "अभी पास नहीं। " + m.pass + " सही उत्तर चाहिए।")) + '</p>';
    html += '<div class="btn-row"><button type="button" class="btn" data-mode="' + state.mode + '">' + T("Try again", "फिर से प्रयास करें") + '</button>' +
      '<button type="button" class="btn btn-ghost" data-home>' + T("All tests", "सभी टेस्ट") + '</button>' +
      '<button type="button" class="btn btn-ghost" data-share="' + score + '/' + total + '">' + T("Share score", "स्कोर शेयर करें") + '</button></div>';
    html += '<h3 style="margin-top:1.6rem">' + T("Review your answers", "अपने उत्तर देखें") + '</h3><ol class="review">';
    state.qs.slice(0, total).forEach(function (q, i) {
      var a = state.answers[i], ok = a === q.a, opts = lang === "hi" && q.ho ? q.ho : q.o;
      html += '<li style="margin:.9rem 0"><b' + (lang === "hi" ? ' lang="hi"' : "") + '>' + esc(T(q.q, q.hq)) + '</b>' + (q.s && SIGNS[q.s] ? '<div style="width:70px;height:70px;margin:.4rem 0">' + SIGNS[q.s] + '</div>' : "") +
        '<br><span style="color:' + (ok ? "var(--green)" : "var(--red)") + '">' + (ok ? "✓ " : "✗ ") + esc(a >= 0 ? opts[a] : T("No answer", "उत्तर नहीं दिया")) + '</span>' +
        (ok ? "" : '<br><span>' + T("Correct: ", "सही: ") + '<b>' + esc(opts[q.a]) + '</b></span>') +
        '<br><small class="muted">' + esc(lang === "hi" ? (q.he || q.e) : q.e) + '</small></li>';
    });
    html += '</ol><div class="callout tip"><p>' + T("Ready for the road? <a href=\"../licence/#school\">Find a driving school</a> or read the <a href=\"../guides/learners-licence-online/\">step-by-step LL guide</a>.", "सड़क के लिए तैयार? <a href=\"../licence/#school\">ड्राइविंग स्कूल खोजें</a> या <a href=\"../guides/learners-licence-online/\">LL गाइड</a> पढ़ें।") + '</p></div></div>';
    $("[data-stage]").innerHTML = html;
    root.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  root.addEventListener("click", function (e) {
    var t = e.target.closest("button"); if (!t) return;
    if (t.hasAttribute("data-mode")) start(t.getAttribute("data-mode"));
    else if (t.hasAttribute("data-opt")) answer(+t.getAttribute("data-opt"));
    else if (t.hasAttribute("data-nextq")) next();
    else if (t.hasAttribute("data-quit")) { if (state && state.answers.length) result(); else renderModes(); }
    else if (t.hasAttribute("data-home")) renderModes();
    else if (t.hasAttribute("data-lang")) { lang = t.getAttribute("data-lang"); save(); if (state && document.querySelector(".qcard .opt:not([disabled])")) renderQ(); else renderModes(); }
    else if (t.hasAttribute("data-share")) DI.share && DI.share("LL mock test", "I scored " + t.getAttribute("data-share") + " on the Driver.in learner's licence mock test.");
    else if (t.hasAttribute("data-clear")) { stats = {}; history = []; save(); renderModes(); }
  });
  root.addEventListener("keydown", function (e) {
    if (!state) return;
    var k = { a: 0, b: 1, c: 2, "1": 0, "2": 1, "3": 2 }[String(e.key).toLowerCase()];
    if (k !== undefined) { var b = root.querySelector('.opt[data-opt="' + k + '"]:not([disabled])'); if (b) { e.preventDefault(); b.click(); } }
  });

  DI.loadJSON("data/questions.json").then(function (d) {
    BANK = d.questions || []; TOPICS = d.topics || {};
    var auto = DI.param && DI.param("mode");
    renderModes();
    if (auto && MODES[auto]) start(auto);
  }).catch(function () {
    $("[data-stage]").innerHTML = '<p class="callout warn">The question bank did not load. Check your connection and reload the page.</p>';
  });
})();
