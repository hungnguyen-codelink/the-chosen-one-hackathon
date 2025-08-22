from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    MODEL: str = "gpt-4o-mini"
    OPENAI_API_KEY: str = ""
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()