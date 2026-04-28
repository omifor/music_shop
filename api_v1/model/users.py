from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String
from .base import Base


class Users(Base):
    __tablename__ = "Users"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(21), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(100), nullable=False)

