import type { Metadata } from "next";
import { notFound } from "next/navigation";

import Breadcrumbs from "@/components/ui/Breadcrumbs";
import Button from "@/components/ui/Button";
import Eyebrow from "@/components/ui/Eyebrow";
import Tag from "@/components/ui/Tag";
import { ApiError, getService } from "@/lib/api";

async function fetchServiceOr404(slug: string) {
  try {
    return await getService(slug);
  } catch (err) {
    if (err instanceof ApiError && err.status === 404) notFound();
    throw err;
  }
}

export async function generateMetadata({ params }: { params: { slug: string } }): Promise<Metadata> {
  const service = await fetchServiceOr404(params.slug);
  return {
    title: service.seo_title || service.name,
    description: service.seo_description || service.short_description,
  };
}

export default async function ServiceDetailPage({ params }: { params: { slug: string } }) {
  const service = await fetchServiceOr404(params.slug);

  return (
    <>
      <div className="border-b border-border px-6 py-6">
        <div className="mx-auto max-w-4xl">
          <Breadcrumbs
            items={[
              { label: "Services", href: "/services" },
              ...(service.category ? [{ label: service.category.name, href: `/services?category=${service.category.slug}` }] : []),
              { label: service.name },
            ]}
          />
        </div>
      </div>

      <div className="bg-grid border-b border-border px-6 py-16">
        <div className="mx-auto max-w-4xl">
          {service.category && <Eyebrow>{service.category.name}</Eyebrow>}
          <h1 className="mt-3 text-4xl font-semibold text-text">{service.name}</h1>
          <p className="mt-4 max-w-2xl text-lg text-text-muted">{service.short_description}</p>
          <div className="mt-8">
            <Button href={`/quote?service=${service.slug}`}>Request a Quote for This Service</Button>
          </div>
        </div>
      </div>

      <div className="mx-auto max-w-4xl px-6 py-16">
        <div className="prose-invert max-w-none whitespace-pre-line text-base leading-relaxed text-text-muted">
          {service.full_description}
        </div>

        {service.features.length > 0 && (
          <div className="mt-12">
            <h2 className="font-mono text-xs uppercase tracking-widest text-signal">What&apos;s Included</h2>
            <ul className="mt-4 grid grid-cols-1 gap-3 sm:grid-cols-2">
              {service.features.map((feature) => (
                <li key={feature.id} className="flex items-start gap-2 text-sm text-text-muted">
                  <span aria-hidden="true" className="mt-1 text-signal">
                    ▸
                  </span>
                  {feature.text}
                </li>
              ))}
            </ul>
          </div>
        )}

        {service.technologies.length > 0 && (
          <div className="mt-12">
            <h2 className="font-mono text-xs uppercase tracking-widest text-signal">Technologies</h2>
            <div className="mt-4 flex flex-wrap gap-2">
              {service.technologies.map((tech) => (
                <Tag key={tech.id}>{tech.name}</Tag>
              ))}
            </div>
          </div>
        )}

        {service.industries.length > 0 && (
          <div className="mt-12">
            <h2 className="font-mono text-xs uppercase tracking-widest text-signal">Industries Served</h2>
            <div className="mt-4 flex flex-wrap gap-2">
              {service.industries.map((industry) => (
                <Tag key={industry.id}>{industry.name}</Tag>
              ))}
            </div>
          </div>
        )}
      </div>
    </>
  );
}
