from django.contrib import admin

from apps.core.mixins import AuditLoggingAdminMixin

from .models import LabProject, LabProjectImage, LabPublication, ResearchArea


class LabProjectImageInline(admin.TabularInline):
    model = LabProjectImage
    extra = 1


class LabPublicationInline(admin.TabularInline):
    model = LabPublication
    extra = 0


@admin.register(ResearchArea)
class ResearchAreaAdmin(AuditLoggingAdminMixin, admin.ModelAdmin):
    list_display = ("name", "display_order")
    list_editable = ("display_order",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(LabProject)
class LabProjectAdmin(AuditLoggingAdminMixin, admin.ModelAdmin):
    list_display = (
        "name", "research_area", "status", "progress",
        "is_featured", "is_published", "display_order", "updated_at",
    )
    list_editable = ("is_featured", "is_published", "display_order")
    list_filter = ("research_area", "status", "is_featured", "is_published")
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}
    filter_horizontal = ("technologies",)
    inlines = [LabProjectImageInline, LabPublicationInline]
    fieldsets = (
        (None, {"fields": ("name", "slug", "research_area")}),
        ("Content", {"fields": ("description", "technologies")}),
        ("Status", {"fields": ("status", "progress", "start_date", "completion_date")}),
        ("Publishing", {"fields": ("is_featured", "is_published", "display_order")}),
        ("SEO", {"fields": ("seo_title", "seo_description")}),
    )
