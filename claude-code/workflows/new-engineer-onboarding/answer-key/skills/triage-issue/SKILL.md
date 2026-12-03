---
name: triage-issue
description: Turn an issue from ISSUES.md into a reproduction and a short plan. Use when asked to triage or start work on an issue such as SHELF-2.
disable-model-invocation: true
---

Triage issue $ARGUMENTS from ISSUES.md. Do not change any code.

1. Read the issue in ISSUES.md. If it does not exist, say so and stop.
2. Find the code involved. Name the files and functions.
3. For a bug, reproduce it with the CLI using `--data` pointing at a temporary file and `--today`. Show the command and its output.
4. List what is unclear in the issue, as questions for the person who filed it.
5. Propose a plan: the tests to add first, then the code changes, in order. Keep it under 15 lines.
