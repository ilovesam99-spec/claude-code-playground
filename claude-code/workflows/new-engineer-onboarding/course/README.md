# Course outline

Ten modules, about six hours in total. Do them in order: each one builds on the files and habits from the one before. Every module has a goal, a short explanation, an exercise in the practice project, and a checkpoint you can verify yourself.

| # | Module | Time | You leave with |
| --- | --- | --- | --- |
| 0 | [Setup](00-setup.md) | 20 min | Claude Code running in your own copy of the practice project |
| 1 | [Explore an unfamiliar codebase](01-explore.md) | 30 min | A map of the project, built by asking questions |
| 2 | [Project memory with CLAUDE.md](02-project-memory.md) | 30 min | A `CLAUDE.md` that carries the team's rules |
| 3 | [Fix a bug, test first](03-fix-a-bug.md) | 40 min | SHELF-1 fixed, with a test that failed before the fix |
| 4 | [Plan, then build a feature](04-build-a-feature.md) | 50 min | SHELF-2 built from an approved plan |
| 5 | [Permissions and settings](05-permissions.md) | 30 min | A shared `.claude/settings.json` with allow, ask and deny rules |
| 6 | [Hooks](06-hooks.md) | 40 min | Tests that run on every edit, without asking |
| 7 | [Skills and subagents](07-skills-and-subagents.md) | 45 min | A `/triage-issue` skill and a test-reviewer subagent |
| 8 | [Review and ship](08-review-and-ship.md) | 30 min | Reviewed commits with clear messages |
| 9 | [Capstone](09-capstone.md) | 60 min | SHELF-3 done on your own, end to end |

Three habits run through every module:

1. **Give Claude a way to check its work.** A test, a command and its expected output, or a screenshot. Without one, you are the only check.
2. **Explore and plan before editing.** For anything bigger than a one-line change, read first, agree a plan, then edit.
3. **Read every diff.** You own what you commit, whoever typed it.
