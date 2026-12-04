(function () {
  // First visit only: send Arabic-language phones to the Arabic page. A choice made with the switch is remembered.
  try {
    var saved = localStorage.getItem("odysseus-lang");
    if (!saved && document.documentElement.lang !== "ar" && (navigator.language || "").toLowerCase().indexOf("ar") === 0) { location.replace("/ar/"); return; }
    [].forEach.call(document.querySelectorAll("[data-set-lang]"), function (a) {
      a.addEventListener("click", function () { try { localStorage.setItem("odysseus-lang", a.getAttribute("data-set-lang")); } catch (e) {} });
    });
  } catch (e) {}
  // The header gets a hairline once the page scrolls.
  var top = document.querySelector("header.top");
  function onScroll() { if (top) top.classList.toggle("scrolled", window.scrollY > 8); }
  window.addEventListener("scroll", onScroll, { passive: true }); onScroll();
  // A tie timer that ticks, like the one in the app.
  var clock = document.getElementById("clock");
  if (clock) {
    var left = 23 * 3600 + 41 * 60;
    var two = function (n) { return (n < 10 ? "0" : "") + n; };
    var paint = function () { clock.textContent = two(Math.floor(left / 3600)) + ":" + two(Math.floor(left % 3600 / 60)) + ":" + two(left % 60); };
    paint();
    if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches) setInterval(function () { left = left > 0 ? left - 1 : 0; paint(); }, 1000);
  }
  // Things ease in as they reach the screen.
  var items = [].slice.call(document.querySelectorAll(".rv"));
  if (!("IntersectionObserver" in window)) { items.forEach(function (n) { n.classList.add("in"); }); return; }
  var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }); }, { threshold: .12, rootMargin: "0px 0px -6% 0px" });
  items.forEach(function (n) { io.observe(n); });
})();
