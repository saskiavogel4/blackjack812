---
name: accessibility
description: Accessibility requirements for the blackjack app (WCAG 2.2 AA, keyboard play, screen readers, reduced motion and transparency, contrast on glass). Use when designing, building or testing any screen or interaction.
---

# Accessibility requirements

Target **WCAG 2.2 AA**.

## Must-haves
- **Contrast:** text ≥ 4.5:1, large text and UI controls ≥ 3:1 — measured against the *worst-case* background
  behind glass, not the average.
- **Keyboard play:** every action reachable by keyboard. Shortcuts: `H` hit, `S` stand, `D` double, `P` split,
  `R` surrender, `N` next round, `Space`/`Enter` activate focused control. Visible focus ring on glass.
- **Screen readers:** cards announced as words ("King of Hearts", not "KH"); hand totals ("soft 17");
  dealer actions and round results announced through an `aria-live="polite"` region; buttons have labels.
- **Not colour alone:** suits and win/lose states use text/icons as well as colour.
- **Motion:** honour `prefers-reduced-motion`; animation-speed setting includes "off".
- **Transparency:** honour `prefers-reduced-transparency` where supported; offer a "solid surfaces" toggle.
- **Touch targets:** ≥ 44 × 44 px for action buttons and chips.
- **Disabled actions:** illegal actions are disabled *and* explained (e.g. tooltip "Split needs a pair").
- **Language:** plain explanations in the strategy coach; no jargon without a tooltip.

## Testing
Automated: `@axe-core/playwright` on every screen. Manual: keyboard-only round, screen-reader smoke test,
200% zoom, reduced motion on.
