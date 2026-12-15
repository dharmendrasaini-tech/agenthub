import psycopg
from app.config import settings

def get_connection() -> psycopg.Connection:
    connection = psycopg.connect(settings.database_url)
    return connection

