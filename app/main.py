from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from datetime import datetime

# Import routers
from app.services.ingestion import routes as ingestion_routes
from app.services.intelligence import routes as intelligence_routes
from app.services.estimation import routes as estimation_routes
from app.services.voice_agent import routes as voice_routes
from app.utils.model_downloader import ensure_model_files

app = FastAPI(title="Insurance Claims AI Backend")

@app.on_event("startup")
async def startup_event():
    ensure_model_files()

# CORS Configuration
origins = [
    "http://localhost:3000",
    "http://localhost:5173", # Vite default
    "https://claimsight.vercel.app", # Placeholder for Vercel
]

# Add any other origins from env
import os
env_origins = os.getenv("ALLOWED_ORIGINS", "")
if env_origins:
    origins.extend(env_origins.split(","))

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Keep * for dev simplicity as requested, but prepared for prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health Check Route
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "Insurance Claims AI Backend"
    }

# Include Routers
app.include_router(ingestion_routes.router, prefix="/ingest", tags=["Ingestion"])
app.include_router(intelligence_routes.router, prefix="/intelligence", tags=["Intelligence"])
app.include_router(estimation_routes.router, prefix="/estimation", tags=["Estimation"])
app.include_router(voice_routes.router, prefix="/voice", tags=["Voice Agent"])

if __name__ == "__main__":
    # Run on port 6989 as requested
    uvicorn.run("app.main:app", host="0.0.0.0", port=6989, reload=True)
