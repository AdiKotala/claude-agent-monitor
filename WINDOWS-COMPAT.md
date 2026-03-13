# Windows 11 Compatibility Audit — Claude Code Monitoring Dashboards

Date: 2026-03-13

---

## Summary Table

| # | Tool | Verdict | Stars | Last commit | Tech stack |
|---|------|---------|-------|-------------|------------|
| 1 | Stargx/claude-code-dashboard | **WORKS** | 4 | 2026-01-06 | Node.js, Express |
| 2 | hoangsonww/Claude-Code-Agent-Monitor | **PROBABLY works** | 8 | 2025-01-09 | Node.js, React, SQLite |
| 3 | disler/claude-code-hooks-multi-agent-observability | **PROBABLY works** | 1.3k | 2025-01-11 | Bun/Node, Vue 3, Python hooks |
| 4 | Claudine (salam/claudine) | **WORKS** | 6 | active | VS Code extension (Svelte) |
| 5 | Vibe Kanban (BloopAI) | **PROBABLY works (with issues)** | 23.1k | 2026-03-11 | Rust + TypeScript |
| 6 | claude-code-studio (Lexus2016) | **WORKS** | 67 | 2026-01-08 | Node.js, Express, SQLite |
| 7 | Mission Control (builderz-labs) | **Linux/macOS only** | 2.4k | 2026-01-09 | Next.js, SQLite |
| 8 | ccusage (ryoppippi) | **PROBABLY works (with issues)** | 11.5k | 2026-03-10 | TypeScript (npx) |
| 9 | ksred dashboard | **UNKNOWN** (no public repo found) | N/A | N/A | Go + React (blog post only) |
| 10 | onikan27/claude-code-monitor | **macOS only** | 210 | active | Node.js, AppleScript |

---

## Detailed Verdicts

### 1. Stargx/claude-code-dashboard — WORKS on Windows

- **README explicitly states:** "Cross-platform — Windows, macOS, and Linux"
- Tech: Node.js + Express + chokidar (all cross-platform)
- Only 2 production dependencies (express, chokidar)
- No platform-specific code (no osascript, no shell scripts)
- No Docker required — just `npm install && npm start`
- Zero Windows issues on GitHub tracker
- **Caveat:** Only 4 stars, single developer. Lightweight but may lack features.
- **Verdict confidence:** HIGH

### 2. hoangsonww/Claude-Code-Agent-Monitor — PROBABLY works

- No explicit platform claims in README, but tech stack is fully cross-platform
- Node.js + React + Express + SQLite + WebSocket — all work on Windows
- Docker deployment option available (works on Docker Desktop for Windows)
- Hooks integration uses Python (>= 3.6) — also cross-platform
- No macOS-specific dependencies found
- No Windows issues reported on GitHub
- **Caveat:** Last commit Jan 2025 — over a year old, may not work with current Claude Code hook format. 8 stars.
- **Verdict confidence:** MEDIUM (untested on Windows, but no technical blockers visible)

### 3. disler/claude-code-hooks-multi-agent-observability — PROBABLY works

- No platform restrictions mentioned in README
- Server: Bun (TypeScript) — Bun runs on Windows since v1.0
- Client: Vue 3 + Vite — cross-platform
- Hooks: Python with `uv` package manager — uv has Windows support
- No osascript, iTerm2, or pbcopy usage found
- No Windows issues in GitHub tracker
- Uses `just` command runner (optional) — has Windows support
- 1.3k stars — well-regarded project
- **Caveat:** Uses Bun which is less battle-tested on Windows than Node.js. May need to swap `bun` for `npm`/`node` in start commands. Last commit Jan 2025.
- **Verdict confidence:** MEDIUM (tech stack is compatible but untested on Windows)

### 4. Claudine (VS Code extension) — WORKS on Windows

- VS Code extension — inherently cross-platform (Windows, macOS, Linux)
- README confirms support for all platforms via VS Code
- Auto-exclude logic handles "macOS/Windows/Linux system paths" — active cross-platform awareness
- Standalone mode (browser) also available
- Tech: TypeScript + Svelte + Chokidar — all cross-platform
- Install: VS Code Marketplace search "Claudine"
- **Caveat:** Only 6 stars. Extension quality/stability unknown. No kanban mobile access.
- **Verdict confidence:** HIGH (VS Code extensions are cross-platform by design)

### 5. Vibe Kanban (BloopAI) — PROBABLY works (with known issues)

- 23.1k stars — most popular tool on this list by far
- Requires Rust (latest stable) + Node.js 20+ + pnpm 8+
- Simple install: `npx vibe-kanban`
- Docker support available
- **BUT: Multiple open Windows issues on GitHub:**
  - #3035: Infinite cmd popup during Windows installation
  - #2713: Base command override does not work on Windows
  - #2564: Empty 'nul' file appears in working branch (blocks merges)
  - #2433: File browser returns "Not Found" for workspace paths on Windows
  - #2390: Connection errors with npx mode on Windows
- Build instructions mention macOS explicitly (`./local-build.sh`)
- **Caveat:** Usable on Windows but with significant rough edges. Active development may fix issues over time. Rust compilation needed for dev builds.
- **Verdict confidence:** MEDIUM-HIGH (it runs, but you will hit bugs)

### 6. claude-code-studio (Lexus2016) — WORKS on Windows

- **README explicitly states:** "Works on Windows, macOS, and Linux — zero platform-specific setup"
- Simple install: `npx github:Lexus2016/claude-code-studio`
- Also supports Docker Compose
- Tech: Node.js + Express + SQLite + vanilla HTML — all cross-platform
- One closed Windows install issue (#6) — already resolved
- 67 stars — decent adoption
- Rich features: chat, kanban, task scheduling, Telegram bot, SSH
- **Caveat:** Single developer. Commit from Jan 2026 — active-ish.
- **Verdict confidence:** HIGH

### 7. Mission Control (builderz-labs) — Linux/macOS ONLY

- 2.4k stars — significant project
- **Install script explicitly rejects Windows:** `detect_os()` function only handles Linux and Darwin, all other OS triggers `die "Unsupported OS"`
- Uses systemd (Linux only) for service management
- Uses `uname`, `nc`, `/dev/tcp/` — Unix-only utilities
- No WSL or Windows references anywhere
- README mentions "Linux, macOS, Docker" — Windows absent
- Listed supported platforms: Linux, macOS, Docker containers
- **Could theoretically run under WSL2**, but that's running Linux, not Windows natively
- **Verdict confidence:** HIGH (definitively not Windows-native)

### 8. ccusage (ryoppippi) — PROBABLY works (with known issues)

- 11.5k stars — very popular, actively maintained (last commit 3 days ago)
- Simple install: `npx ccusage@latest`
- TypeScript/Node.js — cross-platform runtime
- No explicit platform restrictions in README
- **BUT: Open Windows issues on GitHub:**
  - #818: "Invalid project names in windows" — bug with Windows path handling
  - #459: CPU usage loop (infinite process spawning, 100% CPU) — statusline feature
  - WSL-specific issues (resolved): data directory, session time
- **Caveat:** Core usage analysis probably works. The "invalid project names" bug means some sessions may not parse correctly. Avoid the statusline feature (CPU loop).
- **Verdict confidence:** MEDIUM-HIGH (core works, edge cases exist)

### 9. ksred dashboard — UNKNOWN

- **No public GitHub repository found** — searched multiple queries
- Based on blog post only (ksred.com article about building a dashboard)
- Tech: Go backend (Gin) + React frontend (Vite, Tailwind) + SQLite + Docker
- If it existed: Go compiles cross-platform, Docker runs on Windows — would likely work
- **Cannot evaluate without source code**
- **Verdict confidence:** N/A

### 10. onikan27/claude-code-monitor — macOS ONLY

- **README states:** "Platform: macOS only (uses AppleScript for terminal control)"
- **package.json has `"os": ["darwin"]`** — npm will refuse to install on non-macOS
- Uses AppleScript for terminal focus switching (iTerm2, Terminal.app, Ghostty)
- 210 stars — decent for a platform-specific tool
- Open issue #25: "Add Linux support" — confirms even Linux isn't supported yet
- **No Windows port planned or possible without major rewrite**
- **Verdict confidence:** HIGH (definitively macOS only)

---

## Recommendations for Windows 11

### Tier 1: Use now (confirmed Windows support)
1. **Stargx/claude-code-dashboard** — Lightest option, cross-platform confirmed, zero friction install. Good for basic session monitoring.
2. **claude-code-studio** — Most feature-rich confirmed-Windows option. Chat + kanban + scheduling. Cross-platform explicitly stated.
3. **Claudine** — If you use VS Code. Zero platform risk as a VS Code extension.

### Tier 2: Worth trying (likely works, minor risk)
4. **ccusage** — Best for usage/cost analysis (CLI). Watch out for project name parsing bug on Windows.
5. **disler/hooks-observability** — Best for hook-based tracing. May need Bun→Node swap on Windows.
6. **hoangsonww/Agent-Monitor** — Full dashboard with kanban. Old commits — test with current Claude Code version.

### Tier 3: Usable but expect friction
7. **Vibe Kanban** — Powerful but has 5+ open Windows bugs. Use Docker mode to avoid native path issues.

### Not usable on Windows
8. **Mission Control** — Linux/macOS only (install script rejects Windows)
9. **onikan27/claude-code-monitor** — macOS only (AppleScript, npm os restriction)
10. **ksred** — No public repo available

---

## Conclusion

For our agent-monitor project (Python/Flask, Windows 11, hooks-based), the closest existing tools are:
- **Stargx/claude-code-dashboard** (simple, confirmed Windows, but Node.js not Python)
- **claude-code-studio** (feature-rich, confirmed Windows, Node.js)
- **disler/hooks-observability** (hooks architecture matches ours, but Bun-based)

None of them are Python/Flask-based, and none have Windows toast notifications — which validates building our own tool for this specific niche.
