# Deck of Cards API — Reference

Base URL: `https://deckofcardsapi.com/api/`

General behaviour (confirmed in the source code):
- Every parameter can be sent as a GET query string **or** POST form field.
- Every response is JSON with `Content-Type: application/json` and `Access-Control-Allow-Origin: *`.
- Every response has a boolean `success`. On failure there is also an `error` string.
- `deck_id` is a random 12-character lowercase/digit string, e.g. `"3p40paa87x90"`.
- A deck is thrown away after **2 weeks** with no actions on it.
- Card codes are case-insensitive on input and returned upper-case.

---

## 1. Create a new shuffled deck (shoe)

```
GET /api/deck/new/shuffle/?deck_count=6
```

| Param | Default | Notes |
|---|---|---|
| `deck_count` | 1 | 1–20. Over 20 → `{"success": false, "error": "The max number of Decks is 20."}`. Under 1 → `"The min number of Decks is 1."` |
| `cards` | all 52 | Comma-separated codes for a partial deck, e.g. `AS,2S,KS`. Invalid codes are silently dropped. |
| `jokers_enabled` | false | `true` adds two jokers `X1` (BLACK) and `X2` (RED) per deck. |

Response:
```json
{ "success": true, "deck_id": "3p40paa87x90", "shuffled": true, "remaining": 312 }
```
(Confirmed live: `deck_count=6` gives `remaining: 312`.)

## 2. Create a new unshuffled deck

```
GET /api/deck/new/
```
Same params as above. Cards are in order: A–K of Spades, then Diamonds, Clubs, Hearts.
`"shuffled": false`. Useful for testing a fixed order.

## 3. Draw cards

```
GET /api/deck/<deck_id>/draw/?count=2
```

| Param | Default | Notes |
|---|---|---|
| `count` | 1 | Number of cards to take off the top. |

Shortcut: use `new` as the deck_id (`/api/deck/new/draw/?count=2`) to create a shuffled deck and draw in one
request. That shortcut also accepts `deck_count` and `jokers_enabled`.

Response:
```json
{
  "success": true,
  "deck_id": "kxozasf3edqu",
  "cards": [
    {
      "code": "6H",
      "image": "https://deckofcardsapi.com/static/img/6H.png",
      "images": {
        "svg": "https://deckofcardsapi.com/static/img/6H.svg",
        "png": "https://deckofcardsapi.com/static/img/6H.png"
      },
      "value": "6",
      "suit": "HEARTS"
    }
  ],
  "remaining": 50
}
```

**Overdraw (confirmed live):** asking for more cards than remain still returns **HTTP 200**, with
`"success": false`, the cards that were left in `cards`, `"remaining": 0`, and
`"error": "Not enough cards remaining to draw 60 additional"`. Always check `success` **and** `cards.length`.

## 4. Deck info (undocumented)

```
GET /api/deck/<deck_id>/
```
Returns `{ "success": true, "deck_id": "...", "remaining": 280, "shuffled": true }` without drawing.
Found in the server's `urls.py`; not on the docs page.

## 5. Reshuffle an existing deck

```
GET /api/deck/<deck_id>/shuffle/
GET /api/deck/<deck_id>/shuffle/?remaining=true
```

- Without `remaining`: **resets the whole deck** — every drawn card comes back, **all piles are cleared**,
  and it is shuffled. The deck count is kept (confirmed live: a 6-deck shoe reshuffled with no params came back
  with `remaining: 312`). This is the "put all cards back and shuffle the shoe" call for blackjack.
- With `remaining=true`: shuffles only the cards still in the draw stack; drawn cards and piles are left alone.

## 6. Piles (single-deck only)

Piles are named groups of drawn cards (hands, discard, etc.). Created on the fly by adding a card.
Pile names must be URL slugs (letters, digits, `-`, `_`).

> **Docs warning: piles do not work with multiple decks.** The source explains why: a card can only be added
> to a pile if its code is *not* in the remaining stack. In a 6-deck shoe, the other 5 copies of `KH` are still
> in the stack, so `KH` is silently dropped from the add. Do not use piles for a multi-deck blackjack shoe.

| Action | URL | Params |
|---|---|---|
| Add to pile | `/api/deck/<deck_id>/pile/<pile>/add/?cards=AS,2S` | `cards` required. Card must already be drawn. Moving a card removes it from any other pile. |
| List one pile | `/api/deck/<deck_id>/pile/<pile>/list/` | Shows cards for that pile, counts for the others. |
| List all piles (undocumented) | `/api/deck/<deck_id>/pile/list/` | Cards and counts for every pile. Added July 2025. |
| Shuffle a pile | `/api/deck/<deck_id>/pile/<pile>/shuffle/` | |
| Draw from pile (top) | `/api/deck/<deck_id>/pile/<pile>/draw/?count=2` | Pile is a stack: top = last added. |
| Draw specific cards | `/api/deck/<deck_id>/pile/<pile>/draw/?cards=AS` | 404 if the pile doesn't hold them. |
| Draw from bottom | `/api/deck/<deck_id>/pile/<pile>/draw/bottom/?count=1` | |
| Draw random | `/api/deck/<deck_id>/pile/<pile>/draw/random/?count=1` | |
| Return pile to deck | `/api/deck/<deck_id>/pile/<pile>/return/` | Optional `cards`. Cards go to the **bottom** of the stack (not shuffled). |

Pile response shape:
```json
{
  "success": true,
  "deck_id": "3p40paa87x90",
  "remaining": 12,
  "piles": { "discard": { "remaining": 2 } }
}
```

## 7. Return drawn cards to the deck

```
GET /api/deck/<deck_id>/return/
GET /api/deck/<deck_id>/return/?cards=AS,2S
```
Returned cards are appended to the **bottom** of the stack; nothing is shuffled. Also unreliable with multiple
decks (same "is the code still in the stack?" check), so for a shoe use **reshuffle** (section 5) instead.

## 8. Images

- Card faces: `https://deckofcardsapi.com/static/img/<code>.png` and `.svg` (e.g. `KH.png`, `0S.svg`).
- **Exception:** Ace of Diamonds is `aceDiamonds.png` / `aceDiamonds.svg`, not `AD.png`. Use the `image` / `images`
  fields from the response rather than building URLs yourself.
- Card back: `https://deckofcardsapi.com/static/img/back.png`

## 9. Errors

| Situation | HTTP | Body |
|---|---|---|
| Unknown / expired deck_id | 404 | `{"success": false, "error": "Deck ID does not exist."}` (confirmed live) |
| Overdraw | 200 | `success: false`, partial `cards`, `error: "Not enough cards remaining to draw N additional"` |
| `deck_count` > 20 or < 1 | 200 | `success: false`, `error` message |
| Pile doesn't exist (return) | 404 | `"The pile, <name> does not exist."` |
| Add to pile without `cards` | 404 | `"You must specify cards to add to the pile."` |
| Pile lacks requested cards | 404 | `"The pile, <name> does not contain the requested cards."` |
| Non-numeric `count` / `deck_count` | likely 500 | Inferred from source (unguarded `int()`), not tested; validate input yourself. |

## 10. Legacy URLs

Older paths still work but shouldn't be used: `/api/new/`, `/api/shuffle/`, `/api/shuffle/<id>/`,
`/api/draw/<id>/`.
