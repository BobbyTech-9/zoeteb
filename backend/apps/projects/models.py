"""
apps.projects

Sections 10 + 11 of the spec, merged: rather than a separate CaseStudy
model duplicating most of Project's fields, `Project` carries the full
detail flow (problem -> approach -> architecture -> implementation ->
testing -> results) plus the extra fields a case study needs (metrics,
diagrams, related services). `is_case_study` flips a project into the
richer public case-study layout once an admin has filled those fields in
— one row per project, no risk of the case study drifting out of sync
with the underlying project.
"""
from django.db import models

from apps.core.models import Technology
from apps.industries.models import Industry
from apps.services.models import Service, ServiceCategory


class Project(models.Model):
    class Status(models.TextChoices):
        CONCEPT = "CONCEPT", "Concept"
        RESEARCH = "RESEARCH", "Research"
        PROTOTYPE = "PROTOTYPE", "Prototype"
        DEVELOPMENT = "DEVELOPMENT", "Development"
        TESTING = "TESTING", "Testing"
        DEPLOYMENT = "DEPLOYMENT", "Deployment"
        COMPLETED = "COMPLETED", "Completed"
        MAINTENANCE = "MAINTENANCE", "Maintenance"

    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True)

    client_name = models.CharField(max_length=200, blank=True)
    client_visible = models.BooleanField(
        default=False, help_text="Show client name publicly. Off by default — many engineering clients require NDAs."
    )

    # Reuses ServiceCategory (engineering discipline) instead of a parallel
    # ProjectCategory model — a project and the service it falls under
    # share the same discipline taxonomy.
    category = models.ForeignKey(
        ServiceCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name="projects"
    )
    location = models.CharField(max_length=200, blank=True)

    start_date = models.DateField(blank=True, null=True)
    completion_date = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.CONCEPT)

    summary = models.CharField(max_length=400)

    # The Section 10 detail flow — also doubles as the Section 11
    # case-study content (challenge/solution/implementation/results)
    # so there's exactly one place this narrative lives.
    problem = models.TextField(help_text="The challenge / problem statement")
    engineering_approach = models.TextField(blank=True)
    system_architecture = models.TextField(blank=True)
    implementation = models.TextField(blank=True)
    testing = models.TextField(blank=True)
    results = models.TextField(blank=True)

    technologies = models.ManyToManyField(Technology, blank=True, related_name="projects")
    related_services = models.ManyToManyField(
        Service, blank=True, related_name="related_projects",
        help_text="Services this project demonstrates — shown on both the project and service pages",
    )

    # Phase 4: industries this project falls under.
    industries = models.ManyToManyField(Industry, blank=True, related_name="projects")

    is_case_study = models.BooleanField(
        default=False, help_text="Show the extended case-study layout (metrics, diagrams) instead of the standard project page"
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
            models.Index(fields=["slug"]),
        ]

    def __str__(self):
        return self.name


class ProjectImage(models.Model):
    class ImageType(models.TextChoices):
        PHOTO = "PHOTO", "Photo"
        DIAGRAM = "DIAGRAM", "Diagram"
        SCREENSHOT = "SCREENSHOT", "Screenshot"

    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="projects/images/")
    image_type = models.CharField(max_length=20, choices=ImageType.choices, default=ImageType.PHOTO)
    caption = models.CharField(max_length=200, blank=True)
    is_cover = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return f"{self.project.name} — {self.caption or self.get_image_type_display()}"


class ProjectDocument(models.Model):
    """Supporting documents (spec sheets, reports) attached to a project."""
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="documents")
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to="projects/documents/")
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return self.title


class ProjectMetric(models.Model):
    """Case-study metric, e.g. label='Efficiency gain', value='40%'."""
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="metrics")
    label = models.CharField(max_length=100)
    value = models.CharField(max_length=50)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return f"{self.label}: {self.value}"
