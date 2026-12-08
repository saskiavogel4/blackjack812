---
name: glass-design-system
description: The project's Apple-inspired glassmorphism visual language - glass surface recipes, design tokens, typography, table layout and the rules that keep glass readable and fast. Use when designing, styling, building or visually testing any UI.
---

# Glass design system

The UI expert owns the living version in `docs/ui/style-guide.md` and the tokens in the Tailwind theme.
This skill is the starting recipe. Inspired by Apple's translucent "glass" interfaces; it must be our own design,
not a copy of Apple's assets, icons or trademarks.

## Principles
1. **Depth over flatness:** content floats on translucent layers above a rich background (felt-table gradient).
2. **Content first:** glass frames content; cards, totals and the count are always the clearest things on screen.
3. **Readable always:** if text contrast fails on glass, increase tint before adding effects.
4. **Restraint:** few blurred layers; blur is expensive, especially on phones.

## Starter tokens (CSS variables; map them into the Tailwind theme)
```css
:root {
  --bg-felt: radial-gradient(120% 90% at 50% 0%, #1f6b4f 0%, #0d3b2c 55%, #06201a 100%);
  --glass-bg: rgb(255 255 255 / 0.10);
  --glass-bg-strong: rgb(255 255 255 / 0.18);
  --glass-border: rgb(255 255 255 / 0.22);
  --glass-highlight: inset 0 1px 0 rgb(255 255 255 / 0.35);
  --glass-shadow: 0 8px 32px rgb(0 0 0 / 0.30);
  --glass-blur: 20px;          /* panels */
  --glass-blur-sm: 10px;       /* small chips/buttons */
  --radius-sm: 12px; --radius-md: 18px; --radius-lg: 28px;
  --text-primary: rgb(255 255 255 / 0.95);
  --text-secondary: rgb(255 255 255 / 0.72);
  --accent: #0a84ff;  --win: #30d158;  --lose: #ff453a;  --push: #ffd60a;
  --font-sans: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Inter", system-ui, sans-serif;
  --font-display: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Inter", system-ui, sans-serif;
}
.glass {
  background: var(--glass-bg);
  backdrop-filter: blur(var(--glass-blur)) saturate(180%);
  -webkit-backdrop-filter: blur(var(--glass-blur)) saturate(180%);
  border: 1px solid var(--glass-border);
  box-shadow: var(--glass-highlight), var(--glass-shadow);
  border-radius: var(--radius-md);
}
@supports not (backdrop-filter: blur(1px)) { .glass { background: rgb(20 40 32 / 0.92); } }
@media (prefers-reduced-transparency: reduce) { .glass { background: rgb(20 40 32 / 0.95); backdrop-filter: none; } }
```

## Typography
- Display numbers (totals, count, bankroll): `--font-display`, tabular figures (`font-variant-numeric: tabular-nums`).
- Body/labels: `--font-sans`, 15–17px base on mobile.
- Hierarchy: hand total > action buttons > count panel > secondary stats.

## Table layout (responsive)
- **Top:** dealer hand + total. **Middle:** player hand(s), side by side when split, active hand highlighted.
- **Bottom:** action bar (Hit, Stand, Double, Split, Surrender) as glass buttons ≥ 44px tall; bet/chips row.
- **Side (desktop) / sheet (mobile):** count panel (running, true, decks left), strategy coach, session stats.
- **Simulation screen:** settings panel + results panels (EV, win/loss/push, bankroll chart) on glass cards.

## Performance rules
- At most ~3 overlapping blurred layers on screen; never blur inside scrolling lists of many items.
- Don't animate `backdrop-filter` values; animate `opacity`/`transform` instead.
- Test on a mid-range phone profile (Playwright CPU throttling) before approving.

## Component styling
Every borrowed component (React Bits, 21st.dev, shadcn) gets restyled with these tokens. No component may
introduce its own colour palette or fonts.
