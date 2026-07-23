from functools import wraps
from typing import ClassVar

from django.contrib.admin import AdminSite
from django.contrib.admin import ModelAdmin as DjangoModelAdmin
from django.template.response import SimpleTemplateResponse

from unfold.admin import ModelAdmin as UnfoldModelAdmin
from unfold.sites import UnfoldAdminSite

from .models import User


class TemplateEngineAdminSite(AdminSite):
    template_engine: str

    def _use_template_engine(self, response):
        if isinstance(response, SimpleTemplateResponse):
            response.using = self.template_engine

        return response

    def admin_view(self, view, cacheable=False):
        admin_view = super().admin_view(view, cacheable)

        @wraps(admin_view)
        def themed_view(*args, **kwargs):
            return self._use_template_engine(admin_view(*args, **kwargs))

        return themed_view

    def login(self, request, extra_context=None):
        return self._use_template_engine(super().login(request, extra_context))

    def logout(self, request, extra_context=None):
        return self._use_template_engine(super().logout(request, extra_context))

    def password_change(self, request, extra_context=None):
        return self._use_template_engine(
            super().password_change(request, extra_context)
        )

    def password_change_done(self, request, extra_context=None):
        return self._use_template_engine(
            super().password_change_done(request, extra_context)
        )


class DjangoAdminSite(TemplateEngineAdminSite):
    template_engine = "django_admin"


class GrappelliAdminSite(TemplateEngineAdminSite):
    template_engine = "grappelli_admin"


class ComparisonUserAdminMixin:
    list_display: ClassVar[tuple[str, ...]] = (
        "username",
        "email",
        "first_name",
        "last_name",
        "content_type",
        "is_staff",
        "is_active",
        "date_joined",
        "last_login",
        "weight",
    )
    list_display_links: ClassVar[tuple[str, ...]] = ("username", "content_type")
    list_per_page = 100
    list_select_related: ClassVar[tuple[str, ...]] = ("content_type",)
    ordering: ClassVar[tuple[str, ...]] = ("username",)
    search_fields: ClassVar[tuple[str, ...]] = ("username", "email")


class UnfoldComparisonUserAdmin(ComparisonUserAdminMixin, UnfoldModelAdmin):
    pass


class StandardComparisonUserAdmin(ComparisonUserAdminMixin, DjangoModelAdmin):
    pass


unfold_admin_site = UnfoldAdminSite(name="unfold_admin")
django_admin_site = DjangoAdminSite(name="django_admin")
grappelli_admin_site = GrappelliAdminSite(name="grappelli_admin")

unfold_admin_site.register(User, UnfoldComparisonUserAdmin)
django_admin_site.register(User, StandardComparisonUserAdmin)
grappelli_admin_site.register(User, StandardComparisonUserAdmin)
