from sqlalchemy.orm import Session
from repositories import wallet as wallet_rep
from schemas.wallet import WalletResponse
from fastapi import HTTPException, status


class WalletService:
    def __init__(self, db: Session):
        self.db = db

    def get_wallet(self, user_id: int) -> WalletResponse:
        wallet = wallet_rep.get_by_user_id(self.db, user_id)
        if not wallet:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Wallet not found")
        return WalletResponse.model_validate(wallet)

    def deposit(self, user_id: int, amount: float) -> WalletResponse:
        wallet = wallet_rep.get_by_user_id(self.db, user_id)
        if not wallet:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Wallet not found")
        wallet = wallet_rep.deposit(self.db, user_id, amount)
        return WalletResponse.model_validate(wallet)

    def withdraw(self, user_id: int, amount: float) -> WalletResponse:
        wallet = wallet_rep.get_by_user_id(self.db, user_id)
        if not wallet:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Wallet not found")
        if wallet.balance < amount:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Insufficient funds")
        wallet = wallet_rep.withdraw(self.db, user_id, amount)
        return WalletResponse.model_validate(wallet)
