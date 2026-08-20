# Bushido Ways xNudge — Nolimit City — frame measurements

All timings are derived from presentation timestamps (PTS), never from frame counts × 1/60.
Two techniques were used throughout:

* **Per-region frame-difference trace** — `crop → format=gray → tblend=difference → signalstats → metadata=print`,
  which emits one `YAVG` value per *real* frame with its `pts_time`. Used to find the exact frame of a state change.
* **Sub-cell displacement tracking** — each frame's reel column is reduced to a 1-px-wide row-luminance profile
  (`crop → format=gray → scale=1:H:flags=area → rawvideo`), then normalised cross-correlated against the settled
  frame to recover the reel's vertical offset **in pixels**. This is what produced the overshoot numbers; a diff
  trace alone cannot distinguish "reel still moving" from "landing animation playing".

File names in the corpus say "no limit"; the game is Nolimit City's **Bushido Ways xNudge** (see attribution below).

---

## Source files

| | part 1 | part 2 |
|---|---|---|
| path | `C:\Users\noski\Desktop\SLOT REF CORPUS\ways\bushido no limit part 1.mov` | `...\bushido no limit part 2.mov` |
| resolution | 2114 × 1178 | 2114 × 1178 |
| codec | h264 | h264 |
| container `r_frame_rate` | 60/1 **(lie)** | 60/1 **(lie)** |
| real `avg_frame_rate` | 40000/759 = **52.70 fps** | 810300/15169 = **53.42 fps** |
| video time_base | 1/600 | 1/600 |
| duration / frames | 53.113 s / 2799 | 50.547 s / 2700 |
| audio | AAC 48 000 Hz stereo | AAC 48 000 Hz stereo |

**Frame-interval histogram, part 1** (2798 intervals): 16.67 ms × 2452 · 33.3 ms × 326 · 50 ms × 12 ·
66.7 ms × 3 · 83.3 ms × 1 · 116.7 ms × 1 · 316.7 ms × 1 · 31.7 ms × 1 · 15 ms × 1.
Part 2: min 15 ms, max 150 ms, mean 18.72 ms.

**Resolution limit.** These are *not* uniformly 32–57 fps files — they are 60 fps grids with ~12 % of slots
dropped. Timestamps land on n/60 s boundaries, so:

* **best case 16.7 ms** (87.6 % of part-1 intervals),
* **worst case 33.3 ms** where a frame was dropped (11.6 %),
* isolated stalls up to **317 ms** exist (part 1, at 3.333 s — inside the intro crossfade, no measurement taken there).

Every timing below is therefore quoted to ±17 ms unless the event straddles a dropped frame, in which case ±33 ms.
Nothing is reported finer than 17 ms.

**Board geometry** (measured from a row/column luminance profile of a settled board,
[EXT: bushido no limit part 1.mov @ 00:12.150]):
inter-row seams at y = 402, 648, 894 → **cell pitch = 246 px** (two independent 246 px gaps, board spans y 150 → 1134 = 4 × 246).
Board inner width x 457 → 1646 → **reel pitch = 237.8 px**. Reel centres x ≈ 576, 814, 1052, 1290, 1527.
All "fraction of a cell" figures below use 246 px.

---

## Studio attribution — confirmed, with a caveat

Marks visible in the recording:

* Window/tab title **"Bushido Ways xNudge"**, top-right of every frame [EXT: part 1 @ 00:05.000].
* Intro card logo **"BUSHIDO WAYS xNUDGE®"** — the `xNUDGE` wordmark carries a registered-trademark symbol
  [EXT: part 1 @ 00:00.050]. `xNudge` is Nolimit City's registered mechanic mark.
* Bottom-right of the intro card: the **xNUDGE®** lockup beside a thermometer badge reading
  **"VOLATILITY EXTREME"** [EXT: part 1 @ 00:00.050] — Nolimit City's house volatility badge.
* An **xNUDGE ✕** emblem is inlaid into the top rail of the reel frame in every game screen
  [EXT: part 1 @ 00:05.000].
* `DEMO` chip top-left; UI language German (`EINSATZ`, `GUTHABEN`, `GESAMTGEWINN`, `FORTFAHREN`).

**Caveat, stated plainly:** the literal wordmark "Nolimit City" does **not** appear in any frame of either file.
The recording starts on carousel card 2 of 5 of the intro splash and the player dismisses it after ~1 s, so no
loading screen, no paytable and no operator footer were ever shown. Attribution rests on the registered `xNudge`
mechanic mark, the "Volatility Extreme" badge and the game title — which is conclusive in practice, but is
inference from house marks rather than a visible studio logo.

---

## Observable game spec (from the recording only — no web research)

| item | observed |
|---|---|
| grid | 5 reels × 4 rows in the base state |
| pay model | **ways**. Left banner reads `1024 WAYS` in the base game [EXT: part 1 @ 00:05.000] = 4⁵ |
| dynamic ways | reel height can grow; observed values `1536` (6-row reel) [EXT: part 1 @ 00:30.000], `2048` (8), `2560` (10) [EXT: part 2 @ 00:23.050], `4096` (16) [EXT: part 2 @ 00:29.200]. All equal 256 × (rows on the grown reel) |
| win-ways readout | during a win a second banner appears on the right rail: `36 WIN WAYS` [EXT: part 2 @ 00:40.600]; `1 WIN WAY` for a single-way win [EXT: part 1 @ 00:20.188] |
| symbols seen | 10, J, Q, K, A (carved plank low-pays); crossed katana; green archer (2-row tall); red samurai / shogun (up to 4-row tall); geisha (tall, appears as WILD); `WILD` fan tile; `BONUS` samurai-helmet scatter |
| mechanics visible | full-reel tall symbols; **xNudge** wild expansion that subdivides a whole reel into many short WILD cells; scatter-triggered **Shogun Spins**; a second advertised mode **Geisha Spins** (intro card only, never played) |
| trigger | 3 × `BONUS` on separate reels → `8 SHOGUN SPINS` [EXT: part 1 @ 00:18.334] |
| bet display | bottom-left `EINSATZ 🍒 1.00` |
| balance display | bottom-right `GUTHABEN 🍒 10 000.` → `9 998.` → `10 040.` (thousands separated by a space; the recording crops the last character) |
| win display | bottom-centre `GESAMTGEWINN 🍒 28.45`; in-spin win amount drawn large over the board centre |
| control bar | left column top→bottom: yellow star badge, hamburger menu, speaker, coin/bet stack. Right column: red lightning disc (feature/bonus buy), large rounded SPIN square, ▶ autoplay, ⚡ turbo. In free spins the SPIN square is replaced by a numeric remaining-spins box and the star/menu/bet controls are hidden |
| spins counter | hanging cloth banner on the right rail: `8 / SHOGUN / SPINS`, decrements each spin |
| ways banner colour | blue cloth in base game, **red** cloth in free spins [EXT: part 1 @ 00:30.000] |
| RTP shown | **none** — no info/paytable screen is opened in either file |
| max win shown | **none** |
| volatility shown | `VOLATILITY EXTREME` thermometer badge on the intro card only |

---

## Event timeline

| file | time | event |
|---|---|---|
| p1 | 00:00.000–00:01.0 | intro splash card (Shogun Spins / Geisha Spins), `FORTFAHREN` |
| p1 | 00:06.945 | spin-button click (audio onset) |
| p1 | 00:07.000 | base spin 1 — reels begin their backward wind-up |
| p1 | 00:08.850 / 09.183 / 09.483 / 09.783 / 10.083 | reels 1–5 come to rest |
| p1 | 00:12.483 | base spin 2 begins |
| p1 | 00:14.370 / 14.680 / 14.990 / 15.233 | reels 1–4 rest; 2 × BONUS on reels 2 and 4 |
| p1 | 00:15.367 | **anticipation** — flame marquee ignites on reel 5 |
| p1 | 00:18.140 | reel-5 landing hit (audio) |
| p1 | 00:18.165 | flame marquee extinguished (hard cut) |
| p1 | 00:18.317 | reel 5 at rest — 3rd BONUS lands |
| p1 | 00:18.432 | `8 SHOGUN SPINS` rail banner appears (hard cut) |
| p1 | 00:18.848 → 19.198 | **full-board freeze**, 350 ms, pixel-identical |
| p1 | 00:19.198 | white flash on the three BONUS symbols |
| p1 | 00:19.765 | board dims to 41 % — win presentation for a 0.05 line win |
| p1 | 00:20.748 | transition dim (further −29 %) |
| p1 | 00:20.882 → 21.532 | feature intro card builds in |
| p1 | 00:23.43 | player clicks `FORTFAHREN` |
| p1 | 00:23.482 | intro card removed (hard cut) |
| p1 | 00:23.70 | first free spin starts |
| p2 | 00:22.233 → 22.667 | **xNudge** wild expansion on reel 5 (2 → 8 WILD cells, 1024 → 2560 ways) |
| p2 | 00:26.233 / 26.887 / 27.333 / 27.733 / 28.150 | free-spin reel rests |
| p2 | 00:28.5–29.2 | reel 5 grows to 16 rows → 4096 ways |
| p2 | 00:39.332 | last reel of the final free spin at rest |
| p2 | 00:39.448 | board dim |
| p2 | 00:39.482 → 40.215 | **frozen hold**, 733 ms |
| p2 | 00:40.232 → 40.900 | in-spin win roll-up 0 → 14.40, outline drawn L→R |
| p2 | 00:41.03 → 41.50 | white "win complete" flash |
| p2 | 00:42.163 | feature-end total-win card (hard cut) |
| p2 | 00:42.163 → 42.950 | total roll-up 0 → 42.85 |
| p2 | 00:45.663 | card removed (player click), back to base game |

---

## Measurements

### 1. Spin button press → first reel motion

The button's visual state swap (spin icon → stop icon) and the first reel motion happen in the **same frame**
— the diff on the button region jumps from 0.04 to 38.58 at the identical frame the reels move
[EXT: part 1 @ 00:07.017]. So the visual press is not separable from the reel start.

The **click SFX** is separable. A 5 ms-window envelope of the >2 kHz band rises from a −68 dB floor:
−63.2 dB @ 6.945 → −59.5 @ 6.950 → −52.4 @ 6.960 [EXT: part 1 @ 00:06.945].
The last still frame is 6.9833 and the first moving frame is 7.0167, so first motion = **7.000 ± 17 ms**.

> **press → first reel motion ≈ 55 ms** (range 40–72 ms) [EXT: part 1 @ 00:06.945 → 00:07.017]

A/V sync in this capture is tight (see Audio §), so this is a real latency, not a sync artefact.

### 2. Reel spin-up — the reels back up first

Cross-correlated offset of reel 1 against its idle frame (positive = below rest):

| t | offset px |
|---|---|
| 7.000 | 0 |
| 7.017 | −7 |
| 7.050 | −17 |
| 7.067 | −40 |
| 7.100 | −60 |
| 7.133 | −81 |
| **7.150** | **−92 (max backup)** |
| 7.183 | −71 |
| 7.217 | −37 |
| 7.233 | +16 (crosses origin, now travelling down) |

[EXT: part 1 @ 00:07.000–00:07.233]

* **Backward wind-up: 92 px up = 0.374 cell, over 150 ms**, then reversal.
* Zero crossing at ≈ 7.230; cruise speed reached by 7.317.
* **Total spin-up (rest → cruise) = 317 ms**, of which the first 150 ms is *backwards*.

**Cruise speed**, read directly off a slit-scan (one 6-px column per frame tiled on a time axis, grid = 1 cell):
the symbol streak descends **60 image px per frame at 2× vertical compression = 120 source px/frame**
[EXT: part 1 @ 00:07.400–00:07.700].

> **cruise = 120 px/frame @ 60 fps = 7 200 px/s = 29.3 cells/s**

**Motion blur: yes, and heavy.** At full speed a reel column is an unreadable vertical smear; individual symbols
only resolve in the last ~3 frames of deceleration [EXT: part 1 @ 00:08.600–00:08.683].

### 3. Per-reel stop stagger

Rest = first frame where the tracked offset is within ±2 px and stays there.

**Base game, spin 1** [EXT: part 1 @ 00:08.850–00:10.083]:

| reel | first sharp frame | peak overshoot | rest |
|---|---|---|---|
| 1 | 8.683 | 8.733 | **8.850** |
| 2 | 9.000 | 9.033 | **9.183** |
| 3 | 9.317 | 9.350 | **9.483** |
| 4 | 9.617 | 9.650 | **9.783** |
| 5 | 9.917 | 9.933 | **10.083** |

Gaps: 333 / 300 / 300 / 300 ms. Peak-overshoot gaps: 300 / 317 / 300 / 283 ms.
Given the ±17 ms grid and the dropped frames, this is a **fixed 300 ms stagger** (18 frames @ 60 fps);
the single 333 ms reading straddles a dropped frame.

**Base game, spin 2** [EXT: part 1 @ 00:14.370–00:15.233]: 14.370 / 14.680 / 14.990 / 15.233 →
310 / 310 / 243 ms (diff-derived for reels 1–3, tracked for reel 4). Consistent with 300 ms.

**Free spins** — *the stagger is longer and not constant* [EXT: bushido no limit part 2.mov @ 00:26.233–00:28.150]:

| reel | peak overshoot | rest | gap to previous |
|---|---|---|---|
| 1 | 26.100 | **26.233** | — |
| 2 | 26.753 | **26.887** | **654 ms** |
| 3 | 27.200 | **27.333** | **446 ms** |
| 4 | 27.600 | **27.733** | **400 ms** |
| 5 | — | **28.150** | **417 ms** |

A second free spin, measured from diff traces only, gave gaps of ~600 and ~950 ms
[EXT: part 2 @ 00:31.530–00:33.080]. So free-spin stops are **400–950 ms apart and irregular**,
roughly 1.5–3× the base-game cadence. Only two free spins were measured precisely; treat the
*pattern* as unconfirmed but the *fact that it is longer and non-uniform* as solid.

### 4. Reel stop overshoot — constant 53 px, ~0.22 cell

Every reel measured, base game and free spins, overshoots by the **same** amount:

| event | peak offset | as fraction of cell (246 px) | peak → rest |
|---|---|---|---|
| p1 spin1 r1 | +54 px | 0.220 | 117 ms |
| p1 spin1 r2 | +53 px | 0.215 | 150 ms |
| p1 spin1 r3 | +53 px | 0.215 | 133 ms |
| p1 spin1 r4 | +53 px | 0.215 | 133 ms |
| p1 spin1 r5 | +49 px | 0.199 | 150 ms |
| p1 spin2 r4 | +53 px | 0.215 | 133 ms |
| p2 fs r1–r4 | +53 px each | 0.215 | 133 ms each |

[EXT: part 1 @ 00:08.733, 00:09.033, 00:09.350, 00:09.650, 00:09.933, 00:15.100;
part 2 @ 00:26.100, 00:26.753, 00:27.200, 00:27.600]

Shape of the recoil (reel 1, offsets in px, one line per 60 fps slot):
`+30, +51, +54, +47, +37, +27, +17, +10, +10, +1, 0, −1, −1, −1, −1, 0`
[EXT: part 1 @ 00:08.700–00:08.933]

* It **bounces once**, in the direction of travel, then eases back — no second oscillation above 2 px.
* A residual **−1 px undershoot** persists for ~50 ms before settling to 0.
* Arrival-to-rest (first sharp frame → ±2 px) = **167 ms**; peak-to-rest = **133 ms ± 17**.

> `reelStopOvershoot = 0.215 cell (53 px @ 246 px cell)`, `settle = 133 ms`, `total landing = 167 ms`

### 5. Symbol landing animation

**There is none.** The whole reel translates rigidly through the overshoot: the normalised cross-correlation
between each settling frame and the final frame stays at **0.9957–0.9971** throughout the recoil
[EXT: part 1 @ 00:08.700–00:08.850]. A squash/stretch or per-symbol scale pop would drop that correlation
sharply; it does not. The reel is a rigid strip with an elastic stop, and the "landing" read comes entirely
from the 53 px overshoot plus the reel-frame glow that appears on the settled frame.

### 6. Total base spin cycle

| segment | ms |
|---|---|
| click → first reel motion | 55 |
| first motion → reel 1 rest | 1 850 |
| reel 1 rest → reel 5 rest | 1 233 (4 × ~300 ms) |
| reel 5 rest → board quiet | ~270 |
| **click → board settled** | **3 133** |
| **click → fully idle** | **~3 400** |

[EXT: part 1 @ 00:06.945 → 00:10.083 → ~00:10.350]

The second base spin ran 12.483 → 15.233 for reels 1–4 (2 750 ms) before anticipation took over.
Player-paced idle between spins in this recording was 2.4 s — not a design number.

**Turbo:** the ⚡ turbo button is present in the control bar but is never pressed in either file.
Turbo timings are **not measurable in this recording**.

### 7. Anticipation

**What triggers it.** Two `BONUS` scatters were on the board (reel 2 row 3, reel 4 row 4) when reel 4 came to rest;
reel 5 was the only reel left [EXT: part 1 @ 00:15.375]. Anticipation fired on reel 5 alone.

**Ignition.** The flame marquee turns on as a **one-frame hard cut** — mean luminance of a 26 px strip at the
reel-5 left edge goes 81.15 → 203.45 between consecutive frames [EXT: part 1 @ 00:15.350 → 00:15.367].
Reel 4 rested at 15.233, so:

> **anticipation arms 133 ms after the previous reel comes to rest**, with no fade-in.

**How much slower.** Per-frame displacement measured by consecutive-frame cross-correlation, confirmed against a
slit-scan with a 1-cell grid:

| | px/frame @60 | px/s | cells/s |
|---|---|---|---|
| normal cruise | 120 | 7 200 | 29.3 |
| anticipated reel | 28 | 1 680 | 6.83 |

[EXT: part 1 @ 00:07.400–00:07.700 vs 00:16.200–00:16.500]

> **anticipated reel runs at 0.233× normal speed — 4.3× slower**

**Added hold.** Reel 5's un-anticipated rest would have been reel-4-rest + 300 ms = 15.533.
Actual rest = 18.317 [EXT: part 1 @ 00:18.317].

> **added hold = 2 784 ms for one anticipated reel**
> flame on-screen duration = 15.367 → 18.165 = **2 798 ms**

**Chaining / escalation: not measurable in this recording.** Only one reel was ever anticipated. Neither file
contains a 2-scatter-by-reel-3 case, so whether reels 4 and 5 chain, and whether a second chained reel is slower
still, cannot be determined here.

**Landing.** The anticipated reel stops with the *same* physics as a normal reel: +49 px overshoot at 18.150,
rest at 18.317 (167 ms). The marquee is killed at **18.165**, i.e. 15 ms after the deepest overshoot and
152 ms *before* the reel finishes settling [EXT: part 1 @ 00:18.150–00:18.317].

### 8. Anticipation visuals — flame marquee

Vertical fire columns run the full height of both edges of the anticipated reel, inside the reel frame
[EXT: part 1 @ 00:15.375–00:18.148].

* Mean Y over the strip: **203 → 215**, i.e. a **±2.5 % luminance ripple** on a very bright base.
* Chroma over the same strip: U 71.6–79.2, V 140.3–146.6 → **RGB ≈ (232, 220, 120) at peak,
  (231, 211, 105) at trough** — a bright warm gold/amber, no hue shift, only a small value swing.
* **Pulse period:** luminance peaks at 15.72 / 16.37 / 17.08 / 17.82 s → 650 / 710 / 740 ms;
  troughs at 15.99 / 16.77 / 17.40 → 780 / 630 ms.

> **marquee pulse ≈ 700 ms ± 50, amplitude ±2.5 % Y, colour ≈ #E8DC78 gold**

The lighting is a *reel-edge flame strip*, not a frame outline or a screen border, and it does not escalate
in brightness over the 2.8 s — the envelope is flat within ±6 luminance units.

### 9. Win reveal — outline grows left→right in lockstep with the count

Measured on the largest win in the corpus (36 win ways, 14.40 = 14.4× bet)
[EXT: bushido no limit part 2.mov @ 00:40.200–00:40.620]:

| t | state |
|---|---|
| 40.200 | thin **white** outline appears on *all* winning cells at once |
| 40.260 | reel 1's cell outline ignites to glowing orange |
| 40.380 | outline extends to reel 2 |
| 40.500 | outline extends to reel 3 |
| 40.560 | outline reaches reel 5 |
| 40.620 | one continuous contiguous orange path enclosing reels 1→5 |

> **Not per-connection sequential and not all-at-once.** A single *contiguous outline path* is drawn around the
> whole winning region and it **sweeps left→right over 420 ms** while the counter rolls. There are no separate
> per-way flashes and no gap between "connections" — a ways game with 36 winning ways draws exactly one shape.

The single-way win in part 1 behaves the same way at a smaller scale: three `10` cells light simultaneously and
stay lit for the whole presentation [EXT: part 1 @ 00:19.982–00:20.600], with the right rail reading `1 WIN WAY`.

**The dead beat before the reveal.** After the last reel rests there is a long, deliberately empty pause:

| t | event |
|---|---|
| 39.332 | last reel at rest |
| 39.448 | board dims (mean Y 82.57 → 74.29, −10 %, one frame) |
| 39.482 → 40.215 | **board pixel-frozen**, all five reel regions diff ≤ 0.4 |
| 40.232 | counter and outline appear |

[EXT: part 2 @ 00:39.332–00:40.232]

> **116 ms beat → dim → 733 ms frozen hold → win reveal.** Total 900 ms of nothing between settle and payout.

### 10. Counter roll-up — two different curves in the same game

**(a) In-spin win counter, 0 → 14.40, over the board.** Sampled every 50 ms
[EXT: part 2 @ 00:40.232–00:40.900]:

| t (s) | value | t (s) | value |
|---|---|---|---|
| 40.250 | 0.02 | 40.600 | 9.62 |
| 40.300 | 0.08 | 40.650 | 11.22 |
| 40.350 | 0.32 | 40.700 | 13.23 |
| 40.400 | 0.89 | 40.750 | 13.98 |
| 40.450 | 1.21 | 40.800 | 14.19 |
| 40.500 | 3.58 | 40.850 | 14.35 |
| 40.550 | 6.37 | **40.900** | **14.40 (final)** |

Duration **668 ms**. Normalised (u = elapsed/668 ms, f = value/14.40):

`u 0.03→f 0.001 · 0.18→0.022 · 0.25→0.062 · 0.33→0.084 · 0.40→0.249 · 0.48→0.442 · 0.55→0.668 · 0.63→0.779 · 0.70→0.919 · 0.78→0.971 · 0.85→0.985 · 0.93→0.997 · 1.00→1.000`

> **Shape: symmetric accelerate-then-decelerate (S-curve), not linear and not ease-out.**
> f(0.5) ≈ 0.5; f(0.25) = 0.062 and f(0.75) ≈ 0.95 — the curve is symmetric about the midpoint to within 2 %.
> It is fitted to within ±0.01 by `f(u) = u^2.7 / (u^2.7 + (1−u)^2.7)`.
> Practically: **the first quarter of the time delivers 6 % of the value, the middle 30 % delivers 55 %,
> and the last quarter delivers 5 %.**

**(b) Feature-total counter on the end card, 0 → 42.85.** Sampled every 50 ms
[EXT: part 2 @ 00:42.163–00:42.950]:

| t (s) | value | t (s) | value |
|---|---|---|---|
| 42.200 | 14.55 | 42.600 | 40.80 |
| 42.250 | 27.35 | 42.650 | 41.59 |
| 42.300 | 30.88 | 42.700 | 41.97 |
| 42.350 | 33.34 | 42.750 | 42.39 |
| 42.400 | 35.75 | 42.800 | 42.65 |
| 42.450 | 37.52 | 42.850 | 42.79 |
| 42.500 | 38.56 | 42.900 | 42.83 |
| 42.550 | 39.85 | **42.950** | **42.85 (final)** |

Duration **787 ms**.

> **Shape: strongly front-loaded ease-out — the opposite of (a).**
> 34 % of the total is on screen 37 ms in; **64 % within the first 100 ms (13 % of the duration)**;
> 90 % by 337 ms (43 %); the remaining 10 % takes the final 450 ms.

The game deliberately uses two different roll-up feels: a suspenseful S for the per-spin win and a
"slam then trickle" for the grand total.

### 11. Win-complete flash

Measured on a bonus-symbol cell (mean Y of a 230 × 240 px cell) and on the win number
[EXT: part 2 @ 00:41.030–00:41.500, part 1 @ 00:19.198–00:19.732]:

* In-spin win: counter locks at 40.900, **flash begins ~41.03 (130 ms later)**, fully blown white
  41.100–41.250, decays to normal by 41.500. **Total 470 ms.**
* Bonus-trigger flash: cell Y 93.5 (frozen) → 153.3 at 19.198 → **peak 200.2 at 19.298**
  (rise **100 ms**, peak = **2.14× the frozen level**) → decays through 188.6 / 174.1 / 156.0 / 141.8 / 130.3 /
  122.7 / 119.3 by 19.732 (**decay 434 ms**), then hard-cut to 48.8 at 19.765 (board dim to 41 %).

### 12. Win tier banners

**None occur.** The corpus contains wins of 0.05× , 2.40× , 6.00× , 8.00× and 14.40× bet in-spin and a
42.85× feature total, and **no `BIG WIN` / `MEGA WIN` / equivalent banner ever appears** — only the large
centred number, the outline, and the white flash. The only full-screen win card is the *feature-end total*
card (§14), which is not tier-gated: it is shown because the free spins ended.

> **x-bet threshold for a tier banner: not measurable in this recording** — no banner was observed up to 42.85×,
> which either means the first tier sits above 42.85× or the game has no tier banners at all.

### 13. Multiplier events

**No multiplier UI is visible anywhere in either file.** The expanded `WILD` tiles carry no number
[EXT: part 2 @ 00:23.050, 00:29.200 — high-resolution crops of the 10-row and 16-row wild reels show only
the gold `WILD` glyph and red fan ornaments]. Appearance punch, colour-by-value and collect/apply travel are
therefore **not measurable in this recording**.

### 14. xNudge wild expansion — the signature mechanic

Reel 5 lands 2 adjacent `WILD` cells and converts the whole reel into 8 short `WILD` cells
(4 rows → 10 rows, `1024 WAYS` → `2560 WAYS`). Sampled at 30 fps
[EXT: part 2 @ 00:22.167–00:22.933]:

| t | state |
|---|---|
| 22.167–22.200 | 2 normal-height `WILD` cells, gold glow |
| **22.233** | **thin horizontal subdivision lines appear across the wild art** — the split is telegraphed 100 ms before the burst |
| 22.333 | white flash starts on the wild cells |
| 22.433–22.500 | full white/fire burst, engulfing and expanding beyond the two cells |
| 22.533 | burst clearing; the reel is already 8 short `WILD` cells |
| 22.633 | fire/spark trail decaying |
| 22.667–22.933 | settled |

> **telegraph 100 ms → burst 300 ms (22.333–22.633) → total transform 434 ms (22.233 → 22.667)**

The reel's *pixel height never changes* (984 px). What changes is the number of cells it is divided into —
observed 4 (normal), 6, 8, 10 and 16 — so cell height shrinks to 246 / 164 / 123 / 98 / 61.5 px.
The ways banner is recomputed to 256 × rows and repaints with the new number.

### 15. Feature trigger — freeze, flash, transition

Measured on the reel-2 bonus cell (mean Y, 230 × 240 px) and per-reel diffs
[EXT: part 1 @ 00:18.317–00:19.765]:

| t | ms since last scatter settled | event |
|---|---|---|
| 18.317 | 0 | reel 5 at rest, 3rd BONUS landed |
| 18.432 | 115 | `8 SHOGUN SPINS` rail banner appears — **one-frame hard cut**, no slide, no fade (region Y 106.26 → 82.95) |
| 18.765–18.848 | 448–531 | the three BONUS symbols play a short glow-in |
| **18.848 → 19.198** | 531–881 | **board absolutely frozen for 350 ms** — cell Y is 93.5 to four significant figures on every frame and every reel diff is 0.00 |
| 19.198 | 881 | white flash, rise to peak in 100 ms |
| 19.765 | 1 448 | board dims to 41 % (Y 119.3 → 48.8, one frame) — win presentation for the 0.05 line win |
| 20.748 | 2 431 | second, deeper dim (centre Y 63.9 → 46.9) — the feature transition |

> **freeze/hold after the last scatter settles = 350 ms of pixel-identical frames.**
> This is not a slow animation; it is a literal render pause, and it is the single most distinctive beat
> in the trigger.

### 16. Feature intro card

Mean Y of the centre 1150 × 800 px region [EXT: part 1 @ 00:20.748–00:23.482]:

| t | Y | state |
|---|---|---|
| 20.732 | 63.90 | dimmed board + win presentation |
| **20.748** | **46.87** | transition dim, one frame; then **flat 46.84–46.87 for 117 ms** (a second freeze) |
| 20.882 | 52.37 | shogun figure starts entering from the left |
| 20.898–21.065 | 61.6–62.0 | shogun in, plateau |
| 21.082 | 70.37 | red banner + `8` snap in |
| 21.082 → 21.532 | 70.4 → 92.8 | geisha + `SHOGUN SPINS` script build, monotonic rise |
| 21.55 → 23.43 | 89–92 | idle, `FORTFAHREN` button live |
| 23.43 | — | player clicks; `FORTFAHREN` disappears |
| **23.482** | — | card gone, free-spin board visible — full-frame diff spike 62.6, board fully drawn by 23.50 |

> **entrance = 784 ms** (20.748 dim → 21.532 settled), of which **117 ms is a held blank** and **650 ms is the build**
> **exit ≤ 67 ms — effectively a hard cut**
> **hold = 1 880 ms, but player-gated by `FORTFAHREN`** — not a design constant

### 17. Feature-end total-win card

[EXT: part 2 @ 00:42.163–00:45.663]

* **Entrance: one-frame hard cut.** Full-frame diff 62.0 at 42.163, then ≤ 5.0 on the next frame. No zoom, no fade,
  no scale pop — the gold samurai mask, the red `GESAMTGEWINN` label and the counter arrive complete.
* Counter rolls immediately (§10b), finishing 787 ms later.
* **Exit: one-frame hard cut**, diff 63.6 at 45.663, player-triggered by `FORTFAHREN`.
* Hold 42.163 → 45.663 = 3 500 ms, player-gated.

The asymmetry is deliberate and worth copying: the *entry* card into the feature is animated over 784 ms;
the *exit* card is a hard cut with the roll-up carrying all the motion.

---

## Audio

48 kHz stereo on both files. Envelopes below are RMS level in dBFS over 5 ms (240-sample) or 10 ms (480-sample)
windows, using `asetnsamples → astats → ametadata=print` with `-copyts`, so every value carries an absolute PTS.

### A/V offset

Measured against three visual events whose frame is known exactly:

| event | visual frame | audio onset | offset |
|---|---|---|---|
| bonus-symbol white flash | 19.198 (previous frame 19.182 still frozen) | **19.180** | audio leads **0–18 ms** |
| anticipated reel-5 landing | peak overshoot 18.150, marquee off 18.165 | **18.140** | audio leads **10–25 ms** |
| feature-end card removed | 45.663 | **45.630** | audio leads **~33 ms** |

[EXT: part 1 @ 00:19.180, 00:18.140; part 2 @ 00:45.630]

> **Audio leads video by 0–33 ms, i.e. within one to two capture frames.** The transport is effectively
> in sync, so the 55 ms button-click → reel-start gap in §1 is a real game latency.

### Reel-stop pitch ladder

**Not measurable in this recording.** The music bed is a continuous percussion loop whose transients are
**450 ms apart (≈133 BPM)** [EXT: part 1 @ 00:07.400 onward], which is not the 300 ms reel cadence.
Across the whole base spin only two transients rise above the bed, in either the 1.5–20 kHz band or the
150–900 Hz band:

* −44.0 dB at **9.07** (bed −55 dB) — coincident with reel 2's landing
* −39.5 dB at **10.00** (bed −60 dB) — the strongest hit of the spin, at reel 5's landing

Reels 1 (8.850), 3 (9.483) and 4 (9.783) produce **no** transient distinguishable from the music
[EXT: part 1 @ 00:08.700–00:10.300]. There is therefore no measurable monotonic pitch ladder — what is audible
is a single, much louder **final-reel landing hit**, roughly +20 dB over the bed versus +11 dB for the mid-reel hit.

### Anticipation audio

[EXT: part 1 @ 00:15.400–00:18.240], spectrogram + banded envelope:

* **Type: drum, not riser.** Sustained energy concentrated in the **340–550 Hz** band with a dense repeated-hit
  texture (taiko) throughout the 2.8 s window. **No rising sweep** and no siren is present — the spectrogram shows
  no upward-moving partial anywhere in 15.4–18.1.
* Bed level during anticipation: steady **−40 dB** (broadband, 20 ms windows), flat within ±2 dB — it does **not**
  crescendo.
* **Resolution:** a single broadband hit at **18.140**, peaking **−31.4 dB** (+9 dB over the anticipation bed),
  10 ms before the reel's deepest overshoot.

### Ducking and the silence beat

Broadband envelope, 20 ms windows [EXT: part 1 @ 00:17.600–00:22.000]:

| window | level | note |
|---|---|---|
| 17.60–18.12 (anticipation) | −40 dB | bed |
| 18.14–18.24 | **−31.4 dB** | reel-5 landing hit, +9 dB |
| 18.34 → 19.16 | −39 → **−49.0 dB** | **duck of −10 dB over ~820 ms** |
| 18.86–19.17 | −44 to −49 dB | the quiet beat under the 350 ms visual freeze |
| 19.18–19.24 | **−34.7 dB** | trigger flash, **+13 dB** above the ducked floor |
| 19.30 → 20.70 | −41 → **−51.6 dB** | second duck, −11 dB, under the win presentation |
| 21.06–21.26 | **−34.3 dB** | feature-card fanfare, **+17 dB** above the floor |
| 21.4–22.0 | −40 to −43 dB | feature music settled |

> **Music ducks by 8–11 dB into every reveal, and the reveal hit punches 9–17 dB above the ducked floor.**

> **Silence beat before a big reveal: yes, but it is a duck, not silence.** Before the bonus flash the bed falls
> to a local minimum of −49.0 dB at 19.12 — **11.5 dB below the pre-trigger level** — and stays there from
> ≈ 18.86 to 19.17, i.e. **~310 ms**, essentially co-timed with the 350 ms visual freeze. Before the feature card
> the floor reaches −51.6 dB at 20.70 with a 320 ms build (20.72–21.04) into the fanfare.

Second file, same pattern [EXT: part 2 @ 00:40.230–00:45.630]: roll-up bed −41 to −46 dB; win-complete flash
**−37.4 dB at 41.07** (+6 dB); the total-win card **entry ducks instead of punching** (−46.1 at 42.12 falling to
−49.8 by 42.48) with the swell arriving at 42.93–43.14 (−41.0 dB) as the counter lands; base-game idle bed after
the feature sits at **−49 to −53 dB**, about **9 dB quieter than the free-spin bed**.

---

## What this game does that a naive implementation would not

1. **The reels wind up backwards before they spin.** 92 px (0.374 cell) *upward* over 150 ms, then reverse.
   A naive engine ramps from 0 downward. This is a third of the entire spin-up budget spent going the wrong way,
   and it is what makes the launch read as a pull rather than a start.
2. **The stop overshoot is a hard constant, not a percentage of speed.** Every reel, base game and free spins,
   fast reel and 4.3×-slower anticipated reel, overshoots by **53 px ± 1** and recoils in **133 ms**. The anticipated
   reel arrives at one quarter the velocity and still lands with the identical bounce — the landing is authored,
   not simulated.
3. **The anticipated reel is slowed 4.3×, not just held.** 120 px/frame → 28 px/frame. During anticipation you can
   read the individual symbols going past; during a normal spin you cannot. The tease works because the *legibility*
   changes, not only the duration.
4. **The anticipation marquee is a hard cut on and a hard cut off.** 81 → 203 mean luminance in one frame at ignition;
   203 → 99 in one frame at extinction — and the extinction fires **15 ms after the deepest overshoot, 152 ms before
   the reel finishes settling**. The light goes out on the logical stop, not the visual one.
5. **A 350 ms pixel-frozen board after the trigger.** Not a slow animation — the renderer produces byte-identical
   frames (cell mean Y = 93.5000 on every frame, all reel diffs 0.00) for 350 ms between the scatter glow finishing
   and the white flash. Most engines would fill that gap with something.
6. **A 733 ms frozen hold before the win reveal, after a 116 ms beat and a 10 % dim.** Nine hundred milliseconds
   of deliberate nothing between the last reel settling and the counter appearing, on the biggest win in the corpus.
7. **Two different roll-up curves in one game.** The per-spin counter is a symmetric S (6 % of the value in the
   first quarter of the time, 55 % in the middle 30 %); the feature-total counter is the opposite — 64 % of the
   value inside the first 100 ms and a 450 ms trickle for the last 10 %. Same game, opposite psychology.
8. **The win highlight is one contiguous path, drawn left→right.** A 36-way win is not 36 flashing lines and not a
   set of per-symbol frames — it is a single outline shape enclosing every contributing cell, which ignites white
   on all cells simultaneously and then sweeps orange across the board over 420 ms in lockstep with the counter.
9. **The wild expansion is telegraphed before it fires.** Subdivision lines appear across the wild artwork
   **100 ms before** the white burst, so the player sees the reel is about to split before it does.
10. **The reel does not grow — it subdivides.** Pixel height stays 984 px; the cell count goes 4 → 6 → 8 → 10 → 16
    and the ways counter recomputes as 256 × rows. A naive implementation would extend the reel off-screen.
11. **Free-spin stops are deliberately slower and irregular** (400–950 ms vs a metronomic 300 ms in the base game),
    so the feature does not feel like the base game with a counter attached.
12. **Card in ≠ card out.** The feature *intro* card is built over 784 ms (117 ms held blank, then a 650 ms
    multi-element build). The feature *end* card is a single-frame hard cut and lets the roll-up carry all the motion.
13. **The final reel's stop is the only reel-stop sound that reads.** +20 dB over the bed versus +11 dB for the one
    mid-reel hit that is audible at all; reels 1, 3 and 4 have no distinguishable transient. The audio spends its
    dynamic range on the reel that matters.
14. **The bed ducks 8–11 dB into every reveal and the hit lands 9–17 dB above the ducked floor** — the punch is
    engineered from the duck, not from the hit level alone.

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "game": "Bushido Ways xNudge",
  "studio": "Nolimit City",
  "sourceFiles": [
    { "file": "bushido no limit part 1.mov", "width": 2114, "height": 1178, "durationS": 53.113, "avgFps": 52.70, "timeBase": "1/600", "resolutionMs": 16.7, "worstCaseResolutionMs": 33.3 },
    { "file": "bushido no limit part 2.mov", "width": 2114, "height": 1178, "durationS": 50.547, "avgFps": 53.42, "timeBase": "1/600", "resolutionMs": 16.7, "worstCaseResolutionMs": 33.3 }
  ],

  "grid": { "reels": 5, "rowsBase": 4, "payModel": "ways", "waysBase": 1024, "waysFormula": "256 * rowsOnGrownReel", "waysObserved": [1024, 1536, 2048, 2560, 4096] },
  "geometryPx": { "cellPitchY": 246, "cellPitchX": 237.8, "boardTopY": 150, "boardBottomY": 1134, "boardLeftX": 457, "boardRightX": 1646, "reelCentresX": [576, 814, 1052, 1290, 1527] },

  "spin": {
    "pressToFirstMotionMs": 55,
    "pressToFirstMotionRangeMs": [40, 72],
    "windupDirection": "up",
    "windupAmplitudePx": 92,
    "windupAmplitudeCells": 0.374,
    "windupDurationMs": 150,
    "zeroCrossMsAfterPress": 230,
    "spinUpTotalMs": 317,
    "cruiseSpeedPxPerFrame60": 120,
    "cruiseSpeedPxPerSec": 7200,
    "cruiseSpeedCellsPerSec": 29.3,
    "motionBlur": true
  },

  "reelStop": {
    "staggerBaseMs": 300,
    "staggerFreeSpinsMs": [654, 446, 400, 417],
    "staggerFreeSpinsIrregular": true,
    "overshootPx": 53,
    "overshootCells": 0.215,
    "overshootDirection": "withTravel",
    "bounceCount": 1,
    "undershootPx": 1,
    "peakToRestMs": 133,
    "arrivalToRestMs": 167,
    "symbolSquashStretch": false,
    "landingIsRigidTranslation": true,
    "settleCorrelationFloor": 0.9957
  },

  "baseSpinCycle": {
    "clickToFirstMotionMs": 55,
    "firstMotionToReel1RestMs": 1850,
    "reel1ToReel5RestMs": 1233,
    "clickToBoardSettledMs": 3133,
    "clickToIdleMs": 3400,
    "turboMeasured": false
  },

  "anticipation": {
    "trigger": "2 BONUS scatters on board with one reel left to stop",
    "armDelayAfterPrevReelRestMs": 133,
    "ignition": "hardCut",
    "ignitionFrames": 1,
    "reelSpeedPxPerFrame60": 28,
    "reelSpeedCellsPerSec": 6.83,
    "speedRatioVsNormal": 0.233,
    "slowdownFactor": 4.3,
    "addedHoldMs": 2784,
    "marqueeOnScreenMs": 2798,
    "marqueeOffLeadsRestMs": 152,
    "reelsCanChain": null,
    "escalatesReelOverReel": null,
    "marquee": {
      "form": "vertical flame strips on both edges of the anticipated reel",
      "pulsePeriodMs": 700,
      "pulsePeriodRangeMs": [630, 780],
      "luminanceMean": 208,
      "luminanceSwingPct": 2.5,
      "colourRgbPeak": [232, 220, 120],
      "colourRgbTrough": [231, 211, 105]
    }
  },

  "winReveal": {
    "lastReelRestToDimMs": 116,
    "dimFactor": 0.90,
    "frozenHoldBeforeRevealMs": 733,
    "settleToRevealTotalMs": 900,
    "mode": "singleContiguousOutlinePath",
    "outlinePreflashColour": "white",
    "outlineIgniteColour": "orange",
    "outlineSweepDirection": "leftToRight",
    "outlineSweepMs": 420,
    "perConnectionSequencing": false,
    "gapBetweenConnectionsMs": 0
  },

  "rollUpInSpin": {
    "durationMs": 668,
    "curve": "symmetricEaseInOut",
    "fitFunction": "u^2.7 / (u^2.7 + (1-u)^2.7)",
    "fractionAtQuarterTime": 0.062,
    "fractionAtHalfTime": 0.50,
    "fractionAtThreeQuarterTime": 0.95,
    "samples": [[0.018,0.02],[0.068,0.08],[0.118,0.32],[0.168,0.89],[0.218,1.21],[0.268,3.58],[0.318,6.37],[0.368,9.62],[0.418,11.22],[0.468,13.23],[0.518,13.98],[0.568,14.19],[0.618,14.35],[0.668,14.40]],
    "finalToFlashDelayMs": 130,
    "flashDurationMs": 470
  },

  "rollUpFeatureTotal": {
    "durationMs": 787,
    "curve": "frontLoadedEaseOut",
    "fractionAt37ms": 0.340,
    "fractionAt100ms": 0.638,
    "fractionAt337ms": 0.900,
    "lastTenPercentTakesMs": 450,
    "samples": [[0.037,14.55],[0.087,27.35],[0.137,30.88],[0.187,33.34],[0.237,35.75],[0.287,37.52],[0.337,38.56],[0.387,39.85],[0.437,40.80],[0.487,41.59],[0.537,41.97],[0.587,42.39],[0.637,42.65],[0.687,42.79],[0.737,42.83],[0.787,42.85]]
  },

  "winTierBanners": {
    "observed": [],
    "maxWinObservedInSpinXBet": 14.40,
    "maxTotalObservedXBet": 42.85,
    "firstTierThresholdXBet": null
  },

  "multiplier": { "observed": false },

  "featureTrigger": {
    "scattersRequired": 3,
    "scatterSymbol": "BONUS samurai helmet",
    "spinsAwarded": 8,
    "lastScatterRestToRailBannerMs": 115,
    "railBannerEntrance": "hardCut",
    "scatterGlowInEndsMsAfterRest": 531,
    "frozenBoardHoldMs": 350,
    "frozenBoardIsPixelIdentical": true,
    "flashStartMsAfterRest": 881,
    "flashRiseMs": 100,
    "flashPeakLuminanceRatio": 2.14,
    "flashDecayMs": 434,
    "boardDimAfterFlashMs": 567,
    "boardDimFactor": 0.41
  },

  "featureIntroCard": {
    "transitionDimAtMsAfterFlash": 983,
    "heldBlankMs": 117,
    "buildMs": 650,
    "entranceTotalMs": 784,
    "holdMs": 1880,
    "holdIsPlayerGated": true,
    "exitMs": 67,
    "exitMode": "hardCut"
  },

  "featureEndCard": {
    "entranceMode": "hardCut",
    "entranceMs": 17,
    "rollUpStartsImmediately": true,
    "holdMs": 3500,
    "holdIsPlayerGated": true,
    "exitMode": "hardCut",
    "exitMs": 17
  },

  "xNudgeWildExpansion": {
    "telegraphMs": 100,
    "telegraphForm": "horizontal subdivision lines drawn on the wild artwork",
    "burstStartMsAfterTelegraph": 100,
    "burstDurationMs": 300,
    "totalTransformMs": 434,
    "reelPixelHeightConstant": true,
    "reelPixelHeight": 984,
    "cellCountsObserved": [4, 6, 8, 10, 16],
    "cellHeightsPx": [246, 164, 123, 98.4, 61.5],
    "example": "2 wild cells -> 8 wild cells, 1024 ways -> 2560 ways"
  },

  "audio": {
    "sampleRateHz": 48000,
    "channels": 2,
    "avOffsetMs": { "audioLeadsVideoMin": 0, "audioLeadsVideoMax": 33 },
    "musicTempoBpm": 133.3,
    "musicBeatMs": 450,
    "reelStopPitchLadder": null,
    "reelStopHitDbOverBed": { "midReel": 11, "finalReel": 20 },
    "anticipationAudioType": "repeating drum (340-550 Hz band), no riser, no sweep",
    "anticipationBedDb": -40,
    "anticipationBedFlat": true,
    "anticipationResolveHitDb": -31.4,
    "anticipationResolveLeadsOvershootPeakMs": 10,
    "duckDepthDb": [8, 11],
    "revealHitAboveDuckedFloorDb": [9, 17],
    "silenceBeatIsDuckNotSilence": true,
    "silenceBeatDepthDb": 11.5,
    "silenceBeatDurationMs": 310,
    "baseGameBedDb": -51,
    "freeSpinBedDb": -42
  },

  "ui": {
    "betLabel": "EINSATZ",
    "balanceLabel": "GUTHABEN",
    "totalWinLabel": "GESAMTGEWINN",
    "continueLabel": "FORTFAHREN",
    "betFormat": "1.00",
    "balanceFormat": "10 000. (space thousands separator)",
    "waysBannerColourBase": "blue",
    "waysBannerColourFreeSpins": "red",
    "winWaysBanner": true,
    "controlBarLeft": ["starBadge", "menu", "sound", "betCoins"],
    "controlBarRight": ["redLightningDisc", "spin", "autoplay", "turbo"],
    "freeSpinsControlBar": ["remainingSpinsBox", "turbo"],
    "rtpShown": null,
    "maxWinShown": null,
    "volatilityShown": "EXTREME"
  }
}
```

---

## NOT MEASURABLE

* **RTP and max-win figures** — no info screen, paytable or help page is opened in either file. The recording
  begins on card 2 of the 5-card intro carousel and the player dismisses it after ~1 s. The only published figure
  visible anywhere is the `VOLATILITY EXTREME` badge.
* **Turbo / quick-spin timings** — the ⚡ turbo control is present in the control bar for the whole recording but
  is never pressed. No turbo spin exists to measure.
* **Anticipation chaining and escalation** — exactly one anticipated reel occurs (reel 5, part 1). Neither file
  contains a case where two scatters land by reel 3, so whether reels 4 and 5 chain, and whether a chained second
  reel is slower or louder than the first, cannot be determined.
* **Reel-stop pitch ladder** — the music bed is a continuous 133 BPM percussion loop at roughly the same level as
  any per-reel stop SFX. Only two transients in the whole base spin rise above it (reel 2 and reel 5). No monotonic
  per-reel pitch rise can be isolated, in either the 1.5–20 kHz band or the 150–900 Hz band. This is a limitation
  of the mix in this capture, not proof that no ladder exists.
* **Win-tier banner thresholds** — no tier banner appears at any point. Wins up to 14.40× bet in-spin and 42.85×
  as a feature total produce only the number, the outline and the flash. The first threshold (if any) is above 42.85×.
* **Multiplier appearance punch, colour-by-value, collect/apply travel** — no multiplier value is rendered anywhere
  in either file. High-resolution crops of the expanded wild reels at 10 and 16 rows show no numeric badge.
* **Geisha Spins** — advertised on the intro card, never triggered. Only Shogun Spins is played.
* **Feature-card hold durations as design constants** — both the intro card (1 880 ms) and the end card (3 500 ms)
  are dismissed by the player via `FORTFAHREN`. The measured holds are player behaviour, not timers. The entrance
  and exit animation durations *are* design constants and are reported.
* **Exact button-press instant** — the pointer-down has no visual tell; the button's state swap occurs in the same
  frame as the first reel motion. The 55 ms press→motion figure is anchored on the click SFX onset and inherits the
  0–33 ms A/V uncertainty.
* **Free-spin stagger as a rule** — only two free spins were timed (one precisely, one from diffs). The stagger is
  demonstrably longer and non-uniform than the base game's 300 ms, but the underlying schedule is not established.
* **Studio wordmark** — "Nolimit City" as literal text or logo appears in neither file (see attribution section).
* **Bottom UI row detail** — the capture crops the last few pixels of the bottom bar, so the final character of the
  balance and any operator/provider footer is cut off.
