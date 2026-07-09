import json
import sys
from datetime import datetime

DATA_FILE = "data.json"


def load_applications() -> list:
    try:
        with open(DATA_FILE, "r") as read_file:
            data = json.load(read_file)
    except (FileNotFoundError, json.JSONDecodeError):
        data = []
    return data


def save_applications(applications: list) -> None:
    with open(DATA_FILE, "w") as write_file:
        json.dump(applications, write_file, indent=4)


def add_application(company: str, position: str) -> None:
    applications = load_applications()
    application = {
        "company": company,
        "position": position,
        "status": "applied",
        "applied_date": datetime.now().isoformat(),
    }
    applications.append(application)
    save_applications(applications)


def main() -> None:
    if len(sys.argv) != 4 or sys.argv[1] != "add":
        print("Usage: tracker.py add <company> <position>")
        sys.exit(1)
    else:
        new_company = sys.argv[2]
        new_position = sys.argv[3]
        add_application(new_company, new_position)
        print(f"Added entry: company: {new_company}, position: {new_position}")


if __name__ == "__main__":
    main()
