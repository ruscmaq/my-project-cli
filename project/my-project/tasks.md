# Tasks: Personal Expense Tracker CLI

**Input**: spec.md, plan.md

## Phase 1: Setup and Foundation

- [ ] T001 Create root-level project files: `main.py`, `logic.py`, `storage.py`.
- [ ] T002 Add a README note or comment in the root describing the CLI commands and storage file.
- [ ] T003 Implement `storage.py` with `load_expenses()` and `save_expenses()` using `expenses.json`.
- [ ] T004 Ensure `storage.py` handles missing `expenses.json` by returning an empty list and treats invalid JSON as a corruption error.
- [ ] T005 Implement `logic.py` with plain functions: `create_expense()`, `summarize_expenses()`, and `filter_expenses()`.

---

## Phase 2: User Story 1 - Add Expense (Priority: P1)

**Goal**: Allow the user to add an expense with amount, category, optional description, and today’s date.

- [ ] T006 Implement `add` command parsing in `main.py` using `argparse`.
- [ ] T007 Validate `--amount` is present and positive in `main.py`.
- [ ] T008 Validate `--category` is present and non-empty in `main.py`.
- [ ] T009 Call `logic.py` and `storage.py` from `main.py` to save a new expense record.
- [ ] T010 Confirm that `add` saves a record with `date` set to today and `description` defaulting to an empty string when omitted.

---

## Phase 3: User Story 2 - Summary (Priority: P2)

**Goal**: Show total spending and spending breakdown by category.

- [ ] T011 Add `summary` command parsing in `main.py`.
- [ ] T012 Load expenses from `storage.py` and compute totals in `logic.py`.
- [ ] T013 Display total spending and category breakdown in a human-readable format.
- [ ] T014 Handle the empty expense list case gracefully.

---

## Phase 4: User Story 3 - List Expenses (Priority: P2)

**Goal**: List expenses in a table with optional category filtering.

- [ ] T015 Add `list` command parsing in `main.py` with optional `--category`.
- [ ] T016 Use `storage.py` to load expenses and `logic.py` to filter by category.
- [ ] T017 Display expenses in a simple table showing date, amount, category, and description.
- [ ] T018 Ensure `list --category <name>` only shows matching expenses.

---

## Phase 5: Manual Testing and Validation

- [ ] T019 Manually test storage layer with `python -c` using `load_expenses()` and `save_expenses()`.
- [ ] T020 Manually test `python main.py add ...` for valid expense creation.
- [ ] T021 Manually test validation rejection for negative or missing amount/category.
- [ ] T022 Manually test `python main.py summary` with saved expenses.
- [ ] T023 Manually test `python main.py list` and `python main.py list --category <name>`.
- [ ] T024 Manually test corruption handling by writing invalid JSON into `expenses.json` and running a command.
