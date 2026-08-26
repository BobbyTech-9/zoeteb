from django.contrib import admin

from .models import AuditLog, CompanySettings, HomepageSection, Statistic


@admin.register(CompanySettings)
class CompanySettingsAdmin(admin.ModelAdmin):
    # Singleton UX: no "add" (only one row, created via load()), no "delete".
    def has_add_permission(self, request):
        return not CompanySettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    fieldsets = (
        ("Identity", {"fields": ("company_name", "tagline", "logo", "favicon")}),
        ("Contact", {"fields": ("email", "phone", "address", "country", "website", "business_hours")}),
        ("Social", {"fields": ("social_linkedin", "social_twitter", "social_facebook", "social_youtube", "social_github")}),
        ("Location", {"fields": ("google_maps_embed_url", "latitude", "longitude")}),
        ("Footer", {"fields": ("footer_description",)}),
        ("SEO Defaults", {"fields": ("seo_default_title", "seo_default_description", "seo_default_og_image")}),
    )


@admin.register(Statistic)
class StatisticAdmin(admin.ModelAdmin):
    list_display = ("label", "value", "is_visible", "display_order")
    list_editable = ("is_visible", "display_order")
    ordering = ("display_order",)


@admin.register(HomepageSection)
class HomepageSectionAdmin(admin.ModelAdmin):
    list_display = ("section_type", "heading", "is_enabled", "display_order")
    list_editable = ("is_enabled", "display_order")
    ordering = ("display_order",)


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ("created_at", "user", "action", "model_name", "object_id", "object_repr")
    list_filter = ("action", "model_name")
    search_fields = ("object_repr", "user__username")
    readonly_fields = [f.name for f in AuditLog._meta.fields]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False
