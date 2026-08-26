#!/usr/bin/env bash
# Render runs this as the backend's Build Command.
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py makemigrations accounts core services projects industries \
  labs blog team testimonials_faq inquiries media_library
python manage.py migrate