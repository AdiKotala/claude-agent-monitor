"""
Agent Monitor v2 — dashboard for Claude Code sessions + task tracking.
Reads session status from hooks, tasks from WEEKLY.md, serves web UI.
"""

import json
import os
import re
import subprocess
import time
from pathlib import Path

from flask import Flask, jsonify, render_template, request

STATUS_DIR = Path(os.environ.get("AGENT_MONITOR_DIR", Path.home() / ".agent-monitor"))
STATUS_DIR.mkdir(parents=True, exist_ok=True)

WEEKLY_PATH = Path(os.environ.get("WEEKLY_MD_PATH",
    Path.home() / "Desktop" / "Claude" / "WEEKLY.md"))

app = Flask(__name__, template_folder="templates", static_folder="static")

STALE_AFTER = 300         # 5 min no update → stale
AUTO_DELETE_AFTER = 1800  # 30 min stale/done → auto-delete

# ---------------------------------------------------------------------------
# Sessions
# ---------------------------------------------------------------------------

def read_sessions():
    """Read all session status files from STATUS_DIR."""
    sessions = []
    now = time.time()
    for f in STATUS_DIR.glob("*.json"):
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
            age = now - data.get("updated_at", 0)
            if age > STALE_AFTER:
                data["status"] = "stale"
            if age > AUTO_DELETE_AFTER and data.get("status") in ("stale", "done"):
                try:
                    f.unlink()
                except OSError:
                    pass
                continue
            data["age_seconds"] = int(age)
            data["file"] = f.name
            sessions.append(data)
        except (json.JSONDecodeError, OSError):
            continue
    order = {"working": 0, "waiting": 1, "idle": 2, "done": 3, "stale": 4}
    sessions.sort(key=lambda s: (order.get(s.get("status", "stale"), 9), -s.get("updated_at", 0)))
    return sessions


# ---------------------------------------------------------------------------
# WEEKLY.md parser
# ---------------------------------------------------------------------------

_tasks_cache = {"mtime": 0, "data": []}

def parse_weekly():
    """Parse WEEKLY.md into structured task list. Cached by file mtime."""
    if not WEEKLY_PATH.exists():
        return []

    mtime = WEEKLY_PATH.stat().st_mtime
    if mtime == _tasks_cache["mtime"]:
        return _tasks_cache["data"]

    text = WEEKLY_PATH.read_text(encoding="utf-8")
    tasks = []

    # Split into sections by ## headers
    sections = re.split(r'^## ', text, flags=re.MULTILINE)

    for section in sections:
        if not section.strip():
            continue
        header_line = section.split("\n")[0].strip()
        body = "\n".join(section.split("\n")[1:])

        # Determine section type
        if header_line.startswith("Done"):
            _parse_done_section(body, tasks)
        elif header_line.startswith("Aktywne"):
            _parse_h3_section(body, tasks, "active", "IN PROGRESS")
        elif header_line.startswith("Do zrobienia"):
            _parse_h3_section(body, tasks, "todo", "TODO")
        elif header_line.startswith("Blocked"):
            _parse_h3_section(body, tasks, "blocked", "BLOCKED")
        elif header_line.startswith("Ongoing"):
            _parse_ongoing_section(body, tasks)

    _tasks_cache["mtime"] = mtime
    _tasks_cache["data"] = tasks
    return tasks


def _parse_done_section(body, tasks):
    for line in body.split("\n"):
        m = re.match(r'- \[x\] \*\*(.+?)\*\*\s*[—–-]\s*(.*)', line)
        if m:
            tasks.append({
                "name": m.group(1).strip(),
                "status": "DONE",
                "section": "done",
                "jira": _extract_jira(line),
                "folder": _extract_folder(line),
                "description": m.group(2).strip()[:120],
            })


def _parse_h3_section(body, tasks, section, default_status):
    # Split by ### headers
    blocks = re.split(r'^### ', body, flags=re.MULTILINE)
    for block in blocks:
        if not block.strip():
            continue
        lines = block.split("\n")
        header = lines[0]

        # Extract name and inline status: "[ ] Name `STATUS` ★ deadline"
        hm = re.match(r'\[[ x]\]\s+(.+?)(?:\s*`([^`]+)`)?(?:\s*★.*)?$', header)
        if not hm:
            continue

        name = hm.group(1).strip()
        status = hm.group(2) or default_status

        rest = "\n".join(lines[1:])
        jira = _extract_jira(rest)
        folder = _extract_folder(rest)

        # Get first meaningful description line
        desc = ""
        for ln in lines[1:]:
            ln = ln.strip()
            if ln and not ln.startswith("**Jira") and not ln.startswith("**Gdzie"):
                desc = ln.lstrip("- ").strip()[:120]
                break

        tasks.append({
            "name": name,
            "status": status,
            "section": section,
            "jira": jira,
            "folder": folder,
            "description": desc,
        })


def _parse_ongoing_section(body, tasks):
    for line in body.split("\n"):
        m = re.match(r'- \*\*(.+?)\*\*\s*[—–-]\s*(.*)', line)
        if m:
            name = m.group(1).strip()
            desc = m.group(2).strip()
            folder = _extract_folder(line)
            # Try to extract folder hint from description like "checkery/" or "zadania/"
            if not folder:
                fm = re.search(r'((?:checkery|zadania)/[\w-]+/?)', desc)
                if fm:
                    folder = fm.group(1)
            tasks.append({
                "name": name,
                "status": "ONGOING",
                "section": "ongoing",
                "jira": _extract_jira(line),
                "folder": folder,
                "description": desc[:120],
            })


def _extract_jira(text):
    m = re.search(r'(PAT-\d+)', text)
    return m.group(1) if m else ""


def _extract_folder(text):
    m = re.search(r'`(zadania/[^`/]+/?)`', text)
    if m:
        return m.group(1)
    m = re.search(r'`(checkery/[^`/]+/?)`', text)
    return m.group(1) if m else ""


def link_tasks_to_sessions(tasks, sessions):
    """Match tasks to active agent sessions by folder name or task name."""
    for task in tasks:
        task["agent_session_id"] = None
        task["agent_status"] = None
        folder = task.get("folder", "")
        task_name = task.get("name", "").lower()

        for s in sessions:
            s_name = (s.get("name", "") or "").lower()
            s_cwd = (s.get("cwd", "") or "").lower().replace("\\", "/")

            matched = False
            if folder:
                stem = folder.rstrip("/").split("/")[-1].lower()
                if stem in s_name or stem in s_cwd:
                    matched = True
            # Fallback: match by task name (e.g. "ads-monitor" in session name)
            if not matched and task_name:
                # Normalize: "ads-monitor" matches session name "ads-monitor"
                slug = task_name.replace(" ", "-").lower()
                if slug == s_name or slug in s_cwd:
                    matched = True

            if matched:
                task["agent_session_id"] = s.get("session_id")
                task["agent_status"] = s.get("status")
                break
    return tasks


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.route("/")
def index():
    return render_template("dashboard.html")


@app.route("/api/sessions")
def api_sessions():
    return jsonify(read_sessions())


@app.route("/api/tasks")
def api_tasks():
    tasks = parse_weekly()
    sessions = read_sessions()
    linked = link_tasks_to_sessions(tasks, sessions)
    return jsonify(linked)


@app.route("/api/dismiss/<session_id>", methods=["POST"])
def dismiss_session(session_id):
    """Remove a finished/stale session file."""
    target = STATUS_DIR / f"{session_id}.json"
    if target.exists():
        target.unlink()
        return jsonify({"ok": True})
    return jsonify({"ok": False}), 404


@app.route("/api/focus-terminal", methods=["POST"])
def focus_terminal():
    """Bring Windows Terminal to foreground, maximized, and try to focus the right tab."""
    data = request.get_json(silent=True) or {}
    session_id = data.get("session_id", "")

    # Step 1: Activate and maximize WT window.
    # WScript.Shell.AppActivate works from background processes (unlike SetForegroundWindow).
    ps_maximize = '''
$wt = Get-Process -Name WindowsTerminal -ErrorAction SilentlyContinue | Select-Object -First 1
if ($wt) {
    $shell = New-Object -ComObject WScript.Shell
    # AppActivate by PID — works from background processes
    $shell.AppActivate($wt.Id) | Out-Null
    Start-Sleep -Milliseconds 150
    # Send Alt+Space then X to maximize via system menu (works reliably)
    $shell.SendKeys("% x")
}
'''
    try:
        subprocess.run(
            ["powershell.exe", "-NoProfile", "-Command", ps_maximize],
            timeout=5, capture_output=True
        )
    except Exception:
        pass

    # Step 2: Try to focus the right tab by matching session name
    # Look up the session to find its name/cwd for tab matching
    if session_id:
        session_file = STATUS_DIR / f"{session_id}.json"
        if session_file.exists():
            try:
                sdata = json.loads(session_file.read_text(encoding="utf-8"))
                # Use CWD basename as likely tab title
                cwd = sdata.get("cwd", "")
                tab_hint = os.path.basename(cwd) if cwd else sdata.get("name", "")
                if tab_hint:
                    # wt CLI: try focus-tab by iterating (best effort)
                    # WT doesn't support focus by title, but we store wt_session
                    pass
            except (json.JSONDecodeError, OSError):
                pass

    return jsonify({"ok": True})


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print(f"Agent Monitor v2 — dashboard at http://localhost:5111")
    print(f"Status dir: {STATUS_DIR}")
    print(f"WEEKLY.md:  {WEEKLY_PATH}")
    app.run(host="127.0.0.1", port=5111, debug=False)
