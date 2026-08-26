import Image from "next/image";
import Link from "next/link";
import type { Metadata } from "next";
import { notFound } from "next/navigation";

import Breadcrumbs from "@/components/ui/Breadcrumbs";
import Button from "@/components/ui/Button";
import Eyebrow from "@/components/ui/Eyebrow";
import Tag from "@/components/ui/Tag";
import { ApiError, getProject, type ProjectDetail } from "@/lib/api";

async function fetchProjectOr404(slug: string) {
  try {
    return await getProject(slug);
  } catch (err) {
    if (err instanceof ApiError && err.status === 404) notFound();
    throw err;
  }
}

export async function generateMetadata({ params }: { params: { slug: string } }): Promise<Metadata> {
  const project = await fetchProjectOr404(params.slug);
  return {
    title: project.seo_title || project.name,
    description: project.seo_description || project.summary,
  };
}

// The Section 10 narrative flow — rendered in this order for every
// project, but each block only appears if the admin actually filled it
// in. This is what "is_case_study" mostly affects: whether these read
// as a light project summary or (with the metrics band + diagrams
// added on top) a full case study, without needing two templates.
type NarrativeKey = "problem" | "engineering_approach" | "system_architecture" | "implementation" | "testing" | "results";
const NARRATIVE_BLOCKS: { key: NarrativeKey; label: string }[] = [
  { key: "problem", label: "The Challenge" },
  { key: "engineering_approach", label: "Engineering Approach" },
  { key: "system_architecture", label: "System Architecture" },
  { key: "implementation", label: "Implementation" },
  { key: "testing", label: "Testing" },
  { key: "results", label: "Results" },
];

function formatDate(iso: string | null) {
  if (!iso) return null;
  return new Date(iso).toLocaleDateString("en-US", { year: "numeric", month: "short" });
}

export default async function ProjectDetailPage({ params }: { params: { slug: string } }) {
  const project: ProjectDetail = await fetchProjectOr404(params.slug);
  const photos = project.images.filter((img) => img.image_type !== "DIAGRAM");
  const diagrams = project.images.filter((img) => img.image_type === "DIAGRAM");
  const timeline = [formatDate(project.start_date), formatDate(project.completion_date)].filter(Boolean).join(" – ");

  return (
    <>
      <div className="border-b border-border px-6 py-6">
        <div className="mx-auto max-w-4xl">
          <Breadcrumbs
            items={[
              { label: "Projects", href: "/projects" },
              ...(project.category ? [{ label: project.category.name, href: `/projects` }] : []),
              { label: project.name },
            ]}
          />
        </div>
      </div>

      <div className="bg-grid border-b border-border px-6 py-16">
        <div className="mx-auto max-w-4xl">
          <Eyebrow>{project.is_case_study ? "Case Study" : project.category?.name ?? "Project"}</Eyebrow>
          <h1 className="mt-3 text-4xl font-semibold text-text">{project.name}</h1>
          <p className="mt-4 max-w-2xl text-lg text-text-muted">{project.summary}</p>

          <dl className="mt-8 grid grid-cols-2 gap-6 sm:grid-cols-4">
            {project.client_name && (
              <div>
                <dt className="font-mono text-[11px] uppercase tracking-widest text-text-faint">Client</dt>
                <dd className="mt-1 text-sm text-text">{project.client_name}</dd>
              </div>
            )}
            {project.location && (
              <div>
                <dt className="font-mono text-[11px] uppercase tracking-widest text-text-faint">Location</dt>
                <dd className="mt-1 text-sm text-text">{project.location}</dd>
              </div>
            )}
            {timeline && (
              <div>
                <dt className="font-mono text-[11px] uppercase tracking-widest text-text-faint">Timeline</dt>
                <dd className="mt-1 text-sm text-text">{timeline}</dd>
              </div>
            )}
            <div>
              <dt className="font-mono text-[11px] uppercase tracking-widest text-text-faint">Status</dt>
              <dd className="mt-1 text-sm text-text">{project.status}</dd>
            </div>
          </dl>
        </div>
      </div>

      {photos.length > 0 && photos[0].image && (
        <div className="relative h-72 w-full border-b border-border bg-surface-raised md:h-96">
          <Image src={photos[0].image} alt={photos[0].caption} fill className="object-cover" priority />
        </div>
      )}

      <div className="mx-auto max-w-4xl px-6 py-16">
        {project.metrics.length > 0 && (
          <div className="mb-16 grid grid-cols-2 gap-6 rounded-md border border-border bg-surface p-8 sm:grid-cols-4">
            {project.metrics.map((metric) => (
              <div key={metric.id} className="text-center">
                <p className="font-display text-3xl font-semibold text-signal">{metric.value}</p>
                <p className="mt-1 font-mono text-[11px] uppercase tracking-widest text-text-muted">{metric.label}</p>
              </div>
            ))}
          </div>
        )}

        {NARRATIVE_BLOCKS.filter((block) => project[block.key]).map((block) => (
          <div key={block.key} className="mb-12">
            <h2 className="font-mono text-xs uppercase tracking-widest text-signal">{block.label}</h2>
            <p className="mt-3 whitespace-pre-line text-base leading-relaxed text-text-muted">{project[block.key]}</p>
          </div>
        ))}

        {diagrams.length > 0 && (
          <div className="mb-12">
            <h2 className="font-mono text-xs uppercase tracking-widest text-signal">Diagrams</h2>
            <div className="mt-4 grid grid-cols-1 gap-4 sm:grid-cols-2">
              {diagrams.map((diagram) => (
                <div key={diagram.id} className="overflow-hidden rounded-md border border-border bg-surface-raised">
                  <div className="relative h-56 w-full">
                    <Image src={diagram.image} alt={diagram.caption} fill className="object-contain" />
                  </div>
                  {diagram.caption && <p className="p-3 text-xs text-text-muted">{diagram.caption}</p>}
                </div>
              ))}
            </div>
          </div>
        )}

        {photos.length > 1 && (
          <div className="mb-12">
            <h2 className="font-mono text-xs uppercase tracking-widest text-signal">Gallery</h2>
            <div className="mt-4 grid grid-cols-2 gap-4 sm:grid-cols-3">
              {photos.slice(1).map((photo) => (
                <div key={photo.id} className="relative h-32 overflow-hidden rounded-md border border-border bg-surface-raised">
                  <Image src={photo.image} alt={photo.caption} fill className="object-cover" />
                </div>
              ))}
            </div>
          </div>
        )}

        {project.technologies.length > 0 && (
          <div className="mb-12">
            <h2 className="font-mono text-xs uppercase tracking-widest text-signal">Technologies</h2>
            <div className="mt-4 flex flex-wrap gap-2">
              {project.technologies.map((tech) => (
                <Tag key={tech.id}>{tech.name}</Tag>
              ))}
            </div>
          </div>
        )}

        {project.related_services.length > 0 && (
          <div className="mb-12">
            <h2 className="font-mono text-xs uppercase tracking-widest text-signal">Related Services</h2>
            <div className="mt-4 flex flex-wrap gap-3">
              {project.related_services.map((service) => (
                <Link
                  key={service.id}
                  href={`/services/${service.slug}`}
                  className="rounded-full border border-border px-4 py-1.5 text-sm text-text-muted hover:border-signal hover:text-signal"
                >
                  {service.name}
                </Link>
              ))}
            </div>
          </div>
        )}

        {project.documents.length > 0 && (
          <div className="mb-12">
            <h2 className="font-mono text-xs uppercase tracking-widest text-signal">Documents</h2>
            <ul className="mt-4 space-y-2">
              {project.documents.map((doc) => (
                <li key={doc.id}>
                  <a href={doc.file} target="_blank" rel="noopener noreferrer" className="text-sm text-circuit hover:text-signal">
                    {doc.title} ↓
                  </a>
                </li>
              ))}
            </ul>
          </div>
        )}

        <div className="mt-16 border-t border-border pt-10">
          <Button href="/quote">Start a Similar Project</Button>
        </div>
      </div>
    </>
  );
}
