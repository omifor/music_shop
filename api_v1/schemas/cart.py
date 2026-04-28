from pydantic import BaseModel, Field
from typing import Optional

class CartItemBase(BaseModel):
    product_id: int = Field(..., description="ID of the product to be added to the cart")
    quantity: int = Field(..., gt=0, description="Quantity of the product to be added to the cart")
    
    
class CartItemCreate(CartItemBase):
    pass

class CartItemUpdate(BaseModel):
    product_id: int = Field(..., description="ID of the product to be updated in the cart")
    quantity: int = Field(..., gt=0, description="New quantity of the product in the cart")
    
class CartItem(BaseModel):
    product_id: int 
    name: str = Field(..., description="Name of the product in the cart")
    price: float = Field(..., description="Price of the product in the cart")
    quantity: int = Field(..., description="Quantity of the product in the cart")
    subtotal: float = Field(..., description="Subtotal price for the product in the cart")
    
    image_url: Optional[str] = Field(None, description="URL of the product image in the cart")

class CartResponse(BaseModel):
    items: list[CartItemBase] = Field(..., description="List of items in the cart")
    total: float = Field(..., description="Total price of all items in the cart")
    item_count: int = Field(..., description="Total number of items in the cart")
    
