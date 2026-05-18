import json
import os

EXPENSES_FILE = "expenses.json"


def load_expenses():
    """Load expenses from the JSON database.

    Returns a list of expense dictionaries.
    Raises ValueError if the file exists but contains invalid JSON or unexpected content.
    """
    if not os.path.exists(EXPENSES_FILE):
        return []

    try:
        with open(EXPENSES_FILE, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (json.JSONDecodeError, ValueError) as exc:
        raise ValueError("expenses.json is corrupted or not valid JSON") from exc

    if not isinstance(data, list):
        raise ValueError("expenses.json is corrupted: expected a JSON list")

    return data


def save_expenses(expenses):
    """Save a list of expenses to the JSON database."""
    if not isinstance(expenses, list):
        raise ValueError("expenses must be a list")

    with open(EXPENSES_FILE, "w", encoding="utf-8") as handle:
        json.dump(expenses, handle, indent=2)
        handle.write("\n")
