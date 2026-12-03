# Module 5: Permissions and settings

**Goal:** a project `.claude/settings.json` that lets routine commands run without prompts, asks before risky ones, and blocks what should never happen.

By now you have approved `python3 -m unittest` many times. Prompts protect you, but too many teach you to click yes without reading. The fix is to decide once, in a file the team reviews. See [permissions](https://code.claude.com/docs/en/permissions) and [settings](https://code.claude.com/docs/en/settings).

## Where settings live

| File | Who it is for | In git? |
| --- | --- | --- |
| `.claude/settings.json` | The whole team, for this project | Yes |
| `.claude/settings.local.json` | You, for this project | No |
| `~/.claude/settings.json` | You, for every project | No |

## Exercise

1. Run `/permissions` to see what you have approved so far.
2. Create `.claude/settings.json` with three lists:
   - **allow:** running the tests, running the CLI, and read-only git commands (`git status`, `git diff`, `git log`).
   - **ask:** `git push`.
   - **deny:** reading `.env` files, and `rm -rf`.

   You can ask Claude to write it: `Create .claude/settings.json that allows running the tests and the CLI and read-only git commands, asks before git push, and denies reading .env files and rm -rf.` Then read every rule it wrote.

3. Restart the session (`/exit`, then `claude`) and check:
   - `Run the tests` runs with no prompt.
   - `/permissions` lists your allow, ask and deny rules.
   - `Create a file .env with FOO=bar, then open it with the Read tool` is refused at the read.
   - Now ask it to show the file with `cat`. Notice what happens: `Read(./.env)` covers Claude's file tools, not every shell command. That is the point of the next pitfall.
4. Commit the file.

## Checkpoint

Compare with the `permissions` block in [answer-key/settings.json](../answer-key/settings.json).

## Pitfalls

- Allowing broad patterns such as `Bash(python3 *)`. That allows any Python, including `python3 -c` with anything in it. Keep rules as narrow as the commands you actually run.
- Treating deny rules as a sandbox. They block matching tool calls; they don't stop a script you allowed from doing something else. For a hard boundary, use an isolated environment.
- Putting personal choices in the shared file. Those go in `settings.local.json`.
