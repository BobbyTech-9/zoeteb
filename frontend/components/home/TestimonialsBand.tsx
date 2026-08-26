import TestimonialCard from "@/components/cards/TestimonialCard";
import type { ItemsSectionData, TestimonialItem } from "@/lib/api";

import SectionHeader from "./SectionHeader";

export default function TestimonialsBand({ section }: { section: ItemsSectionData }) {
  const testimonials = section.items as unknown as TestimonialItem[];
  if (testimonials.length === 0) return null;

  return (
    <section className="border-b border-border bg-surface px-6 py-20">
      <div className="mx-auto max-w-7xl">
        <SectionHeader heading={section.heading} subheading={section.subheading} fallbackHeading="What Clients Say" />
        <div className="mt-12 grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
          {testimonials.map((testimonial) => (
            <TestimonialCard key={testimonial.id} testimonial={testimonial} />
          ))}
        </div>
      </div>
    </section>
  );
}
