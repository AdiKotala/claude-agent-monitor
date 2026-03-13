# Claude Agent Monitor

Lightweight web dashboard for monitoring multiple Claude Code sessions on Windows.

Built with hooks — knows **instantly** when an agent needs your input, not by guessing from file timestamps.

![Dashboard](https://img.shields.io/badge/status-active-green) ![Python](https://img.shields.io/badge/python-3.10+-blue) ![Platform](https://img.shields.io/badge/platform-Windows%2011-lightgrey)

## What it does

- **Left panel**: Tasks from your `WEEKLY.md` file (or any markdown task tracker)
- **Right panel**: Live agent session cards with status, current tool, and permission mode
- **Instant notifications**: Windows toast + custom sounds when an agent finishes or needs approval
- **Task-agent linking**: Automatically matches tasks to running agents by folder name
- **Terminal focus**: One-click to bring Windows Terminal to front

## Why not just use [Stargx/claude-code-dashboard](https://github.com/Stargx/claude-code-dashboard)?

Stargx reads JSONL session logs and *guesses* status from timestamps. This works for token/cost tracking but is slow for detecting "agent is waiting for input" — it can take 15+ seconds.

Agent Monitor uses **Claude Code hooks** which fire immediately. You get:
- Instant "waiting for approval" detection (not ~15s delay)
- Permission mode visibility (plan / auto-edit / yolo)
- Tool-level detail ("Reading: config.py", not just "active")
- Custom sound alerts (configurable per event type)

The trade-off: hooks require a one-time setup in `~/.claude/settings.json`, while Stargx works out of the box. Both can run side by side.

## Quick start

```bash
# 1. Clone
git clone https://github.com/AdiKotala/claude-agent-monitor.git
cd claude-agent-monitor

# 2. Install
pip install -r requirements.txt

# 3. Add hooks to ~/.claude/settings.json (see settings-with-hooks.json for template)
#    Replace /path/to/ with the actual path to hook-bridge.py

# 4. Run
python server.py
# Dashboard at http://localhost:5111
```

## Setup hooks

Add these to your `~/.claude/settings.json` under `"hooks"`. Replace `/path/to/` with the actual path where you cloned this repo:

```json
{
  "hooks": {
    "Notification": [
      {
        "matcher": "permission_prompt",
        "hooks": [{ "type": "command", "command": "python /path/to/hook-bridge.py waiting", "async": true }]
      },
      {
        "matcher": "idle_prompt",
        "hooks": [{ "type": "command", "command": "python /path/to/hook-bridge.py idle", "async": true }]
      }
    ],
    "PreToolUse": [
      {
        "hooks": [{ "type": "command", "command": "python /path/to/hook-bridge.py pre-tool", "async": true }]
      }
    ],
    "Stop": [
      {
        "hooks": [{ "type": "command", "command": "python /path/to/hook-bridge.py stop", "async": true }]
      }
    ]
  }
}
```

**Important**: New/restarted Claude Code sessions will pick up the hooks. Already running sessions won't — restart them.

## Task tracking

The dashboard reads tasks from a markdown file (default: `~/Desktop/Claude/WEEKLY.md`). Set a custom path:

```bash
WEEKLY_MD_PATH=/path/to/your/tasks.md python server.py
```

Expected format:

```markdown
## Aktywne / This week
### [ ] Task name `IN PROGRESS`
**Jira:** PAT-1234 | **Folder:** `tasks/my-task/`
Some description

## To do
### [ ] Another task `TODO`

## Ongoing
- **background-job** — runs daily
```

Tasks auto-link to agents when the task folder matches the agent's working directory.

## Sounds (optional)

Place `.mp3` files in `~/.claude/sounds/` and configure `notify.ps1` for custom alerts on headphones vs speakers. See `notify.py` for the watcher that sends Windows toast notifications.

## Architecture

```
Claude Code hooks (PreToolUse / Stop / Notification)
  --> hook-bridge.py --> JSON files in ~/.agent-monitor/
  --> server.py (Flask) reads JSONs + parses WEEKLY.md
  --> dashboard.html polls /api/sessions + /api/tasks
```

No database, no build step, no external services. Everything runs on localhost.

## API

| Endpoint | Method | Description |
|---|---|---|
| `/api/sessions` | GET | All active agent sessions |
| `/api/tasks` | GET | Tasks parsed from WEEKLY.md, linked to sessions |
| `/api/dismiss/<id>` | POST | Remove a finished/stale session |
| `/api/focus-terminal` | POST | Bring Windows Terminal to foreground |

## What each hook captures

| Field | Source | Example |
|---|---|---|
| `status` | Hook event type | `working`, `waiting`, `idle`, `done` |
| `permission_mode` | Hook stdin JSON | `default`, `plan`, `acceptEdits` |
| `tool_name` | Hook stdin JSON | `Bash`, `Read`, `Edit`, `Grep` |
| `tool_detail` | Parsed from tool_input | `config.py`, `npm test`, `/pattern/` |
| `cwd` | Hook stdin JSON | `/home/user/project` |

## License

MIT
