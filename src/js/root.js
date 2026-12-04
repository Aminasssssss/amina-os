/* Root page: go straight to the saved language if the visitor chose one before. */
(function () {
  'use strict';
  var ok = { kk: 1, ru: 1, en: 1 }, saved = null;
  try { saved = localStorage.getItem('lang'); } catch (e) { saved = null; }
  if (saved && ok[saved] && !/[?&]choose/.test(location.search)) { location.replace(saved + '/index.html'); return; }
  document.querySelectorAll('.root-langs a[data-lang]').forEach(function (a) {
    a.addEventListener('click', function () { try { localStorage.setItem('lang', a.dataset.lang); } catch (e) { } });
  });
})();
