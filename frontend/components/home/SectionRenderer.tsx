import type { HeroSectionData, HomepageSectionData, ItemsSectionData } from "@/lib/api";

import ArticlesBand from "./ArticlesBand";
import CallToAction from "./CallToAction";
import FeaturedProjects from "./FeaturedProjects";
import FeaturedServices from "./FeaturedServices";
import IndustriesBand from "./IndustriesBand";
import LabsBand from "./LabsBand";
import StatsBand from "./StatsBand";
import TestimonialsBand from "./TestimonialsBand";

/**
 * Mirrors apps.homepage.views.HomepageView._BUILDERS on the backend —
 * one dispatch table mapping section type to renderer, instead of a
 * long if/else chain. HERO and CALL_TO_ACTION are handled by the
 * caller (see app/page.tsx) since HERO needs distinct full-bleed
 * treatment above the fold and CALL_TO_ACTION doesn't carry an `items`
 * array the way the others do.
 */
export function renderSection(section: HomepageSectionData) {
  switch (section.type) {
    case "FEATURED_SERVICES":
      return <FeaturedServices key={section.type} section={section as ItemsSectionData} />;
    case "FEATURED_PROJECTS":
      return <FeaturedProjects key={section.type} section={section as ItemsSectionData} />;
    case "STATISTICS":
      return <StatsBand key={section.type} section={section as ItemsSectionData} />;
    case "INDUSTRIES":
      return <IndustriesBand key={section.type} section={section as ItemsSectionData} />;
    case "LABS":
      return <LabsBand key={section.type} section={section as ItemsSectionData} />;
    case "TESTIMONIALS":
      return <TestimonialsBand key={section.type} section={section as ItemsSectionData} />;
    case "ARTICLES":
      return <ArticlesBand key={section.type} section={section as ItemsSectionData} />;
    case "CALL_TO_ACTION":
      return <CallToAction key={section.type} section={section} />;
    default:
      return null;
  }
}

export function findHero(sections: HomepageSectionData[]): HeroSectionData | undefined {
  return sections.find((s) => s.type === "HERO") as HeroSectionData | undefined;
}
