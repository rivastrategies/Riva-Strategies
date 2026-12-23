(function () {
  'use strict';
  var root = document.documentElement;
  var mq = window.matchMedia('(prefers-reduced-motion: reduce)');
  var lines = document.querySelectorAll('.display__line');
  for (var i = 0; i < lines.length; i++) lines[i].style.setProperty('--dir', lines[i].getAttribute('data-sweep'));

  /* ---------- Pattern 1: Transition As Scroll ---------- */
  var hero = document.getElementById('hero');
  var pin = hero.querySelector('.scroll-hero__pin');
  var ticking = false;
  var lastP = -1;
  function reduced() { return mq.matches; }
  function progress() {
    var r = hero.getBoundingClientRect();
    var dist = hero.offsetHeight - pin.offsetHeight;
    if (dist <= 0) return 0;
    var p = -r.top / dist;
    return p < 0 ? 0 : p > 1 ? 1 : p;
  }
  function render() {
    ticking = false;
    var p = reduced() ? 0 : progress();
    p = Math.round(p * 1000) / 1000;
    if (p !== lastP) { hero.style.setProperty('--p', p); lastP = p; hero.setAttribute('data-progress', p); }
  }
  function request() { if (!ticking) { ticking = true; requestAnimationFrame(render); } }
  window.addEventListener('scroll', request, { passive: true });
  window.addEventListener('resize', request);
  mq.addEventListener && mq.addEventListener('change', function () { lastP = -1; render(); });
  render();

  /* ---------- Pattern 4: Touchable Surface (one module, every [data-wipe]) ---------- */
  function initWipe(wipe) {
    var stage = wipe.querySelector('[data-wipe-stage]');
    var range = wipe.querySelector('[data-wipe-range]');
    var out = wipe.querySelector('[data-wipe-output]');
    var unit = wipe.getAttribute('data-unit') || '';
    var pendingX = null, wipeTick = false;
    function setPos(pct) {
      pct = Math.max(0, Math.min(100, pct));
      var v = Math.round(pct * 10) / 10;
      wipe.style.setProperty('--pos', v + '%');
      wipe.setAttribute('data-pos', v);
      if (Math.round(range.value) !== Math.round(v)) range.value = Math.round(v);
      range.setAttribute('aria-valuetext', Math.round(v) + '% ' + unit);
      out.textContent = Math.round(v) + '%';
    }
    function fromClientX(x) {
      var r = stage.getBoundingClientRect();
      return ((x - r.left) / r.width) * 100;
    }
    function queueX(x) {
      pendingX = x;
      if (!wipeTick) { wipeTick = true; requestAnimationFrame(function () { wipeTick = false; if (pendingX !== null) setPos(fromClientX(pendingX)); }); }
    }
    var dragging = false, startX = 0, startY = 0, axis = null;
    stage.addEventListener('pointerdown', function (e) {
      if (e.pointerType === 'mouse') { queueX(e.clientX); return; }
      dragging = true; axis = null; startX = e.clientX; startY = e.clientY;
    });
    stage.addEventListener('pointermove', function (e) {
      if (e.pointerType === 'mouse') { if (e.buttons === 0 || e.buttons === 1) queueX(e.clientX); return; }
      if (!dragging) return;
      var dx = e.clientX - startX, dy = e.clientY - startY;
      if (axis === null && (Math.abs(dx) > 6 || Math.abs(dy) > 6)) axis = Math.abs(dx) > Math.abs(dy) ? 'x' : 'y';
      if (axis === 'x') { if (e.cancelable) e.preventDefault(); queueX(e.clientX); }
      else if (axis === 'y') dragging = false;
    }, { passive: false });
    function endDrag(e) {
      if (dragging && axis === null && e && e.pointerType !== 'mouse') queueX(e.clientX); /* tap to position */
      dragging = false;
    }
    stage.addEventListener('pointerup', endDrag);
    stage.addEventListener('pointercancel', function () { dragging = false; });
    range.addEventListener('input', function () { setPos(parseFloat(range.value)); });
    setPos(50);
  }
  var wipes = document.querySelectorAll('[data-wipe]');
  for (var w = 0; w < wipes.length; w++) initWipe(wipes[w]);
})();

/* ---------- Concept v3: theme toggle (system preference until the visitor chooses) ---------- */
(function () {
  'use strict';
  var btn = document.getElementById('theme-toggle');
  if (!btn) return;
  var root = document.documentElement;
  var dark = window.matchMedia('(prefers-color-scheme: dark)');
  function current() {
    var t = root.getAttribute('data-theme');
    if (t === 'light' || t === 'dark') return t;
    return dark.matches ? 'dark' : 'light';
  }
  function sync() {
    var isDark = current() === 'dark';
    btn.setAttribute('aria-pressed', isDark ? 'true' : 'false');
    btn.setAttribute('aria-label', isDark ? 'Light Mode' : 'Dark Mode');
  }
  btn.addEventListener('click', function () {
    var next = current() === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    try { localStorage.setItem('rivaaio-theme', next); } catch (e) {}
    sync();
  });
  dark.addEventListener && dark.addEventListener('change', sync);
  sync();
})();
