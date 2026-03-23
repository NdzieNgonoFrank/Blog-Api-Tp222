# Blog API — INF2222 TP

API backend pour un blog simple, développée avec **Flask + SQLite**.

## Stack technique
- **Serveur** : Python Flask + Flask-RESTX
- **Base de données** : SQLite via SQLAlchemy
- **Documentation** : Swagger UI (Flask-RESTX)
- **Frontend** : HTML/CSS/JavaScript (fetch API)

## Installation

```bash
# 1. Installer les dépendances
pip install -r requirements.txt

# 2. Lancer le serveur
python app.py
```

- **Interface web** → http://localhost:5000
- **Swagger UI** → http://localhost:5000/swagger

## Structure du projet

```
blog_api/
├── app.py           # Point d'entrée, configuration Flask
├── models.py        # Modèle Article (SQLAlchemy)
├── controllers.py   # Logique métier + validation
├── routes.py        # Définition des endpoints REST
├── requirements.txt # Dépendances
├── static/
│   └── index.html   # Interface web
└── blog.db          # Base SQLite (créée automatiquement)
```

## Endpoints

| Méthode | URL                          | Description                        |
|---------|------------------------------|------------------------------------|
| POST    | /api/articles/               | Créer un article                   |
| GET     | /api/articles/               | Lister tous les articles           |
| GET     | /api/articles/?categorie=X   | Filtrer par catégorie              |
| GET     | /api/articles/?auteur=X      | Filtrer par auteur                 |
| GET     | /api/articles/?date=X        | Filtrer par date                   |
| GET     | /api/articles/{id}           | Récupérer un article par ID        |
| PUT     | /api/articles/{id}           | Modifier un article                |
| DELETE  | /api/articles/{id}           | Supprimer un article               |
| GET     | /api/articles/search?query=X | Rechercher par mot-clé             |

## Structure d'un Article

```json
{
  "id": 1,
  "titre": "Introduction au Web",
  "contenu": "Le web est...",
  "auteur": "NDZIE",
  "date": "2026-03-22",
  "categorie": "Technologie",
  "tags": ["web", "flask", "python"]
}
```

## Codes HTTP utilisés

- `200` OK — requête réussie
- `201` Created — article créé avec succès
- `400` Bad Request — données invalides ou manquantes
- `404` Not Found — article introuvable
- `500` Internal Server Error — erreur serveur

## Exemples curl

```bash
# Créer
curl -X POST http://localhost:5000/api/articles/ \
  -H "Content-Type: application/json" \
  -d '{"titre":"Mon article","contenu":"Contenu...","auteur":"NDZIE","categorie":"Tech","tags":["flask"]}'

# Lister
curl http://localhost:5000/api/articles/

# Rechercher
curl "http://localhost:5000/api/articles/search?query=flask"

# Modifier
curl -X PUT http://localhost:5000/api/articles/1 \
  -H "Content-Type: application/json" \
  -d '{"titre":"Nouveau titre"}'

# Supprimer
curl -X DELETE http://localhost:5000/api/articles/1
```
