# anti-slop-ui-taste

**Turn generic AI-looking UI into UI that fits your product.**

An Agent Skill for building, redesigning, and reviewing web interfaces. It keeps your existing design system and asks the agent to make real decisions before writing CSS.

## Install
```bash
npx skills add CoderHarlow/anti-slop-ui-taste
```

Or clone it. Use the folder your agent reads:
```bash
# Claude Code (Cursor reads this too)
git clone https://github.com/CoderHarlow/anti-slop-ui-taste.git ~/.claude/skills/anti-slop-ui-taste

# Codex, Cursor, Gemini CLI
git clone https://github.com/CoderHarlow/anti-slop-ui-taste.git ~/.agents/skills/anti-slop-ui-taste
```

## Use
Type `/anti-slop-ui-taste` (Claude Code, Cursor) or `$anti-slop-ui-taste` (Codex), then ask:

| Mode | Example |
| --- | --- |
| Build | `build a pricing page for my uptime monitor` |
| Redesign | `redesign examples/before.html, save it as redesigned.html` |
| Review | `review examples/before.html, don't change anything` |

## What's inside
- `SKILL.md`: the workflow.
- `references/values.md`: type, spacing, color, and state values.
- `references/presets.md`: three starting directions.
- `scripts/slop_check.py`: flags common template habits. It can't judge whether a design is good.
- `examples/before.html`: a deliberately generic page to practice on.
- `evals/prompts.md`: test prompts and a checklist.

Run from the repository root (use `python3` if `python` is not found):

```bash
python scripts/slop_check.py examples/before.html
```

## Test it yourself
Run the prompts in `evals/prompts.md` with and without the skill. Results that fail are welcome as issues. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
[MIT](LICENSE)
