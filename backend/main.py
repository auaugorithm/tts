"""
F5-TTS Portuguese Text-to-Speech API
Main FastAPI application
"""

import os
from pathlib import Path
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv

from api.routes import tts_xtts as tts  # Using XTTS-v2 instead of F5-TTS

# Load environment variables
load_dotenv()

# Configuration
APP_NAME = os.getenv("APP_NAME", "XTTS-v2-Portuguese")
APP_VERSION = os.getenv("APP_VERSION", "2.0.0")
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
CORS_ORIGINS = os.getenv("CORS_ORIGINS", '["http://localhost:3000"]')
API_PREFIX = os.getenv("API_PREFIX", "/api")

# Create necessary directories
Path("./temp").mkdir(exist_ok=True)
Path("./generated_audio").mkdir(exist_ok=True)
Path("./data/reference_voices").mkdir(parents=True, exist_ok=True)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Manage application lifecycle
    """
    # Startup
    print(f"Starting {APP_NAME} v{APP_VERSION}")
    # TODO: Initialize TTS model here
    # TODO: Start background cleanup tasks

    yield

    # Shutdown
    print("Shutting down application...")
    # TODO: Cleanup temporary files
    # TODO: Close model resources


# Create FastAPI application
app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="Brazilian Portuguese Text-to-Speech API using Coqui XTTS-v2 model",
    lifespan=lifespan,
    debug=DEBUG
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=eval(CORS_ORIGINS),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files for audio downloads
app.mount("/audio", StaticFiles(directory="generated_audio"), name="audio")

# Include routers
app.include_router(tts.router, prefix=f"{API_PREFIX}/tts", tags=["TTS"])


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": APP_NAME,
        "version": APP_VERSION,
        "status": "running",
        "endpoints": {
            "api": API_PREFIX,
            "docs": "/docs",
            "redoc": "/redoc"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    # TODO: Add actual health checks (model loaded, disk space, etc.)
    return {
        "status": "healthy",
        "model_loaded": False,  # TODO: Check actual model status
        "temp_dir_exists": Path("./temp").exists(),
        "storage_available": True
    }


if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("PORT", 8000))
    host = os.getenv("HOST", "0.0.0.0")

    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=DEBUG,
        log_level="debug" if DEBUG else "info"
    )