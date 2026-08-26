import type { Metadata } from "next";

import LegalNotice from "@/components/ui/LegalNotice";
import PageHeader from "@/components/ui/PageHeader";
import { getCompanySettings } from "@/lib/api";

export const metadata: Metadata = { title: "Privacy Policy" };

export default async function PrivacyPage() {
  const company = await getCompanySettings();

  return (
    <>
      <PageHeader eyebrow="Legal" title="Privacy Policy" />
      <div className="mx-auto max-w-3xl px-6 py-16">
        <LegalNotice />
        <div className="space-y-6 text-sm leading-relaxed text-text-muted">
          <p>
            {company.company_name} collects information you provide directly to us, such as through our contact and
            quote request forms — including your name, email, phone number, company, and project details.
          </p>
          <p>We use this information to respond to inquiries, prepare quotes, and communicate about projects.</p>
          <p>
            We do not sell your personal information. Data submitted through our forms is retained as needed to
            respond to your inquiry and for our internal records.
          </p>
          <p>
            To request access to, correction of, or deletion of your data, contact us at{" "}
            {company.email ? <a href={`mailto:${company.email}`} className="text-signal hover:underline">{company.email}</a> : "our contact address"}.
          </p>
        </div>
      </div>
    </>
  );
}
