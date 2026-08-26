import type { Metadata } from "next";

import ArticleCard from "@/components/cards/ArticleCard";
import IndustryCard from "@/components/cards/IndustryCard";
import LabProjectCard from "@/components/cards/LabProjectCard";
import ProjectCard from "@/components/cards/ProjectCard";
import ServiceCard from "@/components/cards/ServiceCard";
import PageHeader from "@/components/ui/PageHeader";
import { globalSearch } from "@/lib/api";

export const metadata: Metadata = { title: "Search" };

export default async function SearchPage({ searchParams }: { searchParams: { q?: string } }) {
  const query = searchParams.q ?? "";
  const results = await globalSearch(query);
  const totalResults =
    results.services.length + results.projects.length + results.articles.length + results.industries.length + results.labs.length;

  return (
    <>
      <PageHeader eyebrow="Search" title="Search ZOETEB" />

      <section className="px-6 py-12">
        <div className="mx-auto max-w-7xl">
          {/* Plain GET form — works with JS disabled, no client component needed */}
          <form action="/search" method="get" className="max-w-xl">
            <input
              type="search"
              name="q"
              defaultValue={query}
              placeholder="Search services, projects, articles, industries, labs…"
              className="w-full rounded-sm border border-border bg-bg px-4 py-3 text-sm text-text focus:border-signal"
              autoFocus
            />
          </form>

          {!query.trim() ? (
            <p className="mt-10 text-text-muted">Enter a search term above.</p>
          ) : totalResults === 0 ? (
            <p className="mt-10 text-text-muted">No results for &ldquo;{query}&rdquo;.</p>
          ) : (
            <div className="mt-10 space-y-16">
              <ResultGroup title="Services" count={results.services.length}>
                <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
                  {results.services.map((s) => (
                    <ServiceCard key={s.id} service={s} />
                  ))}
                </div>
              </ResultGroup>

              <ResultGroup title="Projects" count={results.projects.length}>
                <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
                  {results.projects.map((p) => (
                    <ProjectCard key={p.id} project={p} />
                  ))}
                </div>
              </ResultGroup>

              <ResultGroup title="Articles" count={results.articles.length}>
                <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
                  {results.articles.map((a) => (
                    <ArticleCard key={a.id} article={a} />
                  ))}
                </div>
              </ResultGroup>

              <ResultGroup title="Industries" count={results.industries.length}>
                <div className="grid grid-cols-2 gap-4 md:grid-cols-4">
                  {results.industries.map((i) => (
                    <IndustryCard key={i.id} industry={i} />
                  ))}
                </div>
              </ResultGroup>

              <ResultGroup title="Labs" count={results.labs.length}>
                <div className="grid grid-cols-1 gap-6 sm:grid-cols-2">
                  {results.labs.map((l) => (
                    <LabProjectCard key={l.id} lab={l} />
                  ))}
                </div>
              </ResultGroup>
            </div>
          )}
        </div>
      </section>
    </>
  );
}

function ResultGroup({ title, count, children }: { title: string; count: number; children: React.ReactNode }) {
  if (count === 0) return null;
  return (
    <div>
      <h2 className="font-mono text-xs uppercase tracking-widest text-signal">
        {title} ({count})
      </h2>
      <div className="mt-4">{children}</div>
    </div>
  );
}
