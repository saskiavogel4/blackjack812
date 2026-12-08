---
name: poc-scoping
description: How to scope the blackjack proof of concept with MoSCoW, write given/when/then acceptance criteria, and keep risk and compliance in check. Use when defining or changing what gets built.
---

# Scoping the proof of concept

## Goal of the PoC
Let the user **play blackjack against a real shuffled shoe** and **compare blackjack techniques** (basic strategy,
card counting, bet spreads) with simulations — in a polished glass UI, deployed on Netlify.

## Starting proposal (the product owner confirms or changes it with the user)
**Must have**
- Play rounds vs the dealer with a 6-deck shoe from the Deck of Cards API (hit, stand, double, split).
- Basic-strategy coach: shows the correct play and flags mistakes.
- Hi-Lo running count and true count display (toggle on/off).
- Simulation mode: run N hands with a seeded local shoe; compare two strategies (e.g. basic vs basic + Hi-Lo bet spread); show EV, win/loss/push, bankroll chart.
- Rule settings: decks, S17/H17, 3:2 vs 6:5.
- Glass UI with key micro-interactions; works on phone and desktop; deployed on Netlify.

**Should have:** surrender, insurance, Illustrious 18 deviations, animation speed setting.
**Could have:** KO / Omega II, onboarding walkthrough, session history saved in the browser.
**Won't have (PoC):** accounts, backend database, real money, multiplayer, native apps.

## Acceptance criteria format
```
Feature: <name>
  Given <starting state>
  When <action>
  Then <observable result>
```
Each must-have feature gets at least one criterion the tester can check. Save to `docs/product/acceptance-criteria.md`.

## Risk & compliance checklist
- Play money only; "for education, not gambling advice" note visible.
- Third-party terms: Deck of Cards API (free, be polite), React Bits / 21st.dev licences and plan limits.
- No collection of personal data.
- Netlify free tier limits are enough for the PoC.
