from django.contrib import admin

from apps.core.mixins import AuditLoggingAdminMixin

from .models import FAQ, Testimonial


@admin.register(Testimonial)
class TestimonialAdmin(AuditLoggingAdminMixin, admin.ModelAdmin):
    # is_demo is deliberately in list_display (not just the edit form) so
    # it's visible at a glance in the list an admin scans before publishing.
    list_display = ("client_name", "client_company", "rating", "is_demo", "is_published", "is_featured", "display_order")
    list_editable = ("is_published", "is_featured", "display_order")
    list_filter = ("is_demo", "is_published", "is_featured", "rating")
    search_fields = ("client_name", "client_company", "testimonial_text")
    fieldsets = (
        (None, {"fields": ("client_name", "client_company", "client_position", "photo")}),
        ("Content", {"fields": ("testimonial_text", "rating")}),
        ("Publishing", {"fields": ("is_demo", "is_published", "is_featured", "display_order")}),
    )


@admin.register(FAQ)
class FAQAdmin(AuditLoggingAdminMixin, admin.ModelAdmin):
    list_display = ("question", "is_published", "display_order")
    list_editable = ("is_published", "display_order")
    search_fields = ("question", "answer")
