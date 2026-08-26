from django.contrib import admin

from apps.core.mixins import AuditLoggingAdminMixin

from .models import Industry, IndustryImage


class IndustryImageInline(admin.TabularInline):
    model = IndustryImage
    extra = 1


@admin.register(Industry)
class IndustryAdmin(AuditLoggingAdminMixin, admin.ModelAdmin):
    list_display = ("name", "is_published", "display_order", "updated_at")
    list_editable = ("is_published", "display_order")
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [IndustryImageInline]
    fieldsets = (
        (None, {"fields": ("name", "slug", "cover_image")}),
        ("Content", {"fields": ("description", "challenges", "solutions")}),
        ("Publishing", {"fields": ("is_published", "display_order")}),
        ("SEO", {"fields": ("seo_title", "seo_description")}),
    )
