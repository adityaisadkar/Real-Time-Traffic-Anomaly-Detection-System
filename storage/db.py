import sqlite3

conn = sqlite3.connect("traffic.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS traffic (
    signal_id TEXT,
    vehicle_count INTEGER,
    avg_speed INTEGER,
    congestion TEXT,
    status TEXT,
    timestamp REAL
)
""")

def insert_data(data, congestion, status="HEALTHY"):
    cursor.execute("""
    INSERT INTO traffic VALUES (?, ?, ?, ?, ?, ?)
    """, (
        data["signal_id"],
        data["vehicle_count"],
        data["avg_speed"],
        congestion,
        status,
        data["timestamp"]
    ))
    conn.commit()
