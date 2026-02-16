import sqlite3
import os

def create_database():
    # Define the database name
    db_name = 'smart_crowd.db'
    
    # Check if it already exists to avoid overwriting
    if os.path.exists(db_name):
        print(f"Database '{db_name}' already exists. Skipping creation.")
        return

    # Connect (this creates the file if it doesn't exist)
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    print("Creating tables...")

    # 1. Locations Table (The 'Where')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS locations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            camera_name TEXT NOT NULL,
            location_zone TEXT,
            max_capacity INTEGER NOT NULL
        )
    ''')

    # 2. Crowd Logs Table (The 'What')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS crowd_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            location_id INTEGER,
            count INTEGER,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (location_id) REFERENCES locations(id)
        )
    ''')

    # 3. Alerts Table (The 'Danger')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            location_id INTEGER,
            alert_type TEXT,
            description TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (location_id) REFERENCES locations(id)
        )
    ''')

    # --- SEED DATA (So your team has something to test with) ---
    print("Inserting sample camera locations...")
    cameras = [
        ('Main Entrance', 'Gate A', 100),
        ('Food Court', 'Level 2', 50),
        ('Emergency Exit', 'Rear', 20)
    ]
    cursor.executemany('INSERT INTO locations (camera_name, location_zone, max_capacity) VALUES (?, ?, ?)', cameras)

    conn.commit()
    conn.close()
    print(f"Successfully created '{db_name}' with sample data!")

if __name__ == "__main__":
    create_database()
