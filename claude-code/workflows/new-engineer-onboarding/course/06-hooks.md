# Module 6: Hooks

**Goal:** the test suite runs automatically every time Claude edits a Python file, and failures go straight back to Claude.

`CLAUDE.md` asks Claude to do something. A hook makes it happen every time: it is a command Claude Code runs at a fixed point, such as after each file edit. Use hooks for anything that must happen without exception. See the [hooks guide](https://code.claude.com/docs/en/hooks-guide) and [reference](https://code.claude.com/docs/en/hooks).

## How this hook works

- Event: `PostToolUse`, after the `Edit` or `Write` tool runs.
- Input: JSON on stdin, including `tool_input.file_path`.
- Output: exit 0 to stay quiet. Exit 2 with a message on stderr to show the message to Claude. The edit has already happened, so Claude sees the failure and can fix it.

## Exercise

1. Copy the hook script into your project:

   ```bash
   mkdir -p .claude/hooks
   cp <course folder>/answer-key/hooks/run_tests.py .claude/hooks/
   ```

   Read it. It is about 40 lines. Make sure you understand when it exits 2.

2. Add a `hooks` block to `.claude/settings.json`. Use the one in [answer-key/settings.json](../answer-key/settings.json), or ask Claude to add it and compare.
3. Restart the session. Run `/hooks` to confirm the hook is loaded.
4. Test it by asking for a change that breaks a test:

   > Change LOAN_DAYS to 7.

   Watch the hook report the failing test, and Claude respond to it. Then undo with `Esc` `Esc` and rewind, or `!git checkout shelf/loans.py`.

5. Commit the hook and settings.

## Checkpoint

- Editing a `.py` file that breaks a test shows the failure to Claude without you asking.
- Editing a Markdown file runs nothing.

## Pitfalls

- Slow hooks. This one runs the whole suite, which is fine for 20 tests and wrong for 20,000. On a real project, run only the tests near the changed file, or move the check to a `Stop` hook that runs once per turn.
- A hook that always exits 2. Claude will try to fix something that isn't broken. Test the script by hand first: `echo '{"tool_input":{"file_path":"x.py"}}' | python3 .claude/hooks/run_tests.py; echo $?`
- Writing tests first. From now on, a new failing test triggers the hook, which is expected. Say so in the prompt (`the new tests should fail until the fix`), so Claude doesn't rush to change the code before you have read the test.
- Hooks run with your user's permissions. Read any hook script before adding it, as you would any script you run.
