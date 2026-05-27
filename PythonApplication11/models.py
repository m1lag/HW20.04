import json
import os

DATA_FILE = "storage.json"


class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email


def load_contacts():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    return [Contact(**item) for item in data]


def save_contacts(contacts):
    data = [contact.__dict__ for contact in contacts]

    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
