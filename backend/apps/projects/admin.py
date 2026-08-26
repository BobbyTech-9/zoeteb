from django.contrib import admin

from apps.core.mixins import AuditLoggingAdminMixin

from .models import Project, ProjectDocument, ProjectImage, ProjectMetric


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1


class ProjectDocumentInline(admin.TabularInline):
    model = ProjectDocument
    extra = 0


class ProjectMetricInline(admin.TabularInline):
    model = ProjectMetric
    extra = 0
    verbose_name = "Case Study Metric"


@admin.register(Project)
class ProjectAdmin(AuditLoggingAdminMixin, admin.ModelAdmin):
    list_display = (
        "name", "category", "status", "is_case_study", "is_featured",
        "is_published", "display_order", "updated_at",
    )
    list_editable = ("is_case_study", "is_featured", "is_published", "display_order")
    list_filter = ("category", "status", "is_case_study", "is_featured", "is_published")
    search_fields = ("name", "summary", "client_name")
    prepopulated_fields = {"slug": ("name",)}
    filter_horizontal = ("technologies", "related_services")
    inlines = [ProjectImageInline, ProjectDocumentInline, ProjectMetricInline]
    fieldsets = (
        (None, {"fields": ("name", "slug", "category", "location", "status")}),
        ("Client", {"fields": ("client_name", "client_visible")}),
        ("Timeline", {"fields": ("start_date", "completion_date")}),
        ("Overview", {"fields": ("summary",)}),
        (
            "Detail / Case Study Narrative",
            {
                "fields": (
                    "problem", "engineering_approach", "system_architecture",
                    "implementation", "testing", "results",
                ),
                "description": "Fill these in to power both the standard project page and, if 'Is case study' is checked, the extended case-study layout.",
            },
        ),
        ("Relations", {"fields": ("technologies", "related_services")}),
        ("Publishing", {"fields": ("is_case_study", "is_featured", "is_published", "display_order")}),
        ("SEO", {"fields": ("seo_title", "seo_description")}),
    )
