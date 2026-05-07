"""
Database initialization script
Creates sample database with test users for both vulnerable and protected apps
"""

import sqlite3
import os

def init_vulnerable_db():
    """Initialize vulnerable application database"""
    db_path = 'vulnerable_app/sqlinjection.db'
    
    if os.path.exists(db_path):
        os.remove(db_path)
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            is_admin BOOLEAN DEFAULT 0
        )
    ''')
    
    # Insert sample data
    sample_users = [
        ('admin', 'admin@example.com', 'admin123', 1),
        ('john', 'john@example.com', 'john123', 0),
        ('alice', 'alice@example.com', 'alice123', 0),
        ('bob', 'bob@example.com', 'bob123', 0),
        ('security', 'security@example.com', 'secure123', 0),
    ]
    
    cursor.executemany(
        'INSERT INTO users (username, email, password, is_admin) VALUES (?, ?, ?, ?)',
        sample_users
    )
    
    conn.commit()
    conn.close()
    print(f"✓ Vulnerable app database created at {db_path}")

def init_protected_db():
    """Initialize protected application database"""
    db_path = 'protected_app/protected_sqlinjection.db'
    
    if os.path.exists(db_path):
        os.remove(db_path)
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE user (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            is_admin BOOLEAN DEFAULT 0
        )
    ''')
    
    # Insert sample data
    sample_users = [
        ('admin', 'admin@example.com', 'admin123', 1),
        ('john', 'john@example.com', 'john123', 0),
        ('alice', 'alice@example.com', 'alice123', 0),
        ('bob', 'bob@example.com', 'bob123', 0),
        ('security', 'security@example.com', 'secure123', 0),
    ]
    
    cursor.executemany(
        'INSERT INTO user (username, email, password, is_admin) VALUES (?, ?, ?, ?)',
        sample_users
    )
    
    conn.commit()
    conn.close()
    print(f"✓ Protected app database created at {db_path}")

if __name__ == '__main__':
    print("Initializing databases...")
    init_vulnerable_db()
    init_protected_db()
    print("✓ All databases initialized!")
