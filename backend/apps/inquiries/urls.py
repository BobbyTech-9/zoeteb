from rest_framework.routers import DefaultRouter

from .views import InquiryViewSet, QuoteRequestViewSet

router = DefaultRouter()
router.register(r"inquiries", InquiryViewSet, basename="inquiry")
router.register(r"quotes", QuoteRequestViewSet, basename="quoterequest")

urlpatterns = router.urls
