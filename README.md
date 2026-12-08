# blackjack812

A proof-of-concept blackjack lab for experimenting with blackjack techniques (basic strategy, card counting,
bet spreads), built on the [Deck of Cards API](https://deckofcardsapi.com/) and deployed on Netlify.
Play money only, for education.

## Meet the team

Talk to **Ace** for anything that needs the team. Ace plans the work and calls the others:

```bash
claude --agent orchestrator
```

Or talk to one specialist directly:

| Name | Role | Start a chat |
|---|---|---|
| Ace | Orchestrator, the pit boss | `claude --agent orchestrator` |
| Penny | Product owner, the pragmatic producer | `claude --agent product-owner` |
| Hilo | Blackjack expert, the professor of the felt | `claude --agent blackjack-expert` |
| Maya | UX expert, the journey mapper | `claude --agent ux-expert` |
| Lumen | UI expert, the glass artisan | `claude --agent ui-expert` |
| Atlas | Architect, the systems thinker | `claude --agent architect` |
| Dex | Game engineer, the builder | `claude --agent game-engineer` |
| Quinn | QA tester, the friendly skeptic | `claude --agent qa-tester` |
| Nova | Netlify expert, the launch specialist | `claude --agent netlify-expert` |
| Echo | Meta agent, the team coach | `claude --agent meta-agent` |

## Give an agent knowledge

Drop files (Markdown is best) into that agent's folder in `knowledge/`, e.g. `knowledge/blackjack-expert/` for Hilo.
`knowledge/shared/` is read by everyone. Agents read their folder at the start of every task. No secrets: it's on GitHub.

## What's where

- `.claude/agents/`: the 10 agents (name, personality, job, tools, skills)
- `.claude/skills/`: the 13 skills, each with `evals.json` (3 test scenarios)
- `knowledge/`: per-agent and shared knowledge folders
- `flash-docs/`: Deck of Cards API research and the team plan (`flash-docs/agent-roles.md`)
- `scripts/check_team.py`: checks agents and skills against the Claude Code and Agent Skills rules
