from fastapi import FastAPI, HTTPException
from app.config import settings
from app.database import get_connection
import psycopg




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



        


            

    




