from django.contrib import admin

from apps.core.mixins import AuditLoggingAdminMixin

from .models import Inquiry, QuoteDocument, QuoteRequest


@admin.register(Inquiry)
class InquiryAdmin(AuditLoggingAdminMixin, admin.ModelAdmin):
    list_display = ("full_name", "company", "email", "service_required", "status", "created_at")
    list_editable = ("status",)
    list_filter = ("status", "service_required", "country")
    search_fields = ("full_name", "company", "email", "message")
    readonly_fields = (
        "full_name", "company", "email", "phone", "country",
        "service_required", "project_type", "budget_range", "message",
        "attachment", "consent", "created_at", "updated_at",
    )
    fieldsets = (
        ("Submitted by client (read-only)", {
            "fields": (
                "full_name", "company", "email", "phone", "country",
                "service_required", "project_type", "budget_range", "message", "attachment", "consent",
            ),
        }),
        ("Sales pipeline", {"fields": ("status", "internal_notes")}),
        ("Timestamps", {"fields": ("created_at", "updated_at")}),
    )

    def has_add_permission(self, request):
        # Inquiries only ever come from the public form, never created in admin.
        return False


class QuoteDocumentInline(admin.TabularInline):
    model = QuoteDocument
    extra = 0
    readonly_fields = ("title", "file")

    def has_add_permission(self, request, obj=None):
        return False


@admin.register(QuoteRequest)
class QuoteRequestAdmin(AuditLoggingAdminMixin, admin.ModelAdmin):
    list_display = ("full_name", "company", "email", "engineering_discipline", "status", "created_at")
    list_editable = ("status",)
    list_filter = ("status", "engineering_discipline", "country")
    search_fields = ("full_name", "company", "email", "project_description")
    filter_horizontal = ("required_services",)
    inlines = [QuoteDocumentInline]
    readonly_fields = (
        "full_name", "company", "email", "phone", "country", "project_description",
        "engineering_discipline", "required_services", "expected_timeline",
        "location", "budget_range", "additional_requirements", "consent",
        "created_at", "updated_at",
    )
    fieldsets = (
        ("Submitted by client (read-only)", {
            "fields": (
                "full_name", "company", "email", "phone", "country", "project_description",
                "engineering_discipline", "required_services", "expected_timeline",
                "location", "budget_range", "additional_requirements", "consent",
            ),
        }),
        ("Sales pipeline", {"fields": ("status", "internal_notes")}),
        ("Timestamps", {"fields": ("created_at", "updated_at")}),
    )

    def has_add_permission(self, request):
        return False
