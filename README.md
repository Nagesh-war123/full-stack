# Backend Learning Project

This is a beginner-friendly backend project using:

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- Pytest
- Docker
- Git

## What this project does

It creates a Product API with these endpoints:

| Method | URL | Purpose |
|---|---|---|
| GET | `/` | Check if API is running |
| POST | `/products` | Create product |
| GET | `/products` | Get all products |
| GET | `/products/{id}` | Get one product |
| PATCH | `/products/{id}` | Update product |
| DELETE | `/products/{id}` | Delete product |

## Run with Docker

```bash
docker compose up --build
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Run tests locally

Create virtual environment:

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run tests:

```bash
pytest
```

## Run locally without Docker

You need PostgreSQL running locally with:

- user: postgres
- password: postgres
- database: backend_db

Then run:

```bash
uvicorn app.main:app --reload
```

## Example POST request body

```json
{
  "name": "Laptop",
  "description": "Gaming laptop",
  "price": 75000,
  "quantity": 2,
  "in_stock": true
}
```

## Important files

```text
app/main.py       FastAPI routes/endpoints
app/database.py   Database connection and session
app/models.py     SQLAlchemy table models
app/schemas.py    Pydantic request/response models
app/crud.py       Database operations
tests/            Pytest test cases
Dockerfile        Builds API Docker image
docker-compose.yml Runs API + PostgreSQL
```
