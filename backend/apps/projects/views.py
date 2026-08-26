from django_filters import rest_framework as django_filters
from rest_framework import viewsets

from apps.core.permissions import IsProjectManagerOrReadOnly

from .models import Project
from .serializers import ProjectDetailSerializer, ProjectListSerializer


class ProjectFilter(django_filters.FilterSet):
    category = django_filters.CharFilter(field_name="category__slug")
    status = django_filters.CharFilter(field_name="status")
    technology = django_filters.CharFilter(field_name="technologies__slug")
    featured = django_filters.BooleanFilter(field_name="is_featured")
    case_study = django_filters.BooleanFilter(field_name="is_case_study")
    year = django_filters.NumberFilter(field_name="start_date", lookup_expr="year")

    class Meta:
        model = Project
        fields = ["category", "status", "technology", "featured", "case_study", "year"]


class ProjectViewSet(viewsets.ModelViewSet):
    """
    GET  /api/projects/          -> published projects (or all, for staff who can manage projects)
    GET  /api/projects/{slug}/   -> single project (case-study layout if is_case_study)
    Supports ?category=, ?status=, ?technology=, ?featured=, ?case_study=, ?year=, ?search=
    """
    lookup_field = "slug"
    permission_classes = [IsProjectManagerOrReadOnly]
    filterset_class = ProjectFilter
    search_fields = ["name", "summary", "client_name"]
    ordering_fields = ["display_order", "start_date", "name"]
    ordering = ["display_order"]

    def get_queryset(self):
        qs = Project.objects.select_related("category").prefetch_related(
            "technologies", "related_services", "images", "documents", "metrics"
        )
        user = self.request.user
        if user.is_authenticated and getattr(user, "can_manage_projects", False):
            return qs
        return qs.filter(is_published=True)

    def get_serializer_class(self):
        return ProjectDetailSerializer if self.action == "retrieve" else ProjectListSerializer
