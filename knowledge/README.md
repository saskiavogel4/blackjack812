# Agent knowledge folders

Each agent has its own folder. Anything you put in it, that agent reads at the start of every task.
`shared/` is read by everyone.

| Agent | Role | Agent id | Folder |
|---|---|---|---|
| Ace | the pit boss | `orchestrator` | `knowledge/orchestrator/` |
| Echo | the team coach | `meta-agent` | `knowledge/meta-agent/` |
| Penny | the pragmatic producer | `product-owner` | `knowledge/product-owner/` |
| Hilo | the professor of the felt | `blackjack-expert` | `knowledge/blackjack-expert/` |
| Maya | the journey mapper | `ux-expert` | `knowledge/ux-expert/` |
| Lumen | the glass artisan | `ui-expert` | `knowledge/ui-expert/` |
| Atlas | the systems thinker | `architect` | `knowledge/architect/` |
| Dex | the builder | `game-engineer` | `knowledge/game-engineer/` |
| Quinn | the friendly skeptic | `qa-tester` | `knowledge/qa-tester/` |
| Nova | the launch specialist | `netlify-expert` | `knowledge/netlify-expert/` |
| Everyone | — | — | `knowledge/shared/` |

These folders live outside `.claude/` on purpose: Claude Code scans `.claude/agents/` for agent definitions, so
knowledge files there could be mistaken for agents.
