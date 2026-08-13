import sqlite3
import os

def init_db():
    print("Attempting to connect to SQLite to create database and tables...")
    
    # Connect to SQLite (creates database.db if it doesn't exist)
    db_path = 'database.db'
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Read SQL file
    print("Connecting to database and executing schema...")
    with open('database_setup.sql', 'r') as f:
        sql_script = f.read()
        
    # Execute SQL script
    cursor.executescript(sql_script)
    conn.commit()
    
    # Seed sample events if they don't exist
    print("Seeding sample events...")
    sample_events = [
        ("ZEPHYR 2025", "The ultimate tech fest featuring coding competitions, hackathons, and innovation showcases. Join us for 3 days of tech excellence!", "/images/Picture2.png", "2025-03-15"),
        ("SOJOURN", "Annual cultural extravaganza with music, dance, and theatrical performances. Experience the magic of art and culture!", "/images/Picture3.jpg", "2025-04-20"),
        ("TSPARK", "Inter-college sports championship featuring cricket, football, basketball, and more. Show your athletic prowess!", "/images/Picture1.jpg", "2025-05-10")
    ]
    
    for event in sample_events:
        try:
            cursor.execute(
                "INSERT INTO events (name, description, image_url, event_date) VALUES (?, ?, ?, ?)",
                event
            )
        except sqlite3.IntegrityError:
            pass  # Event already exists
    
    conn.commit()
    cursor.close()
    conn.close()
    print("Database initialization complete!")

if __name__ == "__main__":
    init_db()
