# Agent roles & skills for the blackjack proof of concept

Plan for the agents (and their skills) that will build a simple blackjack technique lab on top of the
Deck of Cards API, deployed to Netlify. Based on the research in this folder.

## Core team (8 roles)

### 1. Orchestrator — the only agent you talk to
Turns your requests into tasks, decides which agent does each one, and checks results before reporting back.

**Skills**
- **Clarify the request:** asks questions until the task is clear.
- **Break down the work:** splits it into tasks with an order and dependencies.
- **Route tasks:** knows each agent's job and when to call it.
- **Write handoff briefs:** gives each agent its goal, inputs, files and definition of done (agents don't share memory).
- **Integrate results:** merges outputs, spots conflicts between agents, runs the final acceptance check.
- **Report progress:** short status updates in plain language.

### 2. Meta agent — builds and improves the other agents
Writes and tunes the other agents and their skills, and reviews what went wrong after each round.

**Skills**
- **Write agent definitions:** role, tools, limits, output format.
- **Write skills:** turns knowledge such as `flash-docs` into reusable skill files.
- **Check agent quality:** compares outputs against the brief; rewrites prompts that keep failing.
- **Find gaps:** notices when no role covers a task and proposes a new one.

### 3. Product owner — business expert
Keeps the proof of concept small and decides what "done" means.

**Skills**
- **Scope the proof of concept:** must-have, nice-to-have and out-of-scope lists.
- **Write acceptance criteria:** testable "given / when / then" statements per feature.
- **Prioritise:** orders features; cuts anything that doesn't serve the goal of testing techniques.
- **Handle risk and compliance:** play money only, "for education, not gambling advice" disclaimer, no real-money features.

### 4. Blackjack expert — rules and strategy
Can be split into two agents later (rules / strategy and counting).

**Rules skills**
- **Rules spec:** dealing order, naturals, hit / stand / double / split / surrender / insurance, dealer hits or stands on soft 17, payouts (3:2 vs 6:5).
- **Rule variants as settings:** number of decks, re-splitting, double after split, penetration.
- **Edge cases:** table of tricky hands with the correct outcome (split aces, 21 after a split, push vs dealer blackjack, ...).

**Strategy skills**
- **Basic strategy as data:** hard, soft and pair tables as JSON, not hard-coded logic.
- **Card counting:** running count and true count (using the API's `remaining`), with swappable systems: Hi-Lo, KO, Omega II.
- **Bet spreads and deviations:** true count → bet size; "Illustrious 18" index plays.
- **Benchmarks:** published house-edge numbers per rule set, to check the simulator against.

### 5. Architect
Makes the technical decisions and sets the boundaries between parts of the code.

**Skills**
- **Static-first design:** plain HTML/JS app, no backend unless truly needed.
- **Module boundaries:** game logic, strategy, card source and UI kept apart; game logic has no UI code so the simulator can reuse it.
- **Card source design:** one interface, two versions (see `blackjack-notes.md`): the API for play, a local seeded shoe for repeatable simulations.
- **Data contracts:** shared shapes for cards, hands, game state and simulation results.
- **Decision records:** a short note per choice saying why.

### 6. Game engineer — builds it
One coding agent is enough for a proof of concept.

**Skills**
- **Deck of Cards API client:** handles the quirks — `success:false` on HTTP 200, expired deck → 404, the `AD` image exception. Built from `flash-docs`.
- **Game state machine:** betting → dealing → player turns → dealer turn → settlement.
- **Hand evaluation:** soft/hard totals, blackjack and bust detection.
- **Seeded RNG and local shoe:** replay the same shuffle against different strategies.
- **Simulation runner:** thousands of hands with a chosen strategy; stats (win/loss/push, expected value, bankroll curve).
- **UI:** card images, buttons, count display, simple results chart.

### 7. Tester (QA)
Proves the game is correct, not just that it runs.

**Skills**
- **Unit tests:** hand totals, dealer soft-17 behaviour, settlement — built from the blackjack expert's edge-case table.
- **Simulation sanity check:** basic strategy should land near the published house edge; if not, there's a bug.
- **API failure tests:** expired deck, overdraw, network down.
- **Browser tests:** Playwright runs that click through a full hand.
- **Bug reports:** steps to reproduce, expected, actual.

### 8. Netlify expert
Owns deployment and nothing else.

**Skills**
- **`netlify.toml` setup:** build command, publish directory, redirects.
- **Deploy workflow:** deploy from GitHub, preview per pull request, Netlify CLI for manual deploys.
- **Headers and security:** a security policy that still allows calls and images from `deckofcardsapi.com`.
- **Netlify Functions (optional):** a small proxy that caches API calls, if direct browser calls become a problem.
- **Environment and domain:** environment variables, custom domain, HTTPS.

## Add later if needed
- **UX / visual designer** — if the default look isn't good enough.
- **Data visualisation** — richer charts comparing strategies.
- **Code reviewer** — separate check before merging (the tester covers most of this for a PoC).

## Shared skills
Write once, give to several agents.

| Shared skill | Used by |
|---|---|
| Deck of Cards API (from `flash-docs`) | Architect, engineer, tester, Netlify expert |
| Blackjack rule set and settings | Blackjack expert, engineer, tester |
| Strategy tables (JSON) | Blackjack expert, engineer, tester |
| Project conventions (folders, code style, git) | Every agent that writes code |

## Typical order of work
1. You → orchestrator.
2. Product owner sets the scope and "done" criteria.
3. Blackjack expert writes the rules spec, strategy tables and edge-case list.
4. Architect designs the structure.
5. Engineer builds it.
6. Tester verifies it; failures go back to the engineer.
7. Netlify expert deploys it.
8. Meta agent reviews the round and improves the agents.

## Note on the orchestrator
In Claude Code, sub-agents most likely can't call other sub-agents, so the orchestrator should be the main
session you talk to (or an agent started as the main session), not a sub-agent. Confirm against the current
Claude Code docs before building the agents.
