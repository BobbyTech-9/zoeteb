from rest_framework import viewsets

from apps.core.permissions import IsStaffOrCreateOnly

from .models import Inquiry, QuoteRequest
from .serializers import (
    InquiryCreateSerializer,
    InquiryStaffSerializer,
    QuoteRequestCreateSerializer,
    QuoteRequestStaffSerializer,
)


class InquiryViewSet(viewsets.ModelViewSet):
    """
    POST /api/inquiries/          -> anyone (public contact form)
    GET  /api/inquiries/          -> staff only (Section 16 pipeline dashboard)
    PATCH /api/inquiries/{id}/    -> staff only, status + internal_notes only
    No DELETE by design — inquiries are archived (status=ARCHIVED), not removed.
    """
    http_method_names = ["get", "post", "patch", "head", "options"]
    permission_classes = [IsStaffOrCreateOnly]
    ordering = ["-created_at"]

    def get_queryset(self):
        return Inquiry.objects.select_related("service_required").all()

    def get_serializer_class(self):
        return InquiryCreateSerializer if self.action == "create" else InquiryStaffSerializer


class QuoteRequestViewSet(viewsets.ModelViewSet):
    """
    POST /api/quotes/          -> anyone (public quote request form; supports
                                   multipart `documents` field for multiple files)
    GET  /api/quotes/          -> staff only
    PATCH /api/quotes/{id}/    -> staff only, status + internal_notes only
    """
    http_method_names = ["get", "post", "patch", "head", "options"]
    permission_classes = [IsStaffOrCreateOnly]
    ordering = ["-created_at"]

    def get_queryset(self):
        return QuoteRequest.objects.select_related("engineering_discipline").prefetch_related(
            "required_services", "documents"
        )

    def get_serializer_class(self):
        return QuoteRequestCreateSerializer if self.action == "create" else QuoteRequestStaffSerializer
