"""
Django admin integration for pre-launch leads.

Leads are created exclusively through the public landing-page form. The
admin therefore exposes a read-only list and disables manual creation to
avoid diverging from the single submission path.
"""

from django.contrib import admin

from apps.landing_page.models import Lead


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "lead_type", "created_at")
    list_filter = ("lead_type", "created_at")
    search_fields = ("name", "email")
    ordering = ("-created_at",)
    date_hierarchy = "created_at"
    list_per_page = 50

    def has_add_permission(self, request):  # noqa: ARG002
        return False

    def get_readonly_fields(self, request, obj=None):  # noqa: ARG002
        return ("name", "email", "lead_type", "consented_at", "created_at")
