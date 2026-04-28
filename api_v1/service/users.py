from sqlalchemy.orm import Session
from repositories import users as us_rep
from fastapi import HTTPException
from schemas.users import UserResponse

class UserService:

    def create_user(db: Session, username: str, email: str, password: str) -> UserResponse:
        if us_rep.get_user(db, password, email):
            raise HTTPException(status_code=404)
        
        
        user = us_rep.create_user(db, username, email, password)
        db.commit()
        return UserResponse.model_validate(user)

