from rest_framework import serializers

from .models import MediaAsset


class MediaAssetSerializer(serializers.ModelSerializer):
    uploaded_by_name = serializers.SerializerMethodField()

    class Meta:
        model = MediaAsset
        fields = [
            "id", "file", "file_type", "filename", "file_size", "file_size_display",
            "alt_text", "caption", "uploaded_by_name", "uploaded_at",
        ]
        read_only_fields = ["filename", "file_size", "file_size_display", "uploaded_by_name", "uploaded_at"]

    def get_uploaded_by_name(self, obj):
        if obj.uploaded_by is None:
            return None
        return obj.uploaded_by.get_full_name() or obj.uploaded_by.username
