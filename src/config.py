from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "autonomous-seo-intelligence-agent"
    log_level: str = "INFO"
    ga4_property_id: str = "demo-ga4-property"

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()
