from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import CompanySettings
from .serializers import CompanySettingsSerializer


class CompanySettingsView(APIView):
    """
    GET /api/company-settings/ — public, read-only. Powers the site-wide
    header/footer, so it's intentionally open with no auth requirement,
    unlike the admin-only write access (Django admin only — Section 19
    doesn't call for a public write endpoint and there's no reason to add one).
    """
    permission_classes = [AllowAny]

    def get(self, request):
        settings_obj = CompanySettings.load()
        return Response(CompanySettingsSerializer(settings_obj).data)
