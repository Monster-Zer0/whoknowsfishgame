(function () {
  'use strict';
  var DATA = /*DATA*/{};
  function $(id) { return document.getElementById(id); }
  function fmt(v) { return v.toLocaleString('en-US'); }

  // ---- shared tooltip for chart marks
  var tip = document.createElement('div');
  tip.className = 'tip';
  tip.hidden = true;
  var tipB = document.createElement('b');
  var tipS = document.createElement('span');
  tip.appendChild(tipB); tip.appendChild(tipS);
  document.body.appendChild(tip);
  function showTip(el, x, y) {
    var parts = (el.getAttribute('data-tip') || '').split('|');
    tipB.textContent = parts[0] || '';
    tipS.textContent = parts[1] || '';
    tip.hidden = false;
    var w = tip.offsetWidth, h = tip.offsetHeight;
    var vw = document.documentElement.clientWidth;
    var left = Math.min(Math.max(8, x + 14), vw - w - 8);
    var top = y - h - 12;
    if (top < 8) top = y + 18;
    tip.style.left = left + 'px';
    tip.style.top = top + 'px';
  }
  function hideTip() { tip.hidden = true; }
  document.addEventListener('pointermove', function (ev) {
    var el = ev.target.closest ? ev.target.closest('[data-tip]') : null;
    if (el) showTip(el, ev.clientX, ev.clientY); else hideTip();
  });
  document.addEventListener('focusin', function (ev) {
    var el = ev.target.closest ? ev.target.closest('[data-tip]') : null;
    if (!el) { hideTip(); return; }
    var r = el.getBoundingClientRect();
    showTip(el, r.left + r.width / 2, r.top);
  });
  document.addEventListener('focusout', hideTip);
  window.addEventListener('scroll', hideTip, { passive: true });

  // ---- chapter nav: mark the chapter in view
  var links = Array.prototype.slice.call(document.querySelectorAll('.chapnav a'));
  var nav = document.querySelector('.chapnav');
  if ('IntersectionObserver' in window && links.length) {
    var byId = {};
    links.forEach(function (a) { byId[a.getAttribute('href').slice(1)] = a; });
    var current = null;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var a = byId[en.target.id];
        if (!a || a === current) return;
        if (current) current.classList.remove('is-here');
        a.classList.add('is-here');
        current = a;
        var target = a.offsetLeft - (nav.clientWidth - a.offsetWidth) / 2;
        nav.scrollTo({ left: Math.max(0, target), behavior: 'auto' });
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    Object.keys(byId).forEach(function (id) { var s = $(id); if (s) io.observe(s); });
  }

  // ---- chaos dial
  var range = $('tier-range');
  if (range) {
    var SC = 205 / 2250;
    var setTier = function () {
      var t = +range.value, d = DATA.tiers[t], reach = 150 + 60 * t, warn = reach * 3;
      $('tier-out').textContent = t;
      $('tier-waiver').textContent = d[0];
      $('tier-weather').textContent = d[1];
      $('tier-creat').textContent = d[2];
      $('tier-mut').textContent = d[3] + '%';
      $('tier-size').textContent = '×' + d[4];
      $('tier-reach').textContent = fmt(reach) + ' m';
      $('tier-warn').textContent = 'at least ' + fmt(warn) + ' m';
      $('tier-reach-ring').setAttribute('r', (reach * SC).toFixed(1));
      $('tier-warn-ring').setAttribute('r', (warn * SC).toFixed(1));
      var skiff = t === 0 ? 'nothing to see at tier 0'
        : reach >= 1000 ? 'in it'
        : warn >= 1000 ? 'sees it coming'
        : 'cannot see it yet';
      $('tier-skiff').textContent = skiff;
      $('tier-note').textContent = t === 0 ? 'Tier 0: real fish, fair weather, nothing follows you.'
        : t < 3 ? 'Below tier 3 there is no storm cell yet. Your tier shows on your pennant and on radar.'
        : 'From tier 3 a weather cell forms over you and travels with you.';
    };
    range.addEventListener('input', setTier);
    setTier();
  }

  // ---- indexed paint
  var root = $('paint-root'), psvg = $('paint-svg');
  if (root && psvg) {
    var cells = Array.prototype.slice.call(psvg.querySelectorAll('.sprite-cell'));
    var original = cells.map(function (c) { return +c.getAttribute('data-i'); });
    var ink = 2, drawing = false;
    var setPalette = function (k) {
      DATA.palettes[k][1].forEach(function (c, i) { root.style.setProperty('--p' + i, c); });
      DATA.palettes.forEach(function (_, i) { $('paint-pal-' + i).setAttribute('aria-pressed', i === k ? 'true' : 'false'); });
    };
    var paint = function (el) {
      if (!el || !el.classList || !el.classList.contains('sprite-cell')) return;
      el.setAttribute('data-i', ink);
      el.style.fill = 'var(--p' + ink + ')';
    };
    DATA.palettes.forEach(function (_, i) { $('paint-pal-' + i).addEventListener('click', function () { setPalette(i); }); });
    Array.prototype.forEach.call($('paint-swatches').children, function (b) {
      b.addEventListener('click', function () {
        ink = +b.getAttribute('data-i');
        Array.prototype.forEach.call($('paint-swatches').children, function (o) { o.setAttribute('aria-pressed', o === b ? 'true' : 'false'); });
      });
    });
    psvg.addEventListener('pointerdown', function (ev) { drawing = true; paint(ev.target); ev.preventDefault(); });
    psvg.addEventListener('pointermove', function (ev) { if (drawing) paint(document.elementFromPoint(ev.clientX, ev.clientY)); });
    window.addEventListener('pointerup', function () { drawing = false; });
    $('paint-reset').addEventListener('click', function () {
      cells.forEach(function (c, i) {
        c.setAttribute('data-i', original[i]);
        c.style.fill = original[i] < 0 ? 'transparent' : 'var(--p' + original[i] + ')';
      });
      setPalette(0);
    });
  }

  // ---- scorecard weights
  var sliders = [0, 1, 2, 3, 4, 5, 6, 7].map(function (i) { return $('w-' + i); });
  if (sliders[0]) {
    var nopc = $('score-nopc');
    var recompute = function () {
      var w = sliders.map(function (s) { return +s.value; });
      var sum = w.reduce(function (a, b) { return a + b; }, 0) || 1;
      var totals = DATA.engines.map(function (name, j) {
        var t = 0;
        for (var i = 0; i < 8; i++) {
          var s = DATA.scores[i][j];
          if (nopc.checked && i === 3 && name === 'Unity') s = 1;
          t += w[i] * s / 5;
        }
        return t * 100 / sum;
      });
      var best = Math.max.apply(null, totals);
      totals.forEach(function (t, j) {
        $('score-bar-' + j).style.width = t.toFixed(1) + '%';
        $('score-val-' + j).textContent = Math.round(t);
        $('score-name-' + j).style.fontWeight = Math.abs(t - best) < 0.05 ? '600' : '400';
      });
      var lead = DATA.engines.filter(function (_, j) { return Math.abs(totals[j] - best) < 0.05; });
      $('score-lead').textContent = 'Leads: ' + lead.join(' and ');
      sliders.forEach(function (s, i) { $('w-' + i + '-out').textContent = s.value; });
    };
    var setWeights = function (arr) { sliders.forEach(function (s, i) { s.value = arr[i]; }); recompute(); };
    sliders.forEach(function (s) { s.addEventListener('input', recompute); });
    nopc.addEventListener('change', recompute);
    $('score-mine').addEventListener('click', function () { nopc.checked = false; setWeights(DATA.weights); });
    $('score-tilt').addEventListener('click', function () { setWeights([10, 10, 10, 30, 20, 5, 10, 5]); });
    recompute();
  }
})();
