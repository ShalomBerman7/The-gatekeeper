import mysql.connector

db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'root',
    'database': 'gatekeeper_db',
    'port': 3307
}

def get_db_connection():
    return mysql.connector.connect(**db_config)
