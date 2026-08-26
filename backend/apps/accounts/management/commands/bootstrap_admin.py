"""
python manage.py bootstrap_admin

For deploy targets with no interactive shell (e.g. Render's free tier)
- reads DJANGO_SUPERUSER_USERNAME / DJANGO_SUPERUSER_EMAIL /
DJANGO_SUPERUSER_PASSWORD from the environment and creates that user
as a superuser with role=SUPER_ADMIN, which plain `createsuperuser`
doesn't set (it only sets Django's own is_superuser/is_staff flags -
this project's own permission classes all check the `role` field).

Safe to run on every deploy: does nothing if DJANGO_SUPERUSER_USERNAME
isn't set (local dev), and does nothing if that username already
exists (never silently resets a password you've since changed).
"""
import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from apps.accounts.models import Role


class Command(BaseCommand):
    help = "Creates a SUPER_ADMIN superuser from DJANGO_SUPERUSER_* env vars, if set and not already created."

    def handle(self, *args, **options):
        username = os.environ.get("DJANGO_SUPERUSER_USERNAME")
        password = os.environ.get("DJANGO_SUPERUSER_PASSWORD")
        email = os.environ.get("DJANGO_SUPERUSER_EMAIL", "")

        if not username or not password:
            self.stdout.write("DJANGO_SUPERUSER_USERNAME/PASSWORD not set - skipping admin bootstrap.")
            return

        User = get_user_model()
        if User.objects.filter(username=username).exists():
            self.stdout.write(f"User '{username}' already exists - skipping (won't reset password/role).")
            return

        User.objects.create_superuser(
            username=username, email=email, password=password, role=Role.SUPER_ADMIN
        )
        self.stdout.write(self.style.SUCCESS(f"Created superuser '{username}' with role=SUPER_ADMIN."))
