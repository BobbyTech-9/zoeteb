from rest_framework import serializers

from apps.core.models import Technology
from apps.industries.models import Industry

from .models import Service, ServiceCategory, ServiceFeature


class ServiceCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceCategory
        fields = ["id", "name", "slug"]


class IndustryBriefSerializer(serializers.ModelSerializer):
    """
    Minimal Industry representation for nesting inside a Service.
    Deliberately NOT importing apps.industries.serializers here — that
    module nests ServiceListSerializer, so importing it back from this
    file would create a circular import between the two apps' serializer
    modules. This local, lightweight serializer breaks that cycle.
    """
    class Meta:
        model = Industry
        fields = ["id", "name", "slug"]


class TechnologySerializer(serializers.ModelSerializer):
    class Meta:
        model = Technology
        fields = ["id", "name", "slug"]


class ServiceFeatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceFeature
        fields = ["id", "text", "display_order"]


class ServiceListSerializer(serializers.ModelSerializer):
    """Lightweight — used for /api/services/ (cards on the listing page)."""
    category = ServiceCategorySerializer(read_only=True)

    class Meta:
        model = Service
        fields = [
            "id", "name", "slug", "category", "short_description",
            "icon", "cover_image", "is_featured", "display_order",
        ]


class ServiceDetailSerializer(serializers.ModelSerializer):
    """Full record — used for /api/services/{slug}/."""
    category = ServiceCategorySerializer(read_only=True)
    technologies = TechnologySerializer(many=True, read_only=True)
    features = ServiceFeatureSerializer(many=True, read_only=True)
    industries = serializers.SerializerMethodField()

    class Meta:
        model = Service
        fields = [
            "id", "name", "slug", "category", "short_description", "full_description",
            "icon", "cover_image", "technologies", "features", "industries",
            "is_featured", "display_order", "seo_title", "seo_description",
            "created_at", "updated_at",
        ]

    def get_industries(self, obj):
        return IndustryBriefSerializer(obj.industries.filter(is_published=True), many=True).data
