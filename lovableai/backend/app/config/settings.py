"""
Application Settings
"""
from pydantic_settings import BaseSettings
from typing import List
import os


class Settings(BaseSettings):
    # Application
    APP_NAME: str = "LovableAI"
    APP_ENV: str = "development"
    DEBUG: bool = True
    SECRET_KEY: str
    API_VERSION: str = "v1"

    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # Database
    DATABASE_URL: str
    DATABASE_POOL_SIZE: int = 20
    DATABASE_MAX_OVERFLOW: int = 10

    # Redis
    REDIS_URL: str

    # Celery
    CELERY_BROKER_URL: str
    CELERY_RESULT_BACKEND: str

    # JWT
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440
    REFRESH_TOKEN_EXPIRE_DAYS: int = 30

    # Email
    SENDGRID_API_KEY: str = ""
    FROM_EMAIL: str = "noreply@lovableai.com"
    FRONTEND_URL: str = "http://localhost:3000"

    # Stripe
    STRIPE_API_KEY: str = ""
    STRIPE_WEBHOOK_SECRET: str = ""
    STRIPE_PRICE_BASIC: str = ""
    STRIPE_PRICE_PRO: str = ""

    # AWS S3
    AWS_ACCESS_KEY_ID: str = ""
    AWS_SECRET_ACCESS_KEY: str = ""
    AWS_S3_BUCKET: str = ""
    AWS_REGION: str = "us-east-1"

    # External APIs
    ZILLOW_API_KEY: str = ""
    GOOGLE_MAPS_API_KEY: str = ""
    MAPBOX_API_KEY: str = ""

    # Scraping
    SCRAPING_USER_AGENT: str = "LovableAI Property Aggregator"
    SCRAPING_REQUEST_DELAY: int = 2
    SCRAPING_CONCURRENT_REQUESTS: int = 3
    SCRAPING_RETRY_ATTEMPTS: int = 3

    # Rate Limiting
    RATE_LIMIT_FREE_TIER: int = 100
    RATE_LIMIT_BASIC_TIER: int = 500
    RATE_LIMIT_PRO_TIER: int = 1000

    # Monitoring
    SENTRY_DSN: str = ""

    # CORS
    @property
    def CORS_ORIGINS(self) -> List[str]:
        if self.APP_ENV == "production":
            return ["https://lovableai.com", "https://www.lovableai.com"]
        return ["http://localhost:3000", "http://localhost:8000"]

    class Config:
        env_file = ".env"
        case_sensitive = True


# Create settings instance
settings = Settings()
