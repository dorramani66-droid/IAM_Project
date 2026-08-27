from django.conf import settings
from django.db import models


class Application(models.Model):
  name = models.CharField(max_length=100, unique=True)
  description = models.TextField(blank=True, null=True)
  is_active = models.BooleanField(default=True)
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return self.name


class Role(models.Model):
  name = models.CharField(max_length=100, unique=True)
  description = models.TextField(blank=True, null=True)
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return self.name


class UserAccess(models.Model):
  class AccessStatus(models.TextChoices):
    ACTIVE = 'ACTIVE', 'Actif'
    REVOKED = 'REVOKED', 'Révoqué'
    PENDING_REVIEW = 'PENDING_REVIEW', 'En attente de revue'

  user = models.ForeignKey(
      settings.AUTH_USER_MODEL,
      on_delete=models.CASCADE,
      related_name='accesses',
  )
  application = models.ForeignKey(
      Application, on_delete=models.CASCADE, related_name='accesses'
  )
  role = models.ForeignKey(
      Role, on_delete=models.CASCADE, related_name='accesses'
  )
  status = models.CharField(
      max_length=20,
      choices=AccessStatus.choices,
      default=AccessStatus.ACTIVE,
  )
  granted_at = models.DateTimeField(auto_now_add=True)
  revoked_at = models.DateTimeField(null=True, blank=True)

  class Meta:
    unique_together = ('user', 'application', 'role')

  def __str__(self):
    return f'{self.user.username} -> {self.application.name} ({self.role.name})'