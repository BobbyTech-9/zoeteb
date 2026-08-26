import Image from "next/image";
import Link from "next/link";

import type { ServiceListItem } from "@/lib/api";

export default function ServiceCard({ service }: { service: ServiceListItem }) {
  return (
    <Link
      href={`/services/${service.slug}`}
      className="group block rounded-md border border-border bg-surface p-6 transition-colors hover:border-signal"
    >
      {service.cover_image && (
        <div className="relative mb-4 h-36 w-full overflow-hidden rounded-sm bg-surface-raised">
          <Image src={service.cover_image} alt="" fill className="object-cover" />
        </div>
      )}
      {service.category && <p className="font-mono text-[11px] uppercase tracking-widest text-signal">{service.category.name}</p>}
      <h3 className="mt-2 text-lg font-semibold text-text group-hover:text-signal">{service.name}</h3>
      <p className="mt-2 text-sm leading-relaxed text-text-muted">{service.short_description}</p>
    </Link>
  );
}
