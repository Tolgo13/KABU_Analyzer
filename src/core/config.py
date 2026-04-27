import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # App Settings
    APP_NAME: str = "KABU Analyzer API"
    DEBUG: bool = True
    
    # API Settings
    API_V1_STR: str = "/api/v1"
    
    # External API Settings (if any, e.g., for specific data providers)
    # yfinance doesn't need an API key for basic usage, but good to have placeholders
    DATA_PROVIDER_API_KEY: str = os.getenv("DATA_PROVIDER_API_KEY", "")

    class Config:
        env_file = ".env"

settings = Settings()
