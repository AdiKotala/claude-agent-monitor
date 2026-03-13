# Hooks to add to ~/.claude/settings.json

See `settings-with-hooks.json` for the full template.

Replace `/path/to/` with the actual path to your cloned `hook-bridge.py`.

## Events captured

| Hook event | Bridge argument | Dashboard status |
|---|---|---|
| `Notification.permission_prompt` | `waiting` | Yellow — agent needs your approval |
| `Notification.idle_prompt` | `idle` | Grey — agent finished, waiting for next prompt |
| `PreToolUse` | `pre-tool` | Green — agent is working (shows tool name + detail) |
| `Stop` | `stop` | Grey — session ended |

All hooks should be `"async": true` to avoid slowing down Claude Code.
