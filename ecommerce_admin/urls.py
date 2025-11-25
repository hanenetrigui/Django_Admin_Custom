from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Project pages exposed under /admin/ (custom admin area)
    # include with namespace so templates can reverse 'products_admin:...'
    path('admin/', include(('products.admin_urls', 'products_admin'), namespace='products_admin')),

    # Keep Django's admin reachable at /djadmin/
    path('djadmin/', admin.site.urls),

    # App pages (original prefix)
    path('products/', include('products.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
