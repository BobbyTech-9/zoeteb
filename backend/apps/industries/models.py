"""
apps.industries

Section 12 of the spec. Services/projects served are NOT duplicated here —
Industry is the target of the M2M defined on Service and Project, so
`industry.services.all()` / `industry.projects.all()` (via related_name)
gives the relation from either direction without storing it twice.
"""
from django.db import models


class Industry(models.Model):
    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=170, unique=True)

    description = models.TextField(blank=True)
    challenges = models.TextField(blank=True, help_text="Common challenges this industry faces")
    solutions = models.TextField(blank=True, help_text="How ZOETEB addresses those challenges")

    cover_image = models.ImageField(upload_to="industries/", blank=True, null=True)

    is_published = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)

    seo_title = models.CharField(max_length=200, blank=True)
    seo_description = models.CharField(max_length=300, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "name"]
        verbose_name_plural = "Industries"
        indexes = [
            models.Index(fields=["is_published", "display_order"]),
        ]

    def __str__(self):
        return self.name


class IndustryImage(models.Model):
    """Gallery image beyond the single cover_image (Section 12's "images")."""
    industry = models.ForeignKey(Industry, on_delete=models.CASCADE, related_name="gallery_images")
    image = models.ImageField(upload_to="industries/gallery/")
    caption = models.CharField(max_length=200, blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return f"{self.industry.name} — {self.caption or 'image'}"
