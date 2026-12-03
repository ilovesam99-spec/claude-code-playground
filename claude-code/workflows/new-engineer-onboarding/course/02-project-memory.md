# Module 2: Project memory with CLAUDE.md

**Goal:** a `CLAUDE.md` file that tells Claude the project's commands and rules, so you don't repeat them in every prompt.

Claude starts each session without memory of the last one. `CLAUDE.md` in the project root is loaded at the start of every session. Treat it like onboarding notes for a new teammate: short, specific, and checked into git so the whole team shares it. See [memory](https://code.claude.com/docs/en/memory).

## Exercise

1. Run `/init`. Claude reads the project and drafts a `CLAUDE.md`.
2. Read the draft. Cut anything generic ("write clean code") or that Claude would work out by itself from the code.
3. Add the team rules below, which Claude can't guess from the code. Write them in your own words:
   - Money is `Decimal`, never `float`.
   - `loans.py` never reads the clock; `today` is passed in.
   - No third-party dependencies.
   - Every bug fix starts with a failing test.
   - New fields on stored data need defaults, so old data files still load.
4. Add how to run one test, for example `python3 -m unittest tests.test_loans.FeeTests`.
5. Commit it: `git add CLAUDE.md && git commit -m "Add CLAUDE.md"`.
6. Run `/clear`, then test the memory: `What are the rules for handling money in this project?`

## Checkpoint

After `/clear`, Claude answers the money question from your `CLAUDE.md`, not by guessing. Compare your file with [answer-key/CLAUDE.md](../answer-key/CLAUDE.md); yours doesn't have to match.

## Tips

- Keep it short. A long file is read less carefully. Under a page is plenty here.
- When you catch yourself correcting Claude the same way twice, add the rule to `CLAUDE.md`.
- Personal preferences go in `~/.claude/CLAUDE.md`, not the project file.
