from django.contrib import admin
from .models import ShrimpFarmingCompany, ExportingCompany

@admin.register(ShrimpFarmingCompany)
class ShrimpFarmingCompanyAdmin(admin.ModelAdmin):
    """
    Custom admin panel configuration for ShrimpFarmingCompany model.
    """
    list_display = (
        "company_name",
        "ceo_name",
        "location",
        "phone_number",
        "created_at",
        "updated_at",
    )
    search_fields = ("company_name", "ceo_name", "location", "phone_number")
    list_filter = ("location", "created_at", "updated_at")
    readonly_fields = ("created_at", "updated_at")
    fieldsets = (
        (
            "Company Information",
            {
                "fields": (
                    "company_name",
                    "ceo_name",
                    "location",
                    "address",
                    "logo",
                    "phone_number",
                    "password",
                )
            },
        ),
        (
            "Timestamps",
            {"fields": ("created_at", "updated_at"), "classes": ("collapse",)},
        ),
    )

@admin.register(ExportingCompany)
class ExportingCompanyAdmin(admin.ModelAdmin):
    """
    Custom admin panel configuration for ExportingCompany model.
    """
    list_display = (
        "company_name",
        "ceo_name",
        "location",
        "phone_number",
        "created_at",
        "updated_at",
    )
    search_fields = ("company_name", "ceo_name", "location", "phone_number")
    list_filter = ("location", "created_at", "updated_at")
    readonly_fields = ("created_at", "updated_at")
    fieldsets = (
        (
            "Company Information",
            {
                "fields": (
                    "company_name",
                    "ceo_name",
                    "location",
                    "address",
                    "logo",
                    "phone_number",
                    "password",
                )
            },
        ),
        (
            "Timestamps",
            {"fields": ("created_at", "updated_at"), "classes": ("collapse",)},
        ),
    )