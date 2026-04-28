from sqlalchemy.orm import Session

from model.users import Users

def get_user(db: Session, email: str) -> Users | None:
    return db.query(Users).filter((Users.email == email)).scalar()
    

def create_user(db: Session, username: str, email: str, password: str) -> Users:
    user = Users(username=username, email=email, password=password)
    db.add(user)
    db.flush()
    return user