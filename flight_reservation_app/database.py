# /flight_reservation_app/database.py

import sqlite3

def connect():
    """Connect to the SQLite database and create the reservations table if it doesn't exist."""
    conn = sqlite3.connect('flights.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reservations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            flight_number TEXT NOT NULL,
            departure TEXT NOT NULL,
            destination TEXT NOT NULL,
            date TEXT NOT NULL,
            seat_number TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def add_reservation(name, flight_number, departure, destination, date, seat_number):
    """Add a new reservation to the database."""
    conn = sqlite3.connect('flights.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (name, flight_number, departure, destination, date, seat_number))
    conn.commit()
    conn.close()

def get_all_reservations():
    """Fetch all reservations from the database."""
    conn = sqlite3.connect('flights.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM reservations')
    reservations = cursor.fetchall()
    conn.close()
    return reservations

def get_reservation_by_id(reservation_id):
    """Fetch a single reservation by its ID."""
    conn = sqlite3.connect('flights.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM reservations WHERE id = ?', (reservation_id,))
    reservation = cursor.fetchone()
    conn.close()
    return reservation

def update_reservation(reservation_id, name, flight_number, departure, destination, date, seat_number):
    """Update an existing reservation."""
    conn = sqlite3.connect('flights.db')
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE reservations
        SET name = ?, flight_number = ?, departure = ?, destination = ?, date = ?, seat_number = ?
        WHERE id = ?
    ''', (name, flight_number, departure, destination, date, seat_number, reservation_id))
    conn.commit()
    conn.close()

def delete_reservation(reservation_id):
    """Delete a reservation from the database."""
    conn = sqlite3.connect('flights.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM reservations WHERE id = ?', (reservation_id,))
    conn.commit()
    conn.close()

# Initialize the database and table when the module is imported
connect()