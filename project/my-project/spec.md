# Feature Specification: Personal Expense Tracker CLI

**Feature Branch**: `expense-tracker` 

**Created**: 2026-05-18

**Status**: Draft

**Input**: User description: "Python CLI expense tracker. Standard library only (json, argparse, datetime, os). No pip. Features: 1) Add expense: amount, category (food/transport/etc), optional description. Auto-date today. 2) Summary: total spending + breakdown by category. 3) List: table format, optional --category filter. Store in expenses.json. Validate: positive amounts, non-empty category. Handle: missing file (auto-create), corrupted file (error), negative amounts (reject)."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add Expense (Priority: P1)

As a user, I want to add an expense from the command line with amount, category, and optional description, so that I can track spending immediately.

**Why this priority**: Recording expenses is the core value of the tracker.

**Independent Test**: Run `python main.py add --amount 12.50 --category food --description "lunch"` and verify the expense is persisted in `expenses.json` with today's date.

**Acceptance Scenarios**:

1. **Given** no expenses file exists, **When** I add an expense, **Then** the file is created and the expense is saved.
2. **Given** valid amount and non-empty category, **When** I add an expense, **Then** the command succeeds and the record includes today's date.
3. **Given** a negative amount or missing category, **When** I add an expense, **Then** the CLI rejects the input with an error before writing to storage.

---

### User Story 2 - View Summary (Priority: P2)

As a user, I want to see my total spending and category breakdown, so I can understand where my money is going.

**Why this priority**: Summary gives immediate insight into spending patterns.

**Independent Test**: Run `python main.py summary` after adding expenses and verify total amount and per-category totals display correctly.

**Acceptance Scenarios**:

1. **Given** several expenses exist, **When** I run the summary command, **Then** the total and category breakdown are displayed.
2. **Given** no expenses exist, **When** I run the summary command, **Then** the command reports zero spending and no categories or an empty breakdown.

---

### User Story 3 - List Expenses (Priority: P2)

As a user, I want to list saved expenses in a simple table and optionally filter by category, so I can review individual entries.

**Why this priority**: Listing expenses is essential for verifying and reviewing transactions.

**Independent Test**: Run `python main.py list` and `python main.py list --category food` and verify the displayed rows match saved expenses and filtered results.

**Acceptance Scenarios**:

1. **Given** expenses exist, **When** I run `python main.py list`, **Then** each expense appears in a tabular format showing date, amount, category, and description.
2. **Given** expenses exist across categories, **When** I run `python main.py list --category transport`, **Then** only transport expenses are shown.

---

### Edge Cases

- What happens when `expenses.json` exists but contains invalid JSON? The application must fail with a clear corruption error and not overwrite the file.
- What happens when the amount is zero, negative, or missing? The CLI must reject it and display a validation error.
- What happens when the category is empty or whitespace? The CLI must reject it.
- What happens when description is omitted? The expense should still save with an empty description.
- What happens when the file is missing? The application must auto-create `expenses.json` on first save.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to add an expense using `main.py add --amount <value> --category <name> [--description <text>]`.
- **FR-002**: System MUST automatically assign today's date to each added expense.
- **FR-003**: System MUST validate that `amount` is positive and that `category` is non-empty before saving.
- **FR-004**: System MUST store expenses in a JSON file named `expenses.json`.
- **FR-005**: System MUST read from `expenses.json` when generating summaries or listing expenses.
- **FR-006**: System MUST auto-create `expenses.json` if it does not exist.
- **FR-007**: System MUST fail with a corruption error if `expenses.json` exists but contains invalid JSON.
- **FR-008**: System MUST provide a `summary` command that prints total spending and spending per category.
- **FR-009**: System MUST provide a `list` command that prints expense entries in a table format.
- **FR-010**: System MUST support `list --category <name>` to filter expenses by category.
- **FR-011**: System MUST use only Python standard libraries: `json`, `argparse`, `datetime`, and `os`.
- **FR-012**: System MUST reject invalid input at the CLI boundary in `main.py`.

### Key Entities

- **Expense**: Represents a single spending record with attributes `amount`, `category`, `description`, and `date`.
- **Storage**: Represents the JSON persistence layer using `expenses.json`.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A user can add an expense and immediately see it in `expenses.json`.
- **SC-002**: A user can run `python main.py summary` and see a correct total and category breakdown.
- **SC-003**: A user can run `python main.py list` and see saved expenses in a human-readable table.
- **SC-004**: A user can run `python main.py list --category <name>` and only see matching category entries.
- **SC-005**: The program rejects invalid amounts and categories before writing to the storage file.
- **SC-006**: The program fails with a clear error if `expenses.json` is corrupted.

## Assumptions

- The tool is a local CLI only; no network or database services are required.
- Users run the tool with Python 3.9+.
- Expense categories are free-form text but must not be empty.
- The file `expenses.json` lives in the current working directory.
- No external packages are needed or allowed.
