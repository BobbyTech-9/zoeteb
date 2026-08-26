"""
apps.homepage

Section 20 — the homepage is fully backend-driven: HomepageSection
(apps.core) controls which blocks are enabled and their order; this view
is what actually attaches real content to each block. No models here —
same reasoning as apps.dashboard: pure read-side aggregation, built last,
depends on every content app rather than being depended on.
"""
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.blog.models import Article
from apps.blog.serializers import ArticleListSerializer
from apps.core.models import HomepageSection, Statistic
from apps.industries.models import Industry
from apps.industries.serializers import IndustryListSerializer
from apps.labs.models import LabProject
from apps.labs.serializers import LabProjectListSerializer
from apps.projects.models import Project
from apps.projects.serializers import ProjectListSerializer
from apps.services.models import Service
from apps.services.serializers import ServiceListSerializer
from apps.testimonials_faq.models import Testimonial
from apps.testimonials_faq.serializers import TestimonialSerializer

# How many items each content-bearing section shows on the homepage.
# Not specified numerically anywhere in the spec — reasonable defaults,
# flagged here rather than buried as magic numbers below.
SECTION_ITEM_LIMITS = {
    HomepageSection.SectionType.FEATURED_SERVICES: 6,
    HomepageSection.SectionType.FEATURED_PROJECTS: 6,
    HomepageSection.SectionType.INDUSTRIES: 8,
    HomepageSection.SectionType.LABS: 4,
    HomepageSection.SectionType.TESTIMONIALS: 6,
    HomepageSection.SectionType.ARTICLES: 3,
}


class HomepageView(APIView):
    """GET /api/homepage/ — every enabled section, in order, with real content attached."""
    permission_classes = [AllowAny]

    def get(self, request):
        sections = HomepageSection.objects.filter(is_enabled=True).order_by("display_order")
        return Response({"sections": [self._render_section(s) for s in sections]})

    def _render_section(self, section):
        base = {
            "type": section.section_type,
            "heading": section.heading,
            "subheading": section.subheading,
            "display_order": section.display_order,
        }

        builder = self._BUILDERS.get(section.section_type)
        if builder:
            base.update(builder(self, section))
        return base

    def _build_hero(self, section):
        return {
            "hero": {
                "title": section.hero_title,
                "subtitle": section.hero_subtitle,
                "media": section.hero_media.url if section.hero_media else None,
                "primary_cta": {"label": section.hero_primary_cta_label, "url": section.hero_primary_cta_url},
                "secondary_cta": {"label": section.hero_secondary_cta_label, "url": section.hero_secondary_cta_url},
            }
        }

    def _build_featured_services(self, section):
        limit = SECTION_ITEM_LIMITS[HomepageSection.SectionType.FEATURED_SERVICES]
        qs = Service.objects.filter(is_published=True, is_featured=True).select_related("category")[:limit]
        return {"items": ServiceListSerializer(qs, many=True).data}

    def _build_featured_projects(self, section):
        limit = SECTION_ITEM_LIMITS[HomepageSection.SectionType.FEATURED_PROJECTS]
        qs = Project.objects.filter(is_published=True, is_featured=True).select_related("category").prefetch_related("images")[:limit]
        return {"items": ProjectListSerializer(qs, many=True).data}

    def _build_statistics(self, section):
        qs = Statistic.objects.filter(is_visible=True)
        return {"items": [{"label": s.label, "value": s.value, "icon": s.icon} for s in qs]}

    def _build_industries(self, section):
        limit = SECTION_ITEM_LIMITS[HomepageSection.SectionType.INDUSTRIES]
        qs = Industry.objects.filter(is_published=True)[:limit]
        return {"items": IndustryListSerializer(qs, many=True).data}

    def _build_labs(self, section):
        limit = SECTION_ITEM_LIMITS[HomepageSection.SectionType.LABS]
        qs = LabProject.objects.filter(is_published=True, is_featured=True).select_related("research_area")[:limit]
        return {"items": LabProjectListSerializer(qs, many=True).data}

    def _build_testimonials(self, section):
        limit = SECTION_ITEM_LIMITS[HomepageSection.SectionType.TESTIMONIALS]
        qs = Testimonial.objects.filter(is_published=True).order_by("-is_featured", "display_order")[:limit]
        return {"items": TestimonialSerializer(qs, many=True).data}

    def _build_articles(self, section):
        limit = SECTION_ITEM_LIMITS[HomepageSection.SectionType.ARTICLES]
        # Article.visible() — the same shared visibility rule used by
        # ArticleViewSet, not a re-copy of the Q-expression here.
        qs = Article.visible().select_related("category", "author").order_by("-published_date")[:limit]
        return {"items": ArticleListSerializer(qs, many=True).data}

    def _build_call_to_action(self, section):
        # heading/subheading from `base` already cover this section's
        # content — nothing extra to attach.
        return {}

    _BUILDERS = {
        HomepageSection.SectionType.HERO: _build_hero,
        HomepageSection.SectionType.FEATURED_SERVICES: _build_featured_services,
        HomepageSection.SectionType.FEATURED_PROJECTS: _build_featured_projects,
        HomepageSection.SectionType.STATISTICS: _build_statistics,
        HomepageSection.SectionType.INDUSTRIES: _build_industries,
        HomepageSection.SectionType.LABS: _build_labs,
        HomepageSection.SectionType.TESTIMONIALS: _build_testimonials,
        HomepageSection.SectionType.ARTICLES: _build_articles,
        HomepageSection.SectionType.CALL_TO_ACTION: _build_call_to_action,
    }
