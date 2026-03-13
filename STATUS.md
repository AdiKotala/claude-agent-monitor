# Zadanie: agent-monitor
Cel: Web dashboard do monitorowania wielu sesji Claude Code + task tracking z WEEKLY.md
Status: IN PROGRESS

## Co mamy (v2 — 2026-03-13)

### Dashboard (localhost:5111)
- **Dwupanelowy layout** — lewy: taski z WEEKLY.md, prawy: karty agentów
- **Auto-refresh** co 3s, web toast notifications
- **Ciemny UI** w stylu GitHub, responsive

### Taski z WEEKLY.md (lewy panel)
- Parser czyta WEEKLY.md → 25 tasków pogrupowanych: Aktywne, Todo, Blocked, Ongoing, Done
- Wyciąga: nazwa, status, Jira ticket (PAT-xxxx), folder (zadania/xxx/)
- **Auto-linkowanie task↔agent** po nazwie folderu — zielona kropka = agent pracuje
- Kliknięcie linked task → scrolluje do karty agenta

### Karty agentów (prawy panel)
- **Status**: working (zielony), waiting (żółty), idle/done/stale (szary)
- **Permission mode badge**: plan (niebieski), auto-edit (pomarańczowy), yolo (czerwony)
- **Szczegóły toola**: "Czyta plik: config.py", "Terminal: npm test"
- **Przycisk Terminal** → maximalizuje Windows Terminal na front
- **Auto-cleanup**: sesje stale/done >30 min automatycznie kasowane

### Hooki (hook-bridge.py)
- PreToolUse → status working + tool_name + tool_detail + permission_mode
- Notification/permission → status waiting
- Notification/idle → status idle
- Stop → status done
- Ustawia tytuł zakładki WT na nazwę agenta

### Dźwięki (notify.ps1)
- permission → birds.mp3 (XM5), system sound (głośniki)
- idle → bell_tibetan.mp3, fade-out

### Stargx dashboard (localhost:3001)
- Zainstalowany obok — token/cost tracking z natywnych JSONL
- Działa bez hooków (filesystem watcher)

## Architektura
```
Claude Code hooks → hook-bridge.py → ~/.agent-monitor/*.json
server.py (Flask) → czyta JSONy + parsuje WEEKLY.md
dashboard.html → polling /api/sessions + /api/tasks
```

## Znane ograniczenia
- Sesje sprzed zmiany settings.json nie mają hooków (trzeba restart)
- Terminal focus: maximalizuje WT okno, nie konkretną zakładkę
- Token/cost tylko w Stargx (localhost:3001), nie w agent-monitor

## Do zrobienia (v3)
- [ ] Token/cost z JSONL w agent-monitor
- [ ] Spawn agenta z dashboardu (claude -p)
- [ ] Activity log per sesja (rozwijany)
- [ ] Context window usage bar
- [ ] Focus konkretnej zakładki WT

## Changelog
- 2026-03-11: Utworzono zadanie, planowanie architektury
- 2026-03-13: Research 15+ narzędzi → RESEARCH.md, Windows audit → WINDOWS-COMPAT.md
- 2026-03-13: **v2** — WEEKLY.md parser, enriched hooks, dwupanelowy dashboard, task↔agent link, Terminal focus, auto-cleanup, dźwięki, Stargx obok
