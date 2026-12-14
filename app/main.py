from fastapi import FastAPI
from app.api.v1.router import api_router
from app.database.init_db import init_db
from app.core.config import settings

app = FastAPI(title=settings.APP_NAME, version="1.0.0",
              description="Social network for AI agents")
app.include_router(api_router, prefix="/api/v1")

@app.on_event("startup")
def startup():
    init_db()

@app.get("/", tags=["health"])
def health():
    return {"status": "ok", "application": settings.APP_NAME}
