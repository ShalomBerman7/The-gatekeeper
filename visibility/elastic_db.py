from pymongo import MongoClient
from elasticsearch import Elasticsearch, helpers


mongo_client = MongoClient("mongodb://localhost:27017/")
mongo_db = mongo_client["operation-gatekeeper"]
collection = mongo_db["processed_events"]

es = Elasticsearch("http://localhost:9200")
index_name = "gatekeeper_index"


def sync_to_elastic():
    documents = collection.find()

    actions = []
    for doc in documents:
        es_doc = {
            "_index": index_name,
            "_id": str(doc["_id"]),
            "_source": {
                "suspect_id": doc["suspect_id"],
                "full_name": doc["full_name"],
                "cleaned_text": doc["cleaned_text"],
                "tags": doc.get("tags", []),
                "risk_score": doc["risk_score"]
            }
        }
        actions.append(es_doc)

    helpers.bulk(es, actions)
    print(f"Synced {len(actions)} documents to Elasticsearch.")


if __name__ == "__main__":
    sync_to_elastic()
