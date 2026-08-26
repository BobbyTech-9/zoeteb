"""
apps.services

Implements Section 8/9 of the spec: services are fully database-driven —
create one in the admin and it appears on /services and /services/{slug}
via the API, no code change required.
"""
from django.db import models

from apps.core.models import Technology
from apps.industries.models import Industry


class ServiceCategory(models.Model):
    """
    Kept as its own model (rather than a hard-coded choices list) so an
    admin can add a new engineering discipline later without a migration —
    e.g. adding "Renewable Energy" as a category doesn't need a deploy.
    """
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "name"]
        verbose_name_plural = "Service Categories"

    def __str__(self):
        return self.name


class Service(models.Model):
    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=170, unique=True)
    category = models.ForeignKey(
        ServiceCategory, on_delete=models.PROTECT, related_name="services"
    )

    short_description = models.CharField(
        max_length=300, help_text="Used on /services cards and previews"
    )
    full_description = models.TextField(help_text="Rendered on the /services/{slug} page")

    icon = models.CharField(
        max_length=50, blank=True, help_text="Icon identifier used by the frontend icon set"
    )
    cover_image = models.ImageField(upload_to="services/covers/", blank=True, null=True)

    technologies = models.ManyToManyField(Technology, blank=True, related_name="services")

    # Phase 4: industries this service is relevant to.
    industries = models.ManyToManyField(Industry, blank=True, related_name="services")

    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)

    seo_title = models.CharField(max_length=200, blank=True)
    seo_description = models.CharField(max_length=300, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "name"]
        indexes = [
            models.Index(fields=["is_published", "display_order"]),
        ]

    def __str__(self):
        return self.name


class ServiceFeature(models.Model):
    """A single bullet point under a service (Section 8's "Features")."""
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name="features")
    text = models.CharField(max_length=200)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return self.text
