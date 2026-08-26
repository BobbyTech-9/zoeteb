import type { MetadataRoute } from "next";

import { getArticles, getIndustries, getLabProjects, getProjects, getServices } from "@/lib/api";

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL ?? "http://localhost:3000";

const STATIC_ROUTES = [
  "",
  "/about",
  "/services",
  "/projects",
  "/industries",
  "/labs",
  "/insights",
  "/team",
  "/careers",
  "/contact",
  "/quote",
  "/faq",
  "/privacy",
  "/terms",
  "/cookies",
];

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  // KNOWN LIMITATION: each getX() call here returns only the first page
  // (backend REST_FRAMEWORK PAGE_SIZE=20 from Phase 1's settings.py) —
  // fine while the catalog is small, but once any content type exceeds
  // 20 published items this sitemap silently omits the rest. Fix is to
  // page through `next` on each Paginated<T> result once that matters;
  // flagging now rather than letting it look complete.
  const [services, projects, industries, labs, articles] = await Promise.all([
    getServices(),
    getProjects(),
    getIndustries(),
    getLabProjects(),
    getArticles(),
  ]);

  const staticEntries: MetadataRoute.Sitemap = STATIC_ROUTES.map((route) => ({
    url: `${SITE_URL}${route}`,
    changeFrequency: route === "" ? "daily" : "weekly",
  }));

  const dynamicEntries: MetadataRoute.Sitemap = [
    ...services.results.map((s) => ({ url: `${SITE_URL}/services/${s.slug}` })),
    ...projects.results.map((p) => ({ url: `${SITE_URL}/projects/${p.slug}` })),
    ...industries.results.map((i) => ({ url: `${SITE_URL}/industries/${i.slug}` })),
    ...labs.results.map((l) => ({ url: `${SITE_URL}/labs/${l.slug}` })),
    ...articles.results.map((a) => ({ url: `${SITE_URL}/insights/${a.slug}` })),
  ];

  return [...staticEntries, ...dynamicEntries];
}
