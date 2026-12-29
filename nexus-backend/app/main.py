from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.core.config import settings
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.router import api_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    print(f"{settings.APP_NAME} is starting...")

    yield

    print(f"{settings.APP_NAME} is shutting down...")
app=FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
    description="NEXUS - Workflow Automation Engine",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
        allow_headers=["*"],
        allow_origins=['localhost:5173'],
        allow_methods=["*"],
        allow_credentials=True
)

@app.get("/health")
async def root():
    return {
        "Name":settings.APP_NAME,
        "Description":"NEXUS - Workflow Automation Engine"
    }

app.include_router(
    api_router,
    prefix=settings.API_V1_PREFIX
)