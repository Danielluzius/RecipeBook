# RecipeBook

A test-driven recipe book REST API built with Django and Django REST Framework.

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Django](https://img.shields.io/badge/Django-6.0.3-green?logo=django)
![DRF](https://img.shields.io/badge/DRF-3.16.1-red)
![Coverage](https://img.shields.io/badge/Coverage-100%25-brightgreen)
![Tests](https://img.shields.io/badge/Tests-7%20passed-brightgreen)

> [Deutsche Version](README.de.md)

---

## Table of Contents

- [About](#about)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [API Endpoints](#api-endpoints)
- [Running Tests](#running-tests)
- [Project Structure](#project-structure)
- [License](#license)

---

## About

RecipeBook is a REST API backend for a recipe book, developed using the **Test-Driven Development (TDD)** approach. It demonstrates the Red-Green-Refactor cycle using Django REST Framework, token authentication, and full test coverage via pytest.

Key concepts covered:

- TDD with Red → Green → Refactor cycle
- Integration testing with Django's test client
- Token-based authentication with `rest_framework.authtoken`
- `ModelViewSet` for automatic CRUD endpoints
- Happy Path & Unhappy Path test organization
- 100% test coverage with `pytest-cov`

---

## Tech Stack

| Technology            | Version |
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
# Clone the repository
git clone https://github.com/Danielluzius/RecipeBook.git
cd RecipeBook

# Create and activate virtual environment
python -m venv .venv
.venv\Scripts\activate      # Windows
source .venv/bin/activate   # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Open .env and set your SECRET_KEY

# Apply migrations
python manage.py migrate
```

---

## API Endpoints

All endpoints require token authentication (`Authorization: Token <your-token>`).

| Method | Endpoint                | Description              |
| ------ | ----------------------- | ------------------------ |
| `GET`  | `/recipes-list/`        | Retrieve all recipes     |
| `POST` | `/recipes-list/`        | Create a new recipe      |
| `GET`  | `/recipes-detail/<id>/` | Retrieve a single recipe |

**Example payload (POST):**

```json
{
  "title": "Spaghetti Carbonara",
  "description": "Classic Italian pasta dish.",
  "author": 1
}
```

---

## Running Tests

```bash
# Run all tests with coverage report
pytest

# Run tests without coverage
pytest --no-cov

# Using Django's built-in test runner
python manage.py test recipes_app
```

**Current test coverage: 100%**

| Class                      | Test                    | Expected     |
| -------------------------- | ----------------------- | ------------ |
| `RecipeAPITestCaseHappy`   | GET list with token     | 200          |
| `RecipeAPITestCaseHappy`   | POST with token         | 201          |
| `RecipeAPITestCaseHappy`   | GET detail with token   | 200          |
| `RecipeAPITestCaseHappy`   | Model `__str__`         | `"Tiramisu"` |
| `RecipeAPITestCaseUnhappy` | GET list without auth   | 401          |
| `RecipeAPITestCaseUnhappy` | POST without auth       | 401          |
| `RecipeAPITestCaseUnhappy` | GET detail without auth | 401          |

---

## Project Structure

```
RecipeBook/
├── .env                    # Environment variables (not in repo)
├── .env.example            # Template for environment variables
├── .gitignore
├── manage.py
├── pytest.ini              # pytest & coverage configuration
├── requirements.txt
├── core/                   # Django project configuration
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── recipes_app/            # Main application
    ├── models.py           # Recipe model
    ├── serializers.py      # RecipeSerializer
    ├── views.py            # RecipeViewSet (ModelViewSet)
    ├── urls.py             # Router configuration
    └── tests/
        ├── __init__.py
        └── test_api.py     # All integration tests
```

---

## License

This project is licensed under the MIT License.
