from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from .models import User


class ZoetebTokenObtainPairSerializer(TokenObtainPairSerializer):
    """
    Adds role and active-staff status into the JWT's own claims (not
    just the /me/ response), so a frontend can gate UI on the token
    alone without an extra request right after login.
    """

    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token["role"] = user.role
        token["is_active_staff"] = user.is_active_staff
        return token

    def validate(self, attrs):
        data = super().validate(attrs)
        if not self.user.is_active_staff:
            # Correct credentials but a soft-disabled account — reject at
            # the login step rather than issuing a token that every
            # subsequent staff-only endpoint would then have to re-check.
            raise serializers.ValidationError("This account has been disabled. Contact an administrator.")
        data["user"] = UserSerializer(self.user).data
        return data


class UserSerializer(serializers.ModelSerializer):
    """Used for GET /api/auth/me/ — never exposes password or is_superuser."""
    class Meta:
        model = User
        fields = [
            "id", "username", "email", "first_name", "last_name",
            "role", "phone", "is_active_staff",
        ]
        read_only_fields = ["id", "username", "role", "is_active_staff"]


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()
