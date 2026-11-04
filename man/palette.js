// the palette picker of the manual pages (tools/man-pages.py): the choice is kept for every page
(function () {
  var sel = document.getElementById('palette'); if (!sel) return;
  sel.value = document.documentElement.dataset.palette || sel.dataset.default;
  sel.addEventListener('change', function () {
    document.documentElement.dataset.palette = sel.value;
    try { localStorage.setItem('carbonian-palette', sel.value); } catch (e) {}
  });
})();
