# Gestion des Identites et des Acces (IAM) - DRAXLMAIER Group

Dashboard de supervision IAM et de gouvernance des acces. Le projet expose une API Django REST et une interface Streamlit pour suivre les utilisateurs, les habilitations et les anomalies de securite.

## Fonctionnalites

- Gestion des utilisateurs IAM dans Django Admin
- Gestion des applications et des roles
- Attribution et suivi des habilitations
- Detection des acces actifs sur des comptes inactifs
- Revue periodique des acces actifs
- Indicateurs par departement et par application

## Stack technique

- Python 3.14+
- Django 6.1
- Django REST Framework
- SQLite en developpement
- Streamlit
- Pandas et Plotly

## Installation

Depuis la racine du projet :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
```

Sous Linux ou macOS :

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
```

## Execution locale

Terminal 1, API Django :

```bash
python manage.py runserver 127.0.0.1:8000
```

Terminal 2, dashboard Streamlit :

```bash
python -m streamlit run dashboard.py --server.address 127.0.0.1 --server.port 8501
```

Acces locaux :

- Dashboard : http://127.0.0.1:8501/
- API utilisateurs : http://127.0.0.1:8000/api/users/
- API habilitations : http://127.0.0.1:8000/api/accesses/
- Administration Django : http://127.0.0.1:8000/admin/

Pour creer un compte administrateur :

```bash
python manage.py createsuperuser
```

## Donnees de demonstration

Le script de generation des donnees se trouve dans `users/seed_data.py`. Executez-le selon les instructions presentes dans le fichier si vous souhaitez peupler une base locale.

## Tests et controles

```bash
python manage.py check
python manage.py test
```

## Publication GitHub

Le depot est configure avec une branche principale `main`. Apres creation d'un depot GitHub prive, verifiez l'URL distante puis poussez les commits :

```bash
git remote -v
git add .
git commit -m "docs: add project documentation and gitignore"
git push -u origin main
```

Ne commitez jamais de mots de passe, de cles API, de fichier `.env`, de base SQLite ou d'environnement virtuel. La cle Django de developpement doit aussi etre remplacee par une variable d'environnement avant tout deploiement.
