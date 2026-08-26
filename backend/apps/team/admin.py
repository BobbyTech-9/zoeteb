from django.contrib import admin

from apps.core.mixins import AuditLoggingAdminMixin

from .models import Department, Skill, TeamMember


@admin.register(Department)
class DepartmentAdmin(AuditLoggingAdminMixin, admin.ModelAdmin):
    list_display = ("name", "display_order")
    list_editable = ("display_order",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Skill)
class SkillAdmin(AuditLoggingAdminMixin, admin.ModelAdmin):
    list_display = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(TeamMember)
class TeamMemberAdmin(AuditLoggingAdminMixin, admin.ModelAdmin):
    list_display = ("name", "position", "department", "is_active", "display_order", "updated_at")
    list_editable = ("is_active", "display_order")
    list_filter = ("department", "is_active")
    search_fields = ("name", "position", "biography")
    prepopulated_fields = {"slug": ("name",)}
    filter_horizontal = ("skills",)
    autocomplete_fields = ["user"]
    fieldsets = (
        (None, {"fields": ("user", "name", "slug", "position", "department", "profile_image")}),
        ("Content", {"fields": ("biography", "skills")}),
        ("Contact", {"fields": ("public_email", "linkedin_url")}),
        ("Publishing", {"fields": ("is_active", "display_order")}),
    )
