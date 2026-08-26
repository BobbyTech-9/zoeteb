import Button from "@/components/ui/Button";
import type { HomepageSectionData } from "@/lib/api";

export default function CallToAction({ section }: { section: HomepageSectionData }) {
  return (
    <section className="bg-grid px-6 py-20">
      <div className="mx-auto max-w-2xl text-center">
        <h2 className="text-3xl font-semibold text-text">{section.heading || "Ready to start a project?"}</h2>
        {section.subheading && <p className="mt-3 text-base text-text-muted">{section.subheading}</p>}
        <div className="mt-8 flex flex-wrap justify-center gap-4">
          <Button href="/quote">Request Engineering Consultation</Button>
          <Button href="/contact" variant="secondary">
            Talk to Us
          </Button>
        </div>
      </div>
    </section>
  );
}
