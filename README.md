# Anti-AI-Slop UI Design Taste (`anti-slop-ui-taste`)

A lightweight `SKILL.md` agent skill that stops AI coding assistants from generating generic purple-gradient SaaS templates and enforces clean, intentional, high-craft UI design.

Works with **Claude Code**, **Gemini CLI**, **Codex**, **Cursor**, and **Antigravity**.

## What It Fixes
- Discourages default purple/indigo gradient blobs and repetitive 3-column icon cards
- Enforces restrained 60-30-10 color hierarchy and crisp 1px borders
- Pairs strong display typography with readable body and monospace fonts
- Adds snappy micro-interactions and intentional mobile layouts

## How to Install

### Claude Code
Copy `SKILL.md` into your global or project skills folder:
```bash
mkdir -p ~/.claude/skills/anti-slop-ui-taste
curl -o ~/.claude/skills/anti-slop-ui-taste/SKILL.md [https://raw.githubusercontent.com/CoderHarlow/anti-slop-ui-taste/main/SKILL.md](https://raw.githubusercontent.com/CoderHarlow/anti-slop-ui-taste/main/SKILL.md)
