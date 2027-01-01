/* TV picker, and the switches and tick boxes on the TV pages.
   Everything here is an extra: without JavaScript the full tables stay readable. */
(function () {
  "use strict";
  var BASE = new URL("../../", document.currentScript.src);
  var TEXT = {
    en: {
      example: "for example 43UN73006LC", choose: "Choose from the list",
      none: "We don't have this TV yet. ", quick: "Use the quick start", with: " with the ", names: "menu names for your brand",
      setup: "Set up your ", close: ["Not an exact match: we have checked ", ", from the same series. Some names may differ."],
      model: "Model number", list: "TVs with their own page", done: "Done", tick: " done", of: " of ", count: " done",
      room: "Your room", dark: "Dark", bright: "Bright", watching: "You are watching", print: "Print"
    },
    it: {
      example: "per esempio 43UN73006LC", choose: "Scegli dalla lista",
      none: "Questa TV non c'è ancora. ", quick: "Usa la guida rapida", with: " con i ", names: "nomi dei menu della tua marca",
      setup: "Regola la tua ", close: ["Non è lo stesso modello: abbiamo controllato ", ", della stessa serie. Qualche nome può cambiare."],
      model: "Modello", list: "TV con una pagina propria", done: "Fatto", tick: " fatto", of: " di ", count: " fatti",
      room: "La stanza", dark: "Buia", bright: "Luminosa", watching: "Stai guardando", print: "Stampa"
    }
  };
  var t9n = TEXT[document.documentElement.lang] || TEXT.en;

  function el(tag, props, children) {
    var node = Object.assign(document.createElement(tag), props || {});
    (children || []).forEach(function (c) { node.append(c); });
    return node;
  }
  /* Node.replaceChildren is missing in the browsers of older TVs (Chrome 68 on a 2020 LG). */
  function fill(node, children) {
    node.textContent = "";
    children.forEach(function (c) { node.append(c); });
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
  /* What may follow a listed model number and still be the same TV: a shop or country code of 2-6 letters
     (QE55S95F ATXXU, OLED55C54LA .AEU) or Philips' two digits (55OLED820/12). One letter alone is often
     another TV (65U8Q and 65U8QG), and so are the words below. */
  var SHOP_CODE = /^([A-Z]{2,6}|[0-9]{2})?$/;
  var OTHER_TV = /PRO|PLUS|MAX|ULTRA/;

  /* The TV for a typed model number, or null. A listed model wins over a similar one ("match" in the data
     files) and a longer text over a shorter one, among all TVs. "exclude" lists look-alikes of a TV. */
  function findModel(tvs, typed) {
    var q = plain(typed), best = null;
    if (q.length < 4) return null;
    function offer(tv, exact, length) {
      if (!best || exact > best.exact || (exact === best.exact && length > best.length)) best = { tv: tv, exact: exact, length: length };
    }
    tvs.forEach(function (t) {
      if ((t.exclude || []).some(function (x) { return q.indexOf(plain(x)) >= 0; })) return;
      t.models.forEach(function (m) {
        var model = plain(m), brand = plain(t.brand);
        var start = q.indexOf(brand) === 0 ? brand.length : 0;          // "LG OLED55C54LA" works too
        var rest = q.slice(start + model.length);
        if (q.indexOf(model, start) === start && SHOP_CODE.test(rest) && !OTHER_TV.test(rest)) offer(t, true, model.length);
      });
      t.match.forEach(function (m) {
        if (q.indexOf(plain(m)) >= 0) offer(t, false, plain(m).length);
      });
    });
    return best;
  }

  function picker(box, tvs) {
    var input = el("input", { type: "search", id: "tv-model", placeholder: t9n.example, autocomplete: "off", spellcheck: false });
    var select = el("select", { id: "tv-list" }, [el("option", { value: "", textContent: t9n.choose })]);
    tvs.forEach(function (t) { select.append(el("option", { value: t.url, textContent: t.brand + " " + t.name })); });
    var answer = el("p", { className: "tv-answer" });
    answer.setAttribute("role", "status");

    function offer(tv, exact) {
      fill(answer, [
        el("a", { className: "md-button md-button--primary", href: new URL(tv.url, BASE), textContent: t9n.setup + tv.brand + " " + tv.name }),
        exact ? "" : el("span", { textContent: t9n.close[0] + tv.models.join(", ") + t9n.close[1] })]);
    }
    input.addEventListener("input", function () {
      answer.textContent = "";
      if (plain(input.value).length < 4) return;
      var hit = findModel(tvs, input.value);
      if (!hit) {
        answer.append(t9n.none,
          el("a", { href: new URL("QUICK-START/", BASE), textContent: t9n.quick }), t9n.with,
          el("a", { href: new URL("settings/names-by-brand/", BASE), textContent: t9n.names }), ".");
        return;
      }
      offer(hit.tv, hit.exact);
    });
    // Only offers the page: with a remote, each press of Down on the list is already a change.
    select.addEventListener("change", function () {
      answer.textContent = "";
      var tv = tvs.find(function (t) { return t.url === select.value; });
      if (tv) offer(tv, true);
    });

    fill(box, [
      el("div", { className: "tv-field" }, [el("label", { htmlFor: "tv-model", textContent: t9n.model }), input]),
      el("div", { className: "tv-field" }, [el("label", { htmlFor: "tv-list", textContent: t9n.list }), select]),
      answer]);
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
          if (!r) { row.prepend(el("th", { className: "tv-tick", textContent: t9n.done })); return; }
          var name = row.cells[0].querySelector("strong").textContent;
          var id = section.dataset.content + "/" + t + "/" + name;
          var tick = el("input", { type: "checkbox", checked: !!state.done[id] });
          tick.setAttribute("aria-label", name + t9n.tick);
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
      progress.textContent = Array.from(shown).filter(function (i) { return i.checked; }).length + t9n.of + shown.length + t9n.count;
      store(key, state);
    }

    fill(box, [
      choice(t9n.room, [["dark", t9n.dark], ["bright", t9n.bright]], state.room, function (v) { state.room = v; update(); }),
      choice(t9n.watching, [["sdr", "SDR"], ["hdr", "HDR"]], state.content, function (v) { state.content = v; update(); }),
      el("button", { type: "button", className: "tv-print", textContent: t9n.print, onclick: function () { window.print(); } }),
      progress]);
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
