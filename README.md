# SkyStore — интернет-магазин (Django)

Projet d'étude : la base d'un site d'e-commerce développé avec **Django**.
Il sera enrichi à chaque leçon du cours (catalogue de produits, panier, etc.).

Cette première étape met en place le squelette du projet : l'application
`catalog`, une page d'accueil et une page de contacts stylées avec **Bootstrap 5**,
ainsi qu'un formulaire de contact fonctionnel.

## Fonctionnalités

- Page d'accueil (`/`) : présentation du magasin et de ses avantages.
- Page de contacts (`/contacts/`) : coordonnées + formulaire de retour.
  À l'envoi du formulaire, un message de confirmation s'affiche.
- Interface responsive grâce à Bootstrap 5.

## Stack technique

- Python 3.10+
- Django 5.2
- PostgreSQL (via psycopg2)
- Bootstrap 5.3 (via CDN)

## Structure du projet

```
online-store/
├── config/              # Configuration du projet Django
│   ├── settings.py
│   ├── urls.py          # URL racine (include de catalog)
│   └── ...
├── catalog/             # Application principale
│   ├── views.py         # Contrôleurs home() et contacts()
│   ├── urls.py          # Routes de l'application
│   └── templates/catalog/
│       ├── base.html    # Gabarit commun (nav, Bootstrap, footer)
│       ├── home.html
│       └── contacts.html
├── manage.py
├── requirements.txt
└── README.md
```

## Installation et lancement

```bash
# 1. Environnement virtuel
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux

# 2. Dépendances
pip install -r requirements.txt

# 3. Base de données PostgreSQL
#    - créer une base nommée "online_store" (pgAdmin ou psql)
#    - copier .env.example en .env et renseigner DB_PASSWORD
copy .env.example .env         # Windows (cp sous macOS/Linux)

# 4. Migrations
python manage.py migrate

# 5. Superutilisateur (accès à /admin/)
python manage.py createsuperuser

# 6. Données de test (vide la base puis insère des produits)
python manage.py fill

# 7. Lancer le serveur
python manage.py runserver
```

Le site est alors accessible sur http://127.0.0.1:8000/ et l'admin sur http://127.0.0.1:8000/admin/

### Charger les fixtures (alternative à `fill`)

```bash
python manage.py loaddata category product
```

## Routes

| URL          | Vue        | Description               |
|--------------|------------|---------------------------|
| `/`          | `home`     | Page d'accueil            |
| `/contacts/` | `contacts` | Contacts + formulaire     |
| `/admin/`    | —          | Interface d'administration|

## Auteur

Akossi Jean-Samuel Assan — [github.com/jeansamuel2006](https://github.com/jeansamuel2006)
