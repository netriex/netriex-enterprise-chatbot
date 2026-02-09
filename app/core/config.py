import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    LLM_API_KEY = os.getenv("LLM_API_KEY")
    LLM_MODEL = os.getenv("LLM_MODEL")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "change_this_secret")
    JWT_ALGORITHM = "HS256"
    JWT_EXPIRY_MINUTES = 60

    APP_ENV = os.getenv("APP_ENV", "development")


settings = Settings()
