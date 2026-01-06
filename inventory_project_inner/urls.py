from django.contrib import admin
from django.urls import path, include
from django.conf import settings  # <-- Add this
from django.conf.urls.static import static  # <-- Add this

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("inventory_app.urls")),
    # Add this line to include Django's authentication URLs
    path("accounts/", include("django.contrib.auth.urls")),
]


# ONLY during development, serve media files
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
