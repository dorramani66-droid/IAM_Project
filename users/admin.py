from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
  # Champs à afficher dans la liste des utilisateurs
  list_display = (
      'username',
      'email',
      'employee_id',
      'department',
      'job_title',
      'status',
      'is_staff',
  )

  # Filtres disponibles sur le côté droit
  list_filter = ('status', 'department', 'is_staff', 'is_superuser', 'is_active')

  # Ajout de nos champs IAM dans le formulaire de modification de l'utilisateur
  fieldsets = UserAdmin.fieldsets + (
      (
          'Informations IAM',
          {
              'fields': (
                  'employee_id',
                  'department',
                  'job_title',
                  'status',
              )
          },
      ),
  )

  # Ajout de nos champs IAM dans le formulaire de création de l'utilisateur
  add_fieldsets = UserAdmin.add_fieldsets + (
      (
          'Informations IAM',
          {
              'fields': (
                  'employee_id',
                  'department',
                  'job_title',
                  'status',
              )
          },
      ),
  )