import ArticleCard from "@/components/cards/ArticleCard";
import type { ArticleListItem, ItemsSectionData } from "@/lib/api";

import SectionHeader from "./SectionHeader";

export default function ArticlesBand({ section }: { section: ItemsSectionData }) {
  const articles = section.items as unknown as ArticleListItem[];
  if (articles.length === 0) return null;

  return (
    <section className="border-b border-border px-6 py-20">
      <div className="mx-auto max-w-7xl">
        <SectionHeader heading={section.heading} subheading={section.subheading} fallbackHeading="Latest Insights" />
        <div className="mt-12 grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
          {articles.map((article) => (
            <ArticleCard key={article.id} article={article} />
          ))}
        </div>
      </div>
    </section>
  );
}
