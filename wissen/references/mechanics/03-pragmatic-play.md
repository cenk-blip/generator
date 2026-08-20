# Pragmatic Play — Modern Mechanic & Math Catalogue (2021–2026)

Scope: titles released 2021-02-25 onward. Pre-2021 originals appear **only** as the baseline column in rework comparisons (they are never described as designs to copy). No land-based ports, no classic/fruit/AWP content.

**Confidence key**
`[MEASURED]` read from a spec, open-source SDK file, official game page, regulator document, or a published stats box.
`[OBSERVED]` from tracked-play datasets or gameplay descriptions with countable events.
`[DERIVED]` computed by me from `[MEASURED]` inputs; the arithmetic is shown.
`[ESTIMATE]` informed guess — **never** treat as fact.

---

## 1. Mechanic families — what Pragmatic actually ships

| Family | Canonical title | Grid | Pay model | Win evaluation | Multiplier carrier | Trigger | Confidence |
|---|---|---|---|---|---|---|---|
| Tumble + scatter-pays + orb collect | Gates of Olympus (2021-02-25) | 6×5 = 30 cells | Scatter-pays, min 8 OAK anywhere | Count-anywhere, no adjacency | Free-floating orb symbol, 2x–500x | 4+ scatter → 15 FS | [MEASURED] [1] |
| Tumble + scatter-pays, 1000-tier | Gates of Olympus 1000 (2023-12-14) | 6×5 | Scatter-pays, min 8 | Same | Orb 2x–1,000x | 4+ scatter → 15 FS | [MEASURED] [2] |
| Tumble + cluster + multiplier spots | Sugar Rush (2022-06-16) | 7×7 = 49 | Cluster, min 5 orthogonally connected | Flood-fill adjacency | Grid **position** doubles 2x→128x | 3–7 scatter → 10/12/15/20/30 FS | [MEASURED] [5] |
| Tumble + cluster, 1000-tier | Sugar Rush 1000 (2024-03-18) | 7×7 | Cluster, min 5 | Same | Position doubles 2x→1,024x | Same ladder | [MEASURED] [4] |
| Super Scatter overlay | Gates of Olympus Super Scatter (2025-04-28) | 6×5 | Scatter-pays + oversized scatter | Same + Super Scatter tier | Orb 2x–500x | 4+ scatter → 15 FS | [MEASURED] [8] |
| Ante bet (Double Chance) | 6×5 scatter-pays titles only — **never** on 7×7 cluster (see §7.4) | — | — | — | — | +25% stake → ×2 trigger; +50% on Gates of Olympus Super Scatter | [MEASURED] [1][2][3][7][8] |
| Money-collect (fisherman) | Big Bass family | 5×3 / 5×4 | 10 or 12 fixed lines | Left-to-right lines | Wild collects money-symbol face values | 3/4/5 scatter → 10/15/20 FS | [MEASURED] [21][22][23] |
| Hold & Spin (respin lock) | Big Bass Bonanza Hold & Spinner (2023-03-27) | 5×3 | 10 lines + hold&spin | Lines + locked cash | Money face 1x–2,000x (coin/diamond), 2x–10,000x (fish) | 3 money symbols → 4 respins | [MEASURED] [24] |
| Money-collect instant (no respin) | Fire Strike 2 (2022-05-05) | 5×3 | 10 lines + count-anywhere cash | 6+ Firestrike anywhere (5+ in FS) | Ladder 1x–5,000x for 6→15 symbols; separate 25,000x tier for 15 Firestrike **Wilds** | 3 scatter → 12 FS | [MEASURED] [28] |
| Megaways (BTG licence) | Power of Thor Megaways (2021-04-01) | 6 reels, 2–7 high + 4-wide top reel | Ways, up to 117,649 | Adjacent-reel ways | Tumble multiplier +1 per cascade in FS | 4+ scatter → 10 FS, +4/scatter | [MEASURED] [18] |
| Multihold split-grid | The Dog House Multihold (2023-02-27) | up to 4 × (5×3) | 20 fixed lines per grid | Lines per grid, sticky wild carry | Sticky wilds transfer between grids | 3 paw on 1/3/5 → 7 FS | [MEASURED] [27] |
| Expanding-wild dual-mode | Zeus vs Hades — Gods of War (2023-05-16) | 5×5 | 15 fixed betways | Lines | Expanding wild 2x–100x | Mode-dependent, see §4 | [MEASURED] [17] |
| Moving-wild respin | Piggy Bankers (2023-08-07) | 5×4 | 20 lines | Lines | Banknote reel 0.5x–100x | Full wild stack → respins | [MEASURED] [25] |

**Structural rule that defines the studio's modern output** [DERIVED, counted from §2/§3/§4]: **29** titles are catalogued below (13 in §2, 5 in §3, 9 in §4, 2 Megaways). **17 of 29** sit on one of two grid/pay skeletons — `6×5 scatter-pays + tumble` (12: all of §2 except Zeus vs Hades, which is 5×5/15-betways) and `7×7 cluster + tumble` (5: all of §3). Narrowing to the exact multiplier carrier as well, **15 of 29** are `6×5 + tumble + additive free-floating orb` (10 — excludes Sword of Ares, whose multiplier is collection-gated, and Candy Blitz Bombs, which uses a multiplier reel) or `7×7 + tumble + doubling position multiplier` (5). Every 2023–2026 release in those buckets is a re-parameterisation, not a new engine.

---

## 2. Per-game catalogue — tumble / scatter-pays (6×5)

| Game | Released | Grid | Pay model | RTP variants (%) | Ante RTP (%) | Buy RTP (%) | Max win ×bet | Hit freq | Bonus 1-in-N | Buy price ×bet | Mult range | FS awarded | Max-win prob | Vol | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gates of Olympus | 2021-02-25 | 6×5 | Scatter-pays 8+ | 96.50 / 95.50 / 94.50 | 96.50 | 96.49 | 5,000 | 1 in 3.4 [OBS] | 448 | 100 | 2x–500x | 15 (4/5/6 sc) | 1 in 697,350 | 5/5 | [1][32][37] |
| Starlight Princess | 2021-09-23 | 6×5 | Scatter-pays 8+ | 96.50 / 95.51 / 94.50 | 96.50 | n/p | 5,000 | n/p | n/p | 100 | 2x–500x | 15 (4+ sc) | n/p | 5/5 | [6][32] |
| Sword of Ares | 2022-10-27 | 6×5 | Scatter-pays 8+ | 96.40 / 95.40 / 94.44 | n/p | 96.39 | 10,000 | 1 in 3.27 | n/p | 100 | 2x–4x → 5x–8x → 9x–15x → …x500 (collection-gated) | 15 (4+ sc) | n/p | 5/5 | [16] |
| Wisdom of Athena | 2023-06-26 | 6×5 (+1 locked top row) | Scatter-pays 8+ | 96.07 / 95.09 / 94.09 | ×2 trig, +25% | n/p | 5,000 | 1 in 3.7 | 433 | 100 | 2x–500x | 10 (4+ sc) | 1 in 2,169,197 | 5/5 | [12] |
| Zeus vs Hades — Gods of War | 2023-05-16 | 5×5 | 15 betways (lines) | 96.07 / 95.05 / 94.05 | n/a | n/p | 15,000 | 1 in 6.5–6.91 | 409 (Olympus) / 203 (Hades) | 75 / 150 / 300 | wild 2x–100x | 10 | 1 in 1,766,784 (Ol) / 1 in 1,335,113 (Ha) | 5/5 | [17] |
| Gates of Olympus 1000 | 2023-12-14 | 6×5 | Scatter-pays 8+ | 96.50 / 95.51 / 94.50 | 96.50 | 96.49 | 15,000 | n/p | 448 | 100 | 2x–1,000x | 15 (4/5/6 sc) | n/p | 5/5 | [2][33] |
| Starlight Princess 1000 | 2023-10-26 | 6×5 | Scatter-pays 8+ | 96.50 / 95.51 / 94.50 | 96.50 | 96.49 | 15,000 | n/p | n/p | 100 | ladder: 2–6, 8, 10, 12, 15, 20, 25, 50, 100, 250, 500, 1000 | 15 (4/5/6 sc) | n/p | 5/5 | [7][34] |
| Candy Blitz Bombs | 2024-04-29 | 6×5 | Scatter-pays 8+ | 96.49 / 95.53 | n/p | n/p | 5,000 | 1 in 3 | 426 | 100 | mult reel starts x1, +1/tumble; bomb adds x3–x500 | 10/12/14 (4/5/6 sc) | 1 in 33,333,300 | high | [14] |
| Sweet Bonanza 1000 | 2024-06-03 | 6×5 | Scatter-pays 8+ | 96.53 / 95.52 / 94.51 | 96.50 | 96.52 / 96.55 (super) | 25,000 | 1 in 2.33 | 450 | 100 / 500 | 2x–1,000x | 10 (4/5/6 sc) | 1 in 71,428,571 | 5/5 | [3][31] |
| Wisdom of Athena 1000 | 2024-09-30 | 6×5 (+1 locked row) | Scatter-pays 8+ | 96.00 / 95.03 / 94.05 | ×2 trig, +25% | n/p | 10,000 | 1 in 3.78 | 433.7 | 100 | 2x–1,000x | 10 (4+ sc) | 1 in 3,885,004 | 5/5 | [13] |
| Gates of Olympus Xmas 1000 | 2024-12-02 | 6×5 | Scatter-pays 8+ | 96.50 / 95.00 / 94.00 | n/p | n/p | 15,000 | 1 in 3.52 | 448 | 100 | 2x–1,000x | 15 | 1 in 2,749,771 | high | [29] |
| Gates of Olympus Super Scatter | 2025-04-28 | 6×5 | Scatter-pays 8+ / Super Scatter | 96.50 / 95.50 / 94.50 | **+50%** stake, ×2 trig | n/p | 50,000 | 1 in 3.60 (27.77%) | 437.62 | 100 / 500 (min x10 mults) | 2x–500x | 15 (4+ sc) | 1 in 666,666,667 | high | [8][35] |
| Sweet Bonanza Super Scatter | 2025-07-31 | 6×5 | Scatter-pays 8+ / Super Scatter | 96.51 / 95.56 / 94.48 | +25% | n/p | 50,000 | 1 in 2.33 | 450.64 | 100 / 500 (min x20 mults) | 2x–100x (FS only) | 10 (4+ sc) | 1 in 833,333,333 | high | [9] |

`n/p` = not published in any source I read. Do not fill these from memory.

**Super Scatter payout tier** (identical in both Super Scatter titles) [MEASURED] [8][9][35]:

| Super Scatters landed | Award ×bet |
|---|---|
| 1 | 100 |
| 2 | 500 |
| 3 | 5,000 |
| 4 | 50,000 |

**Scatter-pays paytable band** shared across the 6×5 family [MEASURED] [2][3][7][9]:

| Symbols matched | Pay band ×bet (lowest → highest symbol) |
|---|---|
| 8–9 | 0.25 → 10 |
| 10–11 | intermediate (not individually published) |
| 12+ | 2 → 50 |

**Scatter instant pay on trigger** (Olympus/Starlight family) [MEASURED] [1][2][7]:

| Scatters | FS awarded | Instant pay ×bet |
|---|---|---|
| 4 | 15 | 3 |
| 5 | 15 | 5 |
| 6 | 15 | 100 |
| 3+ during FS | +5 | — (unlimited retrigger) |

---

## 3. Per-game catalogue — tumble / cluster (7×7)

| Game | Released | Grid | Pay model | RTP variants (%) | Buy RTP (%) | Max win ×bet | Hit freq | Bonus 1-in-N | Buy price ×bet | Position mult cap | FS ladder (3/4/5/6/7 sc) | Max-win prob | Vol | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fruit Party 2 | 2021-08-05 | 7×7 | Cluster 5+ | 96.53 / 95.45 / 94.46 | n/p | 5,000 | 1 in 2.5 | n/p | 100 | base x2–x256, FS x3–x729 | 10/12/15/20/25 | 1 in 495,050 | 5/5 | [15] |
| Sugar Rush | 2022-06-16 | 7×7 | Cluster 5+ | 96.50 / 95.50 / 94.50 | n/p | 5,000 | 1 in 2.9 | 323 | 100 | x2→x128 (doubling) | 10/12/15/20/30 | 1 in 2,340,000 | 5/5 | [5] |
| Sugar Rush Xmas | 2023-11-30 | 7×7 | Cluster 5+ | 96.50 / 95.50 / 94.50 | n/p | 5,000 | 1 in 2.9 | 323 | 100 | x2→x128 | 10/12/15/20/30 | 1 in 2,340,000 | 5/5 | [11] |
| Sugar Rush 1000 | 2024-03-18 | 7×7 | Cluster 5+ | **97.50** / 96.53 / 95.50 † | 96.52 (100x) / 96.55 (500x) | 25,000 | 1 in 2.9 | 323 | 100 / 500 | x2→**x1,024** | 10/12/15/20/30 | 1 in 12,800,000 | 5/5 | [4][30] |
| Sugar Rush Super Scatter | 2026-01-15 | 7×7 | Cluster 5+ / Super Scatter | 96.58 / 95.53 / 94.52 | n/p | 50,000 | 1 in 3.1 | 310 | 100 / 500; special bets 10 / 250 | x2→x1,024 | 10/12/15/20/30 | 1 in 10,000,000 | high | [10] |

**Sugar Rush 1000 Super Bonus pre-loaded multiplier map** (500x buy) [MEASURED] [30]:

| Ring on 7×7 | Cells | Pre-loaded spot multiplier |
|---|---|---|
| Centre | 1 | x16 |
| Ring 1 | 8 | x8 |
| Ring 2 | 16 | x4 |
| Ring 3 (outer) | 24 | x2 |

[DERIVED] Sum of pre-loaded multipliers = 1×16 + 8×8 + 16×4 + 24×2 = 16 + 64 + 64 + 48 = **192**; mean pre-load per cell = 192/49 = **3.92x**. That is the entire justification for the 5× buy-price step (100x → 500x).

---

## 4. Per-game catalogue — money-collect, hold & spin, lines

| Game | Released | Grid | Lines | RTP variants (%) | Ante RTP (%) | Max win ×bet | Hit freq | Bonus 1-in-N | Buy ×bet | Money-symbol range ×bet | FS (3/4/5 sc) | Mult ladder | Max-win prob | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bigger Bass Bonanza | 2021-09-16 | 5×4 | 12 | 96.71 / 95.67 / 94.62 | — | 4,000 | n/p | n/p | n/p | up to 4,000 | 10/15/20 | x2 / x3 / x10 per 4 wilds | n/p | [22] |
| Big Bass Splash | 2022-06-23 | 5×3 | 10 | 96.71 / 95.67 / 94.60 | — | 5,000 | n/p | n/p | 100 | 20–100 (fish), premium 200 | 10/15/20 | x2 / x3 / x10 per 4 wilds, +10 FS each | n/p | [21][36] |
| Fire Strike 2 | 2022-05-05 | 5×3 | 10 | 96.50 / 95.50 / 94.50 | — | 25,000 | n/p | 181.66 | n/p | ladder 1/2/8/25/50/150/500/1,000/2,500/5,000 for 6→15 symbols | 12 (3 sc on 1/3/5) | — | n/p (15 symbols = 25,000) | [28] |
| The Dog House Multihold | 2023-02-27 | up to 4×(5×3) | 20/grid | 96.06 / 95.14 / 94.06 | — | 9,000 | 1 in 4.13 | 175.54 | 100 (buy RTP 96.08) | — | 7 + 1–3 per new grid | sticky wild carry | 1 in 5,266,088 | [27] |
| Big Bass Bonanza Hold & Spinner | 2023-03-27 | 5×3 | 10 | 96.07 / … | **96.09** | 10,000 | n/p | 233 | 100 | coin/diamond 1–2,000; fish 2–10,000 | 10/15/20 | x2 @4 wilds, x3 @8, x10 @12, +10 FS each | 1 in 2,750,653 | [24] |
| Wild Bison Charge | 2023-05-01 | 5×5 | Scatter-pays 8+ | 96.03 / 94.00 | — | 12,000 | 1 in 4.07 | 227.02 | 100 (buy RTP 96.04) | — | 9/12/15 | wild x2/x3/x5, additive | 1 in 6,810,734 | [20] |
| Piggy Bankers | 2023-08-07 | 5×4 | 20 | 96.05 / 94.98 / 93.98 | — | 10,000 | 1 in 3.72 | 204 | 80 | banknote reel 0.5–100 | 5 | — | 1 in 11,737,100 | [25] |
| Mustang Trail | 2023-08-24 | 5×3 | 10 | 96.04 / 95.05 / 94.07 | — | 5,000 | 1 in 7.39 | 120 | 50 | — | 8 (3 sc), +5 per 3rd scatter | sticky wilds | 1 in 10,438,413 | [26] |
| Big Bass Bonanza 1000 | 2025-04-24 | 5×3 | 10 | 96.51 / 95.51 / 94.51 | — | 20,000 | 1 in 7.58 | **116** | 100 / 450 | 2–1,000 | 10/15/20 | x2 / x3 / x10 per 4 wilds, +10 FS each | 1 in 6,366,645 | [23] |

**Hold & Spin respin spec** (Big Bass Bonanza Hold & Spinner) [MEASURED] [24]:

| Parameter | Value |
|---|---|
| Trigger | 3 money symbols land in view |
| Respins granted | 4 |
| Reset rule | any new money symbol resets counter to 4 |
| Board state during respins | non-money positions cleared; money symbols locked |
| Payout timing | all locked faces summed and paid **once**, at the end of the respin sequence |
| Money-symbol face range | 1x – 2,000x (coin/diamond), 2x – 10,000x (fish) |

**Megaways licence** — Pragmatic licensed the Megaways engine from Big Time Gaming; sources place the agreement at 2019–2020 and the catalogue at 50+ titles by 2026 [58]. Standard 6-reel Megaways build gives 2–7 symbols/reel → 7⁶ = **117,649** ways [MEASURED, arithmetic]. Pragmatic's Megaways titles keep the BTG tumble-with-rising-multiplier convention: FS multiplier starts at x1 and **increments +1 per tumble**, never resetting inside the round [18].

| Megaways title | Released | RTP (%) | Ante RTP (%) | Max win ×bet | Hit freq | Bonus 1-in-N | Buy ×bet | FS rule | Max-win prob | Src |
|---|---|---|---|---|---|---|---|---|---|---|
| Power of Thor Megaways | 2021-04-01 | 96.55 / 95.55 / 94.59 | n/p | 5,000 | 1 in 3.05 | 510 | 100 | 10 FS base, +4 per scatter; FS mult +1/tumble | 1 in 867,302 | [18] |
| Wild West Gold Megaways | 2022-05-30 | 96.44 / 95.35 / 94.32 | **96.41** | 5,000 | n/p | n/p | 100 | 7 FS (3–6 sc), +2–6 via gold stars; wild x2/x3/x5 | n/p | [19] |

---

## 5. The "1000-suffix" reworks — what actually changed

| Base title | Rework | Mult ceiling | Max win ×bet | RTP change | Bonus 1-in-N change | Hit freq change | Grid / FS count change | Src |
|---|---|---|---|---|---|---|---|---|
| Gates of Olympus (2021) | Gates of Olympus 1000 (2023-12) | 500 → **1,000** | 5,000 → 15,000 | 96.50 → 96.50 (**0.00**) | 448 → 448 (**unchanged**) | n/p | none / 15 → 15 | [1][2] |
| Starlight Princess (2021) | Starlight Princess 1000 (2023-10) | 500 → **1,000** | 5,000 → 15,000 | 96.50 → 96.50 (**0.00**) | n/p | n/p | none / 15 → 15 | [6][7] |
| Sugar Rush (2022) | Sugar Rush 1000 (2024-03) | spot 128 → **1,024** | 5,000 → 25,000 | 96.50 → 96.53 (+0.03) | 323 → 323 (**unchanged**) | 1 in 2.9 → 1 in 2.9 (**unchanged**) | none / ladder identical | [5][4] |
| Sweet Bonanza (2019 base) | Sweet Bonanza 1000 (2024-06) | 100 → **1,000** | 21,100 → 25,000 | 96.51 → 96.53 | — → 450 | 1 in 2.33 | none | [3] |
| Wisdom of Athena (2023) | Wisdom of Athena 1000 (2024-09) | 500 → **1,000** | 5,000 → 10,000 | 96.07 → 96.00 (−0.07) | 433 → 433.7 (**unchanged**) | 1 in 3.7 → 1 in 3.78 | none / 10 → 10 | [12][13] |
| Big Bass Bonanza (2020 base) | Big Bass Bonanza 1000 (2025-04) | money 1,000 face | 5,000 → 20,000 | 96.71 → 96.51 | — → 116 | 1 in 7.58 | none | [23] |

### 5.1 The rework is a pure tail transfer — proof

The RTP contribution of the max-win event is `maxWin × P(maxWin)`. If the rework only lengthens the tail, that product should stay roughly flat.

| Title | Max win ×bet | Max-win prob | Max-win RTP contribution | Src |
|---|---|---|---|---|
| Sugar Rush | 5,000 | 1 in 2,340,000 | **0.2137%** | [5] [DERIVED] |
| Sugar Rush 1000 | 25,000 | 1 in 12,800,000 | **0.1953%** | [4] [DERIVED] |
| Gates of Olympus | 5,000 | 1 in 697,350 | **0.7170%** | [1] [DERIVED] |
| Gates of Olympus Xmas 1000 | 15,000 | 1 in 2,749,771 | **0.5455%** | [29] [DERIVED] |
| Wisdom of Athena | 5,000 | 1 in 2,169,197 | **0.2305%** | [12] [DERIVED] |
| Wisdom of Athena 1000 | 10,000 | 1 in 3,885,004 | **0.2574%** | [13] [DERIVED] |
| Gates of Olympus Super Scatter | 50,000 | 1 in 666,666,667 | **0.0075%** | [8] [DERIVED] |
| Sweet Bonanza Super Scatter | 50,000 | 1 in 833,333,333 | **0.0060%** | [9] [DERIVED] |

[DERIVED] **Sugar Rush → Sugar Rush 1000: max win ×5.00, max-win probability ÷5.47.** RTP contribution of the cap moves by −8.6%. The rework is not a payout increase; it is the same feature EV redistributed further right. The Super Scatter titles are a different animal — their cap contributes ~0.006–0.008% of RTP, i.e. the 50,000x number is essentially marketing, not math.

[DERIVED] **Bonus trigger rate is a design invariant across a rework.** Sugar Rush and Sugar Rush 1000 both sit at 1-in-323 and 1-in-2.9; Gates of Olympus and Gates of Olympus 1000 and Xmas 1000 all sit at 1-in-448. When you clone this pattern, hold `bonusOneInN` and `hitFrequency` fixed and only move the multiplier ceiling and the win-cap.

---

## 6. Bonus-buy economics (derived from published buy RTPs)

Pragmatic states the bought feature is identical to the naturally triggered one. That gives an identity:

```
E[feature win, x bet]  =  buyPrice_x  ×  buyRTP
featureShareOfRTP (pp) =  E[feature win] / bonusOneInN
f                      =  featureShareOfRTP / RTP
```

| Game | Buy ×bet | Buy RTP | E[feature win] ×bet | Bonus 1-in-N | Feature share of stake (pp) | f = feature share of RTP | Src |
|---|---|---|---|---|---|---|---|
| Gates of Olympus | 100 | 96.49% | **96.49** | 448 | 21.54 | **22.3%** | [1] [DERIVED] |
| Gates of Olympus 1000 | 100 | 96.49% | **96.49** | 448 | 21.54 | **22.3%** | [2] [DERIVED] |
| Gates of Olympus Xmas 1000 | 100 | 96.49%* | 96.49 | 448 | 21.54 | 22.3% | [29] [ESTIMATE on buy RTP] |
| Sweet Bonanza 1000 | 100 | 96.52% | **96.52** | 450 | 21.45 | **22.2%** | [3] [DERIVED] |
| Sweet Bonanza 1000 (Super) | 500 | 96.55% | **482.75** | — | — | — | [3] [DERIVED] |
| Sugar Rush 1000 | 100 | 96.52% | **96.52** | 323 | 29.88 | **30.9%** | [4] [DERIVED] |
| Sugar Rush 1000 (Super) | 500 | 96.55% | **482.75** | — | — | — | [4] [DERIVED] |
| Sugar Rush | 100 | 96.50%* | 96.50 | 323 | 29.88 | 30.9% | [5] [DERIVED, buy RTP estimated = base] |
| Sugar Rush Super Scatter | 100 | 96.58%* | 96.58 | 310 | 31.15 | 32.3% | [10] [DERIVED] |
| Gates of Olympus Super Scatter | 100 | 96.50%* | 96.50 | 437.62 | 22.05 | 22.8% | [8] [DERIVED] |
| Sweet Bonanza Super Scatter | 100 | 96.51%* | 96.51 | 450.64 | 21.42 | 22.2% | [9] [DERIVED] |
| Wisdom of Athena 1000 | 100 | 96.00%* | 96.00 | 433.7 | 22.13 | 23.1% | [13] [DERIVED] |
| Sword of Ares | 100 | 96.39% | **96.39** | n/p | — | — | [16] |
| The Dog House Multihold | 100 | 96.08% | **96.08** | 175.54 | 54.73 | **57.0%** | [27] [DERIVED] |
| Wild Bison Charge | 100 | 96.04% | **96.04** | 227.02 | 42.31 | **44.1%** | [20] [DERIVED] |
| Zeus vs Hades (Olympus) | 75 | 96.07%* | 72.05 | 409 | 17.62 | 18.3% | [17] [DERIVED] |
| Zeus vs Hades (Hades) | 150 | 96.07%* | 144.11 | 203 | 70.99 | **73.9%** — anomalous, see note | [17] [DERIVED] |
| Piggy Bankers | 80 | 96.05%* | 76.84 | 204 | 37.67 | 39.2% | [25] [DERIVED] |
| Mustang Trail | 50 | 96.04%* | 48.02 | 120 | 40.02 | 41.7% | [26] [DERIVED] |
| Big Bass Bonanza Hold & Spinner | 100 | 96.07% | 96.07 | 233 | 41.23 | 42.9% | [24] [DERIVED] |
| Big Bass Bonanza 1000 | 100 | 96.51%* | 96.51 | 116 | 83.20 | **86.2%** — anomalous | [23] [DERIVED] |

`*` buy RTP not separately published; base RTP substituted. Rows marked anomalous imply a base game returning less than 30% of stake, which is implausible — the likely cause is that the bought feature is *not* distributionally identical to the natural trigger in those titles (a super/enhanced entry), or the published 1-in-N counts a different event. Treat those two rows as unresolved.

**Design rule extracted** [DERIVED]: across the 6×5 tumble family the studio holds `f` in a tight band of **22.2%–23.1%**. The 7×7 cluster family sits higher at **30.9%–32.3%**. That is the single most transferable number in this document — it tells you how to split RTP between base and feature if you want the Pragmatic feel.

**Buy price as a fraction of the grind** [DERIVED]:

| Game | Stake to grind one bonus (×bet) | Buy price | Buy as % of grind | Expected loss to grind one bonus | Expected loss on one buy | Buy is cheaper by |
|---|---|---|---|---|---|---|
| Gates of Olympus | 448.0 | 100 | 22.3% | 448 × 0.0350 = **15.68** | 100 × 0.0351 = **3.51** | **4.47×** |
| Sugar Rush 1000 | 323.0 | 100 | 31.0% | 323 × 0.0347 = **11.21** | 100 × 0.0348 = **3.48** | **3.22×** |
| Sweet Bonanza 1000 | 450.0 | 100 | 22.2% | 450 × 0.0347 = **15.62** | 100 × 0.0348 = **3.48** | **4.49×** |
| Dog House Multihold | 175.5 | 100 | 57.0% | 175.5 × 0.0394 = **6.92** | 100 × 0.0392 = **3.92** | **1.76×** |
| Zeus vs Hades (Olympus) | 409.0 | 75 | 18.3% | 409 × 0.0393 = **16.07** | 75 × 0.0393 = **2.95** | **5.45×** |

---

## 7. Ante bet — the honest math

### 7.1 What Pragmatic states

| Claim | Value | Src |
|---|---|---|
| Stake uplift, standard ante | **+25%** (bet × 1.25) | [1][2][3][7][12][19][24] |
| Stake uplift, Gates of Olympus Super Scatter | **+50%** (bet × 1.50) | [8][35] |
| Trigger effect | "doubles the chance of triggering free spins" (×2 scatter frequency) | [1][2][3][7][8] |
| Bet-range shift, GoO | 0.20–100 → 0.25–**125** | [32] |
| Bet-range shift, GoO Super Scatter | 0.20–240 → 0.20–**360** | [8][35] |
| Bonus buy availability | Buy is **disabled while ante is on** in the Starlight/Olympus builds | [7] |

### 7.2 Published RTP deltas — the ante is RTP-flat, not RTP-cheap

| Game | Base RTP | Ante RTP | Δ (pp) | Src |
|---|---|---|---|---|
| Gates of Olympus | 96.50% | 96.50% | **0.00** | [1] |
| Gates of Olympus 1000 | 96.50% | 96.50% | **0.00** | [2] |
| Starlight Princess 1000 | 96.50% | 96.50% | **0.00** | [7] |
| Sweet Bonanza 1000 | 96.53% | 96.50% | **−0.03** | [3] |
| Wild West Gold Megaways | 96.44% | 96.41% | **−0.03** | [19] |
| Big Bass Bonanza Hold & Spinner | 96.07% | 96.09% | **+0.02** | [24] |

Observed range: **−0.03 pp to +0.02 pp**. The ante is not a worse bet per unit staked. It is a *turnover* decision, not an *edge* decision.

### 7.3 What 1.25× actually buys

[DERIVED], Gates of Olympus numbers (`bonusOneInN = 448`, RTP 96.50% both modes):

| Metric | Base | Ante (+25%, ×2) | Ratio |
|---|---|---|---|
| Spins per bonus | 448 | **224** | 0.500 |
| Stake per bonus (×bet) | 448.0 | 224 × 1.25 = **280.0** | **0.625** |
| Expected loss per bonus (×bet) | 448 × 0.0350 = 15.68 | 280 × 0.0350 = **9.80** | **0.625** |
| Expected loss per 100 spins (×bet) | 3.50 | 125 × 0.0350 = **4.375** | **1.250** |
| Bonuses per 100 spins | 0.223 | **0.446** | 2.000 |
| Bonuses per 100 units staked | 0.223 | **0.357** | **1.600** |
| Time-to-bonus at 2.5 s/spin | 1,120 s = 18 m 40 s | **560 s = 9 m 20 s** | 0.500 |

**General formula** [DERIVED]:
```
stakePerBonusRatio = (1 + antePct) / triggerMultiplier
breakEvenTriggerMultiplier = 1 + antePct
```
- +25% / ×2 → 1.25 / 2 = **0.625** — you pay 62.5% of the normal stake per bonus. A **37.5% discount**.
- +50% / ×2 (Gates of Olympus Super Scatter) → 1.50 / 2 = **0.750** — only a **25% discount**. The Super Scatter ante is materially worse value than the classic ante, and no source I found flags this. [DERIVED] from [8][35].
- Break-even for +25% is a ×1.25 trigger multiplier. Anything the marketing calls "double" is comfortably above it.

### 7.4 Why "just double the scatters" cannot be what they do

Let `B` = base-game RTP contribution, `F` = feature contribution, `RTP = B + F`. Naive ante = double the scatter probability, change nothing else, charge 1.25×:

```
RTP_ante = (B + 2F) / 1.25
RTP_ante = RTP   ⟺   B + 2F = 1.25(B + F)   ⟺   0.75F = 0.25B   ⟺   B = 3F   ⟺   f = F/RTP = 25.0%
```

[DERIVED] **A +25%/×2 ante is RTP-neutral with zero rebalancing if and only if the feature contributes exactly 25% of RTP.**

Now plug in the measured `f` from §6:

| Game | f (measured/derived) | Naive-ante RTP = RTP·(1+f)/1.25 | Δ vs published ante RTP | Verdict |
|---|---|---|---|---|
| Gates of Olympus | 22.3% | 96.50 × 1.223 / 1.25 = **94.42%** | published 96.50% → **+2.08 pp missing** | ante must be re-optimised |
| Sweet Bonanza 1000 | 22.2% | 96.53 × 1.222 / 1.25 = **94.37%** | published 96.50% → **+2.13 pp missing** | ante must be re-optimised |
| Sugar Rush 1000 (no ante shipped) | 30.9% | 96.53 × 1.309 / 1.25 = **101.09%** | — | naive ante would be >100% RTP; this is exactly why the 7×7 cluster titles ship **no ante bet** |

That last row is the most useful finding in this section. [DERIVED] **The 7×7 cluster games have `f ≈ 31%`, above the 25% neutrality point, so a naive +25%/×2 ante would push them over 100% RTP. Pragmatic ships ante on the 6×5 scatter-pays titles (f ≈ 22%) and does not ship it on Sugar Rush.** Check the catalogue in §2/§3: every ante-bearing title is 6×5 scatter-pays or a lines game; no Sugar Rush variant has an ante.

For the 6×5 titles, the ~2.1 pp shortfall must be closed by one of three levers (I could not determine which — see GAPS):
1. **Ante base-game enrichment** — the ante reelstrips return more in base play. Required uplift: `B_ante = 1.25·RTP − 2F`. For Gates of Olympus: `B_ante = 1.25(0.9650) − 2(0.2154) = 1.2063 − 0.4308 = 0.7755` vs `B = 0.7496`. That is a **+3.5% relative enrichment** of base-game return. [DERIVED]
2. **Trigger multiplier > 2** — if base is untouched, the required multiplier is `k = (1.25·RTP − B) / F = (1.2063 − 0.7496)/0.2154 = 2.120`, i.e. **1 in 211 rather than 1 in 224**. [DERIVED]
3. **A separately certified ante math model** with its own reelstrips and its own feature distribution.

### 7.5 Second-order effects the marketing never mentions

| Effect | Base | Ante | Src / method |
|---|---|---|---|
| Feature share of RTP `f` | 22.3% | `2F/(1.25·RTP)` = 0.4308/1.2063 = **35.7%** | [DERIVED] |
| Base-game share of RTP | 77.7% | **64.3%** | [DERIVED] |
| Base-game return per unit **staked** | 74.96% | 0.7755/1.25 = **62.04%** | [DERIVED] |
| Relative SD of bonus count over N spins | ∝ 1/√(N/448) | ∝ 1/√(N/224) → **×0.707 (−29.3%)** | [DERIVED, Poisson] |
| Net session variance | — | bonus-arrival variance **down** 29.3%; per-spin base variance **up** (drier base) | [DERIVED] |

[DERIVED] Ante does **not** simply "smooth the game out". It buys a 29.3% reduction in the relative spread of how many bonuses you see, and pays for it with a base game that returns ~13 pp less of your stake. The dry-spell feel between bonuses gets *worse*, not better.

---

## 8. The Pragmatic tumble timing signature

There is no published Pragmatic timing spec. What follows is built from the **Stake Engine open-source web-sdk** cascade implementation ([40]–[48]), which is the only openly readable engine that implements the identical event model (`tumbleBoardInit → tumbleBoardExplode → tumbleBoardRemoveExploded → tumbleBoardSlideDown → boardSettle`) on the identical 6×5 scatter-pays and 7×7 cluster geometries. Values marked `[MEASURED]` are literal constants from that source. Values marked `[DERIVED]` are computed from the verbatim algorithm. Pragmatic-attributed values are `[ESTIMATE]` and flagged as such.

### 8.1 Two distinct motions — do not conflate them

| Motion | When | Implementation | Duration | Confidence |
|---|---|---|---|---|
| **Full-board refresh** | spin button press, FS transition | `createReelForCascading`: `fallOut → hanging → fallIn` | see §8.3 | [MEASURED] [40] |
| **In-place tumble** | after every winning evaluation | `TumbleBoard.svelte`: explode → remove → slideDown | slideDown **200 ms**, easing `backOut` | [MEASURED] [45] |

### 8.2 Engine constants — literal source values

6×5 scatter-pays board [MEASURED] [41]:

| Constant | Default | Fast/turbo | Unit |
|---|---|---|---|
| `SYMBOL_SIZE` | 100 | 100 | px |
| `BOARD_DIMENSIONS` | 6 × 5 | — | cells |
| `BOARD_SIZES` | 600 × 500 | — | px |
| `REEL_PADDING` | 0.53 | — | ×symbol |
| `reelFallOutDelay` | 145 | 145 | ms per reel index |
| `reelFallInDelay` | 80 | 80 | ms × multiplier |
| `symbolFallOutSpeed` | 3.5 | 7 | px/ms |
| `symbolFallOutInterval` | 20 | 0 | ms per row |
| `symbolFallInSpeed` | 3.5 | 7 | px/ms |
| `symbolFallInInterval` | 30 | 0 | ms per row |
| `symbolFallInBounceSpeed` | 0.15 | 0.3 | px/ms |
| `symbolFallInBounceSizeMulti` | 0.5 | 0.25 | ×symbol height |
| `reelPaddingMultiplierNormal` | 1.25 | 1.25 | ×reel length |
| `reelPaddingMultiplierAnticipated` | 18 | 18 | ×reel length |
| `MOTION_BLUR_VELOCITY` | 31 | 31 | px/frame threshold |

7×7 cluster board [MEASURED] [42]: identical timing block, `SYMBOL_SIZE = 80`, `BOARD_DIMENSIONS 7×7`, `BOARD_SIZES 560×560`, `symbolFallInBounceSizeMulti` absent (bounce handled by the 200 ms `backOut` in `TumbleBoard.svelte`).

5×3 lines board [MEASURED] [43] — the classic spinning-reel path, for Big Bass-style titles:

| Constant | Default | Fast | Unit |
|---|---|---|---|
| `SYMBOL_SIZE` | 120 | 120 | px |
| `reelPreSpinSpeed` | 2 | 5 | px/ms |
| `reelSpinSpeed` | 3 | 5 | px/ms |
| `reelSpinSpeedBeforeBounce` | 4 | 4 | px/ms |
| `reelBounceBackSpeed` | 0.15 | 0.15 | px/ms |
| `reelSpinDelay` | 145 | 145 | ms per reel index |
| `reelBounceSizeMulti` | 0.3 | 0.05 | ×symbol height |
| `reelPaddingMultiplierAnticipated` | 10 | 10 | ×reel length |
| easing chain | `backIn` (pre-spin) → `linear` (spin) → `sineOut` (bounce-back) | | [MEASURED] [40] |

### 8.3 Derived durations — 6×5 board, symbolHeight 100 px, reelLength 7 (5 visible + 2 buffer)

All arithmetic follows the verbatim algorithm in [40].

**Fall-out (board clears)**

| Quantity | Formula | Default | Fast |
|---|---|---|---|
| Travel distance | `reelLength × symbolHeight` | 700 px | 700 px |
| Per-symbol duration | `distance / symbolFallOutSpeed` | **200.0 ms** | **100.0 ms** |
| Per-row stagger | `symbolFallOutInterval × (5 − rowIndex)` | 0 / 20 / 40 / 60 / 80 / 100 / 120 ms | 0 ms |
| Reel clears in | max stagger + duration | **320 ms** | **100 ms** |
| Reel-to-reel stagger (spin press only) | `reelFallOutDelay × reelIndex` | 0 / 145 / 290 / 435 / 580 / **725 ms** | same |
| Whole board cleared | 725 + 320 | **1,045 ms** | 725 + 100 = **825 ms** |

**Fall-in (board refills)**

| Quantity | Formula | Default | Fast |
|---|---|---|---|
| `paddingSize` (normal) | `reelLength × 1.25` | 8.75 | 0 |
| `fallInDelayMultiplier` | `paddingSize/reelLength − 1` | **0.25** | — |
| Pre-fall hold | `reelFallInDelay × 0.25` | **20 ms** | skipped |
| Travel distance | from hang position | 650 px | 650 px |
| `bounceDistance` | `symbolHeight × bounceSizeMulti` | **50 px** | **25 px** |
| `landDuration` | `(650 − bounce) / fallInSpeed`, easing **linear** | **171.4 ms** | **89.3 ms** |
| `bounceDuration` | `bounce / bounceSpeed`, easing **`backOut`** | **333.3 ms** | **83.3 ms** |
| Per-row stagger | `symbolFallInInterval × (5 − rowIndex)` | 0…180 ms (30 ms step) | 0 ms |
| Reel settles in | hold + max stagger + land + bounce | **704.8 ms** | **172.6 ms** |
| Whole board settled (from spin press) | 725 + 320 + 704.8 | **≈1,750 ms** | 725 + 100 + 172.6 ≈ **998 ms** |

**Anticipation hold** [DERIVED]:
```
anticipationHoldMs = reelFallInDelay × (reelPaddingMultiplierAnticipated − 1)
                   = 80 × (18 − 1) = 1,360 ms
```
Identical on the 6×5 and 7×7 boards (the multiplier cancels reel length). Normal hold is `80 × (1.25 − 1) = 20 ms`. **The anticipation is a 68× stretch of the pre-fall hold, not a separate animation.** Full board with anticipation on the last reel ≈ 1,750 + 1,340 = **3,090 ms**.

**`backOut` overshoot** [DERIVED] — Svelte's `backOut` with the standard `s = 1.70158`:
```
f(t) = 1 + 2.70158·(t−1)³ + 1.70158·(t−1)²
peak = 1.09998 at t = 0.5801
```
→ the symbol overshoots its resting position by **+10.00% of the 50 px bounce distance = 5.0 px**, at **58.0% of the 333.3 ms bounce = 193.4 ms** into the bounce phase. At 60 fps that is frame 12 of 20. **This is the "squash" you feel when a Pragmatic symbol lands.**

**Motion blur gate** [MEASURED] [41] + [DERIVED]: blur engages above `31 px/frame`. At 60 fps that is `31 × 60 = 1,860 px/s = 1.86 px/ms`. Default fall speed 3.5 px/ms → **blur on**. Bounce speed 0.15 px/ms → **blur off**. The blur therefore switches off exactly at the transition into the `backOut` settle, which is what makes the landing read as a hard stop.

### 8.4 Cascade cadence — one tumble step

| Phase | Duration | Easing | Confidence |
|---|---|---|---|
| Win highlight / symbol explode | 300–400 ms (spine animation, awaited, not a constant) | spine-driven | [ESTIMATE] — SDK awaits the animation, no numeric constant [45] |
| Remove exploded | 0 ms (state filter, same frame) | — | [MEASURED] [45] |
| Slide down survivors + fill from above | **200 ms** | **`backOut`** | [MEASURED] [45] |
| Board settle / win evaluation | ~0 ms | — | [MEASURED] [45] |
| **Total per cascade step** | **≈500–600 ms** | | [DERIVED] |

[DERIVED] At 60 fps: slide-down = **12 frames**; a full cascade step ≈ **30–36 frames**.

**Does it accelerate?** The geometry does **not**. `tumbleBoardSlideDown` is a fixed 200 ms regardless of chain index [MEASURED] [45]. What escalates across a chain is:

| Escalating channel | Mechanism | Steps | Confidence |
|---|---|---|---|
| Audio | `tumble_win_1` → `tumble_win_2` → `tumble_win_3` → `tumble_win_4`, indexed by cascade count, **clamped at 4** | **4 discrete steps** | [MEASURED] [47] |
| Scatter-landing audio | `sfx_scatter_stop_1` … `sfx_scatter_stop_5`, indexed by running scatter count, clamped `max(1, min(count, 5))` | **5 discrete steps** | [MEASURED] [47][48] |
| Reel-stop audio | `sfx_reel_stop_1` … `sfx_reel_stop_5` | **5 steps, one per reel** | [MEASURED] [47] |
| Running win counter | tumble win accumulator re-counts on every step | continuous | [MEASURED] [51] |
| Turbo collapse | `symbolFallInInterval` 30→0, `symbolFallOutInterval` 20→0, speeds 3.5→7 px/ms | **fall-in phase drops 704.8 → 172.6 ms (−75.5%)** | [DERIVED] from [41] |

[DERIVED] So the perceived acceleration in a long Pragmatic tumble chain is **carried entirely by the audio ladder and the win counter**, not by the drop timing. If you copy the feel, do **not** shorten the cascade — shorten nothing and add a 4-step pitched tumble-win sample set.

### 8.5 The multiplier orb reveal moment

Sequence for the 6×5 scatter-pays family [MEASURED] [51], with the mechanic order confirmed by the game rules [1][2][54][55]:

| Step | Event | What the player sees | Confidence |
|---|---|---|---|
| 1 | `tumbleBoard` | winning symbols explode, survivors slide, new symbols fill | [MEASURED] [51] |
| 2 | (repeat 1) | chain continues while wins exist | [MEASURED] [51] |
| 3 | orbs land during any step | orb sits **inert** on the board, value visible, **not yet applied**; plays `sfx_multiplier_landing` | [MEASURED] [47][51] |
| 4 | **chain ends (no new win)** | — | [MEASURED] |
| 5 | `boardMultiplierInfo` | orbs animate/explode: `sfx_multiplier_explosion_a/b/c` | [MEASURED] [47][51] |
| 6 | orb values **sum** (additive, not multiplicative) | `sfx_multiplier_combine_a/b`, combined figure shown | [MEASURED] [47][51], mechanic [1][55] |
| 7 | `setWin` | accumulated tumble-chain win × summed multiplier, counter runs up | [MEASURED] [51] |
| 8 | win-tier presentation | see §8.6 | [MEASURED] [46] |

**This is the single most-copied beat in the market**: the orbs are visible for the whole chain but **do nothing** until the chain terminates. All tension is stored, then discharged in one multiply. Worked example from the rules [55]: an x10 orb on tumble 2 and an x25 orb on tumble 4 pay `chainWin × 35`, **not** `(tumble2Win × 10) + (tumble4Win × 25)`.

In free spins the summed value is **added to a persistent global multiplier** that never resets for the remainder of the round [1][2]. Global-multiplier UI behaviour [MEASURED] [50]:

| Parameter | Value |
|---|---|
| Animation states | `static` / `increment` / `win` / `reset` |
| Reset sound delay | **300 ms** before `sfx_multiplier_reset` |
| Tween duration on reset | **0 ms** (snap) |
| Panel font size | `SYMBOL_SIZE × 5.2` |
| Stacked-layout scale | 1.28 |

**Multiplier value ladder** — Starlight Princess 1000, the only fully published one [MEASURED] [7][34]:
```
2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 50, 100, 250, 500, 1000
```
16 discrete values. Note the shape: dense 2–6, then a coarse mid band, then four tail values. Gates of Olympus is the same ladder truncated at 500 [1]; Gates of Olympus 1000 extends it to 1000 [2].

### 8.6 Win-tier presentation ladder

[MEASURED] [46] — `winLevelMap`, identical in the 6×5 and 7×7 apps:

| Level | Alias | Class | Banner text | Present duration (ms) | Frames @60fps | BGM |
|---|---|---|---|---|---|---|
| 1 | zero | small | — | 0 | 0 | — |
| 2 | standard | small | — | **600** | 36 | — |
| 3 | small | small | — | **1,000** | 60 | — |
| 4 | nice | medium | — | **1,500** | 90 | — |
| 5 | substantial | medium | — | **2,000** | 120 | — |
| 6 | big | big | BIG WIN | **6,000** | 360 | `bgm_winlevel_big` |
| 7 | superwin | big | SUPER WIN | **18,000** | 1,080 | `bgm_winlevel_superwin` |
| 8 | mega | big | MEGA WIN | **20,000** | 1,200 | `bgm_winlevel_mega` |
| 9 | epic | big | EPIC WIN! | **26,000** | 1,560 | `bgm_winlevel_epic` |
| 10 | max | big | MAX WIN | **32,000** | 1,920 | `bgm_winlevel_max` |

Additional [MEASURED] [50]: post-countup hold `waitForTimeout(300)` = **300 ms**; big-win text `fontSize = SYMBOL_SIZE × 3.6`; standard win text `fontSize = SYMBOL_SIZE × 1.0`; big-win backdrop `alpha = 0.5`. Tumble-win amount text `fontSize = SYMBOL_SIZE × 0.65` [50].

[DERIVED] Ratio structure of the ladder: 600 → 1,000 → 1,500 → 2,000 (×1.67, ×1.5, ×1.33) then a **3.0× jump** to 6,000 at the BIG WIN boundary, then ×3.0 to superwin, then ×1.11, ×1.30, ×1.23. The discontinuity at level 5→6 is the whole design: below it, presentation is proportional; at and above it, presentation is a fixed ceremony.

Threshold multipliers (in ×bet) that map a win to a level are **not** in the open source — see GAPS.

### 8.7 Spin-cycle budget

| Market / mode | Minimum game cycle | Source |
|---|---|---|
| Great Britain (UKGC), all online slots since **2021-10-31** | **2,500 ms** hard floor; autoplay banned; slam-stop/turbo banned; no celebratory audio/visual for wins ≤ stake | [MEASURED] [53] |
| Non-GB, default speed | ≈2,000–2,500 ms base cycle | [ESTIMATE], consistent with derived 1,750 ms board settle + win presentation |
| Non-GB, turbo | "rounds typically conclude in a second or less" | [OBSERVED] [59]; derived board settle 998 ms [DERIVED] |

[DERIVED] The engine's derived 1,750 ms full-board settle plus a 600 ms level-2 win presentation = **2,350 ms**, which sits just under the GB 2,500 ms floor. That is almost certainly not a coincidence: **the default (non-turbo) timing set is tuned so the GB build needs only a small pad, not a different animation set.**

### 8.8 Audio inventory of a tumble game

[MEASURED] [47] — full effect list from the 6×5 scatter-pays reference app, 45 SFX + 7 music beds:

| Group | Keys | Count |
|---|---|---|
| Reel stops | `sfx_reel_stop_1..5` | 5 |
| Scatter stops (pitched ladder) | `sfx_scatter_stop_1..5` | 5 |
| Tumble wins (pitched ladder) | `tumble_win_1..4` | 4 |
| Multiplier explosion | `sfx_multiplier_explosion_a/b/c` | 3 |
| Multiplier combine | `sfx_multiplier_combine_a/b` | 2 |
| Multiplier misc | `sfx_multiplier_landing`, `_reset`, `_up`, `_update`, `_win` | 5 |
| Anticipation | `sfx_anticipation`, `sfx_anticipation_start` | 2 |
| Scatter | `sfx_scatter_reveal`, `sfx_scatter_win`, `sfx_scatter_win_v2` | 3 |
| Win levels | `sfx_winlevel_standard/small/nice/substantial/end` | 5 |
| Free spins | `jng_intro_fs`, `sfx_fs_respins`, `sfx_superfreespin` | 3 |
| Misc | `sfx_bigwin_coinloop`, `sfx_btn_general`, `sfx_btn_spin`, `sfx_royals_landing`, `sfx_symbols_landing`, `sfx_wild_explode`, `sfx_youwon_panel` | 7 |
| Music beds | `bgm_main`, `bgm_freespin`, `bgm_winlevel_big/superwin/mega/epic/max` | 7 |

[DERIVED] The two pitched ladders (4-step tumble, 5-step scatter) are the load-bearing part. **A tumble game with a single tumble sound will not feel like a Pragmatic game no matter how correct the timing is.** Actual pitch intervals are not in the open source — see GAPS.

---

## 9. Cross-family reference table (everything numeric, one place)

| Parameter | 6×5 scatter-pays | 7×7 cluster | 5×3 money-collect | Megaways |
|---|---|---|---|---|
| Typical default RTP | 96.00–96.53% | 96.50–96.58% | 96.04–96.71% | 96.44–96.55% |
| RTP variant ladder | −1.00 / −2.00 pp | −1.00 / −2.00 pp | −1.00 / −2.10 pp | −1.09 / −2.12 pp |
| Hit frequency | 1 in 2.33 – 1 in 3.78 | 1 in 2.5 – 1 in 3.1 | 1 in 3.72 – 1 in 7.58 | 1 in 3.05 |
| Bonus 1-in-N | 426 – 451 | 310 – 323 | 116 – 233 | 510 |
| Feature share of RTP `f` | 22.2 – 23.1% | 30.9 – 32.3% | 39 – 43% | n/p |
| Buy price | 100x (500x super) | 100x (500x super) | 50 – 100x (450x super) | 100x |
| Max win | 5,000 – 50,000x | 5,000 – 50,000x | 4,000 – 25,000x | 5,000x |
| Ante shipped? | **yes** (+25%; +50% on Super Scatter) | **no** | some (Hold & Spinner) | some (Wild West Gold MW) |
| Multiplier model | additive orbs, summed at chain end | positional doubling, persistent in FS | ladder x2/x3/x10 gated by wild count | +1 per tumble, persistent in FS |
| FS awarded | 10 or 15, +5 retrigger | 10/12/15/20/30 by scatter count | 10/15/20 by scatter count | 10, +4 per scatter |
| Volatility rating | 5/5 | 5/5 | 3.5–5/5 | 5/5 |

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "_meta": {
    "provider": "Pragmatic Play",
    "scope": "2021-02-25 onward",
    "timingSource": "StakeEngine/web-sdk open-source cascade engine [MEASURED]; Pragmatic-attributed values flagged in _confidence",
    "targetFps": 60
  },

  "board": {
    "scatterPays": { "cols": 6, "rows": 5, "symbolSizePx": 100, "boardWidthPx": 600, "boardHeightPx": 500, "reelPadding": 0.53, "reelBufferSymbols": 2, "reelLength": 7 },
    "cluster":     { "cols": 7, "rows": 7, "symbolSizePx": 80,  "boardWidthPx": 560, "boardHeightPx": 560, "reelPadding": 0.53, "reelBufferSymbols": 2, "reelLength": 9 },
    "lines":       { "cols": 5, "rows": 3, "symbolSizePx": 120 }
  },

  "cascadeSpinDefault": {
    "reelFallOutDelayMs": 145,
    "reelFallInDelayMs": 80,
    "symbolFallOutSpeedPxPerMs": 3.5,
    "symbolFallOutIntervalMs": 20,
    "symbolFallInSpeedPxPerMs": 3.5,
    "symbolFallInIntervalMs": 30,
    "symbolFallInBounceSpeedPxPerMs": 0.15,
    "symbolFallInBounceSizeMulti": 0.5,
    "reelPaddingMultiplierNormal": 1.25,
    "reelPaddingMultiplierAnticipated": 18,
    "landEasing": "linear",
    "bounceEasing": "backOut",
    "backOutOvershootS": 1.70158
  },

  "cascadeSpinFast": {
    "reelFallOutDelayMs": 145,
    "reelFallInDelayMs": 80,
    "symbolFallOutSpeedPxPerMs": 7,
    "symbolFallOutIntervalMs": 0,
    "symbolFallInSpeedPxPerMs": 7,
    "symbolFallInIntervalMs": 0,
    "symbolFallInBounceSpeedPxPerMs": 0.3,
    "symbolFallInBounceSizeMulti": 0.25,
    "skipPreFallHold": true
  },

  "spinningReelDefault": {
    "reelPreSpinSpeedPxPerMs": 2,
    "reelSpinSpeedPxPerMs": 3,
    "reelSpinSpeedBeforeBouncePxPerMs": 4,
    "reelBounceBackSpeedPxPerMs": 0.15,
    "reelStopStaggerMs": 145,
    "reelBounceSizeMulti": 0.3,
    "reelPaddingMultiplierNormal": 1.2,
    "reelPaddingMultiplierAnticipated": 10,
    "easingChain": ["backIn", "linear", "sineOut"]
  },
  "spinningReelFast": {
    "reelPreSpinSpeedPxPerMs": 5,
    "reelSpinSpeedPxPerMs": 5,
    "reelSpinSpeedBeforeBouncePxPerMs": 4,
    "reelBounceBackSpeedPxPerMs": 0.15,
    "reelStopStaggerMs": 145,
    "reelBounceSizeMulti": 0.05
  },

  "derivedTimings6x5_default": {
    "fallOutTravelPx": 700,
    "fallOutDurationMs": 200.0,
    "fallOutRowStaggerStepMs": 20,
    "fallOutRowStaggerMaxMs": 120,
    "reelClearMs": 320,
    "boardClearMs": 1045,
    "preFallHoldMs": 20,
    "anticipationHoldMs": 1360,
    "fallInTravelPx": 650,
    "bounceDistancePx": 50,
    "landDurationMs": 171.4,
    "bounceDurationMs": 333.3,
    "fallInRowStaggerStepMs": 30,
    "fallInRowStaggerMaxMs": 180,
    "reelSettleMs": 704.8,
    "boardSettleMs": 1750,
    "boardSettleWithAnticipationMs": 3090,
    "backOutPeakOvershootFraction": 0.09998,
    "backOutPeakAtT": 0.5801,
    "backOutPeakOvershootPx": 5.0,
    "backOutPeakAtMs": 193.4
  },
  "derivedTimings6x5_fast": {
    "fallOutDurationMs": 100.0,
    "reelClearMs": 100,
    "boardClearMs": 825,
    "bounceDistancePx": 25,
    "landDurationMs": 89.3,
    "bounceDurationMs": 83.3,
    "reelSettleMs": 172.6,
    "boardSettleMs": 998
  },

  "tumbleStep": {
    "explodeMsEstimate": 350,
    "explodeMsRange": [300, 400],
    "removeExplodedMs": 0,
    "slideDownMs": 200,
    "slideDownEasing": "backOut",
    "slideDownFrames60fps": 12,
    "totalStepMsEstimate": 550,
    "cadenceIsConstantAcrossChain": true,
    "accelerationChannel": "audio + win counter, not geometry"
  },

  "motionBlur": {
    "velocityThresholdPxPerFrame": 31,
    "velocityThresholdPxPerMs": 0.5167,
    "engagedDuringFall": true,
    "engagedDuringBounce": false
  },

  "multiplierOrb": {
    "model": "additive",
    "appliedAt": "end_of_tumble_chain",
    "inertDuringChain": true,
    "valueLadder": [2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 50, 100, 250, 500, 1000],
    "capBaseTier": 500,
    "cap1000Tier": 1000,
    "freeSpinsGlobalMultiplierPersists": true,
    "globalMultiplierResetSoundDelayMs": 300,
    "globalMultiplierResetTweenMs": 0,
    "globalMultiplierFontSizeMulti": 5.2,
    "globalMultiplierStackedScale": 1.28,
    "revealEventOrder": ["tumbleBoardInit", "tumbleBoardExplode", "tumbleBoardRemoveExploded", "tumbleBoardSlideDown", "boardSettle", "boardMultiplierInfo", "setWin"]
  },

  "clusterMultiplierSpots": {
    "model": "positional_doubling",
    "start": 2,
    "capLegacy": 128,
    "cap1000Tier": 1024,
    "doublesPerRepeatExplosionOnSameCell": true,
    "superBuyPreload7x7": { "centre": 16, "ring1": 8, "ring2": 4, "ring3": 2 },
    "superBuyPreloadSum": 192,
    "superBuyPreloadMeanPerCell": 3.92
  },

  "winTierPresentMs": {
    "zero": 0, "standard": 600, "small": 1000, "nice": 1500, "substantial": 2000,
    "big": 6000, "superwin": 18000, "mega": 20000, "epic": 26000, "max": 32000
  },
  "winTierPostCountupHoldMs": 300,
  "winTierBigWinFontSizeMulti": 3.6,
  "winTierStandardFontSizeMulti": 1.0,
  "winTierBigWinBackdropAlpha": 0.5,
  "tumbleWinTextFontSizeMulti": 0.65,
  "winTierCeremonyBoundaryLevel": 6,
  "winTierThresholdsX": null,

  "audioLadders": {
    "tumbleWinSteps": 4,
    "tumbleWinKeys": ["tumble_win_1", "tumble_win_2", "tumble_win_3", "tumble_win_4"],
    "tumbleWinClamp": 4,
    "scatterStopSteps": 5,
    "scatterStopKeys": ["sfx_scatter_stop_1", "sfx_scatter_stop_2", "sfx_scatter_stop_3", "sfx_scatter_stop_4", "sfx_scatter_stop_5"],
    "scatterStopClampLow": 1,
    "scatterStopClampHigh": 5,
    "reelStopSteps": 5,
    "multiplierExplosionVariants": 3,
    "multiplierCombineVariants": 2,
    "totalSfxCount": 45,
    "totalMusicBeds": 7,
    "pitchIntervalSemitones": null
  },

  "mathTargets": {
    "scatterPays6x5": {
      "rtpDefault": 0.9650,
      "rtpVariants": [0.9650, 0.9550, 0.9450],
      "hitFrequencyOneInN": [2.33, 3.78],
      "bonusOneInN": 448,
      "featureShareOfRtp": 0.223,
      "baseShareOfRtp": 0.777,
      "expectedFeatureWinX": 96.49,
      "buyPriceX": 100,
      "buyRtp": 0.9649,
      "superBuyPriceX": 500,
      "superBuyRtp": 0.9655,
      "minSymbolsToPay": 8,
      "freeSpinsAwarded": 15,
      "freeSpinsRetriggerAdd": 5,
      "scatterTriggerCount": 4,
      "scatterInstantPayX": { "4": 3, "5": 5, "6": 100 },
      "payBand8to9X": [0.25, 10],
      "payBand12plusX": [2, 50],
      "maxWinX": 5000,
      "maxWinProbOneInN": 697350,
      "volatility": 5
    },
    "cluster7x7": {
      "rtpDefault": 0.9653,
      "rtpVariants": [0.9750, 0.9653, 0.9550],
      "hitFrequencyOneInN": 2.9,
      "bonusOneInN": 323,
      "featureShareOfRtp": 0.309,
      "expectedFeatureWinX": 96.52,
      "buyPriceX": 100,
      "buyRtp": 0.9652,
      "superBuyPriceX": 500,
      "superBuyRtp": 0.9655,
      "minClusterSize": 5,
      "freeSpinsByScatterCount": { "3": 10, "4": 12, "5": 15, "6": 20, "7": 30 },
      "maxWinX": 25000,
      "maxWinProbOneInN": 12800000,
      "anteAvailable": false,
      "volatility": 5
    },
    "moneyCollect5x3": {
      "rtpDefault": 0.9651,
      "lines": 10,
      "hitFrequencyOneInN": 7.58,
      "bonusOneInN": 116,
      "buyPriceX": 100,
      "superBuyPriceX": 450,
      "freeSpinsByScatterCount": { "3": 10, "4": 15, "5": 20 },
      "wildCollectRetriggerEveryNWilds": 4,
      "wildCollectRetriggerAddSpins": 10,
      "multiplierLadder": [2, 3, 10],
      "moneySymbolRangeX": [2, 1000],
      "holdAndSpinRespins": 4,
      "holdAndSpinResetOnNewSymbol": true,
      "maxWinX": 20000,
      "maxWinProbOneInN": 6366645
    },
    "megaways": {
      "rtpDefault": 0.9655,
      "maxWays": 117649,
      "symbolsPerReelRange": [2, 7],
      "hitFrequencyOneInN": 3.05,
      "bonusOneInN": 510,
      "buyPriceX": 100,
      "freeSpinsBase": 10,
      "freeSpinsPerExtraScatter": 4,
      "fsTumbleMultiplierIncrement": 1,
      "fsTumbleMultiplierResets": false,
      "maxWinX": 5000,
      "maxWinProbOneInN": 867302
    }
  },

  "anteBet": {
    "stakeMultiplierStandard": 1.25,
    "stakeMultiplierSuperScatter": 1.50,
    "triggerMultiplier": 2.0,
    "rtpDeltaObservedPp": [-0.03, 0.02],
    "stakePerBonusRatioStandard": 0.625,
    "stakePerBonusRatioSuperScatter": 0.750,
    "breakEvenTriggerMultiplierStandard": 1.25,
    "rtpNeutralFeatureShare": 0.25,
    "expectedLossPerBonusBaseX": 15.68,
    "expectedLossPerBonusAnteX": 9.80,
    "expectedLossPerBuyX": 3.51,
    "bonusesPer100UnitsStakedRatio": 1.60,
    "bonusCountRelativeSdRatio": 0.7071,
    "anteFeatureShareOfRtp": 0.357,
    "anteBaseReturnPerUnitStaked": 0.6204,
    "baseReturnPerUnitStaked": 0.7496,
    "requiredBaseEnrichmentIfTriggerExactly2x": 0.035,
    "requiredTriggerMultiplierIfBaseUnchanged": 2.120,
    "disabledWhenBuyActive": true,
    "shipOnClusterGames": false
  },

  "regulatory": {
    "gbMinGameCycleMs": 2500,
    "gbAutoplayAllowed": false,
    "gbTurboAllowed": false,
    "gbSlamStopAllowed": false,
    "gbCelebrateWinsBelowStake": false,
    "gbEffectiveFrom": "2021-10-31",
    "nonGbBaseCycleMsEstimate": 2250,
    "nonGbTurboCycleMsEstimate": 1000
  },

  "reworkRules": {
    "holdBonusOneInN": true,
    "holdHitFrequency": true,
    "holdRtp": true,
    "multiplierCeilingFactor": 2.0,
    "maxWinFactorRange": [2.0, 5.0],
    "maxWinProbabilityDivisorRange": [2.7, 5.5],
    "maxWinRtpContributionTargetPct": [0.19, 0.72]
  }
}
```

---

## GAPS

- **Frame-counted Pragmatic timings.** Every timing number above is either a literal constant from the Stake Engine open-source cascade engine or derived from it. I could not obtain a frame-by-frame capture of an actual Pragmatic title. *Settled by:* a 60 fps (ideally 120 fps) screen capture of Gates of Olympus 1000 demo play, stepped frame-by-frame, measuring (a) spin press → first reel motion, (b) reel-to-reel stop stagger, (c) explode-start → slide-start, (d) slide duration, (e) chain-end → orb explode, (f) orb explode → win counter start.
- **Whether Pragmatic's cascade cadence is constant or accelerating.** The reference engine is constant (fixed 200 ms slide). I found no source confirming or denying that Pragmatic shortens later steps in a long chain. *Settled by:* the same frame capture, comparing cascade step 1 vs step 6 in a 6+ chain.
- **Win-tier threshold multipliers (×bet).** `winLevelMap` publishes durations and names but no thresholds; `getWinLevel` was not in any file I could read. The industry-typical boundaries (BIG at 15–20x, SUPER at 40–50x, MEGA at 100x, EPIC at 250x, MAX at cap) are an unverified assumption and I have deliberately left `winTierThresholdsX: null`. *Settled by:* reading `packages/utils-slots` or the per-app `getWinLevel` implementation, or observing tier banners against known bet multiples in demo play.
- **Audio pitch intervals.** The 4-step tumble ladder and 5-step scatter ladder are confirmed as discrete sample sets, but I have no semitone/Hz data for the pitch rise. *Settled by:* spectral analysis of `tumble_win_1..4` from a demo capture, or an FMOD/Wwise session from a developer talk.
- **Symbol explosion animation length.** The SDK awaits a Spine animation rather than a numeric constant, so `explodeMsEstimate: 350` is an `[ESTIMATE]`. *Settled by:* reading the `.json` Spine skeleton timing in the SDK asset bundle, or frame-counting.
- **Which lever closes the ~2.1 pp ante shortfall** (enriched ante base game vs. trigger multiplier slightly above 2.0 vs. a separately certified model). *Settled by:* a certified math report (GLI/BMM/iTech Labs) for any ante-bearing Pragmatic title, or the game's own info screen if it publishes separate base/feature RTP splits.
- **Ante bet effect on base hit frequency.** Adding scatter weight must displace pay symbols, so base hit frequency should fall — no source publishes ante-mode hit frequency for any title. *Settled by:* a large tracked-play dataset segmented by ante flag, or a math report.
- **Bonus-buy RTP for many titles.** Only Gates of Olympus/1000 (96.49), Sweet Bonanza 1000 (96.52 / 96.55), Sugar Rush 1000 (96.52 / 96.55), Sword of Ares (96.39), Dog House Multihold (96.08), Wild Bison Charge (96.04) were published. Rows marked `*` in §6 substitute base RTP and their derived `f` inherits that error.
- **Zeus vs Hades (Hades) and Big Bass Bonanza 1000 derived feature shares** come out at 73.9% and 86.2%, implying implausibly thin base games. Either the bought feature differs from the natural trigger, or the published 1-in-N counts a different event. Unresolved. *Settled by:* the paytable/info screen for those two titles.
- **Free-spins frequency for several catalogued titles** (Starlight Princess, Big Bass Splash, Bigger Bass Bonanza, Fruit Party 2, Wild West Gold Megaways, Gates of Olympus 1000's own hit frequency) is marked `n/p` and was not published anywhere I read. Do not invent these.
- **Exact date and terms of the Pragmatic–Big Time Gaming Megaways licence.** Sources disagree between 2019 and 2020. *Settled by:* the original press release or BTG's licensee list.
- **Sugar Rush Super Scatter "special bet" costs of 10x and 250x** — one source lists these alongside the 100x/500x buys; their exact function (ante-style bet modifier vs. an additional buy tier) is unclear from the text I read.
- **RTP-variant deployment share.** Every title ships 2–3 RTP settings (typically −1.00 pp and −2.00 pp from default) and the operator picks. No source gives the market distribution, so a "typical player-experienced RTP" cannot be stated.

---

## Sources

[1] https://www.bigwinboard.com/gates-of-olympus-pragmatic-play-slot-review/
[2] https://www.bigwinboard.com/gates-of-olympus-1000-pragmatic-play-slot-review/
[3] https://www.bigwinboard.com/sweet-bonanza-1000-pragmatic-play-slot-review/
[4] https://www.bigwinboard.com/sugar-rush-1000-pragmatic-play-slot-review/
[5] https://www.bigwinboard.com/sugar-rush-pragmatic-play-slot-review/
[6] https://www.bigwinboard.com/starlight-princess-pragmatic-play-slot-review/
[7] https://www.bigwinboard.com/starlight-princess-1000-pragmatic-play-slot-review/
[8] https://www.bigwinboard.com/gates-of-olympus-super-scatter-pragmatic-play-slot-review/
[9] https://www.bigwinboard.com/sweet-bonanza-super-scatter-pragmatic-play-slot-review/
[10] https://www.bigwinboard.com/sugar-rush-super-scatter-pragmatic-play-slot-review/
[11] https://www.bigwinboard.com/sugar-rush-xmas-pragmatic-play-slot-review/
[12] https://www.bigwinboard.com/wisdom-of-athena-pragmatic-play-slot-review/
[13] https://www.bigwinboard.com/wisdom-of-athena-1000-pragmatic-play-slot-review/
[14] https://www.bigwinboard.com/candy-blitz-bombs-pragmatic-play-slot-review/
[15] https://www.bigwinboard.com/fruit-party-2-pragmatic-play-slot-review/
[16] https://www.bigwinboard.com/sword-of-ares-pragmatic-play-slot-review/
[17] https://www.bigwinboard.com/zeus-vs-hades-gods-of-war-pragmatic-play-slot-review/
[18] https://www.bigwinboard.com/power-of-thor-megaways-pragmatic-play-slot-review/
[19] https://www.bigwinboard.com/wild-west-gold-megaways-pragmatic-play-slot-review/
[20] https://www.bigwinboard.com/wild-bison-charge-pragmatic-play-slot-review/
[21] https://www.bigwinboard.com/big-bass-splash-pragmatic-play-slot-review/
[22] https://www.bigwinboard.com/bigger-bass-bonanza-pragmatic-play-slot-review/
[23] https://www.bigwinboard.com/big-bass-bonanza-1000-pragmatic-play-slot-review/
[24] https://www.bigwinboard.com/big-bass-bonanza-hold-spinner-pragmatic-play-slot-review/
[25] https://www.bigwinboard.com/piggy-bankers-pragmatic-play-slot-review/
[26] https://www.bigwinboard.com/mustang-trail-pragmatic-play-slot-review/
[27] https://www.bigwinboard.com/the-dog-house-multihold-pragmatic-play-slot-review/
[28] https://www.bigwinboard.com/fire-strike-2-pragmatic-play-slot-review/
[29] https://www.bigwinboard.com/gates-of-olympus-xmas-1000-pragmatic-play-slot-review/
[30] https://slotcatalog.com/en/slots/Sugar-Rush-1000
[31] https://slotcatalog.com/en/slots/sweet-bonanza-1000
[32] https://slotcatalog.com/en/slots/Gates-of-Olympus
[33] https://slotcatalog.com/en/slots/Gates-of-Olympus-1000
[34] https://slotcatalog.com/en/slots/Starlight-Princess-1000
[35] https://slotcatalog.com/en/slots/Gates-of-Olympus-Super-Scatter
[36] https://slotcatalog.com/en/slots/Big-Bass-Splash
[37] https://slottracker.com/pragmatic/gates-of-olympus/
[38] https://slottracker.com/pragmatic/sugar-rush/
[39] https://slottracker.com/pragmatic/sweet-bonanza/
[40] https://raw.githubusercontent.com/StakeEngine/web-sdk/main/packages/utils-slots/src/createReelForCascading.svelte.ts
[41] https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/scatter/src/game/constants.ts
[42] https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/cluster/src/game/constants.ts
[43] https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/lines/src/game/constants.ts
[44] https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/ways/src/game/constants.ts
[45] https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/cluster/src/components/TumbleBoard.svelte
[46] https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/cluster/src/game/winLevelMap.ts
[47] https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/scatter/src/game/sound.ts
[48] https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/scatter/src/game/stateGame.svelte.ts
[49] https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/cluster/src/game/config.ts
[50] https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/cluster/src/components/GlobalMultiplier.svelte and .../Win.svelte
[51] https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/scatter/src/game/bookEventHandlerMap.ts
[52] https://stakeengine.github.io/math-sdk/
[53] https://www.gamblingcommission.gov.uk/consultation-response/online-games-design-and-reverse-withdrawals/summary-of-responses-introducing-speed-of-play-limits
[54] https://www.pragmaticplay.com/en/games/gates-of-olympus-1000/
[55] https://www.slingo.com/blog/guides/understanding-tumble-mechanics-in-gates-of-olympus-1000/
[56] https://casinohipster.com/blog/pragmatic-play-the-ante-bet-bet-multiplier-variant-explained/
[57] https://allslotsites.com/pragmatic-play-hold-and-spin-slots/
[58] https://www.casino.com/software/pragmatic-play/
[59] https://chitech.us/pragmatics-turbo-spin-risky-or-just-fast/
[60] https://github.com/StakeEngine/web-sdk
