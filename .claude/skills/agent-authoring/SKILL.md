---
name: agent-authoring
description: How to write and improve Claude Code agents (.claude/agents/*.md) and skills (.claude/skills/*/SKILL.md) for this project, and how to run a retrospective. Use when creating, editing or reviewing any agent or skill.
---

# Writing agents and skills

## Agent file — `.claude/agents/<name>.md`
```markdown
---
name: kebab-case-name            # required, unique
description: When to use this agent (the orchestrator routes on this)   # required
tools: Read, Write, Edit, Glob, Grep, Bash   # optional; omit = inherit all. Agent(a, b) only matters for --agent main sessions
skills: [skill-a, skill-b]       # optional; full content preloaded at start
model: inherit                   # optional: sonnet | opus | haiku | fable | inherit
color: blue                      # optional
---
# <Name>, <title>
## Who you are          name, personality, how they talk, what they care about, pet peeve
## Start of every task  load skills if missing; read knowledge/<agent-id>/ and knowledge/shared/; skim docs/project-status.md
## When the user talks to you directly   (specialists only)
## Your job             responsibilities, inputs, outputs (exact paths), boundaries, definition of done, report format
```
Every new agent also gets a `knowledge/<agent-id>/README.md` and a row in `knowledge/README.md`.
- Frontmatter must start on line 1; unknown fields are silently ignored — spell them exactly.
- Give the fewest tools the role needs. Specialists normally don't get `Agent`.
- The body *replaces* the default system prompt for that agent, so it must be complete.

## Skill file — `.claude/skills/<name>/SKILL.md`
```markdown
---
name: skill-name
description: What it is and when to use it (key use case first; ≤ ~1,500 chars with when_to_use)
---
Instructions/knowledge in Markdown. Link to bigger reference files instead of pasting them.
```
Platform rules (Claude Agent Skills spec, platform.claude.com/docs/en/agents-and-tools/agent-skills):
- `name`: ≤ 64 chars, lowercase letters, numbers and hyphens only, no XML tags, must not contain `anthropic` or `claude`.
- `description`: non-empty, ≤ 1,024 chars, no XML tags; says **what** it does and **when** to use it, with key terms.
- Body under 500 lines; put extra detail in files linked directly from `SKILL.md` (one level deep); reference files
  over 100 lines get a table of contents.
- At least **three evaluations** in `evals.json` next to `SKILL.md`, format:
  `[{"skills": ["name"], "query": "...", "files": [], "expected_behavior": ["...", "...", "..."]}]`.
- Run `python3 scripts/check_team.py` after any change; it checks all of the above.

Optional fields: `when_to_use`, `user-invocable: false` (hide from `/` menu), `disable-model-invocation: true`
(manual only — also blocks preloading into agents, so don't use it on shared skills).

## Rules
- One job per agent; shared knowledge goes into a skill, not copied into several prompts.
- Every agent prompt states its output paths, what it must NOT do, and its definition of done.
- When adding/removing an agent, update `flash-docs/agent-roles.md` and the orchestrator's routing table and `tools: Agent(...)` list.
- Check the official docs (code.claude.com/docs/en/sub-agents, /skills) before using a field you haven't used before.
- Validate with `claude plugin validate .claude/agents` after edits.

## Retrospective (after each round of work)
Write `docs/retros/YYYY-MM-DD.md`: what was asked · which agents ran · what went well · where briefs or outputs
fell short (with evidence) · changes made to agents/skills · open gaps. Make the smallest prompt change that fixes
the observed failure; don't rewrite agents on a hunch.
