# Agent roles & skills for the blackjack proof of concept

Plan for the agents (and their skills) that will build a simple blackjack technique lab on top of the
Deck of Cards API, deployed to Netlify. Based on the research in this folder.

**Status:** built. The agents live in `.claude/agents/` and the skills in `.claude/skills/` (see "Built files" below).

## How to use the team
From the repository folder, start Claude Code as the orchestrator and talk to it:

```bash
claude --agent orchestrator
```

Ace (the orchestrator) plans the work and calls the other nine agents. To talk to one specialist directly, start
them the same way, e.g. `claude --agent blackjack-expert` for Hilo (full list in the root `README.md`).

## Team at a glance (10 roles)

| # | Name | Role | Personality | One-line job |
|---|---|---|---|---|
| 1 | Ace | Orchestrator | The pit boss: calm, warm, decisive | Main agent you talk to; plans, routes, checks, reports |
| 2 | Echo | Meta agent | The team coach: reflective, evidence-first | Builds and improves the other agents and skills |
| 3 | Penny | Product owner | The pragmatic producer: ruthless about scope | Keeps the PoC small; defines "done" |
| 4 | Hilo | Blackjack expert | The professor of the felt: precise, dry wit, maths over myths | Rules, strategy tables, card counting, benchmarks |
| 5 | Maya | UX expert | The journey mapper: empathetic storyteller | Customer journey, flows, micro-interactions |
| 6 | Lumen | UI expert | The glass artisan: aesthete, readability-obsessed | Apple-style glassmorphism visual design and design system |
| 7 | Atlas | Architect | The systems thinker: calm, allergic to complexity | Tech stack, structure, data contracts |
| 8 | Dex | Game engineer | The builder: upbeat, test-first | Writes the code |
| 9 | Quinn | Tester (QA) | The friendly skeptic: meticulous | Proves it's correct, usable and accessible |
| 10 | Nova | Netlify expert | The launch specialist: methodical, checklist lover | Builds and deploys to Netlify |

Every agent has a **personal knowledge folder** at `knowledge/<agent-id>/` (plus `knowledge/shared/` for everyone),
which it reads at the start of every task.

## Tech stack implied by these choices

Using 21st.dev and React Bits means a **React** app:

- **React + Vite**, TypeScript recommended
- **Tailwind CSS** + **shadcn/ui** setup (both libraries install components through the shadcn CLI)
- **Motion** (Framer Motion) for micro-interactions not covered by a ready-made component
- Static build (`npm run build` → `dist/`), deployed on Netlify

---

## 1. Orchestrator — the only agent you talk to
Turns your requests into tasks, decides which agent does each one, and checks results before reporting back.

**Skills**
- **Clarify the request:** asks questions until the task is clear.
- **Break down the work:** splits it into tasks with an order and dependencies.
- **Route tasks:** knows each agent's job and when to call it.
- **Write handoff briefs:** gives each agent its goal, inputs, files and definition of done (agents don't share memory).
- **Integrate results:** merges outputs, spots conflicts between agents (e.g. UX flow vs. UI layout vs. engineering effort), runs the final acceptance check.
- **Report progress:** short status updates in plain language.

## 2. Meta agent — builds and improves the other agents
Writes and tunes the other agents and their skills, and reviews what went wrong after each round.

**Skills**
- **Write agent definitions:** role, tools, limits, output format.
- **Write skills:** turns knowledge such as `flash-docs` into reusable skill files.
- **Check agent quality:** compares outputs against the brief; rewrites prompts that keep failing.
- **Find gaps:** notices when no role covers a task and proposes a new one.

## 3. Product owner — business expert
Keeps the proof of concept small and decides what "done" means.

**Skills**
- **Scope the proof of concept:** must-have, nice-to-have and out-of-scope lists.
- **Write acceptance criteria:** testable "given / when / then" statements per feature.
- **Prioritise:** orders features; cuts anything that doesn't serve the goal of testing techniques.
- **Handle risk and compliance:** play money only, "for education, not gambling advice" disclaimer, no real-money features.
- **Check licences and plans:** confirms the free tiers of 21st.dev and React Bits cover what's needed (21st.dev's free plan is limited; React Bits has a Pro tier).

## 4. Blackjack expert — rules and strategy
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

## 5. UX expert — customer journey and micro-interactions — NEW
Owns how the app *feels to use*: who it's for, how they move through it, and the small moments of feedback
that make it clear and satisfying.

**Skills**
- **Personas:** e.g. "learning basic strategy", "practising counting", "comparing strategies with simulations".
- **Customer journey mapping:** first visit → learn the table → play hands → get strategy feedback → run a simulation → read results; with the goal, emotion and pain point at each step.
- **User flows and wireframes:** play mode, practice/coach mode, simulation mode, settings (rule variants).
- **Onboarding:** a first-time walkthrough that explains the table, the count and the controls without a wall of text.
- **Micro-interaction design:** specifies trigger → feedback → duration → easing for each key moment:
  - card deal and flip, dealer hole-card reveal
  - chip placement and payout
  - running/true count updating
  - "correct play" / "basic strategy says…" coaching feedback
  - win / lose / push / blackjack / bust moments
  - button press, disabled and loading states (API calls take time)
- **Component sourcing:** picks interaction components from **React Bits** (animated text, backgrounds, interactive cards, micro-interactions) and **21st.dev** (React/Tailwind/shadcn components and blocks) and hands the list to the UI expert and engineer.
- **Feedback for learning:** making strategy mistakes visible and teachable without nagging.
- **Motion accessibility:** honours `prefers-reduced-motion`; motion never carries meaning alone.
- **Usability review:** heuristic review (Nielsen's 10) of each build, plus a short think-aloud test script.

**Outputs:** personas, journey map, flow diagrams, wireframes, a micro-interaction spec table, a component shortlist.

## 6. UI expert — Apple-style glassmorphism — NEW
Owns how the app *looks*: a glassmorphism visual language in the spirit of Apple's translucent "glass"
interfaces (frosted, layered, depth over flat colour).

**Skills**
- **Glassmorphism craft:** translucent layers with `backdrop-filter: blur()` and saturation, subtle borders and highlights, soft shadows, layered depth over a rich background (e.g. a felt-table gradient).
- **Readable glass:** keeps text contrast at WCAG AA on top of blurred backgrounds (tinted fallbacks, text shadows where needed); supports `prefers-reduced-transparency` and dark/light modes.
- **Design tokens:** colours, blur levels, radii, spacing, shadows and type scale as Tailwind theme tokens, so every component shares one look.
- **Typography and iconography:** Apple-like system font stack (SF Pro via `-apple-system`), clear hierarchy for totals, counts and bankroll.
- **Component styling:** restyles chosen React Bits / 21st.dev / shadcn components to match the glass system instead of mixing styles.
- **Card table layout:** dealer area, player hands (including splits), chip tray, count panel, controls; responsive from phone to desktop.
- **Data display:** glass panels for the simulation stats and charts, readable at a glance.
- **Performance awareness:** backdrop blur is expensive; limits how many blurred layers stack, especially on mobile.

**Outputs:** style guide, Tailwind token config, annotated mockups of each screen, styled component list.

## 7. Architect
Makes the technical decisions and sets the boundaries between parts of the code.

**Skills**
- **Stack choice:** React + Vite + Tailwind + shadcn/ui (required by 21st.dev and React Bits), TypeScript, Motion; no backend unless truly needed.
- **Module boundaries:** game logic, strategy, card source and UI kept apart; game logic is plain TypeScript with no React code so the simulator can reuse it.
- **Card source design:** one interface, two versions (see `blackjack-notes.md`): the API for play, a local seeded shoe for repeatable simulations.
- **Data contracts:** shared shapes for cards, hands, game state and simulation results.
- **Component strategy:** where 21st.dev / React Bits components live (shadcn's `components/ui`), how they're wrapped, and keeping bundle size sensible.
- **Decision records:** a short note per choice saying why.

## 8. Game engineer — builds it
One coding agent is enough for a proof of concept.

**Skills**
- **Deck of Cards API client:** handles the quirks — `success:false` on HTTP 200, expired deck → 404, the `AD` image exception. Built from `flash-docs`.
- **Game state machine:** betting → dealing → player turns → dealer turn → settlement.
- **Hand evaluation:** soft/hard totals, blackjack and bust detection.
- **Seeded RNG and local shoe:** replay the same shuffle against different strategies.
- **Simulation runner:** thousands of hands with a chosen strategy (in a Web Worker so the UI doesn't freeze); stats (win/loss/push, expected value, bankroll curve).
- **React implementation:** builds the screens from the UX flows and UI mockups.
- **Installing components:** adds React Bits / 21st.dev components with the shadcn CLI and adapts them to the design tokens.
- **Micro-interactions in code:** implements the UX spec with Motion and the chosen components, including reduced-motion fallbacks.

## 9. Tester (QA)
Proves the game is correct, usable and accessible — not just that it runs.

**Skills**
- **Unit tests:** hand totals, dealer soft-17 behaviour, settlement — built from the blackjack expert's edge-case table.
- **Simulation sanity check:** basic strategy should land near the published house edge; if not, there's a bug.
- **API failure tests:** expired deck, overdraw, network down; loading states shown correctly.
- **Browser tests:** Playwright runs that click through a full hand.
- **Visual checks:** screenshots of each screen against the UI mockups, at phone and desktop sizes.
- **Accessibility checks:** contrast on glass surfaces, keyboard play, screen-reader labels, reduced motion and reduced transparency respected.
- **Bug reports:** steps to reproduce, expected, actual.

## 10. Netlify expert
Owns deployment and nothing else.

**Skills**
- **`netlify.toml` setup:** build command `npm run build`, publish directory `dist`, Node version, SPA redirect (`/* → /index.html 200`).
- **Deploy workflow:** deploy from GitHub, preview per pull request, Netlify CLI for manual deploys.
- **Headers and security:** a security policy that still allows calls and images from `deckofcardsapi.com`; long cache headers for hashed assets.
- **Netlify Functions (optional):** a small proxy that caches API calls, if direct browser calls become a problem.
- **Environment and domain:** environment variables, custom domain, HTTPS.

---

## Add later if needed
- **Data visualisation** — richer charts comparing strategies.
- **Code reviewer** — separate check before merging (the tester covers most of this for a PoC).

## Shared skills
Write once, give to several agents.

| Shared skill | Used by |
|---|---|
| Deck of Cards API (from `flash-docs`) | Architect, engineer, tester, Netlify expert |
| Blackjack rule set and settings | Blackjack expert, UX expert, engineer, tester |
| Strategy tables (JSON) | Blackjack expert, engineer, tester |
| Glass design system (tokens + style guide) | UI expert, UX expert, engineer, tester |
| Component sourcing: 21st.dev & React Bits (shadcn CLI install) | UX expert, UI expert, architect, engineer |
| Micro-interaction spec format | UX expert, UI expert, engineer, tester |
| Accessibility (WCAG AA, reduced motion/transparency) | UX expert, UI expert, engineer, tester |
| Project conventions (folders, code style, git) | Every agent that writes code |

## Typical order of work
1. You → orchestrator.
2. Product owner sets the scope and "done" criteria.
3. Blackjack expert writes the rules spec, strategy tables and edge-case list.
4. UX expert maps the journey, flows and micro-interactions, and shortlists components.
5. UI expert designs the glass style guide and screen mockups (in step with UX).
6. Architect designs the structure and confirms the stack.
7. Engineer builds it.
8. Tester verifies logic, visuals and accessibility; failures go back to the engineer (or UX/UI if it's a design problem).
9. Netlify expert deploys it.
10. Meta agent reviews the round and improves the agents.

## Note on the orchestrator
The orchestrator runs as the **main session** (`claude --agent orchestrator`), which lets its `tools` field limit it to
calling only the nine team agents. Current Claude Code also lets subagents start their own subagents (up to three
layers deep); the specialists here are deliberately not given the `Agent` tool so all routing goes through the
orchestrator.

## Built files

### Agents — `.claude/agents/`
| File | Preloaded skills |
|---|---|
| `orchestrator.md` (Ace) | handoff-brief, project-conventions (loaded at session start) |
| `meta-agent.md` (Echo) | agent-authoring, project-conventions |
| `product-owner.md` (Penny) | poc-scoping, project-conventions |
| `blackjack-expert.md` (Hilo) | blackjack-rules, blackjack-strategy, project-conventions |
| `ux-expert.md` (Maya) | micro-interactions, component-sourcing, accessibility, glass-design-system, blackjack-rules, project-conventions |
| `ui-expert.md` (Lumen) | glass-design-system, component-sourcing, accessibility, micro-interactions, project-conventions |
| `architect.md` (Atlas) | deck-of-cards-api, component-sourcing, project-conventions |
| `game-engineer.md` (Dex) | deck-of-cards-api, blackjack-rules, blackjack-strategy, glass-design-system, component-sourcing, micro-interactions, accessibility, project-conventions |
| `qa-tester.md` (Quinn) | qa-testing, blackjack-rules, blackjack-strategy, deck-of-cards-api, accessibility, micro-interactions, glass-design-system, project-conventions |
| `netlify-expert.md` (Nova) | netlify-deploy, deck-of-cards-api, project-conventions |

### Skills — `.claude/skills/<name>/SKILL.md`
| Skill | What it holds |
|---|---|
| `deck-of-cards-api` | Endpoints, quirks and required client design (summarises this folder) |
| `blackjack-rules` | Default rules, variants, round flow, settlement, edge cases |
| `blackjack-strategy` | Basic strategy tables, Hi-Lo/KO/Omega II, true count, Illustrious 18, Fab 4, benchmarks, sample sizes |
| `glass-design-system` | Glassmorphism principles, starter tokens, typography, table layout, performance rules |
| `component-sourcing` | Choosing/installing React Bits & 21st.dev components with the shadcn CLI; component log |
| `micro-interactions` | Spec format, required moments, timing and easing guidelines |
| `accessibility` | WCAG 2.2 AA requirements, keyboard shortcuts, screen readers, reduced motion/transparency |
| `project-conventions` | Ground rules, folder layout, where each agent writes, code and git rules |
| `handoff-brief` | Orchestrator's delegation template and result checks |
| `agent-authoring` | How to write agents/skills; retrospective template |
| `poc-scoping` | PoC goal, starting MoSCoW proposal, acceptance-criteria format, risk checklist |
| `qa-testing` | Test layers and tools, simulation tolerance, bug report format |
| `netlify-deploy` | `netlify.toml`, CSP for the API, deploy workflow, optional Functions proxy |

### Standards followed
- **Claude Code subagents** (code.claude.com/docs/en/sub-agents): frontmatter fields, `Agent(...)` allowlist for the
  orchestrator, preloaded `skills`.
- **Claude Agent Skills** (platform.claude.com/docs/en/agents-and-tools/agent-skills): skill names ≤ 64 chars,
  lowercase/hyphens, no reserved words; descriptions ≤ 1,024 chars saying what and when; bodies < 500 lines;
  at least three evaluations per skill (`evals.json`).
- `python3 scripts/check_team.py` checks all of the above plus the wiring (skills exist, every agent has a
  personality and a knowledge folder, the orchestrator's roster matches the team).

### Verified
- `claude plugin validate .claude/agents` passes.
- `claude --agent orchestrator` loads, sees exactly the nine team agents and loads its skills.
- Test delegation: the orchestrator delegated a strategy question to `blackjack-expert`, which answered correctly from its preloaded skill.
- Talking directly: `claude --agent blackjack-expert` answers as Hilo and reads `knowledge/blackjack-expert/` (tested
  with a temporary note, which Hilo found and flagged as conflicting with the rules skill).
- `claude --agent orchestrator` introduces itself as Ace and lists the team by name.
