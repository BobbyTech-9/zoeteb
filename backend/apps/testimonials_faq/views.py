from rest_framework import viewsets

from apps.core.permissions import IsContentManagerOrReadOnly

from .models import FAQ, Testimonial
from .serializers import FAQSerializer, TestimonialSerializer


class TestimonialViewSet(viewsets.ModelViewSet):
    """GET /api/testimonials/ -> published testimonials (or all, for content managers)."""
    serializer_class = TestimonialSerializer
    permission_classes = [IsContentManagerOrReadOnly]
    ordering = ["display_order"]

    def get_queryset(self):
        qs = Testimonial.objects.all()
        user = self.request.user
        if user.is_authenticated and getattr(user, "can_manage_content", False):
            return qs
        return qs.filter(is_published=True)


class FAQViewSet(viewsets.ModelViewSet):
    """GET /api/faqs/ -> published FAQs (or all, for content managers)."""
    serializer_class = FAQSerializer
    permission_classes = [IsContentManagerOrReadOnly]
    ordering = ["display_order"]

    def get_queryset(self):
        qs = FAQ.objects.all()
        user = self.request.user
        if user.is_authenticated and getattr(user, "can_manage_content", False):
            return qs
        return qs.filter(is_published=True)
