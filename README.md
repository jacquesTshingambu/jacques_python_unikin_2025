# 🌍 API de Gestion de Pays

API REST simple pour gérer une base de données de pays avec Flask et SQLite.

## 📋 Description

Cette application permet de créer, lister et supprimer des pays dans une base de données SQLite. Chaque pays possède un identifiant unique, un code pays (ex: FR, US, CA) et un nom.

## 🚀 Technologies utilisées

- **Flask** : Framework web Python
- **Flask-SQLAlchemy** : ORM pour la gestion de la base de données
- **SQLite** : Base de données légère

## 📦 Installation

1. Cloner le projet ou télécharger les fichiers

2. Installer les dépendances :
```bash
pip install flask flask-sqlalchemy
```

## ▶️ Lancement

Exécuter l'application :
```bash
python app.py
```

L'API sera accessible sur `http://localhost:5000`

## 📡 Endpoints disponibles

### 1. Ajouter un pays
**POST** `/countries`

**Body (JSON)** :
```json
{
  "code": "FR",
  "name": "France"
}
```

**Réponse (201)** :
```json
{
  "id": 1,
  "code": "FR",
  "name": "France"
}
```

**Erreurs possibles** :
- `400` : Nom ou code manquant
- `400` : Code de pays déjà existant

---

### 2. Lister tous les pays
**GET** `/countries`

**Réponse (200)** :
```json
[
  {
    "id": 1,
    "code": "FR",
    "name": "France"
  },
  {
    "id": 2,
    "code": "US",
    "name": "États-Unis"
  }
]
```

---

### 3. Supprimer un pays
**DELETE** `/countries/<id>`

**Exemple** : `DELETE /countries/1`

**Réponse (200)** :
```json
{
  "message": "Pays supprimé avec succès"
}
```

**Erreur possible** :
- `404` : Pays non trouvé

## 🗄️ Structure de la base de données

### Table `country`
| Colonne | Type    | Description                          |
|---------|---------|--------------------------------------|
| id      | Integer | Identifiant unique (clé primaire)    |
| code    | String  | Code pays (3 caractères max, unique) |
| name    | String  | Nom du pays                          |

## 📝 Exemples d'utilisation

### Avec cURL

**Ajouter un pays** :
```bash
curl -X POST http://localhost:5000/countries \
  -H "Content-Type: application/json" \
  -d '{"code": "FR", "name": "France"}'
```

**Lister les pays** :
```bash
curl http://localhost:5000/countries
```

**Supprimer un pays** :
```bash
curl -X DELETE http://localhost:5000/countries/1
```

### Avec Python (requests)

```python
import requests

# Ajouter un pays
response = requests.post('http://localhost:5000/countries', 
    json={'code': 'FR', 'name': 'France'})
print(response.json())

# Lister les pays
response = requests.get('http://localhost:5000/countries')
print(response.json())

# Supprimer un pays
response = requests.delete('http://localhost:5000/countries/1')
print(response.json())
```

## 🔧 Configuration

La base de données SQLite est créée automatiquement au premier lancement dans le fichier `countries.db`.

Pour réinitialiser la base de données, supprimez simplement le fichier `countries.db` et relancez l'application.

## ⚠️ Notes importantes

- Le code pays doit être unique (pas de doublons)
- Le code pays est limité à 3 caractères maximum
- L'application fonctionne en mode debug (à désactiver en production)
- Port par défaut : 5000

## 📄 Licence

Projet libre d'utilisation.
