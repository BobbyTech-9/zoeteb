"""
apps.core.mixins

AuditLoggingAdminMixin: drop this into any ModelAdmin and create/update/
delete actions in that admin get written to AuditLog automatically.
Keeps Section 23/24's audit trail requirement centralized instead of
re-implemented per content app.
"""
from .models import AuditLog


class AuditLoggingAdminMixin:
    def save_model(self, request, obj, form, change):
        action = AuditLog.Action.UPDATE if change else AuditLog.Action.CREATE
        super().save_model(request, obj, form, change)
        AuditLog.objects.create(
            user=request.user,
            action=action,
            model_name=obj.__class__.__name__,
            object_id=str(obj.pk),
            object_repr=str(obj)[:300],
        )

    def delete_model(self, request, obj):
        AuditLog.objects.create(
            user=request.user,
            action=AuditLog.Action.DELETE,
            model_name=obj.__class__.__name__,
            object_id=str(obj.pk),
            object_repr=str(obj)[:300],
        )
        super().delete_model(request, obj)
