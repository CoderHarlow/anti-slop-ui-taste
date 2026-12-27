# UI values

Use these only where the project's design system has no value of its own.

## Contrast (WCAG 2.2 AA)
| Item | Minimum |
| --- | --- |
| Normal text, including placeholders | 4.5:1 |
| Large text: 24px+, or 18.66px+ bold | 3:1 |
| Input borders, meaningful icons, focus rings | 3:1 against adjacent color |

Never signal status by color alone. Add a text label or a shape.

## Type
- Marketing scale (px): 14, 16, 18, 24, 32, 48, 64.
- Product scale (px): 12, 14, 16, 20, 24, 32.
- Body: 16px on marketing, 14–16px in product. Use 12px only for short metadata.
- Line height: 1.5–1.65 body, 1.05–1.25 headings.
- Line length: 45–75 characters (`max-width: 65ch`).
- Weights: two or three. Numbers in tables: `font-variant-numeric: tabular-nums`.
- Set sizes in `rem` (16px = 1rem).

## Spacing (4px grid)
Steps: 4, 8, 12, 16, 24, 32, 48, 64, 80, 96, 112.

| Where | Marketing | Product / dashboard |
| --- | --- | --- |
| Between sections | 64–112 | 24–32 |
| Inside panels | 24–32 | 12–16 |
| Related items | 8–16 | 4–12 |
| Page side padding | 20 mobile, 32+ desktop | 16 mobile, 24 desktop |
| Table row height | 48+ | 36–48 |

## Targets and focus
- Touch targets: 44×44px (WCAG 2.2 AA requires 24×24; 44 is the AAA level and the default here).
- Every interactive element needs a visible focus style:

```css
:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
```

- Use real `<button>`, `<a>`, and `<label>` elements. Never remove an outline without a replacement.

## States
| State | Show |
| --- | --- |
| Loading | Skeleton or spinner in the final layout; disable the pending action; announce with `aria-busy` or `role="status"` |
| Empty | What will appear here, why it is empty, and one next action |
| Error | What failed, how to fix it, a retry; keep typed input |
| Disabled | Visibly inactive, with the reason nearby |
| Success | Confirm what happened, next to the action |

Also style hover and active. Test long names, zero items, and many items.

## Motion
- 150–250ms, `ease-out` for entering. Animate `opacity` and `transform`, not layout.
- Motion explains a change. No looping decoration.

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

## Layout
Works at 360px with no horizontal page scroll. Wide tables scroll inside their own container.
