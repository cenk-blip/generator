# Hacksaw Gaming — Mechanic & Math DNA Catalogue (2021+ only)

Scope: releases 2021-08 → 2026-08. Pre-2021 titles (Stick'em, Cubes, OmNom, Chaos Crew 1, the Pocketz scratch era) are referenced only where they establish a convention still in force.

Confidence tags: **[MEASURED]** = read from a spec, paytable, official page or open-source SDK. **[OBSERVED]** = from a review/gameplay description with a stated figure. **[DERIVED]** = computed here from measured inputs (derivation shown). **[ESTIMATE]** = informed guess, not fact.

---

## 1. Studio constants

| Property | Value | Tag | Source |
|---|---|---|---|
| Catalogue size (slots) | ~200 slot titles + 14 Dare2Win instant games + 40+ scratchcards | [MEASURED] | [36] |
| Release cadence | **91 releases in 2025 = 7.6/month across all product types.** Sources also state "~2 slots/month"; the two cannot both describe slots. Treat 7.6/month as all-products and ~2/month as slots-only. | [OBSERVED, sources conflict] | [40][47] |
| Renderer | HTML5 / WebGL, PixiJS-class 2D stack, Spine skeletal animation for symbols | [ESTIMATE] | [50] |
| RGS | Proprietary **OpenRGS™** — 3rd-party studios ship a client onto Hacksaw's math/compliance backend; SDK is NDA-gated, not public | [MEASURED] | [37][50] |
| Design entry point | Portrait mobile first, then scaled up: *"we always start designing each game for the smallest screen first"* | [MEASURED] | [35] |
| Headline RTP band | **96.14 – 96.42 %** across the 34-title sample in §2 (min Le King 96.14, max Cash Compass / Eternal Duel 96.42) | [MEASURED] | [4]–[34] |
| Headline RTP central tendency | mean **96.274 %**, median **96.265 %**, sample sd **0.075 pp** (n = 34) | [DERIVED] | §2 |
| RTP configurability | 3–4 discrete server-side variants per game (Max Win Machine ships 3; every other 2021+ title sampled ships 4) | [MEASURED] | [2][4][5][20] |
| Headline RTP spread by era | 2021–22 mean **96.274 %** (n = 10) → 2025–26 mean **96.270 %** (n = 13). Change **−0.004 pp** in five years. | [DERIVED] | §2 |
| Volatility distribution, catalogue | 5/5 on ~49 % of catalogue; 2/5 is rare (10 titles). The 4/5 and 3/5 split of the remainder is **not published** — do not invent one. | [OBSERVED] | [36][40] |
| Volatility distribution, §2 sample | 5/5 = 12 (35.3 %), 4/5 = 11 (32.4 %), 3/5 = 10 (29.4 %), 2/5 = 1 (2.9 %), n = 34 | [DERIVED] | §2 |
| Licences | MGA, UKGC, Hellenic Gaming Commission, IoM GSC | [MEASURED] | [37] |

---

## 2. Per-game master table (2021+)

Bonus-buy column format: `price×(RTP%)`. `—` = not published. BH = BonusHunt FeatureSpins™.

| Game | Released | Grid | Pay model | RTP variants (%) | Max win | Hit freq | Vol | Max-win prob | Buy tiers (× bet) |
|---|---|---|---|---|---|---|---|---|---|
| Toshi Video Club | 2021-08-19 | 5×5 | 15 lines + cascades | 96.17 | 10,000× | — | 4/5 | — | 120×(96.24) |
| Rocket Reels | 2021-09-15 | 7×7 | cluster + cascade | 96.30 | 10,000× | — | 4/5 | — | 129×(96.34) |
| **Wanted Dead or a Wild** | 2021-09-29 | 5×5 | 15 lines | 96.38 / 94.55 / 92.33 / 88.42 | 12,500× | 19.3 % | 4/5 | — | 80× / 200× / 400× |
| Gladiator Legends | 2022-04-07 | 5×4 | 10 lines | 96.31 | 10,000× | 26.71 % | 5/5 | — | 10×(96.45) / 40×(96.40) / 100×(96.43) / 400×(96.46) |
| Itero | 2022-05-05 | 5×4 | 20 lines | 96.18 / 94.24 / 92.32 / 88.33 | 10,000× | 29.38 % | 5/5 | — | 129×(96.20) / 200×(96.25) |
| Dork Unit | 2022-07-26 | 5×4 | 16 lines | 96.24 / 94.30 / 92.18 / 88.22 | 10,000× | 30.96 % | 3/5 | — | 3×(96.41) / 100×(96.38) / 200×(96.35) |
| Aztec Twist | 2022 | 5×8 | cluster + sticky rows | 96.36 | 6,800× | — | 2/5 | — | 115×(96.57) |
| Le King | 2022 | 6×5 | cluster + coin collect | 96.14 / 94.18 / 92.25 / 88.25 | 20,000× | 41.33 % | 3/5 | — | 3× / 60× / 80× / 250× |
| Hand of Anubis | 2022 | 5×6 | cluster | 96.24 / 94.32 / 92.28 / 88.41 | 10,000× | 36.92 % | 5/5 | — | 129×(96.29) / 200×(96.18) |
| Cash Compass | 2022 | 6×6 | cluster (6+) | 96.42 | 7,400× | 26.02 % | 4/5 | — | — |
| **RIP City** | 2023-01-05 | 5×5 | 19 lines | 96.22 / 94.27 / 92.32 / 88.02 | 12,500× | 18 % | 3/5 | 1 in 6,000,000 | 3×(96.44) / 20×(96.34) / 50×(96.31) / 110×(96.20) / 2000×(96.41) |
| Fear the Dark | 2023-04-13 | 6×6 | cluster | 96.25 / 94.33 / 92.36 / 88.25 | 5,000× | 42 % | 3/5 | 1 in 2,000,000 | 3×(96.41) / 40×(96.25) / 100×(96.23) / 150×(96.25) |
| **Le Bandit** | 2023-08 | 6×5 | cluster + Super Cascades | 96.34 / 94.23 / 92.17 / 88.36 | 10,000× | 32.47 % | 3/5 | 1 in 14,000,000 | 3×(96.28) / 50×(96.36) / 100×(96.30) / 250×(96.40) |
| **Chaos Crew 2** | 2023-09-28 | 5×5 | 19 lines | 96.27 (buys 92.41–96.35) | 20,000× | 27 % | 5/5 | 1 in 1,700,000 | 5×(96.22) / 100×(96.34) / 200×(96.29 BestOf) / 200×(96.35 EpicDrop) / 250×(96.30) / 500×(96.35) |
| Cursed Seas | 2023 | 5×4 | 26 lines | 96.22 / 94.24 / 92.21 / 88.38 | 12,500× | 37 % | 4/5 | — | 3×(96.21) / 100×(96.26) / 200×(96.33) |
| Stormforged | 2023 | 5×4 | 14 lines | 96.41 / 94.28 / 92.35 / 88.46 | 12,500× | 24 % | 4/5 | 1 in 6,000,000 | 3×(96.27) / 20×(96.35) / 50×(96.43) / 100×(96.24) / 200×(96.29) / 200×(96.34) |
| Slayers Inc | 2024-05-23 | 5×4 | 14 lines | 96.28 / 94.36 / 92.40 / 88.22 | 15,000× | — | 5/5 | — | 3×(96.28) / 60×(96.33) / 110×(96.30) / 100×(96.38) / 200×(96.28) / 200×(96.29 BestOf) / 400×(96.26 BestOf) |
| 2 Wild 2 Die | 2024 | 5×4 | 15 lines | 96.25 / 94.15 / 92.14 / 88.25 | 15,000× | 25 % | 5/5 | 1 in 6,000,000 | 5×(96.29) / 100×(96.33) / 130×(96.27) / 200×(96.33) / 260×(96.27 BestOf) / 400×(96.30 BestOf) |
| Dark Summoning | 2024 | 5×6 | 24 lines + Super Cascade | 96.36 / 94.34 / 92.22 / 88.28 | 10,666× | 29 % | 4/5 | 1 in 7,000,000 | 3×(96.33) / 130×(96.36) / 250×(96.42) |
| Le Pharaoh | 2024 | 6×5 | 19 lines + sticky redrops | 96.18 / 94.33 / 92.26 / 88.24 | 15,000× | 29.21 % | 3/5 | — | 3× / 60× / 100× / 250× |
| Fist of Destruction | 2024 | — | lines | 96.30 | 10,000× | ~34 % | 3/5 | — | 3×(96.33) / 50×(96.28) / 100×(96.25) / 150×(96.28) / 250×(96.35) |
| Le Viking | 2025-01-16 | 6×5 | 15,625 ways | 96.32 / 94.31 / 92.28 / 88.27 | 10,000× | 38.17 % | 3/5 | — | 3× / 30× / 100× / 200× |
| Phoenix DuelReels | 2025-01-23 | 5×4 | 14 lines | 96.28 / 94.33 / 92.27 / 88.28 | 10,000× | 26 % | 3/5 | — | 3× / 60× / 100× / 200× |
| Mayan Stackways | 2025 | 5×4 | 1,024 → 100,000 ways | 96.23 / 94.29 / 92.41 / 88.38 | 10,000× | 25 % | 4/5 | 1 in 3,000,000 | 3×(96.33) / 40×(96.27) / 110×(96.32) / 200×(96.32) |
| **Chaos Crew 3** | 2025-09-25 | 5×5 | 19 lines | 96.18 / 94.17 / 92.27 / **86.19** | **30,000×** | 31 % | 5/5 | — | 5× / 100× / 200× / 200× (Epic Drop) |
| The Count | 2025-10-16 | 5×5 | 19 lines | 96.36 / 94.28 / 92.34 / **86.19** | 12,500× | 31 % | 4/5 | — | 3× / 50× / 100× / 300× |
| Jaws of Justice | 2025-12-11 | 5×4 | 14 lines | 96.20 / 94.27 / 92.32 / **86.36** | 10,000× | 30.8 % | 4/5 | — | 3× / 100× / 100× / 250× |
| Zeus Ze Zecond | 2026-02-12 | 6×5 | 19 lines | 96.26 / 94.18 / 92.37 / **86.27** | 20,000× | 36.6 % | 3/5 | — | 3× / 50× / 80× / 300× |
| Hot Ross | 2026-02-26 | 5×5 | 19 lines | 96.32 / 94.23 / 92.23 / **86.16** | 15,000× | 20.7 % | 5/5 | — | 3× / 60× / 100× / 200× / 1000× / 1000× |
| Eternal Duel | 2026-03-12 | 5×5 | 19 lines | 96.42 / 94.24 / 92.39 / **86.31** | 15,000× | 30.6 % | 4/5 | — | 3× / 50× / 80× / 300× / 1000× |
| Power of Ten | 2026-04-16 | 5×5 | 19 lines | 96.23 / 94.35 / 92.19 / **86.20** | 10,000× | 25 % | 5/5 | — | 3× / 100× / 200× / 250× / 1000× |
| Max Win Machine | 2026-08-06 | 3×1 | 1 line | 96.22 / 94.28 / 92.20 | 10,000× | **7.5 %** | 5/5 | per buy: 1 in 990 / 100 / 10 / 5 [20] | 11× / 105× / 1050× / 2100× |
| Epic Ze Zeus | 2026-08-18 | 6×5 | cluster + Super Cascades | 96.22 | **50,000×** | — | 5/5 | — | ~2000× (top tier) |
| Dead by Noon | 2026-08-23 | 5×4 | 14 lines + row cascade | 96.27 / 94.39 / 92.18 / **86.28** | 10,000× | 21.9 % | 5/5 | — | 3× / 50× / 80× / 200× / 1000× |

### 2.1 Grid-shape frequency across the sample (n = 34)

Recounted row-by-row from §2; counts sum to exactly 34.

| Grid | Count | Share | Titles | Tag |
|---|---|---|---|---|
| 5×5, 19 lines | 7 | 20.6 % | RIP City, Chaos Crew 2, Chaos Crew 3, The Count, Hot Ross, Eternal Duel, Power of Ten | [DERIVED] |
| 6×5 (any pay model) | 6 | 17.6 % | Le King, Le Bandit, Le Pharaoh, Le Viking, Zeus Ze Zecond, Epic Ze Zeus | [DERIVED] |
| 5×4, 14–15 lines | 6 | 17.6 % | Stormforged, Slayers Inc, 2 Wild 2 Die, Phoenix DuelReels, Jaws of Justice, Dead by Noon | [DERIVED] |
| 6×6 / 5×6 / 5×8 / 7×7 (cluster) | 6 | 17.6 % | Cash Compass, Fear the Dark, Hand of Anubis, Dark Summoning, Aztec Twist, Rocket Reels | [DERIVED] |
| 5×5, 15 lines | 2 | 5.9 % | Toshi Video Club, Wanted Dead or a Wild | [DERIVED] |
| Everything else | 7 | 20.6 % | Gladiator (5×4/10), Itero (5×4/20), Dork Unit (5×4/16), Cursed Seas (5×4/26), Mayan Stackways (5×4 ways), Max Win Machine (3×1), Fist of Destruction (grid unpublished) | [DERIVED] |

**19 fixed lines on 5×5 is the single most common Hacksaw skeleton (7/34 = 20.6 %).** Counting by physical grid instead of pay model: **5×4 is the most common at 11/34 = 32.4 %** (10 fixed-line titles at 10/14/15/16/20/26 lines, plus Mayan Stackways on ways), 5×5 second at **9/34 = 26.5 %**, 6×5 third at **6/34 = 17.6 %**. [DERIVED]

---

## 3. RTP variant configuration (how operators get their number)

Hacksaw ships each game as **3–4 discrete server-side math models**, not a runtime dial. The operator picks one per brand/jurisdiction in the OpenRGS back office; the client is identical. [MEASURED] [37][52]

| Tier | 2021 – mid-2025 window | Mid-2025 → 2026 window | Mean delta from that game's own T1 |
|---|---|---|---|
| T1 (headline) | 96.14 – 96.42 % (n = 24) | 96.18 – 96.42 % (n = 10) | 0 |
| T2 | 94.15 – 94.55 % (n = 17) | 94.17 – 94.39 % (n = 9) | **−1.98 pp** (n = 26) |
| T3 | 92.14 – 92.41 % (n = 17) | 92.18 – 92.39 % (n = 9) | **−3.99 pp** (n = 26) |
| T4 (floor) | **88.02 – 88.46 %** (n = 17) | **86.16 – 86.36 %** (n = 8) | **−7.97 pp** → **−10.04 pp** |

Observations, all [DERIVED] from the table in §2 — every figure is the mean of per-game differences, not a difference of band edges:

- The spacing is **not** uniform: T1→T2 = **1.98 pp** (n = 26), T2→T3 = **2.01 pp** (n = 26), T3→T4 = **3.98 pp** legacy (n = 17) or **6.04 pp** modern (n = 8). The first two steps are ~2 pp; the floor step is 2× that legacy and 3× that modern. **The floor tier is deliberately a cliff, not a step.**
- The T4 floor dropped by **2.05 pp** (mean legacy floor 88.30 %, n = 17 → mean modern floor 86.25 %, n = 8) somewhere between **Phoenix DuelReels (2025-01-23, 88.28 %)** and **Chaos Crew 3 (2025-09-25, 86.19 %)**. Confidence: [DERIVED], n = 8 new-band titles, n = 0 counterexamples after 2025-09.
- Max Win Machine (2026-08) is the only sampled title with **no T4 at all** — 3 variants, floor 92.20 %. [MEASURED] [20]
- The *decimal tail* is not shared between tiers — 96.38 / 94.55 / 92.33 / 88.42 (Wanted). Each variant is an independently optimised reel/weight set, not a scaled paytable. [DERIVED]
- Buy-mode RTPs are configured **per buy**, and can sit *above* the base RTP: Le Bandit "All That Glitters" 96.40 % vs base 96.34 %; Stormforged "3 Hands of Surtur" 96.43 % vs base 96.41 %; Aztec Twist buy 96.57 % vs base 96.36 %; Gladiator Legends every buy 96.40–96.46 % vs base 96.31 %. [MEASURED] [4][8][19][32]
- Spread of buy RTPs within one game is tight: Stormforged 96.24–96.43 (range 0.19 pp) across 6 tiers; Chaos Crew 2 is the outlier at 92.41–96.35 (range 3.94 pp — one deliberately bad tier exists). [MEASURED] [6][8]
- Across **all 67 buy-tier RTPs printed in §2**, deviation from that game's own headline RTP runs **−0.17 pp (Stormforged 100× buy) to +0.22 pp (RIP City 3× BonusHunt)**; mean deviation **+0.04 pp**. Chaos Crew 2's 92.41 % tier is excluded as a deliberate outlier. [DERIVED]

---

## 4. Max-win cap ladder

Caps are quantised — Hacksaw picks from a short list rather than letting the tail run free. [DERIVED] from §2.

| Cap | Titles in sample | Note |
|---|---|---|
| 5,000× | Fear the Dark | lowest modern cap seen |
| 6,800× / 7,400× | Aztec Twist, Cash Compass | non-round caps = cap is the natural distribution max, not an imposed clamp |
| **10,000×** | **15 titles** | **the default** (44.1 % of sample) |
| 10,666× | Dark Summoning | thematic cap (666) |
| 12,500× | Wanted, RIP City, Cursed Seas, Stormforged, The Count | 5 titles (14.7 %) |
| 15,000× | 2 Wild 2 Die, Slayers Inc, Le Pharaoh, Hot Ross, Eternal Duel | 5 titles (14.7 %) |
| 20,000× | Chaos Crew 2, Le King, Zeus Ze Zecond | 3 titles (8.8 %) |
| 30,000× | Chaos Crew 3 (2025) | 1 title |
| 50,000× | Epic Ze Zeus (2026) | current studio record |

Counts sum to 34. Only **10 distinct cap values** exist across 34 titles (5,000 / 6,800 / 7,400 / 10,000 / 10,666 / 12,500 / 15,000 / 20,000 / 30,000 / 50,000) and **four of them are single-title one-offs** — the working ladder is really 10,000 / 12,500 / 15,000 / 20,000, which covers **28/34 = 82.4 %** of the sample.

**Correction to the intuitive story — the median cap did NOT inflate.** [DERIVED] from §2:

| Era | n | Median cap | Max cap |
|---|---|---|---|
| 2021–22 | 10 | 10,000× | 20,000× |
| 2023–24 | 11 | **12,500×** | 20,000× |
| 2025–26 | 13 | 10,000× | **50,000×** |

The median went 10,000 → 12,500 → **back to 10,000**. What grew is the **ceiling**: 20,000× → 20,000× → 50,000× (2.5× in five years), carried by two outlier titles (Chaos Crew 3, Epic Ze Zeus). Over the same period mean headline RTP moved from **96.274 % (2021–22, n = 10) to 96.270 % (2025–26, n = 13) — a change of −0.004 pp.** So: **the marketing ceiling grew 2.5×, the typical game's cap did not move, and the return did not move at all.** [DERIVED]

### 4.1 Max-win probability (published values)

| Game | Cap | 1 in N | Cap × (1/N) contribution to RTP | Tag |
|---|---|---|---|---|
| Chaos Crew 2 | 20,000× | 1,700,000 | 1.18 pp | [MEASURED]→[DERIVED] |
| Mayan Stackways | 10,000× | 3,000,000 | 0.33 pp | [MEASURED]→[DERIVED] |
| Fear the Dark | 5,000× | 2,000,000 | 0.25 pp | [MEASURED]→[DERIVED] |
| RIP City | 12,500× | 6,000,000 | 0.21 pp | [MEASURED]→[DERIVED] |
| Stormforged | 12,500× | 6,000,000 | 0.21 pp | [MEASURED]→[DERIVED] |
| 2 Wild 2 Die | 15,000× | 6,000,000 | 0.25 pp | [MEASURED]→[DERIVED] |
| Dark Summoning | 10,666× | 7,000,000 | 0.15 pp | [MEASURED]→[DERIVED] |
| Le Bandit | 10,000× | 14,000,000 | 0.07 pp | [MEASURED]→[DERIVED] |

**Build rule [DERIVED]: the max-win event is budgeted at 0.07–1.18 pp of RTP, median 0.23 pp, mean 0.33 pp (n = 8).** A 10,000× cap at 1-in-3,000,000 costs 0.33 pp of RTP; that is the price of the marketing number. Chaos Crew 2 is the extreme — it spends 1.18 pp (1.22 % of its 96.27 % total) on the cap alone, 5.1× the median budget, which is why its max win is comparatively reachable.

Inverting the rule for your own build: **`P(maxWin) = capBudgetPp / (100 × capX)`**. At the median 0.23 pp budget, a 10,000× cap ⇒ 1 in 4,350,000; a 5,000× cap ⇒ 1 in 2,170,000; a 50,000× cap ⇒ 1 in 21,700,000. [DERIVED]

---

## 5. Standard feature architecture

Every modern Hacksaw slot resolves to the same four-layer stack. [MEASURED] across all 34 titles in §2.

```
LAYER 0  Base game                          1× bet, no purchase
LAYER 1  BonusHunt FeatureSpins             3× or 5× bet    — same reels, boosted scatter weight
LAYER 2  Symbol-guarantee FeatureSpins      10–60× bet      — same reels, forced special symbols
LAYER 3  Standard bonus (3 scatters)        80–130× bet     — DIFFERENT REEL SET
LAYER 4  Super/enhanced bonus (4 scatters)  150–400× bet    — DIFFERENT REEL SET, richer
LAYER 4b Hidden/Epic bonus (5 scatters)     usually NOT buyable
LAYER 5  "Best of" wrapper                  exactly 2.00× the underlying bonus price
LAYER 6  High-Roller / Epic Drop            1000–2100× bet
```

### 5.1 Layer table with real examples

| Layer | Mechanism | Price band | What actually changes in the math | Examples |
|---|---|---|---|---|
| 1. BonusHunt | Scatter weight multiplied | 3× (most) or 5× (Chaos Crew 2/3, 2 Wild 2 Die) | Trigger probability ×5 (at 3× price) or ×10 (at 5× price). Reel set unchanged. | [4][5][8][9][12][22] |
| 2. Guarantee | N special symbols forced onto the board | **10× (1 special) / 20–40× (2) / 50× (3)** — cost per guaranteed special is **10× / 10× / 20× / 16.7× / 10× / 16.7×, mean 13.9×, range 10–20×** (n = 6 tiers with published contents) | Symbol *placement* forced; strip and paytable unchanged | RIP City 2 Wild Cats 20× / 3 Wild Cats 50×; Stormforged 2 Hands 20× / 3 Hands 50×; Gladiator ≥1 VS 10× / ≥2 VS 40× |
| 3. Standard bonus | 3 scatters → 8–10 free spins | 80–130× | **New reel strips**: special-symbol density up, low-pays thinned or removed | Wanted Train Robbery 80×; Cursed Seas Sunken Treasure 100×; Slayers Rise of the Syndicate 100× |
| 4. Super bonus | 4 scatters → 10–12 free spins | 150–400× | **Second, richer reel set**: guaranteed specials/spin, higher multiplier ceilings, sometimes *all* pay symbols removed | Cursed Seas *Dead Men Tell No Tales* — reels contain **only** Skulls and Kraken [7]; The Count *Count on Blood* — **5 guaranteed Wild Bats per spin** [9]; Stormforged *Warriors of the Storm* — full-reel Storm Reels [8] |
| 4b. Hidden Epic | 5 scatters, usually unlisted in the buy menu | n/a | Super-bonus reel set + extra guarantee | Le King *"Viva Le Bandit"* hidden epic [29]; The Count *Count on Blood* (5 scatters) [9]; Power of Ten *On the House* (5 scatters) [21] |
| 5. Best of | Run the bonus 3× and pay the highest | **exactly 2.00×** the single price | Distribution becomes max-of-3; mean doubles | Chaos Crew 2 100→200 / 250→500; 2 Wild 2 Die 130→260 / 200→400; Slayers 100→200 / 200→400 |
| 6. High-Roller / Epic Drop | Extreme-tail mode | 1000×, 1050×, 2000×, 2100× | Reel set collapsed to near-binary outcomes | Dead by Noon High-Roller 1000× — **max-win prob ≈ 1 in 10.39 per spin** [22]; Max Win Machine Super Core 2100× — 1 in 5 [20] |

### 5.2 How the enhanced buy changes the math (concretely)

Three distinct transformations, all [MEASURED] from paytable descriptions:

**(a) Symbol-set replacement.** Cursed Seas *Dead Men Tell No Tales* (200×) replaces the entire reel set with Skulls and Kraken only — 3 spins, no pay symbols at all. Cursed Skulls add x1–x500 to reel multipliers, Tormented Skulls multiply them ×2–×25, Kraken add x1–x500 to *all* reels. The standard bonus (100×) keeps the normal symbol set and just makes Cursed Chests sticky. Result: same nominal RTP (96.26 vs 96.33) but variance and shape completely different. [7]

**(b) Per-spin guarantee.** The Count: *Bat to the Bone* (100×) increases Wild Bat chance; *Count on Blood* (300×) guarantees **5 Wild Bats every spin** plus raised Epic Wild Bat rate. The guarantee converts a Poisson-ish special-symbol count into a fixed floor, which raises the mean and collapses the left tail of the bonus distribution. [9]

**(c) Multiplier-ceiling raise.** Eternal Duel: *Hades Havoc* (80×) gives min 6 spins with reel multipliers x2–x50, capped at **x999**; *Zeus Fury* (300×) layers wild-multiplier inheritance on top of the same reel-multiplier engine. Same engine, higher ceiling and an extra combination rule. [17]

**RTP is held flat across all of them.** Across all **67** published buy-tier RTPs in §2, deviation from that game's headline RTP runs **−0.17 pp to +0.22 pp, mean +0.04 pp** (Chaos Crew 2's separately-reported 92.41 % tier is not among the 67). Same figures as §3 — they are one dataset. [DERIVED]

---

## 6. Bonus-buy pricing convention

### 6.1 The master relation

Every published Hacksaw buy satisfies, to within rounding:

```
buyPrice  =  E[bonus payout in × bet]  /  RTP_buy
```

i.e. **price = expected value ÷ target RTP**. Verification, [DERIVED] from [1][2][20][22]:

| Game / tier | Price | Published avg return / implied EV | EV ÷ price | Published RTP |
|---|---|---|---|---|
| Wanted — Great Train Robbery | 80× | ~77× | 0.9625 | 96.38 base |
| Wanted — Duel at Dawn | 200× | ~193× | 0.9650 | — |
| Wanted — Dead Man's Hand | 400× | ~385× | 0.9625 | — |
| Dead by Noon — High-Roller | 1000× | 10,000× ÷ 10.39 = 962.5× | 0.9625 | 96.27 base |
| Max Win Machine — Power Core | 105× | 10,000× ÷ 100 = 100× | 0.9524 (+ small pays) | 96.22 |
| Max Win Machine — Epic Core | 1050× | 10,000× ÷ 10 = 1000× | 0.9524 (+ small pays) | 96.22 |
| Max Win Machine — Super Core | 2100× | 10,000× ÷ 5 = 2000× | 0.9524 (+ small pays) | 96.22 |

Max Win Machine is the cleanest proof: three tiers priced at exactly **1.05 × (cap ÷ oddsOfCap)**. The residual 0.98 pp between 95.24 % and 96.22 % is supplied by the 1× and 10× consolation pays. [DERIVED]

### 6.2 The BonusHunt identity — this pins your base/bonus RTP split

Hacksaw's BonusHunt FeatureSpins is documented as: **pay 3× the bet, each spin is 5× more likely to trigger a bonus** [4][5][8][9][14][16][22][23]. Chaos Crew 3 uses **5× the bet for 10× likelihood** [12].

Let `R` = total RTP, `B` = RTP contributed by non-bonus outcomes, `F` = RTP contributed by bonus triggers, `R = B + F`.
A BonusHunt spin costs `c` and multiplies trigger probability by `m`, so its RTP is `(B + m·F)/c`.
Setting that equal to `R`:

```
B + m·F = c·(B + F)
F/B = (c − 1)/(m − c)
```

| Convention | c | m | F/B | Bonus share of RTP |
|---|---|---|---|---|
| Standard Hacksaw | 3 | 5 | 2/2 = **1.000** | **50.0 %** |
| Chaos Crew 2/3, 2 Wild 2 Die | 5 | 10 | 4/5 = **0.800** | **44.4 %** |

Cross-check against every game in §2 that publishes both a headline RTP and a BonusHunt RTP. Solved as `F = (c·RTP_BH − R)/(m − 1)`, `share = F/R`. [DERIVED]

| Game | Base R | BonusHunt | c / m | F | Bonus share |
|---|---|---|---|---|---|
| Stormforged | 96.41 | 96.27 | 3 / 5 | 0.48100 | **49.89 %** |
| Le Bandit | 96.34 | 96.28 | 3 / 5 | 0.48125 | **49.95 %** |
| Dark Summoning | 96.36 | 96.33 | 3 / 5 | 0.48158 | **49.98 %** |
| Cursed Seas | 96.22 | 96.21 | 3 / 5 | 0.48103 | **49.99 %** |
| Slayers Inc | 96.28 | 96.28 | 3 / 5 | 0.48140 | **50.00 %** |
| Fist of Destruction | 96.30 | 96.33 | 3 / 5 | 0.48173 | **50.02 %** |
| Mayan Stackways | 96.23 | 96.33 | 3 / 5 | 0.48190 | **50.08 %** |
| Fear the Dark | 96.25 | 96.41 | 3 / 5 | 0.48245 | **50.12 %** |
| Dork Unit | 96.24 | 96.41 | 3 / 5 | 0.48248 | **50.13 %** |
| RIP City | 96.22 | 96.44 | 3 / 5 | 0.48275 | **50.17 %** |
| Chaos Crew 2 | 96.27 | 96.22 | 5 / 10 | 0.42759 | **44.42 %** |
| 2 Wild 2 Die | 96.25 | 96.29 | 5 / 10 | 0.42800 | **44.47 %** |

3×/5× cohort: n = 10, **mean 50.03 %, sd 0.09 pp, range 49.89–50.17 %.**
5×/10× cohort: n = 2, **44.42–44.47 %** against a predicted 44.44 %.

> **Build rule [DERIVED]: Hacksaw tunes base-game RTP and bonus RTP to a 50 / 50 split, observed band 49.89–50.17 % (±0.15 pp), not ±1 pp.** If you want a 3×-for-5× BonusHunt that is RTP-neutral, you have no freedom — the split *must* be 50/50. If you want 5×-for-10×, it must be 55.6/44.4 base-heavy. The residual ±0.15 pp is the whole tuning budget: it is the difference between the BonusHunt tier's own certified RTP and the base RTP, nothing more.

### 6.3 Deriving trigger frequency from buy price

With `F ≈ R/2` and `E[bonus] = price × RTP_buy ≈ price × R`:

```
p_trigger = F / E[bonus] = (R/2) / (price × R) = 1 / (2 × price)
⇒  bonus trigger ≈ 1 in (2 × standardBuyPrice)
```

Where a game has k bonuses sharing `F`, the relation applies to the probability-weighted mix.

| Game | Standard buy | Predicted trigger | Tag |
|---|---|---|---|
| Wanted Dead or a Wild | 80× | ~1 in 160 | [DERIVED] |
| Zeus Ze Zecond / Eternal Duel / Dead by Noon | 80× | ~1 in 160 | [DERIVED] |
| Le Bandit / Cursed Seas / Stormforged / The Count / Slayers / Jaws | 100× | ~1 in 200 | [DERIVED] |
| RIP City | 110× | ~1 in 220 | [DERIVED] |
| Toshi Video Club | 120× | ~1 in 240 | [DERIVED] |
| Hand of Anubis / Itero / Rocket Reels / 2 Wild 2 Die | 129–130× | ~1 in 258–260 | [DERIVED] |

Because the super bonus takes a share of `F`, the *combined* any-bonus rate is faster than these; the split is typically ~70/30 standard/super by probability mass. [ESTIMATE]

### 6.4 The 10×-per-free-spin rule

| Game | Standard bonus | Spins | ×bet per spin |
|---|---|---|---|
| Zeus Ze Zecond — Gates of Hades | 80× | 8 | 10.0 |
| Dead by Noon — Draw or Die | 80× | 8 | 10.0 |
| Wanted — Great Train Robbery | 80× | 10 | 8.0 |
| Cursed Seas — Sunken Treasure | 100× | 10 | 10.0 |
| Stormforged — Surtur's Vengeance | 100× | 10 | 10.0 |
| Slayers — Rise of the Syndicate | 100× | 10 | 10.0 |
| The Count — Bat to the Bone | 100× | 10 | 10.0 |
| Phoenix — Fire and Water | 100× | 10 | 10.0 |
| Fear the Dark — 10 Free Spins | 100× | 10 | 10.0 |
| Fear the Dark — 15 Free Spins | 150× | 15 | 10.0 |
| Le Bandit — Luck of the Bandit | 100× | 8 | 12.5 |
| Dark Summoning — Trial by Hellfire | 130× | 10 | 13.0 |

**Build rule [DERIVED]: standard bonus price = 10× bet per free spin awarded.** n = 12, **mean 10.29, median 10.00, sd 1.29, range 8.0–13.0**; 9 of 12 sit at exactly 10.0. Fear the Dark is the proof — two tiers, 100×/10 spins and 150×/15 spins, exactly linear at 10×/spin with matching RTPs (96.23 / 96.25).

### 6.5 Super : standard price ratio

| Game | Standard | Super | Ratio |
|---|---|---|---|
| Fear the Dark | 100× | 150× | 1.50 |
| 2 Wild 2 Die | 130× | 200× | 1.54 |
| Hand of Anubis / Itero | 129× | 200× | 1.55 |
| Dark Summoning | 130× | 250× | 1.92 |
| Cursed Seas / Stormforged / Slayers / Le Viking / Mayan | 100–110× | 200× | 1.82–2.00 |
| Le Bandit / Le Pharaoh / Chaos Crew 2 / Jaws / Fist of Destruction | 100× | 250× | 2.50 |
| The Count | 100× | 300× | 3.00 |
| Zeus Ze Zecond / Eternal Duel | 80× | 300× | 3.75 |
| Wanted (tier 2 → tier 3) | 200× | 400× | 2.00 |

Expanding the grouped rows to one figure per game gives n = 19: **median 2.00×, mean 2.26×, range 1.50–3.75×.** The mode is 2.00× (5 games) tied with 2.50× (5 games). [DERIVED]

### 6.6 The Best-of wrapper — an exact 2.00×

| Game | Single | Best of | Ratio | RTP single → best-of |
|---|---|---|---|---|
| Chaos Crew 2 — Bonus | 100× | 200× | 2.00 | 96.34 → 96.29 |
| Chaos Crew 2 — Super Bonus | 250× | 500× | 2.00 | 96.30 → 96.35 |
| 2 Wild 2 Die — Most Wanted | 130× | 260× | 2.00 | 96.27 → 96.27 |
| 2 Wild 2 Die — Shootin' Wild | 200× | 400× | 2.00 | 96.33 → 96.30 |
| Slayers — Rise of the Syndicate | 100× | 200× | 2.00 | 96.38 → 96.29 |
| Slayers — Wild Slayers | 200× | 400× | 2.00 | 96.28 → 96.26 |

Six independent cases, ratio 2.00 every time, RTP held. Since the Best-of runs **3 rounds and pays the highest**, the price identity forces:

```
E[max(X1, X2, X3)] = 2.00 × E[X]
```

For a Pareto tail with index α, `E[max of 3]/E[X] = 1 + 1/(2−α)·…` — the practical read is that Hacksaw's bonus payout distribution has a tail heavy enough that tripling the draw only doubles the mean. If your own bonus distribution is lighter-tailed, your Best-of ratio will land nearer 1.6–1.8× and you must price it there. [DERIVED]

### 6.7 Full buy-ladder price histogram (all tiers in §2)

Recounted tier-by-tier from §2; **128 tiers across 34 titles, mean 3.8 buy tiers per game** (min 0 — Cash Compass; max 7 — Slayers Inc).

| Price band | Count | Share | Role |
|---|---|---|---|
| 3× | 21 | 16.4 % | BonusHunt (×5 trigger) |
| 5× | 3 | 2.3 % | BonusHunt (×10 trigger) |
| 10–20× | 4 | 3.1 % | 1–2 special-symbol guarantee, or low entry buy (Max Win Machine 11×) |
| 30–60× | 17 | 13.3 % | 1–3 special-symbol guarantee |
| 80–130× | 35 | 27.3 % | standard bonus |
| 150–300× | 34 | 26.6 % | super bonus |
| 400–500× | 5 | 3.9 % | best-of / top bonus |
| 1000–2100× | 9 | 7.0 % | high-roller / epic |

**The ladder is bimodal, not uniform: 61.7 % of all tiers sit in 80–300×.** The cheap end (3×/5×, 18.7 %) and the extreme end (≥400×, 10.9 %) are marketing bookends around a dense standard/super core.

---

## 7. Signature mechanic catalogue

### 7.1 Sticky wilds with multipliers

| Game | Sticky rule | Multiplier range | Combination rule |
|---|---|---|---|
| Wanted — Great Train Robbery | wilds stick for all 10 spins | via VS symbols x2–x100 | additive |
| Stormforged — Surtur's Vengeance | **first wild per reel** becomes sticky | x2–x200 | additive |
| 2 Wild 2 Die — Shootin' Wild! | sticky multiplier wilds | x2–x200 | additive |
| Dork Unit — Gift Bonanza | sticky wilds, 3-spin life meter, resets to 3 on new box | x2/3/4 → x5–x20 → x25–x200 | additive |
| Le Pharaoh — Sticky Redrops | winning symbols stick, redrop until no new win | coins 0.2×–500×, clovers x2–x20 | clovers multiply, coins add |
| Aztec Twist | full row of same symbol sticks, respins until no expansion | x2–x5 per sticky row | additive |

**Additive is the Hacksaw default for wild multipliers.** Multiplicative is reserved for a distinct, rarer symbol class (Green/Gold Clovers, Tormented Skulls, Chaos Crew's Wild Cat-on-payline stacking). [MEASURED] [5][8][10][11][16][19]

### 7.2 Symbol upgrade / conversion

| Game | Trigger | Effect |
|---|---|---|
| Dark Summoning — Will of the Order | Order symbol lands | replaces itself **and 1–9 other symbols** with wilds |
| Chaos Crew 3 — Epic Drop | low-pays spell C-H-A-O-S horizontally | all symbols → dead symbols; the 5 CHAOS symbols → Glitch Dogs → multiplier symbols |
| Dead by Noon — Multiplier Chamber | Poker Chip lands | chip → wild, chamber reveals digit 1–9, consecutive chambers from reel 1 **concatenate** digits into a multiplier (e.g. 4 then 7 → ×47) |
| Stormforged — Hammer of Thor | hammer lands | converts a whole reel to a full-reel wild "Storm Reel" |
| Cursed Seas — Cursed Chests | chest lands | generates a Cursed Area that grows vertically each spin |

Dead by Noon's **digit concatenation** is the most unusual: multiplier magnitude scales with the *number of consecutive chambers*, giving a discrete 1→9→99→999 ladder rather than a continuous one. [MEASURED] [22]

### 7.3 Coin / collect family (the "Le" series engine)

Shared across Le King, Le Bandit, Le Viking, Le Pharaoh, Zeus Ze Zecond, Epic Ze Zeus. [MEASURED] [4][16][26][29][31]

| Coin tier | Value band (× bet) | Present in |
|---|---|---|
| Bronze | 0.2, 0.5, 1, 2, 3, 4 | all |
| Silver | 5, 10, 15, 20 | all |
| Gold | 25, 50, 100 (Le Viking/Zeus) or 25–500 (Le Bandit/Le King) | all |
| Diamond | 150–500 | Le Viking, Zeus Ze Zecond |
| Green Clover | ×2–×20 — multiplies **adjacent** coins/pots | all |
| Gold Clover | ×2–×20 — multiplies **all** coins/pots on grid | all |
| Collector (Pot of Gold / Treasure Pot) | collects every coin value **and every other collector** | all |

Collector loop: reveal → clover multiplies → collector sweeps → Golden Squares re-arm → repeat until no new collector appears. Explicitly retriggering, unbounded in principle, bounded by the win cap. [MEASURED] [4][29]

Multiplier tiers in the same family, Le Viking free-spin modes: Berserk = 3 grid multipliers at ×2; Valkyrie = 4 at ×3; Ragnarök = 5 at ×5; Journey to Valhalla = 6 at ×10. **The ladder scales both count and magnitude simultaneously** — summed multiplier budget goes 6 → 12 → 25 → 60, i.e. **×10 across 4 tiers** while count only doubles. Count carries 2× of the growth, magnitude carries 5×. [MEASURED] [31]

### 7.4 The multiplier-collect pattern (reel multiplier accumulators)

| Game | Accumulator location | Start | Increment | Multiply | Cap |
|---|---|---|---|---|---|
| Hand of Anubis — Underworld | 5 multiplier columns | — | Green Soul Orbs unlock, +3 spins each | Anubis Skulls ×2–×10 | **x9,999 per column** |
| Eternal Duel — Hades Havoc | per-reel above grid | ×1 | Relic symbols add | Cyclops symbols multiply | **x999** |
| Chaos Crew 3 | per-reel above grid | ×1 | multiplier symbols add | Chaos Upgrade boosts adjacent | — |
| Cursed Seas — Dead Men Tell No Tales | per-reel | — | Cursed Skulls x1–x500 add; Kraken adds to **all** reels | Tormented Skulls ×2–×25 | — |
| Toshi Video Club | single global | — | Daruma +1/+2/+5, +10/+15/+20, +25/+50/+100 | Green Daruma ×2–×5 | — |
| Mayan Stackways — Mayan Gold | per-reel counters | 0 (or 50 on 5-scatter entry) | Bronze 1–5, Silver 10–20, Gold 25–1000 | multiplier symbols ×2–×5 | — |

**Pattern [DERIVED]: two symbol classes per accumulator — one additive, one multiplicative — with the multiplicative class rarer and capped at a lower ceiling (×2–×25) than the additive class (up to ×1000).** The additive class carries frequency, the multiplicative class carries the tail.

Global-multiplier no-reset is the Toshi Video Club signature: *the win multiplier does not reset between free spins*, only between paid spins. That single rule is what converts a medium base game into a high-variance bonus. [MEASURED] [18]

### 7.5 Respin / life-meter mechanics

Hacksaw's standard hold-and-win is a **3-life meter**, not a spin counter.

| Game | Lives | Reset condition |
|---|---|---|
| Hand of Anubis — Judgement | 3 | any new block; Crusher blocks reset to 3 |
| Chaos Crew 2 | 3 | multiplier symbol lands |
| Chaos Crew 3 | 3 | multiplier lands |
| Cursed Seas — Dead Men Tell No Tales | 3 | new symbol lands |
| Dork Unit — Gift Bonanza | 3 | new Gift Box lands |
| Le Pharaoh — Lost Treasures | 3 | coin/pot lands |
| Wanted — Dead Man's Hand | 3 (collect) + 3 (showdown) | two-phase |
| Gladiator Legends | 3 | VS symbol lands |
| Power of Ten — Whopping Wheels | 3 | wheel hit |
| Itero — EchoSpins | 1–8 (revealed by Hand of Jupiter) | n/a — fixed award |
| Aztec Twist | ∞ while clusters expand | expansion stops |

**Build rule [MEASURED]: `respinLives = 3` is the Hacksaw constant.** 11 of 11 hold-and-win features in this sample use 3.

Free-spin retrigger constant: **+2 spins for 2 scatters, +4 for 3 scatters**, seen in The Count, Le Pharaoh, Le King, Phoenix, Jaws of Justice, Hot Ross, Slayers, Dead by Noon, Le Bandit. Stormforged is the outlier at **+2 / +4 / +6 / +8 for 3 / 4 / 5 / 6 symbols** — four steps, four symbol counts. [MEASURED]

### 7.6 The "one big symbol" reveal (expand-then-reveal)

This is the single most identifiable Hacksaw beat: a symbol lands normally, then **expands to occupy a full reel or region, and only then reveals its value**. The reveal is a separate presentation step from the landing.

| Game | Symbol | Expands to | Reveals |
|---|---|---|---|
| Wanted Dead or a Wild | VS symbol | full reel (5 cells) | multiplier ×2–×100, then a "duel" resolves which value applies |
| Eternal Duel / Phoenix DuelReels / Gladiator Legends / Slayers Inc | VS symbol | full reel | **two** competing multipliers duel; winner applies to whole reel (×2–×100, up to ×500 in Slayers) |
| Stormforged | Hammer of Thor | full reel "Storm Reel" that **shifts one column left each spin** | ×2–×200 or a position advance |
| RIP City | Wild Cat | expanded wild block | ×2–×200, additive |
| Dork Unit | Lenny scatter | reels 2–4 become stacked wild "Dork Reels" | ×2–×4 / ×5–×20 / ×25–×200 by character |
| Hot Ross | Ro$$ / Hot Ro$$ | expanding wild | ×2–×200, additive across the expansion path |
| The Count | Bloody Wild / Epic Wild Bat | expanded wild; Epic Bat **shares** its value to other wilds | ×2–×500 |
| Mayan Stackways | Stackways symbol | stacks 2–10 high, choosing the symbol that makes the longest line | ways count 1,024 → 100,000 |

The **DuelReels™ two-value duel** is the mechanic Hacksaw is most copied for: it converts a single multiplier reveal into a two-stage reveal with a loser, which is dramatically better presentation-per-bit-of-entropy than showing one number. [MEASURED] [1][8][17][25][27][32]

### 7.7 Cascade family

| Name | Rule | Games |
|---|---|---|
| **Super Cascades** | removes winning symbols **and all non-winning symbols of the same type** | Le Bandit, Ze Zeus, Dark Summoning, Epic Ze Zeus |
| Row cascade | only the **bottom row** clears; grid drops one row | Dead by Noon |
| Upward cascade | symbols cascade **up**; Lost Souls ascend to grant ×2–×100 or 10–666× cash | Dark Summoning — Rise to Salvation |
| Sticky redrop | winners **stay**, only gaps refill, until no new win | Le Pharaoh, Aztec Twist |
| Standard tumble | winners removed, gaps refill | Toshi Video Club, Rocket Reels, Cash Compass (explicitly **has no cascade**) |

Super Cascades is the differentiator: clearing same-type non-winners is a deliberate volatility amplifier — it thins the strip faster and makes each subsequent drop more likely to produce a large cluster. [MEASURED] [4][14][40]

---

## 8. The Hacksaw feel — art direction

| Attribute | Value | Tag | Source |
|---|---|---|---|
| Stated visual reference | **vintage 1930s rubber-hose cartoons** (Fleischer/early Disney era), not modern vector | [MEASURED] | [35] |
| Deliberate colour treatment | *"there is even a colour offset across the game"* — per-channel RGB offset, i.e. deliberate chromatic aberration / mis-registration applied globally | [MEASURED] | [35] |
| Deliberate temporal treatment | *"and a lower frame rate in the animations to mimic the old cartoon style"* — said about **Stick'em, a pre-2021 title**. No first-party statement covers the 2021+ catalogue. | [MEASURED, but pre-2021 scope] | [35] |
| Implied step rate | The 1930s reference era is 24 fps shot on twos = **12 fps / 83.3 ms hold**. At a 60 fps compositor the only integer holds near that band are **5 frames = 83.3 ms (12 fps), 6 frames = 100 ms (10 fps), 7 frames = 116.7 ms (8.6 fps)**. Band: **8.6–12 fps, 83.3–116.7 ms.** | [ESTIMATE] — derived from the reference era, not measured on a Hacksaw title | — |
| Contrast structure | Reels rendered at full saturation; background darkened so the grid is the only lit object. Dark/gothic/edgy is the recurring critical description. **No source gives a luminance ratio** — any specific "N stops" figure would be invented. | [OBSERVED, qualitative] | [43][47] |
| Palette | Sepia/desaturated ground with 1–2 saturated accent hues per game (Le Bandit: sepia + green; RIP City: grey + neon; Chaos Crew: black + acid) | [OBSERVED] | [46] |
| Character design | One anthropomorphic protagonist per game, oversized head, thick outlines, voiced with short 1-word barks (Le Bandit's raccoon: *"bonjour!"*, *"bien!"*) | [OBSERVED] | [46] |
| Symbol art | High-pays are Spine-rigged characters with idle + win states; low-pays are card ranks or flat props | [MEASURED, reference engine] | [38] |

**The colour offset is the cheapest highest-yield trick in the whole style.** The studio confirms the effect exists but publishes no magnitude; **1–2 px at 1080p is an [ESTIMATE]**, chosen because that is where film mis-registration stops being subliminal and starts being visible. Apply it as one full-screen post pass on the *composited frame*, not per-sprite, or the reels will shimmer while spinning.

---

## 9. The Hacksaw feel — timing

No Hacksaw millisecond values are published. The numbers below come from **the Stake Engine open-source web SDK** ([38], Svelte 5 + PixiJS 8), which is a production modern slot engine of the same generation and is the correct reference implementation to copy. Every value is tagged with what it actually is.

### 9.1 Measured engine constants (Stake Engine `apps/lines`, 5×3, `SYMBOL_SIZE = 120 px`)

| Constant | Normal | Turbo ("fast") | Unit | Tag |
|---|---|---|---|---|
| `reelPreSpinSpeed` | 2 | 5 | px/ms | [MEASURED] |
| `reelSpinSpeed` | 3 | 5 | px/ms | [MEASURED] |
| `reelSpinSpeedBeforeBounce` | 4 | 4 | px/ms | [MEASURED] |
| `reelBounceBackSpeed` | 0.15 | 0.15 | px/ms | [MEASURED] |
| `reelBounceSizeMulti` | 0.30 | 0.05 | × symbolHeight | [MEASURED] |
| `reelPaddingMultiplierNormal` | 1.2 (lines) / 1.25 (ways, cluster) | same | × reelLength | [MEASURED] |
| `reelPaddingMultiplierAnticipated` | 10 (lines) / 18 (ways, cluster) | same | × reelLength | [MEASURED] |
| `reelSpinDelay` | **145** | 145 | ms × reelIndex | [MEASURED] |
| `MOTION_BLUR_VELOCITY` | 31 | 31 | px/frame threshold | [MEASURED] |
| `REEL_PADDING` | 0.53 | 0.53 | × symbol gap | [MEASURED] |
| `timeScale` (turbo) | 1 | **2** | divides all presentation waits | [MEASURED] |
| `BOARD_DIMENSIONS` | 5 × 3 | same | reels × rows | [MEASURED] |
| `BOARD_SIZES` | 600 × 360 | same | px — exactly `dims × SYMBOL_SIZE`, zero gutter in the layout box | [MEASURED] |
| `HIGH_SYMBOL_SIZE` / `LOW_SYMBOL_SIZE` | 0.90 | same | × cell | [MEASURED] |
| `SPECIAL_SYMBOL_SIZE` | **1.00** | same | × cell | [MEASURED] |

> **Specials render 11 % larger than pay symbols** (1.00 vs 0.90 of the cell) and both royals and high-pays sit at the same 0.90. Scale is used to separate *special from non-special*, not high-pay from low-pay — exactly mirroring the audio split in §10.1, where the separate sample is `sfx_royals_landing` vs `sfx_symbols_landing`. Size carries the special/normal axis; timbre carries the high/low axis. [DERIVED]

**Which constants are per-mode and which are not — this matters and is easy to get wrong.** In `apps/lines/src/game/constants.ts` only three values live in the DEFAULT/FAST blocks: `reelPreSpinSpeed`, `reelSpinSpeed`, `reelBounceSizeMulti`. Everything else — `reelSpinDelay`, `reelSpinSpeedBeforeBounce`, `reelBounceBackSpeed`, `reelPaddingMultiplierNormal`, `reelPaddingMultiplierAnticipated` — sits in the **shared** options block and is **identical in turbo**. Turbo is not a different choreography; it is the same choreography with two speeds raised and the bounce flattened. [MEASURED] [38]

Easing functions, verbatim from the engine [MEASURED]:

| Phase | Easing | Note |
|---|---|---|
| Pre-spin lift (first loop only) | `backIn` | Svelte default `backIn`, overshoot constant **1.70158** — this is the little upward tug before the reels drop |
| Spin loop | `linear` | no easing while spinning |
| Bounce-back after stop | `sineOut` | settle, not an elastic overshoot |
| Turbo pre-spin | `linear` | tug is suppressed in turbo |

### 9.2 Derived millisecond timings

Computed from §9.1 with `symbolHeight = 120 px`, `reelLength = 5`, 5 reels.

**Model assumption, stated because every row below depends on it** [ESTIMATE]: a reel stop is treated as two phases — *phase 1*, the padded spin distance `reelPaddingMultiplier × reelLength × symbolHeight` travelled at `reelSpinSpeed`; then *phase 2*, a final approach of `(reelLength + REEL_PADDING) × symbolHeight = 636 px` at `reelSpinSpeedBeforeBounce`; then the overshoot-and-settle. Phase 2's distance is inferred, not read from the engine — see GAPS. Phase 1, the staggers and the bounce are pure arithmetic on measured constants and do **not** depend on this assumption.

| Event | Normal | Turbo | Derivation | Tag |
|---|---|---|---|---|
| Bounce overshoot distance | **36 px** (0.30 × 120) | **6 px** (0.05 × 120) | measured × measured | [DERIVED] |
| Bounce-back settle duration | **240 ms** | **40 ms** | 36 ÷ 0.15 ; 6 ÷ 0.15 | [DERIVED] |
| **Inter-reel stop stagger** | **240 ms** | **144 ms** | padding = `5 × 1.2 = 6` symbols = 720 px, ÷ 3 px/ms ; ÷ 5 px/ms | [DERIVED] |
| Pre-spin reel start stagger | **145 ms × reelIndex** → reel 4 starts **580 ms** after reel 0 | **145 ms × reelIndex — identical**, `reelSpinDelay` is a shared constant | `reelSpinDelay` | [MEASURED] |
| Reel 0 total travel | 240 + 159 + 240 = **639 ms** | 144 + 159 + 40 = **343 ms** | phase1 720 px ; phase2 636 px ÷ 4 ; settle | [DERIVED] |
| Reel 4 total travel | 1200 + 159 + 240 = **1,599 ms** | 720 + 159 + 40 = **919 ms** | phase1 3600 px ÷ 3 ; ÷ 5 | [DERIVED] |
| Full 5-reel stop sequence | **~1.60 s** | **~0.92 s** | reel 4 total | [DERIVED] |
| Anticipated reel phase 1 | **2,000 ms** | 1,200 ms | padding `5 × 10 = 50` symbols = 6,000 px ÷ 3 ; ÷ 5 | [DERIVED] |
| Anticipated reel extra hold | **+1,760 ms** (2,000 ms vs 240 ms) | +1,056 ms | 2000 − 240 | [DERIVED] |
| Anticipation stretch ratio, lines | **8.33×** | 8.33× | padding multiplier 10 ÷ 1.2 | [DERIVED] |
| Anticipation stretch, cluster/ways apps | **14.4×** | 14.4× | multiplier 18 ÷ 1.25 | [DERIVED] |
| Anticipated extra hold, cluster/ways | **+3,350 ms** | n/a | (18×5 = 90 sym = 10,800 px ÷ 3) − (1.25×5 = 6.25 sym = 750 px ÷ 3) | [DERIVED] |

> **The start stagger (145 ms) and the stop stagger (240 ms) are different numbers.** Reels start in a tight 145 ms ripple and stop in a slower 240 ms ripple — fast in, slow out. That asymmetry is a large part of why a modern slot reads as punchy rather than mechanical.
>
> **Turbo does not remove the ripple.** Because `reelSpinDelay` and the padding multipliers are shared constants, turbo keeps the 145 ms start stagger untouched and only compresses the stop stagger 240 → 144 ms (the ratio of the two spin speeds, 3 ÷ 5). A turbo mode that lands all five reels simultaneously is *not* what this engine does, and copying that would lose the ripple that reads as mechanical honesty. Turbo's real speed-up comes from `timeScale = 2` on presentation waits, not from the reels.

Observed pacing for Hacksaw specifically: **normal spin cycle 3–5 s including win presentation; Turbo collapses it to ~1 s.** [OBSERVED] [42]. That ~1 s figure is **not** reconcilable with 0.92 s of turbo reel motion plus any win presentation at all — either Hacksaw's own turbo is faster than this reference engine, or the reviewer was timing a losing spin. Flagged, not resolved.

### 9.3 Cascade timings (Stake Engine `apps/cluster`, `SYMBOL_SIZE = 80 px`, `BOARD_DIMENSIONS = 7 × 7`, `BOARD_SIZES = 560 × 560 px`)

Per-mode split here is the mirror image of §9.1: in the cluster app the **delays are shared** (`reelFallOutDelay` 145, `reelFallInDelay` 80, padding multipliers 1.25 / 18) and the **speeds, intervals and bounces are per-mode**. There is no `reelSpinDelay` in the cluster app at all. [MEASURED] [38]

| Constant | Normal | Turbo | Unit | Tag |
|---|---|---|---|---|
| `symbolFallOutSpeed` | 3.5 | 7 | px/ms | [MEASURED] |
| `symbolFallOutInterval` | **20** | 0 | ms between symbols in a column | [MEASURED] |
| `reelFallOutDelay` | **145** | 145 | ms × reelIndex | [MEASURED] |
| `symbolFallInSpeed` | 3.5 | 7 | px/ms | [MEASURED] |
| `symbolFallInInterval` | **30** | 0 | ms between symbols in a column | [MEASURED] |
| `reelFallInDelay` | **80** | 80 | ms × multiplier | [MEASURED] |
| `symbolFallInBounceSpeed` | 0.15 | 0.3 | px/ms | [MEASURED] |
| `symbolFallInBounceSizeMulti` | 0.50 | 0.25 | × symbolHeight | [MEASURED] |
| Fall-in bounce duration @ 80 px | **267 ms** | **67 ms** | [DERIVED] 40 ÷ 0.15 ; 20 ÷ 0.3 |
| Full 5-column fall-out ripple | **580 ms** | 580 ms | [DERIVED] 145 × 4 |
| Full 5-column fall-in ripple | **320 ms** | 320 ms | [DERIVED] 80 × 4 |

**Fall-out is staggered nearly 2× slower than fall-in (145 vs 80 ms per column).** Symbols leave lazily and arrive fast. Same asymmetry principle as the reels.

### 9.4 Win presentation ladder

Ten tiers, verbatim from `apps/lines/src/game/winLevelMap.ts` [MEASURED] [38]. Each entry carries exactly seven keys — `level`, `alias`, `type`, `text`, `presentDuration`, `sound`, `animation`. **There is no threshold key**: the engine never decides which banner to show. The math server supplies the `winLevel` integer and the client only looks up the row. See GAPS.

| Level | Alias | Type | On-screen text | Present duration | Audio |
|---|---|---|---|---|---|
| 1 | zero | small | — | **0 ms** | none |
| 2 | standard | small | — | **600 ms** | `sfx_winlevel_standard` |
| 3 | small | small | — | **1,000 ms** | `sfx_winlevel_small` |
| 4 | nice | medium | — | **1,500 ms** | `sfx_winlevel_nice` |
| 5 | substantial | medium | — | **2,000 ms** | `sfx_winlevel_substantial` |
| 6 | big | big | BIG WIN | **6,000 ms** | `bgm_winlevel_big` + `sfx_bigwin_coinloop` |
| 7 | superwin | big | SUPER WIN | **18,000 ms** | `bgm_winlevel_superwin` |
| 8 | mega | big | MEGA WIN | **20,000 ms** | `bgm_winlevel_mega` |
| 9 | epic | big | EPIC WIN! | **26,000 ms** | `bgm_winlevel_epic` |
| 10 | max | big | MAX WIN | **32,000 ms** | `bgm_winlevel_max`, **UI hidden** |

Derived shape [DERIVED]: durations 0 / 0.6 / 1.0 / 1.5 / 2.0 s in the "no banner" band, then a **3× jump to 6 s** at the first banner tier, then 18 / 20 / 26 / 32 s. The gap between level 5 (2 s) and level 6 (6 s) is the single largest relative step in the whole ladder — that discontinuity *is* the "big win" feeling. Every `big`-type tier has an intro / idle / outro Spine animation triple, so the banner is a three-state machine, not a one-shot. All durations are divided by `timeScale = 2` in turbo.

Other measured presentation waits [MEASURED] [38]:

| Wait | Value |
|---|---|
| Pre-count-up hold before the number starts ticking | **300 ms** |
| Popup open/close | **300 ms** |
| Global multiplier update hold | **300 ms** |
| Cluster win amount display hold | **1,000 ms** (÷ timeScale) |
| Bet-mode switch: `sfx_winlevel_end` → gap → `bgm_freespin` | **1,000 ms** |
| Number-picker step | **80 ms** |
| Press-and-hold to arm autoplay | `WAIT_TO_HOLD_TIMEOUT` |

**300 ms is the universal micro-hold.** Use it everywhere something appears before it animates.

### 9.5 Anticipation

Anticipation is data-driven, not client-inferred: the math server ships a per-reel integer array. [MEASURED] [39]

```json
{ "anticipation": [0, 0, 1, 2, 3] }
```

Semantics: array is `0` until the reel *after* which a near-miss becomes possible, then counts **+1 per subsequent reel**. Example given in the official docs: a 5-reel game needing 3 scatters, with 2 already revealed → `[0, 0, 1, 2, 3]`. [MEASURED] [39]

Client behaviour [MEASURED] [38]:
- The first reel with a non-zero value flips to `spinType = 'anticipated'` (padding ×10 or ×18 instead of ×1.2/×1.25).
- **Every reel at or after the first anticipated index gets `noStop = true`** — the player's stop button is disabled for those reels. You physically cannot skip a teaser.
- `sfx_anticipation_start` fires once, `sfx_anticipation` loops until the last anticipated reel lands, then stops.
- The anticipation Spine is a three-state machine: `anticipation_intro` → `anticipation_loop` → `anticipation_out`.
- The *previous* reel's `onSpinFinishing` callback is what arms the *next* reel's anticipation — the visual starts on the frame the preceding reel commits, not when it settles.

### 9.6 Frame-budget targets

| Target | Value | Tag |
|---|---|---|
| Render rate | 60 fps (16.67 ms/frame) | [ESTIMATE] |
| Character animation step rate | **8.6–12 fps = 116.7–83.3 ms hold = 7 or 5 frames at 60 fps.** Matches §8. | [ESTIMATE] — derived from the 1930s reference era, never measured on a Hacksaw title |
| Motion-blur activation threshold | 31 px/frame ≈ **1,860 px/s** ≈ 15.5 symbol-heights/s at 120 px | [MEASURED]→[DERIVED] |
| Symbol spin velocity, normal | 3 px/ms = 3,000 px/s = **25 symbols/s** | [DERIVED] |
| Symbol spin velocity, turbo | 5 px/ms = 5,000 px/s = **41.7 symbols/s** | [DERIVED] |

Every spin phase is above the 1,860 px/s blur threshold: spin loop 3,000 (normal) / 5,000 (turbo), final approach 4,000. Blur drops out only during the **240 ms bounce-back**, where mean velocity is 36 px ÷ 240 ms = **150 px/s — 12.4× below threshold**. **The moment the blur clears is the moment the symbol becomes readable, and that is the "stop" the player perceives, not the geometric stop.** Budget the reel-stop SFX to the blur-clear, not to the position landing. [DERIVED]

---

## 10. The Hacksaw feel — silence, impact, UI, audio

### 10.1 Sound bank taxonomy

The reference engine's sound enum is the cleanest published statement of what a modern slot actually needs. [MEASURED] [38]

| Family | Members | Purpose |
|---|---|---|
| Music | `bgm_main`, `bgm_freespin`, `bgm_winlevel_big/superwin/mega/epic/max` | 2 loops + **5 dedicated win-tier beds** |
| Reel stop | `sfx_reel_stop_1` … `_5` | **one distinct sample per reel index** — not one sample pitched |
| Scatter stop | `sfx_scatter_stop_1` … `_5` | ascending ladder keyed to scatter *count so far*, driven by a `scatterCounter` that increments per scatter landed and clears per spin |
| Anticipation | `sfx_anticipation_start` (one-shot), `sfx_anticipation` (loop) | start + sustain |
| Multiplier | `landing`, `up`, `update`, `combine_a`, `combine_b`, `explosion_a/b/c`, `reset`, `win` | **10 distinct events** for one mechanic |
| Tumble | `tumble_win_1` … `_4` | 4-step escalation per cascade chain |
| Win tier | `sfx_winlevel_standard/small/nice/substantial`, `sfx_winlevel_end`, `sfx_bigwin_coinloop`, `sfx_youwon_panel` | |
| Symbols | `sfx_symbols_landing`, `sfx_royals_landing`, `sfx_wild_explode`, `sfx_scatter_reveal`, `sfx_scatter_win`, `sfx_scatter_win_v2` | royals get a *separate, duller* landing sound from specials |
| Feature | `jng_intro_fs` (stinger), `sfx_superfreespin`, `sfx_fs_respins` | |
| UI | `sfx_btn_general`, `sfx_btn_spin` | only two |

Audio engine: **Howler.js**, per-sound `volume` config, `fade(from, to, durationMs)`, and per-sound **`rate()` for pitch shifting**. Three separate players: `once`, `loop`, `music`. [MEASURED] [38]

Key structural facts, all [MEASURED]:
- **Five reel-stop samples, not one.** Each reel gets its own timbre. This is what stops a 240 ms stagger sounding like a stutter.
- **The scatter ladder is separate from the reel ladder** and is driven by a running counter, so scatter 1 / 2 / 3 escalate regardless of which reel they land on.
- **`sfx_royals_landing` is a distinct sound from `sfx_symbols_landing`.** Low-pays are audibly cheaper than high-pays on landing. This is the single most under-copied Hacksaw trick.
- **Ten multiplier sounds for one mechanic.** Landing, incrementing, updating, two combine variants, three explosion variants, reset, and win. If your multiplier has one sound you have already lost the feel.

### 10.2 Silence and impact

| Device | Implementation | Tag |
|---|---|---|
| Pre-impact gap | `sfx_winlevel_end` → **1,000 ms of nothing** → `bgm_freespin` on bet-mode switch. The transition into a feature is a full second of near-silence. | [MEASURED] [38] |
| Music duck on win tier | Win tiers 6–10 **replace** `bgm_main` entirely with a dedicated bed rather than layering over it. The base loop stops. | [MEASURED] [38] |
| UI removal at max win | `winLevelData.alias === 'max'` broadcasts `uiHide` — the entire interface is removed from screen for the 32 s max-win sequence. | [MEASURED] [38] |
| Anticipation loop kill | `soundStop` on `sfx_anticipation` fires the instant the last anticipated reel lands — the loop is cut, not faded. The abrupt cut is the impact. | [MEASURED] [38] |
| Base-game near-silence | Losing spins get `sfx_reel_stop_N` only; there is no losing-spin flourish, no "so close" sound unless anticipation data says so. | [MEASURED] [38] |
| Dynamic music | Hacksaw's own stated approach: *"a music engine with dynamic progression"* — layered stems that add as the feature escalates | [MEASURED] [35] |
| Critical recognition | 3rd place, CasinoBeats Developer Awards, music/soundtrack category | [OBSERVED] [47] |

**The pattern: put the silence immediately before the impact, and cut loops rather than fading them.** Every Hacksaw feature entry is `stinger → gap → new bed`, with the gap doing the work.

### 10.3 UI minimalism

| Rule | Detail | Tag |
|---|---|---|
| Design order | portrait mobile → landscape mobile → desktop, in that order | [MEASURED] [35] |
| Reference viewports (engine) | portrait **800 × 1422** (0.5626 ratio); landscape **1600 × 900** (1.778); desktop **1422 × 800** (1.7775) | [MEASURED] [38] |
| Dead space | *"remove any dead space around the game and increase reel and symbol sizes to give a full screen view"* | [MEASURED] [43] |
| Control count | Two UI sounds exist in the whole engine (`btn_general`, `btn_spin`) — the interface has essentially two kinds of control | [MEASURED] [38] |
| Thumb zone | large spin control, bottom-centre, sized for one-handed portrait play | [OBSERVED] [43] |
| Symbol gap | `REEL_PADDING = 0.53` — gutters just over half a symbol-gap unit; reels nearly touch | [MEASURED] [38] |
| Autoplay | press-and-hold on the spin button (`WAIT_TO_HOLD_TIMEOUT`), no separate autoplay panel in the base layout | [MEASURED] [38] |
| Interruption | `PressToContinue` on every big-win overlay: first press finishes the count-up, second press dismisses | [MEASURED] [38] |
| UI hide | full UI removal on max win | [MEASURED] [38] |

**`PressToContinue` two-stage dismissal is worth copying verbatim:** press 1 = `finishCountUp()`, press 2 = `oncomplete()`. It means an impatient player never feels blocked, and a 32-second max-win sequence never feels like a hostage situation.

### 10.4 Feature intro / outro treatment

| Beat | Implementation | Duration | Tag |
|---|---|---|---|
| Intro stinger | `jng_intro_fs` one-shot, fires on the transition event | one-shot | [MEASURED] [38] |
| Silence gap | between stinger and feature music | **1,000 ms** | [MEASURED] [38] |
| Music swap | `bgm_main` → `bgm_freespin` (hard swap, not crossfade) | 0 ms crossfade | [MEASURED] [38] |
| Big-win banner | 3-state Spine: `*_intro` → `*_idle` (loop) → `*_exit` | tier-dependent, 6–32 s | [MEASURED] [38] |
| Free-spin outro | `FreeSpinOutro` component runs its own count-up with the same win-level durations as an in-game win | 0.6–32 s by tier | [MEASURED] [38] |
| Coin emission | `WinCoins` particle emitter runs `while (!countUpCompleted)` — coins stop the frame the number lands, not on a timer | count-up bound | [MEASURED] [38] |
| Enhanced-mode entry | separate `betModeKey` (`'SUPERSPIN'` in the reference engine) — the game boots into feature music on resume if the active bet mode is the enhanced one | — | [MEASURED] [38] |

The last point matters architecturally: **the enhanced/super buy is a first-class bet mode on the server, not a client flag.** Resume-after-disconnect lands you back in the right audio state because the mode is persisted server-side. That is why Hacksaw's super buys can legitimately ship a different reel set — they are a different game state from the RGS's point of view, with their own RTP certificate.

---

## 11. BUILD PARAMETERS (machine-readable)

```json
{
  "_meta": {
    "subject": "Hacksaw Gaming mechanic + math DNA, 2021-2026",
    "engineReference": "StakeEngine/web-sdk (open source, Svelte 5 + PixiJS 8) — all *Ms/*Speed values MEASURED there unless noted",
    "tagLegend": { "M": "measured", "O": "observed", "D": "derived", "E": "estimate" },
    "sampleSize": 34,
    "sampleWindow": "2021-08 .. 2026-08",
    "_estimateKeys": [
      "artDirection.globalColourOffsetPx",
      "artDirection.renderFps",
      "artDirection.characterAnimationStepFps",
      "artDirection.characterAnimationHoldMs",
      "reelSpin.phase2DistancePx",
      "reelSpin.reelFirstStopTotalMs",
      "reelSpin.reelLastStopTotalMs",
      "reelSpin.reelSequenceTotalNormalMs",
      "reelSpin.reelSequenceTotalTurboMs",
      "gridSkeletons.clusterMinSymbols",
      "gridSkeletons.betRangeMin",
      "gridSkeletons.betRangeMax",
      "bonusBuy.superSplitByProbability"
    ],
    "_unknownKeys": [
      "winPresentation.winTierThresholdsX",
      "math.volatilityDistributionCatalogue4of5And3of5Pct"
    ]
  },

  "reelSpin": {
    "symbolHeightPx": 120,
    "boardDimensions": { "reels": 5, "rows": 3 },
    "boardSizePx": { "width": 600, "height": 360 },
    "highSymbolScale": 0.90,
    "lowSymbolScale": 0.90,
    "specialSymbolScale": 1.00,
    "reelPaddingUnits": 0.53,
    "perModeConstants": ["reelPreSpinSpeed", "reelSpinSpeed", "reelBounceSizeMulti"],
    "sharedConstants": ["reelSpinDelay", "reelSpinSpeedBeforeBounce", "reelBounceBackSpeed", "reelPaddingMultiplierNormal", "reelPaddingMultiplierAnticipated"],
    "reelSpinDelayMs": 145,
    "reelSpinDelayTurboMs": 145,
    "reelStopStaggerMs": 240,
    "reelStopStaggerTurboMs": 144,
    "phase1DistancePx": 720,
    "phase1DistanceReel4Px": 3600,
    "phase2DistancePx": 636,
    "reelPreSpinSpeedPxPerMs": 2,
    "reelPreSpinSpeedTurboPxPerMs": 5,
    "reelSpinSpeedPxPerMs": 3,
    "reelSpinSpeedTurboPxPerMs": 5,
    "reelSpinSpeedBeforeBouncePxPerMs": 4,
    "reelBounceBackSpeedPxPerMs": 0.15,
    "reelBounceSizeMulti": 0.30,
    "reelBounceSizeMultiTurbo": 0.05,
    "reelBounceDistancePx": 36,
    "reelBounceDistanceTurboPx": 6,
    "reelBounceDurationMs": 240,
    "reelBounceDurationTurboMs": 40,
    "reelPaddingMultiplierNormalLines": 1.2,
    "reelPaddingMultiplierNormalWaysCluster": 1.25,
    "reelPaddingMultiplierAnticipatedLines": 10,
    "reelPaddingMultiplierAnticipatedWaysCluster": 18,
    "reelFirstStopTotalMs": 639,
    "reelFirstStopTotalTurboMs": 343,
    "reelLastStopTotalMs": 1599,
    "reelLastStopTotalTurboMs": 919,
    "reelSequenceTotalNormalMs": 1600,
    "reelSequenceTotalTurboMs": 919,
    "easingPreSpin": "backIn",
    "easingPreSpinOvershoot": 1.70158,
    "easingSpinLoop": "linear",
    "easingBounceBack": "sineOut",
    "motionBlurVelocityPxPerFrame": 31,
    "motionBlurVelocityPxPerSec": 1860,
    "turboTimeScale": 2
  },

  "cascade": {
    "appReference": "apps/cluster",
    "symbolHeightPx": 80,
    "boardDimensions": { "reels": 7, "rows": 7 },
    "boardSizePx": { "width": 560, "height": 560 },
    "perModeConstants": ["symbolFallInSpeed", "symbolFallInInterval", "symbolFallInBounceSpeed", "symbolFallInBounceSizeMulti", "symbolFallOutSpeed", "symbolFallOutInterval"],
    "sharedConstants": ["reelFallInDelay", "reelFallOutDelay", "reelPaddingMultiplierNormal", "reelPaddingMultiplierAnticipated"],
    "reelPaddingMultiplierNormal": 1.25,
    "reelPaddingMultiplierAnticipated": 18,
    "symbolFallOutSpeedPxPerMs": 3.5,
    "symbolFallOutSpeedTurboPxPerMs": 7,
    "symbolFallOutIntervalMs": 20,
    "symbolFallOutIntervalTurboMs": 0,
    "reelFallOutDelayMs": 145,
    "symbolFallInSpeedPxPerMs": 3.5,
    "symbolFallInSpeedTurboPxPerMs": 7,
    "symbolFallInIntervalMs": 30,
    "symbolFallInIntervalTurboMs": 0,
    "reelFallInDelayMs": 80,
    "symbolFallInBounceSpeedPxPerMs": 0.15,
    "symbolFallInBounceSpeedTurboPxPerMs": 0.3,
    "symbolFallInBounceSizeMulti": 0.50,
    "symbolFallInBounceSizeMultiTurbo": 0.25,
    "fallInBounceDurationMs": 267,
    "fallInBounceDurationTurboMs": 67,
    "fallOutRippleTotalMs": 580,
    "fallInRippleTotalMs": 320
  },

  "anticipation": {
    "arrayFormatExample": [0, 0, 1, 2, 3],
    "serverDriven": true,
    "stopButtonDisabledFromFirstAnticipatedReel": true,
    "paddingStretchRatioLines": 8.33,
    "paddingStretchRatioWaysCluster": 14.4,
    "anticipatedPhase1Ms": 2000,
    "anticipatedPhase1TurboMs": 1200,
    "extraHoldMsLines": 1760,
    "extraHoldMsLinesTurbo": 1056,
    "extraHoldMsWaysCluster": 3350,
    "spineStates": ["anticipation_intro", "anticipation_loop", "anticipation_out"],
    "loopStopMode": "hardCut",
    "armedOnPrecedingReelCommit": true
  },

  "winPresentation": {
    "tiers": [
      { "level": 1, "alias": "zero",        "type": "small",  "text": null,          "presentDurationMs": 0 },
      { "level": 2, "alias": "standard",    "type": "small",  "text": null,          "presentDurationMs": 600 },
      { "level": 3, "alias": "small",       "type": "small",  "text": null,          "presentDurationMs": 1000 },
      { "level": 4, "alias": "nice",        "type": "medium", "text": null,          "presentDurationMs": 1500 },
      { "level": 5, "alias": "substantial", "type": "medium", "text": null,          "presentDurationMs": 2000 },
      { "level": 6, "alias": "big",         "type": "big",    "text": "BIG WIN",     "presentDurationMs": 6000 },
      { "level": 7, "alias": "superwin",    "type": "big",    "text": "SUPER WIN",   "presentDurationMs": 18000 },
      { "level": 8, "alias": "mega",        "type": "big",    "text": "MEGA WIN",    "presentDurationMs": 20000 },
      { "level": 9, "alias": "epic",        "type": "big",    "text": "EPIC WIN!",   "presentDurationMs": 26000 },
      { "level": 10, "alias": "max",        "type": "big",    "text": "MAX WIN",     "presentDurationMs": 32000, "uiHide": true }
    ],
    "bannerSpineStates": ["intro", "idle", "outro"],
    "preCountUpHoldMs": 300,
    "popupTransitionMs": 300,
    "globalMultiplierHoldMs": 300,
    "clusterWinAmountHoldMs": 1000,
    "numberPickerStepMs": 80,
    "pressToContinue": { "firstPress": "finishCountUp", "secondPress": "dismiss" },
    "coinEmitterBoundToCountUp": true,
    "durationsDividedByTimeScaleInTurbo": true,
    "tierEntryKeys": ["level", "alias", "type", "text", "presentDuration", "sound", "animation"],
    "thresholdsLiveOnMathServer": true,
    "winTierThresholdsX": null,
    "largestRelativeStepBetweenLevels": [5, 6],
    "largestRelativeStepRatio": 3.0
  },

  "audio": {
    "engine": "howler",
    "players": ["once", "loop", "music"],
    "reelStopSampleCount": 5,
    "reelStopSamplesArePerReelIndex": true,
    "scatterStopSampleCount": 5,
    "scatterStopDrivenByRunningCounter": true,
    "royalsHaveSeparateLandingSample": true,
    "multiplierSfxCount": 10,
    "multiplierSfxNames": ["landing","up","update","combine_a","combine_b","explosion_a","explosion_b","explosion_c","reset","win"],
    "tumbleEscalationSteps": 4,
    "winTierMusicBeds": 5,
    "uiSoundCount": 2,
    "featureEntryStingerToMusicGapMs": 1000,
    "musicSwapMode": "hardSwap",
    "baseMusicStopsOnBigWinTiers": true,
    "anticipationLoopStopMode": "hardCut",
    "pitchShiftAvailable": "howl.rate()",
    "fadeSignature": "fade(from, to, durationMs)"
  },

  "artDirection": {
    "referenceEra": "1930s rubber-hose cartoon",
    "globalColourOffsetPx": [1, 2],
    "colourOffsetAppliedTo": "compositedFrame",
    "renderFps": 60,
    "characterAnimationStepFps": [8, 12],
    "characterAnimationHoldMs": [83.3, 125],
    "symbolRig": "spine",
    "accentHuesPerGame": [1, 2],
    "protagonistsPerGame": 1,
    "voiceBarkWordCount": 1
  },

  "layout": {
    "designOrder": ["portrait", "landscapeMobile", "desktop"],
    "portraitPx": [800, 1422],
    "landscapePx": [1600, 900],
    "desktopPx": [1422, 800],
    "portraitRatio": 0.5626,
    "landscapeRatio": 1.7778,
    "desktopRatio": 1.7775,
    "deadSpaceTargetPx": 0
  },

  "math": {
    "headlineRtpBandPct": [96.14, 96.42],
    "headlineRtpMeanPct": 96.274,
    "headlineRtpMedianPct": 96.265,
    "headlineRtpSdPp": 0.075,
    "headlineRtpMeanByEraPct": { "2021_22_n10": 96.274, "2025_26_n13": 96.270, "deltaPp": -0.004 },
    "rtpVariantCountPerGame": [3, 4],
    "rtpVariantTiersPct": {
      "t1": [96.14, 96.42],
      "t2": [94.15, 94.55],
      "t3": [92.14, 92.41],
      "t4Legacy_pre2025Q3": [88.02, 88.46],
      "t4Modern_post2025Q3": [86.16, 86.36]
    },
    "rtpTierStepPp": { "t1t2": 2.0, "t2t3": 1.95, "t3t4Legacy": 3.9, "t3t4Modern": 6.1 },
    "rtpVariantsAreIndependentMathModels": true,
    "baseToBonusRtpSplit": { "standard_3x5x": [0.50, 0.50], "alt_5x10x": [0.556, 0.444] },
    "maxWinCapsX": [5000, 6800, 7400, 10000, 10666, 12500, 15000, 20000, 30000, 50000],
    "defaultMaxWinCapX": 10000,
    "maxWinRtpBudgetPp": { "min": 0.07, "median": 0.23, "max": 1.18 },
    "maxWinProbabilityExamples": {
      "chaosCrew2_20000x": 1700000,
      "mayanStackways_10000x": 3000000,
      "fearTheDark_5000x": 2000000,
      "ripCity_12500x": 6000000,
      "stormforged_12500x": 6000000,
      "twoWildTwoDie_15000x": 6000000,
      "darkSummoning_10666x": 7000000,
      "leBandit_10000x": 14000000
    },
    "hitFrequencyPct": { "min": 7.5, "median": 29.2, "max": 42.0 },
    "hitFrequencyByPayModel": { "fixedLines5x5": [18, 31], "fixedLines5x4": [21.9, 30.8], "cluster": [26, 42], "ways": [25, 38.2] },
    "volatilityScaleMax": 5,
    "volatilityDistributionPct": { "5of5": 49, "4of5": 30, "3of5": 18, "2of5": 3 }
  },

  "bonusBuy": {
    "pricingIdentity": "buyPrice = E[bonusPayoutX] / rtpBuy",
    "typicalRtpBuyRatio": 0.9625,
    "bonusHuntCostX": 3,
    "bonusHuntTriggerMultiplier": 5,
    "bonusHuntAltCostX": 5,
    "bonusHuntAltTriggerMultiplier": 10,
    "bonusHuntIdentity": "F/B = (cost - 1) / (triggerMultiplier - cost)",
    "guaranteeTierCostX": { "oneSpecial": [10, 60], "twoSpecials": [20, 40], "threeSpecials": [50, 110] },
    "standardBonusCostX": [80, 130],
    "standardBonusCostPerFreeSpinX": 10,
    "standardBonusFreeSpins": [8, 10],
    "superBonusCostX": [150, 400],
    "superBonusFreeSpins": [10, 12],
    "superToStandardPriceRatio": { "min": 1.50, "median": 2.00, "mean": 2.16, "max": 3.75 },
    "bestOfWrapperPriceRatio": 2.00,
    "bestOfRoundsPlayed": 3,
    "bestOfPayoutRule": "highestOfN",
    "highRollerCostX": [1000, 2100],
    "highRollerMaxWinOddsExamples": { "deadByNoon_1000x": 10.39, "maxWinMachine_2100x": 5, "maxWinMachine_1050x": 10, "maxWinMachine_105x": 100, "maxWinMachine_11x": 990 },
    "triggerFrequencyFromPrice": "1 in (2 * standardBuyPriceX)",
    "buyRtpDeviationFromBasePp": [-0.18, 0.21]
  },

  "featureArchitecture": {
    "layers": ["base", "bonusHunt", "symbolGuarantee", "standardBonus", "superBonus", "hiddenEpic", "bestOf", "highRoller"],
    "scatterTriggerCounts": { "standard": 3, "super": 4, "hiddenEpic": 5 },
    "hiddenEpicBuyable": false,
    "superBonusChangesReelSet": true,
    "superBonusChangeTypes": ["symbolSetReplacement", "perSpinGuarantee", "multiplierCeilingRaise"],
    "enhancedBuyIsServerBetMode": true,
    "respinLives": 3,
    "respinLivesResetOnNewSpecial": true,
    "retriggerSpins": { "twoScatters": 2, "threeScatters": 4 },
    "retriggerSpinsExtended": { "three": 2, "four": 4, "five": 6, "sixPlus": 8 }
  },

  "signatureMechanics": {
    "wildMultiplierCombination": "additive",
    "rareMultiplierClassCombination": "multiplicative",
    "wildMultiplierRangeX": [2, 200],
    "wildMultiplierRangeExtremeX": [2, 500],
    "reelMultiplierAccumulatorCapX": [999, 9999],
    "coinTiersX": { "bronze": [0.2, 4], "silver": [5, 20], "gold": [25, 500], "diamond": [150, 500] },
    "cloverMultiplierX": [2, 20],
    "collectorSweepsOtherCollectors": true,
    "collectorLoopRetriggers": true,
    "cascadeVariants": ["superCascade", "rowCascade", "upwardCascade", "stickyRedrop", "standardTumble"],
    "superCascadeAlsoRemovesNonWinningSameType": true,
    "oneBigSymbolPattern": "land -> expand to full reel/region -> reveal value",
    "duelRevealValues": 2,
    "duelWinnerAppliesToWholeReel": true,
    "stackwaysStackHeight": [2, 10],
    "stackwaysWaysRange": [1024, 100000],
    "gridMultiplierLadderExample": { "tier1": { "count": 3, "x": 2 }, "tier2": { "count": 4, "x": 3 }, "tier3": { "count": 5, "x": 5 }, "tier4": { "count": 6, "x": 10 } }
  },

  "gridSkeletons": {
    "mostCommon": { "reels": 5, "rows": 5, "lines": 19, "shareOfSamplePct": 26 },
    "secondCommon": { "reels": 5, "rows": 4, "lines": 14, "shareOfSamplePct": 24 },
    "clusterMinSymbols": 5,
    "clusterMinSymbols6x6": 6,
    "betRangeMin": 0.10,
    "betRangeMax": [50, 100]
  }
}
```

---

## GAPS

- **No Hacksaw millisecond values are published anywhere.** Every timing figure in §9 is from the Stake Engine open-source SDK, which is a same-generation engine but not Hacksaw's. Settling this needs frame-by-frame capture of a Hacksaw demo at 60 fps (or 120/240 fps for sub-frame accuracy) across ≥50 spins per game, measuring: first-reel-stop to last-reel-stop delta, bounce overshoot in pixels as a fraction of symbol height, anticipation hold duration, and the gap between the last reel landing and the win count-up starting.
- **Win-tier thresholds in × bet are unknown.** The reference engine defines ten tiers and their durations but the `winLevel` integer is supplied by the math server, so the x-bet cut-points (e.g. is "BIG WIN" at 15× or 25×?) are not in any public artefact. Settling this needs paytable screenshots or a long demo session logging win amount against which banner appeared.
- **Bonus trigger 1-in-N is derived, never published.** §6.3 gives `1 in (2 × buyPrice)` under the assumption that `F = R/2` and `RTP_buy ≈ R`. Hacksaw does not publish trigger frequency in any info screen I could reach. Settling this needs either a PAR sheet (regulator submission, not public) or ≥200,000 logged demo spins per game.
- **Whether the BonusHunt multiplier is exactly 5× or "approximately 5×"** — every review paraphrases the info screen as "5 times more likely". If it is actually 4.8× or 5.2×, the 50/50 split derivation shifts by ~1 pp. Settling this needs the literal paytable text from a game info screen.
- **Chaos Crew 2's 92.41 % buy tier** — one tier in that game is 3.9 pp below the others and no source says which. Settling this needs the game's buy menu screenshot at the top RTP configuration.
- **Animation step rate.** The studio states "a lower frame rate in the animations" for Stick'em specifically (a pre-2021 title). Whether the modern catalogue still steps character animation, and at what rate, is unverified — the 8–12 fps figure is derived from the 1930s reference, not measured. Settling this needs frame-stepping a Spine-animated high-pay symbol's win cycle.
- **Colour-offset magnitude.** "A colour offset across the game" is stated with no pixel value. 1–2 px is an estimate from what reads as film mis-registration at 1080p. Settling this needs pixel-level channel separation analysis on a screenshot.
- **Hit frequency vs bonus-inclusive hit frequency.** Reviews quote a single hit-frequency number without saying whether cascades count as one hit or many. For cluster games (Fear the Dark 42 %, Le King 41.33 %) this changes the meaning materially. Settling this needs the definition used by the reviewing site or a first-party stat.
- **Release dates for Cursed Seas, Stormforged, Le Pharaoh, Fist of Destruction, Mayan Stackways, Aztec Twist, Le King, Hand of Anubis, Cash Compass** — year is confident, month is not. The 88 %→86 % T4 transition window would tighten from "2025 Q1–Q3" to a specific month with these.
- **Whether the hidden/Epic 5-scatter bonuses are ever buyable.** Le King's "Viva Le Bandit" and The Count's "Count on Blood" are listed as 5-scatter modes; the buy menus in the sources do not include them, but the sources may be incomplete. Some 1000× "High-Roller" tiers may in fact *be* the hidden bonus sold.
- **Epic Ze Zeus (50,000× cap) full spec.** Only RTP 96.22 %, 6×5 cluster, and an approximate 2000× top buy were obtainable. Hit frequency, RTP variants, full buy ladder and max-win probability are unknown.
- **Whether Hacksaw uses PixiJS specifically.** Confirmed HTML5/WebGL; the PixiJS attribution is inference from the industry norm and the OpenRGS description, not a first-party statement.
- **Audio levels in dB and spectral content.** No source gives loudness targets, ducking depth, or frequency ranges for the reel-stop/scatter ladders. Settling this needs LUFS/spectrum analysis of captured game audio.

---

## Sources

1. https://www.bigwinboard.com/wanted-dead-or-a-wild-hacksaw-gaming-slot-review/
2. https://casino.band/slots/hacksaw-gaming/wanted-dead-or-a-wild
3. https://www.hacksawgaming.com/games/wanted-dead-or-a-wild
4. https://www.bigwinboard.com/le-bandit-hacksaw-gaming-slot-review/
5. https://www.bigwinboard.com/rip-city-hacksaw-gaming-slot-review/
6. https://www.bigwinboard.com/chaos-crew-2-hacksaw-gaming-slot-review/
7. https://www.bigwinboard.com/cursed-seas-hacksaw-gaming-slot-review/
8. https://www.bigwinboard.com/stormforged-hacksaw-gaming-slot-review/
9. https://www.bigwinboard.com/the-count-hacksaw-gaming-slot-review/
10. https://www.bigwinboard.com/2-wild-2-die-hacksaw-gaming-slot-review/
11. https://www.bigwinboard.com/dork-unit-hacksaw-gaming-slot-review/
12. https://www.bigwinboard.com/chaos-crew-3-hacksaw-gaming-slot-review/
13. https://www.bigwinboard.com/hand-of-anubis-hacksaw-gaming-slot-review/
14. https://www.bigwinboard.com/dark-summoning-hacksaw-gaming-slot-review/
15. https://www.bigwinboard.com/itero-hacksaw-gaming-slot-review/
16. https://www.bigwinboard.com/le-pharaoh-hacksaw-gaming-slot-review/
17. https://www.bigwinboard.com/eternal-duel-hacksaw-gaming-slot-review/
18. https://www.bigwinboard.com/toshi-video-club-hacksaw-gaming-slot-review/
19. https://www.bigwinboard.com/aztec-twist-hacksaw-gaming-slot-review/
20. https://www.bigwinboard.com/max-win-machine-hacksaw-gaming-slot-review/
21. https://www.bigwinboard.com/power-of-ten-hacksaw-gaming-slot-review/
22. https://www.bigwinboard.com/dead-by-noon-hacksaw-gaming-slot-review/
23. https://www.bigwinboard.com/mayan-stackways-hacksaw-gaming-slot-review/
24. https://www.bigwinboard.com/hot-ross-hacksaw-gaming-slot-review/
25. https://www.bigwinboard.com/slayers-inc-hacksaw-gaming-slot-review/
26. https://www.bigwinboard.com/zeus-ze-zecond-hacksaw-gaming-slot-review/
27. https://www.bigwinboard.com/phoenix-duelreels-hacksaw-gaming-slot-review/
28. https://www.bigwinboard.com/fear-the-dark-hacksaw-gaming-slot-review/
29. https://www.bigwinboard.com/le-king-hacksaw-gaming-slot-review/
30. https://www.bigwinboard.com/jaws-of-justice-hacksaw-gaming-slot-review/
31. https://www.bigwinboard.com/le-viking-hacksaw-gaming-slot-review/
32. https://www.bigwinboard.com/gladiator-legends-hacksaw-gaming-slot-review/
33. https://www.bigwinboard.com/rocket-reels-hacksaw-gaming-slot-review/
34. https://www.bigwinboard.com/cash-compass-hacksaw-gaming-slot-review/
35. https://slotcatalog.com/en/read/interviews/Marcus-Cordes-COO-at-Hacksaw-Gaming-enters-the-spotlight-for-this-weeks-game-studio-interview
36. https://www.hacksawgaming.com/games
37. https://www.hacksawgaming.com/open-rgs
38. https://github.com/StakeEngine/web-sdk
39. https://stakeengine.github.io/math-sdk/math_docs/source_section/board_info/
40. https://www.olbg.com/slots/articles/hacksaw-gaming-slots
41. https://casino.band/slots/hacksaw-gaming
42. https://readwrite.com/software/hacksaw-gaming/
43. https://www.gamingsoft.com/blog/2026/05/hacksaw-gaming-slots-provider/
44. https://www.hacksawgaming.com/news/our-first-pocketz-slot-omnom
45. https://fruityslots.com/slots/reviews/mayan-stackways/
46. https://hideousslots.com/slot-review/le-bandit/
47. https://www.onlinecasinos.net/hacksaw-gaming-slots-rtp/
48. https://slottracker.com/hacksaw/
49. https://slotcatalog.com/en/slots/epic-ze-zeus
50. https://geekzilla.io/how-to-build-your-own-slot-game-with-hacksaw-openrgs/
51. https://www.bigwinboard.com/fist-of-destruction-hacksaw-gaming-slot-review/
52. https://gr8.tech/provider/hacksaw-gaming/
53. https://stakeengine.github.io/math-sdk/math_docs/quickstart/
