# ZOETEB Backend

Full-stack engineering/technology company platform — Django REST Framework
backend. Built incrementally in chat (see phase notes below); **not yet
installed or run anywhere** — this README gets it running for the first
time in an environment with real internet access (e.g. Claude Code).

## Current state — read this first

- **Backend API: complete.** All 12 apps below are written, and every
  file has been checked with `python -m py_compile` after each change.
  That confirms *syntax* is valid — it does **not** confirm the code
  actually runs, since this was built in a sandbox with no network
  access (couldn't `pip install`, couldn't run a real Postgres, couldn't
  run `manage.py check` or the test client). Treat this as
  reviewed-but-unexecuted code.
- **No migrations exist yet.** Each app has an empty `migrations/`
  package (just `__init__.py`) — see Setup step 4.
- **Seed/demo data exists** as a management command (`seed_demo_data`,
  step 6 below) — clearly-labelled placeholder content per Section 39.
  **No tests** (Section 42), **no Docker config** (Section 43), and (in
  this backend repo) no frontend — the Next.js app lives in a sibling
  `frontend/` directory, not documented in this README.
- **First real test to run** after setup: `python manage.py check`,
  then `makemigrations`/`migrate`, then hit `/api/services/` and
  `/api/homepage/` with the dev server up. That will surface any
  runtime issue static compilation couldn't catch (the most likely
  category: a serializer field name that doesn't quite match a model
  field, or an import-order edge case).

## What's built (by phase)

| Phase | App | Contents |
|---|---|---|
| 1 | `accounts`, `core` | Role-based `User`, `CompanySettings` (singleton), `Statistic`, `HomepageSection`, `AuditLog`, `Technology` |
| 2 | `services` | `Service`, `ServiceCategory`, `ServiceFeature` |
| 3 | `projects` | `Project` (case studies merged in), `ProjectImage`, `ProjectDocument`, `ProjectMetric` |
| 4 | `industries` | `Industry`, `IndustryImage` |
| 5 | `labs` | `ResearchArea`, `LabProject`, `LabProjectImage`, `LabPublication` |
| 6 | `blog` | `Category`, `Tag`, `Article` (draft/scheduled/published/archived) |
| 7 | `team` | `Department`, `Skill`, `TeamMember` (optional link to `User`) |
| 8 | `testimonials_faq` | `Testimonial` (with `is_demo` flag), `FAQ` |
| 9 | `inquiries` | `Inquiry`, `QuoteRequest`, `QuoteDocument` — public submit, staff-only read |
| 10 | `media_library` | `MediaAsset` — internal catalog, see scope note in the app's `models.py` |
| 11 | `accounts` (auth), `dashboard` | JWT login/refresh/logout, `/me/`, admin dashboard stats aggregation |
| 12 | `core` (company-settings), `homepage` | Public company info endpoint, homepage section aggregation |

Every app's role in the system, and any non-obvious decision made while
building it, is documented in that app's own docstrings/comments —
particularly worth reading: `apps/media_library/models.py` (scope
boundary), `apps/inquiries/models.py` (security model), and
`apps/blog/models.py` (`Article.visible_q()` — the single source of
truth for publish/schedule visibility).

## Setup

### 1. Prerequisites
- Python 3.11+
- PostgreSQL 14+, running, with a database and user created for this project
- (Recommended) a virtual environment

### 2. Install dependencies
```bash
cd backend
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure environment
```bash
cp .env.example .env
# Edit .env: set DJANGO_SECRET_KEY (see the comment in .env.example for
# how to generate one) and your real Postgres credentials.
```

### 4. Database
```bash
# Create the Postgres role/database first, matching your .env values, e.g.:
#   createuser zoeteb
#   createdb zoeteb -O zoeteb

python manage.py makemigrations accounts core services projects industries \
  labs blog team testimonials_faq inquiries media_library
python manage.py migrate
```
`dashboard` and `homepage` have no models, so they need no migrations —
if `makemigrations` without app names tries to touch them, that's fine,
it'll just report "No changes detected" for those two.

### 5. Create an admin account
```bash
python manage.py createsuperuser
```
Then set that user's `role` to `SUPER_ADMIN` — the createsuperuser
command sets Django's `is_superuser`/`is_staff` flags, but the app's own
`role` field (used by every permission class in this project) defaults
to `STAFF` and isn't set by that command. Easiest fix: log into
`/admin/`, open the user, set Role to "Super Admin".

### 6. Seed demo content (optional but recommended)
```bash
python manage.py seed_demo_data
```
Populates services, projects (including one full case study), industries,
a lab project, a blog article, a team member, a testimonial, FAQs, and
homepage sections — so the site isn't empty on first run. Every piece of
demo content is clearly labelled (`[DEMO]` prefixes, `Testimonial.is_demo`,
etc.) per Section 39 — see the command's own docstring
(`apps/core/management/commands/seed_demo_data.py`) for exactly how each
type is marked. Statistics are seeded with `value="0"` and
`is_visible=False` — real numbers and explicit visibility are left for
an admin to set, since Section 21 forbids inventing them. Safe to re-run;
every object uses `get_or_create`.

### 7. Run
```bash
python manage.py runserver
```
- Admin dashboard: `http://localhost:8000/admin/`
- API root: `http://localhost:8000/api/` (browsable DRF UI in `DEBUG` mode)
- Try: `GET /api/services/`, `GET /api/homepage/`, `GET /api/company-settings/`

### 8. First things to check
Company settings and homepage sections are now populated if you ran the
seed command in step 6. If you skipped it, nothing shows on
`/api/homepage/` until an admin:
1. Creates at least one `HomepageSection` per block they want live
   (`is_enabled=True`), via `/admin/core/homepagesection/`.
2. Fills in `CompanySettings` (`/admin/core/companysettings/`).
3. Adds real content — services, projects, etc. — and marks it
   `is_published=True` (and `is_featured=True` for anything that should
   show on the homepage).

## API surface

Every app mounts its routes under `/api/` — see `config/urls.py` for the
full list, and each app's `urls.py`/`views.py` for query parameters
(most support `?search=`, and content apps support filters like
`?category=`, `?featured=`, `?status=`).

Auth: `POST /api/auth/login/` (returns `access`/`refresh`/`user`),
`POST /api/auth/refresh/`, `POST /api/auth/logout/` (blacklists the
refresh token), `GET/PATCH /api/auth/me/`.

## Known gaps / next steps

- **Migrations, `check`, and any real request have never been run** —
  see "Current state" above. Run `python manage.py check` immediately
  after `pip install` and before anything else.
- **No automated tests** (Section 42).
- **No Docker config** (Section 43) — deployment is currently manual.
- **Media Library is a catalog, not a shared picker** — see the scope
  note at the top of `apps/media_library/models.py`. Existing content
  models still upload images/files directly rather than selecting from
  this library.
- **No frontend yet.** This is the Django REST API only.
