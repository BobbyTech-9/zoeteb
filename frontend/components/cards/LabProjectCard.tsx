import Link from "next/link";

import type { LabProjectListItem } from "@/lib/api";

export default function LabProjectCard({ lab }: { lab: LabProjectListItem }) {
  return (
    <Link
      href={`/labs/${lab.slug}`}
      className="group block rounded-md border border-border bg-surface p-6 transition-colors hover:border-signal"
    >
      {lab.research_area && (
        <p className="font-mono text-[11px] uppercase tracking-widest text-signal">{lab.research_area.name}</p>
      )}
      <h3 className="mt-2 text-lg font-semibold text-text group-hover:text-signal">{lab.name}</h3>

      <div className="mt-4">
        <div className="flex justify-between font-mono text-[11px] uppercase tracking-widest text-text-faint">
          <span>{lab.status}</span>
          <span>{lab.progress}%</span>
        </div>
        <div className="mt-1.5 h-1.5 w-full overflow-hidden rounded-full bg-surface-raised">
          <div className="h-full rounded-full bg-signal" style={{ width: `${lab.progress}%` }} />
        </div>
      </div>
    </Link>
  );
}
