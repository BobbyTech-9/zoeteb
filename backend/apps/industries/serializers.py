from rest_framework import serializers

from apps.projects.serializers import ProjectListSerializer
from apps.services.serializers import ServiceListSerializer

from .models import Industry, IndustryImage


class IndustryListSerializer(serializers.ModelSerializer):
    """Used for /api/industries/ (cards)."""
    class Meta:
        model = Industry
        fields = ["id", "name", "slug", "cover_image", "display_order"]


class IndustryImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = IndustryImage
        fields = ["id", "image", "caption", "display_order"]


class IndustryDetailSerializer(serializers.ModelSerializer):
    """
    Used for /api/industries/{slug}/. Nests the services and projects
    that reference this industry via the M2M defined on those models
    (related_name="services" / "projects"), so the relationship data
    isn't duplicated anywhere.

    Uses SerializerMethodFields rather than nesting the M2M managers
    directly — `industry.services.all()` has no is_published filter,
    so a plain nested serializer would leak unpublished drafts onto
    the public industry page.
    """
    gallery_images = IndustryImageSerializer(many=True, read_only=True)
    services = serializers.SerializerMethodField()
    projects = serializers.SerializerMethodField()

    class Meta:
        model = Industry
        fields = [
            "id", "name", "slug", "cover_image", "description", "challenges", "solutions",
            "gallery_images", "services", "projects",
            "seo_title", "seo_description", "created_at", "updated_at",
        ]

    def get_services(self, obj):
        return ServiceListSerializer(obj.services.filter(is_published=True), many=True).data

    def get_projects(self, obj):
        return ProjectListSerializer(obj.projects.filter(is_published=True), many=True).data
