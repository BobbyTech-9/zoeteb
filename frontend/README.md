# ZOETEB Frontend

Next.js (App Router) site consuming the Django backend's `/api/` endpoints.

**See `../SETUP.md` for how to actually get this running** — that
covers both the backend and frontend together, in order, and is honest
about what's been verified vs. what hasn't (short version: every file
was cross-checked for import/export/type consistency, but nothing has
actually been run — no `npm install` happened in the environment this
was built in).

## Structure

- `app/` — routes (App Router). Each folder under `app/` is a URL path;
  `page.tsx` is the route's content, `[slug]` folders are dynamic routes.
- `components/home/` — homepage-specific sections (Hero, the signature
  ZOETEB circuit diagram, and one component per `HomepageSection` type).
- `components/cards/` — reusable content cards (Service, Project,
  Industry, LabProject, Testimonial, Article) — used on both the
  homepage and each content type's own listing page.
- `components/ui/` — generic primitives (Button, Tag, Breadcrumbs,
  PageHeader, Eyebrow) shared across everything above.
- `lib/api.ts` — the only place that talks to the backend. Every type
  in here mirrors a specific DRF serializer on the backend — if a
  serializer's fields change, this is what needs updating to match.

## Design system

Colors, fonts, and the grid-background utility are all defined in
`tailwind.config.ts` and `app/globals.css` — nothing in a component
file should use a raw hex color or arbitrary font-family; use the
named tokens (`bg-signal`, `text-text-muted`, `font-mono`, etc.) so a
future rebrand touches one file instead of forty.
