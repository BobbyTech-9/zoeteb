"""
apps.inquiries

Sections 16 + 17. Grouped in one app — Inquiry and QuoteRequest are two
forms feeding the same sales pipeline (PipelineStatus is shared between
them) even though they collect different fields.

SECURITY NOTE: these are the only models in the project meant to accept
unauthenticated public writes (see IsStaffOrCreateOnly in apps.core.permissions).
Never relax read access on these endpoints — they hold submitters' PII
(email, phone, company) that only staff should ever be able to list.
"""
from django.core.validators import FileExtensionValidator
from django.db import models

from apps.services.models import Service, ServiceCategory


class PipelineStatus(models.TextChoices):
    NEW = "NEW", "New"
    CONTACTED = "CONTACTED", "Contacted"
    QUALIFIED = "QUALIFIED", "Qualified"
    PROPOSAL = "PROPOSAL", "Proposal"
    WON = "WON", "Won"
    LOST = "LOST", "Lost"
    ARCHIVED = "ARCHIVED", "Archived"


class Inquiry(models.Model):
    full_name = models.CharField(max_length=150)
    company = models.CharField(max_length=150, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=32, blank=True)
    country = models.CharField(max_length=100, blank=True)

    service_required = models.ForeignKey(
        Service, on_delete=models.SET_NULL, null=True, blank=True, related_name="inquiries"
    )
    project_type = models.CharField(max_length=150, blank=True)
    budget_range = models.CharField(max_length=100, blank=True)
    message = models.TextField()
    attachment = models.FileField(
        upload_to="inquiries/attachments/", blank=True, null=True,
        validators=[FileExtensionValidator(allowed_extensions=["pdf", "doc", "docx", "png", "jpg", "jpeg"])],
    )
    consent = models.BooleanField(default=False, help_text="Submitter agreed to be contacted / data processing")

    status = models.CharField(max_length=20, choices=PipelineStatus.choices, default=PipelineStatus.NEW)
    internal_notes = models.TextField(blank=True, help_text="Staff-only — never exposed via the public API")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "Inquiries"
        indexes = [models.Index(fields=["status", "-created_at"])]

    def __str__(self):
        return f"{self.full_name} — {self.get_status_display()}"


class QuoteRequest(models.Model):
    full_name = models.CharField(max_length=150)
    company = models.CharField(max_length=150, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=32, blank=True)
    country = models.CharField(max_length=100, blank=True)

    project_description = models.TextField()
    engineering_discipline = models.ForeignKey(
        ServiceCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name="quote_requests"
    )
    required_services = models.ManyToManyField(Service, blank=True, related_name="quote_requests")
    expected_timeline = models.CharField(max_length=100, blank=True)
    location = models.CharField(max_length=200, blank=True)
    budget_range = models.CharField(max_length=100, blank=True)
    additional_requirements = models.TextField(blank=True)
    consent = models.BooleanField(default=False)

    status = models.CharField(max_length=20, choices=PipelineStatus.choices, default=PipelineStatus.NEW)
    internal_notes = models.TextField(blank=True, help_text="Staff-only — never exposed via the public API")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [models.Index(fields=["status", "-created_at"])]

    def __str__(self):
        return f"{self.full_name} — {self.get_status_display()}"


class QuoteDocument(models.Model):
    """Supporting documents attached to a quote request."""
    quote_request = models.ForeignKey(QuoteRequest, on_delete=models.CASCADE, related_name="documents")
    title = models.CharField(max_length=200, blank=True)
    file = models.FileField(
        upload_to="inquiries/quote_documents/",
        validators=[FileExtensionValidator(allowed_extensions=["pdf", "doc", "docx", "png", "jpg", "jpeg", "xlsx"])],
    )

    def __str__(self):
        return self.title or self.file.name
