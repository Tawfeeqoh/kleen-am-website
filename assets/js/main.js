/* KLEEN AM! shared behaviour: mobile nav, footer year, FAQ is native <details>. */
document.addEventListener('DOMContentLoaded', function () {
  var btn = document.querySelector('.hamburger');
  var nav = document.getElementById('mainNav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { nav.classList.remove('open'); });
    });
  }
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
});
function formatNaira(n) { return '₦' + Number(n).toLocaleString('en-NG'); }

/* Hero video: respect reduced motion, pause when off-screen */
document.addEventListener('DOMContentLoaded', function () {
  var v = document.querySelector('.hero-video-media');
  if (!v) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { v.removeAttribute('autoplay'); v.pause(); return; }
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { v.play().catch(function(){}); } else { v.pause(); } });
    }, { threshold: 0.15 }).observe(v);
  }
});
