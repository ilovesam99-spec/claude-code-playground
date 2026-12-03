# New engineer onboarding course

A hands-on course that teaches engineers who are new to a team, or new to Claude Code, how to work with it day to day. We're sharing it as a starting point for teams who want to run their own onboarding.

## What this shows

Ten short modules, about six hours in total, all done in one small practice codebase with a real-looking backlog:

| # | Module | Practice |
| --- | --- | --- |
| 0 | Setup | Copy the project, learn the controls |
| 1 | Explore an unfamiliar codebase | Ask questions, check the answers |
| 2 | Project memory with `CLAUDE.md` | Write the team's rules down once |
| 3 | Fix a bug, test first | SHELF-1, with a failing test before the fix |
| 4 | Plan, then build a feature | SHELF-2, from a reviewed plan in plan mode |
| 5 | Permissions and settings | A shared `.claude/settings.json` |
| 6 | Hooks | Run the tests after every edit |
| 7 | Skills and subagents | A `/triage-issue` skill and a test-reviewer subagent |
| 8 | Review and ship | Review diffs, write commit messages that say why |
| 9 | Capstone | SHELF-3 on your own, end to end |

The course is built around three habits: give Claude a way to check its work, explore and plan before editing, and read every diff.

What's in the folder:

| Path | What it is |
| --- | --- |
| [`course/`](course/) | The modules. Start at [`course/README.md`](course/README.md) |
| [`practice-project/`](practice-project/) | Shelf, a small library loan tracker in plain Python, with three open issues in `ISSUES.md` |
| [`answer-key/`](answer-key/) | Reference `CLAUDE.md`, settings, hook, skill, subagent, and a patch that solves all three issues |
| [`facilitator-guide.md`](facilitator-guide.md) | How to run it with a group: schedule, what to watch for, how to adapt it |

## Demo

No recording. This is the kind of thing trainees see in Module 6, when an edit breaks a test and the hook sends the failure back to Claude:

```text
Tests fail after editing shelf/loans.py:
FAIL: test_checkout_sets_due_date_two_weeks_out (tests.test_loans.CheckoutTests...)
AssertionError: datetime.date(2026, 3, 9) != datetime.date(2026, 3, 16)
FAILED (failures=1)
```

## How it was built

- **Model:** written with Claude in Claude Code (2.1.335).
- **Prompt(s):** the whole request was one line, in Chinese: "建立一个公共工程新人训练课程。" ("Build a public onboarding course for new engineers.") Claude chose the scope, the practice project and the module order from there, following this repository's `CLAUDE.md` and entry template.
- **Transcript:** not shared.
- **Iterations:**
  - The practice project is standard-library Python so it runs anywhere with no install. It is small enough to read in Module 1 but has separate layers (rules, storage, CLI) so "where should this change go?" is a real question.
  - The SHELF-1 bug is an off-by-one in `days_overdue`. It was chosen because a lazy fix in `late_fee` also passes the obvious test, which gives Module 3 a real review point.
  - SHELF-2 adds a stored field, so trainees have to think about old data files, a common miss on real teams.
  - An early draft of Module 8 asked trainees to check that tests pass on every commit, which conflicts with the deliberate failing-test commit in Module 3. It now checks the latest commit only.
  - Module 6 first said nothing about writing tests first with the hook on. With the hook on, a new failing test is reported to Claude straight away, which can push it to change the code before the trainee has read the test, so the module now says to warn Claude in the prompt.
  - Checked: the practice tests pass (9); the reference patch applies to a fresh copy and all 17 tests pass; every CLI command in the modules gives the output the modules describe; the hook script was run by hand with sample hook input for a passing edit, a failing edit and a non-Python file; the commands, settings format, hook exit codes, skill and subagent file formats were checked against the public Claude Code docs. Not yet done: a full run-through by a trainee in a live session.

## Run it

**Requirements:**

- Claude Code, installed and signed in ([quickstart](https://code.claude.com/docs/en/quickstart)).
- Python 3.9 or later, and git.

No environment variables or configuration.

**Steps:**

1. Clone this repository and go to this folder:

   ```bash
   git clone https://github.com/anthropics/claude-code-playground.git
   cd claude-code-playground/claude-code/workflows/new-engineer-onboarding
   ```

2. Open [`course/README.md`](course/README.md) and start with Module 0, which copies the practice project to its own folder.
3. If you are leading a group, read [`facilitator-guide.md`](facilitator-guide.md) first.

## Notes / limitations

- Claude Code changes quickly. Keys, commands and file formats were checked against the docs at the time of writing; if something has moved, the linked docs pages are the source of truth.
- Timings are estimates for someone new to Claude Code. Experienced users finish much faster.
- Claude's answers vary between runs, so trainees will not see identical output. Checkpoints describe outcomes, not exact text.
- The hook runs the whole test suite on every Python edit. That is fine for this project and too slow for a large one; Module 6 says so.
- Permission rules are not a sandbox. Module 5 says so, but the course doesn't cover sandboxing or running in containers.
- The course doesn't cover MCP servers, headless use (`claude -p`), CI, or IDE integrations. Those make good follow-up modules.

## Dependencies

| Name | Version | License (SPDX) | Source |
| --- | --- | --- | --- |
| None | | | |

The practice project and hook use only the Python standard library.

## Third-party notices

Python is a registered trademark of the Python Software Foundation. Git is a trademark of Software Freedom Conservancy. Use of these names here is descriptive and implies no endorsement.

---

Shared as-is as part of claude-code-playground. Not an official Anthropic product; no support or maintenance is implied. See the root README and LICENSE.
