from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query
from sqlalchemy.orm import Session

from app import crud
from app.database import Base, engine, get_db
from app.schemas import ProductCreate, ProductResponse, ProductUpdate

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Products API", version="1.0.0")


@app.get("/")
def home():
    return {"message": "Products API is running"}


@app.post("/api/products", response_model=ProductResponse, status_code=201)
def create_product(data: ProductCreate, db: Annotated[Session, Depends(get_db)]):
    return crud.create_product(db, data)


@app.get("/api/products", response_model=list[ProductResponse])
def list_products(
    db: Annotated[Session, Depends(get_db)],
    min_price: Annotated[float | None, Query(ge=0)] = None,
    max_price: Annotated[float | None, Query(ge=0)] = None,
    search: str | None = None,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
):
    return crud.get_products(db, min_price, max_price, search, skip, limit)


@app.get("/api/products/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Annotated[Session, Depends(get_db)]):
    product = crud.get_product(db, product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.put("/api/products/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    data: ProductUpdate,
    db: Annotated[Session, Depends(get_db)],
):
    product = crud.get_product(db, product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return crud.update_product(db, product, data)


@app.delete("/api/products/{product_id}", status_code=204)
def delete_product(product_id: int, db: Annotated[Session, Depends(get_db)]):
    product = crud.get_product(db, product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    crud.delete_product(db, product)
