import os, json, csv, datetime as dt
from config import OUT_DIR

def ensure_out():
    os.makedirs(OUT_DIR, exist_ok=True)

def timestamp():
    return dt.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")

def save_json(obj: dict, fname: str):
    ensure_out()
    path = os.path.join(OUT_DIR, fname)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
    return path

def append_csv(row: dict, fname: str = "weather_log.csv"):
    ensure_out()
    path = os.path.join(OUT_DIR, fname)
    header = list(row.keys())
    new_file = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=header)
        if new_file:
            writer.writeheader()
        writer.writerow(row)
    return path
