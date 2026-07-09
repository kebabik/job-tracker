import json
import sys
from datetime import date, datetime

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
    new_data = {"company": company, "position": position, "status": "applied", "applied_date": datetime.today().isoformat()}
    applications.append(new_data)
    save_applications(applications)

    

def main() -> None:
    if (len(sys.argv) != 4 or sys.argv[1] != "add"):
        print("Usage: tracker.py add <company> <position>)")
        sys.exit(1)
    else:
        add_application(sys.argv[2], sys.argv[3])
        print("Added entry: company:", sys.argv[2],",", "position:", sys.argv[3])


if __name__ == "__main__":
    main()