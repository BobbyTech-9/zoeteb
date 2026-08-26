"""
python manage.py seed_demo_data

Section 39: the site should look visually complete right after install,
but demo content must be CLEARLY marked and never presented as real
achievements/clients/statistics. This command follows that rule
structurally, not just by convention:

- Statistics are seeded with real-sounding labels but value="0" and
  is_visible=False — an admin must edit in a real number and flip
  visibility on. Nothing fake ever reaches the public API.
- Testimonials are seeded with is_demo=True, which the frontend already
  renders as a visible "Demo" badge (see TestimonialCard.tsx).
- Demo projects/lab projects are named with a "[DEMO]" prefix and their
  summary says outright that they're placeholder content, per the
  spec's own suggested pattern ("DEMO PROJECT — Replace with actual
  project.").
- CompanySettings only gets identity fields (name, tagline) that ARE the
  real brand per the brief — never invented contact details (phone,
  address, email are left blank rather than filled with fake-looking
  placeholders that could be mistaken for real ones).

Idempotent: every object uses get_or_create, so running this twice
doesn't duplicate content — safe to re-run after a migration reset.
"""
from django.core.management.base import BaseCommand
from django.utils import timezone

from apps.blog.models import Article, Category as BlogCategory, Tag
from apps.core.models import CompanySettings, HomepageSection, Statistic, Technology
from apps.industries.models import Industry
from apps.labs.models import LabProject, ResearchArea
from apps.projects.models import Project
from apps.services.models import Service, ServiceCategory
from apps.team.models import Department, TeamMember
from apps.testimonials_faq.models import FAQ, Testimonial


class Command(BaseCommand):
    help = "Seeds clearly-labelled demo content so the site isn't empty after a fresh install."

    def handle(self, *args, **options):
        self.stdout.write("Seeding ZOETEB demo data...")

        company = self._seed_company_settings()
        technologies = self._seed_technologies()
        categories = self._seed_service_categories()
        services = self._seed_services(categories, technologies)
        industries = self._seed_industries()
        self._link_services_industries(services, industries)
        projects = self._seed_projects(categories, technologies, services, industries)
        self._seed_labs(technologies)
        self._seed_blog()
        self._seed_team()
        self._seed_testimonials()
        self._seed_faqs()
        self._seed_statistics()
        self._seed_homepage_sections()

        self.stdout.write(self.style.SUCCESS("Done. Demo content is clearly labelled — replace before going live."))

    # -- Company identity only, no invented contact info ------------------
    def _seed_company_settings(self):
        company = CompanySettings.load()
        if not company.company_name or company.company_name == "ZOETEB":
            company.company_name = "ZOETEB"
            company.tagline = "Engineering Systems. Connecting Technology."
            company.footer_description = (
                "ZOETEB delivers electrical, telecommunications, electronics, automation, "
                "and technology solutions designed for real-world environments."
            )
            company.seo_default_title = "ZOETEB — Engineering Systems. Connecting Technology."
            company.seo_default_description = company.footer_description
            company.save()
        return company

    def _seed_technologies(self):
        names = ["PLC", "SCADA", "LoRaWAN", "Modbus", "React", "Django", "IoT Sensors", "Fiber Optics", "5G/LTE", "Python"]
        techs = []
        for name in names:
            tech, _ = Technology.objects.get_or_create(name=name, defaults={"slug": name.lower().replace(" ", "-").replace("/", "-")})
            techs.append(tech)
        return techs

    def _seed_service_categories(self):
        names = ["Electrical Engineering", "Telecommunications", "Automation", "Cybersecurity", "Consulting"]
        cats = []
        for i, name in enumerate(names):
            cat, _ = ServiceCategory.objects.get_or_create(
                name=name, defaults={"slug": name.lower().replace(" ", "-"), "display_order": i}
            )
            cats.append(cat)
        return cats

    def _seed_services(self, categories, technologies):
        data = [
            ("Electrical Systems Design", categories[0], "End-to-end electrical design for industrial and commercial facilities."),
            ("Telecom Network Infrastructure", categories[1], "Design and deployment of fiber, 5G, and enterprise network backbones."),
            ("Industrial Automation & PLC Programming", categories[2], "PLC/SCADA systems for manufacturing and process control."),
            ("Zero-Trust Security Architecture", categories[3], "Network segmentation and access control design for critical systems."),
            ("Technical Engineering Consulting", categories[4], "Independent engineering review, feasibility studies, and technical due diligence."),
        ]
        services = []
        for i, (name, cat, desc) in enumerate(data):
            service, created = Service.objects.get_or_create(
                slug=name.lower().replace(" ", "-").replace("&", "and").replace("--", "-"),
                defaults={
                    "name": name, "category": cat, "short_description": desc,
                    "full_description": f"{desc} Our team scopes, designs, and delivers this work end-to-end, "
                                         "with documentation suitable for regulatory and client review.",
                    "is_published": True, "is_featured": i < 3, "display_order": i,
                },
            )
            if created:
                service.technologies.set(technologies[i * 2 % len(technologies): i * 2 % len(technologies) + 2])
            services.append(service)
        return services

    def _seed_industries(self):
        data = [
            ("Telecommunications", "Carriers and network operators building and maintaining communications infrastructure."),
            ("Manufacturing", "Industrial facilities running automated production lines and process control systems."),
            ("Energy", "Utilities and energy producers managing electrical distribution and grid infrastructure."),
            ("Government", "Public-sector infrastructure and critical systems requiring rigorous security review."),
        ]
        industries = []
        for i, (name, desc) in enumerate(data):
            industry, _ = Industry.objects.get_or_create(
                slug=name.lower(), defaults={"name": name, "description": desc, "is_published": True, "display_order": i}
            )
            industries.append(industry)
        return industries

    def _link_services_industries(self, services, industries):
        for i, service in enumerate(services):
            service.industries.add(industries[i % len(industries)])

    def _seed_projects(self, categories, technologies, services, industries):
        # First project is the full case-study example; the rest are
        # lighter placeholder entries — matches the spread of detail a
        # real project catalog would actually have.
        case_study, created = Project.objects.get_or_create(
            slug="demo-substation-automation-upgrade",
            defaults={
                "name": "[DEMO] Substation Automation Upgrade",
                "category": categories[0],
                "client_visible": False,
                "status": Project.Status.COMPLETED,
                "summary": "DEMO PROJECT — Replace with an actual project. Sample case study showing the full "
                            "narrative flow and metrics layout.",
                "problem": "A regional utility's substation relied on manual switching, creating slow outage response times.",
                "engineering_approach": "Designed a SCADA-integrated automation layer over the existing switchgear.",
                "system_architecture": "PLC-controlled switching with SCADA supervisory layer and redundant comms links.",
                "implementation": "Phased cutover across three substations to avoid service interruption.",
                "testing": "Full failover and load-shed testing conducted over a two-week commissioning window.",
                "results": "Outage response time reduced from a placeholder baseline — replace with real figures.",
                "is_case_study": True, "is_featured": True, "is_published": True, "display_order": 0,
            },
        )
        if created:
            case_study.technologies.set(technologies[:3])
            case_study.industries.add(industries[2])
            case_study.related_services.add(services[0])
            case_study.metrics.create(label="Response Time", value="[DEMO]", display_order=0)
            case_study.metrics.create(label="Uptime", value="[DEMO]", display_order=1)

        other_projects_data = [
            ("[DEMO] Fiber Backbone Expansion", categories[1], Project.Status.DEPLOYMENT),
            ("[DEMO] Factory Floor PLC Retrofit", categories[2], Project.Status.TESTING),
        ]
        for i, (name, cat, status) in enumerate(other_projects_data):
            Project.objects.get_or_create(
                slug=name.lower().replace("[demo] ", "demo-").replace(" ", "-"),
                defaults={
                    "name": name, "category": cat, "status": status,
                    "summary": "DEMO PROJECT — Replace with an actual project.",
                    "problem": "Placeholder problem statement.",
                    "is_published": True, "is_featured": False, "display_order": i + 1,
                },
            )

    def _seed_labs(self, technologies):
        area, _ = ResearchArea.objects.get_or_create(name="Cyber-Physical Systems", defaults={"slug": "cyber-physical-systems"})
        lab, created = LabProject.objects.get_or_create(
            slug="demo-edge-anomaly-detection",
            defaults={
                "name": "[DEMO] Edge-Based Anomaly Detection",
                "research_area": area,
                "description": "DEMO LAB PROJECT — Replace with real R&D content. Exploring on-device anomaly "
                                "detection for industrial sensor networks.",
                "status": LabProject.Status.PROTOTYPE,
                "progress": 40,
                "is_published": True, "is_featured": True, "display_order": 0,
            },
        )
        if created:
            lab.technologies.set(technologies[6:8])

    def _seed_blog(self):
        category, _ = BlogCategory.objects.get_or_create(name="Industry Insights", defaults={"slug": "industry-insights"})
        tag, _ = Tag.objects.get_or_create(name="Automation", defaults={"slug": "automation"})
        article, created = Article.objects.get_or_create(
            slug="demo-why-zero-trust-matters-for-industrial-networks",
            defaults={
                "title": "[DEMO] Why Zero-Trust Matters for Industrial Networks",
                "category": category,
                "excerpt": "DEMO ARTICLE — Replace with real published content.",
                "content": "This is placeholder article content. Replace before publishing the live site.",
                "status": Article.Status.PUBLISHED,
                "published_date": timezone.now(),
            },
        )
        if created:
            article.tags.add(tag)

    def _seed_team(self):
        dept, _ = Department.objects.get_or_create(name="Engineering", defaults={"slug": "engineering"})
        TeamMember.objects.get_or_create(
            slug="demo-team-member",
            defaults={
                "name": "[DEMO] Team Member",
                "position": "Lead Engineer",
                "department": dept,
                "biography": "DEMO PROFILE — Replace with a real team member before launch.",
                "is_active": True, "display_order": 0,
            },
        )

    def _seed_testimonials(self):
        # is_demo=True is the load-bearing part here — see TestimonialCard.tsx,
        # which renders a visible "Demo" badge whenever this is set.
        Testimonial.objects.get_or_create(
            client_name="[DEMO] Client Name",
            defaults={
                "client_company": "Demo Company Inc.",
                "testimonial_text": "This is placeholder testimonial content — replace with a real client quote before launch.",
                "rating": 5, "is_demo": True, "is_published": True, "is_featured": True, "display_order": 0,
            },
        )

    def _seed_faqs(self):
        faqs = [
            ("What industries does ZOETEB work with?", "We work across telecommunications, manufacturing, energy, and government infrastructure."),
            ("How do I request a quote?", "Use the Request a Quote form — our team will follow up with next steps."),
            ("Do you handle both design and implementation?", "Yes, our engagements typically cover design through commissioning."),
        ]
        for i, (q, a) in enumerate(faqs):
            FAQ.objects.get_or_create(question=q, defaults={"answer": a, "display_order": i, "is_published": True})

    def _seed_statistics(self):
        # value="0" and is_visible=False by design — Section 21 forbids
        # fake statistics. An admin has to intentionally edit in a real
        # number and flip visibility before any of these reach the
        # public API; seeding a "5+ years" style guess would violate
        # the rule this field exists to enforce.
        labels = ["Projects Completed", "Years of Experience", "Engineering Disciplines", "Countries Served"]
        for i, label in enumerate(labels):
            Statistic.objects.get_or_create(label=label, defaults={"value": "0", "is_visible": False, "display_order": i})

    def _seed_homepage_sections(self):
        sections = [
            (HomepageSection.SectionType.HERO, 0, {
                "hero_title": "Engineering Systems. Connecting Technology.",
                "hero_subtitle": "ZOETEB delivers electrical, telecommunications, electronics, automation and "
                                  "technology solutions designed for real-world environments.",
                "hero_primary_cta_label": "Explore Services", "hero_primary_cta_url": "/services",
                "hero_secondary_cta_label": "Start a Project", "hero_secondary_cta_url": "/quote",
            }),
            (HomepageSection.SectionType.FEATURED_SERVICES, 1, {"heading": "What We Do"}),
            (HomepageSection.SectionType.STATISTICS, 2, {"heading": "By the Numbers"}),
            (HomepageSection.SectionType.FEATURED_PROJECTS, 3, {"heading": "Selected Work"}),
            (HomepageSection.SectionType.INDUSTRIES, 4, {"heading": "Industries We Serve"}),
            (HomepageSection.SectionType.LABS, 5, {"heading": "ZOETEB Labs"}),
            (HomepageSection.SectionType.TESTIMONIALS, 6, {"heading": "What Clients Say"}),
            (HomepageSection.SectionType.ARTICLES, 7, {"heading": "Latest Insights"}),
            (HomepageSection.SectionType.CALL_TO_ACTION, 8, {
                "heading": "Ready to start a project?", "subheading": "Tell us what you're building.",
            }),
        ]
        for section_type, order, extra in sections:
            HomepageSection.objects.get_or_create(
                section_type=section_type, defaults={"display_order": order, "is_enabled": True, **extra}
            )
