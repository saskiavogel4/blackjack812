# Using the API for a blackjack technique lab

## What the API is good for

- A real, server-shuffled multi-deck shoe (`deck_count=6` or `8`) with no setup.
- Ready-made card images (PNG + SVG) and a card-back image for a visual table.
- `remaining` on every response: what you need for **cut-card / penetration** logic and **true count**
  (`true count = running count / (remaining / 52)`).
- Works from the browser with no backend (CORS is open, no key).

## Limits that shape the design

1. **Piles don't work with multiple decks.** Verified in the source: adding a card to a pile is skipped if
   another copy of that code is still in the stack — which, in a 6-deck shoe, is almost always. So:
   keep player hands, dealer hand, and the discard tray **in your own app state**, not in API piles.
2. **"Return cards" is also unreliable with multiple decks** for the same reason. Between shoes, call
   `/api/deck/<id>/shuffle/` instead: it puts every card back, reshuffles, and keeps the deck count.
3. **One HTTP round-trip per draw.** Fine for interactive play. Far too slow (and impolite to a free
   service) for simulating 100,000+ hands to compare strategies.
4. **No seed / no reproducibility.** You can't replay the same shoe against two strategies. A fair A/B test
   of techniques wants the *same* card sequence for both.
5. **Decks expire after 2 weeks idle**, and an expired id gives HTTP 404 `"Deck ID does not exist."` —
   handle it by creating a new shoe.
6. **Overdraw returns HTTP 200 with `success: false`.** Reshuffle well before the shoe runs dry
   (casinos cut at roughly 65–80% penetration, i.e. reshuffle when `remaining` drops below ~60–100 of 312).

## Suggested architecture

Use the API and a local shoe behind one interface, so game and strategy code don't care which is used:

```
CardSource interface
  newShoe(decks)        -> shoe id
  draw(n)               -> [{code, value, suit, image}]
  remaining()           -> number
  reshuffle()

ApiCardSource     -> deckofcardsapi.com (interactive play, real images)
LocalCardSource   -> seeded in-memory shuffle using the SAME card objects/codes
                     (bulk simulation, reproducible A/B tests, no network)
```

Because the local source emits the same `{code, value, suit}` shape, the hand evaluator, strategy engine
and counting code are shared. Image URLs can be built locally as `.../static/img/<code>.png`, remembering
the `AD` → `aceDiamonds.png` exception.

### Dealing a round (API mode)

```js
const BASE = "https://deckofcardsapi.com/api/deck";

async function api(path) {
  const res = await fetch(`${BASE}/${path}`);
  const data = await res.json();
  if (!data.success) throw new Error(data.error || "API error");
  return data;
}

const shoe = await api("new/shuffle/?deck_count=6");     // { deck_id, remaining: 312 }
const deal = await api(`${shoe.deck_id}/draw/?count=4`);  // player, dealer, player, dealer
const [p1, d1, p2, d2] = deal.cards;
// Hit: api(`${shoe.deck_id}/draw/?count=1`)
// New shoe when deal.remaining < 78 (75% penetration): api(`${shoe.deck_id}/shuffle/`)
```

Draw 4 at once for the initial deal to save round trips; draw 1 at a time for hits, doubles and splits.

## Techniques the lab could compare

All of these sit on top of the card data the API returns; none need more API features.

| Technique | What the game needs to track |
|---|---|
| Basic strategy (hard/soft/pair tables) | Player total, soft flag, pair flag, dealer upcard |
| Hi-Lo counting | Running count per card seen, `remaining` for true count |
| Other counts (KO, Omega II, Zen) | Different per-card weights — make the count table pluggable |
| Bet spreading | True count → bet size mapping, bankroll |
| Index plays / deviations (Illustrious 18) | True count at decision time |
| Rule variants | H17 vs S17, DAS, surrender, blackjack 3:2 vs 6:5, decks 1–8 |

Useful outputs: house edge / expected value per hand, win/loss/push rates, bankroll curve, risk of ruin.

## Open questions for when building starts

- Browser-only app, or a script/CLI for simulations too (or both)?
- Which rule set is the default (number of decks, H17/S17, payout)?
- Which counting systems and bet spreads to start with?
