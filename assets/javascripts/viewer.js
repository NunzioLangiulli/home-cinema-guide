/* Opens the pictures of a page full size, on phones, computers and TVs. The × button, Back or Esc closes.
   Written for TV browsers from 2018 on: ES5 only. Without JavaScript the pictures stay as they are. */
(function () {
  "use strict";
  var TEXT = document.documentElement.lang === "it"
    ? { open: "Schermo intero", close: "Chiudi", large: "Ingrandisci", next: "Successiva", previous: "Precedente" }
    : { open: "Full screen", close: "Close", large: "Larger", next: "Next", previous: "Previous" };
  var ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5h5v2H7v3H5zm9 0h5v5h-2V7h-3zm3 9h2v5h-5v-2h3zm-7 3v2H5v-5h2z"/></svg>';
  /* Backspace, Esc, browser Back, LG Back, Samsung Back. On Android TV the key never reaches the page:
     the browser goes back in the history, so an open layer is always one step in the history. */
  var BACK = [8, 27, 166, 461, 10009];

  /* ---------- Layer: anything that covers the page and closes with Back (also used by tvmode.js) ---------- */
  var layer = null;
  function openLayer(reveal, closed) {               // reveal() shows it and returns what gets the focus
    if (layer) return;
    layer = { closed: closed, href: location.href, focus: document.activeElement, y: window.pageYOffset };
    history.pushState({ x: 0, y: layer.y }, "");       // the same shape Material uses for its scroll positions
    reveal().focus();
  }
  function closeLayer() {                              // once: a double click must not go back two pages
    if (!layer || layer.closing) return;
    layer.closing = true;
    history.back();
  }
  /* True when Back closed a layer. main.html calls it before Material's script sees the event: Material would
     load the same page again. The listener here is for pages without main.html. */
  window.hcBack = function () {
    if (!layer) return false;
    var was = layer;
    layer = null;
    was.closed();
    if (location.href !== was.href) return false;      // another page: Material loads it
    window.scrollTo(0, was.y);
    if (was.focus && was.focus !== document.body) was.focus.focus({ preventScroll: true });
    return true;
  };
  window.addEventListener("popstate", window.hcBack);
  document.addEventListener("keydown", function (event) {
    if (event.repeat && event.keyCode === 13 && event.target.closest(".hc-picture__open, .hc-view")) event.preventDefault();   // OK held down
    if (!layer) return;
    event.stopPropagation();                           // Material's own keys (N: next page) stay out
    if (BACK.indexOf(event.keyCode) < 0) return;
    event.preventDefault();
    var now = layer;                                   // some TVs also go back by themselves: wait for that first
    setTimeout(function () { if (layer === now) closeLayer(); }, 150);
  });
  window.hcLayer = { open: openLayer, close: closeLayer };

  /* ---------- Viewer ---------- */
  var box = make("div", "hc-view"), stage = make("div", "hc-view__stage"), bar = make("div", "hc-view__bar");
  var count = make("span", "hc-view__count");
  var previous = button("‹", TEXT.previous, function () { step(-1); });
  var next = button("›", TEXT.next, function () { step(1); });
  var close = button("×", TEXT.close, closeLayer);
  var large = button("+", TEXT.large, function () { enlarge(!stage.classList.contains("hc-large")); });
  var pictures = [], current = 0;

  function make(tag, name) {
    var node = document.createElement(tag);
    node.className = name;
    return node;
  }
  function button(sign, label, action) {
    var node = make("button", "hc-view__button");
    node.type = "button";
    node.textContent = sign;
    node.title = label;
    node.setAttribute("aria-label", label);
    node.onclick = action;
    return node;
  }
  function draw() {
    var copy = pictures[current].querySelector("img, svg.hc-chart").cloneNode(true);
    copy.removeAttribute("loading");
    stage.innerHTML = "";
    stage.appendChild(copy);
    count.textContent = current + 1 + " / " + pictures.length;
    enlarge(false);
  }
  /* A tall picture is smaller here than on the page: + or Down makes it as wide as the screen, then Up and Down read it. */
  function enlarge(on) {
    stage.classList[on ? "add" : "remove"]("hc-large");
    stage.scrollTop = 0;
    large.textContent = on ? "−" : "+";
    var from = pictures[current].querySelector("img, svg.hc-chart").getBoundingClientRect();
    large.hidden = stage.clientWidth * from.height < stage.clientHeight * from.width * 1.2;
  }
  function step(by) {
    current = (current + by + pictures.length) % pictures.length;
    draw();
  }
  function open(frame) {
    pictures = [].slice.call(document.querySelectorAll(".hc-picture"));
    current = pictures.indexOf(frame);
    previous.hidden = next.hidden = count.hidden = pictures.length < 2;
    draw();
    openLayer(function () {
      box.hidden = false;
      enlarge(false);                                  // the sizes are known only now
      document.documentElement.classList.add("hc-viewing");
      return close;
    }, function () {
      box.hidden = true;
      stage.innerHTML = "";
      document.documentElement.classList.remove("hc-viewing");
    });
  }

  box.hidden = true;
  box.setAttribute("role", "dialog");
  box.setAttribute("aria-modal", "true");
  box.setAttribute("aria-label", TEXT.open);
  [close, next, count, previous, large].forEach(function (node) { bar.appendChild(node); });
  box.appendChild(stage);
  box.appendChild(bar);
  document.body.appendChild(box);
  stage.onclick = function (event) { if (event.target === stage || event.target.nodeName === "svg") closeLayer(); };
  document.addEventListener("focusin", function (event) {
    if (!box.hidden && !box.contains(event.target)) close.focus();
  });
  document.addEventListener("keydown", function (event) {
    if (box.hidden || event.keyCode < 37 || event.keyCode > 40) return;
    event.preventDefault();
    var down = event.keyCode === 40, big = stage.classList.contains("hc-large");
    if (!down && event.keyCode !== 38) { if (pictures.length > 1) step(event.keyCode === 37 ? -1 : 1); }
    else if (!large.hidden && big !== down && (!big || stage.scrollTop < 2)) enlarge(down);
    else stage.scrollTop += stage.clientHeight * (down ? 0.4 : -0.4);
  });

  /* ---------- A button under each picture ---------- */
  function start() {
    [].forEach.call(document.querySelectorAll("article img, article svg.hc-chart"), function (node) {
      if (node.closest("a, .hc-picture, .twemoji")) return;
      var frame = make("span", "hc-picture"), opener = make("button", "hc-picture__open");
      opener.type = "button";
      opener.innerHTML = ICON + TEXT.open;
      node.parentNode.insertBefore(frame, node);
      frame.appendChild(node);
      frame.appendChild(opener);
      frame.onclick = function (event) { if (event.target === frame) return; opener.focus(); open(frame); };
    });
  }
  if (window.document$) window.document$.subscribe(start);      // Material's instant navigation
  else start();
})();
