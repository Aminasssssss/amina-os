/* amina.os main page script. All visible strings come from the #i18n JSON block of the page,
   all output uses textContent (no HTML strings are built from data). */
(function () {
  'use strict';
  var root = document.documentElement;
  root.classList.add('js');
  var T = {};
  try { T = JSON.parse(document.getElementById('i18n').textContent); } catch (e) { T = {}; }
  var UI = T.ui || {};
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = matchMedia('(pointer: fine)').matches;
  var bot = navigator.webdriver && !/[?&]anim=1/.test(location.search);
  function $(id) { return document.getElementById(id); }
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }

  /* ---------- language links: remember choice, keep the current section ---------- */
  document.querySelectorAll('.langs a[data-lang]').forEach(function (a) {
    a.addEventListener('click', function () {
      store('lang', a.dataset.lang);
      if (location.hash && /^#[\w-]+$/.test(location.hash)) a.setAttribute('href', a.getAttribute('href').split('#')[0] + location.hash);
    });
  });
  var cur = root.getAttribute('lang'); if (cur) store('lang', cur);

  /* ---------- email: assembled at runtime so the address is not plain text for scrapers ---------- */
  var EMAIL = (T.email_user || '') + '@' + (T.email_domain || '');
  document.querySelectorAll('.js-email').forEach(function (el) { el.textContent = EMAIL; });

  /* ---------- flash ---------- */
  function flash(el) { if (!el || reduce) return; el.classList.remove('flash'); void el.offsetWidth; el.classList.add('flash'); }
  if (fine) { document.querySelectorAll('.flashable').forEach(function (el) { var last = 0; el.addEventListener('mouseenter', function () { var n = Date.now(); if (n - last > 900) { last = n; flash(el); } }); }); }

  /* ---------- star trail ---------- */
  if (fine && !reduce) {
    var lt = 0, cols = ['#FF4FA8', '#F6E83A', '#FFC6E3', '#C8F23A', '#fff'], gl = ['✦', '★', '✧'];
    addEventListener('pointermove', function (e) {
      var n = performance.now(); if (n - lt < 45) return; lt = n;
      var s = document.createElement('span'); s.className = 'trail'; s.setAttribute('aria-hidden', 'true');
      s.textContent = gl[(Math.random() * 3) | 0]; s.style.left = e.clientX + 'px'; s.style.top = e.clientY + 'px';
      s.style.color = cols[(Math.random() * cols.length) | 0]; s.style.fontSize = (10 + Math.random() * 12) + 'px';
      document.body.appendChild(s); setTimeout(function () { s.remove(); }, 800);
    }, { passive: true });
  }

  /* ---------- polaroid desk with throw physics ---------- */
  var desk = $('desk'), z = 10, moving = false;
  var S = [].slice.call(desk.querySelectorAll('.pol')).map(function (el) { return { el: el, x: 0, y: 0, vx: 0, vy: 0, r: +el.dataset.r || 0, drag: false }; });
  function apply(s) { s.el.style.transform = 'translate3d(' + s.x.toFixed(1) + 'px,' + s.y.toFixed(1) + 'px,0) rotate(' + s.r.toFixed(2) + 'deg)'; }
  function layout() {
    var W = desk.clientWidth, H = desk.clientHeight, m = W < 700;
    S.forEach(function (s) {
      var px = +(m ? s.el.dataset.mx : s.el.dataset.x), py = +(m ? s.el.dataset.my : s.el.dataset.y);
      s.x = px / 100 * W - s.el.offsetWidth / 2; s.y = py / 100 * H - s.el.offsetHeight / 2; s.vx = s.vy = 0; s.r = +s.el.dataset.r || 0; apply(s);
    });
  }
  function bounds(s) {
    var W = desk.clientWidth, H = desk.clientHeight, w = s.el.offsetWidth, h = s.el.offsetHeight;
    var minX = -w * .35, maxX = W - w * .65, minY = -h * .2, maxY = H - h * .55;
    if (s.x < minX) { s.x = minX; s.vx = Math.abs(s.vx) * .55; } if (s.x > maxX) { s.x = maxX; s.vx = -Math.abs(s.vx) * .55; }
    if (s.y < minY) { s.y = minY; s.vy = Math.abs(s.vy) * .55; } if (s.y > maxY) { s.y = maxY; s.vy = -Math.abs(s.vy) * .55; }
  }
  function tick() {
    var any = false;
    S.forEach(function (s) {
      if (s.drag) return;
      if (Math.abs(s.vx) > .08 || Math.abs(s.vy) > .08) { any = true; s.x += s.vx; s.y += s.vy; s.vx *= .93; s.vy *= .93; s.r = clamp(s.r + s.vx * .12, -28, 28); bounds(s); apply(s); }
    });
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
    function up() {
      if (!s.drag) return; s.drag = false; el.style.filter = '';
      if (dist < 6) { flash(el.querySelector('.flashable')); s.vx = s.vy = 0; return; }
      if (performance.now() - lt2 > 80 || reduce) { s.vx = s.vy = 0; } kick();
    }
    el.addEventListener('pointerup', up); el.addEventListener('pointercancel', up);
  });
  $('shuffle').addEventListener('click', function () { S.forEach(function (s) { s.vx = (Math.random() - .5) * 60; s.vy = (Math.random() - .5) * 50; s.el.style.zIndex = ++z; }); if (reduce) layout(); else kick(); });
  var lw = innerWidth; addEventListener('resize', function () { if (Math.abs(innerWidth - lw) > 40) { lw = innerWidth; layout(); } });
  layout(); if (document.fonts && document.fonts.ready) document.fonts.ready.then(layout);

  /* ---------- boot screen (once per tab) ---------- */
  function startSite() { desk.classList.add('go'); }
  var boot = $('boot'), seen = false; try { seen = sessionStorage.getItem('aminaBoot') === '1'; } catch (e) { }
  if (reduce || bot || seen) { startSite(); } else {
    boot.hidden = false;
    var lines = boot.querySelectorAll('.boot-lines div'), cells = boot.querySelectorAll('.boot-bar i'), t0 = performance.now(), D = 1900, done = false;
    var finish = function () { if (done) return; done = true; boot.classList.add('flash'); try { sessionStorage.setItem('aminaBoot', '1'); } catch (e) { } setTimeout(startSite, 120); setTimeout(function () { boot.hidden = true; }, 750); };
    (function step() {
      if (done) return; var p = clamp((performance.now() - t0) / D, 0, 1);
      lines.forEach(function (l, i) { if (p > i / lines.length * .92) l.classList.add('on'); });
      cells.forEach(function (c, i) { if (p >= i / cells.length) c.classList.add('on'); });
      if (p < 1) requestAnimationFrame(step); else setTimeout(finish, 220);
    })();
    boot.addEventListener('click', finish);
    addEventListener('keydown', function (e) { if (e.key === 'Escape' || e.key === 'Enter') finish(); }, { once: true });
  }

  /* ---------- sticker reveal ---------- */
  var pops = document.querySelectorAll('[data-pop]'), gp = $('gp');
  var canIO = 'IntersectionObserver' in window && !bot;
  var io = null;
  if (canIO) {
    io = new IntersectionObserver(function (es) { es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); if (en.target.id === 'tnSweep') sweep(); } }); }, { threshold: .18, rootMargin: '0px 0px -6% 0px' });
    pops.forEach(function (p) { io.observe(p); }); io.observe(gp);
  } else { pops.forEach(function (p) { p.classList.add('in'); }); gp.classList.add('in'); }

  /* ---------- then / now slider ---------- */
  var tf = $('tnFrame'), tr = $('tnRange'), swept = false;
  function setPos(v) { tf.style.setProperty('--pos', v + '%'); tr.value = v; }
  tr.addEventListener('input', function () { swept = true; setPos(+tr.value); });
  function sweep() {
    if (swept || reduce) return; swept = true; var t0 = performance.now();
    (function a() { var t = (performance.now() - t0) / 2600; if (t >= 1) { setPos(50); return; } var v = 50 + Math.sin(t * Math.PI * 2) * 38 * (1 - t * .3); setPos(v.toFixed(1)); requestAnimationFrame(a); })();
  }
  tf.parentNode.id = 'tnSweep'; if (io) io.observe(tf.parentNode);

  /* ---------- camcorder ---------- */
  var tapes = T.tapes || [], tbs = document.querySelectorAll('#camThumbs button');
  var ci = 0, cs = $('camScreen'), cimg = $('camImg'), ccap = $('camCap'), camT;
  function cam(i) {
    if (!tapes.length) return;
    ci = (i + tapes.length) % tapes.length; var t = tapes[ci], src = tbs[ci].dataset.src;
    cs.classList.remove('glitch'); void cs.offsetWidth; if (!reduce) cs.classList.add('glitch');
    setTimeout(function () { cimg.src = src; cimg.alt = t.alt; $('camFill').style.backgroundImage = 'url("' + src + '")'; }, reduce ? 0 : 120);
    ccap.textContent = t.cap;
    tbs.forEach(function (b) { b.setAttribute('aria-pressed', +b.dataset.i === ci ? 'true' : 'false'); });
  }
  function auto() { clearInterval(camT); if (!reduce && !bot) camT = setInterval(function () { cam(ci + 1); }, 3200); }
  tbs.forEach(function (b) { b.addEventListener('click', function () { cam(+b.dataset.i); flash(cs); auto(); }); });
  auto();
  var tc = $('tc'), f = 0;
  setInterval(function () { f++; var s = f % 60, m = Math.floor(f / 60) % 60, h = Math.floor(f / 3600); tc.textContent = [h, m, s].map(function (n) { return (n < 10 ? '0' : '') + n; }).join(':'); }, 1000);

  /* ---------- camera roll: vertical scroll drives the film ---------- */
  var roll = $('roll'), film = $('film'), dist = 0;
  function onScroll() { if (reduce) return; var r = roll.getBoundingClientRect(), p = clamp(-r.top / Math.max(1, roll.offsetHeight - innerHeight), 0, 1); film.style.transform = 'translate3d(' + (-p * dist).toFixed(1) + 'px,0,0)'; }
  function sizeRoll() { if (reduce) return; dist = Math.max(0, film.scrollWidth - innerWidth + Math.max(32, innerWidth * .08)); roll.style.height = (innerHeight + dist) + 'px'; onScroll(); }
  var ticking = false;
  addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(function () { ticking = false; onScroll(); }); } }, { passive: true });
  addEventListener('resize', sizeRoll); addEventListener('load', sizeRoll); sizeRoll();

  /* ---------- pitch timer ---------- */
  var tm = $('timer'), left = 180, tI = null;
  function draw() { var m = Math.floor(left / 60), s = left % 60; tm.textContent = (m < 10 ? '0' : '') + m + ':' + (s < 10 ? '0' : '') + s; tm.classList.toggle('low', left <= 30); }
  function runT(on) { clearInterval(tI); if (!on || reduce) return; tI = setInterval(function () { left--; if (left < 0) { left = 180; tm.textContent = UI.time_up || 'time!'; return; } draw(); }, 1000); }
  if (canIO) new IntersectionObserver(function (es) { runT(es[0].isIntersecting); }, { threshold: .3 }).observe(tm);

  /* ---------- media player ---------- */
  var viz = $('viz');
  for (var k = 0; k < 28; k++) { var vb = document.createElement('i'); vb.style.setProperty('--k', k); vb.style.setProperty('--h', (35 + Math.random() * 60) + '%'); viz.appendChild(vb); }
  var tracks = T.tracks || [], curT = 0, trks = document.querySelectorAll('.trk');
  function show(i) {
    if (!tracks.length) return;
    curT = (i + tracks.length) % tracks.length; var d = tracks[curT];
    $('sk').textContent = d.k; $('sh').textContent = d.h; $('sp').textContent = d.p; $('scrNum').textContent = '0' + (curT + 1);
    var tg = $('stg'); tg.textContent = ''; d.tags.forEach(function (x) { var s = document.createElement('span'); s.textContent = x; tg.appendChild(s); });
    $('st').textContent = (UI.playing || 'Playing') + ': ' + d.h; $('prog').style.setProperty('--p', ((curT + 1) / tracks.length * 100) + '%');
    trks.forEach(function (b) { b.setAttribute('aria-pressed', +b.dataset.i === curT ? 'true' : 'false'); });
  }
  trks.forEach(function (b) { b.addEventListener('click', function () { show(+b.dataset.i); }); });
  $('playBtn').addEventListener('click', function () { show(curT + 1); });
  $('nextBtn').addEventListener('click', function () { show(curT + 1); });
  $('prevBtn').addEventListener('click', function () { show(curT - 1); });
  $('prog').style.setProperty('--p', (100 / Math.max(1, tracks.length)) + '%');

  /* ---------- Hixwood demo video: plays only while visible, never with reduced motion ---------- */
  var hv = $('hxVid'), hp = $('hxPlay'), hvOn = !reduce && !bot;
  function hxSet(play) { if (play) { var pr = hv.play(); if (pr && pr.catch) pr.catch(function () { }); } else hv.pause(); }
  hv.addEventListener('play', function () { hp.textContent = UI.pause || 'pause'; hp.setAttribute('aria-pressed', 'true'); });
  hv.addEventListener('pause', function () { hp.textContent = UI.play_demo || 'play'; hp.setAttribute('aria-pressed', 'false'); });
  hp.addEventListener('click', function () { hvOn = hv.paused; hxSet(hv.paused); });
  if (canIO) new IntersectionObserver(function (es) { if (es[0].isIntersecting) { if (hvOn) hxSet(true); } else if (!hv.paused) hv.pause(); }, { threshold: .35 }).observe(hv);

  /* ---------- 3D: diary book ---------- */
  var book = $('book'), bkc = $('bkCover');
  function bookSet(o) { book.classList.toggle('open', o); bkc.setAttribute('aria-expanded', o ? 'true' : 'false'); bkc.setAttribute('aria-label', o ? UI.close_diary : UI.open_diary); }
  bkc.addEventListener('click', function () { bookSet(!book.classList.contains('open')); });
  bkc.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); bookSet(!book.classList.contains('open')); } });
  if (reduce || !canIO) { bookSet(true); } else {
    var bio = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { bio.disconnect(); setTimeout(function () { bookSet(true); }, 500); } }, { threshold: .45 }); bio.observe(book);
  }

  /* ---------- 3D: poster tiles ---------- */
  var gpi = $('gpImg'), gpt = $('gpTiles'), gpIn = gp.querySelector('.gp-inner'), tiles = [];
  for (var r0 = 0; r0 < 8; r0++) for (var c0 = 0; c0 < 16; c0++) {
    var td = document.createElement('div'); td.className = 'gp-t'; td.style.setProperty('--td', ((c0 + r0) * 28) + 'ms');
    td.style.backgroundImage = 'url("' + gpi.currentSrc + '")'; gpt.appendChild(td); tiles.push({ el: td, c: c0, r: r0 });
  }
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
  if (fine && !reduce) {
    var gpRaf = 0, gpE = null;
    gp.addEventListener('pointermove', function (e) {
      gpE = e; if (gpRaf) return;
      gpRaf = requestAnimationFrame(function () {
        gpRaf = 0; if (!gp.classList.contains('settled')) return;
        var b = gpIn.getBoundingClientRect(), px = (gpE.clientX - b.left) / b.width, py = (gpE.clientY - b.top) / b.height;
        gpIn.style.transform = 'rotateX(' + ((.5 - py) * 9).toFixed(2) + 'deg) rotateY(' + ((px - .5) * 12).toFixed(2) + 'deg)';
        var cx = px * 16, cy = py * 8;
        tiles.forEach(function (t) { var d = Math.hypot(t.c + .5 - cx, (t.r + .5 - cy) * 1.1), zz = Math.max(0, 1 - d / 3.2); t.el.style.setProperty('--z', (zz * 34).toFixed(1) + 'px'); t.el.classList.toggle('hi', zz > .55); });
      });
    });
    gp.addEventListener('pointerleave', function () { gpIn.style.transform = ''; tiles.forEach(function (t) { t.el.style.setProperty('--z', '0px'); t.el.classList.remove('hi'); }); });
  }

  /* ---------- project folders: filter + stand up in 3D ---------- */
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
  if (reduce || !canIO) { fs.forEach(function (el) { el.classList.add('up'); }); } else {
    var fio = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { fio.disconnect(); standUp(); } }, { threshold: .12 }); fio.observe(fwrap);
  }

  /* ---------- holo cards ---------- */
  if (fine && !reduce) {
    document.querySelectorAll('.holo,.tilty').forEach(function (c) {
      c.addEventListener('pointermove', function (e) {
        var b = c.getBoundingClientRect(), px = (e.clientX - b.left) / b.width, py = (e.clientY - b.top) / b.height;
        c.style.setProperty('--ry', ((px - .5) * 22).toFixed(2) + 'deg'); c.style.setProperty('--rx', ((.5 - py) * 18).toFixed(2) + 'deg');
        c.style.setProperty('--gx', (px * 100).toFixed(1) + '%'); c.style.setProperty('--gy', (py * 100).toFixed(1) + '%'); c.classList.add('tilt');
      });
      c.addEventListener('pointerleave', function () { c.classList.remove('tilt'); });
    });
  }

  /* ---------- departures board: clock + split-flap on first view ---------- */
  var clock = $('boardClock');
  function tickClock() { var d = new Date(); clock.textContent = (d.getHours() < 10 ? '0' : '') + d.getHours() + ':' + (d.getMinutes() < 10 ? '0' : '') + d.getMinutes(); }
  tickClock(); setInterval(tickClock, 20000);
  var flaps = document.querySelectorAll('.flap'), FL = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
  function runFlaps() {
    flaps.forEach(function (el, i) {
      var target = el.dataset.flap, steps = 0, max = 14 + i * 4;
      var iv = setInterval(function () {
        steps++;
        var out = '';
        for (var j = 0; j < target.length; j++) out += (target[j] === ' ' || j < (steps - 6) * target.length / (max - 6)) ? target[j] : FL[(Math.random() * FL.length) | 0];
        el.textContent = out;
        if (steps >= max) { clearInterval(iv); el.textContent = target; }
      }, 55);
    });
  }
  if (!reduce && canIO) { var bfo = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { bfo.disconnect(); runFlaps(); } }, { threshold: .4 }); bfo.observe(document.querySelector('.board')); }

  /* ---------- sims ---------- */
  var toastEl = $('toast'), tt;
  function toast(m) { toastEl.textContent = m; toastEl.hidden = false; clearTimeout(tt); tt = setTimeout(function () { toastEl.hidden = true; }, 2400); }
  $('sleepBtn').addEventListener('click', function () { toast(UI.toast_sleep); });
  var pl = $('pills'), photo = document.querySelector('.simsphoto');
  function place() { if (innerWidth <= 620) { pl.className = 'pills-m'; if (pl.parentNode === photo) photo.parentNode.appendChild(pl); } else { pl.className = ''; if (pl.parentNode !== photo) photo.appendChild(pl); } }
  place(); addEventListener('resize', place);

  /* ---------- copy helpers ---------- */
  function copyText(text, btn, okLabel) {
    var reset = btn.textContent;
    function ok() { btn.textContent = okLabel || UI.copied; setTimeout(function () { btn.textContent = reset; }, 1500); }
    function fail() { btn.textContent = UI.selected; }
    try { navigator.clipboard.writeText(text).then(ok, fail); } catch (e) { fail(); }
  }
  $('copyEm').addEventListener('click', function () { copyText(EMAIL, this); });

  /* ---------- contact form: validate in the browser, then prepare a mailto link ---------- */
  var C = T.contact || {}, form = $('letter');
  var fields = { name: $('f-name'), email: $('f-email'), message: $('f-msg') };
  var errs = { name: $('e-name'), email: $('e-email'), message: $('e-msg') };
  var EMAIL_RE = /^[^\s@<>()[\]\\,;:"]+@[^\s@<>()[\]\\,;:"]+\.[A-Za-z]{2,}$/;
  function validate(v) {
    var out = {};
    if (!v.name) out.name = C.err_required;
    if (!v.email) out.email = C.err_required; else if (!EMAIL_RE.test(v.email)) out.email = C.err_email;
    if (!v.message) out.message = C.err_required; else if (v.message.length < 10) out.message = C.err_short; else if (v.message.length > 1000) out.message = C.err_long;
    return out;
  }
  window.__aminaValidate = validate;
  function showErr(k, msg) { var f = fields[k], e = errs[k]; if (msg) { f.setAttribute('aria-invalid', 'true'); e.textContent = msg; e.hidden = false; } else { f.removeAttribute('aria-invalid'); e.textContent = ''; e.hidden = true; } }
  var msgCount = $('msgCount');
  fields.message.addEventListener('input', function () { msgCount.textContent = fields.message.value.length; });
  Object.keys(fields).forEach(function (k) { fields[k].addEventListener('blur', function () { if (fields[k].getAttribute('aria-invalid')) { var r = validate(values()); showErr(k, r[k]); } }); });
  function values() { return { name: fields.name.value.trim(), email: fields.email.value.trim(), message: fields.message.value.trim(), topic: $('f-topic').value }; }
  var lastBody = '';
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var v = values(), r = validate(v), keys = Object.keys(fields), first = null;
    keys.forEach(function (k) { showErr(k, r[k]); if (r[k] && !first) first = fields[k]; });
    $('errSum').hidden = !first; $('okBox').hidden = true;
    if (first) { first.focus(); return; }
    var subject = (C.subject_prefix || 'amina.os') + ': ' + v.topic;
    lastBody = v.message + '\n\n' + v.name + ' <' + v.email + '>';
    var href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lastBody);
    var okMail = $('okMail'); okMail.setAttribute('href', href);
    $('okBox').hidden = false; okMail.focus();
    location.href = href;
  });
  $('okCopy').addEventListener('click', function () { copyText(lastBody, this); });
})();
