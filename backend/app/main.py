"""
WebLens - Universal Web Analytics & Intelligence Platform
Main FastAPI Application Entry Point.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import ALLOWED_ORIGINS
from app.api.routes import router
from app.models.database import Base, engine

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="WebLens API",
    description="Universal Web Analytics & Intelligence Platform — "
                "Submit any public URL and receive deep, multi-layered analytical insights.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(router, prefix="/api")


@app.get("/")
async def root():
    return {
        "name": "WebLens API",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs",
        "description": "Submit any public URL to /api/analyze for comprehensive web analytics.",
    }
