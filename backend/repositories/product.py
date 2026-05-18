from typing import List, Optional

from sqlalchemy.orm import Session, joinedload
from model.product import Product
from schemas.product import ProductCreate


class ProductRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self) -> List[Product]:
        return self.db.query(Product).options(joinedload(Product.category)).all()

    def get_by_id(self, product_id: int) -> Optional[Product]:
        return self.db.query(Product).options(joinedload(Product.category)).filter(Product.id == product_id).first()

    def get_by_ids(self, product_ids: List[int]) -> List[Product]:
        return self.db.query(Product).options(joinedload(Product.category)).filter(Product.id.in_(product_ids)).all()

    def by_category_id(self, category_id: int) -> List[Product]:
        return self.db.query(Product).options(joinedload(Product.category)).filter(Product.category_id == category_id).all()

    def search(self, query: str) -> List[Product]:
        pattern = f"%{query}%"
        return (
            self.db.query(Product)
            .options(joinedload(Product.category))
            .filter(Product.name.ilike(pattern) | Product.description.ilike(pattern))
            .all()
        )

    def create(self, product: ProductCreate) -> Product:
        new_product = Product(**product.model_dump())
        self.db.add(new_product)
        self.db.commit()
        self.db.refresh(new_product)
        return new_product
