import Link from "next/link";
import type { Metadata } from "next";

import ProjectCard from "@/components/cards/ProjectCard";
import PageHeader from "@/components/ui/PageHeader";
import { getProjects } from "@/lib/api";

export const metadata: Metadata = {
  title: "Projects",
  description: "Engineering project portfolio — from concept through deployment.",
};

const STATUS_FILTERS = [
  { value: "", label: "All" },
  { value: "DEVELOPMENT", label: "In Development" },
  { value: "TESTING", label: "Testing" },
  { value: "COMPLETED", label: "Completed" },
  { value: "MAINTENANCE", label: "Maintenance" },
];

export default async function ProjectsPage({ searchParams }: { searchParams: { status?: string } }) {
  const activeStatus = searchParams.status ?? "";
  const { results: projects } = await getProjects(activeStatus ? { status: activeStatus } : undefined);

  return (
    <>
      <PageHeader
        eyebrow="Selected Work"
        title="Project Portfolio"
        description="Engineering projects across electrical, telecom, automation, and industrial systems — from concept through deployment."
      />

      <section className="px-6 py-16">
        <div className="mx-auto max-w-7xl">
          <div className="mb-10 flex flex-wrap gap-3">
            {STATUS_FILTERS.map((filter) => (
              <Link
                key={filter.value}
                href={filter.value ? `/projects?status=${filter.value}` : "/projects"}
                className={`rounded-full border px-4 py-1.5 font-mono text-xs uppercase tracking-widest transition-colors ${
                  activeStatus === filter.value
                    ? "border-signal text-signal"
                    : "border-border text-text-muted hover:text-signal"
                }`}
              >
                {filter.label}
              </Link>
            ))}
          </div>

          {projects.length === 0 ? (
            <p className="text-text-muted">No projects found for this filter yet.</p>
          ) : (
            <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
              {projects.map((project) => (
                <ProjectCard key={project.id} project={project} />
              ))}
            </div>
          )}
        </div>
      </section>
    </>
  );
}
