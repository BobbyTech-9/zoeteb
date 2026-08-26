from rest_framework.routers import DefaultRouter

from .views import MediaAssetViewSet

router = DefaultRouter()
router.register(r"media", MediaAssetViewSet, basename="mediaasset")

urlpatterns = router.urls
