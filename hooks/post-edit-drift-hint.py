#!/usr/bin/env python3
"""PostToolUse hook for Claude Code. Silent unless the project has `ontology/`. Never blocks.

An edited ontology file is checked at once. The first code edit of a session brings one
reminder to run check-drift. Plain stdout does not reach the model, so messages are sent as
`additionalContext`.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

IGNORED_PARTS = {".git", "node_modules", "target", ".venv", "__pycache__", "dist", "build"}
NOT_CODE = {".md", ".txt", ".png", ".jpg", ".svg", ".lock"}
CHECKER = Path(__file__).resolve().parent.parent / "skills/review-concepts/scripts/check_ontology.py"


def first_time(session_id: str) -> bool:
    """Return True once per session, using an empty marker file in the temp directory."""
    safe_id = re.sub(r"[^A-Za-z0-9_-]", "", session_id)
    if not safe_id:
        return True
    marker = Path(tempfile.gettempdir()) / f"lightweight-ontology-{safe_id}"
    try:
        marker.touch(exist_ok=False)
    except FileExistsError:
        return False
    except OSError:
        return True
    return True


def message_for(payload: dict) -> str | None:
    """Return the message for this edit, or None when there is nothing to say."""
    project = Path(os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd") or Path.cwd()).resolve()
    ontology = project / "ontology"
    raw_path = (payload.get("tool_input") or {}).get("file_path")
    if not raw_path or not ontology.is_dir():
        return None
    try:
        rel = (project / raw_path).resolve().relative_to(project)
    except ValueError:
        return None
    if IGNORED_PARTS.intersection(rel.parts):
        return None

    if rel.parts[0] == "ontology":
        if rel.suffix != ".md":
            return None
        result = subprocess.run(
            [sys.executable, str(CHECKER), str(ontology)], capture_output=True, text=True, check=False
        )
        problems = [line for line in (result.stdout + result.stderr).splitlines() if not line.startswith("OK")]
        return f"Ontology check after editing {rel}:\n" + "\n".join(problems) if problems else None

    if rel.suffix.lower() in NOT_CODE or not first_time(str(payload.get("session_id") or "")):
        return None
    return (
        "This project has an ontology/ folder. If this session's code changes affect a rule, state, "
        "or action described there, run the ontology:check-drift skill before finishing."
    )


def main() -> int:
    """Read the hook payload and print the message as JSON, if there is one."""
    try:
        message = message_for(json.load(sys.stdin))
    except (ValueError, AttributeError, OSError):
        return 0
    if message:
        output = {"hookEventName": "PostToolUse", "additionalContext": message}
        print(json.dumps({"hookSpecificOutput": output}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
