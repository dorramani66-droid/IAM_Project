from django.contrib import admin
from .models import Application, Role, UserAccess


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
  list_display = ('name', 'is_active', 'created_at')
  search_fields = ('name',)


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
  list_display = ('name', 'created_at')
  search_fields = ('name',)


@admin.register(UserAccess)
class UserAccessAdmin(admin.ModelAdmin):
  list_display = ('user', 'application', 'role', 'status', 'granted_at')
  list_filter = ('status', 'application', 'role')
  search_fields = ('user__username', 'application__name', 'role__name')