# Module 7: Skills and subagents

**Goal:** a `/triage-issue` skill for a task the team repeats, and a `test-reviewer` subagent that reviews tests with a fresh context.

- A **skill** is a saved set of instructions in `.claude/skills/<name>/SKILL.md`. You run it with `/<name>`, and Claude can also use it when it fits, unless you turn that off. See [skills](https://code.claude.com/docs/en/skills).
- A **subagent** is a helper with its own context window, its own instructions and a limited set of tools, defined in `.claude/agents/<name>.md`. It does a side task and reports back a summary, so your main conversation stays focused. See [subagents](https://code.claude.com/docs/en/sub-agents).

## Exercise A: a skill

1. Create `.claude/skills/triage-issue/SKILL.md`. Start from [answer-key/skills/triage-issue/SKILL.md](../answer-key/skills/triage-issue/SKILL.md) and change one step to suit how you like to work.
2. Restart the session and run `/triage-issue SHELF-3`. `$ARGUMENTS` in the file becomes `SHELF-3`.
3. Check: it found the files, listed questions about the issue, and changed nothing (`git status` is clean).

## Exercise B: a subagent

1. Create `.claude/agents/test-reviewer.md` from [answer-key/agents/test-reviewer.md](../answer-key/agents/test-reviewer.md). Note the `tools` line: it can read and run commands but has no edit tool.
2. Ask: `Use the test-reviewer subagent to review the tests for SHELF-2.` (Point it at your SHELF-2 commit, for example with `git show HEAD~1` in the prompt, if the change is already committed.)
3. Read its report. Act on one suggestion, or explain why you won't.

You can also run `/agents` to create and manage subagents interactively.

## When to use which

| You want | Use |
| --- | --- |
| Rules for every session | `CLAUDE.md` |
| Something that must always happen | A hook |
| A repeatable procedure you start | A skill |
| A side task that would clutter your context, or a second opinion | A subagent |

## Checkpoint

- `/triage-issue SHELF-3` gives a plan without editing files.
- The test-reviewer report names at least one test by name.

## Pitfalls

- Skills that are really one-off prompts. Write one when you have done the same thing three times.
- Giving a reviewer subagent edit tools. A reviewer that can change the code is no longer an independent check.
