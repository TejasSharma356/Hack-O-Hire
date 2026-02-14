import os
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # App Config
    APP_NAME: str = "SOC-AI"
    DEBUG: bool = True
    API_PORT: int = 8000
    
    # Data Paths
    DATA_DIR: str = os.path.join(os.getcwd(), "data")
    LOGS_DIR: str = os.path.join(DATA_DIR, "raw_logs")
    PROCESSED_DIR: str = os.path.join(DATA_DIR, "processed")
    MODELS_DIR: str = os.path.join(DATA_DIR, "models")
    
    # Database
    DB_URL: str = "sqlite:///./data/db/soc_ai.db"
    
    # Integration
    OLLAMA_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama3"

    class Config:
        env_file = ".env"

settings = Settings()
