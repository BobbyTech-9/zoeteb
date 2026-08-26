import type { Metadata } from "next";

import LegalNotice from "@/components/ui/LegalNotice";
import PageHeader from "@/components/ui/PageHeader";

export const metadata: Metadata = { title: "Cookies" };

export default function CookiesPage() {
  return (
    <>
      <PageHeader eyebrow="Legal" title="Cookie Policy" />
      <div className="mx-auto max-w-3xl px-6 py-16">
        <LegalNotice />
        <div className="space-y-6 text-sm leading-relaxed text-text-muted">
          <p>This site uses only the cookies strictly necessary for it to function correctly — no advertising or third-party tracking cookies are set.</p>
          <p>
            Session-related cookies may be used to keep you signed in to the admin dashboard. No cookies are set for
            visitors browsing the public site who are not logged in.
          </p>
          <p>You can control or delete cookies through your browser settings at any time.</p>
        </div>
      </div>
    </>
  );
}
