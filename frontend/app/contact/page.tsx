import type { Metadata } from "next";

import PageHeader from "@/components/ui/PageHeader";
import { getCompanySettings, getServices } from "@/lib/api";

import ContactForm from "./ContactForm";

export const metadata: Metadata = {
  title: "Contact",
};

export default async function ContactPage() {
  const [company, { results: services }] = await Promise.all([getCompanySettings(), getServices()]);

  return (
    <>
      <PageHeader eyebrow="Get in Touch" title="Contact Us" description="Tell us about your project and we'll get back to you." />
      <section className="px-6 py-16">
        <div className="mx-auto grid max-w-5xl grid-cols-1 gap-12 md:grid-cols-[2fr_1fr]">
          <ContactForm services={services} />

          <div>
            <h2 className="font-mono text-xs uppercase tracking-widest text-signal">Contact Info</h2>
            <dl className="mt-4 space-y-3 text-sm text-text-muted">
              {company.email && (
                <div>
                  <dt className="text-text-faint">Email</dt>
                  <dd>
                    <a href={`mailto:${company.email}`} className="hover:text-signal">
                      {company.email}
                    </a>
                  </dd>
                </div>
              )}
              {company.phone && (
                <div>
                  <dt className="text-text-faint">Phone</dt>
                  <dd>{company.phone}</dd>
                </div>
              )}
              {company.address && (
                <div>
                  <dt className="text-text-faint">Address</dt>
                  <dd>{company.address}</dd>
                </div>
              )}
              {company.business_hours && (
                <div>
                  <dt className="text-text-faint">Hours</dt>
                  <dd>{company.business_hours}</dd>
                </div>
              )}
            </dl>
          </div>
        </div>
      </section>
    </>
  );
}
