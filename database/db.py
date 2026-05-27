import sqlite3

conn = sqlite3.connect(
    "emergency.db",
    check_same_thread=False
)

cursor = conn.cursor()

# OLD TABLE DELETE
cursor.execute(
    "DROP TABLE IF EXISTS emergencies"
)

# NEW TABLE CREATE
cursor.execute(
    """
    CREATE TABLE emergencies(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT,
        emergency TEXT,
        location TEXT,
        priority TEXT
    )
    """
)

conn.commit()

print("Database Connected")

def save_emergency(
    name,
    emergency,
    location,
    priority
):

    cursor.execute(
        """
        INSERT INTO emergencies(
            name,
            emergency,
            location,
            priority
        )

        VALUES(?,?,?,?)
        """,

        (
            name,
            emergency,
            location,
            priority
        )
    )

    conn.commit()

    print("Emergency Saved")