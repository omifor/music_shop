from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field

from schemas.category import CategoryResponse


class ProductBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    name: str = Field(..., max_length=200, min_length=5, description="Product name")
    description: Optional[str] = Field(None, description="Product description")
    price: float = Field(...,gt=0, description="product_price>0")
    category_id: int = Field(..., description="Category ID")
    
class ProductResponse(BaseModel):
    id: int = Field(..., description="Unique product ID")
    name: str
    description: Optional[str]
    price: float
    category_id: int
    image_url: Optional[str]
    created_at: datetime
    category: CategoryResponse = Field(..., description="Product category details")
    
class ProductCreate(ProductBase):
    pass


class ProductListResponse(BaseModel):
    products: list[ProductResponse]
    total: int = Field(..., description="Total number of products")
    