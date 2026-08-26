import Image from "next/image";
import Link from "next/link";

import type { ProjectListItem } from "@/lib/api";

const STATUS_LABELS: Record<string, string> = {
  CONCEPT: "Concept",
  RESEARCH: "Research",
  PROTOTYPE: "Prototype",
  DEVELOPMENT: "Development",
  TESTING: "Testing",
  DEPLOYMENT: "Deployment",
  COMPLETED: "Completed",
  MAINTENANCE: "Maintenance",
};

export default function ProjectCard({ project }: { project: ProjectListItem }) {
  return (
    <Link
      href={`/projects/${project.slug}`}
      className="group block overflow-hidden rounded-md border border-border bg-surface transition-colors hover:border-signal"
    >
      <div className="relative h-44 w-full bg-surface-raised">
        {project.cover_image && <Image src={project.cover_image} alt="" fill className="object-cover" />}
        {project.is_case_study && (
          <span className="absolute left-3 top-3 rounded-sm bg-signal px-2 py-1 font-mono text-[10px] uppercase tracking-widest text-bg">
            Case Study
          </span>
        )}
      </div>
      <div className="p-6">
        <div className="flex items-center justify-between">
          {project.category && (
            <p className="font-mono text-[11px] uppercase tracking-widest text-signal">{project.category.name}</p>
          )}
          <p className="font-mono text-[11px] uppercase tracking-widest text-text-faint">
            {STATUS_LABELS[project.status] ?? project.status}
          </p>
        </div>
        <h3 className="mt-2 text-lg font-semibold text-text group-hover:text-signal">{project.name}</h3>
        <p className="mt-2 text-sm leading-relaxed text-text-muted">{project.summary}</p>
        {project.client_name && (
          <p className="mt-3 font-mono text-[11px] uppercase tracking-widest text-text-faint">
            Client: {project.client_name}
          </p>
        )}
      </div>
    </Link>
  );
}
