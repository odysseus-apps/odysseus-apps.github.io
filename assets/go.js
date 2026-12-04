// Forwards a pairing or untie link into the Odysseus app. The part after "#" never leaves this phone.
(function () {
  var mode = document.body.getAttribute("data-mode");
  var raw = (location.hash || "").slice(1);
  try { raw = decodeURIComponent(raw); } catch (e) {}
  var ok = mode === "pair" ? /^[A-Za-z0-9_-]{144}$/.test(raw) : /^[0-9]{6}$/.test(raw);
  var ar = (navigator.language || "").toLowerCase().indexOf("ar") === 0;
  var root = document.documentElement;
  root.lang = ar ? "ar" : "en"; root.dir = ar ? "rtl" : "ltr";
  [].forEach.call(document.querySelectorAll("[data-l]"), function (n) { n.hidden = n.getAttribute("data-l") !== root.lang; });
  var android = /Android/i.test(navigator.userAgent);
  var state = !android ? "desktop" : ok ? "ok" : "bad";
  [].forEach.call(document.querySelectorAll("[data-s]"), function (n) { n.hidden = n.getAttribute("data-s") !== state; });
  if (state !== "ok") return;
  var path = (mode === "pair" ? "pair/" : "untie/") + raw;
  var fallback = "https://github.com/odysseus-apps/odysseus-android/releases/latest";
  var intent = "intent://" + path + "#Intent;scheme=odysseus;package=app.odysseus;S.browser_fallback_url=" + encodeURIComponent(fallback) + ";end";
  var btn = document.getElementById("open");
  btn.href = intent;
  // Keep the secret out of the address bar once it has been read.
  try { history.replaceState(null, "", location.pathname); } catch (e) {}
})();
