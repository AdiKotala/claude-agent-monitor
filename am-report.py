#!/usr/bin/env python3
"""
am-report — CLI to report agent status to the Agent Monitor dashboard.

Usage:
  python am-report.py --sid my-agent --name "Ads analysis" --status working --activity "Querying BigQuery"
  python am-report.py --sid my-agent --status waiting
  python am-report.py --sid my-agent --status done
"""

import argparse
import json
import os
import time
from pathlib import Path

STATUS_DIR = Path(os.environ.get("AGENT_MONITOR_DIR", Path.home() / ".agent-monitor"))
STATUS_DIR.mkdir(parents=True, exist_ok=True)


def report(sid, name=None, status=None, task=None, activity=None):
    fpath = STATUS_DIR / f"{sid}.json"

    # Load existing data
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

    if name is not None:
        data["name"] = name
    if status is not None:
        data["status"] = status
    if task is not None:
        data["task"] = task
    if activity is not None:
        data["activity"] = activity

    fpath.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"OK: {sid} -> {data.get('status', '?')}")


def main():
    p = argparse.ArgumentParser(description="Report agent status to Agent Monitor")
    p.add_argument("--sid", required=True, help="Session ID (unique per agent)")
    p.add_argument("--name", help="Display name for the agent")
    p.add_argument("--status", choices=["working", "waiting", "idle", "done"], help="Agent status")
    p.add_argument("--task", help="Current task description")
    p.add_argument("--activity", help="What the agent is doing right now")
    args = p.parse_args()
    report(args.sid, args.name, args.status, args.task, args.activity)


if __name__ == "__main__":
    main()
