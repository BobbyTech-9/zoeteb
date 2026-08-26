"""
apps.testimonials_faq

Sections 18 + 22. Grouped into one app because both models are small,
standalone, and don't relate to each other or need heavy nested data —
splitting them into two separate apps would mean two apps.py, two
migrations folders, etc. for very little content each.
"""
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Testimonial(models.Model):
    client_name = models.CharField(max_length=150)
    client_company = models.CharField(max_length=150, blank=True)
    client_position = models.CharField(max_length=150, blank=True)

    testimonial_text = models.TextField()
    photo = models.ImageField(upload_to="testimonials/", blank=True, null=True)
    rating = models.PositiveSmallIntegerField(
        blank=True, null=True, validators=[MinValueValidator(1), MaxValueValidator(5)]
    )

    is_demo = models.BooleanField(
        default=False,
        help_text="Mark placeholder/demo testimonials. Spec requires these are clearly labelled and never presented as real client feedback.",
    )
    is_published = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "-created_at"]

    def __str__(self):
        return f"{self.client_name} ({self.client_company})" if self.client_company else self.client_name


class FAQ(models.Model):
    question = models.CharField(max_length=300)
    answer = models.TextField()
    is_published = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "FAQ"
        verbose_name_plural = "FAQs"
        ordering = ["display_order", "id"]

    def __str__(self):
        return self.question
