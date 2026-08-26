from django_filters import rest_framework as django_filters
from rest_framework import viewsets

from apps.core.permissions import IsContentManager

from .models import MediaAsset
from .serializers import MediaAssetSerializer


class MediaAssetFilter(django_filters.FilterSet):
    file_type = django_filters.CharFilter(field_name="file_type")

    class Meta:
        model = MediaAsset
        fields = ["file_type"]


class MediaAssetViewSet(viewsets.ModelViewSet):
    """
    Internal only — every method requires the can_manage_content role
    (see IsContentManager). Not part of the public site's data flow.
    """
    serializer_class = MediaAssetSerializer
    permission_classes = [IsContentManager]
    queryset = MediaAsset.objects.select_related("uploaded_by").all()
    filterset_class = MediaAssetFilter
    search_fields = ["filename", "caption", "alt_text"]
    ordering = ["-uploaded_at"]

    def perform_create(self, serializer):
        serializer.save(uploaded_by=self.request.user)
