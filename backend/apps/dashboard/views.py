"""
apps.dashboard

Section 23's admin dashboard widgets/charts. Deliberately has no models —
it's a read-only aggregation layer over every other content app, so it's
built last (after every model it counts already exists) and imports
across nearly the whole project by design. Nothing else imports this
app back, so that's a one-directional dependency, not a cycle.
"""
from django.db.models import Count
from django.db.models.functions import TruncMonth
from django.utils import timezone
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.blog.models import Article
from apps.core.models import AuditLog
from apps.core.permissions import IsActiveStaff
from apps.inquiries.models import Inquiry, PipelineStatus
from apps.labs.models import LabProject
from apps.projects.models import Project
from apps.services.models import Service
from apps.team.models import TeamMember


class DashboardStatsView(APIView):
    """GET /api/dashboard/stats/ — every widget and chart from Section 23 in one call."""
    permission_classes = [IsActiveStaff]

    def get(self, request):
        return Response(
            {
                "widgets": self._widgets(),
                "charts": self._charts(),
                "recent_activity": self._recent_activity(),
            }
        )

    def _widgets(self):
        return {
            "total_services": Service.objects.count(),
            "total_projects": Project.objects.count(),
            "published_articles": Article.objects.filter(status=Article.Status.PUBLISHED).count(),
            "active_team_members": TeamMember.objects.filter(is_active=True).count(),
            "new_inquiries": Inquiry.objects.filter(status=PipelineStatus.NEW).count(),
            # "Active" lab projects = still in progress, i.e. not parked
            # (ON_HOLD) and not finished (COMPLETED). Spec doesn't define
            # "active" precisely for labs — flagging this interpretation.
            "active_lab_projects": LabProject.objects.exclude(
                status__in=[LabProject.Status.ON_HOLD, LabProject.Status.COMPLETED]
            ).count(),
        }

    def _charts(self):
        project_status = (
            Project.objects.values("status").annotate(count=Count("id")).order_by("status")
        )
        inquiry_status = (
            Inquiry.objects.values("status").annotate(count=Count("id")).order_by("status")
        )
        services_by_category = (
            Service.objects.values("category__name").annotate(count=Count("id")).order_by("-count")
        )
        # Articles published per month, last 6 months — a trend, not a
        # single number, since "Articles published" as a bar/line chart
        # is more useful than a static total (already covered by the widget above).
        six_months_ago = timezone.now() - timezone.timedelta(days=180)
        articles_published_by_month = (
            Article.objects.filter(status=Article.Status.PUBLISHED, published_date__gte=six_months_ago)
            .annotate(month=TruncMonth("published_date"))
            .values("month")
            .annotate(count=Count("id"))
            .order_by("month")
        )

        return {
            "project_status": list(project_status),
            "inquiry_status": list(inquiry_status),
            "services_by_category": list(services_by_category),
            "articles_published_by_month": list(articles_published_by_month),
        }

    def _recent_activity(self, limit=10):
        return [
            {
                "id": log.id,
                "user": str(log.user) if log.user else None,
                "action": log.get_action_display(),
                "model_name": log.model_name,
                "object_repr": log.object_repr,
                "created_at": log.created_at,
            }
            for log in AuditLog.objects.select_related("user").all()[:limit]
        ]
