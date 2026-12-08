---
name: blackjack-rules
description: The project's blackjack rule set, configurable variants, settlement rules and edge-case outcomes. Use when specifying, designing, building or testing any game-flow, hand-evaluation or payout behaviour.
---

# Blackjack rules (project default + variants)

The blackjack expert owns the detailed spec in `docs/blackjack/rules-spec.md`. This skill is the baseline it
starts from and that everyone else must respect.

## Default table rules (settings in brackets are configurable)
| Rule | Default | Variants |
|---|---|---|
| Decks | 6 | 1, 2, 4, 6, 8 |
| Dealer soft 17 | Stands (S17) | Hits (H17) |
| Blackjack pays | 3:2 | 6:5 |
| Dealer peek (hole card) | Peeks for blackjack with A or 10-value up | — |
| Double down | Any first two cards | 9–11 only, 10–11 only |
| Double after split (DAS) | Yes | No |
| Split | Up to 4 hands | 2, 3 |
| Resplit aces | No | Yes |
| Split aces | One card each, no further action | — |
| Surrender | None | Late surrender |
| Insurance | Offered vs dealer ace, pays 2:1 | Off |
| Penetration | 75% (reshuffle when < 25% left) | 50–85% |
| Money | Play money only | — |

## Round flow
1. Bet placed (min/max limits). 2. Deal: player, dealer up, player, dealer hole.
3. Dealer ace up → offer insurance. Dealer ace or 10 up → peek; dealer blackjack ends the round.
4. Player blackjack (if dealer has none) pays immediately.
5. Player acts on each hand left to right: hit, stand, double (one card, then stand), split, surrender (first decision only).
6. Dealer reveals hole card; draws to 17 per S17/H17. Dealer doesn't draw if every player hand busted or surrendered.
7. Settle each hand; discard; check cut card.

## Hand values
- 2–9 face value, 10/J/Q/K = 10, Ace = 11 or 1. A hand is **soft** if an ace still counts as 11.
- **Blackjack** = ace + 10-value as the first two cards of an unsplit hand. 21 after a split is just 21.

## Settlement (per hand)
| Outcome | Net result |
|---|---|
| Player blackjack, dealer no blackjack | +1.5 × bet (6:5 → +1.2) |
| Both blackjack | Push (0) |
| Player busts | −bet (even if dealer later busts) |
| Dealer busts, player standing | +bet |
| Higher total wins; equal totals push | ±bet / 0 |
| Doubled hand | Same, on 2 × bet |
| Surrender | −0.5 × bet |
| Insurance | Side bet of up to 0.5 × bet; pays 2:1 if dealer has blackjack, else lost |

## Edge cases every implementation and test must cover
- Ace + ace + 9 = soft 21; A + 6 + 9 = hard 16; multiple aces re-counted after each card.
- Split aces receive one card each; ace + 10 after splitting aces = 21, not blackjack (pays 1:1).
- Player 21 (non-blackjack) vs dealer blackjack → loses (dealer peek ends round before player acts).
- Dealer blackjack vs player blackjack → push; insurance taken → insurance pays 2:1.
- Doubled hand busts → loses 2 × bet.
- All player hands bust → dealer still reveals but does not draw.
- Split to max hands → further pairs cannot split.
- Shoe hits cut card mid-round → finish the round, reshuffle after.
