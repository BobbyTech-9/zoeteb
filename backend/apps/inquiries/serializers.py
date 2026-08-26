from rest_framework import serializers

from .models import Inquiry, QuoteDocument, QuoteRequest


# ---------------------------------------------------------------------------
# Inquiry
# ---------------------------------------------------------------------------
class InquiryCreateSerializer(serializers.ModelSerializer):
    """
    Public /api/inquiries/ POST. Deliberately excludes `status` and
    `internal_notes` from the field list — a ModelSerializer only
    accepts input for fields it declares, so a submitter can't smuggle
    `"status": "WON"` into the request body even if they try.
    """
    class Meta:
        model = Inquiry
        fields = [
            "full_name", "company", "email", "phone", "country",
            "service_required", "project_type", "budget_range",
            "message", "attachment", "consent",
        ]

    def validate_consent(self, value):
        if not value:
            raise serializers.ValidationError("Consent is required to submit this form.")
        return value


class InquiryStaffSerializer(serializers.ModelSerializer):
    """
    Staff view: full read access to what the client submitted, but only
    `status` and `internal_notes` are writable — mirrors the read-only
    fieldset in InquiryAdmin so the API can't do more than the admin UI
    allows.
    """
    class Meta:
        model = Inquiry
        fields = [
            "id", "full_name", "company", "email", "phone", "country",
            "service_required", "project_type", "budget_range", "message", "attachment",
            "consent", "status", "internal_notes", "created_at", "updated_at",
        ]
        read_only_fields = [
            "id", "full_name", "company", "email", "phone", "country",
            "service_required", "project_type", "budget_range", "message", "attachment",
            "consent", "created_at", "updated_at",
        ]


# ---------------------------------------------------------------------------
# Quote Request
# ---------------------------------------------------------------------------
class QuoteRequestCreateSerializer(serializers.ModelSerializer):
    """
    Public /api/quotes/ POST. Same mass-assignment protection as
    InquiryCreateSerializer. Supporting documents arrive as multiple
    files under the `documents` multipart field and are attached in
    create() — DRF's ModelSerializer can't map a list of uploaded files
    to a reverse FK relation declaratively, so this is done by hand.
    """
    class Meta:
        model = QuoteRequest
        fields = [
            "full_name", "company", "email", "phone", "country",
            "project_description", "engineering_discipline", "required_services",
            "expected_timeline", "location", "budget_range",
            "additional_requirements", "consent",
        ]

    def validate_consent(self, value):
        if not value:
            raise serializers.ValidationError("Consent is required to submit this form.")
        return value

    def create(self, validated_data):
        required_services = validated_data.pop("required_services", [])
        quote_request = QuoteRequest.objects.create(**validated_data)
        if required_services:
            quote_request.required_services.set(required_services)

        request = self.context.get("request")
        if request is not None:
            for f in request.FILES.getlist("documents"):
                QuoteDocument.objects.create(quote_request=quote_request, file=f, title=f.name)
        return quote_request


class QuoteDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuoteDocument
        fields = ["id", "title", "file"]


class QuoteRequestStaffSerializer(serializers.ModelSerializer):
    """Staff view — same read-all/write-status-and-notes-only pattern as InquiryStaffSerializer."""
    documents = QuoteDocumentSerializer(many=True, read_only=True)

    class Meta:
        model = QuoteRequest
        fields = [
            "id", "full_name", "company", "email", "phone", "country",
            "project_description", "engineering_discipline", "required_services",
            "expected_timeline", "location", "budget_range", "additional_requirements",
            "documents", "consent", "status", "internal_notes", "created_at", "updated_at",
        ]
        read_only_fields = [
            "id", "full_name", "company", "email", "phone", "country",
            "project_description", "engineering_discipline", "required_services",
            "expected_timeline", "location", "budget_range", "additional_requirements",
            "documents", "consent", "created_at", "updated_at",
        ]
