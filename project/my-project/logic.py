from datetime import date


def create_expense(amount, category, description):
    """Create a single expense record."""
    return {
        "amount": float(amount),
        "category": category,
        "description": description,
        "date": date.today().isoformat(),
    }


def summarize_expenses(expenses):
    """Return total spending and category breakdown."""
    total = 0.0
    breakdown = {}

    for item in expenses:
        value = float(item.get("amount", 0.0))
        total += value
        key = item.get("category", "")
        breakdown[key] = breakdown.get(key, 0.0) + value

    return total, breakdown


def filter_expenses(expenses, category=None):
    """Return expenses filtered by an optional category."""
    if category is None or category.strip() == "":
        return list(expenses)

    normalized = category.strip().lower()
    return [
        expense
        for expense in expenses
        if isinstance(expense.get("category"), str)
        and expense.get("category", "").strip().lower() == normalized
    ]
