import type { Metadata } from "next";

import LegalNotice from "@/components/ui/LegalNotice";
import PageHeader from "@/components/ui/PageHeader";
import { getCompanySettings } from "@/lib/api";

export const metadata: Metadata = { title: "Terms" };

export default async function TermsPage() {
  const company = await getCompanySettings();

  return (
    <>
      <PageHeader eyebrow="Legal" title="Terms of Use" />
      <div className="mx-auto max-w-3xl px-6 py-16">
        <LegalNotice />
        <div className="space-y-6 text-sm leading-relaxed text-text-muted">
          <p>
            By using this website, you agree to use it only for lawful purposes and in a way that does not infringe
            the rights of, or restrict or inhibit the use of, this site by any third party.
          </p>
          <p>
            Content on this site — including project descriptions, case studies, and articles — is the property of{" "}
            {company.company_name} unless otherwise noted, and may not be reproduced without permission.
          </p>
          <p>
            Engineering services described on this site are subject to a separate signed agreement between{" "}
            {company.company_name} and the client; nothing on this website constitutes a binding offer.
          </p>
          <p>These terms are governed by the laws applicable to {company.company_name}&apos;s place of business.</p>
        </div>
      </div>
    </>
  );
}
