#!/usr/bin/env python3
"""
Windows toast notification watcher.
Runs alongside server.py — watches for status changes and sends Windows toasts.
"""

import json
import os
import time
from pathlib import Path

STATUS_DIR = Path(os.environ.get("AGENT_MONITOR_DIR", Path.home() / ".agent-monitor"))
STATUS_DIR.mkdir(parents=True, exist_ok=True)

try:
    from winotify import Notification, audio
    HAS_WINOTIFY = True
except ImportError:
    HAS_WINOTIFY = False
    print("WARN: winotify not installed — no Windows toast notifications")
    print("      pip install winotify")


def send_toast(title, msg):
    if not HAS_WINOTIFY:
        print(f"[NOTIFY] {title}: {msg}")
        return
    toast = Notification(
        app_id="Agent Monitor",
        title=title,
        msg=msg,
        duration="short",
    )
    toast.set_audio(audio.Default, loop=False)
    toast.show()


def main():
    print(f"Notification watcher started — monitoring {STATUS_DIR}")
    prev_states = {}

    while True:
        for f in STATUS_DIR.glob("*.json"):
            try:
                data = json.loads(f.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, OSError):
                continue

            sid = data.get("session_id", f.stem)
            status = data.get("status", "")
            name = data.get("name", sid)
            prev = prev_states.get(sid)

            if prev and prev != status:
                if status == "waiting":
                    send_toast(f"Agent czeka: {name}", "Potrzebny Twój input")
                elif status == "done":
                    send_toast(f"Agent skończył: {name}", data.get("activity", ""))

            prev_states[sid] = status

        time.sleep(3)


if __name__ == "__main__":
    main()
