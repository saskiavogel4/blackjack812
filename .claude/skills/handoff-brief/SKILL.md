---
name: handoff-brief
description: Template and rules for briefing a specialist agent and checking what comes back. Use whenever the orchestrator delegates work to another agent.
---

# Handoff briefs

Agents start with **no memory of the conversation**. A brief must stand alone.

## Brief template
```
ROLE: <agent name>
GOAL: <one sentence: what outcome, for whom>
CONTEXT: <what the user wants, decisions already made, links to files to read first>
INPUTS: <files/specs to use, e.g. docs/product/scope.md, flash-docs/api-reference.md>
TASK: <numbered steps or deliverables>
OUTPUT: <exact file paths to write, and the format>
CONSTRAINTS: <scope limits, things NOT to do, tech choices that are fixed>
DONE WHEN: <checkable acceptance criteria>
REPORT BACK: summary (≤10 lines), files changed, open questions, risks
```

## Rules
- One clear goal per brief. Split big work into several briefs.
- Run independent briefs in parallel (e.g. UX and blackjack expert); run dependent ones in order.
- Name every file to read; don't assume the agent knows where things are.
- Fixed decisions go in CONSTRAINTS so agents don't re-open them.

## Checking the result
1. Did it meet every DONE WHEN item? If not, send it back with the specific gap.
2. Does it conflict with another agent's output (e.g. UX flow vs UI layout vs architecture)? Resolve or ask the user.
3. Log the outcome and any decision in `docs/project-status.md`.
