from rest_framework import viewsets

from apps.core.permissions import IsContentManagerOrReadOnly

from .models import Industry
from .serializers import IndustryDetailSerializer, IndustryListSerializer


class IndustryViewSet(viewsets.ModelViewSet):
    lookup_field = "slug"
    permission_classes = [IsContentManagerOrReadOnly]
    search_fields = ["name", "description"]
    ordering_fields = ["display_order", "name"]
    ordering = ["display_order"]

    def get_queryset(self):
        qs = Industry.objects.prefetch_related("gallery_images", "services", "projects")
        user = self.request.user
        if user.is_authenticated and getattr(user, "can_manage_content", False):
            return qs
        return qs.filter(is_published=True)

    def get_serializer_class(self):
        return IndustryDetailSerializer if self.action == "retrieve" else IndustryListSerializer
