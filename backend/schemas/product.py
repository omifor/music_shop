from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field

from schemas.category import CategoryResponse


class ProductBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name: str = Field(..., max_length=200, min_length=5)
    description: Optional[str] = None
    price: float = Field(..., gt=0)
    category_id: int


class ProductResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: Optional[str] = None
    price: float
    category_id: int
    image_url: Optional[str] = None
    created_at: datetime
    category: CategoryResponse


class ProductCreate(ProductBase):
    pass


class ProductListResponse(BaseModel):
    products: list[ProductResponse]
    total: int
