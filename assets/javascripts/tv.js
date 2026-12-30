/* TV picker, and the switches and tick boxes on the TV pages.
   Everything here is an extra: without JavaScript the full tables stay readable. */
(function () {
  "use strict";
  var BASE = new URL("../../", document.currentScript.src);

  function el(tag, props, children) {
    var node = Object.assign(document.createElement(tag), props || {});
    (children || []).forEach(function (c) { node.append(c); });
    return node;
  }
  function store(key, value) {           // storage can be blocked: then nothing is remembered
    try {
      if (value === undefined) return JSON.parse(localStorage.getItem(key));
      localStorage.setItem(key, JSON.stringify(value));
    } catch (e) { /* ignore */ }
    return null;
  }
  function plain(text) { return text.toUpperCase().replace(/[^A-Z0-9]/g, ""); }

  /* ---------- Picker ---------- */
  function findModel(tvs, typed) {
    var q = plain(typed);
    if (q.length < 4) return null;
    var exact = tvs.find(function (t) {
      return t.models.some(function (m) { return q.indexOf(plain(m)) === 0; });
    });
    if (exact) return { tv: exact, exact: true };
    var close = tvs.find(function (t) {
      return t.match.some(function (m) { return q.indexOf(plain(m)) >= 0; });
    });
    return close ? { tv: close, exact: false } : null;
  }

  function picker(box, tvs) {
    var input = el("input", { type: "search", id: "tv-model", placeholder: "for example 43UN73006LC", autocomplete: "off", spellcheck: false });
    var select = el("select", { id: "tv-list" }, [el("option", { value: "", textContent: "Choose from the list" })]);
    tvs.forEach(function (t) { select.append(el("option", { value: t.url, textContent: t.brand + " " + t.name })); });
    var answer = el("p", { className: "tv-answer" });
    answer.setAttribute("role", "status");

    input.addEventListener("input", function () {
      answer.replaceChildren();
      if (plain(input.value).length < 4) return;
      var hit = findModel(tvs, input.value);
      if (!hit) {
        answer.append("We don't have this TV yet. ",
          el("a", { href: new URL("QUICK-START/", BASE), textContent: "Use the quick start" }), " with the ",
          el("a", { href: new URL("settings/names-by-brand/", BASE), textContent: "menu names for your brand" }), ".");
        return;
      }
      answer.append(
        el("a", { className: "md-button md-button--primary", href: new URL(hit.tv.url, BASE), textContent: "Set up your " + hit.tv.brand + " " + hit.tv.name }),
        hit.exact ? "" : el("span", { textContent: "Not an exact match: we have checked " + hit.tv.models.join(", ") + ", from the same series. Some names may differ." }));
    });
    select.addEventListener("change", function () { if (select.value) location.href = new URL(select.value, BASE); });

    box.replaceChildren(
      el("div", { className: "tv-field" }, [el("label", { htmlFor: "tv-model", textContent: "Model number" }), input]),
      el("div", { className: "tv-field" }, [el("label", { htmlFor: "tv-list", textContent: "TVs with their own page" }), select]),
      answer);
    box.classList.add("tv-panel");
  }

  /* ---------- TV page ---------- */
  function choice(label, options, current, onPick) {
    var group = el("div", { className: "tv-choice" }, [el("span", { textContent: label })]);
    group.setAttribute("role", "group");
    group.setAttribute("aria-label", label);
    options.forEach(function (o) {
      var b = el("button", { type: "button", textContent: o[1] });
      b.setAttribute("aria-pressed", String(o[0] === current));
      b.addEventListener("click", function () {
        group.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
        onPick(o[0]);
      });
      group.append(b);
    });
    return group;
  }

  function tvPage(box) {
    var root = box.parentElement;
    var key = "hc-tv:" + location.pathname;
    var state = Object.assign({ room: "dark", content: "sdr", done: {} }, store(key));
    var sections = Array.from(root.querySelectorAll(".tv-section"));
    var progress = el("span", { className: "tv-progress" });
    progress.setAttribute("role", "status");

    sections.forEach(function (section) {
      section.querySelectorAll("table").forEach(function (table, t) {
        table.dataset.tvTable = "";
        table.querySelectorAll("tr").forEach(function (row, r) {
          row.cells[1].classList.add("tv-dark");
          row.cells[2].classList.add("tv-bright");
          if (!r) { row.prepend(el("th", { className: "tv-tick", textContent: "Done" })); return; }
          var name = row.cells[0].querySelector("strong").textContent;
          var id = section.dataset.content + "/" + t + "/" + name;
          var tick = el("input", { type: "checkbox", checked: !!state.done[id] });
          tick.setAttribute("aria-label", name + " done");
          tick.addEventListener("change", function () {
            if (tick.checked) state.done[id] = 1; else delete state.done[id];
            update();
          });
          row.prepend(el("td", { className: "tv-tick" }, [tick]));
        });
      });
    });

    function update() {
      root.dataset.room = state.room;
      sections.forEach(function (s) { s.hidden = s.dataset.content !== state.content; });
      root.querySelectorAll(".tv-tick input").forEach(function (i) { i.closest("tr").classList.toggle("tv-done", i.checked); });
      var shown = root.querySelectorAll(".tv-section:not([hidden]) .tv-tick input");
      progress.textContent = Array.from(shown).filter(function (i) { return i.checked; }).length + " of " + shown.length + " done";
      store(key, state);
    }

    box.replaceChildren(
      choice("Your room", [["dark", "Dark"], ["bright", "Bright"]], state.room, function (v) { state.room = v; update(); }),
      choice("You are watching", [["sdr", "SDR"], ["hdr", "HDR"]], state.content, function (v) { state.content = v; update(); }),
      el("button", { type: "button", className: "tv-print", textContent: "Print", onclick: function () { window.print(); } }),
      progress);
    box.classList.add("tv-panel");
    update();
  }

  /* A link to a section that is hidden by the SDR/HDR switch must still work */
  function openTarget() {
    var target = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
    var section = target && target.closest(".tv-section[hidden]");
    if (!section) return;
    var button = Array.from(document.querySelectorAll(".tv-choice button")).find(function (b) {
      return b.textContent.toLowerCase() === section.dataset.content;
    });
    if (button) { button.click(); target.scrollIntoView(); }
  }

  function start() {
    var pick = document.querySelector("[data-tv-picker]");
    if (pick && !pick.childElementCount) {
      fetch(new URL("assets/tvs.json", BASE)).then(function (r) {
        if (!r.ok) throw new Error(r.status);
        return r.json();
      }).then(function (tvs) { picker(pick, tvs); }).catch(function () { /* the list below stays usable */ });
    }
    var controls = document.querySelector("[data-tv-controls]");
    if (controls && !controls.childElementCount) { tvPage(controls); openTarget(); }
  }

  window.addEventListener("hashchange", openTarget);
  if (window.document$) window.document$.subscribe(start);      // Material's instant navigation
  else document.addEventListener("DOMContentLoaded", start);
})();
