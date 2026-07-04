# Documentation de l'API Blog Étudiant

**Base URL:** `http://localhost:8000/api/`

---

## 1. Catégories

### `GET /api/categories/`
Liste toutes les catégories avec le nombre d'articles publiés.

**Response:**
```json
[
  {
    "id": 1,
    "name": "Technologie",
    "slug": "technologie",
    "description": "Articles sur la technologie",
    "created_at": "2026-07-04 12:00:00",
    "articles_count": 5
  }
]
```

### `POST /api/categories/`
Crée une nouvelle catégorie.

**Body:**
```json
{
  "name": "Technologie",
  "slug": "technologie",
  "description": "Articles sur la technologie"
}
```

### `GET /api/categories/{slug}/`
Détail d'une catégorie.

### `PUT /api/categories/{slug}/`
Met à jour une catégorie (tous les champs).

### `PATCH /api/categories/{slug}/`
Met à jour partiellement une catégorie.

### `DELETE /api/categories/{slug}/`
Supprime une catégorie.

---

## 2. Articles

### `GET /api/articles/`
Liste les articles publiés.

**Paramètres optionnels:**
| Paramètre | Type | Description |
|-----------|------|-------------|
| `published` | bool | Filtrer par statut de publication (défaut: `true`) |
| `category` | string | Slug de la catégorie |
| `search` | string | Recherche dans titre, contenu, extrait |
| `page` | int | Numéro de page |
| `page_size` | int | Nombre d'éléments par page (défaut: 10) |

**Response:**
```json
{
  "count": 25,
  "next": "http://localhost:8000/api/articles/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "Titre de l'article",
      "slug": "titre-de-l-article",
      "excerpt": "Résumé court...",
      "featured_image": "https://res.cloudinary.com/...",
      "category": 1,
      "category_name": "Technologie",
      "author_name": "Auteur",
      "is_published": true,
      "views_count": 42,
      "comments_count": 3,
      "created_at": "2026-07-04 12:00:00",
      "updated_at": "2026-07-04 14:00:00"
    }
  ]
}
```

### `POST /api/articles/`
Crée un article.

**Body (JSON):**
```json
{
  "title": "Titre de l'article",
  "slug": "titre-de-l-article",
  "content": "Contenu complet...",
  "excerpt": "Résumé court...",
  "category": 1,
  "author_name": "Auteur",
  "is_published": true
}
```

**Body (Multipart avec image):**
```
POST /api/articles/
Content-Type: multipart/form-data

title: Titre
slug: titre
content: Contenu...
featured_image: (fichier image)
category: 1
author_name: Auteur
is_published: true
```

### `GET /api/articles/{slug}/`
Détail d'un article avec commentaires et médias.

**Response:**
```json
{
  "id": 1,
  "title": "Titre",
  "slug": "titre",
  "content": "Contenu complet...",
  "excerpt": "Résumé...",
  "featured_image": "https://res.cloudinary.com/...",
  "category": 1,
  "category_name": "Technologie",
  "author_name": "Auteur",
  "is_published": true,
  "views_count": 42,
  "comments": [
    {
      "id": 1,
      "article": 1,
      "parent": null,
      "author_name": "Visiteur",
      "content": "Super article !",
      "is_approved": true,
      "created_at": "2026-07-04 13:00:00",
      "replies": [
        {
          "id": 2,
          "article": 1,
          "parent": 1,
          "author_name": "Auteur",
          "content": "Merci !",
          "is_approved": true,
          "created_at": "2026-07-04 13:30:00",
          "replies": []
        }
      ]
    }
  ],
  "medias": [
    {
      "id": 1,
      "article": 1,
      "file": "https://res.cloudinary.com/...",
      "media_type": "image",
      "uploaded_at": "2026-07-04 12:30:00"
    }
  ],
  "created_at": "2026-07-04 12:00:00",
  "updated_at": "2026-07-04 14:00:00"
}
```

### `PUT /api/articles/{slug}/`
Met à jour un article (tous les champs).

### `PATCH /api/articles/{slug}/`
Met à jour partiellement un article.

### `DELETE /api/articles/{slug}/`
Supprime un article.

### `POST /api/articles/{slug}/increment_view/`
Incrémente le compteur de vues de l'article.

**Response:**
```json
{
  "views_count": 43
}
```

### `GET /api/articles/popular/`
Retourne les 5 articles les plus populaires (triés par vues).

### `GET /api/articles/latest/`
Retourne les 5 articles les plus récents.

---

## 3. Médias (Images & Vidéos)

### `GET /api/medias/`
Liste tous les médias.

**Paramètres optionnels:**
| Paramètre | Type | Description |
|-----------|------|-------------|
| `article` | int | Filtrer par ID d'article |
| `type` | string | Filtrer par type (`image` ou `video`) |

**Response:**
```json
[
  {
    "id": 1,
    "article": 1,
    "file": "https://res.cloudinary.com/...",
    "media_type": "image",
    "uploaded_at": "2026-07-04 12:30:00"
  }
]
```

### `POST /api/medias/`
Upload un média sur Cloudinary.

**Body (Multipart):**
```
POST /api/medias/
Content-Type: multipart/form-data

article: 1
file: (fichier image ou vidéo)
media_type: image
```

### `GET /api/medias/{id}/`
Détail d'un média.

### `PUT /api/medias/{id}/`
Remplace un média.

### `PATCH /api/medias/{id}/`
Met à jour partiellement un média.

### `DELETE /api/medias/{id}/`
Supprime un média.

---

## 4. Commentaires

### `GET /api/comments/`
Liste les commentaires principaux (sans parent).

**Paramètres optionnels:**
| Paramètre | Type | Description |
|-----------|------|-------------|
| `article` | int | Filtrer par ID d'article |

**Response:**
```json
[
  {
    "id": 1,
    "article": 1,
    "parent": null,
    "author_name": "Visiteur",
    "content": "Super article !",
    "is_approved": true,
    "created_at": "2026-07-04 13:00:00",
    "replies": [
      {
        "id": 2,
        "article": 1,
        "parent": 1,
        "author_name": "Auteur",
        "content": "Merci !",
        "is_approved": true,
        "created_at": "2026-07-04 13:30:00",
        "replies": []
      }
    ]
  }
]
```

### `POST /api/comments/`
Ajoute un commentaire ou une réponse.

**Pour un commentaire principal:**
```json
{
  "article": 1,
  "author_name": "Visiteur",
  "content": "Super article !"
}
```

**Pour répondre à un commentaire:**
```json
{
  "article": 1,
  "parent": 1,
  "author_name": "Auteur",
  "content": "Merci !"
}
```

### `GET /api/comments/{id}/`
Détail d'un commentaire avec ses réponses.

### `PUT /api/comments/{id}/`
Met à jour un commentaire.

### `PATCH /api/comments/{id}/`
Met à jour partiellement un commentaire.

### `DELETE /api/comments/{id}/`
Supprime un commentaire.

---

## 5. Visiteurs & Statistiques

### `POST /api/visitors/log/`
Enregistre une visite.

**Body:**
```json
{
  "ip_address": "192.168.1.1",
  "user_agent": "Mozilla/5.0...",
  "path": "/articles/mon-article/"
}
```

**Response (201 Created):**
```json
{
  "id": 1,
  "ip_address": "192.168.1.1",
  "user_agent": "Mozilla/5.0...",
  "path": "/articles/mon-article/",
  "visited_at": "2026-07-04 14:00:00"
}
```

### `GET /api/visitors/stats/`
Retourne les statistiques de visites.

**Paramètres optionnels:**
| Paramètre | Type | Description |
|-----------|------|-------------|
| `days` | int | Nombre de jours (défaut: 7) |

**Response:**
```json
{
  "total_visits": 150,
  "unique_visitors": 45
}
```

---

## Résumé des endpoints

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| `GET` | `/api/categories/` | Liste des catégories |
| `POST` | `/api/categories/` | Créer une catégorie |
| `GET` | `/api/categories/{slug}/` | Détail catégorie |
| `PUT` | `/api/categories/{slug}/` | Modifier catégorie |
| `PATCH` | `/api/categories/{slug}/` | Modifier partiellement |
| `DELETE` | `/api/categories/{slug}/` | Supprimer catégorie |
| `GET` | `/api/articles/` | Liste des articles |
| `POST` | `/api/articles/` | Créer un article |
| `GET` | `/api/articles/{slug}/` | Détail article |
| `PUT` | `/api/articles/{slug}/` | Modifier article |
| `PATCH` | `/api/articles/{slug}/` | Modifier partiellement |
| `DELETE` | `/api/articles/{slug}/` | Supprimer article |
| `POST` | `/api/articles/{slug}/increment_view/` | Incrémenter vue |
| `GET` | `/api/articles/popular/` | Articles populaires |
| `GET` | `/api/articles/latest/` | Derniers articles |
| `GET` | `/api/medias/` | Liste des médias |
| `POST` | `/api/medias/` | Upload média |
| `GET` | `/api/medias/{id}/` | Détail média |
| `PUT` | `/api/medias/{id}/` | Modifier média |
| `PATCH` | `/api/medias/{id}/` | Modifier partiellement |
| `DELETE` | `/api/medias/{id}/` | Supprimer média |
| `GET` | `/api/comments/` | Liste commentaires |
| `POST` | `/api/comments/` | Ajouter commentaire |
| `GET` | `/api/comments/{id}/` | Détail commentaire |
| `PUT` | `/api/comments/{id}/` | Modifier commentaire |
| `PATCH` | `/api/comments/{id}/` | Modifier partiellement |
| `DELETE` | `/api/comments/{id}/` | Supprimer commentaire |
| `POST` | `/api/visitors/log/` | Enregistrer visite |
| `GET` | `/api/visitors/stats/` | Statistiques visites |

---

## Configuration requise

### Variables Cloudinary (dans `Blog/settings.py`)
```python
CLOUDINARY_STORAGE = {
    'CLOUD_NAME': 'votre_cloud_name',
    'API_KEY': 'votre_api_key',
    'API_SECRET': 'votre_api_secret',
}
```

### Base de données PostgreSQL (dans `Blog/settings.py`)
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'blog_db',
        'USER': 'postgres',
        'PASSWORD': 'postgres',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Paquets Python requis
```
pip install django djangorestframework cloudinary django-cloudinary-storage psycopg2-binary pillow django-cors-headers django-filter
```

### Commandes après création
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```
