from rest_framework.routers import DefaultRouter

from .views import TeamMemberViewSet

router = DefaultRouter()
router.register(r"team", TeamMemberViewSet, basename="teammember")

urlpatterns = router.urls
