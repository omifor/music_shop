from model.category import Category
from schemas.category import CategoryCreate  
from sqlalchemy.orm import Session
from typing import List, Optional


class CategoryRepository:
    def __init__(self, db: Session):
        self.db = db
        
    def get_all(self) -> List[Category]:
        return self.db.query(Category).all()
    
    def get_by_id(self, category_id: int) -> Optional[Category]:
        return self.db.query(Category).filter(Category.id == category_id).first()
    
    def create(self, category: CategoryCreate) -> Category:
        new_category = Category(**category.model_dump())
        self.db.add(new_category)
        self.db.commit()
        self.db.refresh(new_category)
        return new_category
    
    


    
        