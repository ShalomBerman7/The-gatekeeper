import redis
import json
import mysql.connector
import re
from pymongo import MongoClient
from datetime import datetime
import os

redis_host = os.getenv('REDIS_HOST', 'localhost')
r = redis.StrictRedis(host=redis_host, port=6379, decode_responses=True)

db_host = os.getenv('DB_HOST', 'localhost')
db = mysql.connector.connect(host=db_host, user='root', password='root', database='gatekeeper_db', port=3306) # בתוך דוקר הפורט הוא 3306

cursor = db.cursor(dictionary=True)
mongo_client = MongoClient("mongodb://localhost:27017/")
mongo_db = mongo_client["operation-gatekeeper"]
collection = mongo_db["processed_events"]


def clean_text(text):
    if not text: return ""
    clean = re.sub(r'<.*?>', '', text)
    return clean.strip()


def calculate_risk(base_risk, text):
    hot_words = ['rifle', 'money', 'border', 'package', 'operation', 'weapons']
    bonus = 0
    for word in hot_words:
        if word in text.lower():
            bonus += 15
    return base_risk + bonus


def extract_transaction_value(text):
    match = re.search(r'\$(\d+)', text)
    if match:
        return int(match.group(1))
    return 0


def run_consumer():
    print("Consumer is running (Intercepts only)...")

    while True:
        result = r.brpop(['intercepts_list'], timeout=0)
        data = json.loads(result[1])

        suspect_id = data.get('suspect_id')
        raw_text = data.get('text', '')

        query = """
            SELECT s.full_name, f.initial_risk 
            FROM suspects s
            JOIN financial_accounts f ON s.suspect_id = f.suspect_id
            WHERE s.suspect_id = %s
        """
        cursor.execute(query, (suspect_id,))
        suspect_info = cursor.fetchone()

        if suspect_info:
            cleaned = clean_text(raw_text)
            transaction_value = extract_transaction_value(cleaned)
            final_score = calculate_risk(suspect_info['initial_risk'], cleaned)

            doc = {
                "suspect_id": suspect_id,
                "full_name": suspect_info['full_name'],
                "original_text": raw_text,
                "cleaned_text": cleaned,
                "value_transaction_current": transaction_value,
                "risk_score": final_score,
                "timestamp": data.get('date'),
                "processed_at": datetime.now()
            }

            collection.insert_one(doc)
            print(f"[V] Processed: {suspect_info['full_name']} | Score: {final_score}")


if __name__ == "__main__":
    run_consumer()
