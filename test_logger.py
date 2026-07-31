print("[DEBUG] test_logger.py is running")

from utils.logger import log_api_call

print("[DEBUG] log_api_call imported successfully")

log_api_call(
    True,
    {
        "function": "test_function",
        "status": "success",
        "message": "Logger test worked"
    },
    filename="api_success_log.jsonl"
)

print("[DEBUG] Finished calling log_api_call")
