---
name: qa-testing
description: The project's test strategy - Vitest unit tests, Playwright end-to-end, visual and accessibility checks, API failure tests, simulation sanity checks and bug report format. Use when writing or running tests or reporting bugs.
---

# QA & testing

## Layers
| Layer | Tool | What |
|---|---|---|
| Unit | Vitest | Hand evaluation, dealer play (S17/H17), settlement, strategy lookups, counting, seeded shoe |
| Rules edge cases | Vitest (table-driven) | Every case in `docs/blackjack/edge-cases.md` and the `blackjack-rules` skill |
| Simulation sanity | Vitest (long-running, tagged) | Basic strategy edge within tolerance of the benchmark (see `blackjack-strategy`): use ≥ 1M hands and check within ~2–3 SE |
| Reproducibility | Vitest | Same seed + same strategy → identical results |
| API client | Vitest with mocked `fetch` | Success, overdraw (200 + success:false), expired deck (404 → new shoe), network error, AD image |
| End-to-end | Playwright (`--trace off` unless debugging) | Play a full round; split; double; simulation run; settings |
| Visual | Playwright screenshots | Each screen at 390×844 (phone) and 1440×900 (desktop) vs UI mockups |
| Accessibility | `@axe-core/playwright` + manual | See `accessibility` skill |
| Performance | Playwright CPU throttling | Glass/animations stay smooth on a mid-range phone profile |

E2E tests must not depend on live API randomness: route API calls to fixtures (`page.route`) or use `LocalCardSource`.

## Bug report (`docs/qa/reports/`)
```
Title: <short, specific>
Severity: blocker | major | minor | cosmetic
Steps: 1. … 2. …
Expected: …
Actual: …
Evidence: test name / screenshot / log
Owner: engineer | ux-expert | ui-expert | blackjack-expert
```
Route design problems to UX/UI, rules disputes to the blackjack expert, code defects to the engineer.
