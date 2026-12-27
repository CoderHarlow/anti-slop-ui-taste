---
name: anti-slop-ui-taste
description: Enforces high-craft, non-generic UI design taste when building web apps, landing pages, and dashboards. Prevents typical AI-slop patterns (generic purple/blue gradients, repetitive bento cards, cluttered hero sections, flat typography) and applies intentional spacing, typography, dark-first contrast, and crisp micro-interactions.
---

# Anti-AI-Slop UI Design Taste

Apply these rules whenever generating or refactoring frontend UI (React, Next.js, Tailwind CSS, HTML/CSS).

## 1. Banned AI-Slop Patterns
- **No default purple/indigo/cyan gradient blobs** behind every hero or card.
- **No identical 3-column icon-in-a-circle feature grids** unless the content genuinely calls for it.
- **No excessive glassmorphism everywhere**—reserve blur/translucency strictly for floating navbars, modals, or HUD overlays.
- **No generic placeholder copy** ("Elevate your workflow", "Next-gen AI solutions"). Write sharp, realistic copy matching the domain.
- **No rainbow borders or unnecessary drop-shadow soup.** Use crisp 1px borders (`border-white/10` on dark, `border-zinc-200` on light) and tonal surface elevation instead.

## 2. Visual Hierarchy & Typography
- Pair a **strong display font** (e.g., Space Grotesk, Syne, Plus Jakarta Sans, or Clash Display) with a **clean body font** (Inter, Geist, DM Sans) and a **monospace font** (`JetBrains Mono`) for numbers, prices, badges, and technical data.
- Enforce tight display tracking (`tracking-tight` or `tracking-tighter`) on large headings and generous line-height (`leading-relaxed`) on body text.
- Use size, weight, and opacity contrast (`text-zinc-100` vs `text-zinc-400` vs `text-zinc-500`) instead of slapping bright colors on every element.

## 3. Color & Surface System
- **Default to a restrained 60-30-10 palette:**
  - 60% neutral background (`#09090b` / `#0a0a0c` for dark-first; `#fafafa` for light).
  - 30% elevated surface (`#111114` / `#18181b` with subtle `1px` borders).
  - 10% single intentional accent color (e.g., electric lime, warm amber, crimson, or crisp monochrome).
- Maintain strong readability contrast on all interactive text and buttons.

## 4. Layout & Rhythm
- Break up monotony: alternate full-width focal sections, asymmetric splits (e.g., 60/40), and tight data rows instead of repeating equal-width boxes.
- Use generous section padding (`py-20` to `py-28`) and consistent container widths (`max-w-6xl` or `max-w-7xl`).
- Make mobile layouts intentional—stack cleanly without overflowing horizontal padding or tiny tap targets.

## 5. Motion & Micro-Interactions
- Keep transitions snappy (`150ms–250ms` cubic-bezier) for hover, focus, and state changes.
- Give buttons, cards, and tabs tactile feedback (subtle border brightening, scale `0.98` on active press, crisp focus rings).
- Never animate everything at once—use motion to guide attention, not distract.

## 6. Final Output Checklist
Before finishing any UI code, verify:
1. Does it look like a custom-designed product rather than a default template?
2. Is the spacing consistent and breathable on both mobile and desktop?
3. Are interactive states (hover, active, focus, empty/loading states) actually styled?
