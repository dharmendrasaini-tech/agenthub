from fastapi import APIRouter, HTTPException
from app.database import get_connection
import psycopg

router = APIRouter(prefix="/health", tags=["health"])


# Health endpoint

@router.get("")
def health_check():
    return {"status": "ok"}


@router.get("/db")
def db_health_check():
    try:
        with get_connection() as conn:
            conn.execute("SELECT 1")

    except psycopg.OperationalError:
        raise HTTPException(status_code=503, detail="Database unavailable")

    return {"status": "ok", "database": "connected"}
