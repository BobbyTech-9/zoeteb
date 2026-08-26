import type { Metadata } from "next";

import PageHeader from "@/components/ui/PageHeader";
import { getFAQs } from "@/lib/api";

import FAQAccordion from "./FAQAccordion";

export const metadata: Metadata = {
  title: "FAQ",
  description: "Frequently asked questions about working with ZOETEB.",
};

export default async function FAQPage() {
  const { results: faqs } = await getFAQs();

  return (
    <>
      <PageHeader eyebrow="Support" title="Frequently Asked Questions" />
      <section className="px-6 py-16">
        <div className="mx-auto max-w-3xl">
          {faqs.length === 0 ? <p className="text-text-muted">No FAQs published yet.</p> : <FAQAccordion faqs={faqs} />}
        </div>
      </section>
    </>
  );
}
