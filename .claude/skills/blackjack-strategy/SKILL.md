---
name: blackjack-strategy
description: Basic strategy tables, card-counting systems (Hi-Lo, KO, Omega II), true count, bet spreads, Illustrious 18 index plays and house-edge benchmarks. Use when encoding strategies as data, building the strategy coach or simulator, or checking simulation results.
---

# Blackjack strategy reference

Legend: H hit · S stand · D double (else hit) · Ds double (else stand) · P split · Rh surrender (else hit) ·
Rs surrender (else stand) · Rp surrender (else split). Columns are the dealer upcard.

## Basic strategy — 4–8 decks, S17, DAS, late surrender allowed
Encode these as JSON (`src/strategy/tables/*.json`); never hard-code in `if` chains.

### Hard totals
| Player | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | A |
|---|---|---|---|---|---|---|---|---|---|---|
| 5–8 | H | H | H | H | H | H | H | H | H | H |
| 9 | H | D | D | D | D | H | H | H | H | H |
| 10 | D | D | D | D | D | D | D | D | H | H |
| 11 | D | D | D | D | D | D | D | D | D | H |
| 12 | H | H | S | S | S | H | H | H | H | H |
| 13–14 | S | S | S | S | S | H | H | H | H | H |
| 15 | S | S | S | S | S | H | H | H | Rh | H |
| 16 | S | S | S | S | S | H | H | Rh | Rh | Rh |
| 17+ | S | S | S | S | S | S | S | S | S | S |

### Soft totals
| Player | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | A |
|---|---|---|---|---|---|---|---|---|---|---|
| A,2 / A,3 | H | H | H | D | D | H | H | H | H | H |
| A,4 / A,5 | H | H | D | D | D | H | H | H | H | H |
| A,6 | H | D | D | D | D | H | H | H | H | H |
| A,7 | S | Ds | Ds | Ds | Ds | S | S | H | H | H |
| A,8 / A,9 | S | S | S | S | S | S | S | S | S | S |

### Pairs (DAS)
| Pair | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | A |
|---|---|---|---|---|---|---|---|---|---|---|
| A,A | P | P | P | P | P | P | P | P | P | P |
| 10,10 | S | S | S | S | S | S | S | S | S | S |
| 9,9 | P | P | P | P | P | S | P | P | S | S |
| 8,8 | P | P | P | P | P | P | P | P | P | P |
| 7,7 | P | P | P | P | P | P | H | H | H | H |
| 6,6 | P | P | P | P | P | H | H | H | H | H |
| 5,5 | play as hard 10 |
| 4,4 | H | H | H | P | P | H | H | H | H | H |
| 2,2 / 3,3 | P | P | P | P | P | P | H | H | H | H |

**H17 changes:** 11 vs A → D · A,7 vs 2 → Ds · A,8 vs 6 → Ds · 15 vs A → Rh · 17 vs A → Rs · 8,8 vs A → Rp.
**No surrender:** every R* falls back to its letter (Rh → H, Rs → S, Rp → P).
**No DAS:** 4,4 → H; 6,6 vs 2 → H; 2,2 / 3,3 vs 2–3 → H.

## Counting systems (pluggable per-card weights)
| Card | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10/J/Q/K | A | Type |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Hi-Lo | +1 | +1 | +1 | +1 | +1 | 0 | 0 | 0 | −1 | −1 | balanced, start 0 |
| KO | +1 | +1 | +1 | +1 | +1 | +1 | 0 | 0 | −1 | −1 | unbalanced, no true count |
| Omega II | +1 | +1 | +2 | +2 | +2 | +1 | 0 | −1 | −2 | 0 | balanced, level 2 (ace side count optional) |

- **True count** (balanced systems) = running count ÷ decks remaining, decks remaining = `remaining / 52`.
  Count only cards the player has *seen* (dealer hole card counts when revealed).
- **Bet spread example** (Hi-Lo, 6 decks): TC ≤ 1 → 1 unit, 2 → 2, 3 → 4, 4 → 6, ≥5 → 8. Make it a settings table.

## Illustrious 18 (Hi-Lo index plays, multi-deck) — verify against Schlesinger, *Blackjack Attack*
Play the deviation when the true count is **at or above** the index (for "hit below", hit when TC < index).

| # | Hand | Play at TC ≥ | # | Hand | Play at TC ≥ |
|---|---|---|---|---|---|
| 1 | Insurance | +3 | 10 | 9 v 2: double | +1 |
| 2 | 16 v 10: stand | 0 | 11 | 10 v A: double | +4 |
| 3 | 15 v 10: stand | +4 | 12 | 9 v 7: double | +3 |
| 4 | 10,10 v 5: split | +5 | 13 | 16 v 9: stand | +5 |
| 5 | 10,10 v 6: split | +4 | 14 | 13 v 2: stand (hit below) | −1 |
| 6 | 10 v 10: double | +4 | 15 | 12 v 4: stand (hit below) | 0 |
| 7 | 12 v 3: stand | +2 | 16 | 12 v 5: stand (hit below) | −2 |
| 8 | 12 v 2: stand | +3 | 17 | 12 v 6: stand (hit below) | −1 |
| 9 | 11 v A: double | +1 | 18 | 13 v 3: stand (hit below) | −2 |

Fab 4 surrenders (Hi-Lo): 14 v 10 at ≥ +3 · 15 v 10 at ≥ 0 · 15 v 9 at ≥ +2 · 15 v A at ≥ +1.

## Benchmarks (approximate; confirm with a published house-edge calculator)
| Rules (basic strategy) | House edge |
|---|---|
| 6 decks, S17, DAS, 3:2, no surrender | ≈ 0.4% |
| Same but H17 | ≈ +0.2% worse |
| Same but blackjack pays 6:5 | ≈ +1.4% worse |
| Add late surrender | ≈ 0.05–0.1% better |
| 8 decks instead of 6 | ≈ +0.02% worse |

**Statistics reminder:** one hand has a standard deviation of ≈ 1.15 bets, so the standard error of the
measured edge after N hands is ≈ 1.15 / √N. 1,000,000 hands → ±0.115% (1 SE). Pick N large enough before
claiming one strategy beats another, and compare strategies on the **same seeded shoes**.
