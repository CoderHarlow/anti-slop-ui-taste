# Presets

Three starting points for when the user names a style or has no visual direction.

**Do not apply a preset if it contradicts the project's existing design system.** Existing tokens, fonts, and components win. The user's explicit request wins over both.

Pick one, then adapt it to the product in the brief. Do not mix them. Values for spacing, states, and motion are in `values.md`.

## 1. Editorial Light
For content-led marketing, publications, portfolios, and service businesses.

| Token | Hex |
| --- | --- |
| background | `#FAFAF8` |
| surface | `#FFFFFF` |
| text | `#1C1D1B` |
| muted | `#5C5F58` |
| divider | `#DEDFD9` |
| control border | `#82857D` |
| accent | `#A33B20` |
| on accent | `#FFFFFF` |

- Headings: `"Newsreader", Georgia, "Times New Roman", serif`
- Body: `"Source Sans 3", "Segoe UI", Helvetica, Arial, sans-serif`
- Depth: 1px dividers and whitespace, no shadows. Radius 2–4px.
- Layout: strong column, uneven splits, large real images or excerpts.
- Not for: dense tools, monitoring, or data entry.

## 2. Crisp Utility
For dashboards, admin tools, and SaaS app screens.

| Token | Hex |
| --- | --- |
| background | `#F5F6F7` |
| surface | `#FFFFFF` |
| text | `#171A1F` |
| muted | `#565E6B` |
| divider | `#DADDE2` |
| control border | `#7A828F` |
| accent | `#0B6E69` |
| on accent | `#FFFFFF` |

- UI: `"IBM Plex Sans", "Segoe UI", Helvetica, Arial, sans-serif`
- Data: `"IBM Plex Mono", ui-monospace, Menlo, Consolas, monospace`
- Depth: 1px borders. Shadow only on menus and dialogs: `0 8px 24px rgb(0 0 0 / 0.12)`. Radius 6px.
- Layout: tables and lists first, compact rows, status with a text label.
- Not for: brand storytelling or campaign pages.

## 3. High-Contrast Dark Minimalist
For developer tools and products used in dim rooms or beside a terminal.

| Token | Hex |
| --- | --- |
| background | `#101112` |
| surface | `#191B1D` |
| text | `#F2F3F3` |
| muted | `#A7ACB1` |
| divider | `#303336` |
| control border | `#6B7177` |
| accent | `#F0B44C` |
| on accent | `#101112` |

- UI: `"Archivo", "Helvetica Neue", Arial, sans-serif`
- Code: `"JetBrains Mono", ui-monospace, Menlo, Consolas, monospace`
- Depth: lighter surface for elevation, 1px dividers, no glows or gradients. Radius 4px.
- Layout: few elements, large type contrast, real commands or output.
- Not for: long reading, print-like content, or audiences needing a light default.

## Fonts
The named fonts are on Google Fonts. Load only the weights used, or rely on the fallbacks if the project cannot load external fonts.
