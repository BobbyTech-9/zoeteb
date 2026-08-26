import Image from "next/image";
import type { Metadata } from "next";

import PageHeader from "@/components/ui/PageHeader";
import { getTeamMembers } from "@/lib/api";

export const metadata: Metadata = {
  title: "Team",
  description: "Meet the engineers and specialists behind ZOETEB.",
};

export default async function TeamPage() {
  const { results: members } = await getTeamMembers();

  return (
    <>
      <PageHeader eyebrow="Our People" title="Team" description="The engineers, technicians, and specialists building ZOETEB's projects." />
      <section className="px-6 py-16">
        <div className="mx-auto max-w-7xl">
          {members.length === 0 ? (
            <p className="text-text-muted">No team members published yet.</p>
          ) : (
            <div className="grid grid-cols-1 gap-8 sm:grid-cols-2 lg:grid-cols-3">
              {members.map((member) => (
                <div key={member.id} className="rounded-md border border-border bg-surface p-6">
                  <div className="flex items-center gap-4">
                    {member.profile_image ? (
                      <div className="relative h-16 w-16 overflow-hidden rounded-full bg-surface-raised">
                        <Image src={member.profile_image} alt="" fill className="object-cover" />
                      </div>
                    ) : (
                      <div className="flex h-16 w-16 items-center justify-center rounded-full bg-surface-raised font-display text-lg text-text-muted">
                        {member.name.charAt(0)}
                      </div>
                    )}
                    <div>
                      <p className="font-semibold text-text">{member.name}</p>
                      <p className="font-mono text-[11px] uppercase tracking-widest text-signal">{member.position}</p>
                    </div>
                  </div>
                  {member.biography && <p className="mt-4 text-sm leading-relaxed text-text-muted">{member.biography}</p>}
                  {member.skills.length > 0 && (
                    <div className="mt-4 flex flex-wrap gap-1.5">
                      {member.skills.map((skill) => (
                        <span key={skill.id} className="rounded-full border border-border px-2.5 py-0.5 font-mono text-[10px] uppercase tracking-widest text-text-faint">
                          {skill.name}
                        </span>
                      ))}
                    </div>
                  )}
                  {member.linkedin_url && (
                    <a href={member.linkedin_url} target="_blank" rel="noopener noreferrer" className="mt-4 inline-block font-mono text-xs uppercase tracking-widest text-circuit hover:text-signal">
                      LinkedIn ↗
                    </a>
                  )}
                </div>
              ))}
            </div>
          )}
        </div>
      </section>
    </>
  );
}
