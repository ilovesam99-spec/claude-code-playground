#!/usr/bin/env python3
# Copyright 2026 Anthropic PBC
# SPDX-License-Identifier: Apache-2.0
"""PostToolUse hook: run the test suite after Claude edits a Python file.

Reads the hook input (JSON) on stdin. If the edited file is a .py file, runs
`python3 -m unittest` in the project folder. On failure, prints the tail of the
test output to stderr and exits 2, which shows it to Claude so it can fix the
problem. Any other file, or a passing run, exits 0 silently.
"""

import json
import os
import subprocess
import sys


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0

    path = (payload.get("tool_input") or {}).get("file_path", "")
    if not path.endswith(".py"):
        return 0

    project = os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd") or "."
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "-q"],
        cwd=project,
        capture_output=True,
        text=True,
        timeout=60,
    )
    if result.returncode == 0:
        return 0

    tail = "\n".join((result.stdout + result.stderr).strip().splitlines()[-30:])
    print(f"Tests fail after editing {path}:\n{tail}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
