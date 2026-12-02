/* Sony Villa Ambika 2: light strings, the drive on the map, and the phone booking dock.
   The page works without this file: strings show as a lit CSS tile, the map shows the full route. */
(function () {
  var root = document.documentElement;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var NS = 'http://www.w3.org/2000/svg';
  var hosts = Array.prototype.slice.call(document.querySelectorAll('.string'));

  // Draw a string to its real width: anchors every ~200-240px, seven bulbs per swag.
  function drawString(host) {
    var w = host.clientWidth;
    if (!w) return;
    var n = Math.max(1, Math.round(w / (w < 600 ? 200 : 240)));
    var sw = w / n;
    var svg = document.createElementNS(NS, 'svg');
    svg.setAttribute('viewBox', '0 0 ' + w + ' 86');
    svg.setAttribute('width', w);
    svg.setAttribute('height', 86);
    svg.setAttribute('focusable', 'false');
    var d = 'M0 6';
    for (var i = 0; i < n; i++) d += ' Q' + (i * sw + sw / 2) + ' 62 ' + ((i + 1) * sw) + ' 6';
    var wire = document.createElementNS(NS, 'path');
    wire.setAttribute('d', d);
    wire.setAttribute('class', 'wire');
    svg.appendChild(wire);
    var total = n * 7, k = 0;
    for (var s = 0; s < n; s++) {
      for (var j = 1; j < 8; j++) {
        var t = j / 8, x = s * sw + sw * t, y = 6 + 112 * t * (1 - t);
        var g = document.createElementNS(NS, 'g');
        g.setAttribute('transform', 'translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ')');
        g.style.setProperty('--d', Math.round((k++ / total) * 1200) + 'ms');
        var cap = document.createElementNS(NS, 'line');
        cap.setAttribute('class', 'cap');
        cap.setAttribute('x2', '0');
        cap.setAttribute('y2', '5');
        var bulb = document.createElementNS(NS, 'circle');
        bulb.setAttribute('class', 'bulb');
        bulb.setAttribute('cy', '10');
        bulb.setAttribute('r', '4.6');
        g.appendChild(cap);
        g.appendChild(bulb);
        svg.appendChild(g);
      }
    }
    while (host.firstChild) host.removeChild(host.firstChild);
    host.appendChild(svg);
    host.classList.add('drawn');
  }
  function drawAll() { hosts.forEach(drawString); }

  if (reduce) {
    root.classList.add('lights-on');
    drawAll();
  } else {
    root.classList.add('js');
    drawAll();
    // Switch the header lights on once the dim string has painted; the timer covers browsers that hold back frames.
    var on = function () { root.classList.add('lights-on'); };
    requestAnimationFrame(function () { requestAnimationFrame(on); });
    setTimeout(on, 160);
  }

  // Language: remember every explicit choice (chooser or toggle) so "/" opens the right page next time.
  function remember(v) { try { localStorage.setItem('sv-lang', v); } catch (e) {} }
  Array.prototype.forEach.call(document.querySelectorAll('.langs a[hreflang]'), function (a) {
    a.addEventListener('click', function () { remember(a.getAttribute('hreflang')); });
  });
  var chooser = document.querySelector('.chooser');
  if (chooser && root.classList.contains('choosing')) {
    var behind = Array.prototype.filter.call(document.body.children, function (el) { return el !== chooser && el.tagName !== 'SCRIPT'; });
    behind.forEach(function (el) { el.setAttribute('inert', ''); });
    var close = function () {
      root.classList.add('chosen');
      behind.forEach(function (el) { el.removeAttribute('inert'); });
      setTimeout(function () { root.classList.remove('choosing', 'chosen'); }, reduce ? 0 : 450);
    };
    chooser.addEventListener('click', function (e) {
      var a = e.target.closest ? e.target.closest('a[hreflang]') : null;
      if (!a) return;
      e.preventDefault();
      var v = a.getAttribute('hreflang');
      remember(v);
      if (v === 'en') close(); else location.replace(a.getAttribute('href'));
    });
    chooser.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
  }

  var timer;
  window.addEventListener('resize', function () {
    clearTimeout(timer);
    timer = setTimeout(drawAll, 150);
  });

  // The drive: a car follows the route; each turn and its step light up as it passes.
  var map = document.querySelector('.map');
  var stepsList = document.querySelector('.route-steps');
  if (map && stepsList && !reduce) {
    var drawn = map.querySelector('.route-done');
    var inner = map.querySelector('.route-inner');
    var path = map.querySelector('.route-motion');
    var outerFrac = parseFloat(path.getAttribute('data-outer')) || 1;
    var car = map.querySelector('.car');
    var turns = Array.prototype.slice.call(map.querySelectorAll('.turn'));
    var steps = Array.prototype.slice.call(stepsList.querySelectorAll('li'));
    var replay = document.querySelector('.replay');
    var svg = map.querySelector('svg');
    var vb = svg.viewBox.baseVal;
    var len = path.getTotalLength();
    var stops = steps.map(function (li) { return parseFloat(li.getAttribute('data-at')) || 0; });
    // Time plan: each stretch gets its own duration, with a short pause at every turn.
    // Each stretch gets time in proportion to its length (within bounds), with a pause at every turn.
    var marks = stops.slice();
    if (marks[marks.length - 1] < 1) marks.push(1);
    var pause = 450;
    var plan = [], t0 = 0;
    for (var i = 0; i < marks.length - 1; i++) {
      var leg = Math.max(900, Math.min(3000, 600 + 5200 * (marks[i + 1] - marks[i])));
      plan.push({ start: t0, end: t0 + leg, from: marks[i], to: marks[i + 1] });
      t0 += leg + pause;
    }
    var duration = t0 - pause;
    var ease = function (x) { return x < 0.5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2; };

    function progressAt(ms) {
      for (var i = 0; i < plan.length; i++) {
        var p = plan[i];
        if (ms < p.start) return plan[i - 1] ? plan[i - 1].to : 0;
        if (ms <= p.end) return p.from + (p.to - p.from) * ease((ms - p.start) / (p.end - p.start));
      }
      return 1;
    }
    function place(p) {
      var at = Math.max(0, Math.min(len, p * len));
      var a = path.getPointAtLength(at);
      var b = path.getPointAtLength(Math.min(len, at + 4));
      if (at + 4 > len) { b = a; a = path.getPointAtLength(Math.max(0, at - 4)); }
      var dx = b.x - a.x, dy = b.y - a.y, dl = Math.hypot(dx, dy) || 1;
      var ang = Math.atan2(dy, dx) * 180 / Math.PI;
      // Keep left, as traffic does in India: shift the car ~5px to the left of its direction of travel.
      var k = 5 * vb.width / (map.clientWidth || vb.width);
      var px = (p === 1 ? b.x : a.x) + (dy / dl) * k, py = (p === 1 ? b.y : a.y) - (dx / dl) * k;
      car.style.left = (100 * px / vb.width) + '%';
      car.style.top = (100 * py / vb.height) + '%';
      car.style.transform = 'rotate(' + ang.toFixed(1) + 'deg)';
      drawn.style.strokeDashoffset = String(1 - Math.min(1, p / outerFrac));
      if (inner) inner.classList.toggle('lit', p >= outerFrac - 0.001);
      turns.forEach(function (el) { el.classList.toggle('lit', p >= parseFloat(el.getAttribute('data-at')) - 0.001); });
      var cur = 0;
      steps.forEach(function (li, k) { if (p >= stops[k] - 0.001) cur = k; li.classList.toggle('lit', p >= stops[k] - 0.001); });
      steps.forEach(function (li, k) { if (k === cur) li.setAttribute('aria-current', 'step'); else li.removeAttribute('aria-current'); });
    }
    var raf, startTs;
    function frame(ts) {
      if (startTs === undefined) startTs = ts;
      var ms = ts - startTs;
      place(progressAt(ms));
      if (ms < duration) raf = requestAnimationFrame(frame);
      else { place(1); car.classList.add('parked'); if (replay) replay.hidden = false; }
    }
    function play() {
      cancelAnimationFrame(raf);
      startTs = undefined;
      car.classList.remove('parked');
      place(0);
      raf = requestAnimationFrame(frame);
    }
    map.classList.add('armed');
    stepsList.classList.add('armed');
    place(0);
    if (replay) replay.addEventListener('click', play);
    if ('IntersectionObserver' in window) {
      var seen = new IntersectionObserver(function (entries) {
        if (entries.some(function (e) { return e.isIntersecting; })) { seen.disconnect(); play(); }
      }, { threshold: 0.45 });
      seen.observe(map);
    } else {
      play();
    }
  }

  // Video strip: play a clip only while it is on screen; tap, Space or Enter pauses or resumes it.
  // Owner's call: clips always play on their own (muted, looping), whatever the motion setting; tap pauses.
  var clips = Array.prototype.slice.call(document.querySelectorAll('.clip video, .tour-film video'));
  if (clips.length && 'IntersectionObserver' in window) {
    var toggle = function (v) { if (v.paused) { var p = v.play(); if (p && p.catch) p.catch(function () {}); v.dataset.user = ''; } else { v.pause(); v.dataset.user = 'paused'; } };
    clips.forEach(function (v) {
      v.removeAttribute('controls');
      v.tabIndex = 0;
      v.addEventListener('click', function () { toggle(v); });
      v.addEventListener('keydown', function (e) { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); toggle(v); } });
    });
    var vio = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        var v = e.target;
        if (e.isIntersecting && v.dataset.user !== 'paused') {
          v.preload = 'auto';
          var p = v.play();
          // If the browser refuses autoplay (e.g. iPhone Low Power Mode), show its play button instead.
          if (p && p.catch) p.catch(function () { v.setAttribute('controls', ''); });
        }
        else if (!e.isIntersecting) v.pause();
      });
    }, { threshold: 0.25, rootMargin: '200px 0px' });
    clips.forEach(function (v) { vio.observe(v); });
  }

  // Phone dock: show it only while none of the page's own booking buttons, or the footer, are on screen.
  var dock = document.querySelector('.dock');
  if (!dock || !('IntersectionObserver' in window)) return;
  var watched = Array.prototype.slice.call(document.querySelectorAll('.act, .how .wa, .foot'));
  var visible = new Set();
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) visible.add(e.target); else visible.delete(e.target);
    });
    var show = visible.size === 0;
    dock.classList.toggle('show', show);
    dock.setAttribute('aria-hidden', show ? 'false' : 'true');
    dock.tabIndex = show ? 0 : -1;
  });
  watched.forEach(function (el) { io.observe(el); });
})();
