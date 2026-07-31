import json
import os

def log_api_call(success, data, filename="api_log.jsonl"):
    try:
        print(f"Attempting to log to {filename}...")

        os.makedirs("logs", exist_ok=True)
        print("Ensured 'logs/' directory exists.")

        filepath = os.path.join("logs", filename)
        print(f"Log file path: {filepath}")

        entry = {
            "success": success,
            **data
        }

        with open(filepath, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry) + "\n")

        print(f"Logged entry to {filename} successfully.")

    except Exception as e:
        print(f"Error while logging API call: {e}")
