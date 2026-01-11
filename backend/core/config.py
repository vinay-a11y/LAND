"""Application configuration."""
import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # MongoDB
    MONGO_URL: str = os.getenv('MONGO_URL', 'mongodb://localhost:27017')
    DATABASE_NAME: str = 'real_estate_erp'
    
    # JWT
    SECRET_KEY: str = os.getenv('SECRET_KEY', 'your-secret-key-change-in-production-12345')
    ALGORITHM: str = 'HS256'
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 24 hours
    
    # CORS
    ALLOWED_ORIGINS: list = ['http://localhost:3000', 'http://127.0.0.1:3000']
    
    class Config:
        env_file = '.env'

settings = Settings()
