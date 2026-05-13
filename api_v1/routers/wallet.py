from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db, get_current_user
from schemas.wallet import WalletResponse, WalletDeposit, WalletWithdraw
from service.wallet import WalletService
from model.users import Users

router = APIRouter(prefix="/wallet", tags=["wallet"])


@router.get("", response_model=WalletResponse)
def get_wallet(current_user: Users = Depends(get_current_user), db: Session = Depends(get_db)):
    return WalletService(db).get_wallet(current_user.id)


@router.post("/deposit", response_model=WalletResponse)
def deposit(payload: WalletDeposit, current_user: Users = Depends(get_current_user), db: Session = Depends(get_db)):
    return WalletService(db).deposit(current_user.id, payload.amount)


@router.post("/withdraw", response_model=WalletResponse)
def withdraw(payload: WalletWithdraw, current_user: Users = Depends(get_current_user), db: Session = Depends(get_db)):
    return WalletService(db).withdraw(current_user.id, payload.amount)
