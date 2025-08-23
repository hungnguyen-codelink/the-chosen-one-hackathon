import uvicorn
from fastapi import FastAPI

from src.api.chat import router
from src.core.settings import settings

app = FastAPI()

app.include_router(router)

if __name__ == "__main__":
    uvicorn.run("src.main:app", host=settings.API_HOST, port=settings.API_PORT, reload=True)


