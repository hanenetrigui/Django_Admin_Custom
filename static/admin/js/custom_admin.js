// Small JS enhancements for the admin UI
document.addEventListener('DOMContentLoaded', function () {
  var toggle = document.getElementById('sidebarToggle');
  if (toggle) {
    toggle.addEventListener('click', function () {
      var wrapper = document.getElementById('wrapper');
      if (wrapper) wrapper.classList.toggle('toggled');
    });
  }

  // Add simple keyboard shortcut: press 'g' then 'd' to go to dashboard
  var seq = '';
  document.addEventListener('keydown', function (e) {
    seq += e.key;
    if (seq.endsWith('gd')) {
      var a = document.querySelector('a[href$="/admin/"]') || document.querySelector('a[href$="/admin"]');
      if (a) a.click();
      seq = '';
    }
    if (seq.length > 3) seq = seq.slice(-3);
  });
});
