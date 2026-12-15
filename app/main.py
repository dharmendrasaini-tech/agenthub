from fastapi import FastAPI, HTTPException
import psycopg
from app.config import settings
from app.database import get_connection


app = FastAPI(title=settings.app_name)


# Health endpoint

@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/health/db")
def db_health_check():
    try:
        with get_connection() as conn:
            conn.execute("SELECT 1")

    except psycopg.OperationalError:
        raise HTTPException(status_code=503, detail="Database unavailable")

    return {"status": "ok", "database": "connected"}

