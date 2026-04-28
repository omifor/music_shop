from typing import Dict

from pydantic import BaseModel
from service.cart import CartService
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from schemas.cart import CartItemCreate, CartResponse, CartItemUpdate
from database import get_db


router = APIRouter(prefix="/cart", tags=["Cart"])

class AddItemRequest(BaseModel):
    product_id: int
    quantity: int
    cart: Dict[int, int] = {}
    
class UpdateItemRequest(BaseModel):
    product_id: int
    quantity: int
    cart: Dict[int, int] = {}
    
class RemoveItemRequest(BaseModel):
    cart: Dict[int, int] = {}
    
@router.post("/add", response_model=CartResponse)
def add_item_to_cart(request: AddItemRequest, db: Session = Depends(get_db))    :
    cart_service = CartService(db)
    item = CartItemCreate(product_id=request.product_id, quantity=request.quantity)
    updated_cart = cart_service.add_item_to_cart(request.cart, item)
    return {"cart": updated_cart}

@router.post("", response_model=CartResponse)
def get_cart(cart_data: Dict[int, int], db: Session = Depends(get_db)):
    cart_service = CartService(db)
    return cart_service.cart_details(cart_data)

@router.put("/update", response_model=CartResponse)
def update_cart_item(request: UpdateItemRequest, db: Session = Depends(get_db)):
    cart_service = CartService(db)
    item = CartItemUpdate(product_id=request.product_id, quantity=request.quantity)
    updated_cart = cart_service.update_cart_item(request.cart, item)
    return {"cart": updated_cart}

@router.delete("/remove/{product_id}", response_model=CartResponse)
def remove_cart_item(product_id: int, request: RemoveItemRequest, db: Session = Depends(get_db)):
    cart_service = CartService(db)
    updated_cart = cart_service.remove_cart_item(request.cart, product_id)
    return {"cart": updated_cart}





    

    
    