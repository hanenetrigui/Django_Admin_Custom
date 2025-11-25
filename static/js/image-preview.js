document.addEventListener('DOMContentLoaded', function () {
  function attachPreview(input) {
    input.addEventListener('change', function (ev) {
      const file = ev.target.files && ev.target.files[0];

      // Prefer preview inside the widget
      const widget = input.closest('.image-widget');
      let preview = null;
      if (widget) preview = widget.querySelector('img');
      if (!preview) preview = document.getElementById('image-preview');
      if (!preview) return;

      if (!file) {
        // If we stored original src, restore it; otherwise hide
        if (preview.dataset && preview.dataset.originalSrc) {
          preview.src = preview.dataset.originalSrc;
          preview.style.display = preview.src ? 'block' : 'none';
        } else {
          preview.style.display = 'none';
          preview.src = '';
        }
        return;
      }

      if (!file.type.startsWith('image/')) return;
      const reader = new FileReader();
      reader.onload = function (e) {
        // save original src to restore if needed
        if (preview && !preview.dataset.originalSrc) preview.dataset.originalSrc = preview.src || '';
        preview.src = e.target.result;
        preview.style.display = 'block';
      };
      reader.readAsDataURL(file);
    });
  }

  // Attach to all inputs with class .image-input
  const inputs = document.querySelectorAll('.image-input');
  inputs.forEach(function (inp) { attachPreview(inp); });
});
