from schemas.cart import CartItemCreate, CartResponse, CartItemUpdate, CartItem
from typing import Dict
from repositories.product import ProductRepository
from sqlalchemy.orm import Session
from fastapi import HTTPException, status


class CartService:
    def __init__(self, db: Session):
        self.product_repo = ProductRepository(db)
    
    def add_item_to_cart(self, cart_items: Dict[int, int], item_data: CartItemCreate) -> Dict[int, int]:
        product = self.product_repo.get_product_by_id(item_data.product_id)
        if not product:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
        
        if item_data.product_id in cart_items:
            cart_items[item_data.product_id] += item_data.quantity
        else:
            cart_items[item_data.product_id] = item_data.quantity
            
        return cart_items 
    
    def update_cart_item(self, cart_items: Dict[int, int], item_data: CartItemUpdate) -> Dict[int, int]:
        if item_data.product_id not in cart_items:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not in cart")
        
        cart_items[item_data.product_id] = item_data.quantity
        return cart_items
    
    def remove_cart_item( self, cart_items: Dict[int, int], product_id: int) -> Dict[int, int]:
        if product_id not in cart_items:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not in cart")
        
        del cart_items[product_id]
        return cart_items  
    
    def cart_details(self, cart_items: Dict[int, int]) -> CartResponse:
        if not cart_items:
            return CartResponse(items=[], total=0.0, item_count=0)
        
        items = []
        total = 0.0 
        items_count = 0
        
        product_ids = list(cart_items.keys())
        products = self.product_repo.get_products_by_ids(product_ids)
        product_dict = {product.id: product for product in products}
        
        for product_id, quantity in cart_items.items():
            if product_id in product_dict:
                product = product_dict[product_id]
                subtotal = product.price * quantity
                total += subtotal
                
                cart_item = CartItem(
                    product_id=product.id,
                    name=product.name,
                    price=product.price,  
                    quantity=quantity,
                    subtotal=subtotal,
                    image_url=product.image_url)
                
                cart_items.append(cart_item)
                total_price += subtotal
                total_subtotal += subtotal
                
        return CartResponse(items=items, total=total, item_count=items_count)
                
                    
            
