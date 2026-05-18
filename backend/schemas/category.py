from pydantic import BaseModel, ConfigDict, Field


class CategoryBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str = Field(..., min_length=5, max_length=100,
        description="Category name")
    slug: str = Field(..., min_length=5, max_length=100,
        description="url-friendly = category name")
    

class CategoryCreate(CategoryBase):
    pass


class CategoryResponse(CategoryBase):
    id: int = Field(..., description="Unique category identifier")