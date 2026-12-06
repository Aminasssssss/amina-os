/* amina.os main page script.
   - All visible strings come from the #i18n JSON block; output uses textContent only.
   - Each feature runs in its own guarded block, so one missing element cannot stop the others.
   - The contact form is set up first because it is the most important feature. */
(function () {
  'use strict';
  if (location.hash) { var de0 = document.documentElement; de0.style.scrollBehavior = 'auto'; addEventListener('load', function () { setTimeout(function () { de0.style.scrollBehavior = ''; }, 400); }); }
  var root = document.documentElement;
  root.classList.add('js');
  var T;
  try { T = JSON.parse(document.getElementById('i18n').textContent); } catch (e) { T = {}; }
  var UI = T.ui || {};
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = matchMedia('(pointer: fine)').matches;
  /* Test mode: automated browsers get a still page (no intro, everything revealed) unless ?anim=1 is in the URL. */
  var bot = navigator.webdriver && !/[?&]anim=1/.test(location.search);
  var canIO = 'IntersectionObserver' in window && !bot;
  var EMAIL = (T.email_user || '') + '@' + (T.email_domain || '');
  function $(id) { return document.getElementById(id); }
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function store(k, v) { try { localStorage.setItem(k, v); } catch (e) { } }
  function safe(name, fn) { try { fn(); } catch (e) { if (window.console) console.error('[amina.os] ' + name + ' failed', e); } }
  function onView(el, fn, threshold) {
    if (!el) return;
    if (!canIO) { fn(); return; }
    var o = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { o.disconnect(); fn(); } }, { threshold: threshold || .3 });
    o.observe(el);
  }
  function selectText(el) { try { var r = document.createRange(); r.selectNodeContents(el); var s = getSelection(); s.removeAllRanges(); s.addRange(r); } catch (e) { } }
  function copyText(text, btn, selectEl) {
    var reset = btn.dataset.label || btn.textContent; btn.dataset.label = reset;
    function back() { setTimeout(function () { btn.textContent = reset; }, 1500); }
    function ok() { btn.textContent = UI.copied; back(); }
    function fail() { if (selectEl) selectText(selectEl); btn.textContent = UI.selected; back(); }
    try { navigator.clipboard.writeText(text).then(ok, fail); } catch (e) { fail(); }
  }

  /* ---------- email: assembled at runtime so the address is not plain text for scrapers ---------- */
  safe('email', function () { document.querySelectorAll('.js-email').forEach(function (el) { el.textContent = EMAIL; }); });

  /* ---------- contact form: validate in the browser, then prepare a mailto link ---------- */
  var C = T.contact || {};
  var F = window.AminaForm;
  function validate(v) { return F.validate(v, C); }
  window.__aminaValidate = validate; /* used by tests/test_browser.py T11; holds no data */
  safe('form', function () {
    var form = $('letter'); if (!form) return;
    var fields = { name: $('f-name'), email: $('f-email'), message: $('f-msg') };
    var errs = { name: $('e-name'), email: $('e-email'), message: $('e-msg') };
    var lastBody = '';
    function values() { return { name: fields.name.value.trim(), email: fields.email.value.trim(), message: fields.message.value.trim(), topic: $('f-topic').value }; }
    function showErr(k, msg) { var f = fields[k], e = errs[k]; if (msg) { f.setAttribute('aria-invalid', 'true'); e.textContent = msg; e.hidden = false; } else { f.removeAttribute('aria-invalid'); e.textContent = ''; e.hidden = true; } }
    fields.message.addEventListener('input', function () { $('msgCount').textContent = fields.message.value.length; });
    Object.keys(fields).forEach(function (k) { fields[k].addEventListener('blur', function () { if (fields[k].getAttribute('aria-invalid')) showErr(k, validate(values())[k]); }); });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = values(), r = validate(v), first = null;
      Object.keys(fields).forEach(function (k) { showErr(k, r[k]); if (r[k] && !first) first = fields[k]; });
      $('errSum').hidden = !first; $('okBox').hidden = true;
      if (first) { first.focus(); return; }
      var mail = F.mailto(EMAIL, C.subject_prefix, v), href = mail.href;
      lastBody = mail.body;
      var okMail = $('okMail'); okMail.setAttribute('href', href);
      $('okBox').hidden = false; okMail.focus();
      location.href = href;
    });
    $('okCopy').addEventListener('click', function () { copyText(lastBody, this, null); });
  });

  /* ---------- copy email ---------- */
  safe('copy', function () { $('copyEm').addEventListener('click', function () { copyText(EMAIL, this, $('em')); }); });

  /* ---------- language links: remember the choice and keep the section that is on screen ---------- */
  safe('langs', function () {
    var ids = [].slice.call(document.querySelectorAll('.nav a[href^="#"]')).map(function (a) { return a.getAttribute('href').slice(1); });
    function currentSection() {
      var best = '';
      var line = Math.min(innerHeight * .35, 300);
      ids.forEach(function (id) { var el = $(id); if (el && el.getBoundingClientRect().top <= line) best = id; });
      return best;
    }
    document.querySelectorAll('.langs a[data-lang]').forEach(function (a) {
      a.addEventListener('click', function () {
        store('lang', a.dataset.lang);
        var sec = currentSection();
        if (sec) a.setAttribute('href', a.getAttribute('href').split('#')[0] + '#' + sec);
      });
    });
  });

  /* ---------- flash and star trail (pointer devices only) ---------- */
  function flash(el) { if (!el || reduce) return; el.classList.remove('flash'); void el.offsetWidth; el.classList.add('flash'); }
  safe('trail', function () {
    if (!fine) return;
    document.querySelectorAll('.flashable').forEach(function (el) { var last = 0; el.addEventListener('mouseenter', function () { var n = Date.now(); if (n - last > 900) { last = n; flash(el); } }); });
    if (reduce) return;
    var lt = 0, cols = ['#FF4FA8', '#F6E83A', '#FFC6E3', '#C8F23A', '#fff'], gl = ['✦', '★', '✧'];
    addEventListener('pointermove', function (e) {
      var n = performance.now(); if (n - lt < 45) return; lt = n;
      var s = document.createElement('span'); s.className = 'trail'; s.setAttribute('aria-hidden', 'true');
      s.textContent = gl[(Math.random() * 3) | 0]; s.style.left = e.clientX + 'px'; s.style.top = e.clientY + 'px';
      s.style.color = cols[(Math.random() * cols.length) | 0]; s.style.fontSize = (10 + Math.random() * 12) + 'px';
      document.body.appendChild(s); setTimeout(function () { s.remove(); }, 800);
    }, { passive: true });
  });

  /* ---------- polaroid desk with throw physics ---------- */
  var desk = $('desk');
  safe('desk', function () {
    var z = 10, moving = false;
    var S = [].slice.call(desk.querySelectorAll('.pol')).map(function (el) { return { el: el, x: 0, y: 0, vx: 0, vy: 0, r: +el.dataset.r || 0, drag: false }; });
    S.forEach(function (s, i) { s.d = 0; s.dd = [6, 30, 16, 40, 2, 24, 34, 12][i % 8]; });
    function apply(s) { s.el.style.transform = 'translate3d(' + s.x.toFixed(1) + 'px,' + s.y.toFixed(1) + 'px,' + s.d + 'px) rotate(' + s.r.toFixed(2) + 'deg)'; }
    function layout() {
      var W = desk.clientWidth, H = desk.clientHeight, m = W < 700;
      /* on phones the headline sits under the photos: keep every photo above it, also on short screens */
      var txt = desk.parentNode.querySelector('.hero-txt'), limit = m && txt ? txt.getBoundingClientRect().top - desk.getBoundingClientRect().top - 8 : Infinity;
      S.forEach(function (s) {
        var px = +(m ? s.el.dataset.mx : s.el.dataset.x), py = +(m ? s.el.dataset.my : s.el.dataset.y), h = s.el.offsetHeight;
        s.x = px / 100 * W - s.el.offsetWidth / 2; s.y = py / 100 * H - h / 2;
        if (s.y + h > limit) s.y = Math.max(-h * .2, limit - h);
        s.vx = s.vy = 0; s.r = +s.el.dataset.r || 0; apply(s);
      });
    }
    function bounds(s) {
      var W = desk.clientWidth, H = desk.clientHeight, w = s.el.offsetWidth, h = s.el.offsetHeight, minX = -w * .35, maxX = W - w * .65, minY = -h * .2, maxY = H - h * .55;
      if (s.x < minX) { s.x = minX; s.vx = Math.abs(s.vx) * .55; } if (s.x > maxX) { s.x = maxX; s.vx = -Math.abs(s.vx) * .55; }
      if (s.y < minY) { s.y = minY; s.vy = Math.abs(s.vy) * .55; } if (s.y > maxY) { s.y = maxY; s.vy = -Math.abs(s.vy) * .55; }
    }
    function tick() {
      var any = false;
      S.forEach(function (s) { if (s.drag) return; if (Math.abs(s.vx) > .08 || Math.abs(s.vy) > .08) { any = true; s.x += s.vx; s.y += s.vy; s.vx *= .93; s.vy *= .93; s.r = clamp(s.r + s.vx * .12, -28, 28); bounds(s); apply(s); } });
      if (any) requestAnimationFrame(tick); else moving = false;
    }
    function kick() { if (!moving) { moving = true; requestAnimationFrame(tick); } }
    S.forEach(function (s) {
      var el = s.el, ox, oy, lx, ly, lt2, dist;
      el.addEventListener('pointerdown', function (e) {
        if (e.button > 0) return; e.preventDefault(); s.drag = true; el.setPointerCapture(e.pointerId); el.style.zIndex = ++z;
        var b = desk.getBoundingClientRect(); ox = e.clientX - b.left - s.x; oy = e.clientY - b.top - s.y; lx = e.clientX; ly = e.clientY; lt2 = performance.now(); dist = 0; s.vx = s.vy = 0;
        el.style.filter = 'drop-shadow(0 18px 24px rgba(0,0,0,.35))';
      });
      el.addEventListener('pointermove', function (e) {
        if (!s.drag) return;
        var b = desk.getBoundingClientRect(), n = performance.now(), dt = Math.max(n - lt2, 1), dx = e.clientX - lx, dy = e.clientY - ly;
        dist += Math.abs(dx) + Math.abs(dy); s.vx = s.vx * .4 + (dx / dt * 16) * .6; s.vy = s.vy * .4 + (dy / dt * 16) * .6; lx = e.clientX; ly = e.clientY; lt2 = n;
        s.x = e.clientX - b.left - ox; s.y = e.clientY - b.top - oy; s.r = clamp(s.r + dx * .05, -28, 28); apply(s);
      });
      function up() { if (!s.drag) return; s.drag = false; el.style.filter = ''; if (dist < 6) { flash(el.querySelector('.flashable')); s.vx = s.vy = 0; return; } if (performance.now() - lt2 > 80 || reduce) { s.vx = s.vy = 0; } kick(); }
      el.addEventListener('pointerup', up); el.addEventListener('pointercancel', up);
    });
    $('shuffle').addEventListener('click', function () { S.forEach(function (s) { s.vx = (Math.random() - .5) * 60; s.vy = (Math.random() - .5) * 50; s.el.style.zIndex = ++z; }); if (reduce) layout(); else kick(); });
    var lw = innerWidth; addEventListener('resize', function () { if (Math.abs(innerWidth - lw) > 40) { lw = innerWidth; layout(); } });
    layout(); if (document.fonts && document.fonts.ready) document.fonts.ready.then(layout);
    /* 3D parallax: the desk tilts towards the pointer; photos sit at different heights above it */
    if (!fine || reduce) return;
    var hero = $('top'), htxt = hero.querySelector('.hero-txt'), hr = 0, he = null;
    desk.classList.add('d3'); hero.classList.add('p3d'); S.forEach(function (s) { s.d = s.dd; apply(s); });
    function still() { return S.some(function (s) { return s.drag; }); }
    hero.addEventListener('pointermove', function (e) {
      he = e; if (hr) return;
      hr = requestAnimationFrame(function () {
        hr = 0; if (still()) return;
        var b = hero.getBoundingClientRect(), px = (he.clientX - b.left) / b.width - .5, py = (he.clientY - b.top) / b.height - .5;
        desk.style.transform = 'rotateX(' + (-py * 7).toFixed(2) + 'deg) rotateY(' + (px * 9).toFixed(2) + 'deg)';
        htxt.style.transform = 'translate3d(' + (-px * 14).toFixed(1) + 'px,' + (-py * 10).toFixed(1) + 'px,0)';
      });
    }, { passive: true });
    hero.addEventListener('pointerleave', function () { desk.style.transform = ''; htxt.style.transform = ''; });
    desk.addEventListener('pointerdown', function () { desk.style.transform = ''; }, true);
  });

  /* ---------- 3D: the three posters open like a triptych while scrolling in ---------- */
  safe('triptych', function () {
    var tp = document.querySelector('.posters');
    if (reduce) return;
    tp.classList.add('hinge');
    function upd() {
      var r = tp.getBoundingClientRect(), p = clamp((innerHeight - r.top) / (innerHeight * .75), 0, 1);
      tp.style.setProperty('--open', (1 - Math.pow(1 - p, 3)).toFixed(3));
    }
    addEventListener('scroll', function () { requestAnimationFrame(upd); }, { passive: true }); upd();
  });

  /* ---------- boot screen (once per tab); any key closes it ---------- */
  safe('boot', function () {
    function startSite() { desk.classList.add('go'); }
    var boot = $('boot'), seen = false; try { seen = sessionStorage.getItem('aminaBoot') === '1'; } catch (e) { }
    if (reduce || bot || seen) { startSite(); return; }
    boot.hidden = false;
    var lines = boot.querySelectorAll('.boot-lines div'), cells = boot.querySelectorAll('.boot-bar i'), t0 = performance.now(), D = 1300, done = false;
    function onKey() { finish(); }
    function finish() {
      if (done) return; done = true; removeEventListener('keydown', onKey);
      boot.classList.add('flash'); try { sessionStorage.setItem('aminaBoot', '1'); } catch (e) { }
      setTimeout(startSite, 120); setTimeout(function () { boot.hidden = true; }, 750);
    }
    (function step() {
      if (done) return; var p = clamp((performance.now() - t0) / D, 0, 1);
      lines.forEach(function (l, i) { if (p > i / lines.length * .92) l.classList.add('on'); });
      cells.forEach(function (c, i) { if (p >= i / cells.length) c.classList.add('on'); });
      if (p < 1) requestAnimationFrame(step); else setTimeout(finish, 220);
    })();
    boot.addEventListener('click', finish);
    addEventListener('keydown', onKey);
  });

  /* ---------- sticker reveal ---------- */
  var gp = $('gp'), io = null;
  safe('reveal', function () {
    var pops = document.querySelectorAll('[data-pop]');
    if (canIO) {
      io = new IntersectionObserver(function (es) { es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); if (en.target.id === 'tnSweep') sweep(); } }); }, { threshold: .18, rootMargin: '0px 0px -6% 0px' });
      pops.forEach(function (p) { io.observe(p); }); io.observe(gp);
    } else { pops.forEach(function (p) { p.classList.add('in'); }); gp.classList.add('in'); }
  });

  /* ---------- section titles rise out of a mask when they come into view ---------- */
  safe('titles', function () {
    if (reduce || !canIO) return;
    var hs = document.querySelectorAll('.h-sec');
    /* the observer watches a plain marker next to the title: a fully clipped title would never count as visible */
    var o = new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        if (!en.isIntersecting) return;
        var m = en.target, h = m.nextElementSibling; o.unobserve(m); m.remove(); h.classList.add('in');
        setTimeout(function () { h.classList.remove('rv', 'in'); }, 1300);
      });
    }, { rootMargin: '0px 0px -18% 0px' });
    hs.forEach(function (h) {
      if (h.getBoundingClientRect().top <= innerHeight) return;
      var m = document.createElement('span'); m.className = 'rv-mark'; m.setAttribute('aria-hidden', 'true');
      h.parentNode.insertBefore(m, h); h.classList.add('rv'); o.observe(m);
    });
  });

  /* ---------- buttons lean towards the pointer (mouse or trackpad only) ---------- */
  safe('magnet', function () {
    if (!fine || reduce) return;
    document.querySelectorAll('.btn, .fb-btn, .ftab').forEach(function (b) {
      b.addEventListener('pointermove', function (e) {
        var r = b.getBoundingClientRect(), x = (e.clientX - r.left - r.width / 2) / r.width, y = (e.clientY - r.top - r.height / 2) / r.height;
        b.style.translate = (x * 10).toFixed(1) + 'px ' + (y * 8).toFixed(1) + 'px';
      });
      b.addEventListener('pointerleave', function () { b.style.translate = ''; });
    });
  });

  /* ---------- then / now slider ---------- */
  var swept = false;
  function sweep() {
    var tf = $('tnFrame'), tr = $('tnRange');
    if (swept || reduce) return; swept = true; var t0 = performance.now();
    (function a() { var t = (performance.now() - t0) / 2600; if (t >= 1) { tf.style.setProperty('--pos', '50%'); tr.value = 50; return; } var v = 50 + Math.sin(t * Math.PI * 2) * 38 * (1 - t * .3); tf.style.setProperty('--pos', v.toFixed(1) + '%'); tr.value = v; requestAnimationFrame(a); })();
  }
  safe('slider', function () {
    var tf = $('tnFrame'), tr = $('tnRange');
    tr.addEventListener('input', function () { swept = true; tf.style.setProperty('--pos', tr.value + '%'); });
    tf.parentNode.id = 'tnSweep'; if (io) io.observe(tf.parentNode);
  });

  /* ---------- camcorder: rotates only while visible, pause button, a thumbnail click stops rotation ---------- */
  safe('camcorder', function () {
    var tapes = T.tapes || [], tbs = document.querySelectorAll('#camThumbs button');
    var ci = 0, cs = $('camScreen'), cimg = $('camImg'), ccap = $('camCap'), pauseBtn = $('camPause'), camT = null, paused = reduce, visible = false;
    function cam(i) {
      ci = (i + tapes.length) % tapes.length; var t = tapes[ci], src = tbs[ci].dataset.src;
      cs.classList.remove('glitch'); void cs.offsetWidth; if (!reduce) cs.classList.add('glitch');
      setTimeout(function () { cimg.src = src; cimg.alt = t.alt; $('camFill').style.backgroundImage = 'url("' + src + '")'; }, reduce ? 0 : 120);
      ccap.textContent = t.cap;
      tbs.forEach(function (b) { b.setAttribute('aria-pressed', +b.dataset.i === ci ? 'true' : 'false'); });
    }
    function sync() {
      clearInterval(camT); camT = null;
      if (!paused && visible && !bot) camT = setInterval(function () { cam(ci + 1); }, 3200);
      pauseBtn.setAttribute('aria-pressed', paused ? 'true' : 'false');
      pauseBtn.textContent = paused ? UI.cam_play : UI.cam_pause;
    }
    tbs.forEach(function (b) { b.addEventListener('click', function () { cam(+b.dataset.i); flash(cs); paused = true; sync(); }); });
    pauseBtn.addEventListener('click', function () { paused = !paused; sync(); });
    if (canIO) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; sync(); }, { threshold: .4 }).observe(cs);
    sync();
    var tc = $('tc'), f = 0;
    setInterval(function () { if (!visible) return; f++; var s = f % 60, m = Math.floor(f / 60) % 60, h = Math.floor(f / 3600); tc.textContent = [h, m, s].map(function (n) { return (n < 10 ? '0' : '') + n; }).join(':'); }, 1000);
  });

  /* ---------- camera roll: vertical scroll drives the film ---------- */
  safe('roll', function () {
    var roll = $('roll'), film = $('film'), dist = 0;
    if (reduce) { film.tabIndex = 0; return; } /* with reduced motion the strip scrolls sideways, so it must be reachable by keyboard */
    var frames = [].slice.call(film.querySelectorAll('.frame')), fx = [], filmLeft = 0, wide = matchMedia('(min-width: 981px)');
    /* curved film: frames turn away from the viewer towards the edges, like a strip wound on a reel */
    function bend(shift) {
      var mid = innerWidth / 2;
      frames.forEach(function (f, i) {
        var c = filmLeft + fx[i] - shift, x = clamp((c - mid) / mid, -1.6, 1.6);
        var ax = Math.min(Math.abs(x), 1); f.style.transform = 'perspective(1100px) rotateY(' + (-clamp(x, -1, 1) * 24).toFixed(2) + 'deg) scale(' + (1 - ax * .1).toFixed(3) + ')'; f.style.filter = 'brightness(' + (1 - ax * .35).toFixed(3) + ')';
      });
    }
    function onScroll() {
      var r = roll.getBoundingClientRect(), p = clamp(-r.top / Math.max(1, roll.offsetHeight - innerHeight), 0, 1), shift = p * dist;
      film.style.transform = 'translate3d(' + (-shift).toFixed(1) + 'px,0,0)';
      if (wide.matches && r.bottom > 0 && r.top < innerHeight) bend(shift);
    }
    function sizeRoll() {
      dist = Math.max(0, film.scrollWidth - innerWidth + Math.max(32, innerWidth * .08)); roll.style.height = (innerHeight + dist) + 'px';
      film.style.transform = 'none'; filmLeft = film.getBoundingClientRect().left;
      fx = frames.map(function (f) { return f.offsetLeft + f.offsetWidth / 2; });
      if (!wide.matches) frames.forEach(function (f) { f.style.transform = f.style.filter = ''; });
      onScroll();
    }
    var ticking = false;
    addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(function () { ticking = false; onScroll(); }); } }, { passive: true });
    addEventListener('resize', sizeRoll); addEventListener('load', sizeRoll); sizeRoll();
  });

  /* ---------- pitch timer ---------- */
  safe('timer', function () {
    var tm = $('timer'), left = 180, tI = null;
    function draw() { var m = Math.floor(left / 60), s = left % 60; tm.textContent = (m < 10 ? '0' : '') + m + ':' + (s < 10 ? '0' : '') + s; tm.classList.toggle('low', left <= 30); }
    function runT(on) { clearInterval(tI); if (!on || reduce) return; tI = setInterval(function () { left--; if (left < 0) { left = 180; tm.textContent = UI.time_up; return; } draw(); }, 1000); }
    if (canIO) new IntersectionObserver(function (es) { runT(es[0].isIntersecting); }, { threshold: .3 }).observe(tm);
  });

  /* ---------- media player: Play toggles auto-advance, next and previous step through tracks ---------- */
  safe('player', function () {
    var viz = $('viz');
    for (var k = 0; k < 28; k++) { var vb = document.createElement('i'); vb.style.setProperty('--k', k); vb.style.setProperty('--h', (35 + Math.random() * 60) + '%'); viz.appendChild(vb); }
    var tracks = T.tracks || [], curT = 0, trks = document.querySelectorAll('.trk'), play = $('playBtn'), auto = null;
    function show(i) {
      curT = (i + tracks.length) % tracks.length; var d = tracks[curT];
      $('sk').textContent = d.k; $('sh').textContent = d.h; $('sp').textContent = d.p; $('scrNum').textContent = '0' + (curT + 1);
      var tg = $('stg'); tg.textContent = ''; d.tags.forEach(function (x) { var s = document.createElement('span'); s.textContent = x; tg.appendChild(s); });
      $('st').textContent = UI.playing + ': ' + d.h; $('prog').style.setProperty('--p', ((curT + 1) / tracks.length * 100) + '%');
      trks.forEach(function (b) { b.setAttribute('aria-pressed', +b.dataset.i === curT ? 'true' : 'false'); });
    }
    function stopAuto() { clearInterval(auto); auto = null; play.setAttribute('aria-pressed', 'false'); }
    trks.forEach(function (b) { b.addEventListener('click', function () { stopAuto(); show(+b.dataset.i); }); });
    play.addEventListener('click', function () { if (auto) { stopAuto(); return; } show(curT + 1); auto = setInterval(function () { show(curT + 1); }, 6000); play.setAttribute('aria-pressed', 'true'); });
    $('nextBtn').addEventListener('click', function () { stopAuto(); show(curT + 1); });
    $('prevBtn').addEventListener('click', function () { stopAuto(); show(curT - 1); });
    $('prog').style.setProperty('--p', (100 / Math.max(1, tracks.length)) + '%');
  });

  /* ---------- Hixwood demo video: plays only while visible, never with reduced motion ---------- */
  safe('video', function () {
    var hv = $('hxVid'), hp = $('hxPlay'), hvOn = !reduce && !bot;
    function hxSet(p) { if (p) { var pr = hv.play(); if (pr && pr.catch) pr.catch(function () { }); } else hv.pause(); }
    hv.addEventListener('play', function () { hp.textContent = UI.pause; hp.setAttribute('aria-pressed', 'true'); });
    hv.addEventListener('pause', function () { hp.textContent = UI.play_demo; hp.setAttribute('aria-pressed', 'false'); });
    hp.addEventListener('click', function () { hvOn = hv.paused; hxSet(hv.paused); });
    if (canIO) new IntersectionObserver(function (es) { if (es[0].isIntersecting) { if (hvOn) hxSet(true); } else if (!hv.paused) hv.pause(); }, { threshold: .35 }).observe(hv);
  });

  /* ---------- diary flip-book: real page curl with StPageFlip; calm grid without it ---------- */
  safe('flipbook', function () {
    var el = $('flipbook'), wrap = $('book');
    if (!el || !window.St || !window.St.PageFlip || reduce) return;
    var pages = el.querySelectorAll('.fb-page');
    var pf = new window.St.PageFlip(el, {
      width: 400, height: 540, size: 'stretch', minWidth: 260, maxWidth: 440, minHeight: 350, maxHeight: 600,
      showCover: true, usePortrait: true, mobileScrollSupport: true, maxShadowOpacity: .6, flippingTime: 950, drawShadow: true, autoSize: true
    });
    pf.loadFromHTML(pages);
    wrap.classList.add('fb-on');
    var prev = $('fbPrev'), next = $('fbNext'), count = $('fbCount'), total = pages.length;
    function upd() {
      var i = pf.getCurrentPageIndex();
      count.textContent = (T.diary && T.diary.count ? T.diary.count + ' ' : '') + (i + 1) + ' / ' + total;
      prev.disabled = i <= 0; next.disabled = i >= total - 1;
    }
    /* intro, once: the closed diary lies tilted on the desk; when it reaches the middle of the screen
       it lifts, the cover opens slowly while the book slides to the centre, then the pages riffle
       forward and back like someone thumbing through them. Any touch, click or key stops it. */
    var S = pf.getSettings(), base = S.flippingTime, stage = wrap.querySelector('.fb-stage'), pending = null, stopped = false;
    function setX() { wrap.style.setProperty('--fbx', (pf.getOrientation() === 'landscape' ? -el.offsetWidth / 4 : 0).toFixed(1) + 'px'); }
    function stop() { if (stopped) return; stopped = true; pending = null; S.flippingTime = base; wrap.dataset.intro = 'done'; }
    function turn(dir, ms, corner, cb) {
      if (stopped) return;
      S.flippingTime = ms; pending = cb;
      if (dir > 0) pf.flipNext(corner); else pf.flipPrev(corner);
    }
    pf.on('changeState', function (e) {
      if (e.data === 'read' && pending) { var f = pending; pending = null; setTimeout(function () { if (!stopped) f(); }, 70); }
    });
    function play() {
      if (stopped) return;
      wrap.dataset.intro = 'lift';
      setTimeout(function () {
        if (stopped) return;
        wrap.dataset.intro = 'open';
        turn(1, 1250, 'top', function () {
          turn(1, 560, 'bottom', function () {
            turn(1, 500, 'top', function () {
              turn(-1, 500, 'bottom', function () {
                turn(-1, 620, 'top', stop);
              });
            });
          });
        });
      }, 850);
    }
    if (bot || !canIO) stop();
    else {
      wrap.dataset.intro = 'wait'; setX();
      var check = function () {
        var r = el.getBoundingClientRect(), c = r.top + r.height / 2;
        if (r.height && Math.abs(c - innerHeight / 2) < innerHeight * .2) { removeEventListener('scroll', check); play(); }
      };
      addEventListener('scroll', check, { passive: true }); check();
      stage.addEventListener('pointerdown', stop, true);
    }
    pf.on('flip', upd); pf.on('changeOrientation', function () { setX(); upd(); });
    prev.addEventListener('click', function () { stop(); pf.flipPrev(); });
    next.addEventListener('click', function () { stop(); pf.flipNext(); });
    wrap.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); stop(); pf.flipNext(); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); stop(); pf.flipPrev(); }
    });
    upd();
  });

  /* ---------- 3D: poster tiles ---------- */
  safe('tiles', function () {
    var gpi = $('gpImg'), gpt = $('gpTiles'), gpIn = gp.querySelector('.gp-inner'), tiles = [];
    for (var r0 = 0; r0 < 8; r0++) for (var c0 = 0; c0 < 16; c0++) { var td = document.createElement('div'); td.className = 'gp-t'; td.style.setProperty('--td', ((c0 + r0) * 28) + 'ms'); gpt.appendChild(td); tiles.push({ el: td, c: c0, r: r0 }); }
    function tileBg() {
      var W = gpIn.clientWidth, H = gpIn.clientHeight, iw = gpi.naturalWidth, ih = gpi.naturalHeight; if (!iw || !W) return;
      var sc = Math.max(W / iw, H / ih), dw = iw * sc, dh = ih * sc, ox = (W - dw) * .5, oy = (H - dh) * .22, tw = W / 16, th = H / 8;
      tiles.forEach(function (t) { t.el.style.backgroundImage = 'url("' + gpi.currentSrc + '")'; t.el.style.backgroundSize = dw.toFixed(1) + 'px ' + dh.toFixed(1) + 'px'; t.el.style.backgroundPosition = (ox - t.c * tw).toFixed(1) + 'px ' + (oy - t.r * th).toFixed(1) + 'px'; });
      gp.classList.add('tiled');
    }
    gpi.loading = 'eager';
    if (gpi.complete && gpi.naturalWidth) tileBg(); else gpi.addEventListener('load', tileBg);
    addEventListener('resize', tileBg);
    var chk = setInterval(function () { if (gp.classList.contains('in')) { clearInterval(chk); setTimeout(function () { gp.classList.add('settled'); }, reduce ? 0 : 1600); } }, 300);
    if (!fine || reduce) return;
    var raf = 0, ev = null;
    gp.addEventListener('pointermove', function (e) {
      ev = e; if (raf) return;
      raf = requestAnimationFrame(function () {
        raf = 0; if (!gp.classList.contains('settled')) return;
        var b = gpIn.getBoundingClientRect(), px = (ev.clientX - b.left) / b.width, py = (ev.clientY - b.top) / b.height;
        gpIn.style.transform = 'rotateX(' + ((.5 - py) * 9).toFixed(2) + 'deg) rotateY(' + ((px - .5) * 12).toFixed(2) + 'deg)';
        var cx = px * 16, cy = py * 8;
        tiles.forEach(function (t) { var d = Math.hypot(t.c + .5 - cx, (t.r + .5 - cy) * 1.1), zz = Math.max(0, 1 - d / 3.2); t.el.style.setProperty('--z', (zz * 34).toFixed(1) + 'px'); t.el.classList.toggle('hi', zz > .55); });
      });
    });
    gp.addEventListener('pointerleave', function () { gpIn.style.transform = ''; tiles.forEach(function (t) { t.el.style.setProperty('--z', '0px'); t.el.classList.remove('hi'); }); });
  });

  /* ---------- project folders: filter + stand up in 3D ---------- */
  safe('folders', function () {
    var tabs = document.querySelectorAll('.ftab[data-f]'), fs = document.querySelectorAll('.folder'), fwrap = document.querySelector('.folders');
    function standUp() {
      var n = 0;
      fs.forEach(function (el) { if (el.hidden) return; el.classList.remove('up'); el.style.setProperty('--fd', (n++ * 70) + 'ms'); });
      void fwrap.offsetWidth;
      requestAnimationFrame(function () { fs.forEach(function (el) { if (!el.hidden) el.classList.add('up'); }); });
      setTimeout(function () { fs.forEach(function (el) { el.style.setProperty('--fd', '0s'); }); }, 1800);
    }
    tabs.forEach(function (b) {
      b.addEventListener('click', function () {
        var fl = b.dataset.f;
        tabs.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        fs.forEach(function (el) { el.hidden = !(fl === 'all' || el.dataset.c === fl); });
        if (!reduce) standUp();
      });
    });
    if (reduce || !canIO) fs.forEach(function (el) { el.classList.add('up'); }); else onView(fwrap, standUp, .12);
  });

  /* ---------- holo cards ---------- */
  safe('holo', function () {
    if (!fine || reduce) return;
    document.querySelectorAll('.holo,.tilty').forEach(function (c) {
      c.addEventListener('pointermove', function (e) {
        var b = c.getBoundingClientRect(), px = (e.clientX - b.left) / b.width, py = (e.clientY - b.top) / b.height;
        c.style.setProperty('--ry', ((px - .5) * 22).toFixed(2) + 'deg'); c.style.setProperty('--rx', ((.5 - py) * 18).toFixed(2) + 'deg');
        c.style.setProperty('--gx', (px * 100).toFixed(1) + '%'); c.style.setProperty('--gy', (py * 100).toFixed(1) + '%'); c.classList.add('tilt');
      });
      c.addEventListener('pointerleave', function () { c.classList.remove('tilt'); });
    });
  });

  /* ---------- departures board: clock + split-flap on first view ---------- */
  safe('board', function () {
    var clock = $('boardClock');
    function tickClock() { var d = new Date(); clock.textContent = (d.getHours() < 10 ? '0' : '') + d.getHours() + ':' + (d.getMinutes() < 10 ? '0' : '') + d.getMinutes(); }
    tickClock(); setInterval(tickClock, 20000);
    if (reduce || !canIO) return;
    var FL = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
    onView(document.querySelector('.board'), function () {
      document.querySelectorAll('.flap').forEach(function (el, i) {
        var target = el.dataset.flap, steps = 0, max = 14 + i * 4;
        var iv = setInterval(function () {
          steps++; var out = '';
          for (var j = 0; j < target.length; j++) out += (target[j] === ' ' || j < (steps - 6) * target.length / (max - 6)) ? target[j] : FL[(Math.random() * FL.length) | 0];
          el.textContent = out;
          if (steps >= max) { clearInterval(iv); el.textContent = target; }
        }, 55);
      });
    }, .4);
  });

  /* ---------- sims ---------- */
  safe('sims', function () {
    var toastEl = $('toast'), tt;
    $('sleepBtn').addEventListener('click', function () { toastEl.textContent = UI.toast_sleep; toastEl.hidden = false; clearTimeout(tt); tt = setTimeout(function () { toastEl.hidden = true; }, 2400); });
    var pl = $('pills'), photo = document.querySelector('.simsphoto');
    function place() { if (innerWidth <= 620) { pl.className = 'pills-m'; if (pl.parentNode === photo) photo.parentNode.appendChild(pl); } else { pl.className = ''; if (pl.parentNode !== photo) photo.appendChild(pl); } }
    place(); addEventListener('resize', place);
  });
})();
