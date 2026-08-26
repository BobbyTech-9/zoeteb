import type { Metadata } from "next";

import ArticleCard from "@/components/cards/ArticleCard";
import PageHeader from "@/components/ui/PageHeader";
import { getArticles } from "@/lib/api";

export const metadata: Metadata = {
  title: "Insights",
  description: "Engineering articles and insights from the ZOETEB team.",
};

export default async function InsightsPage() {
  const { results: articles } = await getArticles();

  return (
    <>
      <PageHeader eyebrow="Insights" title="Engineering Insights" description="Notes, write-ups, and technical articles from our engineering team." />
      <section className="px-6 py-16">
        <div className="mx-auto max-w-7xl">
          {articles.length === 0 ? (
            <p className="text-text-muted">No articles published yet.</p>
          ) : (
            <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
              {articles.map((article) => (
                <ArticleCard key={article.id} article={article} />
              ))}
            </div>
          )}
        </div>
      </section>
    </>
  );
}
