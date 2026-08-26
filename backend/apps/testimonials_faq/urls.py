from rest_framework.routers import DefaultRouter

from .views import FAQViewSet, TestimonialViewSet

router = DefaultRouter()
router.register(r"testimonials", TestimonialViewSet, basename="testimonial")
router.register(r"faqs", FAQViewSet, basename="faq")

urlpatterns = router.urls
