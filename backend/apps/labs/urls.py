from rest_framework.routers import DefaultRouter

from .views import LabProjectViewSet

router = DefaultRouter()
router.register(r"labs", LabProjectViewSet, basename="labproject")

urlpatterns = router.urls
