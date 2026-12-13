from django.contrib import admin
from django.contrib.auth.models import User, Group
from django.contrib.auth.admin import UserAdmin

# Register your models here.


class CustomUserAdmin(UserAdmin):

    # Disable Add Permission
    def has_add_permission(self, request):
        return False

    # Disable Edit Permission
    def has_change_permission(self, request, obj=None):
        return False

    # Optional: Disable Delete Permission
    def has_delete_permission(self, request, obj=None):
        return True

# Unregister default User admin
admin.site.unregister(User)

# Register with custom permissions
admin.site.register(User, CustomUserAdmin)

admin.site.unregister(Group)

admin.site.site_header = "ResumeCraft Administration"
admin.site.site_title = "ResumeCraft Admin"
admin.site.index_title = "Welcome to ResumeCraft Admin Panel"