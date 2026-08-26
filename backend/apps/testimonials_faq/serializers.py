from rest_framework import serializers

from .models import FAQ, Testimonial


class TestimonialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Testimonial
        fields = [
            "id", "client_name", "client_company", "client_position",
            "testimonial_text", "photo", "rating", "is_demo", "is_featured",
        ]


class FAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = FAQ
        fields = ["id", "question", "answer", "display_order"]
