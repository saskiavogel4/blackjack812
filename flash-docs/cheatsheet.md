# Cheatsheet

```
NEW SHOE (6 decks, shuffled)   https://deckofcardsapi.com/api/deck/new/shuffle/?deck_count=6
DRAW N                         https://deckofcardsapi.com/api/deck/<id>/draw/?count=N
RESHUFFLE WHOLE SHOE           https://deckofcardsapi.com/api/deck/<id>/shuffle/
SHUFFLE ONLY UNDEALT CARDS     https://deckofcardsapi.com/api/deck/<id>/shuffle/?remaining=true
HOW MANY LEFT? (no draw)       https://deckofcardsapi.com/api/deck/<id>/
NEW DECK + DRAW IN ONE         https://deckofcardsapi.com/api/deck/new/draw/?count=2&deck_count=6
CARD BACK IMAGE                https://deckofcardsapi.com/static/img/back.png
```

## Card codes

Two characters: **value** + **suit**.

| Value char | API `value` | Blackjack points | Hi-Lo count |
|---|---|---|---|
| `2`–`6` | `"2"`–`"6"` | face value | +1 |
| `7`–`9` | `"7"`–`"9"` | face value | 0 |
| `0` | `"10"` | 10 | −1 |
| `J` | `"JACK"` | 10 | −1 |
| `Q` | `"QUEEN"` | 10 | −1 |
| `K` | `"KING"` | 10 | −1 |
| `A` | `"ACE"` | 1 or 11 | −1 |
| `X` | `"JOKER"` | (not used in blackjack) | — |

| Suit char | API `suit` |
|---|---|
| `S` | `SPADES` |
| `D` | `DIAMONDS` |
| `C` | `CLUBS` |
| `H` | `HEARTS` |

## JavaScript helper

```js
const POINTS = { ACE: 11, KING: 10, QUEEN: 10, JACK: 10 };
const cardPoints = (card) => POINTS[card.value] ?? Number(card.value);

function handTotal(cards) {
  let total = 0, aces = 0;
  for (const c of cards) {
    total += cardPoints(c);
    if (c.value === "ACE") aces++;
  }
  while (total > 21 && aces > 0) { total -= 10; aces--; }   // count aces as 1 as needed
  return { total, soft: aces > 0 };
}

const hiLo = (card) => {
  const p = cardPoints(card);
  return p <= 6 ? 1 : p >= 10 ? -1 : 0;
};
```
