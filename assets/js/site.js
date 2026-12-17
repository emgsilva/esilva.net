/* Shared site behaviour, loaded on every page by _layouts/default.html.
   Each feature only runs when its data attributes are on the page. */
(function () {
  'use strict';

  /* Copy buttons: <button data-copy="#target"> copies the text of the target's
     paragraphs; a sibling [data-copy-status] shows the result. */
  document.querySelectorAll('[data-copy]').forEach(function (btn) {
    var status = btn.parentNode.querySelector('[data-copy-status]');
    btn.addEventListener('click', function () {
      var target = document.querySelector(btn.getAttribute('data-copy'));
      if (!target || !navigator.clipboard) return;
      var parts = target.querySelectorAll('p');
      var text = parts.length
        ? Array.prototype.map.call(parts, function (p) { return p.textContent.trim(); }).join('\n\n')
        : target.textContent.trim();
      navigator.clipboard.writeText(text).then(
        function () { if (status) status.textContent = 'Copied'; },
        function () { if (status) status.textContent = 'Copy failed: select the text instead'; }
      );
      if (status) setTimeout(function () { status.textContent = ''; }, 2500);
    });
  });

  /* Topic filters: a [data-filter-group] holds buttons with data-filter="X"
     ("" = all). Items with data-topics="X Y" inside the same [data-filter-scope]
     are hidden when they lack the chosen topic. Headings with
     data-filter-heading are hidden when no item after them is visible. */
  document.querySelectorAll('[data-filter-scope]').forEach(function (scope) {
    var buttons = scope.querySelectorAll('[data-filter]');
    var items = scope.querySelectorAll('[data-topics]');
    var groups = scope.querySelectorAll('[data-filter-section]');
    function apply(topic) {
      buttons.forEach(function (b) {
        b.setAttribute('aria-pressed', b.getAttribute('data-filter') === topic ? 'true' : 'false');
      });
      items.forEach(function (item) {
        var topics = (item.getAttribute('data-topics') || '').split(' ');
        item.hidden = topic !== '' && topics.indexOf(topic) === -1;
      });
      groups.forEach(function (g) {
        g.hidden = !g.querySelector('[data-topics]:not([hidden])');
      });
    }
    buttons.forEach(function (b) {
      b.addEventListener('click', function () { apply(b.getAttribute('data-filter')); });
    });
  });

  /* Open the <details> that holds the anchor in the URL (e.g. /talks/#kddd_2025). */
  function openFromHash() {
    if (!location.hash) return;
    var el = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (!el) return;
    var d = el.matches('details') ? el : el.querySelector('details');
    if (d) d.open = true;
  }
  openFromHash();
  window.addEventListener('hashchange', openFromHash);
})();
