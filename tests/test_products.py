from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import get_db
from app.main import app
from app.models import Base

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


def setup_function():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def test_create_product():
    response = client.post(
        "/products",
        json={
            "name": "Laptop",
            "description": "Gaming laptop",
            "price": 75000,
            "quantity": 2,
            "in_stock": True,
        },
    )

    assert response.status_code == 201

    data = response.json()
    assert data["id"] == 1
    assert data["name"] == "Laptop"
    assert data["price"] == 75000
    assert data["quantity"] == 2


def test_get_products():
    client.post(
        "/products",
        json={
            "name": "Mouse",
            "price": 500,
            "quantity": 10,
            "in_stock": True,
        },
    )

    response = client.get("/products")

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["name"] == "Mouse"


def test_get_single_product():
    create_response = client.post(
        "/products",
        json={
            "name": "Keyboard",
            "price": 1500,
            "quantity": 5,
            "in_stock": True,
        },
    )

    product_id = create_response.json()["id"]
    response = client.get(f"/products/{product_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Keyboard"


def test_update_product():
    create_response = client.post(
        "/products",
        json={
            "name": "Monitor",
            "price": 12000,
            "quantity": 3,
            "in_stock": True,
        },
    )

    product_id = create_response.json()["id"]

    response = client.patch(
        f"/products/{product_id}",
        json={
            "price": 11000,
            "quantity": 4,
        },
    )

    assert response.status_code == 200
    data = response.json()
    assert data["price"] == 11000
    assert data["quantity"] == 4


def test_delete_product():
    create_response = client.post(
        "/products",
        json={
            "name": "Phone",
            "price": 25000,
            "quantity": 1,
            "in_stock": True,
        },
    )

    product_id = create_response.json()["id"]

    delete_response = client.delete(f"/products/{product_id}")
    assert delete_response.status_code == 204

    get_response = client.get(f"/products/{product_id}")
    assert get_response.status_code == 404


def test_invalid_product_price():
    response = client.post(
        "/products",
        json={
            "name": "Bad Product",
            "price": -10,
            "quantity": 1,
            "in_stock": True,
        },
    )

    assert response.status_code == 422
