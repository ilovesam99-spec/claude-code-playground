# Shelf (practice project)

A small loan tracker for a team library. It is the codebase you work in during the onboarding course. It is deliberately small, uses only the Python standard library, and has a few open issues in [ISSUES.md](ISSUES.md).

Do not edit it in place. Copy it to a scratch folder first (see [Module 0](../course/00-setup.md)).

## Run it

Requires Python 3.9 or later.

```bash
python3 -m unittest                       # run the tests
python3 -m shelf.cli --help                # see the commands
python3 -m shelf.cli add-book b1 "Example Title" "A. Writer"
python3 -m shelf.cli checkout b1 sam
python3 -m shelf.cli list
```

Data is stored in `shelf-data.json` in the current folder, or in the file named by `--data` or the `SHELF_DATA` environment variable. `--today YYYY-MM-DD` overrides the date, which is handy for trying late fees.

## Layout

| Path | What it does |
| --- | --- |
| `shelf/models.py` | `Book` and `Loan` data types and their JSON form |
| `shelf/loans.py` | Loan rules: checkout, return, overdue days, late fees |
| `shelf/storage.py` | Loads and saves the library as JSON |
| `shelf/cli.py` | The `argparse` command line |
| `tests/` | `unittest` tests |
