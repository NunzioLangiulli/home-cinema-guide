/* Puts the chart files inside the page, so they follow the light/dark button and show their tips.
   Without JavaScript they stay normal images that follow the system setting. */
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
  function start() {
    document.querySelectorAll('.md-typeset img[src*="assets/charts/"]').forEach(inline);
  }
  if (window.document$) window.document$.subscribe(start);
  else document.addEventListener("DOMContentLoaded", start);
})();
