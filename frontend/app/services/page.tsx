import Link from "next/link";
import type { Metadata } from "next";

import ServiceCard from "@/components/cards/ServiceCard";
import PageHeader from "@/components/ui/PageHeader";
import { getServices } from "@/lib/api";

export const metadata: Metadata = {
  title: "Services",
  description: "Electrical, telecommunications, electronics, automation, and technology engineering services.",
};

export default async function ServicesPage({
  searchParams,
}: {
  searchParams: { category?: string };
}) {
  const activeCategory = searchParams.category;

  // Two calls: one unfiltered to build the category chip list, one
  // filtered (if a category is selected) for the actual grid. Known
  // limitation: chips are derived only from the first page of the
  // unfiltered list, so a category whose services all fall past page 1
  // wouldn't show a chip — acceptable at this content scale, worth a
  // dedicated /api/service-categories/ endpoint if the catalog grows large.
  const { results: allServices } = await getServices();
  const { results: services } = activeCategory
    ? await getServices({ category: activeCategory })
    : { results: allServices };

  const categories = Array.from(
    new Map(allServices.filter((s) => s.category).map((s) => [s.category!.slug, s.category!])).values()
  );

  return (
    <>
      <PageHeader
        eyebrow="What We Do"
        title="Engineering Services"
        description="Electrical, telecommunications, electronics, automation, and technology solutions built for real-world environments."
      />

      <section className="px-6 py-16">
        <div className="mx-auto max-w-7xl">
          {categories.length > 0 && (
            <div className="mb-10 flex flex-wrap gap-3">
              <Link
                href="/services"
                className={`rounded-full border px-4 py-1.5 font-mono text-xs uppercase tracking-widest transition-colors ${
                  !activeCategory ? "border-signal text-signal" : "border-border text-text-muted hover:text-signal"
                }`}
              >
                All
              </Link>
              {categories.map((cat) => (
                <Link
                  key={cat.slug}
                  href={`/services?category=${cat.slug}`}
                  className={`rounded-full border px-4 py-1.5 font-mono text-xs uppercase tracking-widest transition-colors ${
                    activeCategory === cat.slug
                      ? "border-signal text-signal"
                      : "border-border text-text-muted hover:text-signal"
                  }`}
                >
                  {cat.name}
                </Link>
              ))}
            </div>
          )}

          {services.length === 0 ? (
            <p className="text-text-muted">No services found in this category yet.</p>
          ) : (
            <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
              {services.map((service) => (
                <ServiceCard key={service.id} service={service} />
              ))}
            </div>
          )}
        </div>
      </section>
    </>
  );
}
