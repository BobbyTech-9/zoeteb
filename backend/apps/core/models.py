"""
apps.core

Company-wide, cross-cutting models that don't belong to a single content
type: global settings, audit trail, and the configurable homepage sections
described in the spec (Section 20). Content models (Service, Project, ...)
live in their own apps, added in later phases, and HomepageSection points
at them generically so the homepage layout stays fully backend-driven.
"""
from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


class CompanySettings(models.Model):
    """
    Singleton model — exactly one row. Holds everything in Section 19
    of the spec (name, tagline, contact info, socials, SEO defaults)
    so it can be edited from the admin without a code deploy.
    """
    company_name = models.CharField(max_length=200, default="ZOETEB")
    tagline = models.CharField(max_length=300, blank=True)
    logo = models.ImageField(upload_to="company/", blank=True, null=True)
    favicon = models.ImageField(upload_to="company/", blank=True, null=True)

    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=32, blank=True)
    address = models.CharField(max_length=300, blank=True)
    country = models.CharField(max_length=100, blank=True)
    website = models.URLField(blank=True)

    # Socials — kept as discrete fields rather than JSON so admin form
    # validation (URLField) applies to each one.
    social_linkedin = models.URLField(blank=True)
    social_twitter = models.URLField(blank=True)
    social_facebook = models.URLField(blank=True)
    social_youtube = models.URLField(blank=True)
    social_github = models.URLField(blank=True)

    business_hours = models.CharField(max_length=200, blank=True)
    footer_description = models.TextField(blank=True)

    google_maps_embed_url = models.URLField(blank=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)

    seo_default_title = models.CharField(max_length=200, blank=True)
    seo_default_description = models.CharField(max_length=300, blank=True)
    seo_default_og_image = models.ImageField(upload_to="company/seo/", blank=True, null=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Company Settings"
        verbose_name_plural = "Company Settings"

    def __str__(self):
        return self.company_name

    def save(self, *args, **kwargs):
        # Enforce singleton: always pk=1.
        self.pk = 1
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        # Prevent deleting the only settings row from ever leaving the
        # site with no CompanySettings object to render the footer/header.
        raise ValidationError("Company Settings cannot be deleted.")

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class Statistic(models.Model):
    """
    Section 21 — editable company statistics ("Projects Completed", etc).
    No fake numbers: `is_visible` lets an admin hide a stat instead of
    inventing a value, which is enforced editorially, not in code.
    """
    label = models.CharField(max_length=100)
    value = models.CharField(max_length=50, help_text='e.g. "120+", "8", "15 countries"')
    icon = models.CharField(max_length=50, blank=True, help_text="Icon identifier used by the frontend icon set")
    display_order = models.PositiveIntegerField(default=0)
    is_visible = models.BooleanField(default=True)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return f"{self.label}: {self.value}"


class HomepageSection(models.Model):
    """
    Section 20 — lets an admin toggle and reorder homepage blocks
    (hero, featured services, featured projects, stats, industries,
    labs, testimonials, articles, CTA) without a code change.

    Content-bearing sections (featured services/projects/etc.) reference
    their source data by querying the relevant app directly at render
    time using `section_type`; this model only controls layout —
    visibility, order, and section-specific heading/subheading text.
    """
    class SectionType(models.TextChoices):
        HERO = "HERO", "Hero"
        FEATURED_SERVICES = "FEATURED_SERVICES", "Featured Services"
        FEATURED_PROJECTS = "FEATURED_PROJECTS", "Featured Projects"
        STATISTICS = "STATISTICS", "Company Statistics"
        INDUSTRIES = "INDUSTRIES", "Industries"
        LABS = "LABS", "Lab Projects"
        TESTIMONIALS = "TESTIMONIALS", "Testimonials"
        ARTICLES = "ARTICLES", "Latest Articles"
        CALL_TO_ACTION = "CALL_TO_ACTION", "Call To Action"

    section_type = models.CharField(max_length=32, choices=SectionType.choices, unique=True)
    heading = models.CharField(max_length=200, blank=True)
    subheading = models.CharField(max_length=300, blank=True)
    is_enabled = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    # Hero-specific fields; unused by other section types but keeping
    # them here avoids a one-row HeroSection model for a single section.
    hero_title = models.CharField(max_length=200, blank=True)
    hero_subtitle = models.CharField(max_length=400, blank=True)
    hero_media = models.FileField(upload_to="homepage/hero/", blank=True, null=True)
    hero_primary_cta_label = models.CharField(max_length=50, blank=True)
    hero_primary_cta_url = models.CharField(max_length=200, blank=True)
    hero_secondary_cta_label = models.CharField(max_length=50, blank=True)
    hero_secondary_cta_url = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return self.get_section_type_display()


class AuditLog(models.Model):
    """
    Section 23/24 — tracks who changed what in the admin dashboard.
    Written by a signal/middleware hook added when the first content
    app lands (Phase 2), so this model is the ledger, not the trigger.
    """
    class Action(models.TextChoices):
        CREATE = "CREATE", "Create"
        UPDATE = "UPDATE", "Update"
        DELETE = "DELETE", "Delete"
        PUBLISH = "PUBLISH", "Publish"
        UNPUBLISH = "UNPUBLISH", "Unpublish"
        LOGIN = "LOGIN", "Login"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name="audit_logs"
    )
    action = models.CharField(max_length=20, choices=Action.choices)
    model_name = models.CharField(max_length=100)
    object_id = models.CharField(max_length=50, blank=True)
    object_repr = models.CharField(max_length=300, blank=True)
    changes = models.JSONField(blank=True, null=True, help_text="Optional before/after diff")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["model_name", "object_id"]),
            models.Index(fields=["-created_at"]),
        ]

    def __str__(self):
        return f"{self.get_action_display()} {self.model_name} #{self.object_id} by {self.user}"


class Technology(models.Model):
    """
    Shared technology/tool tag (e.g. "PLC", "LoRaWAN", "React"), reused
    across Services, Projects, and Lab Projects via M2M rather than each
    app defining its own copy — avoids the duplication the spec (Section 25)
    warns against.
    """
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Technologies"

    def __str__(self):
        return self.name
