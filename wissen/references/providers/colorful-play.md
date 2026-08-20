# Colorful Play — Provider Dossier

STATUS: DRAFT IN PROGRESS (first write 2026-08-08). Sections marked `[researching]` are being filled.

---

## 1. Studio profile

| Field | Value | Confidence |
|---|---|---|
| Studio name | Colorful Play (Stake slug `colorfulplay`) | [OFFICIAL] |
| Alternate spellings checked | ColorfulPlay, Colorful Games, Colourful Play | [DERIVED] |
| Launched | 2025 | [AGGREGATOR] |
| Distribution | Stake.com / Stake.us — described by Stake as an "exclusive software provider found at Stake Casino" | [OFFICIAL] |
| Stake Engine relationship | Games built on **Stake Engine**, found only on Stake — Stake-exclusive, not an open Stake Engine third-party publisher | [OFFICIAL] |
| Catalogue size | "more than 20" slots per Stake; aggregator listings claim 30+ | [AGGREGATOR] |
| Also produces | "Burst games" (crash/instant-style) alongside slots | [OFFICIAL] |
| Average listed RTP | 96.50% across catalogue | [AGGREGATOR] |
| Highest recorded max win | 20,000x | [AGGREGATOR] |
| Founded / HQ / size / licence | not public | — |

Note on data quality: this is a 2025-launch, Stake-exclusive, white-label-style studio. There is
no official studio website, no press kit, and no regulator filings found. Everything below comes
from Stake game pages and slot aggregators.

---

## 2. Catalogue table

Catalogue size: **34 titles** listed by SlotCatalog as of Aug 2026 [AGGREGATOR]; Stake's own provider
blurb says "more than 20" [OFFICIAL]. All titles are 2025–2026 — the studio has no pre-2025 history,
so the MODERN-ONLY filter excludes nothing.

**Critical caveat on the RTP column:** every aggregator-listed title returns **96.11%**. That is not
a coincidence and it is not a placeholder — it is the studio's single house RTP setting, reused
across the entire catalogue. Treat 96.11% as [AGGREGATOR] house-default, not a per-title measurement.
Stake Engine titles normally ship RTP variants (e.g. 96 / 94 / 92); no variant table is public here.

| Title | Year | Grid | Pay model | Ways/Lines | Mechanics | RTP | Max win x | Volatility | Hit freq | Bonus 1-in-N | Buy price |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Gates of Halloween | 2025-10-30 | | scatter-pay | | tumble, scatter-pay, multiplier orbs | 96.11% [AGG] | 5,000x [AGG] | | | | |
| Super Fruit Rush | 2025-11-14 | | | | | 96.11% [AGG] | 5,000x [AGG] | | | | |
| Super Scarab | 2025-11-20 | | | | | 96.11% [AGG] | 5,000x [AGG] | | | | |
| Flaming Turkey | 2025-11-27 | | lines | 15 | | 96.11% [AGG] | 15,000x [AGG] | | | | |
| Frosty Gifts 1000 | 2025-12-04 | | | | multiplier ladder to 1000x | 96.11% [AGG] | 12,500x [AGG] | | | | |
| Sticky Xmas | 2025-12-09 | | lines | 19 | sticky symbols / respin | | 10,000x [AGG] | | | | |
| Savage Santa | 2025-12-19 | 5x5 [OFFICIAL] | lines | 15 [OFFICIAL] | | 96.11% [AGG] | 15,000x [OFFICIAL] | | | | |
| Wild Circus | 2025-12-26 | | lines | 15 | | 96.11% [AGG] | 20,000x [AGG] | | | | |
| Wasteland | 2026-01-06 | | lines | 18 | | 96.11% [AGG] | 15,000x [AGG] | | | | |
| Binge Mode | 2026-01-19 | | ways | 243 | | 96.11% [AGG] | 15,000x [AGG] | | | | |
| Sugar Gates | 2025 | 6x5 [OFFICIAL] | cluster | — | tumble | | 20,000x [OFFICIAL] | | | | |
| Wild Storm | 2025 | 5x3 [OFFICIAL] | | | free spins, wild reels, multipliers | | 15,000x [OFFICIAL] | | | | |
| Wild Storm 2 | 2026 | | | | | | | | | | |
| Harakiri | | | | | | | | | | | |
| Flaming Mummy | | | | | | | | | | | |
| Gates of Gladius | | | scatter-pay | | tumble, scatter-pay | | | | | | |
| Gates of Fire Horse | | | scatter-pay | | tumble, scatter-pay | | | | | | |
| Magic Phoenix | | | | | | | | | | | |
| Wanted Bass | | | | | | fisherman-collect clone | | | | | |
| Shamrock 1000 | | | | | multiplier ladder to 1000x | | | | | | |
| Aztec 1000 | | | | | multiplier ladder to 1000x | | | | | | |
| Bazooka Knight | | | | | | | | | | | |

Remaining ~11 of the 34 titles are not surfaced on any indexable aggregator page (SlotCatalog paginates
behind JS; Stake blocks automated fetch with HTTP 403). See section 8.

**Max-win banding is the one clean signal in this table.** Three tiers, and they map to game type:
- **5,000x** — the `Gates of ...` / `Super ...` scatter-pay-tumble family (lower ceiling, likely lower vol)
- **12,500x / 15,000x** — the mainline lines games (15/18/19 lines) and the `... 1000` ladder games
- **20,000x** — the cluster-tumble flagships (Sugar Gates, Wild Circus)

---

## 3. Mechanic vocabulary

[researching]

Early read: naming conventions are deliberately derivative of market-leading formulas —
`Gates of ...` (Pragmatic scatter-pays/tumble family), `... 1000` (Print Studios / Hacksaw
multiplier-ladder family), `Sugar Gates` (Sweet Bonanza cluster-tumble family).

---

## 4. Math profile

### THE HEADLINE FACT: MULTIPLIERS ADD, THEY DO NOT COMPOUND

Colorful Play's wild/orb multipliers **accumulate ADDITIVELY**. Confirmed on Flaming Mummy:
multiple expanding-wild multipliers landing in the same win are **combined (summed)**, not
multiplied together [AGGREGATOR — bonustiime game rules]. This is the Pragmatic Play
`Gates of ...` / `Sweet Bonanza` model, **not** the Nolimit City / Hacksaw compounding model.

Consequence for our build: their max-win tail is carried by **big single multiplier values**
(a 250x wild) plus **volume of multipliers**, not by exponential stacking. A 20,000x ceiling on
an additive game means the top multiplier sum has to be very large — so the top-end reveals are
front-loaded into rare single symbols rather than earned across a long free-spins round.
Free-spin persistence does exist (wilds stay sticky for the round and their multiplier
**upgrades** when it contributes to a win) — that is an additive ratchet, still not compounding.

| Metric | Value | Confidence |
|---|---|---|
| House-default RTP (nearly every title) | **96.11%** | [AGGREGATOR] |
| Catalogue average RTP (Stake blurb) | 96.50% | [AGGREGATOR] |
| RTP variants published | none found — single setting per title | [DERIVED] |
| Max win band, scatter-pay/tumble family | 5,000x | [AGGREGATOR] |
| Max win band, mainline lines games | 12,500x – 15,000x | [AGGREGATOR] |
| Max win band, flagships | 20,000x | [OFFICIAL/AGG] |
| Highest 30-day recorded hit (Spindex) | 20,000x | [AGGREGATOR] |
| Multiplier model | **ADDITIVE — multipliers combined/summed** | [AGGREGATOR] |
| Multiplier value ladder (Flaming Mummy) | 2,3,4,5,6,7,8,10,12,14,16,18,20,25,30,35,40,50,75,100,150,250x | [AGGREGATOR] |
| Free spins award | 10 spins for 3+ scatters (Flaming Mummy) | [AGGREGATOR] |
| Ante bet ("Extra Chance") | **2x base bet**, triples free-game trigger odds | [AGGREGATOR] |
| Bonus buy ("Mummy Spin" naming pattern) | **50x base bet** | [AGGREGATOR] |
| Volatility (Flaming Mummy) | Medium-High | [AGGREGATOR] |
| Hit frequency | not published anywhere | — |
| Base-vs-feature RTP split | not published | — |

**Derived read on the buy [DERIVED]:** a 50x buy against 10 free spins with a 20,000x ceiling
implies the feature carries roughly the majority of RTP, and that the 250x top wild is the only
route to the ceiling. Ante at 2x tripling trigger odds implies a base trigger rate around
**1 in ~200–350 spins** (2x cost / 3x rate is the standard Pragmatic-style ante calibration)
[ESTIMATE — must be measured in-game].

---

## 5. Feel signature

[researching]

---

## 6. RECORDING SHORTLIST

[researching — this is the payload section, written last]

---

## 7. BUILD PARAMETERS

```json
{ "status": "researching" }
```

---

## 8. GAPS

[researching]
