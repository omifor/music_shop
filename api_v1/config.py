from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    debug: bool = True
    cors_origins: list = [
        "http://localhost:5173",
        "http://localhost:3000",
        "http://127.0.0.1.5173",
        "http://127.0.0.1.3000",
    ]
    # host: str ='127.0.0.1',
    # user: str = 'postgres',
    # password: str ='Spaceforfamer510',
    # port: int = 5432,
    # dbname: str = 'app-db'
    
    # database_url: str =  f"postgresql://{user}:{password}@{host}:{port}/{dbname}"
    db_url: str = "sqlite:///./music_shop.db"
    
    class Config:
        env_file = ".env" 
        
        
settings =Settings()