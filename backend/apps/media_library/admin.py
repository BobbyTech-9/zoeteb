from django.contrib import admin
from django.utils.html import format_html

from apps.core.mixins import AuditLoggingAdminMixin

from .models import MediaAsset


@admin.register(MediaAsset)
class MediaAssetAdmin(AuditLoggingAdminMixin, admin.ModelAdmin):
    list_display = ("thumbnail", "filename", "file_type", "file_size_display", "uploaded_by", "uploaded_at")
    list_filter = ("file_type",)
    search_fields = ("filename", "caption", "alt_text")
    readonly_fields = ("filename", "file_size_display", "uploaded_by", "uploaded_at", "preview")
    fieldsets = (
        (None, {"fields": ("file", "file_type", "preview")}),
        ("Metadata", {"fields": ("alt_text", "caption", "filename", "file_size_display")}),
        ("Upload info", {"fields": ("uploaded_by", "uploaded_at")}),
    )

    def save_model(self, request, obj, form, change):
        if not change and not obj.uploaded_by_id:
            obj.uploaded_by = request.user
        super().save_model(request, obj, form, change)

    def thumbnail(self, obj):
        if obj.file_type == MediaAsset.FileType.IMAGE and obj.file:
            return format_html('<img src="{}" style="height:40px;width:auto;border-radius:4px;" />', obj.file.url)
        return "—"

    def preview(self, obj):
        if obj.file_type == MediaAsset.FileType.IMAGE and obj.file:
            return format_html('<img src="{}" style="max-height:300px;width:auto;" />', obj.file.url)
        if obj.file:
            return format_html('<a href="{}" target="_blank">Open file</a>', obj.file.url)
        return "—"
