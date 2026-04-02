import json
import os

DB_PATH = "data/applications.json"

def save_application(data: dict):
    if not os.path.exists(DB_PATH):
        with open(DB_PATH, "w") as f:
            json.dump([], f)

    with open(DB_PATH, "r") as f:
        applications = json.load(f)

    applications.append(data)

    with open(DB_PATH, "w") as f:
        json.dump(applications, f, indent=2)