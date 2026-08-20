# Nolimit City — Mechanic & Math DNA Catalogue (2021–2026)

Scope: releases dated 2021-01-12 onward. Pre-2021 titles (Deadwood xNudge 2019, Monkey's Gold xPays 2019, Milky Ways 2019, Tombstone 2019, East Coast vs West Coast 2020) appear only where a mechanic originated there and is still shipping.

Confidence tags on every value: **[M]** measured (official spec sheet / regulator doc / provider PDF), **[O]** observed (review site with stated measured stats, frame-counted gameplay description), **[D]** derived (computed here from tagged inputs, arithmetic shown), **[E]** estimate (informed guess, not fact).

---

## 1. Provider math fingerprint — headline numbers

| Statistic | Nolimit City | Source basis |
|---|---|---|
| Base-game hit frequency, n=38 titles | mean **23.69 %**, median **23.42 %** | [D] from 38 official stat boxes [1] |
| Hit frequency range | **9.08 %** (Tombstone R.I.P) → **34.25 %** (San Quentin xWays) | [M] [1] |
| Dead-spin rate (median title) | **76.58 %** of spins return nothing | [D] 100 − 23.42 |
| Mean spins between any win (median title) | **4.27** | [D] 1 / 0.2342 |
| Bonus trigger, n=38 titles | mean **1 in 239.4**, median **1 in 232.5** | [D] from official stat boxes [1] |
| Bonus trigger range | 1 in **174** (Tombstone: No Mercy) → 1 in **355** (Outsourced) | [M] [1] |
| Headline RTP band | **96.00 – 96.17 %**, 38/38 titles | [M] [1] |
| Max win range | **5,000x** (Outsourced) → **500,000x** (Tombstone Slaughter) | [M] [1] |
| Max-win probability range | 1 in **98,000** (Brick Snake 2000) → 1 in **189,000,000** (Tombstone Slaughter) | [M] [1] |
| Bonus-buy price range across portfolio | **1.05x** (Boosted xBet, Brick Snake 2000, = +5 % stake) → **8,360x** (God Mode Deluxe, Brick Snake 2000) | [M] [1] |
| Buy-tier RTP uplift over base RTP | **+0.01 to +0.95 pts** as tier price rises. Medians across the 6 titles with published tier RTPs: cheapest tier **+0.28**, mid tier **+0.39**, top tier **+0.83** | [M] [6][8][11][13][15][22]; medians [D] |
| Operator-selectable RTP bands (2025–26 titles) | **5 bands**, medians of the three published 5-band ladders: **96.05 / 95.29 / 94.06 / 92.08 / 84.06** | [M] [9][10][16]; medians [D]; band structure corroborated [O] [28] |
| Render stack | HTML5 + JavaScript, WebGL 2D | [O] [26] |
| UK-licensed cycle floor | **2,500 ms** from game start until the next cycle may commence; release-and-re-press of the start button mandatory | [M] UKGC **RTS 14D**, in force 31-10-2021 [29] |
| Max legal UK spin rate | **1,440 spins/hour** (3,600 s ÷ 2.5 s) | [D] from RTS 14D |
| Turbo / quick-spin / slam-stop | **Prohibited** — "must not permit a customer to reduce the time until the result is presented" | [M] UKGC **RTS 14E** [29] |
| Celebration of a return ≤ stake | **Prohibited** in UK builds — sets the floor of the win-presentation ladder at **> 1.00x** | [M] UKGC **RTS 14F** [29] |
| Autoplay | **Prohibited** — the customer must commit to each game cycle individually | [M] UKGC **RTS 8A** [30] |
| Action Spins (animation-off batch mode) | **up to 6x faster**, all animation removed (outcomes + replay links only), launched **05-12-2023**; not UK-legal (breaches RTS 14E and 8A) | [M] [25] |

### 1.1 Drought mathematics — the actual felt difference

| Metric | Nolimit median (23.42 % hit) | Tombstone R.I.P (9.08 % hit) | Pragmatic Gates of Olympus (28.82 % hit) |
|---|---|---|---|
| P(zero wins in 10 spins) | **6.97 %** [D] | **38.61 %** [D] | **3.34 %** [D] |
| P(zero wins in 20 spins) | **0.48 %** [D] | **14.91 %** [D] | **0.11 %** [D] |
| P(zero wins in 50 spins) | 5.6e-6 [D] | **0.86 %** [D] | 3.5e-8 [D] |
| Expected longest dead run in a 500-spin session | **≈18 spins** [D] | **≈40 spins** [D] | **≈15 spins** [D] |
| P(no bonus in 500 spins) | **11.6 %** [D] | 7.6 % [D] (1 in 194) | **32.8 %** [D] (1 in 448) |

Derivations: P(no win in n) = (1−p)^n. Expected longest failure run ≈ ln(n·p) / ln(1/(1−p)). Gates of Olympus hit 28.82 % and free-spin trigger 1 in 448.12 from [23].

**The counter-intuitive finding: Nolimit bonuses trigger roughly 1.9x MORE often than Pragmatic's flagship** (1 in 232.5 vs 1 in 448). The Nolimit "feel" is not bonus scarcity. It is (a) a drier base game, (b) a bonus that usually dies small, and (c) a tail three to sixty times longer than Pragmatic's.

---

## 2. Mechanic catalogue

### 2.1 Master table

| Mechanic | ® / ™ | Debut | Effect on ways/lines | Multiplier growth shape | Where it puts RTP |
|---|---|---|---|---|---|
| **xWays®** | Registered TM [2] | Milky Ways 2019 | Replaces 1 position with a k-stack, k=2–5 → reel height h becomes h−1+k | none (structural) | Mid-tail: raises variance of the ways product |
| **xNudge®** | Registered TM [2] | Deadwood 2019 | none | **Linear**, +1 per nudge step; wilds' multipliers **ADD** | Mid/upper tail |
| **xSplit®** | ® | xWays Hoarder 2021 | Doubles symbol count on target reel(s) → ways ×2 per affected reel | ×2 on any multiplier it touches | Upper tail (compounds with xWays and xNudge) |
| **xBomb®** | ® | Fire in the Hole 2021 | none directly; enables cascades that re-roll ways | **Linear**, +1 global multiplier per detonation | Mid-tail; also manufactures hits from dead spins |
| **xPays®** | ® | Monkey's Gold 2019 | Replaces ways entirely with collect-and-multiply | win = collected count × symbol value | Mid-tail |
| **Enhancer Cells** | (unmarked) | San Quentin xWays 2021 | +1 position per opened cell → ways ×(h+1)/h on that reel | none directly | Base-game texture + trigger frequency |
| **Infectious xWays®** | ® | East Coast vs West Coast 2020 | Propagates a reveal to every matching symbol on the grid → ways explode combinatorially | none | Upper tail (heavy) |
| **xRIP®** | ® | Tombstone R.I.P 2022 | none | none | **Removes** all sub-1x wins; recycles that RTP into the tail |
| **xCluster®** | ® | The Border 2022 | cluster pays replace ways | +1 per additional unique cluster in a cascade | Mid-tail |
| **xSize®** | ® | Misery Mining 2022 | Expands the active block inside a 7×7 → 27 ways up to 823,543 ways | none | Upper tail |
| **xHole™** | ™ | Mental 2 / FITH3 / Kenneth Must Die | Redistributes symbols; re-scatters with split symbols size 1–3 | x2 / x4 / x8 carried symbols (Mental 2) | Upper tail |
| **xGOD®** | ® | 2023–24 wave | none | Instant max-win award | **The cap event itself** |
| **xZone** | (unmarked) | Gluttony 2023 | none | +1 to every symbol in the 8-neighbourhood | Mid-tail |
| **xTra™** | ™ | 2024–26 wave | none | preserves state | Retention / in-feature monetisation |
| **xBet® / xBet™ / Nolimit Booster** | ® / ™ | Tombstone 2019 | none | none | Shifts RTP into the feature by buying trigger probability |
| **xLoot™** | ™ | Tanked 2024 | pickup-based, replaces ways | multiplier pickups | Mid-tail |
| **xBizarre** | (unmarked) | Serial 2022 | none | 50/50 gamble, +18,700x per success, 3 attempts | **Pure tail** |
| **xMental™** | ™ | Mental 2 2025 | grid transform | — | Upper tail |

### 2.2 xWays® — per-title parameter table

xWays is a mystery position. On reveal it becomes k copies of one randomly chosen regular symbol (never a scatter). k varies **by title**, and that k-range is the single biggest lever on the ways distribution.

| Title | Reveal count k | Reels it can land on | Ways: base → max | Notes |
|---|---|---|---|---|
| Das xBoot | **2–3** [M] [22] | reels 2 and 5 only [M] [22] | (6×4 grid) | Multiple xWays on a spin reveal the **same** symbol [M] [22] |
| Infectious 5 xWays | **2–3** [M] [1] | all | 1,024 → **110,592** [M] [1] | Infects on wild co-landing |
| xWays Hoarder xSplit | **2–4** [M] [11] | middle three reels only [M] [11] | 243 → **95,760** [O] [11] / **259,920** [O] [1] | Sources disagree; see GAPS |
| Punk Toilet | up to **6** [M] [1] | — | — | Highest single-position stack in the catalogue |
| Brick Snake 2000 | **2–5**, or the 8,110 max-win symbol [M] [1] | — | 3,125 ways | xWays doubles as the xGOD carrier |
| Highway to Hell | **2–4** [M] [1][10] | all | (6×4) | Can also reveal a wild |
| Outsourced | **2–4** [M] [1] | — | 256 base ways | |
| San Quentin Manhunt | **2–4** [M] [1] | Enhancer cells | 1-3-5-5-3-1 → 7-7-7-7-7-7 [M] [1] | |
| Catfish Hunters | **2–4**, or a single wild/fish [M] [1] | — | 243 ways | |
| Duck Hunters | **no stack** — grants **+2 / +4 / +8** position multiplier instead [M] [1][19] | — | scatter-pays, 8+ symbols | xWays repurposed as a multiplier source |
| Gluttony | **2–4** [M] [1] | — | 3,125 ways | |
| The Crypt 2 | mystery stack [M] [21] | — | 4,096 → **531,441** [M] [21] | |
| Fire in the Hole (all three) | — (uses xBomb/xSplit instead) | — | 64 → **46,656** [M] [1] | 6 reels, 3 rows opening to 6 |

**Ways arithmetic** [D]: ways = Π(positions per reel). On a 5×3 / 243-ways layout, one xWays revealing k=4 turns that reel from 3 → 3−1+4 = 6 positions, so ways = 6·3·3·3·3 = 486 (×2.0). Two xWays with k=4 on the same reel: 3−2+8 = 9 → 729 (×3.0). One k=4 xWays on each of three reels: 6·6·6·3·3 = 1,944 (×8.0). Fully exploited with xSplit doubling behind it, an xWays k=4 becomes 8 → 3−1+8 = 10 positions per reel [M] [4].

### 2.3 xNudge® — per-title parameter table

Rule: a stacked wild landing partially in view nudges up or down until it is **fully** in view. The multiplier attached to that wild increases by **+1 per nudge step**, starting from its base value. Trademark-registered; licensable to third parties under a multi-year agreement [M] [2].

| Title | Wild height | Base multiplier | Increment | Cap | Stacking rule |
|---|---|---|---|---|---|
| Das xBoot | reels 3–4 (reel 4 only in Silent Hunter Spins) [M] [22] | x1 | +1/step [M] | none stated | **All multipliers stack (add)** [M] [22] |
| Tombstone R.I.P | 2–3 high [M] [8] | x1 | +1/step | none stated | additive |
| Tombstone Slaughter | stacked [M] [1] | **x1–x5**, set by El Gordo meter level 1–5 [M] [1] | +1/step | none stated | additive |
| Tanked | stacked [M] [20] | **minimum x2** [M] [20] | +1/step | none stated | xSplit **doubles** it [M] [20] |
| The Crypt 2 | stacked, nudges downward [M] [1][21] | x1 | +1/step | none stated | **additive across wilds** [M] [21] |
| Home of the Brave | **4-high Wild Tower**, nudges down [M] [1] | x1 | +1/step | none stated | additive |
| Blood Diamond | up to 4 high [M] [1] | x1 | +1/step | none stated | xNudge Desire adds **1–5** wilds at once [M] [1] |
| Highway to Hell | stacked [M] [10] | x1 | +1/step | none stated | **Adopts existing multipliers from symbols it nudges over** [M] [10] |
| San Quentin xWays (Jumping Wilds) | 1×1 hopping wild [M] [13] | x1 | **doubles** on Razor Split reels [M] [13] | **x512** [M] [1][13] | multiplicative variant |
| San Quentin 2: Death Row | Jumping Wild, max 5 [M] [1] | wilds 4 and 5 start at **x2** [M] [1] | doubles on Razor Split reel [M] [1] | — | persists through the feature |
| San Quentin Manhunt (Multiplier Blocks) | block-based | x1 | doubles per win involvement [M] [1] | **x128 base / x512 Manhunt Spins** [M] [1] | does not reset between spins [M] [1] |
| Kenneth Must Die / Outsourced / Serial / Mental / Mental 2 | varies | x1 | +1/step [M] [1] | none stated | additive |

**The critical math distinction**: classic xNudge multipliers **add** across wilds and then multiply the win — growth is **linear in wild count**. The 2021+ San Quentin line and the 2025–26 position-multiplier titles (Duck Hunters, Catfish Hunters) instead **double** — growth is **2^n, capped**. Doubling ladders are where the modern fat tails come from:

| Doubling ladder | Start | Step | Cap | Steps to cap | Source |
|---|---|---|---|---|---|
| Duck Hunters position multipliers | x2 | ×2 per consecutive hit | **x8,192** | 12 | [M] [1] |
| Catfish Hunters global multiplier | x1 | ×2 per catch | **x1,024** | 10 | [M] [1] |
| San Quentin xWays Jumping Wilds | x1 | ×2 | **x512** | 9 | [M] [1] |
| San Quentin Manhunt Multiplier Blocks | x1 | ×2 | **x128** base / **x512** Manhunt | 7 / 9 | [M] [1] |
| Sugar Rush 1000 (Pragmatic, for contrast) | x2 | ×2 | **x1,024** | 9 | [M] [23] |

### 2.4 xSplit®

Rule varies by title in **direction** and **target**:

| Title | Split target | Result | Self-conversion | Exclusions |
|---|---|---|---|---|
| xWays Hoarder xSplit | all symbols **to the left** of it [M] [11] | each splits into 2 | becomes Wild [M] [3] | — |
| Punk Toilet | all symbols to the left [M] [3] | ×2 | becomes Wild | — |
| Highway to Hell | all symbols **on its own reel** [M] [10] | symbol size ×2 | becomes Wild [M] [10] | cannot split scatters [M] [1] |
| Fire in the Hole 3 | all symbols on its reel [M] [9] | ×2 | — | cannot split scatters, xSplits or xHoles [M] [9] |
| San Quentin 2 (Razor Split) | all symbols on its reel [M] [14] | ×2; **two Razor Splits on the same reel double twice (×4)** [M] [14] | — | scatters become wilds when split [M] [14] |
| Tanked | multiplier values [M] [20] | **doubles the multiplier** | — | — |
| San Quentin Manhunt | doubles multipliers on its reel [M] [12] | | becomes a Prisoner symbol [M] [12] | — |

Compounding: xWays k=4 behind an xSplit → 8 symbols in one reel position [M] [4]. xSplit landing on an xNudge reel doubles the accumulated nudge multiplier [M] [20].

### 2.5 xBomb®

Rule: a Wild that detonates. It removes adjacent symbols and adds **+1 to the global win multiplier for the next collapse** [M] [1][6].

| Title | Blast kernel | Multiplier | Fires on a dead spin? | Extra behaviour |
|---|---|---|---|---|
| Fire in the Hole xBomb / 2 / 3 | 3×3 including itself, up to **9 cells** [M] [3] | +1 per detonation, starts at x1 [M] [3] | **Yes** — detonates when no win lands and Wild Mining is not triggered [M] [6] | Each collapse also opens a row: 3 rows → 6 rows, 64 → 46,656 ways [M] [6] |
| Dead Canary | **cross pattern** [M] [1] | +1 [M] [1] | yes | Wild Mining: 3–5 matching symbols on a diagonal with no win awards **1–3** wild bombs [M] [1] |
| Das xBoot | adjacent [M] [22] | +1 global; **carries into free spins if the spin triggers them** [M] [22] | yes | converts to wild after exploding [M] [22] |
| Misery Mining | adjacent [M] [1] | +1 [M] [1] | yes | also drives xSize grid expansion, **27 → 823,543 ways** [M] [1][15] |
| Home of the Brave | adjacent [M] [1] | +1 | yes | |
| Disorder | removes **non-winning** regular symbols [M] [18] | +1 [M] [18] | yes | |
| Tanked | adjacent [M] [1] | +1 | yes | also expands the grid 6×6 → **9×9** in 4 steps [M] [20] |
| Duck Hunters (Bomb Feature) | **3×3** [M] [1] | — | yes | **doubles symbol size** instead of adding multiplier [M] [1] |

The "fires on a dead spin" property is the single most important thing about xBomb for feel: it converts a portion of would-be dead spins into a second draw. Fire in the Hole's 25.98 % hit rate is materially higher than its 6-reel siblings partly because of this [D].

### 2.6 Enhancer cells

Locked positions **above and/or below** the visible reel band. They open on a defined trigger and reveal a symbol that then plays as a normal grid position.

| Title | Cell placement | Unlock trigger | Contents | Extra reward |
|---|---|---|---|---|
| San Quentin xWays (origin, Jan 2021) | top + bottom of reels [M] [13] | random [M] [13] | high-pay, Wild, Razor Split, or xWays [M] [13] | each opened cell awards **1–3 free spins** [M] [13] |
| San Quentin 2: Death Row | top + bottom rows [M] [14] | landing **1–2 scatters**, or Jumping Wild interaction [M] [14] | high-pay, Wild, Razor Split, xWays [M] [14] | — |
| Highway to Hell | **4 cells beneath the middle four reels** [M] [10] | unlock **sequentially left-to-right, one per winning combination/cascade** [M] [10] | random symbol; **persists until removed** [M] [1] | — |
| Disorder | — | activate at **4, 7 and 9 Fire Frames** [M] [18] | — | — |
| San Quentin Manhunt | top + bottom [M] [12] | — | Cake Buster (→Wild), xWays (2–4), xSplit, Yard Dealer, Cell Search [M] [12] | — |
| Serial | — | respin system [M] [1] | — | — |
| Punk Rocker 2 (Train Enhancers) | — | — | — | — |

**Ways contribution** [D]: opening one cell on a 4-high reel takes it to 5 → that reel's ways factor is ×1.25. Opening top and bottom → 6/4 = ×1.50. On Highway to Hell (4 enhancer reels, one cell each, 4-row grid), fully opened = (5/4)^4 = **×2.44 ways**. On San Quentin 2 (5 reels × 4 rows, top+bottom cells on all 5) = (6/4)^5 = **×7.59 ways**.

### 2.7 xRIP® — the hit-rate destroyer

Rule: if a winning combination in base game or bonus is worth **less than the base stake**, xRIP triggers and **no payout is made** [M] [8].

| Title | xRIP present | Hit frequency | Max win | Max-win probability |
|---|---|---|---|---|
| Tombstone R.I.P (2022) | **yes** [M] [8] | **9.08 %** [M] [1] | 300,000x [M] [1] | 1 in 130m [M] [1] |
| Tombstone Slaughter: El Gordo's Revenge (2025) | **yes** [M] [1] | **9.39 %** [M] [1] | 500,000x [M] [1] | 1 in 189m [M] [1] |
| The Border (2022) | yes, plus **Boosted xRIP** [M] [1] | 29.58 % [M] [1] | 44,288x [M] [1] | 1 in 44m [M] [1] |
| Tombstone: No Mercy (2024) — same family, **no xRIP** | no [M] [1] | **20.32 %** [M] [1] | 16,480x [M] [1] | 1 in 9m [M] [1] |

**[D] xRIP roughly halves the hit rate within its own family**: 9.08 % / 9.39 % with it vs 20.32 % without it — a **2.19x reduction**. In the same comparison the max win grows **18.2x** (16,480x → 300,000x) and **30.3x** (→ 500,000x). This is the single cleanest natural experiment in the catalogue for "trade hit rate for tail." Note The Border shows xRIP can be tuned to be nearly free of hit-rate cost when the underlying win distribution has few sub-1x hits (cluster pays with a high minimum cluster size).

### 2.8 xPays® — legacy mechanic, still in the portfolio

Origin Monkey's Gold xPays (2019 — outside modern scope), still used in East Coast vs West Coast. Rule [M] [3][5]: 3+ matching symbols connecting across reels 1→3 on any row triggers. Winning symbols are **collected to the bottom of the grid**, non-winning symbols are removed and replaced. The process repeats while new matches land. Final win = **collected symbol count × that symbol's value** — i.e. an unbounded linear collect, not a ways product. Documented here for completeness; **no 2021+ Nolimit release uses it as the primary win engine.**

### 2.9 Newer mechanics (2023–2026)

| Mechanic | Titles | Exact rule | Numbers |
|---|---|---|---|
| **xGOD®** | FITH3, Home of the Brave, Outsourced, Brick Snake 2000, Kill Em All, Supersized, Mental 2, Kenneth Must Die | Instant max-win award symbol; can strike in base or bonus [M] [1] | Brick Snake 2000 xWays can reveal the **8,110** max-win symbol directly [M] [1] |
| **xHole™** | FITH3, Mental 2, Kenneth Must Die | Draws in paying symbols and re-scatters them randomly, attaching split symbols of size **1–3** [M] [9] | Mental 2 xHole carries **x2 / x4 / x8** [M] [16] |
| **xCluster®** | The Border | Two or more **unique** symbol clusters in the same cascade → **+1x** win multiplier per additional unique cluster [M] [5] | — |
| **xSize®** | Misery Mining | Expands the active playable block inside a fixed 7×7 frame | **3×3 / 27 ways → 7×7 / 823,543 ways** [M] [1][15] |
| **xZone (Sauce)** | Gluttony | +1 multiplier to every regular symbol and Wild adjacent **vertically, horizontally and diagonally** (8-neighbourhood) [M] [1] | — |
| **xTra™ / Extra Spin** | Disorder, Duck Hunters, Catfish Hunters, Seamen, Outsourced, Supersized, Kill Em All, Highway to Hell, Serial | Buy one more spin at the end of a feature, **retaining all multipliers, sticky frames and state**. Offered **only when the extra-spin price ≤ the previous spin's win** [M] [1][18] | Price is dynamic per state; not published |
| **xBizarre** | Serial | Post-feature 50/50 gamble for a flat **+18,700x**, repeatable up to **3** times [M] [1] | 18,700 × 4 = **74,800x** max win [D]. P(full ladder) = 0.5³ = **12.5 %** [D] |
| **xLoot™** | Tanked | Character moves across the grid collecting same-colour symbols and multiplier pickups [M] [1] | — |
| **Fire Frames** | Mental, Mental 2, Disorder, Seamen | Frames randomly split symbols; Disorder splits **up to 16x** and upgrades scatters to super scatters [M] [18] | Seamen frames add **+1 or +2** multiplier [M] [1] |
| **Killcount Multiplier** | Tombstone Slaughter | Awards **+1, 2, 3, 5, 8, 13, 21, 34, 55 or 89** to future meter levels — a Fibonacci ladder [M] [1] | — |
| **Paranoia Multiplier** | Disorder | Adds **x1 to x999** to the win multiplier [M] [18] | — |
| **Dead Patient** | Mental, Mental 2 | Random multiplier **x5 to x9,999** [M] [1][16] | — |
| **Tarot Multipliers** | True Kult | **x5 to x99**, reel 6 only [M] [1] | — |
| **Boothill Multiplier** | Tombstone Slaughter | Character multipliers **x5 to x999** [M] [1] | — |
| **Eye Collector** | The Crypt 2 | **+1x** total win multiplier per **5 eyes** collected; Spider generates **4–12** eyes [M] [21] | — |
| **Demon Symbol** | Highway to Hell | Removes random symbols (excluding enlarged >size 1), then becomes a regular paying symbol with a multiplier **equal to the removal count** [M] [1] | — |
| **Germinator** | Supersized | Removes the lowest-paying symbol from the pool each spin and awards an extra spin [M] [1] | Big Win: WIN + 1–5 BIG = **15x–500x**; 6 BIG = max win [M] [1] |
| **Avasplit** | Highway to Hell | After winning symbols explode, randomly selected survivors **increase size by +1** [M] [10] | — |

---

## 3. Per-game data — 2021 to 2026

RTP column: headline first, then every operator-selectable band found. HF = base-game hit frequency. Bonus = free-spins trigger as 1-in-N. MWP = max-win probability. Volatility as printed by Nolimit ("High" / "Extreme" / "Insane"), with bigwinboard's /10 rating in brackets where sourced.

| # | Title | Released | Grid / ways | Mechanics | RTP + variants | Max win | HF | Bonus 1-in-N | MWP | Volatility |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **San Quentin xWays** | 12-01-2021 | 5×3, ways ≫1e9 claimed | xWays, Enhancer Cells, Jumping Wilds, Razor Split, Split Wilds | 96.03 / 94.11 [M] [13] | 150,000x | 34.25 % | 230 | n/a | Extreme (10/10) |
| 2 | **Fire in the Hole xBomb** | 02-03-2021 | 6 reels, 3→6 rows, 64→46,656 | xBomb, Collapsing Mine, Wild Mining, xSplit | 96.06 / 94.11 / 90.02 [M] [6] | 60,000x | 25.98 % | 200 | 1 in 2.4m | Extreme (10/10) |
| 3 | **Infectious 5 xWays** | 01-06-2021 | 5×4, 1,024→110,592 | Infectious xWays | 96.02 [M] | 55,555x | 31.34 % | 220 | 1 in 28m | Extreme |
| 4 | **xWays Hoarder xSplit** | 06-07-2021 | 5×3, 243→95,760 / 259,920 | xWays, xSplit, Sticky xWays, Super Scatters | 96.14 / 94.10 [M] [11] | 11,030x | 21.54 % | 307 | 1 in 14m | Extreme (10/10) |
| 5 | **Mental** | 31-08-2021 | 3-2-3-2-3, 108 ways | xWays, xNudge, xSplit, Fire Frames, Mental Transform | 96.08 / 94.20 [M] [17] | 66,666x | 34.19 % | 216 | 1 in 18m | Extreme (10/10) |
| 6 | **Das xBoot** | 14-09-2021 | 6×4 (2-3-4-4-3-2 variant) | xWays, xNudge, xBomb | 96.03 / 94.02 [M] [22] | 55,200x | 22.17 % | 211 | 1 in 64m | Extreme (10/10) |
| 7 | **Tombstone R.I.P** | 11-01-2022 | 2-3-3-3-1, 108 ways | xNudge, xSplit, **xRIP**, xBet (Enhanced Bet) | 96.08 [M] [8] | 300,000x | **9.08 %** | 194 (96 w/ Enhanced Bet) | 1 in 130m | **Insane (10/10)** |
| 8 | **Punk Toilet** | 08-02-2022 | 3-3-3-3-1 | xWays (up to 6), xSplit, Urinals, Glory Door | 96.09 [M] | 33,333x | 26.31 % | 207 | 1 in 4m | Extreme |
| 9 | **Misery Mining** | 15-03-2022 | 7×7 frame, 3×3 block, 27→823,543 | xBomb, **xSize**, Collapsing Mine | 96.09 / 94.05 [M] [15] | 70,000x | 28.57 % | 220 | 1 in 60m | Extreme |
| 10 | **Karen Maneater** | 10-05-2022 | 2-3-3-3-3-3, 486 ways | xWays, Infectious xWays, Infectious Wild, xBet | 96.00 [M] | 11,757x | 24.58 % | 204 | 1 in 330k | **Insane** |
| 11 | **The Border** | 13-09-2022 | 6×6 cluster | xCluster, xBomb, xNudge Cluster Wild, xSplit, xWays, **xRIP + Boosted xRIP** | 96.17 [M] | 44,288x | 29.58 % | 260 | 1 in 44m | Extreme |
| 12 | **Serial** | 08-11-2022 | 3-3-3-3-3 → 3-5-5-5-3 | xWays, xNudge, xSplit, Infectious xWays, Enhancer Cells, **xBizarre** | 96.07 [M] | 74,800x | 27.59 % | 243 | — | Extreme |
| 13 | **Dead Canary** | 20-12-2022 | 3-4-3-4-3-4 → 4-3-4-3-4-3-4 | xBomb (cross), Wild Mining, xBet | 96.02 [M] | 65,000x | 26.20 % | 197 | 1 in 7m | Extreme |
| 14 | **Gluttony** | 06-06-2023 | 5×5, 3,125 ways | **xZone**, xWays, Wild Pot, avalanches | 96.09 [M] | 32,000x | 25.27 % | 309 | 1 in 52m | Extreme |
| 15 | **True Kult** | 08-08-2023 | 5×3, 243→729 ways | Tarot Multipliers x5–x99, True Believer Wilds, xBet | 96.06 [M] | 23,237x | 26.93 % | 219 | 1 in 8m | Extreme |
| 16 | **Fire in the Hole 2** | 22-02-2024 | 6×3→6×6, 46,656 ways | xBomb, xSplit, Collapsing Mine, Wild Mining, Buried Features | 96.07 [M] | 65,000x | 25.09 % | 211 | 1 in 17m | Extreme |
| 17 | **Brick Snake 2000** | 21-03-2024 | 5×5, 3,125 ways | xWays (2–5), **xGOD**, Moving Wild Snek, Collector 2000 | 96.03 [M] | 8,110x | 20.28 % | 200 | **1 in 98k** | Extreme |
| 18 | **Tombstone: No Mercy** | 16-04-2024 | 2-3-3-3-2, 108 ways | xNudge, xBet, Action Spins | 96.05 [M] | 16,480x | 20.32 % | **174** | 1 in 9m | Extreme |
| 19 | **Kenneth Must Die** | 07-05-2024 | 2-4-4-4-2, 480 ways | xNudge, xWays, **xHole**, Big Balls Multiplier | 96.04 [M] | 69,000x (player-selectable cap 10,000x or 69,000x) | 21.06 % | 234 | 1 in 40.4m | Extreme |
| 20 | **Punk Rocker 2** | 09-07-2024 | 6×3, 46,656 ways | xWays, xBet, Molotov/Pipe Bomb/Jumping Wilds, Train Enhancers | 96.06 [M] | 30,144x | 20.82 % | 255 | 1 in 7m | Extreme |
| 21 | **Outsourced** | 06-08-2024 | 4×4, 256 ways | xWays, xNudge, **xGOD**, xTra, Print Spins | 96.08 [M] | **5,000x** | 22.38 % | **355** | 1 in 185k | Extreme |
| 22 | **San Quentin 2: Death Row** | 24-09-2024 | 4-4-4-4-4, 1,024 ways | Enhancer Cells, Razor Split, xWays, Split Wild, Jumping Wilds | 96.13 / 94.03 / 92.11 / 87.13 [M] [14] | **200,000x** | 26.90 % | 299 | **1 in 1.5m** | **Insane (12/10)** |
| 23 | **Tanked** | 03-12-2024 | 6×6 → 9×9 | **xLoot**, xBomb, xNudge, xSplit, Tank Boosters | 96.04 / 94.06 / 92.04 / 84.05 [M] [20] | 25,000x | 20.17 % | 249 | 1 in 30m | Extreme (10/10) |
| 24 | **Tombstone Slaughter: El Gordo's Revenge** | 28-01-2025 | 2-3-3-3-3-2, 324 ways | xNudge (base x1–x5), xSplit, **xRIP**, Killcount Fibonacci | 96.00 [M] | **500,000x** | **9.39 %** | 258 | **1 in 189m** | **Insane** |
| 25 | **Duck Hunters** | 11-02-2025 | 5-5-5-5-5-5 scatter pays (8+) | xWays (+2/+4/+8), Infectious xWays, Bomb, doubling position mults to **x8,192** | 96.05 [M] | 30,000x | **17.07 %** | 203 | 1 in 22m | Extreme (High per [19]) |
| 26 | **Home of the Brave** | 11-03-2025 | 4-4-4-4-4 | xBomb, xNudge (4-high tower), xSplit, **xGOD**, Conveyor Belt | 96.00 [M] | 61,446x | 23.46 % | 246 | 1 in 13.8m | **Insane** |
| 27 | **Mental II** | 25-03-2025 | 3-2-3-2-3, 108+ ways | xWays, xSplit, xNudge, **xGOD**, **xMental**, **xHole** | 96.06 / 95.23 / 94.04 / 92.02 / 84.01 [M] [16] | **99,999x** | 31.41 % | 249 (269 per [16]) | 1 in 16m | **Insane (12/10)** |
| 28 | **Blood Diamond** | 08-04-2025 | 4-4-4-4-4, 1,024 ways | Chained Reels, xNudge, xNudge Desire (1–5 wilds) | 96.14 [M] | 14,780x | 20.98 % | 278 | 1 in 1.2m | Extreme |
| 29 | **Highway to Hell** | 22-04-2025 | 6×4 | **Enhancer Cells**, xNudge, xSplit, xWays, Demon, Avasplit | 96.03 / 95.29 / 94.06 / 92.10 / 84.06 [M] [10] | 20,066x | 27.74 % | **198** | 1 in 10.3m | High (10/10) |
| 30 | **Kill Em All** | 20-05-2025 | **3 reels × 1 row** | Hack & Slash respins, Chest, **xGOD**, xTra | 96.06 [M] | 11,916x | **16.74 %** | 273 | 1 in 350k | High |
| 31 | **Fire in the Hole 3** | 03-06-2025 | 6×6, 46,656 ways | **xGOD**, **xHole**, xSplit, xBomb, Collapsing Mine | 96.05 / 95.33 / 94.08 / 92.08 / 84.07 [M] [9] | 70,000x | 22.18 % | 231 | 1 in 14.3m | Extreme |
| 32 | **Seamen** | 05-08-2025 | 3-5-5-3, 225 ways | xWays, Fire Frames (+1/+2), 3 bomb types, Molotov Fire, xTra | 96.04 [M] | 20,000x | 20.20 % | 263 | 1 in 41m | High |
| 33 | **Breakout** | 14-10-2025 | 5×4, **20 fixed lines** | Syndicate Multiplier x2–x100, Chain Reaction Respins | 96.07 [M] | 20,000x | 23.38 % | 250 | 1 in 46m | High |
| 34 | **Disorder** | 04-11-2025 | 4-3-4-3-4-3, 1,728 ways | Fire Frames, **Enhancer Cells**, Infectious xWays, xBomb, **xTra** | 96.11 / 94.12 / 92.12 [M] [18] | 23,500x | 25.95 % | 270 | 1 in 2.7m | High (8/10) |
| 35 | **Supersized** | 10-02-2026 | 5-5-5 → 10 reels, 259 Connected Ways | Clone, Press, Germinator, **xGOD**, xTra | 96.07 [M] | 12,345x | **19.66 %** | 217 | 1 in 520k | Extreme (10/10) |
| 36 | **The Crypt 2** | 03-03-2026 | 6 reels × 7 rows (top 3 locked), 4,096→531,441 | xWays, xNudge, Forsaken Fingers, Eye Collector, cascades | 96.10 [M] [21] | 31,248x | 20.26 % | 265 | 1 in 22.8m | High (10/10) |
| 37 | **Catfish Hunters** | 17-03-2026 | 5×3, 243 ways | xWays, Imposter Wild, Electrical Frames, doubling mult to **x1,024**, xTra | 96.03 [M] | 20,000x | 30.41 % | 200 | 1 in 6.6m | Extreme |
| 38 | **San Quentin Manhunt** | 21-04-2026 | 1-3-5-5-3-1 → 7-7-7-7-7-7, scatter pays 7+ | **Enhancer Cells**, Multiplier Blocks (x128/x512), xWays, xSplit | 96.15 / 94.13 / 92.07 [M] [12] | 46,532x | 20.92 % | 281 | 1 in 15.9m | High (10/10) |

### 3.1 Tail-loading index

**Cap-event RTP loading** = max win ÷ max-win probability. This is how many RTP **percentage points** the single largest possible outcome contributes.

| Title | Max win | MWP | Cap loading (pts of RTP) | Share of the 96 % RTP |
|---|---|---|---|---|
| **San Quentin 2: Death Row** | 200,000x | 1 in 1.5m | **13.33** [D] | **13.9 %** |
| **Brick Snake 2000** | 8,110x | 1 in 98k | **8.28** [D] | 8.6 % |
| Karen Maneater | 11,757x | 1 in 330k | 3.56 [D] | 3.7 % |
| Kill Em All | 11,916x | 1 in 350k | 3.40 [D] | 3.5 % |
| Outsourced | 5,000x | 1 in 185k | 2.70 [D] | 2.8 % |
| Fire in the Hole xBomb | 60,000x | 1 in 2.4m | 2.50 [D] | 2.6 % |
| Supersized | 12,345x | 1 in 520k | 2.37 [D] | 2.5 % |
| Blood Diamond | 14,780x | 1 in 1.2m | 1.23 [D] | 1.3 % |
| Dead Canary | 65,000x | 1 in 7m | 0.93 [D] | 1.0 % |
| Disorder | 23,500x | 1 in 2.7m | 0.87 [D] | 0.9 % |
| Punk Toilet | 33,333x | 1 in 4m | 0.83 [D] | 0.9 % |
| **Pragmatic Gates of Olympus** | 5,000x | 1 in 718,391 | **0.70** [D] | 0.72 % |
| Mental II | 99,999x | 1 in 16m | 0.63 [D] | 0.65 % |
| Fire in the Hole 3 | 70,000x | 1 in 14.3m | 0.49 [D] | 0.51 % |
| Home of the Brave | 61,446x | 1 in 13.8m | 0.45 [D] | 0.46 % |
| Punk Rocker 2 | 30,144x | 1 in 7m | 0.43 [D] | 0.45 % |
| Fire in the Hole 2 | 65,000x | 1 in 17m | 0.38 [D] | 0.40 % |
| Mental | 66,666x | 1 in 18m | 0.37 [D] | 0.39 % |
| Catfish Hunters | 20,000x | 1 in 6.6m | 0.30 [D] | 0.32 % |
| True Kult | 23,237x | 1 in 8m | 0.29 [D] | 0.30 % |
| San Quentin Manhunt | 46,532x | 1 in 15.9m | 0.29 [D] | 0.30 % |
| **Tombstone Slaughter** | 500,000x | 1 in 189m | 0.26 [D] | 0.28 % |
| **Tombstone R.I.P** | 300,000x | 1 in 130m | 0.23 [D] | 0.24 % |
| Infectious 5 xWays | 55,555x | 1 in 28m | 0.20 [D] | 0.21 % |
| **Pragmatic Sugar Rush 1000** | 25,000x | 1 in 12.8m | **0.195** [D] | 0.20 % |
| Highway to Hell | 20,066x | 1 in 10.3m | 0.195 [D] | 0.20 % |
| Kenneth Must Die | 69,000x | 1 in 40.4m | 0.17 [D] | 0.18 % |
| The Crypt 2 | 31,248x | 1 in 22.8m | 0.137 [D] | 0.14 % |
| Duck Hunters | 30,000x | 1 in 22m | 0.136 [D] | 0.14 % |
| Misery Mining | 70,000x | 1 in 60m | 0.117 [D] | 0.12 % |
| The Border | 44,288x | 1 in 44m | 0.101 [D] | 0.11 % |
| Das xBoot | 55,200x | 1 in 64m | 0.086 [D] | 0.09 % |
| Tanked | 25,000x | 1 in 30m | 0.083 [D] | 0.09 % |
| xWays Hoarder xSplit | 11,030x | 1 in 14m | 0.079 [D] | 0.08 % |
| Gluttony | 32,000x | 1 in 52m | 0.062 [D] | 0.06 % |
| Seamen | 20,000x | 1 in 41m | 0.049 [D] | 0.05 % |
| Breakout | 20,000x | 1 in 46m | 0.043 [D] | 0.04 % |

**Two distinct Nolimit tail strategies exist and they should not be confused:**

- **Lottery-cap games** (San Quentin 2, Brick Snake 2000, Karen Maneater, Kill Em All, Outsourced): a *reachable* cap that eats 3–13 RTP points. Cap is 1 in 98k to 1 in 1.5m. The cap is a real, marketable outcome that streamers actually hit.
- **Mythic-cap games** (Tombstone R.I.P, Tombstone Slaughter, Das xBoot, Gluttony, Breakout): a cap contributing under 0.3 RTP points at 1 in 30m–189m. The cap is a headline number, not a payout channel. The felt volatility comes from the **1,000x–20,000x band**, not the cap.

For an owner who "wants a fatter tail," the lottery-cap pattern is the buildable one: it is a deliberate RTP reservation, and it is the reason San Quentin 2: Death Row and Brick Snake 2000 feel unlike anything Pragmatic ships.

---

## 4. Bonus buy ladder philosophy

### 4.1 The three-layer ladder

Nolimit does not ship "a bonus buy". It ships a **price-ordered ladder with three structurally different layers**, and layers 1 and 2 can be combined — that is the "buy into the buy".

| Layer | Name in UI | Price band | What you get | Base game skipped? |
|---|---|---|---|---|
| **L1** | **xBet® / xBet™ / Nolimit Booster** | **1.2x – 199x** | The *next base spin* is modified: guaranteed scatter, guaranteed modifier, or a pre-set multiplier state | **No** |
| **L2** | **Nolimit Bonus / Bonus Buy** | **60x – 3,000x** | Direct entry to a named free-spins tier | Yes |
| **L2b** | **Lucky Draw / Lucky Dip** | **162x – 580x** | Randomised L2 entry with a **published distribution** | Yes |
| **L3** | **God Mode / Deluxe / Nightmare** | **800x – 8,360x** | Guaranteed shot at the cap via the xGOD carrier symbol | Yes |
| **L4** | **xTra™ / Extra Spin** | dynamic, gated | One more spin **inside** the running feature, all state retained. Offered only when price ≤ previous spin's win | n/a — you are already in it |

### 4.2 Full ladders, by game

| Game | L1 Boosters (xBet) | L2 Bonus Buys | L2b Lucky Draw | L3 God Mode |
|---|---|---|---|---|
| **Fire in the Hole 3** | 2x (bonus on reel 2), 5x (≥3 bonus in ice), 5x (all 6 rows open) [M] [1] | 60x / 200x / 500x (3/4/5 scatter), 4,000x (6 scatter) [M] [9]; 700x Evil Dwarf Forever [M] [1] | **240x**, and a second **2,350x** combined draw [M] [9] | **7,000x** Golden Nugget; 4,000x Guaranteed Dwarf [M] [1] |
| **Mental II** | 1.4x (xBet), 6x (Fire Frames all positions), **99x (xHole guaranteed)**, **3,200x (xMental guaranteed)** [M] [1][16] | 100x Bloodletting (8–14 spins), 250x Surgery (9–17), **1,800x** ExperiMENTAL (10–20) [M] [16] | **330x** [M] [16] | **6,666x** [M] [1] |
| **Highway to Hell** | 2.4x (leftmost scatter), 15x (Bonus Hunt) [M] [1][10] | 60x FS; 100x / 180x / 350x for 1 / 2 / 3 Hellevator Boosters [M] [10] | **162x** at 30/20/30/20 % [M] [10] | **3,800x** [M] [1][10] |
| **Tanked** | 3x xBet, 40x Tank Booster bundle [M] [1][20] | 100x Carnage, 300x Carnage Royale, 500x Mayhem [M] [20] | **260x** at 40/40/20 % [M] [20] | **5,000x** [M] [1][20] |
| **Kill Em All** | 2.2x, 4x (super bonus), 15x (Boss Fight), 70x (Boosted Chest) [M] [1] | — | — | **800x** Nightmare, **2,500x** God Mode [M] [1] |
| **Brick Snake 2000** | Boosted xBet at **+5 % stake** [M] [1] | — | — | **1,689x** God Mode, **8,360x** God Mode Deluxe [M] [1] |
| **Supersized** | 3x, 6x (Germinator), 100x (Germinator Deluxe), **1,234x (Germinator Ultra)** [M] [1] | 5 / 7 / 9 Fat Spins (prices not published) | — | **2,000x** [M] [1] |
| **The Crypt 2** | 2x, 20x (Forsaken Fingers), 30x (xWays+7 rows), 90x (xNudge+7 rows), **199x (Eye Collector+7 rows)** [M] [1][21] | 80x (6 spins), 200x (8), 500x (10) [M] [21] | **210x** [M] [21] | — |
| **San Quentin 2: Death Row** | 2x (1 scatter), 45x (2 scatters) [M] [1][14] | 100x / 500x / **2,500x** (1/2/3 Jumping Wilds) [M] [14] | **580x** at 40/40/20 % [M] [14] | — |
| **San Quentin Manhunt** | 2x / 20x / 100x / **2,000x** per official page [M] [1]; 2.5x / 10x / 150x / **3,000x** per review [O] [12] | 100x Sewer Escape, 500x Manhunt [O] [12] | **300x** [O] [12] | — |
| **Disorder** | 2x Bonus, 4x Fire, 15x Enhancer [M] [1][18] | 80x / 300x / 800x [M] [18] | **370x** [M] [18] | — |
| **Duck Hunters** | 2x xBet, 2.8x Day-2 (x2 start), 90x Day-64 (x64 start), **3,000x Day-1024 (x1024 start)** [M] [1] | 70x / 200x / 600x [M] [19] | **235x** [M] [19] | — |
| **Catfish Hunters** | 3x, 5x (8x start), 60x (128x start), 90x Grand Catch, **400x (1024x start)**, **2,000x Legend Catch** [M] [1] | — | — | — |
| **Breakout** | 2x, 20x Syndicate Mult, 90x x100 Syndicate [M] [1] | — | — | **2,000x** [M] [1] |
| **Seamen** | 2.5x, 9x (3x all positions), 80x (6x all positions) [M] [1] | — | — | **2,000x** Coconut Spins [M] [1] |
| **Home of the Brave** | 1.4x, 5x Deluxe, **333x The Satan Spin** [M] [1] | — | — | **6,666x** Cap Win Machine [M] [1] |
| **Blood Diamond** | 3x, 7x Chained Reels, 35x xNudge, **500x xNudge Desire** [M] [1] | — | — | — |
| **Tombstone Slaughter** | 1.2x, 15x Super xBet, 35x xNudge, **3,000x xNudge + stacked Revolver** [M] [1] | — | — | — |
| **Tombstone R.I.P** | Enhanced Bet **+10 %** stake → trigger 1 in 194 → **1 in 96** [M] [8] | 70x Hang 'em High, **3,000x Boothill** [M] [8] | — | — |
| **Fire in the Hole xBomb** | — | 60x / 157x / 500x (3/4/5 scatter) [M] [6] | — | — |
| **Fire in the Hole 2** | xBet at **250 %** of base bet [M] [1] | 70x / 200x / 600x; 175x Lucky Draw; **3,600x** Persistent Dwarf [M] [1] | 175x [M] [1] | — |
| **Misery Mining** | — | 66x / 250x / **1,000x** [M] [15] | **439x** [M] [15] | — |
| **San Quentin xWays** | — | 100x / 400x / **2,000x** [M] [13] | — | — |
| **xWays Hoarder xSplit** | — | 95x (3 Fallout, 7 spins), 180x (4 Fallout, 10 spins), **777x** (3 Super Scatters) [M] [11] | **218x** [M] [11] | — |
| **Mental** | — | 80x Autopsy, 200x Lobotomy, **1,000x** Mental [M] [17] | **220x** at 50/40/10 % [M] [17] | — |
| **True Kult** | 3x xBet (>4x Seance, >6x Sacrifice odds) [M] [1] | 68x Seance (7 spins), **400x** Sacrifice (10 spins) [M] [1] | **234x** [M] [1] | — |
| **Das xBoot** | — | 75x Silent Hunter, **350x** Wolf Pack [M] [22] | — | — |
| **Outsourced** | 1.5x xBet (>4x trigger odds) [M] [1] | 60x–1,300x range [M] [1] | — | **1,300x** [M] [1] |
| **Punk Rocker 2** | 2x xBet [M] [1] | 100x–3,000x range [M] [1] | — | — |
| **Serial** | xBet at **+20 %** stake [M] [1] | 78x–480x range [M] [1] | — | — |

### 4.3 Price-ratio structure

| Ratio | Median across the games above | Note |
|---|---|---|
| Cheapest booster ÷ base bet | **2.0x** [D] | 1.2x–3.0x; this is the "always-on" upsell, priced to feel free |
| Tier 2 buy ÷ tier 1 buy | **2.86x** [D] (e.g. 60→200, 70→200, 100→500, 80→300, 66→250) | remarkably consistent |
| Tier 3 buy ÷ tier 1 buy | **8.3x** [D] (60→500, 70→600, 100→2,500, 80→800, 66→1,000) | |
| Lucky Draw ÷ tier 1 buy | **3.4x** [D] (240/60, 330/100, 370/80, 235/70, 210/80, 439/66) | sits between tier 2 and tier 3 |
| God Mode ÷ tier 1 buy | **50–100x** [D] | a different product, not a step on the same ladder |
| Top price ÷ bottom price, full ladder | **1,000x – 4,760x** [D] (Mental 2: 1.4x→6,666x = 4,761x; FITH3: 2x→7,000x = 3,500x) | |

### 4.4 Buy-tier RTP escalation — the single most important finding

Nolimit's bonus buys **do not carry the base RTP. They carry a higher one, and it rises with price.**

| Game | Base RTP | Tier | Price | Tier RTP | Δ vs base |
|---|---|---|---|---|---|
| **Fire in the Hole xBomb** | 96.06 % | 3 scatter | 60x | **96.07 %** | +0.01 |
| | | 4 scatter | 157x | **96.20 %** | +0.14 |
| | | 5 scatter | 500x | **96.96 %** | **+0.90** |
| **Tombstone R.I.P** | 96.08 % | Enhanced Bet | +10 % stake | **96.28 %** | +0.20 |
| | | Hang 'em High | 70x | **96.47 %** | +0.39 |
| | | Boothill | 3,000x | **97.03 %** | **+0.95** |
| **San Quentin xWays** | 96.03 % | 3 & 4 scatter | 100x / 400x | **96.26 %** | +0.23 |
| | | 5 scatter | 2,000x | **96.95 %** | **+0.92** |
| **Misery Mining** | 96.09 % | 3 scatter | 66x | **96.41–96.47 %** | +0.32…+0.38 |
| | | +1 super | 250x | **96.61–96.72 %** | +0.52…+0.63 |
| | | +2 super | 1,000x | **96.77–96.85 %** | **+0.68…+0.76** |
| | | Lucky dip | 439x | 96.62–96.69 % | +0.53…+0.60 |
| **Das xBoot** | 96.03 % | Silent Hunter | 75x | **96.57 %** | +0.54 |
| | | Wolf Pack | 350x | **96.58 %** | +0.55 |
| **xWays Hoarder xSplit** | 96.14 % | all buys | 95x–777x | **96.38–96.68 %** | +0.24…+0.54 |
| **— Pragmatic Sugar Rush 1000 (contrast)** | 96.53 % | Free Spins | 100x | **96.52 %** | **−0.01** |
| | | Super Free Spins | 500x | **96.55 %** | **+0.02** |

**[D] The structural contrast**: Pragmatic's buy ladder is RTP-flat (spread **0.03 pts**). Nolimit's is RTP-graded, spreading **0.55 to 0.95 pts** from base to top tier. Nolimit is explicitly paying you to climb the ladder, which is why their expensive buys are marketed hard and why the buy ladders are so deep.

### 4.5 "Buy into the buy" — the nesting, concretely

Four distinct nesting patterns exist, and three of them ship simultaneously in the same title:

1. **Booster priced above the top buy.** Mental II sells the 1,800x ExperiMENTAL Spins bonus buy *and* a 3,200x xMental booster and a 6,666x God Mode booster. The 3,200x and 6,666x purchases are **base spins**, not bonus entries — you are paying more than the most expensive bonus for a single enhanced base round, because that round can reach outcomes the bonus cannot. Same pattern in Fire in the Hole 3 (top buy 4,000x, God-Mode booster 7,000x) and Home of the Brave (Satan Spin 333x, Cap Win Machine 6,666x).

2. **Stacked state purchase inside a buy.** Duck Hunters, Catfish Hunters and Seamen sell the *starting multiplier state* of the bonus as a separate price: Duck Hunters Day-2 (2.8x), Day-64 (90x), Day-1024 (3,000x); Catfish Hunters 8x-start (5x), 128x-start (60x), 1024x-start (400x). You are not buying the bonus, you are buying **where in the bonus you start**.

3. **xTra™ / Extra Spin — buying inside the running feature.** At the end of a feature the player can buy one more spin at a dynamically priced cost, retaining all multipliers, sticky frames and grid state. It is offered **only when the cost is less than or equal to the previous spin's win** [M] [1][18]. This is the purest nesting: a purchase made with money the feature just produced, priced against that specific win.

4. **Booster applied on top of a bought bonus.** Highway to Hell prices Hell Spins at 60x, then 100x / 180x / 350x for the same Hell Spins pre-loaded with 1, 2 or 3 Hellevator Boosters. The Crypt 2 prices +7-rows-active as a booster (30x / 90x / 199x) separate from the 80x / 200x / 500x spin buys.

### 4.6 Enhanced / Super variants

| Variant naming pattern | Games | Rule | Price |
|---|---|---|---|
| **Enhanced Bet** | Tombstone R.I.P | +10 % stake, trigger 1 in 194 → **1 in 96** (2.02x) [M] [8]; Boothill 1 in 85,000 → **1 in 63,000** (1.35x) [M] [8] | 1.1x |
| **xBet** (standard) | most 2021–24 titles | +20 % to +250 % stake for a guaranteed scatter / >4x trigger odds | 1.2x – 3.0x |
| **Super xBet** | Tombstone Slaughter | guarantees **2** trigger symbols | 15x |
| **Super Scatter** | xWays Hoarder, Misery Mining, Disorder | upgrades a scatter to a super scatter, which selects the higher bonus tier | in-buy |
| **Deluxe** | Brick Snake 2000 (God Mode Deluxe), Home of the Brave (xBet Deluxe), Supersized (Germinator Deluxe/Ultra) | strictly-better guarantee | 5x → 8,360x |
| **Nightmare** | Kill Em All | a *cheaper* God Mode with worse guarantees (800x vs 2,500x) | 800x |
| **Player-selectable cap** | Kenneth Must Die | player chooses max win **10,000x or 69,000x** — same RTP, different distribution shape [M] [1] | free |
| **Mouse / Rat mode** | Misery Mining | Mouse = 8/10/12 spins (high vol); Rat = **3 spins that reset on every scatter** (extreme vol) [M] [15] | free |
| **Action Spins** | 15 legacy titles + every release from Dec 2023 | batch play with **all animation removed**, up to **6x faster**; stops automatically when a bonus is won [M] [25] | free |

---

## 5. Why Nolimit slots feel the way they do — the actual numbers

### 5.1 Hit rate vs Pragmatic Play

| | Nolimit City | Pragmatic Play |
|---|---|---|
| Base hit frequency, median | **23.42 %** (n=38) [D] | Gates of Olympus **28.82 %** [O] [23]; Sugar Rush 1000 **34.48 %** (1 in 2.9) [O] [23] |
| Dead-spin rate | **76.58 %** | 65.5 % – 71.2 % |
| Spins per win | **4.27** | 2.90 – 3.47 |
| Drought length premium | **+23 % longer** gaps than Gates [D] | baseline |
| Extreme-end title | Tombstone R.I.P **9.08 %** → **11.0 spins per win**, **3.17x** the Gates gap [D] | — |
| Bonus trigger, median | **1 in 232.5** [D] | 1 in 448 (Gates) / 1 in 323 (Sugar Rush 1000) [O] [23] |
| Bonus is **more** frequent by | **1.93x vs Gates, 1.39x vs Sugar Rush** [D] | — |
| Max win, median of catalogue | **~32,000x** [D] | 5,000x (Gates) / 25,000x (Sugar Rush 1000) |
| Max win, top of catalogue | **500,000x** | 5,000x – 25,000x |
| RTP band, top | 96.00 – 96.17 % | 96.5 % – 97.5 % |

**The mechanism, in one line**: Nolimit runs 4–11 percentage points **lower** base hit rate and 1.4–1.9x **higher** bonus frequency than Pragmatic at a 0.4–1.3 pt lower RTP, then pushes the freed money into caps 2x–100x larger.

### 5.2 RTP allocation, base vs feature — derived

Method: a bonus buy priced at P with certified RTP R_buy implies the feature's expected value is E = P × R_buy (in x-bet). If the feature triggers 1-in-N naturally, its RTP contribution is E / N. Because Nolimit's cheapest buy corresponds to the modal (3-scatter) trigger and every higher tier is strictly more valuable, **E/N computed from the cheapest tier is a hard lower bound** on feature RTP, and therefore an upper bound on base-game RTP.

| Game | Total RTP | N | Cheapest buy P | R_buy | Feature RTP ≥ | Base RTP ≤ | Base share ≤ |
|---|---|---|---|---|---|---|---|
| **San Quentin xWays** | 96.03 % | 230 | 100x | 96.26 % | **41.85 pts** [D] | **54.18 pts** [D] | **56.4 %** [D] |
| **Tombstone R.I.P** | 96.08 % | 194 (+Boothill 1 in 85,000) | 70x / 3,000x | 96.47 % / 97.03 % | **38.23 pts** [D] (34.81 + 3.42) | **57.85 pts** [D] | **60.2 %** [D] |
| **Das xBoot** | 96.03 % | 211 | 75x | 96.57 % | **34.33 pts** [D] | **61.70 pts** [D] | **64.3 %** [D] |
| **Misery Mining** | 96.09 % | 220 | 66x | 96.41 % | **28.92 pts** [D] | **67.17 pts** [D] | **69.9 %** [D] |
| **Fire in the Hole xBomb** | 96.06 % | 200 | 60x | 96.07 % | **28.82 pts** [D] | **67.24 pts** [D] | **70.0 %** [D] |
| **Pragmatic Sugar Rush 1000** | 96.53 % | 323 | 100x | 96.52 % | **29.88 pts** [D] | **66.65 pts** [D] | **69.0 %** [D] |
| **Pragmatic Gates of Olympus** | 96.50 % | 448 | 100x | ~96.5 % [E] | **21.54 pts** [D] | **74.96 pts** [D] | **77.7 %** [D] |

Independent corroboration: Slot Tracker's tracked sample of **3,289,485** Nolimit spins across **82** titles reports base-game wins at **68.7 %** and bonuses at **31.3 %** of returned value, win ratio **27.16 %**, **64,365** bonuses tracked, best tracked multiplier **12,849.5x** [O] [7]. That 31.3 % maps to **30.0 RTP points** of a 96 % game — inside the derived range above. Caveat: tracked data is contaminated by player bonus-buys and by tier mix, so treat it as a sanity check, not a measurement.

**Working conclusion**: Nolimit's feature share sits at **30–42 RTP points (31–44 % of total RTP)** vs Pragmatic's **22–30 points (22–31 %)**. The most feature-heavy Nolimit titles put **44 % of all returned money behind a 1-in-230 door**.

### 5.3 The four levers that produce the feel

| Lever | What it does | Measured evidence |
|---|---|---|
| **1. xRIP® — void sub-1x wins** | Deletes the "win" that returns less than the stake. Halves the hit rate; the recovered RTP goes to the top. | Tombstone R.I.P **9.08 %** vs same-family Tombstone: No Mercy **20.32 %** — a **2.19x** cut; max win **300,000x** vs **16,480x** — **18.2x** larger [M] [1] |
| **2. High bonus frequency, low bonus mean** | Bonuses at 1 in ~232 keep the session alive, but a typical bonus is worth ~60–100x, i.e. it *loses* against a 70x buy price most of the time. | Slot Tracker average bonus win **21x** across all tracked NLC titles [O] [7]; cheapest buys priced 60x–100x [M] |
| **3. Doubling multiplier ladders instead of additive** | 2^n growth capped at x512 / x1,024 / x8,192 makes the payoff distribution log-uniform rather than roughly linear — heavy right tail by construction. | Duck Hunters x2→**x8,192** (12 doublings) [M]; Catfish Hunters x1→**x1,024** (10) [M]; San Quentin **x512** [M] |
| **4. Reserved cap budget** | 3–13 RTP points explicitly parked on the max-win event in the "lottery-cap" titles. | San Quentin 2: **13.33 pts** [D]; Brick Snake 2000 **8.28 pts** [D]; vs Gates of Olympus **0.70 pts** [D] |

### 5.4 Build recipe for "fatter tail" — what to actually change

| Target | Change | Expected cost |
|---|---|---|
| Longer droughts | Drop base hit frequency to **19–21 %**, not below 16 % unless you also add a xBomb-style dead-spin rescue | Session length shortens; expected max dead run at 500 spins goes 15 → **~21** [D] |
| Reachable cap | Reserve **3–8 RTP points** for a cap at **1 in 100k – 1 in 1.5m** | Cap must be small enough to fund: at 5 pts and 1-in-500k, cap = **25,000x** [D] |
| Mythic cap instead | Reserve **0.2–0.5 pts** at 1 in 30m–190m | Cap can be **60,000x – 500,000x**, but it is marketing, not a payout channel |
| Tail without hit-rate loss | Convert an additive multiplier to a **doubling ladder** with a hard cap (x512 / x1,024) | Mean unchanged, variance up sharply; requires cap enforcement in the engine |
| Free money for the tail | Add **xRIP** (void wins < 1× stake) | Hit rate roughly **halves**; only viable if the theme licenses the cruelty |
| Bonus that keeps them there | Trigger at **1 in 190–240**, not 1 in 400+ | Feature RTP share must rise to **30–42 pts** to fund it |

---

## 6. Animation signature

Honest framing: Nolimit publishes no animation spec and no frame data. Everything below that is not a regulator number or a provider statement is tagged **[O]** or **[E]** and should be treated as a starting point to be replaced by frame-counted capture.

### 6.1 Hard constraints

| Constraint | Value | Source |
|---|---|---|
| UK-licensed minimum spin cycle | **2,500 ms** from cycle start until the next can commence; player must release and re-press start | [M] UKGC RTS 14D, in force Oct 2021 [24] |
| Turbo / quick-spin / slam-stop | **Prohibited** for all remote games regardless of base cycle speed | [M] [24] |
| Autoplay | **Prohibited** in the UK market | [M] [24] |
| Action Spins speed-up | **up to 6x**, achieved by removing animation entirely and presenting only outcomes + replay links | [M] [25] |
| Implied animation budget per base round | ≈ **2,000 ms** (if a normal round is 2,400 ms and Action Spins is 400 ms, 2,400/6 = 400, difference = 2,000) | [D] from [25] |
| Action Spins behaviour on bonus | **Stops automatically** when a bonus round is won | [M] [25] |
| Renderer | HTML5 / JavaScript, WebGL-backed 2D at 60 fps target | [O] [26] |

### 6.2 Per-mechanic animation signature and its timing constraint

The useful insight is that **each Nolimit mechanic has a legibility requirement that sets a floor on its animation duration**. The multiplier is not decorative — the player must be able to count it.

| Mechanic | What the player sees | Legibility constraint | Duration |
|---|---|---|---|
| **Reel stop** | Reels land, then a short overshoot bounce | Must read as "landed", not "still moving" | **180–260 ms** settle, overshoot **1.0–1.5 cells**, ease-out-back ≈ overshoot 1.10–1.20 [E] |
| **Reel stagger** | Left-to-right stop cadence over 5–6 reels | Total stagger must fit inside the 2,000 ms budget alongside win presentation | **80–120 ms** per reel → 400–720 ms for reels 1→6 [E] |
| **xWays reveal** | Mystery tile breaks/flips and resolves into a k-stack, k=2–5 | The player must **read k** — it changes the ways count they are about to be paid on | **250–400 ms**, hold **150 ms** before the ways counter updates [E] |
| **xNudge step** | Wild slides one cell; multiplier badge ticks +1 in lockstep | Human enumeration tops out around **6–8 items/second**, so each step must be ≥ **125 ms** to be countable | **125–170 ms per step**; 3–5 steps → **375–850 ms** total [D from psychophysical enumeration limit] |
| **xNudge badge** | Multiplier number pops on each increment | Must survive being read at 8 Hz | scale **1.00 → 1.22 → 1.00** over **110 ms**, ease-out-back [E] |
| **xSplit** | Symbols visibly divide down a seam; the splitter converts to Wild | Ways count doubles — the doubling must be *seen*, not inferred | **300–450 ms** split, **120 ms** hold, then wild conversion **180 ms** [E] |
| **xBomb detonation** | Wild explodes, 3×3 neighbourhood clears, global multiplier +1, cascade | Cascades chain 5–15 deep; at 15 chains a 500 ms cascade costs 7.5 s — too long | **≤ 350 ms** per cascade cycle (blast 120 ms + clear 80 ms + drop 150 ms) [D from chain-depth budget] |
| **Enhancer cell unlock** | Locked cell above/below the reel band cracks open, revealing a symbol | Sequential left-to-right unlock in Highway to Hell — order must be legible | **200–300 ms** per cell, **60–90 ms** offset between cells [E] |
| **Infectious xWays spread** | One reveal propagates across every matching symbol on the grid | The propagation is the payoff moment; it should read as a wave, not a snap | **60–90 ms** per infected cell, wave-ordered by distance from the source, total **400–900 ms** [E] |
| **Doubling multiplier tick** | x2 → x4 → x8 … up to x1,024 / x8,192 | Each doubling is one event; the ladder must not take 12 × 400 ms | **90–140 ms** per doubling, accelerating; final value holds **600 ms** [E] |
| **xGOD / max-win strike** | Instant cap award, full-screen takeover | This is the once-in-a-million event; it must be maximally long | **6,000–12,000 ms** takeover before the count-up begins [E] |
| **xRIP void** | A win lands and is then **cancelled** | The cruelty is the point — the player must see the win form and then die | win forms **400 ms**, then void animation **500–700 ms** [E] |

### 6.3 Win-presentation tier scaffold

Nolimit's payout range is 0.1x to 500,000x, roughly **6.7 orders of magnitude**, so the tier ladder must be logarithmic. No published thresholds exist; the following is a reconstruction consistent with the observed max-win and bonus-buy structure and should be replaced with measured values.

| Tier | Threshold (x bet) | Count-up duration | Note |
|---|---|---|---|
| Nothing | < 1x (voided in xRIP titles) | 0 ms | [M] for xRIP titles [8] |
| Small | 1x – 5x | **900–1,200 ms** | [E] |
| Nice | 5x – 15x | **1,600–2,000 ms** | [E] |
| Big | 15x – 50x | **2,800–3,200 ms** | [E] |
| Mega | 50x – 150x | **4,000–4,800 ms** | [E] |
| Epic | 150x – 500x | **6,000 ms** | [E] |
| Insane | 500x – 2,500x | **8,000 ms** | [E] |
| Nolimit | > 2,500x | **10,000 ms+** | [E] |
| Max win / cap | game cap | full takeover, feature ends immediately | [M] — every capped title terminates the round on reaching the cap ("El Beerado", "Seized and Destroyed", "Happy Wife Happy Life", "No Escape", "Heart Attack") [1] |

Note the named cap-terminators are a genuine Nolimit signature: every game gives its cap event a **diegetic name** and **hard-stops the feature** the instant it is reached [M] [1].

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "provider": "nolimit-city",
  "scopeYears": [2021, 2026],
  "sampleSize": 38,

  "rtp": {
    "headlineBandMinPct": 96.00,
    "headlineBandMaxPct": 96.17,
    "headlineMedianPct": 96.06,
    "operatorBandsModern5": [96.05, 95.30, 94.07, 92.08, 84.05],
    "operatorBandsLegacy2": [96.05, 94.10],
    "operatorBandsExamples": {
      "fireInTheHole3": [96.05, 95.33, 94.08, 92.08, 84.07],
      "highwayToHell": [96.03, 95.29, 94.06, 92.10, 84.06],
      "mental2": [96.06, 95.23, 94.04, 92.02, 84.01],
      "tanked": [96.04, 94.06, 92.04, 84.05],
      "sanQuentin2": [96.13, 94.03, 92.11, 87.13],
      "sanQuentinManhunt": [96.15, 94.13, 92.07],
      "disorder": [96.11, 94.12, 92.12],
      "fireInTheHoleXbomb": [96.06, 94.11, 90.02],
      "landOfTheFree": [96.08, 94.05, 92.01, 87.07]
    }
  },

  "hitFrequency": {
    "meanPct": 23.69,
    "medianPct": 23.42,
    "minPct": 9.08,
    "maxPct": 34.25,
    "targetForNewBuildPct": 20.0,
    "deadSpinRateMedianPct": 76.58,
    "spinsPerWinMedian": 4.27,
    "xRipEnabledPct": 9.2,
    "xRipDisabledSameFamilyPct": 20.32,
    "xRipHitRateReductionFactor": 2.19
  },

  "bonusTrigger": {
    "oneInN_mean": 239.4,
    "oneInN_median": 232.5,
    "oneInN_min": 174,
    "oneInN_max": 355,
    "targetForNewBuild_oneInN": 215,
    "xBetBoostedTriggerMultiplierMin": 2.0,
    "xBetBoostedTriggerMultiplierMax": 6.0
  },

  "rtpAllocation": {
    "featureRtpPointsMin": 28.8,
    "featureRtpPointsMax": 41.9,
    "featureRtpSharePctMin": 30.0,
    "featureRtpSharePctMax": 43.6,
    "baseRtpPointsMin": 54.2,
    "baseRtpPointsMax": 67.2,
    "trackedBaseWinSharePct": 68.7,
    "trackedBonusWinSharePct": 31.3,
    "trackedAverageBonusWinX": 21,
    "pragmaticFeatureRtpPointsGates": 21.5,
    "pragmaticFeatureRtpPointsSugarRush1000": 29.9
  },

  "tail": {
    "maxWinXMin": 5000,
    "maxWinXMax": 500000,
    "maxWinXMedian": 32000,
    "maxWinProbOneInMin": 98000,
    "maxWinProbOneInMax": 189000000,
    "capRtpPointsLotteryPattern": [3.0, 13.4],
    "capRtpPointsMythicPattern": [0.04, 0.5],
    "capRtpPointsPragmaticGates": 0.70,
    "recommendedCapRtpPoints": 5.0,
    "recommendedCapProbOneIn": 500000,
    "recommendedCapX": 25000,
    "capTerminatesFeatureImmediately": true
  },

  "multiplierLadders": {
    "xNudgeMode": "additive",
    "xNudgeIncrementPerStep": 1,
    "xNudgeBaseMultiplierMin": 1,
    "xNudgeBaseMultiplierMax": 5,
    "xNudgeStepsTypicalMin": 3,
    "xNudgeStepsTypicalMax": 5,
    "xBombIncrementPerDetonation": 1,
    "xBombFiresOnDeadSpin": true,
    "xBombBlastKernel": "3x3",
    "xBombBlastCellsMax": 9,
    "doublingLadderCaps": [128, 512, 1024, 8192],
    "doublingLadderStepsToCap": [7, 9, 10, 13],
    "xSplitFactor": 2,
    "xSplitDoubleSplitFactor": 4,
    "xClusterIncrementPerExtraUniqueCluster": 1,
    "xZoneNeighbourhood": 8,
    "xZoneIncrement": 1,
    "eyeCollectorEyesPerMultiplier": 5,
    "killcountFibonacci": [1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
  },

  "xWays": {
    "revealCountMin": 2,
    "revealCountMax": 4,
    "revealCountMaxOutlier": 6,
    "allMultipleRevealsSameSymbol": true,
    "canRevealScatter": false,
    "waysFormula": "product(positionsPerReel); reelPositions = h - 1 + k per xWays",
    "waysBase243_oneK4": 486,
    "waysBase243_twoK4SameReel": 729,
    "waysBase243_k4OnThreeReels": 1944,
    "waysBase243_maxObserved": 259920,
    "waysBase64_maxObserved": 46656,
    "waysBase1024_maxObserved": 110592,
    "waysBase4096_maxObserved": 531441,
    "waysBase27_maxObserved": 823543
  },

  "enhancerCells": {
    "placement": ["top", "bottom", "belowMiddleReels"],
    "unlockTriggers": ["random", "perWinningCascade", "onScatterLanding", "onFireFrameCount"],
    "fireFrameUnlockThresholds": [4, 7, 9],
    "contents": ["highPay", "wild", "razorSplit", "xWays", "collector"],
    "waysFactorPerCellOn4RowReel": 1.25,
    "waysFactorTopAndBottomOn4RowReel": 1.50,
    "waysFactorFourReelsOneCell4Row": 2.44,
    "waysFactorFiveReelsTwoCells4Row": 7.59,
    "freeSpinsAwardedPerCell": [1, 3]
  },

  "bonusBuyLadder": {
    "layers": ["booster", "buy", "luckyDraw", "godMode", "xTraInFeature"],
    "boosterPriceXMin": 1.2,
    "boosterPriceXMax": 199,
    "boosterPriceXMedian": 2.0,
    "buyTier1XMin": 60,
    "buyTier1XMax": 100,
    "buyTier2OverTier1Ratio": 2.86,
    "buyTier3OverTier1Ratio": 8.3,
    "luckyDrawOverTier1Ratio": 3.4,
    "godModePriceXMin": 800,
    "godModePriceXMax": 8360,
    "godModeOverTier1RatioMin": 50,
    "godModeOverTier1RatioMax": 100,
    "fullLadderPriceSpanRatioMin": 1000,
    "fullLadderPriceSpanRatioMax": 4761,
    "luckyDrawDistributionExamples": [[30,20,30,20],[50,40,10],[40,40,20]],
    "xTraOfferedOnlyIfCostLteLastWin": true,
    "buyRtpDeltaVsBasePtsTier1": 0.15,
    "buyRtpDeltaVsBasePtsTier2": 0.40,
    "buyRtpDeltaVsBasePtsTier3": 0.90,
    "buyRtpDeltaPragmaticReference": 0.02
  },

  "xBet": {
    "priceMultiplierMin": 1.1,
    "priceMultiplierMax": 3.5,
    "priceMultiplierMedian": 2.0,
    "stakeUpliftPctExamples": [5, 10, 20, 40, 50, 150, 250],
    "triggerOddsImprovementMin": 2.0,
    "triggerOddsImprovementMax": 6.0
  },

  "droughtMath": {
    "pNoWin10Spins_medianTitle": 0.0697,
    "pNoWin20Spins_medianTitle": 0.0048,
    "pNoWin10Spins_xRipTitle": 0.3861,
    "pNoWin50Spins_xRipTitle": 0.0086,
    "pNoWin10Spins_pragmaticGates": 0.0334,
    "expectedLongestDeadRun500Spins_medianTitle": 18,
    "expectedLongestDeadRun500Spins_xRipTitle": 40,
    "expectedLongestDeadRun500Spins_pragmaticGates": 15,
    "pNoBonus500Spins_medianTitle": 0.116,
    "pNoBonus500Spins_pragmaticGates": 0.328,
    "formulaNoWin": "pow(1-p, n)",
    "formulaLongestRun": "ln(n*p)/ln(1/(1-p))"
  },

  "timing": {
    "ukMinimumCycleMs": 2500,
    "ukTurboProhibited": true,
    "ukAutoplayProhibited": true,
    "actionSpinsSpeedFactorMax": 6,
    "actionSpinsAnimationRemoved": true,
    "actionSpinsStopsOnBonusWin": true,
    "derivedAnimationBudgetMs": 2000,
    "targetFps": 60,
    "reelStopSettleMsMin": 180,
    "reelStopSettleMsMax": 260,
    "reelStopOvershootCells": 1.25,
    "reelStopEasing": "ease-out-back",
    "reelStopEasingOvershoot": 1.15,
    "reelStopStaggerMsMin": 80,
    "reelStopStaggerMsMax": 120,
    "xWaysRevealMsMin": 250,
    "xWaysRevealMsMax": 400,
    "xWaysRevealHoldMs": 150,
    "xNudgeStepMsMin": 125,
    "xNudgeStepMsMax": 170,
    "xNudgeTotalMsMin": 375,
    "xNudgeTotalMsMax": 850,
    "xNudgeBadgePopMs": 110,
    "xNudgeBadgeScalePeak": 1.22,
    "xSplitMsMin": 300,
    "xSplitMsMax": 450,
    "xSplitHoldMs": 120,
    "xSplitWildConvertMs": 180,
    "xBombCascadeCycleMsMax": 350,
    "xBombBlastMs": 120,
    "xBombClearMs": 80,
    "xBombDropMs": 150,
    "cascadeChainDepthMin": 5,
    "cascadeChainDepthMax": 15,
    "enhancerUnlockMsMin": 200,
    "enhancerUnlockMsMax": 300,
    "enhancerUnlockOffsetMs": 75,
    "infectiousSpreadPerCellMs": 75,
    "infectiousSpreadTotalMsMax": 900,
    "doublingTickMsMin": 90,
    "doublingTickMsMax": 140,
    "doublingFinalHoldMs": 600,
    "xGodTakeoverMsMin": 6000,
    "xGodTakeoverMsMax": 12000,
    "xRipWinFormMs": 400,
    "xRipVoidMs": 600
  },

  "winTiers": {
    "thresholdsX": [1, 5, 15, 50, 150, 500, 2500],
    "labels": ["small", "nice", "big", "mega", "epic", "insane", "nolimit"],
    "countUpMs": [1050, 1800, 3000, 4400, 6000, 8000, 10000],
    "voidBelowStakeIfXRip": true,
    "capNamedAndTerminatesRound": true
  },

  "pragmaticReference": {
    "gatesOfOlympus": { "rtpVariants": [96.5, 95.51, 94.5], "hitFreqPct": 28.82, "bonusOneIn": 448, "maxWinX": 5000, "maxWinProbOneIn": 718391 },
    "sugarRush1000": { "rtpVariants": [97.50, 96.53, 95.50], "hitFreqPct": 34.48, "bonusOneIn": 323, "maxWinX": 25000, "maxWinProbOneIn": 12800000, "buyPricesX": [100, 500], "buyRtps": [96.52, 96.55] }
  }
}
```

---

## GAPS

- **No frame-accurate timing data exists in any public source.** Every millisecond value in section 6.2/6.3 tagged [E] is a reconstruction from legibility constraints, not a measurement. Settling evidence: a 120 fps screen capture of a single Nolimit title (Fire in the Hole 3 or San Quentin Manhunt) with frame-stepped measurement of reel stop, xNudge step cadence, and cascade cycle. Two hours of capture would replace ~25 [E] values with [M].
- **The 2,000 ms "animation budget" is derived from an assumed 2,400 ms baseline round.** Action Spins is documented as "up to 6x faster" [25] but the baseline round duration it is 6x faster *than* is not published. If the true baseline is 3,000 ms the budget is 2,500 ms. Settling evidence: timing a base spin in a non-UK demo build against the same round in Action Spins.
- **Per-tier natural trigger weights are unknown.** The feature-RTP figures in section 5.2 are *lower bounds* because the mix of 3-scatter / 4-scatter / 5-scatter natural triggers is not published. Actual feature RTP is higher than stated and base RTP correspondingly lower — the thesis is directionally safe but the exact split is not. Settling evidence: a published PAR sheet or a certification report from GLI/BMM for any single title.
- **xWays Hoarder xSplit maximum ways is contradictory**: 95,760 [11] vs 259,920 [1]/[4]. Neither source shows the derivation. Settling evidence: the in-game paytable's stated maximum.
- **San Quentin Manhunt booster prices disagree between the official page (2x / 20x / 100x / 2,000x) [1] and bigwinboard (2.5x / 10x / 150x / 3,000x) [12].** Likely a pre-release build vs live build difference. Settling evidence: the live in-game buy menu.
- **The Crypt 2 max-win probability**: the official stat box rendered ambiguously (hit frequency and MWP appear transposed). Used bigwinboard's 1 in ~22.8m [21]. Settling evidence: the official stats box read directly.
- **Mental II release date**: official page says 25-03-2025 [1]; widely reported elsewhere as an Oct-2023 title. Treated as 2025 here. Settling evidence: the certification date on the game info screen.
- **Bonus-buy RTPs are published for only 6 of 38 titles.** The +0.55…+0.95 pt escalation pattern is established on Fire in the Hole, Tombstone R.I.P, San Quentin xWays, Misery Mining, Das xBoot and xWays Hoarder. Whether the 2025–26 God Mode tiers follow the same curve is unverified. Settling evidence: the RTP line in the in-game buy confirmation dialog, which Nolimit does print per tier.
- **No mid-tail distribution data anywhere.** The 100x–10,000x band is where Nolimit actually lives, and no public source publishes P(win > 100x), P(win > 1,000x) etc. The cap-loading index in section 3.1 is a poor proxy. Settling evidence: 10^7-spin simulation of a reconstructed model, or an operator-side win-distribution export.
- **xTra™ / Extra Spin pricing formula is not published.** Only the gate is known (cost ≤ previous win). The pricing must be a function of current multiplier state and remaining spins. Settling evidence: recording offered prices across ~30 feature ends at varying multiplier states and regressing.
- **No sound-design numbers at all** — no dB targets, no Hz content, no music BPM, no ducking envelope timings. Nolimit's audio is a large part of the feel and none of it is documented publicly. Settling evidence: spectral analysis of captured gameplay audio.
- **xPays® has no 2021+ implementation** to document, so its modern relevance is unverified. Documented from mechanic descriptions only.
- **"xMultiplier" is not a Nolimit mechanic name.** No source, official or secondary, uses it. The multiplier systems are named xNudge (additive), xBomb (additive), position multipliers (doubling), and the game-specific named multipliers (Tarot, Boothill, Paranoia, Dead Patient, Syndicate, Killcount). If the brief meant one of those, section 2.3 covers it.
- **"xCap", "xMount", "xZone" appear only in one aggregator listing** [5] with no rule text. xZone is corroborated by the Gluttony page [1]; xCap and xMount are not. Treated as unverified.
- **Volatility ratings are marketing labels, not indices.** Nolimit prints "High / Extreme / Insane" with no defined thresholds, and bigwinboard's /10 (and 12/10) is editorial. No standard deviation or volatility index is published for any title. Settling evidence: σ of the win distribution from a PAR sheet.

---

## Sources

1. Nolimit City official game pages (stat boxes, mechanics, bonus buy tiers) — https://nolimitcity.com/games/{slug} for: san-quentin, san-quentin-2-death-row, san-quentin-manhunt, fire-in-the-hole-xbomb, fire-in-the-hole-2, fire-in-the-hole-3, mental, mental-2, tombstone-rip, tombstone-no-mercy, tombstone-slaughter, das-xboot, misery-mining, karen-maneater, the-border, serial, dead-canary, punk-toilet, punk-rocker-2, xways-hoarder, infectious-5-xways, true-kult, gluttony, kenneth-must-die, brick-snake-2000, outsourced, tanked, duck-hunters, home-of-the-brave, blood-diamond, highway-to-hell, kill-em-all, seamen, breakout, disorder, supersized, the-crypt-2, catfish-hunters
2. Nolimit City, "TRADEMARK MECHANICS & RULES — xNudge® and xWays®", official PDF, 2020 — https://static.nolimitcity.com/documents/internal/Nolimit_City_xWays_xNudge_Trademark_2020.pdf
3. Hideous Slots, "Nolimit City Mechanics: Explained" — https://hideousslots.com/news/nolimit-city-symbols-explained/
4. Casino Hipster, "Nolimit City's xWays, xNudge, xPays and xBomb explained" — https://casinohipster.com/blog/nolimit-citys-xways-xnudge-xpays-and-xbomb-explained/
5. Fruity Slots, "Nolimit City xMechanic Guide" — https://fruityslots.com/slots/mechanics/x-mechanics/
6. Bigwinboard, Fire in the Hole xBomb review — https://www.bigwinboard.com/fire-in-the-hole-nolimit-city-slot-review/
7. Slot Tracker, Nolimit City provider statistics (3,289,485 tracked spins) — https://slottracker.com/no-limit-city/
8. Bigwinboard, Tombstone R.I.P review — https://www.bigwinboard.com/tombstone-2-nolimit-city-slot-review/
9. Bigwinboard, Fire in the Hole 3 review — https://www.bigwinboard.com/fire-in-the-hole-3-nolimit-city-slot-review/
10. Bigwinboard, Highway to Hell review — https://www.bigwinboard.com/highway-to-hell-nolimit-city-slot-review/
11. Bigwinboard, xWays Hoarder xSplit review — https://www.bigwinboard.com/xways-hoarder-nolimit-city-slot-review/
12. Bigwinboard, San Quentin Manhunt review — https://www.bigwinboard.com/san-quentin-manhunt-nolimit-city-slot-review/
13. Bigwinboard, San Quentin xWays review — https://www.bigwinboard.com/san-quentin-nolimit-city-slot-review/
14. Bigwinboard, San Quentin 2: Death Row review — https://www.bigwinboard.com/san-quentin-2-death-row-nolimit-city-slot-review/
15. Bigwinboard, Misery Mining review — https://www.bigwinboard.com/misery-mining-nolimit-city-slot-review/
16. Bigwinboard, Mental 2 review — https://www.bigwinboard.com/mental-2-nolimit-city-slot-review/
17. Bigwinboard, Mental review — https://www.bigwinboard.com/mental-nolimit-city-slot-review/
18. Bigwinboard, Disorder review — https://www.bigwinboard.com/disorder-nolimit-city-slot-review/
19. Bigwinboard, Duck Hunters review — https://www.bigwinboard.com/duck-hunters-nolimit-city-slot-review/
20. Bigwinboard, Tanked review — https://www.bigwinboard.com/tanked-nolimit-city-slot-review/
21. Bigwinboard, The Crypt 2 review — https://www.bigwinboard.com/the-crypt-2-nolimit-city-slot-review/
22. Bigwinboard, Das xBoot review — https://www.bigwinboard.com/das-xboot-nolimit-city-slot-review/
23. Bigwinboard, Sugar Rush 1000 review — https://www.bigwinboard.com/sugar-rush-1000-pragmatic-play-slot-review/ ; Slot Tracker / OLBG Gates of Olympus statistics — https://slottracker.com/pragmatic/gates-of-olympus/ , https://www.olbg.com/slots/games/gates-olympus
24. UK Gambling Commission, Remote Technical Standards, RTS Requirement 14D (speed of play, in force October 2021) — https://www.gamblingcommission.gov.uk/consultation-response/online-games-design-and-reverse-withdrawals/summary-of-responses-introducing-speed-of-play-limits
25. Nolimit City, "Check out the NEW Nolimit Feature: Action Spins!" and "15 More Games Get Nolimit's Action Spins!" — https://nolimitcity.com/posts/nolimit-action-spins-launch , https://nolimitcity.com/posts/action-spins-nolimit-new-games ; Clash of Slots coverage — https://clashofslots.com/gambling-news/nolimit-city-introduces-action-spins/
26. GR8 Tech, Nolimit City provider technical overview (HTML5/JavaScript, xMechanics engine) — https://gr8.tech/provider/nolimit-city-a-leading-igaming-provider/
27. Stake Engine Math SDK (open source), documentation home and SDK directory — https://stakeengine.github.io/math-sdk/ , https://github.com/StakeEngine/math-sdk
28. Track360, "Slot RTP Benchmarks by Provider 2026" (operator-configurable RTP band structure) — https://track360.io/blog/slot-rtp-benchmarks-by-provider-reference-2026
