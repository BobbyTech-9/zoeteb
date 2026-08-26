"""
apps.accounts

Custom User model with role-based permissions for the ZOETEB admin dashboard.
Role checks are used by DRF permission classes (see permissions.py, added in
a later phase alongside the first protected endpoints) and can also be used
directly in Django admin / views.
"""
from django.contrib.auth.models import AbstractUser
from django.db import models


class Role(models.TextChoices):
    SUPER_ADMIN = "SUPER_ADMIN", "Super Admin"
    ADMIN = "ADMIN", "Admin"
    EDITOR = "EDITOR", "Editor"
    PROJECT_MANAGER = "PROJECT_MANAGER", "Project Manager"
    STAFF = "STAFF", "Staff"


class User(AbstractUser):
    """
    Extends Django's built-in user with a role field.

    Kept intentionally lean — profile-style fields (avatar, bio, socials)
    belong to TeamMember (Phase 7), which links back here via `user`
    so a person can have both a login and a public team profile without
    duplicating data.
    """
    role = models.CharField(max_length=32, choices=Role.choices, default=Role.STAFF)
    phone = models.CharField(max_length=32, blank=True)
    is_active_staff = models.BooleanField(
        default=True,
        help_text="Soft-disable an account without deleting it (revokes dashboard access).",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["username"]

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"

    # --- convenience role checks -------------------------------------------------
    @property
    def is_super_admin(self):
        return self.role == Role.SUPER_ADMIN

    @property
    def can_manage_company_settings(self):
        return self.role in {Role.SUPER_ADMIN, Role.ADMIN}

    @property
    def can_manage_content(self):
        """Services, projects, industries, labs, homepage sections, etc."""
        return self.role in {Role.SUPER_ADMIN, Role.ADMIN, Role.EDITOR, Role.PROJECT_MANAGER}

    @property
    def can_manage_articles(self):
        return self.role in {Role.SUPER_ADMIN, Role.ADMIN, Role.EDITOR}

    @property
    def can_manage_projects(self):
        return self.role in {Role.SUPER_ADMIN, Role.ADMIN, Role.PROJECT_MANAGER}

    @property
    def can_manage_users(self):
        return self.role == Role.SUPER_ADMIN
