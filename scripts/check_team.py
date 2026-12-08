#!/usr/bin/env python3
"""Check the agent team against the Claude Code and Claude Agent Skills rules.

Run from the repository root:  python3 scripts/check_team.py
Exits 1 and lists the problems if anything fails.
"""
import glob
import json
import os
import re
import sys

import yaml

problems = []
NAME_RE = re.compile(r"^[a-z0-9-]{1,64}$")
XML_RE = re.compile(r"<[^>]+>")


def frontmatter(path):
    text = open(path, encoding="utf-8").read()
    if not text.startswith("---\n"):
        problems.append(f"{path}: frontmatter must start on line 1")
        return {}, ""
    _, fm, body = text.split("---", 2)
    return yaml.safe_load(fm) or {}, body


# Skills
skills = {}
for path in sorted(glob.glob(".claude/skills/*/SKILL.md")):
    folder = os.path.basename(os.path.dirname(path))
    fm, body = frontmatter(path)
    name, desc = fm.get("name", ""), fm.get("description", "")
    if name != folder:
        problems.append(f"{path}: name '{name}' should match folder '{folder}'")
    if not NAME_RE.match(name) or "claude" in name or "anthropic" in name:
        problems.append(f"{path}: invalid name '{name}'")
    if not desc or len(desc) > 1024 or XML_RE.search(desc):
        problems.append(f"{path}: description must be 1-1024 chars with no XML tags (has {len(desc)})")
    if len(body.splitlines()) >= 500:
        problems.append(f"{path}: body has {len(body.splitlines())} lines (limit 500)")
    evals_path = os.path.join(os.path.dirname(path), "evals.json")
    try:
        evals = json.load(open(evals_path, encoding="utf-8"))
        if len(evals) < 3 or any(not e.get("query") or not e.get("expected_behavior") for e in evals):
            problems.append(f"{evals_path}: needs at least 3 evals with query and expected_behavior")
    except (OSError, ValueError) as err:
        problems.append(f"{evals_path}: {err}")
    skills[name] = path

# Agents
agents = {}
for path in sorted(glob.glob(".claude/agents/*.md")):
    fm, body = frontmatter(path)
    name = fm.get("name", "")
    agents[name] = path
    if not fm.get("description"):
        problems.append(f"{path}: missing description")
    for skill in fm.get("skills", []):
        if skill not in skills:
            problems.append(f"{path}: unknown skill '{skill}'")
    if "## Who you are" not in body:
        problems.append(f"{path}: missing '## Who you are' (name and personality)")
    if f"knowledge/{name}/" not in body:
        problems.append(f"{path}: does not read knowledge/{name}/")
    if not os.path.isfile(f"knowledge/{name}/README.md"):
        problems.append(f"knowledge/{name}/README.md is missing")

# Orchestrator wiring
orch_fm, orch_body = frontmatter(".claude/agents/orchestrator.md")
allowed = re.search(r"Agent\(([^)]*)\)", orch_fm.get("tools", ""))
allowed = {a.strip() for a in allowed.group(1).split(",")} if allowed else set()
team = set(agents) - {"orchestrator"}
if allowed != team:
    problems.append(f"orchestrator Agent(...) list {sorted(allowed)} != team {sorted(team)}")
for member in team:
    if f"`{member}`" not in orch_body:
        problems.append(f"orchestrator roster is missing `{member}`")

print(f"{len(agents)} agents, {len(skills)} skills checked.")
if problems:
    print("PROBLEMS:")
    for p in problems:
        print(" -", p)
    sys.exit(1)
print("All checks passed.")
