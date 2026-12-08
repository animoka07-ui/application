
from fastapi import FastAPI
from datetime import datetime, timezone

APP_NAME = "DevOps GitOps Demo"
APP_VERSION = "1.0.0"

app = FastAPI(
    title=APP_NAME,
    description="Demo application for Kubernetes and Argo CD GitOps project",
    version=APP_VERSION
)


@app.get("/")
async def root():
    return {
        "application": APP_NAME,
        "version": APP_VERSION,
        "message": "Hello! Application is running successfully.",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "application": APP_NAME,
        "version": APP_VERSION
    }