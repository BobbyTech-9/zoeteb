import ProjectCard from "@/components/cards/ProjectCard";
import type { ItemsSectionData, ProjectListItem } from "@/lib/api";

import SectionHeader from "./SectionHeader";

export default function FeaturedProjects({ section }: { section: ItemsSectionData }) {
  const projects = section.items as unknown as ProjectListItem[];
  if (projects.length === 0) return null;

  return (
    <section className="border-b border-border bg-surface px-6 py-20">
      <div className="mx-auto max-w-7xl">
        <SectionHeader heading={section.heading} subheading={section.subheading} fallbackHeading="Selected Work" />
        <div className="mt-12 grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
          {projects.map((project) => (
            <ProjectCard key={project.id} project={project} />
          ))}
        </div>
      </div>
    </section>
  );
}
