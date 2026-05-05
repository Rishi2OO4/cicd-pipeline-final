import sqlite3

def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    
    # Create Deployment Table
    c.execute('''
        CREATE TABLE IF NOT EXISTS deployments (
            deployment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            version TEXT NOT NULL,
            status TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            notes TEXT
        )
    ''')
    
    # Insert some dummy data to match the dashboard screenshots
    c.execute("INSERT INTO deployments (version, status, notes) VALUES ('v1.0', 'Success', 'Initial deployment')")
    c.execute("INSERT INTO deployments (version, status, notes) VALUES ('v1.1', 'Failed', 'Build error in testing')")
    c.execute("INSERT INTO deployments (version, status, notes) VALUES ('v1.2', 'Success', 'Hotfix applied')")
    c.execute("INSERT INTO deployments (version, status, notes) VALUES ('v1.3', 'Success', 'Feature update')")
    c.execute("INSERT INTO deployments (version, status, notes) VALUES ('v1.4', 'Success', 'Security patch')")
    
    conn.commit()
    conn.close()
    print("Database initialized successfully.")

if __name__ == '__main__':
    init_db()
