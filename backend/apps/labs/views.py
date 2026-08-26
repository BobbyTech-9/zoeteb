from django_filters import rest_framework as django_filters
from rest_framework import viewsets

from apps.core.permissions import IsProjectManagerOrReadOnly

from .models import LabProject
from .serializers import LabProjectDetailSerializer, LabProjectListSerializer


class LabProjectFilter(django_filters.FilterSet):
    research_area = django_filters.CharFilter(field_name="research_area__slug")
    status = django_filters.CharFilter(field_name="status")
    technology = django_filters.CharFilter(field_name="technologies__slug")
    featured = django_filters.BooleanFilter(field_name="is_featured")

    class Meta:
        model = LabProject
        fields = ["research_area", "status", "technology", "featured"]


class LabProjectViewSet(viewsets.ModelViewSet):
    """
    GET  /api/labs/          -> published lab projects (or all, for project managers+)
    GET  /api/labs/{slug}/   -> single lab project
    """
    lookup_field = "slug"
    permission_classes = [IsProjectManagerOrReadOnly]
    filterset_class = LabProjectFilter
    search_fields = ["name", "description"]
    ordering_fields = ["display_order", "start_date", "name"]
    ordering = ["display_order"]

    def get_queryset(self):
        qs = LabProject.objects.select_related("research_area").prefetch_related(
            "technologies", "images", "publications"
        )
        user = self.request.user
        if user.is_authenticated and getattr(user, "can_manage_projects", False):
            return qs
        return qs.filter(is_published=True)

    def get_serializer_class(self):
        return LabProjectDetailSerializer if self.action == "retrieve" else LabProjectListSerializer
