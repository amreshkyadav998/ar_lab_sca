from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.routes import api_router
from app.db.database import engine, Base
import logging

logger = logging.getLogger(__name__)

# Create tables (optional - will fail gracefully if DB is not available)
try:
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables created successfully")
except Exception as e:
    logger.warning(f"Could not create database tables: {e}")
    logger.warning("The app will start, but database operations may fail. Please configure DATABASE_URL correctly.")

app = FastAPI(
    title="Asana Clone API",
    description="High-fidelity Asana API replica",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://frontend:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")


@app.get("/")
async def root():
    return {"message": "Asana Clone API", "version": "1.0.0"}


@app.get("/health")
async def health():
    return {"status": "healthy"}

