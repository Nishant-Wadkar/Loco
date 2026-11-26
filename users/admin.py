from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Profile Info', {'fields': ('bio', 'locality', 'city', 'society_name', 'interests', 'occupation', 'is_verified', 'profile_picture')}),
    )

admin.site.register(CustomUser, CustomUserAdmin)
