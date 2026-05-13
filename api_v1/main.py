from fastapi import FastAPI
from model.base import Base
from database import engine
from routers.users import router as user_router
from routers.product import router as product_router
from routers.category import router as category_router
from routers.cart import router as cart_router
from routers.wallet import router as wallet_router
import uvicorn


app = FastAPI()


app.include_router(user_router)
app.include_router(product_router)
app.include_router(category_router)
app.include_router(cart_router)
app.include_router(wallet_router)

Base.metadata.create_all(bind=engine)

if __name__ == '__main__':
    uvicorn.run("api_v1.main:app", host="0.0.0.0", port=8000, reload=True)
