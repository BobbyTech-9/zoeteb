from rest_framework import serializers

from .models import Department, Skill, TeamMember


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ["id", "name", "slug"]


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ["id", "name", "slug"]


class TeamMemberSerializer(serializers.ModelSerializer):
    """
    One serializer for both list and detail — unlike Service/Project/
    LabProject, a team profile has no heavy nested collections (images,
    documents, metrics) that would make a lightweight list variant worth
    the extra class.
    """
    department = DepartmentSerializer(read_only=True)
    skills = SkillSerializer(many=True, read_only=True)

    class Meta:
        model = TeamMember
        fields = [
            "id", "name", "slug", "position", "department", "biography",
            "profile_image", "public_email", "linkedin_url", "skills", "display_order",
        ]
