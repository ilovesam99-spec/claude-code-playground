# Module 0: Setup

**Goal:** Claude Code running in your own copy of the practice project, with a clean git history so every change is easy to see and undo.

## Steps

1. Install Claude Code and sign in, following the [quickstart](https://code.claude.com/docs/en/quickstart). Check it works:

   ```bash
   claude --version
   ```

2. From this course's folder (`new-engineer-onboarding/`), copy the practice project somewhere outside this repository and put it under git:

   ```bash
   cp -r practice-project ~/shelf-training
   cd ~/shelf-training
   git init -q && git add . && git commit -qm "Starting point"
   python3 -m unittest
   ```

   The tests should pass (9 tests, `OK`).

3. Start a session in that folder:

   ```bash
   claude
   ```

4. Learn the controls you will use all day. Try each one now:

   | Key or command | What it does |
   | --- | --- |
   | `Enter` | Send the prompt |
   | `Esc` | Stop Claude mid-turn. Nothing is lost; you can redirect |
   | `Esc` `Esc` (empty prompt) | Rewind the conversation and code to an earlier point |
   | `Shift+Tab` | Cycle permission modes, including plan mode |
   | `@` + path | Mention a file so Claude reads it |
   | `!` + command | Run a shell command yourself, in the session |
   | `/clear` | Start a fresh conversation (do this between unrelated tasks) |
   | `/help` | List every command |

## Checkpoint

- `git log --oneline` shows one commit.
- In the session, `!python3 -m unittest` prints `OK`.

## Pitfalls

- Working inside the course folder. Copy the project out first, so you can reset it with `git checkout .` or start over with a fresh copy.
