"""
AI Engine - FastAPI application.

This service exposes ai-core skills via HTTP endpoints.

Usage:
    uvicorn app.main:app --reload --port 8000
"""

from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Load environment variables from .env
load_dotenv()

from app.routers import content


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events."""
    print("AI Engine starting up...")
    yield
    print("AI Engine shutting down...")


app = FastAPI(
    title="AI Engine",
    description="HTTP API for ai-core skills (content classification, difficulty evaluation, etc.)",
    version="0.1.0",
    lifespan=lifespan,
)

# CORS middleware for cross-origin requests (e.g., from Node.js crawler)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(content.router, prefix="/content", tags=["Content"])


@app.get("/")
def root():
    """Health check endpoint."""
    return {"status": "ok", "service": "ai-engine"}


@app.get("/health")
def health():
    """Health check endpoint."""
    return {"status": "healthy"}
