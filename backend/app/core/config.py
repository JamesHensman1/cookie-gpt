from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    # App
    APP_NAME: str = "CookieGPT"
    DEBUG: bool = False

    # Database
    DATABASE_URL: str = "postgresql://cookiegpt:cookiegpt@localhost:5432/cookiegpt"

    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days

    # CORS
    ALLOWED_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:3500"]

    # OpenAI
    OPENAI_API_KEY: str = ""
    OPENAI_MODEL: str = "gpt-4-turbo-preview"

    # Optional: Other AI providers (for future use)
    ANTHROPIC_API_KEY: str = ""
    OLLAMA_ENDPOINT: str = "http://localhost:11434"

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
