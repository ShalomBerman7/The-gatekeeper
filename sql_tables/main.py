import pandas as pd
import numpy as np
from connection import get_db_connection
from moduls import create_tables


def process_and_load_data(csv_file):
    df = pd.read_csv(csv_file)
    df = df.replace({np.nan: None})


    connection = get_db_connection()
    cursor = connection.cursor()

    for i, row in df.iterrows():
        risk = row['initial_risk']
        if risk == 1:
            factor = 1
        elif 2 <= risk <= 3:
            factor = 3
        elif 4 <= risk <= 6:
            factor = 4
        elif 7 <= risk <= 10:
            factor = 5
        else:
            factor = 1

        insert_suspect = """
            INSERT IGNORE INTO suspects (suspect_id, full_name, nationality, last_known_location)
            VALUES (%s, %s, %s, %s)
        """
        cursor.execute(insert_suspect, (
            row['suspect_id'],
            row['full_name'],
            row['nationality'],
            row['last_known_location']
        ))

        insert_account = """
            INSERT INTO financial_accounts (suspect_id, bank_account, initial_risk, credit_rating_factor)
            VALUES (%s, %s, %s, %s)
        """
        cursor.execute(insert_account, (
            row['suspect_id'],
            row['bank_account'],
            risk,
            factor
        ))

    connection.commit()
    cursor.close()
    connection.close()
    print(f"Finished loading {len(df)} records.")


if __name__ == "__main__":
    create_tables()
    process_and_load_data('sql_tables/identities.csv')
