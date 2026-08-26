import Image from "next/image";
import Link from "next/link";

import type { ArticleListItem } from "@/lib/api";

function formatDate(iso: string | null) {
  if (!iso) return null;
  return new Date(iso).toLocaleDateString("en-US", { year: "numeric", month: "short", day: "numeric" });
}

export default function ArticleCard({ article }: { article: ArticleListItem }) {
  const date = formatDate(article.published_date);

  return (
    <Link
      href={`/insights/${article.slug}`}
      className="group block overflow-hidden rounded-md border border-border bg-surface transition-colors hover:border-signal"
    >
      <div className="relative h-40 w-full bg-surface-raised">
        {article.featured_image && <Image src={article.featured_image} alt="" fill className="object-cover" />}
      </div>
      <div className="p-6">
        <div className="flex items-center gap-3 font-mono text-[11px] uppercase tracking-widest text-text-faint">
          {article.category && <span className="text-signal">{article.category.name}</span>}
          {date && <span>{date}</span>}
        </div>
        <h3 className="mt-2 text-lg font-semibold text-text group-hover:text-signal">{article.title}</h3>
        <p className="mt-2 text-sm leading-relaxed text-text-muted">{article.excerpt}</p>
      </div>
    </Link>
  );
}
