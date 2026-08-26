"""
apps.labs

Section 13 of the spec — ZOETEB Labs / R&D. Kept as its own app rather
than folded into apps.projects: lab work is pre-commercial (research,
prototyping) and tracked by progress percentage and publications rather
than client/status-of-delivery fields, which don't apply here.
"""
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from apps.core.models import Technology


class ResearchArea(models.Model):
    """
    Own model rather than a hard-coded choices list — same reasoning as
    ServiceCategory — so "Cyber-Physical Systems" or a new research
    focus can be added from the admin without a migration.
    """
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "name"]

    def __str__(self):
        return self.name


class LabProject(models.Model):
    class Status(models.TextChoices):
        RESEARCH = "RESEARCH", "Research"
        PROTOTYPE = "PROTOTYPE", "Prototype"
        TESTING = "TESTING", "Testing"
        ON_HOLD = "ON_HOLD", "On Hold"
        COMPLETED = "COMPLETED", "Completed"

    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True)
    research_area = models.ForeignKey(
        ResearchArea, on_delete=models.SET_NULL, null=True, blank=True, related_name="lab_projects"
    )

    description = models.TextField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.RESEARCH)
    progress = models.PositiveIntegerField(
        default=0, validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Percentage complete (0-100), shown as a progress bar on the public page",
    )

    technologies = models.ManyToManyField(Technology, blank=True, related_name="lab_projects")

    start_date = models.DateField(blank=True, null=True)
    completion_date = models.DateField(
        blank=True, null=True, help_text="Leave blank for ongoing research"
    )

    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)

    seo_title = models.CharField(max_length=200, blank=True)
    seo_description = models.CharField(max_length=300, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "-start_date"]
        indexes = [
            models.Index(fields=["is_published", "display_order"]),
            models.Index(fields=["status"]),
        ]

    def __str__(self):
        return self.name


class LabProjectImage(models.Model):
    lab_project = models.ForeignKey(LabProject, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="labs/images/")
    caption = models.CharField(max_length=200, blank=True)
    is_cover = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return f"{self.lab_project.name} — {self.caption or 'image'}"


class LabPublication(models.Model):
    """A paper, whitepaper, or article associated with a lab project."""
    lab_project = models.ForeignKey(LabProject, on_delete=models.CASCADE, related_name="publications")
    title = models.CharField(max_length=300)
    authors = models.CharField(max_length=300, blank=True)
    venue = models.CharField(max_length=200, blank=True, help_text="Journal, conference, or publisher")
    url = models.URLField(blank=True)
    publication_date = models.DateField(blank=True, null=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "-publication_date"]

    def __str__(self):
        return self.title
