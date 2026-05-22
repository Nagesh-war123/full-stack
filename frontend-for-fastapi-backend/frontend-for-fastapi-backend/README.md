# React Frontend for FastAPI Backend

This frontend connects to the FastAPI backend Product API.

## Backend required

Start your backend first:

```bash
cd backend-learning-fastapi
docker compose up --build
```

Backend docs should open at:

```text
http://127.0.0.1:8000/docs
```

## Important backend CORS setup

Your FastAPI backend must allow requests from React.

In `backend-learning-fastapi/app/main.py`, add this import:

```python
from fastapi.middleware.cors import CORSMiddleware
```

Then after `app = FastAPI(...)`, add:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

Restart backend after editing.

## Run frontend locally

Install dependencies:

```bash
npm install
```

Start frontend:

```bash
npm run dev
```

Open:

```text
http://localhost:3000
```

## Run frontend with Docker

```bash
docker compose -f docker-compose.frontend.yml up --build
```

Open:

```text
http://localhost:3000
```

## What this frontend does

- Shows products from FastAPI
- Creates products
- Updates products
- Deletes products
- Uses Axios to call backend APIs
- Uses React state and forms
