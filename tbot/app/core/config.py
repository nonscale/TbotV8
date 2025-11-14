import os

class Settings:
    PROJECT_NAME: str = "TBot"
    PROJECT_VERSION: str = "1.0.0"

    DATABASE_URL = "sqlite:///./test.db"

settings = Settings()
