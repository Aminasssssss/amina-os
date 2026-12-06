/* Script for the CV and privacy pages: email assembly, print button, language memory. */
(function () {
  'use strict';
  if (location.hash) { var de0 = document.documentElement; de0.style.scrollBehavior = 'auto'; addEventListener('load', function () { setTimeout(function () { de0.style.scrollBehavior = ''; }, 400); }); }
  document.documentElement.classList.add('js');
  var T;
  try { T = JSON.parse(document.getElementById('i18n').textContent); } catch (e) { T = {}; }
  function store(k, v) { try { localStorage.setItem(k, v); } catch (e) { } }
  var email = (T.email_user || '') + '@' + (T.email_domain || '');
  document.querySelectorAll('.js-email').forEach(function (el) {
    var a = document.createElement('a'); a.href = 'mailto:' + email; a.textContent = email; el.textContent = ''; el.appendChild(a);
  });
  document.querySelectorAll('.langs a[data-lang]').forEach(function (a) { a.addEventListener('click', function () { store('lang', a.dataset.lang); }); });
  var pb = document.getElementById('printBtn');
  if (pb) pb.addEventListener('click', function () { window.print(); });
})();
