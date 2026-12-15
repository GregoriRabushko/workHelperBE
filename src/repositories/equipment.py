from psycopg.rows import dict_row
from src.db.database import get_connection

def get_all_equipment():
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute("""
                SELECT * FROM equipment
                ORDER BY id
            """)
            return cur.fetchall()

def get_equipment_by_id(id: int):
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute("""
                SELECT * FROM equipment
                WHERE id = %s
            """, (id,))
            return cur.fetchone()