# Research: AI Agent Monitoring / Dashboard — Feature Landscape

Research date: 2026-03-13

---

## 1. TOOLS FOUND

### A. Claude Code-Specific Monitoring Tools

#### Stargx/claude-code-dashboard
Lightweight localhost dashboard monitoring multiple Claude Code sessions in real-time.
- Per-session token usage & cost tracking with correct per-model pricing
- Status detection: thinking, waiting, idle, stale
- Context window usage visualization (progress bars)
- Active subagents visibility
- Active files tracking
- Expandable per-session activity log
- Git branch display + permission mode badges
- Click project name to open folder
- Tech: Node.js, runs on localhost:3001, auto-detects sessions

#### onikan27/claude-code-monitor
Real-time dashboard for multiple Claude Code sessions (macOS only).
- CLI + Mobile Web UI with QR code access
- Terminal focus switching (iTerm2, Terminal.app, Ghostty)
- Unique token for mobile auth (local network only)
- Tailscale option for remote access (WireGuard encrypted)
- Server-side validation blocks dangerous shell commands

#### ksred — Real-Time Claude Code Dashboard
Web dashboard built with Go backend (Gin) + React frontend (Vite, Tailwind, Chart.js).
- Watches ~/.claude directory for changes
- Shows which sessions are active, directories, files changed
- Token usage over time charts
- SQLite for data persistence
- Docker packaged — mount ~/.claude and go
- WebSocket real-time updates

#### hoangsonww/Claude-Code-Agent-Monitor
Full monitoring dashboard with Node.js, Express, React, WebSockets.
- Kanban status board (Running / Needs Input / In Review)
- Live analytics with rich visualizations
- Activity feed
- Browser notifications for session starts, completions, errors, subagent spawns
- Settings page with notification toggles
- Hooks-based: adds entries to ~/.claude/settings.json that forward events

#### disler/claude-code-hooks-multi-agent-observability
Real-time monitoring via Claude Code hook event tracking.
- Trace every tool call across all agents via dashboard
- Filter by agent "swim lane" for individual inspection
- Task lifecycle tracking (TaskCreate, TaskUpdate, SendMessage)
- Failure detection (PostToolUseFailure, PermissionRequest events)
- Live pulse chart showing activity density across agent fleet
- 12 hook event types supported
- Security: blocks dangerous rm -rf, prevents .env/private key access
- stop_hook_active guard prevents infinite hook loops

#### Maciek-roboblog/Claude-Code-Usage-Monitor
Real-time usage monitor with predictions and warnings.
- Usage tracking with predictions to avoid hitting limits
- Warnings before rate limits hit

#### ccusage (ryoppippi/ccusage)
CLI tool analyzing Claude Code usage from local JSONL files.
- Daily/monthly/session reports
- 5-hour billing window tracking
- Per-model breakdown (Opus, Sonnet, etc.)
- Cache creation vs cache read token separation
- Cost estimates in USD
- JSON export
- Timezone and locale support
- Offline mode with pre-cached pricing
- MCP server built-in
- Beautiful terminal tables with responsive layout

#### zcquant/claude-code-monitor (OpenTelemetry-based)
Telemetry monitor via OTLP protocol.
- Token usage tracking via OpenTelemetry
- Cost analytics dashboard
- Leverages Claude Code's native OTEL export

#### Claudine
VS Code extension + standalone kanban board for Claude Code.
- Three lanes: Running, Needs Input, In Review
- Real-time sync — watches conversations for changes
- Extracts: title, description, status, category, agents, git branch, error state
- API rate limit detection with auto-restart when limit lifts
- Full-text search across card titles, descriptions, raw JSONL
- Category filtering: Bug, Feature, User Story, Improvement, Task
- Standalone mode (runs without VS Code in browser)

#### Vibe Kanban (BloopAI)
Terminal-based kanban board for AI coding agents.
- Supports 10+ coding agents (Claude Code, Codex, Gemini CLI, Copilot, etc.)
- Git worktree isolation per task (parallel execution without conflicts)
- Inline code review with diff viewing and comments
- Built-in browser with devtools, inspect mode, device emulation
- MCP client AND server (bidirectional: reads external tools, exposes board to agents)
- Port management daemon for dev servers
- Columns: To do, In Progress, In Review, Done, Cancelled

#### claude-code-studio (Lexus2016)
Full web workspace for Claude Code CLI.
- Chat + Kanban + Task Scheduling + Multi-agent orchestration
- Three modes: Single, Multi (2-5 subtask agents), Dispatch (Kanban)
- Remote host management (SSH to servers, Claude runs remotely)
- Telegram notifications when tasks finish/fail
- Schedule nightly runs, "Run Now" override
- AES-256-GCM encrypted SSH passwords
- SQLite persistence for sessions, chats, task history

#### Mission Control (builderz-labs)
Open-source agent orchestration dashboard (MIT).
- 32 panels: tasks, agents, skills, logs, tokens, memory, security, cron, alerts, webhooks, pipelines
- Agent fleet management with lifecycle (registration to retirement)
- Token usage dashboard with per-model breakdowns and trend charts
- 6 framework adapters: OpenClaw, CrewAI, LangGraph, AutoGen, Claude SDK, generic
- WebSocket + SSE real-time updates + smart polling (pauses when away)
- Zero external deps (SQLite, single pnpm start)
- Audit trail, auth, alert rules
- Agent detail modal: overview, inline model selector, editable sub-agent config

---

### B. General AI Agent Observability Platforms

#### Langfuse (open-source, MIT)
LLM observability & analytics platform.
- Trace collection: prompts, responses, intermediate steps, user interactions
- Session grouping (multi-turn conversations)
- Prompt management: version control, caching, per-version metrics
- Evaluation: LLM-as-a-judge, user feedback, manual labeling, custom pipelines
- Annotation queues for human review
- Score analytics (zero-config)
- Custom dashboards
- Datasets & experiments
- Playground for prompt testing
- ~15% performance overhead

#### Helicone (open-source)
LLM proxy/gateway + observability.
- Proxy sits between app and LLM APIs (one-line integration)
- Request monitoring: prompts, responses, latency, token usage, error rates
- Intelligent caching (reduce costs & latency)
- Token-based rate limiting (not just request count)
- Multiple rate limit policies per request
- Cost management per model in real-time
- Smart load balancing across providers
- Automatic failover during outages
- Gateway routing for 100+ LLM providers

#### AgentOps (open-source, MIT)
Production agent monitoring SDK.
- Execution traces, tool/API calls, reasoning steps
- Session replays (time-travel debugging)
- Multi-agent workflow visualization
- Decision tracking and tool call monitoring
- 400+ LLM framework integrations
- CI/CD pipeline integration
- Custom alerts
- ~12% performance overhead

#### LangSmith (LangChain)
LLM & AI agent evaluation platform.
- One-env-var tracing activation
- Execution map for every request
- Prompt Playground (interactive testing, no-code evaluation)
- Prompt Hub with version control & commit hashes
- Evaluation: human annotation queues, heuristic checks, LLM-as-judge, pairwise comparison
- Datasets for consistent evaluation
- 0% tracing overhead (benchmark leader)
- Works with any LLM stack (not just LangChain)

#### Braintrust
AI observability + evaluation platform ($80M Series B, $800M valuation).
- Exhaustive tracing: prompts, tool calls, context, latency, cost metadata
- 25+ built-in scorers for accuracy, relevance, safety
- AI assistant "Loop" that analyzes millions of traces to suggest better prompts
- Playground for testing prompt changes against production data
- Datasets from production logs or curated test sets
- Custom scorer generation from natural language descriptions

#### Portkey
AI Gateway + observability.
- Unified API for 250+ models/providers
- Virtual keys with budget limits, rate caps, model restrictions
- 60+ AI guardrails (filter, fix, or route every request)
- Automatic fallbacks and load balancing
- Per-request logging: timestamp, user, app, prompt/response, latency, cost, tags
- Guardrail violation tracking

#### Sentry AI Agents Dashboard
AI agent monitoring within existing Sentry infrastructure.
- Complete interactive execution trace per agent run
- Model performance: token usage, latency, error rate (filterable by model)
- Tool analytics: usage volume, durations, failure patterns
- Error tagging and auto-grouping of similar failures
- Models tab: estimated costs based on token usage + model pricing
- Tools tab: all tools with durations, errors, agent-to-agent transitions

#### Datadog AI Agents Console
Enterprise Claude Code monitoring.
- Organization-wide usage & adoption tracking
- Performance & reliability trends
- Total, user, and model-level spend + ROI
- Summary tab: high-level snapshot across organization
- Pivot from error/latency views to related logs
- "Cost & Value" tab for financial impact measurement

#### SigNoz + OpenTelemetry
Open-source observability backend for Claude Code.
- Uses Claude Code's native OTEL export (CLAUDE_CODE_ENABLE_TELEMETRY=1)
- Correlate logs and metrics in single dashboard
- Alert configuration
- Historical data analysis
- Request volumes, latency metrics, success rates
- Per-terminal/model activity tracking

---

### C. Multi-Agent Orchestration Frameworks (with dashboards)

#### CrewAI
Role-based multi-agent framework (45.9k GitHub stars).
- Agents defined by role, backstory, goal
- Crew assembly with task sets
- Growing toward graph-based orchestration

#### LangGraph / LangGraph Studio
Graph-based agent orchestration.
- Agents as nodes, edges define control flow
- Conditional logic, loops, cycles
- State persistence through checkpointing
- Parallel execution
- Developer studio: build, test, deploy tools
- Opinionated API for UI creation

#### AutoGen / AutoGen Studio
Conversational multi-agent system.
- Group decision-making and debate patterns
- No-code Studio option for mixed teams
- v0.4 adopting graph/workflow models

---

## 2. COMPREHENSIVE FEATURE LIST (by category)

### SESSION & AGENT MONITORING
- [ ] Real-time session list with status (active/idle/waiting/stale/done)
- [ ] Color-coded status indicators (green=working, yellow=waiting, grey=done, red=error)
- [ ] Active tool display (what tool is currently running)
- [ ] Current task name / description per session
- [ ] Working directory per session
- [ ] Git branch display per session
- [ ] Permission mode badges
- [ ] Subagent visibility (tree of parent → child agents)
- [ ] Agent hierarchy visualization (who spawned whom)
- [ ] Activity log / event feed per session (expandable)
- [ ] Session duration / uptime tracking
- [ ] Auto-detection of running sessions (filesystem watching)
- [ ] "Click to open folder" from session card

### TOKEN & COST TRACKING
- [ ] Per-session token usage (input/output/cache creation/cache read)
- [ ] Per-model token breakdown (Opus, Sonnet, etc.)
- [ ] Real-time cost calculation with correct model pricing
- [ ] Aggregate cost across all sessions
- [ ] Daily/weekly/monthly cost trends (charts)
- [ ] Cost per task / per project
- [ ] Budget limits / alerts when approaching threshold
- [ ] 5-hour billing window tracking (for flat-rate plans)
- [ ] Predicted usage / burn rate
- [ ] Context window usage visualization (progress bars)
- [ ] Cost comparison: actual vs budget

### NOTIFICATIONS & ALERTS
- [ ] Desktop/OS notifications when agent finishes
- [ ] Notification when agent needs input / is waiting
- [ ] Notification when agent hits error
- [ ] Notification when subagent spawns
- [ ] API rate limit detection with countdown timer
- [ ] Auto-restart when rate limit lifts
- [ ] Budget threshold alerts
- [ ] Anomaly detection (unusual spend patterns)
- [ ] Custom alert rules (configurable conditions)
- [ ] Mobile notifications (Telegram, push)
- [ ] Browser notifications (in-tab when not focused)
- [ ] Sound / toast notification preferences

### TASK & WORKFLOW MANAGEMENT
- [ ] Kanban board (To Do / In Progress / In Review / Done / Cancelled)
- [ ] Task creation and assignment to agents
- [ ] Task prioritization
- [ ] Task dependencies
- [ ] Task scheduling (cron-like, nightly runs)
- [ ] "Run Now" override for scheduled tasks
- [ ] Auto-extraction of task metadata from conversation (title, description, category)
- [ ] Task categorization (Bug, Feature, Improvement, etc.)
- [ ] Real-time sync between agent conversation and board
- [ ] Feedback loops / inline code review comments
- [ ] Multi-agent task decomposition (split task into subtasks for parallel agents)

### TRACING & DEBUGGING
- [ ] Full execution trace per agent run (system prompt → output)
- [ ] Tool call logging with inputs/outputs
- [ ] Reasoning step capture
- [ ] Session replay / time-travel debugging
- [ ] Error tagging and auto-grouping of similar failures
- [ ] Failure pattern detection (which tools fail most)
- [ ] Latency metrics per tool / per step
- [ ] Hook event capture (12+ event types)
- [ ] "Swim lane" filtering (inspect one agent at a time)

### EVALUATION & QUALITY
- [ ] LLM-as-a-judge scoring
- [ ] Human annotation queues
- [ ] Custom scorers (accuracy, relevance, safety)
- [ ] Prompt versioning and per-version metrics
- [ ] A/B testing / pairwise comparison
- [ ] Datasets for consistent evaluation
- [ ] Playground for prompt testing against production data
- [ ] Regression detection (quality drift over time)

### SECURITY & GUARDRAILS
- [ ] Dangerous command blocking (rm -rf, etc.)
- [ ] Sensitive file access prevention (.env, private keys)
- [ ] Human-in-the-loop approval gates for risky actions
- [ ] Risk tiering (read-only vs reversible vs financial)
- [ ] Rollback mechanisms
- [ ] Audit trail of all agent actions
- [ ] Virtual keys with per-user budget/rate caps
- [ ] Input/output guardrails (filter, fix, or route)

### MULTI-DEVICE & REMOTE ACCESS
- [ ] Web dashboard accessible from any browser
- [ ] Mobile-optimized web UI
- [ ] QR code access (scan to open on phone)
- [ ] Remote host management (SSH to servers)
- [ ] Tailscale / VPN support for secure remote access
- [ ] Telegram bot integration for remote monitoring
- [ ] Docker deployment (mount ~/.claude and go)
- [ ] Multi-machine aggregation (sessions from different computers)

### REAL-TIME & ARCHITECTURE
- [ ] WebSocket / SSE push updates
- [ ] Smart polling (pauses when tab not focused)
- [ ] Filesystem watching (~/.claude directory)
- [ ] Hooks-based event forwarding
- [ ] OpenTelemetry (OTLP) integration
- [ ] Zero external dependencies (SQLite, no DB server needed)
- [ ] Single command startup
- [ ] Framework adapters (Claude SDK, CrewAI, LangGraph, etc.)

### ANALYTICS & REPORTING
- [ ] Daily active sessions chart
- [ ] Token usage over time (line charts)
- [ ] Model distribution pie chart
- [ ] Cost per day/week/month bar charts
- [ ] Week-over-week trends
- [ ] Per-project usage breakdown
- [ ] Per-user usage breakdown (team mode)
- [ ] JSON/CSV export of analytics data
- [ ] Organization adoption metrics
- [ ] ROI measurement (cost vs output)

### DEVELOPER EXPERIENCE
- [ ] Git worktree isolation per task (parallel without conflicts)
- [ ] Built-in browser with devtools for preview
- [ ] Port management for dev servers
- [ ] Diff viewing with inline comments
- [ ] Terminal focus switching (jump to specific agent's terminal)
- [ ] Search across all sessions / conversations (full-text)
- [ ] Category/tag filtering
- [ ] Dark mode / theme support
- [ ] Responsive layout for narrow terminals

---

## 3. MOST RELEVANT FOR OUR agent-monitor PROJECT

Given our setup (Windows 11, Python/Flask, localhost, hooks-based), the highest-value features to consider:

### Must-Have (core value)
1. **Real-time session status** with color coding (working/waiting/done/error)
2. **Windows toast notifications** when agent finishes or needs input
3. **Token/cost tracking** per session with aggregate total
4. **Active tool display** (what each agent is doing right now)
5. **Auto-refresh** via WebSocket or SSE

### High Value (differentiation)
6. **Context window usage bars** (how full is each session's context)
7. **Rate limit detection** with countdown + auto-restart notification
8. **Activity log** per session (last N events)
9. **Click-to-focus** terminal switching (Windows Terminal equivalent)
10. **Task name extraction** from conversation

### Nice-to-Have (later phases)
11. Kanban board with task management
12. Cost trend charts (daily/weekly)
13. Multi-machine aggregation
14. Mobile-friendly web UI
15. Telegram/phone notifications
16. Hook event analytics (pulse chart)
17. Subagent hierarchy tree visualization

---

## Sources

### Claude Code-Specific Tools
- [Stargx/claude-code-dashboard](https://github.com/Stargx/claude-code-dashboard)
- [onikan27/claude-code-monitor](https://github.com/onikan27/claude-code-monitor)
- [ksred — Building a Real-Time Dashboard](https://www.ksred.com/managing-multiple-claude-code-sessions-building-a-real-time-dashboard/)
- [hoangsonww/Claude-Code-Agent-Monitor](https://github.com/hoangsonww/Claude-Code-Agent-Monitor)
- [disler/claude-code-hooks-multi-agent-observability](https://github.com/disler/claude-code-hooks-multi-agent-observability)
- [Maciek-roboblog/Claude-Code-Usage-Monitor](https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor)
- [ccusage](https://ccusage.com/) / [GitHub](https://github.com/ryoppippi/ccusage)
- [zcquant/claude-code-monitor (OTEL)](https://github.com/zcquant/claude-code-monitor)
- [yepzdk/claude-sessions-monitor](https://github.com/yepzdk/claude-sessions-monitor)
- [Claudine](https://claudine.pro/)
- [Vibe Kanban](https://vibekanban.com/) / [GitHub](https://github.com/BloopAI/vibe-kanban)
- [claude-code-studio](https://github.com/Lexus2016/claude-code-studio)
- [Mission Control](https://github.com/builderz-labs/mission-control)
- [Claude Code Agent Hierarchy Dashboard — Feature Request #24537](https://github.com/anthropics/claude-code/issues/24537)
- [KyleAMathews/claude-code-ui](https://github.com/KyleAMathews/claude-code-ui)

### Observability Platforms
- [Langfuse](https://langfuse.com/docs) (open-source)
- [Helicone](https://www.helicone.ai/) (open-source)
- [AgentOps](https://github.com/AgentOps-AI/agentops) (open-source)
- [LangSmith](https://www.langchain.com/langsmith/evaluation)
- [Braintrust](https://www.braintrust.dev/)
- [Portkey](https://portkey.ai/)
- [Sentry AI Agents Dashboard](https://docs.sentry.io/product/insights/ai/agents/dashboard/)
- [Datadog AI Agents Console](https://www.datadoghq.com/blog/claude-code-monitoring/)
- [SigNoz + Claude Code OpenTelemetry](https://signoz.io/docs/dashboards/dashboard-templates/claude-code-dashboard/)

### Observability Guides & Comparisons
- [15 AI Agent Observability Tools in 2026](https://research.aimultiple.com/agentic-monitoring/)
- [AI observability buyer's guide 2026 — Braintrust](https://www.braintrust.dev/articles/best-ai-observability-tools-2026)
- [Top 5 AI Agent Observability Platforms 2026 — Maxim](https://www.getmaxim.ai/articles/top-5-ai-agent-observability-platforms-in-2026/)
- [8 AI Observability Platforms Compared — Softcery](https://softcery.com/lab/top-8-observability-platforms-for-ai-agents-in-2025)
- [12 Best AI Observability Tools 2026 — OnPage](https://www.onpage.com/top-12-ai-and-llm-observability-tools-in-2026-compared-open-source-and-paid/)

### Orchestration Frameworks
- [LangGraph vs CrewAI vs AutoGen comparison](https://o-mega.ai/articles/langgraph-vs-crewai-vs-autogen-top-10-agent-frameworks-2026)
- [AI Agent Frameworks 2026 — Turing](https://www.turing.com/resources/ai-agent-frameworks)

### Official Claude Code Docs
- [Claude Code Analytics](https://code.claude.com/docs/en/analytics)
- [Claude Code Cost Management](https://code.claude.com/docs/en/costs)
- [Claude Code Hooks Guide](https://code.claude.com/docs/en/hooks-guide)
- [Claude Code Monitoring](https://code.claude.com/docs/en/monitoring-usage)
