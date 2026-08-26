import Image from "next/image";
import type { Metadata } from "next";
import { notFound } from "next/navigation";

import Breadcrumbs from "@/components/ui/Breadcrumbs";
import Tag from "@/components/ui/Tag";
import { ApiError, getArticle } from "@/lib/api";

async function fetchArticleOr404(slug: string) {
  try {
    return await getArticle(slug);
  } catch (err) {
    if (err instanceof ApiError && err.status === 404) notFound();
    throw err;
  }
}

export async function generateMetadata({ params }: { params: { slug: string } }): Promise<Metadata> {
  const article = await fetchArticleOr404(params.slug);
  return {
    title: article.seo_title || article.title,
    description: article.seo_description || article.excerpt,
  };
}

function formatDate(iso: string | null) {
  if (!iso) return null;
  return new Date(iso).toLocaleDateString("en-US", { year: "numeric", month: "long", day: "numeric" });
}

export default async function ArticleDetailPage({ params }: { params: { slug: string } }) {
  const article = await fetchArticleOr404(params.slug);
  const date = formatDate(article.published_date);

  return (
    <>
      <div className="border-b border-border px-6 py-6">
        <div className="mx-auto max-w-3xl">
          <Breadcrumbs items={[{ label: "Insights", href: "/insights" }, { label: article.title }]} />
        </div>
      </div>

      <div className="border-b border-border px-6 py-16">
        <div className="mx-auto max-w-3xl">
          <div className="flex items-center gap-3 font-mono text-xs uppercase tracking-widest text-text-faint">
            {article.category && <span className="text-signal">{article.category.name}</span>}
            {date && <span>{date}</span>}
            {article.author && <span>By {article.author.name}</span>}
          </div>
          <h1 className="mt-4 text-4xl font-semibold text-text">{article.title}</h1>
          <p className="mt-4 text-lg text-text-muted">{article.excerpt}</p>
        </div>
      </div>

      {article.featured_image && (
        <div className="relative h-72 w-full border-b border-border bg-surface-raised md:h-96">
          <Image src={article.featured_image} alt="" fill className="object-cover" priority />
        </div>
      )}

      <div className="mx-auto max-w-3xl px-6 py-16">
        <div className="whitespace-pre-line text-base leading-relaxed text-text-muted">{article.content}</div>

        {article.tags.length > 0 && (
          <div className="mt-12 flex flex-wrap gap-2 border-t border-border pt-8">
            {article.tags.map((tag) => (
              <Tag key={tag.id}>{tag.name}</Tag>
            ))}
          </div>
        )}
      </div>
    </>
  );
}
