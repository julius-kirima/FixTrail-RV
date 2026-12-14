
import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data" / "fixtrail.json"


def load_data():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    if not DATA_FILE.exists():
        return {
            "users": [],
            "facilities": [],
            "fault_reports": [],
            "assignments": []
        }

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError:
        raise ValueError("The FixTrail JSON data file is invalid.")

    return data


def save_data(data):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
