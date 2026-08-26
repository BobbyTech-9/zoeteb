"""
apps.blog

Section 14 — Insights / engineering publications. Category and Tag are
blog-specific here (editorial taxonomy like "Industry Insights", "Case
Studies") rather than reusing ServiceCategory, which represents
engineering disciplines — a different, unrelated taxonomy even though
both happen to be "a name + a slug".
"""
from django.conf import settings
from django.db import models
from django.db.models import Q
from django.utils import timezone


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "name"]
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=70, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Article(models.Model):
    class Status(models.TextChoices):
        DRAFT = "DRAFT", "Draft"
        SCHEDULED = "SCHEDULED", "Scheduled"
        PUBLISHED = "PUBLISHED", "Published"
        ARCHIVED = "ARCHIVED", "Archived"

    title = models.CharField(max_length=250)
    slug = models.SlugField(max_length=280, unique=True)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name="articles"
    )
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name="articles")
    tags = models.ManyToManyField(Tag, blank=True, related_name="articles")

    excerpt = models.CharField(max_length=300)
    content = models.TextField()
    featured_image = models.ImageField(upload_to="blog/", blank=True, null=True)

    status = models.CharField(max_length=20, choices=Status.choices, default=Status.DRAFT)
    published_date = models.DateTimeField(
        blank=True, null=True,
        help_text="Set a future date with status=Scheduled to auto-publish; public API hides it until this passes.",
    )

    seo_title = models.CharField(max_length=200, blank=True)
    seo_description = models.CharField(max_length=300, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-published_date", "-created_at"]
        indexes = [
            models.Index(fields=["status", "published_date"]),
            models.Index(fields=["slug"]),
        ]

    def __str__(self):
        return self.title

    @classmethod
    def visible_q(cls):
        """
        The publicly-visible-article rule as a Q-expression, so it can be
        used inside a queryset filter (ArticleViewSet, the homepage
        aggregator, anywhere else that needs "visible articles").
        Single source of truth — see is_publicly_visible below, which
        expresses the same rule for a single already-fetched instance.
        """
        now = timezone.now()
        return (
            Q(status=cls.Status.PUBLISHED) & (Q(published_date__isnull=True) | Q(published_date__lte=now))
        ) | (
            Q(status=cls.Status.SCHEDULED) & Q(published_date__lte=now)
        )

    @classmethod
    def visible(cls):
        return cls.objects.filter(cls.visible_q())

    @property
    def is_publicly_visible(self):
        """
        Published, or Scheduled with a publish date that has now passed —
        there's no background job flipping status at the scheduled time,
        so "scheduled and due" has to count as visible at query time.
        Same rule as visible_q(), expressed for a single instance instead
        of a queryset — kept in sync by hand since a Q-expression and a
        boolean check can't share one implementation.
        """
        if self.status == self.Status.PUBLISHED:
            return self.published_date is None or self.published_date <= timezone.now()
        if self.status == self.Status.SCHEDULED:
            return self.published_date is not None and self.published_date <= timezone.now()
        return False
