"""
Main FastAPI application for Agricultural Income Optimization System
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.api.v1 import api_router
from app.core.config import settings
import os
from pathlib import Path

app = FastAPI(
    title="Agricultural Income Optimization System",
    description="API for crop recommendation and income optimization",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API router
app.include_router(api_router, prefix="/api/v1")

# Keep the browser app on the same local server as its API.
web_app = Path(__file__).resolve().parents[2] / "web_app"
if web_app.is_dir():
    app.mount("/app", StaticFiles(directory=web_app, html=True), name="web_app")

# Serve static files for uploads
if os.path.exists("uploads"):
    app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")


@app.get("/")
async def root():
    return {
        "message": "Agricultural Income Optimization System API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


