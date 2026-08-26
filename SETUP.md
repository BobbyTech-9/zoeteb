# ZOETEB — Full Setup Guide

This repo has two halves that run separately and talk over HTTP:

```
zoeteb/
├── backend/     Django REST API (see backend/README.md for backend-only detail)
└── frontend/    Next.js site, consumes the backend's /api/ endpoints
```

## Before you start — what "finished" means here

Every file in this repo was written in a sandboxed environment with **no
internet access** — no `pip install`, no `npm install`, no real Postgres,
no dev server, no browser. What was actually done instead, on every file:

- **Backend**: every `.py` file compiled clean with `python -m py_compile`
  (97 files, zero syntax errors). Every app is registered in
  `INSTALLED_APPS`, every app's `urls.py` is mounted in `config/urls.py`
  — verified by diffing the two lists, not by eye. Every serializer
  field was cross-checked against its model's actual field names by
  extracting both programmatically and diffing them (this caught real
  bugs along the way — see backend/README.md's phase notes).
- **Frontend**: every `.tsx`/`.ts` file's imports were cross-checked
  against actual exports (component names, `lib/api.ts` functions/types)
  by extracting both and diffing — not assumed correct by pattern
  matching. `lib/api.ts` type-checks clean with `tsc` (the only
  ignorable errors are two environment-only ones: `process.env` needs
  `@types/node`, and Next.js's `fetch` cache options need Next's own
  type augmentation — both resolve automatically once `npm install`
  actually runs somewhere with network access).
- **What this does NOT mean**: that it runs. Static checks catch typos,
  mismatched names, and inconsistent shapes — they cannot catch a
  runtime-only issue (a query that raises on real data, a race
  condition, an environment-specific failure). Treat this as
  **reviewed-and-internally-consistent, not battle-tested.**

**The very first thing to do** after unzipping, before trusting anything
else in this guide: run the backend's `python manage.py check` and the
frontend's `npm run build`. Both are fast, and both will surface any
remaining issue immediately rather than you discovering it mid-feature.

## Deploying to Render (no local install needed)

If you'd rather skip installing Python/Node/Postgres locally entirely,
this repo is set up to deploy straight to Render. You still need **Git**
installed locally (to push code to GitHub, which Render deploys from) —
everything else runs on Render's servers, not your machine.

### What you need first
1. A **GitHub account** (free) — Render deploys from a Git repo, not a
   zip upload.
2. A **Render account** (free) — https://render.com, sign up with GitHub
   for the simplest connection flow.
3. **Git for Windows** installed locally — https://git-scm.com/download/win
   (default install options are fine). Restart your terminal after
   installing, same as with Python.

### Step 1 — push this repo to GitHub
In the project root (VS Code terminal):
```powershell
git init
git add .
git commit -m "Initial commit"
```
Then create a new empty repository on github.com (no README/gitignore —
this repo already has one), copy the URL it gives you, and:
```powershell
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO.git
git branch -M main
git push -u origin main
```

### Step 2 — create the Postgres database on Render
1. Render Dashboard → **New** → **PostgreSQL**
2. Name it `zoeteb-db`, free plan, create it
3. Once it's up, copy its **Internal Database URL** — you'll paste this
   into the backend service's environment in Step 3

### Step 3 — deploy the backend
1. Render Dashboard → **New** → **Web Service** → connect the GitHub
   repo you just pushed
2. **Root Directory**: `backend`
3. **Runtime**: Python 3
4. **Build Command**: `./build.sh`
5. **Start Command**: `gunicorn config.wsgi:application`
6. Under **Environment**, add:
   - `DJANGO_SECRET_KEY` — generate one locally first if you have Python,
     or use Render's "Generate" button next to the value field
   - `DJANGO_DEBUG` = `False`
   - `DATABASE_URL` = the Internal Database URL from Step 2
   - `CORS_ALLOWED_ORIGINS` = leave blank for now, you'll fill this in
     Step 5 once the frontend has a URL
7. Deploy. Once live, **copy this service's `.onrender.com` URL** — you
   need it for Step 4.
8. In the Render Shell for this service (or a one-off job), run:
   ```
   python manage.py createsuperuser
   python manage.py seed_demo_data
   ```
   Then set that user's `role` to `SUPER_ADMIN` at
   `https://your-backend.onrender.com/admin/` (same gotcha as local setup).

### Step 4 — deploy the frontend
1. Render Dashboard → **New** → **Web Service** → same GitHub repo
2. **Root Directory**: `frontend`
3. **Runtime**: Node
4. **Build Command**: `npm install && npm run build`
5. **Start Command**: `npm start`
6. Environment: `NEXT_PUBLIC_API_URL` = `https://your-backend.onrender.com/api`
   (the URL from Step 3, with `/api` on the end)
7. Deploy. Copy this service's `.onrender.com` URL too.

### Step 5 — connect them
Go back to the **backend** service's Environment tab, set
`CORS_ALLOWED_ORIGINS` = `https://your-frontend.onrender.com` (the URL
from Step 4, no trailing slash), save — this triggers a redeploy.
Once it finishes, the frontend can actually talk to the backend.

### Using the render.yaml Blueprint instead (optional shortcut)
This repo includes `render.yaml` at the root, which defines all three
resources (database + both services) at once. Render Dashboard → **New**
→ **Blueprint** → point it at your repo. It'll prompt you for
`CORS_ALLOWED_ORIGINS` and `NEXT_PUBLIC_API_URL` during setup — same
values as Steps 3 and 4 above, you just won't have a URL for the other
service yet on first deploy, so plan on the same Step 5 fill-in-and-
redeploy either way.

### Two Render-specific things worth knowing before you rely on this
- **Free tier services sleep after 15 minutes of inactivity** and take
  30-60 seconds to wake back up on the next request. Fine for testing,
  annoying for a real demo — upgrade to a paid instance type if that
  matters.
- **Uploaded images will disappear on every redeploy.** Render's free
  web services have an *ephemeral* filesystem — anything uploaded
  through the Django admin (service cover images, project photos, team
  photos, etc.) lives on local disk (`MEDIA_ROOT`), which gets wiped
  every time the service restarts or redeploys. This wasn't addressed
  in this build. Before uploading real content, this needs real object
  storage (e.g., `django-storages` + an S3-compatible bucket) — flagging
  this clearly rather than letting it surprise you the first time a
  redeploy wipes your uploads. Ask if you want this added; it's a
  contained change (new package, a few settings, no model changes).

## Quick start (local — skip if using Render above)

**Windows users**: see the Windows-specific notes right after this section
before running these — a few commands differ (venv activation, the
Python launcher, etc.). The steps below are written for macOS/Linux.

```bash
# 1. Backend
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # edit: DJANGO_SECRET_KEY, DB_* credentials
# create the Postgres db/role first, matching your .env
python manage.py check          # <-- run this first, see note above
python manage.py makemigrations accounts core services projects industries \
  labs blog team testimonials_faq inquiries media_library
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_demo_data # optional, but the site is empty without it
python manage.py runserver      # http://localhost:8000

# 2. Frontend (separate terminal)
cd frontend
npm install
cp .env.local.example .env.local   # NEXT_PUBLIC_API_URL=http://localhost:8000/api
npm run typecheck                  # <-- run this first, see note above
npm run dev                        # http://localhost:3000
```

## Windows-specific notes

Everything above works on Windows with these substitutions. Using
**PowerShell** (the Windows Terminal / VS Code default) — Command
Prompt (`cmd.exe`) differs slightly, noted where it matters.

**1. Python launcher**: Windows installs Python as `py`, not always
`python`/`python3`. If `python --version` fails, use `py` instead in
every command below (e.g. `py -m venv venv`, `py manage.py check`).

**2. Virtual environment activation** — this is the one that trips
people up:
```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```
If PowerShell blocks the script with an "execution policy" error, run
this once (as your normal user, not admin) and try activating again:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
Using Command Prompt instead of PowerShell: `venv\Scripts\activate.bat`

**3. Copying `.env` files** — `cp` isn't a native Windows command:
```powershell
Copy-Item .env.example .env
Copy-Item .env.local.example .env.local
```
(Command Prompt: `copy .env.example .env`) Or just duplicate the file
in File Explorer and rename it — same result.

**4. PostgreSQL on Windows** — install from
https://www.postgresql.org/download/windows/ (the installer includes
pgAdmin, a GUI for creating the database/role instead of `createuser`/
`createdb`, which are Linux/Mac-only commands). In pgAdmin: right-click
Login/Group Roles → Create → Role (matches `DB_USER`), then right-click
Databases → Create → Database (matches `DB_NAME`), owned by that role.

**5. `psycopg2-binary`** (the Postgres driver) occasionally needs the
[Microsoft C++ Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/)
installed if `pip install` fails on it — the "binary" wheel usually
avoids this, but if it doesn't, that's the fix.

**6. Long path errors during `npm install`**: Windows historically
limits file paths to 260 characters, which `node_modules`' deep nesting
can hit. If you see path-length errors, enable long paths once
(PowerShell, as Administrator):
```powershell
New-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\FileSystem" `
  -Name "LongPathsEnabled" -Value 1 -PropertyType DWORD -Force
```
Then restart your terminal.

**7. Everything else is identical** — `pip install -r requirements.txt`,
`npm install`, `python manage.py migrate`, `npm run dev`, etc. all run
exactly as written once the venv is activated and `.env` files exist.

Full detail on each backend step (migrations per app, the `role` field
gotcha after `createsuperuser`, what the seed command actually creates)
is in `backend/README.md` — this file doesn't repeat it.

## After both are running

1. Visit `http://localhost:8000/admin/`, log in with your superuser.
2. If you ran `seed_demo_data`, `http://localhost:3000` should already
   show a populated homepage — hero, featured services/projects,
   industries, a lab project, a testimonial (marked "Demo"), etc.
3. If you skipped seeding: the homepage will be mostly empty until you
   create at least one `HomepageSection` per block
   (`/admin/core/homepagesection/`) and some published content.
4. Everything marked `[DEMO]` or with a visible "Demo" badge should be
   replaced with real content before this goes anywhere near production
   — that labelling exists specifically so it's never mistaken for real
   client work or real statistics (Section 39/21 of the original spec).

## What's genuinely not built yet

Being direct about this rather than letting the file count imply more
than it delivers:

- **No automated tests** anywhere (backend or frontend).
- **No Docker / deployment config** — `gunicorn` and `whitenoise` are
  wired in for a traditional deploy, but there's no `Dockerfile` or
  `docker-compose.yml`.
- **No Careers backend** — `/careers` is an honest "contact us" page,
  not fake job listings, because no `JobPosting` model exists.
- **Sitemap only covers each content type's first page** (20 items,
  the backend's default page size) — flagged in `app/sitemap.ts`.
- **No admin-dashboard frontend** — `/api/dashboard/stats/` exists and
  returns real aggregated data, but nothing in the Next.js app renders
  it. Django's own `/admin/` is the only working admin UI right now.
- **Media Library is a catalog, not a shared picker** — every other
  content type still uploads images directly rather than selecting
  from it. See the scope note in `backend/apps/media_library/models.py`.

## If something doesn't work

Given the "never executed" caveat above, if `manage.py check` or
`npm run build` surfaces an error, it's most likely one of:
- A package version mismatch — `requirements.txt` and `package.json`
  have pinned *ranges*, not exact versions verified against PyPI/npm
  (no network access to check them against), so `pip list --outdated` /
  `npm outdated` after install is worth running.
- A field-name typo that the cross-checks above didn't catch because it
  was consistent on both sides of a boundary that isn't covered by
  static analysis (e.g., a URL string built at runtime).

Either way, the error message plus the relevant model/serializer/component
should make the fix quick — nothing here is deep or architecturally
tangled, it's a large surface area of straightforward CRUD apps.
