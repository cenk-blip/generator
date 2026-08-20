# Tombstone R.I.P. — Nolimit City — frame measurements

Measured 2026-08-07 from two macOS screen captures. Every number carries `[EXT: <file> @ MM:SS.mmm]`.
All timestamps are **video presentation timestamps** read from the stream (`drawtext=%{pts:flt}` burned into
contact sheets, cross-checked against `ffprobe frame=pts_time`). No frame counting was used.

**Studio attribution — CONFIRMED from the recording, not the filename.**
The loading splash is the yellow `NOLIMIT` / `C I T Y` wordmark with the "OVER THE LIMIT" skull tape badge
[EXT: part 1 @ 00:24.200]. The game-intro carousel footer carries the trademark row
`xSPLIT® · xBET™ · xNUDGE® · xRIP™ · VOLATILITY INSANE` [EXT: part 1 @ 00:27.900] — the xNudge/xSplit/xBet
family is Nolimit City's registered mechanic set. Title plate reads `TOMBSTONE R.I.P` in every frame.
Client wrapper is a Stake-branded German-locale casino shell (`DEMO-MODUS`, `EINSATZ`, `GUTHABEN`).

---

## Source files

| | part 1 | part 2 |
|---|---|---|
| path | `C:\Users\noski\Desktop\SLOT REF CORPUS\ways\tombstone rip part 1.mov` | `C:\Users\noski\Desktop\SLOT REF CORPUS\ways\tombstone rip part 2.mov` |
| container duration | 35.9645 s | 270.7239 s |
| resolution | 2114 × 1178 | 2114 × 1178 |
| video codec / timebase | h264 / 1/600 | h264 / 1/600 |
| `r_frame_rate` (lies) | 60/1 | 60/1 |
| real `avg_frame_rate` | 941400/21559 = **43.66 fps** | 2629800/81217 = **32.38 fps** |
| decoded frames | 1569 | 8766 |
| audio | 48 kHz stereo AAC, **start_time = 0.423167 s** | 48 kHz stereo AAC, start_time = 0 |

**Resolution limit — this varies WITHIN each file and I measured it locally rather than trusting the average.**
The true PTS grid is 1/600 in both files. While the UI is quiet the PTS step is exactly 10 ticks (16.667 ms,
60 fps); while reels spin or a full-screen animation plays the step doubles to 20 ticks (33.33 ms, 30 fps),
with occasional single dropped frames.

* part 1 — verified 16.67 ms steps at 29.18–29.85 s, 33.33 ms steps at 30.05–30.30 s.
  **Effective limit: 16.7 ms on static screens, 33.3 ms during reel motion. File-average 22.9 ms.**
* part 2 — verified 16.67 ms steps at 243.5–248.2 s, 33.33 ms steps at 8.9–14.5 s.
  **Effective limit: 16.7 ms on static screens, 33.3 ms during animation. File-average 30.9 ms.**

Every event time below is quoted as the midpoint between the last frame in the old state and the first frame
in the new state, with ± half the local frame gap. **No number is reported finer than ±8 ms, and most are ±17 ms.**

There is one capture stall in part 1 at 30.898–30.982 s where all five reel-difference channels drop to
≈0 for 84 ms — that is a screen-capture hitch, not a game freeze. It is excluded from all measurements.

---

## Observable game spec

*(everything here is read off the screen; nothing is web research)*

| item | observed |
|---|---|
| grid | 5 reels, **2-3-3-3-2** visible rows in the base state (outer reels 2 high, inner reels 3 high) [EXT: part 1 @ 00:29.700] |
| pay model | **WAYS**. Top-left plaque reads `108 WAYS` in the base state — 2×3×3×3×2 = 108 exactly [EXT: part 1 @ 00:29.700]. Plaque updates live to `210 WAYS` / `216 WAYS` when symbols split or a reel becomes a single full-reel wild [EXT: part 2 @ 04:02.14 = 242.14 s shows `216 WAYS`] |
| win readout | winning combos are shown as a way-count, e.g. `1.20 / 6 WAYS` with sub-components `0.80 / 4 WAYS` and `0.40 / 2 WAYS` [EXT: part 1 @ 00:33.715] |
| cell geometry | inner reels ≈ 222 × 273 px; outer reels ≈ 201 × 288 px at 2114×1178 (outer cells are ~5 % taller) |
| mechanic badges | `xSPLIT®`, `xBET™`, `xNUDGE®`, `xRIP™` [EXT: part 1 @ 00:27.900] |
| in-game mechanic plaques | `xSPLIT` on the left shelf, `xNUDGE` on the right shelf, permanently visible under the reels [EXT: part 1 @ 00:29.700] |
| volatility rating | `VOLATILITY INSANE` with a thermometer icon on the intro carousel [EXT: part 1 @ 00:27.900] |
| intro carousel | 6 pages (6 dots). Page 1 shows three hanging WILD characters over an `xNUDGE` logo, plus `xSPLIT` and `REEL SPLIT` panels [EXT: part 1 @ 00:27.900] |
| features seen | xNudge wild that carries its own multiplier (`x11`, `x12`, `x44`, `x45` printed on the wild), xSplit (row/reel splitting → ways count rises), `HANG` scatter, `BOOTHILL` free spins with a persistent global multiplier that only ever rises |
| bonus buy menu | header `Nolimit Bonus`. Two buys: **`HANG EM HIGH` — 8 Freespins — 70×**, **`BOOTHILL` — 10 Freespins — 3 000×** [EXT: part 2 @ 00:04.433] |
| bet booster | header `Nolimit Booster`. One option: **`xBET` — 1.10×** stake [EXT: part 2 @ 00:04.433] |
| bet display | bottom-left `EINSATZ 🍒 1.00`; when a buy is active it is replaced/joined by `GESAMTKOSTEN 🍒 3 000` [EXT: part 2 @ 00:05.333] |
| balance display | bottom-right `GUTHABEN 🍒 10 000` → `9 999` after a 1.00 spin [EXT: part 1 @ 00:29.765]; `GEWINN` / `GESAMTGEWINN` appears in the same bar during/after a win |
| control bar layout | **left column (top→bottom):** yellow star = bonus-buy, hamburger = menu, speaker = sound, coin = stake. **right column (top→bottom):** red circle-bolt = Nolimit Bonus quick button, large rounded-square SPIN, ▶ = autoplay, ⚡ = turbo. Bet on the far bottom-left, balance on the far bottom-right, `BRVTALITY - THEN YOU DIE` engraved on the plank between them |
| free-spins HUD | ways plaque top-left, **global multiplier plaque top-right (`x1` … `x19`)**, spins-remaining in a rounded square on the right rail, a `BOOTHILL` next-wild preview panel bottom-left showing the upcoming wild and its multiplier [EXT: part 2 @ 00:30.500] |
| feature end card | `LEAVE TOMBSTONE WHILE YOU CAN` + total + `Gespielte Spins: 10` [EXT: part 2 @ 04:23.72 = 263.72 s] |
| Easter egg symbol | a wild reading `IN MEMORY OF STOFFE - 2021` [EXT: part 2 @ 00:30.500] |
| **RTP / max win** | **NOT SHOWN.** The paytable/info screen is never opened in either recording. No RTP %, no max-win multiplier appears anywhere on screen. |

---

## Event timeline

| # | file | time (s) | event |
|---|---|---|---|
| 1 | part 1 | 0.0 – 11.0 | operator age/quiz gate (German) |
| 2 | part 1 | 12.0 – 21.0 | intro carousel + first base board |
| 3 | part 1 | 24.20 | **NOLIMIT CITY loading splash** |
| 4 | part 1 | 27.25 – 28.20 | intro carousel, `FORTFAHREN` |
| 5 | part 1 | **29.7565** | **base spin press** (balance 10 000 → 9 999, control cluster hides) |
| 6 | part 1 | 29.798 – 31.792 | reel spin, five staggered stops |
| 7 | part 1 | 32.18 – 33.50 | winning-symbol kill animation (character draws + blood) |
| 8 | part 1 | 33.515 | win amount `1.20 / 6 WAYS` appears |
| 9 | part 1 | ≈34.44 | spin controls return (idle) |
| 10 | part 2 | 3.02 – 4.00 | red "buy costs are deducted every spin" modal, `AKTIVIEREN` |
| 11 | part 2 | 4.07 – 5.27 | Nolimit Bonus panel, BOOTHILL 3 000 selected |
| 12 | part 2 | **5.275** | **bonus-buy spin press** (panel closes) |
| 13 | part 2 | 6.083 / 6.53 / 6.71 / 7.00 / 7.383 | reels 1–5 come to rest, three `HANG` scatters land |
| 14 | part 2 | **7.400** | **full-screen trigger flash** (all crops spike simultaneously) |
| 15 | part 2 | 7.40 – 8.867 | HANG symbols burn in place (1467 ms hold) |
| 16 | part 2 | **8.8833** | **instant blackout, one frame** |
| 17 | part 2 | 8.883 – 13.683 | `EDDA GIRL` character card fades/parallaxes in and holds |
| 18 | part 2 | 13.683 – 13.767 | hard cut to `BOOTHILL` card |
| 19 | part 2 | 14.45 – 18.398 | BOOTHILL card static hold (3948 ms) |
| 20 | part 2 | 18.398 – 18.648 | `10 Freespins` fades in |
| 21 | part 2 | 18.715 | `FORTFAHREN` button appears |
| 22 | part 2 | **20.383** | player clicks FORTFAHREN |
| 23 | part 2 | 20.398 – 21.28 | transition into the free-spins board |
| 24 | part 2 | 21 – 261 | 10 free spins, global multiplier x1 → x19 |
| 25 | part 2 | 30.0983 | multiplier x1 → x2, reel-4 anticipation column lights |
| 26 | part 2 | 30.4483 – 32.870 | **reel-4 anticipation hold, 2422 ms** |
| 27 | part 2 | 243.55 – 260.807 | **four-tier win roll-up, 0 → 3 009.60** |
| 28 | part 2 | 261.74 – 263.723 | feature summary card counts 0 → 4 430.50 |
| 29 | part 2 | 265.05 – 265.54 | return to base game |

---

## Measurements

### 1. Spin button press → first reel motion

Press is defined by two simultaneous, unambiguous state changes: the balance debit and the control-cluster hide.

* Last idle frame: `GUTHABEN 10 000`, spin/menu/stake buttons drawn [EXT: part 1 @ 00:29.7483]
* First committed frame: `GUTHABEN 9 999`, cluster gone [EXT: part 1 @ 00:29.7650]
* **Press = 29.7565 ± 8 ms** [EXT: part 1 @ 00:29.757]
* First frame with any reel displacement (reel 2) [EXT: part 1 @ 00:29.7983]
* **press → first reel motion = 42 ms (bounded 33–50 ms)** [EXT: part 1 @ 00:29.798]

Cross-check on the bonus-buy spin: panel closes at 5.2833, first reel displacement at 5.3167
→ **33 ms** [EXT: part 2 @ 00:05.317]. Both spins land in a 33–50 ms window.

### 2. Reel spin-up and motion blur

* Reels do **not** wind back. There is no reverse nudge before release — cross-correlation of the reel-1
  row profile gives +1.86 px then 0 then +54.27 px, all downward [EXT: part 1 @ 00:29.817 → 00:29.850].
* Motion onset is staggered by only one to two frames across the five reels: r2 29.7983, r1 29.8150,
  r3 29.8317, all five moving by 29.8483 [EXT: part 1 @ 00:29.798–00:29.848].
  **Total start spread ≈ 50 ms**, and that is at the edge of the 16.7 ms resolution — treat it as
  "all reels start together within ~50 ms", not as a designed stagger.
* Ramp to full speed ≈ **150 ms** (29.798 → 29.950, at which point inter-frame displacement exceeds the
  90-px search window) [EXT: part 1 @ 00:29.95].
* **Motion blur: YES, heavy directional vertical smear.** Symbol detail is completely destroyed —
  a spinning reel is a vertical streak with only broad light/dark banding surviving
  [EXT: part 1 @ 00:30.100, crop 520,140 1100×850].

### 3. Per-reel stop stagger

Stop = last frame with non-zero vertical displacement → first frame with zero displacement AND zero
frame-difference. Both metrics agree.

| reel | last moving frame | first still frame | stop time | Δ from previous reel |
|---|---|---|---|---|
| 1 | 30.5333 | 30.5667 | **30.550 ± 17 ms** | — |
| 2 | 30.8833 | 30.9000 | **30.892 ± 8 ms** | **342 ms** |
| 3 | 31.2167 | 31.2500 | **31.233 ± 17 ms** | **341 ms** |
| 4 | 31.5333 | 31.5667 | **31.550 ± 17 ms** | **317 ms** (bounded 283–350) |
| 5 | 31.7833 | 31.8000 | **31.792 ± 8 ms** | **242 ms** (bounded 217–267) |

[EXT: part 1 @ 00:30.550 / 00:30.892 / 00:31.233 / 00:31.550 / 00:31.792]

**Reels 1→4 are on a metronomic 341 ms cadence. Reel 5 arrives ~100 ms early (242 ms).** That last gap is
outside the measurement error and is repeatable in shape on the second spin measured
(part 2 buy spin: 6.083 / 6.53 / 6.71 / 7.00 / 7.383 — but that spin's inner stops are contaminated by
`HANG` landing animations so I do not quote its stagger as ground truth).

Reel 1 leaves the press by **793 ms** (30.550 − 29.757); reel 5 by **2036 ms**.

### 4. Reel stop overshoot / bounce

**There is no positional bounce. None. On any reel.**

Sub-pixel cross-correlation of the reel row profile after each stop returns displacement 0.00 px with
correlation quality exactly 1.000 for every subsequent frame — the frames are pixel-identical
[EXT: part 1 @ 00:30.567–00:30.617, 00:31.583–00:31.917].

The final approach is a clean decelerate-to-zero:

| reel 4 frame | Δy (px) | interval | implied speed |
|---|---|---|---|
| 31.4667 | 66.93 | 16.7 ms | ≈4000 px/s |
| 31.4833 | 40.72 | 16.7 ms | ≈2440 px/s |
| 31.5167 | 21.36 | 33.3 ms | ≈640 px/s |
| 31.5333 | 5.96 | 16.7 ms | ≈357 px/s |
| 31.5667 | 0.00 | 33.3 ms | 0 |

[EXT: part 1 @ 00:31.467–00:31.567]. Reel 5 has an identical profile (51.11 / 71.24 / 49.15 / 15.36 / 0.01)
[EXT: part 1 @ 00:31.717–00:31.800].

**Final-approach travel = 135 px ≈ 0.49 cell height, over ~85–100 ms. Overshoot amplitude = 0.00 cell.**

### 5. Symbol landing animation

What *does* happen after a reel is positionally at rest is a **non-translational landing pop**: exactly one
frame, ~33 ms after the reel stops, in which the difference metric spikes to 20–24 while measured vertical
displacement stays at 0.00–0.03 px.

* reel 4: still at 31.5667, landing-pop frame at 31.5650–31.5817 (diff 19.37 → 0.10) [EXT: part 1 @ 00:31.573]
* reel 5: still at 31.8000, landing-pop frame at 31.8317 (diff 24.09, Δy 0.03 px), settled 31.8483
  [EXT: part 1 @ 00:31.832]

**So: no squash, no stretch, no vertical overshoot — a single-frame in-place brightness/edge change ~33 ms
after rest, resolved 50 ms later.** Amplitude cannot be broken out further at 16.7 ms resolution.

### 6. Total base spin cycle

| leg | value | source |
|---|---|---|
| press → first motion | 42 ms | [EXT: part 1 @ 00:29.757 → 00:29.798] |
| press → reel 1 at rest | 793 ms | [EXT: part 1 @ 00:30.550] |
| press → all five at rest | **2036 ms** | [EXT: part 1 @ 00:31.792] |
| board at rest → win animation starts | 388 ms (dead hold, board pixel-identical 31.85 → 32.18) | [EXT: part 1 @ 00:32.182] |
| win symbol animation | 1333 ms | [EXT: part 1 @ 00:32.182 → 00:33.515] |
| board at rest → win amount on screen | **1723 ms** | [EXT: part 1 @ 00:33.515] |
| press → controls re-enabled | **≈4684 ms** (winning spin) | [EXT: part 1 @ 00:34.44] |

Bonus-buy spin cross-check: press 5.275 → last reel at rest 7.383 = **2108 ms** [EXT: part 2 @ 00:07.383].

**Turbo cycle: not measurable — the ⚡ turbo button is present in the control bar but is never engaged in
either recording. Every spin observed runs at the normal 2.04–2.11 s cadence.**

### 7. Anticipation

Anticipation does occur, but not in the classic "last reel slows down" form.

* **Trigger:** in free spins, once four reels have settled, one remaining reel is held in motion behind a
  vertical golden light column. In the instance measured it is **reel 4, not reel 5**
  [EXT: part 2 @ 00:30.098].
* **Onset:** the column lights on a single frame — reel-4 mean luminance jumps 91.65 → 138.15
  [EXT: part 2 @ 00:30.065 → 00:30.098], i.e. **+50 % brightness in ≤33 ms**.
* **Other reels settle** at 30.4483 (r1/r2/r3/r5 difference all ≤0.05) [EXT: part 2 @ 00:30.448].
* **Anticipated reel lands** at 32.870 (difference 3.63 → 0.77; column extinguishes at 32.8650,
  luminance 133 → 90) [EXT: part 2 @ 00:32.865–00:32.882].
* **Added hold = 32.870 − 30.448 = 2422 ms** on top of the normal stop cadence. Against the normal
  341 ms inter-reel gap that is a **7.1× extension**.
* **Speed of the anticipated reel:** unchanged. Per-frame difference energy stays in the same 20–55 band
  as a normally-spinning reel for the whole 2.4 s, and the motion blur streak stays full-length
  [EXT: part 2 @ 00:30.500–00:32.800]. **This is a hold, not a slow-down.**
  Exact scroll velocity is *not measurable* while the reel is at full speed — inter-frame displacement
  exceeds the symbol pitch, so cross-correlation aliases.
* **Chaining / escalation:** only ever one lit reel at a time in every frame inspected across the whole
  free-spins run. **Multi-reel chaining and reel-over-reel escalation were not observed and are therefore
  not measurable in this recording.**
* **Anticipation visuals:** a full-height amber/gold light beam behind the reel, framed by the burning
  town background. Reel luminance during the hold oscillates 116–158 around a mean of 133 (±12 %)
  **with no fixed period** — the flicker is irregular, fire-like, not a metronomic marquee pulse
  [EXT: part 2 @ 00:30.448–00:32.865]. **A pulse period is not measurable because there isn't one.**
* No anticipation was observed on the base-game scatter spin: reels 1–5 landed at
  6.083 / 6.53 / 6.71 / 7.00 / 7.383 with no reel held [EXT: part 2 @ 00:06.083–00:07.383].

### 8. Win reveal (base game)

**All-at-once, not sequential.** Every win component appears in the same frame.

* Last frame without the win overlay [EXT: part 1 @ 00:33.4983]
* First frame with it: the total `1.20` is already at **full size and final value**, red/ember cell
  highlights already on, sub-component `0.80 / 4 WAYS` already drawn [EXT: part 1 @ 00:33.5317]
* **Win overlay entrance = ≤17 ms, no scale-in, no roll-up for a 1.20× win.**
* Third component `0.40 / 2 WAYS` becomes legible at 33.715 [EXT: part 1 @ 00:33.715] — ~180 ms later,
  which is the only sequencing present.
* Ember/red cell highlight fades out by 34.05–34.10 → **highlight decay ≈ 550 ms** [EXT: part 1 @ 00:34.10]
* The `GEWINN 1.20` field in the bottom bar populates in the same frame as the overlay.

**Per-connection duration / gap between connections: not applicable — this game does not cycle
connections. It shows the total plus all component way-groups simultaneously.**

What *is* sequential is the pre-win beat: after the board settles (31.792) the board is pixel-identical for
**388 ms**, then the winning character symbols play a bespoke kill animation (a gun arm swings in at 32.448,
blood appears at 32.615, the symbol art converts to a bloodied `WANTED` poster by 32.765) for **1333 ms**
before the number appears [EXT: part 1 @ 00:32.182 → 00:33.515].

### 9. Counter roll-up — the headline finding

The big-win counter is **not one curve. It is four ease-out curves welded end to end, one per win tier,
each taking the same wall-clock time regardless of how much value it has to cover.**

Measured on the 3 009.60× free-spin win at 1.00 stake.

**Band boundaries (exact values the counter lands on):**

| band | label | starts | reaches | duration |
|---|---|---|---|---|
| 1 | `PREPPING` | 243.55 (from 0) | **50.00** at 247.475 | **3.93 s** |
| 2 | `TESTING` | 247.941 | **100.00** at 251.83 | **3.89 s** |
| 3 | `R.I.P. SKINNY JOE` | 251.94 | **500.00** (499.98 @ 256.09) | **4.15 s** |
| 4 | `BYE BYE EDDA GIRL` | 256.51 | **3 009.60** at 260.807 | **4.30 s** |

[EXT: part 2 @ 04:03.55 → 04:20.807]. **Total roll-up = 17.26 s.**
**Tier thresholds are 50× / 100× / 500× of bet.**

**Sampled values, band 1 (every 3rd frame, ~100 ms), 0 → 50.00:**

| t (s) | value | | t (s) | value | | t (s) | value |
|---|---|---|---|---|---|---|---|
| 243.5917 | 1.57 | | 244.8417 | 37.03 | | 246.3083 | 49.10 |
| 243.6917 | 5.24 | | 244.9417 | 39.24 | | 246.3750 | 49.31 |
| 243.7917 | 9.30 | | 245.0250 | 40.63 | | 246.5917 | 49.59 |
| 243.8917 | 13.29 | | 245.2250 | 43.12 | | 246.7083 | 49.72 |
| 243.9750 | 16.76 | | 245.4583 | 45.07 | | 246.8083 | 49.82 |
| 244.1917 | 23.75 | | 245.6917 | 46.63 | | 246.9083 | 49.88 |
| 244.4083 | 28.99 | | 245.7917 | 47.29 | | 247.1417 | 49.96 |
| 244.6250 | 33.44 | | 245.9917 | 48.23 | | 247.2583 | 49.98 |
| 244.7417 | 35.72 | | 246.0917 | 48.55 | | 247.4750 | **50.00** |

[EXT: part 2 @ 04:03.59 → 04:07.475]

**Curve shape: pure ease-out, `v = target × (1 − (1 − p)^k)` with k ≈ 3.5.**
Solving k at five sample points: p=0.061→k=3.27, p=0.163→k=3.62, p=0.376→k=3.56, p=0.622→k=3.45,
p=0.856→k=3.20. **k = 3.4 ± 0.2.** It is **not** linear and **not** accelerate-then-decelerate — the
counter starts at maximum rate (≈45 units/s at 50× target) and decays monotonically.

**Tier hold:** once a band tops out the counter *freezes on the round number* — 50.00 is displayed
unchanged at 247.475, 247.558, 247.675, 247.775, 247.892 → **470 ms hold** before band 2 starts
[EXT: part 2 @ 04:07.475 → 04:07.941].

**Band 4 samples (500 → 3 009.60):** 835.33 @256.640, 1778.20 @257.190, 2404.55 @257.773,
2571.54 @258.007, 2684.96 @258.223, 2788.35 @258.473, 2869.72 @258.723, 2921.81 @258.923,
2953.99 @259.123, 2978.18 @259.390, 2997.23 @259.657, 3004.28 @259.857, 3007.61 @260.057,
3009.12 @260.307, 3009.58 @260.573, **3009.60 @260.807** [EXT: part 2 @ 04:16.64 → 04:20.807].
Same ease-out shape over a 5 019× larger range in the same 4.3 s.

**Small wins do not roll up at all** — a 1.20× win is printed at final value in one frame
[EXT: part 1 @ 00:33.532].

### 10. Win tier banners

Four named tiers. There is no "BIG WIN / MEGA WIN" wording anywhere; the tiers are a narrative
(building the gallows → testing it → hanging Skinny Joe → hanging Edda Girl), and the background art
advances with them.

| tier | label | threshold | word colour | background |
|---|---|---|---|---|
| 1 | `PREPPING` | ≥ ~25× (entry not bracketed — see gaps) | amber / burnt orange | gallows being built, horse, dust |
| 2 | `TESTING` | 50× | **blood red** with drip | figure drop-tested, explosions |
| 3 | `R.I.P. SKINNY JOE` | 100× | orange-red | body hanging, heavy blood spray |
| 4 | `BYE BYE EDDA GIRL` | 500× | orange-yellow | multiple bodies, screen-wide blood |

**Banner entrance:**
* Last board frame [EXT: part 2 @ 04:03.525], first banner frame [EXT: part 2 @ 04:03.5917].
* The word arrives **oversized and shrinks in**: `PREPPING` overflows the frame at 243.5917, is still
  oversized at 243.658, normal by 243.725. **Scale-in ≈ 130–200 ms from ~1.6× to 1.0×.**
* The counter starts from ~0 in the same frame the banner appears — no lead-in.

**Mid-roll-up upgrade — measured on PREPPING → TESTING:**

| t (s) | state |
|---|---|
| 247.475 | counter hits 50.00, `PREPPING` still full size |
| 247.625–247.708 | `PREPPING` scales **up and out**, fading |
| 247.742–247.892 | **no word on screen** — only the frozen `50.00` (150 ms) |
| 247.9083 | `TESTING` slams in oversized, counter resumes at **51.52** in the same frame |
| 248.06 | `TESTING` settled to normal size |

[EXT: part 2 @ 04:07.475 → 04:08.060]. **Exit ≈ 140 ms (scale-up+fade), gap ≈ 150 ms, entrance ≈ 150 ms
(scale-down from oversized). The counter is frozen for the whole 470 ms and restarts exactly on the frame
the new word lands.**

**Banner exit at end of roll-up:**
* Final value 3 009.60 reached 260.807, held ~200 ms, banner scales out 261.007 → 261.19 revealing the
  board with the win still overlaid [EXT: part 2 @ 04:21.007 → 04:21.190]. **Exit ≈ 185 ms.**
* Board + win overlay visible 261.19 → 261.65, then a ~90 ms fade into the feature summary card
  [EXT: part 2 @ 04:21.65 → 04:21.740].

**Feature summary card counter** (`LEAVE TOMBSTONE WHILE YOU CAN`, 0 → 4 430.50): 814.23 @261.740,
2485.36 @262.023, 3369.77 @262.290, 3936.00 @262.540, 4250.43 @262.757, 4362.87 @262.923,
4410.41 @263.123, 4428.75 @263.357, 4430.48 @263.540, **4430.50 @263.723**
[EXT: part 2 @ 04:21.740 → 04:23.723]. **≈2.0 s, single band, no tiers, ease-out with a steeper
exponent than the in-feature roll-up (k ≈ 4.1–4.8 over the mid-range).** `FORTFAHREN` appears with the
final value at 263.723; the card then waits for the player (~1.3 s here) [EXT: part 2 @ 04:25.05].

### 11. Multiplier events

The free-spins global multiplier lives on a wooden plaque top-right and only ever increases (x1 → x19
across the 10 spins measured).

**Appearance punch**, measured by white-glyph pixel-area on the increment x1 → x2:

| t (s) | glyph bbox w (px) | white pixel area | scale vs settled |
|---|---|---|---|
| 30.0667 | 68 (`x1`) | 1798 | — |
| **30.1000** | **83** | **2691** | **1.16×** |
| 30.1667 | 80 | 2525 | 1.13× |
| 30.2333 | 77 | 2287 | 1.07× |
| 30.2833 | 74 | 2117 | 1.03× |
| 30.3167 | 72 | 2042 | 1.01× |
| 30.4167 | 72 | 1981 | 1.00× (settled) |

[EXT: part 2 @ 00:30.067 → 00:30.417]

**Punch = 1.16× linear scale on the first frame after the value change, decaying monotonically to 1.00×
over 317 ms.** No bounce below 1.00×. New value is already correct on the punch frame — the digit does not
morph or roll.

**Colour by value: no.** `x1` through `x19` are all rendered white on the same red/charred wooden plaque
[EXT: part 2 @ 00:30.100 and @ 04:00.04 = 240.04 s showing `x19`].

**Per-symbol multipliers** are printed directly on the xNudge wild art (`x11`, `x12`, `x44`, `x45`) in
white with a red drop shadow, and a `BOOTHILL` preview panel bottom-left shows the *next* wild and its
multiplier before it lands [EXT: part 2 @ 00:30.500].

**Collect/apply travel: not measurable in this recording** — no multiplier orb, coin or token is ever seen
flying to a collector. The multiplier is applied arithmetically at win evaluation; the only visible
feedback is the plaque punch above.

### 12. Feature trigger

Bonus-buy spin, three `HANG` scatters.

| leg | value | source |
|---|---|---|
| last scatter reel comes to rest | 7.383 ± 17 ms | [EXT: part 2 @ 00:07.383] |
| **full-screen flash** (all five reel crops + the button rail spike together: 19.99 / 58.03 / 27.48 / 27.25 / 71.79 / 32.06) | **7.400** | [EXT: part 2 @ 00:07.400] |
| flash decay to baseline | 250 ms (7.400 → 7.650) | [EXT: part 2 @ 00:07.650] |
| **hold with scatters burning in place** | **1467 ms** (7.400 → 8.867) | [EXT: part 2 @ 00:07.400 → 00:08.867] |
| **blackout** — frame luminance 97.26 → 35.61 in one frame | **8.8833 ± 17 ms** | [EXT: part 2 @ 00:08.883] |

**So: last scatter settles → flash 17 ms later → 1467 ms of burn → hard one-frame blackout.**
The blackout is a cut, not a fade: 61.66 difference and −63 % luminance in a single frame step.

### 13. Feature intro cards

Two cards back to back.

**Card A — `EDDA GIRL` character card**
* Enters straight out of the blackout as a slow luminance ramp: 35.61 @8.883 → 55.31 @11.4 → 64.88 @13.667
  [EXT: part 2 @ 00:08.883 → 00:13.667]. **Entrance/parallax = ~4.8 s, no discrete hold — it never stops
  moving.** Portrait is legible from ~10.2; the spray-painted `EDDA GIRL` title is up by 10.45.
* **Exit: hard cut over 3 frames, 13.683 → 13.767 = 84 ms** (luminance 64.88 → 53.49)
  [EXT: part 2 @ 00:13.683 → 00:13.767].

**Card B — `BOOTHILL` free-spins card**
* **Entrance = 750 ms** (13.700 → 14.450, difference metric falls from 4.97 to 0.33)
  [EXT: part 2 @ 00:13.700 → 00:14.450]
* **Hold = 3948 ms of a genuinely static image** — difference metric sits at 0.05–0.25 (noise floor)
  from 14.450 to 18.398 [EXT: part 2 @ 00:14.450 → 00:18.398]
* `10 Freespins` text **fades in over 250 ms**, 18.398 → 18.648 (luminance 53.14 → 54.28)
  [EXT: part 2 @ 00:18.398 → 00:18.648]
* `FORTFAHREN` button pops in on **one frame** at 18.715 [EXT: part 2 @ 00:18.715]
* Card then sits **completely frozen** (difference 0.01) waiting for the player, 18.765 → 20.365
  [EXT: part 2 @ 00:18.765 → 00:20.365]
* **Exit = 880 ms**, player-gated: click at 20.383, transition runs 20.398 → 21.28
  [EXT: part 2 @ 00:20.398 → 00:21.280]

**Trigger flash → first playable free-spins board = 13.88 s, of which 1.67 s is a player-gated wait.**

---

## Audio

**Hard caveat up front.** The game's audio bus was captured at roughly 40 dB below full scale, and only in
part 2.

* **part 1 has no game audio.** Whole-file peak −27.6 dBFS, RMS −47.0 dBFS. The 0.8–8 kHz envelope across
  the base spin (29.4–35.5 s) is flat at −43 to −52 dB with no transient at any of the five measured reel
  stops. The two isolated transients present (30.44, 31.66) do not align with any visual event and look
  like room/mouse noise. **All part-1 audio questions are unanswerable.**
* **part 2 has real game audio** (peak −5.7 dBFS, but that peak is in the last 4 s; the game bed sits at
  −36 to −42 dBFS). A spectrogram of 4–24 s shows clear harmonic stacks and discrete stings, so onset
  timing is usable. Levels below are **relative dB** within the band-limited envelope, not absolute.
* part 1's audio stream starts at **0.423167 s** relative to video; all part-1 audio times were offset by
  that amount. part 2's streams are aligned at 0.

### Audio/visual offset per event (part 2)

| event | visual (s) | audio onset (s) | offset |
|---|---|---|---|
| feature-trigger blackout | 8.8833 | 8.890 (7.1 → 12.3 dB in one 20 ms bin) | **audio lags visual by ≈7 ms — frame-synchronous** [EXT: part 2 @ 00:08.890] |
| big-win banner appears | 243.5583 | 243.540 (local peak 16.9 dB) | **audio leads by ≈18 ms — frame-synchronous** [EXT: part 2 @ 04:03.540] |
| free-spins music starts / intro card exits | 20.3983 | 20.350 (0.9 → 17.2 dB, +16 dB in 20 ms) | **audio leads visual by 48 ms** [EXT: part 2 @ 00:20.350] |

The 48 ms lead on the player-initiated transition is the only offset outside one frame. Everything else is
within the ±17 ms video resolution, so the honest statement is: **Nolimit City fires the sound on the same
frame as the visual, and fires the confirmation sound ~1.5 frames ahead of the screen change on button
presses.**

### Reel-stop pitch ladder

Transients are detectable in the 0.8–8 kHz band during the bonus-buy spin at
**6.375 / 6.715 / 7.015 / 7.315 s** (spacing 340 / 300 / 300 ms), which matches the visual reel-stop cadence
[EXT: part 2 @ 00:06.375 → 00:07.315].

Excess-energy spectral centroid of each stop, measured against a 300 ms-earlier reference spectrum:

| stop | centroid |
|---|---|
| 6.375 | 456 Hz |
| 6.715 | 705 Hz |
| 7.015 | 584 Hz |
| 7.315 | 540 Hz |

**There is no monotonic pitch ladder in this data.** The centroid goes up then down. At a capture level
~40 dB down with room noise in the same band, I will not claim either that a ladder exists or that it does
not — **the reel-stop pitch relationship is not resolvable in this recording.**

### Anticipation audio

**Not measurable.** The reel-4 anticipation hold (30.448 → 32.870) sits inside a continuous free-spins
music bed at 33–37 dB with no isolable riser, siren or drum layer above the noise. No distinct resolution
sting is detectable at the 32.870 landing.

### Music ducking under wins

**Not measurable.** The music bed and SFX cannot be separated at this capture level. What *is* measurable
is that the **overall level tracks the counter**: during band 1 of the roll-up the envelope decays
15.8 dB @243.8 → 13.2 @244.6 → 10.9 @245.0 → 8.4 @246.6 → 6.4 @247.42, i.e. **the counting sound decays in
lockstep with the ease-out**, then re-stings for the next band [EXT: part 2 @ 04:03.8 → 04:07.42].

### Silence beats

Two real ones, both before reveals:

1. **After the trigger flash, before the character reveal.** Level drops from 15–17 dB (7.0–7.6 s) to
   −1.9 … +7 dB across **9.0 → 12.0 s**, then a hard sting at **12.10 s (18.6 dB)** as the EDDA GIRL
   portrait resolves. **≈3.1 s of ~12 dB-down bed, resolved by a +19 dB sting.**
   [EXT: part 2 @ 00:09.0 → 00:12.10]
2. **The BOOTHILL card holds near-silent.** After the card's sting at 14.0–14.3 (15.6 dB) the level falls
   to −6 … +3 dB from **14.4 → 18.8 s (4.4 s)**, i.e. ~18 dB below the sting, before the
   `10 Freespins` accent. [EXT: part 2 @ 00:14.4 → 00:18.8]
3. **Inside the roll-up, at every tier threshold.** At the PREPPING→TESTING boundary the level dips to its
   local minimum of 6.4–7.1 dB across **247.38 → 247.52 (140 ms)** — exactly when the counter freezes on
   50.00 — then a riser builds from 247.54, peaks at 16.3 dB @247.86, and the new tier word lands at
   247.908. **140 ms dip → 370 ms riser → word + count resume.** [EXT: part 2 @ 04:07.38 → 04:07.908]

---

## What this game does that a naive implementation would not

1. **The roll-up is banded, not continuous.** Four independent ease-out curves, each ≈4.0–4.3 s, each
   landing on a hard round threshold (50 / 100 / 500 / final) and *freezing there for 470 ms* before the
   next band starts. A naive build runs one 3-second tween from 0 to the final number and lets the tier
   banner swap at whatever value it happens to be passing. Here the value **is** the choreography: every
   player watching a 3 009× win sees the number stop dead on 50.00, on 100.00, on 500.00. The pacing is
   identical for a 60× win and a 3 000× win *per band* — a 3 000× win just gets four bands instead of two.
2. **Tier names are narrative, not magnitude.** `PREPPING` → `TESTING` → `R.I.P. SKINNY JOE` →
   `BYE BYE EDDA GIRL`, with a gallows scene that advances behind the number. No "BIG WIN", no "MEGA WIN".
   The background art is a continuous story, so the tier upgrade reads as a plot beat rather than a badge
   swap.
3. **Word out, silence, word in.** The tier upgrade is not a crossfade. Old word scales *up* and out
   (140 ms), then **150 ms with no word at all and the number frozen**, then the new word slams in
   oversized and shrinks (150 ms) — and the counter resumes on the exact frame the new word lands.
   The audio does the same thing: 140 ms dip, 370 ms riser, hit.
4. **Reels stop dead. Zero overshoot.** Post-stop frames are pixel-identical. All the "landing" energy is
   spent instead on a single-frame, non-translational pop ~33 ms after rest. Most naive implementations
   add a 2–4 px elastic bounce here; this game deliberately does not, and gets its impact from the
   deceleration curve alone (135 px ≈ 0.5 cell in the final ~90 ms).
5. **Anticipation is a hold, not a slow-down.** The anticipated reel keeps spinning at unchanged speed
   behind a lit column for **2422 ms — 7.1× the normal 341 ms inter-reel gap**. Nothing decelerates,
   nothing teases in slow motion. And it is not always the last reel: the instance measured is reel 4,
   with reel 5 already at rest.
6. **The win animation comes before the number.** Board settles → 388 ms of a completely frozen board →
   1333 ms of a bespoke per-character kill animation (the symbol draws a gun, blood sprays, the art
   converts to a bloodied WANTED poster) → *only then* the amount. A naive build prints the number the
   instant the last reel lands.
7. **The wild's multiplier is telegraphed before it arrives.** A `BOOTHILL` preview panel bottom-left shows
   the next xNudge wild and its multiplier (`x11`) while the reels are still spinning.
8. **The multiplier plaque punches at exactly 1.16× for 317 ms with no undershoot** — a small, precise,
   monotone decay. Not a 1.5× elastic bounce.
9. **The bonus buy is priced as a headline, not a slider.** Two fixed buys, 70× and 3 000×, plus a separate
   1.10× xBet booster — and the buy price then replaces the stake readout with `GESAMTKOSTEN 3 000` for the
   whole feature.
10. **Ways count is live UI.** The `108 WAYS` plaque recalculates on screen (108 → 210 → 216) as xSplit
    changes the row structure, so the player watches the maths change rather than being told afterwards.
11. **Every operator-facing frame is dressed.** The trigger blackout is a one-frame cut, not a fade; the
    character card never stops moving for its whole 4.8 s entrance; the free-spins card holds *bone still*
    for 3.9 s. The contrast between "always moving" and "absolutely frozen" is doing the work.

---

## NOT MEASURABLE

* **RTP % and max-win multiplier** — the paytable/info screen is never opened in either recording. No such
  figure appears on any frame.
* **Turbo-mode spin cycle** — the ⚡ turbo control exists but is never engaged.
* **Anticipation chaining and escalation** — only one anticipated reel is ever lit at a time in every frame
  inspected; multi-reel chains do not occur in this capture, so per-reel escalation cannot be measured.
* **Anticipated-reel scroll velocity** — inter-frame displacement exceeds the symbol pitch at full speed,
  so cross-correlation aliases. Only "unchanged, within the difference-energy band of a normal spin" can be
  asserted.
* **Anticipation marquee pulse period** — the reel glow flickers irregularly (±12 % around a mean of 133
  luminance) with no periodic component; there is no pulse to time.
* **Reel-stop pitch ladder** — transients are detectable and correctly spaced, but the excess-energy
  centroids (456 / 705 / 584 / 540 Hz) are non-monotonic and the capture is ~40 dB down with room noise in
  the same band. Neither presence nor absence of a ladder can be asserted.
* **Anticipation audio layer** — no riser/siren/drum is isolable above the free-spins music bed.
* **Music ducking depth under wins** — music and SFX are not separable at this capture level.
* **All part-1 audio** — the track contains no game audio (peak −27.6 dBFS, no transient at any visual event).
* **Multiplier collect/apply travel** — no travelling multiplier token exists in this game; the value is
  applied arithmetically with only the plaque punch as feedback.
* **Non-winning base spin cycle** — the only complete base spin in part 1 is a winning spin, so
  "press → idle" for a dead spin is not bracketed (press → all reels at rest, 2036 ms, is).
* **Free-spin-to-free-spin cadence** — each free spin in this recording is dominated by anticipation holds,
  multi-second win presentations and tier roll-ups; there is no "clean" free spin to time end to end.
* **Anything about `HANG EM HIGH` (the 70× buy) or the `xRIP` mechanic** — neither is exercised in the
  recording.

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "game": "Tombstone R.I.P.",
  "studio": "Nolimit City",
  "studio_confirmed_from": ["loading_splash_nolimit_city_over_the_limit", "intro_carousel_trademark_row_xSPLIT_xBET_xNUDGE_xRIP"],
  "source": {
    "part1": { "duration_s": 35.9645, "real_avg_fps": 43.66, "timebase": "1/600", "resolution_limit_ms_static": 16.7, "resolution_limit_ms_animating": 33.3, "audio_start_offset_s": 0.423167, "has_game_audio": false },
    "part2": { "duration_s": 270.7239, "real_avg_fps": 32.38, "timebase": "1/600", "resolution_limit_ms_static": 16.7, "resolution_limit_ms_animating": 33.3, "audio_start_offset_s": 0.0, "has_game_audio": true, "game_audio_level_dbfs_approx": -38 }
  },
  "spec": {
    "reels": 5,
    "rows_per_reel_base": [2, 3, 3, 3, 2],
    "ways_base": 108,
    "ways_observed_expanded": [210, 216],
    "pay_model": "ways",
    "cell_px_inner": [222, 273],
    "cell_px_outer": [201, 288],
    "canvas_px": [2114, 1178],
    "volatility_label": "INSANE",
    "mechanics": ["xNudge", "xSplit", "xBet", "xRIP", "HANG scatter", "Boothill free spins", "persistent rising global multiplier"],
    "bonus_buys": [
      { "name": "HANG EM HIGH", "free_spins": 8, "cost_x_bet": 70 },
      { "name": "BOOTHILL", "free_spins": 10, "cost_x_bet": 3000 }
    ],
    "bet_booster": { "name": "xBET", "cost_x_bet": 1.10 },
    "rtp_shown": null,
    "max_win_shown": null
  },
  "base_spin": {
    "press_to_first_reel_motion_ms": 42,
    "press_to_first_reel_motion_range_ms": [33, 50],
    "spin_up_ramp_ms": 150,
    "reel_start_spread_ms": 50,
    "motion_blur": true,
    "motion_blur_style": "vertical_directional_full_smear",
    "reel_stop_times_from_press_ms": [793, 1135, 1476, 1793, 2036],
    "reel_stop_stagger_ms": [342, 341, 317, 242],
    "reel_stop_stagger_nominal_ms": 341,
    "reel_stop_stagger_last_reel_ms": 242,
    "stop_overshoot_cells": 0.0,
    "stop_settle_ms": 0,
    "final_approach_travel_px": 135,
    "final_approach_travel_cells": 0.49,
    "final_approach_duration_ms": 95,
    "landing_pop_delay_after_rest_ms": 33,
    "landing_pop_duration_ms": 33,
    "landing_pop_translates": false,
    "press_to_board_settled_ms": 2036,
    "press_to_board_settled_ms_crosscheck": 2108,
    "board_settled_to_win_anim_start_ms": 388,
    "win_symbol_animation_ms": 1333,
    "board_settled_to_win_amount_ms": 1723,
    "press_to_controls_returned_ms": 4684,
    "turbo_cycle_ms": null
  },
  "win_reveal_base": {
    "mode": "all_at_once",
    "entrance_ms": 17,
    "entrance_scale_in": false,
    "amount_rolls_up_below_x": 25,
    "component_stagger_ms": 180,
    "cell_highlight_fade_ms": 550,
    "per_connection_cycle": false
  },
  "anticipation": {
    "occurs": true,
    "context": "free_spins",
    "anticipated_reel_observed": 4,
    "always_last_reel": false,
    "trigger": "four reels settled, one reel held in motion",
    "glow_onset_ms": 33,
    "glow_luminance_gain_pct": 50,
    "glow_colour": "amber_gold_vertical_beam",
    "glow_pulse_period_ms": null,
    "glow_flicker_amplitude_pct": 12,
    "added_hold_ms": 2422,
    "hold_vs_normal_stagger_ratio": 7.1,
    "anticipated_reel_slows_down": false,
    "max_chained_reels_observed": 1,
    "escalates_reel_over_reel": null
  },
  "rollup": {
    "banded": true,
    "tier_thresholds_x_bet": [50, 100, 500],
    "tier_labels": ["PREPPING", "TESTING", "R.I.P. SKINNY JOE", "BYE BYE EDDA GIRL"],
    "tier_colours": ["amber", "blood_red", "orange_red", "orange_yellow"],
    "band_duration_ms": [3925, 3890, 4150, 4300],
    "band_duration_nominal_ms": 4100,
    "curve": "ease_out_power",
    "curve_exponent_k": 3.4,
    "curve_exponent_k_tolerance": 0.2,
    "curve_shape_not": ["linear", "accelerate_then_decelerate"],
    "threshold_hold_ms": 470,
    "total_rollup_ms": 17257,
    "banner_entrance_ms": 165,
    "banner_entrance_scale_from": 1.6,
    "banner_exit_ms": 185,
    "tier_word_exit_ms": 140,
    "tier_word_gap_ms": 150,
    "tier_word_entrance_ms": 150,
    "counter_resumes_on_new_word_frame": true,
    "sampled_band1": [[243.5917,1.57],[243.6917,5.24],[243.7917,9.30],[243.8917,13.29],[243.9750,16.76],[244.1917,23.75],[244.4083,28.99],[244.6250,33.44],[244.8417,37.03],[245.0250,40.63],[245.2250,43.12],[245.4583,45.07],[245.6917,46.63],[245.9917,48.23],[246.3083,49.10],[246.5917,49.59],[246.9083,49.88],[247.2583,49.98],[247.4750,50.00]],
    "sampled_band4": [[256.640,835.33],[257.190,1778.20],[257.773,2404.55],[258.223,2684.96],[258.723,2869.72],[259.123,2953.99],[259.657,2997.23],[260.057,3007.61],[260.307,3009.12],[260.573,3009.58],[260.807,3009.60]]
  },
  "feature_summary_card": {
    "counter_duration_ms": 1983,
    "banded": false,
    "curve": "ease_out_power",
    "curve_exponent_k_approx": 4.3,
    "continue_button_appears_with_final_value": true
  },
  "multiplier": {
    "type": "persistent_global_rising",
    "range_observed": [1, 19],
    "punch_scale": 1.16,
    "punch_settle_ms": 317,
    "punch_undershoot": false,
    "value_correct_on_punch_frame": true,
    "colour_varies_by_value": false,
    "symbol_multipliers_observed": [11, 12, 44, 45],
    "next_wild_preview_panel": true,
    "collect_travel_ms": null
  },
  "feature_trigger": {
    "scatter_symbol": "HANG",
    "scatters_to_trigger_observed": 3,
    "last_scatter_settle_to_flash_ms": 17,
    "flash_decay_ms": 250,
    "freeze_hold_ms": 1467,
    "blackout_transition_ms": 17,
    "blackout_is_cut_not_fade": true,
    "blackout_luminance_drop_pct": 63
  },
  "feature_intro": {
    "cards": 2,
    "card_a_name": "EDDA GIRL",
    "card_a_entrance_ms": 4784,
    "card_a_hold_ms": 0,
    "card_a_exit_ms": 84,
    "card_b_name": "BOOTHILL",
    "card_b_entrance_ms": 750,
    "card_b_hold_ms": 3948,
    "card_b_spins_text_fade_ms": 250,
    "card_b_continue_button_pop_ms": 17,
    "card_b_exit_ms": 880,
    "card_b_exit_player_gated": true,
    "trigger_flash_to_playable_board_ms": 13880
  },
  "audio": {
    "measurable_in": ["part2"],
    "av_offset_ms": { "feature_blackout": 7, "big_win_banner": -18, "player_confirm_transition": -48 },
    "av_offset_sign_note": "negative = audio leads visual",
    "reel_stop_transient_times_s": [6.375, 6.715, 7.015, 7.315],
    "reel_stop_spacing_ms": [340, 300, 300],
    "reel_stop_pitch_ladder": null,
    "reel_stop_centroids_hz": [456, 705, 584, 540],
    "rollup_sfx_decays_with_count": true,
    "tier_upgrade_audio": { "dip_ms": 140, "riser_ms": 370, "hit_on_word_frame": true },
    "silence_beat_after_trigger_ms": 3100,
    "silence_beat_after_trigger_depth_db": 12,
    "reveal_sting_gain_db": 19,
    "intro_card_quiet_hold_ms": 4400,
    "intro_card_quiet_depth_db": 18,
    "music_duck_db": null,
    "anticipation_audio": null
  }
}
```
