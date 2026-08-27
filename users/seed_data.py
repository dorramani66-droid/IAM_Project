import random
from roles_access.models import Application, Role, UserAccess
from users.models import User


def run():
  # 1. Créer des Applications
  apps = ['SAP ERP', 'Active Directory', 'Salesforce', 'Jira', 'GitHub Enterprise']
  app_objs = [
      Application.objects.get_or_create(name=app_name)[0]
      for app_name in apps
  ]

  # 2. Créer des Rôles
  roles = ['Administrateur', 'Lecteur', 'Développeur', 'Manager', 'Auditeur']
  role_objs = [
      Role.objects.get_or_create(name=role_name)[0]
      for role_name in roles
  ]

  # 3. Créer des Utilisateurs de test
  departments = ['IT', 'RH', 'Finance', 'Logistique', 'Production']
  job_titles = ['Ingénieur', 'Analyste', 'Responsable', 'Technicien']

  for i in range(1, 15):
    username = f'user_{i}'
    if not User.objects.filter(username=username).exists():
      user = User.objects.create_user(
          username=username,
          email=f'{username}@draexlmaier.com',
          password='Password123!',
          first_name=f'Prénom_{i}',
          last_name=f'Nom_{i}',
          employee_id=f'DRX-{1000 + i}',
          department=random.choice(departments),
          job_title=random.choice(job_titles),
          status=User.StatusChoices.ACTIVE
          if i % 5 != 0
          else User.StatusChoices.INACTIVE,
      )

      # Attribuer 1 à 3 accès aléatoires par utilisateur
      assigned_apps = random.sample(app_objs, k=random.randint(1, 3))
      for app in assigned_apps:
        UserAccess.objects.get_or_create(
            user=user,
            application=app,
            role=random.choice(role_objs),
            status=UserAccess.AccessStatus.ACTIVE
            if user.status == User.StatusChoices.ACTIVE
            else UserAccess.AccessStatus.REVOKED,
        )

  print(' Données de test générées avec succès !')