from django.urls import include, path

from .comparison_admin import (
    django_admin_site,
    grappelli_admin_site,
    unfold_admin_site,
)

urlpatterns = [
    path("unfold-admin/", unfold_admin_site.urls),
    path("django-admin/", django_admin_site.urls),
    path("grappelli/", include("grappelli.urls")),
    path("grappelli-admin/", grappelli_admin_site.urls),
]
