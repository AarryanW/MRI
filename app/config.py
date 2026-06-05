import os
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # App Settings
    APP_NAME: str = "MRI Analysis & Report Generation API"
    DEBUG: bool = False
    LOG_LEVEL: str = "INFO"
    
    # Upload Settings
    UPLOAD_DIR: Path = Path("./data/uploads")
    MAX_UPLOAD_SIZE: int = 10 * 1024 * 1024  # 10MB
    ALLOWED_EXTENSIONS: set = {"png", "jpg", "jpeg"}
    
    # Ollama Settings
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    MEDGEMMA_MODEL: str = "medgemma:1.5"
    QWEN_MODEL: str = "qwen2.5"  # Standard default, configurable to qwen3 or custom Qwen models
    
    # Simulation / Demo Mode (Fallback when local Ollama is not running)
    SIMULATION_MODE: bool = False

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()

# Ensure upload directory exists
settings.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
