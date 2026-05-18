import os
from pydantic_settings import BaseSettings

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class Settings(BaseSettings):
    debug: bool = True
    cors_origins: list = [
        "http://localhost:5173",
        "http://localhost:3000",
        "http://127.0.0.1.5173",
        "http://127.0.0.1.3000",
    ]
    db_url: str = f"sqlite:///{os.path.join(BASE_DIR, 'music_shop.db')}"

    class Config:
        env_file = ".env"


settings = Settings()
