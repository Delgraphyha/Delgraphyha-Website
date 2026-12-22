// Closes the header drop-down menus on Escape or when clicking elsewhere. Progressive enhancement: without it, menus still work (toggle by clicking the summary).
(function () {
  var all = function () { return document.querySelectorAll('header.hdr details.dd[open]'); };
  document.addEventListener('click', function (e) { all().forEach(function (d) { if (!d.contains(e.target)) d.removeAttribute('open'); }); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') all().forEach(function (d) { d.removeAttribute('open'); var s = d.querySelector('summary'); if (s) s.focus(); }); });
  document.querySelectorAll('header.hdr details.dd').forEach(function (d) { d.addEventListener('toggle', function () { if (d.open) all().forEach(function (o) { if (o !== d) o.removeAttribute('open'); }); }); });
})();
