

# Museum Collection Catalog

The **Museum Collection Catalog** is a web-based application composed of a **Django REST backend API** and a **React frontend client**. It is designed to support museums in organizing, managing, and presenting information about their collections in a structured and consistent manner.

The system enables institutions to catalog artifacts, maintain descriptive metadata, and manage multiple exhibit editions associated with each artifact.

---

## Artifact Concept

Within this system, an **artifact** refers to a formally cataloged object that belongs to a museum’s collection. An artifact may represent a physical, historical, or cultural object such as a painting, sculpture, manuscript, map, textile, piece of jewelry, audio recording, or any other item of cultural significance preserved by the institution.

Each artifact is associated with structured metadata such as:

- title
- category
- accession number
- description

An artifact may also include multiple **editions**. Editions represent different exhibition labels, catalog versions, translations, or interpretative materials prepared for display or publication.

Each **Artifact** can have multiple **Editions**, for example:

- gallery labels
- exhibit versions
- language translations

---

## Artifacts Conceptual Model

```text
artifact
 ├── id (UUID)
 ├── category
 ├── title
 ├── accession_number
 ├── description
 └── editions
      ├── edition_id
      ├── artifact_guid
      ├── version
      ├── language
      └── display_label
````

---

## Features

The Museum Collection Catalog API provides structured access to artifact data with the following capabilities:

* **Paginated listing of artifacts**, returning core fields such as id, category, title, and accession number
* **Sorting support** by title, category, or accession number, in ascending or descending order
* **Flexible filtering** using partial matches on title and accession number
* **Detailed artifact retrieval** by identifier, including full metadata and associated editions
* **Edition retrieval**, allowing access to a specific edition of an artifact by its unique identifier

---

## Backend API Architecture

The backend is implemented as a **Django + Django REST Framework API** using a layered, clean-architecture-inspired structure.

The architectural design emphasizes:

* separation of concerns
* repository abstraction
* service-based application logic
* mapping between XML models, domain entities, and DTOs
* maintainability and testability

### Technology Stack

* Python 3
* Django
* Django REST Framework
* XML parsing with Python standard libraries
* pytest or Django test framework

---

## Backend Structure

```text
backend/
├── config/
│   ├── asgi.py
│   ├── __init__.py
│   ├── settings/
│   │   ├── base.py
│   │   ├── __init__.py
│   │   └── local.py
│   ├── urls.py
│   └── wsgi.py
├── db.sqlite3
├── manage.py
└── myapp/
    ├── admin.py
    ├── apps.py
    ├── __init__.py
    ├── migrations/
    │   └── __init__.py
    ├── Data/
    │   └── artifacts.xml
    ├── domainEntities/
    │   ├── artifact.py
    │   └── __init__.py
    ├── domainInterfaces/
    │   ├── artifact_repository.py
    │   ├── repository.py
    │   └── __init__.py
    ├── xml_models/
    │   ├── artifact_xml.py
    │   ├── artifact_edition_xml.py
    │   ├── artifacts_document_xml.py
    │   └── __init__.py
    ├── artifact_mapper/
    │   ├── artifact_mapper.py
    │   └── __init__.py
    ├── infrastructureRepositories/
    │   ├── xml_artifact_repository.py
    │   └── __init__.py
    ├── queries/
    │   ├── GetArtifactsQuery.py
    │   └── __init__.py
    ├── serializers/
    │   ├── artifact_details_dto.py
    │   ├── artifact_edition_dto.py
    │   ├── artifact_list_item_dto.py
    │   ├── get_artifacts_response_dto.py
    │   ├── artifact_mappings.py
    │   ├── get_artifacts_query_validator.py
    │   └── __init__.py
    ├── services/
    │   ├── artifact_service.py
    │   ├── artifact_service_impl.py
    │   └── __init__.py
    ├── views_DRF/
    │   ├── artifact_viewset.py
    │   └── __init__.py
    ├── urls.py
    ├── repository/
    │   ├── model04_Noun.py
    │   └── __init__.py
    └── tests/
        ├── __init__.py
        ├── IntegrationTests/
        │   ├── __init__.py
        │   └── test_xml_artifact_repository.py
        └── UnitTests/
            └── __init__.py
```

### Notes About the Backend Design

This backend does **not** use Django ORM models as the main source of artifact data.
Instead, artifact data is loaded from:

```text
backend/myapp/Data/artifacts.xml
```

The general data flow is:

```text
XML file
→ XML models
→ mapper
→ domain entities
→ repository
→ service
→ DTOs / response objects
→ DRF view
→ HTTP response
```

This structure keeps the core logic independent from the transport and persistence format.

---

## Frontend Web Application Architecture

The frontend is implemented as a **React-based Single Page Application (SPA)**.

It provides a user interface for:

* browsing artifacts
* viewing artifact details and editions
* searching and sorting catalog entries

### Frontend Structure

```text
frontend/
├── node_modules/
├── public/
│   └── vite.svg
├── src/
│   ├── index.css
│   ├── main.jsx
│   ├── assets/
│   │   └── react.svg
│   ├── app/
│   │   ├── App.jsx
│   │   ├── routes.jsx
│   │   └── layout/
│   │       ├── AppLayout.css
│   │       ├── AppLayout.jsx
│   │       ├── HomeLayout.css
│   │       └── HomeLayout.jsx
│   ├── features/
│   │   ├── ArtifactsPage/
│   │   │   └── ArtifactsPage.jsx
│   │   ├── ArtifactDetailsPage/
│   │   │   └── ArtifactDetailsPage.jsx
│   │   └── pagesAPI/
│   │       └── pages.api.js
│   └── shared/
│       └── components/
│           ├── Artifact/
│           ├── ArtifactCard/
│           ├── SortControls/
│           ├── SearchBar/
│           ├── Button/
│           └── Navbar/
├── eslint.config.js
├── index.html
├── package.json
├── package-lock.json
└── README.md
```

The frontend follows a modular, feature-based structure separating layout components, shared UI elements, and domain-specific features.

---

## How to Run the Backend API

## 1) Clone the Repository

```bash
git clone git@github.com:mnaeimaei/museum-catalog-api.git
```

or

```bash
git clone https://github.com/mnaeimaei/museum-catalog-api.git
```

---

## 2) Create and Activate a Virtual Environment

On Linux/macOS:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
```

On Windows:

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
```

---

## 3) Install Backend Dependencies

```bash
pip install -r requirements.txt
```

If you do not yet have a `requirements.txt`, install the main dependencies manually, for example:

```bash
pip install django djangorestframework django-filter django-cors-headers
```



---

## 5) Run Database Migrations

```bash
python manage.py migrate
```

---

## 6) Run the Django Development Server

```bash
python manage.py runserver
```

Then open:

```text
http://127.0.0.1:8000/api/artifacts
```

---

## 7) Run the Tests

Using Django test runner:

```bash
python manage.py test
```

Or, if you use pytest:

```bash
pytest
```

---

## API Usage Examples

## A. List Artifacts

```text
http://127.0.0.1:8000/api/artifacts
http://127.0.0.1:8000/api/artifacts?page=1
http://127.0.0.1:8000/api/artifacts?page=2&page_size=2
```

---

## B. Sorting

```text
http://127.0.0.1:8000/api/artifacts?sort=title
http://127.0.0.1:8000/api/artifacts?sort=title&direction=desc
http://127.0.0.1:8000/api/artifacts?sort=category
http://127.0.0.1:8000/api/artifacts?sort=category&direction=desc
http://127.0.0.1:8000/api/artifacts?sort=accession_number
http://127.0.0.1:8000/api/artifacts?sort=accession_number&direction=desc
```

---

## C. Searching / Filtering

```text
http://127.0.0.1:8000/api/artifacts?title=fjord
http://127.0.0.1:8000/api/artifacts?accession_number=ACC-2026
http://127.0.0.1:8000/api/artifacts?title=fjord&accession_number=0001
```

---

## D. Artifact Details

```text
http://127.0.0.1:8000/api/artifacts/{artifactId}
```

Example:

```text
http://127.0.0.1:8000/api/artifacts/1b0f6b9d-9f2e-4b1e-8f7e-7a7e4d7f0b6a
```

---

## E. Get Specific Edition

```text
http://127.0.0.1:8000/api/artifacts/{artifactId}/editions/{editionId}
```

Example:

```text
http://127.0.0.1:8000/api/artifacts/1b0f6b9d-9f2e-4b1e-8f7e-7a7e4d7f0b6a/editions/c2a0c4a1-56b7-4b1c-8c0e-7a5e9d2ef1a4
```

---

## How to Run the Frontend Web Application

The frontend application can run only if the backend API is running.

After making sure that the backend application is running, open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Then open the React application in your browser:

```text
http://localhost:5173/
```


