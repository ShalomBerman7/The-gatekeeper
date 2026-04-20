from connection import get_db_connection

def create_tables():
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("DROP TABLE IF EXISTS financial_accounts")
    cursor.execute("DROP TABLE IF EXISTS suspects")


    cursor.execute("""
        CREATE TABLE IF NOT EXISTS suspects (
            suspect_id VARCHAR(50) PRIMARY KEY,
            full_name VARCHAR(255) NOT NULL,
            nationality VARCHAR(100),
            last_known_location VARCHAR(255)
        )
    """)


    cursor.execute("""
        CREATE TABLE IF NOT EXISTS financial_accounts (
            id INT AUTO_INCREMENT PRIMARY KEY,
            suspect_id VARCHAR(50),
            bank_account VARCHAR(50),
            initial_risk INT NOT NULL,
            credit_rating_factor INT NOT NULL,
            FOREIGN KEY (suspect_id) REFERENCES suspects(suspect_id)
        )
    """)

    connection.commit()
    cursor.close()
    connection.close()
    print("Tables created successfully with PK/FK constraints.")