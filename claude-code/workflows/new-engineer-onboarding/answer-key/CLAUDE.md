# Shelf

Loan tracker for a team library. Python 3.9+, standard library only.

## Commands

- Run all tests: `python3 -m unittest`
- Run one test: `python3 -m unittest tests.test_loans.FeeTests.test_fee_is_capped`
- Try the CLI without touching real data: `python3 -m shelf.cli --data /tmp/shelf.json --today 2026-03-02 <command>`

## Layout

- `shelf/loans.py` holds every loan rule. Keep business rules here, not in `cli.py`.
- `shelf/cli.py` only parses arguments, calls `loans`/`storage`, and prints.
- `shelf/storage.py` reads and writes JSON. New fields must have defaults so old data files still load.

## Rules

- Do not add third-party dependencies.
- Money is `Decimal`, never `float`.
- Dates are passed in (`today`), never read from the clock inside `loans.py`, so tests can control them.
- Every bug fix starts with a failing test that reproduces it.
- Keep functions small and typed. Match the existing style.
