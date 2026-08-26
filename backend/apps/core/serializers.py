from rest_framework import serializers

from .models import CompanySettings


class CompanySettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = CompanySettings
        fields = [
            "company_name", "tagline", "logo", "favicon",
            "email", "phone", "address", "country", "website",
            "social_linkedin", "social_twitter", "social_facebook", "social_youtube", "social_github",
            "business_hours", "footer_description",
            "google_maps_embed_url", "latitude", "longitude",
            "seo_default_title", "seo_default_description", "seo_default_og_image",
        ]
