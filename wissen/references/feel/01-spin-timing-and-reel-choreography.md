# Spin Timing & Reel Choreography — Modern Online Slots (2021–2026)

**Frame-rate assumption for every frame conversion in this document: 60 fps, 1 frame = 16.667 ms.** Where a value was authored on a 30 fps grid it is stated. Spine keyframe times in the Stake Engine reference games resolve to exact 60ths of a second (0.533 s = 32 f, 1.333 s = 80 f, 0.667 s = 40 f), so the reference art is 60 fps-authored.

**Confidence tags**
| Tag | Meaning |
|---|---|
| `[MEASURED]` | Read directly out of open-source SDK source, spine JSON keyframes, a regulator's technical standard, or a provider's own published figure |
| `[DERIVED]` | Computed by me from `[MEASURED]` inputs (arithmetic shown) |
| `[OBSERVED]` | From a review / write-up describing observed gameplay pacing |
| `[ESTIMATE]` | Informed guess, not measured — do not present downstream as fact |

---

## 0. Ground-truth sources actually read

| Source | What it gave |
|---|---|
| `StakeEngine/web-sdk` (open source, cloned at commit `1843d60`) [1] | Complete reel state machine + every numeric spin constant for 6 reference games |
| `packages/utils-slots/src/createReelForSpinning.svelte.ts` [1] | Physical-strip reel model: wind-up, steady, two-stage stop, bounce |
| `packages/utils-slots/src/createReelForCascading.svelte.ts` [3] | Drop-in / cascade reel model: fall-out, hang, fall-in with cushion |
| `apps/{lines,price,cluster,ways,scatter,number-picker}/src/game/constants.ts` [2][4] | `reelSpinSpeed`, `reelSpinDelay`, `reelBounceSizeMulti`, `MOTION_BLUR_VELOCITY`, … |
| `apps/cluster/src/components/TumbleBoard.svelte` [5] | Tumble sequence: explode → remove → slide-down (200 ms, backOut) |
| Spine JSON keyframe maxima in `static/assets/spines/**` [10] | Real animation durations in frames (explosion 32 f, land 60 f, anticipation 80 f, …) |
| Svelte `easing/index.js` [11] | `backOut`/`backIn` s = 1.70158; `elasticOut` = sin(−13π(t+1)/2)·2^(−10t)+1 |
| PixiJS official `slots` example [12] | The "one long ease-out" demo model: 2500 + 600·i ms, `backout(0.5)`, blur = Δpos × 8 |
| UKGC RTS 14D / 14E / 14G [13][14][15] | 2.5 s slot game-cycle floor; total ban on turbo/quick-spin/slam-stop in GB |
| UKGC v Stakelogic settlement [16] | Real-world measured cycle of **1.97 s** on a live slot |
| Pragmatic Play Hyperplay [17] | **70 spins/min** ceiling; 15–20 spins/min traditional baseline |
| Nielsen / Miller 1968 [27] | **100 ms** = limit of perceived-instantaneous response (general HCI, not slots) |
| Auditory temporal-resolution literature [28] | **2–3 ms** fusion, **20–40 ms** order threshold, **~33 ms** click-train pitch fusion |

---

## 1. The spin cycle as a phase budget

A spin is not one tween. The Stake reference runs six phases with different easings, speeds and interruptibility. Every duration below is `[DERIVED]` as `distance / speed` from the `[MEASURED]` constants in §3–§4 — the SDK parameterises motion by speed (px/ms), never by duration, so **no phase duration in this document is a literal constant in the source.**

| # | Phase | Stake Engine name | Easing | Interruptible by stop? | Duration (lines 5×3) | Derivation |
|---|---|---|---|---|---|---|
| 1 | Press → first pixel moves | `onNewGameStart` → `preSpin` | — | n/a | 0–16.7 ms (1 frame) `[DERIVED]` | rAF quantisation only |
| 2 | Wind-up / kick-back | first `preSpinSlideDownLoop` iteration | `backIn` s=1.70158 | no | **300 ms** `[DERIVED]` | 600 px ÷ 2 px/ms |
| 3 | Free loop (hides network latency) | `preSpinSlideDownLoop` steady | `linear` | no | n × 200 ms, n ≥ 1 `[DERIVED]` | 600 px ÷ 3 px/ms |
| 4 | Committed run-out | `normalSpin` stage 1 | `linear` | **yes** | **240·(i+1) ms** `[DERIVED]` | 6·(i+1) sym × 120 px ÷ 3 px/ms |
| 5 | Run-in to overshoot | `normalSpin` stage 2 | `linear`, faster | **yes** | **159 ms** `[DERIVED]` | (600 px + 36 px) ÷ 4 px/ms |
| 6 | Bounce settle | `removePaddingAndBounceBack` | `sineOut` | no | **240 ms** `[DERIVED]` | 36 px ÷ 0.15 px/ms |

Phase 5's distance is one full reel array (`reelLength × cell` = 5 × 120 px) **plus** the bounce overshoot (`reelBounceSizeMulti × cell` = 0.30 × 120 = 36 px), because stage 2 drives the reel past its rest position before `removePaddingAndBounceBack` eases it back. This is why 159 ms — a number that appears nowhere in the source — governs the whole stop schedule in §7.2.

The SDK loops in phase 3 rather than committing because **the RGS bet request is fired *after* `preSpin` starts** — `newGame` calls `await onNewGameStart()` (which starts the reels) and only then `handleRequestBet(...)` [6]. The reel loop is the latency mask: it absorbs RGS round-trip latency `L` in whole 200 ms increments, so any `L` ≤ 880 ms costs zero visible delay on a 5-reel game (§6).

---

## 2. Latency: spin-button press → first reel motion

| Path | Mechanism | Latency |
|---|---|---|
| Stake Engine, any mode | `onpress` → `eventEmitter.broadcast({type:'bet'})` → xstate `newGame` → `preSpin` → `placeY(topY)` then tween start | **0–16.7 ms (≤1 frame @60 fps)** `[DERIVED]` — no artificial delay anywhere in the path [1][6] |
| Reel *i* start offset (normal) | `waitForTimeout(reelSpinDelay × reelIndex)`, `reelSpinDelay = 145` | reel0 0 ms, reel1 145 ms, reel2 290 ms, reel3 435 ms, reel4 580 ms `[MEASURED]`[2] |
| Reel *i* start offset (turbo) | `if (!isTurboBeforeAll) await delaySpinByReelIndex()` → skipped | **0 ms for all reels** `[MEASURED]`[1] |
| Cascading games, fall-out start offset | `reelFallOutDelay × reelIndex`, `reelFallOutDelay = 145` | identical 145 ms ladder `[MEASURED]`[4] |
| Double-press detection window | `DOUBLE_PRESS_TIMEOUT = 150` ms in `UiDoublePress.svelte` | 150 ms `[MEASURED]`[8] |

**Design rule that falls out of this:** press-to-motion must be ≤1 frame. Any budget you need for "was this a double press?" (150 ms) must be spent *after* the reels are already moving, never before. The Stake SDK does exactly this — the double-press handler fires `onpressSingle` immediately and only escalates on the second press.

**Perceptual budget** `[MEASURED]` from HCI literature, not from slots: **100 ms (0.1 s) is the limit at which a user feels the system is reacting instantaneously** — Miller 1968, restated unchanged by Nielsen [27]. Above 100 ms the press and the motion are consciously separate events. Budget accordingly:

| Press → first motion | Reads as | Source |
|---|---|---|
| ≤ 16.7 ms (Stake SDK) | direct manipulation | `[DERIVED]`[1][6] |
| ≤ 100 ms | instantaneous | `[MEASURED]`[27] |
| 100–1 000 ms | noticeable delay, flow preserved | `[MEASURED]`[27] |
| > 1 000 ms | flow of thought broken; button reads as dead | `[MEASURED]`[27] |

The 100 ms figure is a general HCI threshold; no slot-specific press-latency study was found (see GAPS).

---

## 3. Spin-up: the acceleration curve

The Stake reference does **not** use a physical acceleration ramp. It uses a constant-velocity slide with `backIn` easing applied to the *first* revolution only [1]:

```
speed = started ? reelSpinSpeed : reelPreSpinSpeed      // px/ms
easing = (started || isTurboBeforeAll) ? linear : backIn
duration = distance / speed
```

| Quantity | lines (5×3, cell 120 px) | price (5×5, cell 90 px) |
|---|---|---|
| Wind-up distance (`reelLength × cell`) | 600 px `[DERIVED]` | 630 px `[DERIVED]` |
| `reelPreSpinSpeed` | 2 px/ms `[MEASURED]` | 2 px/ms `[MEASURED]` |
| **Wind-up duration** | **300 ms = 18 f** `[DERIVED]` | 315 ms = 18.9 f `[DERIVED]` |
| Easing | `backIn`, s = 1.70158 `[MEASURED]`[1][11] | same |
| **Kick-back amplitude** (reel travels *backwards* first) | −9.999 % × 600 px = **60.0 px = 0.500 cell** `[DERIVED]` | −9.999 % × 630 px = 63.0 px = 0.700 cell `[DERIVED]` |
| **Kick-back peak time** | t = 0.4199 × 300 ms = **126 ms = 7.6 f** `[DERIVED]` | 132 ms = 7.9 f `[DERIVED]` |
| Turbo wind-up | `reelPreSpinSpeed = 5`, easing `linear` → **120 ms = 7.2 f, zero kick-back** `[MEASURED]`+`[DERIVED]` | 126 ms `[DERIVED]` |

**The 60 px (0.5 cell) backwards kick peaking at 126 ms is the highest-value single detail in the spin-up**, and the first thing turbo throws away (`linear` replaces `backIn`, kick-back → 0 px).

`backIn` numeric shape (s = 1.70158) `[DERIVED]` from [11]:

| t | 0.00 | 0.10 | 0.20 | 0.30 | **0.42** | 0.50 | 0.60 | 0.70 | 0.80 | 0.90 | 1.00 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| f(t) | 0.0000 | −0.0143 | −0.0465 | −0.0802 | **−0.1000** | −0.0877 | −0.0290 | +0.0929 | +0.2942 | +0.5912 | 1.0000 |

Alternative if you want a *true* ramp instead of the SDK's slide: `[ESTIMATE]` `v(t) = vMax · (1 − e^(−t/τ))` with `τ = 55 ms`, reaching 95 % of top speed at 165 ms ≈ 10 f, preceded by a 6-frame (100 ms) kick-back of 0.4–0.6 cell.

---

## 4. Steady-state reel speed

`slideY` in the SDK is **speed-parameterised, not duration-parameterised**: `duration = distance / speed`, `speed` in px/ms [1]. This is why the same constants work across 80 px and 120 px cells without re-tuning the *feel*, only the symbols/s.

| Game (Stake ref) | Cell px | Phase | px/ms | px/s | **px/frame @60** | **cells/s** | **symbols/s** |
|---|---|---|---|---|---|---|---|
| lines 5×3 | 120 | wind-up | 2 | 2 000 | 33.3 | 16.67 | 16.67 |
| lines 5×3 | 120 | **steady** | **3** | 3 000 | **50.0** | **25.00** | **25.00** |
| lines 5×3 | 120 | run-in (stage 2) | 4 | 4 000 | 66.7 | 33.33 | 33.33 |
| lines 5×3 | 120 | bounce-back | 0.15 | 150 | 2.50 | 1.25 | 1.25 |
| lines 5×3 | 120 | **turbo** | **5** | 5 000 | **83.3** | **41.67** | **41.67** |
| price 5×5 | 90 | steady | 3 | 3 000 | 50.0 | 33.33 | 33.33 |
| price 5×5 | 90 | turbo | 5 | 5 000 | 83.3 | 55.56 | 55.56 |
| cluster 7×7 (drop-in) | 80 | fall | 3.5 | 3 500 | 58.3 | 43.75 | 43.75 |
| cluster 7×7 | 80 | turbo fall | 7 | 7 000 | 116.7 | 87.50 | 87.50 |
| ways 5×3 (drop-in) | 120 | fall | 3.5 | 3 500 | 58.3 | 29.17 | 29.17 |

All `[MEASURED]` speeds from [2][4]; px/frame, cells/s, symbols/s `[DERIVED]`.

**symbols/s ≠ cells/s when symbols are taller than one cell.** In all six Stake reference games `symbolHeight === SYMBOL_SIZE === cellHeight`, so the two are numerically identical. For a game with 2-cell-tall stacked symbols:

```
symbolsPerSecond = cellsPerSecond / symbolHeightInCells
```

At the lines steady speed of 25 cells/s, a 2-cell stack passes at 12.5 symbols/s and a 3-cell mega-symbol at 8.33 symbols/s. Tune to **cells/s** and check **symbols/s** — an engine tuned to symbols/s will look wrong the moment you add stacks.

**Dwell time per cell** (how long one symbol is on screen while blurring): 1000 / cellsPerSecond.

| Phase | Dwell per cell | Frames per cell @60 |
|---|---|---|
| blur onset (31 px/frame, 120 px cell) | 64.5 ms | **3.87 f** `[DERIVED]` |
| lines steady (50 px/frame) | 40.0 ms | **2.40 f** `[DERIVED]` |
| lines turbo (83.3 px/frame) | 24.0 ms | 1.44 f `[DERIVED]` |
| cluster fall (58.3 px/frame) | 22.9 ms | 1.37 f `[DERIVED]` |
| 1 cell per frame (aliasing point) | 16.7 ms | 1.00 f `[DERIVED]` |

Note that **blur switches on at 3.87 frames per cell, well before any strobing risk** — the 31 px/frame gate is not derived from a sampling limit. Strobing proper begins as dwell approaches 1 frame per cell (120 px/frame at a 120 px cell), which no phase in the reference SDK reaches; the fastest is turbo at 83.3 px/frame = 1.44 f/cell. `[ESTIMATE]` Aliasing becomes visible without blur somewhere in the 1–2 f/cell band, but nothing in the surveyed sources measures it.

---

## 5. Motion-blur onset threshold

| Source | Threshold / formula | Value at 60 fps |
|---|---|---|
| Stake Engine `MOTION_BLUR_VELOCITY = 31`, present in **all six** reference games [2][4] | Interpreted as px/frame gate | **31 px/frame = 1.86 px/ms = 15.5 cells/s = 0.258 cell/frame @120 px cell = 3.87 frames/cell dwell** `[MEASURED]` constant, `[DERIVED]` interpretation |
| PixiJS official slots demo [12] | `blur.blurY = (position − previousPosition) × 8`, position in symbols | blurY px = 8 × (symbols/frame) → at 1 symbol/frame (150 px cell) blurY = 8 px `[MEASURED]` |
| PixiJS demo, expressed in px | blurY = 8 × pxPerFrame / 150 = **0.0533 × pxPerFrame** | at 50 px/frame → blurY 2.67 px `[DERIVED]` |

Applying the 31 px/frame gate to the Stake speeds `[DERIVED]`:

| Phase | px/frame | Blur on? |
|---|---|---|
| bounce-back (0.15 px/ms) | 2.50 | **off** |
| wind-up (2 px/ms) | 33.3 | on (7 % over threshold) |
| steady (3 px/ms) | 50.0 | on |
| run-in (4 px/ms) | 66.7 | on |
| turbo (5 px/ms) | 83.3 | on |
| cascade fall (3.5 px/ms) | 58.3 | on |
| cascade cushion (0.15 px/ms) | 2.50 | **off** |

**Important caveat:** `MOTION_BLUR_VELOCITY` is declared in all six reference games but is **not referenced by any component in the shipped tree** (`grep` returns only the six declarations). Treat 31 px/frame as the studio's intended threshold, not as verified running behaviour. Flagged in GAPS.

Practical blur spec `[ESTIMATE]`, consistent with both sources:
```
blurPx = clamp( (pxPerFrame - 31) * 0.10 , 0 , 14 )
```
→ 0 px at ≤31 px/frame, 1.9 px at steady 50, 5.2 px at turbo 83.3, clamped at 14 px. Blur **Y only** — blurring X on a vertically-scrolling strip smears the symbol art sideways and reads as a rendering bug.

---

## 6. Minimum spin duration before a stop is allowed

Three independent floors stack. Take the maximum.

| Floor | Value | Source |
|---|---|---|
| Engine floor — `interruptible.add()` is only registered inside `slideDown`, which cannot run until `spin()` has awaited **every** reel's `readyToSpin` | `145·(n−1) + 300` ms → **3 reels 590 / 4 reels 735 / 5 reels 880 / 6 reels 1 025 / 7 reels 1 170** `[DERIVED]` [1][2] | [1] |
| Anticipation lock — reels at or after the first anticipating index carry `noStop = true` and `await slideDown()` **outside** the interruptible | un-stoppable for the whole anticipated run (+2 000 ms on lines) `[MEASURED]`[1][6] | [1][6] |
| Regulatory (Great Britain) — RTS 14E | **stop feature prohibited outright** since 31 Oct 2021 `[MEASURED]` | [13][14] |
| Regulatory (Great Britain) — RTS 14D | ≥2.5 s from game start to next game cycle being commencable `[MEASURED]` | [13][15] |

Derivation of the 880 ms engine floor: reel *i*'s first return to `defaultY` is at `reelSpinDelay·i + windUpDuration = 145i + 300`. `createEnhanceBoardSpin.spin()` does `await Promise.all(board.map(reel => waitForResolve(resolve => reel.reelState.readyToSpin = resolve)))` before it prepares any reel [6]. For 5 reels: `145 × 4 + 300 = 880 ms`. Until then the stop button is a no-op on the reels — a minimum-spin-duration guarantee that falls out of the architecture rather than being declared.

**Two different numbers, do not conflate them** — this is the most common misread of this section:

| Key | 3 reels | 4 | 5 | 6 | 7 | Meaning |
|---|---|---|---|---|---|---|
| `engineMinSpinBeforeStopMs` | 590 | 735 | 880 | 1 025 | 1 170 | what the Stake SDK *accidentally* enforces `[DERIVED]` |
| `recommendedMinSpinBeforeStopMs` | 450 | 525 | 600 | 750 | 825 | what to gate deliberately `[ESTIMATE]` |

The recommendation is *lower* than the engine floor on purpose: 880 ms of un-stoppable spin is longer than a player who slams at ~300 ms will tolerate, and an explicit 600 ms gate that then honours the stop reads as responsive where the SDK's silent 880 ms no-op reads as a broken button. Hard-lock stop while any reel has `anticipating === true` regardless of either number.

---

## 7. Per-reel stop stagger

### 7.1 The two models

**Timer model (naive):** each reel gets `stopDelay = k × reelIndex`. Easy, but the reels visibly *decide* to stop.

**Distance model (Stake Engine, and every good engine):** every reel runs at the same speed; later reels are given *more strip to travel*. The stagger is an emergent consequence of geometry, so the reels never change velocity to hit a deadline [1][6]:

```
paddingSize[i] = paddingSize[i-1] + reelLength * reelPaddingMultiplierNormal   // reduce() accumulator
staggerMs      = reelLength * reelPaddingMultiplierNormal * cellPx / reelSpinSpeed
```

lines: `5 × 1.2 × 120 / 3 = 240.0 ms` `[DERIVED]` from `[MEASURED]` [2]
price: `7 × 1.2 × 90 / 3 = 252.0 ms` `[DERIVED]` from `[MEASURED]` [2]
cluster (cascade): `reelFallInDelay × reelPaddingMultiplierNormal = 80 × 1.25 = 100.0 ms` `[DERIVED]` from [3][4]

### 7.2 lines (5×3) full per-reel schedule `[DERIVED]` from `[MEASURED]` constants [1][2]

t = 0 at `spin()` start (i.e. *after* the ≥880 ms pre-spin loop).

| Reel | Padding (sym) | Stage-1 run-out | First contact (start of overshoot) | Fully settled | Δ settled |
|---|---|---|---|---|---|
| 0 | 6.0 | 240.0 ms / 14.4 f | 399.0 ms / 23.9 f | 639.0 ms / 38.3 f | — |
| 1 | 12.0 | 480.0 ms / 28.8 f | 639.0 ms / 38.3 f | 879.0 ms / 52.7 f | 240 ms / 14.4 f |
| 2 | 18.0 | 720.0 ms / 43.2 f | 879.0 ms / 52.7 f | 1 119.0 ms / 67.1 f | 240 ms |
| 3 | 24.0 | 960.0 ms / 57.6 f | 1 119.0 ms / 67.1 f | 1 359.0 ms / 81.5 f | 240 ms |
| 4 | 30.0 | 1 200.0 ms / 72.0 f | 1 359.0 ms / 81.5 f | 1 599.0 ms / 95.9 f | 240 ms |

Note the interlock: **reel *i*'s bounce ends exactly when reel *i+1* first makes contact** (639 = 639, 879 = 879, …). The identity holds because the stagger (240 ms) equals the bounce settle (240 ms): contact(i) = 240·(i+1) + 159, settled(i) = contact(i) + 240 = contact(i+1). Break either number and the board acquires a 5-event stop instead of one continuous gesture. Whether the SDK authors intended this is unrecorded — see GAPS.

### 7.3 Stagger vs reel count — two policies

**Policy A — constant stagger, total grows** (what Stake ships) `[DERIVED]`:

| Reels | Stagger | Reel 0 settled | Board settled | Board settled (frames @60) |
|---|---|---|---|---|
| 3 | 240 ms | 639 ms | **1 119 ms** | 67.1 f |
| 4 | 240 ms | 639 ms | 1 359 ms | 81.5 f |
| 5 | 240 ms | 639 ms | **1 599 ms** | 95.9 f |
| 6 | 240 ms | 639 ms | **1 839 ms** | 110.3 f |
| 7 (cluster width) | 240 ms | 639 ms | 2 079 ms | 124.7 f |

**Policy B — constant total 1 600 ms, stagger derived** `[DERIVED]` (`stagger = (1600 − 639) / (n − 1)`):

| Reels | Stagger | Feel note |
|---|---|---|
| 3 | **480.5 ms** | slow, deliberate, land-machine cadence — correct for a 3-reel classic-format modern game (e.g. Hacksaw *Max Win Machine*, 3 reels / 1 line) |
| 4 | 320.3 ms | |
| 5 | **240.3 ms** | the canonical 5-reel number; matches Stake exactly |
| 6 | **192.2 ms** | Megaways / 6-reel scatter-pay cadence |
| 7 | 160.2 ms | 7-wide cluster grids; at the bottom of the 160–280 ms design band, so 7-wide strip reels are the practical limit of Policy B |

**Perceptual floors — the real psychoacoustic numbers, which are much lower than slot design practice** `[MEASURED]`[28]:

| Inter-onset interval between two stop clicks | Percept | Value |
|---|---|---|
| Fusion threshold (heard as one event) | simultaneity | **2–3 ms** |
| Temporal-order threshold (which click was first) | order recoverable | **20–40 ms** |
| Click-train pitch fusion (train heard as a steady tone, not a rhythm) | buzz | **< ~33 ms** (> ~30 events/s) |

So the earlier claim that stops "fuse into a buzz" below 120 ms is false — true auditory fusion is an order of magnitude tighter. **120 ms is a design floor, not a perceptual one** `[ESTIMATE]`: below it the stops are still individually audible but stop reading as a deliberate left-to-right gesture. Above **~500 ms** on 5+ reels the spin feels padded. Target band **160–280 ms** for 5–6 reels, **380–520 ms** for 3 reels — both `[ESTIMATE]`, both consistent with the Stake 240 ms and with §7.3 Policy B.

### 7.4 Cascading (drop-in) stagger — cluster 7×7 `[DERIVED]` from [3][4]

`fallInDelayMultiplier = paddingSize/reelLength − 1`; `wait = reelFallInDelay × multiplier` → `wait(i) = 100·i + 20 ms`.

| Reel | paddingSize | multiplier | Start wait | First symbol lands | Reel fully settled |
|---|---|---|---|---|---|
| 0 | 11.25 | 0.25 | 20 ms | 203 ms | 710 ms |
| 1 | 22.50 | 1.50 | 120 ms | 303 ms | 810 ms |
| 2 | 33.75 | 2.75 | 220 ms | 403 ms | 910 ms |
| 3 | 45.00 | 4.00 | 320 ms | 503 ms | 1 010 ms |
| 4 | 56.25 | 5.25 | 420 ms | 603 ms | 1 110 ms |
| 5 | 67.50 | 6.50 | 520 ms | 703 ms | 1 210 ms |
| 6 | 78.75 | 7.75 | 620 ms | 803 ms | 1 310 ms |

Stagger **100 ms exactly**, i.e. **6 frames @60**. Drop-in grids run a tighter stagger than strip reels because there is no run-out to hide — 240 ms between column drops on a 7-wide grid would take 2.1 s.

Within a column, symbols are staggered bottom-first by `symbolFallInInterval = 30 ms` `[MEASURED]`[4]. Consecutive rows are **30 ms** apart; the **maximum in-column delay** (applied to the topmost array row, which is `visibleRows + 1` because of the single padding row above the board) is what the settle column above is built from `[DERIVED]`:

| Visible rows | Array rows | Max in-column delay | Visible bottom→top span |
|---|---|---|---|
| 3 (ways, number-picker) | 4 | **120 ms** | 90 ms |
| 5 (scatter) | 6 | **180 ms** | 150 ms |
| 7 (cluster) | 8 | **240 ms** | 210 ms |

Worked check, cluster reel 0: start wait 20 + drop 182.9 + cushion 266.7 + max row delay 240 = **709.6 ms ≈ 710 ms**, matching the table. Use the **max delay** column when budgeting a board settle and the **span** column when budgeting the audible row-tick rhythm; conflating them costs 30 ms per row and is the reason a hand-built drop-in board settles late.

---

## 8. Stop bounce / overshoot

### 8.1 Strip-reel bounce (Stake `removePaddingAndBounceBack`) [1]

```
placeY(defaultY + symbolHeight * reelBounceSizeMulti)   // instant snap to overshot position
slideY(defaultY, speed = reelBounceBackSpeed, easing = sineOut)
settleMs = symbolHeight * reelBounceSizeMulti / reelBounceBackSpeed
```

| Mode | `reelBounceSizeMulti` | Amplitude (cell fraction) | Amplitude px | `reelBounceBackSpeed` | **Settle** | Frames @60 | Easing |
|---|---|---|---|---|---|---|---|
| lines normal | **0.30** `[MEASURED]` | **0.300 cell** | 36.0 px (cell 120) | 0.15 px/ms | **240.0 ms** `[DERIVED]` | 14.4 f | `sineOut` `[MEASURED]` |
| lines turbo | **0.05** `[MEASURED]` | **0.050 cell** | 6.0 px | 0.15 px/ms | **40.0 ms** `[DERIVED]` | 2.4 f | `sineOut` |
| price normal | 0.30 | 0.300 cell | 27.0 px (cell 90) | 0.15 px/ms | 180.0 ms `[DERIVED]` | 10.8 f | `sineOut` |
| price turbo | 0.05 | 0.050 cell | 4.5 px | 0.15 px/ms | 30.0 ms `[DERIVED]` | 1.8 f | `sineOut` |

The bounce is **one-directional and non-oscillating**: the reel arrives 0.30 cell *past* its rest position at full run-in speed, then eases back up with `sineOut` (velocity → 0 at the end, no second bounce). `sineOut(t) = sin(tπ/2)`; initial velocity = π/2 × (36/240) = 0.236 px/ms, i.e. the settle starts 1.57× faster than average and asymptotes.

**Non-obvious consequence:** the perceived "stop" is at **first contact** (end of stage 2), not at settle. The reel-stop SFX in the SDK fires at `onSpinFinishing()` which is called *before* `removePaddingAndBounceBack()` [1] — audio lands on contact, the 240 ms settle is purely visual follow-through. Firing the SFX at settle-end instead is the classic "why does it sound late" bug.

### 8.2 Drop-in cushion (Stake `fallIn`) [3]

```
symbolY.set(target - bounceDistance, { duration: landDuration, delay })   // fast drop, stops 0.5 cell short
symbolY.set(target,                  { duration: bounceDuration, easing: backOut })  // squash into place
bounceDistance = symbolHeight * symbolFallInBounceSizeMulti
bounceDuration = bounceDistance / symbolFallInBounceSpeed
landDuration   = (fallDistance - bounceDistance) / symbolFallInSpeed
```

| Game | Fall dist | Drop @speed | Cushion size | Cushion @speed | **Cushion duration** | backOut overshoot |
|---|---|---|---|---|---|---|
| cluster 7×7 (cell 80) | 680 px | 640 px @3.5 = **182.9 ms** | 0.50 cell = 40 px `[MEASURED]` | @0.15 | **266.7 ms / 16.0 f** `[DERIVED]` | 10.0 % × 40 = **4.0 px = 0.050 cell** `[DERIVED]` |
| cluster turbo | 680 px | 660 px @7 = **94.3 ms** | 0.25 cell = 20 px | @0.30 | **66.7 ms / 4.0 f** `[DERIVED]` | 2.0 px = 0.025 cell |
| scatter 6×5 (cell 100) | 650 px | 600 px @3.5 = 171.4 ms | 0.50 cell = 50 px | @0.15 | 333.3 ms / 20.0 f | 5.0 px |
| ways 5×3 (cell 120) | 540 px | 480 px @3.5 = 137.1 ms | 0.50 cell = 60 px | @0.15 | 400.0 ms / 24.0 f | 6.0 px |

A drop-in symbol spends the **majority** of its travel time on the last 6–11 % of its distance — the cushion is the whole feel `[DERIVED]`:

| Game | Cushion % of distance | Cushion % of travel **time** |
|---|---|---|
| cluster 7×7 (80 px) | 40 / 680 = **5.9 %** | 266.7 / 449.6 = **59.3 %** |
| scatter 6×5 (100 px) | 50 / 650 = **7.7 %** | 333.3 / 504.8 = **66.0 %** |
| ways 5×3 (120 px) | 60 / 540 = **11.1 %** | 400.0 / 537.1 = **74.5 %** |

The `backOut` on the cushion means it dips 0.05 cell *past* rest and comes back: a squash, not a bounce. The cushion duration is distance-derived and therefore *grows with cell size* (267 ms on an 80 px cell, 400 ms on a 120 px cell) — if you scale a drop-in game up you must re-tune `symbolFallInBounceSpeed` proportionally or the game gets mushy. Holding cushion duration constant at 267 ms across cell sizes means `symbolFallInBounceSpeed = cellPx × 0.5 / 267`, i.e. **0.15 px/ms at 80 px, 0.187 at 100 px, 0.225 at 120 px** `[DERIVED]`.

---

## 9. Easing reference with exact constants

All from Svelte's `easing/index.js` [11], which is what the Stake SDK imports. Values `[DERIVED]` by evaluation.

| Function | Definition | Peak deviation | Peak at t | Use in a slot |
|---|---|---|---|---|
| `backIn` | `t²((s+1)t − s)`, **s = 1.70158** | **−10.000 %** | 0.4199 | reel wind-up kick-back |
| `backOut` | `--t·t·((s+1)t + s) + 1`, **s = 1.70158** | **+10.000 %** | 0.5801 | drop-in cushion, tumble collapse |
| `backOut(s=0.5)` (PixiJS demo) | same form | **+0.823 %** | 0.7778 | too subtle to read as a bounce |
| `backOut(s=1.15)` | | +4.874 % | 0.6434 | tight, "mechanical detent" |
| `backOut(s=1.20)` | | +5.289 % | 0.6364 | good default for cell-scale overshoot |
| `backOut(s=2.0)` | | +13.169 % | 0.5556 | cartoonish, only for feature symbols |
| `backOut(s=3.0)` | | +25.000 % | 0.5000 | too much for reels |
| `elasticOut` | `sin(−13π(t+1)/2)·2^(−10t) + 1` | **+36.428 %** | 0.1378 | scatter/wild landing pop only — never the reel |
| `sineOut` | `sin(tπ/2)` | 0 (monotonic) | — | Stake's bounce-back settle |
| `cubicOut` | `(t−1)³ + 1` | 0 | — | UI fades |
| `quintOut` | `(t−1)⁵ + 1` | 0 | — | long count-ups |

**`backOut` overshoot as a function of s** — closed form, **where `u = t − 1`** (so `u` is negative and `t = 1 + u`): peak at `u = −2s/(3(s+1))`, deviation `= (s+1)u³ + su²` `[DERIVED]`. For `backIn` the same magnitudes apply mirrored: peak at `t = 2s/(3(s+1))`, deviation negative.

| s | 0.50 | 1.00 | 1.15 | 1.20 | 1.70158 | 2.00 | 3.00 |
|---|---|---|---|---|---|---|---|
| overshoot | 0.82 % | 3.70 % | 4.87 % | 5.29 % | 10.00 % | 13.17 % | 25.00 % |
| peak t | 0.778 | 0.667 | 0.643 | 0.636 | 0.580 | 0.556 | 0.500 |

**`elasticOut` full extremum ladder** `[DERIVED]` — this is why you never put it on a reel:

| # | t | value | deviation |
|---|---|---|---|
| first crossing of target | 0.0769 | 1.00000 | 0 % |
| max 1 | **0.1378** | 1.36428 | **+36.43 %** |
| min 1 | 0.2917 | 0.87460 | −12.54 % |
| max 2 | 0.4455 | 1.04317 | +4.32 % |
| min 2 | 0.5994 | 0.98514 | −1.49 % |
| max 3 | 0.7532 | 1.00512 | +0.51 % |
| min 3 | 0.9070 | 0.99824 | −0.18 % |

`elasticOut` sample table:

| t | 0.0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| f(t) | 0.0000 | 1.2270 | 1.1469 | 0.8765 | 1.0193 | 1.0221 | 0.9851 | 1.0012 | 1.0032 | 0.9983 | 1.0000 |

If you want elastic *on a reel stop*, budget the overshoot in cell fractions: a 0.30-cell overshoot needs `elasticOut` scaled to a travel of 0.30 / 0.36428 = **0.824 cell**, over **240–320 ms**, and it will still read as rubbery. Prefer `backOut(1.15…1.20)` at 0.25–0.35 cell.

---

## 10. Turbo / quick spin — what is CUT vs COMPRESSED

Exact diff from `SPIN_OPTIONS_DEFAULT` → `SPIN_OPTIONS_FAST` [2][4], plus the code branches that change behaviour [1][3]:

### 10.1 Strip-reel games (lines, price)

| Parameter | Normal | Turbo | Change | Cut or compressed? |
|---|---|---|---|---|
| `reelPreSpinSpeed` | 2 px/ms | 5 px/ms | ×2.5 | compressed |
| `reelSpinSpeed` | 3 px/ms | 5 px/ms | ×1.67 | compressed |
| `reelSpinSpeedBeforeBounce` | 4 px/ms | 4 px/ms | — | unchanged |
| `reelBounceSizeMulti` | 0.30 cell | 0.05 cell | ×0.167 | **amplitude cut 83 %** |
| `reelBounceBackSpeed` | 0.15 px/ms | 0.15 px/ms | — | unchanged (so settle scales with amplitude: 240 → 40 ms) |
| Wind-up easing | `backIn` (−10 % kick) | `linear` | — | **CUT — kick-back deleted** |
| `reelSpinDelay` ladder | 145 ms × i | not applied | — | **CUT — all reels start together** |
| Per-reel padding | `prev + 6` (grows) | `prev + 0` (**all zero**) | — | **CUT — stagger = 0 ms** |
| Board reel-motion time | 1 599.0 ms | **161.2 ms** | ×0.101 | |
| Non-reel spine animations | `timeScale = 1` | **`timeScale = 2`** [7] | ×2 | compressed |
| Win count-up `presentDuration` | 600–32 000 ms [9] | **not scaled** | ×1 | **unchanged — a real gap** |

`[MEASURED]` for all constants; `[DERIVED]` for the 161.2 ms:

```
606 px / 5 px/ms  +  6 px / 0.15 px/ms  =  121.2 + 40.0  =  161.2 ms
606 px = reelLength 5 × 120 px cell  +  bounce 0.05 × 120 px
```

**Note the reconciliation this requires.** The table above says `reelSpinSpeedBeforeBounce` stays at 4 px/ms in turbo, but the 161.2 ms figure divides the whole 606 px by 5 px/ms. Both are consistent only if stage 2 runs at `max(reelSpinSpeed, reelSpinSpeedBeforeBounce)` — in turbo `reelSpinSpeed` = 5 > 4, so 5 wins and `reelSpinSpeedBeforeBounce` becomes inert. If instead stage 2 were hard-pinned to 4 px/ms the turbo phase would be `600/5 + 6/4 + 40 = 161.5 ms`. **The two readings differ by 0.3 ms and neither changes any downstream number**, but the `max()` interpretation is the one every figure in this document uses. Flagged in GAPS.

**The headline:** turbo in the Stake reference does not "speed up" the stop sequence — it **deletes the stagger entirely** (`GET_PADDING_SIZE_MAP.fast = previousPaddingSize + 0`, and the reduce accumulator therefore stays at 0 for every reel). All five reels land simultaneously. Combined with the 0.05-cell bounce this is why turbo reads as a *snap*, not a fast spin.

### 10.2 Cascading games (cluster, ways, scatter, number-picker)

| Parameter | Normal | Turbo | Change |
|---|---|---|---|
| `symbolFallInSpeed` | 3.5 px/ms | 7 px/ms | ×2 compressed |
| `symbolFallOutSpeed` | 3.5 px/ms | 7 px/ms | ×2 compressed |
| `symbolFallInInterval` (row stagger) | 30 ms | **0 ms** | **CUT** |
| `symbolFallOutInterval` | 20 ms | **0 ms** | **CUT** |
| `symbolFallInBounceSizeMulti` | 0.50 cell | 0.25 cell | halved |
| `symbolFallInBounceSpeed` | 0.15 px/ms | 0.30 px/ms | ×2 → cushion 267 → 67 ms |
| `reelFallInDelay` wait | applied | **skipped entirely** (`else if (stateBet.isTurbo) { /* skip */ }`) | **CUT — column stagger = 0** |
| `reelFallOutDelay` ladder | 145 ms × i | skipped when `isTurboBeforeAll` | **CUT** |
| Column fall-in time | ~710–1 310 ms | **161.0 ms, all columns at once** | `[DERIVED]` |

### 10.3 Third tier: "no reels at all"

Pragmatic Play ships a three-tier speed model on the 1000-series (Sweet Bonanza 1000, Gates of Olympus 1000): **Quick Spin** (moderate), **Turbo Spin** (fast reels), **Hyper Play / Hyperplay** (no reel animation, result printed instantly) `[OBSERVED]`[24]. Hyperplay's published ceiling is **70 spins/min = 857.1 ms per complete cycle** `[MEASURED]`[17], against a stated traditional baseline of **15–20 spins/min = 3 000–4 000 ms** `[MEASURED]`[17]. Hyperplay removes reel spin, cascade and bonus animations **and** the sound effects [17].

| Speed tier | Reel animation | Stagger | Cascade animation | Cycle time | GB-legal? |
|---|---|---|---|---|---|
| Normal | full | 160–280 ms `[ESTIMATE]` | full | 3 000–4 000 ms `[MEASURED]`[17] | yes |
| Quick Spin | shortened run-out | reduced | full | 1 800–2 500 ms `[ESTIMATE]` | **no** — RTS 14E names "quick spin" [13][14] |
| Turbo Spin | ~1 revolution | 0 ms | compressed | ~1 000 ms `[OBSERVED]`[25] | **no** — RTS 14E names "turbo" [13][14] |
| Hyper Play | **none** | n/a | **none** | **857 ms** `[MEASURED]`[17] | **no** — 1 643 ms under the 2 500 ms RTS 14D floor `[DERIVED]` |

The 160–280 ms "Normal" stagger is this document's own recommended band (§7.3), not a Pragmatic measurement — no frame-counted stagger for any Pragmatic title exists here.

**Three of the four tiers are unavailable in Great Britain.** Hyperplay's 857 ms cycle is 1 643 ms below the RTS 14D floor; a GB build of a 1000-series title must ship Normal only. Treat the speed-tier menu as a jurisdictional switch, not a global feature.

---

## 11. Slam stop (second press of the spin button)

Exact path in the Stake SDK [1][8]:

```
ButtonBetProvider.onpress → (not idle) → stop()
  → broadcast 'stopButtonClick'
  → ButtonTurbo:      stateBetDerived.updateIsTurbo(true, { persistent:false })   // spinOptions flip to FAST
  → ButtonBetProvider: stopDisabled = true                                        // button dead for the rest of the round
  → Board.svelte:      enhancedBoard.stop() → every reel.stop() → interruptible.interrupt()
```

`interruptible.interrupt()` resolves the pending `slideDown` promise **on the same tick** — the tween is abandoned wherever it is [1].

| Property | Value |
|---|---|
| Abort latency | **0 ms** — the awaited promise resolves synchronously, reel jumps to bounce on the next frame `[MEASURED]`[1] |
| Settle after slam | `reelBounceSizeMulti` is now the FAST value 0.05 → **40.0 ms / 2.4 f** `[DERIVED]` |
| Total press-to-idle after slam | **≈40–57 ms** (settle + 1 frame) `[DERIVED]` |
| Reels immune to slam | any reel with `noStop === true`, i.e. the first anticipating reel and every reel after it `[MEASURED]`[6] |
| Button state after slam | `stop_disabled` — cannot be pressed again this round `[MEASURED]`[8] |
| Autoplay interaction | slam also sets `autoSpinsCounter = 0` (kills autoplay) `[MEASURED]`[8] |
| Great Britain | **prohibited** — RTS 14E, "must not permit a customer to reduce the time until the result is presented"; guidance names *turbo, quick spin and slam stop*; in force **31 Oct 2021** `[MEASURED]`[13][14] |

The GB carve-out is precise and worth building around: customers **may** skip animations *after* the result has been communicated [13]. That is the whole reason modern architectures are **result-first** (book of events fetched, then played back) — the skip is legal on the presentation layer and illegal on the resolution layer.

---

## 12. Anticipation (the reel that will not stop)

| Parameter | lines / price (strip) | cluster / ways / scatter (drop-in) |
|---|---|---|
| `reelPaddingMultiplierAnticipated` | **10** `[MEASURED]`[2] | **18** `[MEASURED]`[4] |
| Extra padding | `reelLength × 10` = 50 sym (lines), 70 sym (price) | `reelLength × 18` = 162 sym (cluster) |
| **Extra reel time** | **+2 000 ms** (lines), +2 100 ms (price) `[DERIVED]` | **+1 440 ms** on every grid width `[DERIVED]` (`80 ms × 18`) |
| Spine `anticipation_intro` | 1.333 s = **80 f** `[MEASURED]`[10] | same asset |
| Spine `anticipation_loop` | 1.333 s = 80 f, looped `[MEASURED]`[10] | same |
| Spine `anticipation_out` | 0.667 s = **40 f** `[MEASURED]`[10] | same |
| Anticipation SFX fade-in | `duration: SECOND` = **1 000 ms** `[MEASURED]`[1] | same |
| Stop-button lock | `noStop = true` for that reel and all later reels `[MEASURED]`[6] | same |
| Turbo interaction | spine `timeScale = 2` → intro 667 ms; **reel padding is NOT reduced** | same |

The trigger is set forward-looking: `onSpinFinishing` of reel *i* checks `anticipation[i+1] > 0` and sets `board[i+1].reelState.anticipating = true` [6] — i.e. the anticipation flare appears at the **moment reel *i* makes contact**, 399 ms + 240·i into the stop sequence, not when reel *i+1* starts.

`[ESTIMATE]` — **source quality warning.** The frequently-repeated "300–500 ms anticipation hold" figure traces here to [22], a general-interest lifestyle magazine article with no stated methodology, no game named and no measurement described. It is not a usable ground truth and is retained only to mark that the claim exists. The Stake implementation is **2 000 ms** (strip) / **1 440 ms** (drop-in), i.e. 4–6× longer, and that is the number to build against because it is `[DERIVED]` from source constants. If a 300–500 ms hold appears in a real title it is more likely the *spine flare's* visible onset than the reel-travel extension.

---

## 13. Total base-spin cycle — press to idle-again

lines (5×3), no win, no anticipation, RGS latency `L`. `[DERIVED]` from [1][2][6].

| Segment | Normal | Turbo (manual) | Turbo + autoplay | Slam-stopped |
|---|---|---|---|---|
| Press → first motion | ≤16.7 ms | ≤16.7 ms | ≤16.7 ms | — |
| Wind-up | 300 ms (`backIn`) | 120 ms (`linear`) | **skipped entirely** | — |
| Loop until all reels ready | until t ≥ 880 ms, quantised to 200 ms/reel | until t ≥ 120 ms, quantised to 120 ms | none | — |
| RGS bet request | `L` (masked by loop) | `L` (partially masked) | `L` **exposed** | — |
| Reel motion | **1 599.0 ms** | **161.2 ms** | **161.2 ms** | ~0 ms |
| Bounce settle | included above | included above | included above | 40.0 ms |
| **Reel phase total** | **≥2 479 ms** | ≈281–401 ms | `L` + 161 ms | ≈57 ms |
| Win presentation (none) | 0 ms | 0 ms | 0 ms | — |
| Win presentation ("standard") | 600 ms + 300 ms tail [9] | same (not turbo-scaled) | same | — |
| **Cycle, no win** | **≈2.48 s + endRound** | **≈0.28–0.40 s + L** | **≈0.16 s + L** | — |
| **Cycle, small win** | ≈3.38 s | ≈1.18 s | ≈1.06 s | — |

**Reality check against regulation and against the market:**

| Benchmark | Cycle time | Source |
|---|---|---|
| UKGC RTS 14D floor (slots) | **2 500 ms** `[MEASURED]` | [13][15] |
| UKGC RTS 14G floor (non-slot casino, from 17 Jan 2025) | **5 000 ms** `[MEASURED]` | [15] |
| Stake Engine `lines` natural no-win cycle | **≈2 479 ms** `[DERIVED]` | [1][2] |
| Stakelogic — fastest cycle found by UKGC audit | **1 970 ms** (0.53 s short) `[MEASURED]` | [16] |
| Stakelogic — 16 titles, shortfall range | 0.001 s to 0.675 s below 2.5 s → **1 825–2 499 ms** `[MEASURED]` | [16] |
| Traditional slot baseline | 3 000–4 000 ms (15–20 spins/min) `[MEASURED]` | [17] |
| Pragmatic Hyperplay ceiling | **857 ms** (70 spins/min) `[MEASURED]` | [17] |
| Hacksaw normal / turbo | 3 000–5 000 ms / ≈1 000 ms `[OBSERVED]` | [25] |

The Stake reference game lands 21 ms **under** the GB floor. Any GB-facing build must add an explicit `minGameCycleMs = 2500` gate on the idle→bet transition — the animation budget will not deliver it on its own.

**The GB timing constraints, verbatim** `[MEASURED]`[14], all in force **31 October 2021** except 14G:

| RTS | Wording (verbatim) | Number |
|---|---|---|
| 14C | "The gambling system must not offer functionality which facilitates playing multiple slots games at the same time." | 1 game at a time |
| 14D | "It must be a minimum of 2.5 seconds from the time a game is started until the next game cycle can be commenced." | **2 500 ms** |
| 14E | "The gambling system must not permit a customer to reduce the time until the result is presented." | turbo / quick spin / slam stop all prohibited [13] |
| 14F | "The gambling system must not celebrate a return which is less than or equal to the total stake gambled." | win-presentation gate at **1.00× stake** |
| 14G | non-slot casino minimum game cycle, in force **17 January 2025** [15] | **5 000 ms** |

RTS 14F is the one most often missed on the animation side: a 0.80× "win" must fire **0 ms** of celebration — no count-up, no SFX, no win frame. In the Stake win tiers (§18) that means level 1 `zero` (`presentDuration` 0 ms) must be selected on **every** return ≤ 1.00× stake, not only on 0×.

---

## 14. The three fill models and their timing signatures

| | **A — Physical strip reels** | **B — Independent weighted drop-in cells** | **C — Tumble / cascade** |
|---|---|---|---|
| Stake reference app | `lines`, `price` | `ways`, `scatter`, `number-picker`, `cluster` (initial fill) | `cluster` `tumbleBoard` events |
| Implementation | `createReelForSpinning` — one `Tween` on `reelY`, symbols positioned as `reelY + (i+0.5)·h` [1] | `createReelForCascading` — one `Tween` **per symbol** on `symbolY` [3] | `TumbleBoard.svelte` — per-symbol `Tween`, fixed-duration collapse [5] |
| Reel-strip continuity | required (padding strip wraps: `paddingRawReel[index % length]`) | none — each cell is independent | none |
| Motion axis | continuous scroll | discrete fall | discrete fall |
| Stagger source | **distance** (`paddingSize` accumulator) | **time** (`reelFallInDelay × multiplier`) | **time** (fixed 200 ms per collapse) |
| Per-reel/column stagger | 240–252 ms `[DERIVED]` | 100 ms `[DERIVED]` | n/a (whole board moves) |
| Per-row stagger | none (whole strip moves) | 30 ms × (rows − row) `[MEASURED]` | none in reference |
| Overshoot | 0.30 cell, `sineOut`, 240 ms | 0.50 cell cushion, `backOut`, 267 ms | `backOut` on a 200 ms collapse |
| Blur | yes (whole strip) | yes during fall | typically **no** — fall is too short |
| Board time (5 wide) | **1 599 ms** | **1 077 ms** (ways) `[DERIVED]` | **~750 ms per tumble** `[DERIVED]` |
| Turbo board time | 161 ms | 161–173 ms | see §15 |
| Best for | line/ways games, anticipation teases, "reel 4 slows down" | scatter-pay, cluster, grids ≥6 wide, Megaways-style variable heights | scatter-pay with chain reactions, multiplier accumulation |
| Signature tell | continuous blur band + staggered stops L→R | column-by-column *thunk*, no blur band between columns | pop → gap → drop, repeating and **accelerating** |

**Model B is the reason 6- and 7-wide grids are playable.** A 7-wide strip game at 240 ms stagger takes 2.08 s to stop; the same grid as drop-in cells at 100 ms takes 1.31 s and reads faster still because each column resolves in ~450 ms of visible motion instead of 1 200 ms.

---

## 15. Tumble / cascade — the exact cadence, and the acceleration nobody implements

### 15.1 Stake Engine reference cadence `[MEASURED]` [5][10]

One `tumbleBoard` book event expands to four awaited sub-events [5]:

| Step | Emitter event | Mechanism | Duration |
|---|---|---|---|
| 1 | `tumbleBoardInit` | build adding-board + base-board | 0 ms (synchronous) |
| 2 | `tumbleBoardExplode` | set `symbolState='explosion'`, await spine `complete` | **533 ms = 32 f** (`explosion.json`, `explosion` animation) `[MEASURED]`[10] |
| 3 | `tumbleBoardRemoveExploded` | array `filter` | **0 ms** |
| 4 | `tumbleBoardSlideDown` | `symbolY.set(targetY, { duration: 200, easing: backOut })` for **every** displaced symbol in parallel | **200 ms = 12 f**, `backOut` s = 1.70158 `[MEASURED]`[5] |
| 4b | per-symbol land | `symbolState='land'`, await `oncomplete` | sprite symbols: ~1 frame (`onMount` fires immediately in `SymbolSprite.svelte`); spine symbols (W, S, multipliers): `*_land` = **1.000 s = 60 f** `[MEASURED]`[10] |

**Reference tumble cycle (plain symbols): 533 + 0 + 200 + ~17 = ≈750 ms = 45 f.**

Critical structural facts in the reference implementation:
- The collapse is a **fixed 200 ms regardless of fall distance** — a symbol dropping 1 row and a symbol dropping 5 rows take the same time, so the board settles as one plane. This is deliberate and correct; per-distance timing makes a cascade look like falling rocks, not a game board.
- The collapse uses `backOut` → the whole board overshoots by **10.0 % of each symbol's fall distance** and returns. A 1-row fall on an 80 px cell overshoots 8.0 px; a 5-row fall overshoots 40 px `[DERIVED]`. That distance-proportional overshoot is what gives the "settling gravel" texture.
- **There is no acceleration across successive tumbles.** Tumble 1 and tumble 9 take exactly the same 750 ms. This is the single biggest divergence from the Pragmatic / Hacksaw feel and the thing that makes a home-built cascade feel flat.

### 15.2 The acceleration signature (Pragmatic / Hacksaw)

`[OBSERVED]` + `[ESTIMATE]`. No provider publishes these numbers; the model below is my construction, tuned to reproduce the felt cadence of a long Sweet Bonanza / Sugar Rush / Le Bandit chain, where the first tumble is deliberate and by tumble 6–7 the board is chattering.

```
scale(n) = max(tumbleCadenceFloor, tumbleCadenceRatio ^ n)      // n = 0-indexed tumble number
removeMs(n)   = tumbleRemoveBaseMs   * scale(n)
collapseMs(n) = tumbleCollapseBaseMs * scale(n)
dropMs(n)     = tumbleDropBaseMs     * scale(n)
cushionMs(n)  = tumbleCushionBaseMs  * scale(n)
rowStaggerMs(n) = tumbleRowStaggerBaseMs * scale(n)
```

Recommended constants: `tumbleRemoveBaseMs 300`, `tumbleCollapseBaseMs 170`, `tumbleDropBaseMs 150`, `tumbleCushionBaseMs 110`, `tumbleRowStaggerBaseMs 28`, `tumbleCadenceRatio 0.87`, `tumbleCadenceFloor 0.45`.

| Tumble n | scale | remove | collapse | drop | cushion | row span (5 rows) | **cycle** | frames @60 | cumulative | tumbles/s |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 1.000 | 300 | 170 | 150 | 110 | 140 | **730 ms** | 43.8 f | 0.73 s | 1.37 |
| 1 | 0.870 | 261 | 148 | 130 | 96 | 122 | **635 ms** | 38.1 f | 1.37 s | 1.57 |
| 2 | 0.757 | 227 | 129 | 114 | 83 | 106 | **553 ms** | 33.2 f | 1.92 s | 1.81 |
| 3 | 0.659 | 198 | 112 | 99 | 72 | 92 | **481 ms** | 28.8 f | 2.40 s | 2.08 |
| 4 | 0.573 | 172 | 97 | 86 | 63 | 80 | **418 ms** | 25.1 f | 2.82 s | 2.39 |
| 5 | 0.498 | 150 | 85 | 75 | 55 | 70 | **364 ms** | 21.8 f | 3.18 s | 2.75 |
| 6 | 0.450 (floor) | 135 | 76.5 | 67.5 | 49.5 | 63 | **328.5 ms** | 19.7 f | 3.51 s | 3.04 |
| 7+ | 0.450 | 135 | 76.5 | 67.5 | 49.5 | 63 | **328.5 ms** | 19.7 f | +0.33 s each | 3.04 |

Ratio sensitivity (cycle ms at each n, base 730 ms, floor 0.45) `[DERIVED]`:

| ratio | n=0 | n=1 | n=2 | n=3 | n=4 | n=5 | n=6 | n=7 | floor reached at n= |
|---|---|---|---|---|---|---|---|---|---|
| 0.80 | 730 | 584 | 467 | 374 | 329 | 329 | 329 | 329 | 4 |
| 0.85 | 730 | 621 | 527 | 448 | 381 | 329 | 329 | 329 | 5 |
| **0.87** | **730** | **635** | **553** | **481** | **418** | **364** | **329** | **329** | **6** |
| 0.92 | 730 | 672 | 618 | 568 | 523 | 481 | 442 | 407 | 10 |

Floor cycle = 730 × 0.45 = **328.5 ms**, written as 329 throughout. (The per-component breakdown in the table above rounds each of remove/collapse/drop/cushion independently and sums to 328–329; use 328.5 in code, not the rounded parts.)

- ratio **0.80** hits the floor by tumble 4 — reads as *panicked*, good for a max-win chain, bad as a default.
- ratio **0.92** barely accelerates — reads as *no acceleration at all* below ~8 tumbles.
- ratio **0.85–0.88** is the band that reads as "this one is going somewhere".

Additional rules that make the acceleration legible `[ESTIMATE]`:
1. **Pitch the tumble SFX with the cadence**: +1 semitone per tumble, capped at +7 (a fifth). Ratio 0.87 in time ≈ 2.4 semitones/tumble in the visual domain, so a 1-semitone audio step reads as *lagging behind* the visuals, which is the desired "the game is running away from you" effect.
2. **Never accelerate the multiplier reveal.** If a global multiplier ticks up per tumble, hold its animation at a fixed 433 ms (`multiframe.json / increment` = 0.433 s = 26 f `[MEASURED]`[10]) so the one element that carries value keeps a constant, readable beat while everything else speeds up.
3. **Reset `n` to 0 on every new base spin**, not on every free spin.
4. Turbo: apply the same ladder with `scale(n) × 0.45` and `rowStagger = 0` → **328.5 ms** first tumble, **147.8 ms** floor (= 730 × 0.45 × 0.45).

### 15.3 Refill drop — where the new symbols come from

Reference behaviour [5]: `initTumbleBoardAdding` places the new symbols at `getSymbolY(symbolIndex − 1 − addingReel.length)` — i.e. stacked **above** the visible board, one column-block up, then the same 200 ms `backOut` slide brings the whole column (survivors + new) down together. Survivors and refills are **not** animated separately. Doing them separately (survivors collapse, *then* refills drop) costs an extra 150–250 ms per tumble and is the most common reason a home-built cascade feels sluggish.

---

## 16. Comparison table

### 16.1 Ground truth (measured / derived — safe to build against)

| Game / build | Studio | Year | Grid | Reel model | Stop stagger | Total spin, normal | Total spin, turbo | Confidence |
|---|---|---|---|---|---|---|---|---|
| `lines` reference | Stake Engine (open source) | 2025 | 5×3 | Strip | **240.0 ms** | **1 599 ms** reel phase / ≈2 479 ms cycle | **161.2 ms** | `[MEASURED]`+`[DERIVED]` [1][2] |
| `price` reference | Stake Engine | 2025 | 5×5 | Strip | **252.0 ms** | **1 604 ms** reel phase | **156.9 ms** | `[MEASURED]`+`[DERIVED]` [2] |
| `ways` reference | Stake Engine | 2025 | 5×3 | Drop-in | **100.0 ms** | **1 077 ms** | **172.9 ms** | `[MEASURED]`+`[DERIVED]` [3][4] |
| `scatter` reference | Stake Engine | 2025 | 6×5 | Drop-in | **100.0 ms** | **1 205 ms** | **172.6 ms** | `[MEASURED]`+`[DERIVED]` [3][4] |
| `cluster` reference | Stake Engine | 2025 | 7×7 | Drop-in + tumble | **100.0 ms** | **1 310 ms** + 750 ms/tumble | **161.0 ms** | `[MEASURED]`+`[DERIVED]` [3][4][5] |
| `number-picker` reference | Stake Engine | 2025 | 5×3 | Drop-in | 100.0 ms | 1 077 ms | 172.9 ms | `[DERIVED]` [4] |
| PixiJS official `slots` demo | PixiJS | v8.x | 5×3 | Strip (single ease-out) | **600 ms** | **2 500–4 900 ms** (+0–1 200 ms random) | n/a | `[MEASURED]` [12] |
| Hyperplay-class cycle | Pragmatic Play | 2025 | any | reels not drawn | 0 | n/a | **857 ms full cycle** | `[MEASURED]` [17] |
| Traditional baseline | industry | — | — | — | — | **3 000–4 000 ms cycle** | — | `[MEASURED]` [17] |
| Stakelogic audited titles | Stakelogic | 2021–2025 | various | strip | — | **1 825–2 499 ms cycle** (16 titles, non-compliant) | — | `[MEASURED]` [16] |

**Every strip-reel figure above is reproducible from three constants.** Full derivation, so a future session can re-derive rather than trust:

```
stagger      = reelLength × reelPaddingMultiplierNormal × cellPx / reelSpinSpeed
stage2       = (reelLength × cellPx + reelBounceSizeMulti × cellPx) / reelSpinSpeedBeforeBounce
settle       = reelBounceSizeMulti × cellPx / reelBounceBackSpeed
reel0Settled = stagger + stage2 + settle
boardSettled = reel0Settled + stagger × (reelCount − 1)
turboPhase   = (reelLength × cellPx + 0.05 × cellPx) / 5 + 0.05 × cellPx / 0.15
```

| Game | reelLength | cellPx | stagger | stage2 | settle | reel0 settled | board (5 reels) | turbo phase |
|---|---|---|---|---|---|---|---|---|
| `lines` | 5 | 120 | 240.00 | 159.00 | 240.00 | 639.00 | **1 599.00 ms** | **161.20 ms** |
| `price` | 7 | 90 | 252.00 | 164.25 | 180.00 | 596.25 | **1 604.25 ms** | **156.90 ms** |

A previous revision of this document carried **1 613 ms / 164.1 ms** for `price`. Those values are not reproducible from any combination of the `[MEASURED]` constants and have been replaced by the derivation above. If a future session reads `price/constants.ts` directly and finds a `reelLength` other than 7 or a `reelPaddingMultiplierNormal` other than 1.2, re-derive rather than restoring the old numbers.

### 16.2 Commercial titles — facts sourced, timings estimated

Release year, grid, mechanic, RTP and max win are `[MEASURED]` from published reviews. **Stagger and spin totals in this table are `[ESTIMATE]`** — I have no frame-counted measurement of any commercial title and will not fabricate one. Use §16.1 for build values.

| Game | Studio | Year | Grid | Reel model | RTP | Max win | Stop stagger | Total spin normal | Total spin turbo |
|---|---|---|---|---|---|---|---|---|---|
| Sweet Bonanza 1000 | Pragmatic Play | **2024-06-02** [19] | 6×5 | **Tumble** [19] | 96.53 / 95.52 / 94.51 % [19] | 25 000× [19] | n/a (grid drop) | ≈2 400 ms `[ESTIMATE]` | ≈900–1 100 ms `[ESTIMATE]` |
| Gates of Olympus 1000 | Pragmatic Play | 2024 `[ESTIMATE]` — no review read | 6×5 `[ESTIMATE]` | Tumble | not sourced | 15 000× `[ESTIMATE]` — **no source read; [19] is the Sweet Bonanza 1000 review and does not cover this title** | n/a (grid drop) | ≈2 400 ms `[ESTIMATE]` | ≈900–1 100 ms `[ESTIMATE]` |
| Mental 2 | Nolimit City | **2025-03-25** [20] | 3-2-3-2-3, 108 ways | Strip (variable heights) [20] | 96.06 / 95.23 / 94.04 / 92.02 / 84.01 % [20] | 99 999× [20] | ≈180–220 ms `[ESTIMATE]` | ≈2 600 ms `[ESTIMATE]` | ≈700 ms `[ESTIMATE]` |
| Max Win Machine | Hacksaw Gaming | **2026-08-06** [21] | 3 reels, 1 line [21]; **row count not stated in [21]** | **Strip** [21] | 96.22 / 94.28 / 92.20 % [21] | 10 000× [21] | ≈400–500 ms `[ESTIMATE]` | ≈2 000–3 000 ms `[OBSERVED]` [25] | ≈1 000 ms `[OBSERVED]` [25] |
| Hacksaw catalogue (general) | Hacksaw Gaming | 2021–2026 | various | mixed | — | — | — | **3 000–5 000 ms** `[OBSERVED]` [25] | **≈1 000 ms** `[OBSERVED]` [25] |

---

## 17. Frame-count conversion reference

Every key duration in this document, in frames, at three refresh rates. `[DERIVED]`

| Duration | @30 fps | **@60 fps** | @120 fps | What it is |
|---|---|---|---|---|
| 16.7 ms | 0.5 f | **1 f** | 2 f | press → first motion budget |
| 30 ms | 0.9 f | **1.8 f** | 3.6 f | cascade per-row stagger |
| 40 ms | 1.2 f | **2.4 f** | 4.8 f | turbo bounce settle |
| 100 ms | 3 f | **6 f** | 12 f | cascade per-column stagger |
| 120 ms | 3.6 f | **7.2 f** | 14.4 f | turbo wind-up cycle |
| 145 ms | 4.4 f | **8.7 f** | 17.4 f | `reelSpinDelay` per-reel start |
| 150 ms | 4.5 f | **9 f** | 18 f | double-press window |
| 159 ms | 4.8 f | **9.5 f** | 19.1 f | stage-2 run-in |
| 161 ms | 4.8 f | **9.7 f** | 19.3 f | full turbo reel phase |
| 200 ms | 6 f | **12 f** | 24 f | tumble collapse; steady loop cycle |
| 240 ms | 7.2 f | **14.4 f** | 28.8 f | reel stop stagger; bounce settle |
| 267 ms | 8 f | **16 f** | 32 f | drop-in cushion |
| 300 ms | 9 f | **18 f** | 36 f | wind-up; post-count-up tail |
| 399 ms | 12 f | **23.9 f** | 47.9 f | reel 0 contact |
| 433 ms | 13 f | **26 f** | 52 f | multiplier increment spine |
| 500 ms | 15 f | **30 f** | 60 f | scatter land spine |
| 533 ms | 16 f | **32 f** | 64 f | tumble explosion spine |
| 639 ms | 19.2 f | **38.3 f** | 76.7 f | reel 0 settled |
| 667 ms | 20 f | **40 f** | 80 f | anticipation out |
| 750 ms | 22.5 f | **45 f** | 90 f | one reference tumble |
| 1 000 ms | 30 f | **60 f** | 120 f | symbol land spine; anticipation SFX fade |
| 1 333 ms | 40 f | **80 f** | 160 f | anticipation intro/loop |
| 1 599 ms | 48 f | **95.9 f** | 191.9 f | full 5-reel stop sequence |
| 1 667 ms | 50 f | **100 f** | 200 f | screen transition spine |
| 2 000 ms | 60 f | **120 f** | 240 f | symbol win spine; anticipation extra reel time |
| 2 479 ms | 74.4 f | **148.7 f** | 297.5 f | full no-win cycle |
| 2 500 ms | 75 f | **150 f** | 300 f | UKGC RTS 14D floor |

**Frame-rate independence:** Svelte's `Tween` (which the Stake SDK uses everywhere) is **time-parameterised**, so all reel motion is frame-rate independent — the same build looks identical at 30, 60 and 120 Hz. The PixiJS demo's blur is **not** (`blurY = (position − previousPosition) × 8` with no `deltaMS` term, and the source comments say so [12]). If you copy the Pixi blur pattern, multiply by `ticker.deltaMS / 16.667` or your blur doubles on a 120 Hz display.

---

## 18. Win presentation durations (they own the rest of the cycle)

`[MEASURED]` from `winLevelMap.ts` [9] — this is the count-up tween duration, and after it `Win.svelte` waits a further **300 ms** before completing [9].

| Level | Alias | Type | Text | `presentDuration` | Frames @60 | Turbo-scaled? |
|---|---|---|---|---|---|---|
| 1 | zero | small | — | **0 ms** | 0 | — |
| 2 | standard | small | — | **600 ms** | 36 f | **no** |
| 3 | small | small | — | **1 000 ms** | 60 f | **no** |
| 4 | nice | medium | — | **1 500 ms** | 90 f | **no** |
| 5 | substantial | medium | — | **2 000 ms** | 120 f | **no** |
| 6 | big | big | BIG WIN | **6 000 ms** | 360 f | **no** |
| 7 | superwin | big | SUPER WIN | **18 000 ms** | 1 080 f | **no** |
| 8 | mega | big | MEGA WIN | **20 000 ms** | 1 200 f | **no** |
| 9 | epic | big | EPIC WIN! | **26 000 ms** | 1 560 f | **no** |
| 10 | max | big | MAX WIN | **32 000 ms** | 1 920 f | **no** |

Supporting spine durations `[MEASURED]`[10]: `big_win_intro` 1.333 s / 80 f, `mega_win_intro` 1.367 s / 82 f, `epic_win_intro` and `max_win_intro` 1.667 s / 100 f, all `*_idle` 12.000 s / 720 f (looped), all `*_exit` 0.467 s / 28 f.

**Full spine keyframe-maximum table** `[MEASURED]`[10] — every value carried in the `symbolAnimations` block of BUILD PARAMETERS, listed here so each one is traceable to an asset rather than appearing only in the JSON:

| Animation | Seconds | Frames @60 |
|---|---|---|
| `*_land` (symbol) | 1.000 | 60 f |
| `*_win` (symbol) | 2.000 | 120 f |
| `scatter_land` | 0.500 | 30 f |
| `scatter_win` | 1.967 | 118 f |
| `explosion` | 0.533 | 32 f |
| `multiframe / increment` | 0.433 | 26 f |
| `multiframe / reset` | 1.000 | 60 f |
| `anticipation_intro`, `anticipation_loop` | 1.333 | 80 f |
| `anticipation_out` | 0.667 | 40 f |
| `reelhouse_glow_start` | 0.500 | 30 f |
| `reelhouse_glow_idle` (looped) | 1.000 | 60 f |
| `reelhouse_glow_exit` | 0.500 | 30 f |
| `cluster_win` | 1.200 | 72 f |
| `cluster_multi_win` | 2.533 | 152 f |
| screen transition | 1.667 | 100 f |

All resolve to exact 60ths of a second, confirming 60 fps authoring (§ header).

The count-up is interruptible: `PressToContinue` → `finishCountUp()` → `interruptible.interrupt()` snaps to the final amount [9]. Under RTS 14E this is legal in GB because the result has already been communicated [13].

---

## 19. The tells — what makes a spin read as "animation demo" instead of "slot"

Ranked by how loudly each one gives the build away. Each row names the concrete number that fixes it.

| # | Tell | Fix (number) |
|---|---|---|
| 1 | All reels stop at once, or the stagger is jittery | Distance-driven stagger, **240 ms** (5 reels) / **192 ms** (6) / **480 ms** (3) |
| 2 | No overshoot on the stop | **0.30 cell** overshoot, **240 ms** `sineOut` settle |
| 3 | One long `ease-out` for the whole spin (the PixiJS demo pattern) | Split into wind-up 300 ms `backIn` / linear steady / 159 ms run-in / 240 ms settle |
| 4 | No backwards kick at spin start | `backIn` s = 1.70158 → **−60 px (0.5 cell) at 126 ms** |
| 5 | Stop SFX fires at settle-end instead of contact | Fire at `onSpinFinishing`, i.e. **240 ms earlier** |
| 6 | Reels wait for the network before moving | Start `preSpin` **before** the bet request; loop at 200 ms/cycle until the response lands |
| 7 | Turbo just multiplies the duration | Turbo must **delete** stagger (→0 ms) and cut overshoot 0.30 → **0.05 cell** |
| 8 | Blur always on, or blurred in X | Gate at **31 px/frame**, blur **Y only**, clamp ≤14 px |
| 9 | Tumbles run at a constant cadence | Ratio **0.87** per tumble, floor **0.45**, 730 ms → 329 ms by tumble 6 |
| 10 | Cascade collapse timed per fall distance | **Fixed 200 ms** for every symbol, `backOut` s = 1.70158 |
| 11 | Anticipation is a 300 ms flare | Add **2 000 ms** of real reel travel (strip) or **1 440 ms** of hold (drop-in), and lock the stop button |
| 12 | Slam stop has a wind-down | Abort the tween at **0 ms**, settle in **40 ms** |
| 13 | Win count-up speeds up in turbo | Leave `presentDuration` alone; scale spines to `timeScale = 2` only |
| 14 | 3-reel game uses 5-reel stagger | 3-reel wants **≈480 ms** stagger, not 240 ms |

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "meta": {
    "fpsAssumption": 60,
    "frameMs": 16.667,
    "unitsNote": "all *Speed values are px/ms; all *Ms values are milliseconds; cell fractions are multiples of cellHeightPx",
    "primarySource": "StakeEngine/web-sdk @1843d60 (open source)"
  },

  "layout": {
    "cellHeightPx": 120,
    "cellWidthPx": 120,
    "reelCount": 5,
    "visibleRows": 3,
    "reelArrayLength": 5,
    "reelPaddingTopCells": 1,
    "reelPaddingBottomCells": 1,
    "symbolHeightInCells": 1,
    "referenceGames": {
      "lines":         { "grid": "5x3", "cellPx": 120, "reelLength": 5, "model": "strip" },
      "price":         { "grid": "5x5", "cellPx": 90,  "reelLength": 7, "model": "strip" },
      "ways":          { "grid": "5x3", "cellPx": 120, "reelLength": 4, "model": "dropIn" },
      "scatter":       { "grid": "6x5", "cellPx": 100, "reelLength": 6, "model": "dropIn" },
      "cluster":       { "grid": "7x7", "cellPx": 80,  "reelLength": 9, "model": "dropIn+tumble" },
      "number-picker": { "grid": "5x3", "cellPx": 120, "reelLength": 4, "model": "dropIn" }
    },
    "referenceGamesNote": "reelLength for dropIn games is inferred from paddingSize/reelLength ratios in §7.4 (cluster) and from board-settle reconciliation (ways/scatter); only cluster's 9 is arithmetically pinned"
  },

  "pressLatency": {
    "pressToFirstMotionMaxMs": 16.7,
    "doublePressWindowMs": 150,
    "startBetRequestAfterPreSpinStart": true,
    "perceivedInstantaneousMaxMs": 100,
    "flowPreservedMaxMs": 1000,
    "perceptionSource": "Miller 1968 / Nielsen — general HCI, not slot-specific"
  },

  "spinUp": {
    "windUpEasing": "backIn",
    "backInOvershootConstantS": 1.70158,
    "windUpKickBackFractionOfTravel": -0.09999,
    "windUpKickBackCells": -0.5,
    "windUpKickBackPx": -60,
    "windUpKickBackPeakAtT": 0.4199,
    "windUpKickBackPeakMs": 126,
    "windUpDistancePx": 600,
    "windUpDurationMs": 300,
    "windUpDurationMsTurbo": 120,
    "windUpKickBackPxTurbo": 0,
    "windUpEasingTurbo": "linear",
    "reelStartStaggerMs": 145,
    "reelStartStaggerMsTurbo": 0,
    "price": {
      "windUpDistancePx": 630,
      "windUpDurationMs": 315,
      "windUpKickBackPx": -63,
      "windUpKickBackCells": -0.7,
      "windUpKickBackPeakMs": 132,
      "windUpDurationMsTurbo": 126
    },
    "alternativeRampModelEstimate": {
      "formula": "v(t) = vMax * (1 - exp(-t / tau))",
      "tauMs": 55,
      "reaches95PctAtMs": 165,
      "reaches95PctAtFrames60": 9.9,
      "precedingKickBackMs": 100,
      "precedingKickBackCellsRange": [0.4, 0.6],
      "confidence": "ESTIMATE"
    }
  },

  "steadyState": {
    "reelPreSpinSpeedPxPerMs": 2,
    "reelSpinSpeedPxPerMs": 3,
    "reelSpinSpeedBeforeBouncePxPerMs": 4,
    "reelBounceBackSpeedPxPerMs": 0.15,
    "reelSpinSpeedPxPerMsTurbo": 5,
    "reelPreSpinSpeedPxPerMsTurbo": 5,
    "stage2SpeedRule": "max(reelSpinSpeed, reelSpinSpeedBeforeBounce)",
    "steadyCellsPerSecond": 25.0,
    "steadySymbolsPerSecond": 25.0,
    "steadyPxPerFrame60": 50.0,
    "turboCellsPerSecond": 41.67,
    "turboPxPerFrame60": 83.3,
    "loopCycleMs": 200,
    "loopCycleMsTurbo": 120,
    "dwellPerCellMs": 40.0,
    "dwellPerCellFrames60": 2.4,
    "dwellPerCellMsTurbo": 24.0,
    "dwellPerCellFrames60Turbo": 1.44,
    "dwellPerCellMsAtBlurOnset": 64.5,
    "dwellPerCellMsCascadeFall": 22.9,
    "dwellPerCellFrames60CascadeFall": 1.37,
    "symbolsPerSecondFormula": "cellsPerSecond / symbolHeightInCells",
    "symbolsPerSecond2CellStack": 12.5,
    "symbolsPerSecond3CellStack": 8.33,
    "perGameCellsPerSecond": {
      "lines_windUp": 16.67, "lines_steady": 25.0, "lines_runIn": 33.33,
      "lines_bounceBack": 1.25, "lines_turbo": 41.67,
      "price_steady": 33.33, "price_turbo": 55.56,
      "cluster_fall": 43.75, "cluster_turboFall": 87.5,
      "ways_fall": 29.17
    },
    "perGamePxPerFrame60": {
      "lines_windUp": 33.3, "lines_steady": 50.0, "lines_runIn": 66.7,
      "lines_bounceBack": 2.5, "lines_turbo": 83.3,
      "cluster_fall": 58.3, "cluster_turboFall": 116.7
    }
  },

  "motionBlur": {
    "motionBlurOnsetPxPerFrame": 31,
    "motionBlurOnsetPxPerMs": 1.86,
    "motionBlurOnsetCellsPerSecond": 15.5,
    "motionBlurOnsetCellsPerFrame120pxCell": 0.258,
    "motionBlurOnsetDwellFramesPerCell": 3.87,
    "blurPxFormula": "clamp((pxPerFrame - 31) * 0.10, 0, 14)",
    "blurPxAtSteady": 1.9,
    "blurPxAtTurbo": 5.2,
    "blurAxis": "Y",
    "blurMaxPx": 14,
    "blurOnByPhase": {
      "bounceBack_2.5pxf": false, "cascadeCushion_2.5pxf": false,
      "windUp_33.3pxf": true, "steady_50pxf": true, "runIn_66.7pxf": true,
      "turbo_83.3pxf": true, "cascadeFall_58.3pxf": true
    },
    "aliasingRiskBandFramesPerCell": [1.0, 2.0],
    "aliasingRiskBandConfidence": "ESTIMATE",
    "pixiDemoBlurFormula": "blurY = (positionSymbols - prevPositionSymbols) * 8",
    "pixiDemoBlurPxPerFrameCoefficient": 0.0533,
    "pixiDemoCellPx": 150,
    "mustNormaliseByDeltaMs": true,
    "motionBlurVelocityHasNoConsumerInShippedTree": true
  },

  "stopSequence": {
    "reelStopStaggerMs": 240,
    "reelStopStaggerMsPolicyAConstant": 240,
    "reelStopStaggerMsByReelCountPolicyB": { "3": 480.5, "4": 320.3, "5": 240.3, "6": 192.2, "7": 160.2 },
    "policyBTotalBoardMs": 1600,
    "policyBFormula": "stagger = (1600 - 639) / (reelCount - 1)",
    "reelStopStaggerModel": "distance",
    "staggerFormula": "reelLength * reelPaddingMultiplierNormal * cellPx / reelSpinSpeed",
    "reelPaddingMultiplierNormal": 1.2,
    "reelPaddingMultiplierAnticipated": 10,
    "stagePaddingStepSymbols": 6.0,
    "paddingSymbolsByReel": [6.0, 12.0, 18.0, 24.0, 30.0],
    "stage1RunOutMsByReel": [240.0, 480.0, 720.0, 960.0, 1200.0],
    "runInDurationMs": 159,
    "runInDistancePx": 636,
    "runInDistanceFormula": "reelLength * cellPx + reelBounceSizeMulti * cellPx",
    "contactMsByReel": [399.0, 639.0, 879.0, 1119.0, 1359.0],
    "settledMsByReel": [639.0, 879.0, 1119.0, 1359.0, 1599.0],
    "reel0ContactMs": 399,
    "reel0SettledMs": 639,
    "boardSettledMs": 1599,
    "boardSettledMsByReelCountPolicyA": { "3": 1119, "4": 1359, "5": 1599, "6": 1839, "7": 2079 },
    "phaseLockIdentity": "stagger == bounceSettle == 240ms, therefore settled(i) == contact(i+1)",
    "phaseLockIntentUnconfirmed": true,
    "reelStopSfxAtContactNotSettle": true,
    "reelStopSfxFiresMsBeforeSettle": 240,
    "designStaggerFloorMs": 120,
    "designStaggerCeilingMs": 520,
    "targetStaggerBandMs5to6Reels": [160, 280],
    "targetStaggerBandMs3Reels": [380, 520],
    "designStaggerBandsConfidence": "ESTIMATE",
    "price": {
      "reelStopStaggerMs": 252.0,
      "runInDurationMs": 164.25,
      "reel0SettledMs": 596.25,
      "boardSettledMs": 1604.25
    }
  },

  "bounce": {
    "reelBounceSizeMultiCells": 0.30,
    "reelBounceSizeMultiCellsTurbo": 0.05,
    "reelBounceAmplitudePx": 36,
    "reelBounceSettleMs": 240,
    "reelBounceSettleMsTurbo": 40,
    "reelBounceEasing": "sineOut",
    "reelBounceOscillates": false,
    "sineOutFormula": "sin(t * PI / 2)",
    "sineOutInitialVelocityPxPerMs": 0.236,
    "sineOutInitialVsAverageVelocityRatio": 1.5708,
    "price": {
      "reelBounceAmplitudePx": 27,
      "reelBounceSettleMs": 180,
      "reelBounceAmplitudePxTurbo": 4.5,
      "reelBounceSettleMsTurbo": 30
    }
  },

  "easings": {
    "backOutS": 1.70158,
    "backOutOvershootFraction": 0.10000,
    "backOutOvershootPeakAtT": 0.5801,
    "backInS": 1.70158,
    "backInUndershootFraction": -0.10000,
    "backInUndershootPeakAtT": 0.4199,
    "backOutOvershootByS": { "0.5": 0.00823, "1.0": 0.03704, "1.15": 0.04874, "1.2": 0.05289, "1.70158": 0.10000, "2.0": 0.13169, "3.0": 0.25000 },
    "recommendedReelBackOutS": 1.20,
    "elasticOutFormula": "sin(-13*PI*(t+1)/2) * pow(2, -10*t) + 1",
    "elasticOutFirstOvershoot": 0.36428,
    "elasticOutFirstOvershootAtT": 0.1378,
    "elasticOutExtrema": [
      { "t": 0.1378, "dev": 0.36428 },
      { "t": 0.2917, "dev": -0.12540 },
      { "t": 0.4455, "dev": 0.04317 },
      { "t": 0.5994, "dev": -0.01486 },
      { "t": 0.7532, "dev": 0.00512 },
      { "t": 0.9070, "dev": -0.00176 }
    ],
    "elasticOutAllowedOn": ["scatterLand", "wildLand", "multiplierPop"],
    "elasticOutForbiddenOn": ["reelStop"]
  },

  "turbo": {
    "turboReelStopStaggerMs": 0,
    "turboReelPaddingIncrement": 0,
    "turboReelPhaseMs": 161.2,
    "turboReelPhaseMsPrice": 156.9,
    "turboReelPhaseFormula": "(reelLength * cellPx + 0.05 * cellPx) / 5 + 0.05 * cellPx / 0.15",
    "turboVsNormalReelPhaseRatio": 0.101,
    "turboSpineTimeScale": 2,
    "turboWinCountUpScaled": false,
    "turboAnticipationPaddingReduced": false,
    "turboAnticipationIntroMs": 667,
    "turboCuts": ["windUpBackInEasing", "reelStartStaggerMs", "reelStopStaggerMs", "cascadeRowStagger", "cascadeColumnStagger"],
    "turboCompresses": ["reelSpinSpeed", "windUpSpeed", "bounceAmplitude", "spineTimeScale"],
    "speedTiers": {
      "normal":    { "cycleMsRange": [3000, 4000], "confidence": "MEASURED",  "gbLegal": true  },
      "quickSpin": { "cycleMsRange": [1800, 2500], "confidence": "ESTIMATE",  "gbLegal": false },
      "turboSpin": { "cycleMsRange": [1000, 1000], "confidence": "OBSERVED",  "gbLegal": false },
      "hyperPlay": { "cycleMsRange": [857, 857],   "confidence": "MEASURED",  "gbLegal": false }
    },
    "hyperPlayCycleMs": 857,
    "hyperPlaySpinsPerMinute": 70,
    "hyperPlayDrawsReels": false,
    "hyperPlayRemovesSfx": true,
    "hyperPlayMsBelowGbFloor": 1643
  },

  "slamStop": {
    "slamStopAbortLatencyMs": 0,
    "slamStopSettleMs": 40,
    "slamStopTotalMsRange": [40, 57],
    "slamStopTotalMs": 57,
    "slamStopSwitchesToTurboOptions": true,
    "slamStopDisablesButtonAfterFirstPress": true,
    "slamStopCancelsAutoplay": true,
    "slamStopBlockedByAnticipation": true,
    "engineMinSpinBeforeStopMs": 880,
    "engineMinSpinBeforeStopMsByReelCount": { "3": 590, "4": 735, "5": 880, "6": 1025, "7": 1170 },
    "engineMinSpinBeforeStopFormula": "reelStartStaggerMs * (reelCount - 1) + windUpDurationMs",
    "recommendedMinSpinBeforeStopMsByReelCount": { "3": 450, "4": 525, "5": 600, "6": 750, "7": 825 },
    "recommendedMinSpinBeforeStopConfidence": "ESTIMATE",
    "prohibitedInGreatBritain": true
  },

  "anticipation": {
    "anticipationExtraReelMsStrip": 2000,
    "anticipationExtraReelMsStripPrice": 2100,
    "anticipationExtraMsDropIn": 1440,
    "anticipationPaddingMultiplierStrip": 10,
    "anticipationPaddingMultiplierDropIn": 18,
    "anticipationExtraPaddingSymbolsLines": 50,
    "anticipationExtraPaddingSymbolsPrice": 70,
    "anticipationExtraPaddingSymbolsCluster": 162,
    "anticipationIntroMs": 1333,
    "anticipationLoopMs": 1333,
    "anticipationOutMs": 667,
    "anticipationSfxFadeInMs": 1000,
    "anticipationLocksStopButton": true,
    "anticipationTriggeredAtPrevReelContact": true,
    "anticipationTriggerMsFormula": "399 + 240 * prevReelIndex",
    "anticipationTriggerRateUnknown": true
  },

  "cascadeDropIn": {
    "symbolFallInSpeedPxPerMs": 3.5,
    "symbolFallOutSpeedPxPerMs": 3.5,
    "symbolFallInSpeedPxPerMsTurbo": 7,
    "symbolFallOutSpeedPxPerMsTurbo": 7,
    "symbolFallInIntervalMs": 30,
    "symbolFallOutIntervalMs": 20,
    "symbolFallInIntervalMsTurbo": 0,
    "symbolFallOutIntervalMsTurbo": 0,
    "symbolFallInBounceSizeMultiCells": 0.50,
    "symbolFallInBounceSizeMultiCellsTurbo": 0.25,
    "symbolFallInBounceSpeedPxPerMs": 0.15,
    "symbolFallInBounceSpeedPxPerMsTurbo": 0.30,
    "reelFallInDelayMs": 80,
    "reelFallOutDelayMs": 145,
    "reelPaddingMultiplierNormalCascade": 1.25,
    "columnStaggerMs": 100,
    "columnStaggerFormula": "reelFallInDelay * reelPaddingMultiplierNormalCascade",
    "columnWaitFormula": "reelFallInDelay * (paddingSize / reelLength - 1)  ->  100 * i + 20",
    "firstColumnWaitMs": 20,
    "columnWaitMsByIndex": [20, 120, 220, 320, 420, 520, 620],
    "maxInColumnDelayMsByVisibleRows": { "3": 120, "5": 180, "7": 240 },
    "maxInColumnDelayFormula": "symbolFallInInterval * (visibleRows + 1)",
    "visibleRowSpanMsByVisibleRows": { "3": 90, "5": 150, "7": 210 },
    "cascadeCushionEasing": "backOut",
    "cascadeCushionOvershootCells": 0.05,
    "cushionMsByCellPx": { "80": 266.7, "100": 333.3, "120": 400.0 },
    "cushionPctOfTravelTimeByCellPx": { "80": 59.3, "100": 66.0, "120": 74.5 },
    "cushionPctOfDistanceByCellPx": { "80": 5.9, "100": 7.7, "120": 11.1 },
    "cushionSpeedForConstant267msByCellPx": { "80": 0.15, "100": 0.187, "120": 0.225 },
    "dropMsByCellPx": { "80": 182.9, "100": 171.4, "120": 137.1 },
    "fallDistancePxByGame": { "cluster7x7_80": 680, "scatter6x5_100": 650, "ways5x3_120": 540 },
    "cushionPxByGame": { "cluster7x7_80": 40, "scatter6x5_100": 50, "ways5x3_120": 60 },
    "turboDropMsByGame": { "cluster7x7_80": 94.3, "scatter6x5_100": 89.3, "ways5x3_120": 72.9 },
    "turboCushionMsByGame": { "cluster7x7_80": 66.7, "scatter6x5_100": 83.3, "ways5x3_120": 100.0 },
    "paddingSizeByColumnCluster": [11.25, 22.50, 33.75, 45.00, 56.25, 67.50, 78.75],
    "fallInDelayMultiplierByColumnCluster": [0.25, 1.50, 2.75, 4.00, 5.25, 6.50, 7.75],
    "firstSymbolLandsMsByColumnCluster": [203, 303, 403, 503, 603, 703, 803],
    "boardSettledMs7Wide": 1310,
    "boardSettledMs6Wide": 1205,
    "boardSettledMs5Wide": 1077,
    "turboPhaseMs7Wide": 161.0,
    "turboPhaseMs6Wide": 172.6,
    "turboPhaseMs5Wide": 172.9,
    "columnSettledMsByIndexCluster": [710, 810, 910, 1010, 1110, 1210, 1310]
  },

  "tumble": {
    "referenceRemoveMs": 533,
    "referenceRemoveFrames60": 32,
    "referenceGapCollapseMs": 200,
    "referenceGapCollapseFrames60": 12,
    "referenceCollapseEasing": "backOut",
    "referenceCollapseOvershootFractionOfFallDistance": 0.10,
    "referenceCollapseIsFixedDurationRegardlessOfDistance": true,
    "referenceRefillFallsWithSurvivorsInSameTween": true,
    "referenceTumbleCycleMs": 750,
    "referenceTumbleCycleFrames60": 45,
    "referenceLandMsSprite": 17,
    "referenceLandMsSpine": 1000,
    "referenceHasNoAcceleration": true,
    "separateRefillPenaltyMsRange": [150, 250],

    "tumbleRemoveBaseMs": 300,
    "tumbleCollapseBaseMs": 170,
    "tumbleDropBaseMs": 150,
    "tumbleCushionBaseMs": 110,
    "tumbleRowStaggerBaseMs": 28,
    "tumbleCadenceRatio": 0.87,
    "tumbleCadenceFloor": 0.45,
    "tumbleScaleFormula": "max(tumbleCadenceFloor, pow(tumbleCadenceRatio, n))",
    "tumbleFloorCycleMs": 328.5,
    "tumbleCycleMsByIndex": [730, 635.1, 552.5, 480.7, 418.2, 363.8, 328.5, 328.5, 328.5, 328.5],
    "tumbleCycleFrames60ByIndex": [43.8, 38.1, 33.2, 28.8, 25.1, 21.8, 19.7, 19.7, 19.7, 19.7],
    "tumbleCumulativeSecByIndex": [0.73, 1.37, 1.92, 2.40, 2.82, 3.18, 3.51, 3.84, 4.17, 4.49],
    "tumblesPerSecondByIndex": [1.37, 1.57, 1.81, 2.08, 2.39, 2.75, 3.04, 3.04, 3.04, 3.04],
    "tumbleRowSpanMs5RowsByIndex": [140, 122, 106, 92, 80, 70, 63, 63, 63, 63],
    "tumbleRatioSensitivityCycleMs": {
      "0.80": [730, 584, 467, 374, 329, 329, 329, 329],
      "0.85": [730, 621, 527, 448, 381, 329, 329, 329],
      "0.87": [730, 635, 553, 481, 418, 364, 329, 329],
      "0.92": [730, 672, 618, 568, 523, 481, 442, 407]
    },
    "tumbleRatioRecommendedBand": [0.85, 0.88],
    "tumbleTurboScaleMultiplier": 0.45,
    "tumbleTurboFirstCycleMs": 328.5,
    "tumbleTurboFloorCycleMs": 147.8,
    "tumbleTurboRowStaggerMs": 0,
    "tumbleSfxSemitoneStepPerTumble": 1,
    "tumbleSfxSemitoneCap": 7,
    "tumbleVisualDomainSemitonesPerTumbleAtRatio087": 2.41,
    "tumbleMultiplierIncrementMsFixed": 433,
    "tumbleIndexResetsOnBaseSpin": true,
    "tumbleAccelerationModelConfidence": "ESTIMATE"
  },

  "cycle": {
    "cycleNoWinMs": 2479,
    "cycleNoWinFormula": "engineMinSpinBeforeStopMs (880) + boardSettledMs (1599)",
    "cycleTurboManualMsRange": [281, 401],
    "cycleTurboAutoplayMs": 161,
    "cycleSmallWinMs": 3380,
    "cycleSmallWinTurboMs": 1181,
    "cycleSmallWinTurboAutoplayMs": 1061,
    "cycleSlamStoppedMs": 57,
    "postCountUpTailMs": 300,
    "minGameCycleMsGB": 2500,
    "minGameCycleMsNonSlotCasinoGB": 5000,
    "referenceCycleShortfallVsGbFloorMs": 21,
    "rgsLatencyLIncludedInFigures": false,
    "rgsLatencyMaskedUpToMs": 880,
    "traditionalCycleMsRange": [3000, 4000],
    "traditionalSpinsPerMinuteRange": [15, 20]
  },

  "marketBenchmarks": {
    "hyperPlayCycleMs": 857,
    "hyperPlaySpinsPerMinute": 70,
    "traditionalCycleMsRange": [3000, 4000],
    "hacksawNormalCycleMsRange": [3000, 5000],
    "hacksawTurboCycleMs": 1000,
    "hacksawConfidence": "OBSERVED",
    "stakelogicAuditFastestCycleMs": 1970,
    "stakelogicAuditCycleMsRange": [1825, 2499],
    "stakelogicAuditTitleCount": 16,
    "stakelogicAuditShortfallSecondsRange": [0.001, 0.675],
    "stakelogicFineGBP": 122835,
    "pixiDemoStaggerMs": 600,
    "pixiDemoBaseMs": 2500,
    "pixiDemoBaseMsLastReel": 4900,
    "pixiDemoRandomExtraMsRange": [0, 1200],
    "pixiDemoEasing": "backOut(0.5)",
    "commercialTitleTimingsAreAllEstimates": true,
    "commercialEstimates": {
      "sweetBonanza1000":    { "normalMs": 2400, "turboMsRange": [900, 1100], "confidence": "ESTIMATE" },
      "gatesOfOlympus1000":  { "normalMs": 2400, "turboMsRange": [900, 1100], "confidence": "ESTIMATE" },
      "mental2":             { "normalMs": 2600, "turboMs": 700, "staggerMsRange": [180, 220], "confidence": "ESTIMATE" },
      "maxWinMachine":       { "normalMsRange": [2000, 3000], "turboMs": 1000, "staggerMsRange": [400, 500], "confidence": "ESTIMATE/OBSERVED" }
    }
  },

  "frameConversion": {
    "formula": "frames = ms / (1000 / fps)",
    "frameMsByFps": { "30": 33.333, "60": 16.667, "120": 8.333 },
    "keyDurationsMs": [16.7, 30, 40, 100, 120, 145, 150, 159, 161, 200, 240, 267, 300, 399, 433, 500, 533, 639, 667, 750, 1000, 1333, 1599, 1667, 2000, 2479, 2500],
    "tweensAreTimeParameterisedAndFrameRateIndependent": true,
    "pixiDemoBlurIsNotFrameRateIndependent": true
  },

  "perception": {
    "perceivedInstantaneousMaxMs": 100,
    "flowPreservedMaxMs": 1000,
    "attentionRetainedMaxMs": 10000,
    "auditoryFusionThresholdMs": [2, 3],
    "auditoryTemporalOrderThresholdMs": [20, 40],
    "clickTrainPitchFusionIoiMs": 33,
    "clickTrainPitchFusionRateHz": 30,
    "perceptionSourcesAreGeneralNotSlotSpecific": true,
    "designStaggerFloorMsIsNotAPerceptualFusionLimit": true
  },

  "winPresentation": {
    "winTierThresholdsAlias": ["zero", "standard", "small", "nice", "substantial", "big", "superwin", "mega", "epic", "max"],
    "winPresentDurationMs": [0, 600, 1000, 1500, 2000, 6000, 18000, 20000, 26000, 32000],
    "winPresentFrames60": [0, 36, 60, 90, 120, 360, 1080, 1200, 1560, 1920],
    "bigWinIntroMs": 1333,
    "megaWinIntroMs": 1367,
    "epicWinIntroMs": 1667,
    "maxWinIntroMs": 1667,
    "bigWinIdleLoopMs": 12000,
    "bigWinExitMs": 467,
    "countUpInterruptible": true
  },

  "symbolAnimations": {
    "symbolLandSpineMs": 1000,
    "symbolWinSpineMs": 2000,
    "scatterLandSpineMs": 500,
    "scatterWinSpineMs": 1967,
    "explosionSpineMs": 533,
    "multiplierIncrementSpineMs": 433,
    "multiplierResetSpineMs": 1000,
    "screenTransitionSpineMs": 1667,
    "reelhouseGlowStartMs": 500,
    "reelhouseGlowIdleMs": 1000,
    "reelhouseGlowExitMs": 500,
    "clusterWinSpineMs": 1200,
    "clusterMultiWinSpineMs": 2533,
    "spriteSymbolsCompleteImmediately": true
  },

  "regulatory": {
    "jurisdiction": "Great Britain only — no other regulator's speed rules are covered in this document",
    "rts14C_multiSlotPlayProhibited": true,
    "rts14C_verbatim": "The gambling system must not offer functionality which facilitates playing multiple slots games at the same time.",
    "rts14D_minGameCycleSecondsSlots": 2.5,
    "rts14D_minGameCycleMsSlots": 2500,
    "rts14D_verbatim": "It must be a minimum of 2.5 seconds from the time a game is started until the next game cycle can be commenced.",
    "rts14D_inForceFrom": "2021-10-31",
    "rts14E_playerLedSpinStopProhibited": true,
    "rts14E_verbatim": "The gambling system must not permit a customer to reduce the time until the result is presented.",
    "rts14E_namedProhibitedFeatures": ["turbo", "quickSpin", "slamStop"],
    "rts14E_inForceFrom": "2021-10-31",
    "rts14E_skipAllowedAfterResultCommunicated": true,
    "rts14F_mustNotCelebrateReturnLessThanOrEqualToStake": true,
    "rts14F_verbatim": "The gambling system must not celebrate a return which is less than or equal to the total stake gambled.",
    "rts14F_celebrationThresholdMultipleOfStake": 1.0,
    "rts14F_winTierForReturnAtOrBelowStake": "zero (presentDuration 0 ms)",
    "rts14F_inForceFrom": "2021-10-31",
    "rts14G_minGameCycleSecondsNonSlotCasino": 5.0,
    "rts14G_minGameCycleMsNonSlotCasino": 5000,
    "rts14G_inForceFrom": "2025-01-17",
    "auditedNonCompliantFastestCycleSeconds": 1.97,
    "auditedShortfallSecondsRange": [0.001, 0.675]
  }
}
```

---

## GAPS

- **`MOTION_BLUR_VELOCITY = 31` has no unit and no consumer.** It is declared in all six Stake reference games but `grep` finds zero references to it anywhere in the shipped tree, so I inferred px/frame from the fact that px/ms would make it unreachable (max speed in the SDK is 7 px/ms). **Settled by:** an earlier commit or an internal build that actually wires it into a `MotionBlurFilter`, or a `pixi-filters` `MotionBlurFilter` velocity value in a published Stake Engine game bundle.
- **No frame-counted measurement of any commercial title.** Every stagger/total for Pragmatic, Nolimit, Hacksaw, Push, Relax, Print and BTG in §16.2 is `[ESTIMATE]`. **Settled by:** recording a demo at 60 fps with a frame counter overlay (OBS + `ffmpeg -vf showinfo`) and counting frames between reel-stop SFX transients on the audio track — the audio transient is a cleaner marker than the visual settle.
- **Tumble acceleration is unverified.** No provider documents it, the Stake reference does not implement it, and I could not find a review or write-up that measures it. The ratio 0.87 / floor 0.45 model in §15.2 is my construction. **Settled by:** frame-counting the gap between successive symbol-pop transients in a long Sweet Bonanza / Sugar Rush 1000 / Le Bandit cascade chain and fitting an exponential.
- **Quick Spin (the middle Pragmatic tier) has no published timing.** Only Turbo and Hyperplay have numbers. **Settled by:** a Pragmatic game info screen or an operator integration doc that states the three tiers' cycle times.
- **Per-reel stop SFX pitch ladder.** The Stake SDK plays a single `sfx_reel_stop_1` for every reel with `forcePlay: !isTurbo` — no per-reel pitch shift, no scatter-count ladder except for scatters (`sfx_scatter_stop_1..5`). Whether commercial studios pitch the reel-stop click per reel index (and by how many cents) is unmeasured. **Settled by:** FFT of an isolated reel-stop sequence.
- **Megaways / variable-symbol-height stagger.** Nothing in the reference SDK handles reels whose symbol count changes per spin, which changes both cells/s → symbols/s and the natural stagger. **Settled by:** a BTG licensee integration spec or a Megaways title's game-info screen stating reel heights.
- **Mobile frame-rate policy.** The SDK sets no `maxFPS`; PixiJS runs on rAF. Whether commercial studios cap mobile at 30 fps for battery (and therefore halve the effective blur sampling) is unknown. **Settled by:** `ticker.maxFPS` in a shipped bundle, or a battery-saver toggle in a game's settings panel.
- **Real RGS round-trip latency `L`.** Every cycle figure in §13 excludes it. The pre-spin loop masks it up to one 200 ms cycle boundary, but turbo+autoplay exposes it fully. **Settled by:** timing `requestBet`/`requestEndRound` against a live Stake Engine RGS endpoint.
- **Anticipation trigger *rate*.** I have the anticipation *duration* exactly (2 000 ms strip / 1 440 ms drop-in) but not how often a modern title fires it (as a fraction of spins), which is what actually determines its felt cost per session. **Settled by:** a published math report giving the frequency of 2-scatter-then-tease states, or a large-N simulation off the Stake math-sdk.
- **Whether the 240 ms stagger ↔ 240 ms bounce phase-lock in §7.2 is intentional.** The arithmetic lines up exactly (`stage2 + bounce = 399 ms`, stagger `= 240 ms`, so reel *i*'s settle == reel *i+1*'s contact), but nothing in the source comments says so. **Settled by:** a Stake Engine design note or a change that breaks the identity.
- **`price` reel-phase totals were wrong in an earlier revision and are now derived, not read.** 1 613 ms / 164.1 ms were replaced by 1 604.25 ms / 156.9 ms in §16.1 because the old values cannot be produced from any stated constant. Both the old and new figures are `[DERIVED]`; neither was read from a running build. **Settled by:** reading `apps/price/src/game/constants.ts` for `reelLength` and `reelPaddingMultiplierNormal`, then re-deriving.
- **Turbo stage-2 speed is ambiguous in the source reading.** §10.1 lists `reelSpinSpeedBeforeBounce` as unchanged at 4 px/ms, but every turbo total in this document divides the full run-in distance by 5 px/ms, which is only correct if stage 2 uses `max(reelSpinSpeed, reelSpinSpeedBeforeBounce)`. The two readings differ by 0.3 ms on lines. **Settled by:** reading the `slideDown` speed selection in `createReelForSpinning.svelte.ts`.
- **The drop-in row-stagger row count is reconciled, not read.** §7.4's settle times require a maximum in-column delay of `30 ms × (visibleRows + 1)` — 240 ms for cluster's 7 rows. That `+1` is inferred from making the board-settle arithmetic close on all three drop-in games (ways 1 077, scatter 1 205, cluster 1 310), not from reading the loop bounds. **Settled by:** reading the `symbolFallInInterval` loop in `createReelForCascading.svelte.ts`.
- **`reelLength` for the drop-in games is inferred.** Only cluster's 9 is arithmetically pinned (from `paddingSize/reelLength` ratios). ways/scatter/number-picker values in `layout.referenceGames` are back-solved from board-settle totals. **Settled by:** reading each app's `constants.ts`.
- **No slot-specific press-latency perception study exists in the sources read.** §2 now uses the general HCI 100 ms threshold (Miller 1968 / Nielsen [27]). Whether a spin button — which is pressed thousands of times per session and carries money — has a tighter tolerance than a generic UI control is unmeasured. **Settled by:** a within-subject study varying press-to-motion latency against perceived responsiveness on a real slot client.
- **The 120 ms stagger floor is a design heuristic, not a perceptual limit.** The psychoacoustic numbers ([28]: 2–3 ms fusion, 20–40 ms order threshold, ~33 ms pitch fusion) are all far tighter, so nothing perceptual forces 120 ms. **Settled by:** an A/B on stagger values between 60 and 240 ms measuring whether players report the stop as one gesture or five.

---

## Sources

[1] StakeEngine/web-sdk — `packages/utils-slots/src/createReelForSpinning.svelte.ts`, `packages/utils-shared/interruptible.ts` — https://github.com/StakeEngine/web-sdk
[2] StakeEngine/web-sdk — `apps/lines/src/game/constants.ts`, `apps/price/src/game/constants.ts` — https://github.com/StakeEngine/web-sdk
[3] StakeEngine/web-sdk — `packages/utils-slots/src/createReelForCascading.svelte.ts`, `packages/utils-slots/src/types.ts` — https://github.com/StakeEngine/web-sdk
[4] StakeEngine/web-sdk — `apps/cluster/src/game/constants.ts`, `apps/ways/…`, `apps/scatter/…`, `apps/number-picker/…` — https://github.com/StakeEngine/web-sdk
[5] StakeEngine/web-sdk — `apps/cluster/src/components/TumbleBoard.svelte`, `apps/cluster/src/game/bookEventHandlerMap.ts` — https://github.com/StakeEngine/web-sdk
[6] StakeEngine/web-sdk — `packages/utils-slots/src/createEnhanceBoardSpin.ts`, `createEnhanceBoardPreSpin.ts`, `packages/utils-xstate/src/createPrimaryMachines.ts` — https://github.com/StakeEngine/web-sdk
[7] StakeEngine/web-sdk — `packages/state-shared/src/stateBet.svelte.ts` (`timeScale = isTurbo ? 2 : 1`) — https://github.com/StakeEngine/web-sdk
[8] StakeEngine/web-sdk — `packages/components-ui-pixi/src/components/ButtonBetProvider.svelte`, `ButtonTurbo.svelte`, `UiDoublePress.svelte` — https://github.com/StakeEngine/web-sdk
[9] StakeEngine/web-sdk — `apps/lines/src/game/winLevelMap.ts`, `apps/lines/src/components/Win.svelte`, `packages/components-pixi/src/components/WinCountUpProvider.svelte` — https://github.com/StakeEngine/web-sdk
[10] StakeEngine/web-sdk — Spine JSON keyframe maxima in `apps/{lines,cluster}/static/assets/spines/**/*.json` — https://github.com/StakeEngine/web-sdk
[11] Svelte easing source (`backIn`/`backOut` s = 1.70158, `elasticOut`, `sineOut`) — https://raw.githubusercontent.com/sveltejs/svelte/main/packages/svelte/src/easing/index.js
[12] PixiJS official "Slots" example (`time = 2500 + i*600 + extra*600`, `backout(0.5)`, `blurY = Δpos × 8`) — https://pixijs.com/examples/advanced/slots
[13] UK Gambling Commission — Online games design and reverse withdrawals: prohibiting player-led spin stop features (RTS 14E) — https://www.gamblingcommission.gov.uk/consultation-response/online-games-design-and-reverse-withdrawals/summary-of-responses-prohibiting-player-led-spin-stop-features
[14] UK Gambling Commission — Annex 1: summary of changes to RTS (14B–14F verbatim) — https://www.gamblingcommission.gov.uk/consultation-response/online-games-design-and-reverse-withdrawals/ogdrw-annex-1-summary-of-changes-to-rts
[15] UK Gambling Commission — Summer 2023 consultation response, Proposal 2: Speed of play (RTS 14G, 5 s, in force 17 Jan 2025) — https://www.gamblingcommission.gov.uk/consultation-response/summer-2023-consultation-proposed-changes-to-lccp-and-rts-consultation/proposal-2-speed-of-play
[16] Casino.com — Stakelogic to pay £122,835 after UK slot game speed breaches (1.97 s fastest cycle; 16 titles; 0.001–0.675 s shortfall) — https://www.casino.com/news/industry/stakelogic-to-pay-122835-after-uk-slot-game-speed-breaches/
[17] World Sports Betting — How Pragmatic Play Hyperplay works (70 spins/min; 15–20 spins/min baseline; removes reel/cascade/bonus animation and SFX) — https://sportsnews.worldsportsbetting.co.za/spina-wina/how-pragmatic-play-hyperplay-works/
[18] Stake Engine Math SDK documentation (book/event model: `reveal`, `tumbleBoard`, `winInfo`, `setWin`) — https://stakeengine.github.io/math-sdk/math_home/
[19] Bigwinboard — Sweet Bonanza 1000 (Pragmatic Play) review: 2024-06-02, 6×5, tumble, RTP 96.53/95.52/94.51 %, 25 000×, hit freq 1 in 2.33, buys 100×/500× — https://www.bigwinboard.com/sweet-bonanza-1000-pragmatic-play-slot-review/
[20] Bigwinboard — Mental 2 (Nolimit City) review: 2025-03-25, 3-2-3-2-3 / 108 ways, RTP 96.06 %…84.01 %, 99 999×, buys 100×–6 666× — https://www.bigwinboard.com/mental-2-nolimit-city-slot-review/
[21] Bigwinboard — Max Win Machine (Hacksaw Gaming) review: 2026-08-06, 3 reels / 1 line, strip reels, RTP 96.22 %, 10 000×, hit freq 7.5 % — https://www.bigwinboard.com/max-win-machine-hacksaw-gaming-slot-review/
[22] **LOW QUALITY — do not build against.** On: Yorkshire Magazine — The Slow Spin Effect: millisecond-level timing in slot animations (0–100 ms acceleration; 120 ms stagger gaps; 300–500 ms near-miss hold; 250–500 ms reveal pauses; 40 ms perceptual delta). General-interest lifestyle publication; no methodology, no game named, no measurement described. Retained only to mark that the "300–500 ms anticipation hold" claim exists in circulation — https://www.on-magazine.co.uk/stuff/gaming/how-millisecond-level-timing-in-slot-animations-shapes-player-emotion-and-perceived-luck/
[23] Wiggin LLP — Remote game design changes taking effect 17 January 2025 — https://www.wiggin.co.uk/insight/remote-game-design-changes-taking-effect-17-january-2025/
[24] MSport — Sweet Bonanza 1000 game guide (Turbo Spin / Quick Spin / Hyper Play tiers) — https://msportsupport.zendesk.com/hc/en-us/articles/40381975762327-SWEET-BONANZA-1000-GAME-GUIDE
[25] Clash of Slots — Hacksaw Gaming provider review ("Turbo button… increases the game pace from 3 to 5 seconds to around 1 second") — https://clashofslots.com/slots/hacksaw-gaming/
[26] StakeEngine/web-sdk README — package layout, `utils-slots`, task-breakdown pattern for `tumbleBoard` (Init / Explode / RemoveExploded / SlideDown) — https://github.com/StakeEngine/web-sdk
[27] Nielsen Norman Group — Response Time Limits (0.1 s = "about the limit for having the user feel that the system is reacting instantaneously"; 1 s = flow of thought preserved; 10 s = attention limit). Original source: Robert B. Miller, "Response time in man-computer conversational transactions", AFIPS Fall Joint Computer Conference 1968, vol. 33, pp. 267–277 — https://www.nngroup.com/articles/response-times-3-important-limits/
[28] Auditory temporal-resolution thresholds (fusion threshold 2–3 ms for non-simultaneity; temporal-order threshold ~20–40 ms; click trains above ~30/s, i.e. IOI < ~33 ms, heard as steady pitch rather than rhythm) — Pöppel, "Temporal mechanisms of the brain as fundamentals of communication"; corroborated by click-train IOI discrimination work at https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4264405/
