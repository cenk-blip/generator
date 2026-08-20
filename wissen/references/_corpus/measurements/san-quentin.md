# San Quentin xWays — Nolimit City — frame measurements

All timings measured from presentation timestamps, not frame counts.
Every number carries `[EXT: <file> @ MM:SS.mmm]`.
Where a number could not be measured, it says so and why.

---

## Source files

| file | duration | container r_frame_rate | real avg_frame_rate | timebase | resolution limit |
|---|---|---|---|---|---|
| `C:\Users\noski\Desktop\SLOT REF CORPUS\ways\san quentin part 2.mp4` | 71.148 s video / 71.152 s audio | 60/1 (lie) | **2110200/42689 = 49.43 fps** | 1/600 | see below |

Video: h264, 2114x1178. Audio: aac, 48 kHz stereo.

**Frame-interval distribution** (3516 intervals, from `ffprobe -show_entries frame=pts_time`):

| interval | count | share |
|---|---|---|
| 16.67 ms (1 x 60 Hz slot) | 2831 | 80.5 % |
| 33.33 ms (2 slots) | 625 | 17.8 % |
| 50.00 ms (3 slots) | 53 | 1.5 % |
| 66.67 ms (4 slots) | 7 | 0.2 % |

min 15 ms, max 66.67 ms, mean 20.23 ms.

**Resolution limit: 20 ms typical, 17 ms best case, 67 ms worst case.**
No number in this document is quoted finer than ±17 ms, and event *durations* are
quoted to ±20–35 ms (two frame boundaries).

### Method note — why the CFR-60 resample is safe on this file

The source PTS sit on the 1/600 s timebase and 80.5 % of intervals are exactly one
60 Hz slot. Because the capture grid *is* 60 Hz with dropped frames (never a
shifted grid), resampling a short segment with `fps=60` inserts duplicates in the
gaps and never invents a new phase. A dropped frame therefore makes an event appear
**up to one 16.7 ms slot late, never early**. All slit-scan-derived times below
carry a `[0, +17 ms]` bias, which is inside the stated resolution limit.

Primary technique used throughout: **slit-scan**. A 6 px-wide vertical slice of each
reel is taken per frame and the frames are tiled horizontally, giving a
position-vs-time plot of the reel strip. Reel motion shows as diagonals; the first
column of horizontal (static) content is the stop frame. Column-to-time conversion
is exact on the CFR-60 grid.

---

## Observable game spec

Everything here is read off the recording. No web research.

### Studio attribution — CONFIRMED, with a caveat

- Window/tab title, top right of every frame: **"San Quentin xWays"** [EXT: san quentin part 2.mp4 @ 01:10.900]
- The multiplier symbol is a sheriff's badge reading **"NO LIMIT CITY … OFFICER"** around an `X2` [EXT: san quentin part 2.mp4 @ 01:10.900]
- The wild symbol is a badge reading **"NO LIMIT CITY / JUMPING WILD / OFFICER"** [EXT: san quentin part 2.mp4 @ 00:20.000]
- Left-hand plaque carries the **xWays®** registered wordmark — Nolimit City's own mechanic brand [EXT: san quentin part 2.mp4 @ 01:08.600]

Caveat: **no studio splash / loading screen and no paytable footer appear in this clip.**
The attribution rests on the in-game symbol art and the mechanic trademark, which are
unambiguous, but there is no literal "Nolimit City" logo frame to cite. Filename and
task metadata agree with what is on screen.

### Grid and pay model

- **5 reels.** Row count per reel is variable (xWays). Each reel renders a fixed-height
  window subdivided into N equal cells, plus a half-height cell at the top and one at
  the bottom (Nolimit "enhancer" positions) which may hold a symbol or show a blocked
  barred-cell graphic.
- **Ways-to-win**, not lines. Left plaque reads `<N> Gewinnwege` (ways) and is **live** —
  it counts up during a spin as xWays symbols split, and counts back down to base at the
  end of the win presentation.
- **Base ways = 243** — observed on settled boards showing 3 symbols on every reel
  [EXT: san quentin part 2.mp4 @ 00:43.600, 00:11.000]. 243 = 3^5.
- **Max observed in this clip = 4200** [EXT: san quentin part 2.mp4 @ 00:34.000].
- Cross-check of the ways formula: the settled board at 68.600 s reads **4000 Gewinnwege**
  and shows reel row counts 8 / 5 / 5 / 5 / 4 → 8·5·5·5·4 = 4000 exactly
  [EXT: san quentin part 2.mp4 @ 01:08.600]. Consistent with "ways = product of active
  cells per reel, blocked enhancer cells excluded". Stated as *consistent with*, not proven —
  I could not reconcile every frame's counter this way.
- Win label under the amount: `N Möglichkeiten gewonnen` ("N ways won"). Values seen: 1, 2, 3, 4, 8, 10.

### Visible mechanic set

| mechanic | evidence |
|---|---|
| **xWays** — a metal-plate `xWAYS` symbol lands and splits its reel into more, smaller cells | [EXT: san quentin part 2.mp4 @ 00:52.200] (reel 1), @ 00:49.500 |
| **Jumping Wild (Officer)** — wild badge that sits in the enhancer row and "jumps" down the reel | [EXT: san quentin part 2.mp4 @ 00:30.567] white column sweep down reel 2 |
| **X2 Officer multiplier** — gold badge, revealed by the Jumping Wild landing | [EXT: san quentin part 2.mp4 @ 00:30.900] |
| **x5 symbol tags** — certain symbols carry a yellow `x5` badge in the enhancer rows and persist across spins | [EXT: san quentin part 2.mp4 @ 00:49.500 vs 00:69.500] identical bottom-row x5 faces across two spins |
| **Lockdown Spins** — the free-spin feature the whole clip is inside | card `SPINS VERBLEIBEND` @ 00:10.450, `LETZTER SPIN!!!` @ 00:41.750, summary `GESPIELTE SPINS: 9` @ 01:05.800 |
| **Bonus buy** — `LOCKDOWN SPINS` panel, price `GESAMTKOSTEN 400` (400x stake) | [EXT: san quentin part 2.mp4 @ 01:10.900] |
| **Jumping Wild collection rail** — 4 grey badge slots down the right edge of the base game | [EXT: san quentin part 2.mp4 @ 01:08.600] |

### Bet / balance display format

German localisation, `DEMO` badge top-left, cherry glyph as currency icon (social/sweeps currency).

| field | label | format | example |
|---|---|---|---|
| stake | `EINSATZ` | 2 dp | `🍒 1.00` |
| bonus-buy cost | `GESAMTKOSTEN` | integer | `🍒 400` |
| running win | `GESAMTGEWINN` | 2 dp, `.` separator | `🍒 144.60` |
| balance | `GUTHABEN` | integer, space thousands sep | `🍒 9 741` |
| summary card | `GESAMTGEWINN` | 2 dp, **`,` separator** | `144,60` |

Note the inconsistency: the status bar uses `144.60`, the summary card uses `144,60`
[EXT: san quentin part 2.mp4 @ 01:08.600 vs 01:05.800].

### Control bar layout

Base game, buy panel open [EXT: san quentin part 2.mp4 @ 01:10.900]:

- Left rail, top→bottom: star badge, hamburger menu (3 bars), speaker toggle (yellow when on), coin/bet-selector
- Bottom left: `GESAMTKOSTEN` above `EINSATZ`
- Bottom centre: `GESAMTGEWINN`
- Bottom right: `GUTHABEN`, headset (support) in the corner
- Right rail: large circular **spin** button (play triangle) and **turbo** (lightning bolt) beside it
- Buy flow: a closable `LOCKDOWN SPINS` card sits above a large circular arrow button carrying the price `🍒 400`

Inside the feature the right rail shows a **spins-remaining badge** (rounded rectangle with the
count) where the spin button sits, plus the turbo bolt. Counts observed 3 → 2 → 1 → 0
[EXT: san quentin part 2.mp4 @ 00:07.000, 00:24.300, 00:59.000].

### RTP / max win shown on screen

- **Max win: `GEWINNE BIS ZU 150 000 X`** (win up to 150,000x) — permanently displayed top-left
  [EXT: san quentin part 2.mp4 @ 01:08.600]
- **RTP: not shown.** The info/paytable screen is never opened in this recording.

---

## Event timeline

The clip is the tail of a Lockdown Spins round: the last 4 of 9 free spins, the big-win
banner, the round summary, and ~3.5 s of base game. Spin A is already in progress at t=0.

| t (s) | event |
|---|---|
| 0.000 – 3.900 | spin A already running (reels dark/blurred) |
| 4.583 / 5.520 / 6.440 / 7.400 / 7.967 | spin A reels 1–5 come to rest |
| 6.517 – 6.883 | stopped-reel dim ramp (anticipation cue) |
| ~8.30 – 10.10 | win presentation, `0.75` / `3 Möglichkeiten gewonnen` |
| 10.300 – 11.350 | interstitial card `SPINS VERBLEIBEND 2` |
| 11.483 | spin B starts (board dim begins) |
| 11.920 | all reels at full blur |
| 16.970 / 17.930 / 18.870 / 19.830 / 20.770 | spin B reels 1–5 come to rest |
| 21.650 – 23.550 | sequential per-way-group win reveals (5 groups) |
| 23.600 – 25.000 | aggregate roll-up 0 → **15.95** |
| 25.000 – 25.900 | win explosion + money confetti |
| 26.200 – 28.200 | interstitial card `SPINS VERBLEIBEND 1` |
| 28.283 | spin C starts |
| 30.567 – 31.100 | mid-spin **Jumping Wild → X2** reveal on reel 2 |
| 34.780 / 35.780 / 36.700 / 37.650 / 38.250 | spin C reels 1–5 come to rest |
| 39.600 – 40.500 | win reveal + roll-up to **2.00** |
| 41.600 – 43.150 | interstitial card `LETZTER SPIN!!!` |
| 43.298 | spin D starts |
| 48.800 / 49.780 / 50.750 / 51.720 / 52.700 | spin D reels 1–5 come to rest |
| 52.900 – 54.800 | sequential win-group reveals |
| 54.810 – 56.480 | roll-up 0 → **15.00** |
| 56.550 – 57.500 | full-screen white explosion + money rain, counter hidden |
| 57.650 – 57.800 | **SHOW ME THE MONEY** big-win banner enters |
| 57.600 – 62.030 | banner roll-up 15.00 → **27.00** |
| 62.150 – 62.300 | banner exits in an explosion |
| 63.200 – 65.000 | board shows `27.00` / `8 Möglichkeiten gewonnen` |
| 65.400 – 65.800 | round summary fades in: `GESAMTGEWINN 144,60`, `GESPIELTE SPINS: 9`, `FORTFAHREN` |
| 67.530 – 67.670 | summary exits, base game returns |
| 68.600 – 71.148 | base game idle, Lockdown Spins buy panel |

---

## Measurements

### 1. Spin button press → first reel motion

**Not measurable in this recording.** The entire clip is inside an auto-played free-spin
round; no manual spin press occurs, and the recording ends with the base game idle
[EXT: san quentin part 2.mp4 @ 01:08.600 – 01:11.148].

### 2. Spin start-up and motion blur

Motion blur **is** used, and it is heavy: at full speed the reel strip smears into a
near-uniform dark column, which is why frame-differencing reports *low* activity during
the fast phase [EXT: san quentin part 2.mp4 @ 00:43.600].

Spin start is a **board-dim ramp**: the settled board fades down, then the reels are
already at speed.

| spin | dim begins | fully blurred | spin-up |
|---|---|---|---|
| B | 11.483 | 11.920 | **437 ms** |
| C | 28.283 | 28.717 | **434 ms** |
| D | 43.298 | 43.715 | **417 ms** |

[EXT: san quentin part 2.mp4 @ 00:11.483, 00:28.283, 00:43.298]
Mean spin-up **429 ms ±20 ms**.

Free-fall duration (all reels blurred → reel 1 rest):
- spin B 11.920 → 16.970 = **5.05 s**
- spin D 43.715 → 48.800 = **5.09 s**
- spin C 28.717 → 34.780 = **6.06 s** — the outlier; spin C is the one that ran a mid-spin
  Jumping Wild → X2 reveal at 30.567 – 31.100 [EXT: san quentin part 2.mp4 @ 00:30.567]

### 3. Per-reel stop stagger — the headline number

Measured by slit-scan: last blurred column → first static column, per reel.

| spin | r1 | r2 | r3 | r4 | r5 |
|---|---|---|---|---|---|
| A | 4.583 | 5.520 | 6.440 | 7.400 | 7.967 |
| B | 16.970 | 17.930 | 18.870 | 19.830 | 20.770 |
| C | 34.780 | 35.780 | 36.700 | 37.650 | 38.250 |
| D | 48.800 | 49.780 | 50.750 | 51.720 | 52.700 |

[EXT: san quentin part 2.mp4 @ 00:04.583 … 00:52.700]

Gaps (ms):

| spin | 1→2 | 2→3 | 3→4 | 4→5 |
|---|---|---|---|---|
| A | 937 | 920 | 960 | **567** |
| B | 960 | 940 | 960 | 940 |
| C | 1000 | 920 | 950 | **600** |
| D | 980 | 970 | 970 | 980 |

**Reels 1→4 stagger: mean 956 ms, range 920–1000 ms, sd ≈ 24 ms (n=12).**
This is ~5x the stagger of a conventional slot. Inside Lockdown Spins the board takes
**3.90 s** to come to rest end-to-end [EXT: san quentin part 2.mp4 @ 00:48.800 → 00:52.700].

Independently corroborated by audio: a 900–4500 Hz transient fires at every one of the
20 stops, at +0 to +50 ms of the visual stop (see Audio).

### 4. Reel stop overshoot / bounce

**No bounce.** Slit-scan at 24–64 px per frame across reel 4 (spin A) and reel 5 (spin D):

- Blur ends at 7.400; the strip continues to drift **downward** for ~3 frames and is static
  from 7.450 [EXT: san quentin part 2.mp4 @ 00:07.400 – 00:07.450]
- Residual displacement over that settle ≈ 15 px against a 249 px cell = **0.06 cell height**
- **No rebound in the opposite direction is visible at any magnification.** It is a
  terminal ease, not a spring.
- Settle complete within **≤ 2 frames (≤ 33 ms)** of the last blurred frame.

### 5. Symbol landing animation

Frame-by-frame filmstrip of reel 5 landing, 14 consecutive 60 Hz slots
[EXT: san quentin part 2.mp4 @ 00:52.640 – 00:53.100]:

- frame @ 52.690 — still blurred
- frame @ 52.707 — fully sharp, final size, final position
- frames @ 52.723 – 52.857 — no change at all
- frames @ 52.873 – 53.090 — non-participating symbols **fade down** (SOAP goes from full
  saturation to ~40 % brightness), participating symbols (X2 badge, x5 face) stay lit

**There is no squash, no stretch, no scale overshoot on symbol landing.** The symbol
snaps from blur to final in one frame. The only post-landing animation is the
selective dim, which starts ~170 ms after the reel rests and runs ~220 ms.

Exception: **enhancer reveals do animate.** The Jumping Wild → X2 reveal is a
full punch (section 9).

### 6. Total spin cycle

Free-spin cycle, dim-start → last reel at rest:

| spin | start | last reel rest | cycle |
|---|---|---|---|
| B | 11.483 | 20.770 | **9.29 s** |
| C | 28.283 | 38.250 | **9.97 s** |
| D | 43.298 | 52.700 | **9.40 s** |

Spin-to-spin period including win presentation and interstitial card:
- B→C: 11.483 → 28.283 = **16.80 s**
- C→D: 28.283 → 43.298 = **15.02 s**

[EXT: san quentin part 2.mp4 @ 00:11.483, 00:28.283, 00:43.298]

**Turbo: not measurable.** The turbo (lightning) button is present in the control bar
but is never engaged in this clip, and no base spin occurs, so there is no normal-vs-turbo
comparison and no base-game spin cycle number.

### 7. Anticipation

Two distinct anticipation devices, both measured.

**(a) Stopped-reel dim, triggered on reel 3.** When reel 3 comes to rest, the already-stopped
reels fade down and stay dim until the last reel lands.

| spin | reel 3 rest | dim starts | dim steady | ramp | r1 luminance drop | r2 luminance drop |
|---|---|---|---|---|---|---|
| A | 6.440 | 6.517 (+77 ms) | 6.883 | **366 ms** | 91.0 → 57.0 (−37 %) | 86.0 → 33.3 (−61 %) |
| B | 18.870 | 18.900 (+30 ms) | 19.300 | **400 ms** | 91.0 → 74.0 (−19 %) | 74.2 → 57.6 (−22 %) |
| D | 50.750 | 50.815 (+65 ms) | 51.165 | **350 ms** | 85.5 → 79.2 (−7 %) | 86.5 → 66.8 (−23 %) |

[EXT: san quentin part 2.mp4 @ 00:06.517, 00:18.900, 00:50.815]

Ramp **350–400 ms**, latency after reel 3 rests **30–80 ms**. The luminance drop varies
wildly by content (−7 % to −61 %) because it is **not a uniform alpha overlay** — held/
participating symbols (Jumping Wild, framed cells, the X2 badge) stay at full brightness
while ordinary symbols grey out. Confirmed visually [EXT: san quentin part 2.mp4 @ 00:07.000
and 00:52.200]: reels 1–3 greyed, reels 4–5 lit, the reel-5 X2 badge glowing at full.

**(b) Final-reel hold — bimodal.** The reel 4 → reel 5 gap is not a single value:

| spin | 4→5 gap | that spin's total win |
|---|---|---|
| A | **567 ms** | 0.75x |
| C | **600 ms** | 2.00x |
| B | **940 ms** | 15.95x |
| D | **980 ms** | 27.00x |

[EXT: san quentin part 2.mp4 @ 00:07.400/00:07.967, 00:37.650/00:38.250, 00:19.830/00:20.770, 00:51.720/00:52.700]

Clean bimodality with no intermediate values, and the long hold occurred on both
big-win spins and the short hold on both small-win spins. **Added hold ≈ +380 ms on the
last reel.** n=4 — this is a strong hint of a final-reel anticipation but it is not proven,
and I cannot rule out that reel 5 was simply waiting for an xWays split animation on reel 4
to finish (that animation is visible on spin B, reel 4, 19.83 – 20.83
[EXT: san quentin part 2.mp4 @ 00:19.830]).

**Escalation across reels: none.** Reels 1→4 stagger is flat within ±25 ms; there is no
reel-over-reel ramp.

**Anticipation visuals: no frame/marquee lighting and no pulse.** I checked the frames
where only reel 5 is still spinning [EXT: san quentin part 2.mp4 @ 00:52.200]: there is no
border glow, no coloured marquee, no pulsing element on the pending reel. The cue is
purely the dimming of its neighbours plus the extended hold. **No pulse period is
measurable because there is no pulse.**

### 8. Win reveal — sequential, then aggregate

Two-phase. Measured at 20 fps on spin B [EXT: san quentin part 2.mp4 @ 00:21.500 – 00:23.800].

**Phase 1 — per-way-group reveals, one at a time:**

| group | flash-in | value shown | label |
|---|---|---|---|
| 1 | 21.650 | `0.50` @ 21.850 | `1 Möglichkeiten gewonnen` |
| 2 | 22.400 | `0.80` @ 22.350 | `2 Möglichkeiten gewonnen` |
| 3 | 22.750 | `0.45` @ 22.550 | `3 Möglichkeiten gewonnen` |
| 4 | 23.100 | `2.00` @ 22.950 | `1 Möglichkeiten gewonnen` |
| 5 | ~23.300 | `9.00` @ 23.250 | `3 Möglichkeiten gewonnen` |

- **First connection holds ~650–700 ms** (21.650 → 22.330)
- **Subsequent connections advance every ~350 ms** (7 frames at 20 fps: 22.350 → 22.700 → 23.050 → 23.400)
- **Gap between connections ≈ 0 ms — they crossfade.** At 22.550 two labels are on screen
  simultaneously [EXT: san quentin part 2.mp4 @ 00:22.550]
- Each group opens with a **white flash on the participating cells (~100 ms)**, then settles
  into a coloured frame. Frame colour tracks the symbol, not the win size: blue/white for
  the first two groups, **green/yellow** for the soap group, **red/pink** for the high-value groups
  [EXT: san quentin part 2.mp4 @ 00:22.750, 00:23.100]

**Phase 2 — aggregate roll-up** starts immediately after the last group.
Last-reel-rest → first group flash: 20.770 → 21.650 = **880 ms** [EXT: san quentin part 2.mp4 @ 00:20.770 – 00:21.650].

### 9. Counter roll-up — sampled curve

This is the most useful measurement in the file. Three roll-ups sampled every 5 frames
(83.3 ms) at 12 fps.

#### 9a. Normal roll-up, spin B, 0 → 15.95 [EXT: san quentin part 2.mp4 @ 00:23.600 – 00:25.000]

| t (s) | value | | t (s) | value |
|---|---|---|---|---|
| 23.600 | 0.41 | | 24.333 | 12.51 |
| 23.667 | 1.84 | | 24.400 | 13.18 |
| 23.733 | 3.23 | | 24.467 | 13.78 |
| 23.800 | 4.58 | | 24.533 | 14.30 |
| 23.867 | 5.90 | | 24.600 | 14.76 |
| 23.933 | 7.00 | | 24.667 | 15.14 |
| 24.000 | 8.10 | | 24.733 | 15.44 |
| 24.067 | 9.12 | | 24.800 | 15.68 |
| 24.133 | 10.08 | | 24.867 | 15.84 |
| 24.200 | 10.97 | | 24.933 | 15.93 |
| 24.267 | 11.77 | | 25.000 | 15.95 |

**Duration 1.42 s.** Start 23.57, target reached 24.99.

#### 9b. Normal roll-up, spin D, 0 → 15.00 [EXT: san quentin part 2.mp4 @ 00:54.810 – 00:56.480]

`1.14 · 2.51 · 3.81 · 5.06 · 6.21 · 7.31 · 8.33 · 9.28 · 10.15 · 10.94 · 11.67 · 12.33 ·
12.91 · 13.43 · 13.86 · 14.23 · 14.53 · 14.72 · 14.91 · 14.99 · 15.00` at 83.3 ms steps
from 54.850.

**Duration 1.67 s.**

#### 9c. Big-win banner roll-up, 15.00 → 27.00 [EXT: san quentin part 2.mp4 @ 00:57.600 – 01:02.030]

| t (s) | value | | t (s) | value | | t (s) | value |
|---|---|---|---|---|---|---|---|
| 57.633 | 15.08 | | 59.383 | 22.54 | | 61.133 | 26.40 |
| 57.800 | 15.95 | | 59.550 | 23.06 | | 61.300 | 26.56 |
| 57.967 | 16.78 | | 59.717 | 23.54 | | 61.467 | 26.73 |
| 58.133 | 17.58 | | 59.883 | 24.00 | | 61.633 | 26.85 |
| 58.300 | 18.35 | | 60.050 | 24.43 | | 61.800 | 26.93 |
| 58.467 | 19.08 | | 60.217 | 24.82 | | 61.967 | 26.98 |
| 58.633 | 19.78 | | 60.383 | 25.18 | | 62.050 | **27.00** |
| 58.800 | 20.45 | | 60.550 | 25.51 | | | |
| 58.967 | 21.09 | | 60.717 | 25.80 | | | |
| 59.133 | 21.69 | | 60.883 | 26.07 | | | |
| 59.300 | 22.26 | | 61.050 | 26.29 | | | |

**Duration ≈ 4.43–4.53 s** (display start 57.600, display target 62.030 — the true
animation runs a few tens of ms longer than the 2-dp display shows).

#### Curve shape — **easeOutQuad, fitted, k = 2.00**

Fitting `remaining(t) = total · (1 − p)^k` with `p = (t−t0)/D`:

| roll-up | sample | fitted k |
|---|---|---|
| 9b | t=55.267 | 2.05 |
| 9b | t=55.683 | 2.02 |
| 9b | t=56.100 | 2.00 |
| 9b | t=56.350 | 2.00 |
| 9a | t=24.000 | 2.00 |
| 9a | t=24.400 | 2.00 |
| 9a | t=24.733 | 1.99 |
| 9c | t=58.967 | 2.01 |
| 9c | t=60.217 | 2.00 |
| 9c | t=61.467 | 1.99 |

**k = 2.00 ± 0.03 across three independent roll-ups.**
That is **pure ease-out (decelerating from the first frame)** — not linear, and
**not accelerate-then-decelerate**. The very first sampled step is already the largest:
in 9c the step sizes go 0.44 → 0.43 → 0.42 → … → 0.01, monotonically decreasing.

Duration is **not proportional to amount**: 15.95 took 1.42 s, 15.00 took 1.67 s, and the
12.00 banner increment took 4.4 s. Duration is set by presentation tier, not by value.

Balance and total-win commit **at the end** of the roll-up, not during: `GUTHABEN` jumps
9 597 → 9 741 and `GESAMTGEWINN` jumps 117.60 → 144.60 at 62.100, i.e. 50 ms after the
counter reads 27.00 [EXT: san quentin part 2.mp4 @ 01:02.100].

### 10. Win tier banners

| tier | trigger observed | effect |
|---|---|---|
| plain | 0.75x, 2.00x | number + coloured frames only, no extra effect |
| explosion | 15.95x, 27.00x | full-screen white flash + money-bill confetti + red board glow |
| **SHOW ME THE MONEY** | 27.00x only | full illustrated banner + long roll-up |

**Thresholds bracketed, not exact** (only 4 wins in the clip):
- explosion threshold: **> 2.00x and ≤ 15.95x**
- banner threshold: **> 15.95x and ≤ 27.00x** (15.95x got the explosion but *no* banner
  [EXT: san quentin part 2.mp4 @ 00:25.000]; 27.00x got both [EXT: san quentin part 2.mp4 @ 00:57.650])

**Banner timings** [EXT: san quentin part 2.mp4 @ 00:57.650 – 01:02.300]:

| phase | window | duration |
|---|---|---|
| entrance (first pixel → fully in) | 57.650 → 57.800 | **150 ms** |
| hold | 57.800 → 62.150 | **4.35 s** |
| exit (explodes, gone) | 62.150 → 62.300 | **150 ms** |
| total on screen | 57.650 → 62.300 | **4.65 s** |

**The banner does NOT upgrade mid-count.** It enters at 57.650 while the counter reads
`15.00`, i.e. **before** the roll-up that carries the win to 27.00 even starts (roll-up
begins 57.600–57.633). The presentation is scheduled from the already-known final total,
not triggered by the counter crossing a threshold in flight. [EXT: san quentin part 2.mp4 @ 00:57.600 – 00:57.650]

Pre-banner beat: after the explosion the counter is **hidden for 900 ms**
(56.700 → 57.600) while money rains and the board glows red, then the number reappears at
`15.00` and the banner arrives 50 ms later [EXT: san quentin part 2.mp4 @ 00:56.700 – 00:57.650].

### 11. Multiplier events

Only one multiplier event occurs: a **Jumping Wild → X2 Officer** reveal on reel 2, mid-spin,
sampled at 30 fps [EXT: san quentin part 2.mp4 @ 00:30.300 – 00:31.500].

| t (s) | state |
|---|---|
| 30.300 – 30.550 | `JUMPING WILD` badge sits in reel 2's top enhancer cell |
| **30.567** | **white column flash sweeps the full height of reel 2** (the "jump") |
| 30.600 – 30.667 | white column fades, cyan cell-divider lines appear (reel splits into ~6 cells) |
| 30.700 – 30.733 | pink/red badge shape forms |
| 30.767 | officer character + gold plaque begin to scale up, orange flare |
| **30.900** | `X2` legible, glow and footprint at maximum |
| 30.933 – 31.067 | glow decays, plaque contracts |
| **31.100** | settled at final size, glow gone |

- **Appearance punch: 30.567 → 31.100 = 533 ms total**; the pop from first badge shape to
  peak is 30.700 → 30.900 = **200 ms**, and the contraction to rest is 30.900 → 31.100 = **200 ms**
- **Scale factor at peak ≈ 1.5–1.7x the settled footprint** — measured off the tile strip,
  so ±0.15; the character's arms move as part of the art, which makes an exact uniform-scale
  number unavailable
- **Colour: gold/orange badge on a red star-field cell.** Only `x2` occurs in this clip, so
  **colour-by-value is not measurable** — there is no second multiplier value to compare against
- **Collect / apply travel: does not exist in this game.** The X2 stays in its cell and is
  applied in place; there is no fly-to-target animation. Verified across the whole clip —
  the X2 badge is still sitting in reel 5 at 01:10.900 [EXT: san quentin part 2.mp4 @ 01:10.900]

### 12. Feature trigger

**Not measurable in this recording.** The clip begins with the feature already running
(spin 3 of 9 remaining). No scatter landing, no freeze/hold, no feature-entry transition
occurs. `part 2` of the capture — the trigger is presumably in part 1, which was not supplied.

### 13. Feature intro card

The *entry* intro card is not in this clip (see 12). What **is** measurable is the
**inter-spin interstitial card**, which uses the same treatment:

| card | fade-in | hold | fade-out | total |
|---|---|---|---|---|
| `SPINS VERBLEIBEND 2` | 10.300 → 10.450 (**150 ms**) | 10.450 → 11.200 (**750 ms**) | 11.200 → 11.350 (**150 ms**) | 1.05 s |
| `LETZTER SPIN!!!` | 41.600 → 41.750 (**150 ms**) | 41.750 → 43.050 (**1.30 s**) | 43.050 → 43.150 (**100 ms**) | 1.55 s |

[EXT: san quentin part 2.mp4 @ 00:10.300, 00:41.600]

**The last-spin card is held 550 ms longer than the ordinary counter card.**
The card is text-only over the dimmed board — no panel, no background plate.
Gap from card exit to next spin start: 130 ms (card 1) / 150 ms (card 2).

### 14. Round summary card

[EXT: san quentin part 2.mp4 @ 01:05.000 – 01:07.670]

| phase | window | duration |
|---|---|---|
| board win-frames fade | 65.000 → 65.330 | 330 ms |
| `GESAMTGEWINN 144,60` fades in | 65.400 → 65.800 | **400 ms** |
| `FORTFAHREN` button fades in | 65.667 → 65.800 | 133 ms (lags the amount by ~270 ms) |
| hold | 65.800 → 67.530 | **1.73 s** |
| exit / crossfade to base game | 67.530 → 67.670 | **140 ms** |

**The summary amount does not roll up** — it appears already at its final value.
`GESPIELTE SPINS: 9` is shown beneath it.

### 15. Ways counter behaviour (distinctive — not on the standard list)

The `Gewinnwege` plaque is animated in both directions:

- **Counts up during the spin** as xWays symbols split reels. Spin A: 243 → 544 → 1152 →
  1808 → 2625 across 1.0 → 4.0 s [EXT: san quentin part 2.mp4 @ 00:01.000 – 00:04.000]
- The counter is already at its final value **before the last reel lands**: 4000 is shown at
  52.200 while reel 5 is still spinning [EXT: san quentin part 2.mp4 @ 00:52.200]
- **Counts back down to 243** at the end of the win presentation:
  - 2625 → 243 over 9.050 → 9.600 = **550 ms** [EXT: san quentin part 2.mp4 @ 00:09.050]
  - 4200 → 243 over 40.300 → 41.000 = **700 ms** [EXT: san quentin part 2.mp4 @ 00:40.300]
  - The count-down is itself eased: 4200 · 3829 · 2861 · 2194 · 1636 · 1464 · 1025 · 788 ·
    553 · 450 · 353 · 243 at 50 ms steps — big steps first, tapering. Same ease-out family
    as the win counter.

---

## Audio

Source: 48 kHz stereo AAC, extracted to `pcm_s16le`. Envelopes computed at **5 ms**
(`asetnsamples=n=240` + `astats reset=1`) and 4-band envelopes at **10 ms**
(bands A 150–400 Hz, B 400–900 Hz, C 900–2000 Hz, D 2000–4500 Hz).

**Capture level caveat:** the game audio in this recording is quiet — full-band RMS sits
between −65 and −36 dBFS for the entire clip. All level *differences* below are reliable;
absolute dBFS values are not a statement about the game's own mix.

### Reel-stop transients and A/V offset

A 900–4500 Hz transient is present at **all 20 reel stops**. Peak time of the band-D
envelope inside a [visual − 30 ms, visual + 140 ms] window:

| spin | r1 | r2 | r3 | r4 | r5 |
|---|---|---|---|---|---|
| A | +17 ms | +10 ms | +50 ms | +20 ms | −10 ms |
| B | +20 ms | +20 ms | +20 ms | +20 ms | +50 ms |
| C | +20 ms | 0 ms | +40 ms | +10 ms | +40 ms |
| D | +40 ms | +40 ms | +20 ms | +20 ms | +20 ms |

**Mean offset +23 ms, median +20 ms, range −10 to +50 ms** (n=20).
Given a 20 ms video resolution limit, the honest statement is:
**the reel-stop sound lands within one frame of the visual stop, with a consistent
tendency to lag by about one frame (+20 ms).** It never leads.

### Reel-stop pitch ladder — **not present**

Comparing the spectral tilt of the stop transient (band C level minus band D level) across
reels within a spin:

| spin | r1 | r2 | r3 | r4 | r5 |
|---|---|---|---|---|---|
| A | +0.8 dB | −1.2 | −0.3 | −1.7 | −0.4 |
| D | −1.3 dB | −1.2 | −0.7 | −1.9 | −0.8 |

No monotonic trend; spread ±1.2 dB with no ordering. **There is no pitch ladder — each
reel stop is the same sample.** What *does* change is level: within a spin the transient
tends to get **1–3 dB louder** from reel 1 to reel 5 (spin D band D: −64.1 → −63.8 → −63.7
→ −60.9 → −61.6 dB), but this is not consistent across all four spins and I will not
claim it as a designed escalation.

### Anticipation audio

**No riser, no siren, no drum roll on the anticipated reel.** The band means during the
staggered-stop phase (48.9–52.6 s) are indistinguishable from the free-fall spin phase
(44.5–48.0 s): A −57.0 vs −57.7 dB, B −61.7 vs −61.7 dB. **The anticipation is silent** —
this game withholds the audio cue that almost every competitor uses.

There **is** a win-detection stinger. At 21.330 a harmonic stack appears at 1300–2100 Hz
with partials to 3600 Hz [EXT: san quentin part 2.mp4 @ 00:21.330], followed by hits at
21.690 and 21.910. The first hit lands **320 ms before the first visual win highlight**
at 21.650. **The win music leads the win visual by ~320 ms.**

### Music ducking

Mean band levels (dB) by phase:

| phase | A 150–400 | B 400–900 | C 900–2000 | D 2000–4500 |
|---|---|---|---|---|
| base game idle (68.4–71.1) | −64.7 | −66.9 | −74.4 | −81.9 |
| feature, reels spinning (44.5–48.0) | −57.7 | −61.7 | −67.5 | −69.3 |
| feature, staggered stops (48.9–52.6) | −57.0 | −61.7 | −68.6 | −71.3 |
| **win reveal + roll-up (21.4–25.0)** | **−50.7** | **−54.0** | **−59.4** | **−63.5** |
| explosion peak (56.50–56.85) | −52.0 | −55.3 | −61.3 | −63.1 |
| **big-win banner roll-up (57.8–62.1)** | **−59.9** | **−65.3** | −69.3 | −73.0 |
| interstitial card hold (10.45–11.20) | −61.0 | −64.0 | −72.3 | −78.9 |
| summary card (65.6–67.4) | −60.4 | −62.7 | −69.5 | −72.2 |

Two separate ducks:

1. **Under the interstitial cards the bed drops ~4 dB** (A −57 → −61, B −62 → −64)
   relative to the spinning phase.
2. **Under the big-win banner the bed drops ~2–4 dB** (A −57.7 → −59.9, B −61.7 → −65.3).
   Counter-intuitively the banner phase is *quieter* than the spin phase: the base music
   is ducked out and replaced by a sparse tick-and-stinger bed, so the mean falls even
   though the peaks are large.

Ordinary win presentation is the **loudest** sustained phase, +7 dB over the spin bed.

Entering the feature is ~7–12 dB louder than base-game idle across all bands.

### Silence beat before the big reveal — **yes, 600 ms**

[EXT: san quentin part 2.mp4 @ 00:56.900 – 00:57.500]

| t (s) | full-band RMS |
|---|---|
| 56.5–56.8 (explosion) | −37.4 dB peak |
| 56.90 | −50.7 |
| 57.00 | −50.1 |
| 57.10 | −50.0 |
| 57.20 | −52.6 |
| 57.30 | −53.3 |
| 57.40 | −55.5 |
| **57.50** | **−40.8 (banner stinger)** |

A **600 ms decrescendo**, 8 dB below the win-presentation level and 15 dB below the
explosion peak, and it gets progressively quieter across the window rather than being a
flat gate. The banner stinger hits at 57.58–57.60, **50–70 ms before the banner's first
visible pixel at 57.650**.

A shorter version precedes the round summary: a 200 ms dip to −60.5 dB at 65.0 before the
card fades in at 65.400 [EXT: san quentin part 2.mp4 @ 01:05.000].

### Other A/V offsets

| event | audio onset | visual | offset |
|---|---|---|---|
| big-win explosion | 56.52 (hi-band) | 56.55 (first flash frame) | audio leads ~30 ms |
| banner entrance stinger | 57.58 | 57.650 | audio leads ~50–70 ms |
| banner exit explosion | 62.18 | 62.150 | audio lags ~30 ms |
| spin-B explosion | 25.06 | 25.000 | audio lags ~60 ms |

Spread is −70 to +60 ms with no consistent sign. Given a 20 ms video limit and a 5 ms
audio limit, the honest reading is **transient events are synced to within ±60 ms;
sustained musical cues (win stinger, banner stinger) deliberately lead their visuals by
50–320 ms.**

### Loud non-game transients

Two events at −18.2 dB (68.30 s) and −19.2 dB (69.70 s) sit ~18 dB above everything else in
the clip and have flat full-spectrum signatures. These are almost certainly OS/UI click
sounds from the capture session, not game audio, and should be ignored.

---

## What this game does that a naive implementation would not

1. **A ~955 ms reel-to-reel stop stagger inside the feature.** Not 150 ms. Not 250 ms. The
   board takes 3.9 s to come to rest end-to-end, every spin, and it does not feel padded
   because every gap is filled with reveal animation. A naive engine picks one small
   stagger constant and ships a feature that reads as identical to the base game.

2. **The anticipation is silent and subtractive.** There is no riser, no siren, no drum
   roll, no glowing frame, no pulsing marquee. The cue is that the *already-stopped* reels
   fade down over 350–400 ms, 30–80 ms after reel 3 rests. Attention is directed by taking
   light away from what's finished, not by adding light to what's pending. Measured:
   spinning-phase and stopping-phase band levels are within 0.7 dB of each other.

3. **The dim is content-aware, not an alpha overlay.** Luminance drops between 7 % and 61 %
   depending on the reel, because participating symbols, wilds and multipliers stay at full
   brightness while ordinary symbols grey out. A naive implementation stamps a 40 % black
   rect over the stopped reels and loses the entire read.

4. **Wins are revealed connection-by-connection with a hard cadence, and the connections
   crossfade rather than gap.** First connection holds 650–700 ms, every subsequent one
   advances at 350 ms, and at the handover both labels are on screen at once. There is no
   dead frame between connections.

5. **easeOutQuad everywhere, with k = 2.00 measured to ±0.03 across three independent
   roll-ups.** Not linear. Not an accelerate-then-decelerate S-curve. The first frame of the
   count is the fastest frame. The same ease is reused for the *ways counter counting back
   down* to 243 at the end of the presentation — a detail nobody would think to animate at all.

6. **Roll-up duration is set by tier, not by amount.** 15.95x rolled in 1.42 s, 15.00x in
   1.67 s, and a 12.00x increment inside the big-win banner took 4.4 s. A naive engine
   makes duration a function of win/bet and gets a big win that counts up in half a second.

7. **The big-win banner is scheduled from the known final total, not triggered by the
   counter.** It enters at 57.650 while the display still reads 15.00, before the roll-up
   to 27.00 has started. There is no mid-count banner upgrade. Getting this wrong produces
   the classic bug where a banner pops in halfway through a count.

8. **A 900 ms hole with no counter at all before the big reveal**, filled with explosion and
   falling money, then the number reappears at its pre-roll value and only *then* does the
   banner arrive. The audio under that hole is a 600 ms decrescendo, not a hard mute.

9. **Balance commits at the end of the roll-up, not during.** `GUTHABEN` and `GESAMTGEWINN`
   both step once, 50 ms after the counter reaches target.

10. **No squash, no stretch, no bounce on symbol landing.** The symbol goes from motion blur
    to final size and final position in one frame, with under 0.06 cell height of residual
    ease and zero rebound. The "life" is added afterward by the selective dim, ~170 ms later.
    A naive implementation adds a spring overshoot and makes 5 reels of it look cheap.

11. **The last-spin card is held 550 ms longer** than the ordinary spins-remaining card
    (1.30 s vs 750 ms), with identical 150 ms fades. Same asset, different weight.

12. **Win-frame colour tracks the symbol tier, not the win size** — blue for low symbols,
    green/yellow for mid, red/pink for high — so a big win from low symbols still reads
    "blue". That is a deliberate refusal to use colour as a value channel.

13. **The multiplier never travels.** No collect, no fly-to-target, no impact. The X2 lands
    in its cell, punches to ~1.5–1.7x over 200 ms, contracts over 200 ms, and stays there —
    still visible in the base game three seconds after the round ends.

14. **The ways counter is a live, eased, bidirectional readout** that reaches its final value
    *before the last reel lands* and then eases back to 243 over 550–700 ms once the win is
    paid. Most implementations treat "ways" as a static label.

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "game": "San Quentin xWays",
  "studio": "Nolimit City",
  "source": {
    "file": "C:\\Users\\noski\\Desktop\\SLOT REF CORPUS\\ways\\san quentin part 2.mp4",
    "durationSec": 71.148,
    "realAvgFps": 49.43,
    "timebase": "1/600",
    "resolutionLimitMs": 20,
    "resolutionLimitWorstMs": 67,
    "contextCaptured": "free-spin feature only (Lockdown Spins, last 4 of 9 spins) + 3.5s base game idle"
  },
  "spec": {
    "reels": 5,
    "rowsPerReelBase": 3,
    "rowsPerReelMaxObserved": 8,
    "payModel": "ways",
    "waysBase": 243,
    "waysMaxObserved": 4200,
    "waysFormula": "product of active cells per reel; blocked enhancer cells excluded (consistent with 8*5*5*5*4=4000 observed)",
    "maxWinX": 150000,
    "rtpShownOnScreen": null,
    "bonusBuy": { "name": "LOCKDOWN SPINS", "priceXBet": 400 },
    "mechanics": ["xWays", "JumpingWild", "X2OfficerMultiplier", "x5SymbolTags", "EnhancerRows", "LockdownSpins"],
    "locale": "de-DE",
    "currencyGlyph": "cherry",
    "betDisplayDecimals": 2,
    "balanceDisplayDecimals": 0
  },
  "spin": {
    "spinUpMs": 429,
    "spinUpRangeMs": [417, 437],
    "motionBlur": true,
    "freeFallBeforeFirstStopMs": 5070,
    "freeFallWithMidSpinEventMs": 6060,
    "reelStopStaggerMs": 956,
    "reelStopStaggerRangeMs": [920, 1000],
    "reelStopStaggerSdMs": 24,
    "finalReelExtraHoldMs": 380,
    "finalReelGapShortMs": 584,
    "finalReelGapLongMs": 960,
    "boardSettleSpanMs": 3900,
    "featureSpinCycleMs": 9550,
    "featureSpinCycleRangeMs": [9290, 9970],
    "featureSpinToSpinPeriodMs": 15910,
    "baseSpinCycleMs": null,
    "turboSpinCycleMs": null
  },
  "reelStop": {
    "overshoot": false,
    "bounceAmplitudeCells": 0.06,
    "bounceDirection": "terminal ease only, no rebound",
    "settleMs": 33,
    "symbolLandSquashStretch": false,
    "symbolLandScaleOvershoot": 1.0,
    "postLandDimDelayMs": 170,
    "postLandDimDurationMs": 220
  },
  "anticipation": {
    "trigger": "reel 3 comes to rest",
    "visualCue": "already-stopped reels fade down; content-aware, not uniform alpha",
    "dimLatencyMs": 57,
    "dimLatencyRangeMs": [30, 80],
    "dimRampMs": 372,
    "dimRampRangeMs": [350, 400],
    "dimLuminanceDropPct": [7, 61],
    "marqueePulse": false,
    "marqueePulsePeriodMs": null,
    "marqueeColour": null,
    "audioCue": false,
    "escalatesPerReel": false,
    "maxChainedReels": 1
  },
  "winReveal": {
    "mode": "sequential-then-aggregate",
    "lastReelToFirstHighlightMs": 880,
    "firstConnectionHoldMs": 675,
    "subsequentConnectionStepMs": 350,
    "connectionGapMs": 0,
    "connectionCrossfade": true,
    "connectionFlashInMs": 100,
    "frameColourBySymbolTier": { "low": "blue", "mid": "green-yellow", "high": "red-pink" },
    "labelFormat": "N Möglichkeiten gewonnen"
  },
  "rollup": {
    "easing": "easeOutQuad",
    "fittedExponent": 2.00,
    "fittedExponentTolerance": 0.03,
    "formula": "value = start + (target-start) * (1 - pow(1 - t/D, 2))",
    "normalDurationMs": 1545,
    "normalDurationRangeMs": [1420, 1680],
    "bigWinDurationMs": 4450,
    "bigWinDurationRangeMs": [4430, 4530],
    "durationScalesWithAmount": false,
    "balanceCommit": "on complete",
    "balanceCommitDelayMs": 50
  },
  "winTiers": [
    { "name": "plain", "minXBet": 0, "maxXBetObserved": 2.0, "effect": "coloured frames + number" },
    { "name": "explosion", "thresholdXBetBracket": [2.0, 15.95], "effect": "white flash + money confetti + red board glow" },
    { "name": "SHOW ME THE MONEY", "thresholdXBetBracket": [15.95, 27.0], "effect": "illustrated banner + long rollup" }
  ],
  "bigWinBanner": {
    "entranceMs": 150,
    "holdMs": 4350,
    "exitMs": 150,
    "totalMs": 4650,
    "exitStyle": "explodes into white flash",
    "upgradesMidRollup": false,
    "scheduledFromFinalTotal": true,
    "counterHiddenBeforeBannerMs": 900
  },
  "multiplier": {
    "valuesObserved": [2],
    "colourByValue": null,
    "revealTotalMs": 533,
    "punchUpMs": 200,
    "punchSettleMs": 200,
    "peakScaleFactor": 1.6,
    "peakScaleTolerance": 0.15,
    "travelToTarget": false,
    "travelMs": null,
    "impactMs": null,
    "persistsAcrossRound": true
  },
  "interstitialCards": {
    "spinsRemaining": { "fadeInMs": 150, "holdMs": 750, "fadeOutMs": 150 },
    "lastSpin":       { "fadeInMs": 150, "holdMs": 1300, "fadeOutMs": 100 },
    "cardExitToSpinStartMs": 140,
    "style": "text only over dimmed board, no panel"
  },
  "roundSummary": {
    "boardFadeMs": 330,
    "amountFadeInMs": 400,
    "buttonFadeInDelayMs": 267,
    "holdMs": 1730,
    "exitMs": 140,
    "amountRollsUp": false
  },
  "waysCounter": {
    "animatesUpDuringSpin": true,
    "reachesFinalBeforeLastReel": true,
    "countDownToBaseMs": 625,
    "countDownRangeMs": [550, 700],
    "countDownEasing": "easeOut"
  },
  "audio": {
    "sampleRateHz": 48000,
    "channels": 2,
    "reelStopSfx": true,
    "reelStopAvOffsetMs": 23,
    "reelStopAvOffsetRangeMs": [-10, 50],
    "reelStopPitchLadder": false,
    "reelStopPitchStepSemitones": 0,
    "reelStopLevelEscalationDb": 2,
    "reelStopLevelEscalationConfirmed": false,
    "anticipationAudio": false,
    "winStingerLeadsVisualMs": 320,
    "bannerStingerLeadsVisualMs": 60,
    "musicDuckUnderBannerDb": -3,
    "musicDuckUnderInterstitialDb": -4,
    "winPresentationBoostDb": 7,
    "featureVsBaseBoostDb": 8,
    "silenceBeatBeforeBigRevealMs": 600,
    "silenceBeatDepthDb": -8,
    "silenceBeatShape": "decrescendo, not gate",
    "silenceBeatBeforeSummaryMs": 200
  }
}
```

---

## NOT MEASURABLE

| item | why |
|---|---|
| Spin button press → first reel motion | The whole clip is an auto-played free-spin round. No manual spin occurs; the recording ends with the base game idle and no press. |
| Base-game spin cycle (press → settled → idle) | No base spin is played. Only ~3.5 s of base-game idle at the tail. |
| Turbo timings, normal-vs-turbo comparison | The turbo (lightning) button is visible but never engaged. |
| Feature trigger: scatter freeze/hold, flash, transition ms | This is "part 2"; the feature is already running at t=0. The trigger is presumably in part 1, which was not supplied. |
| Feature intro card entrance/hold/exit | Same reason. Inter-spin interstitial cards were measured instead and are reported under §13. |
| RTP figure | No info/paytable screen is opened. Only the max-win figure (150,000x) is on screen. |
| Studio logo / loading screen frame | Never shown. Attribution rests on the "NO LIMIT CITY … OFFICER" symbol art and the xWays® trademark, both unambiguous, plus the "San Quentin xWays" window title. |
| Multiplier colour-by-value | Only `x2` appears. No second value to compare against. |
| Multiplier collect/apply travel and impact | This game does not do it — the multiplier is applied in place and never travels. Reported as an architectural fact, not a gap. |
| Reel-stop pitch ladder step in semitones | Measured and found absent: spectral tilt across reels 1–5 varies ±1.2 dB with no ordering. The value is 0, not unknown. |
| Anticipation marquee pulse period / colour | Measured and found absent: no border glow, no marquee, no pulse on the pending reel. |
| Exact win-tier thresholds | Only 4 wins in the clip. Thresholds are bracketed (explosion: >2.00x, ≤15.95x; banner: >15.95x, ≤27.00x), not pinned. |
| Precise per-reel row/ways derivation for every frame | The 8·5·5·5·4 = 4000 cross-check works on the settled base-game board, and 3^5 = 243 works on clean boards, but I could not reconcile every intermediate frame's counter value. The counter animates mid-spin, so many sampled values are transient. |
| Reel physics velocity in cells/sec | The blur is heavy enough that individual symbol boundaries are not resolvable during the fast phase, so strip velocity cannot be measured, only the stop instants. |
| Absolute game mix levels | Capture level is low (−65 to −36 dBFS overall). Level *differences* between phases are reliable; absolute dBFS is not a statement about the game's own mix. |
