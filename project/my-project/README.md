# Personal Expense Tracker CLI

A simple Python command-line expense tracker that stores data in `expenses.json`.

## Usage

Add an expense:

```bash
python main.py add --amount 12.50 --category food --description "lunch"
```

View a spending summary:

```bash
python main.py summary
```

List saved expenses:

```bash
python main.py list
```

List expenses filtered by category:

```bash
python main.py list --category food
```

## Storage

* `expenses.json` is created automatically if it does not exist.
* If `expenses.json` contains invalid JSON, the tool reports a corruption error and exits.

## Constraints

* Uses only Python standard library modules: `json`, `argparse`, `datetime`, and `os`.
* No external packages are required.
