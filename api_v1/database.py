from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from model.users import Users
from config import settings
from sqlalchemy.orm import Session
from repositories import users as us_rep

engine = create_engine(settings.db_url)
Sessionlocal = sessionmaker(bind=engine)


def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()
        
security = HTTPBearer()

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db )) -> Users:
    token = credentials.credentials
  
    user = us_rep.get_user(db, token)
    
    if not user:
        raise HTTPException(status_code=404)
    
    return user