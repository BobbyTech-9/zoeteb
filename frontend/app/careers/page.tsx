import type { Metadata } from "next";

import Button from "@/components/ui/Button";
import PageHeader from "@/components/ui/PageHeader";
import { getCompanySettings } from "@/lib/api";

export const metadata: Metadata = {
  title: "Careers",
};

// NOTE: there's no JobPosting model in the backend (Section 25's model
// list doesn't include one). Rather than inventing fake open roles to
// fill this page — which Section 44 explicitly prohibits — this is an
// honest "reach out" page. If real job listings become a requirement,
// that's a small new backend app (JobPosting: title, department,
// location, type, description, is_open) plus a listing/detail pair
// here, following the same pattern as every other content type.
export default async function CareersPage() {
  const company = await getCompanySettings();

  return (
    <>
      <PageHeader eyebrow="Join Us" title="Careers at ZOETEB" description="We're always interested in hearing from engineers and specialists who want to do serious work." />
      <section className="px-6 py-16">
        <div className="mx-auto max-w-2xl text-center">
          <p className="text-base text-text-muted">
            We don&apos;t currently have specific open roles listed here, but we welcome inquiries from electrical,
            telecommunications, embedded systems, and automation engineers. Send your background and interests our
            way and we&apos;ll be in touch if there&apos;s a fit.
          </p>
          <div className="mt-8 flex justify-center gap-4">
            {company.email && <Button href={`mailto:${company.email}`}>Email Us</Button>}
            <Button href="/contact" variant="secondary">
              Contact Form
            </Button>
          </div>
        </div>
      </section>
    </>
  );
}
