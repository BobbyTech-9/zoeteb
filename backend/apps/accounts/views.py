from rest_framework import generics, permissions, status
from rest_framework.exceptions import ValidationError as DRFValidationError
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView

from .serializers import LogoutSerializer, UserSerializer, ZoetebTokenObtainPairSerializer


class LoginView(TokenObtainPairView):
    """POST /api/auth/login/ — {username, password} -> {access, refresh, user}."""
    serializer_class = ZoetebTokenObtainPairSerializer


class LogoutView(APIView):
    """
    POST /api/auth/logout/ — {refresh} -> blacklists the refresh token.
    Requires SIMPLE_JWT["BLACKLIST_AFTER_ROTATION"] and the
    token_blacklist app (both enabled in settings). Without blacklisting,
    a refresh token stays valid until it naturally expires even after
    "logout" — this makes logout actually revoke it.
    """
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = LogoutSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            token = RefreshToken(serializer.validated_data["refresh"])
            token.blacklist()
        except TokenError as exc:
            raise DRFValidationError({"refresh": "Invalid or already-expired token."}) from exc
        return Response(status=status.HTTP_205_RESET_CONTENT)


class MeView(generics.RetrieveUpdateAPIView):
    """GET/PATCH /api/auth/me/ — current user's own profile (name, phone). Role is read-only here on purpose."""
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user
