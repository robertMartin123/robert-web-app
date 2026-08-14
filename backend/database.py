from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent.parent
DB_NAME = BASE_DIR / "construction.db" 


def initialize_database():
    """Creates the database and populates it with default prices if it doesn't exist."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Create the services table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS services (
            name TEXT PRIMARY KEY,
            rate REAL NOT NULL
        )
    """)

    # Default price list data
    default_prices = [
        ("flooring", 12.50),
        ("painting", 4.75),
        ("tiling", 15.00),
        ("drywall", 8.50),
        ("electrical", 250.00),
        ("plumbing", 300.00)
    ]

    # Insert data safely (INSERT OR IGNORE avoids duplicates if run twice)
    cursor.executemany("INSERT OR IGNORE INTO services (name, rate) VALUES (?, ?)", default_prices)

    conn.commit()
    conn.close()


def get_price_list_from_db():
    """Fetches all services and rates from the database and returns them as a dictionary."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT name, rate FROM services")
    rows = cursor.fetchall()

    conn.close()

    # Convert database rows into the dictionary format your logic already expects
    return {row[0]: row[1] for row in rows}



def delete_service_from_db(project_type: str):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM services WHERE name = ?",
        (project_type,)
    )

    conn.commit()
    conn.close()





def add_service_to_db(project_type: str, rate: float):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT OR REPLACE INTO services (name, rate) VALUES (?, ?)",
        (project_type, rate)
    )

    conn.commit()
    conn.close()