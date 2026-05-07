"""
VULNERABLE APPLICATION - SQL INJECTION DEMO
Educational purpose only - DO NOT USE IN PRODUCTION
This application intentionally contains SQL injection vulnerabilities.
"""

from flask import Flask, render_template, request, jsonify
import sqlite3
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'vulnerable-secret-key'
DATABASE = 'sqlinjection.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    return render_template('vulnerable_index.html')

@app.route('/api/search', methods=['POST'])
def search():
    """
    VULNERABLE: Uses string concatenation for SQL query
    Susceptible to SQL injection attacks
    """
    search_term = request.json.get('search_term', '')
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # ⚠️ VULNERABLE: String concatenation instead of parameterized query
    query = f"SELECT id, username, email FROM users WHERE username LIKE '%{search_term}%'"
    
    try:
        cursor.execute(query)
        results = cursor.fetchall()
        conn.close()
        
        return jsonify({
            'status': 'success',
            'query': query,  # Showing the query for educational purposes
            'results': [dict(row) for row in results]
        })
    except Exception as e:
        conn.close()
        return jsonify({
            'status': 'error',
            'message': str(e),
            'query': query
        }), 400

@app.route('/api/login', methods=['POST'])
def login():
    """
    VULNERABLE: Direct SQL string concatenation
    """
    username = request.json.get('username', '')
    password = request.json.get('password', '')
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # ⚠️ VULNERABLE: String concatenation for authentication
    query = f"SELECT id, username, email, is_admin FROM users WHERE username = '{username}' AND password = '{password}'"
    
    try:
        cursor.execute(query)
        user = cursor.fetchone()
        conn.close()
        
        if user:
            return jsonify({
                'status': 'success',
                'message': f'Welcome {user["username"]}!',
                'is_admin': user['is_admin'],
                'query': query
            })
        else:
            return jsonify({
                'status': 'error',
                'message': 'Invalid credentials',
                'query': query
            }), 401
    except Exception as e:
        conn.close()
        return jsonify({
            'status': 'error',
            'message': str(e),
            'query': query
        }), 400

@app.route('/api/delete', methods=['POST'])
def delete():
    """
    VULNERABLE: Allows deleting any user via SQL injection
    """
    user_id = request.json.get('user_id', '')
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # ⚠️ VULNERABLE: String concatenation allows deletion of all records
    query = f"DELETE FROM users WHERE id = {user_id}"
    
    try:
        cursor.execute(query)
        conn.commit()
        affected = cursor.rowcount
        conn.close()
        
        return jsonify({
            'status': 'success',
            'message': f'Deleted {affected} record(s)',
            'query': query
        })
    except Exception as e:
        conn.close()
        return jsonify({
            'status': 'error',
            'message': str(e),
            'query': query
        }), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000, host='localhost')
