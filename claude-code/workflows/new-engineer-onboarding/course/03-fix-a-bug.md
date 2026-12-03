# Module 3: Fix a bug, test first

**Goal:** fix SHELF-1 with a test that fails before the fix and passes after it.

A failing test is the best instruction you can give: it says exactly what "done" means, and Claude can run it to check itself.

## Exercise

1. Read SHELF-1 in `ISSUES.md`.
2. Reproduce it first, without fixing anything:

   > Read SHELF-1 in ISSUES.md and reproduce it with the CLI, using a temporary data file. Don't change any code yet.

3. Ask for a failing test:

   > Write a test in tests/test_loans.py that shows SHELF-1: no fee when a book is returned on its due date. Also add a test that the fee is 0.25 the day after. Run the tests and show me they fail for the right reason. Don't fix the code yet.

   Read the test. Does it check the behavior in the issue, or something else?

4. Commit the failing test on its own (`git commit -m "Add failing test for SHELF-1"`). This is optional on a real team, but it makes the next diff easy to read.
5. Fix it:

   > Now fix the bug with the smallest change. Run the whole test suite.

6. Read the diff with `!git diff`. Run the reproduction from step 2 again.

## Checkpoint

- The new tests fail on the commit from step 4 and pass now. Check it yourself with `git stash`, `python3 -m unittest`, `git stash pop`.
- The diff touches `days_overdue` in `shelf/loans.py` and nothing else outside `tests/`.
- `overdue` on the due date lists nothing.

## Pitfalls

- Letting Claude change the test to match the code. If it edits a test you agreed on, stop it with `Esc` and ask why.
- A fix that special-cases the date in `late_fee` instead of fixing `days_overdue`. Both pass the test; only one fixes `overdue` too. Ask: `Is there anything else that uses days_overdue?`
