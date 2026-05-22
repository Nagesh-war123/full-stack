from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.database import engine, get_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Creates tables when app starts.
    # For real production projects, use Alembic migrations instead.
    models.Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Backend Learning API",
    description="FastAPI + PostgreSQL + SQLAlchemy example for backend learning",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/")
def root():
    return {
        "message": "Backend API is running",
        "docs": "/docs",
    }


@app.post(
    "/products",
    response_model=schemas.ProductResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_product(
    product: schemas.ProductCreate,
    db: Session = Depends(get_db),
):
    return crud.create_product(db=db, product=product)


@app.get("/products", response_model=list[schemas.ProductResponse])
def read_products(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    return crud.get_products(db=db, skip=skip, limit=limit)


@app.get("/products/{product_id}", response_model=schemas.ProductResponse)
def read_product(
    product_id: int,
    db: Session = Depends(get_db),
):
    db_product = crud.get_product(db=db, product_id=product_id)

    if db_product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )

    return db_product


@app.patch("/products/{product_id}", response_model=schemas.ProductResponse)
def update_product(
    product_id: int,
    product_update: schemas.ProductUpdate,
    db: Session = Depends(get_db),
):
    db_product = crud.update_product(
        db=db,
        product_id=product_id,
        product_update=product_update,
    )

    if db_product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )

    return db_product


@app.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
):
    deleted = crud.delete_product(db=db, product_id=product_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )

    return None
