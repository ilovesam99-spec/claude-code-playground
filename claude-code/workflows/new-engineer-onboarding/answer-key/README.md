# Answer key

One version of each file people create in the course. Share these after a module, not before. Different results are fine if they pass the module's checkpoint.

| File | Module | Copy it to |
| --- | --- | --- |
| [CLAUDE.md](CLAUDE.md) | 2 | `CLAUDE.md` |
| [settings.json](settings.json) | 5, 6 | `.claude/settings.json` |
| [hooks/run_tests.py](hooks/run_tests.py) | 6 | `.claude/hooks/run_tests.py` |
| [skills/triage-issue/SKILL.md](skills/triage-issue/SKILL.md) | 7 | `.claude/skills/triage-issue/SKILL.md` |
| [agents/test-reviewer.md](agents/test-reviewer.md) | 7 | `.claude/agents/test-reviewer.md` |
| [reference-solution.patch](reference-solution.patch) | 3, 4, 9 | Apply to a fresh copy: `patch -p1 < reference-solution.patch` |

The patch fixes SHELF-1, adds `renew` (SHELF-2) and `history` (SHELF-3), and adds 8 tests, for 17 in total.
