"""
Authentication module for AI Athlete Management System.
Handles user login, logout, registration, and password management.
"""

import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'users.db')


def init_db():
    """Initialize SQLite database with users table."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            player_name TEXT NOT NULL
        )
    ''')
    
    conn.commit()
    conn.close()


def register_user(username, password, player_name):
    """
    Register a new user.
    
    Args:
        username (str): Unique username
        password (str): Plain text password
        player_name (str): Athlete's full name
        
    Returns:
        tuple: (success: bool, message: str)
    """
    try:
        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')
        
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO users (username, password, player_name)
            VALUES (?, ?, ?)
        ''', (username, hashed_password, player_name))
        
        conn.commit()
        conn.close()
        
        return True, "User registered successfully"
    
    except sqlite3.IntegrityError:
        return False, "Username already exists"
    except Exception as e:
        return False, f"Registration failed: {str(e)}"


def authenticate_user(username, password):
    """
    Authenticate user credentials.
    
    Args:
        username (str): Username
        password (str): Plain text password
        
    Returns:
        tuple: (success: bool, user_id: int or None, player_name: str or None)
    """
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        cursor.execute('SELECT id, password, player_name FROM users WHERE username = ?', (username,))
        user = cursor.fetchone()
        conn.close()
        
        if not user:
            return False, None, None
        
        user_id, stored_hash, player_name = user
        
        if check_password_hash(stored_hash, password):
            return True, user_id, player_name
        else:
            return False, None, None
    
    except Exception as e:
        print(f"Authentication error: {str(e)}")
        return False, None, None


def get_player_name(user_id):
    """
    Retrieve player name by user ID.
    
    Args:
        user_id (int): User ID
        
    Returns:
        str: Player name or None
    """
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        cursor.execute('SELECT player_name FROM users WHERE id = ?', (user_id,))
        result = cursor.fetchone()
        conn.close()
        
        return result[0] if result else None
    
    except Exception as e:
        print(f"Error retrieving player name: {str(e)}")
        return None
