import pandas as pd
import plotly.express as px
import requests
import streamlit as st

from analytics import get_access_review_audit

# Configuration de la page
st.set_page_config(
    page_title='DRÄXLMAIER - IAM Dashboard',
    page_icon='🔒',
    layout='wide',
)

st.title(' DRÄXLMAIER Group — Dashboard IAM & Gouvernance')
st.markdown(
    "Supervision des accès, des rôles et détection d'anomalies de sécurité."
)


# Chargement des données via API REST Django
@st.cache_data(ttl=10)
def load_data():
  users_data = requests.get('http://127.0.0.1:8000/api/users/').json()
  accesses_data = requests.get('http://127.0.0.1:8000/api/accesses/').json()
  return pd.DataFrame(users_data), pd.DataFrame(accesses_data)


try:
  df_users, df_accesses = load_data()

  # --- 1. METRIQUES / KPIS ---
  col1, col2, col3, col4 = st.columns(4)
  col1.metric(' Total Utilisateurs', len(df_users))
  col2.metric(' Total Accès Attribués', len(df_accesses))
  col3.metric(
      ' Comptes Inactifs', len(df_users[df_users['status'] == 'INACTIVE'])
  )
  col4.metric(' Départements', df_users['department'].nunique())

  st.divider()

  # --- 2. DÉTECTION D'ANOMALIES ---
  st.subheader('⚠️ Alertes de Sécurité / Anomalies Détectées')

  merged_df = pd.merge(
      df_accesses,
      df_users[['id', 'status']],
      left_on='user',
      right_on='id',
      suffixes=('_access', '_user'),
  )
  anomalies = merged_df[
      (merged_df['status_user'] == 'INACTIVE')
      & (merged_df['status_access'] == 'ACTIVE')
  ]

  if not anomalies.empty:
    st.error(
        f'🚨 {len(anomalies)} accès actifs détectés sur des comptes INACTIFS !'
    )
    st.dataframe(
        anomalies[[
            'user_name',
            'department',
            'application_name',
            'role_name',
            'status_access',
        ]],
        use_container_width=True,
    )
  else:
    st.success(' Aucune anomalie critique détectée.')

  st.divider()

  # --- 3. AUDIT ET REVUE PERIODIQUE DES ACCES ---
  st.subheader('🔄 Audit & Revue Périodique des Accès (Trimestriel - 3 Mois)')
  st.info(
      'Conformité IAM DRÄXLMAIER : Déclenchement automatique de la campagne '
      'de re-certification RH & Management.'
  )

  if not df_accesses.empty:
    review_df = get_access_review_audit(df_accesses)
    if not review_df.empty:
      st.dataframe(
          review_df[[
              'user_name',
              'department',
              'application_name',
              'role_name',
              'Prochaine_Revue',
              'Statut_Audit',
          ]],
          use_container_width=True,
      )
    else:
      st.success('Aucun accès actif ne nécessite actuellement de revue.')

  st.divider()

  # --- 4. GRAPHIQUES ET ANALYSES ---
  g1, g2 = st.columns(2)

  with g1:
    st.subheader('Répartition des Utilisateurs par Département')
    fig_dept = px.histogram(
        df_users,
        x='department',
        color='status',
        barmode='group',
        color_discrete_sequence=px.colors.qualitative.Set2,
    )
    st.plotly_chart(fig_dept, use_container_width=True)

  with g2:
    st.subheader('Accès par Application')
    fig_apps = px.bar(
        df_accesses['application_name'].value_counts().reset_index(),
        x='count',
        y='application_name',
        orientation='h',
        color_discrete_sequence=['#1f77b4'],
    )
    st.plotly_chart(fig_apps, use_container_width=True)

except Exception as e:
  st.error(
      "Impossible de contacter l'API Django. Assure-toi que 'python manage.py runserver' est bien lancé."
  )