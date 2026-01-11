"""FastAPI main application."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.core.config import settings
from backend.core.database import connect_to_mongo, close_mongo_connection
from backend.api.endpoints import (
    auth_router,
    agreement_router,
    project_router,
    building_router,
    gala_router,
    ownership_router,
    dashboard_router
)

app = FastAPI(
    title="Real Estate ERP API",
    description="Real Estate Land Development ERP for Indian Builders",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Startup and shutdown events
@app.on_event("startup")
async def startup_event():
    connect_to_mongo()
    print("FastAPI server started")

@app.on_event("shutdown")
async def shutdown_event():
    close_mongo_connection()
    print("FastAPI server stopped")

# Health check
@app.get("/")
async def root():
    return {"message": "Real Estate ERP API", "status": "running"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

# Include routers
app.include_router(auth_router, prefix="/api/auth", tags=["Authentication"])
app.include_router(agreement_router, prefix="/api/agreements", tags=["Agreements"])
app.include_router(project_router, prefix="/api/projects", tags=["Projects"])
app.include_router(building_router, prefix="/api/buildings", tags=["Buildings"])
app.include_router(gala_router, prefix="/api/galas", tags=["Galas"])
app.include_router(ownership_router, prefix="/api/ownership", tags=["Ownership"])
app.include_router(dashboard_router, prefix="/api/dashboard", tags=["Dashboard"])
