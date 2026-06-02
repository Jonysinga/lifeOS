from fastapi import FastAPI

from lifeos_agent.api.routes import chat, health, lifeos


def create_app() -> FastAPI:
    app = FastAPI(title="LifeOS Backend", version="0.1.0")
    app.include_router(health.router)
    app.include_router(lifeos.router, prefix="/lifeos", tags=["lifeos"])
    app.include_router(chat.router, prefix="/chat", tags=["chat"])
    return app

