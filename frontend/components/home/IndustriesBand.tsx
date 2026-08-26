import IndustryCard from "@/components/cards/IndustryCard";
import type { IndustryListItem, ItemsSectionData } from "@/lib/api";

import SectionHeader from "./SectionHeader";

export default function IndustriesBand({ section }: { section: ItemsSectionData }) {
  const industries = section.items as unknown as IndustryListItem[];
  if (industries.length === 0) return null;

  return (
    <section className="border-b border-border bg-surface px-6 py-20">
      <div className="mx-auto max-w-7xl">
        <SectionHeader heading={section.heading} subheading={section.subheading} fallbackHeading="Industries We Serve" />
        <div className="mt-12 grid grid-cols-2 gap-4 md:grid-cols-4">
          {industries.map((industry) => (
            <IndustryCard key={industry.id} industry={industry} />
          ))}
        </div>
      </div>
    </section>
  );
}
