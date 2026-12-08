---
name: micro-interactions
description: The project's micro-interaction spec format, timing and easing guidelines, and the key blackjack moments that need feedback. Use when designing, implementing or testing animations and interaction feedback.
---

# Micro-interactions

The UX expert owns `docs/ux/micro-interactions.md`. Every entry uses this format:

| Moment | Trigger | Feedback (visual / sound / haptic) | Duration | Easing | Reduced-motion fallback | Component / tool |
|---|---|---|---|---|---|---|
| Card dealt | Card drawn from shoe | Slides from shoe to hand, slight rotation settle | 250ms, 150ms stagger | ease-out (spring, low bounce) | Fade in 100ms | Motion |

## Moments that must be specified
- **Dealing:** initial four cards (staggered), hit card, dealer hole-card flip on reveal.
- **Chips & bets:** placing a chip, changing bet, payout sliding to the player, losing bet collected.
- **Count panel:** running/true count change (brief number roll + subtle pulse; never flashy).
- **Coach:** "basic strategy says…" hint, correct-play confirmation, mistake explanation.
- **Outcomes:** win, lose, push, blackjack (the one bigger celebration), bust, surrender.
- **Controls:** press, hover, focus, disabled (action not legal), loading (waiting for the API).
- **Shoe:** cut card reached / reshuffling.
- **Simulation:** progress while running, results appearing.

## Timing guidelines
- Button feedback 100–150ms. Card movement 200–350ms. Outcome banners ≤ 800ms.
- Never block input longer than the animation that explains the state change.
- Offer an **animation speed** setting (normal / fast / off); simulation mode never animates hands.
- Prefer `transform` and `opacity`; never animate layout or `backdrop-filter` blur.
- Motion must never be the only signal: pair with text/ARIA live announcements.
- Honour `prefers-reduced-motion`: swap movement for short fades.

## Tools
Motion (Framer Motion) for custom moves; React Bits for animated text/counters/cards; 21st.dev for interactive
controls. See the `component-sourcing` skill.
