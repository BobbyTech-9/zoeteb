import type { Metadata } from "next";

import IndustryCard from "@/components/cards/IndustryCard";
import PageHeader from "@/components/ui/PageHeader";
import { getIndustries } from "@/lib/api";

export const metadata: Metadata = {
  title: "Industries",
  description: "Industries ZOETEB serves — telecommunications, manufacturing, energy, and more.",
};

export default async function IndustriesPage() {
  const { results: industries } = await getIndustries();

  return (
    <>
      <PageHeader
        eyebrow="Where We Work"
        title="Industries We Serve"
        description="Engineering and technology solutions tailored to the challenges of each sector we work in."
      />
      <section className="px-6 py-16">
        <div className="mx-auto max-w-7xl">
          {industries.length === 0 ? (
            <p className="text-text-muted">No industries published yet.</p>
          ) : (
            <div className="grid grid-cols-2 gap-4 md:grid-cols-4">
              {industries.map((industry) => (
                <IndustryCard key={industry.id} industry={industry} />
              ))}
            </div>
          )}
        </div>
      </section>
    </>
  );
}
