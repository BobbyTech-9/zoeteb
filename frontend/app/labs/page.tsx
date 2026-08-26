import type { Metadata } from "next";

import LabProjectCard from "@/components/cards/LabProjectCard";
import PageHeader from "@/components/ui/PageHeader";
import { getLabProjects } from "@/lib/api";

export const metadata: Metadata = {
  title: "ZOETEB Labs",
  description: "Research, prototyping, and R&D projects from ZOETEB Labs.",
};

export default async function LabsPage() {
  const { results: labs } = await getLabProjects();

  return (
    <>
      <PageHeader
        eyebrow="Research & Development"
        title="ZOETEB Labs"
        description="Research, prototyping, and testing — where next-generation engineering ideas get developed before they become products."
      />
      <section className="px-6 py-16">
        <div className="mx-auto max-w-7xl">
          {labs.length === 0 ? (
            <p className="text-text-muted">No lab projects published yet.</p>
          ) : (
            <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
              {labs.map((lab) => (
                <LabProjectCard key={lab.id} lab={lab} />
              ))}
            </div>
          )}
        </div>
      </section>
    </>
  );
}
