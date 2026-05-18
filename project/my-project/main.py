import argparse
import sys

from logic import create_expense, filter_expenses, summarize_expenses
from storage import load_expenses, save_expenses


def parse_args():
    parser = argparse.ArgumentParser(description="Personal expense tracker CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new expense")
    add_parser.add_argument("--amount", required=True, help="Expense amount")
    add_parser.add_argument("--category", required=True, help="Expense category")
    add_parser.add_argument("--description", default="", help="Optional expense description")

    subparsers.add_parser("summary", help="Show spending summary")

    list_parser = subparsers.add_parser("list", help="List saved expenses")
    list_parser.add_argument("--category", help="Optional category filter")

    return parser.parse_args()


def validate_amount(value):
    try:
        amount = float(value)
    except ValueError:
        raise ValueError("Amount must be a valid number")

    if amount <= 0 or amount == float("inf") or amount != amount:
        raise ValueError("Amount must be a positive number")

    return amount


def validate_category(value):
    if value is None or not isinstance(value, str) or value.strip() == "":
        raise ValueError("Category must be a non-empty string")

    return value.strip()


def print_summary(expenses):
    total, breakdown = summarize_expenses(expenses)
    print(f"Total spending: ${total:.2f}")

    if not breakdown:
        print("No category breakdown to show.")
        return

    print("Category breakdown:")
    for category, amount in sorted(breakdown.items(), key=lambda pair: pair[0].lower()):
        print(f"  {category}: ${amount:.2f}")


def print_expense_table(expenses):
    headers = ["Date", "Amount", "Category", "Description"]
    rows = []
    for expense in expenses:
        rows.append([
            expense.get("date", ""),
            f"${float(expense.get('amount', 0.0)):.2f}",
            expense.get("category", ""),
            expense.get("description", ""),
        ])

    if not rows:
        print("No expenses found.")
        return

    widths = [len(header) for header in headers]
    for row in rows:
        for index, column in enumerate(row):
            widths[index] = max(widths[index], len(str(column)))

    line = " | ".join(header.ljust(widths[idx]) for idx, header in enumerate(headers))
    print(line)
    print("-" * len(line))

    for row in rows:
        print(" | ".join(str(column).ljust(widths[idx]) for idx, column in enumerate(row)))


def main():
    args = parse_args()

    try:
        if args.command == "add":
            amount = validate_amount(args.amount)
            category = validate_category(args.category)
            description = args.description or ""

            expense = create_expense(amount, category, description)
            expenses = load_expenses()
            expenses.append(expense)
            save_expenses(expenses)
            print("Expense saved.")

        elif args.command == "summary":
            expenses = load_expenses()
            print_summary(expenses)

        elif args.command == "list":
            expenses = load_expenses()
            filtered = filter_expenses(expenses, args.category)
            print_expense_table(filtered)

    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
