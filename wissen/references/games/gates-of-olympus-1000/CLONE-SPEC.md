# Gates of Olympus 1000 — Pragmatic Play — clone spec

Source: in-game rules screens, `SLOT REF CORPUS/pragmatic-08-08/gates of olympus 1000/`,
pages 1–4 of 7, captured 2026-08-08. Tags: `[SCREEN]` read directly off the game,
`[DERIVED]` computed here, `[GAP]` not yet captured.

**Why this game matters:** it is the reference implementation of the tumble + multiplier-orb
school that a large share of the modern market copies. If we build one Pragmatic-style game,
this is the one to understand first.

---

## 1. Identity

| | |
|---|---|
| Studio | Pragmatic Play `[SCREEN]` |
| Grid | 6×5 = 30 positions `[SCREEN]` |
| Pay model | **Scatter-pays / pay-anywhere.** Total count of the same symbol anywhere on screen at the end of a spin determines the win. `[SCREEN]` |
| Minimum win cluster | **8 symbols** `[SCREEN]` |
| Reel mechanic | Tumble, **unlimited** cascades until no new win `[SCREEN]` |
| RTP base | **96.50%** `[SCREEN]` |
| RTP with Ante Bet | **96.50%** `[SCREEN]` |
| RTP with Free Spins Buy | **96.49%** `[SCREEN]` |
| Volatility | **5/5** `[SCREEN]` |
| Min bet | $0.20 `[SCREEN]` |
| Max bet | $300.00 `[SCREEN]` |
| Max win | **15 000×** total bet `[SCREEN]` |
| Cap behaviour | On reaching 15 000× the round **ends immediately**, the win is paid up to the cap, and **all remaining features are terminated** `[SCREEN]` |

**Cross-mode RTP spread: 0.01 pp.** Reference point for our own build, which currently runs a
0.23 pp spread (base 95.95% vs buy 95.72%).

## 2. Symbol set and paytable

11 symbols: 4 "premium" objects, 5 gems, 1 scatter, 1 multiplier orb.

The rules screen prints cash values, not multiples. The scatter row identifies the bet: Gates
pays scatter at 3× / 5× / 100× for 4 / 5 / 6, and the screen shows $6 / $10 / $200 — so the
capture was taken at **total bet $2.00**. All values below are converted at that rate. `[DERIVED]`

| Symbol | 8–9 | 10–11 | 12–30 |
|---|---|---|---|
| Crown | 10× | 25× | **50×** |
| Hourglass | 2.5× | 10× | 25× |
| Ring | 2× | 5× | 15× |
| Chalice | 1.5× | 2× | 12× |
| Red gem | 1× | 1.5× | 10× |
| Purple gem | 0.8× | 1.2× | 8× |
| Yellow gem | 0.5× | 1× | 5× |
| Green gem | 0.4× | 0.9× | 4× |
| Blue gem | **0.25×** | 0.75× | 2× |

Scatter (Zeus): 4 → 3× · 5 → 5× · 6 → **100×**. Pays from any position, present on all reels. `[SCREEN]`

**Pay spread, lowest to highest: 0.25× → 50× = 200 : 1.** `[DERIVED]`

Three count bands only (8–9, 10–11, 12–30), not a per-count table. The 12–30 band is a single
flat value across 19 different counts — a large simplification worth copying.

## 3. The multiplier orb — the mechanic that carries the game

Present on all reels. Appears randomly during spins **and** during tumbles, in **both** base game
and free spins. `[SCREEN]`

**Value set — 16 discrete steps:**

```
2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 50, 100, 250, 500, 1000
```
`[SCREEN]` — expressed as × total bet.

This is a **heavy-tailed value distribution**, and it is the single most important structural
fact in the game. The top step is 500× the bottom step. Compare our own build, where the
multiplier is one value growing linearly `+3` per spin to a realistic ceiling around 30–450.

### Combination rule — base game

> "When the tumbling sequence ends, the values of all MULTIPLIER symbols on screen are **added**
> and the total win of the sequence is **multiplied** by the final value." `[SCREEN]`

So orbs are **additive among themselves**, and their **sum multiplies** the accumulated tumble
chain. The tail comes from the value distribution, not from compounding.

### Combination rule — free spins (different, and this is where the tail lives)

> "Whenever a MULTIPLIER symbol appears during the FREE SPINS round **and the spin ends in a
> win**, the multiplier value is **added to the total multiplier**. Whenever a new MULTIPLIER
> symbol appears during the round and leads to a win, the total multiplier is also used to
> multiply the win." `[SCREEN]`

The global multiplier **persists across the whole round** and multiplies every subsequent win.

That is a random sum of heavy-tailed draws accumulated over a random number of spins — itself
heavy-tailed. **This is the structure `../../math/01-volatility-and-distribution-shaping.md`
identifies as the requirement for a reachable tail**, implemented with additive accumulation
rather than multiplicative compounding. Both routes work; this one is simpler to reason about
and to certify.

Note the gating condition: the orb only contributes **if the spin ends in a win**. An orb landing
on a dead spin is wasted. That is a real RTP control lever and it is easy to miss.

## 4. Free spins

| | |
|---|---|
| Trigger | **4+ scatters** anywhere `[SCREEN]` |
| Spins awarded | **15** `[SCREEN]` |
| Retrigger | **3+ scatters** during the round → **+5 spins** `[SCREEN]` |
| Multiplier | global, accumulating, persists for the whole round `[SCREEN]` |
| Reel set | **special reels are used during free spins** `[SCREEN]` |

The special free-spins reel set is a separate weight table — the same split our own build lacks
(one shared table, which is why no lever moves base RTP without dragging feature RTP with it;
see `00-MATH-PLAYBOOK.md` §R.2 step 2.1).

## 5. Ante bet and bonus buy

Bet is expressed as a **bet multiplier over a coin value**, and the ante is a change to that
multiplier rather than a separate toggle:

| Mode | Bet multiplier | Effect |
|---|---|---|
| Normal | **20×** | buy available |
| Ante | **25×** | **double** chance of natural free spins, more scatters on the reels, **buy disabled** |

25 / 20 = **1.25**, the classic +25% ante, expressed structurally instead of as a surcharge. `[DERIVED]`

**Free Spins Buy: 100× total bet**, guarantees **4 scatters** on the triggering spin. Disabled
while the 25× ante is active. `[SCREEN]`

Both exclusions are deliberate: allowing ante and buy simultaneously would let a player stack two
trigger-frequency boosts and break the RTP band.

## 5b. Measured timings and presentation `[EXT]`

Source: `gates-of-olympus-1000_aufnahme_basegame.mov`, 2194×1242, 48 kHz stereo, **VFR — container
claims 60/1, real `avg_frame_rate` 57.62**. Frame step used: 2 frames = **34.7 ms**. Resolution
limit ~17 ms; nothing below that is measurable from this file.

### Counter roll-up — window 75.000–76.388 s

Displayed win value sampled every 34.7 ms:

```
0.25 → 0.28 → 0.31 → 0.33 → 0.36 → 0.39 → 0.42 → 0.45 → 0.49 → 0.50 (clamp)
```

| | |
|---|---|
| Increment per 34.7 ms step | 0.03, 0.03, 0.02, 0.03, 0.03, 0.03, 0.03, 0.04, **0.01** |
| Curve | **essentially linear**, with a single decelerating step at the end |
| Measured span 0.25 → 0.50 | 9 steps = **312 ms** |
| Extrapolated full roll from 0 | **≈ 580 ms** for a small win (0.25× bet) |

The near-linear roll with a soft landing contradicts the common assumption that slot counters
ease in and out. For a small win Pragmatic runs it flat and just clamps. Larger wins likely use a
different profile — unmeasured, see gaps.

### Tumble cycle

After the counter clamps, the cyan win-highlight boxes clear and the board is repopulated within
**≈ 240–310 ms** (frames 10 → 17-19 of the window). That covers removal plus refill, not the
subsequent evaluation.

### Presentation elements observed

- **Win highlight**: winning symbols get a **cyan rounded-rectangle outline** drawn per cell, with
  the win value printed inside the cluster. Boxes persist through the roll-up, clear on tumble.
- **Tumble removal**: symbols burst with orange/gold fire particles rather than simply vanishing.
- **`TUMBLE-GEWINN` counter**: a persistent banner **top centre**, separate from the main win
  field, accumulating across the whole cascade chain. Our build has no equivalent — the running
  total of a chain is invisible to the player.
- **Rotating marquee ticker** along the top edge, cycling instructional and state messages:
  `SYMBOLE GEWINNEN AN BELIEBIGER STELLE AUF DEM BILDSCHIRM` ·
  `4× ⚡ ERHALTEN SIE GRATISDREHUNGEN` · `MULTIPLIZIERT DEN TUMBLE-GEWINN` ·
  `GEWINNEN SIE BIS ZUM 15.000× EINSATZ` · `MACHEN SIE IHREN EINSATZ!` · `VIEL GLÜCK!`
  It teaches the mechanics during play and fills dead time. **We have nothing like it.**
- **Intro screen** shows the multiplier orbs with example values (1000×, 100×, 5×, 3×) and the
  5/5 volatility badge, with a "don't show again" checkbox.
- **Ante confirmed on screen**: total bet alternates between **$2.00 and $2.50** across the
  recording — coin value $0.10 at bet multiplier 20× vs 25×, exactly as the rules page states.

## 6. What to copy

1. **The heavy-tailed multiplier value set.** 16 steps spanning 2× to 1000×. This is the cheapest
   tail we can buy and it needs no new mechanic — just a value distribution.
2. **The persistent accumulating global multiplier in free spins**, with the win-gated
   contribution rule.
3. **Separate base and free-spins reel sets.** Prerequisite for controlling the two RTP pools
   independently.
4. **Three-band paytable** (8–9 / 10–11 / 12–30) instead of a per-count table. Far less to tune.
5. **The 200:1 pay spread.** Ours is roughly 62:1 — a structural difference, not a detail.
6. **Cross-mode RTP within 0.01 pp.**
7. **Mutually exclusive ante and buy.**

## BUILD PARAMETERS (machine-readable)

```json
{
  "game": "Gates of Olympus 1000",
  "studio": "Pragmatic Play",
  "grid": { "reels": 6, "rows": 5, "positions": 30 },
  "payModel": "scatter-pays-anywhere",
  "minClusterSize": 8,
  "tumble": { "enabled": true, "maxCascades": null },
  "rtp": { "base": 0.9650, "ante": 0.9650, "buy": 0.9649, "spreadPp": 0.01 },
  "volatility": "5/5",
  "betLimits": { "minTotal": 0.20, "maxTotal": 300.00, "betMultiplierNormal": 20, "betMultiplierAnte": 25 },
  "paytableXBet": {
    "crown":      { "8-9": 10,   "10-11": 25,   "12-30": 50 },
    "hourglass":  { "8-9": 2.5,  "10-11": 10,   "12-30": 25 },
    "ring":       { "8-9": 2,    "10-11": 5,    "12-30": 15 },
    "chalice":    { "8-9": 1.5,  "10-11": 2,    "12-30": 12 },
    "gemRed":     { "8-9": 1,    "10-11": 1.5,  "12-30": 10 },
    "gemPurple":  { "8-9": 0.8,  "10-11": 1.2,  "12-30": 8 },
    "gemYellow":  { "8-9": 0.5,  "10-11": 1,    "12-30": 5 },
    "gemGreen":   { "8-9": 0.4,  "10-11": 0.9,  "12-30": 4 },
    "gemBlue":    { "8-9": 0.25, "10-11": 0.75, "12-30": 2 }
  },
  "payScatterXBet": { "4": 3, "5": 5, "6": 100 },
  "paySpreadRatio": 200,
  "multiplierOrb": {
    "values": [2,3,4,5,6,8,10,12,15,20,25,50,100,250,500,1000],
    "presentOn": "all reels",
    "appearsIn": ["base", "freespins"],
    "appearsDuring": ["spin", "tumble"],
    "baseRule": "sum of orbs on screen at end of tumble sequence multiplies the sequence total",
    "freeSpinsRule": "value added to a persistent global multiplier, but only if the spin ends in a win; global multiplier then multiplies every subsequent win for the whole round"
  },
  "freeSpins": {
    "triggerScatters": 4,
    "spinsAwarded": 15,
    "retriggerScatters": 3,
    "retriggerSpins": 5,
    "specialReelSet": true
  },
  "anteBet": { "multiplier": 1.25, "effect": "double natural trigger chance", "buyDisabled": true },
  "buy": { "priceXBet": 100, "guarantees": "4 scatters on triggering spin", "disabledWithAnte": true },
  "maxWinX": 15000,
  "capBehaviour": "round ends immediately, win paid to cap, remaining features terminated",
  "timingsMs": {
    "counterRollUpSmallWin": 580,
    "counterRollUpCurve": "linear with a single decelerating final step",
    "counterRollUpMeasuredSpan": { "fromX": 0.125, "toX": 0.25, "ms": 312 },
    "tumbleRemovalPlusRefill": [240, 310],
    "frameStepUsedMs": 34.7,
    "sourceAvgFps": 57.62,
    "resolutionLimitMs": 17
  },
  "presentation": {
    "winHighlight": "cyan rounded-rectangle outline per winning cell, win value printed in cluster",
    "tumbleRemoval": "orange/gold fire particle burst",
    "runningTotalBanner": "TUMBLE-GEWINN, top centre, persists across the cascade chain",
    "marqueeTicker": true,
    "introScreen": "multiplier orb examples + volatility badge + don't-show-again"
  }
}
```

## GAPS
- Multiplier orb **appearance probability** and the probability weights across the 16 values.
  Not published; would need frame-counting across a long recording, and even then only the
  observed distribution.
- Natural free-spins **trigger frequency** (1-in-N), both normal and ante. Not published.
- The free-spins **special reel set** composition — only its existence is stated.
- Base-vs-feature **RTP split**. Not published.
- Whether the orb's win-gating in free spins also applies in the base game (the base rule as
  printed does not mention a win condition — worth confirming from video).
