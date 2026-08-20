# Hazakura Ways — Relax Gaming — frame measurements

All timings measured from presentation timestamps (PTS), never from frame counts × 1/60.
Every number carries `[EXT: <file> @ MM:SS.mmm]`.

---

## Source files

| Property | Value |
|---|---|
| File | `C:\Users\noski\Desktop\SLOT REF CORPUS\ways\Hazakura Ways relax gaming.mp4` |
| Container duration | 124.561 s |
| Video stream | H.264 Main, 2114 × 1178, yuv420p, bt709, 27.8 Mbit/s |
| `r_frame_rate` (lies) | 60/1 |
| **Real `avg_frame_rate`** | **2077200/37369 = 55.59 fps** |
| Timebase | 1/600 |
| Frames | 6924 |
| Audio | AAC-LC, 48 kHz stereo, `start_time` = 0.019250 s |
| Source | macOS `ReplayKitRecording` (QuickTime brand `qt`) |

### Frame-rate structure

Inter-frame PTS deltas over the whole file:

| Delta | Count | Meaning |
|---|---|---|
| 16.667 ms | 6522 | normal 60 Hz frame |
| 33.333 ms | 375 | **one dropped frame** |
| 50.0 ms | 12 | two dropped frames |
| 83.3 / 116.7 / 133.3 / 316.7 / 650 ms | 6 | longer stalls (all during the 10–17 s page reload) |

The PTS lie on an **exact 1/60 s grid** — this is a 60 Hz capture with frames dropped, not a
variable-rate render. Windowed rate: 48.7 fps (0–10 s) → 56.3 fps (20–30 s) → 57.2 fps (70–120 s).

**Resolution limit: 16.7 ms** wherever frames are present, degrading to **33.3 ms** across one of the
375 dropped frames. Every visual timestamp below is quantised to the 1/60 grid; no number is
reported to finer precision than that. Where a dropped frame straddles an event I say so.

**Audio offset caveat.** The audio stream starts at t = 0.019250 s, so decoded PCM sample 0 maps to
t = 0.019250 s and that offset is applied to every audio time below. Audio timings therefore carry an
additional systematic uncertainty of roughly ±20 ms on top of the frame grid.

---

## Studio verification

Filename attribution is **correct**.

- Page-title strip visible at the bottom of every frame: `Hazakura Ways - Relax Gaming`
  [EXT: Hazakura Ways relax gaming.mp4 @ 00:19.500]
- Loading screen shows the `RELA✕ GAMING` wordmark on black
  [EXT: Hazakura Ways relax gaming.mp4 @ 00:12.550]
- Splash card logo `HAZAKURA WAYS` [EXT: … @ 00:00.500]

Operator wrapper is **Stake** — the page reload at 10–13 s exposes Stake chrome (`Fairness`,
`Demo` / `Echtgeld` toggle, USD selector) [EXT: … @ 00:08.000]. Client language is **German**;
balance labelled `(FUN)`, i.e. demo mode.

---

## Observable game spec

*(read off the screen only — no web research)*

| Field | Observed |
|---|---|
| Grid | **6 reels × 4 rows**, square cells 231.7 × 232.5 px in the 2114 × 1178 frame [EXT: … @ 00:19.500] |
| Pay model | **Ways.** Win readout is `<N>x <symbol strip> = <amount>` where N is the **ways count**, not a multiplier (see arithmetic below). Implied 4⁶ = 4096 ways; the figure is never printed on screen. |
| Low symbols | 5 round coin tokens: spade (green), heart (orange), star (red), club (blue), diamond (purple) |
| High symbols | Geisha (red frame), old swordsman (gold frame), crossed swords (blue frame), sword + rose (green frame), dog/wolf |
| Wild | Pink cherry blossom, labelled `WILD` |
| Scatter | Orange sky-lantern, labelled `SCATTER` [EXT: … @ 00:50.400] |
| Free spins | 3 scatters → **10 free spins**; counter counts **down** 10 → 0. Scatters landing inside the feature (seen at ≈72 s and ≈104 s) did **not** retrigger. |
| Feature symbol | One symbol is **selected at feature start**, shown framed on the intro card and then in a lit lantern panel on the left rail for the whole feature (here the blue club coin) [EXT: … @ 00:54.500, 01:05.000] |
| Wild behaviour | `WILD-SYMBOLE BREITEN SICH AUS, WENN DAS FEATURE AKTIV IST` — wilds spread while the feature is active [EXT: … @ 00:45.600] |
| MEGA BET | Stake ×1.5 (2,00 → 3,00). `FEATURES WERDEN HÄUFIGER VERGEBEN, WILD-SYMBOLE BREITEN SICH WÄHREND DES FEATURES AUS` [EXT: … @ 00:38.000] |
| Buy feature | `KAUFEN-FEATURE`: `EINSATZ PRO DREH 3,00` / `GESAMTEINSATZ 240,00` = **80 × stake**, with a MEGA BET toggle inside the buy dialog [EXT: … @ 00:45.600] |
| Max win | `MAXIMALER GEWINN 50.000X` on the splash card [EXT: … @ 00:00.500] |
| RTP | **Never shown** — the info/paytable screen is not opened in this recording |
| Number format | European: comma decimal, dot thousands — `2,00`, `5.000,00`, `4.768,80` |
| Field labels | `EINSATZ (FUN)`, `GEWINN (FUN)`, `GUTHABEN (FUN)`; in-feature `GESAMTGEWINN`, `VERBLEIBENDE DREHS` |
| Control bar (L→R) | hamburger menu · `−` / bet / `+` · turbo (⏩) · **circular spin button** (becomes a filled teal square = stop/skip while busy) · autoplay (▶) · GEWINN field · GUTHABEN field [EXT: … @ 00:19.500] |
| Side plaques | left `KAUFEN-FEATURE`, right `MEGA BET`; in free spins the left plaque is replaced by the selected-symbol lantern + `GESAMTGEWINN` + `VERBLEIBENDE DREHS` |

### The `Nx` prefix is a ways count, not a multiplier — proof

| Readout | Per-way value | At bet |
|---|---|---|
| `2x ❤❤❤❤ = 0,80` | 0,40 | 2,00 → 0.20× |
| `1x ♦♦♦ = 0,20` | 0,20 | 2,00 → 0.10× |
| `4x ❤❤❤❤❤❤ = 12,80` | 3,20 | 2,00 → 1.60× |
| `1x ⚔⚔⚔ = 1,00` | 1,00 | 2,00 → 0.50× |
| `72x ⊙⊙⊙⊙ = 28,80` | 0,40 | 3,00 → 0.13× |
| `16x ⊙⊙⊙ = 3,20` | 0,20 | 3,00 → 0.07× |

Per-way value is constant per symbol/length across wildly different `N`, so `N` is the ways
multiplicity. The grid layout confirms it: for `2x ❤❤❤❤` the outline covers one heart on reels 1
and 2, a wild on reel 3, and **two** hearts on reel 4 → 1·1·1·2 = 2 ways
[EXT: … @ 00:24.000].

---

## Event timeline

| Time | Event |
|---|---|
| 00:00.000–00:10.9 | Splash card, first session, insufficient-funds dialog |
| 00:10.9–00:16.6 | Page reload — black screen, near-silence, Relax Gaming logo @ 00:12.55 |
| 00:13.5–00:18.5 | Splash card (`MAXIMALER GEWINN 50.000X`, `SPEZIALSYMBOLE`) |
| **00:20.283** | Base spin A — press (bet 2,00, balance 5.000,00) |
| 00:21.250–00:22.383 | Spin A reel landings |
| 00:22.767–00:26.7 | Win reveal, `2x❤❤❤❤=0,80` + `1x♦♦♦=0,20` (1,00 = 0.50× bet, **no** centre counter) |
| **00:26.683** | Base spin B — press |
| 00:27.648–00:28.698 | Spin B reel landings |
| **00:29.167–00:31.017** | **Roll-up 0,02 → 13,80** (6.90× bet) |
| 00:31.333 | Per-way amounts fade in on the scrolls |
| 00:31.583–00:31.883 | Counter removed, grid un-dims |
| **00:33.083** | Base spin C — press (clean, no win — reference spin) |
| 00:34.048–00:35.098 | Spin C reel landings |
| 00:35.398 | Spin button returns to idle |
| 00:37.2–00:38.5 | `MEGA BET AKTIV` dialog; bet becomes 3,00 |
| 00:44.5–00:47.0 | `KAUFEN-FEATURE` buy dialog, 3,00 / 240,00, `KAUFEN` clicked |
| **00:47.315** | Bought feature spin — reels start |
| 00:48.215–00:48.832 | Trigger-spin reel landings (**compressed 120 ms cadence**) |
| 00:48.982 | Board at rest — 3 scatters (reels 1, 3, 6) |
| **00:49.232–00:51.965** | Scatter highlight + full-grid dim **HOLD (2733 ms)** |
| 00:52.498–00:53.10 | Free-spins intro card enters |
| 00:57.815–00:58.032 | Intro card dismissed (click) |
| 01:00.248 | Free spin 1 begins |
| 01:00.248–01:55.9 | 10 free spins |
| 01:16.897–01:17.19 | End-of-feature scroll enters, `44,40` (14.8× bet), **no roll-up** |
| 01:20.613–01:20.85 | Dismissed (click), base game restored |
| 02:04.5 | End of recording |

---

## Measurements

### 1. Spin button press → first reel motion

The spin button's icon swap (circular arrow → filled teal square) and the first non-zero reel
velocity occur **on the same frame**, in all three observed presses:

| Press frame | Button-ROI Δ | Grid-ROI Δ | Reel velocity |
|---|---|---|---|
| 20.2833 | 0.004 → **6.000** | 0.000 → **3.487** | 0 → 3.3 px/frame |
| 26.6833 | 0.005 → **5.625** | 0.020 → **4.991** | 0 → 3.3 px/frame |
| 33.0833 | 0.008 → **5.039** | 0.004 → **4.010** | 0 → 3.3 px/frame |

[EXT: Hazakura Ways relax gaming.mp4 @ 00:20.283, 00:26.683, 00:33.083]

**press → first reel motion = 0 frames (< 16.7 ms).** The preceding frames are dead flat
(Δ ≈ 0.005), so there is no pressed-state flash before the reels move. The mouse-down instant
itself is not directly observable; what is measured is that the engine swaps the button and starts
the reels in the same tick.

### 2. Spin-up

Per-frame reel velocity, measured by 1-D cross-correlation of an 8 px × 928 px luma strip through
each reel column against the previous frame (sub-pixel parabolic refinement):

```
t (s)     v (px/frame)      t (s)     v (px/frame)
33.0833      3.3            33.3483     39.4
33.1000      5.8            33.3817     43.9
33.1167      7.0            33.3983     46.6
33.1333      9.5            33.4150     47.6
33.1500     12.7            33.4317     50.8
33.1667     14.5            33.4483     51.3
33.1833     16.5            33.4650     55.0
33.2000     18.8            33.4817     56.4
33.2167     20.8            33.4983     60.7  <- plateau reached
33.2333     24.1            33.5150     57.8
33.2500     25.6            33.5317     58.3
33.2833     58.2 (dropped frame @33.2667, covers 2 steps)
33.3000     32.6            ... plateau 54–61, mean 57.9
33.3150     34.8
33.3317     36.9
```
[EXT: … @ 00:33.083 → 00:33.498]

- **Spin-up ramp = 415 ms** (33.0833 → 33.4983), linear
- **Acceleration ≈ 2.19 px/frame² = 7 880 px/s²**
- **Plateau velocity = 57.9 px/frame = 3 474 px/s = 14.94 cells/s** (one symbol every **66.9 ms**)
- **All six reels ramp identically** — velocities agree to ±0.1 px/frame at every sample.
  **There is no reel start stagger.** The six reels behave as one rigid sheet on spin-up.

### 3. Motion blur

**Yes — directional vertical motion blur while spinning.** Symbol edges are vertically smeared while
horizontal structure stays sharp; the symbols remain individually identifiable (a coin still reads as
a coin), so it is a per-symbol directional blur, not a generic blurred reel-strip texture
[EXT: … @ 00:33.600]. Per-frame travel at the plateau is 57.9 px = **0.25 cell**. Exact shutter
length not measured — I did not establish a defensible edge-width metric, so no blur-length number
is claimed.

### 4. Reel stop — overshoot and settle

**There is no deceleration ramp.** The reel holds 57.9 px/frame right up to the landing frame and
then transitions directly into a bounce. Velocity for reel 5, spin C:

```
t (s)      v (px/frame)   displacement vs settled (px)
34.8817       58.6              (spinning)
34.8983       69.3   <- landing step (partial, aligns to cell boundary)     0.0
34.9150       16.1                                                         16.1
34.9317       11.4                                                         27.6
34.9483        8.7                                                         36.3
34.9650        4.1                                                         40.3
34.9817        0.1   <- apex                                               40.4
34.9983       -4.0                                                         36.4
35.0150       -8.1                                                         28.3
35.0317      -12.1                                                         16.3
35.0483      -16.0                                                          0.2
35.0650        0.0   <- at rest                                             0.0
```
[EXT: … @ 00:34.898 → 00:35.065]

| Parameter | Value |
|---|---|
| Bounce direction | **downward — same direction as travel** (a true overshoot) |
| Peak overshoot | **40.3 px = 0.173 cell** (cell = 232.5 px) |
| Time landing → apex | **83.3 ms** (5 frames) |
| Time landing → at rest | **150.0 ms** (9 frames) |
| Recoil launch velocity | **+16.1 px/frame = 966 px/s** |
| Deceleration | **4.0 px/frame² = 14 400 px/s²**, constant |
| Position curve | **parabolic**: `offset(s) = A · 4s(1−s)`, A = 40.3 px, T = 150 ms |

The parabola fit is exact. With A = 40.3 and N = 9 frames, `A·(1 − (2k/9 − 1)²)` predicts
0 / 15.9 / 27.8 / 35.8 / 39.8 / 39.8 / 35.8 / 27.8 / 15.9 / 0 against measured
0 / 16.4 / 27.8 / 36.2 / 40.3 / 40.3 / 36.5 / 28.3 / 16.8 / 0.2.

This is **not** a damped spring — the velocity is non-zero at both endpoints (+16.1 at launch,
−16.0 at return, then a hard snap to 0). It reads as a single quick jolt down and back, and it is
what carries the entire sense of "stopping"; the reel itself never eases.

Identical on all 6 reels and identical in base game, free spins and the bought spin
[EXT: … @ 00:34.048, 00:34.248, 00:34.448, 00:34.715, 00:34.898, 00:35.098; 01:01.082; 01:44.030].

### 5. Symbol landing animation

**No squash, no stretch.** Frame-stepping reel 1 through 34.040 → 34.240 at full resolution shows
the heart coin staying perfectly circular and the geisha frame staying rectangular with constant
proportions while the whole column translates down 40 px and back
[EXT: … @ 00:34.040 → 00:34.240]. The landing motion is a **rigid whole-reel translation only**.
Confirmed independently by the correlation model: a pure translation fits every bounce frame with
near-zero residual.

### 6. Per-reel stop stagger

Anchored on the bounce apex (velocity zero-crossing — the most robust landmark, immune to the
dropped frames that occasionally swallow the landing step).

| Spin | Context | Apex times (s) | Gaps (ms) | Total reel1→reel6 |
|---|---|---|---|---|
| 33.0833 | base, no win | 34.1317 / 34.3317 / 34.5317 / 34.7983 / 34.9817 / 35.1817 | 200.0 / 200.0 / 266.7 / 183.3 / 200.0 | **1050.0 ms** |
| 20.2833 | base, small win | 21.3333 / 21.6000 / 21.8000 / 22.0000 / 22.1833 / 22.4500 | 266.7 / 200.0 / 200.0 / 183.3 / 266.7 | 1116.7 ms |
| 60.2483 | free spin | 61.1650 / 61.3650 / 61.5650 / 61.7483 / 62.0150 / 62.2150 | 200.0 / 200.0 / 183.3 / 266.7 / 200.0 | **1050.0 ms** |
| 103.213 | free spin (lands scatter) | 104.1133 / 104.3133 / 104.5133 / 104.6967 / 104.9633 / 105.1633 | 200.0 / 200.0 / 183.3 / 266.7 / 200.0 | **1050.0 ms** |
| 47.315 | **bought feature spin** | 48.2983 / 48.4317 / 48.5650 / 48.6317 / 48.7650 / 48.8983 | 133.4 / 133.3 / 66.7 / 133.3 / 133.3 | **600.0 ms** |

[EXT: … @ 00:34.132–00:35.182, 00:21.333–00:22.450, 01:01.165–01:02.215, 01:44.113–01:45.163, 00:48.298–00:48.898]

- **Design cadence ≈ 210 ms per reel** in base game and free spins (1050 ms / 5 gaps), realised on
  the 1/60 grid as 11–16 frame gaps. Individual gaps jitter ±67 ms (±4 frames); the total is exactly
  1050.0 ms in three independent spins, so the jitter is per-reel quantisation, not per-spin timing.
- **The bought feature spin uses a compressed 120 ms cadence** (600 ms total, 1.75× faster).
  Turbo was **not** enabled — the ⏩ button is identically grey at 34.0 s, 48.0 s, 61.0 s and 120.5 s
  [EXT: … @ 00:34.000 / 00:48.000 / 01:01.000 / 02:00.500] — so this is a deliberate schedule for
  bought spins, not a player setting.

### 7. Spin start → first reel landing (pre-stop hold)

| Context | Motion start | Reel 1 lands | Hold |
|---|---|---|---|
| Base game | 33.0833 | 34.0483 | **965.0 ms** |
| Base game | 20.2833 | 21.2500 | 966.7 ms |
| Free spins | 60.2483 | 61.0817 | **833.4 ms** |
| Free spins | 103.213 | 104.0300 | ≈817 ms |
| Bought spin | 47.315 | 48.2150 | 900.0 ms |

[EXT: … @ 00:33.083→00:34.048, 01:00.248→01:01.082, 00:47.315→00:48.215]

**Free spins shorten the hold by ~130 ms** while keeping the same 210 ms stop cadence.

### 8. Total base spin cycle (no win)

| Milestone | Time | Δ from press |
|---|---|---|
| Press / first reel motion | 33.0833 | 0 |
| Terminal reel velocity reached | 33.4983 | +415 ms |
| Reel 1 lands | 34.0483 | +965 ms |
| Reel 6 lands | 35.0983 | +2015 ms |
| Reel 6 at rest — **board settled** | 35.2483 | **+2165 ms** |
| Spin button returns to idle | 35.3983 | **+2315 ms** |

[EXT: … @ 00:33.083 → 00:35.398]

**Turbo cycle: not measurable** — turbo never enabled in this recording.
**Autoplay cycle: not measurable** — autoplay never used.

### 9. Anticipation

**No designed anticipation occurs in this recording.**

- No reel in any spin is held meaningfully longer than the 210 ms cadence. The single worst case
  (spin 20.2833, last gap 266.7 ms) is +67 ms = 4 frames, exactly the quantisation spread seen on
  spins with no scatters at all.
- The spin that landed **three scatters** (47.315) stopped **faster** than a normal spin
  (120 ms/reel vs 210), i.e. the opposite of anticipation.
- A free spin that landed a scatter on reel 5 (103.213) used the identical 200/200/183/267/200
  pattern as a scatter-free free spin (60.2483) — no added hold.
- No frame lighting, marquee pulse, reel tint or overlay appears on any reel while the reels are
  running. Nothing to measure a pulse period or colour from.

**Ratio vs a normal reel stop: 1.00. Added hold per anticipated reel: 0 ms. Reels that can chain: 0.**
What this game does instead is a **post-settle scatter hold** — see §12.

### 10. Win reveal

**All at once, never sequential.**

- Non-winning cells drop to a dark desaturated state; winning cells keep full brightness.
- A single continuous cream/gold outline is drawn around the whole connected winning group
  (it steps across reels and rows as one polyline, not per-cell boxes) [EXT: … @ 00:24.000].
- **Every winning way is displayed simultaneously** on one horizontal paper-scroll strip across the
  bottom of the grid, side by side (`2x❤❤❤❤=0,80  |  1x♦♦♦=0,20`)
  [EXT: … @ 00:24.000, 00:29.900].
- **Per-connection duration: n/a. Gap between connections: n/a** — there is no cycling.

Board settled → reveal onset:

| Win | Board at rest | Reveal onset | Delay |
|---|---|---|---|
| 1,00 (0.50× bet) | 22.5333 | 22.7667 | **233.4 ms** |
| 13,80 (6.90× bet) | 28.8500 | 29.1667 | **316.7 ms** |

[EXT: … @ 00:22.533→00:22.767, 00:28.850→00:29.167]

Dim transition itself takes ~130 ms (29.1667 → 29.300, peak frame-diff at 29.233)
[EXT: … @ 00:29.167 → 00:29.300].

Two samples only, and they differ by 83 ms — I cannot say whether the delay is fixed or scales
with the win.

### 11. Counter roll-up — sampled every frame

Win 13,80 at bet 2,00 (6.90×). The counter is a large gold number centred on the grid. Every
displayed value, with the frame it first appears on:

| t (s) | value | Δ | | t (s) | value | Δ |
|---|---|---|---|---|---|---|
| 29.1667 | 0,02 | — | | 30.1333 | 7,81 | 0.75 |
| 29.2333 | 0,07 | 0.05 | | 30.1667 | 8,41 | 0.60 |
| 29.2667 | 0,28 | 0.21 | | 30.2167 | 9,06 | 0.65 |
| 29.3333 | 0,43 | 0.15 | | 30.2667 | 9,60 | 0.54 |
| 29.3667 | 0,59 | 0.16 | | 30.3167 | 10,09 | 0.49 |
| 29.4333 | 0,84 | 0.25 | | 30.3667 | 10,58 | 0.49 |
| 29.4667 | 1,08 | 0.24 | | 30.4167 | 11,04 | 0.46 |
| 29.5333 | 1,40 | 0.32 | | 30.4667 | 11,47 | 0.43 |
| 29.5667 | 1,76 | 0.36 | | 30.5333 | 11,86 | 0.39 |
| 29.6167 | 2,10 | 0.34 | | 30.5667 | 12,26 | 0.40 |
| 29.6667 | 2,52 | 0.42 | | 30.6167 | 12,59 | 0.33 |
| 29.7167 | 2,91 | 0.39 | | 30.6667 | 12,83 | 0.24 |
| 29.7667 | 3,39 | 0.48 | | 30.7167 | 13,07 | 0.24 |
| 29.8167 | 3,93 | 0.54 | | 30.7667 | 13,28 | 0.21 |
| 29.8667 | 4,51 | 0.58 | | 30.8167 | 13,46 | 0.18 |
| 29.9167 | 5,09 | 0.58 | | 30.8667 | 13,61 | 0.15 |
| 29.9667 | 5,66 | 0.57 | | 30.9167 | 13,71 | 0.10 |
| 30.0167 | 6,32 | 0.66 | | 30.9667 | 13,77 | 0.06 |
| 30.0667 | 7,06 | 0.74 | | **31.0167** | **13,80** | 0.03 |

[EXT: … @ 00:29.167 → 00:31.017]

| Parameter | Value |
|---|---|
| **Total duration** | **1850 ms** |
| **Update tick** | **exactly 50.0 ms (20 Hz)** — 38 updates, *not* per-frame. The 33.3/66.7 ms pairs in the table are the 50 ms tick beating against the 60 Hz frame grid. |
| Increment profile | 0.05 → peak **0.75** (at 30.133, 57 % of total) → 0.03 |
| **Curve shape** | **Accelerate-then-decelerate — smoothstep `3s² − 2s³`** |

Smoothstep fit (s = elapsed/1850 ms, value/13.80):

| s | measured | `3s²−2s³` | error |
|---|---|---|---|
| 0.243 | 0.152 | 0.148 | +0.004 |
| 0.486 | 0.512 | 0.479 | +0.033 |
| 0.739 | 0.859 | 0.831 | +0.028 |
| 0.892 | 0.975 | 0.967 | +0.008 |

Within ~3 % everywhere — a plain smoothstep, symmetric, no linear segment, no long tail.

**Counter threshold.** The centred counter only appears above **1× bet**:

| Win | × bet | Centre counter? |
|---|---|---|
| 1,00 @ bet 2,00 | 0.50× | **no** [EXT: … @ 00:24.000] |
| 2,80 @ bet 3,00 | 0.93× | **no** [EXT: … @ 01:05.000] |
| 3,20 @ bet 3,00 | 1.07× | **yes** [EXT: … @ 01:48.000] |
| 13,80 @ bet 2,00 | 6.90× | **yes** [EXT: … @ 00:29.900] |

Threshold bracketed to 0.93×–1.07× bet, i.e. **1× bet**.

**Deferred amounts.** When a roll-up plays, the `= <amount>` text is **withheld** from the win
scrolls until the roll-up finishes — the scrolls show only `1x ⚔⚔⚔` and `4x ❤❤❤❤❤❤` during the
count [EXT: … @ 00:29.900], and the amounts fade in at **31.3333**, +317 ms after the counter lands
[EXT: … @ 00:31.333]. On sub-threshold wins the amounts are printed immediately with the scroll
[EXT: … @ 00:24.000].

**Roll-up tail:**

| Milestone | Time | Δ |
|---|---|---|
| Counter reaches final | 31.0167 | 0 |
| Spin button re-enables | 31.0167–31.050 | +0 / 3 frames |
| Amounts fade in on scrolls | 31.3333 | +317 ms |
| Counter removed, un-dim begins | 31.5833 | +567 ms |
| GEWINN field snaps to 13,80 | 31.6333 | +617 ms |
| Grid fully restored | 31.8833 | +867 ms |
| Spin button back to idle icon | 31.9333 | +917 ms |

[EXT: … @ 00:31.017 → 00:31.933]

**Total winning-spin cycle: press 26.6833 → idle 31.9333 = 5250 ms.**

The GEWINN field does **not** roll up — it snaps to the final value in one frame at 31.6333, after
the centre counter is already gone.

### 12. Win tier banners

**None occur.** No BIG WIN / MEGA WIN / EPIC-style banner appears at any point, including the 6.90×
base-game win and the 14.8× feature total. The only full-screen win presentation in the recording is
the end-of-feature scroll (§14), which is a feature-summary card, not a tier banner.

No tier thresholds, entrance/exit times, or mid-count banner upgrades are measurable — the
recording's biggest win is 14.8× bet, which is presumably below the first tier.

### 13. Feature trigger

Bought spin, 3 scatters on reels 1, 3 and 6.

| Milestone | Time | Δ |
|---|---|---|
| Reel 6 lands | 48.8317 | — |
| Reel 6 at rest — board settled | 48.9817 | 0 |
| **Scatter highlight + full-grid dim begins** | **49.2317** | **+250.0 ms** |
| Dim transition peak frame | 49.3150 | +333 ms |
| **HOLD ends** | **51.9650** | **+2983 ms** |
| Dim lift transition ends | 52.2483 | +3267 ms |
| Intro card entrance begins | 52.4983 | +3517 ms |

[EXT: … @ 00:48.832 → 00:52.498]

- **Freeze/hold duration after the last scatter settles: 2733 ms** (49.2317 → 51.9650) with the
  scatter symbols lit inside bright gold frames and flame-animating while every other cell is
  dimmed [EXT: … @ 00:50.400].
- **Dim-lift transition: 283 ms**; then a **250 ms beat of nothing** before the card.
- The two decorative lanterns flanking the cabinet **light up bright cyan** at the trigger and stay
  lit for the whole feature; the MEGA BET plaque lights blue
  [EXT: … @ 00:50.400 vs 00:19.500].
- No flash frame — the dim ramps in over ~2 frames rather than punching to white.

### 14. Feature intro card

`HERZLICHEN GLÜCKWUNSCH! / SIE HABEN GEWONNEN / 10 FREE SPINS`, on a gold paper scroll with a red
tassel, plus a framed panel showing the **selected special symbol**, and
`KLICKEN, UM ZU FREE SPINS ZU GELANGEN` [EXT: … @ 00:54.500].

| Phase | Time | Duration |
|---|---|---|
| **Entrance** — scale-up from ~0 to full size | 52.4983 → 52.5650 | **66.7 ms (4 frames)** |
| Background crossfade to the night scene | 52.5650 → ~52.75 | ~185 ms |
| Full settle (all motion below noise) | → 53.10 | **~600 ms end-to-end** |
| **Hold** | 53.10 → 57.8150 | 4715 ms — **player-dependent, click to dismiss** |
| **Exit** | 57.8150 → 58.0317 | **217 ms** |
| Card gone → first free spin | 58.0317 → 60.2483 | 2217 ms |

[EXT: … @ 00:52.498 → 01:00.248]

The hold is **not a designed duration** — the card says "click to continue", so 4715 ms is this
player's reaction time, not a timing to copy.

### 15. End-of-feature card

`HERZLICHEN GLÜCKWUNSCH! / SIE HABEN GEWONNEN / 44.40` +
`KLICKEN, UM ZUM HAUPTSPIEL ZURÜCKZUKEHREN`.

| Phase | Time | Duration |
|---|---|---|
| Entrance begins | 116.8967 | — |
| Full size + background darkened | ~117.19 | **~290 ms** |
| Hold | → 120.6133 | 3.4 s — **click to dismiss, player-dependent** |
| Base game restored | 120.6133 → 120.85 | **237 ms** |

[EXT: … @ 01:56.897 → 02:00.850]

**The total is shown at its final value — there is no roll-up on the outro banner.** 44,40 is
already printed on the first frame the scroll is legible [EXT: … @ 01:56.950].

### 16. Free spins presentation

- Left rail plaque: selected special symbol in a lit gold lantern, `GESAMTGEWINN <total>`,
  `VERBLEIBENDE DREHS <n>` [EXT: … @ 01:05.000]
- Counter counts **down** 10 → 0
- Reel cadence identical to base game (210 ms/reel, 1050 ms total)
- Pre-stop hold shortened to ~833 ms (vs 965 ms base)
- Background switches to a night scene with cherry blossom; side lanterns lit cyan
- Wild spread: cherry-blossom petals bloom across cells during the feature
  [EXT: … @ 01:16.000, 01:38.000]

### 17. Multiplier events

**None. This game shows no multiplier mechanic in this recording.** The `Nx` prefix is the ways
count (proof in the spec section above). No multiplier symbol, no collect animation, no travel path,
no impact. Appearance punch, colour-by-value and collect/apply travel are therefore not measurable.

---

## Audio

AAC-LC 48 kHz stereo. The whole capture sits low — music bed typically −45 dB RMS, loudest moment
−20.9 dB. All audio times include the +19.25 ms stream-start correction and carry ±20 ms
systematic uncertainty on top of that.

### Spin-start SFX — audio LAGS the visual

| Press frame | Audio onset | Offset | Flux centroid |
|---|---|---|---|
| 33.0833 | 33.1099 | **+26.6 ms** | 3735 Hz |
| 26.6833 | 26.7153 | **+32.0 ms** | 3783 Hz |
| 20.2833 | 20.3046 | **+21.3 ms** | 2996 Hz |

[EXT: … @ 00:33.110, 00:26.715, 00:20.305]

**Mean lag +26.6 ms** — the click lands 1–2 frames *after* the reels are already moving. The sign is
consistent across all three samples, and the magnitude exceeds the ±20 ms offset uncertainty in two
of three cases. Onset detection: 1024-pt STFT, 128-sample hop (2.67 ms), positive spectral flux
restricted to 1.2–7.5 kHz to suppress the music bass.

### Reel-stop SFX and pitch ladder — NOT MEASURABLE

Band-limited flux peaks near the six landing frames sit at only **−59 to −65 dB**, barely above the
music bed, and their offsets scatter from **−50 ms to +26 ms with no consistent sign**:

| Spin C reel land | nearest audio peak | offset | flux | centroid |
|---|---|---|---|---|
| 34.0483 | 34.0219 | −26.4 ms | 7 074 | 2199 Hz |
| 34.2483 | 34.2219 | −26.4 ms | 14 517 | 2660 Hz |
| 34.4483 | 34.4646 | +16.3 ms | 7 923 | 2472 Hz |
| 34.7150 | 34.6646 | −50.4 ms | 9 358 | 2115 Hz |
| 34.8983 | 34.8993 | +1.0 ms | 6 684 | 2236 Hz |
| 35.0983 | 35.0779 | −20.4 ms | 14 296 | 2570 Hz |

[EXT: … @ 00:34.022 → 00:35.078]

**I cannot confirm that a per-reel stop sound exists in this mix, and I cannot measure a pitch
ladder.** For what it is worth, the centroids show **no monotonic rise** reel-over-reel in either
sampled spin — spin C: 2199 / 2660 / 2472 / 2115 / 2236 / 2570 Hz; spin A (20.2833):
2020 / 2081 / 2011 / 2599 / 1880 / 1813 Hz. If a ladder exists it is below this recording's noise
floor. **No pitch-step number is claimed.**

### Scatter / trigger audio

- **Scatter-landing stinger:** on the trigger spin the 1.2–7.5 kHz band jumps to **−41.9 dB** around
  the reel-2/3/4 stops (vs −60 dB typical), with flux 38 000–49 400 (5× a normal reel stop)
  [EXT: … @ 00:48.35–00:48.60].
- **Trigger swell:** low band peaks at **49.35 s (−23.9 dB peak, −29.8 dB mean)**, coinciding with
  the visual highlight onset at 49.2317 [EXT: … @ 00:49.350].
- **Through the 2733 ms hold** the low band decays steadily: −29.8 (49.35) → −34.2 (50.10) →
  −38.7 (50.60) → −42.0 (51.10) → −43.0 dB (52.35). Meanwhile the **1.2–7.5 kHz band rises** to a
  maximum at **50.35 s (−45.5 dB mean)**, ~1.1 s into the hold, then falls — a bright element
  swelling inside a falling low end [EXT: … @ 00:49.35 → 00:52.35].
- **How it resolves:** it simply decays into the intro-card fanfare. It is **not** a pitched riser
  that lands on the reveal — there is no pitch sweep and no impact hit at the transition.

### Music ducking under wins

| Window | Low band (<800 Hz) mean |
|---|---|
| Before the win (26.50–28.75) | **−45.5 dB** (baseline) |
| Win sting (29.25) | −34.9 dB |
| Mid roll-up (30.25) | −52.3 dB |
| **End of roll-up (31.00–31.25)** | **−60.3 dB** |
| Recovery (31.75) | −50.4 dB |
| Restored (32.00) | **−43.6 dB** |

[EXT: … @ 00:26.500 → 00:32.500]

**The bed drops ~15 dB during the roll-up**, bottoming out as the counter lands, and is back to
baseline by 32.00 — **~1.0 s after the roll-up completes** and ~400 ms after the grid un-dims.
This is a level measurement; I cannot prove from the mix alone whether it is a sidechain duck or the
music cue simply stopping and restarting.

### Silence beat before a big reveal

**There is no engineered silence beat.** Before the intro-card fanfare there is only a
**~3 dB, ~250 ms dip** (51.85 s: −40.1 dB mean → 52.35 s: −43.0 dB mean), which is just the hold bed
continuing to decay. The card fanfare then jumps **+10 dB at 52.60** and peaks at
**53.35–53.60 (−22.0 dB peak, −26.6 dB mean)** — 850–1100 ms *after* the card starts entering, so
the loudest moment lands well after the visual, on the "10 FREE SPINS" line rather than on the
scroll unrolling [EXT: … @ 00:51.850 → 00:53.600].

---

## What this game does that a naive implementation would not

1. **The reels never decelerate.** They hold a constant 57.9 px/frame right to the landing frame and
   then play a 150 ms parabolic overshoot. A naive engine eases the reel out over 300–500 ms; this
   one spends *zero* frames easing and puts the entire stop into a 9-frame jolt. That is why the
   stop reads as crisp rather than mushy.

2. **The bounce is a parabola with non-zero endpoint velocity, not a damped spring.**
   `offset = 40.3 · 4s(1−s)` over 150 ms — it launches at 966 px/s, decelerates linearly at
   14 400 px/s², and hard-snaps to zero on the return. A spring solver would ease into rest and
   feel soft; this snaps.

3. **Overshoot is 0.173 of a cell — small and identical on every reel.** Not scaled by reel index,
   not randomised, not larger on the last reel.

4. **Zero reel start stagger.** All six reels accelerate on the same frame with velocities matching
   to ±0.1 px/frame. The choreography is entirely in the *stop*, none in the *start*.

5. **Press → motion is 0 frames.** Button graphic and reel motion swap in the same tick, with no
   pressed-state flash beforehand. But the *sound* lands 27 ms late — the visual is the leading edge,
   not the audio.

6. **The bought feature spin stops 1.75× faster** (120 ms/reel vs 210) with turbo off. The game
   compresses the stop cadence when the outcome is pre-paid — a naive implementation reuses one
   timing table for every spin type.

7. **Free spins shorten the pre-stop hold by ~130 ms** (833 ms vs 965 ms) while keeping the same
   210 ms stop cadence. Two independent knobs, tuned separately.

8. **No anticipation at all — and the trigger spin is deliberately *faster*.** The tension is moved
   *after* the board settles into a 2733 ms scatter hold with everything else dimmed. That is the
   opposite of the standard reel-slowdown teaser and it is a genuine design choice, not an omission.

9. **The roll-up counter ticks at 20 Hz, not per frame.** 38 updates at exactly 50.0 ms. Rendering it
   per-frame would be smoother and would look wrong — the discrete tick is what makes it read as
   counting.

10. **The roll-up curve is a clean smoothstep `3s²−2s³`** over 1850 ms, matching within 3 % at every
    sampled point. Not linear, not ease-out, not a decaying exponential — symmetric acceleration and
    deceleration.

11. **The per-way amounts are withheld during a roll-up** and fade in 317 ms *after* the counter
    lands. The scroll shows `4x ❤❤❤❤❤❤` with no value while the centre number counts, so the reveal
    of "what it was worth" is staged separately from the count.

12. **The centre counter has a hard 1× bet gate.** 0.93× gets a plain scroll; 1.07× gets the full
    counter treatment. Below the gate, amounts print instantly and the whole presentation is ~1 s
    shorter.

13. **Win outlines are one continuous polyline around the whole connected group**, not per-cell
    boxes — and every winning way is shown simultaneously. No sequential cycling at all, which keeps
    a multi-way win to a single fixed-length presentation.

14. **Symbols do not squash on landing.** The bounce is a rigid whole-reel translation. Adding a
    squash would be the obvious "juice" move; this game deliberately does not.

15. **The GEWINN field never rolls up** — it snaps to the final value once, 617 ms after the centre
    counter has already finished and vanished.

16. **The music bed ducks ~15 dB through the roll-up and takes ~1.0 s to come back** — the recovery
    is slower than the visual un-dim (400 ms later), so the audio keeps the moment alive after the
    screen has already returned to normal.

17. **The feature fanfare peaks 850–1100 ms after the intro card starts entering**, not on the
    entrance frame. The card scales up in 67 ms and *then* the audio arrives — visual first, payoff
    second.

18. **Both feature cards are click-to-dismiss, and neither rolls up its number.** The outro shows
    44,40 fully formed on its first legible frame.

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "game": "Hazakura Ways",
  "studio": "Relax Gaming",
  "source": {
    "file": "Hazakura Ways relax gaming.mp4",
    "resolution": [2114, 1178],
    "durationSec": 124.548,
    "realAvgFps": 55.59,
    "declaredFps": 60,
    "timebase": "1/600",
    "frameGrid": "exact 1/60 s with 375 dropped frames",
    "resolutionLimitMs": 16.7,
    "resolutionLimitAtDropMs": 33.3,
    "audioStartOffsetSec": 0.01925,
    "audioTimingUncertaintyMs": 20
  },

  "grid": { "reels": 6, "rows": 4, "cellWidthPx": 231.7, "cellHeightPx": 232.5 },
  "payModel": "ways",
  "waysCount": 4096,
  "maxWinX": 50000,
  "rtpPercent": null,

  "bet": {
    "baseBet": 2.00,
    "megaBetMultiplier": 1.5,
    "megaBetValue": 3.00,
    "buyFeatureCostXBet": 80,
    "buyFeatureCostValue": 240.00,
    "numberFormat": "de-DE",
    "currencyMode": "FUN"
  },

  "spin": {
    "pressToFirstMotionMs": 0,
    "pressToFirstMotionMaxMs": 16.7,
    "spinUpDurationMs": 415,
    "spinUpProfile": "linear",
    "spinUpAccelPxPerFrame2": 2.19,
    "spinUpAccelPxPerSec2": 7880,
    "plateauVelocityPxPerFrame": 57.9,
    "plateauVelocityPxPerSec": 3474,
    "plateauCellsPerSec": 14.94,
    "symbolPassMs": 66.9,
    "reelStartStaggerMs": 0,
    "motionBlur": true,
    "motionBlurDirection": "vertical",
    "travelPerFrameCells": 0.25
  },

  "reelStop": {
    "decelerationRamp": false,
    "landingIsPartialStepToCellBoundary": true,
    "bounce": {
      "enabled": true,
      "direction": "along-travel",
      "curve": "parabolic",
      "formula": "offset(s) = A * 4 * s * (1 - s)",
      "amplitudePx": 40.3,
      "amplitudeCells": 0.173,
      "durationMs": 150.0,
      "landingToApexMs": 83.3,
      "launchVelocityPxPerFrame": 16.1,
      "launchVelocityPxPerSec": 966,
      "decelPxPerFrame2": 4.0,
      "decelPxPerSec2": 14400,
      "endpointVelocityNonZero": true,
      "dampedSpring": false
    },
    "symbolLandingSquash": false,
    "symbolLandingAnimation": "rigid whole-reel translation only"
  },

  "stopCadence": {
    "baseGameStaggerMs": 210,
    "baseGameTotalReel1To6Ms": 1050,
    "freeSpinsStaggerMs": 210,
    "freeSpinsTotalReel1To6Ms": 1050,
    "boughtSpinStaggerMs": 120,
    "boughtSpinTotalReel1To6Ms": 600,
    "perGapJitterMs": 67,
    "jitterCause": "quantisation to 1/60 s grid",
    "observedGapsMs": [200.0, 200.0, 266.7, 183.3, 200.0]
  },

  "preStopHold": {
    "baseGameMs": 965,
    "freeSpinsMs": 833,
    "boughtSpinMs": 900
  },

  "spinCycle": {
    "baseNoWin": {
      "pressMs": 0,
      "terminalVelocityMs": 415,
      "reel1LandMs": 965,
      "reel6LandMs": 2015,
      "boardSettledMs": 2165,
      "buttonIdleMs": 2315
    },
    "baseWithRollup": { "pressToIdleMs": 5250 },
    "turbo": null,
    "autoplay": null
  },

  "anticipation": {
    "present": false,
    "slowdownRatio": 1.0,
    "addedHoldPerReelMs": 0,
    "maxChainedReels": 0,
    "escalates": false,
    "marqueeLighting": false,
    "replacedBy": "post-settle scatter hold"
  },

  "winReveal": {
    "mode": "all-at-once",
    "sequential": false,
    "perConnectionMs": null,
    "gapBetweenConnectionsMs": null,
    "nonWinnerDim": true,
    "winnerOutline": "single continuous polyline around connected group",
    "boardSettledToRevealMs": [233.4, 316.7],
    "dimTransitionMs": 130,
    "allWaysShownSimultaneously": true,
    "readoutFormat": "<ways>x <symbolStrip> = <amount>"
  },

  "rollup": {
    "thresholdXBet": 1.0,
    "thresholdBracketXBet": [0.93, 1.07],
    "durationMs": 1850,
    "sampleWinValue": 13.80,
    "sampleWinXBet": 6.90,
    "updateTickMs": 50.0,
    "updateRateHz": 20,
    "updateCount": 38,
    "perFrameUpdate": false,
    "curve": "smoothstep",
    "curveFormula": "3*s*s - 2*s*s*s",
    "curveFitErrorMax": 0.033,
    "peakIncrementFraction": 0.054,
    "amountsDeferredUntilRollupEnd": true,
    "amountsFadeInAfterMs": 317,
    "counterRemovedAfterMs": 567,
    "winFieldSnapAfterMs": 617,
    "gridRestoredAfterMs": 867,
    "buttonIdleAfterMs": 917,
    "winFieldRollsUp": false
  },

  "winTierBanners": {
    "observed": false,
    "tiers": [],
    "maxWinObservedXBet": 14.8
  },

  "multipliers": { "present": false },

  "featureTrigger": {
    "scattersToTrigger": 3,
    "freeSpinsAwarded": 10,
    "retriggerObserved": false,
    "boardSettledToHighlightMs": 250.0,
    "holdDurationMs": 2733,
    "dimLiftMs": 283,
    "gapBeforeCardMs": 250,
    "flashFrame": false,
    "sideLanternsLight": true,
    "lanternColour": "cyan"
  },

  "featureIntroCard": {
    "entranceMs": 66.7,
    "backgroundCrossfadeMs": 185,
    "fullSettleMs": 600,
    "holdMs": null,
    "holdIsClickToDismiss": true,
    "observedHoldMs": 4715,
    "exitMs": 217,
    "cardExitToFirstSpinMs": 2217,
    "showsSelectedFeatureSymbol": true
  },

  "featureOutroCard": {
    "entranceMs": 290,
    "holdIsClickToDismiss": true,
    "observedHoldMs": 3420,
    "exitMs": 237,
    "totalRollsUp": false
  },

  "freeSpins": {
    "counterDirection": "down",
    "uiTotalWinLabel": "GESAMTGEWINN",
    "uiSpinsLabel": "VERBLEIBENDE DREHS",
    "selectedSymbolPanel": true,
    "wildsSpread": true
  },

  "audio": {
    "sampleRateHz": 48000,
    "channels": 2,
    "spinStartOffsetMs": 26.6,
    "spinStartOffsetSamplesMs": [26.6, 32.0, 21.3],
    "spinStartSign": "audio lags visual",
    "spinStartCentroidHz": [2996, 3783, 3735],
    "reelStopSfxSeparable": false,
    "reelStopPitchLadder": null,
    "scatterStingerBandDb": -41.9,
    "triggerSwellPeakSec": 49.35,
    "triggerSwellPeakDb": -23.9,
    "triggerSwellBrightPeakOffsetMs": 1100,
    "triggerSwellResolution": "decays into card fanfare, no pitched riser",
    "musicDuckDb": 15,
    "musicDuckRecoveryMs": 1000,
    "silenceBeatBeforeReveal": false,
    "preRevealDipDb": 3,
    "preRevealDipMs": 250,
    "cardFanfarePeakOffsetMs": 950
  }
}
```

---

## NOT MEASURABLE

| Item | Why |
|---|---|
| **RTP** | Never displayed. The info/paytable screen is not opened anywhere in the 124 s recording. |
| **Turbo spin timings** | Turbo (⏩) is grey/inactive in every frame checked (34.0 / 48.0 / 61.0 / 120.5 s). Never enabled. |
| **Autoplay timings** | Autoplay (▶) never used. |
| **Reel-stop SFX existence and A/V offset** | Band-limited flux at the landing frames is −59 to −65 dB, essentially at the music bed. Offsets scatter −50 to +26 ms with no consistent sign. Cannot confirm a stop sound exists in this mix. |
| **Reel-stop pitch ladder** | Same reason. Measured flux centroids are non-monotonic in both sampled spins (2199/2660/2472/2115/2236/2570 Hz and 2020/2081/2011/2599/1880/1813 Hz). No ladder claimed. |
| **Win tier banners, thresholds, entrance/exit, mid-count upgrade** | No tier banner occurs. Largest win in the recording is 14.8× bet. |
| **Multiplier appearance punch, colour-by-value, collect travel, impact** | No multiplier mechanic exists in this game as shown. The `Nx` prefix is a ways count (arithmetically verified). |
| **Anticipation slowdown ratio, added hold, chain length, escalation, marquee pulse period/colour** | No anticipation occurs. Reported as 0/absent rather than omitted. |
| **Motion-blur shutter length in ms** | Blur is clearly present and vertical, but I did not establish a defensible edge-width metric against a settled reference, so no number is claimed. |
| **Intro/outro card hold durations as design values** | Both cards are click-to-dismiss ("KLICKEN, UM…"). The observed 4715 ms and 3420 ms are player reaction times. |
| **Whether the music duck is a sidechain** | Only the resulting level is observable (−15 dB); the mechanism (duck vs cue stop) cannot be separated from a stereo mixdown. |
| **Base-game hit rate / volatility / paytable values** | Only 4 base spins and 10 free spins in the recording; far too few, and the paytable was never opened. |
| **Whether the settle→reveal delay is fixed** | Two samples only (233.4 ms and 316.7 ms) and they differ by 83 ms. |
