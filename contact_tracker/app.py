from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

DATABASE = 'contacts.db'

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize database with contacts table"""
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            latitude REAL NOT NULL,
            longitude REAL NOT NULL,
            address TEXT,
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/api/contacts', methods=['GET'])
def get_contacts():
    """Get all contacts"""
    try:
        conn = get_db()
        contacts = conn.execute('SELECT * FROM contacts ORDER BY created_at DESC').fetchall()
        conn.close()
        
        return jsonify([dict(contact) for contact in contacts])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/contacts', methods=['POST'])
def add_contact():
    """Add a new contact"""
    try:
        data = request.json
        
        if not all(k in data for k in ['name', 'phone', 'latitude', 'longitude']):
            return jsonify({'error': 'Missing required fields'}), 400
        
        conn = get_db()
        cursor = conn.execute(
            'INSERT INTO contacts (name, phone, latitude, longitude, address, notes) VALUES (?, ?, ?, ?, ?, ?)',
            (data['name'], data['phone'], data['latitude'], data['longitude'], 
             data.get('address', ''), data.get('notes', ''))
        )
        conn.commit()
        contact_id = cursor.lastrowid
        conn.close()
        
        return jsonify({'id': contact_id, 'message': 'Contact added successfully'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/contacts/<int:contact_id>', methods=['DELETE'])
def delete_contact(contact_id):
    """Delete a contact"""
    try:
        conn = get_db()
        conn.execute('DELETE FROM contacts WHERE id = ?', (contact_id,))
        conn.commit()
        conn.close()
        
        return jsonify({'message': 'Contact deleted successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/contacts/<int:contact_id>', methods=['PUT'])
def update_contact(contact_id):
    """Update a contact"""
    try:
        data = request.json
        conn = get_db()
        conn.execute(
            'UPDATE contacts SET name=?, phone=?, latitude=?, longitude=?, address=?, notes=? WHERE id=?',
            (data['name'], data['phone'], data['latitude'], data['longitude'], 
             data.get('address', ''), data.get('notes', ''), contact_id)
        )
        conn.commit()
        conn.close()
        
        return jsonify({'message': 'Contact updated successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
