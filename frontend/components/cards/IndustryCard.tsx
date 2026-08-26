import Image from "next/image";
import Link from "next/link";

import type { IndustryListItem } from "@/lib/api";

export default function IndustryCard({ industry }: { industry: IndustryListItem }) {
  return (
    <Link
      href={`/industries/${industry.slug}`}
      className="group relative flex h-32 items-end overflow-hidden rounded-md border border-border bg-surface p-4 transition-colors hover:border-signal"
    >
      {industry.cover_image && (
        <Image
          src={industry.cover_image}
          alt=""
          fill
          className="object-cover opacity-30 transition-opacity group-hover:opacity-45"
        />
      )}
      <span className="relative font-display text-base font-semibold text-text">{industry.name}</span>
    </Link>
  );
}
