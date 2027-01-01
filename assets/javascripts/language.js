/* Makes the language menu open the same page in the other language. Both sites have the same paths:
   the Italian one is in it/. Without JavaScript the menu opens the other home page. */
(function () {
  "use strict";
  var here = new URL("../../", document.currentScript.src); // home page of this language
  var italian = document.documentElement.lang === "it";
  var home = { en: italian ? new URL("../", here) : here, it: italian ? here : new URL("it/", here) };
  function start() {
    // The "page not found" page has no twin.
    var title = document.querySelector("article h1");
    if (!title || title.textContent.indexOf("404") === 0 || location.pathname.indexOf(here.pathname) !== 0) return;
    var page = location.pathname.slice(here.pathname.length);
    document.querySelectorAll(".md-select__link[hreflang]").forEach(function (link) {
      var base = home[link.getAttribute("hreflang")];
      if (base) link.href = new URL(page, base).href;
    });
  }
  if (window.document$) window.document$.subscribe(start);
  else document.addEventListener("DOMContentLoaded", start);
})();
