# Module 8: Review and ship

**Goal:** turn your work into commits a teammate can review, with messages that explain why.

## Exercise

1. Review before committing:

   > Review the uncommitted changes as a senior engineer on this team would. Check them against CLAUDE.md. List problems by severity. Don't fix anything.

   Fix what you agree with. For anything you reject, say why.

2. Ask for a commit message, then edit it:

   > Write a commit message for the staged changes: a short summary line, then why the change was made. Mention the issue ID.

   Commit yourself with `git commit`, or let Claude commit after you have read the message.

3. Look at the history: `!git log --oneline`. Every commit should make sense on its own.
4. If your team uses pull requests, ask Claude to draft the description: what changed, why, how it was tested, and what a reviewer should look at first. Opening the pull request stays your decision.

## Checkpoint

- `git log` shows separate commits for SHELF-1, SHELF-2, and the Claude Code setup (`CLAUDE.md`, settings, hook, skill, subagent).
- Each message says why, not only what.
- `python3 -m unittest` passes on your latest commit. The only commit where it should fail is the deliberate failing-test commit from Module 3, if you made one.

## Pitfalls

- Committing a diff you haven't read because "the tests pass". Tests only check what they check.
- Messages that restate the diff ("change >= to >"). Say why: "No late fee on the due date (SHELF-1)".
