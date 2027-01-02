/* TV view: the same pages with large text, one short menu and keys made for a remote.
   overrides/main.html turns it on for TVs; the "TV view" button in the header does it anywhere. The choice is kept.
   Needs viewer.js (window.hcLayer). Written for TV browsers from 2018 on: ES5 only. */
(function () {
  "use strict";
  var page = document.documentElement, italian = page.lang === "it";
  var patterns = new URL(italian ? "../../../tv/?lang=it" : "../../tv/?lang=en", document.currentScript.src).href;
  var TEXT = italian
    ? { on: "Vista TV", off: "Vista normale", here: "In questa pagina", pages: "Pagine",
        color: "Chiaro / scuro", other: "English", test: "Immagini di prova per questa TV" }
    : { on: "TV view", off: "Normal view", here: "On this page", pages: "Pages",
        color: "Light / dark", other: "Italiano", test: "Test patterns for this TV" };

  function button(text, name, action) {
    var node = document.createElement("button");
    node.type = "button";
    node.className = name;
    node.textContent = text;
    node.onclick = action;
    return node;
  }

  /* ---------- Bar and menu. The menu takes the place of the page, so it scrolls like a page ---------- */
  var bar = document.createElement("div"), menu = document.createElement("div"), title = document.createElement("span");
  var off = button(TEXT.off, "", function () { if (!menu.hidden) window.hcLayer.close(); show(false); });
  var opener = button("☰ Menu", "", function () { if (menu.hidden) openMenu(); else window.hcLayer.close(); });
  var wanted = null;                                   // the link chosen in the menu, followed once the menu is closed

  function column(heading, links) {
    if (!links.length) return;
    var list = document.createElement("div"), name = document.createElement("h2"), last = null;
    name.textContent = heading;
    list.appendChild(name);
    links.forEach(function (link) {
      var copy = document.createElement("a");
      copy.href = link.href;
      var icon = heading === TEXT.pages && link.querySelector("svg"), group = icon && link.closest(".md-nav__item--section");
      var title = group && group.querySelector("label.md-nav__link, .md-nav__link");
      if (title && title !== link && title !== last) {      // a new group of the menu
        var part = document.createElement("h3");
        part.textContent = title.textContent.trim();
        list.appendChild(part);
        last = title;
      }
      copy.textContent = link.textContent.trim();
      if (icon) copy.insertBefore(icon.cloneNode(true), copy.firstChild);
      if (heading === TEXT.pages && link.classList.contains("md-nav__link--active")) copy.setAttribute("aria-current", "page");
      copy.onclick = function (event) {
        event.preventDefault();
        event.stopPropagation();
        wanted = copy.hasAttribute("aria-current") ? null : link;
        window.hcLayer.close();
      };
      list.appendChild(copy);
    });
    menu.appendChild(list);
  }
  function links(selector) { return [].slice.call(document.querySelectorAll(selector)); }
  function openMenu() {
    var tools = document.createElement("p"), test = document.createElement("a");
    var other = document.querySelector(".md-select__link[hreflang=" + (italian ? "en" : "it") + "]");
    menu.innerHTML = "";
    tools.appendChild(button(TEXT.color, "", function () {
      var color = document.querySelector("[data-md-component=palette] label:not([hidden])");
      if (color) color.click();
    }));
    if (other) tools.appendChild(button(TEXT.other, "", function () { wanted = other; window.hcLayer.close(); }));
    test.href = patterns;
    test.textContent = TEXT.test;
    tools.appendChild(test);
    menu.appendChild(tools);
    column(TEXT.pages, links(".md-nav--primary > .md-nav__list a.md-nav__link").filter(function (link) {
      return !link.closest(".md-nav--secondary");
    }));
    column(TEXT.here, links(".md-sidebar--secondary .md-nav--secondary > .md-nav__list > .md-nav__item > a"));
    window.hcLayer.open(function () {
      menu.hidden = false;
      page.classList.add("hc-tv-menu");
      return menu.querySelector("[aria-current]") || menu.querySelector("a");
    }, function () {
      menu.hidden = true;
      page.classList.remove("hc-tv-menu");
      if (!wanted) return;
      var link = wanted;
      wanted = null;
      setTimeout(function () { if (link.parentNode) link.click(); else location.href = link.href; }, 0);
    });
  }

  /* ---------- Remote: up and down read on, left and right go through the links on the screen ---------- */
  var INPUTS = "article a[href], article button, article input, article select, article summary, .md-footer__link";
  function items() {                                   // what is on the screen now and can be chosen
    var top = bar.getBoundingClientRect().bottom + 6;
    return links(menu.hidden ? INPUTS : ".hc-tvmenu a, .hc-tvmenu button").filter(function (node) {
      var r = node.getBoundingClientRect();
      return r.width > 1 && r.bottom > top && r.top < window.innerHeight - 8 &&
        (node.nodeName === "SUMMARY" || !node.closest("details:not([open])"));   // closed boxes: new browsers still give a size
    });
  }
  function opensLine(node) {                           // the first thing in its line, apart from an icon
    var before = node.previousSibling;
    while (before && !before.textContent.trim()) before = before.previousSibling;
    return !before;
  }
  function inSentence(node) {                          // up and down skip the links inside a sentence, not the one that opens a line
    return menu.hidden && node.nodeName === "A" && !node.closest(".tv-answer") &&
      !(node.parentNode.nodeName === "LI" && opensLine(node)) && node.parentNode.textContent.trim().length > node.textContent.length + 12;
  }
  function near(seen, from, key) {                     // the nearest item above or below; same column first
    var down = key === 40, best = null, cost = Infinity;
    seen.forEach(function (node) {
      var r = node.getBoundingClientRect();
      var ahead = down ? r.top - from.top : from.top - r.top;
      var aside = Math.max(0, r.left - from.right, from.left - r.right);
      if (node === document.activeElement || ahead < 6 || inSentence(node)) return;
      if (ahead + aside * 2 < cost) { cost = ahead + aside * 2; best = node; }
    });
    return best;
  }
  function beside(seen, from, key) {                   // the menu has two columns: left and right change column
    var best = null, cost = Infinity;
    seen.forEach(function (node) {
      var r = node.getBoundingClientRect(), far = Math.abs(r.top - from.top);
      if ((key === 39 ? r.left >= from.right : r.right <= from.left) && far < cost) { cost = far; best = node; }
    });
    return best;
  }
  function block(node) { return node && node.closest("tr, li, p, .tv-panel, .md-footer"); }
  function move(by, smooth) {
    var calm = !smooth || (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches);
    window.scrollBy({ top: by, left: 0, behavior: calm ? "auto" : "smooth" });
  }
  function press(key, held) {
    var active = document.activeElement, seen = items(), at = seen.indexOf(active), target;
    var height = window.innerHeight, edge = { top: key === 40 ? 0 : height, left: 0, right: window.innerWidth };
    if (key !== 38 && key !== 40 && !menu.hidden && at >= 0) target = beside(seen, active.getBoundingClientRect(), key) || (key === 37 && opener);
    else if (key === 37) target = at > 0 && block(active) && block(active) === block(seen[at - 1]) ? seen[at - 1] : opener;
    else if (key === 39) target = active === opener ? off : seen[at + 1];
    else target = near(seen, at < 0 ? edge : active.getBoundingClientRect(), key);
    if (key === 38 && !target && window.pageYOffset < 5) target = opener;
    if (!target) { if (key === 38 || key === 40) move(height * (key === 40 ? 0.5 : -0.5), !held); return; }
    target.focus({ preventScroll: true });
    if (bar.contains(target)) return;
    var r = target.getBoundingClientRect();            // keep the chosen item away from the edges of the screen
    if (r.bottom > height * 0.75 || r.top < height * 0.25) move(r.top - height * 0.45, !held);
  }
  document.addEventListener("keydown", function (event) {
    var key = event.keyCode, node = event.target, typing = node.nodeName === "INPUT" && !/checkbox|radio/.test(node.type) && node.value;   // an empty field lets you pass
    if (!page.classList.contains("hc-tv") || event.defaultPrevented || event.altKey || event.ctrlKey) return;
    if (key >= 37 && key <= 40 && !(typing && key % 2)) press(key, event.repeat);
    else if (key === 13 && node.type === "checkbox") node.click();      // OK ticks a box, as the space bar does
    else if (key === 13 && node.nodeName === "SELECT" && node.showPicker) node.showPicker();
    else return;
    event.preventDefault();
  });

  /* ---------- Back from a link: the same link has the focus again ---------- */
  var returned = (performance.getEntriesByType("navigation")[0] || {}).type === "back_forward";
  window.addEventListener("popstate", function () { returned = true; });
  function place() { return "hc-tv-link:" + location.pathname; }
  document.addEventListener("click", function (event) {
    var link = event.target.closest && event.target.closest("article a[href]");
    returned = false;
    if (link) try { sessionStorage.setItem(place(), links("article a[href]").indexOf(link) + " " + link.href); } catch (e) { /* storage blocked */ }
  }, true);
  function refocus() {
    var saved = null, link;
    try { saved = returned && sessionStorage.getItem(place()); } catch (e) { /* storage blocked */ }
    returned = false;
    if (!saved || !page.classList.contains("hc-tv")) return;
    link = links("article a[href]")[parseInt(saved, 10)];
    if (link && link.href === saved.slice(saved.indexOf(" ") + 1)) link.focus({ preventScroll: true });
  }

  /* ---------- On and off ---------- */
  function show(on) {
    page.classList[on ? "add" : "remove"]("hc-tv");
    try { localStorage.setItem("hc-tv-view", on ? "1" : "0"); } catch (e) { /* storage blocked */ }
  }
  function start() {
    var heading = document.querySelector("article h1");
    title.textContent = heading ? [].filter.call(heading.childNodes, function (node) {
      return !node.classList || !node.classList.contains("headerlink");
    }).map(function (node) { return node.textContent; }).join("").trim() : document.title;
    refocus();
  }
  bar.className = "hc-tvbar";
  menu.className = "hc-tvmenu";
  menu.hidden = true;
  [opener, title, off].forEach(function (node) { bar.appendChild(node); });
  document.body.insertBefore(menu, document.body.firstChild);
  document.body.insertBefore(bar, menu);
  var search = document.querySelector(".md-header label[for=__search]");
  if (search) search.parentNode.insertBefore(button(TEXT.on, "hc-tvbutton", function () { show(true); opener.focus(); }), search);
  if (window.document$) window.document$.subscribe(start); else start();
})();
