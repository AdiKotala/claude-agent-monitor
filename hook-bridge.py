#!/usr/bin/env python3
"""
Hook bridge for Claude Code → Agent Monitor.

Called by Claude Code hooks (PreToolUse, PostToolUse, Stop, Notification).
Reads hook input from stdin (JSON) and writes session status.

Claude Code hooks pass JSON on stdin with structure:
  { "session_id": "...", "tool_name": "...", "tool_input": {...},
    "permission_mode": "...", "cwd": "...", ... }
"""

import json
import os
import sys
import time
from pathlib import Path

STATUS_DIR = Path(os.environ.get("AGENT_MONITOR_DIR", Path.home() / ".agent-monitor"))
STATUS_DIR.mkdir(parents=True, exist_ok=True)

# Derive a stable session name from CWD
CWD = os.getcwd()
TASK_DIR = os.path.basename(CWD)


def get_session_id():
    """Use WT_SESSION (Windows Terminal tab ID) or fallback to PID-based."""
    wt = os.environ.get("WT_SESSION", "")
    if wt:
        return wt[:8]
    return f"pid-{os.getppid()}"


def update_status(sid, **fields):
    fpath = STATUS_DIR / f"{sid}.json"
    data = {}
    if fpath.exists():
        try:
            data = json.loads(fpath.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            pass

    now = time.time()
    if "started_at" not in data:
        data["started_at"] = now
    data["session_id"] = sid
    data["updated_at"] = now
    data["duration_seconds"] = int(now - data["started_at"])
    data.update(fields)
    fpath.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def read_hook_input():
    """Read JSON from stdin if available."""
    try:
        if not sys.stdin.isatty():
            return json.load(sys.stdin)
    except (json.JSONDecodeError, OSError):
        pass
    return {}


def friendly_tool_name(tool):
    """Make tool names more readable."""
    names = {
        "Bash": "Terminal",
        "Read": "Czyta plik",
        "Write": "Pisze plik",
        "Edit": "Edytuje plik",
        "Grep": "Szuka w kodzie",
        "Glob": "Szuka plików",
        "WebSearch": "Szuka w internecie",
        "WebFetch": "Pobiera stronę",
        "Agent": "Sub-agent",
    }
    return names.get(tool, tool)


def summarize_tool_input(tool_name, tool_input):
    """Extract a short human-readable summary of what the tool is operating on."""
    if not tool_input:
        return ""
    if tool_name == "Bash":
        cmd = tool_input.get("command", "")
        return cmd[:80] + ("..." if len(cmd) > 80 else "")
    elif tool_name in ("Read", "Write", "Edit"):
        fp = tool_input.get("file_path", "")
        return os.path.basename(fp) if fp else ""
    elif tool_name == "Grep":
        pattern = tool_input.get("pattern", "")
        return f"/{pattern}/"
    elif tool_name == "Glob":
        return tool_input.get("pattern", "")
    elif tool_name == "Agent":
        return tool_input.get("description", "")[:50]
    elif tool_name in ("WebFetch", "WebSearch"):
        return tool_input.get("url", tool_input.get("query", ""))[:60]
    return ""


def friendly_mode(mode):
    """Short label for permission_mode."""
    return {
        "plan": "plan",
        "default": "",
        "acceptEdits": "auto-edit",
        "dontAsk": "auto",
        "bypassPermissions": "yolo",
    }.get(mode, mode)


def main():
    if len(sys.argv) < 2:
        return

    event = sys.argv[1]  # pre-tool, post-tool, stop, waiting, idle
    sid = get_session_id()
    hook_data = read_hook_input()
    tool = hook_data.get("tool_name", "")
    tool_input = hook_data.get("tool_input", {})
    permission_mode = hook_data.get("permission_mode", "")
    cwd = hook_data.get("cwd", CWD)
    wt_session = os.environ.get("WT_SESSION", "")

    # Derive tool detail
    tool_detail = summarize_tool_input(tool, tool_input)

    # Build activity string: "Czyta plik: config.py" or just "Terminal..."
    if tool_detail:
        activity = f"{friendly_tool_name(tool)}: {tool_detail}"
    elif tool:
        activity = f"{friendly_tool_name(tool)}..."
    else:
        activity = ""

    # Read task name from /tmp/claude-task-* if available
    task_file = Path(f"/tmp/claude-task-{sid}")
    task_name = ""
    if task_file.exists():
        try:
            task_name = task_file.read_text(encoding="utf-8").strip()
        except OSError:
            pass

    # Set WT tab title to agent name (helps identify tabs visually)
    tab_title = task_name or os.path.basename(cwd) or TASK_DIR
    if tab_title and wt_session:
        sys.stderr.write(f"\033]0;{tab_title}\007")

    # Common fields for all events
    common = dict(
        name=task_name or os.path.basename(cwd) or TASK_DIR,
        task=task_name,
        cwd=cwd,
        wt_session=wt_session,
        permission_mode=permission_mode,
        tool_name=tool,
        tool_detail=tool_detail,
    )

    if event == "pre-tool":
        update_status(sid, status="working", activity=activity, **common)

    elif event == "post-tool":
        update_status(sid, status="working", activity=activity, **common)

    elif event == "stop":
        update_status(sid, status="done", activity="Zakończono", **common)

    elif event == "waiting":
        update_status(sid, status="waiting", activity="Czeka na zgodę", **common)

    elif event == "idle":
        update_status(sid, status="idle", activity="Skończył, czeka", **common)


if __name__ == "__main__":
    main()
