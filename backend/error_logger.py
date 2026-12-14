
from datetime import datetime
from pathlib import Path
import traceback

LOG_DIR = Path(__file__).resolve().parent / "error_logs"


def log_error(error):
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now()
    filename = timestamp.strftime("%Y-%m-%d_%H-%M-%S-%f.log")
    log_file = LOG_DIR / filename

    with log_file.open("w", encoding="utf-8") as file:
        file.write(f"Timestamp: {timestamp.isoformat()}\n")
        file.write(f"Error Type: {type(error).__name__}\n")
        file.write(f"Error Message: {error}\n")
        file.write("\nTraceback:\n")
        file.write("".join(traceback.format_exception(
            type(error), error, error.__traceback__
        )))
