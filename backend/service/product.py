from fastapi import HTTPException

from repositories.category import CategoryRepository
from repositories.product import ProductRepository
from sqlalchemy.orm import Session
from schemas.product import ProductListResponse, ProductCreate, ProductResponse


class ProductService:
    def __init__(self ,db: Session):
        self.product_repository = ProductRepository(db)
        self.category_repository = CategoryRepository(db)
    
    def get_all_products(self) -> ProductListResponse:
        products = self.product_repository.get_all()
        product_response = [ProductResponse.model_validate(product.__dict__) for product in products]
        return ProductListResponse(products=product_response, total=len(product_response))
    
    def get_product_by_id(self, product_id: int) -> ProductResponse:
        product = self.product_repository.get_by_id(product_id)
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")
        return ProductResponse.model_validate(product.__dict__)

    def get_product_by_category(self, category_id: int) -> ProductListResponse:
        category = self.category_repository.get_by_id(category_id)
        if not category:
            raise HTTPException(status_code=404, detail="Category not found")
        products = self.product_repository.by_category_id(category_id)
        product_response = [ProductResponse.model_validate(product.__dict__) for product in products]
        return ProductListResponse(products=product_response, total=len(product_response))

    def search_products(self, query: str) -> ProductListResponse:
        products = self.product_repository.search(query)
        product_response = [ProductResponse.model_validate(p.__dict__) for p in products]
        return ProductListResponse(products=product_response, total=len(product_response))

    def create_product(self, product_create: ProductCreate) -> ProductResponse:
        category = self.category_repository.get_by_id(product_create.category_id)
        if not category:
            raise HTTPException(status_code=404, detail="Category not found")  

        new_product = self.product_repository.create(product_create)
        return ProductResponse.model_validate(new_product.__dict__)
    
    