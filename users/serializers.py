from rest_framework import serializers
from roles_access.models import Application, Role, UserAccess
from .models import User


class UserSerializer(serializers.ModelSerializer):
  class Meta:
    model = User
    fields = [
        'id',
        'username',
        'email',
        'employee_id',
        'department',
        'job_title',
        'status',
        'created_at',
    ]


class UserAccessSerializer(serializers.ModelSerializer):
  user_name = serializers.ReadOnlyField(source='user.username')
  department = serializers.ReadOnlyField(source='user.department')
  application_name = serializers.ReadOnlyField(source='application.name')
  role_name = serializers.ReadOnlyField(source='role.name')

  class Meta:
    model = UserAccess
    fields = [
        'id',
        'user',
        'user_name',
        'department',
        'application_name',
        'role_name',
        'status',
        'granted_at',
    ]