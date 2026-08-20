# Paperclip Gaming — Provider Dossier

**Status: CONFIRMED REAL.** Official site `paperclip-gaming.com`. Stake-exclusive studio publishing on Stake Engine. Corpus already contains `motor ways paperclip.mp4`.

**DATA QUALITY WARNING (read first):** This is a 2025-founded, Stake-exclusive, Stake-Engine-native studio. Public data is THIN. Per-game RTP is published (official site game grid), release dates and max-win exist on aggregators, but **hit frequency, bonus 1-in-N, buy prices in x-bet, and base-vs-feature RTP splits are almost entirely unpublished.** Those must be captured in-game. Reported as a finding, not a failure — see §8.

---

## 1. Studio profile

| Field | Value | Confidence |
|---|---|---|
| Founded | 2025 | [AGGREGATOR] slotcatalog |
| First releases | 2025-05-26 (Deadspin Bonanza, Scroll Keeper) | [AGGREGATOR] |
| HQ / jurisdiction | not public | — |
| Own licence (MGA/UKGC/Curaçao direct) | none found; operates under Stake's Curaçao licence | [DERIVED] |
| Distribution | **Stake.com / Stake.us ONLY** — no third-party aggregator distribution found | [DERIVED] |
| Stake Engine relationship | **Publishes ON Stake Engine, and is Stake-exclusive** | **[CONFIRMED]** — see below |
| Catalogue size | **58 slots**, of which **32 released in 2026** | [AGGREGATOR] bonustiime |
| RNG certification | **iTechLabs** | [AGGREGATOR] |
| Release cadence | ~2-4 titles/month in H2 2025, accelerating to **~32 titles in 2026 alone** (~2.7/month) | [DERIVED] |
| Product mix | Slots + "Crash"/burst-style originals (Pinball, Penguins Can Fly, Maze Quest, Balance) | [OFFICIAL] |

### Stake Engine relationship — THE REQUIRED ANSWER

**ANSWER: publishes-on-stake-engine, AND Stake-exclusive. Both. Verified, not inferred.**

| Evidence | Source |
|---|---|
| "develops casino games designed specifically for the Stake Engine" — Stake Engine named as their RGS (remote gaming server), handling deployment, real-time optimisation and live parameter updates | provider review [AGGREGATOR] |
| Games carry a `stake.com/casino/games/paperclip-<title>` URL namespace — the Stake first-party game-slug pattern, not an aggregator pattern | [OFFICIAL] Stake |
| Dedicated provider group pages exist on **stake.com AND stake.us**, and on no other operator | [OFFICIAL] Stake |
| "Their current games are available only on Stake" | [AGGREGATOR] |
| No third-party aggregator (SoftSwiss, Relax Silver Bullet, Hub88, EveryMatrix) lists Paperclip in its content catalogue | [DERIVED] — negative search |
| No independent studio licence (MGA/UKGC/Curaçao direct) found; operates under Stake's own licence | [DERIVED] |

**Consequence for us:** the RGS is Stake Engine, so per-title RTP is **server-side configurable** and can differ from any published figure. This is the direct cause of the official-vs-observed RTP conflicts documented in §2. Trust the in-game info screen over every other source.

**Second consequence:** because Paperclip is Stake-native, `stake.com/casino/games/paperclip-<slug>` demo mode is the single reliable capture surface. There is no alternate operator to record from if a title is region-blocked.

---

## 2. Catalogue table

RTP figures below are from the official `paperclip-gaming.com/games` grid [OFFICIAL]. Dates/max-win from slotcatalog [AGGREGATOR]. Blank = not published anywhere. **Do not guess these.**

**Buy? column** = official site category tag. `Slots, Bonus Buy` → ✅ buy exists. `Slots` alone or `Crash` → ❌ no buy. [OFFICIAL]
**Buy price column stays empty for every title** — Paperclip publishes no buy prices anywhere. Capture from the in-game buy menu (§8).

| Title | Year | Grid | Pay model | Ways/Lines | Mechanics | RTP | Max win x | Vol | Hit freq | Bonus 1-in-N | Buy? | Buy price |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Deadspin Bonanza | 2025-05-26 | 5×5 / 6×5 (conflict) | tumble, pays-anywhere | | tumbling reels; multiplier symbols **2x–100x applied to total tumble win** | 96.02% | 5,000x | | | | ✅ | |
| Scroll Keeper | 2025-05-26 | 5×4 | lines | | wild multiplier **+1 per spin, cap 25x**; Scroll Bonus = sticky wilds on reels 2/3/4; **FS counter resets to 3 on each new wild** | 96.03% | 5,000x | | | | ✅ | |
| Pinball Peak | 2025-06-26 | n/a | burst / ball progression | n/a | escalating stage ladder | 94.0% | 103x | | | | ❌ Crash | |
| Candy Party | 2025-07-10 | 7×7 | cluster | | | 95.96% | 5,000x | | | | ✅ | |
| Crown Conquest | 2025-07-22 | | | | | 96.0% | 5,000x | | | | ✅ | |
| Forged in Fire | 2025-08-05 | | | | | 96.8% | 5,000x | | | | ✅ | |
| Borrowed Time | 2025-08-05 | 3-4-4-4-3 | tumble | | **Activator Spin** (clock-driven): lifts global multiplier + spawns wilds; Rewind Bonus FS | 96.2% | 5,000x | | | | ✅ | |
| Penguins Can Fly | 2025-08-12 | n/a | burst / crash | n/a | | 96.0% (95.18% agg.) | 10,000x | | | | ❌ Crash | |
| Round Robin | 2025-08-22 | 6×5 | | | | 96.0% | 5,000x | | | | ✅ | |
| Maze Quest | 2025-08-28 | n/a | burst / crash | n/a | | 96.0% | 5,000x | | | | ❌ Crash | |
| Witchy Wilds | 2025 | 7×7 | cluster (5+ anywhere) | | cascading reels | 97.0% | 10,000x | High | | | ✅ | |
| Knight Shift | 2025 | 7×7 | cluster (5+ anywhere) | | avalanche; **sticky knight wilds to 2,000x** in Knight Bonus; scatters 4/5/6 → 10/12/15 FS | 94.0% off. / 96.0% agg. | 10,000x | Medium | | | ✅ | |
| Konbini | 2025 | 5×4 | lines | | **Gacha ball multipliers**; 2 FS modes: 3 BONUS → 10 FS w/ raised Gacha rate, 4 BONUS → pink+gold Gacha only | 93.0% off. / 96.0% agg. | **20,000x** | Medium | | | ✅ | |
| Farm and Merge | 2025 | 6×6 | cluster | | **merge/upgrade layer**; Merge Bonus (3+ BONUS) w/ global multiplier | 95.7% off. / 96.0% agg. | 5,000x | High | | | ✅ | |
| Bluebeard's Ghost | 2025 | 5×3 | lines | 25 lines | **two bonus paths**: Kraken (8–10 FS) vs Ghost (12 FS, higher cap); persistent multiplier in FS | 96.3% off. / 96.01% agg. | 10,000x | High | | | ✅ | |
| Motor Ways | 2025/26 | 4×4 | ways | | cascades, position multiplier board, respins | 96.0% | 10,000x | | | | | ALREADY IN CORPUS |
| Minedrop | | n/a | burst | n/a | mining theme | 95.0% | 5,000x | | | | ❌ | |
| Xmas Link | | | link / hold&win (unconfirmed) | | | 96.5% | | | | | ❌ | |
| Manor Gray | | | | | | 97.0% | | High | | | ❌ | |
| Solar Eclipse | | | | | | 96.0% | | | | | ❌ | |
| Candy Rush | | | | | | 96.4% | | | | | ❌ | |
| Eggventure | | | | | | 96.0% | | | | | ✅ | |
| Pigeon Mail | | | | | | 96.0% | | | | | ✅ | |
| Balance | | n/a | burst / crash | n/a | | 96.4% | | | | | ❌ Crash | |
| Pinball Street | | n/a | burst | n/a | ball progression, upgrades | 96.0% | 5,000x | | | | ❌ Crash | |
| Dragonspire | | | | | | **97.5%** | | | | | ❌ | |
| Hazakura Ways | | | ways | | | | | | | | | ALREADY IN CORPUS |
| Graffiti Ways | | | ways | | | | | | | | | ALREADY IN CORPUS |

**RTP VARIANT MODEL — important.** Official-site RTP and aggregator/in-client RTP disagree on at least four titles (Konbini 93.0 vs 96.0; Knight Shift 94.0 vs 96.0; Farm and Merge 95.7 vs 96.0; Bluebeard's Ghost 96.3 vs 96.01). The pattern — official figures sitting *below* the 96.0% observed in client — reads as a **multi-RTP-variant build where the official grid lists the lowest configured variant** and Stake serves a higher one. [DERIVED] Confirm by reading the in-game info screen, which states the served RTP. This materially affects any RTP number copied from the official grid.

**Max win conflict:** Konbini is listed at 20,000x by an aggregator against a catalogue-wide 5,000x/10,000x pattern. Treat as unverified until the in-game paytable is read.

---

## 3. Mechanic vocabulary

researching — confirmed so far:

- **Ways engine** — recurring family named in title (Motor Ways, Hazakura Ways, Graffiti Ways). Motor Ways runs a 4×4 grid with ways wins.
- **Position multiplier board** — Motor Ways: a per-position multiplier grid that increments on wins and can trigger respins. [AGGREGATOR]
- **Cascades / tumbles** — Motor Ways confirmed.
- **Power Up bonus round** — named as a common Paperclip feature. [AGGREGATOR] researching exact rules.
- **Multiplier Wilds** — named as a common Paperclip feature. [AGGREGATOR]

---

## 4. Math profile

| Metric | Value | Confidence |
|---|---|---|
| Typical RTP | 96.0% modal; range 93.0% – 97.5% observed | [OFFICIAL] |
| RTP spread | unusually wide for a modern studio — 93% (Konbini) to 97.5% (Dragonspire) | [OFFICIAL] |
| Max win band | **5,000x is the house default**; 10,000x on the premium tier | [AGGREGATOR] |
| Hit frequency | not published | — |
| Bonus 1-in-N | not published | — |
| Base vs feature RTP split | not published for any title | — |
| Multiplier model | **TWO-TIER HYBRID — additive pool, then multiplicative bosses.** See below. | [AGGREGATOR] Deadspin Bonanza rules |

### MULTIPLIER MODEL — THE ANSWER (most decision-relevant fact in this file)

**Paperclip is NOT a pure-additive studio and NOT a pure-compounding studio. It is a two-tier hybrid, and the tiers are colour-coded.**

Deadspin Bonanza states the rule explicitly:

> Multiplier symbols range **2x–100x** and apply to the **total tumble win**. **The red multiplier symbols are multiplicative and apply AFTER all blue multipliers have been added.** [AGGREGATOR]

Resolved into a formula:

```
tumble_win  =  base_win  ×  (Σ blue multipliers)  ×  (Π red multipliers)
                            ^^^^^^^^^^^^^^^^^^      ^^^^^^^^^^^^^^^^^^^
                            ADDITIVE pool           MULTIPLICATIVE stack
```

Worked example — blue 5x, blue 20x, red 3x on screen at end of a tumble:
- Additive-only studio (Pragmatic Bonanza family): `(5+20+3) = 28x`
- Compounding studio (Hacksaw/Nolimit): `5 × 20 × 3 = 300x`
- **Paperclip: `(5+20) × 3 = 75x`** ← the actual model

| Tier | Colour | Combination rule | Effect on tail |
|---|---|---|---|
| Common multipliers | **blue** | **ADDITIVE** — summed into one pool | fattens the body, caps the tail |
| Rare multipliers | **red** | **MULTIPLICATIVE** — applied as a product on top of the blue sum | opens the tail, but only when red lands |

**Why this reconciles with the 5,000x ceiling.** A pure-compounding model cannot sit at 5,000x — it would routinely overshoot. A pure-additive model cannot reach 5,000x from a 2x–100x symbol pool without absurd symbol counts. The hybrid does both: the additive blue pool does the day-to-day work and keeps variance contained, while red multipliers are the rare gate to the top-end. **The red-symbol hit rate is the entire tail of the game.** [DERIVED]

**Working assumption for the rest of the catalogue:** treat the two-tier hybrid as the Paperclip house model until a title contradicts it. Partial corroboration already visible elsewhere:

| Title | Multiplier behaviour | Tier fit |
|---|---|---|
| Deadspin Bonanza | blue additive + red multiplicative, 2x–100x, applied to total tumble win | **source of the rule** [AGGREGATOR] |
| Scroll Keeper | wild multiplier **+1 per spin, cap 25x** | pure ADDITIVE, hard-capped [AGGREGATOR] |
| Borrowed Time | single **global** multiplier lifted by Activator Spin | ADDITIVE step [AGGREGATOR] |
| Farm and Merge | Merge Bonus **global** multiplier | ADDITIVE step [ESTIMATE] |
| Knight Shift | sticky knight wild climbing to **2,000x** | step size unknown — **2,000x from a stepping wild implies at least one multiplicative or table-driven jump**; a +1 ladder cannot reach it. **Capture this.** [DERIVED] |
| Konbini | Gacha ball multipliers, **20,000x** max win | 4x the house ceiling — **the one title where compounding is likely dominant**. Highest-value capture. [DERIVED] |

**Design read.** The additive pool is what makes Paperclip games *feel* generous — multipliers accumulate visibly and often, so the player sees the number grow on most bonus spins. The multiplicative red layer is what makes them rare-spike. If we copy anything from this studio, copy the **colour-coded tier separation**: it lets a player read "is this a good spin or a great spin" instantly from hue alone, without reading a number.

**Key structural observation.** Paperclip caps almost everything at 5,000x — a low ceiling by 2025 standards, implying a **shorter tail / lower-volatility house style** than Nolimit or Hacksaw. Combined with the 96.0% modal RTP, this is a **body-heavy studio**: more RTP is returned in the base game and small bonus wins, less is hoarded for the top end.

---

## 5. Feel signature

researching.

---

## 6. RECORDING SHORTLIST

Excluded as already-covered: Motor Ways, Hazakura Ways, Graffiti Ways (Paperclip, already in corpus).
Ranked for **mechanic diversity**, not popularity. Every title below carries a mechanic no other entry on this list carries.

**Buy availability** is taken from the official site category tag (`Slots, Bonus Buy` = buy exists; `Slots` alone or `Crash` = no buy). [OFFICIAL]

| # | Title | Buy? | Mechanic that earns the slot | Must be visible in the clip |
|---|---|---|---|---|
| 1 | **Konbini** | ✅ BUY | **Gacha ball multipliers** — collectible multiplier orbs, plus **two distinct free-spin modes** gated by scatter count (3 BONUS → 10 FS with raised Gacha rate; 4 BONUS → pink/gold-only Gacha balls). Max win claimed **20,000x**, 4x the studio's usual 5,000x ceiling — this is the outlier title and the best single test of whether their multipliers compound. | Gacha ball landing + reveal animation; the multiplier readout before/after a ball resolves (settles additive-vs-multiplicative); both bonus modes bought separately; the buy menu with both prices in x-bet |
| 2 | **Deadspin Bonanza** | ✅ BUY | **Tumble + multiplier symbols 2x–100x applied to the TOTAL tumble win** — the Bonanza-family model. Multipliers on screen at the end of a tumble sequence are **summed then applied once**. This is the single most decision-relevant capture for §4. | A tumble sequence with ≥2 multiplier symbols on screen simultaneously; the sum-then-apply moment (e.g. 5x + 20x → 25x, NOT 100x); the win-count-up that follows |
| 3 | **Scroll Keeper** | ✅ BUY | **Incrementing wild multiplier** — every wild's multiplier rises **+1 per spin, capped 25x**; in Scroll Bonus all wilds are **sticky on reels 2/3/4** and the **spin counter RESETS to 3 whenever a new wild lands** (respin/hold-and-win hybrid on a 5×4 line grid). | The +1 tick on the wild badge across consecutive spins; a new wild landing and the counter snapping back to 3; a wild reaching double digits; the 25x cap being hit if possible |
| 4 | **Knight Shift** | ✅ BUY | **7×7 win-anywhere cluster (5+ symbols) with avalanche**, and a **sticky knight wild whose multiplier climbs to 2,000x** in Knight Bonus. Scatter-tiered spins: 4→10, 5→12, 6→15 FS. Lowest official RTP on the grid at 94.0% — worth seeing what a 94% build feels like. | Cluster highlight + avalanche chain; sticky knight wild persisting across spins; the wild multiplier climbing (capture the step size — is it +1, ×2, or table-driven?); the 4/5/6 scatter trigger tiers |
| 5 | **Farm and Merge** | ✅ BUY | **Merge/upgrade layer over a 6×6 cluster grid** — wins resolve by merging symbols into higher tiers rather than by paylines. Merge Bonus adds a **global multiplier**. Structurally unlike anything else in the corpus. | The merge animation (low symbols combining into a higher tier); how a merge cascades into a further merge; the global multiplier counter in Merge Bonus and what increments it |
| 6 | **Borrowed Time** | ✅ BUY | **Activator Spin** — a clock-driven event spin that lifts a **global multiplier** and can **spawn wilds**, feeding the Rewind Bonus. Unusual 3-4-4-4-3 diamond grid. | The clock/stopwatch fill and the moment it fires the Activator Spin; the global multiplier stepping up; wilds spawning as a result; Rewind Bonus entry |
| 7 | **Bluebeard's Ghost** | ✅ BUY | **Two selectable bonus paths** — Kraken Bonus (8–10 spins) vs Ghost Bonus (12 spins, higher cap) — over a **persistent multiplier** in free spins. Also the studio's only confirmed **classic 5×3 / 25-line** build, useful as their "restrained" reference point. | The bonus-choice screen with both options and their stated spin counts; the persistent multiplier not resetting between spins; both bonuses bought so the two buy prices are on record |
| 8 | **Xmas Link** | ❌ **NO BUY** (tagged `Slots` only) | **Link / hold-and-win** family — the only lock-and-respin candidate in the catalogue. 96.5% RTP. Mechanic unconfirmed from the name alone; capture settles it. | Whether coin symbols lock and reset a 3-respin counter; whether values on locked coins can upgrade; grid-fill / jackpot tier awards. **Must be farmed in base game — no buy button.** |
| 9 | **Pinball Peak** *(or Pinball Street)* | ❌ **NO BUY** (tagged `Crash`) | **Burst / ball-progression format** — not a reel game. Paperclip's "Originals" line: a ball descends through escalating stages, 94.0% RTP and a hard **103x** ceiling on Peak vs 5,000x on Street. Worth exactly one clip to document how this studio handles a non-reel product. | A full ball run start to finish; the stage/multiplier ladder incrementing; the cash-out or bust moment; the difference in ceiling between Peak (103x) and Street (5,000x) if both are captured |
| 10 | **Dragonspire** | ❌ **NO BUY** (tagged `Slots` only) | **Highest RTP in the catalogue at 97.5%** — an outlier worth documenting purely as a math reference point. Mechanic not published. Lowest-value slot on this list; drop it if recording time is short and record **Witchy Wilds** (✅ BUY, 97.0%, 7×7 cluster + cascades, 10,000x) instead. | Base-game hit rhythm over ≥100 spins (the reason to record it at all); whatever the feature turns out to be; paytable screen |

### Recording notes
- **Titles 1–7 all have a bonus buy.** Buy them. Capture the **buy menu screen itself** in every case — buy prices in x-bet are unpublished for the entire catalogue (§8) and the menu is the only source.
- **Titles 8–10 have no buy button** and must be farmed in base game. Budget accordingly, or substitute Witchy Wilds / Candy Party / Crown Conquest (all ✅ BUY) if farming time is the constraint.
- **Deliberately skipped:** Candy Party, Candy Rush, Crown Conquest, Forged in Fire, Round Robin, Pigeon Mail, Eggventure, Solar Eclipse, Manor Gray — official copy describes all of these as "classic/traditional slot fundamentals" with no named signature mechanic. Mechanic-redundant against titles 1–7.
- **Skipped Originals:** Penguins Can Fly, Maze Quest, Balance, Minedrop — same burst/crash family as Pinball Peak, one clip covers the format.
- **Priority if only three can be recorded: #2 Deadspin Bonanza, #1 Konbini, #3 Scroll Keeper.** Those three between them settle the additive-vs-multiplicative question for the whole studio.

---

## 7. BUILD PARAMETERS

```json
{ "status": "researching" }
```

---

## 8. GAPS

- Hit frequency: not published by studio or any aggregator for any title.
- Bonus 1-in-N: not published.
- Buy prices in x-bet: not published — official site only tags "Bonus Buy" as a category.
- Base/feature RTP split: not published.
