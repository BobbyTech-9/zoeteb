"""
apps.core.permissions

Role-based DRF permissions shared across every content app (Services,
Projects, Industries, Labs, Articles, ...). Each class maps to one of
the `can_*` properties on accounts.User so the role logic itself stays
defined in exactly one place (the User model) and these are just thin
adapters for DRF's permission interface.

All of them allow unauthenticated GET/HEAD/OPTIONS (public read of
published content) and require the relevant role for write methods.
"""
from rest_framework.permissions import SAFE_METHODS, BasePermission


class _RoleWritePermission(BasePermission):
    """Base class: safe methods always allowed, writes need the role check."""

    role_check_attr = None  # subclasses set this to a User property name

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        user = request.user
        return bool(
            user
            and user.is_authenticated
            and getattr(user, "is_active_staff", False)
            and getattr(user, self.role_check_attr, False)
        )


class IsContentManagerOrReadOnly(_RoleWritePermission):
    """Services, Industries, Solutions, Homepage sections, FAQs, Testimonials."""
    role_check_attr = "can_manage_content"


class IsProjectManagerOrReadOnly(_RoleWritePermission):
    """Projects, Case Studies, Lab Projects."""
    role_check_attr = "can_manage_projects"


class IsArticleManagerOrReadOnly(_RoleWritePermission):
    """Blog / Insights articles."""
    role_check_attr = "can_manage_articles"


class IsCompanyAdminOrReadOnly(_RoleWritePermission):
    """CompanySettings, Statistics, Users."""
    role_check_attr = "can_manage_company_settings"


class IsSuperAdmin(BasePermission):
    """No read-only carve-out — used for user management endpoints."""

    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and getattr(user, "is_super_admin", False))


class IsStaffOrCreateOnly(BasePermission):
    """
    Inquiries & Quote Requests (Section 16/17): the public must be able to
    SUBMIT the contact/quote form without logging in, but must never be
    able to LIST or READ other people's submitted contact details — the
    opposite shape from every other permission class here, where reads
    are public and writes are role-gated. No role in Section 24 is
    explicitly assigned to sales-pipeline management, so this checks
    for any authenticated, active staff account rather than a specific
    role — narrow that down later if the business wants only certain
    roles (e.g. Admin/Staff, not Editor) touching the inquiry pipeline.
    """

    def has_permission(self, request, view):
        if request.method == "POST":
            return True
        user = request.user
        return bool(user and user.is_authenticated and getattr(user, "is_active_staff", False))


class IsContentManager(BasePermission):
    """
    No SAFE_METHODS carve-out at all — used for the internal Media
    Library (Section 27), which isn't part of the public API surface.
    Unlike Service/Project/etc., there's no public "/media" listing page,
    so even GET requires the can_manage_content role.
    """

    def has_permission(self, request, view):
        user = request.user
        return bool(
            user and user.is_authenticated
            and getattr(user, "is_active_staff", False)
            and getattr(user, "can_manage_content", False)
        )


class IsActiveStaff(BasePermission):
    """
    Any authenticated, active staff account — regardless of specific
    role. Used for the admin dashboard overview (Section 23), which
    every role should be able to view even if most of its numbers
    (managing inquiries, editing content) are role-gated elsewhere.
    """

    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and getattr(user, "is_active_staff", False))
