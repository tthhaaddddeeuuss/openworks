// Make Markdown task-list boxes clickable and remember them in this browser.
// kramdown renders "- [ ]" items as disabled checkboxes; this re-enables them
// and stores each box's state in localStorage, keyed by page and position.
document.addEventListener('DOMContentLoaded', function () {
  var boxes = document.querySelectorAll('input.task-list-item-checkbox');
  var prefix = 'openworks-checklist:' + location.pathname + ':';
  boxes.forEach(function (box, i) {
    var key = prefix + i;
    box.disabled = false;
    box.removeAttribute('disabled');
    try {
      var saved = localStorage.getItem(key);
      if (saved !== null) box.checked = saved === '1';
    } catch (e) { /* storage unavailable: boxes still toggle */ }
    box.addEventListener('change', function () {
      try { localStorage.setItem(key, box.checked ? '1' : '0'); } catch (e) {}
    });
  });
});
