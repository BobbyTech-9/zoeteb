import Image from "next/image";
import type { Metadata } from "next";
import { notFound } from "next/navigation";

import Breadcrumbs from "@/components/ui/Breadcrumbs";
import Eyebrow from "@/components/ui/Eyebrow";
import Tag from "@/components/ui/Tag";
import { ApiError, getLabProject } from "@/lib/api";

async function fetchLabOr404(slug: string) {
  try {
    return await getLabProject(slug);
  } catch (err) {
    if (err instanceof ApiError && err.status === 404) notFound();
    throw err;
  }
}

export async function generateMetadata({ params }: { params: { slug: string } }): Promise<Metadata> {
  const lab = await fetchLabOr404(params.slug);
  return {
    title: lab.seo_title || lab.name,
    description: lab.seo_description || lab.description.slice(0, 160),
  };
}

function formatDate(iso: string | null) {
  if (!iso) return null;
  return new Date(iso).toLocaleDateString("en-US", { year: "numeric", month: "short" });
}

export default async function LabDetailPage({ params }: { params: { slug: string } }) {
  const lab = await fetchLabOr404(params.slug);
  const cover = lab.images.find((img) => img.is_cover) ?? lab.images[0];

  return (
    <>
      <div className="border-b border-border px-6 py-6">
        <div className="mx-auto max-w-4xl">
          <Breadcrumbs items={[{ label: "Labs", href: "/labs" }, { label: lab.name }]} />
        </div>
      </div>

      <div className="bg-grid border-b border-border px-6 py-16">
        <div className="mx-auto max-w-4xl">
          {lab.research_area && <Eyebrow>{lab.research_area.name}</Eyebrow>}
          <h1 className="mt-3 text-4xl font-semibold text-text">{lab.name}</h1>

          <div className="mt-8 max-w-md">
            <div className="flex justify-between font-mono text-xs uppercase tracking-widest text-text-muted">
              <span>{lab.status}</span>
              <span>{lab.progress}% complete</span>
            </div>
            <div className="mt-2 h-2 w-full overflow-hidden rounded-full bg-surface-raised">
              <div className="h-full rounded-full bg-signal" style={{ width: `${lab.progress}%` }} />
            </div>
          </div>
        </div>
      </div>

      {cover?.image && (
        <div className="relative h-72 w-full border-b border-border bg-surface-raised md:h-96">
          <Image src={cover.image} alt={cover.caption} fill className="object-cover" priority />
        </div>
      )}

      <div className="mx-auto max-w-4xl px-6 py-16">
        <p className="whitespace-pre-line text-base leading-relaxed text-text-muted">{lab.description}</p>

        {lab.technologies.length > 0 && (
          <div className="mt-12">
            <h2 className="font-mono text-xs uppercase tracking-widest text-signal">Technologies</h2>
            <div className="mt-4 flex flex-wrap gap-2">
              {lab.technologies.map((tech) => (
                <Tag key={tech.id}>{tech.name}</Tag>
              ))}
            </div>
          </div>
        )}

        {lab.publications.length > 0 && (
          <div className="mt-12">
            <h2 className="font-mono text-xs uppercase tracking-widest text-signal">Publications</h2>
            <ul className="mt-4 space-y-4">
              {lab.publications.map((pub) => (
                <li key={pub.id} className="border-l-2 border-border pl-4">
                  {pub.url ? (
                    <a href={pub.url} target="_blank" rel="noopener noreferrer" className="text-sm font-medium text-circuit hover:text-signal">
                      {pub.title}
                    </a>
                  ) : (
                    <p className="text-sm font-medium text-text">{pub.title}</p>
                  )}
                  <p className="mt-1 font-mono text-[11px] uppercase tracking-widest text-text-faint">
                    {[pub.authors, pub.venue, formatDate(pub.publication_date)].filter(Boolean).join(" · ")}
                  </p>
                </li>
              ))}
            </ul>
          </div>
        )}

        {lab.images.length > 1 && (
          <div className="mt-12 grid grid-cols-2 gap-4 sm:grid-cols-3">
            {lab.images.filter((img) => img.id !== cover?.id).map((img) => (
              <div key={img.id} className="relative h-32 overflow-hidden rounded-md border border-border bg-surface-raised">
                <Image src={img.image} alt={img.caption} fill className="object-cover" />
              </div>
            ))}
          </div>
        )}
      </div>
    </>
  );
}
