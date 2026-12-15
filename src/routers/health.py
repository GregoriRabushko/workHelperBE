import psycopg

from fastapi import APIRouter, HTTPException
from src.db.database import get_connection

router = APIRouter(
    prefix="/health",
    tags=["Health"]
)


@router.get("/db")
def check_database():
    try:
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute("SELECT 1;")
                result = cursor.fetchone()

        return {
            "status": "connected",
            "result": result[0]
        }

    except psycopg.Error:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        )