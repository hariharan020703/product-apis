from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Product
from app.schemas import ProductCreate, ProductUpdate


def get_products(
    db: Session,
    min_price: float | None,
    max_price: float | None,
    search: str | None,
    skip: int,
    limit: int,
):
    query = select(Product)

    if min_price is not None:
        query = query.where(Product.price >= min_price)
    if max_price is not None:
        query = query.where(Product.price <= max_price)
    if search:
        query = query.where(Product.name.ilike(f"%{search}%"))

    query = query.order_by(Product.id).offset(skip).limit(limit)
    return db.scalars(query).all()


def get_product(db: Session, product_id: int):
    return db.get(Product, product_id)


def create_product(db: Session, data: ProductCreate):
    product = Product(
        name=data.name,
        description=data.description,
        price=data.price,
        stock=data.stock,
    )
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


def update_product(db: Session, product: Product, data: ProductUpdate):
    product.name = data.name
    product.description = data.description
    product.price = data.price
    product.stock = data.stock
    db.commit()
    db.refresh(product)
    return product


def delete_product(db: Session, product: Product):
    db.delete(product)
    db.commit()
