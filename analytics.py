import pandas as pd
import requests


def get_access_review_audit(accesses_df):
  """
  Revue trimestrielle des accès (Audit 3 mois).
  """
  if accesses_df is None or accesses_df.empty:
    return accesses_df

  status_column = (
      'status_access' if 'status_access' in accesses_df.columns else 'status'
  )
  review_df = accesses_df[accesses_df[status_column] == 'ACTIVE'].copy()
  review_df['Prochaine_Revue'] = '2026-09-30'
  review_df['Statut_Audit'] = 'En attente validation RH/Manager'

  return review_df


def run_iam_analytics():
  import matplotlib.pyplot as plt
  import seaborn as sns

  # Configuration de l'affichage des graphiques
  sns.set_theme(style='whitegrid')

  print('📊 Extraction des données depuis l\'API IAM...')

  # 1. Récupération des données depuis l'API Django
  users_res = requests.get('http://127.0.0.1:8000/api/users/').json()
  accesses_res = requests.get('http://127.0.0.1:8000/api/accesses/').json()

  df_users = pd.DataFrame(users_res)
  df_accesses = pd.DataFrame(accesses_res)

  print(f'✅ {len(df_users)} utilisateurs et {len(df_accesses)} accès récupérés.')

  # --- KPI 1 : Répartition des utilisateurs par Département ---
  plt.figure(figsize=(8, 4))
  sns.countplot(
      data=df_users,
      x='department',
      hue='status',
      palette='Set2',
  )
  plt.title('Répartition des Utilisateurs par Département et Statut')
  plt.xlabel('Département')
  plt.ylabel('Nombre d\'utilisateurs')
  plt.tight_layout()
  plt.savefig('kpi_users_department.png')
  plt.close()

  # --- KPI 2 : Top des Applications les plus accédées ---
  plt.figure(figsize=(8, 4))
  sns.countplot(
      data=df_accesses,
      y='application_name',
      order=df_accesses['application_name'].value_counts().index,
      palette='viridis',
  )
  plt.title('Nombre d\'Accès par Application')
  plt.xlabel('Nombre d\'accès')
  plt.ylabel('Application')
  plt.tight_layout()
  plt.savefig('kpi_access_by_app.png')
  plt.close()

  # --- DETECTEUR D'ANOMALIES : Comptes inactifs avec accès encore actifs ---
  # Fusion des données utilisateurs et accès
  merged_df = pd.merge(
      df_accesses,
      df_users[['id', 'status']],
      left_on='user',
      right_on='id',
      suffixes=('_access', '_user'),
  )

  # Détection des anomalies (compte inactif mais accès actif)
  anomalies = merged_df[
      (merged_df['status_user'] == 'INACTIVE')
      & (merged_df['status_access'] == 'ACTIVE')
  ]

  print('\n⚠️ ALERTES DE SÉCURITÉ / ANOMALIES DÉTECTÉES :')
  if not anomalies.empty:
    print(
        anomalies[[
            'user_name',
            'department',
            'application_name',
            'role_name',
        ]]
    )
  else:
    print('Aucune anomalie détectée.')

  print(
      '\n🎉 Analyse terminée ! Les graphiques ont été enregistrés :'
  )
  print(' - kpi_users_department.png')
  print(' - kpi_access_by_app.png')


if __name__ == '__main__':
  run_iam_analytics()