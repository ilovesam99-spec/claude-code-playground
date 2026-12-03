# Module 1: Explore an unfamiliar codebase

**Goal:** understand a codebase you have never seen by asking Claude questions, before changing anything.

New engineers spend their first weeks reading. Claude reads quickly, but it can be confidently wrong, so the skill here is asking good questions and checking the answers against the code.

## Exercise

Ask these one at a time. After each answer, open at least one file it names and check the claim.

1. `Give me an overview of this project: what it does, the main modules, and how a command flows from the CLI to the data file.`
2. `Where are the business rules for loans? What would I change to make loans last 21 days?`
3. `How are late fees calculated? Walk me through late_fee for a book returned 3 days late.`
4. `What happens if two people try to check out the same book?`
5. `How do the tests control "today"? Why does that matter?`
6. `What would break if I added a new field to Loan?` (Remember this answer for Module 4.)

Then try a question you would really ask on a new team, for example: `Which part of this code would you be most nervous to change, and why?`

## Things to notice

- Claude finds files itself. You don't need to paste code in. Mention a file with `@shelf/loans.py` when you want it read for sure.
- Answers to question 3 may mention a fee on the due date. Hold that thought: it is SHELF-1.
- If an answer is vague, ask for the exact function and line.

## Checkpoint

Without Claude, write three sentences in your own words: what Shelf does, where loan rules live, and how data is saved. If you can't, ask more questions.

## Pitfalls

- Accepting a summary you haven't checked. Spot-check every answer in this module.
- Asking for changes too early. This module is read-only. `git status` should still be clean at the end.
