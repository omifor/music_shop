from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey
from .base import Base


class Wallet(Base):
    __tablename__ = "Wallet"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("Users.id"), nullable=False, unique=True)
    balance: Mapped[float] = mapped_column(nullable=False, default=0.0)

    user = relationship("Users", back_populates="wallet")
