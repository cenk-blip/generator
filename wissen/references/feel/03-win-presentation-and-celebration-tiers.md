# Win presentation and celebration tiers

Scope: 2021+ web slots. Two evidence classes carry this document.

1. **`[MEASURED]` — Stake Engine `web-sdk`**, open source, cloned and read locally. This is a
   complete, shipping win-presentation implementation with named tiers, per-tier durations,
   particle configs, dim alpha and skip handling. Every number here is a literal from the
   source, not a reconstruction.
2. **`[MEASURED]` — frame timing from the local recording corpus** (`SLOT REF CORPUS`), read
   through presentation timestamps, never frame counts (the corpus is VFR — see
   `references/_corpus/00-reference-recordings-index.md`). Four studios measured:
   Paperclip Gaming, Pragmatic Play, Relax Gaming, Nolimit City.

`[DERIVED]` = computed from those two. `[OBSERVED]` = read off a rendered frame without a
second confirming signal. `[ESTIMATE]` = flagged and never presented as fact.

**Upstream re-verification, 2026-08-08.** `winLevelMap.ts`, `particleConfig/fountain.ts`,
`particleCoin.ts` and `apps/lines/src/game/config.ts` were re-fetched from
`StakeEngine/web-sdk@main` and every value in §1.1, §7.1, §7.2 and §7.3 matched the local read
exactly. The SDK is a moving target; re-run this check before trusting the tables. `[MEASURED]`
[1][2][3][19]

---

## 1. The tier ladder — what studios actually call the tiers

There is no industry-standard ladder. The "Nice / Big / Mega / Epic / Insane / Max" sequence is
a convention, not a spec, and three of the four studios measured do not use it.

| Studio | Game | Ladder actually used | Tier word shown? | Confidence |
|---|---|---|---|---|
| Stake Engine (reference SDK) | `apps/lines`, `ways`, `cluster`, `scatter`, `price`, `number-picker` | zero · standard · small · nice · substantial · **BIG WIN** · **SUPER WIN** · **MEGA WIN** · **EPIC WIN!** · **MAX WIN** | Only levels 6–10 | `[MEASURED]` [1] |
| Pragmatic Play | The Dog House | **NICE!** · **SUPERB!** (higher tiers not reached in corpus) | Yes, above the plaque | `[MEASURED]` [11] |
| Paperclip Gaming | Motor Ways | **BIG WIN** (higher tiers not reached in corpus) | Yes, as the banner | `[MEASURED]` [10] |
| Relax Gaming | Hazakura Ways | No tier word — generic "HERZLICHEN GLÜCKWUNSCH! / SIE HABEN GEWONNEN" scroll | No | `[MEASURED]` [12] |
| Nolimit City | True Grit Redemption 2 | **No tier-word ladder at all.** Escalating *art vignette* behind a large gold numeral | No | `[MEASURED]` [13] |

The Nolimit City result is the important one. NLC replaces the word ladder with an art ladder:
each escalation step swaps the illustration behind the number (character portrait → close-up →
blood → "You found me…"), and the numeral itself is the only readout. Copying a
`BIG WIN / MEGA WIN` banner into an NLC-style game is a genre error.

### 1.1 Stake Engine tier table — the literal source values

From `apps/<game>/src/game/winLevelMap.ts`. **Byte-identical across all six sample apps** —
`diff` returns nothing between `lines`, `ways`, `cluster`, `scatter`, `price` and
`number-picker`. Treat this as the SDK's house default. `[MEASURED]` [1]

| level | alias | type | banner text | `presentDuration` | bgm track | spine intro/idle/outro |
|---|---|---|---|---|---|---|
| 1 | `zero` | small | — | **0 ms** | — | — |
| 2 | `standard` | small | — | **600 ms** | — | — |
| 3 | `small` | small | — | **1 000 ms** | — | — |
| 4 | `nice` | medium | — | **1 500 ms** | — | — |
| 5 | `substantial` | medium | — | **2 000 ms** | — | — |
| 6 | `big` | big | `BIG WIN` | **6 000 ms** | `bgm_winlevel_big` | `big_win_intro` / `_idle` / `_exit` |
| 7 | `superwin` | big | `SUPER WIN` | **18 000 ms** | `bgm_winlevel_superwin` | `super_win_intro` / `_idle` / `_exit` |
| 8 | `mega` | big | `MEGA WIN` | **20 000 ms** | `bgm_winlevel_mega` | `mega_win_intro` / `_idle` / `_exit` |
| 9 | `epic` | big | `EPIC WIN!` | **26 000 ms** | `bgm_winlevel_epic` | `epic_win_intro` / `_idle` / `_exit` |
| 10 | `max` | big | `MAX WIN` | **32 000 ms** | `bgm_winlevel_max` | `max_win_intro` / `_idle` / `_exit` |

`presentDuration` **is** the count-up duration — `Win.svelte` passes it straight into
`WinCountUpProvider` as `duration`. There is no separate "hold" value; the hold is whatever the
Spine `_idle` loop fills between count-end and dismissal, plus a fixed 300 ms. `[MEASURED]` [4]

Note the gap in the ladder: 6 000 → 18 000 ms between `big` and `superwin` is a **3× jump**,
the largest single step. From `superwin` up the increments are +2 000, +6 000, +6 000 ms. The
ladder is deliberately back-loaded — the first "real" celebration is cheap, everything above it
is expensive.

### 1.2 x-bet thresholds — derived from 7 928 real `setWin` events

The SDK ships the threshold *mechanism* (`createGetWinLevelDataByBookEventAmount` in
`packages/utils-shared/winLevel.ts`) but the sample games never populate
`winLevelToBetAmountMultiplierThresholdMaps` — `winLevel` arrives pre-computed from the math
engine in the `setWin` book event. `[MEASURED]` [7][9]

So the thresholds were recovered empirically. Every `setWin` event in every app's
`src/stories/data/*.ts` was extracted and bucketed by `winLevel`. `betAmountMultiplier =
bookEventAmount / BOOK_AMOUNT_MULTIPLIER`, and `BOOK_AMOUNT_MULTIPLIER = 100`. `[MEASURED]` [7]

| level | alias | n events | observed min | observed max | **threshold** | boundary proof |
|---|---|---|---|---|---|---|
| 1 | `zero` | — | — | — | **0×** (no win) | — |
| 2 | `standard` | 4 939 | 0.10× | 0.90× | **> 0×** | — |
| 3 | `small` | 1 015 | 1.00× | 2.00×\* | **≥ 1×** | `amount:100 → L3` × 654 |
| 4 | `nice` | 1 188 | 2.00× | 4.90× | **≥ 2×** | `amount:200 → L4` × 461 (vs L3 × 1) |
| 5 | `substantial` | 540 | 5.00× | 14.40× | **≥ 5×** | `amount:500 → L5` × 208 |
| 6 | `big` | 94 | 15.00× | 29.00× | **≥ 15×** | `amount:1500 → L6` × 23 |
| 7 | `superwin` | 54 | 30.00× | 48.00× | **≥ 30×** | `amount:3000 → L7` × 12 |
| 8 | `mega` | 38 | 50.00× | 98.50× | **≥ 50×** | `amount:5000 → L8` × 2 |
| 9 | `epic` | 60 | 100.00× | 2 538.00× | **≥ 100×** | `amount:10000 → L9` × 2 |
| 10 | `max` | 0 | — | — | **= game max win** (5 000× in `apps/lines/config.ts`) | never sampled |

\* one single `amount:200 → winLevel:3` outlier against 461 hand-authored `amount:200 →
winLevel:4`. Treated as a data-entry slip, not a boundary. `[DERIVED]` [8]

Per-app consistency check — the same ladder falls out of every game family independently,
which is what makes this `[DERIVED]` rather than `[ESTIMATE]`:

| app | L3 min | L4 min | L5 min | L6 min | L7 min | L8 min | L9 min |
|---|---|---|---|---|---|---|---|
| lines | 1.00× | 2.00× | 5.00× | 15.00× | 30.00× | 50.00× | 100.00× |
| ways | 1.00× | 2.00× | 5.00× | 15.00× | 30.00× | 59.40× | 100.00× |
| cluster | 1.20× | 3.00× | 5.00× | 18.00× | 31.50× | 54.00× | 102.00× |
| price | 1.00× | 2.00× | 5.00× | 16.00× | 30.00× | 50.00× | 104.00× |

The ladder is **1 · 2 · 5 · 15 · 30 · 50 · 100** — a 1-2-5 decade series through 5×, then
roughly doubling. Only levels 6+ get a banner, so the *visible* celebration ladder starts at
**15× bet**.

The `apps/lines` game these thresholds sit on: **5 reels × 3 rows, 20 paylines, RTP 0.97,
`max_win: 5000.0`** (both `base` and `bonus` bet modes). So `epic` at 100× is 2 % of max win and
the `max` banner fires only at exactly **5 000×**. Ported to a game with a different cap the
top of the ladder must be re-anchored — 100× on a 50 000× game is not an `EPIC WIN`.
`[MEASURED]` [19]

### 1.3 Measured thresholds from commercial games

| Studio / game | Tier | Win | Bet | **x-bet** | Confidence |
|---|---|---|---|---|---|
| Pragmatic — The Dog House | `NICE!` | $2.10 | $2.00 | **1.05×** | `[MEASURED]` [11] |
| Pragmatic — The Dog House | `NICE!` | $50.00 | $2.00 | **25.0×** | `[MEASURED]` [11] |
| Pragmatic — The Dog House | `SUPERB!` | $105.00 | $2.00 | **52.5×** | `[MEASURED]` [11] |
| Paperclip — Motor Ways | `BIG WIN` | $26.20 | $1.00 | **26.2×** | `[MEASURED]` [10] |
| Paperclip — Motor Ways | `BIG WIN` | $27.50 | $1.00 | **27.5×** | `[MEASURED]` [10] |
| Relax — Hazakura Ways | *(no tier word)* | €44.40 | €3.00 | **14.8×** | `[MEASURED]` [12] |

The Pragmatic `NICE!` band therefore spans **at least 1.05× → 25.0×** and `SUPERB!` is reached
by **52.5×**. The boundary sits somewhere in **(25×, 52.5×]** — most likely 50×, matching the
Stake Engine `mega` step, but this is `[ESTIMATE]` until a win in that window is captured.

---

## 2. Counter roll-up — duration, curve, tick rate

### 2.1 The headline result: real roll-ups are linear

**Every roll-up measured is linear.** Four independent confirmations, three empirical and one
from source:

| Source | Evidence | Deviation from linear |
|---|---|---|
| Paperclip Motor Ways | 12 consecutive native frames → 11 per-frame Δ = 0.56 / 0.59 / 0.56 / 0.59 / 0.56 / 0.60 / 0.59 / 0.60 / 0.55 / 0.60 / 0.59 x-bet | mean **0.5809**, min 0.55, max 0.60 → max deviation **0.031 = 5.3 %**. Fully explained by 2-dp display quantisation (±0.01 per Δ) + VFR interval jitter: 0.55 and 0.60 correspond to 15.8 ms and 17.2 ms at 34.9 x-bet/s, both inside a 57.4 fps VFR stream. **No monotonic trend across the 11 Δ** — an ease would show one. |
| Pragmatic The Dog House (`NICE!`) | **12** samples at 1.000 s: 2.46 → 6.63 → 10.80 → 14.96 → 19.13 → 23.30 → 27.46 → 31.63 → 35.80 → 39.96 → 44.13 → 48.30 | Δ = **4.17/s**, **11** consecutive steps, spread 4.16–4.17 (= 1-cent sampling grain) |
| Pragmatic The Dog House (`SUPERB!`) | **24** samples at 1.000 s: 23.15 → 26.65 → … → 103.70 (103.70 − 23.15 = 80.55 = 23 × 3.50) | Δ = **3.50/s**, **23** consecutive steps |
| Stake Engine SDK | `countUpAmount.set(props.amount, { duration })` — **no `easing` argument passed**. Svelte 5 `Tween` defaults, read from `packages/svelte/src/motion/tweened.js`: `delay = 0, duration = 400, easing = linear` where `linear` is `t => t` | **zero, by construction** |

`[MEASURED]` [10][11][5][16]

That last row closes what was previously a gap: the SDK count-up is linear *from source*, not
just by inference from the corpus. Svelte's `Tween` default easing is the identity function.

**The "terminal clamp" is a sampling artefact, not counter behaviour.** The final sample in each
trace is short because the count *ended part-way through a sample interval*, not because the
counter decelerated:

| Trace | Last full sample | Final value | Short Δ | Sample interval | Count ended this far into it |
|---|---|---|---|---|---|
| Dog House `NICE!` | 48.30 | 50.00 | +1.70 vs +4.1667 cadence | 1 000 ms | 1.70 ÷ 4.1667 = **408 ms** |
| Dog House `SUPERB!` | 103.70 | 105.00 | +1.30 vs +3.50 cadence | 1 000 ms | 1.30 ÷ 3.50 = **371 ms** |
| Motor Ways | 25.01 | 26.20 | +1.19 vs +1.745 cadence | 50 ms (3 native frames) | 1.19 ÷ 34.9 = **34 ms** |

Every one is < 1 sample interval. There is no ease-out anywhere in the data.

What *does* ease is the **opacity** of the counter, not its value. On Motor Ways the numeral
fades in while already incrementing at full rate. Converting the observed counter *values* to
elapsed time at 34.9 x-bet/s: the frames reading 2.31 and 2.90 (t ≈ **66 ms** and **83 ms**) are
visibly translucent; full opacity by the frame reading 6.95, i.e. t ≈ **199 ms**. Counter
opacity envelope ≈ **200 ms fade-in, starting with the count**. `[OBSERVED]` [10]

**Build implication:** ship linear. Spend the easing budget on the 550 ms banner entrance (§4.1)
and the 200 ms counter opacity envelope instead. An eased counter is a deliberate deviation from
what four shipping studios and the reference SDK all do.

### 2.2 Tick rate

| Property | Value | Confidence |
|---|---|---|
| Stake Engine update driver | `svelte/motion` `Tween`, rAF-driven → **display refresh rate**, 60 Hz typical | `[MEASURED]` [5] |
| Motor Ways observed value change | **every native frame** — 12/12 consecutive frames differ | `[MEASURED]` [10] |
| Motor Ways frame interval | 16.67 ms → **60 Hz** | `[MEASURED]` [10] |
| Motor Ways per-frame increment | **0.581 x-bet/frame** → 0.581 × 60 = **34.9 x-bet/s**, matching §2.3 | `[DERIVED]` [10] |
| Dog House observed value change | ≥ 2 Hz confirmed at 2 fps sampling; per-frame not separately verified | `[OBSERVED]` [11] |
| Quantisation | none — the counter shows raw currency, 2 dp, no rounding to "nice" steps | `[MEASURED]` [10][11] |

There is no sub-60 Hz "chunky" tick in any measured game. The digits change every frame.

### 2.3 Three competing duration models

The biggest architectural fork in win presentation. Three models across the four studios
measured — and the two extremes differ by **15×** in wall-clock length for a comparable
multiplier (§13.2).

**Model A — fixed duration per tier** (Stake Engine, Pragmatic Play)

Duration is a constant of the tier. The per-tick increment is `finalWin / tierDuration`, so a
bigger win inside the same tier simply counts faster.

| Studio | Tier | Final | Rate | **Duration** | Check |
|---|---|---|---|---|---|
| Pragmatic — Dog House | `NICE!` | $50.00 | $4.1667/s | **12.000 s** | 50 ÷ 4.1667 = 12.000 |
| Pragmatic — Dog House | `SUPERB!` | $105.00 | $3.5000/s | **30.000 s** | 105 ÷ 3.5 = 30.000 |

Both land on round numbers to 4 significant figures from two independently measured rates.
That is not coincidence — Pragmatic's tier durations are **12 s** and **30 s**. `[DERIVED]` [11]

Stake Engine is explicitly Model A: `presentDuration` per level, passed as `duration`. `[MEASURED]` [1][4]

**Model B — fixed rate, duration scales with win** (Paperclip Motor Ways)

| Studio | Tier | Final | Rate | Duration | Check |
|---|---|---|---|---|---|
| Paperclip — Motor Ways | `BIG WIN` | 26.20 @ $1 bet | **34.9 x-bet/s** | **750 ms** | 26.20 ÷ 34.9 = 0.751 s |

A 26.2× win rolls in 750 ms. Under Model B a 100× win in the same game takes **2.865 s**
(100 ÷ 34.9) and the 5 000× SDK cap would take **143 s** — which is why Model B needs an upper
clamp in any game with a long tail. Motor Ways' whole presentation is **2.05 s** against Dog
House's **31.0 s** for a 2× larger multiplier. `[MEASURED]` [10][11]

**Model C — no roll-up at all** (Relax Gaming, free-spin outro)

Hazakura Ways presents the free-spins total **already at its final value**. The numeral
cross-fades in over ≈ 130 ms (≈ 5 frames at 57 fps) alongside the scroll; sampling at 30 fps
across the full window 116.55 s → 118.40 s shows `44.40` in every frame in which the numeral is
legible. There is no count. `[MEASURED]` [12]

### 2.4 Roll-up cheat-sheet

| Model | Rate | Duration | Studios | When to use |
|---|---|---|---|---|
| A: fixed duration | `final ÷ tierDuration` | constant per tier | Stake Engine, Pragmatic | Long, ceremonial, buy-bonus-heavy games |
| B: fixed rate | constant x-bet/s | `final ÷ rate` | Paperclip | Fast base game, high spin throughput |
| C: none | ∞ | ≈ 130 ms cross-fade | Relax (FS outro) | Feature outros where the total is already on screen |

There is no consensus even inside one tier: for a win in the 25×–27× band the three studios
spend **750 ms** (Motor Ways), **6 000 ms** (SDK `big`) and **12 000 ms** (Dog House `NICE!`) —
a **16× spread**. Pick a side deliberately.

Hybrid (`[ESTIMATE]`, no measured example): fixed rate with per-tier bounds,
`durationMs = clamp(final_x / 34.9 × 1000, minTierMs, maxTierMs)`. Rate 34.9 x-bet/s is the only
measured fixed rate [10]; `maxTierMs` is the SDK `presentDuration` [1]; `minTierMs` is the
tier's own threshold at that rate, floored at the 750 ms Motor Ways minimum.

| alias | threshold ÷ 34.9 | **minTierMs** | **maxTierMs** | ceiling binds above |
|---|---|---|---|---|
| `big` (15×) | 430 ms | **750** | **6 000** | 209× (outside tier — never binds) |
| `superwin` (30×) | 860 ms | **860** | **18 000** | 628× (never binds) |
| `mega` (50×) | 1 433 ms | **1 433** | **20 000** | 698× (never binds) |
| `epic` (100×) | 2 865 ms | **2 865** | **26 000** | **907×** |
| `max` (5 000×) | 143 267 ms | **32 000** | **32 000** | always binds |

Read the last column before shipping this: at 34.9 x-bet/s the ceiling is inert below `epic`, so
the hybrid is effectively pure Model B for every tier a player sees weekly and pure Model A only
at `epic`/`max`. That is the point — but confirm it is the behaviour you want.

---

## 3. The step-up — banner upgrading mid-count

**This did not occur in any measured commercial game.** Both studios that show a tier word
display the **final** tier from the banner's first frame.

| Evidence | Value | Confidence |
|---|---|---|
| Dog House `SUPERB!` roll-up, first legible frame | counter `$1.27` (0.64× bet), banner already reads **SUPERB!** | `[MEASURED]` [11] |
| Dog House `SUPERB!` roll-up, all **24** sampled frames (1.000 s cadence, $23.15 → $103.70 = **11.58× → 51.85× bet**) | banner text never changes | `[MEASURED]` [11] |
| Motor Ways `BIG WIN`, 3 separate events | banner text never changes | `[MEASURED]` [10] |
| Stake Engine `setWin` handler | one `winLevel` per book event; `winUpdate` is broadcast once with a single `winLevelData` | `[MEASURED]` [6] |

The Stake Engine architecture makes a mid-count upgrade structurally impossible in one event:
`setWin` carries exactly one `winLevel`, and `Win.svelte` reads `winLevelData.presentDuration`
once to size the count. `[MEASURED]` [4][6]

### 3.1 How a step-up would have to be built

A real escalation ladder needs the math layer to emit **one `setWin` per tier crossed**, each
with the partial amount at that boundary. The frontend then chains them. Structure:

```
setWin { amount: 1500,  winLevel: 6 }   // count 0 → 15×,  banner BIG WIN
setWin { amount: 3000,  winLevel: 7 }   // count 15× → 30×, banner SUPER WIN
setWin { amount: 7200,  winLevel: 8 }   // count 30× → 72×, banner MEGA WIN
```

Each handler `await`s the previous. Timing budget for the swap itself, all `[ESTIMATE]` —
no measured commercial example exists in this corpus:

| Sub-phase | Proposed | Rationale |
|---|---|---|
| Counter freeze at boundary value | 0 ms | freezing reads as a stall; keep counting through |
| Old banner exit (scale 1 → 1.35, alpha 1 → 0) | 120 ms, `ease-in` | must clear before the new one lands |
| Gap (screen holds counter only) | 40 ms | one clean beat, ~2.4 frames at 60 Hz |
| New banner entrance | **550 ms**, trapezoidal 175 / 225 / 150 ms (§4.1) | consistency with a first-frame entrance |
| Counter rate change | instant at the boundary | rate = `(nextAmount − thisAmount) / nextTierDuration` |
| Screenshake on upgrade | 1 impulse, see §6 | this is the moment that earns a shake |
| **Total swap overhead** | **160 ms** | |

Anchor the swap to the *counter crossing the threshold*, not to a fixed offset — the number and
the word must change on the same frame or the illusion breaks. Measured comparison point: Motor
Ways' banner impact peak lands at 34.598 s while the count completed at 34.415 s, i.e. the word
arrives **183 ms after** the number settles. That ordering (number first, word second) is what a
step-up should invert. `[MEASURED]` [10]

---

## 4. Banner entrance and exit

### 4.1 Measured — Paperclip Gaming, Motor Ways, `BIG WIN` @ 26.20×

Full event, timestamps from `pts_time`, source 2114×1178, 57.4 fps avg, VFR. `[MEASURED]` [10]

| Phase | Start (s) | End (s) | **Duration** | Curve |
|---|---|---|---|---|
| Count-up starts | 33.665 | 34.415 | **750 ms** | linear |
| Background dim fades in | 33.690 | 33.915 | **225 ms** | ease-out, **1.8 % alpha overshoot** (α 0.407 → settles 0.400), see §5 |
| Banner letters fly in | 34.048 | 34.598 | **550 ms** | **trapezoidal velocity 31.8 / 40.9 / 27.3 %** — not a cubic S-curve, see below |
| Impact flash | 34.598 | 34.632 | **34 ms** | 2.04-frame spike at 16.67 ms |
| Banner idle loop | 34.632 | 35.465 | **833 ms** | looping; luminance decays 122.7 → 114.0 = **−8.7 luma = −7.1 % over the loop = −10.4 luma/s** |
| Banner exit | 35.465 | 35.548 | **83 ms** | near-linear, very fast |
| Background dim fades out | 35.548 | 35.715 | **167 ms** | ease-in (accelerating) |
| **Total presentation** | **33.665** | **35.715** | **2 050 ms** | |

Entrance curve, sampled as banner-band mean luma. **22 Δ samples across the 550 ms entrance
window ⇒ 25.0 ms per sample** (not the 16.67 ms native interval — the trace is decimated):

```
+0.17 +0.40 +0.66 +1.14 +1.65 +2.30 +2.91 | +3.87 +4.01 +3.99 +3.99 +3.77 +3.70 +3.69 +3.99 +3.87 | +3.25 +2.43 +2.39 +1.18 +1.52 +0.44
└────── 7 Δ, accelerating ─────┘  └────── 9 Δ, constant plateau ─────┘  └── 6 Δ, decelerating ──┘
   Σ = 9.23 luma  (16.7 %)            Σ = 34.88 luma  (63.1 %)             Σ = 11.21 luma (20.3 %)
```

Total rise 55.32 luma. Plateau mean **3.876 luma/sample**, range 3.69–4.01 = **constant to
±4.1 %**. The transferable numbers are the **phase fractions — 31.8 % / 40.9 % / 27.3 % of the
entrance** (7 : 9 : 6 samples), which are invariant to the sample rate. Applied to the measured
550 ms window: `[DERIVED]` [10]

| Phase | Fraction | Duration @ 550 ms |
|---|---|---|
| Accelerate | 31.8 % | **175 ms** |
| Constant | 40.9 % | **225 ms** |
| Decelerate | 27.3 % | **150 ms** |

That is a **trapezoidal velocity profile**, not a standard cubic — what a Spine artist authors by
hand. Two ways to reproduce it:

1. **Literal trapezoid** (closest to measured): ramp velocity 0 → v_max over 175 ms, hold
   225 ms, ramp v_max → 0 over 150 ms. Area gives `v_max = distance ÷ 0.3875 s`
   (= 0.5·0.175 + 0.225 + 0.5·0.150).
2. **CSS/GSAP one-liner**: `cubic-bezier(0.45, 0.05, 0.35, 1.0)` over 550 ms — an **eyeball fit,
   not a least-squares fit to the 22 samples**. `[ESTIMATE]`

Caveat on the absolute ms: 22 samples at the source's 17.43 ms mean frame interval would be
383 ms, not 550 ms. Either the trace was decimated (assumed here) or the 550 ms window carries
flat lead-in/out. The fractions hold either way; the ms do not. `[DERIVED]` [10]

Exit is **6.6× faster than entrance** (83 ms vs 550 ms). This asymmetry is the single most
transferable number in this section: celebrations enter slowly and leave abruptly.

| Ratio | Value |
|---|---|
| entrance : exit | **6.63 : 1** |
| dim-in : dim-out | **1.35 : 1** (225 : 167 ms) |
| count : total | **36.6 %** (750 : 2050 ms) |

### 4.2 Stake Engine banner structure

Three Spine tracks on `trackIndex 0`, state-machine driven. `[MEASURED]` [1][4]

| State | Animation | Loop | Advances on |
|---|---|---|---|
| `intro` | `<tier>_win_intro` | no | Spine `complete` event |
| `idle` | `<tier>_win_idle` | **yes** | dismissal |
| `outro` | `<tier>_win_exit` | no | Spine `complete` → `oncomplete()` |

The count-up number is parented **inside** the Spine skeleton via `SpineSlot slotName =
"slot_win_count"`, so the banner's own transform drives the number — the number scales, rotates
and settles with the banner rather than being animated separately. That is the cheap way to get
a number that feels physically attached to its plaque. `[MEASURED]` [4]

Text metrics for the big-win numeral, `apps/lines`: `[MEASURED]` [4]

| Property | Big-win tiers (6–10) | Tiers 1–5 |
|---|---|---|
| `fontFamily` | `gold` (bitmap) | `gold` |
| `fontSize` | `SYMBOL_SIZE × 3.6` = **432 px** | `SYMBOL_SIZE` = **120 px** |
| `maxWidth` | **2130 px** | canvas width ÷ layout scale |
| `anchor` | 0.5 | 0.5 |
| `letterSpacing` | 0 | 0 |
| `fontWeight` | bold | bold |

`SYMBOL_SIZE` = 120 in `lines`/`ways`, 80 in `cluster`. The big-win numeral is therefore
**3.6 symbol cells tall** — it dominates the board by design.

### 4.3 Pragmatic Play banner, The Dog House

| Property | Value | Confidence |
|---|---|---|
| Tier word position | above the plaque, own transform | `[OBSERVED]` [11] |
| Counter carrier | bone-shaped plaque, cream fill, gold rim + glow | `[OBSERVED]` [11] |
| Backing element | radial gold sunburst behind plaque, continuous rotation. **Period not measured** — the 1.000 s sample grid cannot resolve it; needs native-frame extraction (see GAPS) | `[OBSERVED]` [11] |
| Tier word idle | continuous squash/rotate wobble. Bound: letter skew differs between **every** consecutive 1.000 s sample across all 24, so the period is **not an integer divisor of 1.000 s**; amplitude and period not isolated | `[OBSERVED]` [11] |
| Round-total readout | stays visible at the bottom (`GEWINN $121,45`) throughout the celebration | `[MEASURED]` [11] |
| Sub-label | `GRANDIOSER GEWINN` under the total | `[MEASURED]` [11] |
| Banner alpha at first legible frame | partial — fades in with the count | `[OBSERVED]` [11] |

---

## 5. Background dim

| Studio / source | Dim alpha (black) | Fade-in | Fade-out | Applies from | Confidence |
|---|---|---|---|---|---|
| Stake Engine SDK | **0.50** (`backgroundColor 0x000000`, `backgroundAlpha 0.5`) | `FadeContainer` default `Tween` | same | `winLevelData.type === 'big'` → **level 6+ only** | `[MEASURED]` [4] |
| Paperclip — Motor Ways | **0.40** | **225 ms** | **167 ms** | `BIG WIN` | `[MEASURED]` [10] |
| Pragmatic — The Dog House | **≈ 0.75** | **417 ms** | not isolated | `NICE!` and up | `[MEASURED]` [11] |
| Relax — Hazakura Ways | **≈ 0.57** | **≈ 850 ms** | not isolated | FS outro | `[OBSERVED]` [12] |

Alpha derivation, worked for Motor Ways so the method is auditable: the stream is
`color_range=tv`, `bt709`, so luma occupies 16–235. A corner patch (300×200 at x=40, y=40, far
from the banner) reads **Y = 52.72** before and **Y = 38.05** after.

```
alpha = 1 − (Y_dim − 16) / (Y_base − 16)
      = 1 − (38.05 − 16) / (52.72 − 16)
      = 1 − 22.05 / 36.72
      = 0.3995  →  0.40
```

Applying `Y_dim / Y_base` without the 16 offset gives 0.28 and is wrong for `tv` range. Always
check `color_range` before deriving an alpha from a screen capture. `[MEASURED]` [10]

Total dim swing: **Y 52.72 → 38.05 = 14.67 luma**.

Fade-in (Δ per 16.67 ms frame, luma): `−2.61 −1.51 −1.33 −1.42 −1.14 −1.01 −1.09 −0.92 −0.76 …
−0.60 −0.57 −0.58` — first Δ is **4.5× the last**, monotonically shrinking, **ease-out**. It then
dips 1 frame to Y = 37.79 before settling at 38.05. In alpha terms that dip is **α 0.4066 peak →
0.3995 settled = 1.8 % overshoot**, held for one frame (16.67 ms).

Fade-out: `+0.54 +0.84 +0.88 +1.03 +1.32 +1.32 +1.60 +1.89 +2.03 +3.21` — 10 Δ over 167 ms =
**16.7 ms each, exactly 60 Hz**, monotonically accelerating, last Δ **5.9× the first**,
**ease-in**. Completeness check: those 10 Δ sum to **14.66** against the measured 14.67 swing —
the trace covers the whole fade with nothing missing. `[MEASURED]` [10]

The pairing is deliberate: dim arrives gently (ease-out) so it does not read as a hard cut, and
leaves fast (ease-in) so the board is back under the player's hand as soon as possible.

**Dim is the cheapest tier signal available.** Stake Engine uses it as the *only* binary
distinction between "medium" (levels 4–5, no dim, no banner, no text) and "big" (levels 6+, dim
+ banner + Spine + coin loop). If you build one thing to separate tiers, build this.

---

## 6. Screenshake

| Studio / game | Tier | Shake present? | Method | Confidence |
|---|---|---|---|---|
| Paperclip — Motor Ways | `BIG WIN` | **NO** | sub-pixel edge tracking, 31 frames across the impact | `[MEASURED]` [10] |
| Stake Engine SDK | all tiers | **NO** — no shake/offset code in `Win.svelte`, `WinAnimation.svelte` or any emitter event | source read | `[MEASURED]` [4] |
| Pragmatic — The Dog House | `NICE!`, `SUPERB!` | not measured | — | gap |

The Motor Ways test is worth reproducing because a naive luminance trace **falsely indicates a
shake**. A thin band across the UI panel's top edge oscillates above *and* below baseline at the
banner impact — 63.59 → 75.46 → 79.02 → 73.76 → 60.47 → 61.67 → 58.91 → 59.85 → 63.51 over
133 ms — which is the classic signature of an edge translating through the sampling window.

Direct sub-pixel measurement refutes it. A 200×64 patch spanning that edge, column-averaged to
a 1×64 profile per frame, edge located by gradient centroid:

| Frames | Edge row (sub-px) | Max deviation from baseline |
|---|---|---|
| 31 frames, 34.40 → 34.90 s | 45.436 → 45.525 | **0.089 px** |

0.089 px is quantisation noise. **Nothing moves.** The luminance oscillation is a light/shadow
sweep — a shockwave ring passing over the UI — not translation. `[MEASURED]` [10]

Method to copy:

```bash
ffmpeg -ss <t0> -to <t1> -i "<file>" \
  -vf "crop=200:64:<x>:<y>,scale=1:64:flags=area,format=gray" \
  -f rawvideo -pix_fmt gray edge.raw
# then: per 64-byte frame, g[i]=|c[i+1]-c[i]|, edge = Σ g[i]·(i+0.5) / Σ g[i] over ±3 of argmax
```

### 6.1 Recommended shake ladder — `[ESTIMATE]`, explicitly unmeasured

No shake was found in any corpus game, so these are engineering proposals, not observations.
Anchor them to the banner impact frame (Motor Ways: 34.598 s), not to the count start.

| Tier | Amplitude | Duration | Frequency | Decay | Axis |
|---|---|---|---|---|---|
| ≤ `substantial` (< 15×) | 0 px | — | — | — | — |
| `big` (15×) | **4 px** | **160 ms** | 18 Hz | exponential, τ = 55 ms | y only |
| `superwin` (30×) | **7 px** | **220 ms** | 16 Hz | exponential, τ = 75 ms | x + y |
| `mega` (50×) | **10 px** | **280 ms** | 14 Hz | exponential, τ = 95 ms | x + y |
| `epic` (100×) | **14 px** | **340 ms** | 12 Hz | exponential, τ = 115 ms | x + y + 0.4° roll |
| `max` | **20 px** | **420 ms** | 10 Hz | exponential, τ = 145 ms | x + y + 0.8° roll |

Amplitudes are for a 1422×800 design canvas (`DESKTOP_MAIN_SIZES` in the SDK) and should scale
with `mainLayout().scale`. Shake the board container, **never** the UI panel or the counter —
an unreadable number during a celebration is a bug, and the Motor Ways measurement confirms the
UI layer is the one studios leave alone.

---

## 7. Coin and particle bursts

Stake Engine ships a complete, literal particle spec. Base config is
`constants-shared/particleConfig/fountain.ts`, per-tier overrides in
`constants-shared/particleCoin.ts`. `[MEASURED]` [2][3]

### 7.1 Base fountain

| Property | Value |
|---|---|
| `alpha` | 1.0 → 1.0 (no fade) |
| `scale` | 0.3 → 0.4, `minimumScaleMultiplier` 1 |
| `speed` | 700 → 800 px/s, `minimumSpeedMultiplier` 1 |
| `acceleration` | x 0, **y +600 px/s²** (gravity) |
| `maxSpeed` | 0 (uncapped) |
| `startRotation` | **255° → 285°** (upward, ±15° cone) |
| `rotationSpeed` | **−90 → +90 °/s** |
| **`lifetime`** | **6.0 s** (min = max, no variance) |
| `blendMode` | normal |
| `frequency` | 0.4 s → 2.5 particles/s |
| `emitterLifetime` | −1 (infinite) |
| **`maxParticles`** | **100** |
| `spawnType` | rect, 200 × 0 at x = −100 (a horizontal line, not an area) |
| `addAtBack` | false |

Ballistics check: 700 px/s up against 600 px/s² gravity → apex at 1.17 s, apex height 408 px,
return to origin at 2.33 s. With a 6.0 s lifetime a coin spends **3.67 s falling past the
bottom of the board**. That is deliberate — the screen keeps raining after the fountain would
physically have emptied. `[DERIVED]` [3]

### 7.2 Continuous emitter, per tier (`LEVEL_PARTICLE_COIN_MAP`)

`emitterLifetime: −1` — runs for the whole celebration, gated by `emit={!countUpCompleted}` in
`WinCoins.svelte`, i.e. **coins stop the instant the counter lands**. `[MEASURED]` [2][4]

| alias | speed (px/s) | `frequency` | **rate** | spawn width | total emitted over `presentDuration` | hits `maxParticles` 100? |
|---|---|---|---|---|---|---|
| `zero` … `nice` | — | — | **0** | — | 0 | — |
| `substantial` | 300 – 400 | 0.20 s | **5.0/s** | 300 px | 2 000 ms → **10** | no |
| `big` | 650 – 700 | 0.18 s | **5.56/s** | 300 px | 6 000 ms → **33** | no |
| `superwin` | 750 – 800 | 0.15 s | **6.67/s** | 400 px | 18 000 ms → **120** | no |
| `mega` | 850 – 900 | 0.12 s | **8.33/s** | 400 px | 20 000 ms → **167** | no |
| `epic` | 950 – 1050 | 0.11 s | **9.09/s** | 500 px | 26 000 ms → **236** | no |
| `max` | 1100 – 1200 | 0.10 s | **10.0/s** | 500 px | 32 000 ms → **320** | no |

The last column is "no" everywhere, including the tiers that emit 320 coins. `maxParticles` is
**alive at one time**, not cumulative [20] — with a 6.0 s lifetime the old coins are dead long
before the total matters. See the concurrency table below for the number that actually governs
draw calls.

Note the inversion: **higher tiers have a *lower* `frequency` value**. In `@pixi/particle-emitter`
`frequency` is **seconds between spawns**, so `rate = 1 / frequency` — 0.10 s is 10 coins/s,
0.20 s is 5 coins/s. Reading it as "how many per second" inverts the whole ladder. `[MEASURED]`
[20]

Peak concurrent on screen = `rate × min(lifetime 6.0 s, emissionDuration)`, capped at
`maxParticles`. **`emissionDuration` is the tier's `presentDuration`**, because emission is gated
by `emit={!countUpCompleted}` — the naive `rate × 6.0` overstates any tier whose count is shorter
than the 6.0 s lifetime:

| alias | rate × 6.0 s | emission window | **peak concurrent** | vs cap 100 |
|---|---|---|---|---|
| `substantial` | 30 | **2 000 ms** (shorter than lifetime) | **10** | 10 % |
| `big` | 33 | 6 000 ms (= lifetime) | **33** | 33 % |
| `superwin` | 40 | 18 000 ms | **40** | 40 % |
| `mega` | 50 | 20 000 ms | **50** | 50 % |
| `epic` | 55 | 26 000 ms | **55** | 55 % |
| `max` | 60 | 32 000 ms | **60** | 60 % |

`substantial` is the trap: it looks like 30 coins from the emitter config alone, but the count
ends at 2 000 ms and only **10** are ever in flight — a third of the density the config implies,
and the reason §7.4's 2 333 ms arc floor bites hardest there.

So the 100-particle cap is **never binding** — the busiest tier sits at 60 % of it. `maxParticles`
is "maximum alive at a time" [20], so the cap starts biting only if `lifetime` is raised past
`100 ÷ rate`: **20.0 s** at `substantial`, **18.0 s** at `big`, **15.0 s** at `superwin`,
**12.0 s** at `mega`, **11.0 s** at `epic`, **10.0 s** at `max`. At the shipped 6.0 s lifetime
there is **1.67× headroom** even at `max`. `[DERIVED]` [1][2][3][4][20]

### 7.3 One-shot burst variant (`LEVEL_PARTICLE_COIN_MAP_BURST`)

`emitterLifetime: 1` — emits for exactly **1 000 ms** then stops. `scale` locked to 0.35 flat
(no 0.3→0.4 growth). Use this for the banner-impact punch, distinct from the ambient rain. `[MEASURED]` [2]

| alias | speed (px/s) | `frequency` | rate | **coins per burst** | spawn width |
|---|---|---|---|---|---|
| `substantial` | 450 – 550 | 0.0625 s | 16.0/s | **16** | 300 px |
| `big` | 700 – 750 | 0.0450 s | 22.2/s | **22** | 300 px |
| `superwin` | 800 – 850 | 0.0375 s | 26.7/s | **27** | 300 px |
| `mega` | 900 – 950 | 0.0300 s | 33.3/s | **33** | 400 px |
| `epic` | 1000 – 1100 | 0.0275 s | 36.4/s | **36** | 400 px |
| `max` | 1150 – 1250 | 0.0200 s | 50.0/s | **50** | 450 px |

Burst speeds run **exactly +50 px/s hotter** than the continuous emitter at `big`, `superwin`,
`mega`, `epic` and `max`, and **+150 px/s** at `substantial` (300–400 → 450–550) — the only tier
that breaks the pattern. Spawn width is **narrower at three tiers only**: `superwin` 400 → 300,
`epic` 500 → 400, `max` 500 → 450; **identical** at `substantial`, `big` and `mega`. The burst is
not uniformly "a tighter, faster column" — it is a faster column that narrows only in the top
half of the ladder. `[DERIVED]` [2]

### 7.4 Observed particles in commercial games

| Game | Particles | Confidence |
|---|---|---|
| Pragmatic — The Dog House, `SUPERB!` | ~30+ gold coins visible simultaneously; full-screen rain, coins in front of *and* behind the banner; continuous for the whole 30 s | `[OBSERVED]` [11] |
| Paperclip — Motor Ways, `BIG WIN` | no coin rain; a single wrench/bolt prop rides in with the banner | `[OBSERVED]` [10] |

Duration and particle budget are coupled, and the coupling has a hard number in it. From the
§7.1 ballistics, a coin's full arc — launch to return-to-origin — is **2 333 ms**. A celebration
shorter than that never shows a single coin complete its trajectory; the player sees coins
appear and the screen cut. Motor Ways' total is **2 050 ms**, i.e. **88 % of one arc**, which is
why it ships a single prop instead of a fountain. `[DERIVED]` [3][10]

| Threshold | Value | Basis |
|---|---|---|
| Hard floor — one coin completes its arc | **2 333 ms** | apex 1.17 s × 2, measured `speed 700` / `accelerationY 600` |
| Reads as a *fountain* (several arcs overlapping) | **≈ 3 000 ms** `[ESTIMATE]` | one arc + ~0.7 s to put 3–4 coins in flight at the `big` rate of 5.56/s |
| SDK's shortest coin-bearing tier | `substantial`, **2 000 ms** — **below the hard floor** | [1][2] |
| First tier where the fountain fully reads | `big`, **6 000 ms** = 2.6 arcs | [1] |

The SDK itself violates its own floor at `substantial`: coins emit for 2 000 ms over an
undimmed, banner-less board and no coin lands before the count ends. If you copy the tier map,
either drop coins below `big` or raise `substantial` past 2 333 ms.

---

## 8. Skip, dismiss, and the non-skippable window

### 8.1 Stake Engine — two-stage press

`PressToContinue.svelte` mounts a full-canvas hit target plus a keyboard hotkey. `[MEASURED]` [4]

| Property | Value |
|---|---|
| Pointer target | `CanvasSizeRectangle`, `backgroundColor 0xffffff`, **`backgroundAlpha 0.001`**, `eventMode "static"`, `cursor "pointer"` |
| Keyboard | **Space** |
| Prompt art | `pressToContinueText_<lang>.png`, 800 × 134 px, anchored bottom-centre |
| Press 1 (count running) | `finishCountUp()` → `interruptible.interrupt()` → counter snaps to final |
| Press 2 (count complete) | `oncomplete()` → banner exits |
| **Minimum non-skippable window** | **0 ms** — the handler is live from mount |
| Post-count auto-hold | `await waitForTimeout(300)` → **300 ms** before auto-`oncomplete()` |

The `alpha 0.001` rectangle is the idiom: fully click-catching, visually absent, and non-zero so
Pixi keeps it in the hit-test tree. `[MEASURED]` [4]

`createInterruptible` resolves every pending promise with `{ interrupted: true }` rather than
cancelling the tween, so the skip is cooperative — the count-up resolves immediately and
`resetCountUp()` (duration 0) snaps the display. Nothing is left mid-flight. `[MEASURED]` [5]

### 8.2 Measured dismissal in commercial games

| Game | Prompt | Behaviour | Confidence |
|---|---|---|---|
| Relax — Hazakura Ways | `KLICKEN, UM ZUM HAUPTSPIEL ZURÜCKZUKEHREN` ("click to return to the main game"), rendered inside the scroll | explicit, persistent | `[MEASURED]` [12] |
| Pragmatic — The Dog House | none visible on the banner | tap-anywhere assumed | `[OBSERVED]` [11] |
| Paperclip — Motor Ways | none visible | 2.05 s total, short enough not to need one | `[OBSERVED]` [10] |

### 8.3 Recommended non-skippable window

The SDK's 0 ms is defensible only because its count is the whole show. For a game with a
banner entrance, a skip landing mid-entrance leaves a half-scaled banner. `[ESTIMATE]`:

| Tier | Non-skippable | Reason |
|---|---|---|
| < `big` | 0 ms | no banner to protect |
| `big` and up | **≥ banner entrance duration + 100 ms** — 650 ms using the Motor Ways 550 ms entrance | lets the entrance resolve; anything less needs an interruptible entrance |
| `max` | **1 200 ms** | max win is the one moment worth forcing |

Regardless of tier, a skip must never lose money on screen: press 1 snaps the counter, press 2
dismisses. Never make press 1 dismiss.

---

## 9. Reels and UI during the celebration

| Behaviour | Stake Engine | Confidence |
|---|---|---|
| Board visibility | stays rendered, dimmed at 0.5 black for level 6+ | `[MEASURED]` [4] |
| Board position | banner is drawn at `boardLayout().x/y` — centred **on the board**, not the canvas | `[MEASURED]` [4] |
| Winning symbols | already returned to `postWinStatic` before `setWin` runs | `[MEASURED]` [6] |
| UI panel | **stays visible for every tier except `max`** — `if (winLevelData?.alias === 'max') broadcastAsync({ type: 'uiHide' })` | `[MEASURED]` [6] |
| UI restore | `winLevelSoundsStop()` → `broadcastAsync({ type: 'uiShow' })` after the count | `[MEASURED]` [6] |
| Spin button | not explicitly disabled; the `await` chain in the book-event handler blocks the next spin | `[MEASURED]` [6] |
| Music | `soundMusic` swaps to the per-tier bgm; on end restores `bgm_freespin` (if `SUPERSPIN` or `freegame`) else `bgm_main` | `[MEASURED]` [6] |
| Coin loop SFX | `soundLoop 'sfx_bigwin_coinloop'` for every `type === 'big'` tier; stopped in `winLevelSoundsStop()` | `[MEASURED]` [6] |

The UI hides for exactly **1 of 10 tiers** (`alias === 'max'`, = the 5 000× cap in `apps/lines`),
and `winLevel: 10` appears in **0 of 7 928** sampled `setWin` events. So UI-hide is a signal
reserved for a single outcome, not routine chrome management. `[MEASURED]` [6][8][19]

| Behaviour | Pragmatic — Dog House | Confidence |
|---|---|---|
| Board | dimmed to ≈0.75, still visible, symbols and multiplier badges legible through the dim | `[OBSERVED]` [11] |
| UI panel | visible throughout; `GEWINN` total keeps updating | `[MEASURED]` [11] |
| Free-spin counter | remains on screen | `[OBSERVED]` [11] |

| Behaviour | Nolimit City — True Grit Redemption 2 | Confidence |
|---|---|---|
| Board | **fully replaced** by a full-bleed art vignette — the reels are gone, not dimmed | `[MEASURED]` [13] |
| Bottom bar | stays: `GESAMTKOSTEN 239`, `EINSATZ 1.00`, `GESAMTGEWINN 308.75`, `GUTHABEN` | `[MEASURED]` [13] |
| Global multiplier badge | persists top-right (`29X`) | `[MEASURED]` [13] |
| Free-spins remaining | persists as a circled numeral | `[MEASURED]` [13] |

---

## 10. Line / way / cluster win reveal

### 10.1 The architectural split, straight from the source

| Mechanic | App | Reveal | Code | Confidence |
|---|---|---|---|---|
| Lines | `apps/lines` | **sequential** | `await sequence(bookEvent.wins, async (win) => await animateSymbols({ positions: win.positions }))` | `[MEASURED]` [6] |
| Ways | `apps/ways` | **sequential** | identical to `lines` | `[MEASURED]` [6] |
| Cluster | `apps/cluster` | **all-at-once** | `animateSymbols({ positions: _.flatten(bookEvent.wins.map(w => w.positions)) })` | `[MEASURED]` [6] |
| Scatter / tumble | `apps/scatter` | **all-at-once** | identical to `cluster` | `[MEASURED]` [6] |

The rule: **positional mechanics (lines, ways) reveal one connection at a time; set mechanics
(cluster, scatter) reveal every winning cell simultaneously.** Cluster wins have no natural
ordering, so sequencing them would be arbitrary.

### 10.2 Per-connection timing

| Property | Value | Confidence |
|---|---|---|
| Per-connection duration | length of the symbol's Spine `win` animation — `await waitForResolve(resolve => reelSymbol.oncomplete = resolve)` | `[MEASURED]` [6] |
| **Gap between connections** | **0 ms** — `sequence()` is a bare `for … await`, no interstitial delay | `[MEASURED]` [6] |
| Within one connection | `Promise.all` across that connection's cells — all its symbols fire together | `[MEASURED]` [6] |
| Post-animation state | symbol → `postWinStatic` (a distinct sprite from `static`) | `[MEASURED]` [6] |
| Cancellability | the whole chain sits under one `await` in the book-event handler; a `stopButtonClick` collapses the board spin, not the reveal | `[MEASURED]` [6] |

There is no gap constant to tune in the reference implementation. Studios that want breathing
room between connections must add it — `[ESTIMATE]` **75 ms** (usable band 60–90 ms; 75 ms is
4.5 frames at 60 Hz). Cost check: 75 ms × 20 connections = **1 500 ms** added to an already
unacceptable 14 000 ms sequential total (§10.3), so the gap and the per-connection compression
must be tuned together, never independently.

### 10.3 Total budget for a many-way win

Worst case in `apps/ways`: a 5-reel all-ways board can produce many simultaneous `wins` entries.
At a typical 700 ms symbol Spine loop and 0 ms gap:

| Connections | Sequential total | Verdict |
|---|---|---|
| 3 | 2 100 ms | fine |
| 8 | 5 600 ms | borderline |
| 20 | **14 000 ms** | unacceptable |

Mitigations, `[ESTIMATE]` (none measured):

| Strategy | Effect |
|---|---|
| Cap the sequence at N connections, then flash the remainder together | bounds the tail |
| Compress: `perConnectionMs = clamp(totalBudget / n, 120, 700)` | fixed total, degrades gracefully |
| Show all connections at once, then cycle highlights during the roll-up | decouples reveal from count |
| Turbo mode | `stateBetDerived.timeScale()` returns **2** when `stateBet.isTurbo` — halves everything | `[MEASURED]` [15] |

A hard total budget of **2 500 ms** for the reveal phase, with per-connection time computed to
fit, is the safest default. `[ESTIMATE]`

### 10.4 Rising pitch ladder

**Not present in the Stake Engine reference.** `winInfo` fires exactly one sound for the entire
reveal: `soundOnce 'sfx_winlevel_small'`, before the sequence starts. There is no per-connection
sound and therefore no pitch ladder. `[MEASURED]` [6]

The SDK *does* ship a discrete pitch ladder — but for scatter landings, not win connections:

```
SCATTER_LAND_SOUND_MAP = { 1: 'sfx_scatter_stop_1', … 5: 'sfx_scatter_stop_5' }
```

Five pre-rendered files, one per scatter index, rather than runtime detune. `[MEASURED]` [1]

For a win-reveal ladder, `[ESTIMATE]`, following the 5-step scatter precedent: semitone steps
(`ratio = 2^(1/12) ≈ 1.0595`) per connection, capped at 8 steps (+ 8 semitones = 1.587× base),
then hold. Detune the same sample rather than authoring 8 files.

### 10.5 Way-win readout, measured

| Game | Readout | Confidence |
|---|---|---|
| Paperclip — Motor Ways | winning cells outlined in a **green** box; floating label `0.20 x 4 = 0.80` (base × ways × result) | `[MEASURED]` [10] |
| Relax — Hazakura Ways | strip below the board: `72x ●●●●● = 28.80`, `1x ●●●●● = 2.80`, `10x ●●●●● = 5.20` | `[MEASURED]` [12] |
| Stake Engine cluster | per-cluster floating amount at the cluster's overlay cell | `[MEASURED]` [14] |

Both commercial games show the **arithmetic**, not just the result. That is a deliberate
trust-building choice and costs one text field.

### 10.6 Cluster win-amount label, exact timings

`apps/cluster/src/components/ClusterWinAmount.svelte`. All values divided by
`stateBetDerived.timeScale()` (2 in turbo). `[MEASURED]` [14]

| Phase | Value |
|---|---|
| Label rises by | `SYMBOL_SIZE` = **80 px** |
| Rise duration | **2 000 ms** |
| Multiplier text shown (`"<win> X <mult>"`) | first **1 000 ms**, only if `mult > 1` |
| At t = 1 000 ms | `soundOnce 'sfx_multiplier_combine_a'` |
| Squash in | scale 1.0 → **0.1** over **200 ms** |
| Squash out | scale 0.1 → **1.0** over **200 ms** |
| After squash | text swaps to `result` (win × mult) |
| Exit | `FadeContainer` fade-out at `show = false`, t = 2 000 ms |
| Font | `gold`, `SYMBOL_SIZE × 0.5` = **40 px**, anchor 0.5 |
| Position | `x = SYMBOL_SIZE × (reel + 0.5)`, `y = SYMBOL_SIZE × (row − 0.5) + riseOffset` |

The scale-to-0.1-and-back is the multiplier "combine" beat: the label collapses to a point and
re-expands showing the multiplied value. 400 ms total, centred at t = 1 000 ms of a 2 000 ms
label life — exactly halfway.

---

## 11. Tumble / cascade win accumulation

### 11.1 Event flow

| Event | Handler behaviour | Confidence |
|---|---|---|
| `reveal` | `tumbleWinAmountReset` → amount 0, `animate` false | `[MEASURED]` [6] |
| `winInfo` | all winning cells animate together + cluster amounts float | `[MEASURED]` [6] |
| `updateTumbleWin` | if `amount > 0`: `tumbleWinAmountShow`, then `tumbleWinAmountUpdate { amount, animate: false }` | `[MEASURED]` [6] |
| `tumbleBoard` | `tumbleBoardInit` → `tumbleBoardExplode` → `tumbleBoardRemoveExploded` → `await tumbleBoardSlideDown` → `tumbleBoardReset` → `tumbleBoardHide` | `[MEASURED]` [6] |
| `setWin` | `tumbleWinAmountHide` — the running total is replaced by the big-win presentation | `[MEASURED]` [6] |

### 11.2 The running-total display

`TumbleWinAmount.svelte` + `TumbleWinAmountText.svelte`. `[MEASURED]` [14]

| Property | Value |
|---|---|
| Container | Spine skeleton, key `tumble_win`, two animation states |
| State `idle` | `animate: false` — the number tweens to the new total directly |
| State `explosion` | `animate: true` — plays a Spine burst; the number changes on the skeleton's `update_text` **event keyframe**, not on animation start |
| Update guard | `if (amount !== emitterEvent.amount)` — identical totals are a no-op, so a zero-win tumble does not re-trigger |
| Tween | `new Tween(0)`, `amount.set(props.amount)` with **no options argument** → Svelte 5 defaults: `duration = 400` ms, `easing = linear`, `delay = 0` [16] |
| Font | `gold`, `SYMBOL_SIZE × 0.65` = **52 px** in `cluster` |
| Position (landscape) | `x = boardWidth × 0.5`, `y = −SYMBOL_SIZE × 0.8 × 0.58` = **−37.1 px** above the board |
| Position (portrait) | `x = boardWidth × (basegame ? 0.5 : 0.37)`, `y = −SYMBOL_SIZE × 0.8 × 0.68` = **−43.5 px** |
| Portrait scale | **1.28** |
| Show / hide | `FadeContainer` |

Two facts worth copying:

1. **The total re-counts, it does not jump.** Each tumble tweens from the previous total to the
   new one over **400 ms** — Svelte 5 `Tween`'s documented default duration, confirmed in
   `packages/svelte/src/motion/tweened.js` (`duration = 400`, `easing = linear`), since
   `amount.set()` is called with no options. A 6-tumble chain therefore produces six visible
   400 ms mini roll-ups = **2 400 ms** of counting on top of the tumble animations themselves.
   `[MEASURED]` [14][16]
2. **The number changes on a Spine event keyframe (`update_text`), not at animation start.** The
   artist owns the exact frame at which the digits flip inside the burst. `[MEASURED]` [14]
   Placing it at the burst's visual peak is the usual choice but is **not** verifiable from the
   `.svelte` source — the keyframe time lives in the binary `.skel`. `[ESTIMATE]`

### 11.3 Final payout flourish

The tumble total does **not** morph into the big-win banner. `setWin` explicitly hides it
(`tumbleWinAmountHide`) and `Win.svelte` mounts a fresh count-up from **0** to the final amount.
The player therefore sees the total counted twice: once accumulating across tumbles, once
ceremonially in the banner. `[MEASURED]` [6][4]

---

## 12. Complete comparison table

| Studio | Game | Tier name | Threshold (x-bet) | Roll-up ms | Screenshake | Skippable after |
|---|---|---|---|---|---|---|
| Stake Engine | reference SDK | `zero` | 0 | 0 | no | 0 ms |
| Stake Engine | reference SDK | `standard` | > 0 | 600 | no | 0 ms |
| Stake Engine | reference SDK | `small` | ≥ 1 | 1 000 | no | 0 ms |
| Stake Engine | reference SDK | `nice` | ≥ 2 | 1 500 | no | 0 ms |
| Stake Engine | reference SDK | `substantial` | ≥ 5 | 2 000 | no | 0 ms |
| Stake Engine | reference SDK | **BIG WIN** | ≥ 15 | **6 000** | no | 0 ms |
| Stake Engine | reference SDK | **SUPER WIN** | ≥ 30 | **18 000** | no | 0 ms |
| Stake Engine | reference SDK | **MEGA WIN** | ≥ 50 | **20 000** | no | 0 ms |
| Stake Engine | reference SDK | **EPIC WIN!** | ≥ 100 | **26 000** | no | 0 ms |
| Stake Engine | reference SDK | **MAX WIN** | = max win | **32 000** | no | 0 ms |
| Pragmatic Play | The Dog House | **NICE!** | ≥ ~1 (obs. 1.05) | **12 000** | not measured | not measured |
| Pragmatic Play | The Dog House | **SUPERB!** | 25 – 52.5 (obs. 52.5) | **30 000** | not measured | not measured |
| Paperclip Gaming | Motor Ways | **BIG WIN** | ≤ 26.2 (obs. 26.2, 27.5) | **750** | **no** (≤ 0.089 px) | not measured |
| Relax Gaming | Hazakura Ways | *(none — scroll)* | obs. 14.8 | **0** (no count) | not measured | on click, prompt shown |
| Nolimit City | True Grit Redemption 2 | *(none — art ladder)* | n/a | not isolated | not measured | not measured |

Confidence: Stake Engine rows `[MEASURED]` for durations [1] and `[DERIVED]` for thresholds [8].
Pragmatic durations `[DERIVED]` [11]. Motor Ways `[MEASURED]` [10]. Relax `[MEASURED]` [12].

---

## 13. Two complete reference timelines

### 13.1 Paperclip — Motor Ways, `BIG WIN`, 26.20× — total 2 050 ms `[MEASURED]` [10]

```
 t=0      33.665  ├─ count-up starts, 34.9 x-bet/s, linear, 60 Hz
 t=25     33.690  │  ├─ dim fade-in begins (ease-out)
 t=250    33.915  │  └─ dim at floor, alpha 0.40
 t=383    34.048  │  ┌─ banner letters fly in (S-curve, 550 ms)
 t=750    34.415  ├─ count-up lands on 26.20 (clamped final tick +1.19)
 t=933    34.598  │  ├─ banner impact + 34 ms flash + shockwave sweep (NO shake)
 t=967    34.632  │  └─ idle loop begins
 t=1800   35.465  │  ┌─ banner exit (83 ms)
 t=1883   35.548  │  └─ dim fade-out begins (ease-in, 167 ms)
 t=2050   35.715  └─ board fully restored
```

Ordering to note: the count **finishes 183 ms before the banner lands**. Number first, word
second.

### 13.2 Pragmatic — The Dog House, `SUPERB!`, 52.5× — total ≈ 31 010 ms

t = 0 is the **count-up start**, derived rather than directly observed. Derivation, so it is
auditable: the counter reads $23.15 at 140.00 s and the rate is a hard-measured 3.500 $/s over
23 consecutive 1.000 s samples, so value 0 sits at 140.00 − 23.15 ÷ 3.50 = **133.386 s**, and
value $105.00 at 133.386 + 105.00 ÷ 3.50 = **163.386 s**. Count-up duration falls out as
**30.000 s** — which is what makes the Model A "fixed 30 s tier" claim in §2.3 stand up.
`[DERIVED]` [11]

```
 t=0        133.386 ├─ count-up starts at $0, 3.500 $/s = 1.750 x-bet/s (bet $2.00), linear
 t=+594     133.98  │  ├─ dim fade-in begins
 t=+1 014   134.40  │  └─ dim at floor, alpha ≈0.75  (417 ms fade)
 t≈+1 020   134.40  │  ┌─ coin rain running, ~30+ coins on screen, front and back layers
 t=+6 614   140.00  │  counter $23.15   (11.58× bet)
 t=+16 614  150.00  │  counter $58.15   (29.08×)
 t=+26 614  160.00  │  counter $93.20   (46.60×)
 t=+29 614  163.00  │  counter $103.70  (51.85×) — last full-cadence sample
 t=30 000   163.386 ├─ counter reaches $105.00 and stops
 t≈31 010   164.4   └─ banner gone, reels visible
```

**Known softness in this timeline:** the derived count start lands **594 ms before** the measured
dim start. Motor Ways has the same ordering (count 25 ms before dim, §13.1) but a 24× shorter
lead. Either Dog House genuinely starts its counter well ahead of the dim, or the 1.000 s sample
grid carries up to ±500 ms of phase error against the dim timestamps. The **rate (3.500 $/s)**
and the **duration (30.000 s)** are solid; the **594 ms offset is not**. `[DERIVED]` [11]

The two studios differ by **15.1×** in total presentation length (Motor Ways 26.2× in 2 050 ms
vs Dog House 52.5× in 31 010 ms) for a 2× multiplier difference. A positioning decision, not a
correctness one: Motor Ways optimises spins-per-minute, Dog House optimises ceremony.

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "winTier": {
    "aliases": ["zero","standard","small","nice","substantial","big","superwin","mega","epic","max"],
    "bannerTextByAlias": {
      "zero": null, "standard": null, "small": null, "nice": null, "substantial": null,
      "big": "BIG WIN", "superwin": "SUPER WIN", "mega": "MEGA WIN",
      "epic": "EPIC WIN!", "max": "MAX WIN"
    },
    "typeByAlias": {
      "zero": "small", "standard": "small", "small": "small",
      "nice": "medium", "substantial": "medium",
      "big": "big", "superwin": "big", "mega": "big", "epic": "big", "max": "big"
    },
    "thresholdsX": {
      "zero": 0, "standard": 0.01, "small": 1, "nice": 2, "substantial": 5,
      "big": 15, "superwin": 30, "mega": 50, "epic": 100, "max": null
    },
    "maxAliasUsesGameMaxWin": true,
    "gameMaxWinX": 5000,
    "gameMaxWinXSource": "apps/lines/src/game/config.ts max_win (base and bonus modes)",
    "referenceGameShape": { "reels": 5, "rows": 3, "paylines": 20, "rtp": 0.97 },
    "epicAsFractionOfMaxWin": 0.02,
    "bannerVisibleFromAlias": "big",
    "dimVisibleFromAlias": "big",
    "visibleCelebrationStartsAtX": 15,
    "thresholdXPerApp": {
      "lines":   { "small": 1.00, "nice": 2.00, "substantial": 5.00, "big": 15.00, "superwin": 30.00, "mega": 50.00, "epic": 100.00 },
      "ways":    { "small": 1.00, "nice": 2.00, "substantial": 5.00, "big": 15.00, "superwin": 30.00, "mega": 59.40, "epic": 100.00 },
      "cluster": { "small": 1.20, "nice": 3.00, "substantial": 5.00, "big": 18.00, "superwin": 31.50, "mega": 54.00, "epic": 102.00 },
      "price":   { "small": 1.00, "nice": 2.00, "substantial": 5.00, "big": 16.00, "superwin": 30.00, "mega": 50.00, "epic": 104.00 }
    },
    "thresholdSampleCountByAlias": {
      "standard": 4939, "small": 1015, "nice": 1188, "substantial": 540,
      "big": 94, "superwin": 54, "mega": 38, "epic": 60, "max": 0
    },
    "thresholdSampleTotal": 7928
  },

  "commercialObserved": {
    "pragmaticDogHouse": {
      "betCurrency": 2.00,
      "tierWordsSeen": ["NICE!", "SUPERB!"],
      "niceObservedXMin": 1.05, "niceObservedXMax": 25.0,
      "superbObservedX": 52.5,
      "niceToSuperbBoundaryXRange": [25.0, 52.5],
      "niceToSuperbBoundaryXGuess": 50,
      "niceToSuperbBoundaryConfidence": "ESTIMATE",
      "niceRateCurrencyPerSec": 4.1667, "niceDurationMs": 12000,
      "superbRateCurrencyPerSec": 3.5000, "superbDurationMs": 30000,
      "superbXBetPerSec": 1.75,
      "superbTotalPresentationMs": 31010,
      "superbCountStartSec": 133.386, "superbCountEndSec": 163.386,
      "countBeforeDimMs": 594, "countBeforeDimConfidence": "DERIVED-SOFT"
    },
    "paperclipMotorWays": {
      "betCurrency": 1.00,
      "bigWinObservedX": [26.2, 27.5],
      "rateXPerSec": 34.9,
      "perFrameDeltaXBet": 0.5809,
      "perFrameDeltaMin": 0.55, "perFrameDeltaMax": 0.60,
      "perFrameDeltaMaxDeviationPct": 5.3,
      "countMs": 750,
      "totalPresentationMs": 2050,
      "countToTotalPct": 36.6,
      "wordArrivesAfterNumberMs": 183
    },
    "relaxHazakura": {
      "observedX": 14.8, "betCurrency": 3.00,
      "countMs": 0, "crossFadeMs": 130, "crossFadeFrames": 5, "sourceFps": 57
    },
    "sameBandDurationSpreadMs": { "motorWays": 750, "sdkBig": 6000, "dogHouseNice": 12000, "spreadRatio": 16 }
  },

  "rollUp": {
    "model": "fixedDurationPerTier",
    "easing": "linear",
    "easingConfirmedBy": [
      "motorways-12-native-frames-11-deltas",
      "doghouse-nice-12-one-second-samples-11-steps",
      "doghouse-superb-24-one-second-samples-23-steps",
      "svelte-tween-source-default-easing-linear"
    ],
    "svelteTweenDefaults": { "delayMs": 0, "durationMs": 400, "easing": "linear" },
    "tickHz": 60,
    "tickDriver": "requestAnimationFrame",
    "quantiseToNiceSteps": false,
    "decimalPlaces": 2,
    "terminalPartialStepIsSamplingArtefactNotEasing": true,
    "terminalPartialStepMs": { "doghouseNice": 408, "doghouseSuperb": 371, "motorWays": 34 },
    "durationMsByAlias": {
      "zero": 0, "standard": 600, "small": 1000, "nice": 1500, "substantial": 2000,
      "big": 6000, "superwin": 18000, "mega": 20000, "epic": 26000, "max": 32000
    },
    "stepUpMsFromBig": [12000, 2000, 6000, 6000],
    "bigToSuperwinStepRatio": 3.0,
    "postCountHoldMs": 300,
    "counterFadeInMs": 200,
    "counterFadeInStartsWithCount": true,
    "counterTranslucentUntilXBet": 2.90,
    "counterFullOpacityAtXBet": 6.95,
    "alternativeModelBFixedRateXPerSecond": 34.9,
    "alternativeModelBSourceGame": "Paperclip Motor Ways",
    "modelBDurationAt100xMs": 2865,
    "modelBDurationAt5000xMs": 143267,
    "modelCNoCountCrossFadeMs": 130,
    "pragmaticFixedDurationsMs": { "nice": 12000, "superb": 30000 },
    "hybridFormula": "clamp(final_x / 34.9 * 1000, minTierMs, maxTierMs)",
    "hybridConfidence": "ESTIMATE",
    "hybridBoundsMsByAlias": {
      "big":      { "minTierMs": 750,   "maxTierMs": 6000,  "ceilingBindsAboveX": 209 },
      "superwin": { "minTierMs": 860,   "maxTierMs": 18000, "ceilingBindsAboveX": 628 },
      "mega":     { "minTierMs": 1433,  "maxTierMs": 20000, "ceilingBindsAboveX": 698 },
      "epic":     { "minTierMs": 2865,  "maxTierMs": 26000, "ceilingBindsAboveX": 907 },
      "max":      { "minTierMs": 32000, "maxTierMs": 32000, "ceilingBindsAboveX": 1117 }
    },
    "turboTimeScale": 2
  },

  "stepUp": {
    "observedInCorpus": false,
    "requiresOneSetWinEventPerTierCrossed": true,
    "oldBannerExitMs": 120,
    "oldBannerExitEasing": "ease-in",
    "oldBannerExitScaleTo": 1.35,
    "gapMs": 40,
    "gapFramesAt60Hz": 2.4,
    "newBannerEntranceMs": 550,
    "totalSwapOverheadMs": 160,
    "totalSwapOverheadExcludesNewEntrance": true,
    "counterFreezeMs": 0,
    "anchorToCounterCrossingThreshold": true,
    "shakeOnUpgrade": true,
    "allStepUpTimingsAreEstimates": true
  },

  "banner": {
    "entranceMs": 550,
    "entranceProfile": "trapezoidalVelocity",
    "entrancePhaseFractions": { "accel": 0.318, "plateau": 0.409, "decel": 0.273 },
    "entranceAccelMs": 175,
    "entrancePlateauMs": 225,
    "entranceDecelMs": 150,
    "entrancePhaseMsConfidence": "DERIVED - fractions are solid, absolute ms assume the 22-sample trace spans the full 550 ms",
    "entranceTraceSamples": 22,
    "entranceTraceSampleIntervalMs": 25.0,
    "entrancePlateauConstancyPct": 4.1,
    "entranceTrapezoidVmaxDivisorSec": 0.3875,
    "entranceTrapezoidVmaxFormula": "distance / 0.3875",
    "entranceBezierApprox": [0.45, 0.05, 0.35, 1.0],
    "entranceBezierIsEyeballFitNotLeastSquares": true,
    "impactFlashMs": 34,
    "impactFlashFrames": 2,
    "idleHoldMs": 833,
    "idleLoops": true,
    "idleLumaDecayPerSec": -10.4,
    "idleLumaDecayPctOverLoop": -7.1,
    "exitMs": 83,
    "entranceToExitRatio": 6.63,
    "totalPresentationMsMotorWays": 2050,
    "countToTotalPct": 36.6,
    "dimInToDimOutRatio": 1.35,
    "wordArrivesAfterNumberMs": 183,
    "spineTrackIndex": 0,
    "spineStates": ["intro", "idle", "outro"],
    "spineAnimationNames": {
      "big":      ["big_win_intro", "big_win_idle", "big_win_exit"],
      "superwin": ["super_win_intro", "super_win_idle", "super_win_exit"],
      "mega":     ["mega_win_intro", "mega_win_idle", "mega_win_exit"],
      "epic":     ["epic_win_intro", "epic_win_idle", "epic_win_exit"],
      "max":      ["max_win_intro", "max_win_idle", "max_win_exit"]
    },
    "counterParentedToSpineSlot": "slot_win_count",
    "anchoredToBoardNotCanvas": true,
    "counterFontFamily": "gold",
    "counterFontSizeBigWinSymbolMultiple": 3.6,
    "counterFontSizeSmallWinSymbolMultiple": 1.0,
    "counterMaxWidthPx": 2130,
    "counterAnchor": 0.5,
    "counterLetterSpacing": 0
  },

  "dim": {
    "color": "0x000000",
    "alphaSdkDefault": 0.5,
    "alphaMotorways": 0.40,
    "alphaMotorwaysRaw": 0.3995,
    "alphaDogHouse": 0.75,
    "alphaHazakura": 0.57,
    "fadeInMs": 225,
    "fadeInEasing": "ease-out",
    "fadeInFirstToLastDeltaRatio": 4.5,
    "fadeInAlphaOvershootPeak": 0.4066,
    "fadeInAlphaOvershootPct": 1.8,
    "fadeInOvershootHoldMs": 16.67,
    "fadeOutMs": 167,
    "fadeOutEasing": "ease-in",
    "fadeOutDeltaCount": 10,
    "fadeOutDeltaIntervalMs": 16.7,
    "fadeOutLastToFirstDeltaRatio": 5.9,
    "fadeOutDeltaSumLuma": 14.66,
    "measuredDimSwingLuma": 14.67,
    "motorwaysYBase": 52.72,
    "motorwaysYDim": 38.05,
    "motorwaysYOvershoot": 37.79,
    "fadeInMsDogHouse": 417,
    "fadeInMsHazakura": 850,
    "fadeInMsHazakuraConfidence": "OBSERVED",
    "appliesFromAlias": "big"
  },

  "screenshake": {
    "measuredInCorpus": false,
    "motorwaysMaxEdgeDisplacementPx": 0.089,
    "designCanvas": { "width": 1422, "height": 800 },
    "anchorToBannerImpact": true,
    "shakeTarget": "boardContainer",
    "neverShake": ["uiPanel", "winCounter"],
    "byAlias": {
      "substantial": { "amplitudePx": 0,  "durationMs": 0,   "freqHz": 0,  "decayTauMs": 0,   "axes": [] },
      "big":         { "amplitudePx": 4,  "durationMs": 160, "freqHz": 18, "decayTauMs": 55,  "axes": ["y"] },
      "superwin":    { "amplitudePx": 7,  "durationMs": 220, "freqHz": 16, "decayTauMs": 75,  "axes": ["x","y"] },
      "mega":        { "amplitudePx": 10, "durationMs": 280, "freqHz": 14, "decayTauMs": 95,  "axes": ["x","y"] },
      "epic":        { "amplitudePx": 14, "durationMs": 340, "freqHz": 12, "decayTauMs": 115, "axes": ["x","y"], "rollDeg": 0.4 },
      "max":         { "amplitudePx": 20, "durationMs": 420, "freqHz": 10, "decayTauMs": 145, "axes": ["x","y"], "rollDeg": 0.8 }
    }
  },

  "particles": {
    "base": {
      "alphaStart": 1.0, "alphaEnd": 1.0,
      "scaleStart": 0.3, "scaleEnd": 0.4, "minimumScaleMultiplier": 1,
      "speedStart": 700, "speedEnd": 800, "minimumSpeedMultiplier": 1,
      "accelerationX": 0, "accelerationY": 600,
      "maxSpeed": 0,
      "startRotationMin": 255, "startRotationMax": 285,
      "rotationSpeedMin": -90, "rotationSpeedMax": 90,
      "lifetimeSec": 6.0,
      "blendMode": "normal",
      "frequencySec": 0.4,
      "emitterLifetime": -1,
      "maxParticles": 100,
      "spawnType": "rect",
      "spawnRect": { "x": -100, "y": 0, "w": 200, "h": 0 },
      "addAtBack": false,
      "baseRatePerSec": 2.5,
      "apexSec": 1.17, "apexHeightPx": 408, "returnToOriginSec": 2.33,
      "fallBeyondOriginSec": 3.67
    },
    "frequencyIsSecondsBetweenSpawns": true,
    "maxParticlesIsAliveAtOnce": true,
    "maxParticlesBindingLifetimeSecByAlias": {
      "substantial": 20.0, "big": 18.0, "superwin": 15.0,
      "mega": 12.0, "epic": 11.0, "max": 10.0
    },
    "maxParticlesHeadroomAtMaxTier": 1.67,
    "continuousByAlias": {
      "substantial": { "speedMin": 300,  "speedMax": 400,  "frequencySec": 0.20,  "ratePerSec": 5.00, "spawnW": 300, "emissionWindowMs": 2000,  "peakConcurrent": 10 },
      "big":         { "speedMin": 650,  "speedMax": 700,  "frequencySec": 0.18,  "ratePerSec": 5.56, "spawnW": 300, "emissionWindowMs": 6000,  "peakConcurrent": 33 },
      "superwin":    { "speedMin": 750,  "speedMax": 800,  "frequencySec": 0.15,  "ratePerSec": 6.67, "spawnW": 400, "emissionWindowMs": 18000, "peakConcurrent": 40 },
      "mega":        { "speedMin": 850,  "speedMax": 900,  "frequencySec": 0.12,  "ratePerSec": 8.33, "spawnW": 400, "emissionWindowMs": 20000, "peakConcurrent": 50 },
      "epic":        { "speedMin": 950,  "speedMax": 1050, "frequencySec": 0.11,  "ratePerSec": 9.09, "spawnW": 500, "emissionWindowMs": 26000, "peakConcurrent": 55 },
      "max":         { "speedMin": 1100, "speedMax": 1200, "frequencySec": 0.10,  "ratePerSec": 10.0, "spawnW": 500, "emissionWindowMs": 32000, "peakConcurrent": 60 }
    },
    "peakConcurrentFormula": "ratePerSec * min(lifetimeSec, emissionWindowMs/1000), capped at maxParticles",
    "emissionWindowEqualsPresentDuration": true,
    "burstByAlias": {
      "emitterLifetimeSec": 1.0,
      "scaleFlat": 0.35,
      "substantial": { "speedMin": 450,  "speedMax": 550,  "frequencySec": 0.0625, "coinsPerBurst": 16, "spawnW": 300 },
      "big":         { "speedMin": 700,  "speedMax": 750,  "frequencySec": 0.0450, "coinsPerBurst": 22, "spawnW": 300 },
      "superwin":    { "speedMin": 800,  "speedMax": 850,  "frequencySec": 0.0375, "coinsPerBurst": 27, "spawnW": 300 },
      "mega":        { "speedMin": 900,  "speedMax": 950,  "frequencySec": 0.0300, "coinsPerBurst": 33, "spawnW": 400 },
      "epic":        { "speedMin": 1000, "speedMax": 1100, "frequencySec": 0.0275, "coinsPerBurst": 36, "spawnW": 400 },
      "max":         { "speedMin": 1150, "speedMax": 1250, "frequencySec": 0.0200, "coinsPerBurst": 50, "spawnW": 450 }
    },
    "burstSpeedDeltaVsContinuousPxPerSec": {
      "substantial": 150, "big": 50, "superwin": 50, "mega": 50, "epic": 50, "max": 50
    },
    "burstSpawnWidthDeltaPx": {
      "substantial": 0, "big": 0, "superwin": -100, "mega": 0, "epic": -100, "max": -50
    },
    "coinsOverPresentDurationUncapped": {
      "substantial": 10, "big": 33, "superwin": 120, "mega": 167, "epic": 236, "max": 320
    },
    "stopEmittingWhenCountUpCompletes": true,
    "hardFloorMsForOneCoinArc": 2333,
    "minCelebrationMsForCoinRainToRead": 3000,
    "minCelebrationMsConfidence": "ESTIMATE",
    "sdkTiersBelowArcFloor": ["substantial"],
    "firstTierWhereFountainFullyReads": "big"
  },

  "skip": {
    "hitTargetFullCanvas": true,
    "hitTargetAlpha": 0.001,
    "hitTargetColor": "0xffffff",
    "eventMode": "static",
    "hotkey": "Space",
    "promptSpritePx": { "width": 800, "height": 134 },
    "promptAnchor": { "x": 0.5, "y": 1.0 },
    "pressOneAction": "finishCountUp",
    "pressTwoAction": "dismiss",
    "sdkMinNonSkippableMs": 0,
    "recommendedMinNonSkippableMs": { "belowBig": 0, "bigAndUp": 650, "max": 1200 },
    "interruptResolvesPendingPromises": true,
    "snapDurationMs": 0
  },

  "reelsAndUiDuringCelebration": {
    "boardStaysRendered": true,
    "bannerAnchoredToBoardOrigin": true,
    "uiHiddenOnlyForAlias": "max",
    "spinBlockedByAwaitChain": true,
    "musicSwapsToTierBgm": true,
    "musicRestoreBaseGame": "bgm_main",
    "musicRestoreFreeGame": "bgm_freespin",
    "coinLoopSfx": "sfx_bigwin_coinloop",
    "coinLoopFromType": "big"
  },

  "winReveal": {
    "linesMode": "sequential",
    "waysMode": "sequential",
    "clusterMode": "simultaneous",
    "tumbleMode": "simultaneous",
    "perConnectionMs": 700,
    "gapBetweenConnectionsMsSdk": 0,
    "gapBetweenConnectionsMsRecommended": 75,
    "gapBetweenConnectionsMsBand": [60, 90],
    "gapCostAt20ConnectionsMs": 1500,
    "sequentialTotalMsExamples": { "3": 2100, "8": 5600, "20": 14000 },
    "totalRevealBudgetMs": 2500,
    "perConnectionClampMs": { "min": 120, "max": 700 },
    "compressionFormula": "clamp(totalRevealBudgetMs / connectionCount, 120, 700)",
    "cancellable": true,
    "postWinSymbolState": "postWinStatic",
    "revealSfxSdk": "sfx_winlevel_small",
    "revealSfxCountSdk": 1,
    "pitchLadderPresentInSdk": false,
    "pitchLadderSemitoneStep": 1,
    "pitchLadderRatioPerStep": 1.0595,
    "pitchLadderMaxSteps": 8,
    "pitchLadderMaxRatio": 1.587,
    "scatterLandPitchLadderFiles": 5,
    "showArithmeticNotJustResult": true
  },

  "clusterWinLabel": {
    "riseDistanceSymbolMultiple": 1.0,
    "riseDistancePxAtSymbol80": 80,
    "riseDurationMs": 2000,
    "squashCentreMs": 1000,
    "squashTotalMs": 400,
    "multiplierTextHoldMs": 1000,
    "squashInMs": 200,
    "squashOutMs": 200,
    "squashScale": 0.1,
    "squashSfx": "sfx_multiplier_combine_a",
    "fontFamily": "gold",
    "fontSizeSymbolMultiple": 0.5,
    "anchor": 0.5,
    "allTimingsDividedByTimeScale": true
  },

  "tumbleAccumulator": {
    "resetOn": "reveal",
    "showOn": "updateTumbleWin",
    "hideOn": "setWin",
    "updateTweenMs": 400,
    "updateTweenMsSource": "svelte Tween default, no options passed",
    "updateTweenEasing": "linear",
    "sixTumbleChainCountingMs": 2400,
    "skipUpdateIfAmountUnchanged": true,
    "numberChangesOnSpineEventKeyframe": "update_text",
    "idleAnimationName": "idle",
    "burstAnimationName": "explosion",
    "fontFamily": "gold",
    "fontSizeSymbolMultiple": 0.65,
    "landscapeOffsetYSymbolMultiple": -0.464,
    "portraitOffsetYSymbolMultiple": -0.544,
    "portraitScale": 1.28,
    "portraitXFractionBaseGame": 0.5,
    "portraitXFractionFreeGame": 0.37,
    "finalFlourishCountsFromZeroAgain": true
  },

  "amountConversion": {
    "bookAmountMultiplier": 100,
    "apiAmountMultiplier": 1000000,
    "smallestFiatUnit": 0.01,
    "betAmountMultiplierFormula": "bookEventAmount / bookAmountMultiplier"
  },

  "measurementNotes": {
    "corpusColorRange": "tv",
    "corpusColorSpace": "bt709",
    "tvRangeLumaFloor": 16,
    "tvRangeLumaCeiling": 235,
    "dimAlphaFormula": "1 - (Y_dim - 16) / (Y_base - 16)",
    "dimAlphaWrongFormulaResult": 0.28,
    "corpusIsVfrNeverCountFrames": true,
    "motorwaysAvgFps": 57.37,
    "motorwaysMeanFrameIntervalMs": 17.43,
    "motorwaysCounterFrameIntervalMs": 16.67,
    "motorwaysCounterFrameSamples": 12,
    "doghouseSampleIntervalMs": 1000,
    "doghouseNiceSamples": 12,
    "doghouseSuperbSamples": 24,
    "edgeTrackPatchPx": { "w": 200, "h": 64 },
    "edgeTrackFrames": 31,
    "edgeTrackWindowSec": [34.40, 34.90],
    "edgeTrackBaselineRow": 45.436,
    "edgeTrackMaxRow": 45.525,
    "corpusResolution": "2114x1178",
    "sdkVerifiedAgainstUpstreamOn": "2026-08-08",
    "sdkUpstreamRef": "StakeEngine/web-sdk@main"
  }
}
```

---

## GAPS

- **Tier names above `SUPERB!` for Pragmatic Play.** The Dog House recording tops out at 52.5×.
  Whether Pragmatic continues to `MEGA WIN` / `EPIC WIN` / `MAX WIN` or uses different words is
  unknown. A web search on 2026-08-08 for a published Pragmatic tier ladder returned **no
  authoritative source** — do not guess it, and do not copy the Stake Engine words onto a
  Pragmatic-style game as if they were Pragmatic's. Settled by: a Pragmatic recording containing
  a ≥ 100× win, or a game-rules screen listing the ladder.
- **The 594 ms count-before-dim offset on Dog House (§13.2).** Derived, not observed, and 24×
  larger than the equivalent Motor Ways offset. Settled by: native-frame extraction of
  `the dog house.mov` across 133.0–134.5 s, locating the first frame where the counter is
  non-zero.
- **Sample rate of the Motor Ways banner-entrance luma trace (§4.1).** 22 Δ over a 550 ms window
  implies 25.0 ms per sample, which is neither the 16.67 ms counter interval nor the 17.43 ms
  stream mean. The phase *fractions* (31.8 / 40.9 / 27.3 %) are safe; the 175/225/150 ms split
  is only as good as that assumption. Settled by: re-running the trace with the extraction
  command recorded alongside its `-vf fps` argument.
- **Pragmatic sunburst rotation period and tier-word wobble period/amplitude (§4.3).** The
  1.000 s sample grid cannot resolve either. Settled by: native-frame extraction over any 2 s of
  the `SUPERB!` idle.
- **The exact `NICE!` → `SUPERB!` boundary.** Bounded to (25×, 52.5×]. 50× is the plausible
  guess but is `[ESTIMATE]`. Settled by: any Dog House win landing in 25×–52.5×.
- **Nolimit City's tier structure.** Confirmed to be an art-vignette ladder rather than a word
  ladder, but the escalation thresholds and the number of distinct vignettes are not
  established. The True Grit measurement window caught vignette swaps but not a clean
  single-win roll-up. Settled by: locating an isolated large win in `tombstone rip part 2.mov`
  or `punk rocker no limit.mp4` and tracking the vignette asset against the win multiplier.
- **Any measured step-up.** No mid-count banner upgrade occurs anywhere in this corpus. All §3
  step-up timings are `[ESTIMATE]`. Settled by: a recording where the tier word visibly changes
  while the counter is still moving — most likely in a Play'n GO or Big Time Gaming title, which
  are absent from the corpus.
- **Any measured screenshake.** Motor Ways is confirmed shake-free to 0.089 px; the other three
  studios were not tested with the sub-pixel method. All §6.1 amplitudes are `[ESTIMATE]`.
  Settled by: running the edge-tracking script on Dog House at 134.4 s and on a Nolimit City
  impact frame.
- **Skip behaviour in commercial games.** Only Relax shows an explicit prompt. Nobody tapped to
  skip in any recording, so the actual minimum non-skippable window is unmeasured everywhere
  outside the SDK. Settled by: a recording where the player skips a celebration.
- ~~**Svelte `Tween` default easing.**~~ **CLOSED 2026-08-08.** Read from
  `sveltejs/svelte@main packages/svelte/src/motion/tweened.js`: `delay = 0, duration = 400,
  easing = linear`, where `linear` is `t => t`. The SDK count-up is linear from source. The
  public docs page still does not print the defaults — go to the source file, not the docs. [16]
- **Per-connection Spine animation lengths.** `apps/lines` awaits the symbol's `win` animation
  but the `.skel`/`.json` durations are binary assets that were not opened. The 700 ms used in
  §10.3 is `[ESTIMATE]`. Settled by: parsing the Spine JSON in `apps/lines/static`.
- **Pragmatic dim fade-out and banner exit.** Only the fade-in (417 ms) was isolated; the exit
  fell outside the measured window. Settled by: tracing 163–166 s of `the dog house.mov`.
- **Rising pitch ladder for sequential reveals.** Absent from the SDK, and no corpus audio was
  analysed for this document. The scatter-landing ladder (5 discrete files) is the only measured
  precedent. Settled by: onset-detecting the audio track across a multi-line win in
  `the dog house.mov` and measuring the fundamental per connection.
- **Mobile-portrait timings.** The SDK carries separate portrait positions and a 1.28 scale for
  the tumble counter, implying portrait-specific layout, but no portrait recordings exist. All
  measured timings are landscape/desktop.
- **`max` tier in practice.** `winLevel: 10` appears in zero of the 7 928 sampled `setWin`
  events. Its 32 000 ms duration and `MAX WIN` banner are read from source, never observed.

---

## Sources

1. StakeEngine/web-sdk — `apps/{lines,ways,cluster,scatter,price,number-picker}/src/game/winLevelMap.ts` — https://github.com/StakeEngine/web-sdk
2. StakeEngine/web-sdk — `packages/constants-shared/particleCoin.ts` — https://github.com/StakeEngine/web-sdk
3. StakeEngine/web-sdk — `packages/constants-shared/particleConfig/fountain.ts` — https://github.com/StakeEngine/web-sdk
4. StakeEngine/web-sdk — `apps/lines/src/components/{Win,WinAnimation,WinCoins,PressToContinue}.svelte` — https://github.com/StakeEngine/web-sdk
5. StakeEngine/web-sdk — `packages/components-pixi/src/components/{WinCountUpProvider,FadeContainer}.svelte`, `packages/utils-shared/interruptible.ts` — https://github.com/StakeEngine/web-sdk
6. StakeEngine/web-sdk — `apps/{lines,ways,cluster,scatter}/src/game/bookEventHandlerMap.ts`, `apps/lines/src/components/Board.svelte` — https://github.com/StakeEngine/web-sdk
7. StakeEngine/web-sdk — `packages/utils-shared/{winLevel,amount}.ts`, `packages/constants-shared/bet.ts` — https://github.com/StakeEngine/web-sdk
8. StakeEngine/web-sdk — `apps/*/src/stories/data/{base,bonus,superspin}_events.ts`, 7 928 `setWin` events extracted and bucketed — https://github.com/StakeEngine/web-sdk
9. Stake Engine Math SDK, Game Format — `setWin { amount, winLevel }` event schema — https://mintlify.wiki/StakeEngine/math-sdk/concepts/game-format
10. Local corpus — `SLOT REF CORPUS/ways/motor ways paperclip.mp4`, 2114×1178, 57.37 fps avg, VFR; big-win events at 33.67–35.72 s, 44.5–47.0 s, 54.5–57.0 s
11. Local corpus — `SLOT REF CORPUS/pay lines/the dog house.mov`, 214.76 s; `NICE!` roll-up 115–127 s, `SUPERB!` roll-up 133.98–164 s
12. Local corpus — `SLOT REF CORPUS/ways/Hazakura Ways relax gaming.mp4`, 124.56 s; free-spin outro 116.4–119 s
13. Local corpus — `SLOT REF CORPUS/ways/True Grit Redemption 2.mov`, 164.40 s; win vignettes 72–135 s
14. StakeEngine/web-sdk — `apps/cluster/src/components/{ClusterWinAmount,TumbleWinAmount,TumbleWinAmountText,TumbleWinAmountWrap}.svelte` — https://github.com/StakeEngine/web-sdk
15. StakeEngine/web-sdk — `packages/state-shared/src/stateBet.svelte.ts` (`timeScale`), `apps/*/src/game/constants.ts` — https://github.com/StakeEngine/web-sdk
16. Svelte 5 `Tween` defaults — **source, not docs**: `packages/svelte/src/motion/tweened.js`,
    `{ delay = 0, duration = 400, easing = linear, interpolate = get_interpolator }` —
    https://raw.githubusercontent.com/sveltejs/svelte/main/packages/svelte/src/motion/tweened.js
    (fetched 2026-08-08). Prose reference page, which omits the defaults:
    https://svelte.dev/docs/svelte/svelte-motion
17. Stake Engine Frontend SDK overview — https://stakeengine.github.io/math-sdk/fe_home/
18. Measurement method and corpus index — `references/_corpus/00-reference-recordings-index.md`
19. StakeEngine/web-sdk — `apps/lines/src/game/config.ts`: `max_win: 5000.0` (base and bonus
    modes), `numReels: 5`, `numRows: [3,3,3,3,3]`, `paylines: 20`, `rtp: 0.97` —
    https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/lines/src/game/config.ts
    (fetched 2026-08-08)
20. `@pixi/particle-emitter` `EmitterConfigV3` — `frequency` = "the time interval, in seconds,
    between particle spawns"; `maxParticles` = "maximum number of particles to keep alive at a
    time"; `emitterLifetime` = seconds the emitter spawns for, omitted/−1 = forever —
    https://particle-emitter.pixijs.io/docs/interfaces/EmitterConfigV3.html
