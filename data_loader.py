import json


def load_users(file_path):
    """Read user accounts from a JSON file and return them."""
    with open(file_path, encoding="utf-8") as file:
        return json.load(file)