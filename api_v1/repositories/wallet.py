from sqlalchemy.orm import Session
from model.wallet import Wallet


def create_wallet(db: Session, user_id: int) -> Wallet:
    wallet = Wallet(user_id=user_id, balance=0.0)
    db.add(wallet)
    db.flush()
    return wallet


def get_by_user_id(db: Session, user_id: int) -> Wallet | None:
    return db.query(Wallet).filter(Wallet.user_id == user_id).scalar()


def deposit(db: Session, user_id: int, amount: float) -> Wallet:
    wallet = get_by_user_id(db, user_id)
    wallet.balance += amount
    db.commit()
    db.refresh(wallet)
    return wallet


def withdraw(db: Session, user_id: int, amount: float) -> Wallet:
    wallet = get_by_user_id(db, user_id)
    wallet.balance -= amount
    db.commit()
    db.refresh(wallet)
    return wallet
