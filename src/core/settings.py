from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    MODEL: str = "gpt-4o-mini"
    OPENAI_API_KEY: str = ""
    
    LANGSMITH_ENDPOINT: str = "https://api.smith.langchain.com"
    LANGSMITH_TRACING: bool = True
    LANGSMITH_API_KEY: str = ""
    LANGSMITH_PROJECT: str = "the-chosen-one-hackathon"
    
    API_PORT: int = 8000
    API_HOST: str = "0.0.0.0"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
