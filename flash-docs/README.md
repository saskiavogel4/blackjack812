# Flash Docs — Deck of Cards API research

Research notes on [deckofcardsapi.com](https://deckofcardsapi.com/), gathered before building a
blackjack game for experimenting with blackjack techniques (basic strategy, card counting, bet sizing).

Researched 2026-12-08 from three sources:
1. The official docs page (https://deckofcardsapi.com/)
2. The open-source server code (https://github.com/crobertsbmw/deckofcards, Django, last commit Jul 2025)
3. Live calls against the API to confirm behaviour the docs leave out

## Files

| File | What's in it |
|---|---|
| [api-reference.md](api-reference.md) | Every endpoint, its parameters, sample responses, error cases |
| [blackjack-notes.md](blackjack-notes.md) | How to use the API for blackjack, its pitfalls, and a suggested design |
| [cheatsheet.md](cheatsheet.md) | One-page quick reference: URLs, card codes, card→point mapping |
| [agent-roles.md](agent-roles.md) | The agent team (10 roles) and their skills: built in .claude/agents and .claude/skills |

## TL;DR

- **No key, no sign-up, CORS enabled** (`Access-Control-Allow-Origin: *`): call it straight from browser JS.
- Base URL: `https://deckofcardsapi.com/api/deck/`
- All endpoints are plain `GET` (POST also works with the same parameters).
- Make a 6-deck blackjack shoe in one call: `/api/deck/new/shuffle/?deck_count=6` → keep the `deck_id`.
- Draw: `/api/deck/<deck_id>/draw/?count=N`. Reshuffle the whole shoe: `/api/deck/<deck_id>/shuffle/`.
- Ten is code `0` (e.g. `0H`), and its `value` is the string `"10"`. Faces come back as `"JACK"`, `"QUEEN"`, `"KING"`, aces as `"ACE"`.
- **Piles do not work with multiple decks.** For a 6-deck shoe, keep hands, the discard tray and the running count in your own code.
- Decks are deleted after **2 weeks** without use.
- Max **20 decks** per deck_id, min 1.
- Overdrawing does not error out with a 4xx: you get HTTP 200, `"success": false`, and whatever cards were left.
- No documented rate limit and no limiter in the source, but the provider asks users to be polite. For simulating
  thousands of hands, use a local shoe (see blackjack-notes.md).
