from django.contrib import admin

from apps.core.mixins import AuditLoggingAdminMixin

from .models import Service, ServiceCategory, ServiceFeature


class ServiceFeatureInline(admin.TabularInline):
    model = ServiceFeature
    extra = 1


@admin.register(ServiceCategory)
class ServiceCategoryAdmin(AuditLoggingAdminMixin, admin.ModelAdmin):
    list_display = ("name", "display_order")
    list_editable = ("display_order",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Service)
class ServiceAdmin(AuditLoggingAdminMixin, admin.ModelAdmin):
    list_display = ("name", "category", "is_featured", "is_published", "display_order", "updated_at")
    list_editable = ("is_featured", "is_published", "display_order")
    list_filter = ("category", "is_featured", "is_published")
    search_fields = ("name", "short_description")
    prepopulated_fields = {"slug": ("name",)}
    filter_horizontal = ("technologies",)
    inlines = [ServiceFeatureInline]
    fieldsets = (
        (None, {"fields": ("name", "slug", "category", "icon", "cover_image")}),
        ("Content", {"fields": ("short_description", "full_description", "technologies")}),
        ("Publishing", {"fields": ("is_featured", "is_published", "display_order")}),
        ("SEO", {"fields": ("seo_title", "seo_description")}),
    )
