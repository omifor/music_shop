from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db, get_current_user
from schemas.users import UserCreate, UserResponse
from model.users import Users
from service.users import UserService 

router = APIRouter(prefix="/user")

@router.post("")
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
        return UserService.create_user(db, payload.username, payload.email, payload.password)

@router.get("/me")
def get_current_user(current_user: Users = Depends(get_current_user)):
        return UserResponse.model_validate(current_user)
