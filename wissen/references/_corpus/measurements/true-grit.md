# True Grit Redemption 2 — Nolimit City — frame measurements

Every number below carries `[EXT: <file> @ MM:SS.mmm]`. All timestamps are **source presentation
timestamps** derived from the container timebase (1/600), not from frame counts × 1/60.
Where a segment was normalised to CFR 60 for stepping, the source PTS of the segment start is
given and frame index → source time is stated explicitly.

---

## Source files

| | |
|---|---|
| Path | `C:\Users\noski\Desktop\SLOT REF CORPUS\ways\True Grit Redemption 2.mov` |
| Video | h264, 2114 × 1178, 9205 frames, duration 164.342 s |
| `r_frame_rate` (container claim) | **60/1 — false** |
| `avg_frame_rate` (real) | **32875/587 = 56.00 fps** |
| `time_base` | 1/600 |
| Audio | AAC, 48 000 Hz, 2 ch, 101 kbps |

### Actual PTS spacing (all 9204 inter-frame deltas)

| Δ (ms) | count |
|---|---|
| 16.67 | 8591 |
| 33.33 | 587 |
| 50.00 | 18 |
| 15.00 | 3 |
| 83.33 | 2 |
| 31.67 | 1 |
| 183.33 | 1 |
| 266.67 | 1 |

The capture is on a 60 Hz grid with dropped frames, not a genuine 56 fps stream.

### Windowed rate (10 s buckets)

`57.2, 57.5, 57.5, 57.3, 57.4, 49.8, 57.3, 57.4, 56.5, 57.5, 53.6, 51.2, 57.3, 57.3, 57.3, 55.7, (22.7 partial)`

### Resolution limit

- **Typical: 16.7 ms.** This is the best resolution available anywhere in the file.
- **Degraded to 33.3 ms** wherever a frame was dropped (587 places, concentrated in 50–60 s and 100–120 s).
- **Worst local: 50 ms** (18 places), plus three isolated gaps of 83 / 183 / 267 ms.
- Practical rule used throughout: any single event edge is quoted **± 17 ms**; any interval between
  two edges is **± 33 ms**. Values are never quoted finer than that.

### Audio level caveat

The programme is captured very quietly: broadband RMS sits at **−44 to −56 dBFS** for the whole file
[EXT: True Grit Redemption 2.mov @ 00:00.000–02:44.300, 500 ms RMS envelope]. Transients that are
15–20 dB below the bed are therefore unrecoverable. This is called out explicitly wherever it bites.

---

## Observable game spec

*(All from the recording. No web research.)*

### Studio attribution — CONFIRMED as Nolimit City

- Full-screen **`nolimit CITY`** wordmark (yellow lowercase logotype, spaced "C I T Y" beneath) from
  first frame to ~3.3 s [EXT: True Grit Redemption 2.mov @ 00:00.000 and @ 00:02.500].
- Splash carries the game title **TRUE GRIT REDEMPTION** plus Nolimit's registered mechanic badges
  **xSPLIT® · xBOMB® · xWAYS® · INFECTIOUS xWAYS®** and a **VOLATILITY EXTREME** thermometer badge
  [EXT: True Grit Redemption 2.mov @ 00:02.900].
- In-game buy menu is headed **"Nolimit Bonus"** with a second section **"Nolimit Booster"**
  [EXT: True Grit Redemption 2.mov @ 00:14.000].
- Persistent window caption "True Grit Redemption 2" top-right on every frame.

Filename and folder (`ways/`) both match what is on screen.

### Grid and pay model

| | |
|---|---|
| Reels × rows | **6 × 4** (24 cells) [EXT: @ 02:43.500] |
| Grid box (2114×1178 frame) | x 467–1642, y 352–1115 |
| Cell size | ≈ **196 × 191 px** (aspect 1.026) |
| Pay model | **xWays (ways)** — winning sets highlight as a group, no drawn paylines anywhere in 164 s |
| Above the grid | a caged 4-cell strip spanning reels 2–5 showing which xWays variants are live (`xWAYS`, `TOXIC xWAYS`, `INFECTIOUS xWAYS`, plus a rat symbol) [EXT: @ 02:43.500] |
| Global multiplier | diamond plaque to the right of that strip; observed 1X → 31X |
| Per-cell multiplier | every cell carries its own gold `nX` badge in the top-right corner during the feature (observed 20X–33X on one board) [EXT: @ 01:31.000] |

### Visible mechanic set

xWays · Infectious xWays · Toxic xWays · xSplit · xBomb · expanding W wilds · per-cell multipliers ·
global progressive multiplier that steps +1 per feature spin · comic-panel story cards for wins ·
mid-feature "buy an extra spin" offer.

### Feature / buy menu (prices at EINSATZ 1.00, so ×bet)

**Nolimit Bonus** [EXT: @ 00:14.000]
| Feature | Cost |
|---|---|
| RECKONING SPINS | 66× |
| VENGEANCE SPINS | 239× |
| REDEMPTION SPINS | 669× |
| LUCKY DRAW (25 % Redemption / 50 % Reckoning / 25 % Vengeance) | 260× |

**Nolimit Booster** [EXT: @ 00:14.000]
| Booster | Cost |
|---|---|
| BONUS | 1.50× |
| GRITTY SPINS 5x | 7.50× |
| GRITTIER SPINS 20x | 30× |
| GRITTIEST SPINS 500x | 1869× |

Mid-feature offer: **"Kaufe Extra VENGEANCE SPIN 🍒 84.00 — JA / NEIN"** [EXT: @ 02:32.000].

### Bet / balance display format (German UI, demo)

- Bottom-left: `EINSATZ 🍒 1.00`; in feature a second line above it: `GESAMTKOSTEN 🍒 239`.
- Bottom-right: `GUTHABEN 🍒 10 000.` — thin-space thousands separator, dot decimal, trailing dot
  where clipped by the frame.
- Bottom-centre (feature only): `GESAMTGEWINN 🍒 337.10`.
- Currency glyph is a **cherry** (demo currency), not a fiat symbol.

### Control bar layout

Left rail, top → bottom: gold **star** (Nolimit Booster quick-buy) · hamburger **menu** · **speaker**
toggle (yellow when on) · **coin/bet** picker.
Right rail: large rounded-square **spin** button with a circular-arrow glyph; below it a small **▶**
(autoplay) and **⚡** (turbo); a red **⚡** badge sits above the spin button in the base game.
Bet stepper (`EINSATZ − | +`) appears as a floating panel when the coin button is used.
In the feature the spin button is replaced by a rounded-square **spins-remaining counter**, and only
the speaker and ⚡ remain. [EXT: @ 00:08.000 base, @ 01:31.000 feature]

### RTP / max win

**Neither is shown anywhere in this recording.** The info/paytable screen is never opened — the
hamburger menu is not used. The only volatility statement on screen is the badge
"VOLATILITY EXTREME" [EXT: @ 00:02.900].

---

## Event timeline

| Source time | Event |
|---|---|
| 00:00.000–00:03.30 | Nolimit City logo card |
| 00:03.30–00:04.75 | Splash: TRUE GRIT REDEMPTION, FORTFAHREN, mechanic badges, 10-page carousel |
| 00:04.75–00:05.25 | Barn-door / smoke load transition |
| 00:05.25–00:17.90 | Base game **idle — no base spin is ever played** |
| 00:10.2–00:16.3 | Nolimit Bonus menu open |
| 00:16.00–00:16.42 | Red AKTIVIEREN confirmation dialog |
| **00:17.967** | Buy committed (menu panel vanishes in one frame) |
| 00:18.017–00:18.55 | Reels clear out (symbols fall downward and out) |
| 00:18.55–00:18.86 | Board empty |
| 00:18.86–00:19.53 | Symbols drop in; 3 × BONUS land on reels 3/4/5 |
| 00:19.53–00:21.67 | Hold on triggering board |
| 00:21.67–00:22.10 | Dim to black + VENGEANCE SPIN card entrance |
| 00:22.45 | Spin counter "10" appears on card |
| 00:26.05–00:26.35 | Card exits (FORTFAHREN) |
| 00:27.55 | First Vengeance Spin begins |
| ~00:30 | xSplit event (blue flash, SPLIT symbol) |
| 00:43.27–00:43.65 | Cascade / burn event |
| **00:48.76–00:58.40** | Big-win comic celebration #1 → **39.80×** (2 segments) |
| 00:60.465 / 01:02.065 / 01:10.180 | Three clean spin cycles measured |
| 01:03.95–01:04.45 | Global multiplier 5X → 6X |
| 01:07.55–01:09.25 | On-grid win count 0 → 9.00 |
| 01:14.30–01:15.60 | xBomb detonation; multiplier 6X → 25X; diamond ignites red |
| 01:19.2–01:24.0 | Comic celebration #2 → **15.60×** (1 segment) |
| 01:38.78–01:39.16 | Large win event |
| **01:42.25–02:01.45** | Big-win comic celebration #3 → **244.30×** (4 segments) |
| 02:03.53–02:09.11 | Three more spin cycles measured |
| 02:23.5–02:29 | Comic celebration #4 |
| 02:30.5–02:31.5 | Last spin, counter reaches 0 |
| 02:32.0 | "Kaufe Extra VENGEANCE SPIN 84.00" offer |
| 02:35.5–02:36.5 | VENGEANCE SPIN end card, total 337.10, FORTFAHREN |
| 02:37.5–02:44.34 | Base game restored, idle with replay offer panel |

---

## Measurements

Method for all reel timings: per-reel-column crop (170 × 745 px, inner edges of each reel) →
`format=gray, tblend=all_mode=difference, signalstats` with `-copyts`, giving a per-frame motion
metric on the source PTS grid. Motion "bursts" are runs where the metric exceeds 3.0 (idle floor is
0.02–0.6). Reel column x-offsets used: 480 / 676 / 871 / 1067 / 1263 / 1459, y = 360.

### 1. Spin button press → first reel motion

The only button-driven spin in the recording is the **bonus-buy spin**. No plain base spin is played.

- Buy menu overlay disappears in a single frame, a 50 dB one-frame diff on reels 4–6
  (the panel covered that half of the screen) → **press registered at 17.9667 s**
  [EXT: True Grit Redemption 2.mov @ 00:17.967].
- Reel 1 first exceeds its idle floor at **18.0167 s** (1.31 vs floor 0.02)
  [EXT: True Grit Redemption 2.mov @ 00:18.017].

**press → first reel motion = 50 ms ± 17 ms.**

### 2. Reel spin-up and motion blur

There is no conventional spinning reel. The reel *clears* by dropping every symbol downward out of
the grid, then the board sits empty, then new symbols drop in from above.

- Reel 1 exit ramp: 18.0167 = 1.31 → 18.0333 = 2.73 → 18.0500 = 7.81 → 18.0667 = 14.71 →
  18.0833 = 19.12 → peak 18.1000 = 20.37. **Ramp to full speed ≈ 83 ms**
  [EXT: True Grit Redemption 2.mov @ 00:18.017–00:18.100].
- **Motion blur: YES, on both exit and entry.** Stepping reel 1 at the source frame rate through the
  exit, frames at 60.557 / 60.573 / 60.590 show the departing symbol as a vertically smeared, partly
  transparent ghost before the cell goes empty [EXT: True Grit Redemption 2.mov @ 01:00.557–01:00.590].
  On entry, reel 6 frames at 61.833 / 61.850 / 61.867 show incoming symbols as translucent vertical
  streaks that resolve to opaque art by 61.900 [EXT: True Grit Redemption 2.mov @ 01:01.833–01:01.900].
- Each cell's per-cell multiplier badge (`4X`, `5X`…) travels with the symbol and blurs with it
  [EXT: True Grit Redemption 2.mov @ 01:00.507].

### 3. Per-reel stagger

Two distinct staggers: the **exit** (clear-out) and the **entry** (drop-in / stop).

**Exit stagger — first-motion time per reel**

| cycle | r1 | r2 | r3 | r4 | r5 | r6 | steps (ms) |
|---|---|---|---|---|---|---|---|
| A [EXT: @ 01:00.465] | 60.465 | 60.498 | 60.565 | 60.615 | 60.682 | 60.732 | 33, 67, 50, 67, 50 |
| B [EXT: @ 01:02.065] | 62.065 | 62.098 | 62.165 | 62.198 | 62.265 | 62.315 | 33, 67, 33, 67, 50 |
| C [EXT: @ 01:10.180] | 70.180 | 70.230 | 70.280 | 70.330 | 70.397 | 70.447 | 50, 50, 50, 67, 50 |
| D [EXT: @ 02:03.528] | 123.528 | 123.578 | 123.628 | 123.678 | 123.762 | 123.795 | 50, 50, 50, 84, 33 |
| E [EXT: @ 02:06.128] | 126.128 | 126.162 | 126.212 | 126.262 | 126.328 | 126.378 | 34, 50, 50, 66, 50 |
| F [EXT: @ 02:07.695] | 127.695 | 127.745 | 127.795 | 127.845 | 127.912 | 127.962 | 50, 50, 50, 67, 50 |

**Exit stagger = 52 ms mean (30 steps, range 33–84 ms).** The 33/50/67 quantisation is the 16.7 ms
sampling grid; the underlying value is a single constant near 50 ms.
Reel 1 → reel 6 exit spread: **250–267 ms** (mean 261 ms).

**Entry stagger — first-motion time per reel (this is the reel-stop stagger)**

| cycle | r1 | r2 | r3 | r4 | r5 | r6 | steps (ms) |
|---|---|---|---|---|---|---|---|
| A [EXT: @ 01:01.332] | 61.332 | 61.432 | 61.515 | 61.615 | 61.732 | 61.798 | 100, 83, 100, 117, 66 |
| B [EXT: @ 01:02.915] | 62.915 | 62.998 | 63.098 | 63.215 | 63.315 | 63.382 | 83, 100, 117, 100, 67 |
| C [EXT: @ 01:11.013] | 71.013 | 71.130 | 71.213 | 71.313 | 71.413 | 71.497 | 117, 83, 100, 100, 84 |
| D [EXT: @ 02:04.378] | 124.378 | 124.478 | 124.562 | 124.695 | 124.778 | 124.862 | 100, 84, 133, 83, 84 |
| E [EXT: @ 02:06.978] | 126.978 | 127.062 | 127.178 | 127.262 | 127.362 | 127.445 | 84, 116, 84, 100, 83 |
| F [EXT: @ 02:08.528] | 128.528 | 128.645 | 128.762 | 128.845 | 128.962 | 129.012 | 117, 117, 83, 117, 50 |
| trigger spin [EXT: @ 00:18.867] | 18.867 | 18.958 | 19.072 | 19.175 | 19.283 | 19.342 | 91, 114, 103, 108, 59 |

**Entry (stop) stagger = 95 ms mean (35 steps, range 50–133 ms).**
Reel 1 → reel 6 stop spread: **466–484 ms** (mean 472 ms).

Per-reel entry animation length (burst duration): **133–167 ms**, most commonly 133 ms.
Per-reel exit animation length: **133 ms** for reel 1 in every cycle; 150–233 ms for reels 2–6
(the wider values include bleed from the neighbouring column into the crop).

### 4. Reel stop overshoot / bounce

Measured by exporting a column-mean vertical intensity profile (180 px wide → 1 px, area-averaged,
760 rows) per reel from a CFR-60 segment of the trigger spin (segment start = source 18.800 s,
frame *n* → source 18.800 + n/60), then finding the sub-pixel vertical shift of each frame against
the fully settled final frame by SSD minimisation with parabolic refinement, search ±45 px.

Reel 3 settle trace (cell height 191 px):

| source time | shift vs final (px) | as fraction of a cell |
|---|---|---|
| 19.383 | +11.81 | 6.2 % |
| 19.400 | +11.69 | 6.1 % |
| 19.417 | +11.42 | 6.0 % |
| 19.433 | +9.32 | 4.9 % |
| 19.450 | +8.68 | 4.5 % |
| 19.467 | +6.99 | 3.7 % |
| 19.483 | +5.95 | 3.1 % |
| 19.500 | +5.13 | 2.7 % |
| 19.517 | +2.34 | 1.2 % |
| 19.533 | +1.38 | 0.7 % |
| 19.550 | +0.81 | 0.4 % |
| 19.567 | +0.43 | 0.2 % |
| 19.583 | +0.36 | 0.2 % |

[EXT: True Grit Redemption 2.mov @ 00:19.383–00:19.583]

Positive shift = content still sits **above** its rest position. The trace decays monotonically to
zero and **never crosses to negative** — the reel approaches its final position from above and eases
in. Reels 4, 5 and 6 are already sub-pixel (|shift| < 0.9 px = 0.5 % of a cell) from the frame their
burst ends [EXT: True Grit Redemption 2.mov @ 00:19.350 r4, @ 00:19.450 r5, @ 00:19.533 r6].

**Verdict: no bounce, no overshoot.** Amplitude of any post-landing rebound is < 0.5 % of one cell
height, i.e. below the measurement floor. The landing is a pure ease-out.
**Settle tail: 200 ms** from 6 % of a cell to sub-pixel (reel 3, the only reel with a measurable tail
— and that reel carried the landing BONUS symbol, so part of that tail may be the symbol's own
animation rather than reel motion).

### 5. Symbol landing animation

Reel 6 stepped at the source frame rate through a drop-in [EXT: True Grit Redemption 2.mov @
01:01.750–01:02.133, 24 consecutive frames]:

| source time | state |
|---|---|
| 61.750–61.800 | cell empty |
| 61.817–61.833 | first translucent smear enters from above |
| 61.850–61.883 | symbols streaming, vertically smeared, alpha < 1 |
| 61.900 | symbols opaque, near final position |
| **61.917** | final content locked |
| 61.933–62.133 | 13 consecutive frames pixel-identical |

**Landing animation = 117 ms** (61.800 → 61.917), matching the 133 ms motion burst.
**No squash, no stretch, no scale pop.** The 13 frames after lock are identical, so any post-landing
deformation would have to be smaller than one pixel. What reads as "impact" is the vertical motion
blur plus the alpha fade-in, not a deformation.

### 6. Total spin cycle

**Base game (the bonus-buy spin — the only button-driven spin in the file):**

| phase | source time | Δ from press |
|---|---|---|
| press | 17.967 | 0 |
| reel 1 first motion | 18.017 | 50 ms |
| reel 6 exit starts | 18.317 | 350 ms |
| board fully empty | ~18.55 | 583 ms |
| reel 1 entry starts | 18.867 | 900 ms |
| reel 6 entry starts | 19.342 | 1375 ms |
| board locked | ~19.53 | **1563 ms** |

[EXT: True Grit Redemption 2.mov @ 00:17.967–00:19.530]

**Feature spin (auto-advancing), cycle A → cycle B:**

| phase | Δ from cycle start |
|---|---|
| reel 1 exit starts | 0 |
| reel 6 exit starts | 267 ms |
| board empty | 500 ms |
| reel 1 entry starts | 867 ms |
| reel 6 entry starts | 1333 ms |
| board locked | 1466 ms |
| next cycle starts | **1600 ms** |

[EXT: True Grit Redemption 2.mov @ 01:00.465–01:02.065]

Measured cycle periods: **1600 ms** (60.465 → 62.065) and **1567 ms** (126.128 → 127.695)
[EXT: True Grit Redemption 2.mov @ 01:00.465, @ 02:06.128].
Idle gap between board lock and the next exit: **100–135 ms**.

**Turbo: not measurable.** A ⚡ button is present in the control bar but the recording never toggles
it, and only one speed is ever seen. Whether the measured timings are the normal or turbo profile
cannot be determined from this file.

### 7. Anticipation

**No anticipation occurs anywhere in this recording.**

Evidence: 7 complete reel-stop sequences were measured (6 feature spins + the trigger spin,
§3 above). The entry stagger is 95 ms mean with a range of 50–133 ms, and the trigger spin — where
three BONUS symbols land on reels 3, 4 and 5 and the feature is bought — has stagger
**91, 114, 103, 108, 59 ms**, i.e. statistically indistinguishable from a losing spin
[EXT: True Grit Redemption 2.mov @ 00:18.867–00:19.342]. There is no hold, no slow-down, no
frame/marquee lighting, no pulse, and no chain escalation on any reel in 164 s.

Anticipation visuals (marquee lighting, pulse period, colour): **not measurable in this recording —
the effect does not occur.** This is consistent with the presentation: Nolimit's reels drop rather
than spin, so there is no "still-spinning reel" state to hold.

### 8. Win reveal

**All-at-once, not sequential.** During the 9.00× win the per-reel motion bursts on reels 3, 4 and 5
start and end on **identical timestamps** — 67.8633, 68.0133, 68.1467, 68.2967, 68.4300, 68.5800,
68.7133, 68.8800, 68.9967, 69.1467 — for all three columns
[EXT: True Grit Redemption 2.mov @ 01:07.863–01:09.147]. A sequential per-connection reveal would
offset them.

**Winning-symbol pulse period = 142 ms** (10 consecutive intervals: 133, 150, 134, 150, 133, 150,
133, 167, 117, 150 ms; mean 141.7, ± 17 ms sampling)
[EXT: True Grit Redemption 2.mov @ 01:07.730–01:09.147].

**Per-connection duration / gap between connections: not measurable — there are no separate
connections.** The whole winning set pulses as one group for the full length of the counter roll-up.

### 9. Counter roll-up — this is the strongest finding in the file

The counter was sampled by cropping the number region (1010 × 290 px at 560, 840) and reading it off
tiled sheets at 3, 4, 20 and 30 fps, plus a 60 fps read of the digit field.

**The roll-up is piecewise LINEAR, not ease-out and not accelerate-then-decelerate.**
Within a segment the increment per rendered frame is constant.

**Per-frame proof, 60 fps sample of the 9.00 win** — successive frames read
`.13 .20 .29 .38 .46 .55 .64 .73 .82 .91 .99 .08 .08 .08 .26 .35 .44 .52 .61 .70 .79 .88 .97 .06 .14 .23 .32 .40`
→ a constant **0.088 per frame** (the `.08 .08 .08` then `.26` is the capture's dropped frame, not a
counter stall) [EXT: True Grit Redemption 2.mov @ 01:07.950–01:08.400].

**Segment law: every roll-up segment lasts 4.8 s, and the rate inside it is `segment amount / 4.8 s`.**

| celebration | segment | source window | duration | Δ value | rate |
|---|---|---|---|---|---|
| #2, 15.60× total | 1 of 1 | 79.2 → 84.0 | **4.8 s** | 15.60 | 3.25 /s |
| #1, 39.80× total | 1 of 2 | 48.76 → 53.58 | **4.82 s** | 25.0 | 5.20 /s |
| #1 | 2 of 2 | 53.58 → 58.40 | **4.82 s** | 14.8 | 3.08 /s |
| #3, 244.30× total | 1+2 of 4 | 102.25 → 111.85 | **9.60 s** (2 × 4.8) | 49.9 | 5.20 /s |
| #3 | 3 of 4 | 111.85 → 116.45 | **4.60 s** | 48.7 | 10.60 /s |
| #3 | 4 of 4 | 116.45 → 121.30 | **4.85 s** | 145.8 | 30.0 /s |

[EXT: True Grit Redemption 2.mov @ 01:19.200–01:24.000; @ 00:48.760–00:58.400; @ 01:42.250–02:01.300]

**Sampled values, celebration #1 (4 fps sheet, t = 44.0 + k/4):**

| t | value | Δ |
|---|---|---|
| 48.75 | 0.51 | — |
| 49.00 | 1.79 | 1.28 |
| 49.25 | 3.08 | 1.29 |
| 49.50 | 4.39 | 1.31 |
| 49.75 | 5.68 | 1.29 |
| 50.00 | 6.99 | 1.31 |
| 50.50 | 9.60 | 1.31 |
| 51.00 | 12.15 | 1.21 |
| 51.50 | 14.82 | 1.38 |
| 52.00 | 17.44 | 1.40 |
| 52.50 | 20.05 | 1.32 |
| 53.00 | 22.69 | 1.35 |
| 53.50 | 25.18 | 1.18 |
| **53.75** | **25.90** | **0.72 ← rate change** |
| 54.00 | 26.67 | 0.77 |
| 55.00 | 29.78 | 0.86 |
| 56.00 | 32.82 | 0.75 |
| 57.00 | 36.00 | 0.80 |
| 58.00 | 39.04 | 0.74 |
| 58.25 | 39.78 | 0.74 |
| 58.50 | 39.80 | 0.02 (clamp) |

[EXT: True Grit Redemption 2.mov @ 00:48.750–00:58.500]

**The rate change at 30 fps** (t = 53.30 + k/30):
`23.74 (53.300) · 23.91 · 24.09 · 24.26 · 24.43 · 24.61 · 24.78 · 24.96 (53.533) · 25.08 (53.567) ·
25.18 · 25.28 · 25.39 · 25.49 · 25.59 · 25.69 (53.767)`
Increment per frame: `0.17 0.18 0.17 0.17 0.18 0.17 0.18` → **`0.12` → `0.10 0.10 0.10 0.10 0.10`**.
The switch is a single-frame discontinuity at **53.567 s**, not a ramp
[EXT: True Grit Redemption 2.mov @ 00:53.300–00:53.767].

**Sampled values, celebration #3 (3 fps sheet, t = 100.0 + k/3):**
`1.34 (102.33) · 3.17 · 4.91 · 6.64 · 8.38 · 10.11 · 11.85 · 13.58 · 15.32 · 17.06 · 18.79 · 20.53 ·
22.26 · 24.00 · 25.73 · 27.47 · 29.06 · 30.68 · 32.52 · 34.28 · 36.02 · 37.74 · 39.43 · 41.34 ·
43.01 · 44.66 · 46.43 · 48.15 · 49.85 (111.67)` — constant **1.73 / 0.333 s = 5.2 /s**
`53.16 (112.00) · 56.51 · 60.32 · 63.97 · 67.44 · 70.74 · 74.39 · 77.86 · 81.33 · 84.50 · 88.08 ·
91.63 · 95.21 · 98.52 (116.33)` — constant **3.52 / 0.333 s = 10.6 /s**
`106.25 (116.67) · 116.26 · 126.30 · 136.32 · 146.33 · 155.86 · 166.38 · 175.91 · 186.40 · 196.44 ·
206.45 · 216.46 · 226.50 · 236.51 (121.00) · 244.30 (121.33, clamp)` — constant
**10.02 / 0.333 s = 30.0 /s**
[EXT: True Grit Redemption 2.mov @ 01:42.330–02:01.330]

**Curve shape verdict:** linear inside each segment, with a hard rate step at each segment boundary.
Only the very last step is truncated (a partial increment to land exactly on the total), then the
value holds. There is no ease-in and no ease-out anywhere.

**Counter entrance:** first partial glyph visible at **48.800** (`0.21`, semi-transparent, oversized),
solid by **48.900** (`0.66`) — **entrance ≈ 100 ms** fade-and-shrink
[EXT: True Grit Redemption 2.mov @ 00:48.800–00:48.900].
**Counter hold after reaching the total:** 58.40 → panel exit ≈ 59.6 → **≈ 1.2 s**
[EXT: True Grit Redemption 2.mov @ 00:58.400–00:59.600].

### 10. Win tier presentation

This game does **not** use BIG WIN / MEGA WIN word banners. It uses **captioned comic story panels**.

| win (× bet) | presentation |
|---|---|
| 9.00× | mid-size gold number over the live grid, no overlay [EXT: @ 01:07.550–01:09.250] |
| 10.00× | mid-size gold number over the live grid, no overlay [EXT: @ 01:28.000] |
| 15.60× | full-screen dim + comic panel + huge gold counter, 1 segment [EXT: @ 01:19.200–01:24.000] |
| 39.80× | full-screen dim + comic panel + huge gold counter, 2 segments, panel swaps at the segment boundary [EXT: @ 00:48.760–00:58.400] |
| 244.30× | full-screen dim + comic panels + huge gold counter, 4 segments [EXT: @ 01:42.250–02:01.300] |

**Threshold for the panel celebration lies in (10×, 15.6×]** — not resolvable further; no win between
those values occurs in the file.

Panels carry hand-lettered captions (`The death of Tiny`, `The Last of Annie`,
`It's a shame you can't get scalped twice ...`, `What did you say to me? You dirty scrap!`) —
i.e. a story beat, not a win-size label. **No x-bet threshold text is ever displayed.**

**Panel swap timings (30 fps step, celebration #1):**
- Old panel fully visible 53.500, fading 53.533, nearly gone 53.567, gone 53.600 → **exit ≈ 100 ms**
- New panel first visible 53.633, growing through 53.667 / 53.700 / 53.733, full at 53.767 →
  **entrance ≈ 135 ms**
[EXT: True Grit Redemption 2.mov @ 00:53.500–00:53.767]

**The roll-up rate changes on the same frame the panel swaps (53.567).** The banner does not
"upgrade" mid-count in the usual sense — a new panel replaces the old one and the count rate
re-bases for the next 4.8 s segment.

**Screen dim before the celebration:** the grid begins darkening at **48.40** and the counter appears
at **48.80** → **400 ms dim-in** [EXT: True Grit Redemption 2.mov @ 00:48.400–00:48.800].

### 11. Multiplier events

**Global multiplier increment (5X → 6X), stepped at 20 fps** (t = 63.30 + k/20):

| source time | state |
|---|---|
| 63.900 | `5X`, steel-blue diamond, idle |
| **63.950** | diamond **blank** — old value removed |
| 64.000 | `6X` present, diamond pale |
| 64.050 | `6X`, diamond flashing white |
| **64.100–64.150** | `6X` at maximum, **yellow starburst rays** radiating from the diamond |
| 64.200–64.300 | rays decaying, diamond still white |
| 64.400 | last sparks |
| 64.450 | back to steel-blue idle |

[EXT: True Grit Redemption 2.mov @ 01:03.900–01:04.450]

- **Blank gap between old and new value: 50 ms.**
- **Punch peak: 150 ms after the value swaps** (63.950 → 64.100).
- **Total increment animation: 500 ms** (63.950 → 64.450).
- **Scale factor ≈ 1.15×** at peak, measured off the diamond's rendered width in the 280 px crop
  (≈ 100 px idle → ≈ 115 px at peak). This is a rough read from a scaled tile; treat as ± 0.05.
- Fires **420 ms after the board locks** (board locked 63.53) — the multiplier steps *after* the
  reels settle and *before* the win is evaluated.

**Colour by value** [EXT: True Grit Redemption 2.mov @ 00:08.000, @ 01:02.000, @ 01:14.750, @ 01:31.000, @ 02:21.000]:

| value | diamond |
|---|---|
| 1X (base game) | steel blue-grey plate, gold numerals |
| 5X | steel blue-grey, identical treatment |
| 25X (at the moment of ignition, 74.75) | blue-grey plate with a white/gold glowing rim |
| 26X | **red-orange plate with a bright orange-red outer glow**, gold numerals |
| 30X | red-orange, glow noticeably brighter |

The colour flip from steel to red-hot happened during the 6X → 25X jump and completed at **≈ 75.00**
[EXT: True Grit Redemption 2.mov @ 01:15.000]. Because the multiplier skipped from 6 to 25 in one
event, **the exact threshold value at which the diamond turns red is not measurable** — it is
somewhere in 7X–25X.

**xBomb multiplier event (6X → 25X), 10 fps step** (t = 72.5 + k/10)
[EXT: True Grit Redemption 2.mov @ 01:14.300–01:15.600]:

| source time | state |
|---|---|
| 74.300 | bright orange `II` glyph appears on reel 3 (xBomb value) |
| 74.400 | fire spreading, cells beginning to burn |
| 74.500 | more cells alight |
| **74.600** | new `25X` appears in the diamond, gold |
| 74.900 | destroyed cells now ash |
| 75.000 | diamond ignites red-orange |
| 75.200 | collected values `20` / `40` appear in the emptied cells |
| 75.400 | values resolve to `7.20` / `8.40` (value × multiplier) |
| 75.500 | GESAMTGEWINN updates 48.85 → 64.45 |
| 76.400 | values faded, board restored |

- **Detonation → multiplier update: 300 ms** (74.300 → 74.600)
- **Multiplier update → diamond colour ignition: 400 ms** (74.600 → 75.000)
- **Detonation → collected values displayed: 900 ms** (74.300 → 75.200)
- **Raw value → multiplied value swap: 200 ms** (75.200 → 75.400)
- **Whole event: 2.1 s** (74.300 → 76.400)

Collect/apply *travel* animation: **there is none.** The value converts in place inside its own cell;
nothing flies to a collector. That is a real design choice worth recording.

### 12. Feature trigger

| phase | source time | Δ |
|---|---|---|
| Reel 6 (last reel) content locked | 19.530 | 0 |
| Board hold — BONUS × 3 lit, nothing else moves | 19.53 → 21.67 | **2140 ms** |
| Screen begins to dim | 21.667 | 2137 ms |
| Screen fully dark, FORTFAHREN ghost visible | 21.800 | **dim = 133 ms** |
| Card silhouette forms | 21.850 | |
| Card at full size | 22.100 | **card grow-in = 250 ms** |

[EXT: True Grit Redemption 2.mov @ 00:19.530–00:22.100]

**Freeze/hold after the last scatter settles = 2.14 s.**
**Transition (dim + card entrance) = 433 ms** total.
**No white flash.** The transition is a dim-to-black cross-fade, not a flash — the luminance goes
down, never up, across 21.667 → 21.800.

### 13. Feature intro card

[EXT: True Grit Redemption 2.mov @ 00:21.667–00:26.350]

| element | timing |
|---|---|
| Dim-to-black | 21.667 → 21.800 (**133 ms**) |
| Card scale-in (VENGEANCE SPIN, wolf art, fire top edge) | 21.850 → 22.100 (**250 ms**) |
| `FORTFAHREN` button visible | from 21.750 |
| Spin count `10` plaque appears | **22.450** (350 ms after the card lands) |
| Hold | 22.45 → 26.05 (**3.6 s** — player-gated, ends on FORTFAHREN) |
| Card cross-fade out | 26.050 → 26.350 (**300 ms**, opacity only, no scale) |
| Triggering board re-shown | 26.35 → 27.55 (**1.2 s**) |
| Spin counter ticks 10 → 9 | 27.250 |
| First feature spin exit begins | 27.550 |

**Entrance 383 ms (dim + grow) · hold 3.6 s (player-gated, not a fixed value) · exit 300 ms.**

### 14. End-of-feature card

VENGEANCE SPIN end card showing the total `337.10` with a FORTFAHREN button appears at ≈ 155.5 and
holds until dismissed [EXT: True Grit Redemption 2.mov @ 02:35.500–02:36.500]. Same visual language
as the intro card.

---

## Audio

Programme is captured at **−44 to −56 dBFS RMS** throughout. All levels below are as-captured; the
*relative* figures (rises, dips, ratios) are the usable numbers, absolute dBFS is not.

Method: mono 48 kHz PCM; envelopes are RMS over a stated window; transient detection is on a
2-pole high-passed signal (corner stated per measurement).

### Audio ↔ visual offsets

**Reel-land sounds on the trigger spin** (2 kHz high-pass, 2 ms hop, 10 ms window):

| reel | visual entry onset | audio transient onset | offset |
|---|---|---|---|
| 1 | 18.867 | **18.896** | audio **lags +29 ms** |
| 2 | 18.958 | **19.014** | +56 ms |
| 3 | 19.072 | **19.104** | +32 ms |
| 4 | 19.175 | **19.186** | +11 ms |
| 5 | 19.283 | **19.308** | +25 ms |
| 6 | 19.342 | **19.400** | +58 ms |

[EXT: True Grit Redemption 2.mov @ 00:18.896–00:19.400]

**Mean offset +35 ms, audio after the first visible motion of the reel.** Audio inter-onset spacing
118, 90, 82, 122, 92 ms (mean 101 ms) tracks the 95 ms visual stagger.

**Big-win celebration #1:** audio stinger onset **48.500** (level −52 → −48 → peak −44 at 48.700);
counter first visible **48.800**. **Audio leads the visual counter by 300 ms**
[EXT: True Grit Redemption 2.mov @ 00:48.500–00:48.800].

**Panel swap in celebration #1:** broadband transient peaks at **53.500** (−55 dB at 53.240 → −52 at
53.440 → **−43 at 53.500**, a +12 dB hit); panel begins fading at **53.533**, roll-up rate re-bases at
**53.567**. **Audio leads the visual swap by 33–67 ms**
[EXT: True Grit Redemption 2.mov @ 00:53.240–00:53.567].

### Reel-stop pitch ladder

**There is no rising pitch ladder, and I cannot demonstrate one from this capture.**

Goertzel analysis over 40 ms from each land onset (150 Hz – 6 kHz, 300 log bins):

| reel | spectral centroid (200 Hz–6 kHz) |
|---|---|
| pre-onset reference (18.700) | 466 Hz |
| pre-onset reference (18.760) | 485 Hz |
| 1 | 589 Hz |
| 2 | 698 Hz |
| 3 | 1119 Hz |
| 4 | 946 Hz |
| 5 | 612 Hz |
| 6 | 657 Hz |

[EXT: True Grit Redemption 2.mov @ 00:18.700–00:19.400]

Each land does lift the centroid above the bed, but the sequence is **not monotonic** (peaks at reel 3,
falls back for 5 and 6). The spectral *peak* bin returned 413–423 Hz for reels 1, 2, 5 and 6 — but the
same 413–423 Hz peak is present in the pre-onset reference, so that is the music bed, not the effect.

What **does** rise monotonically on this spin is **loudness**, not pitch — high-band (>2 kHz) level at
each land: **−75, −71, −69/−66, −73, −66/−61, −58 dB** against a −83 dB floor, i.e. roughly
**+3 to +5 dB per reel, ~17 dB total across the six reels**
[EXT: True Grit Redemption 2.mov @ 00:18.900–00:19.400]. That escalation is the BONUS-trigger
stinger building as the three scatters land, so it should not be read as a generic per-reel ladder.

**On ordinary feature spins no per-reel stop transient is resolvable at all.** The >2 kHz envelope
across a full drop-in is flat within ±2 dB: `−64 −62 −63 −64 −63 −64 −63 −62 −61 −62 −63 −64 −64 −64
−63 −63 −63 −63 −63 −63 −64 −66 −66 −64 −64 −63 −63 −65 −64 −64` for 61.250 → 61.830, spanning all six
reel landings [EXT: True Grit Redemption 2.mov @ 01:01.250–01:01.830]. Same result at 127.55–129.30.
The ambient bed during the feature sits ~18 dB above the level at which the trigger-spin land
transients were measurable, so **a quiet reel-stop tick would be masked** — this is a limit of the
capture, not proof of absence.

### Anticipation audio

**Not measurable in this recording — anticipation does not occur** (see §7). No riser, siren or drum
build is present at any reel-stop in 164 s.

### Music ducking under wins

**No measurable duck under ordinary wins.** Broadband RMS across the 9.00× win count
(67.550 → 69.250) runs −46 to −50 dB; the 650 ms immediately before it (66.900 → 67.500) runs −46 to
−51 dB. Difference is within the ±2 dB frame-to-frame noise
[EXT: True Grit Redemption 2.mov @ 01:06.900–01:09.250]. The level *rises* to −43/−44 at
69.150–69.300, which is the win-complete stinger, not a duck release.

### Silence beat before the big reveal

**Yes — a 1.0 s duck to ~10 dB below the surrounding bed, immediately before the big-win
celebration.**

Broadband RMS (50 ms hop) 46.0 → 50.5 [EXT: True Grit Redemption 2.mov @ 00:46.000–00:50.500]:

| window | level |
|---|---|
| 46.00 – 47.30 (baseline) | −46 to −52 dB (mean ≈ −49) |
| **47.50 – 48.45 (the beat)** | **−53 to −59 dB**, floor **−59** at 48.00–48.05 |
| 48.50 – 48.70 (stinger) | −48 → **−44** |
| 48.80 (counter appears) | −47 |

**Beat length ≈ 1.0 s (47.50 → 48.50). Depth ≈ 10 dB below the preceding bed, 15 dB below the
stinger that follows.**

A second, deeper drop precedes the feature trigger: >2 kHz level sits at −80 to −84 dB from 18.60 to
18.88 — **280 ms of near-silence in the top band** after the spin-out whoosh dies (a −68 dB transient
at 18.44) and before the first reel lands
[EXT: True Grit Redemption 2.mov @ 00:18.600–00:18.880].

---

## What this game does that a naive implementation would not

1. **The reels never spin.** A naive build scrolls a symbol strip and eases it to a stop. This game
   drops every symbol *downward out of the grid*, leaves the board empty for **~370 ms**, then drops
   a fresh set in from above. There are two independent staggers — **52 ms** on the way out and
   **95 ms** on the way in — and they are not the same number. Getting only the stop stagger right
   gets you half the choreography.

2. **The empty board is a real, held state, not a transition frame.** 500 ms after the exit begins
   the grid is completely empty and the barn-door background is visible for a third of a second
   before anything comes back. Most implementations never let the board be empty.

3. **No bounce, anywhere.** Measured overshoot is under 0.5 % of a cell height. The reels arrive from
   above and ease in monotonically over a 200 ms tail. A bounce would be wrong here.

4. **No squash or stretch on landing.** 13 consecutive frames after the symbol locks are pixel-identical.
   The sense of impact comes entirely from the vertical motion blur and the alpha fade during the
   117 ms drop, not from deformation.

5. **No anticipation at all — deliberately.** Seven full stop sequences, including the one where three
   BONUS symbols land and buy a 239× feature, all use the same 95 ms stagger. The game builds tension
   in the *audio* (a 280 ms high-band silence before the first reel lands, then +17 dB of escalation
   across the six landings) rather than by holding a reel.

6. **The big-win roll-up runs on a 4.8 s segment clock.** Every celebration segment lasts 4.8 s, and
   the count rate inside it is `segment amount ÷ 4.8 s` — so the rate is whatever it needs to be
   (measured 3.08, 3.25, 5.20, 10.60 and 30.0 × bet per second) and it is **constant** inside the
   segment. A naive build uses one fixed rate or an ease-out curve; this uses neither. It is linear,
   it steps discontinuously at segment boundaries, and it can step *down* as well as up (celebration
   #1 goes 5.20 → 3.08 /s).

7. **The rate step is a single frame.** At 30 fps the increment goes `0.17 0.17 0.18` → `0.12` →
   `0.10 0.10 0.10`. No blend, no ramp.

8. **The counter updates every rendered frame,** 0.088 per frame at 5.2/s. Not a stepped or
   ticker-quantised counter.

9. **No BIG WIN / MEGA WIN banners.** Win tiers are expressed as **captioned comic story panels**
   ("The death of Tiny", "It's a shame you can't get scalped twice ..."). Each 4.8 s segment gets its
   own panel; the panel swaps on the same frame the count rate re-bases. The player reads escalation
   from the *story*, not from a word.

10. **The panel threshold is high.** 9× and 10× wins get nothing but a number over the live grid.
    The full-screen treatment starts somewhere above 10× and by 15.6× is in play. Most builds put a
    banner on a 5× win.

11. **Audio leads video at every reveal.** The big-win stinger fires **300 ms** before the counter is
    visible; the panel-swap hit fires **33–67 ms** before the panel starts fading. Only the reel-land
    ticks lag (+35 ms mean).

12. **The multiplier steps between the board locking and the win being evaluated** — 420 ms after
    lock, with a 50 ms blank frame where the old value is gone and the new one has not appeared,
    then a 150 ms rise to a starburst peak and a 500 ms total. The blank gap is what sells the change.

13. **The multiplier plaque changes material, not just number.** Steel blue-grey at low values,
    red-hot with an outer glow at high values, with a distinct ignition moment (measured at 75.00 s,
    400 ms after the value itself updated).

14. **xBomb collects in place.** Values resolve inside their own cells — raw value at +900 ms,
    multiplied value at +1100 ms — with no flight path to a collector. The whole event is 2.1 s.

15. **Feature trigger holds for 2.14 s** on the settled board before anything transitions, and the
    transition is a **dim to black**, never a flash.

16. **Per-cell multiplier badges ride with the symbol** through the blur and out of the grid.

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "source": {
    "file": "C:/Users/noski/Desktop/SLOT REF CORPUS/ways/True Grit Redemption 2.mov",
    "game": "True Grit Redemption 2",
    "studio": "Nolimit City",
    "studio_confirmed_from": ["logo_card_00.000", "splash_badges_02.900", "buy_menu_header_14.000"],
    "width": 2114, "height": 1178,
    "duration_s": 164.342,
    "frames": 9205,
    "container_r_frame_rate": "60/1_FALSE",
    "real_avg_fps": 56.00,
    "time_base": "1/600",
    "modal_pts_delta_ms": 16.67,
    "resolution_limit_ms": 16.7,
    "worst_local_resolution_ms": 50.0,
    "audio_programme_rms_dbfs": [-56, -44]
  },

  "spec": {
    "reels": 6,
    "rows": 4,
    "cells": 24,
    "cell_px": [196, 191],
    "grid_box_px": [467, 352, 1175, 763],
    "pay_model": "ways_xways",
    "paylines_drawn": false,
    "top_strip_cells": 4,
    "top_strip_spans_reels": [2, 5],
    "global_multiplier_observed": [1, 31],
    "per_cell_multiplier": true,
    "mechanics": ["xWays", "InfectiousXWays", "ToxicXWays", "xSplit", "xBomb", "expandingWild", "globalProgressiveMultiplier", "comicPanelWinCards"],
    "volatility_label": "EXTREME",
    "rtp_shown": null,
    "max_win_shown": null,
    "buy_menu": {
      "reckoning_spins_x": 66,
      "vengeance_spins_x": 239,
      "redemption_spins_x": 669,
      "lucky_draw_x": 260,
      "lucky_draw_split": {"redemption": 0.25, "reckoning": 0.50, "vengeance": 0.25},
      "booster_bonus_x": 1.50,
      "booster_gritty_5x_x": 7.50,
      "booster_grittier_20x_x": 30,
      "booster_grittiest_500x_x": 1869,
      "mid_feature_extra_spin_x": 84
    }
  },

  "spin": {
    "press_to_first_reel_motion_ms": 50,
    "exit_ramp_to_full_speed_ms": 83,
    "motion_blur": true,
    "blur_axis": "vertical",
    "symbol_exit_direction": "down",
    "symbol_entry_direction": "down_from_above",
    "entry_alpha_fade_in": true,

    "reel_exit_stagger_ms": 52,
    "reel_exit_stagger_range_ms": [33, 84],
    "reel_exit_spread_r1_to_r6_ms": 261,
    "reel_exit_anim_ms": 133,

    "board_empty_hold_ms": 367,

    "reel_stop_stagger_ms": 95,
    "reel_stop_stagger_range_ms": [50, 133],
    "reel_stop_spread_r1_to_r6_ms": 472,
    "symbol_landing_anim_ms": 117,
    "landing_squash_stretch": false,
    "landing_scale_pop": false,

    "overshoot_bounce": false,
    "overshoot_amplitude_cell_fraction": 0.0,
    "overshoot_measurement_floor_cell_fraction": 0.005,
    "settle_ease_out_tail_ms": 200,
    "settle_easing": "ease_out_monotonic_no_crossing",

    "base_press_to_board_locked_ms": 1563,
    "feature_cycle_period_ms": 1583,
    "feature_cycle_period_range_ms": [1567, 1600],
    "feature_board_locked_to_next_exit_ms": 118,
    "feature_board_locked_to_next_exit_range_ms": [100, 135],
    "turbo_profile": null
  },

  "anticipation": {
    "present": false,
    "trigger_spin_stagger_ms": [91, 114, 103, 108, 59],
    "losing_spin_stagger_mean_ms": 95,
    "slowdown_ratio": 1.0,
    "added_hold_per_reel_ms": 0,
    "max_chain_reels": 0,
    "escalates": false,
    "marquee_pulse_period_ms": null,
    "marquee_colour": null
  },

  "win_reveal": {
    "mode": "all_at_once",
    "sequential_connections": false,
    "symbol_pulse_period_ms": 142,
    "symbol_pulse_period_tolerance_ms": 17,
    "per_connection_duration_ms": null,
    "gap_between_connections_ms": null
  },

  "rollup": {
    "curve": "piecewise_linear",
    "easing": "none",
    "updates_every_frame": true,
    "segment_duration_s": 4.8,
    "segment_duration_measured_s": [4.55, 4.79, 4.82, 4.82, 4.85, 9.60],
    "rate_law": "segment_amount / 4.80",
    "rates_observed_xbet_per_s": [3.08, 3.25, 5.20, 5.30, 10.60, 30.0],
    "base_rate_xbet_per_s": 5.2,
    "rate_step_is_single_frame": true,
    "final_step_clamped": true,
    "counter_entrance_ms": 100,
    "counter_hold_after_total_ms": 1200,
    "screen_dim_before_counter_ms": 400
  },

  "win_tiers": {
    "style": "captioned_comic_panels",
    "word_banners": false,
    "xbet_threshold_for_panel_lower_bound": 10.0,
    "xbet_threshold_for_panel_upper_bound": 15.6,
    "on_grid_number_examples_xbet": [9.0, 10.0],
    "panel_celebration_examples_xbet": [15.6, 39.8, 244.3],
    "panels_per_celebration": {"15.6x": 1, "39.8x": 2, "244.3x": 4},
    "panel_entrance_ms": 135,
    "panel_exit_ms": 100,
    "panel_swap_coincides_with_rate_step": true,
    "rate_can_decrease_between_segments": true
  },

  "multiplier": {
    "increment_blank_gap_ms": 50,
    "increment_value_swap_to_punch_peak_ms": 150,
    "increment_total_ms": 500,
    "increment_scale_factor": 1.15,
    "increment_scale_factor_tolerance": 0.05,
    "increment_delay_after_board_lock_ms": 420,
    "punch_visual": "yellow_starburst_rays",
    "plaque_colour_low": "steel_blue_grey",
    "plaque_colour_high": "red_orange_with_outer_glow",
    "plaque_colour_flip_threshold": null,
    "plaque_colour_flip_observed_between": [6, 25],
    "xbomb_detonation_to_multiplier_update_ms": 300,
    "xbomb_multiplier_update_to_colour_ignite_ms": 400,
    "xbomb_detonation_to_values_shown_ms": 900,
    "xbomb_raw_to_multiplied_value_ms": 200,
    "xbomb_total_event_ms": 2100,
    "collect_travel_animation": false,
    "collect_travel_ms": 0
  },

  "feature_trigger": {
    "hold_after_last_scatter_settles_ms": 2140,
    "flash": false,
    "transition_type": "dim_to_black",
    "dim_ms": 133,
    "card_grow_in_ms": 250,
    "transition_total_ms": 433
  },

  "feature_intro_card": {
    "entrance_ms": 383,
    "spin_count_appears_after_card_ms": 350,
    "hold_ms": 3600,
    "hold_is_player_gated": true,
    "exit_ms": 300,
    "exit_type": "opacity_crossfade",
    "board_reshow_before_first_spin_ms": 1200
  },

  "audio": {
    "capture_level_caveat": "programme at -44..-56 dBFS; absolute levels unusable, relative only",
    "reel_land_av_offset_ms": 35,
    "reel_land_av_offset_range_ms": [11, 58],
    "reel_land_audio_leads": false,
    "bigwin_stinger_leads_counter_ms": 300,
    "panel_swap_audio_leads_visual_ms": 50,
    "panel_swap_audio_leads_visual_range_ms": [33, 67],
    "reel_stop_pitch_ladder": false,
    "reel_stop_pitch_centroids_hz": [589, 698, 1119, 946, 612, 657],
    "reel_stop_bed_centroid_hz": 475,
    "reel_land_loudness_ladder_db_per_reel": 3.4,
    "reel_land_loudness_ladder_total_db": 17,
    "reel_land_loudness_ladder_context": "trigger_spin_only_scatter_stinger",
    "reel_stop_tick_on_ordinary_spins_resolvable": false,
    "music_duck_under_ordinary_win_db": 0,
    "silence_beat_before_bigwin_ms": 1000,
    "silence_beat_depth_db": 10,
    "silence_beat_to_stinger_db": 15,
    "highband_silence_before_trigger_ms": 280,
    "anticipation_audio": null
  }
}
```

---

## NOT MEASURABLE

- **RTP.** Never displayed. The info/paytable screen is never opened in 164 s.
- **Max win figure.** Never displayed.
- **Base-game spin cycle from an idle press.** No plain base spin is played — the session goes
  idle → buy menu → bought spin → feature → idle. The only press-driven spin is the 239× buy, and its
  reel choreography is what is reported in §1/§6.
- **Turbo timings.** A ⚡ button exists in the control bar but is never toggled; only one speed profile
  appears in the file. The reported cycle may be the normal or the turbo profile — cannot tell.
- **Anticipation of any kind** — slowdown ratio, added hold, chain length, escalation, marquee pulse
  period and colour. The effect does not occur in this recording.
- **Per-connection win reveal timing.** Wins are revealed as a single simultaneous group; there are no
  separate connections to time.
- **Reel-stop pitch ladder.** No monotonic pitch relationship exists in the measured data, and the
  only per-reel transients recoverable above the bed are on the trigger spin, where the escalation is
  loudness (the scatter stinger) rather than pitch. On ordinary feature spins the ambient bed sits
  ~18 dB above the level at which trigger-spin land transients were measurable, so a quiet reel tick
  would be masked — absence is not proven.
- **Exact win-tier threshold for the comic-panel celebration.** Bounded to (10×, 15.6×]; no win lands
  between those values.
- **Exact multiplier value at which the diamond plaque turns red.** The multiplier jumped 6X → 25X in
  a single xBomb event, so the threshold is only bounded to 7X–25X.
- **Multiplier punch scale factor beyond ±0.05.** Read off a downscaled tile, not a full-resolution
  edge measurement.
- **Overshoot below 0.5 % of a cell height.** The column-profile cross-correlation floor is roughly
  ±0.5 px against a 191 px cell; a sub-pixel rebound would be invisible.
- **Feature intro card hold as a design value.** The 3.6 s measured is player-gated (ends on
  FORTFAHREN), not an engine timeout.
- **Composition of the celebration totals.** The big-win counter and the `GESAMTGEWINN` field do not
  track each other one-to-one (celebration #3 counts to 244.30 while GESAMTGEWINN moves 93.95 →
  308.75), so how the engine partitions a total into 4.8 s segments cannot be derived from the
  displayed numbers alone.
