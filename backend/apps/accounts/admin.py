from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from .models import User


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    list_display = ("username", "email", "get_full_name", "role", "is_active_staff", "is_active", "date_joined")
    list_filter = ("role", "is_active_staff", "is_active", "is_staff")
    search_fields = ("username", "email", "first_name", "last_name")
    fieldsets = DjangoUserAdmin.fieldsets + (
        ("ZOETEB Role", {"fields": ("role", "phone", "is_active_staff")}),
    )
