import type { Metadata } from "next";

import PageHeader from "@/components/ui/PageHeader";
import { getServices } from "@/lib/api";

import QuoteForm from "./QuoteForm";

export const metadata: Metadata = {
  title: "Request a Quote",
};

export default async function QuotePage({ searchParams }: { searchParams: { service?: string } }) {
  const { results: services } = await getServices();

  // No dedicated /api/service-categories/ endpoint exists on the
  // backend — the same derive-from-services approach used for the
  // /services filter chips works here for the discipline dropdown.
  const disciplines = Array.from(
    new Map(services.filter((s) => s.category).map((s) => [s.category!.id, s.category!])).values()
  );

  const preselectedService = services.find((s) => s.slug === searchParams.service);

  return (
    <>
      <PageHeader
        eyebrow="Request Engineering Consultation"
        title="Request a Quote"
        description="Tell us about your project and the disciplines involved — we'll follow up with next steps."
      />
      <section className="px-6 py-16">
        <div className="mx-auto max-w-3xl">
          <QuoteForm services={services} disciplines={disciplines} preselectedServiceId={preselectedService?.id} />
        </div>
      </section>
    </>
  );
}
