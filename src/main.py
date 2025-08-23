import uvicorn
import os
from fastapi import FastAPI

from src.api.chat import router
from src.core.settings import settings

os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_API_KEY"] = settings.LANGSMITH_API_KEY
os.environ["LANGSMITH_PROJECT_NAME"] = settings.LANGSMITH_PROJECT

app = FastAPI()

app.include_router(router)


if __name__ == "__main__":
    uvicorn.run("src.main:app", host=settings.API_HOST, port=settings.API_PORT, reload=True)


