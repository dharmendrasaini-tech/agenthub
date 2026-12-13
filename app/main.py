from fastapi import FastAPI
from app.config import settings


app = FastAPI(title=settings.app_name)


# Health endpoint

@app.get("/health")
def health_check():
    return {"status": "ok"}

