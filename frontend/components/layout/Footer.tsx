import Link from "next/link";

import type { CompanySettings } from "@/lib/api";

const FOOTER_COLUMNS: { title: string; links: { href: string; label: string }[] }[] = [
  {
    title: "Company",
    links: [
      { href: "/about", label: "About" },
      { href: "/team", label: "Team" },
      { href: "/careers", label: "Careers" },
      { href: "/faq", label: "FAQ" },
    ],
  },
  {
    title: "Work",
    links: [
      { href: "/services", label: "Services" },
      { href: "/projects", label: "Projects" },
      { href: "/industries", label: "Industries" },
      { href: "/labs", label: "Labs" },
    ],
  },
  {
    title: "Connect",
    links: [
      { href: "/insights", label: "Insights" },
      { href: "/contact", label: "Contact" },
      { href: "/quote", label: "Request a Quote" },
    ],
  },
];

const SOCIALS: { key: keyof CompanySettings; label: string }[] = [
  { key: "social_linkedin", label: "LinkedIn" },
  { key: "social_twitter", label: "X / Twitter" },
  { key: "social_facebook", label: "Facebook" },
  { key: "social_youtube", label: "YouTube" },
  { key: "social_github", label: "GitHub" },
];

export default function Footer({ company }: { company: CompanySettings }) {
  const activeSocials = SOCIALS.filter((s) => Boolean(company[s.key]));

  return (
    <footer className="border-t border-border bg-surface">
      <div className="mx-auto max-w-7xl px-6 py-16">
        <div className="grid grid-cols-1 gap-12 md:grid-cols-[2fr_1fr_1fr_1fr]">
          <div>
            <p className="font-display text-lg font-semibold text-text">{company.company_name}</p>
            <p className="mt-2 font-mono text-xs uppercase tracking-widest text-signal">{company.tagline}</p>
            {company.footer_description && (
              <p className="mt-4 max-w-sm text-sm leading-relaxed text-text-muted">{company.footer_description}</p>
            )}
            {activeSocials.length > 0 && (
              <div className="mt-6 flex gap-4">
                {activeSocials.map((s) => (
                  <a
                    key={s.key}
                    href={company[s.key] as string}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="font-mono text-xs uppercase tracking-widest text-text-muted hover:text-signal"
                  >
                    {s.label}
                  </a>
                ))}
              </div>
            )}
          </div>

          {FOOTER_COLUMNS.map((col) => (
            <div key={col.title}>
              <p className="font-mono text-xs uppercase tracking-widest text-text-faint">{col.title}</p>
              <ul className="mt-4 space-y-3">
                {col.links.map((link) => (
                  <li key={link.href}>
                    <Link href={link.href} className="text-sm text-text-muted hover:text-signal">
                      {link.label}
                    </Link>
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>

        <div className="mt-16 flex flex-col gap-4 border-t border-border pt-8 text-xs text-text-faint md:flex-row md:items-center md:justify-between">
          <p>
            © {new Date().getFullYear()} {company.company_name}. All rights reserved.
          </p>
          <div className="flex gap-6">
            <Link href="/privacy" className="hover:text-signal">
              Privacy Policy
            </Link>
            <Link href="/terms" className="hover:text-signal">
              Terms
            </Link>
            <Link href="/cookies" className="hover:text-signal">
              Cookies
            </Link>
          </div>
        </div>
      </div>
    </footer>
  );
}
