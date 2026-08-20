# Blood & Shadow 2 — Nolimit City — frame measurements

All timings are read from presentation timestamps (stream timebase 1/600 s), never from
frame counts × 1/60. Every number carries its source as `[EXT: <file> @ MM:SS.mmm]`.

Source-file aliases used throughout:

| alias | file |
|---|---|
| `part1` | `C:\Users\noski\Desktop\SLOT REF CORPUS\ways\blood & shadow 2 no limit part 1.mp4` |
| `part0` | `C:\Users\noski\Desktop\SLOT REF CORPUS\ways\blood & shadow 2 no limit.mp4` |

`part1` is chronologically *earlier* than `part0` despite the filename — `part1` runs from
the loading screen through two bonus buys; `part0` picks up mid-feature with the running
total already at 197.50 and ends with the feature summary panel. The filenames are misleading.

---

## Source files

| | `part1` | `part0` |
|---|---|---|
| video duration | 144.880 s | 34.803 s |
| frames | 8129 | 1975 |
| container `r_frame_rate` | 60/1 (lie) | 60/1 (lie) |
| real `avg_frame_rate` | 1625800/28979 = **56.10 fps** | 395000/6963 = **56.73 fps** |
| timebase | 1/600 | 1/600 |
| resolution | 2114 × 1178, h264 | 2114 × 1178, h264 |
| audio | aac 48 kHz stereo | aac 48 kHz stereo |

**Frame-interval histogram (measured from PTS, not assumed):**

| Δt | `part1` | `part0` |
|---|---|---|
| 16.7 ms | 7576 (93.2 %) | 1864 (94.4 %) |
| 33.3 ms | 533 (6.6 %) | 104 (5.3 %) |
| 50.0 ms | 16 | 5 |
| 15.0 ms | 3 | 1 |

**Resolution limit.** The underlying capture grid is a true 60 Hz clock with dropped frames —
every PTS lands exactly on a 1/60 s boundary. So the resolution is **16.7 ms** in the 93–94 %
of the timeline that is dense, degrading to **33.3 ms** (one drop) or **50 ms** (two drops) at
the gaps. Where a measured boundary sits next to a drop I state the ambiguity explicitly
(e.g. reel 3 of spin 2 stops at 8.2500 *or* 8.2667 — the 8.2500 frame is missing).
No number in this document is quoted finer than 16.7 ms.

**Measurement method.** Reel motion was measured by minimum-SAD vertical registration between
consecutive frames on a 180 px-wide grayscale strip taken from the centre of each reel
(±80 px search, 2-px row / 2-px column subsampling). This resolves sub-cell displacement to
±1 px and is what produced the backswing and overshoot numbers. Event *locations* were found
with per-reel `scdet` MAFD time-series over the whole file. Colour flashes were measured with
`signalstats` YAVG/VAVG. Audio onsets were measured from 5 ms-hop RMS on band-limited PCM;
tonal content from a 2 Hz-resolution DFT over a 70 ms Hann window.

**Reel geometry (measured, verified with a drawn grid overlay):** grid rect x 465…1650,
y 137…819 → 1185 × 682 px. Base game cell = **237 × 170.5 px**. Feature cell = **237 × 136.4 px**.

---

## Observable game spec

Everything in this section is read off the screen. Nothing here is web research.

### Studio attribution — CONFIRMED as Nolimit City

The filename says "no limit" and the recording backs it up:

- Splash screen carries the studio's trademarked mechanic badges in the bottom-right corner:
  **`xSPLIT ®`**, **`xBET ™`**, and **`VOLATILITY EXTREME`** with a thermometer glyph
  [EXT: part1 @ 00:00.500]
- The feature-buy overlay is headed **`Nolimit Bonus`** (red pill, lightning glyph) and
  **`Nolimit Booster`** (red pill, chevrons) — those are Nolimit City's own product names for
  their buy menus, printed verbatim on screen [EXT: part1 @ 00:24.300]
- Title text top-right of every frame: `Blood & Shadow 2` [EXT: part1 @ 00:04.000]

**Caveat:** no literal "Nolimit City" wordmark, no loading-screen logo and no paytable footer
appears anywhere in either file — the player never opens the info screen. The attribution rests
on the four trademarked strings above, which are unambiguous.

### Grid and pay model

| | value | source |
|---|---|---|
| base game grid | **5 reels × 4 rows** | [EXT: part1 @ 00:04.000] |
| feature grid | **5 reels × 5 rows** | [EXT: part1 @ 00:36.500], [EXT: part1 @ 01:26.500] |
| pay model | **WAYS** — win label reads `0.75` over `3 Gewinnwege` ("3 win ways") | [EXT: part1 @ 00:13.200] |
| win evaluation | left-to-right adjacent reels; a 4-reel fangs combo with 3 stacked on reel 1 paid "3 Gewinnwege" | [EXT: part1 @ 00:13.200] |
| tumble / refill | winning cells are destroyed and the holes refill by drop-in | [EXT: part1 @ 00:15.283–00:16.450] |

### Meters and mechanics visible on screen

| element | reading | source |
|---|---|---|
| progress bar under the reels, base game | `0 / 20` → `10 / 20` | [EXT: part1 @ 00:04.000], [EXT: part1 @ 00:12.650] |
| progress bar, feature | `0 / 80` → `21 / 80` → `43 / 80` | [EXT: part1 @ 00:36.500 / 01:00.500 / 01:26.500] |
| collection row | strip of 5 symbol slots directly below the reels (eye, `∫`, `∿∿`, fangs, cross) | [EXT: part1 @ 01:16.300] |
| collect symbol | bloody eyeball pile captioned `+10`, grows into a red triangle-and-eye glyph | [EXT: part1 @ 00:11.700] |
| multiplier | orange `2X` badge in the lower-left of a cell; **only 2X occurs in the corpus** | [EXT: part1 @ 00:08.483] |
| Sticky Wild | ram skull with a red `W`, flanked by candles; carries the 2X badge | [EXT: part1 @ 00:09.033] |
| splash slide 1 | `CANDLE SPINS` (candle with `+2` arrow) and `STICKY WILD` (ram-skull fence) — carousel has 7 dots, only slide 1 shown before the player pressed `FORTFAHREN` | [EXT: part1 @ 00:00.500] |
| in-feature bonus rounds seen | Candle Spins (goat-demon altar, candle ring, spins-left counter) | [EXT: part0 @ 00:13.000] |
| character sting | hooded figure holding a heart, speech balloon `"ARISE AND SHINE!"` | [EXT: part1 @ 02:16.000] |

### Bonus buy menu (full price list, read off screen)

`Nolimit Bonus` [EXT: part1 @ 00:24.300]

| tile | price (× bet) |
|---|---|
| `6 HALIFAX GIBBET Spins` | 100 |
| `10 REIGN OF TERROR Spins` | 500 |
| `40% 40% 20% LUCKY DRAW` | 240 |

`Nolimit Booster` [EXT: part1 @ 00:24.300]

| tile | price (× bet) |
|---|---|
| `xBET` | 2.50 |
| `100% xSPLIT WILD / WILD` | 66 |

A modal appears on first open: `40% 40% 20% LUCKY DRAW — Die Gesamtkosten für die gewählte
Funktion werden bei jeder Drehung von Ihrem Guthaben abgezogen. / Nicht erneut anzeigen /
AKTIVIEREN` [EXT: part1 @ 00:23.382]. Both buys in the recording were taken: Lucky Draw 240×
at [EXT: part1 @ 00:25.482] and Reign of Terror 500× at ≈[EXT: part1 @ 01:33.5].

### Bet and balance display format

German UI, demo mode, cherry/blood-drop currency glyph:

| field | rendering | source |
|---|---|---|
| bet | `EINSATZ 🍒 1.00` (bottom-left) | [EXT: part1 @ 00:04.000] |
| balance | `GUTHABEN 🍒 10 000,00` (bottom-right) | [EXT: part1 @ 00:04.000] |
| total win | `GESAMTGEWINN 🍒 26.85` (bottom-centre, yellow) | [EXT: part1 @ 01:16.300] |
| bonus cost | `GESAMTKOSTEN 🍒 500` (bottom-left, above EINSATZ) | [EXT: part1 @ 01:40.200] |
| demo flag | `DEMO` top-left | all frames |

Note the inconsistency on screen: the balance uses a comma decimal and space thousands
separator (`10 000,00`) while bet and win use a period decimal (`1.00`, `26.85`). That is what
is rendered, not a transcription error. The balance is clipped by the right edge of the capture
in most frames (`9 997,` etc.), so cents are not always readable.

### Control bar layout

Left column, top → bottom: game logo `BLOOD & SHADOW II` · yellow star disc (opens Nolimit
Bonus buy) · `☰` hamburger · speaker disc (yellow ring = sound on) · chip/coin disc (bet).

Right column, top → bottom: red disc with a lightning bolt (Nolimit Booster) · large
rounded-square **SPIN** button with a circular-arrow glyph · `▶` autoplay disc · `⚡` turbo disc ·
support headset in the very corner.

Centre-bottom: the `n / 20` (or `n / 80`) progress bar sits inside the reel cabinet frame,
below the collection row.

**During a spin the entire left column and the spin/autoplay buttons are hidden.** Only the
speaker and turbo discs remain [EXT: part1 @ 00:08.600]. In the feature the spin button is
replaced by a rounded-square spins-remaining counter [EXT: part1 @ 01:16.300].

### RTP / max win

**Not shown.** The player never opens the info or paytable screen in either file. The only
volatility statement anywhere on screen is the splash-screen badge `VOLATILITY EXTREME`
[EXT: part1 @ 00:00.500]. No RTP percentage and no max-win multiplier is displayed at any point.

---

## Event timeline

### `part1` (144.880 s)

| time | event |
|---|---|
| 00:00.000–00:02.280 | splash carousel (`CANDLE SPINS` / `STICKY WILD`) + `DEMO-MODUS` modal |
| 00:02.400 | base board idle, 5×4, meter `0 / 20` |
| 00:04.350 | **spin 1** press |
| 00:06.950 | **spin 2** press (a 2X dagger symbol lands on reel 5) |
| 00:10.233 | **spin 3** press (`+10` collect on reel 3 → anticipation on reels 4 & 5 → 3-way win → tumble) |
| 00:17.517 | **spin 4** press (clean, no specials — the reference cycle) |
| 00:22.117 | bonus-buy menu opened |
| 00:23.382 | Lucky Draw explanation modal |
| 00:25.482 | buy confirmed, Lucky Draw 240× |
| 00:26.300–00:31.300 | buy transition (fade → fire → rope → orb → 5-glyph reveal → black → feature) |
| 00:31.300–00:34.500 | first feature spin |
| 00:34.5–01:28 | Lucky Draw feature, meter `/80`, 2X sticky wilds accumulate on the top row |
| 01:28.5–01:33.5 | buy menu again, 500× Reign of Terror selected |
| 01:36.6–01:38.7 | 5-glyph reveal |
| 01:38.963–01:39.280 | **feature intro card entrance** (`REIGN OF TERROR / Spins / 10`) |
| 01:39.280–01:42.597 | card held (user-gated by `FORTFAHREN`) |
| 01:42.597–01:43.100 | card exit |
| 01:44.200 | first Reign of Terror spin |
| 01:53–02:02 | Candle Spins screen, accumulator rolls to 25.50 |
| 02:12.678–end | Candle Spins screen, accumulator rolls 0 → 48.67 (still running when the file ends) |

### `part0` (34.803 s)

| time | event |
|---|---|
| 00:00.000–00:09.900 | feature spins, running total `197.50` |
| 00:09.947–00:15.280 | **Candle Spins accumulator roll-up 0 → 18.00** |
| 00:17.500–00:26.100 | further feature spins, total reaches `215.50` |
| 00:26.398–00:26.898 | **feature summary panel fade-in** (`SIE HABEN GEWONNEN / 215.50 / GESPIELTE SPINS / 11`) |
| ≈00:30.200 | `FORTFAHREN` clicked, return to base game |
| 00:30.5–00:34.803 | base game idle, spin button armed red with `500` (buy queued) |

---

## Measurements

### 1. Spin button press → first reel motion

| quantity | value | source |
|---|---|---|
| button visual state change (spin button, autoplay, star and menu all disappear in the same frame) | 6.9500 | [EXT: part1 @ 00:06.950] |
| first measurable reel-0 displacement (−1 px) | 6.9833 | [EXT: part1 @ 00:06.983] |
| **press → first reel motion** | **33 ms** (2 frames) | |

Press frames for all four base spins, found by MAFD spike on the button region
(crop 300×300 @ 1680,630):
4.3500, 6.9500, 10.2333, 17.5167 [EXT: part1 @ 00:04.350 / 00:06.950 / 00:10.233 / 00:17.517].

**Reel start stagger is essentially zero.** Reels 1 and 2 first move at 6.9833; reels 3, 4 and 5
at 7.0167 (the 7.0000 frame is dropped, so the true spread is ≤ 33 ms). Using peak backswing
velocity as a cleaner landmark: 7.0667 / 7.0833 / 7.0833 / 7.1000 / 7.1167 →
**12.5 ms per reel, 50 ms total spread across the board** [EXT: part1 @ 00:07.067–00:07.117].

### 2. Spin-up: the reels wind up backwards first

Per-frame vertical displacement of reel 1, negative = content moving up
[EXT: part1 @ 00:06.950–00:07.400]:

```
6.9500   0      6.9667   0      6.9833  -1     7.0167  -6     7.0333  -7
7.0500  -9      7.0667 -13      7.0833 -12     7.1000  -8     7.1167  -6
7.1333  -3      7.1500  -2      7.1667  -1     7.1833   0     7.2000   0
7.2167   0      7.2333  +1      7.2500  +2     7.2667  +3     7.2833  +5
7.3000  +7      7.3167  +9      7.3333 +12     7.3500 +14     7.3667 +15
7.3833 >+80 (search saturated)
```

| quantity | value | source |
|---|---|---|
| backswing amplitude, reel 1…5 | −68, −68, −70, −69, −67 px → mean **68.4 px = 0.40 cell** | [EXT: part1 @ 00:07.183] |
| backswing duration (first motion → apex) | **200 ms** | 6.9833 → 7.1833 |
| backswing profile | ease-out; peak −13/−14 px/frame at ~40 % through | |
| hold at apex | **33–50 ms** (reel 1 held −68 for 3 frames) | 7.1833–7.2167 |
| forward launch | begins 7.2333, back through the origin at 7.3667 = **133 ms** | |
| full speed reached | ≥ 80 px/frame by 7.3833 → **press + 433 ms** | |
| motion blur | **yes, rendered** — candle flames behind the reels resolve as continuous vertical streaks, not discrete copies | [EXT: part1 @ 00:07.633–00:07.667] |

### 3. Per-reel stop stagger

Measured as the last frame with high-speed displacement, on three independent spins:

| spin | reel 1 | reel 2 | reel 3 | reel 4 | reel 5 | gaps (ms) |
|---|---|---|---|---|---|---|
| base spin 2 [EXT: part1 @ 00:07.683–00:08.400] | 7.6833 | 7.9000 | 8.1000 | 8.2500* | 8.4000 | 216.7 / 200.0 / 150–167* / 133–150* |
| base spin 4 [EXT: part1 @ 00:18.250–00:18.967] | 18.2500 | 18.4667 | 18.6667 | 18.8167 | 18.9667 | **216.7 / 200.0 / 150.0 / 150.0** |
| feature spin [EXT: part1 @ 01:05.415–01:06.148] | 65.4150 | 65.6317 | 65.8317 | 65.9817 | 66.1483 | **216.7 / 200.0 / 150.0 / 166.7** |

\* the 8.2500 frame is dropped in spin 2, so reel 4's stop is ambiguous by one frame there.

**The stagger is not uniform — it is front-loaded: 217, 200, 150, 150 ms.** The first two gaps
are ~40 % longer than the last two. Total reel-1 → reel-5 spread = **717 ms**.
The feature (5 rows, shorter cells) uses the identical schedule.

### 4. Reel stop overshoot

The reel goes from ≥ 72 px/frame to zero across a **single 16.7 ms interval**. There is no
deceleration ramp. It then sits a few pixels past its resting position and pulls back:

| reel | overshoot sequence (px/frame) | total | settle | as fraction of a cell | source |
|---|---|---|---|---|---|
| spin 2 r1 | −2, −7 | 9 px | 33 ms | 0.053 | [EXT: part1 @ 00:07.700–00:07.733] |
| spin 2 r5 | −2, −6 | 8 px | 33 ms | 0.047 | [EXT: part1 @ 00:08.417–00:08.450] |
| spin 2 r3 | +1, −8, −2, −2, −2, −1, −1 | 15 px | 100 ms | 0.088 | [EXT: part1 @ 00:08.117–00:08.233] |
| spin 2 r4 | −9, −2, −2, −2, −1, −1 | 17 px | 83 ms | 0.100 | [EXT: part1 @ 00:08.283–00:08.383] |
| feature r2 | −3, −7, −1, −1, −1, −2, −2 | 17 px | 100 ms | 0.125 (feature cell) | [EXT: part1 @ 01:05.648–01:05.748] |

**It is a snap-back, not an elastic bounce.** The reel never crosses back past its rest
position and never oscillates. Consistent shape: one frame of −7 to −9 px, then an optional
−1/−2 px creep for 4–6 more frames.

Engine value: **overshoot 9 ± 1 px on the landing frame pair = 0.05 cell, plus up to 8 px of
creep over 65–100 ms.**

### 5. Symbol landing flash — and no squash/stretch

Reel-1 crop, `signalstats` [EXT: part1 @ 00:07.600–00:08.033]:

| t | Y | V (red chroma) |
|---|---|---|
| 7.6833 (last blurred frame) | 53.53 | 129.39 |
| **7.7000 (landing frame)** | **58.71** | **137.27** |
| 7.7333 | 57.97 | 136.12 |
| 7.7833 | 56.25 | 133.46 |
| 7.8333 | 54.37 | 130.82 |
| 7.8667 | 53.47 | 129.39 (baseline) |

| quantity | value |
|---|---|
| flash attack | **0 ms** — full amplitude on the landing frame itself |
| flash decay | **167 ms**, monotonic, near-linear |
| amplitude | ΔV = +7.9 (red tint), ΔY = +5.2 |
| colour | red |

**No squash or stretch.** SAD registration finds a pure rigid translation between all
post-landing frames; symbol geometry is pixel-identical from the landing frame onward
[EXT: part1 @ 00:07.700–00:07.867]. The only post-landing motion is the 9 px reel snap-back.

### 6. Total base spin cycle

Reference cycle = spin 4, no win, no special symbol [EXT: part1 @ 00:17.517–00:19.633]:

| milestone | absolute | Δ from press |
|---|---|---|
| button press | 17.5167 | 0 |
| first reel motion | 17.5500 | +33 ms |
| backswing apex | 17.7500 | +233 ms |
| reel 1 at rest | 18.2667 | **+750 ms** |
| reel 5 at rest | 18.9833 | **+1467 ms** |
| board fully settled (last creep frame) | 19.0833 | +1567 ms |
| UI fade-in starts | 19.4500 | +1933 ms |
| UI fully restored, idle | 19.6333 | **+2117 ms** |

UI restore is a **183 ms cross-fade** starting **483 ms** after the last reel settles
(measured on spin 2 as 9.5500 → 9.7333, and on spin 4 as 19.4500 → 19.6333)
[EXT: part1 @ 00:09.550–00:09.733], [EXT: part1 @ 00:19.450–00:19.633].

Cycle length with extras:

| spin | contents | press → idle |
|---|---|---|
| spin 4 | clean | **2117 ms** |
| spin 2 | one 2X dagger symbol | **2783 ms** (+666 ms for the transformation) |
| spin 3 | `+10` collect, anticipation, 3-way win, tumble | **6747 ms** |

Feature spins auto-advance: backswing start 64.7317 → next backswing start 66.9150 =
**2183 ms spin-to-spin**, i.e. **650 ms** of dead time after the last reel settles
[EXT: part1 @ 01:04.732–01:06.915].

**Turbo: not measurable in this recording.** The `⚡` disc is present at all times but was never
engaged — all four base spins measure press → reel-1-rest = 733–750 ms.

### 7. Anticipation

**Trigger:** a `+10` bloody-eyeball collect symbol lands on reel 3 [EXT: part1 @ 00:11.383].

Reel stop schedule for that spin [EXT: part1 @ 00:10.950–00:12.233]:

| reel | stop | gap | normal gap | added hold | ratio |
|---|---|---|---|---|---|
| 1 | 10.9500 | — | — | — | — |
| 2 | 11.1833 | 233 ms | 217 ms | +17 ms | 1.08× |
| 3 | 11.3667 | 183 ms | 200 ms | −17 ms | 0.92× |
| **4** | **11.8667** | **500 ms** | 150 ms | **+350 ms** | **3.33×** |
| **5** | **12.2333** | **367 ms** | 150 ms | **+217 ms** | **2.44×** |

Cumulative slip vs. the normal schedule: reel 4 lands **333 ms** late, reel 5 **550 ms** late.

| question | answer |
|---|---|
| how many reels can chain | 2 observed (reels 4 and 5) — only one anticipation event exists in the corpus, so a longer chain is **not measurable** |
| does the effect escalate reel over reel | **No.** The added hold *drops*, +350 ms then +217 ms |
| how much slower is the anticipated reel | 3.33× the normal inter-reel gap on the first anticipated reel, 2.44× on the second |

**Anticipation visuals: there are none.** Cropping reel 4 during the anticipated spin and
comparing it to reel 4 during a normal spin at the same phase shows no dimming, no border glow,
no marquee lighting, no colour shift and no frame highlight
[EXT: part1 @ 00:08.000 vs 00:11.600]. Frame/marquee pulse period and colour are therefore
**not applicable — this game has no anticipation frame lighting.**

The only visual signal is the trigger symbol itself: the `+10` eyeball pile grows into a red
triangle-and-eye glyph over 11.4167 → 12.2833 (**860 ms**), reaching roughly 1.4 cell widths
[EXT: part1 @ 00:11.417–00:12.283].

### 8. Win reveal (spin 3: 0.75 = 0.75× bet, 3 ways)

[EXT: part1 @ 00:12.283–00:16.980]

| milestone | absolute | Δ from board settled |
|---|---|---|
| all reels at rest | 12.2833 | 0 |
| meter fill animation `0/20` → `10/20` (counts through 3, 5, 7, 9) | 12.2833 → 12.6500 | 0 → +367 ms |
| on-grid win label `0.75 / 3 Gewinnwege` pops (full size, no scale-in, no roll-up) | 13.1167 | +833 ms |
| bottom bar `GESAMTGEWINN` + `GUTHABEN` update | 13.4167 → 13.6167 | +1133 → +1333 ms |
| winning cells ignite | 13.7000 → 13.7833 | +1417 ms |
| winning cells convert to a red triskelion glyph | 13.8667 | +1583 ms |
| glyphs bleed | 13.95 → 14.63 | |
| burst, cells destroyed | 14.6667 → 15.2000 | +2383 → +2917 ms |
| refill (tumble) drops new symbols | 15.28 → 16.45 | +3000 → +4167 ms |
| UI restored | 16.8667 → 16.980 | **+4697 ms** |

| question | answer |
|---|---|
| all-at-once or sequential? | **All at once.** Every winning cell ignites on the same frame (13.7000). |
| per-connection duration | not applicable — connections are not shown individually |
| gap between connections | not applicable |

A **0.75× bet win consumes 4.70 s of presentation**, of which 3.86 s is the ignite → glyph →
bleed → burst → tumble sequence.

### 9. Counter roll-up — curve shape

Sampled every 6 frames (~100 ms) on the Candle Spins accumulator, `part0`
[EXT: part0 @ 00:09.947–00:15.280]:

```
0.04  0.42  0.76  1.10  1.49  1.83  2.17  2.50  2.90  3.24  3.57  3.91  4.30
4.64  4.98  5.37  5.71  6.05  6.38  6.78  7.11  7.45  7.84  8.18  8.52  8.85
9.19  9.59  9.92 10.26 10.66 10.99 11.33 11.72 12.06 12.40 12.79 13.13 13.46
13.80 14.20 14.53 14.87 15.26 15.60 15.93 16.27 16.67 17.00 17.34 17.68 → 18.00
```

Successive deltas are 0.33–0.34 for every 6-frame sample and 0.39–0.40 for samples that span a
dropped frame (7 real frames). That is a **constant per-frame increment of 0.0562**, i.e.
**3.37 units/s**. Total 18.00 over **5.34 s**.

Second instance, `part1` [EXT: part1 @ 02:12.678–02:16.095], sampled every 15 frames:

```
0.36  1.53  2.78  4.03  5.20  6.60  7.77  9.02 10.27 11.44 12.69 13.94 15.11 16.36
```

Constant **4.68 units/s**, again perfectly linear.

| question | answer |
|---|---|
| **curve shape** | **strictly LINEAR** — constant increment per *frame*, not per second. No ease-in, no ease-out, no accelerate-then-decelerate, no "snap to final". |
| termination | the counter simply stops when it reaches the target |
| rate | **not fixed**: 3.37 units/s and 4.68 units/s measured in the two instances, so the rate is amount-dependent |
| duration | 5.34 s for the 18.00 case; the `part1` case is still running when the file ends |

The on-grid per-win label (`0.75`, `2.34`, `9.60`) does **not** roll up — it appears at its
final value in one frame [EXT: part1 @ 00:13.117], [EXT: part1 @ 01:16.300].

### 10. Win tier banners

**There are none.** The largest win in the corpus is **215.50 on a 1.00 bet = 215× bet**, and it
receives no tier label, no `BIG WIN` / `MEGA WIN` text, no escalating banner and no roll-up
[EXT: part0 @ 00:26.398–00:30.200].

The only full-screen win panel is the **feature summary**:
`SIE HABEN GEWONNEN / 215.50 / GESPIELTE SPINS / 11 / FORTFAHREN`, drawn on a red pentagram
with orbiting orange flame dots.

| quantity | value | source |
|---|---|---|
| board starts dimming | 26.3317 | [EXT: part0 @ 00:26.332] |
| panel first legible | 26.4650 | [EXT: part0 @ 00:26.465] |
| panel at full opacity | 26.8983 | [EXT: part0 @ 00:26.898] |
| **entrance** | **≈500 ms cross-fade**, no scale, no punch, no slide | |
| number behaviour | already `215.50` on the first legible frame — **no roll-up** | |
| hold | until `FORTFAHREN` is clicked (≈3.3 s here — player-gated) | |
| does a roll-up upgrade the banner mid-count | **not applicable** — no tiers and no roll-up | |

### 11. Multiplier / Sticky Wild event (2X)

Reel 5, spin 2 [EXT: part1 @ 00:08.417–00:09.150]:

| milestone | absolute | Δ from landing |
|---|---|---|
| symbol lands (twin vertical `WILD` daggers on an orange pentagram) | 8.4167 | 0 |
| **`2X` badge pops in** (lower-left of the cell, instant — no scale-in resolvable at 16.7 ms) | 8.4833 | **+67 ms** |
| daggers begin rotating | 8.5833 | +167 ms |
| white/orange slash flash across the cell | 8.7500 → 8.7833 | +333 → +367 ms |
| red triskelion glyph appears at ≈0.35 cell width | 8.8333 | +417 ms |
| **glyph at maximum ≈1.25 cell widths** | 8.9333 | +517 ms |
| glyph collapses into a blood burst | 8.9667 → 9.0000 | +550 → +583 ms |
| ram-skull Sticky Wild formed | 9.0333 | +617 ms |
| fully static | 9.1500 | **+733 ms** |

| quantity | value |
|---|---|
| **appearance punch** | glyph scales **0.35 → 1.25 cell widths ≈ 3.5×** over **100 ms**, holds one frame, then collapses |
| colour | `2X` badge orange on black; transformation glyph pure red (`#ff1a1a`-ish); blood spatter deep red |
| colour by value | **not measurable** — only 2X occurs anywhere in the corpus |
| collect / apply travel | **there is none.** The multiplier stays baked into its cell as a sticky badge. No fly-to-counter, no travel arc, no impact frame. In the feature up to five 2X badges sit stuck across the top row simultaneously [EXT: part1 @ 01:00.500] |

### 12. Feature trigger / bonus-buy transition

There is no scatter trigger in the recording — both features were bought. Sequence for the
Lucky Draw 240× buy [EXT: part1 @ 00:25.482–00:31.300]:

| milestone | absolute | Δ from confirm |
|---|---|---|
| buy confirmed (menu closes, button spike) | 25.4817 | 0 |
| **board held live, unchanged** | 25.48 → 26.30 | **820 ms freeze, no flash** |
| board fades to black | 26.30 → 26.55 | 250 ms |
| fire rises from the bottom of the reel window | 26.68 → 27.25 | |
| red rope/ribbon shape rises | 27.38 → 28.50 | |
| orange orb | 28.66 → 28.95 | |
| 5 red triskelion glyphs appear left → right and pulse | 29.08 → 30.35 | |
| black | 30.35 → 30.80 | |
| feature background + reels spinning up | 30.90 → 31.60 | **≈5.5 s total** |

There is **no white flash** anywhere in the transition — it is a fade-to-black plus a fire/glyph
set piece. Freeze/hold after the buy confirm = **820 ms**.

### 13. Feature intro card

`REIGN OF TERROR / Spins / 10 / FORTFAHREN`, with a `10 BONUS SPINS` badge above the reel
window [EXT: part1 @ 01:38.963–01:44.200]:

| milestone | absolute | duration |
|---|---|---|
| preceded by a 5-glyph reveal | 96.61 → 98.70 | 2.09 s |
| card first faint pixels | 98.9633 | |
| card at final opacity, `FORTFAHREN` present | 99.2800 | **entrance ≈330 ms cross-fade** |
| card held, pixel-identical (verified by `signalstats` returning a constant 51.6 YAVG) | 99.2133 → 102.5967 | **3320 ms — user-gated** |
| exit fade | 102.5967 → 103.10 | **≈500 ms** |
| black gap | 103.10 → 104.10 | 1000 ms |
| first feature reel motion | 104.20 | |

The card has no scale, no slide and no bounce — pure alpha cross-fade in both directions.
**The 3320 ms hold is this player's reaction time, not a designed hold**: the card waits on the
`FORTFAHREN` button. A designed auto-dismiss duration is **not measurable in this recording.**

---

## Audio

Bed level, 100 ms RMS, quoted in dB relative to RMS 0.01 FS:

| state | level | RMS | source |
|---|---|---|---|
| base game idle and spinning | **−13 to −20 dB** | 0.0010–0.0022 | [EXT: part1 @ 00:16.0–00:23.0] |
| bonus-buy menu open | −10 to −19 dB | 0.0011–0.0032 | [EXT: part1 @ 01:28.5–01:33.5] |
| feature spins | **0 to +6 dB** | 0.010–0.020 | [EXT: part1 @ 00:35.0–01:28.0] |

**The base game has no music loop — only room tone. The feature bed is ~15 dB louder.**
The volume jump *is* the reward signal.

### Audio / visual offset per event

Reel-stop transients, isolated with a 900–5000 Hz band-pass, 5 ms RMS hops:

| event | audio peak | visual landing | offset |
|---|---|---|---|
| spin 2 reel 1 | 7.6850 | 7.7000 | **−15 ms** |
| spin 2 reel 2 | 7.9000 | 7.9167 | **−17 ms** |
| spin 2 reel 3 | 8.0950 | 8.1167 | **−22 ms** |
| spin 2 reel 5 | 8.4150 | 8.4167 | **−2 ms** |
| spin 4 reel 1 | 18.2500 | 18.2667 | **−17 ms** |
| spin 4 reel 3 | 18.6650 | 18.6833 | **−18 ms** |
| spin 4 reel 4 | 18.8150 | 18.8333 | **−18 ms** |

[EXT: part1 @ 00:07.685–00:08.415], [EXT: part1 @ 00:18.250–00:18.815]

**The stop SFX leads the visual landing by 15–22 ms — about one frame.** Mean −18 ms.

Reel 5's hit is **2–3× the amplitude** of reels 1–4 (band RMS 0.077 vs 0.023–0.035) and its
broadband content reaches 6 kHz where reels 1–4 stop around 2.5–3 kHz
[EXT: part1 @ 00:08.415].

Spin-start whoosh: 7.0100 (press 6.9500 → **+60 ms**) and 17.5750 (press 17.5167 → **+58 ms**)
[EXT: part1 @ 00:07.010], [EXT: part1 @ 00:17.575].
It fires at the *peak of the backswing*, not at the press.

### Reel-stop pitch ladder

**None measurable.** Dominant frequency, 70 ms Hann window, 2 Hz DFT resolution:

| reel | spin 2 peak Hz | spin 2 centroid | spin 4 peak Hz | spin 4 centroid |
|---|---|---|---|---|
| 1 | 312 | 439 Hz | 358 | 413 Hz |
| 2 | 472 | 454 Hz | 354 | 437 Hz |
| 3 | 190 | 457 Hz | 318 | 441 Hz |
| 4 | 356 | 446 Hz | 352 | 449 Hz |
| 5 | 186 | 473 Hz | 190 | 464 Hz |
| control (no event) | 328 / 396 | 470 / 414 Hz | | |

[EXT: part1 @ 00:07.685–00:08.415], [EXT: part1 @ 00:18.250–00:18.965]

The peaks are non-monotonic across reels and the spectral centroids sit inside the same range
as non-event control windows. **There is no rising pitch ladder.** *Caveat:* the stop transients
sit only ~10 dB above a very quiet bed, so a ladder finer than roughly ±30 Hz would not be
resolvable from this capture.

### Anticipation audio

[EXT: part1 @ 00:11.370–00:12.233]

A **broadband noise / hiss layer** (energy spread from ~500 Hz to 8 kHz) switches on at
**11.37** — within one frame of the `+10` symbol landing at 11.383 — and persists until reel 5
stops at 12.233. Duration **≈860 ms**.

| property | value |
|---|---|
| type | broadband noise bed / hiss texture |
| **not** | not a riser, not a siren, not a drum, not a pitched sweep |
| level trajectory | flat: RMS stays inside 0.003–0.007 (±3.5 dB) for the whole anticipation — **no crescendo** |
| resolution | it simply stops when the last reel lands; no resolving stinger |

### Music ducking under wins

**Not present.** During the feature win presentation at 76.4 → 78.2 the total level *rises*
from ~+1 dB to +4…+7 dB rel 0.01 [EXT: part1 @ 01:16.400–01:18.200]. Win SFX are layered
additively on top of an undipped bed. No ducking is measurable anywhere in either file.

### Silence beat before a big reveal

**Yes — before the feature intro card** [EXT: part1 @ 01:37.840–01:38.720], 20 ms hops:

| phase | window | level |
|---|---|---|
| bed before | 97.40 → 97.80 | +1.5 dB (RMS ≈ 0.012) |
| fade down | 97.84 → 98.24 | 400 ms ramp |
| **near-silence floor** | **98.24 → 98.70** | **−13 to −18 dB (RMS 0.0012–0.0025)** |
| sting hits | 98.72 | +3 dB, instant |

| quantity | value |
|---|---|
| **silence length** | **460 ms** at the floor, **560 ms** below −8 dB |
| drop depth | **14.5 dB** |
| sting lead over the card's first visible pixels (98.963) | **230 ms** |

There is **no** equivalent silence beat before the feature-summary panel in `part0` — levels
26.0 → 26.6 sit at a flat −3 to −6 dB [EXT: part0 @ 00:26.000–00:26.600].

---

## What this game does that a naive implementation would not

1. **The spin starts backwards.** A 0.40-cell, 200 ms eased backswing with a 33–50 ms hold at the
   apex before the reels launch downward. The reels do not reach full speed until press + 433 ms.
   Nothing about that is implied by "start the reel spinning".

2. **Reels stop from full speed in one frame.** From ≥ 72 px/frame to 0 across a single 16.7 ms
   interval, with no deceleration ramp of any kind. The entire "settle" is a 9 px snap-back over
   the next 1–2 frames. Most engines ease out over 150–250 ms and read as mushy next to this.

3. **The stagger is front-loaded, not uniform: 217 / 200 / 150 / 150 ms.** The board deliberately
   "finishes fast" — the last two reels land 30 % closer together than the first two. A constant
   180 ms stagger would have the same total but a completely different feel.

4. **The same stagger is used in the base game (5×4) and the feature (5×5)** even though the cell
   height changes from 170.5 px to 136.4 px. The schedule is time-based, not distance-based.

5. **Anticipation is timing-only.** No frame lighting, no marquee, no border glow, no colour
   shift, no pulse — the anticipated reels are pixel-indistinguishable from a normal spin. The
   whole effect is 350 ms of extra hold plus a hiss layer. Building the usual glowing-frame
   treatment would be *wrong* for this game.

6. **The anticipation does not escalate.** Reel 4 gets +350 ms, reel 5 only +217 ms. The naive
   assumption (each chained reel is held longer than the last) is backwards here.

7. **Roll-ups are dead linear with a constant per-frame increment.** No ease-out, no
   accelerate-then-decelerate, no snap-to-final. And the *rate* changes with the amount
   (3.37/s and 4.68/s measured), so it is not a fixed-duration tween either.

8. **There are no win-tier banners.** A 215× win gets a 500 ms cross-faded summary panel with no
   tier label and no roll-up. Meanwhile a 0.75× win gets 4.7 s of ignite → glyph → bleed → burst
   → tumble. The presentation budget is inverted relative to almost every other studio.

9. **The base game has no music.** Just room tone at −13 to −20 dB. The feature bed is 15 dB
   louder. The loudness jump is the reward — not a fanfare, not a key change.

10. **Reel-stop SFX consistently lead the visual by ~18 ms (one frame),** which is what makes the
    hard one-frame stop read as an impact rather than a glitch.

11. **A ~665 ms dead-time tax per special symbol.** The UI does not return until the symbol's
    transformation animation finishes — spin 2's single 2X dagger stretched the cycle from
    2117 ms to 2783 ms.

12. **The UI disappears entirely during a spin** — spin button, autoplay, bonus-buy star and menu
    all vanish, leaving only sound and turbo — then cross-fades back over 183 ms, 483 ms after
    the last reel settles. The board is visibly "locked" while it resolves.

13. **A 560 ms engineered silence, 14.5 dB down, before the feature intro card,** with the sting
    landing 230 ms before the card's first visible pixel.

14. **The reel-stop landing flash is a red chroma tint with a 0 ms attack and a 167 ms linear
    decay** — no scale, no squash, no stretch. Symbol geometry never deforms anywhere in this game.

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "game": "Blood & Shadow 2",
  "studio": "Nolimit City",
  "attribution_evidence": ["xSPLIT (R) badge", "xBET (TM) badge", "VOLATILITY EXTREME badge", "Nolimit Bonus buy header", "Nolimit Booster buy header"],
  "capture": {
    "resolution": [2114, 1178],
    "timebase": "1/600",
    "part1_avg_fps": 56.10,
    "part0_avg_fps": 56.73,
    "underlying_grid_hz": 60,
    "resolution_limit_ms": 16.7,
    "worst_case_gap_ms": 50
  },
  "grid": {
    "base": { "reels": 5, "rows": 4, "cell_px": [237, 170.5] },
    "feature": { "reels": 5, "rows": 5, "cell_px": [237, 136.4] },
    "rect_px": { "x": 465, "y": 137, "w": 1185, "h": 682 },
    "pay_model": "ways",
    "tumble_on_win": true
  },
  "spin": {
    "press_to_first_motion_ms": 33,
    "reel_start_stagger_ms": 12.5,
    "reel_start_total_spread_ms": 50,
    "backswing_enabled": true,
    "backswing_amplitude_cells": 0.401,
    "backswing_amplitude_px": 68.4,
    "backswing_duration_ms": 200,
    "backswing_easing": "ease_out",
    "backswing_apex_hold_ms": 42,
    "launch_return_to_origin_ms": 133,
    "press_to_full_speed_ms": 433,
    "motion_blur": true,
    "motion_blur_type": "rendered_vertical_smear"
  },
  "reel_stop": {
    "stagger_ms": [216.7, 200.0, 150.0, 150.0],
    "stagger_uniform": false,
    "deceleration_ramp_ms": 0,
    "stop_is_single_frame": true,
    "overshoot_px": 9,
    "overshoot_cells": 0.053,
    "overshoot_creep_px": 8,
    "settle_ms_min": 33,
    "settle_ms_max": 100,
    "oscillates": false,
    "landing_flash": {
      "attack_ms": 0,
      "decay_ms": 167,
      "colour": "red",
      "delta_v_chroma": 7.9,
      "delta_y_luma": 5.2
    },
    "symbol_squash_stretch": false
  },
  "spin_cycle_ms": {
    "press_to_reel1_rest": 750,
    "press_to_reel5_rest": 1467,
    "press_to_board_settled": 1567,
    "settled_to_ui_fade_start": 483,
    "ui_fade_in_ms": 183,
    "press_to_idle_clean": 2117,
    "press_to_idle_with_one_special_symbol": 2783,
    "press_to_idle_with_win_and_tumble": 6747,
    "feature_spin_to_spin": 2183,
    "feature_settled_to_next_spin": 650,
    "turbo": "not_measurable_never_engaged"
  },
  "anticipation": {
    "trigger": "collect_symbol_lands (+10 eye)",
    "reels_that_can_chain_observed": 2,
    "added_hold_ms": [350, 217],
    "ratio_vs_normal_gap": [3.33, 2.44],
    "escalates_reel_over_reel": false,
    "cumulative_slip_ms": [333, 550],
    "frame_lighting": false,
    "marquee": false,
    "pulse_period_ms": null,
    "colour": null,
    "trigger_symbol_grow_ms": 860,
    "audio": {
      "type": "broadband_noise_bed",
      "band_hz": [500, 8000],
      "onset_offset_from_trigger_ms": -13,
      "duration_ms": 860,
      "level_change_db": 0,
      "resolution": "stops_when_last_reel_lands"
    }
  },
  "win_reveal": {
    "mode": "all_at_once",
    "per_connection_ms": null,
    "gap_between_connections_ms": null,
    "settled_to_meter_fill_ms": 0,
    "meter_fill_ms": 367,
    "settled_to_win_label_ms": 833,
    "win_label_scale_in_ms": 0,
    "settled_to_balance_update_ms": 1133,
    "balance_update_ms": 200,
    "ignite_ms": 1417,
    "glyph_convert_ms": 1583,
    "burst_ms": 2383,
    "tumble_refill_start_ms": 3000,
    "tumble_refill_end_ms": 4167,
    "total_presentation_ms": 4697
  },
  "rollup": {
    "curve": "linear",
    "per_frame_constant": true,
    "ease_in": false,
    "ease_out": false,
    "snap_to_final": false,
    "rate_units_per_sec_observed": [3.37, 4.68],
    "rate_is_fixed": false,
    "example_total": 18.00,
    "example_duration_ms": 5340,
    "on_grid_win_label_rolls_up": false
  },
  "win_tier_banners": {
    "exists": false,
    "max_win_observed_x_bet": 215.5,
    "tier_shown_at_215x": "none",
    "feature_summary_panel": {
      "entrance_ms": 500,
      "entrance_type": "crossfade",
      "scale_punch": false,
      "number_rolls_up": false,
      "hold": "user_gated",
      "exit": "user_gated"
    }
  },
  "multiplier": {
    "values_observed": [2],
    "badge_appear_after_land_ms": 67,
    "badge_scale_in_ms": 0,
    "badge_colour": "orange_on_black",
    "transform_rotate_start_ms": 167,
    "transform_flash_ms": 333,
    "glyph_grow_start_ms": 417,
    "glyph_grow_duration_ms": 100,
    "glyph_scale_factor": 3.5,
    "glyph_max_cell_widths": 1.25,
    "glyph_colour": "red",
    "sticky_wild_formed_ms": 617,
    "total_transform_ms": 733,
    "collect_travel_ms": null,
    "collect_travel_exists": false,
    "sticky": true,
    "colour_by_value": "not_measurable_only_2x_observed"
  },
  "feature_entry": {
    "trigger_type_observed": "bonus_buy_only",
    "confirm_to_board_freeze_ms": 0,
    "board_freeze_hold_ms": 820,
    "white_flash": false,
    "fade_to_black_ms": 250,
    "set_piece_ms": 3800,
    "confirm_to_first_feature_reel_motion_ms": 5500,
    "intro_card": {
      "preroll_glyph_reveal_ms": 2090,
      "entrance_ms": 330,
      "entrance_type": "crossfade",
      "hold_ms_observed": 3320,
      "hold_is_user_gated": true,
      "exit_ms": 500,
      "black_gap_after_exit_ms": 1000,
      "exit_to_first_reel_motion_ms": 1100
    }
  },
  "audio": {
    "base_game_music": false,
    "base_bed_rms": 0.0016,
    "feature_bed_rms": 0.014,
    "feature_bed_gain_db": 15,
    "reel_stop_av_offset_ms": -18,
    "reel_stop_av_offset_range_ms": [-22, -2],
    "last_reel_stop_amplitude_ratio": 2.5,
    "pitch_ladder": false,
    "stop_centroid_hz_range": [413, 473],
    "spin_start_whoosh_after_press_ms": 59,
    "music_ducks_under_wins": false,
    "win_level_change_db": 4,
    "silence_beat": {
      "exists": true,
      "before_event": "feature_intro_card",
      "fade_down_ms": 400,
      "floor_ms": 460,
      "below_minus_8db_ms": 560,
      "depth_db": 14.5,
      "sting_leads_visual_ms": 230
    }
  },
  "ui": {
    "hides_during_spin": ["spin_button", "autoplay", "bonus_buy_star", "menu"],
    "persists_during_spin": ["sound", "turbo"],
    "restore_delay_after_settle_ms": 483,
    "restore_fade_ms": 183,
    "meter_base": "n / 20",
    "meter_feature": "n / 80",
    "collection_row_slots": 5,
    "bet_format": "EINSATZ <icon> 1.00",
    "balance_format": "GUTHABEN <icon> 10 000,00",
    "win_format": "GESAMTGEWINN <icon> 26.85",
    "bonus_cost_format": "GESAMTKOSTEN <icon> 500",
    "locale": "de-DE"
  },
  "bonus_buy": {
    "menu_headers": ["Nolimit Bonus", "Nolimit Booster"],
    "options_x_bet": {
      "6_halifax_gibbet_spins": 100,
      "10_reign_of_terror_spins": 500,
      "lucky_draw_40_40_20": 240,
      "xbet_booster": 2.5,
      "xsplit_wild_booster_100pct": 66
    }
  },
  "not_shown_on_screen": ["rtp_percentage", "max_win_multiplier", "paytable"]
}
```

---

## NOT MEASURABLE

- **RTP and max win.** The player never opens the info/paytable screen in either file. The only
  statement on screen is the splash badge `VOLATILITY EXTREME`. No number to report.
- **Turbo spin timing.** The `⚡` turbo disc is present in every frame but was never pressed. All
  four base spins measure press → reel-1-rest = 733–750 ms, i.e. normal speed only.
- **Anticipation chain longer than 2 reels.** Exactly one anticipation event occurs in 180 s of
  footage (spin 3, `part1`). Whether reels 3, 4 and 5 can all be anticipated, and what the
  schedule would be, cannot be determined.
- **Multiplier colour by value.** Only `2X` occurs anywhere in the corpus. Higher values, and
  therefore any colour ramp, are unobserved.
- **Multiplier collect/apply travel and impact.** No travel animation exists in this game — the
  multiplier is a sticky per-cell badge. This is a "does not exist" rather than a "not captured",
  but it is worth flagging that the corpus contains no round where multipliers are gathered.
- **Scatter-triggered feature entry.** Both features in the recording were bought. The natural
  trigger (freeze after the last scatter settles, flash, transition) is never seen — only the
  bought-entry transition, which is measured above.
- **Designed intro-card hold.** The card is dismissed by a `FORTFAHREN` button; the 3320 ms hold
  is the player's reaction time. Any auto-dismiss timeout is unobserved.
- **Feature-summary panel exit.** Also user-gated by `FORTFAHREN`; only the entrance is measurable.
- **Win-tier thresholds.** No tier banners exist at all up to 215× bet, so no x-bet threshold can
  be quoted. Whether a threshold exists above 215× is unknown.
- **Reel-stop pitch ladder finer than ±30 Hz.** The stop SFX sits only ~10 dB above a very quiet
  bed; the measurement establishes that there is no *large* ladder, but a subtle one would be
  masked.
- **Cents digits of the balance.** The `GUTHABEN` field is clipped by the right edge of the
  screen capture in most frames.
- **Per-symbol landing animation for ordinary symbols.** Ordinary symbols do not animate on
  landing at all — only the red chroma flash. Nothing to measure beyond that.
