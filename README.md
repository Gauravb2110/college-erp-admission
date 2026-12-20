# College ERP Admission & Enrollment System

![FastAPI](https://img.shields.io/badge/FastAPI-REST%20API-009688?logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Relational%20Schema-4169E1?logo=postgresql&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-DC2626)
![Pydantic](https://img.shields.io/badge/Pydantic-Schemas-E92063)

Modular **FastAPI + PostgreSQL** backend designed for managing end-to-end academic admissions: student applications, document verification, merit/seat allocation, enrollment ID generation, admin workflows, and payment lifecycle tracking.

---

## System Architecture

![College ERP Architecture](docs/architecture.png)

## API & Database Layout
- **Routers (`backend/app/api/`):** `admission_router.py`, `document_router.py`, `enrollment_router.py`, `payment_integration_router.py`, `admin_router.py`
- **Core (`backend/app/core/`):** `config.py`, `security.py`
- **Database (`backend/app/db/`):** `database.py`, `models.py`
- **Schemas (`backend/app/schemas/`):** `all_schemas.py`
- **SQL (`database/`):** `schema.sql`, `dummy_data.sql`

## Quickstart
```bash
cd backend
pip install -r requirements.txt
# Configure PostgreSQL connection string & load database/schema.sql
uvicorn app.main:app --reload
```
Interactive OpenAPI docs available at `http://127.0.0.1:8000/docs`.
