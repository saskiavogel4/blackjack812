---
name: deck-of-cards-api
description: How to use the Deck of Cards API (deckofcardsapi.com) correctly for a multi-deck blackjack shoe - endpoints, response shapes, quirks and error handling. Use when writing, reviewing, testing or deploying code that calls the API.
---

# Deck of Cards API

Full research: `flash-docs/api-reference.md`, `flash-docs/blackjack-notes.md`, `flash-docs/cheatsheet.md`.
Read them when you need more detail than this page.

## Essentials
- Base URL `https://deckofcardsapi.com/api/deck/`. No key. CORS open (`Access-Control-Allow-Origin: *`).
- All calls are GET (POST also accepted with the same params).
- Every response has `success` (boolean); failures add `error` (string).

| Need | Call |
|---|---|
| New shuffled 6-deck shoe | `new/shuffle/?deck_count=6` → keep `deck_id` (remaining 312) |
| Draw N cards | `<deck_id>/draw/?count=N` |
| Cards left, no draw | `<deck_id>/` (undocumented, exists in source) |
| Put every card back + reshuffle (keeps deck count) | `<deck_id>/shuffle/` |
| Shuffle only undealt cards | `<deck_id>/shuffle/?remaining=true` |

Card object: `{ code: "KH", value: "KING", suit: "HEARTS", image, images: { png, svg } }`.

## Quirks you MUST handle
1. **Ten** is code `0` (`0H`), value string `"10"`. Faces: `JACK`, `QUEEN`, `KING`; ace `ACE`.
2. **Overdraw → HTTP 200** with `success:false`, the leftover cards, `remaining:0`. Check `success` and `cards.length`.
   Reshuffle long before this (cut card at ~75% penetration: reshuffle when `remaining < 78` of 312).
3. **Expired/unknown deck → HTTP 404** `{"success":false,"error":"Deck ID does not exist."}`. Decks expire after
   2 weeks idle. Recover by creating a new shoe.
4. **Piles and `/return/` do not work with multiple decks** (cards silently dropped). Keep hands, discards and
   counts in app state. Never use piles for the shoe.
5. **Ace of Diamonds image** is `aceDiamonds.png/.svg`, not `AD.png`. Use the `image` fields from responses; if you
   build URLs locally, special-case `AD`.
6. `deck_count` must be 1–20. Validate numbers before sending (non-numeric `count` likely causes a 500).
7. One HTTP round-trip per draw: draw 4 for the initial deal, 1 per hit. Never run bulk simulations against the API.

## Required design
Wrap the API behind the project's `CardSource` interface (`newShoe`, `draw`, `remaining`, `reshuffle`).
`ApiCardSource` is for interactive play; `LocalCardSource` (seeded, same card shape) is for simulations and tests.

## Minimal client
```ts
const BASE = "https://deckofcardsapi.com/api/deck";
async function call<T>(path: string): Promise<T> {
  const res = await fetch(`${BASE}/${path}`);
  const data = await res.json();
  if (res.status === 404) throw new DeckExpiredError(data.error);
  if (!data.success) throw new DeckApiError(data.error ?? "Deck API error", data);
  return data as T;
}
```
Be polite: no polling, no request bursts, cache the `deck_id`, show a loading state while a request is in flight.
