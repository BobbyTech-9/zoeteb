import type { ItemsSectionData } from "@/lib/api";

interface StatItem {
  label: string;
  value: string;
  icon: string;
}

export default function StatsBand({ section }: { section: ItemsSectionData }) {
  const stats = section.items as unknown as StatItem[];
  if (stats.length === 0) return null;

  return (
    <section className="border-b border-border px-6 py-16">
      <div className="mx-auto grid max-w-7xl grid-cols-2 gap-8 md:grid-cols-4">
        {stats.map((stat) => (
          <div key={stat.label} className="text-center">
            <p className="font-display text-4xl font-semibold text-signal">{stat.value}</p>
            <p className="mt-2 font-mono text-xs uppercase tracking-widest text-text-muted">{stat.label}</p>
          </div>
        ))}
      </div>
    </section>
  );
}
