from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from schemas.category import CategoryResponse, CategoryListResponse
from service.category import CategoryService

router = APIRouter(prefix="/categories", tags=["categories"])

@router.get("/", response_model=List[CategoryListResponse])
def get_categories(db: Session = Depends(get_db)) -> List[CategoryListResponse]:
    service = CategoryService(db)
    return service.get_categories()

@router.get("/{category_id}", response_model=CategoryResponse)
def get_category(category_id: int, db: Session = Depends(get_db)) -> CategoryResponse:
    service = CategoryService(db)
    return service.get_category(category_id)
