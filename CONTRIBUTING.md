# Contributing

Thanks for helping. Issues and pull requests are welcome, including reports where the skill made things worse. Contributions are accepted under the MIT [LICENSE](LICENSE).

## Change a rule or preset
1. Pick a prompt from `evals/prompts.md`, or add one.
2. Run it without and with your change, using the same agent and model.
3. In the PR, attach both unedited screenshots and name the agent, model, and date.

A new rule should replace or merge an old one where possible. A new preset should replace one of the three in `references/presets.md`, or explain why four are needed (then update the README). Include hex values that pass the contrast minimums in `references/values.md`.

## Share a before/after result
No code change needed. Open an issue with the prompt, both screenshots, agent, model, and date. Share only work you have the right to publish.

## Keep it working
- Keep the `---` frontmatter at the top of `SKILL.md`, with `name: anti-slop-ui-taste`, `description`, and `license`.
- Keep `SKILL.md` under 150 lines.
- If you rename or move a file, update every mention in `SKILL.md`, `README.md`, and this guide.
- `scripts/slop_check.py` uses only the Python 3 standard library.
- After editing the script, run `python scripts/slop_check.py examples/before.html`. It should report findings. `examples/before.html` is meant to be bad, so don't fix it.
