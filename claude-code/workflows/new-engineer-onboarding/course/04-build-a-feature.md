# Module 4: Plan, then build a feature

**Goal:** build SHELF-2 (renew a loan) from a plan you have reviewed and approved.

For a change across several files, the expensive mistakes happen before the first edit: a wrong assumption or a missed requirement. Plan mode lets Claude read and propose, but not edit, until you approve.

## Exercise

1. Run `/clear`. Switch to plan mode with `Shift+Tab` until the mode indicator shows plan mode.
2. Ask for a plan:

   > Plan SHELF-2 from ISSUES.md. List the files you'll change, the tests you'll add first, and any open questions. Consider data files written before this change.

3. Review the plan against the issue. Check each requirement: 14 days from the current due date, once only, not when overdue, survives save and load, old files still load. If something is missing, say so and ask for a new plan. Questions to push on:
   - `Can a loan be renewed on its due date?`
   - `Where does the renewal count live, and what happens when an old file has no such field?`
4. Approve the plan. Let Claude write the tests first, then the code.
5. Check it end to end yourself:

   ```bash
   !python3 -m shelf.cli --data /tmp/s.json add-book b1 "Example" "Writer"
   !python3 -m shelf.cli --data /tmp/s.json --today 2026-03-02 checkout b1 sam
   !python3 -m shelf.cli --data /tmp/s.json --today 2026-03-10 renew b1
   !python3 -m shelf.cli --data /tmp/s.json --today 2026-03-11 renew b1
   ```

   The first renewal moves the due date to 2026-03-30. The second is refused.

6. Commit.

## Checkpoint

- Tests cover each bullet in SHELF-2, including an old data file without the new field.
- The rule lives in `loans.py`; `cli.py` only calls it.
- One reference solution is in [answer-key/reference-solution.patch](../answer-key/reference-solution.patch). Yours can differ.

## Pitfalls

- Approving a plan you skimmed. The plan is the cheapest place to fix a mistake.
- One huge prompt with everything at once. If the change grows, split it: storage first, then the rule, then the CLI.
- Forgetting to leave plan mode. If Claude keeps proposing instead of editing, check the mode indicator.
