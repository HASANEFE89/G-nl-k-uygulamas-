import json
import os



DIARY_FILE = "diary.json"


def load_entries():

    """Load entries from the JSON file. Returns an empty list if file doesn't exist."""

    if not os.path.exists(DIARY_FILE):

        return [] 

    with open(DIARY_FILE, "r") as file:

        entries = json.load(file)

    return entries


def save_entries(entries):

    """Save the list of entries to the JSON file."""

    with open(DIARY_FILE, "w") as file:
        
        json.dump(entries, file, indent=4)