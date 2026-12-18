from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables and `.env`."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Application
    app_name: str = "Mini Payment Platform"
    app_env: Literal["development", "staging", "production", "test"] = "development"
    debug: bool = False
    api_v1_prefix: str = "/api/v1"
    cors_origins: list[str] = Field(
        default_factory=lambda: ["http://localhost:5173", "http://127.0.0.1:5173"]
    )

    # Database (SQLAlchemy 2.0 Async + asyncpg)
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/payment_platform"
    db_echo: bool = False
    db_pool_size: int = 10
    db_max_overflow: int = 20

    # Redis (Distributed Lock, Pub/Sub, ARQ)
    redis_url: str = "redis://localhost:6379/0"
    redis_lock_ttl_seconds: int = 10
    redis_lock_wait_timeout_seconds: float = 5.0

    # JWT Authentication
    jwt_secret_key: str = "dev-super-secret-change-in-production"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 15
    refresh_token_expire_days: int = 7

    # Payments & Webhooks
    payment_order_ttl_minutes: int = 15
    webhook_timeout_seconds: float = 5.0
    webhook_max_retries: int = 5


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance."""
    return Settings()


settings = get_settings()
