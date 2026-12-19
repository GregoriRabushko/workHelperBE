from psycopg.rows import dict_row
from src.db.database import get_connection
from psycopg import sql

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

def create_equipment(data: dict):
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cursor:
            cursor.execute("""
                INSERT INTO equipment (
                    inventory_number,
                    name,
                    manufacturer,
                    model,
                    serial_number,
                    manufacture_year,
                    is_active
                )
                VALUES (
                    %(inventory_number)s,
                    %(name)s,
                    %(manufacturer)s,
                    %(model)s,
                    %(serial_number)s,
                    %(manufacture_year)s,
                    %(is_active)s
                )
                ON CONFLICT (inventory_number)
                DO NOTHING
                RETURNING *;
            """, data)

            return cursor.fetchone()

def update_equipment(equipment_id: int, data: dict):
    columns = sql.SQL(", ").join(
        sql.SQL("{} = %s").format(
            sql.Identifier(key)
        )
        for key in data
    )

    query = sql.SQL("""
        UPDATE equipment
        SET {}
        WHERE id = %s
        RETURNING *;
    """).format(columns)

    values = list(data.values())
    values.append(equipment_id)

    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cursor:
            cursor.execute(query, values)

            return cursor.fetchone()

def delete_equipment(equipment_id: int):
    query = sql.SQL("""
        DELETE FROM equipment
        WHERE id = %s
        RETURNING *;
    """)

    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cursor:
            cursor.execute(query, (equipment_id,))

            return cursor.fetchone()