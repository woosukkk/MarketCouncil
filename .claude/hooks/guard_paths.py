"""PreToolUse hook: keep Claude away from secrets and bulky generated files.

AGENTS.md says not to inspect `.env`, `venv/`, `results/`, caches or model
data unless required, and to avoid dependency changes. This hook enforces it:

- `.env` / `.env.*` (except `*.example`): always denied.
- `results/`, `vector_db*/`, `venv/`, `.venv/`, `__pycache__/`: user is asked.
- Lock files: editing asks the user; reading is fine.

Errors never block the tool call (the hook prints to stderr and exits 0).
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path, PurePath

ASK_DIRS = {"results", "venv", ".venv", "vector_db", "vector_db_bge_m3"}
LOCK_FILES = {"frontend/package-lock.json", "requirements/lock-windows.txt"}
EDIT_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit"}


def _target(tool_input: dict) -> str | None:
    for key in ("file_path", "notebook_path", "path"):
        value = tool_input.get(key)
        if isinstance(value, str) and value:
            return value
    return None


def _is_secret(name: str) -> bool:
    lowered = name.lower()
    if lowered.endswith(".example"):
        return False
    return lowered == ".env" or lowered.startswith(".env.")


def _decide(tool: str, raw_path: str, project_dir: Path, cwd: Path) -> tuple[str, str] | None:
    path = Path(raw_path)
    if not path.is_absolute():
        path = cwd / path
    path = Path(os.path.normpath(path))

    if _is_secret(path.name):
        return "deny", f"{path.name} holds API keys; AGENTS.md forbids reading or editing it."

    try:
        rel = PurePath(os.path.relpath(path, project_dir)).as_posix()
    except ValueError:  # different drive
        return None
    if rel.startswith(".."):
        return None

    parts = rel.split("/")
    if parts[0] in ASK_DIRS or "__pycache__" in parts:
        return "ask", f"{rel} is generated/bulky data; AGENTS.md says open it only when required."
    if tool in EDIT_TOOLS and rel in LOCK_FILES:
        return "ask", f"{rel} is a lock file; AGENTS.md says avoid dependency changes."
    return None


def main() -> int:
    try:
        payload = json.load(sys.stdin)
        tool = payload.get("tool_name", "")
        raw_path = _target(payload.get("tool_input") or {})
        if not raw_path:
            return 0
        cwd = Path(payload.get("cwd") or os.getcwd())
        project_dir = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2])
        decision = _decide(tool, raw_path, project_dir, cwd)
        if decision is None:
            return 0
        verdict, reason = decision
        json.dump(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": verdict,
                    "permissionDecisionReason": reason,
                }
            },
            sys.stdout,
        )
        return 0
    except Exception as error:  # never break the session over a hook bug
        print(f"guard_paths hook error: {error}", file=sys.stderr)
        return 0


if __name__ == "__main__":
    sys.exit(main())
