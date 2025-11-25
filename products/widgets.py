from django import forms
from django.utils.safestring import mark_safe
from django.template import loader, TemplateDoesNotExist


class ImagePreviewWidget(forms.ClearableFileInput):
    # Use app-specific template path to ensure templateloader finds it in app templates
    template_name = 'products/widgets/image_preview_widget.html'

    def get_context(self, name, value, attrs):
        context = super().get_context(name, value, attrs)
        # If the value has a URL (an existing file), provide it to the template
        try:
            url = value.url
        except Exception:
            url = None
        context['widget']['preview_url'] = url
        return context

    def format_value(self, value):
        # Keep default formatting
        return value
    
    def render(self, name, value, attrs=None, renderer=None):
        """Render using the first available template from a list of fallbacks.
        This avoids TemplateDoesNotExist errors when loaders search different paths.
        """
        context = self.get_context(name, value, attrs)
        # candidate templates in order of preference
        candidates = [
            'products/widgets/image_preview_widget.html',
            'products/widgets/image_preview_widget.html',
            'widgets/image_preview_widget.html',
            'templates/widgets/image_preview_widget.html',
        ]
        for tpl_name in candidates:
            try:
                tpl = loader.get_template(tpl_name)
                return mark_safe(tpl.render(context))
            except TemplateDoesNotExist:
                continue
        # fallback: render a minimal input if no template found
        return super().render(name, value, attrs=attrs, renderer=renderer)
