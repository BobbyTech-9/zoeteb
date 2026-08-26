import type { Metadata } from "next";

import Eyebrow from "@/components/ui/Eyebrow";
import { getCompanySettings } from "@/lib/api";

export const metadata: Metadata = {
  title: "About",
};

export default async function AboutPage() {
  const company = await getCompanySettings();

  return (
    <>
      <div className="bg-grid border-b border-border px-6 py-16">
        <div className="mx-auto max-w-4xl">
          <Eyebrow>About Us</Eyebrow>
          <h1 className="mt-3 text-4xl font-semibold text-text">{company.company_name}</h1>
          <p className="mt-4 max-w-2xl text-lg text-text-muted">{company.tagline}</p>
        </div>
      </div>

      <div className="mx-auto max-w-4xl px-6 py-16">
        {company.footer_description && (
          <p className="max-w-2xl whitespace-pre-line text-base leading-relaxed text-text-muted">
            {company.footer_description}
          </p>
        )}

        <div className="mt-16 grid grid-cols-1 gap-8 border-t border-border pt-10 sm:grid-cols-2">
          <div>
            <h2 className="font-mono text-xs uppercase tracking-widest text-signal">Get in Touch</h2>
            <dl className="mt-4 space-y-2 text-sm text-text-muted">
              {company.email && (
                <div>
                  <dt className="inline text-text-faint">Email: </dt>
                  <dd className="inline">
                    <a href={`mailto:${company.email}`} className="hover:text-signal">
                      {company.email}
                    </a>
                  </dd>
                </div>
              )}
              {company.phone && (
                <div>
                  <dt className="inline text-text-faint">Phone: </dt>
                  <dd className="inline">{company.phone}</dd>
                </div>
              )}
              {company.address && (
                <div>
                  <dt className="inline text-text-faint">Address: </dt>
                  <dd className="inline">{company.address}</dd>
                </div>
              )}
            </dl>
          </div>

          {company.business_hours && (
            <div>
              <h2 className="font-mono text-xs uppercase tracking-widest text-signal">Business Hours</h2>
              <p className="mt-4 text-sm text-text-muted">{company.business_hours}</p>
            </div>
          )}
        </div>
      </div>
    </>
  );
}
