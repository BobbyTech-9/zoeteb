import Button from "@/components/ui/Button";
import Eyebrow from "@/components/ui/Eyebrow";
import type { HeroSectionData } from "@/lib/api";

import SignatureSignalDiagram from "./SignatureSignalDiagram";

// Fallback copy for when no admin has filled in HomepageSection yet —
// taken directly from the brief's own suggested hero copy (Section 7),
// so a fresh install isn't blank, but real backend content always wins
// once an admin sets it.
const FALLBACK = {
  title: "Engineering Systems. Connecting Technology.",
  subtitle:
    "ZOETEB delivers electrical, telecommunications, electronics, automation and technology solutions designed for real-world environments.",
  primary_cta: { label: "Explore Services", url: "/services" },
  secondary_cta: { label: "Start a Project", url: "/quote" },
};

export default function Hero({ section }: { section: HeroSectionData | undefined }) {
  const hero = section?.hero;
  const title = hero?.title || FALLBACK.title;
  const subtitle = hero?.subtitle || FALLBACK.subtitle;
  const primaryCta = hero?.primary_cta?.label ? hero.primary_cta : FALLBACK.primary_cta;
  const secondaryCta = hero?.secondary_cta?.label ? hero.secondary_cta : FALLBACK.secondary_cta;

  return (
    <section className="bg-grid relative overflow-hidden border-b border-border">
      <div className="mx-auto grid max-w-7xl grid-cols-1 items-center gap-12 px-6 py-20 md:grid-cols-2 md:py-32">
        <div>
          <Eyebrow>Electrical · Telecom · Security · Automation</Eyebrow>
          <h1 className="mt-4 text-4xl font-semibold leading-tight text-text md:text-5xl">{title}</h1>
          <p className="mt-6 max-w-lg text-base leading-relaxed text-text-muted">{subtitle}</p>
          <div className="mt-8 flex flex-wrap gap-4">
            <Button href={primaryCta.url}>{primaryCta.label}</Button>
            <Button href={secondaryCta.url} variant="secondary">
              {secondaryCta.label}
            </Button>
          </div>
        </div>

        <div className="rounded-md border border-border bg-surface p-6">
          <SignatureSignalDiagram className="h-auto w-full" />
        </div>
      </div>
    </section>
  );
}
