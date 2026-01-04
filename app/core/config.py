from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()


class Settings(BaseModel):
    app_name: str = "AI Text Summarizer"
    environment: str = os.getenv("ENV", "local")
    openai_api_key: str | None = os.getenv("OPENAI_API_KEY")


settings = Settings()
