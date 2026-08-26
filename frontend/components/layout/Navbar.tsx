"use client";

import Link from "next/link";
import { useState } from "react";

import type { CompanySettings } from "@/lib/api";

const NAV_LINKS = [
  { href: "/about", label: "About" },
  { href: "/services", label: "Services" },
  { href: "/projects", label: "Projects" },
  { href: "/industries", label: "Industries" },
  { href: "/labs", label: "Labs" },
  { href: "/insights", label: "Insights" },
  { href: "/team", label: "Team" },
];

export default function Navbar({ company }: { company: CompanySettings }) {
  const [open, setOpen] = useState(false);

  return (
    <header className="sticky top-0 z-50 border-b border-border bg-bg/90 backdrop-blur">
      <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-4">
        <Link href="/" className="font-display text-lg font-semibold tracking-tight text-text">
          {company.company_name || "ZOETEB"}
        </Link>

        <nav className="hidden items-center gap-8 md:flex">
          {NAV_LINKS.map((link) => (
            <Link
              key={link.href}
              href={link.href}
              className="font-mono text-xs uppercase tracking-widest text-text-muted transition-colors hover:text-signal"
            >
              {link.label}
            </Link>
          ))}
        </nav>

        <div className="hidden items-center gap-3 md:flex">
          <Link
            href="/search"
            aria-label="Search"
            className="p-2 text-text-muted transition-colors hover:text-signal"
          >
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <circle cx="11" cy="11" r="7" />
              <path d="m21 21-4.3-4.3" />
            </svg>
          </Link>
          <Link
            href="/contact"
            className="rounded-sm border border-border px-4 py-2 font-mono text-xs uppercase tracking-widest text-text transition-colors hover:border-signal hover:text-signal"
          >
            Contact
          </Link>
          <Link
            href="/quote"
            className="rounded-sm bg-signal px-4 py-2 font-mono text-xs uppercase tracking-widest text-bg transition-colors hover:bg-signal-dim"
          >
            Request Quote
          </Link>
        </div>

        <button
          type="button"
          className="text-text md:hidden"
          aria-expanded={open}
          aria-label="Toggle navigation menu"
          onClick={() => setOpen((v) => !v)}
        >
          <span className="block h-0.5 w-6 bg-current" />
          <span className="mt-1.5 block h-0.5 w-6 bg-current" />
          <span className="mt-1.5 block h-0.5 w-6 bg-current" />
        </button>
      </div>

      {open && (
        <nav className="border-t border-border px-6 py-4 md:hidden">
          {NAV_LINKS.map((link) => (
            <Link
              key={link.href}
              href={link.href}
              className="block py-3 font-mono text-sm uppercase tracking-widest text-text-muted hover:text-signal"
              onClick={() => setOpen(false)}
            >
              {link.label}
            </Link>
          ))}
          <Link
            href="/quote"
            className="mt-3 block rounded-sm bg-signal px-4 py-3 text-center font-mono text-xs uppercase tracking-widest text-bg"
            onClick={() => setOpen(false)}
          >
            Request Quote
          </Link>
        </nav>
      )}
    </header>
  );
}
