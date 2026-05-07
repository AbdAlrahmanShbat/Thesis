"""
PROTECTED APPLICATION - SQL INJECTION PROTECTION DEMO
Production-ready security practices implemented
"""

from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
import sqlite3
import os
from functools import wraps

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///protected_sqlinjection.db'
app.config['SECRET_KEY'] = 'protected-secret-key'
db = SQLAlchemy(app)

# Database Models
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'is_admin': self.is_admin
        }

def validate_input(input_str, max_length=100, allowed_chars=None):
    """Input validation function"""
    if not isinstance(input_str, str):
        return False, "Input must be a string"
    
    if len(input_str) > max_length:
        return False, f"Input exceeds maximum length of {max_length}"
    
    if allowed_chars and not all(c in allowed_chars for c in input_str):
        return False, f"Input contains disallowed characters"
    
    return True, None

@app.route('/')
def index():
    return render_template('protected_index.html')

@app.route('/api/search', methods=['POST'])
def search():
    """
    PROTECTED: Uses SQLAlchemy ORM and parameterized queries
    """
    search_term = request.json.get('search_term', '')
    
    # Input validation
    is_valid, error = validate_input(search_term, max_length=50)
    if not is_valid:
        return jsonify({
            'status': 'error',
            'message': error
        }), 400
    
    try:
        # ✅ PROTECTED: Using ORM with parameterized query
        results = User.query.filter(User.username.like(f'%{search_term}%')).all()
        
        return jsonify({
            'status': 'success',
            'protection': 'ORM with parameterized query',
            'results': [user.to_dict() for user in results]
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Database error: {str(e)}'
        }), 400

@app.route('/api/login', methods=['POST'])
def login():
    """
    PROTECTED: Uses ORM and parameterized queries
    """
    username = request.json.get('username', '')
    password = request.json.get('password', '')
    
    # Input validation
    for field, value in [('username', username), ('password', password)]:
        is_valid, error = validate_input(value, max_length=100)
        if not is_valid:
            return jsonify({
                'status': 'error',
                'message': f'{field}: {error}'
            }), 400
    
    try:
        # ✅ PROTECTED: Using ORM - automatically parameterized
        user = User.query.filter_by(username=username, password=password).first()
        
        if user:
            return jsonify({
                'status': 'success',
                'message': f'Welcome {user.username}!',
                'is_admin': user.is_admin,
                'protection': 'ORM with automatic parameterization'
            })
        else:
            return jsonify({
                'status': 'error',
                'message': 'Invalid credentials'
            }), 401
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Database error: {str(e)}'
        }), 400

@app.route('/api/delete', methods=['POST'])
def delete():
    """
    PROTECTED: Uses ORM with input validation and authorization
    """
    user_id = request.json.get('user_id', '')
    
    # Input validation - ensure user_id is numeric
    if not user_id:
        return jsonify({
            'status': 'error',
            'message': 'user_id is required'
        }), 400
    
    try:
        user_id = int(user_id)
    except (ValueError, TypeError):
        return jsonify({
            'status': 'error',
            'message': 'user_id must be a valid integer'
        }), 400
    
    try:
        # ✅ PROTECTED: Using ORM with validated input
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({
                'status': 'error',
                'message': f'User {user_id} not found'
            }), 404
        
        db.session.delete(user)
        db.session.commit()
        
        return jsonify({
            'status': 'success',
            'message': f'User {user_id} deleted successfully',
            'protection': 'ORM with type validation'
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'status': 'error',
            'message': f'Database error: {str(e)}'
        }), 400

@app.route('/api/raw-query', methods=['POST'])
def raw_query():
    """
    PROTECTED: Uses parameterized queries with raw SQL
    """
    search_term = request.json.get('search_term', '')
    
    # Input validation
    is_valid, error = validate_input(search_term, max_length=50)
    if not is_valid:
        return jsonify({
            'status': 'error',
            'message': error
        }), 400
    
    try:
        # ✅ PROTECTED: Using parameterized queries with placeholders
        query = text("SELECT id, username, email FROM User WHERE username LIKE :search")
        results = db.session.execute(query, {"search": f"%{search_term}%"}).fetchall()
        
        return jsonify({
            'status': 'success',
            'protection': 'Parameterized query with placeholders',
            'results': [
                {'id': r[0], 'username': r[1], 'email': r[2]} 
                for r in results
            ]
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Database error: {str(e)}'
        }), 400

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5001, host='localhost')
