from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "To do list"
    API_V1_STR: str = "api/v1"

    DATABASE_URL: str = "postgresql://user:password@localhost/todo_db" # Подставить необходимую БД.

    SECRET_KEY: str = "secret_key"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"


settings = Settings()
