
import os
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError


# Application configuration
app = FastAPI(title="Developer Pulse")

BASE_DIR = Path(__file__).resolve().parent
PUBLIC_DIR = BASE_DIR / "public"

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://postgres:postgres@localhost:5432/developer_pulse"
)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)


# Request model
class FactCreate(BaseModel):
    fact: str = Field(min_length=5, max_length=500)


# Create database table automatically
@app.on_event("startup")
def create_tables():
    with engine.begin() as connection:
        connection.execute(text("""
            CREATE TABLE IF NOT EXISTS developer_facts (
                id SERIAL PRIMARY KEY,
                fact TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """))


# Serve frontend files
app.mount(
    "/public",
    StaticFiles(directory=PUBLIC_DIR),
    name="public"
)


# Homepage
@app.get("/", include_in_schema=False)
def home():
    return FileResponse(PUBLIC_DIR / "index.html")


# API 1: Check API and database status
@app.get("/api/status")
def get_status():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "online",
            "database": "connected",
            "application": "Developer Pulse"
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        )


# API 2: Get all developer facts
@app.get("/api/facts")
def get_facts():
    try:
        with engine.connect() as connection:
            result = connection.execute(text("""
                SELECT id, fact, created_at
                FROM developer_facts
                ORDER BY id DESC
            """))

            facts = [
                {
                    "id": row.id,
                    "fact": row.fact,
                    "created_at": row.created_at.isoformat()
                }
                for row in result
            ]

        return {
            "total": len(facts),
            "facts": facts
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Could not retrieve facts"
        )


# API 3: Create a new developer fact
@app.post("/api/facts", status_code=201)
def create_fact(data: FactCreate):
    try:
        with engine.begin() as connection:
            result = connection.execute(
                text("""
                    INSERT INTO developer_facts (fact)
                    VALUES (:fact)
                    RETURNING id, fact, created_at
                """),
                {"fact": data.fact}
            )

            row = result.fetchone()

        return {
            "message": "Developer fact created successfully",
            "fact": {
                "id": row.id,
                "fact": row.fact,
                "created_at": row.created_at.isoformat()
            }
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Could not create fact"
        )
