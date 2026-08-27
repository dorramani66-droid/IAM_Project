from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
  class StatusChoices(models.TextChoices):
    ACTIVE = 'ACTIVE', 'Actif'
    INACTIVE = 'INACTIVE', 'Inactif'
    SUSPENDED = 'SUSPENDED', 'Suspendu'

  employee_id = models.CharField(max_length=30, unique=True, null=True, blank=True)
  department = models.CharField(max_length=100, null=True, blank=True)
  job_title = models.CharField(max_length=100, null=True, blank=True)
  status = models.CharField(
      max_length=20,
      choices=StatusChoices.choices,
      default=StatusChoices.ACTIVE,
  )
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)

  def __str__(self):
    return f"{self.username} ({self.employee_id or 'No ID'})"