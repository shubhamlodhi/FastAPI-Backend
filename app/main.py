# Import FastAPI framework
from fastapi import FastAPI

# Import our API routes (v1 endpoints)
from app.api import api_router
 


# Import global settings (from config.py)
from app.core.config import settings

# Create a FastAPI application instance
app = FastAPI(
    title=settings.app_name,   # Name shown in docs
    debug=settings.debug,      # Debug mode on/off (from .env)
    version="1.0.0"            # API version
)

# Include the v1 routes under /api/v1/*
app.include_router(api_router, prefix="/api/v1")

# Define a root endpoint at /
@app.get("/")
def root():
    # Return a welcome message
    return {"message": f"Welcome to {settings.app_name} 🚀"}
