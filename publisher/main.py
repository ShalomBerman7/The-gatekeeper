import redis
import json
import time
from shared.logger import get_logger

redis_client = redis.StrictRedis(host='localhost', port=6379, decode_responses=True)


def stream_json_to_redis(file_path, stream_name):
    get_logger(f"Starting to stream {file_path} to Redis stream: {stream_name}...")

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

            for entry in data:
                redis_client.lpush(stream_name, json.dumps(entry))

                time.sleep(0.1)

        get_logger(f"Finished streaming {file_path}.")

    except FileNotFoundError:
        get_logger(f"Error: The file {file_path} was not found.")
    except Exception as e:
        get_logger(f"An error occurred: {e}")


if __name__ == "__main__":
    stream_json_to_redis('publisher/data/intercepts.json', 'intercepts_list')
    stream_json_to_redis('publisher/data/gps_stream.json', 'gps_list')
