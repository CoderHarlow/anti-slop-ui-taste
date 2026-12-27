---
name: anti-slop-ui-taste
description: Use when building, redesigning, or reviewing web UI (landing page, SaaS site, dashboard, app screen, component; HTML, CSS, React, Tailwind), especially to turn a generic AI-looking design into one that fits its product. Skip for backend-only work or logic fixes.
license: MIT
---

# Anti-slop UI taste

Generic UI comes from unmade decisions. Make them, then write code.

## Priority
1. The user's explicit request.
2. The project's existing design system (tokens, fonts, components).
3. This skill.

## Pick the mode
- **Build:** new UI. Brief, build, check.
- **Redesign:** existing UI looks generic. Audit, brief, rebuild, check.
- **Review:** the user wants feedback. Audit only; change no files.

## Audit (redesign and review)
Read the code. List up to 8 problems, each as: location, what's wrong, the fix.
In a redesign, keep every feature, link, form field, and piece of real content. Change presentation and vague copy. If you don't know what the product does, ask.

## Brief (under 8 lines, before code)
- User, and the one job they came to do.
- Screen type: marketing (persuade) or product (operate).
- The most important thing on screen.
- Theme, palette (neutrals plus one accent, hex), and one or two font families, each with a reason.
If the brief would fit an unrelated product unchanged, rewrite it.

## Build
| Instead of | Do |
| --- | --- |
| Gradient hero or blurred blobs | Show the real product, data, or output |
| Three identical icon cards | A table, steps, or uneven layout that matches the content |
| Slogans such as "Supercharge your workflow" | Say what it does, to what, for whom |
| Invented stats, logos, testimonials | Real data or a marked placeholder |
| Emoji as icons | One icon set, or none |
| A card around everything | Group with spacing and alignment |

Trading one default for another (purple for black and neon, or cream and serif) counts as failing.

- For exact type, spacing, color, and state values, read `references/values.md`.
- If the user names a style or has no visual direction, read `references/presets.md`.

## Check before replying
1. If Python is available, run `python <skill-folder>/scripts/slop_check.py <files>` and fix real findings.
2. If you can run a browser, screenshot at 360px and 1280px and fix what you see.
3. Report in under 4 lines: direction chosen, what changed, what you could not verify. Never claim a check you did not run.
```[cite: 4]

---

### 2. Copy-Paste `README.md`

```markdown
# anti-slop-ui-taste

**Turn generic AI-looking UI into UI that fits your product.**

An Agent Skill for building, redesigning, and reviewing web interfaces. It keeps your existing design system and asks the agent to make real decisions before writing CSS.

![A generic purple SaaS page compared with a redesigned uptime monitoring page](examples/before-after.png)

*Illustrative example made by Claude following this skill. Fictional product, sample data.*

## Install
```bash
npx skills add CoderHarlow/anti-slop-ui-taste
