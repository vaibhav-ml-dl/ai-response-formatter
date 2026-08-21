"""
---------------------------------------------------------
File : main.py

MathsPaste Backend

FastAPI Entry Point
---------------------------------------------------------
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.formatter import router as formatter_router
from app.api.export import router as export_router

app = FastAPI(
    title="MathsPaste API",
    description="Backend API for AI Response Formatting and Export Engine.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API Routers
app.include_router(formatter_router)
app.include_router(export_router)


@app.get(
    "/",
    tags=["System"],
)
def home():
    """
    Health Check Endpoint.
    """

    return {
        "success": True,
        "message": "MathsPaste Backend Running",
        "version": "1.0.0",
    }