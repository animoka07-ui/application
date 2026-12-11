import os
from datetime import datetime, timezone

from fastapi import FastAPI

APP_NAME = "DevOps GitOps Demo"
APP_VERSION = os.getenv("APP_VERSION", "1.1.0")
APP_MESSAGE = os.getenv(
    "APP_MESSAGE",
    "Hello! Application is running successfully."
)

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
        "message": APP_MESSAGE,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "application": APP_NAME,
        "version": APP_VERSION
    }
