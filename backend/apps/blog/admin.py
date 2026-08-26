from django.contrib import admin

from apps.core.mixins import AuditLoggingAdminMixin

from .models import Article, Category, Tag


@admin.register(Category)
class CategoryAdmin(AuditLoggingAdminMixin, admin.ModelAdmin):
    list_display = ("name", "display_order")
    list_editable = ("display_order",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Tag)
class TagAdmin(AuditLoggingAdminMixin, admin.ModelAdmin):
    list_display = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Article)
class ArticleAdmin(AuditLoggingAdminMixin, admin.ModelAdmin):
    list_display = ("title", "author", "category", "status", "published_date", "updated_at")
    list_filter = ("status", "category", "tags")
    search_fields = ("title", "excerpt", "content")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("tags",)
    autocomplete_fields = ["author"]
    fieldsets = (
        (None, {"fields": ("title", "slug", "author", "category", "tags", "featured_image")}),
        ("Content", {"fields": ("excerpt", "content")}),
        ("Publishing", {"fields": ("status", "published_date")}),
        ("SEO", {"fields": ("seo_title", "seo_description")}),
    )

    def save_model(self, request, obj, form, change):
        if not change and not obj.author_id:
            obj.author = request.user
        super().save_model(request, obj, form, change)
