from pydantic import BaseModel, ConfigDict, Field


class WalletResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    balance: float = Field(..., ge=0)


class WalletDeposit(BaseModel):
    amount: float = Field(..., gt=0, description="Сумма пополнения")


class WalletWithdraw(BaseModel):
    amount: float = Field(..., gt=0, description="Сумма снятия")
