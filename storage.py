import json
import os

DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "wtp_qc_records.json")

def load_records():
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"Cannot read {DATA_FILE}: invalid JSON. Preserve a backup before repair.") from exc

def save_records(records):
    os.makedirs(DATA_DIR, exist_ok=True)
    temp = DATA_FILE + ".tmp"
    with open(temp, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)
    os.replace(temp, DATA_FILE)
