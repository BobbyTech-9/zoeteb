"""
apps.team

Section 15 — dynamic team database, nothing hard-coded. Department and
Skill are their own models (same reusable-tag pattern as ServiceCategory
and Technology) so an admin can add "Research & Development" as a
department or "PLC Programming" as a skill without a migration.
"""
from django.conf import settings
from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "name"]

    def __str__(self):
        return self.name


class Skill(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class TeamMember(models.Model):
    """
    `user` is an OPTIONAL one-to-one link to the accounts.User who logs
    into the admin dashboard — a public team profile can exist without
    a login (e.g. a technician not given dashboard access), and a User
    can exist without a public profile (e.g. a super-admin who isn't
    publicly listed). Neither record duplicates the other's data:
    login credentials/role stay on User, public bio/position stay here.
    """
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name="team_profile"
    )

    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=170, unique=True)
    position = models.CharField(max_length=150)
    department = models.ForeignKey(
        Department, on_delete=models.SET_NULL, null=True, blank=True, related_name="members"
    )

    biography = models.TextField(blank=True)
    profile_image = models.ImageField(upload_to="team/", blank=True, null=True)

    public_email = models.EmailField(blank=True, help_text="Public contact email — independent of login email")
    linkedin_url = models.URLField(blank=True)

    skills = models.ManyToManyField(Skill, blank=True, related_name="team_members")

    is_active = models.BooleanField(default=True, help_text="Unpublish a departed team member without deleting history")
    display_order = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "name"]
        indexes = [
            models.Index(fields=["is_active", "display_order"]),
        ]

    def __str__(self):
        return f"{self.name} — {self.position}"
