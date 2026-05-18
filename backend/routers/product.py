from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from database import get_db
from schemas.product import ProductResponse, ProductListResponse
from service.product import ProductService

router = APIRouter(prefix="/products", tags=["products"])

@router.get("/", response_model=ProductListResponse, status_code=status.HTTP_200_OK)
def get_products(db: Session = Depends(get_db)):
    service = ProductService(db)
    return service.get_all_products()

# static routes must come before /{product_id} to avoid shadowing
@router.get("/search", response_model=ProductListResponse, status_code=status.HTTP_200_OK)
def search_products(q: str = Query(..., min_length=1), db: Session = Depends(get_db)):
    service = ProductService(db)
    return service.search_products(q)

@router.get("/category/{category_id}", response_model=ProductListResponse, status_code=status.HTTP_200_OK)
def get_products_by_category(category_id: int, db: Session = Depends(get_db)):
    service = ProductService(db)
    return service.get_product_by_category(category_id)

@router.get("/{product_id}", response_model=ProductResponse, status_code=status.HTTP_200_OK)
def get_product(product_id: int, db: Session = Depends(get_db)):
    service = ProductService(db)
    return service.get_product_by_id(product_id)
