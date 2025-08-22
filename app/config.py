from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    JWT_SECRET: str
    JWT_ALG: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    API_V1_PREFIX: str = "/api/v1"
    BACKEND_CORS_ORIGINS: str | None = None  # CSV

    class Config:
        env_file = ".env"

settings = Settings()

# helper: lista de origins
def cors_origins() -> list[str]:
    if not settings.BACKEND_CORS_ORIGINS:
        return []
    return [o.strip() for o in settings.BACKEND_CORS_ORIGINS.split(",") if o.strip()]
