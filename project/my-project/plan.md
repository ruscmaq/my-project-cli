# Implementation Plan: Personal Expense Tracker CLI

**Branch**: `expense-tracker` | **Date**: 2026-05-18 | **Spec**: `spec.md`

**Input**: Feature specification from `spec.md`

## Summary

Build a simple Python CLI expense tracker with three layers: `main.py` for command-line parsing, `logic.py` for expense operations, and `storage.py` for JSON persistence. The app must use only the Python standard library (`json`, `argparse`, `datetime`, `os`), store expenses in `expenses.json`, and validate input at the CLI boundary.

## Technical Context

**Language/Version**: Python 3.9+

**Primary Dependencies**: Standard library only (`json`, `argparse`, `datetime`, `os`)

**Storage**: Local JSON file `expenses.json`

**Testing**: Manual CLI testing and simple ad hoc Python invocation; future unit tests may use `unittest`

**Target Platform**: Local desktop command line on Windows/Linux/macOS

**Project Type**: CLI application

**Performance Goals**: Handle small local data sets without special optimization; correct I/O and validation are the priority.

**Constraints**: No external packages, no database, one JSON file as persistent storage.

**Scale/Scope**: Personal expense tracking for local use with small volume of entries.

## Constitution Check

* Does implementation enforce spec-first development? Yes, work is guided by `spec.md`.
* Does it use only approved standard libraries? Yes: `json`, `argparse`, `datetime`, `os`.
* Does it validate input at the CLI boundary? Yes, validation occurs in `main.py` before storage is touched.
* Does it keep the architecture simple and incremental? Yes, the design uses three plain modules and avoids unnecessary abstraction.

## Project Structure

### Documentation (this feature)

```text
spec.md
plan.md
```

### Source Code (repository root)

```text
main.py
logic.py
storage.py
expenses.json (auto-created at runtime)
```

**Structure Decision**: Use a single CLI project with one root-level module per layer. No packages or nested directories are needed for this simple utility.

## Architecture Overview

### main.py

* Parse CLI arguments using `argparse`.
* Define commands: `add`, `summary`, and `list`.
* Validate required flags and input values immediately.
* Translate CLI input into domain values and call `logic.py` functions.
* Handle errors from storage or logic and print user-friendly messages.

### logic.py

* Implement expense operations in plain functions.
* Add expense creation logic, including auto-populating today's date.
* Compute summary totals and category breakdown.
* Filter expense lists by optional category.
* Keep logic independent of CLI parsing and JSON details.

### storage.py

* Load expenses from `expenses.json` and return Python lists/dicts.
* Save expense data back to `expenses.json`.
* Auto-create `expenses.json` if missing.
* Detect file corruption and raise a clear error without overwriting data.

## Complexity Tracking

No constitution violations identified. The selected architecture is intentionally minimal to match the feature scope and constraints.
