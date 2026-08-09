from pathlib import Path
from datetime import datetime, timezone

LOG_PATH = Path("logs/aegis.log")

def log_event(message: str):
    LOG_PATH.parent.mkdir(exist_ok=True)
    with LOG_PATH.open("a", encoding="utf-8") as file:
        file.write(f"{datetime.now(timezone.utc).isoformat()} | {message}\n")
