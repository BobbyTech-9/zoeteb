import ServiceCard from "@/components/cards/ServiceCard";
import type { ItemsSectionData, ServiceListItem } from "@/lib/api";

import SectionHeader from "./SectionHeader";

export default function FeaturedServices({ section }: { section: ItemsSectionData }) {
  const services = section.items as unknown as ServiceListItem[];
  if (services.length === 0) return null;

  return (
    <section className="border-b border-border px-6 py-20">
      <div className="mx-auto max-w-7xl">
        <SectionHeader heading={section.heading} subheading={section.subheading} fallbackHeading="What We Do" />
        <div className="mt-12 grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
          {services.map((service) => (
            <ServiceCard key={service.id} service={service} />
          ))}
        </div>
      </div>
    </section>
  );
}
