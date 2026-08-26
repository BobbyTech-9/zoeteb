import Image from "next/image";
import type { Metadata } from "next";
import { notFound } from "next/navigation";

import ProjectCard from "@/components/cards/ProjectCard";
import ServiceCard from "@/components/cards/ServiceCard";
import Breadcrumbs from "@/components/ui/Breadcrumbs";
import { ApiError, getIndustry } from "@/lib/api";

async function fetchIndustryOr404(slug: string) {
  try {
    return await getIndustry(slug);
  } catch (err) {
    if (err instanceof ApiError && err.status === 404) notFound();
    throw err;
  }
}

export async function generateMetadata({ params }: { params: { slug: string } }): Promise<Metadata> {
  const industry = await fetchIndustryOr404(params.slug);
  return {
    title: industry.seo_title || industry.name,
    description: industry.seo_description || industry.description,
  };
}

export default async function IndustryDetailPage({ params }: { params: { slug: string } }) {
  const industry = await fetchIndustryOr404(params.slug);

  return (
    <>
      <div className="border-b border-border px-6 py-6">
        <div className="mx-auto max-w-4xl">
          <Breadcrumbs items={[{ label: "Industries", href: "/industries" }, { label: industry.name }]} />
        </div>
      </div>

      {industry.cover_image && (
        <div className="relative h-64 w-full border-b border-border bg-surface-raised md:h-80">
          <Image src={industry.cover_image} alt="" fill className="object-cover opacity-60" priority />
        </div>
      )}

      <div className="bg-grid border-b border-border px-6 py-16">
        <div className="mx-auto max-w-4xl">
          <h1 className="text-4xl font-semibold text-text">{industry.name}</h1>
          {industry.description && <p className="mt-4 max-w-2xl text-lg text-text-muted">{industry.description}</p>}
        </div>
      </div>

      <div className="mx-auto max-w-4xl px-6 py-16">
        {industry.challenges && (
          <div className="mb-12">
            <h2 className="font-mono text-xs uppercase tracking-widest text-signal">Common Challenges</h2>
            <p className="mt-3 whitespace-pre-line text-base leading-relaxed text-text-muted">{industry.challenges}</p>
          </div>
        )}
        {industry.solutions && (
          <div className="mb-12">
            <h2 className="font-mono text-xs uppercase tracking-widest text-signal">How We Help</h2>
            <p className="mt-3 whitespace-pre-line text-base leading-relaxed text-text-muted">{industry.solutions}</p>
          </div>
        )}

        {industry.gallery_images.length > 0 && (
          <div className="mb-12 grid grid-cols-2 gap-4 sm:grid-cols-3">
            {industry.gallery_images.map((img) => (
              <div key={img.id} className="relative h-32 overflow-hidden rounded-md border border-border bg-surface-raised">
                <Image src={img.image} alt={img.caption} fill className="object-cover" />
              </div>
            ))}
          </div>
        )}
      </div>

      {industry.services.length > 0 && (
        <section className="border-t border-border bg-surface px-6 py-16">
          <div className="mx-auto max-w-7xl">
            <h2 className="text-2xl font-semibold text-text">Relevant Services</h2>
            <div className="mt-8 grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
              {industry.services.map((service) => (
                <ServiceCard key={service.id} service={service} />
              ))}
            </div>
          </div>
        </section>
      )}

      {industry.projects.length > 0 && (
        <section className="border-t border-border px-6 py-16">
          <div className="mx-auto max-w-7xl">
            <h2 className="text-2xl font-semibold text-text">Related Projects</h2>
            <div className="mt-8 grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
              {industry.projects.map((project) => (
                <ProjectCard key={project.id} project={project} />
              ))}
            </div>
          </div>
        </section>
      )}
    </>
  );
}
