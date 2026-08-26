import LabProjectCard from "@/components/cards/LabProjectCard";
import type { ItemsSectionData, LabProjectListItem } from "@/lib/api";

import SectionHeader from "./SectionHeader";

export default function LabsBand({ section }: { section: ItemsSectionData }) {
  const labs = section.items as unknown as LabProjectListItem[];
  if (labs.length === 0) return null;

  return (
    <section className="border-b border-border px-6 py-20">
      <div className="mx-auto max-w-7xl">
        <SectionHeader heading={section.heading} subheading={section.subheading} fallbackHeading="ZOETEB Labs" />
        <div className="mt-12 grid grid-cols-1 gap-6 sm:grid-cols-2">
          {labs.map((lab) => (
            <LabProjectCard key={lab.id} lab={lab} />
          ))}
        </div>
      </div>
    </section>
  );
}
