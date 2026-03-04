# RecipeBook

Ein testgetrieben entwickeltes Rezeptbuch-Backend mit Django und dem Django REST Framework.

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Django](https://img.shields.io/badge/Django-6.0.3-green?logo=django)
![DRF](https://img.shields.io/badge/DRF-3.16.1-red)
![Coverage](https://img.shields.io/badge/Coverage-100%25-brightgreen)
![Tests](https://img.shields.io/badge/Tests-7%20passed-brightgreen)

> [English Version](README.md)

---

## Inhaltsverzeichnis

- [Über das Projekt](#über-das-projekt)
- [Technologien](#technologien)
- [Installation](#installation)
- [API-Endpunkte](#api-endpunkte)
- [Tests ausführen](#tests-ausführen)
- [Projektstruktur](#projektstruktur)
- [Lizenz](#lizenz)

---

## Über das Projekt

RecipeBook ist ein REST-API-Backend für ein Rezeptbuch, das mit dem **Test-Driven Development (TDD)**-Ansatz entwickelt wurde. Es demonstriert den Red-Green-Refactor-Zyklus mit Django REST Framework, Token-Authentifizierung und vollständiger Testabdeckung via pytest.

Behandelte Konzepte:

- TDD mit Red → Green → Refactor-Zyklus
- Integrationstests mit Djangos Test-Client
- Token-basierte Authentifizierung mit `rest_framework.authtoken`
- `ModelViewSet` für automatische CRUD-Endpunkte
- Happy Path & Unhappy Path Testorganisation
- 100% Testabdeckung mit `pytest-cov`

---

## Technologien

| Technologie           | Version |
| --------------------- | ------- |
| Python                | 3.13    |
| Django                | 6.0.3   |
| Django REST Framework | 3.16.1  |
| pytest                | 9.0.2   |
| pytest-django         | 4.12.0  |
| pytest-cov            | 7.0.0   |
| python-dotenv         | 1.2.1   |

---

## Installation

```bash
# Repository klonen
git clone https://github.com/Danielluzius/RecipeBook.git
cd RecipeBook

# Virtuelle Umgebung erstellen und aktivieren
python -m venv .venv
.venv\Scripts\activate      # Windows
source .venv/bin/activate   # macOS/Linux

# Abhängigkeiten installieren
pip install -r requirements.txt

# Umgebungsvariablen einrichten
cp .env.example .env
# .env öffnen und SECRET_KEY setzen

# Datenbank migrieren
python manage.py migrate
```

---

## API-Endpunkte

Alle Endpunkte erfordern Token-Authentifizierung (`Authorization: Token <dein-token>`).

| Methode | Endpunkt                | Beschreibung             |
| ------- | ----------------------- | ------------------------ |
| `GET`   | `/recipes-list/`        | Alle Rezepte abrufen     |
| `POST`  | `/recipes-list/`        | Neues Rezept erstellen   |
| `GET`   | `/recipes-detail/<id>/` | Einzelnes Rezept abrufen |

**Beispiel-Payload (POST):**

```json
{
  "title": "Spaghetti Carbonara",
  "description": "Klassisches italienisches Nudelgericht.",
  "author": 1
}
```

---

## Tests ausführen

```bash
# Alle Tests mit Coverage-Report
pytest

# Nur Tests (ohne Coverage)
pytest --no-cov

# Django-nativer Test-Runner
python manage.py test recipes_app
```

**Aktuelle Testabdeckung: 100%**

| Klasse                     | Test                  | Erwartet     |
| -------------------------- | --------------------- | ------------ |
| `RecipeAPITestCaseHappy`   | GET Liste mit Token   | 200          |
| `RecipeAPITestCaseHappy`   | POST mit Token        | 201          |
| `RecipeAPITestCaseHappy`   | GET Detail mit Token  | 200          |
| `RecipeAPITestCaseHappy`   | `__str__` des Modells | `"Tiramisu"` |
| `RecipeAPITestCaseUnhappy` | GET Liste ohne Auth   | 401          |
| `RecipeAPITestCaseUnhappy` | POST ohne Auth        | 401          |
| `RecipeAPITestCaseUnhappy` | GET Detail ohne Auth  | 401          |

---

## Projektstruktur

```
RecipeBook/
├── .env                    # Umgebungsvariablen (nicht im Repo)
├── .env.example            # Vorlage für Umgebungsvariablen
├── .gitignore
├── manage.py
├── pytest.ini              # pytest & Coverage-Konfiguration
├── requirements.txt
├── core/                   # Django-Projektkonfiguration
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── recipes_app/            # Haupt-App
    ├── models.py           # Recipe-Modell
    ├── serializers.py      # RecipeSerializer
    ├── views.py            # RecipeViewSet (ModelViewSet)
    ├── urls.py             # Router-Konfiguration
    └── tests/
        ├── __init__.py
        └── test_api.py     # Alle Integrationstests
```

---

## Lizenz

Dieses Projekt ist unter der MIT-Lizenz lizenziert.
