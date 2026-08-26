"""
apps.media_library

Section 27. SCOPE NOTE: this is a browsable, searchable catalog of
uploaded files with metadata — it does not replace the direct
ImageField/FileField uploads already used on Service.cover_image,
Project.images, Article.featured_image, etc. from Phases 2-9.

Rewiring every existing image/file field project-wide to pick from this
library instead of uploading directly (a true shared media picker) would
mean changing every one of those fields from ImageField to a ForeignKey
here, across every app already built — a materially bigger, more invasive
change than "add the media library app". Flagging this rather than
quietly doing a shallow version: if a real shared-picker DAM is what you
want, that's worth its own pass back through the earlier apps.
"""
import os

from django.conf import settings
from django.db import models


class MediaAsset(models.Model):
    class FileType(models.TextChoices):
        IMAGE = "IMAGE", "Image"
        PDF = "PDF", "PDF"
        DOCUMENT = "DOCUMENT", "Document"
        DIAGRAM = "DIAGRAM", "Engineering Diagram"
        LOGO = "LOGO", "Logo"
        OTHER = "OTHER", "Other"

    file = models.FileField(upload_to="media_library/%Y/%m/")
    file_type = models.CharField(max_length=20, choices=FileType.choices, default=FileType.OTHER)

    filename = models.CharField(max_length=255, blank=True, editable=False)
    file_size = models.PositiveIntegerField(blank=True, null=True, editable=False, help_text="Bytes")

    alt_text = models.CharField(max_length=200, blank=True, help_text="Accessibility text for images")
    caption = models.CharField(max_length=200, blank=True)

    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name="uploaded_media"
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-uploaded_at"]
        indexes = [models.Index(fields=["file_type", "-uploaded_at"])]

    def __str__(self):
        return self.filename or self.file.name

    def save(self, *args, **kwargs):
        if self.file:
            self.filename = os.path.basename(self.file.name)
            try:
                self.file_size = self.file.size
            except (OSError, ValueError):
                # Storage backend couldn't report size at save time — not
                # fatal, just leave it null rather than blocking the save.
                pass
        super().save(*args, **kwargs)

    @property
    def file_size_display(self):
        if not self.file_size:
            return "—"
        size = float(self.file_size)
        for unit in ["B", "KB", "MB", "GB"]:
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024
        return f"{size:.1f} TB"
