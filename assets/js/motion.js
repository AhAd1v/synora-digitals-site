// motion.js — light motion for the content pages. No dependencies.
// 1. Scroll reveal: blocks below the fold rise in as they reach the screen,
//    siblings one after another. Anything already on screen at load is left
//    alone, so nothing flashes or hides.
// 2. FAQ (homepage <details>): opens and closes with a smooth height change,
//    the answer fades in, and opening one closes the other.
// Everything works without it; reduced-motion users get none of it.
(function () {
  if (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var EASE = "cubic-bezier(.2,.7,.2,1)";

  // ── 1. Scroll reveal ──
  var SEL = [
    ".v-sec .v-h2", ".v-sec .v-lead", ".prin li", ".v-steps li", ".never span",
    ".qa li", ".rel a", ".fact", ".v-cta > *", ".faq-sec .sec-title", ".faq details"
  ].join(",");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.classList.add("in");
        io.unobserve(e.target);
      });
    }, { rootMargin: "0px 0px -8% 0px" });
    var fold = innerHeight;
    document.querySelectorAll(SEL).forEach(function (el) {
      if (el.getBoundingClientRect().top < fold) return;
      var i = 0, s = el;
      while ((s = s.previousElementSibling)) if (s.matches(SEL)) i++;
      el.style.setProperty("--rv-d", Math.min(i, 6) * 70 + "ms");
      el.classList.add("rv");
      io.observe(el);
    });
  }

  // ── 2. FAQ accordion ──
  function run(d, from, to, done) {
    if (d._a) d._a.cancel();
    d.style.overflow = "hidden";
    d._a = d.animate({ height: [from + "px", to + "px"] }, { duration: 340, easing: EASE });
    d._a.onfinish = function () { d._a = null; d.style.overflow = ""; if (done) done(); };
  }
  function closed(d) { return d.querySelector("summary").offsetHeight + (d.offsetHeight - d.clientHeight); }
  function open(d) {
    var from = d.offsetHeight;
    d.open = true; d.classList.remove("closing");
    run(d, from, d.offsetHeight);
    var p = d.querySelector("p");
    if (p) p.animate({ opacity: [0, 1], transform: ["translateY(-6px)", "none"] },
                     { duration: 320, delay: 60, easing: EASE, fill: "backwards" });
  }
  function shut(d) {
    var from = d.offsetHeight;
    d.classList.add("closing");
    run(d, from, closed(d), function () { d.open = false; d.classList.remove("closing"); });
  }
  document.querySelectorAll(".faq").forEach(function (faq) {
    faq.querySelectorAll("details").forEach(function (d) {
      d.querySelector("summary").addEventListener("click", function (ev) {
        ev.preventDefault();
        if (d.open && !d.classList.contains("closing")) return shut(d);
        faq.querySelectorAll("details[open]:not(.closing)").forEach(function (o) { if (o !== d) shut(o); });
        open(d);
      });
    });
  });
})();
