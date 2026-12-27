# anti-slop-ui-taste

A one-file Agent Skill that makes a coding agent decide who a UI is for before it writes any CSS.

## Install
```bash
npx skills add CoderHarlow/anti-slop-ui-taste


# Claude Code (Cursor also reads this folder)
mkdir -p ~/.claude/skills/anti-slop-ui-taste
curl -fsSL -o ~/.claude/skills/anti-slop-ui-taste/SKILL.md [https://raw.githubusercontent.com/CoderHarlow/anti-slop-ui-taste/main/SKILL.md](https://raw.githubusercontent.com/CoderHarlow/anti-slop-ui-taste/main/SKILL.md)

# Codex, Cursor, Gemini CLI
mkdir -p ~/.agents/skills/anti-slop-ui-taste
curl -fsSL -o ~/.agents/skills/anti-slop-ui-taste/SKILL.md [https://raw.githubusercontent.com/CoderHarlow/anti-slop-ui-taste/main/SKILL.md](https://raw.githubusercontent.com/CoderHarlow/anti-slop-ui-taste/main/SKILL.md)
