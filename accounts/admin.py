from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("Student details", {"fields": ("role", "department", "semester")}),)
    list_display = ("username", "email", "role", "department", "semester", "is_staff")
