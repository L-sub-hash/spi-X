import time

def log_event(message: str):
    timestamp = time.strftime("[%Y-%m-%d %H:%M:%S]")
    with open("output/logs.txt", "a") as log_file:
        log_file.write(f"{timestamp} {message}\n")

def save_report(result: dict):
    import json
    try:
        with open("output/reports.json", "r") as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        data = {"scans": []}

    data["scans"].append(result)

    with open("output/reports.json", "w") as f:
        json.dump(data, f, indent=2)
