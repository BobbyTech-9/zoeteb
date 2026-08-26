from rest_framework import serializers

from apps.services.serializers import TechnologySerializer

from .models import LabProject, LabProjectImage, LabPublication, ResearchArea


class ResearchAreaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResearchArea
        fields = ["id", "name", "slug"]


class LabProjectImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabProjectImage
        fields = ["id", "image", "caption", "is_cover", "display_order"]


class LabPublicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabPublication
        fields = ["id", "title", "authors", "venue", "url", "publication_date"]


class LabProjectListSerializer(serializers.ModelSerializer):
    """Lightweight — used for the /labs grid."""
    research_area = ResearchAreaSerializer(read_only=True)
    cover_image = serializers.SerializerMethodField()

    class Meta:
        model = LabProject
        fields = [
            "id", "name", "slug", "research_area", "status", "progress",
            "cover_image", "is_featured", "start_date",
        ]

    def get_cover_image(self, obj):
        cover = next((img for img in obj.images.all() if img.is_cover), None)
        if cover is None:
            cover = obj.images.first()
        return cover.image.url if cover and cover.image else None


class LabProjectDetailSerializer(serializers.ModelSerializer):
    """Full record — used for /labs/{slug}/."""
    research_area = ResearchAreaSerializer(read_only=True)
    technologies = TechnologySerializer(many=True, read_only=True)
    images = LabProjectImageSerializer(many=True, read_only=True)
    publications = LabPublicationSerializer(many=True, read_only=True)

    class Meta:
        model = LabProject
        fields = [
            "id", "name", "slug", "research_area", "description", "status", "progress",
            "technologies", "images", "publications",
            "start_date", "completion_date", "is_featured",
            "seo_title", "seo_description", "created_at", "updated_at",
        ]
