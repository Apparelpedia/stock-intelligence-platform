from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    fmp_api_key: str = ""
    frontend_origin: str = "http://localhost:3000"

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()
