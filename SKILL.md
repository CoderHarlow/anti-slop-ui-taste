---
name: anti-slop-ui-taste
description: Use when building, restyling, or reviewing any web UI (landing page, dashboard, app screen, component, HTML/CSS, React, Tailwind), even if the user doesn't mention design. Replaces template defaults with choices tied to the product. Skip for backend-only work or pure logic fixes.
license: MIT
---

# Anti-slop UI taste

Generic UI comes from unmade decisions. Make them before writing code.

## Priority
1. The user's explicit request.
2. The project's existing design system (tokens, fonts, components). Read it first and reuse it.
3. This skill.

## Step 1: write a design brief (before any code)
State it in under 8 lines:
- **User and job:** who opens this, and the one thing they need to do.
- **Screen type:** marketing (persuade) or product (operate).
- **Theme:** light or dark, with the reason from where and when it is used.
- **Palette:** neutrals plus one accent, as hex values.
- **Type:** one or two families, with a reason tied to the subject.
- **Layout:** what is biggest on screen and why.
If your brief would fit an unrelated product unchanged, rewrite it.

## Step 2: build
| Instead of | Do |
| --- | --- |
| Purple/indigo gradient hero or blurred blobs | Flat surface; show the real product, data, or content |
| Three identical icon cards | A table, list, or uneven layout matching how the items differ |
| "Elevate your workflow" | Name the object and action: "Reorder stock before it runs out" |
| Invented stats, logos, testimonials | Real data, or a visibly marked placeholder |
| Emoji as icons | One icon set, or no icon |
| Near-black plus neon accent by habit | The theme your brief justifies |
| A card around everything | Spacing and alignment to group |

Swapping one banned default for another counts as failing.

**Marketing screens:** one focal point above the fold, one primary action, section spacing 64–112px.
**Product screens:** no hero. Dense, scannable tables, spacing on a 4px grid, numbers right-aligned with `tabular-nums`.

## Always
- Text contrast at least 4.5:1 (3:1 for text 24px and up).
- Visible `:focus-visible` style; full keyboard use.
- Touch targets at least 44px on touch layouts.
- No horizontal page scroll at 360px wide.
- Design loading, empty, and error states wherever data loads.
- Motion only in response to a user action, 150–250ms; respect `prefers-reduced-motion`.

## Step 3: verify before replying
If you can run a browser, screenshot at 360px and 1280px and fix what you see.
Then check the code: unlisted gradients, fake content, low-contrast gray text, missing states.
Report in two lines: the direction chosen, and anything you could not verify. Never claim a check you did not run.
