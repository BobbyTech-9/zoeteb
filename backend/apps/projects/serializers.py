from rest_framework import serializers

from apps.industries.models import Industry
from apps.services.serializers import ServiceCategorySerializer, ServiceListSerializer, TechnologySerializer

from .models import Project, ProjectDocument, ProjectImage, ProjectMetric


class IndustryBriefSerializer(serializers.ModelSerializer):
    """Minimal Industry representation — see the identical note in
    apps.services.serializers for why this isn't imported from
    apps.industries.serializers instead."""
    class Meta:
        model = Industry
        fields = ["id", "name", "slug"]


class ProjectImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectImage
        fields = ["id", "image", "image_type", "caption", "is_cover", "display_order"]


class ProjectDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectDocument
        fields = ["id", "title", "file"]


class ProjectMetricSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectMetric
        fields = ["id", "label", "value"]


class ProjectListSerializer(serializers.ModelSerializer):
    """Lightweight — used for the /projects grid."""
    category = ServiceCategorySerializer(read_only=True)
    cover_image = serializers.SerializerMethodField()
    client_name = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = [
            "id", "name", "slug", "category", "status", "summary",
            "cover_image", "client_name", "is_case_study", "is_featured",
            "start_date", "completion_date",
        ]

    def get_cover_image(self, obj):
        cover = next((img for img in obj.images.all() if img.is_cover), None)
        if cover is None:
            cover = obj.images.first()
        return cover.image.url if cover and cover.image else None

    def get_client_name(self, obj):
        return obj.client_name if obj.client_visible else None


class ProjectDetailSerializer(serializers.ModelSerializer):
    """Full record — used for /projects/{slug}/. Case-study fields are
    always present; the frontend decides layout using `is_case_study`."""
    category = ServiceCategorySerializer(read_only=True)
    technologies = TechnologySerializer(many=True, read_only=True)
    related_services = ServiceListSerializer(many=True, read_only=True)
    images = ProjectImageSerializer(many=True, read_only=True)
    documents = ProjectDocumentSerializer(many=True, read_only=True)
    metrics = ProjectMetricSerializer(many=True, read_only=True)
    industries = serializers.SerializerMethodField()
    client_name = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = [
            "id", "name", "slug", "category", "location", "status",
            "client_name", "start_date", "completion_date", "summary",
            "problem", "engineering_approach", "system_architecture",
            "implementation", "testing", "results",
            "technologies", "related_services", "images", "documents", "metrics", "industries",
            "is_case_study", "is_featured",
            "seo_title", "seo_description", "created_at", "updated_at",
        ]

    def get_industries(self, obj):
        return IndustryBriefSerializer(obj.industries.filter(is_published=True), many=True).data

    def get_client_name(self, obj):
        return obj.client_name if obj.client_visible else None
