from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://blogeduser:password@localhost:5432/blogeddb"
    POSTS_PER_PAGE: int = 4

    class Config:
        env_file = ".env"


settings = Settings()
