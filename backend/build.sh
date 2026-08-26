#!/usr/bin/env bash
# Render runs this as the backend's Build Command.
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py makemigrations accounts core services projects industries \
  labs blog team testimonials_faq inquiries media_library
python manage.py migrate

# Both idempotent -- safe to run on every deploy. bootstrap_admin only
# acts if DJANGO_SUPERUSER_USERNAME/PASSWORD are set AND that username
# doesn't already exist (see the command's docstring). Exists because
# Render's free tier has no interactive Shell to run createsuperuser by hand.
python manage.py bootstrap_admin
python manage.py seed_demo_data