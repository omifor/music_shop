from sqlalchemy.orm import Session
from repositories import users as us_rep
from repositories import wallet as wallet_rep
from fastapi import HTTPException, status
from schemas.users import UserResponse


class UserService:

    def create_user(db: Session, username: str, email: str, password: str) -> UserResponse:
        if us_rep.get_user(db, email):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User already exists")

        user = us_rep.create_user(db, username, email, password)
        wallet_rep.create_wallet(db, user.id)
        db.commit()
        return UserResponse.model_validate(user)
