// Controls on a page that drive a 3D mock-up shown in an iframe on the same site.
// Markup: <div class="mockup-controls" data-mockup-frame="IFRAME_ID"> with checkboxes and
// buttons whose data-target names the matching control inside the mock-up page.
document.addEventListener('DOMContentLoaded', function () {
  document.querySelectorAll('[data-mockup-frame]').forEach(function (bar) {
    var frame = document.getElementById(bar.getAttribute('data-mockup-frame'));
    if (!frame) return;
    function target(id) {
      try { return frame.contentDocument && frame.contentDocument.getElementById(id); } catch (e) { return null; }
    }
    function sync(box) {
      var t = target(box.getAttribute('data-target'));
      if (!t || t.checked === box.checked) return;
      t.checked = box.checked;
      t.dispatchEvent(new frame.contentWindow.Event('change'));
    }
    var boxes = bar.querySelectorAll('input[data-target]');
    boxes.forEach(function (box) { box.addEventListener('change', function () { sync(box); }); });
    bar.querySelectorAll('button[data-target]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var t = target(btn.getAttribute('data-target'));
        if (t) t.click();
      });
    });
    frame.addEventListener('load', function () { boxes.forEach(sync); });
  });
});
