from rest_framework import viewsets
from roles_access.models import UserAccess
from .models import User
from .serializers import UserAccessSerializer, UserSerializer


class UserViewSet(viewsets.ReadOnlyModelViewSet):
  """API Endpoint pour exporter la liste des utilisateurs (Data Science / Dashboard)"""

  queryset = User.objects.all()
  serializer_class = UserSerializer


class UserAccessViewSet(viewsets.ReadOnlyModelViewSet):
  """API Endpoint pour exporter l'historique des accès"""

  queryset = UserAccess.objects.all()
  serializer_class = UserAccessSerializer