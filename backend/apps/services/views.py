from django_filters import rest_framework as django_filters
from rest_framework import viewsets

from apps.core.permissions import IsContentManagerOrReadOnly

from .models import Service
from .serializers import ServiceDetailSerializer, ServiceListSerializer


class ServiceFilter(django_filters.FilterSet):
    category = django_filters.CharFilter(field_name="category__slug")
    featured = django_filters.BooleanFilter(field_name="is_featured")

    class Meta:
        model = Service
        fields = ["category", "featured"]


class ServiceViewSet(viewsets.ModelViewSet):
    """
    GET  /api/services/            -> published services (or all, for staff who can manage content)
    GET  /api/services/{slug}/     -> single service
    POST/PUT/PATCH/DELETE          -> requires can_manage_content role (Section 24)
    """
    lookup_field = "slug"
    permission_classes = [IsContentManagerOrReadOnly]
    filterset_class = ServiceFilter
    search_fields = ["name", "short_description"]
    ordering_fields = ["display_order", "name", "created_at"]
    ordering = ["display_order"]

    def get_queryset(self):
        qs = Service.objects.select_related("category").prefetch_related("technologies", "features")
        user = self.request.user
        if user.is_authenticated and getattr(user, "can_manage_content", False):
            return qs
        return qs.filter(is_published=True)

    def get_serializer_class(self):
        return ServiceDetailSerializer if self.action == "retrieve" else ServiceListSerializer
