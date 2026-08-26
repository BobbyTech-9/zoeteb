from django_filters import rest_framework as django_filters
from rest_framework import viewsets

from apps.core.permissions import IsContentManagerOrReadOnly

from .models import TeamMember
from .serializers import TeamMemberSerializer


class TeamMemberFilter(django_filters.FilterSet):
    department = django_filters.CharFilter(field_name="department__slug")

    class Meta:
        model = TeamMember
        fields = ["department"]


class TeamMemberViewSet(viewsets.ModelViewSet):
    """
    GET  /api/team/          -> active team members (or all, for staff who can manage content)
    GET  /api/team/{slug}/   -> single team member
    """
    lookup_field = "slug"
    serializer_class = TeamMemberSerializer
    permission_classes = [IsContentManagerOrReadOnly]
    filterset_class = TeamMemberFilter
    search_fields = ["name", "position", "biography"]
    ordering_fields = ["display_order", "name"]
    ordering = ["display_order"]

    def get_queryset(self):
        qs = TeamMember.objects.select_related("department", "user").prefetch_related("skills")
        user = self.request.user
        if user.is_authenticated and getattr(user, "can_manage_content", False):
            return qs
        return qs.filter(is_active=True)
