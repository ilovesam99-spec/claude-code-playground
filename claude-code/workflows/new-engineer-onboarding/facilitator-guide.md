# Facilitator guide

Notes for running the course with a group. The course also works self-paced; this page is for whoever leads a cohort.

## Format

- **Group size:** 4 to 12. Larger groups work with a second facilitator.
- **Schedule:** two half-days.
  - Day 1: Modules 0 to 4. The core loop: explore, remember, fix, plan and build.
  - Day 2: Modules 5 to 9. Make it repeatable: permissions, hooks, skills, subagents, review, then the capstone.
- **Before day 1:** ask everyone to finish Module 0 at home, so the session starts with working installs. Keep 15 minutes for whoever couldn't.

## Running each module

1. Two to five minutes of explanation, using the module's opening paragraph. Demo one prompt live.
2. People work through the exercise, in pairs if possible. One drives, one reads every diff, and they swap each module.
3. Five minutes to share: one surprise, one correction someone had to make.

Pairs matter more than the content. Reading someone else's prompts is how habits spread.

## What to watch for

| You see | Say |
| --- | --- |
| Approving prompts without reading | "What did you just allow?" Then move them to Module 5's settings early. |
| One giant prompt with five requirements | "Split it. What is the first thing you'd check?" |
| Accepting a passing test suite without reading the diff | "Show me the line that fixes it." |
| Long, wandering sessions | "`/clear` between tasks. Put what you keep repeating in `CLAUDE.md`." |
| Claude edits a test to make it pass | Stop and discuss. This is the most important catch in the course. |
| Fighting Claude over the same thing three times | "Stop, rewind with `Esc` `Esc`, and write a better first prompt." |

## Answer key

[`answer-key/`](answer-key/) has one version of each file people create, plus a patch that solves SHELF-1 to SHELF-3. Share it after a module, not before. People's results should differ; the checkpoints say what matters.

To check a reference solution yourself:

```bash
cp -r practice-project /tmp/shelf-check && cd /tmp/shelf-check
patch -p1 < <course folder>/answer-key/reference-solution.patch
python3 -m unittest
```

## Adapting it to your team

The practice project is deliberately generic. Once the group has done it once, the best follow-up is to repeat Modules 1, 2 and 5 in your team's real repository: explore it, write its `CLAUDE.md`, and agree its shared settings together, then open a pull request for review.

Things to change for your team:

- Swap the issues in `ISSUES.md` for small, real ones from your backlog.
- Replace the rules in Module 2 with your team's real conventions.
- In Module 5, use your real build and test commands, and add deny rules for your secrets files.

## Common questions

- **"Is it cheating?"** No. The skills here are knowing what to ask for, how to check it, and when to stop. Module 9's reflection makes that visible.
- **"Why not let it run without prompts?"** You can, once settings and hooks give you checks you trust. Modules 5 and 6 are about earning that.
- **"The output differs from my neighbour's."** Expected. Claude's answers vary between runs. Compare against the checkpoints, not each other.
