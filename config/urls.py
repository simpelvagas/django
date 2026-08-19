"""URL configuration for the Simpel project."""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.landing_page.urls")),
    path("health/", include("apps.core.urls")),
]
