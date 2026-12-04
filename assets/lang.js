// First visit only: send Arabic-language phones to the Arabic page. A choice made with the switch is remembered.
(function () {
  try {
    var saved = localStorage.getItem("odysseus-lang");
    var onAr = document.documentElement.lang === "ar";
    if (!saved && !onAr && (navigator.language || "").toLowerCase().indexOf("ar") === 0) { location.replace("/ar/"); return; }
    [].forEach.call(document.querySelectorAll("[data-set-lang]"), function (a) {
      a.addEventListener("click", function () { try { localStorage.setItem("odysseus-lang", a.getAttribute("data-set-lang")); } catch (e) {} });
    });
  } catch (e) {}
})();
