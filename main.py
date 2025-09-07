from fastapi import FastAPI
from fastapi.responses import ORJSONResponse
import uvicorn

from create_main import create_app
from backend.config import settings
from backend.api.api_v1 import router as user_router
from backend.api.api_v1.ToDo.view import router as todo_router

main_app = create_app(True)
main_app.include_router(user_router)
main_app.include_router(todo_router)

if __name__ == "__main__":
    uvicorn.run(
        "main:main_app",
        host=settings.run.host,
        port=settings.run.port,
        reload=True,
        )