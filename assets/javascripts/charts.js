/* Puts the chart files inside the page, so they follow the light/dark button and show their tips.
   Without JavaScript they stay normal images that follow the system setting.
   It also names the cells of wide tables, which a phone shows as blocks (extra.css). */
(function () {
  "use strict";
  function inline(img) {
    fetch(img.src).then(function (r) {
      if (!r.ok) throw new Error(r.status);
      return r.text();
    }).then(function (source) {
      var svg = new DOMParser().parseFromString(source, "image/svg+xml").documentElement;
      if (svg.nodeName !== "svg" || !img.isConnected) return;
      svg.setAttribute("aria-label", img.alt);
      img.replaceWith(document.importNode(svg, true));
    }).catch(function () { /* keep the image */ });
  }
  function label(table) {
    var heads = table.querySelectorAll("thead th");
    if (heads.length < 4) return;
    table.setAttribute("data-stack", "");   // not a class: the table styles use table:not([class])
    table.querySelectorAll("tbody td").forEach(function (cell) {
      var name = heads[cell.cellIndex].textContent.trim();
      if (name) cell.setAttribute("data-label", name);
    });
  }
  function start() {
    document.querySelectorAll("article table:not([data-tv-table])").forEach(label);
    document.querySelectorAll('.md-typeset img[src*="assets/charts/"]').forEach(inline);
  }
  if (window.document$) window.document$.subscribe(start);
  else document.addEventListener("DOMContentLoaded", start);
})();
