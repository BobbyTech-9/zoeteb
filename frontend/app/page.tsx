import Hero from "@/components/home/Hero";
import { findHero, renderSection } from "@/components/home/SectionRenderer";
import { getHomepage } from "@/lib/api";

export default async function HomePage() {
  const { sections } = await getHomepage();
  const hero = findHero(sections);
  const rest = sections.filter((s) => s.type !== "HERO");

  return (
    <>
      <Hero section={hero} />
      {rest.map(renderSection)}
    </>
  );
}
