# Module 9: Capstone

**Goal:** finish SHELF-3 (member loan history) on your own, using everything from the course.

No step-by-step this time. A good run usually looks like this:

1. `/clear`, then `/triage-issue SHELF-3`.
2. Resolve the open questions. Make a decision and write it down: in the issue, or in a test name.
3. Plan mode. Review the plan.
4. Tests first, then code. The hook keeps the suite honest.
5. Ask the test-reviewer subagent for a review.
6. Check it by hand with the CLI and `--today`.
7. Review the diff, commit with a clear message.

## Done means

- `history <member>` lists every loan for the member, oldest first, with title, dates and fee, then the total.
- `history SAM` and `history sam` give the same result.
- Tests cover the ordering, the case rule, a member with no loans, and the total.
- `CLAUDE.md` rules still hold: the logic lives in `loans.py`, money is `Decimal`.
- All tests pass and `git status` is clean.

## Reflect

Write down, for yourself or to share with your facilitator:

- One place Claude saved you time.
- One place you had to correct it, and what you would put in `CLAUDE.md` so it doesn't happen again.
- One thing from this course you will set up in your team's real repository this week.
