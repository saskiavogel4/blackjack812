---
name: project-conventions
description: Folder layout, where each agent writes its outputs, code style, git rules and the ground rules for the blackjack proof of concept. Use before creating or changing any file in this repository.
---

# Project conventions

## Ground rules
- Educational tool for experimenting with blackjack techniques. **Play money only.** No real-money features,
  no gambling links, a visible "for education, not gambling advice" note.
- Keep it a **proof of concept**: smallest thing that proves the idea; anything else goes to "later".
- Research lives in `flash-docs/` — read it, don't duplicate it.
- The user adds knowledge in `knowledge/`; agents read it but don't edit it unless the user asks.

## Folder layout
```
flash-docs/            research (read-only unless the user asks)
knowledge/<agent-id>/  each agent's personal knowledge folder (added by the user; read at task start)
knowledge/shared/      knowledge every agent reads
docs/
  project-status.md    orchestrator's running status and decision log
  product/             product owner: scope.md, acceptance-criteria.md
  blackjack/           blackjack expert: rules-spec.md, edge-cases.md, strategy notes
  ux/                  UX expert: personas.md, journey-map.md, flows.md, micro-interactions.md, usability-review.md
  ui/                  UI expert: style-guide.md, components.md, mockups/
  architecture/        architect: overview.md, decisions/NNN-title.md
  qa/                  tester: test-plan.md, reports/
  deploy/              Netlify expert: deploy.md
src/
  engine/              pure TypeScript game logic (no React, no fetch)
  strategy/            strategy tables (JSON), counting systems, bet spreads
  cards/               CardSource interface, ApiCardSource, LocalCardSource (seeded)
  sim/                 simulation runner (Web Worker) and stats
  ui/                  React screens and components (ui/components/ wraps third-party components)
tests/                 unit (Vitest) and e2e (Playwright)
netlify.toml
```
The architect may refine this layout; record any change in an architecture decision and update this skill.

## Code
- React + Vite + TypeScript (strict) + Tailwind + shadcn/ui; Motion for animation.
- `src/engine`, `src/strategy`, `src/cards`, `src/sim` never import React.
- Data over code: rules and strategies are JSON/config, not hard-coded branches.
- Small, named functions; no dead code; no secrets in the repo.

## Git
- The user wants all work on the `main` branch on GitHub.
- Small commits with clear messages ("Add hand evaluator", not "updates").
- Agents commit their own files; the **orchestrator** pushes and confirms with the user before anything
  irreversible (force pushes, deleting files, production deploys).
