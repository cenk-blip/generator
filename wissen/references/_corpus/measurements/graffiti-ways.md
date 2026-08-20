# Graffiti Ways — Colorful Play — frame measurements

Measured 2026-08-07 from a single screen recording. Every number carries `[EXT: file @ MM:SS.mmm]`.
Where a value could not be established it says so; nothing here is inferred from outside the video.

**Studio: COLORFUL PLAY** — identified from the logo rendered on the splash/loading screen at the top
of frame, set in a white rounded plate: "COLORFUL" in purple, "PLAY" beneath in white
`[EXT: graffiti ways.mov @ 00:00.300]`. No other studio mark appears; the top-right window chrome shows
a lone white "C" glyph on black `[EXT: graffiti ways.mov @ 00:04.000]`, consistent with the same brand.
The window title bar reads `00:45 | Graffiti Ways`. The UI locale is German (GUTHABEN, EINSATZ, GEWINN,
GESAMTGEWINN, FREISPIELE, AKTIVIEREN, KAUFEN, ZUM FORTFAHREN DRÜCKEN) while money is formatted US-style
(`$1,000.00`) — see "Bet and balance display" below.

---

## Source files

| | |
|---|---|
| Path | `C:\Users\noski\Desktop\SLOT REF CORPUS\ways\graffiti ways.mov` |
| Container | QuickTime / MOV, `com.apple.quicktime.author = ReplayKitRecording` (macOS screen capture) |
| Video | h264 Main, 2114 × 1178, yuv420p, bt709 |
| Declared `r_frame_rate` | **60/1 — this is a lie** |
| Real `avg_frame_rate` | `169800/2969` = **57.19 fps** |
| Video `time_base` | 1/600 |
| Duration | 158.330 s (9056 frames declared) |
| Audio | AAC LC, 48 000 Hz, stereo, `start_time` 0.260125 s, 158.123 s |

### Frame-interval distribution (measured from PTS, first 7716 frames, t = 0 → 134.83 s)

| Interval | Count |
|---|---|
| 16.67 ms | 7353 |
| 33.33 ms | 352 |
| 50.00 ms | 5 |
| 66.67 ms | 2 |
| 15.00 ms | 2 |
| 133.33 ms | 1 |

Mean interval **17.479 ms**. So the capture is a near-60 fps source with ~4.6 % dropped frames, not a
uniform 57 fps stream.

**Resolution limit for this file: ±17 ms in normal regions, ±33 ms wherever a frame was dropped.**
Nothing below is quoted tighter than 17 ms. Values sampled at a reduced rate (contact sheets at 4/8/10 fps)
are explicitly marked with their own ±.

All measurement passes used `-copyts` so reported times are container-absolute and audio and video
timestamps are directly comparable.

---

## Observable game spec

Everything in this section is read off the screen; none of it is researched.

| Item | Observed value | Source |
|---|---|---|
| Grid | **4 reels × 4 rows** (16 cells) | `[EXT: @ 00:04.000]` |
| Cell geometry | 202 × 200 px; grid origin x = 658, y = 155 at 2114 × 1178 | `[EXT: @ 00:04.000]` |
| Side panels | Dimmed decorative strips at x ≈ 510–650 and x ≈ 1466–1510; never playable in any frame | `[EXT: @ 00:04.000]` |
| Pay model | **Ways**, with a per-cell ways-count badge | `[EXT: @ 02:10.200]` |
| Ways badge | White `xN` at each cell's lower-right. Observed x2, x3, x4, x5, x6, x7, x8, x10 | `[EXT: @ 01:03.625, 02:10.200, 02:22.300]` |
| Ways readout | Win popups print the ways count: "6 WAYS", "8 WAYS", "160 WAYS" | `[EXT: @ 01:06.750, 02:10.000]` |
| Wild | `W` in gold; also carries a ways badge (x4 observed) | `[EXT: @ 02:22.300]` |
| Scatter | BONUS (police officer). Lands on the **bottom row only** and sticks across cascades | `[EXT: @ 01:04.500 → 01:10.632]` |
| Trigger | 5 BONUS = free spins | `[EXT: @ 01:10.500]` |
| Free spins awarded | BONUS → **5 FREE SPINS**; SUPER BONUS → **6 FREE SPINS** | `[EXT: @ 01:13.250, 01:58.000]` |
| Core mechanic | **Tumble / cascade** — winning symbols burst to sparkles, survivors stay, new symbols drop | `[EXT: @ 01:08.125–01:09.500]` |
| Ways escalation | Badge values climb across a cascade chain (x2 at chain start → x4/x7/x10 by chain end) | `[EXT: @ 01:08.625 vs 01:03.625]` |
| Max win | **25,000x** ("WIN BIG WITH A 25,000x MAX WIN") | `[EXT: @ 00:00.300]` |
| RTP | **Not shown anywhere in the recording** — the info/paytable overlay is never opened | — |
| Base bet | EINSATZ **$1.00** | `[EXT: @ 00:04.000]` |
| Balance | GUTHABEN **$1,000.00** at start, $217.20 mid-session | `[EXT: @ 00:04.000, 02:10.200]` |
| Number formatting | Control bar uses `$1,000.00` (US). Win counters use German decimals: `17,00`, `28,00`, `115,30` | `[EXT: @ 00:04.000 vs 02:31.563]` |

### Splash cards (three, shown before first spin) `[EXT: @ 00:00.300]`

1. `W` with 9x / 6x / 3x — "CONNECT TO INCREASE WAYS"
2. Five BONUS officers — "5 SCATTER FOR **HIDDEN BONUS**"
3. "MAX WIN" — "WIN BIG WITH A **25,000x** MAX WIN"

### Control bar layout

Base game, left → right `[EXT: @ 00:04.000]`:

`[i]` `[speaker]` │ `[BONUS badge button]` │ **GUTHABEN** $1,000.00 │ … │ **EINSATZ** $1.00 │ `[+]` over `[−]` │ **⟳ big round spin** │ `[⚡ turbo]` `[⟳ autoplay]` │ `[headset]`

Free spins replaces the spin button and bet stepper with a read-only row `[EXT: @ 02:10.200]`:

`[i]` `[speaker]` │ **GUTHABEN** │ **EINSATZ** │ **GESAMTGEWINN** │ **FREISPIELE** *n* │ `[⚡]` `[⟳]`

### FEATURES menu (bonus buy / bet modifiers), all at $1.00 base bet `[EXT: @ 00:36.500]`

| Tile | Volatility bolts | Price | Action |
|---|---|---|---|
| EXTRA CHANCE | 4 / 5 | $3.00 | AKTIVIEREN (3× bet) |
| GRAFFITI SPIN | 5 / 5 | $100.00 | AKTIVIEREN |
| MAX MODE | 5 / 5 | $1,000.00 | AKTIVIEREN |
| BONUS | 5 / 5 | $100.00 | KAUFEN |
| SUPER BONUS | 5 / 5 | $500.00 | KAUFEN |
| RANDOM BONUS ("HIDDEN") | 5 / 5 | $500.00 | KAUFEN |

Symbol set observed: BONUS officer (scatter), W (wild), diamond ring, boombox, spray can, sneaker,
police cap, graffiti-framed subway train, and letters J / Q / K / A.

---

## Event timeline

| Time | Event |
|---|---|
| 00:00.000–00:01.460 | Splash: COLORFUL PLAY logo + 3 feature cards. Audio silent 1200 ms |
| 00:02.017–00:02.683 | Initial board fill |
| 00:14.550 | Spin button icon flips to STOP (spin 1) |
| 00:15.100 | Spin click SFX, peak −44.1 dB |
| 00:15.433 | Balance debited |
| 00:15.450 | Board drop-out begins, all 4 columns same frame |
| 00:15.900 | Board empty |
| 00:15.950–00:16.020 | 90 ms near-silence, floor −70.6 dB |
| 00:16.050 | First symbol lands (col 1, row 4) |
| 00:16.967 | Board fully static |
| 00:17.067 | Spin button returns to idle icon |
| 00:17.983 / 00:31.483 | Spin button locks (spins 2, 3) |
| 00:32.667–00:34.017 | Spin 3 drop and settle |
| 00:36.500 / 00:46.000 / 01:02.000 | FEATURES menu opened |
| 01:03.848 | Bonus-trigger spin drop-out begins |
| 01:04.500–01:10.632 | Cascade chain; BONUS scatters accumulate 2 → 3 → 5 on bottom row |
| 01:06.750 / 01:07.250 | Win connections "0,20 / 6 WAYS", then "0,60 / 6 WAYS" |
| 01:08.100–01:08.500 | Cascade burst (white sparkle removal) |
| 01:10.010 | Anticipation stinger, −39.9 dB |
| 01:10.632 | Last scatter settles |
| 01:10.965 | Screen flash begins to build |
| 01:11.060 | Pre-transition audio hit (leads the visual) |
| 01:11.232–01:12.260 | **Train wipe transition**, 1030 ms |
| 01:12.282–01:12.882 | BONUS intro card entrance |
| 01:12.760–01:13.760 | 1000 ms near-silence inside the card hold |
| 01:13.965–01:14.348 | Card exit (user press) |
| 01:36.000–01:38.000 | TOTAL WIN 17,00 |
| 01:42.000 | SUPER BONUS buy confirm, $500.00 |
| 01:54.000–02:00.000 | SUPER BONUS trigger and intro, 6 FREE SPINS |
| 02:07.100–02:08.900 | **NICE WIN** banner → 43.20 |
| 02:13.280–02:15.247 | **NICE WIN** banner → 28.00 |
| 02:30.030–02:31.563 | **TOTAL WIN roll-up** 0 → 115,30 |
| 02:35.400–02:38.200 | Session end / FEATURES menu |

---

## Measurements

### 1. Spin trigger → first motion

There are three distinct moments, not one.

| Spin | Button locks to STOP | Balance debit | First board motion | lock → motion |
|---|---|---|---|---|
| 1 | 14.550 | 15.433 | 15.450 | **900 ms** |
| 2 | 17.983 | — | 18.750 | **767 ms** |
| 3 | 31.483 | — | 32.667 | **1184 ms** |

`[EXT: graffiti ways.mov @ 00:14.550, 00:15.433, 00:15.450, 00:17.983, 00:18.750, 00:31.483, 00:32.667]`

**The lock → motion gap is not a design parameter.** It varies by 417 ms across three spins, and the
whole screen is frozen through it — a full-frame difference metric sits at 0.01–0.02 (the noise floor)
for the entire 880 ms of spin 1 `[EXT: @ 00:14.6–00:15.4]`. This is a live real-money client waiting on
its RGS. Do not copy these numbers.

**The designed latency is the one after the response lands:**

> balance debit 15.433 → first pixel of board motion 15.450 = **17 ms (exactly 1 frame)**
> `[EXT: @ 00:15.433 → 00:15.450]`

### 2. Spin-up and drop-out — there are no reels

The board does not spin. It **empties downward as a body**, then refills from the top. Symbols fall as
individual objects under gravity.

- Drop-out starts on **all four columns in the same frame**, t = 15.450. Column difference metrics that
  frame: 0.75 / 0.67 / 0.71 / 0.86; the preceding frame is 0.14 / 0.00 / 0.01 / 0.11.
  **No per-reel start stagger.** `[EXT: @ 00:15.450]`
- Board fully empty (all four columns at the noise floor): t = 15.900 → **drop-out duration 450 ms**
  `[EXT: @ 00:15.900]`
- Empty → first symbol arriving: **150 ms** `[EXT: @ 00:15.900 → 00:16.050]`
- **Motion blur: none.** Symbol edges stay crisp through the entire fall; a per-frame sheet across
  15.400–15.933 shows no directional smear at any point `[EXT: @ 00:15.400–00:15.933]`

### 3. Refill order and stagger

**Within a column, symbols land bottom-up.** Column 1, pulse onset per row:

| Row | Onset | Δ from row below |
|---|---|---|
| R4 (bottom) | 16.075 | — |
| R3 | 16.125 | 50 ms |
| R2 | 16.175 | 50 ms |
| R1 (top) | 16.240 | 65 ms |

`[EXT: @ 00:16.050–00:16.250]` → **~50–65 ms per row, bottom-up.**

**Column-to-column** (bottom-row pulse onset per column):

| Column | Onset |
|---|---|
| C1 | 16.050 |
| C3 | 16.233 |
| C2 | 16.317 |
| C4 | 16.333 |

`[EXT: @ 00:16.050–00:16.334]` — C1 first and C4 last, but **the order is not strictly left-to-right**:
C3 completes 84 ms before C2. Board fully static at **16.967** `[EXT: @ 00:16.967]`.

### 4. Landing animation — a swell, not a squash

Measured as symbol bright-pixel area per frame, converted to scale = √(area / settled area).
The symbol arrives at scale **1.000**, then swells and returns. There is no arrival overshoot,
no squash/stretch (the pulse is uniform in x and y), and **no bounce below 1.0 on the way back** —
the return is monotonic to exactly 1.000.

| Cell | 1.000 at | Peak | Peak at | Back to 1.000 | Rise | Fall |
|---|---|---|---|---|---|---|
| C1 R1 | 16.217 | **1.165** | 16.400 | 16.650 | 183 ms | 250 ms |
| C1 R2 | 16.150 | **1.162** | 16.317 | 16.583 | 167 ms | 266 ms |
| C1 R3 | 16.100 | **1.167** | 16.283 | 16.533 | 183 ms | 250 ms |
| C1 R4 | 16.033 | **1.139** | 16.250 | 16.433 | 217 ms | 183 ms |
| C3 R4 | 16.233 | **1.159** | 16.383 | 16.650 | 150 ms | 267 ms |
| C4 R2 | 16.483 | **1.153** | 16.650 | 16.917 | 167 ms | 267 ms |
| C4 R4 | 16.333 | **1.148** | 16.517 | 16.733 | 184 ms | 216 ms |

`[EXT: graffiti ways.mov @ 00:16.033–00:16.917]`

**Amplitude +13.9 % to +16.7 %, mean +15.5 % (n = 7). Rise 150–217 ms, fall 183–267 ms, total 420–433 ms.**

Column 2 in this spin is all `K` letter glyphs; the thin strokes under-report in an area measure
(apparent peak only 1.052). Treat C2 as unmeasured, not as "no pulse".

### 5. Total base spin cycle

| Spin | Motion start | Static | Cycle |
|---|---|---|---|
| 1 | 15.450 | 16.967 | **1517 ms** (1534 ms from balance debit) |
| 3 | 32.667 | 34.017 | **1350 ms** |

`[EXT: @ 00:15.450–00:16.967, 00:32.667–00:34.017]` → **range 1350–1534 ms, n = 2.**

**Turbo: not measurable.** A lightning turbo button sits in the control bar but its state never changes
and no faster spin occurs anywhere in the recording.

### 6. Anticipation

**Trigger:** BONUS scatters landing in the bottom row. They persist across cascades and accumulate,
so tension builds over a chain rather than over a reel sweep.

This game has no reel-stop anticipation, because it has no reel stops. What it has instead:

- The bonus-triggering spin ran **63.848 → 71.232 = 7384 ms**, versus 1350–1534 ms for a
  non-cascading base spin → **4.8× to 5.5× longer** `[EXT: @ 01:03.848 → 01:11.232]`
- That length is the **cascade chain**, not a per-reel hold. Three board states inside one spin:
  initial fill (64.5–66.5) → win presentation + burst (66.75–68.5) → refill and final board
  (68.6–70.6) `[EXT: @ 01:04.500–01:10.632]`
- **No column receives a measurable extra hold.** Per-column activity windows through the trigger spin
  show no single column running long.
- **Escalation is carried by the ways badges**, which climb across the chain: x2 early in a chain,
  x4 / x7 / x10 by the end `[EXT: @ 01:08.625 vs 01:03.625]`

**Anticipation visuals: there is no frame or marquee lighting and no pulsing border.** I looked for one
and it is not there. The anticipation is carried by two things instead:

1. During win presentation the non-winning symbols are **dimmed** while winners and the bottom-row
   scatters stay at full brightness `[EXT: @ 01:06.625–01:07.500]`
2. A **full-screen brightening** before the transition: screen mean luma 72.4 → 77.7 over 250 ms,
   starting 70.965 `[EXT: @ 01:10.965–01:11.215]`

**Freeze after the last scatter settles:**

> last scatter settles 70.632 → transition starts 71.232 = **600 ms**,
> of which the first **333 ms is dead hold** before the flash begins at 70.965
> `[EXT: @ 01:10.632 → 01:11.232]`

### 7. Feature transition — train wipe

A full-screen graffiti subway train slides across the frame.

- **71.232 → 72.260 = 1030 ms** `[EXT: @ 01:11.232 → 01:12.260]`
- Screen mean luma spikes **79.3 → 91.8 in 66 ms** at the start `[EXT: @ 01:11.232–01:11.298]`
- Then oscillates 74–91 as carriages pass, period **330–500 ms**
- Loudest passage in the entire recording: mean RMS −41.2 dB, peak −35.8 dB

### 8. Feature intro card

| Phase | Timing |
|---|---|
| Entrance start | 72.282 |
| Overshoot peak | 72.682 → **400 ms** |
| Settled | 72.882 → **600 ms total** |
| Overshoot amplitude | card-region mean luma 109.0 at peak vs 98.3 steady = **+11 %** |
| Exit | 73.965 → 74.348 = **383 ms** |
| Board visible again | ~74.5 |

`[EXT: graffiti ways.mov @ 01:12.282–01:14.348]`

**The hold is not a fixed duration.** The card reads "ZUM FORTFAHREN DRÜCKEN" (press to continue).
The BONUS card was dismissed after **1083 ms** (72.882 → 73.965); the SUPER BONUS card at ~116–120 s was
held over **4 s** `[EXT: @ 01:13.965 vs 01:56.000–02:00.000]`. Hold is user-gated; any auto-timeout is
longer than 4 s and was never reached.

Card contents: "BONUS" title, three scatter symbols, "5 FREE SPINS". SUPER BONUS variant reads
"SUPER BONUS" / "6 FREE SPINS".

### 9. Win reveal (in-board)

**Sequential, one connection at a time**, with all non-participating symbols dimmed.

- Connection 1 "0,20 / 6 WAYS" visible 66.750 → ~67.100
- Connection 2 "0,60 / 6 WAYS" visible 67.250 → ~68.000
- Gap between connections ~150–500 ms; each connection displays ~350–750 ms
- Cascade burst (winners explode to white sparkles) 68.100 → 68.500 ≈ **400 ms**, then refill

`[EXT: @ 01:06.750–01:08.500]` — **sampled at 8 fps, so ±125 ms on these four numbers.**

### 10. Win tier banners

**Only one tier appears in this recording: "NICE WIN"** — a green diagonal ribbon that sweeps across a
dimmed board.

Two instances, both at $1.00 bet:

| Instance | Window | Counts to | x bet |
|---|---|---|---|
| A | 127.100 → 128.900 | 43.20 | **43.2×** |
| B | 133.280 → 135.247 | 28.00 | **28.0×** |

Fine timings, instance B `[EXT: graffiti ways.mov @ 02:13.280–02:15.247]`:

| Phase | Timing |
|---|---|
| Entrance start | 133.280 |
| First peak | 128.3 @ 133.397 |
| Dip, then overshoot peak | **157.8 @ 133.530** (250 ms in) |
| Settled to steady 128 | 133.713 → **433 ms to steady** |
| Overshoot amplitude | **+23 %** over steady band brightness |
| Counter run | 133.35 (0.77) → 134.30 (28.00) = **~950 ms** |
| Hold after counter lands | 134.300 → 134.997 = **697 ms** |
| Exit | 134.997 → 135.247 = **250 ms** |
| Total banner life | **1967 ms** |
| Shimmer during hold | band brightness oscillates 121–139, peaks at 134.047 / 134.530 / 134.880 → **350–483 ms period** |

Instance A: counter 127.100 (1.15) → 128.000 (43.20) = **~900 ms**; hold 128.000 → 128.700 = **700 ms**
`[EXT: @ 02:07.100–02:08.700]`.

> **The counter duration is fixed at ~900–950 ms regardless of amount** — 28× and 43× take the same time.
> The banner does not upgrade tier mid-count in either instance.

Higher tiers never occur. Notably a **115.30× total win produced no banner at all** — see §11.
The ladder above NICE WIN is **not measurable in this recording**.

### 11. Total-win roll-up — the curve

Free-spins end screen, dark tunnel background, "TOTAL WIN" in white, value in a yellow/orange graffiti
face, "ZUM FORTFAHREN DRÜCKEN" below.

- First pixel change **150.030**; first number rendered **150.246**; final value locked **151.563**
- **Counting phase 150.246 → 151.563 = 1317 ms** `[EXT: @ 02:30.246 → 02:31.563]`

Sampled every 4 frames (~67 ms) `[EXT: graffiti ways.mov @ 02:30.030–02:31.713]`:

| t | value | | t | value |
|---|---|---|---|---|
| 150.246 | 1.33 | | 151.013 | 96.05 |
| 150.313 | 3.02 | | 151.080 | 102.63 |
| 150.380 | 5.72 | | 151.146 | 107.49 |
| 150.446 | 9.72 | | 151.230 | 111.48 |
| 150.530 | 16.84 | | 151.296 | 113.50 |
| 150.596 | 24.39 | | 151.363 | 114.64 |
| 150.663 | 34.37 | | 151.430 | 115.15 |
| 150.730 | 46.09 | | 151.496 | 115.29 |
| 150.796 | 60.60 | | 151.563 | **115.30** |
| 150.880 | 77.20 | | 151.646 | 115.30 |
| 150.946 | 87.70 | | 151.713 | 115.30 |

**Shape: accelerate-then-decelerate (S-curve), asymmetric with an early inflection.**

Per-step increment: 1.69 → 2.70 → 4.00 → 5.7 → 7.55 → 9.98 → 11.72 → 14.51 → **peak ≈16.6 per 84 ms at
150.796–150.880** → 10.50 → 8.35 → 6.58 → 4.86 → 3.18 → 2.02 → 1.14 → 0.51 → 0.14 → 0.01

| Landmark | Elapsed | % of duration |
|---|---|---|
| 50 % of target | +540 ms | **41 %** |
| Peak velocity | +550–634 ms | **42–48 %** |
| 90 % of target | +855 ms | **65 %** |
| 99 % of target | +1120 ms | **85 %** |

This is definitively **not linear** and **not a pure ease-out**: the first 200 ms cover only 8 % of the
value. It is a slightly front-loaded ease-in-out. **No tier banner fires or upgrades during this roll-up**,
despite 115.30× on a $1.00 bet.

### 12. Ways-count badges

- Every cell renders a white `xN` badge at its lower-right. Observed x2, x3, x4, x5, x6, x7, x8, x10
- The badge is the cell's **ways contribution**, not a win multiplier. Win popups print the resulting
  ways total ("6 WAYS", "8 WAYS", "160 WAYS")
- Wilds carry one too — x4 observed `[EXT: @ 02:22.300]`
- **Colour is not value-coded**: all badges render white at every value observed
  `[EXT: @ 02:10.200, 02:22.300]`
- **Appearance punch: not measurable.** Badges are ~30 px and are already present when the symbol
  settles; no separate scale-in resolves at this capture resolution
- **No collect/apply travel**: no travelling multiplier orb mechanic appears in this recording

---

## Audio

AAC LC, 48 kHz stereo, stream `start_time` 0.260125 s. All times below are container-absolute and
directly comparable to the video PTS above. Envelope resolution: **10 ms** RMS blocks for the spin
window, **50 ms** elsewhere.

### A/V offset per event

| Event | Audio onset | Video event | Offset |
|---|---|---|---|
| First symbol landing | 16.030 (−51.2 → −42.3 dB) | 16.050 | **audio leads 20 ms** |
| NICE WIN banner entrance | 133.260 (−50.4 → −41.9 dB) | 133.280 | **audio leads 20 ms** |
| Total-win roll-up start | 150.010 (−51.6 → −40.1 dB) | 150.030 | **audio leads 20 ms** |
| Feature transition (train wipe) | 71.060 | 71.232 | **audio leads 172 ms** |

`[EXT: graffiti ways.mov @ 00:16.030, 02:13.260, 02:30.010, 01:11.060]`

A consistent **20 ms audio lead** on symbol and UI events, and a deliberate **172 ms pre-roll** on the
feature transition — the sound cues the wipe before it is visible.

### Base spin sound map `[EXT: @ 00:15.000–00:17.000]`, 10 ms RMS

| Window | Content | Peak |
|---|---|---|
| 15.100–15.190 | Spin click | −44.1 dB |
| 15.360–15.400 | Second transient | −46.2 dB |
| 15.610–15.790 | Drop-out whoosh, sustained 5000–7700 Hz band | −47.5 dB |
| **15.950–16.020** | **Near-silence, 90 ms** | floor **−70.6 dB** |
| 16.030–16.090 | First landing hit | −42.2 dB |
| 16.150–16.190 | Second landing group | −43.4 dB |
| 16.230–16.280 / 16.340–16.400 / 16.610–16.660 / 16.740–16.780 | Further landing hits | −42.7 to −47 dB |

### Reel-stop pitch ladder — not present

Spectral centroid at successive landing onsets `[EXT: @ 00:16.028–00:16.583]`, 20 ms blocks:

`4506 → 2500 → 2265 → 3472 → 1576 Hz`

**No monotonic rise.** The spectrogram shows the landing impulses sharing the same bands (strong
5300–5500 Hz plus low-end transient). These are broadband impacts, not tuned notes. If an ascending
ladder exists it is below what 20 ms centroid analysis on this mix can resolve — treat as **absent**.

### Anticipation audio — a decay, not a riser

`[EXT: @ 01:09.400–01:12.000]`, 50 ms RMS:

| Time | Level | |
|---|---|---|
| 70.010 | **−39.9 dB** | Stinger hit — 11 dB jump from −50.3 |
| 70.010 → 71.010 | −39.9 → **−62.3 dB** | Monotonic **decay over 1000 ms** |
| 70.910–71.060 | floor −62.3 dB | **~200 ms near-silence trough** |
| 71.060 | −49.0 dB | Transition hit |
| 71.310 → 71.910 | −41.9 → **−37.8 dB** | Train whoosh builds — loudest point in the file |

**Shape: hit → 1 s decay → 200 ms silence → transition.** There is no riser. The "riser" role is played
by a *decay into silence*, which is unusual and worth copying.

### Music ducking — not measurable

**There is no continuous music bed to duck.** Evidence:

- Base-game idle (3–14 s): mean **−54.7 dB** RMS, floor **−80.4 dB**, with repeated 200–350 ms gaps
  below −58 dB at 4.71, 5.46, 5.96, 6.76, 7.41, 7.96 `[EXT: @ 00:04.710–00:08.310]`
- Free spins (75–95 s): mean **−48.6 dB**, same pattern of 150–350 ms sub-(−58 dB) gaps throughout
  `[EXT: @ 01:39.360–01:48.510]`

The soundtrack is sparse SFX over ambience. A ducking measurement is meaningless here.

### Silence beats

| Window | Length | Floor | Before what |
|---|---|---|---|
| 15.950–16.020 | **90 ms** | −70.6 dB | Board refill |
| 70.910–71.060 | **200 ms** | −62.3 dB | Feature transition |
| **72.760–73.760** | **1000 ms** | < −58 dB | Inside the bonus intro card hold |
| 153.910–154.460 | 550 ms | < −58 dB | After the total-win screen settles |
| 0.260–1.460 | 1200 ms | < −58 dB | Loading screen |

`[EXT: graffiti ways.mov @ 00:15.950, 01:10.910, 01:12.760, 02:33.910, 00:00.260]`

### Section loudness, 100 ms RMS

| Section | Mean | Max |
|---|---|---|
| Base idle | −54.7 dB | −39.2 dB |
| Base spins | −49.5 dB | −38.6 dB |
| Bonus cascade | −50.8 dB | −38.5 dB |
| **Train wipe** | **−41.2 dB** | **−35.8 dB** ← loudest |
| **Intro card** | **−57.4 dB** | −42.1 dB ← quietest |
| Free spins | −48.6 dB | −35.7 dB |
| NICE WIN banner | −48.5 dB | −41.9 dB |
| Total-win roll-up | −48.1 dB | −36.2 dB |

The roll-up audio **decays** while the counter is still accelerating: −36.2 dB at 150.06 → −45 dB at
150.91 → −55 dB at 151.31, i.e. the stinger fires at the start and fades out under a counter that peaks
in speed 550 ms later `[EXT: @ 02:30.060–02:31.310]`.

---

## What this game does that a naive implementation would not

1. **There are no reels.** The board empties downward as a body over 450 ms, then refills. A "spin the
   strip, stop reel N at time T" engine produces a completely different silhouette. All four columns
   start the drop-out in the *same frame* — there is no start stagger at all.

2. **Refill is bottom-up, per row, at ~50–65 ms.** Symbols stack like physical objects. Column order is
   *not* strictly left-to-right (C1 → C3 → C2 → C4 in the measured spin), so a hardcoded L-to-R stagger
   is wrong.

3. **The landing animation is a swell after rest, not an impact squash.** The symbol arrives at scale
   1.000, *then* grows to 1.155 over ~180 ms and eases back over ~250 ms. Most implementations do the
   opposite — overshoot on arrival then settle. There is also no bounce below 1.0; the return is
   monotonic.

4. **Scatters stick to the bottom row and accumulate across cascades.** The tension is "how many more
   can this chain add", not "will the last reel land it". That removes the need for reel-hold
   anticipation entirely — and this game has none.

5. **Anticipation is built with dimming and a screen-wide brightening, not marquee lighting.** No frame
   pulse, no border glow, no coloured lamp. Non-winning symbols dim; the screen brightens for 250 ms
   before the wipe.

6. **The anticipation audio resolves by decaying into silence.** A 1000 ms fade from −39.9 to −62.3 dB,
   then a 200 ms silent trough, then the transition. Almost every slot does the opposite (a riser that
   crescendos into the hit).

7. **The feature transition sound leads its visual by 172 ms** while every other event leads by only
   20 ms. The pre-roll is a specific, deliberate choice.

8. **1000 ms of near-silence sits inside the bonus intro card hold** — the card lands with a stinger and
   then goes quiet while the player reads it.

9. **The win-banner counter is fixed at ~900–950 ms regardless of amount.** 28× and 43× take the same
   time. No value-proportional scaling.

10. **A 115× total win produced no tier banner.** The banner ladder fires on individual cascade wins
    only; the free-spins total gets its own screen with no tier dressing.

11. **The roll-up curve is a front-loaded S**: 8 % of the value in the first 200 ms, 50 % at 41 % of the
    duration, peak velocity at 42–48 %, then a long tail. Not linear, not ease-out.

12. **The roll-up audio decays while the counter accelerates** — sound and motion run in opposite
    directions.

13. **Ways-count badges are the entire pay model**, they escalate across a cascade chain, and they are
    rendered white at every value — no colour coding to lean on.

14. **The whole mix is sparse.** No looping music bed anywhere, in base game or free spins. Silence is
    the default state and every sound is an event.

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "game": "Graffiti Ways",
  "studio": "Colorful Play",
  "source": {
    "file": "graffiti ways.mov",
    "resolution": [2114, 1178],
    "declared_fps": 60.0,
    "real_avg_fps": 57.19,
    "modal_frame_interval_ms": 16.67,
    "mean_frame_interval_ms": 17.479,
    "dropped_frame_ratio": 0.046,
    "timing_resolution_ms": 17,
    "timing_resolution_ms_worst": 33,
    "duration_s": 158.33
  },
  "spec": {
    "reels": 4,
    "rows": 4,
    "cell_px": [202, 200],
    "grid_origin_px": [658, 155],
    "pay_model": "ways_with_per_cell_ways_count",
    "ways_badge_values_observed": [2, 3, 4, 5, 6, 7, 8, 10],
    "ways_totals_observed": [6, 8, 160],
    "core_mechanic": "tumble_cascade",
    "scatter_behaviour": "bottom_row_only_sticky_accumulating",
    "scatters_to_trigger": 5,
    "free_spins_bonus": 5,
    "free_spins_super_bonus": 6,
    "max_win_x": 25000,
    "rtp_percent": null,
    "base_bet": 1.00,
    "currency_symbol": "$",
    "ui_locale": "de"
  },
  "buy_menu_x_bet": {
    "extra_chance": 3,
    "graffiti_spin": 100,
    "max_mode": 1000,
    "bonus": 100,
    "super_bonus": 500,
    "random_hidden_bonus": 500,
    "volatility_bolts": {
      "extra_chance": [4, 5],
      "graffiti_spin": [5, 5],
      "max_mode": [5, 5],
      "bonus": [5, 5],
      "super_bonus": [5, 5],
      "random_hidden_bonus": [5, 5]
    }
  },
  "spin": {
    "model": "gravity_drop_no_reel_strips",
    "bet_debit_to_first_motion_ms": 17,
    "drop_out_start_stagger_ms": 0,
    "drop_out_duration_ms": 450,
    "empty_to_first_landing_ms": 150,
    "row_landing_stagger_ms": [50, 50, 65],
    "row_landing_stagger_mean_ms": 55,
    "row_landing_direction": "bottom_up",
    "column_completion_order_observed": [1, 3, 2, 4],
    "column_completion_span_ms": 283,
    "total_cycle_ms_min": 1350,
    "total_cycle_ms_max": 1534,
    "motion_blur": false,
    "turbo_measured": false,
    "client_server_lock_to_motion_ms_observed": [767, 900, 1184],
    "client_server_lock_to_motion_is_design_parameter": false
  },
  "symbol_landing": {
    "type": "post_rest_swell",
    "arrival_scale": 1.0,
    "peak_scale_min": 1.139,
    "peak_scale_max": 1.167,
    "peak_scale_mean": 1.155,
    "rise_ms_min": 150,
    "rise_ms_max": 217,
    "rise_ms_mean": 179,
    "fall_ms_min": 183,
    "fall_ms_max": 267,
    "fall_ms_mean": 243,
    "total_ms": 430,
    "squash_stretch": false,
    "undershoot_below_1": false,
    "samples": 7
  },
  "cascade": {
    "connection_display_ms_min": 350,
    "connection_display_ms_max": 750,
    "gap_between_connections_ms_min": 150,
    "gap_between_connections_ms_max": 500,
    "burst_removal_ms": 400,
    "reveal_order": "sequential",
    "non_winning_symbols_dimmed": true,
    "sampling_error_ms": 125
  },
  "anticipation": {
    "type": "cascade_chain_not_reel_hold",
    "trigger": "bonus_scatter_landing_bottom_row",
    "per_reel_extra_hold_ms": 0,
    "reels_that_can_chain": 0,
    "trigger_spin_total_ms": 7384,
    "normal_spin_total_ms": 1442,
    "slowdown_ratio": 5.1,
    "board_states_in_chain_observed": 3,
    "escalation": "per_cell_ways_badge_increments",
    "marquee_lighting": false,
    "border_pulse_ms": null,
    "prewipe_screen_brighten_ms": 250,
    "prewipe_luma_from": 72.4,
    "prewipe_luma_to": 77.7,
    "last_scatter_to_transition_ms": 600,
    "last_scatter_to_flash_ms": 333
  },
  "feature_transition": {
    "type": "full_screen_train_wipe",
    "duration_ms": 1030,
    "luma_spike_ms": 66,
    "luma_from": 79.3,
    "luma_to": 91.8,
    "carriage_period_ms_min": 330,
    "carriage_period_ms_max": 500
  },
  "intro_card": {
    "entrance_to_peak_ms": 400,
    "entrance_to_settled_ms": 600,
    "overshoot_pct": 11,
    "hold_ms": null,
    "hold_is_user_gated": true,
    "hold_observed_min_ms": 1083,
    "hold_observed_max_ms": 4000,
    "exit_ms": 383,
    "exit_to_board_ms": 150
  },
  "win_banner": {
    "tiers_observed": ["NICE_WIN"],
    "nice_win_x_bet_observed": [28.0, 43.2],
    "colour": "green_diagonal_ribbon",
    "board_dimmed_behind": true,
    "entrance_to_overshoot_ms": 250,
    "entrance_to_steady_ms": 433,
    "overshoot_pct": 23,
    "counter_ms_min": 900,
    "counter_ms_max": 950,
    "counter_duration_is_value_dependent": false,
    "hold_after_counter_ms": 697,
    "exit_ms": 250,
    "total_life_ms": 1967,
    "shimmer_period_ms_min": 350,
    "shimmer_period_ms_max": 483,
    "mid_count_tier_upgrade_observed": false,
    "banner_on_free_spins_total": false
  },
  "total_win_rollup": {
    "count_duration_ms": 1317,
    "target_value": 115.30,
    "bet": 1.00,
    "x_bet": 115.3,
    "curve": "accelerate_then_decelerate_front_loaded",
    "linear": false,
    "pure_ease_out": false,
    "t_at_50pct_value_frac": 0.41,
    "t_at_peak_velocity_frac": 0.45,
    "t_at_90pct_value_frac": 0.65,
    "t_at_99pct_value_frac": 0.85,
    "samples": [
      [0, 1.33], [67, 3.02], [134, 5.72], [200, 9.72], [284, 16.84],
      [350, 24.39], [417, 34.37], [484, 46.09], [550, 60.60], [634, 77.20],
      [700, 87.70], [767, 96.05], [834, 102.63], [900, 107.49], [984, 111.48],
      [1050, 113.50], [1117, 114.64], [1184, 115.15], [1250, 115.29], [1317, 115.30]
    ],
    "sample_interval_ms": 67
  },
  "multipliers": {
    "type": "per_cell_ways_count_badge",
    "colour_coded_by_value": false,
    "badge_colour": "white",
    "appearance_punch_ms": null,
    "collect_travel_ms": null
  },
  "audio": {
    "sample_rate": 48000,
    "channels": 2,
    "av_offset_ms_symbol_events": -20,
    "av_offset_ms_ui_events": -20,
    "av_offset_ms_feature_transition": -172,
    "av_offset_sign_convention": "negative = audio leads video",
    "continuous_music_bed": false,
    "music_duck_db": null,
    "reel_stop_pitch_ladder": false,
    "landing_sfx_type": "broadband_impact",
    "landing_centroid_hz_observed": [4506, 2500, 2265, 3472, 1576],
    "anticipation_audio_type": "hit_then_decay_to_silence",
    "anticipation_decay_ms": 1000,
    "anticipation_decay_db_from": -39.9,
    "anticipation_decay_db_to": -62.3,
    "silence_beats_ms": {
      "before_board_refill": 90,
      "before_feature_transition": 200,
      "inside_intro_card_hold": 1000,
      "after_total_win_settle": 550
    },
    "section_rms_db_mean": {
      "base_idle": -54.7,
      "base_spins": -49.5,
      "bonus_cascade": -50.8,
      "train_wipe": -41.2,
      "intro_card": -57.4,
      "free_spins": -48.6,
      "nice_win_banner": -48.5,
      "total_win_rollup": -48.1
    },
    "loudest_section": "train_wipe",
    "quietest_section": "intro_card",
    "rollup_audio_decays_while_counter_accelerates": true
  }
}
```

---

## NOT MEASURABLE

Named gaps, with the reason each one could not be closed.

| Item | Why |
|---|---|
| **RTP figure** | Never displayed. The `[i]` info / paytable overlay is never opened at any point in the 158 s recording. |
| **Turbo spin timing** | The turbo (lightning) button is present but its state never changes and no accelerated spin occurs. |
| **Autoplay behaviour and stagger** | Autoplay button never engaged. All three measured spins are manual clicks. |
| **Win tiers above NICE WIN** | Only NICE WIN ever fires (at 28× and 43×). A 115.3× total win produced no banner at all, so the thresholds and presentation for BIG/MEGA/EPIC-class tiers are unknown. |
| **Press → first motion as a design value** | Contaminated by RGS round-trip. Observed 767 / 900 / 1184 ms with the screen frozen throughout — 417 ms of variance across three spins proves it is network, not animation. Only the post-response 17 ms debit→motion figure is usable. |
| **Ways-badge appearance punch** | Badges are ~30 px at 2114 × 1178 and are already rendered when the symbol settles. No separate scale-in resolves at this capture resolution. |
| **Multiplier colour-by-value** | All badges render white at every observed value (x2–x10); no colour encoding exists to measure. |
| **Multiplier collect / apply travel** | No travelling-multiplier mechanic appears anywhere in the recording. |
| **Reel-stop pitch ladder** | Landing SFX are broadband impacts. Spectral centroid across five successive landings gives 4506 / 2500 / 2265 / 3472 / 1576 Hz — no monotonic trend. Absent, or below the resolution of 20 ms centroid analysis on this mix. |
| **Music ducking depth** | No continuous music bed exists to duck. Base idle floors at −80.4 dB with repeated 200–350 ms silences; free spins is the same. The question does not apply to this game. |
| **Intro-card auto-timeout** | Card is dismissed by player press ("ZUM FORTFAHREN DRÜCKEN"). Observed holds 1083 ms and >4 s. Any timeout is longer than 4 s and was never reached. |
| **Column 2 landing pulse amplitude, spin 1** | That column held only thin `K` letter glyphs; the bright-pixel-area method under-reports scale on thin strokes (apparent peak 1.052 against 1.139–1.167 elsewhere). Recorded as unmeasured, not as absent. |
| **Bonus-buy purchase flow timing** | The SUPER BONUS confirm dialog appears at ~102 s but its entrance/exit was not measured. |
| **Extra Chance / Graffiti Spin / Max Mode / Hidden (Random) Bonus behaviour** | Only their FEATURES menu tiles and prices are visible. None of these four modes is played in the recording. |
| **Per-connection win-reveal timings, precision** | Read from an 8 fps contact sheet, so ±125 ms rather than the file's ±17 ms. A native-rate pass on the cascade window was not run. |
| **Base spin cycle sample size** | n = 2 (1350 ms and 1517 ms). The remaining base spins in the recording all carry win or cascade animation that contaminates the settle detection. |
