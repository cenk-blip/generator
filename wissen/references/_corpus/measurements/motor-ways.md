# Motor Ways — Paperclip Gaming — frame measurements

Measured from two macOS screen captures of a live client session (German UI, USD currency).
All timings are derived from presentation timestamps (timebase 1/600), never from frame counts × 1/60.

**Studio attribution: CONFIRMED.** The game canvas carries a studio badge at bottom-left —
a black paperclip glyph on a cyan rounded square — plus a small monochrome copy of the same mark
at the top-right of the canvas [EXT: motor ways paperclip part 2.mp4 @ 00:05.000].
That is the Paperclip Gaming mark. No text wordmark, no loading screen and no paytable footer
appears anywhere in either recording, so the attribution rests on the logo mark alone.
It matches the filename.

---

## Source files

| File | Duration | Resolution | r_frame_rate (container) | **real avg_frame_rate** | timebase | **resolution limit** |
|---|---|---|---|---|---|---|
| `C:\Users\noski\Desktop\SLOT REF CORPUS\ways\motor ways paperclip part 2.mp4` | 55.438 s | 2114×1178 | 60/1 (lie) | 1900200/33239 = **57.164 fps** | 1/600 | **17.5 ms** |
| `C:\Users\noski\Desktop\SLOT REF CORPUS\ways\motor ways paperclip.mp4` | 67.015 s | 2114×1178 | 60/1 (lie) | 2305200/40177 = **57.376 fps** | 1/600 | **17.4 ms** |

Audio: 48 kHz AAC on both files.

**The files are in reverse order.** `part 2.mp4` is chronologically FIRST (intro splash → 5 base
spins → bonus buy → feature trigger → free spins 10→9). `motor ways paperclip.mp4` is the
continuation (free spins 5→0 → total win → back to base). Balance is continuous across the cut
($895.00 in both). Below, **[P2]** = `motor ways paperclip part 2.mp4`, **[P1]** = `motor ways paperclip.mp4`.

No number below is stated finer than 17 ms. Where a value is quoted to the millisecond it is the
PTS of the frame, not a claim of sub-frame precision.

---

## Observable game spec

Everything here is read off the screen; none of it is web research.

| Property | Observed value | Source |
|---|---|---|
| Grid | **4 reels × 4 rows** (16 positions) | [EXT: P2 @ 00:05.000] |
| Pay model | **Ways** — splash card reads "WAYS MULTIPLIER / WAYS WINS WITH MULTIPLIERS"; wins are highlighted as adjacent-reel symbol groups, not lines. 4×4 all-ways = 256 ways (not stated on screen) | [EXT: P2 @ 00:01.500] |
| Board geometry | inner board 899×877 px in a 2114×1178 canvas; **cell pitch 225 px horizontal, 219 px vertical** | [EXT: P2 @ 00:05.000] |
| Signature mechanic | **Every board POSITION carries its own multiplier badge**, drawn bottom-right in each cell. Base game all ×1. The badges are a static overlay — they do **not** move while the reels spin behind them | [EXT: P2 @ 00:24.000] |
| Feature: Engine Bonus | "**10 FREE SPINS** / WINNING A POSITION INCREMENTS ITS MULTIPLIER / MULTIPLIERS ARE PERSISTENT FOR THE BONUS" | [EXT: P2 @ 00:40.500] |
| Feature: Nitro Bonus | "LAND 4 TO WIN THE NITRO BONUS" (FS scatter). Buy-menu preview shows `x?` badges (randomised start multipliers) | [EXT: P2 @ 00:01.500], [EXT: P2 @ 00:27.500] |
| Max win | **10,000×** ("MAX WIN / WIN UP TO 10,000X") | [EXT: P2 @ 00:01.500] |
| RTP | **Never shown.** The info/paytable screens are not opened in either recording | — |
| Symbol set | 4 royals (A red, K yellow, Q green, J blue), 5 vehicles (blue tow-truck, orange hatchback, green pickup, red sports car, blue pickup), `W` wild on a yellow triangular road sign, `FS` scatter (icy blue letters) | [EXT: P2 @ 00:05.000] |
| Bet display | `EINSATZ  $1.00` with up/down chevrons and a horizontal bet slider under it | [EXT: P2 @ 00:05.000] |
| Balance display | `GUTHABEN  $1,000.00` — comma thousands separator, 2 decimals, `$` prefix | [EXT: P2 @ 00:05.000] |
| Win display | `GEWINN $27.50` (per-spin) and, in the feature only, a raised `GESAMTGEWINN $89.20` pill plus a `FREISPIELE  5` counter pill | [EXT: P1 @ 00:55.600] |
| Control bar | left→right: hamburger menu ▸ GUTHABEN ▸ EINSATZ ± ▸ **large circular spin button** with autoplay (circular-arrow-with-dot) at its upper right and **turbo (lightning bolt)** at its lower right. Support headset icon floats bottom-right of the canvas; studio paperclip badge bottom-left. In free spins the spin button is replaced by the lightning icon alone | [EXT: P2 @ 00:05.000], [EXT: P1 @ 00:55.600] |
| Bonus buy menu | 3 cards with a 5-lightning-bolt volatility rating: **EXTRA CHANCE $3.00** (3/5 bolts, button `ACTIVATE`), **ENGINE BONUS $100.00** (4/5 bolts, `BUY`), **NITRO BONUS $300.00** (5/5 bolts, `BUY`). At $1.00 bet those are 3× / 100× / 300× | [EXT: P2 @ 00:27.500] |
| Buy confirm | second modal with the price repeated and a `CONFIRM` button | [EXT: P2 @ 00:29.000] |
| Intro splash | 3 cards (NITRO BONUS / WAYS MULTIPLIER / MAX WIN) with "PRESS TO CONTINUE" | [EXT: P2 @ 00:01.500] |

---

## Event timeline

### [P2] `motor ways paperclip part 2.mp4`

| Time | Event |
|---|---|
| 00:00.00 – 00:03.83 | Intro splash, 3 cards, PRESS TO CONTINUE |
| 00:05.78 – 00:09.57 | Base spin 1 (balance $1,000 → $999) |
| 00:10.48 – 00:14.62 | Base spin 2 |
| 00:15.02 – 00:18.78 | Base spin 3 |
| 00:19.42 – 00:22.33 | Base spin 4 |
| **00:22.73 – 00:26.30** | **Base spin 5 — the fully-measured reference spin** |
| 00:26.33 | Bonus buy menu opens |
| 00:28.53 | Buy confirm modal |
| 00:30.65 – 00:37.70 | Bought spin; 4 scatters land; reel 4 anticipation |
| 00:33.132 / 00:33.465 | Scatter landing flash 1 / 2 |
| 00:36.865 | Scatter landing flash (reel 4, last scatter) |
| 00:38.23 – 00:39.63 | Scatter celebration pulse |
| 00:39.665 – 00:40.032 | Fade to black |
| 00:40.30 – 00:42.298 | ENGINE BONUS intro card, fully static |
| 00:42.298 – 00:42.90 | Card exit |
| 00:43.30 → | Free spin 1 (FREISPIELE 10) |

### [P1] `motor ways paperclip.mp4` (continues from above, FREISPIELE 5)

| Time | Event |
|---|---|
| 00:00 – 00:03.9 | Win presentation in progress (GESAMTGEWINN 8.30 → 9.10) |
| **00:05.97 – 00:12.05** | **Free spin with 2-scatter anticipation on reels 3 and 4 (miss)** |
| 00:07.017 / 00:07.367 | Scatter landing flash 1 / 2 |
| 00:13.0 – 00:16.4 | Win 2.80 |
| 00:17.30 – 00:19.97 | Free spin |
| 00:20.57 – 00:23.22 | Free spin |
| **00:23.60 – 00:26.50** | **Win reveal, 3 ways, 16.90× — no BIG WIN banner. Multiplier increments** |
| 00:27.73 – 00:31.6 | Free spin + win 7.50 |
| 00:33.27 – 00:34.00 | Roll-up to 26.20 |
| **00:33.75 – 00:35.72** | **BIG WIN banner #1 (26.20×)** |
| 00:36.37 – 00:39.10 | Free spin |
| 00:39.6 – 00:43.5 | Win reveal, 3 ways, 23.60× |
| **00:44.75 – 00:46.75** | **BIG WIN banner #2 (23.60×)** |
| 00:47.31 – 00:49.96 | Free spin |
| 00:50.3 – 00:52.7 | Win reveal 27.50× |
| 00:53.63 – 00:56.88 | Free spin, roll-up |
| **00:54.83 – 00:56.83** | **BIG WIN banner #3 (27.50×) — the fully-measured reference banner** |
| **00:58.16 – 00:61.00** | **TOTAL WIN 89.20 card** |
| 00:61.00 – 00:61.61 | Exit to base game; balance rolls $895.00 → $984.20 |

---

## Measurements

### 1. Spin button press → first reel motion

Measured by frame-differencing a 220×210 crop over the spin button (icon swaps from ⟳ to ⏹ on
press) and a 180×400 crop over reel 1.

| Marker | Time | Note |
|---|---|---|
| Button sub-change (mouse-down / depress) | 22.700 | small delta, y=2.37 |
| **Button icon swap = press registered** | **22.733** | y=15.79, identical magnitude every spin |
| Reel 1 first sub-pixel motion | 22.750 | diff energy 0.29 vs 0.00 baseline |
| Reel 1 first whole-pixel displacement | 22.800 | −1 px |

**press → first visible reel motion = 17 ms (1 frame). press → 1 px of travel = 67 ms.**
[EXT: motor ways paperclip part 2.mp4 @ 00:22.733 → 00:22.750]

Consistent across all five base spins — the last button-region change before reel motion sits
50–67 ms ahead of the reel-1 motion threshold:
press 05.783→motion 05.833 (50 ms); 10.483→10.533 (50 ms); 15.017→15.083 (66 ms);
19.417→19.483 (66 ms); 22.733→22.783 (50 ms). [EXT: P2 @ 00:05.78–00:22.78]

Button re-enables (icon swaps back) **184–384 ms** after the board goes static
(266 / 233 / 384 / 184 ms across four observed gaps). [EXT: P2 @ 00:09.83, 00:14.85, 00:19.17, 00:22.52]

### 2. Spin-up, wind-up and motion blur

Measured by profile cross-correlation on an 8×876 px column through each reel, on a segment
normalised to CFR 60.

- **The reel winds UP before it drops.** Reel 1 travels **−35 px upward** (0.16 of a 219 px cell)
  from 22.783 to 23.000 — **217 ms** — holds for 2 frames, then reverses.
  [EXT: P2 @ 00:22.783 → 00:23.017]
- Downward acceleration then ramps: +2 px/f at 23.033, +7 at 23.050, +14 at 23.067, +21 at 23.083,
  +30 at 23.100, +41 at 23.117, +45 at 23.133. **Reversal to top speed = 133 ms.**
  [EXT: P2 @ 00:23.033 → 00:23.133]
- **Full spin speed: 1 symbol per 133 ms** — measured from the diff-energy peak spacing, which is
  133/134 ms without exception across the whole spin. 219 px / 0.1333 s = **1643 px/s = 7.5 cells/s**.
  [EXT: P2 @ 00:24.50 → 00:25.70]
- **Motion blur: yes.** Heavy vertical streaking, symbols reduced to colour bands, ~2–3 cells of
  smear at full speed. [EXT: P2 @ 00:24.000]

### 3. Reel start stagger

| Reel | first motion | Δ from previous |
|---|---|---|
| 1 | 22.750 | — |
| 2 | 22.883 | **133 ms** |
| 3 | 23.017 | **134 ms** |
| 4 | 23.150 | **133 ms** |

[EXT: P2 @ 00:22.750 → 00:23.150]. Reproduced on every spin measured
(e.g. [EXT: P1 @ 00:05.967 → 00:06.367] = 133/133/134 ms).
**133 ms = exactly 8 frames at 60 Hz.** The engine is authored on a 60 Hz clock.

### 4. Per-reel stop stagger

Three independent criteria, all on base spin 5:

| Criterion | R1 | R2 | R3 | R4 | stagger |
|---|---|---|---|---|---|
| Impact (residual spike, reel first at final index) | 24.333 | 24.767 | 25.167 | 25.683 | 434 / 400 / 516 ms |
| Positional settle (recoil finished, 0 px/f) | 24.550 | 24.983 | 25.400 | 25.950 | 433 / 417 / 550 ms |
| **Fully static (pixel residual at noise floor)** | **24.783** | **25.250** | **25.717** | **26.167** | **467 / 467 / 450 ms** |
| Wide-crop diff energy at baseline | 24.900 | 25.367 | 25.833 | 26.300 | 467 / 466 / 467 ms |

**Stop stagger = 467 ms (= 28 frames at 60 Hz).** [EXT: P2 @ 00:24.78 → 00:26.30]
Confirmed in free spins: [EXT: P1 @ 00:21.748 → 00:23.215] = 500 / 484 / 483 ms.

**The start stagger (133 ms) and stop stagger (467 ms) differ by 3.5×.** The reels launch almost
together and stop with a wide, deliberate cascade.

### 5. Reel stop overshoot / bounce

The reel travels **past** its target then eases back **up**. Displacement never reverses a second
time — it is a single overshoot with a critically-damped return, not a spring oscillation.

| Reel | overshoot | as fraction of 219 px cell | recoil duration |
|---|---|---|---|
| 1 | 18 px | 0.082 | 200 ms (24.367 → 24.550) |
| 2 | 17 px | 0.078 | 233 ms (24.767 → 25.000) |
| 3 | 37 px | 0.169 | 217 ms (25.183 → 25.400) |
| 4 | 25 px | 0.114 | 250 ms (25.700 → 25.950) |

**Typical overshoot ≈ 0.11 cell, settle 200–250 ms.** [EXT: P2 @ 00:24.37 → 00:25.95]
(Reel 3's 37 px is the outlier; correlation quality varies with symbol contrast. The 0.08–0.11
cluster is the more trustworthy figure.)

### 6. Symbol landing animation

After the reel stops translating there is a further period of pixel change with **zero net
displacement** — the landing animation.

| Reel | positional settle | pixel residual at noise floor | non-translating settle |
|---|---|---|---|
| 1 | 24.550 | 24.783 | **233 ms** |
| 2 | 25.000 | 25.250 | 250 ms |
| 3 | 25.400 | 25.717 | 317 ms |
| 4 | 25.950 | 26.167 | 217 ms |

**Landing animation ≈ 230–320 ms after the reel is positionally at rest.**
[EXT: P2 @ 00:24.55 → 00:26.17]
Whether this is squash/stretch specifically is **not separable** in this recording — the residual
mixes the symbol settle with the ambient sparkle particles that ride on every symbol.

### 7. Total base spin cycle

| Segment | Duration |
|---|---|
| press → first reel motion | 17 ms |
| first motion → reel 1 impact | 1583 ms |
| reel 1 impact → reel 4 impact | 1350 ms (3 × 450) |
| reel 4 impact → board fully static | 484 ms |
| **press → board fully static** | **3434 ms** [EXT: P2 @ 00:22.733 → 00:26.167] |
| board static → button re-enabled | 184–384 ms |

**Press-to-press across the 5 base spins: 4.70 / 4.53 / 4.40 / 3.32 s** (player-paced, manual presses).

**Reel spin duration is NOT fixed.** Reel-1 motion duration across the five base spins:
2.37 / 2.68 / 2.38 / 1.47 / 1.98 s [EXT: P2 @ 00:05.83, 00:10.53, 00:15.08, 00:19.48, 00:22.78].
The stop cascade is rigid (467 ms) but the spin length that precedes it varies by 1.2 s — the
client spins until the server result arrives, then runs a fixed stop sequence.

**Turbo: not measurable.** The lightning-bolt turbo button is present in the control bar but is
never pressed in either recording. Only one spin speed appears.

### 8. Anticipation

Two anticipation events occur, both scatter-driven.

**Trigger.** Scatter (`FS`) symbols landing on the leading reels. In [P1] two `FS` land on reels 1
and 2 [EXT: P1 @ 00:07.40]; in [P2] the bought spin lands scatters on reels 1, 2 and eventually 4
[EXT: P2 @ 00:33.13 – 00:36.87]. The splash states 4 scatters are needed for the Nitro Bonus, so
two landed on the first two reels arms the teaser.

**Stop stagger COMPRESSES when a teaser is armed.** The two leading reels stop faster than normal:

| Recording | R1 land | R2 land | stagger | vs normal 467 ms |
|---|---|---|---|---|
| [P1] free spin @ 00:05.97 | ~6.97 | ~7.35 | **~380 ms** | 0.81× |
| [P2] trigger spin @ 00:30.65 | ~33.08 | ~33.41 | **333 ms** | 0.71× |

[EXT: P1 @ 00:06.97 → 00:07.35], [EXT: P2 @ 00:33.13 → 00:33.47]

**Added hold on the anticipated reels** ([P1] @ 00:05.97 spin; reels fully static):

| Reel | actual static | expected static at 467 ms cadence | **added hold** |
|---|---|---|---|
| 1 | 6.97 | 6.97 | — |
| 2 | 7.35 | 7.44 | — |
| 3 | **10.35** | 7.82 | **+2.53 s** |
| 4 | **12.05** | 8.29 | **+3.76 s** |

**The effect escalates: reel 4's added hold is 1.49× reel 3's.**
Expressed as a spin-duration ratio: reel 3 spins 2.1× as long as it would normally,
reel 4 spins 2.4× as long. [EXT: P1 @ 00:05.967 → 00:12.05]

**Chain length: 2 reels observed.** On a 4-reel board a 3-reel chain is possible but does not occur
in this recording.

### 9. Anticipation visuals

**There is no continuous pulsing marquee.** The lighting is event-driven: each scatter that lands
fires a single hard flash on the board's metal frame.

Measured on a 44×620 px crop of the left frame rail (contains no reel pixels):

| Flash | onset | peak luminance | baseline | rise |
|---|---|---|---|---|
| [P1] scatter on reel 1 | 7.017 | 207.6 | 127.3 | **+63% in ONE frame (17 ms)** |
| [P1] scatter on reel 2 | 7.367 | 207.3 | 127.3 | +63%, 1 frame |
| [P2] scatter on reel 1 | 33.132 | 206.3 | 127.3 | +63%, 1 frame |
| [P2] scatter on reel 2 | 33.465 | 207.4 | 127.3 | +63%, 1 frame |
| [P2] scatter on reel 4 | 36.865 | 177.8 | 127.3 | +40%, 1 frame |

**Attack: instantaneous (1 frame). Decay: to 50% of the excursion in ~250 ms, to baseline in ~400 ms.**
[EXT: P1 @ 00:07.017 → 00:07.42], [EXT: P2 @ 00:33.132 → 00:33.53]

Flash fires **50–100 ms after** the reel carrying the scatter comes to rest — it is keyed to the
symbol landing, not to the reel stop.

**Colour: white core washing to electric cyan/blue.** The entire frame goes near-white, the
background scene takes a cold blue cast, the empty cells of the still-spinning reels glow blue,
and the `FS` symbols pick up a cyan halo. [EXT: P1 @ 00:07.400]

**Between flashes the board holds a dim.** The rail settles at 118.5 vs a 127.4 baseline
(**−7%**) for the duration of the anticipated reels, then releases to 127.4 the frame after the
last anticipated reel resolves. [EXT: P2 @ 00:37.53 → 00:37.565]

**Pulse period: no periodic pulse is measurable.** The 133 ms periodicity visible in board-wide
luminance during the anticipation is the spinning symbol pitch, not a light pulse — a rail crop
that excludes reel pixels shows a flat, monotonic decay with no oscillation.

### 10. Win reveal

Reference event: 3 winning ways totalling 16.90× at $1.00 bet. [EXT: P1 @ 00:23.60 → 00:26.50]

**Sequential, not all at once.**

| Time | State |
|---|---|
| ~23.65 | last reel static |
| 23.70 – 23.85 | non-winning cells dim; winning cells get a **green frame** and stay lit |
| **23.95** | way label #1 appears: `0.10x7` |
| **24.05** | way label #2 appears: `0.10x10` (**+100 ms**) |
| **24.15** | way label #3 appears: `0.80x19` (**+100 ms**) |
| **24.55** | label #1 **resolves** to its product `0.70` (570 ms after it appeared) |
| **24.65** | label #2 resolves to `1.00` (+100 ms) |
| **24.70** | label #3 resolves to `15.20` (+50 ms) |
| 24.95 – 25.30 | labels fade out, smallest first |

- **Per-connection reveal: two stages.** Each way first shows `<base amount>x<position multiplier>`
  for **~570 ms**, then flips to the product. That is a deliberate teaching beat — the player sees
  the multiplier being applied.
- **Gap between connections: 100 ms** on appearance, 50–100 ms on resolution.
- **Label colour tiers by value:** green with white outline for the smaller ways, **magenta/pink**
  for the largest. Observed green at 0.70×, 1.00×, 3.40×, 8.50×; magenta at 11.40× and 15.20×.
  Threshold lies between 8.50× and 11.40×, consistent with 10× bet.
  [EXT: P1 @ 00:24.20], [EXT: P1 @ 00:40.50]
- The green board highlight persists until the next spin starts.

### 11. Position multiplier increment (the Engine Bonus mechanic)

Measured on a 140×90 px crop of a single winning cell's badge. [EXT: P1 @ 00:25.05 → 00:25.48]

| Time | State |
|---|---|
| 25.117 | `×5` at full size |
| 25.150 | `×5` shrunk to ~25% |
| 25.183 | badge absent (1-frame gap) |
| 25.217 | `×6` appears at ~25% |
| 25.317 | `×6` at ~100% |
| 25.383 | `×6` at maximum (slight overshoot) |
| 25.450 → | `×6` settled |

**Shrink-out 66 ms → 33 ms gap → scale-in 166 ms. Total swap ≈ 270 ms.**

Crucially, **the increment is deferred until after the last win label has cleared** — 1.45 s after
the win reveal began, 1.67 s after the board settled. It is a separate presentation beat, not part
of the win animation. [EXT: P1 @ 00:23.70 → 00:25.15]

### 12. Counter roll-up — curve shape

Sampled every 2 CFR-60 frames (33.33 ms) on BIG WIN #3, final 27.50 at $1.00 bet.
[EXT: P1 @ 00:54.80 → 00:55.80]

| t | value | Δ | t | value | Δ |
|---|---|---|---|---|---|
| 54.900 | 2.46 | — | 55.367 | 19.54 | 1.17 |
| 54.933 | 3.67 | 1.21 | 55.400 | 20.79 | 1.25 |
| 54.967 | 4.91 | 1.24 | 55.433 | 22.00 | 1.21 |
| 55.000 | 6.12 | 1.21 | 55.467 | 23.25 | 1.25 |
| 55.033 | 7.33 | 1.21 | 55.500 | 24.46 | 1.21 |
| 55.067 | 8.54 | 1.21 | 55.533 | 25.67 | 1.21 |
| 55.100 | 9.79 | 1.25 | 55.567 | 26.91 | 1.24 |
| 55.133 | 11.00 | 1.21 | 55.600 | **27.50** | 0.59 (clamp) |
| 55.167 | 12.21 | 1.21 | | | |
| 55.200 | 13.46 | 1.25 | | | |
| 55.267 | 15.88 | 1.21/f | | | |
| 55.300 | 17.12 | 1.24 | | | |
| 55.333 | 18.37 | 1.25 | | | |

**The curve is DEAD LINEAR.** No ease-in, no ease-out, no accelerate-then-decelerate.
Δ is 1.21–1.25 per 33.33 ms for the entire run, then a single truncated step that clamps
exactly at the target.

**Rate = 36.66 × bet per second** (2.46 → 26.91 over 0.667 s).
Cross-checked on BIG WIN #1 (final 26.20): 2.90 at 33.350 → 25.01 at 33.950 = **36.85 ×/s**.
[EXT: P1 @ 00:33.350 → 00:33.950]

**Total roll-up duration:** 27.50× → **750 ms**; 26.20× → **711 ms**.
Since the two rates agree to 0.5% while the durations differ by 5%, this is a **fixed rate**, not
a fixed duration.

**Completion punch:** when the count clamps, the number scales down and springs back —
smallest at 55.733, back to full by ~55.80 (**~130 ms**). [EXT: P1 @ 00:55.700 → 00:55.800]

### 13. Win tier banners

**Only one tier appears in the recording: BIG WIN.** No MEGA/SUPER/EPIC tier is reached
(largest single win = 27.50×; the feature total of 89.20× uses a separate TOTAL WIN card).

**Threshold.** A 16.90× win gets **no** banner [EXT: P1 @ 00:23.60 – 00:26.50, board luminance
never dims]. A 23.60× win does [EXT: P1 @ 00:44.75]. **Threshold ∈ (16.90×, 23.60×]** — consistent
with a 20× rule, but not resolvable further from this recording.

**The banner upgrades mid-count — and it is scheduled, not value-triggered.**
The plain number counts up alone on the dimmed board; partway through, the letters `B I G  W I N`
fly in from left and right and assemble around it while the count keeps running.

| | BIG WIN #1 (26.20×) | BIG WIN #3 (27.50×) |
|---|---|---|
| roll-up start | 33.271 | 54.833 |
| board dim begins | 33.70 | 54.90 |
| **first banner letters visible** | **33.700** | **55.233** |
| offset from roll-up start | **429 ms** | **400 ms** |
| counter value at that instant | 15.69 | 14.04 |
| letters fully assembled | 33.850 | 55.433 |
| **entrance duration** | **150 ms** | **200 ms** |
| roll-up completes | 34.00 | 55.600 |
| hold at full opacity | → 35.5 | → 56.633 |
| **fade-out** | ~200 ms | **56.633 → 56.833 = 200 ms** |
| **total on screen** | ~1.95 s | **1600 ms** |

**Because the banner appeared at counter 14.04 in one case and 15.69 in the other — and a 16.90×
win never got a banner at all — the banner is triggered by the FINAL award, then scheduled at a
fixed ~400–430 ms into the roll-up.** It is not the counter crossing a threshold.

The banner holds **1033 ms after the count has finished** before it starts to fade
[EXT: P1 @ 00:55.600 → 00:56.633].

**Board dim under the banner:** board-band luminance drops 130 → 60–64, i.e. **~50%**, and returns
to 130 within ~170 ms of the banner clearing. [EXT: P1 @ 00:33.50 → 00:35.75]

### 14. Feature trigger

[EXT: P2 @ 00:36.865 → 00:42.90]

| Segment | Time | Duration |
|---|---|---|
| Last (4th) scatter lands, flash fires | 36.865 | 17 ms attack |
| Flash decay + board holds dim | 36.865 → 37.530 | 665 ms |
| Board un-dims | 37.565 | — |
| Scatter celebration pulse (all 4 `FS` scale/glow) | 38.232 → 39.630 | 1398 ms |
| **Total freeze/hold from last scatter to transition** | **36.865 → 39.665** | **2800 ms** |
| Fade to black | 39.665 → 40.032 | **367 ms** |
| Intro card fades in | 40.032 → 40.300 | **268 ms** |
| **Card held — perfectly static** | 40.300 → 42.298 | 1998 ms |
| Card exit / board returns | 42.298 → 42.900 | **602 ms** (main rise 470 ms) |

**The card hold is literally frozen**: full-frame luminance is constant to ±0.01 across the whole
1998 ms — no idle animation, no drift. But the card carries "PRESS TO CONTINUE", so **the 2.0 s is
the player's dwell, not a designed hold.** The engine-authored parts are the 367 ms fade-out,
268 ms fade-in and 602 ms exit.

### 15. TOTAL WIN card

[EXT: P1 @ 00:58.163 → 00:61.610]

| Segment | Time | Duration |
|---|---|---|
| Board → card transition (fade) | 58.163 → 58.530 | **367 ms** (identical to the feature transition) |
| Card visible (slow ambient drift only) | 58.530 → 60.978 | 2448 ms — **player-gated**, "PRESS TO CONTINUE" |
| Exit flash rise | 60.978 → 61.295 | **317 ms** |
| Settle into base-game scene | 61.295 → 61.610 | 315 ms |
| **Total exit** | | **632 ms** |

The card shows `TOTAL WIN` with a trophy and chequered flag over a garage/track scene and the
value `89.20` in a bordered plate. On return to base game the balance rolls up $895.00 → $984.20.

---

## Audio

48 kHz, analysed as mono. Envelope windows of 2.5 ms (120 samples) and 25 ms (1200 samples).

### Audio / visual offset

| Event | Visual | Audio onset | Offset |
|---|---|---|---|
| Spin button press | 22.733 (icon swap) | **22.733–22.735** (>8 kHz transient, −44.1 dB, +25.4 dB rise) | **coincident, ≤3 ms** — below the 17.5 ms resolution limit |
| Reel spin loop start | 22.750 (reel 1 moves) | 23.075 (>6 kHz band −97.7 → −66.7 dB) | **audio lags 325 ms** — the whoosh only comes up once all four reels are running |
| Reel spin loop end | 26.167 (reel 4 static) | 26.05 (>2.5 kHz −58.8 → −71.4 dB) | **audio leads 120 ms** |

[EXT: P2 @ 00:22.733 → 00:26.17]

There is a deliberate **~250 ms high-band gap** between the button click and the spin loop coming
up (>6 kHz falls to −97.7 dB at 23.000). The press reads as a discrete "clunk", then the reels
whoosh in.

### Reel-stop pitch ladder

**NOT MEASURABLE in this recording.** The four reel-stop transients could not be isolated at any
band tried (>2.5 kHz, >6 kHz, >8 kHz RMS/peak envelopes, and a 700–9000 Hz log spectrogram at
1.3 ms/px over the 24.15–26.35 window). The music bed is continuous, dense in 200–2000 Hz, and
the stop sounds sit under it. High-band onset candidates at 24.258, 24.723 and 25.773 are within
44–90 ms of the visual impacts (24.333 / 24.767 / 25.683), which is suggestive but not clean
enough to call, and no reliable fundamental could be extracted for any of them. **Whether the
stops rise in pitch, and by how much, is unknown from this material.**

### Anticipation audio

[EXT: P1 @ 00:06.60 → 00:12.60]

| Phase | Time | Level (25 ms max RMS) |
|---|---|---|
| Scatter landing hit #1 | 6.80 – 7.00 | **−36.2 dB** |
| Scatter landing hit #2 | 7.20 – 7.40 | **−34.7 dB** (loudest point) |
| Anticipation bed while reels 3+4 run | 7.40 – 9.00 | −40 to −44 dB |
| **Hush** | 9.20 – 11.00 | **−48 to −53.6 dB** (drops ~10 dB) |
| Build into the reel-4 stop | 11.40 – 11.60 | **−42.3 dB** (rises ~11 dB) |
| Release (scatter missed) | 11.80 – 12.20 | −48 to −52 dB |

**Type: sustained tone + sub-bass rumble, not a drum roll and not a classic swept riser.**
The spectrogram shows a sustained band around **~1.2 kHz** appearing at 9.45 s that is absent
before, plus strong sub-200 Hz content from 9.7 s to 11.7 s. There is no rising pitch sweep.
**Duration ≈ 4.3 s** (7.4 → 11.7). **Resolution: it just stops.** When reel 4 lands without the
scatter the whole bed cuts within ~250 ms with **no resolution stinger** — a clean 10 dB drop from
−42.3 dB at 11.60 to −52.4 dB at 12.00. The miss is not celebrated or punctuated.

Frequency identification is approximate — the music bed overlaps the same range.

### Music ducking under wins

[EXT: P1 @ 00:54.80 → 00:56.80] Broadband level: −52.3 dB at 54.80 → −47.7 at 55.00 →
−45.8 at 55.40 → −43.9 at 55.60 → −40.3 at 55.80 → **−38.6 dB at 56.00** → −49.6 at 56.20 →
−53.8 at 56.80.

The mix **rises 13.7 dB** into the banner and falls back 15 dB after it. **Whether the music
itself is ducked under the win stinger is not separable** from the win stinger's own level in this
mix — the two occupy overlapping bands and there is no isolated music-only reference at the same
moment.

### Silence beat before a reveal

**Yes, and it is inside the feature intro card.** [EXT: P2 @ 00:41.05 → 00:41.925]

| Time | Level |
|---|---|
| 41.050 | −50.1 dB |
| 41.100 | −60.6 dB |
| 41.200 | −69.8 dB |
| **41.300 – 41.400** | **−80.2 to −82.4 dB (effectively silent)** |
| 41.450 – 41.900 | −66 to −75 dB |
| **41.925** | **−48.0 dB (hit)** |

**Fade into silence: 250 ms (41.05 → 41.30). Silence length: ~625 ms (41.30 → 41.925).**
The hit at 41.925 lands **373 ms before** the visual card exit at 42.298 — the audio leads the
visual out of the card.

The card itself is visually frozen through all of this, so the entire dramatic beat is carried by
the audio.

---

## What this game does that a naive implementation would not

1. **Per-position multiplier badges are a fixed overlay, not part of the reel strip.** The `×N`
   badge sits in the bottom-right of every cell and stays perfectly still while symbols blur past
   behind it [EXT: P2 @ 00:24.000]. A naive build would attach the multiplier to the symbol and
   let it spin — which would destroy the whole "this POSITION is hot" read.
2. **The reel winds up before it drops.** 35 px (0.16 cell) of upward travel over 217 ms, a 2-frame
   hold, then 133 ms of downward acceleration [EXT: P2 @ 00:22.78 → 00:23.13]. Almost every
   from-scratch reel goes straight down.
3. **Start stagger 133 ms, stop stagger 467 ms — a 3.5× asymmetry.** The reels leave together and
   arrive slowly. Naive implementations use the same stagger for both.
4. **Reel stops overshoot ~0.11 cell downward and ease back UP over 200–250 ms, with no second
   oscillation** [EXT: P2 @ 00:24.37 → 00:25.95]. A spring with bounce-back would look wrong here.
5. **A further 230–320 ms of non-translating landing animation runs after the reel is positionally
   at rest** [EXT: P2 @ 00:24.55 → 00:26.17]. The reel is "done" a third of a second before it
   looks done.
6. **When a scatter teaser is armed the stop stagger COMPRESSES to 333–380 ms** (0.71–0.81× normal)
   [EXT: P2 @ 00:33.13 → 00:33.47]. The game gets the boring reels out of the way faster to reach
   the interesting one sooner. Almost nobody builds this.
7. **The anticipation escalates: reel 4's added hold (+3.76 s) is 1.49× reel 3's (+2.53 s)**
   [EXT: P1 @ 00:05.97 → 00:12.05], not a flat per-reel delay.
8. **Anticipation lighting is event-driven, not a loop.** Each landing scatter fires a single
   +63% full-frame flash with a 1-frame attack and 400 ms decay, and between flashes the board
   sits at a −7% dim [EXT: P1 @ 00:07.017; P2 @ 00:37.53]. There is no pulsing marquee at all.
9. **Ways wins are revealed in two stages per connection:** `0.10x7` for 570 ms, then it flips to
   `0.70` [EXT: P1 @ 00:23.95 → 00:24.55]. The player is shown the multiplier being applied before
   they see the money.
10. **Per-way label colour tiers by value** — green below ~10× bet, magenta above
    [EXT: P1 @ 00:24.20].
11. **The position multiplier increment is deferred 1.45 s, until after the last win label clears,
    and is a shrink-out/scale-in swap (66 ms out, 33 ms gap, 166 ms in)** [EXT: P1 @ 00:25.12 →
    00:25.38]. Incrementing it at the same time as the win would bury the game's core mechanic.
12. **The roll-up is dead linear at 36.7× bet per second with a hard clamp** — no ease-out at all
    [EXT: P1 @ 00:54.90 → 00:55.60]. Most engines default to ease-out, which reads as slower and
    less confident here.
13. **The BIG WIN banner is scheduled ~400–430 ms into the roll-up based on the final award, not
    triggered by the counter crossing a threshold.** It appeared at counter 14.04 on one win and
    15.69 on another, while a 16.90× win got no banner at all
    [EXT: P1 @ 00:33.700; 00:55.233; 00:23.60].
14. **The banner holds 1033 ms after the count has finished** before a 200 ms fade
    [EXT: P1 @ 00:55.60 → 00:56.83]. The pause after the number stops is longer than the count.
15. **A 2.8 s freeze runs between the last scatter landing and the transition** — flash decay,
    un-dim, then a 1.4 s scatter celebration pulse — before anything moves
    [EXT: P2 @ 00:36.865 → 00:39.665].
16. **A ~625 ms hard silence (−82 dB) sits in the middle of the frozen feature intro card**, with
    an audio hit 373 ms before the visual exit [EXT: P2 @ 00:41.30 → 00:41.925]. The card does
    nothing; the audio does everything.
17. **Reel spin duration is variable (1.47–2.68 s) but the stop cascade is rigid.** The client
    spins until the server answers, then runs a fixed 467 ms cascade
    [EXT: P2 @ 00:05.83 – 00:24.77].
18. **All the base timings land on exact 60 Hz frame counts:** 133 ms = 8 frames, 467 ms = 28
    frames, 200 ms = 12 frames. The engine is authored on a 60 Hz tick.

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "game": "Motor Ways",
  "studio": "Paperclip Gaming",
  "studioAttribution": "confirmed_by_logo_mark_only_no_wordmark_or_paytable_in_recording",
  "sources": [
    { "file": "motor ways paperclip part 2.mp4", "durationSec": 55.438, "avgFps": 57.164, "timebase": "1/600", "resolutionLimitMs": 17.5, "chronologicalOrder": 1 },
    { "file": "motor ways paperclip.mp4", "durationSec": 67.015, "avgFps": 57.376, "timebase": "1/600", "resolutionLimitMs": 17.4, "chronologicalOrder": 2 }
  ],

  "grid": { "reels": 4, "rows": 4, "cellWidthPx": 225, "cellHeightPx": 219, "boardPx": [899, 877], "canvasPx": [2114, 1178] },
  "payModel": "ways",
  "waysCount": 256,
  "maxWinX": 10000,
  "rtpPercent": null,

  "mechanics": {
    "positionMultipliers": true,
    "positionMultiplierBaseValue": 1,
    "positionMultiplierBadgeIsStaticOverlay": true,
    "positionMultiplierIncrementsOnWin": true,
    "positionMultiplierPersistsForBonus": true,
    "scatterSymbol": "FS",
    "scattersForFeature": 4,
    "wildSymbol": "W",
    "features": ["Engine Bonus (10 free spins, position multipliers persist)", "Nitro Bonus (randomised start multipliers)", "Extra Chance"],
    "bonusBuy": { "extraChanceXBet": 3, "engineBonusXBet": 100, "nitroBonusXBet": 300, "volatilityBolts": { "extraChance": 3, "engineBonus": 4, "nitroBonus": 5 }, "confirmModal": true }
  },

  "spin": {
    "pressToFirstReelMotionMs": 17,
    "pressToOnePixelTravelMs": 67,
    "reelStartStaggerMs": 133,
    "windUpDirection": "up",
    "windUpAmplitudePx": 35,
    "windUpAmplitudeCells": 0.16,
    "windUpDurationMs": 217,
    "windUpHoldFrames": 2,
    "accelerationToTopSpeedMs": 133,
    "topSpeedCellsPerSec": 7.5,
    "topSpeedPxPerSec": 1643,
    "symbolPitchMs": 133,
    "motionBlur": true,
    "reelSpinDurationVariableSec": [1.47, 2.68],
    "reelSpinDurationServerGated": true
  },

  "reelStop": {
    "staggerMs": 467,
    "staggerFrames60": 28,
    "impactToImpactStaggerMs": [434, 400, 516],
    "overshootDirection": "past_target_then_back_up",
    "overshootPx": [18, 17, 37, 25],
    "overshootCellsTypical": 0.11,
    "overshootSettleMs": [200, 233, 217, 250],
    "oscillations": 1,
    "landingAnimationAfterSettleMs": [233, 250, 317, 217]
  },

  "baseSpinCycle": {
    "pressToBoardStaticMs": 3434,
    "pressToBoardEnergyBaselineMs": 3567,
    "boardStaticToButtonReenableMs": [184, 233, 266, 384],
    "pressToPressObservedSec": [4.70, 4.53, 4.40, 3.32],
    "turboMs": null
  },

  "anticipation": {
    "trigger": "scatter_FS_landing_on_leading_reels",
    "scattersNeededToArm": 2,
    "leadingReelStopStaggerCompressedMs": [333, 380],
    "compressionRatioVsNormal": 0.76,
    "addedHoldReel3Ms": 2530,
    "addedHoldReel4Ms": 3760,
    "escalationRatioReel4OverReel3": 1.49,
    "spinDurationRatioVsNormal": { "reel3": 2.1, "reel4": 2.4 },
    "maxChainReelsObserved": 2,
    "flashOnScatterLanding": true,
    "flashDelayAfterReelRestMs": [50, 100],
    "flashAttackMs": 17,
    "flashPeakLuminanceGainPct": 63,
    "flashDecayTo50PctMs": 250,
    "flashDecayToBaselineMs": 400,
    "flashColour": "white_core_cyan_blue_wash",
    "sustainedBoardDimPct": 7,
    "marqueePulsePeriodMs": null
  },

  "winReveal": {
    "mode": "sequential_per_way",
    "boardSettleToFirstHighlightMs": 100,
    "highlightStyle": "green_cell_frame_plus_dim_of_non_winning",
    "labelAppearGapMs": 100,
    "labelFormatStage1": "<baseAmount>x<positionMultiplier>",
    "labelStage1DurationMs": 570,
    "labelFormatStage2": "<product>",
    "labelResolveGapMs": [50, 100],
    "labelFadeOutStartMs": 1300,
    "labelColourLowValue": "green",
    "labelColourHighValue": "magenta",
    "labelColourThresholdXBetRange": [8.5, 11.4]
  },

  "positionMultiplierIncrement": {
    "delayAfterRevealStartMs": 1450,
    "oldValueShrinkOutMs": 66,
    "gapFramesBothAbsent": 2,
    "gapMs": 33,
    "newValueScaleInMs": 166,
    "totalSwapMs": 270,
    "scaleInOvershoot": true
  },

  "rollUp": {
    "curve": "linear",
    "easeIn": false,
    "easeOut": false,
    "rateXBetPerSec": 36.7,
    "rateSamplesXBetPerSec": [36.66, 36.85],
    "clampAtTarget": true,
    "durationForWin27_5xMs": 750,
    "durationForWin26_2xMs": 711,
    "completionPunchMs": 130
  },

  "winTierBanners": {
    "tiersObserved": ["BIG WIN"],
    "bigWinThresholdXBetRange": [16.9, 23.6],
    "bigWinThresholdLikely": 20,
    "upgradesMidRollUp": true,
    "triggerBasis": "final_award_scheduled_not_counter_threshold",
    "entranceDelayFromRollUpStartMs": [400, 429],
    "entranceDurationMs": [150, 200],
    "entranceStyle": "letters_fly_in_from_left_and_right_and_assemble",
    "holdAfterCountCompleteMs": 1033,
    "exitFadeMs": 200,
    "totalOnScreenMs": 1600,
    "boardDimPct": 50,
    "boardUndimAfterExitMs": 170
  },

  "featureTrigger": {
    "lastScatterToTransitionMs": 2800,
    "flashDecayAndDimMs": 665,
    "undimAtMs": 700,
    "scatterCelebrationPulseMs": 1398,
    "fadeToBlackMs": 367,
    "cardFadeInMs": 268,
    "cardHoldMs": 1998,
    "cardHoldIsPlayerGated": true,
    "cardStaticNoIdleAnimation": true,
    "cardExitMs": 602
  },

  "totalWinCard": {
    "transitionInMs": 367,
    "holdMs": 2448,
    "holdIsPlayerGated": true,
    "exitFlashRiseMs": 317,
    "exitTotalMs": 632,
    "balanceRollUpOnReturn": true
  },

  "audio": {
    "sampleRateHz": 48000,
    "spinButtonClickOffsetMs": 0,
    "spinButtonClickPeakDbfs": -44.1,
    "gapBetweenClickAndSpinLoopMs": 250,
    "spinLoopStartLagAfterFirstReelMotionMs": 325,
    "spinLoopEndLeadBeforeLastReelStaticMs": 120,
    "reelStopPitchLadderHz": null,
    "anticipationType": "sustained_tone_plus_sub_bass_rumble",
    "anticipationToneHzApprox": 1200,
    "anticipationDurationMs": 4300,
    "anticipationHushDropDb": 10,
    "anticipationBuildRiseDb": 11,
    "anticipationMissResolutionStinger": false,
    "anticipationMissCutMs": 250,
    "bigWinLevelRiseDb": 13.7,
    "musicDuckDb": null,
    "featureCardSilenceFadeInMs": 250,
    "featureCardSilenceDurationMs": 625,
    "featureCardSilenceFloorDbfs": -82,
    "featureCardExitAudioLeadMs": 373
  },

  "ui": {
    "language": "de-DE",
    "currency": "USD",
    "balanceFormat": "$1,000.00",
    "betFormat": "$1.00",
    "balanceLabel": "GUTHABEN",
    "betLabel": "EINSATZ",
    "winLabel": "GEWINN",
    "featureTotalLabel": "GESAMTGEWINN",
    "freeSpinCounterLabel": "FREISPIELE",
    "controlBarOrder": ["menu", "balance", "bet_with_steppers_and_slider", "spin_button", "autoplay", "turbo"],
    "studioBadgePosition": "bottom_left",
    "supportIconPosition": "bottom_right"
  },

  "engineClock": { "authoredAtHz": 60, "evidence": "133ms=8f, 467ms=28f, 200ms=12f" }
}
```

---

## NOT MEASURABLE

- **RTP.** Never displayed. The hamburger menu, info screen and paytable are not opened in either
  recording.
- **Paytable symbol values.** Same reason.
- **Reel-stop audio pitch ladder.** The four stop transients cannot be isolated from the continuous
  music bed at any band tested (>2.5 kHz, >6 kHz, >8 kHz envelopes; 700–9000 Hz log spectrogram at
  1.3 ms/px). No fundamental could be extracted, so no claim about rising pitch is made.
- **Music ducking depth under wins.** The broadband level rises 13.7 dB into the BIG WIN, but the
  win stinger and the music occupy overlapping bands and there is no isolated music-only reference
  at the same instant. Ducking may or may not be applied.
- **Turbo / quick-spin timing.** The lightning-bolt button is present in the control bar and in the
  free-spins bar but is never pressed. Only one spin speed is observable.
- **Autoplay.** Button present, never used.
- **Symbol landing squash/stretch specifically.** A 230–320 ms non-translating settle animation is
  measurable, but it cannot be decomposed into squash vs glow vs the ambient sparkle particles that
  ride on every symbol.
- **Win tiers above BIG WIN.** Largest single win in the recording is 27.50×. Whether MEGA/EPIC
  tiers exist, and their thresholds, is unknown.
- **Nitro Bonus.** Only the Engine Bonus was purchased. The Nitro Bonus buy card previews `x?`
  badges, implying randomised starting multipliers, but the feature itself never runs.
- **Extra Chance.** Never activated.
- **Base-game win presentation.** No base-game win occurs in the recording — all five base spins
  are dead. Every win measurement above is from inside the Engine Bonus.
- **Anticipation chains of 3+ reels.** Only 2-reel chains occur.
- **Exact BIG WIN threshold.** Bounded to (16.90×, 23.60×] only.
- **Whether the intro-card and total-win hold durations are engine defaults.** Both carry
  "PRESS TO CONTINUE"; the observed 2.0 s and 2.45 s holds are player dwell times, not design
  parameters. Only the fade/exit durations around them are engine-authored.
- **Free-spins reel timing as a separate profile.** Free-spin stop staggers measured at 483–500 ms
  vs the base game's 467 ms; the difference is within measurement scatter and I cannot say whether
  the feature uses a distinct timing table.
