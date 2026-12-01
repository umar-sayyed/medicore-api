# MediCore API

A RESTful patient management API built with FastAPI, SQLAlchemy, Pydantic and SQLite. The project provides endpoints for managing patient records and demonstrates backend development, database integration and REST API design.

## Features

- Create, retrieve, update and delete patient records (CRUD).
- Retrieve all patients or an individual patient by ID.
- Partially update patient details using PATCH.
- Validate incoming data using Pydantic.
- Manage patient records using SQLAlchemy and SQLite.
- Return structured API responses and HTTP status codes.
- Explore and test endpoints using interactive Swagger documentation.

## Tech Stack

| Technology | Purpose |
| --- | --- |
| Python | Programming language |
| FastAPI | REST API framework |
| SQLAlchemy | Database ORM |
| Pydantic | Data validation and serialization |
| SQLite | Database |
| Uvicorn | ASGI server |
| Git & GitHub | Version control |

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/medicore-api.git
cd medicore-api
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, activate it with `.venv\Scripts\Activate.ps1` instead.

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

If a requirements file has not been added yet, install the core dependencies:

```bash
pip install fastapi uvicorn sqlalchemy pydantic email-validator
```

### 4. Run the application

```bash
uvicorn api:app --reload
```

This command assumes the FastAPI application is defined as `app` in `api.py`. Adjust the module name if needed.

## API Documentation

Once the server is running, open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- OpenAPI schema: http://127.0.0.1:8000/openapi.json

## API Operations

| HTTP method | Operation |
| --- | --- |
| GET | Retrieve all patients |
| GET | Retrieve a patient by ID |
| POST | Create a patient record |
| PUT | Update a patient record |
| PATCH | Partially update a patient record |
| DELETE | Delete a patient record |

Refer to Swagger UI for the exact endpoint paths, request schemas and response formats implemented in the application.

## Patient Data

The API manages patient details such as names, ages, contact information, gender, height and weight. It uses validation to help maintain consistent records.

## Future Improvements

- User authentication and role-based access control.
- Pagination, filtering and search.
- PostgreSQL integration.
- Automated API tests using pytest.
- Docker containerization and deployment.

## Privacy and Security

This is an educational backend project, not a production-ready medical records system. Use fictional patient data only. Never commit real patient information, database files, API keys or passwords to GitHub.

## Author

Developed as a hands-on project to practice REST API development, database management and backend engineering with Python.
