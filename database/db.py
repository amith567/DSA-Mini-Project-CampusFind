
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "campusfind.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT,
                location TEXT NOT NULL,
                date TEXT NOT NULL,
                report_type TEXT NOT NULL,
                status TEXT DEFAULT 'Pending'
            )
        """)


def add_item(item):
    with get_connection() as conn:
        cursor = conn.execute("""
            INSERT INTO items
            (name, category, description, location, date, report_type, status)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            item["name"],
            item["category"],
            item.get("description", ""),
            item["location"],
            item["date"],
            item["report_type"],
            item.get("status", "Pending")
        ))

        return cursor.lastrowid


def get_all_items():
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM items ORDER BY id DESC"
        ).fetchall()

        return [dict(row) for row in rows]


def get_item_by_id(item_id):
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM items WHERE id = ?",
            (item_id,)
        ).fetchone()

        return dict(row) if row else None


def update_item(item_id, item):
    with get_connection() as conn:
        cursor = conn.execute("""
            UPDATE items
            SET name = ?, category = ?, description = ?,
                location = ?, date = ?, report_type = ?
            WHERE id = ?
        """, (
            item["name"],
            item["category"],
            item.get("description", ""),
            item["location"],
            item["date"],
            item["report_type"],
            item_id
        ))

        return cursor.rowcount > 0


def delete_item(item_id):
    with get_connection() as conn:
        cursor = conn.execute(
            "DELETE FROM items WHERE id = ?",
            (item_id,)
        )

        return cursor.rowcount > 0


def update_item_status(item_id, status):
    with get_connection() as conn:
        cursor = conn.execute("""
            UPDATE items SET status = ? WHERE id = ?
        """, (status, item_id))

        return cursor.rowcount > 0

# F6: Restore deleted item
def restore_item(item):

    with get_connection() as conn:

        conn.execute("""
            INSERT INTO items
            (id, name, category, description, location,
             date, report_type, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            item["id"],
            item["name"],
            item["category"],
            item.get("description", ""),
            item["location"],
            item["date"],
            item["report_type"],
            item.get("status", "Pending")
        ))

    return True