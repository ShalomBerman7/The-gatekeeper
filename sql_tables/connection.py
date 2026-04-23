import os

import mysql.connector

host = os.getenv('DB_HOST', 'localhost')
port = 3306 if host == 'mysql' else 3307
db_config = {
    'host': host,
    'user': 'root',
    'password': 'root',
    'database': 'gatekeeper_db',
    'port': port
}

def get_db_connection():
    return mysql.connector.connect(**db_config)
