import json
import os


def load_data(file_path):
    """Load data from a JSON file."""
    if not os.path.exists(file_path):
        return []

    try:
        with open(file_path, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_data(file_path, data):
    """Save data to a JSON file."""
    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)


def append_data(file_path, record):
    """Append a new record to a JSON file."""
    data = load_data(file_path)
    data.append(record)
    save_data(file_path, data)


def update_data(file_path, key, value, updated_record):
    """Update a record in a JSON file."""
    data = load_data(file_path)

    for i, item in enumerate(data):
        if item.get(key) == value:
            data[i] = updated_record
            break

    save_data(file_path, data)


def delete_data(file_path, key, value):
    """Delete a record from a JSON file."""
    data = load_data(file_path)
    data = [item for item in data if item.get(key) != value]
    save_data(file_path, data)