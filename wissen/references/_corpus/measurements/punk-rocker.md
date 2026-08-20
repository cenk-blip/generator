# Punk Rocker — Nolimit City — frame measurements

All timestamps are **absolute source PTS in seconds** from the single source file.
Every measured number carries `[EXT: punk rocker no limit.mp4 @ MM:SS.mmm]`.
Where a number could not be resolved it says so; nothing here is inferred from outside the recording.

---

## Source files

| file | duration | container r_frame_rate | real avg_frame_rate | timebase | resolution limit |
|---|---|---|---|---|---|
| `C:\Users\noski\Desktop\SLOT REF CORPUS\ways\punk rocker no limit.mp4` | 141.210 s | 60/1 (lies) | **4753800/84727 = 56.11 fps** | 1/600 | **16.7 ms typical, 33.3 ms worst case** |

Video 2114×1178, H.264, 28.4 Mbit/s. Audio 48 kHz stereo AAC, 103 kbit/s.

**Frame-timing structure.** Every presented frame lands exactly on the 1/60 s grid; the file is VFR by
*omission*, not by irregular spacing. Measured inter-frame PTS gap histogram over all 7922 frames:

| gap | count |
|---|---|
| 16.67 ms | 7379 |
| 33.33 ms | 531 |
| 50 ms | 7 |
| 15 ms | 3 |
| 100 ms | 1 |

So 531 of the 8472 nominal 60 fps slots are dropped. Consequence: **timestamps are trustworthy, frame
counts are not.** All measurements below were taken from PTS (`pts_time` from ffprobe/metadata=print),
never from frame indices. Quoted precision is 16.7 ms except where a 33.3 ms gap straddles the event,
which is called out. One region (around 141 s) has a 100 ms gap — nothing was measured there.

**Board geometry** (needed to express overshoot as a fraction of a cell):
- vertical cell pitch **297 px** (autocorrelation of the reel-1 luminance profile on two stacked
  identical symbols, `[EXT: punk rocker no limit.mp4 @ 00:03.000]`; peak lag 297, neighbours 296/298)
- horizontal reel pitch **191 px**, symbol width 165–182 px
- board top y ≈ 245, three visible rows

---

## Observable game spec

*Everything in this section is read off the screen in this recording. The paytable/info screen is never
opened, so anything only available there is listed under NOT MEASURABLE.*

**Studio attribution — confirmed Nolimit City.** Four independent on-screen confirmations:
1. Game logo roundel top-left reads **"No Limit!"** over "PUNK ROCKER" on a Union Jack disc
   `[EXT: @ 00:03.000]`
2. Bonus-buy panel header is a pill reading **"⚡ Nolimit Bonus"** `[EXT: @ 00:23.000]`
3. **xWays®** registered-trademark badge sits at the right end of the ways marquee `[EXT: @ 00:03.000]`
4. Background art includes a **"DANGER — No Limit®"** street sign `[EXT: @ 00:03.000]`

The filename attribution ("no limit") is correct.

| item | observed |
|---|---|
| Grid | **6 reels × 3 rows.** In base game reel 6 is **locked** — it renders as a chain-link fence strip papered with blue "BONUS"/"POLICE" tape and never moves (measured: zero motion energy on reel 6 through all four base spins) `[EXT: @ 00:03.000]` |
| Pay model | **Ways.** Marquee reads "**243 Win ways**" in base (3⁵, reel 6 excluded) `[EXT: @ 00:03.000]`; on the trigger reel 6 unlocks and the marquee counts up to "**729 Win ways**" (3⁶) `[EXT: @ 00:38.350]` |
| Visible mechanics | xWays® (badge); a burning golden **"W" Wild** that fills a whole reel top-to-bottom `[EXT: @ 00:11.433]`; **BONUS scatter** (Union-Jack disc on chain-link with flame base); **Jumping Wild** (golden skull) with red **X2 / X3** multiplier badges in free spins `[EXT: @ 01:28.000]`; a **London-Underground train meter** across the top of the free-spins board carrying carriage cells plus `xWays`, `X3`, `X2` `[EXT: @ 01:28.000]`; **golden picture-frame** win highlight |
| Features (loading card) | 2 BONUS → **RESPIN → RIOT**; 3 BONUS → **ANARCHY FREE SPINS**; 4 BONUS → **CIVIL WAR FREE SPINS** `[EXT: @ 00:00.200]` |
| Bonus buy | Panel "Nolimit Bonus", two tickets: **8 ANARCHY FREE SPINS = 80** and **8 CIVIL WAR FREE SPINS = 238** (× bet) `[EXT: @ 00:23.000]`. Confirmation modal: "Die Gesamtkosten für die aktivierte Funktion werden bei jeder Drehung von Ihrem Guthaben abgezogen." + `AKTIVIEREN` `[EXT: @ 00:24.600]` |
| Max win shown | **"Gewinnen Sie über 15 000x einsatz"** (win over 15,000× stake) `[EXT: @ 00:00.200]` |
| Volatility shown | **VOLATILITY HIGH** with thermometer icon, bottom-right of loading card `[EXT: @ 00:00.200]` |
| RTP shown | **Not shown anywhere in this recording** — see NOT MEASURABLE |
| Bet / balance format | German locale. Bottom-left `EINSATZ 🍒 1.00`; bottom-right `GUTHABEN 🍒 10.000`. Cherry glyph as the coin icon. With a buy active a second line appears above: `GESAMTKOSTEN 🍒 238` `[EXT: @ 00:30.500]`. Win readouts: `GEWINN 60.60` and `GESAMTGEWINN 104.20` `[EXT: @ 01:40.000]` |
| Control bar | Bottom-left cluster: yellow-ringed **speaker** toggle, **coin/bet-size** button; above them a **hamburger menu** and a **star** (favourite). Right side: large circular **spin (↻)** button; beneath it a small **▶ (autoplay)** and **⚡ (turbo)**. A red **⚡ roundel** above the spin button opens the Nolimit Bonus buy. Top-left `DEMO` chip, top-right `Punk Rocker` title chip, bottom-right headset (support) icon. `[EXT: @ 00:03.000]` |
| Capture note | The window crops the very bottom of the UI bar — the EINSATZ/GUTHABEN baseline is clipped. |

---

## Event timeline

| t (s) | event |
|---|---|
| 0.00–2.5 | Loading / feature-preview card, `FORTFAHREN` |
| 3.250 | Base spin 1 — button press |
| 3.283–6.533 | Base spin 1 (cleanest reference spin, no win) |
| 7.233 / 12.433 / 17.400 | Base spins 2, 3, 4 — button presses |
| 10.7–11.4 | Full-reel burning "W" Wild lands on reel 2 |
| 14.783–14.966 | BONUS scatter lands on reel 3 — white blow-out flash |
| 23.415 | Nolimit Bonus panel opens |
| 24.765 → 26.215 | Civil War ticket selected → `AKTIVIEREN` |
| 26.265–36.30 | **Bonus-buy spin with escalating anticipation** |
| 29.0–36.3 | Anticipation: burning column + marquee text scramble |
| 36.898 | Board dims — trigger confirmed |
| 36.90–37.50 | 4× BONUS burn celebration |
| 37.850–38.350 | Ways counter rolls 243 → 729 |
| 38.631–42.581 | **CIVIL WAR intro card** |
| 42.7–47.3 | "Jumping Wild" tutorial modal (`FORTFAHREN`) |
| 47.35–120.5 | 8 Civil War free spins |
| 76.580 | Jumping Wild multiplier strike (green lightning, X3) |
| 88.813–90.9 | Win reveal — gold picture frames |
| 90.996–99.6 | **Big-win banner 1** (skipped by clicks), final 60.60 |
| 112.2–115.3 | Clean 6-reel free spin (reference for FS stagger) |
| 120.528–134.86 | **Big-win banner 2** (uninterrupted), final 43.60 |
| 138.5–141.2 | Final spin, recording ends |

---

## Measurements

### 1. Spin button press → first reel motion

The spin button's graphic swaps state in a single frame; that frame is the press anchor.

| spin | button state change | reel 1 first motion | latency |
|---|---|---|---|
| 1 | 3.2500 | 3.2833 | **33.3 ms** |
| 2 | 7.2333 | 7.2667 | **33.3 ms** |
| 3 | 12.4333 | 12.4500 | **16.7 ms** |
| 4 | 17.4000 | 17.4333 | **33.3 ms** |
| buy | 26.2150 (`AKTIVIEREN`) | 26.2650 | **50.0 ms** |

`[EXT: punk rocker no limit.mp4 @ 00:03.250 / 00:07.233 / 00:12.433 / 00:17.400 / 00:26.215]`

**Press → first motion = 33 ms (2 frames) nominal**, i.e. one frame of button feedback then motion.

### 2. Reel spin-up — there is a wind-up (back-spin)

Measured by normalised cross-correlation of each reel's row-mean luminance profile between consecutive
frames (sub-pixel, parabolic refinement). Sign convention: **+ = content moved down**.

Reel 1, base spin 1 `[EXT: @ 00:03.283 → 00:03.550]`:

| t | Δ px/frame | cumulative |
|---|---|---|
| 3.2833 | −1.76 | −1.8 |
| 3.3000 | −5.46 | −7.2 |
| 3.3167 | −5.67 | −12.9 |
| 3.3500 | −11.25 (33 ms) | −24.1 |
| 3.3833 | −1.02 | **−25.2 ← max back-travel** |
| 3.4167 | +19.86 | −5.3 |
| 3.4500 | +51.43 | +46.1 |
| 3.4833 | +52.03 | +143.3 |
| 3.5000 | +69.02 | +212.3 |
| 3.5167 | +84.67 | +296.9 |
| 3.5333 | +94.97 | +391.9 |
| 3.5500 | **+100.97 ← top speed** | +492.9 |

- **Wind-up: the reel pulls UP 25.2 px before dropping** = **8.5 % of one cell (297 px)**, over
  3.2833 → 3.3833 = **100 ms** `[EXT: @ 00:03.283]`
- Reel 2 identical shape: max back-travel −26.5 px (8.9 % cell) at 3.4500, reverses 3.4667
  `[EXT: @ 00:03.450]`
- **Top speed 6060 px/s = 20.4 symbols/s = 101 px/frame = 0.34 cell/frame** (plateau values
  6038–6072 px/s across 12 consecutive frames) `[EXT: @ 00:03.550 → 00:03.750]`
- **Spin-up duration (first motion → ≥95 % top speed): 266.7 ms** on reel 1 (3.2833→3.5500) and
  **266.7 ms** on reel 2 (3.3833→3.6500) — identical `[EXT: @ 00:03.283 / 00:03.383]`

**Motion blur: yes, heavy.** At top speed the symbol art is completely illegible; only the per-cell
background colour block survives as a vertical smear, and cell boundaries stay resolvable, so the blur
length is ≥ symbol height but < one cell pitch `[EXT: @ 00:04.400 → 00:04.516]`.

### 3. Start stagger

| spin | R1→R2 | R2→R3 | R3→R4 | R4→R5 | mean |
|---|---|---|---|---|---|
| 1 `[EXT: @ 00:03.283]` | 100.0 | 66.7 | 100.0 | 83.3 | **87.5 ms** |
| 4 `[EXT: @ 00:17.433]` | 83.4 | 83.3 | 100.0 | 83.3 | **87.5 ms** |

Nominal value is **83.3 ms (5 frames at 60 fps)**; the 66.7/100.0 alternation is 16.7 ms sampling jitter
around it. Total R1→R5 start spread 350 ms.

### 4. Deceleration, overshoot and settle

Reel 1, base spin 1, deceleration `[EXT: @ 00:04.817 → 00:04.900]`: 6060 px/s at 4.8167 → 3872 px/s at
4.8667 → 1134 px/s at 4.8833 → reverses at 4.9000. **Brake takes ~70–85 ms** (one 33.3 ms gap at 4.850
straddles this, so ±17 ms).

**Every reel overshoots below its target by the same amount, then springs back.** Peak overshoot and
settle, base spin 1:

| reel | peak overshoot | as fraction of 297 px cell | at t | counter-bounce (above rest) | settled (\|shift\| < 0.5 px) | peak → settled |
|---|---|---|---|---|---|---|
| 1 | +35.89 px | **12.1 %** | 4.8833 | −1.69 px @ 4.9667 | 5.0333 | **150.0 ms** |
| 2 | +35.72 px | **12.0 %** | 5.2667 | −1.77 px @ 5.3500 | 5.4167 | **150.0 ms** |
| 3 | +35.74 px | **12.0 %** | 5.6500 | −0.67 px @ 5.7333 | 5.8000 | **150.0 ms** |
| 4 | +35.83 px | **12.1 %** | 6.0167 | −3.18 px @ 6.1000 | 6.1667 | **150.0 ms** |
| 5 | +35.91 px | **12.1 %** | 6.3833 | −1.46 px @ 6.4667 | 6.5333 | **150.0 ms** |

`[EXT: punk rocker no limit.mp4 @ 00:04.883 / 00:05.267 / 00:05.650 / 00:06.017 / 00:06.383]`

Reel 1 in the bonus-buy spin behaves identically: peak +35.24 px @ 27.7983, settled 27.9483 →
**150.0 ms** `[EXT: @ 00:27.798]`.

**Bounce model.** One large overshoot then one small reversal, i.e. a heavily damped spring:
- amplitude ratio between successive half-cycles ≈ 3.18 / 35.83 = **0.089** (reel 4)
- half-period = 6.1000 − 6.0167 = **83.3 ms** → full period 167 ms ≈ **6 Hz**
- implied damping ratio ζ ≈ **0.6**
- **settle time is a flat 150 ms from peak overshoot on all reels, all contexts measured**

**No squash/stretch.** Symbols keep constant height and width through the landing; the overshoot is a
whole-strip translation, not a per-symbol deformation `[EXT: @ 00:04.850 → 00:05.133]`.

### 5. Stop stagger

Using peak-overshoot ("slam") as the arrival anchor. Base spin 1 `[EXT: @ 00:04.883 → 00:06.383]`:

| gap | ms |
|---|---|
| R1→R2 | 383.3 |
| R2→R3 | 383.4 |
| R3→R4 | 366.6 |
| R4→R5 | 366.7 |
| **mean** | **375.0 ms** |

Free spins, clean 6-reel spin `[EXT: @ 01:53.395 → 01:55.178]` (arrival = last high-motion frame − 66.7 ms,
a conversion validated to the frame against spin 1):

| gap | ms |
|---|---|
| R1→R2 | 366.7 |
| R2→R3 | 366.6 |
| R3→R4 | 366.7 |
| R4→R5 | 316.6 |
| R5→R6 | 366.7 |
| **mean** | **356.7 ms** |

Free-spin stagger is the same nominal value as base within sampling error, with one 316.6 ms gap I cannot
explain from the frames.

### 6. Total base spin cycle

`[EXT: punk rocker no limit.mp4 @ 00:03.250 → 00:06.533]`

| phase | ms |
|---|---|
| press → reel 1 first motion | 33 |
| wind-up (back-spin) | 100 |
| accelerate to top speed | 167 |
| reel 1 constant-speed spin | ~1267 |
| reel 1 brake | ~70 |
| reel 1 slam → settled | 150 |
| **reel 1 total (first motion → settled)** | **1750** |
| reel-5 arrival lag behind reel 1 | 1500 |
| **press → board fully settled** | **3283** |

Reel-1 first motion → reel-1 slam = **1600 ms**; reel-5 first motion → reel-5 slam = **2750 ms**.

**Turbo: never engaged in this recording.** The ⚡ button is present but all four base spins run the
identical 3.28 s cycle, so no turbo timing exists to report.

### 7. Scatter landing flash

BONUS lands on reel 3, base spin 3 `[EXT: @ 00:14.783 → 00:14.966]`:

| t | state |
|---|---|
| 14.7833 | symbol resolving, white rim appears |
| 14.8000 | **cell blows out to pure white** (peak) |
| 14.8833 | red "BONUS" text legible through the wash |
| 14.9667 | fully normal |

**White flash: onset 14.783, peak 14.800 (17 ms rise), decay to normal 166 ms, total ~183 ms.**

### 8. Anticipation

Only one anticipation sequence occurs in the recording: the **bonus-buy Civil War spin** (guaranteed
4 scatters), so this is the maximal case, not a random base-game teaser.

**What triggers it:** BONUS scatters accumulating. Reels 2 and 3 land scatters, and each subsequent reel
is held progressively longer.

Reel arrival times `[EXT: @ 00:27.798 → 00:36.300]`:

| reel | arrival | gap from previous | ratio vs 375 ms baseline | added hold |
|---|---|---|---|---|
| 1 | 27.798 (measured, peak overshoot) | — | — | — |
| 2 | 28.315 | **517 ms** | **1.38×** | +142 ms |
| 3 | 29.248 | **933 ms** | **2.49×** | +558 ms |
| 4 | ~32.73 (measured from recoil profile) | **3482 ms** | **9.29×** | +3107 ms |
| 5 | ~36.15 (settled 36.30 ±30 ms, visual) | **3420 ms** | **9.12×** | +3045 ms |

- **Four reels chain** (2, 3, 4, 5).
- **The effect escalates reel over reel and then plateaus:** ×1.38 → ×2.49 → ×9.29 → ×9.12. Reels 4 and 5
  are held for essentially the same very long time rather than reel 5 exceeding reel 4.
- Reel 5's arrival is the least precise number here (±30 ms) because the flame overlay defeats
  correlation tracking; it is taken from a 50 ms-sampled visual tile where the reel is already static at
  36.300 `[EXT: @ 00:36.300]`.

**Anticipated-reel speed: NOT measurable in this recording.** The anticipation renders a full-column
opaque fire effect over the reel. The fire's own luminance gradient dominates the row-mean profile
(normalised cross-correlation drops to 0.25–0.35), so frame-to-frame displacement of the symbol strip
behind it cannot be recovered. I can state the *hold duration* precisely and the *speed* not at all.

### 9. Anticipation visuals

`[EXT: punk rocker no limit.mp4 @ 00:29.400 → 00:36.300]`

- **The anticipated reel is set on fire.** A full-column flame effect burns up the reel, white-hot at the
  base, with visible embers. It replaces the reel background entirely.
- **The ways marquee glitches its own text.** The green header normally reads "243 Win ways". During
  anticipation it flips intermittently to a scrambled punctuation string, and **the scramble grows with
  the anticipation level**:
  - `!??!!!!???` — 10 glyphs, flanked by 3 green lightning bolts each side, at 30.500 `[EXT: @ 00:30.500]`
  - `!?!!??!!???!!?!!!!!!?!` — 22 glyphs, bolts gone (text now fills the bar), at 34.200 `[EXT: @ 00:34.200]`
  - It alternates back to the literal "243 Win ways" between glitches (observed clean at 30.900, 31.400,
    31.900, 32.400, 35.400, 35.900, 36.400).
- **The locked reel 6 arms.** It gains a lit white/gold border that reels 1–5 do not have, and golden
  skulls are progressively revealed behind the chain-link/BONUS tape as the anticipation builds
  `[EXT: @ 00:30.500 vs 00:34.200]`.
- **Marquee pulse period: not measurable.** The glitch is a text swap on an already-lit green bar, not a
  brightness pulse, so there is no periodic photometric signal to time. The only measurable periodic
  lighting in the recording is the intro card's police strobe (§13).

### 10. Feature trigger — freeze, flash, transition

`[EXT: punk rocker no limit.mp4 @ 00:36.300 → 00:38.550]`

| t | event | Δ |
|---|---|---|
| ~36.300 | last (4th) BONUS settles on reel 5 | — |
| **36.8983** | **board dims in a single frame** — mean board luma 76.79 → 60.82 (**−21 %**) | **+598 ms hold after the last scatter settles** |
| 36.90 → 37.50 | all four BONUS symbols outlined in burning fire, background held dim | 600 ms |
| 37.55 | board luma back to normal (71.6, a permanent −7 % vs the pre-trigger 76.8) | |
| **37.850** | ways counter starts rolling 243 → 729 | |
| **38.350** | counter reaches 729 | **500 ms roll** |
| 37.90 → 38.55 | reel 6 unlock animation — a white glowing figure descends the column revealing the golden skulls | 650 ms |

**Ways roll-up curve** (50 ms samples, `[EXT: @ 00:37.850 → 00:38.350]`):

`243 → 335 → 416 → 491 → 553 → 608 → 651 → 685 → 710 → 724 → 729`

per-step deltas `92, 81, 75, 62, 55, 43, 34, 25, 14, 5` — **monotonically decreasing: pure ease-out, no
acceleration phase.**

### 11. Feature intro card — CIVIL WAR

`[EXT: punk rocker no limit.mp4 @ 00:38.631 → 00:42.581]`

| t | element | duration |
|---|---|---|
| 38.631 | first blue police-light glow (entrance begins) | — |
| 38.715 | bus fades in, sub-scale, moving | |
| **38.798** | bus reaches final scale/position | **167 ms** from entrance start |
| 38.915 → 39.031 | "CIVIL WAR" title fades in | **116 ms** |
| 39.065 | flames ignite along the top of the bus | |
| 39.181 → 39.281 | green spin count "8" + "FREE SPINS" strip fade in | **100 ms** |
| **39.281** | card fully assembled | **entrance total 650 ms** |
| 39.281 → 42.398 | hold (police strobe running, free-spins board already built behind the card) | **hold 3117 ms** |
| **42.398 → 42.581** | card cross-fades out | **exit 183 ms** |
| | **total card lifetime** | **3950 ms** |

**Police strobe.** Measured from U/V chroma peaks on the left light `[EXT: @ 00:40.332 → 00:42.465]`:

blue peaks at **40.3317, 40.8650, 41.3983, 41.9317, 42.4650**
→ intervals 533.3, 533.3, 533.4, 533.3 ms

- **Period = 533.3 ms (1.875 Hz), stable to ±0.1 ms over 5 cycles**
- Within each cycle: **blue** flash, then **red** at +116.6 ms and again at +200 ms, then 333 ms dark
- Colours measured as U≈137–139 (blue) and V≈165–177 (red)

After the card, a first-time **"Jumping Wild" tutorial modal** appears listing the multiplier values
`X2, X3, X5, X10, X15, X25` with a `FORTFAHREN` button; free spins begin at ~47.35 once dismissed
`[EXT: @ 00:44.000]`. This is a one-off explainer, not part of the loop.

### 12. Win reveal

`[EXT: punk rocker no limit.mp4 @ 01:28.813 → 01:30.900]`

| t | event |
|---|---|
| 88.7967 | board normal |
| **88.8133** | **board dims in a single frame** (non-winning cells darken) |
| 88.830 → **88.980** | golden ornate **picture frames** draw in around every winning cell |
| 88.980 → 90.900+ | frames held, completely static |

- **All connections are revealed simultaneously.** Every framed cell appears in the same 150 ms window;
  there is no per-connection sequencing and therefore **no inter-connection gap**.
- **Per-connection duration: N/A — the frames persist** for the whole win presentation (≥2.1 s observed
  before the big-win banner took over) rather than cycling.
- **Frame draw-in: 150 ms.** Dim step: 1 frame (≤16.7 ms).

### 13. Win-tier banners

Three tiers observed, all keyed to the running counter value against **bet = 1.00**:

| tier | art | background | threshold |
|---|---|---|---|
| 1 | **LONDON CALLING** — guardsman skull with pistol | blue sky | from 0 up to **25× bet** |
| 2 | **KEEP CALM, MO-FUN** — punk portrait | green | **25× → 50× bet** |
| 3 | **POLICE …back** — skull in police helmet | red | **50× bet and above** |

Tier switches measured by chroma classification of the banner background
`[EXT: @ 01:31.030 / 01:36.447 / 01:38.380 and 02:00.528 / 02:06.895]`:

| roll-up | blue from | green from | red from |
|---|---|---|---|
| 1 (final 60.60) | 91.0300 | 96.4467 | 98.3800 |
| 2 (final 43.60) | 120.5283 | 126.8950 | — (never reached) |

**The upgrade lands exactly on the threshold value.** On the upgrade frame the counter reads exactly
`25.00` `[EXT: @ 01:36.416]` and exactly `50.00` `[EXT: @ 01:38.366]` — the tier boundary is a hard cut at
the round number, not a fade at an arbitrary value.

**Banner entrance** (roll-up 1, `[EXT: @ 01:30.996 → 01:32.550]`):

| t | element | Δ |
|---|---|---|
| 90.996 | fire/smoke sweep rises from the bottom of the board | 0 |
| 91.030 | blue background wipes in from the top; board dissolving | +34 ms |
| 91.13 | background fully in | +134 ms |
| 91.10 → 91.45 | character rises into frame | 350 ms |
| 91.513 → 91.60 | "LONDON" title fades in | ~87 ms |
| **92.550** | counter appears at `0.00` | **+1554 ms after transition start** |

**Banner exit:** counter frozen at final value from 99.033; board visible behind from 99.116; fully
restored by ~99.60 → **exit ≈ 570 ms** `[EXT: @ 01:39.033 → 01:39.600]`. Banner 2 exits 134.86 → ~135.2.

### 14. Roll-up counter — curve shape

**This is the most detailed measurement in the file.** The counter is an odometer of individually
rolling digits (each digit visibly motion-blurs while changing) `[EXT: @ 01:34.000]`.

#### Uninterrupted roll-up (banner 2, final 43.60) — the true curve

333 ms samples `[EXT: punk rocker no limit.mp4 @ 02:01.933 → 02:14.600]`:

**Tier 1 (blue, 0 → 25.00, duration 5000 ms):**

| t | value | Δ/333 ms |
|---|---|---|
| 121.933 | 0.00 | — |
| 122.266 | 0.22 | 0.22 |
| 122.600 | 0.89 | 0.67 |
| 122.933 | 2.00 | 1.11 |
| 123.266 | 3.56 | 1.56 |
| 123.600 | 5.56 | 2.00 |
| 123.933 | 7.87 | 2.31 |
| 124.266 | 10.90 | 3.03 |
| **124.600** | **14.11** | **3.21 ← peak rate** |
| 124.933 | 17.00 | 2.89 |
| 125.266 | 19.45 | 2.45 |
| 125.600 | 21.36 | 1.91 |
| 125.933 | 23.00 | 1.64 |
| 126.266 | 24.12 | 1.12 |
| 126.600 | 24.78 | 0.66 |
| **126.933** | **25.00** | 0.22 |

**Tier 2 (green, 25.00 → 43.60, duration 7667 ms):**

| t | value | Δ/333 ms |
|---|---|---|
| 126.933 | 25.00 | — |
| 127.600 | 25.26 | 0.20 |
| 128.266 | 26.12 | 0.50 |
| 128.933 | 27.56 | 0.80 |
| 129.600 | 29.58 | 1.08 |
| 130.266 | 32.20 | 1.38 |
| **130.600** | **33.73** | **1.61 ← peak rate** |
| 131.266 | 36.82 | 1.48 |
| 131.933 | 39.35 | 1.19 |
| 132.600 | 41.29 | 0.89 |
| 133.266 | 42.65 | 0.61 |
| 133.933 | 43.41 | 0.31 |
| **134.600** | **43.60** | 0.03 |

**Curve shape: symmetric accelerate-then-decelerate (ease-in-out).** In both segments the peak rate falls
at the temporal midpoint of the segment (tier 1: peak at 124.60, midpoint of 121.93–126.93 = 124.43;
tier 2: peak at 130.60, midpoint of 126.93–134.60 = 130.77) and the value decelerates cleanly into the
exact tier boundary. It is *not* linear and *not* pure ease-out.

**Peak rates: 9.6 ×bet/s in tier 1, 4.83 ×bet/s in tier 2.** Tier 1 covers 25× in 5.0 s; tier 2 covers
18.6× in 7.67 s — **the roll-up gets slower as the tier rises**, roughly halving in rate per tier.

#### Click-skipped roll-up (banner 1, final 60.60) — and what a skip does

83 ms samples `[EXT: @ 01:32.550 → 01:39.033]`. The blue-tier ease-in-out is identical in shape
(0.01, 0.05, 0.07, 0.09, 0.13 … rising to a peak Δ of 0.83/83.3 ms = **9.96 ×bet/s at 95.083**, then
falling to 0.42) — but it is **cut short three times**:

| what happened | last counted value | jumps to | at t |
|---|---|---|---|
| skip 1 | 22.04 @ 96.333 | **25.00** (tier-1 ceiling) | 96.416 |
| skip 2 | 28.15 @ 98.283 | **50.00** (tier-2 ceiling) | 98.366 |
| skip 3 | 50.09 @ 98.950 | **60.60** (final total) | 99.033 |

Resulting segment durations 3866 / 1950 / 667 ms versus banner 2's uninterrupted 5000 / 7667 ms.

**A skip advances the counter to the next tier threshold, not straight to the total.** Only when the
current tier is the last one does it jump to the final value. This is a genuinely distinctive behaviour.

### 15. Multiplier events — Jumping Wild

`[EXT: punk rocker no limit.mp4 @ 01:16.580 → 01:17.096]`

| t | event | Δ |
|---|---|---|
| 76.580 | **green lightning bolt** strikes down the full reel column | 0 |
| 76.596 | **white impact burst** at the target cell (peak white) | +17 ms |
| 76.630 → 76.696 | burst decays, "x3" badge ghosting in | |
| **76.713** | wild + `X3` badge fully readable | **+117 ms from impact** |
| 76.713 → 77.096 | green/yellow smoke clears | ~380 ms |
| | **total appearance event** | **~516 ms** |

- **Colour by value: no.** Both observed badges (`X2` and `X3`) use the identical red rounded-rect chip
  with white text `[EXT: @ 01:28.000]`. The top meter renders `X3` and `X2` in the same red boxes.
  Values X5/X10/X15/X25 are listed on the tutorial card but never land in this recording, so I cannot say
  whether they recolour.
- **Multiplied vs plain wilds are distinguished by halo, not badge colour:** a wild carrying a
  multiplier has a **red radial glow**; a plain Jumping Wild has a **blue/steel halo** `[EXT: @ 01:28.000]`.
- **Appearance punch (scale factor): not measurable** — the wild materialises inside an opaque white
  blow-out, so no intermediate scale can be read.
- **Collect/apply travel: does not occur.** The multipliers stay on their symbols and on the top meter;
  no fly-to-counter animation appears in this recording.

---

## Audio

Source: 48 kHz stereo. **The capture is recorded very low** — full-file peak block RMS is −37 dBFS and the
quiet floor is −102 dB in the 9–16 kHz band. All levels below are as-captured, not normalised.

### Capture A/V sync offset — established first, because everything else depends on it

Four independent events where audio and picture must be simultaneous:

| event | audio | video | offset |
|---|---|---|---|
| bonus-menu open click | 23.360 | 23.415 | −55 ms |
| ticket-select click | 24.720 | 24.765 | −45 ms |
| scatter-celebration stinger | 36.840 | 36.898 (board dim) | −58 ms |
| big-win banner stinger | 90.940 | 90.996 (fire sweep) | −56 ms |

`[EXT: punk rocker no limit.mp4 @ 00:23.360 / 00:24.720 / 00:36.840 / 01:30.940]`

**The recording carries a constant ≈ −55 ms A/V offset (audio ahead of picture).** Raw offsets below are
reported as measured, with the sync-corrected value alongside.

### Reel-stop clicks

Isolated in the 9–16 kHz band (verified against an idle window: during the bonus menu 23.0–25.0 the band
sits flat at −102 dB with only the two UI clicks, so the periodic bursts during a spin are genuinely reel
sounds and not a music pulse) `[EXT: @ 00:23.000 → 00:25.000]`.

Base spin 1 click peaks `[EXT: @ 00:04.780 → 00:06.290]`:

| reel | audio click | visual slam | raw offset | sync-corrected |
|---|---|---|---|---|
| 1 | 4.780 | 4.8833 | −103 ms | −48 ms |
| 2 | 5.170 | 5.2667 | −97 ms | −42 ms |
| 3 | 5.550 | 5.6500 | −100 ms | −45 ms |
| 4 | 5.910 | 6.0167 | −107 ms | −52 ms |
| 5 | 6.290 | 6.3833 | −93 ms | −38 ms |

Audio click spacing 390 / 380 / 360 / 380 ms → **mean 377.5 ms**, matching the 375.0 ms visual stagger.

Free spins, 6-reel spin `[EXT: @ 01:53.640 → 01:55.080]`: clicks at 113.640, 114.030, 114.390, 114.710,
115.080 → raw offsets −122, −98, −105, −102, −98 ms, **mean −105 ms**. Same behaviour as base.

**Interpretation: the click fires ~45 ms before the visual slam — that is, at the moment the reel starts
braking, not when it hits the stop.** Reel 1's brake begins at 4.8167 and the sync-corrected click lands
at ~4.835, 18 ms into the brake `[EXT: @ 00:04.817]`.

### Reel-stop pitch ladder — there is none

Spectral peak of each reel-stop click (2–9 kHz band, 90 ms window, 131072-point FFT)
`[EXT: @ 00:04.762 → 00:06.272]`:

| reel | dominant frequency |
|---|---|
| 1 | 5382.6 Hz |
| 2 | 5387.7 Hz |
| 3 | 5391.7 Hz |
| 4 | 5391.0 Hz |
| 5 | 5388.1 Hz |

**Total spread 9.1 Hz = 0.17 % = ~3 cents.** That is far below a semitone and within FFT/window noise.
**Punk Rocker does not rise the reel-stop pitch reel over reel — it plays the same sample at the same
pitch five (six) times.** This is a deliberate negative finding, not a failed measurement.

### Anticipation audio

`[EXT: punk rocker no limit.mp4 @ 00:29.050 → 00:36.350]`

- **Type: a sustained broadband bed, not a pitched riser and not a siren.**
- **Duration: 29.05 → 36.35 = 7300 ms.**
- **Level: ≈ −45.5 dBFS RMS, about +4.5 dB above the normal spin bed** (a normal spin measures
  −49.97 dB at 4.0–6.0 s) `[EXT: @ 00:04.000 vs 00:31.000]`.
- **No upward sweep.** Spectral centroid sampled every 250 ms across the whole anticipation stays in a
  1284–1976 Hz band with no trend (1386 @ 30.00, 1617 @ 31.00, 1284 @ 32.00, 1575 @ 33.00, 1595 @ 34.00,
  1567 @ 35.00, 1883 @ 36.00). Dominant peak wanders 176–435 Hz with no ladder.
- **How it resolves:** into a trigger stinger at 36.840 (audio) / 36.898 (board dim), then the level
  drops into a lull (below).

### Lull before the reveal

`[EXT: punk rocker no limit.mp4 @ 01:30.250 → 01:30.940]`, 50 ms RMS:

| t | level |
|---|---|
| 90.100 | −44.59 dB |
| 90.250 | −57.04 dB |
| 90.350 | −57.48 dB |
| 90.550 | −52.54 dB |
| 90.750 | −49.99 dB |
| 90.900 | −50.70 dB |
| **90.950** | **−40.76 dB ← banner stinger** |

**A 690 ms lull (90.25 → 90.94) at ≈ −53 dB, about 9 dB below the preceding win presentation, ending
exactly on the banner stinger.** Sync-corrected it runs 90.31 → 91.00 in picture time, terminating on the
90.996 fire sweep — the lull ends on the frame the transition starts.

A shorter dip also precedes the ways roll-up: 37.150 → 37.600 sits at −49.5 to −51.9 dB against −43 to
−48 dB either side, a **450 ms, ~4 dB dip** `[EXT: @ 00:37.150 → 00:37.600]`.

**However, this is not consistent.** The second big-win banner has no lull at all: 119.2 → 120.9 stays
between −37 and −48 dB with no dip `[EXT: @ 01:59.200 → 02:00.900]`. One instance measured, one
counter-example — I would not build a rule from this.

### Music ducking — not measurable

There is no separable music bed in this capture. Base-game idle (12.0–13.0: −50.74, −49.88 dB), base-game
spinning (4.0–6.0: −49.97, −49.96 dB) and between-spin dead time all sit at **−50 ± 1 dB**, at the
recording's noise floor. With no measurable music level, a duck under wins cannot be quantified.

### Recording defect — audio dropouts

Four intervals drop to digital silence (−87 dB) and return abruptly:

| interval | duration | level |
|---|---|---|
| ≈107.0 – 108.2 | 1.2 s | −86 to −87 dB |
| ≈109.6 – 110.9 | 1.3 s | −83 dB |
| ≈134.0 – 135.4 | 1.4 s | −87 dB |
| ≈137.6 – 138.8 | 1.2 s | −71 dB |

`[EXT: punk rocker no limit.mp4 @ 01:47.000 / 01:50.000 / 02:14.000 / 02:18.000]`

These are **capture artifacts, not designed silence** — they last 1.2–1.4 s, occur mid-free-spin with no
corresponding visual beat, and cut in mid-sound (133.9 reads −60 dB, 134.0 reads −87.6 dB). Do not model
them.

---

## What this game does that a naive implementation would not

1. **The reel winds up backwards before it drops.** 25 px (8.5 % of a cell) upward over 100 ms, then
   reverses. A naive reel accelerates straight down from rest. This is the single cheapest thing to add
   and the most obviously missing when it is absent.

2. **Every reel overshoots by exactly the same 12.1 % of a cell and settles in exactly 150 ms.** Not
   randomised, not tuned per reel, not scaled by reel index. Five reels in base and the same value in the
   bonus-buy spin: 35.24–35.91 px on a 297 px cell, settle 150.0 ms every time. There is one visible
   counter-bounce of 1.5–3.2 px at +83 ms (≈6 Hz, ζ≈0.6) and then it is done.

3. **The start stagger and the stop stagger are wildly different numbers.** Reels start 83 ms apart and
   stop 375 ms apart — a 4.5× ratio. Naive implementations use one stagger constant for both and the
   spin-up looks sluggish while the stop looks rushed.

4. **The reel-stop sound fires at brake onset, ~45 ms before the visual slam.** Not on the settle frame,
   not on the slam frame. The ear hears the reel commit to stopping before the eye sees it land.

5. **There is deliberately no reel-stop pitch ladder.** Five identical clicks, spread 3 cents. Many
   studios rise the pitch per reel; this one does not, and its anticipation is carried entirely by
   *duration* and *visuals* instead of pitch.

6. **Anticipation is a hold, not a slowdown — and it is enormous.** Reels 4 and 5 are held 3.4–3.5 s
   each, 9× the normal 375 ms gap, on a spin whose first three reels stopped in under 1.5 s. The
   escalation runs ×1.38 → ×2.49 → ×9.29 and then plateaus rather than continuing to climb.

7. **The header marquee glitches its own copy, and the glitch grows.** "243 Win ways" degrades into a
   scrambled punctuation string that is 10 glyphs long at low tension and 22 glyphs long at high tension,
   flickering back to the real text in between. The escalation is encoded in the *length of the garbage*.

8. **The roll-up counter is an odometer of individually rolling digits**, each digit motion-blurring
   while it changes, rather than a text field being reassigned.

9. **The roll-up is a symmetric ease-in-out per tier, and each tier is slower than the last.** Peak rate
   9.6 ×bet/s in tier 1 and 4.83 ×bet/s in tier 2, with the peak landing exactly at the segment midpoint
   and the value decelerating cleanly into the round threshold number.

10. **Clicking to skip advances one tier, not to the end.** 22.04 → 25.00, then 28.15 → 50.00, then
    50.09 → 60.60. Each impatient click buys exactly the next banner upgrade. A naive skip dumps straight
    to the total and throws away every tier celebration.

11. **The banner upgrades land on the exact threshold value.** The counter reads precisely `25.00` and
    precisely `50.00` on the upgrade frames — the tier change is a hard cut at a round number, so the
    player always sees the milestone.

12. **The win highlight is a gold ornate picture frame, drawn on every winning cell simultaneously in
    150 ms, and then left alone.** No sequencing, no cycling, no per-connection dwell. The board dims in
    a single frame first, then the frames appear.

13. **Reel 6 is a locked prop that becomes a real reel.** In base it is a static chain-link fence with
    police tape and contributes zero ways (243 = 3⁵). On the trigger it unlocks, the ways counter
    ease-outs 243 → 729 over 500 ms, and a character animates down the column revealing what was behind
    the fence. The ways count is diegetic, not a label.

14. **The intro card's police strobe runs at a locked 533.3 ms period** — 1.875 Hz, stable to ±0.1 ms
    over five cycles, with a blue flash and two red flashes inside each cycle at +117 ms and +200 ms.

15. **The free-spins board is built behind the intro card before the card leaves.** The card cross-fades
    out over 183 ms onto an already-populated board, so there is no dead frame between the card and play.

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "source": {
    "file": "C:\\Users\\noski\\Desktop\\SLOT REF CORPUS\\ways\\punk rocker no limit.mp4",
    "game": "Punk Rocker",
    "studio": "Nolimit City",
    "studio_confirmed_on_screen": true,
    "duration_s": 141.210,
    "container_r_frame_rate": "60/1",
    "real_avg_frame_rate": 56.11,
    "timebase": "1/600",
    "pts_grid": "1/60 with 531 dropped slots",
    "resolution_limit_ms_typical": 16.7,
    "resolution_limit_ms_worst": 33.3,
    "video_size": [2114, 1178]
  },

  "spec": {
    "reels": 6,
    "rows": 3,
    "reel6_locked_in_base": true,
    "pay_model": "ways",
    "ways_base": 243,
    "ways_feature": 729,
    "cell_pitch_px": 297,
    "reel_pitch_px": 191,
    "max_win_x": 15000,
    "max_win_label": "Gewinnen Sie ueber 15 000x einsatz",
    "volatility_label": "HIGH",
    "rtp_shown": null,
    "bet_in_recording": 1.00,
    "currency_format": "EINSATZ 1.00 / GUTHABEN 10.000 (de-DE, cherry coin glyph)",
    "bonus_buy": [
      { "name": "ANARCHY FREE SPINS", "spins": 8, "cost_x_bet": 80 },
      { "name": "CIVIL WAR FREE SPINS", "spins": 8, "cost_x_bet": 238 }
    ],
    "scatter_triggers": { "2": "RESPIN/RIOT", "3": "ANARCHY FREE SPINS", "4": "CIVIL WAR FREE SPINS" }
  },

  "spin": {
    "press_to_first_motion_ms": 33,
    "windup_enabled": true,
    "windup_direction": "up",
    "windup_amplitude_px": 25.2,
    "windup_amplitude_cells": 0.085,
    "windup_duration_ms": 100,
    "spinup_to_top_speed_ms": 267,
    "top_speed_px_per_s": 6060,
    "top_speed_cells_per_s": 20.4,
    "top_speed_px_per_frame_60": 101,
    "motion_blur": true,
    "motion_blur_symbol_art_legible": false,
    "start_stagger_ms": 83.3,
    "start_stagger_measured_mean_ms": 87.5,
    "brake_duration_ms": 75,
    "overshoot_px": 35.8,
    "overshoot_cells": 0.121,
    "overshoot_direction": "past target, downward",
    "counter_bounce_px": 2.0,
    "counter_bounce_cells": 0.007,
    "bounce_half_period_ms": 83.3,
    "bounce_frequency_hz": 6.0,
    "bounce_damping_ratio": 0.6,
    "settle_ms_from_overshoot_peak": 150,
    "stop_stagger_ms_base": 375.0,
    "stop_stagger_ms_freespins": 356.7,
    "reel1_first_motion_to_slam_ms": 1600,
    "total_cycle_press_to_settled_ms": 3283,
    "symbol_landing_squash_stretch": false,
    "turbo_observed": false
  },

  "scatter_land": {
    "flash_onset_to_peak_ms": 17,
    "flash_decay_ms": 166,
    "flash_total_ms": 183,
    "flash_colour": "white blow-out, full cell"
  },

  "anticipation": {
    "occurrences_in_recording": 1,
    "context": "bonus-buy Civil War spin (guaranteed 4 scatters)",
    "baseline_stop_gap_ms": 375,
    "reel_gaps_ms": [517, 933, 3482, 3420],
    "reel_ratio_vs_baseline": [1.38, 2.49, 9.29, 9.12],
    "added_hold_ms": [142, 558, 3107, 3045],
    "reels_chained": 4,
    "escalates": true,
    "escalation_shape": "monotonic to reel 4 then plateau at reel 5",
    "anticipated_reel_speed_ratio": null,
    "visual_reel_effect": "full-column fire overlay, white-hot at base",
    "visual_marquee_effect": "ways text scrambles to punctuation string",
    "marquee_scramble_length_low": 10,
    "marquee_scramble_length_high": 22,
    "marquee_flanking_bolts_low_tension": true,
    "marquee_pulse_period_ms": null,
    "bonus_reel_border_lit": true
  },

  "trigger": {
    "last_scatter_settle_to_board_dim_ms": 598,
    "board_dim_step_frames": 1,
    "board_dim_luma_ratio": 0.79,
    "scatter_burn_celebration_ms": 600,
    "ways_rollup_start_after_dim_ms": 952,
    "ways_rollup_duration_ms": 500,
    "ways_rollup_curve": "ease-out",
    "ways_rollup_samples_50ms": [243, 335, 416, 491, 553, 608, 651, 685, 710, 724, 729],
    "reel6_unlock_animation_ms": 650
  },

  "intro_card": {
    "name": "CIVIL WAR",
    "entrance_first_element_ms": 0,
    "hero_settle_ms": 167,
    "title_fade_in_ms": 116,
    "spincount_fade_in_ms": 100,
    "entrance_total_ms": 650,
    "hold_ms": 3117,
    "exit_ms": 183,
    "lifetime_ms": 3950,
    "board_prebuilt_behind_card": true,
    "strobe_period_ms": 533.3,
    "strobe_frequency_hz": 1.875,
    "strobe_sequence": ["blue @ 0", "red @ +117", "red @ +200", "dark @ +333"],
    "strobe_colours": ["blue", "red"]
  },

  "win_reveal": {
    "mode": "all_at_once",
    "board_dim_step_frames": 1,
    "highlight_draw_in_ms": 150,
    "highlight_style": "gold ornate picture frame per winning cell",
    "per_connection_duration_ms": null,
    "gap_between_connections_ms": null,
    "highlight_persists": true,
    "highlight_persist_observed_ms": 2100
  },

  "rollup": {
    "counter_style": "odometer, per-digit rolling with motion blur",
    "banner_to_counter_lead_in_ms": [1554, 1405],
    "curve": "ease_in_out_symmetric_per_tier",
    "tier1_range_x_bet": [0, 25],
    "tier1_duration_ms": 5000,
    "tier1_peak_rate_x_bet_per_s": 9.6,
    "tier2_range_x_bet": [25, 50],
    "tier2_duration_to_43_6_ms": 7667,
    "tier2_peak_rate_x_bet_per_s": 4.83,
    "rate_falls_per_tier": true,
    "lands_exactly_on_threshold": true,
    "skip_behaviour": "advances to next tier threshold, not to final total",
    "skip_final_tier_behaviour": "jumps to final total",
    "samples_tier1_333ms": [0.00,0.22,0.89,2.00,3.56,5.56,7.87,10.90,14.11,17.00,19.45,21.36,23.00,24.12,24.78,25.00],
    "samples_tier2_667ms": [25.00,25.26,26.12,27.56,29.58,32.20,36.82,39.35,41.29,42.65,43.41,43.60]
  },

  "win_tiers": [
    { "name": "LONDON CALLING", "colour": "blue",  "from_x_bet": 0,  "to_x_bet": 25 },
    { "name": "KEEP CALM MO-FUN", "colour": "green", "from_x_bet": 25, "to_x_bet": 50 },
    { "name": "POLICE ...BACK", "colour": "red",   "from_x_bet": 50, "to_x_bet": null }
  ],

  "banner": {
    "transition_in_start_to_background_in_ms": 134,
    "hero_rise_ms": 350,
    "title_fade_in_ms": 87,
    "transition_to_counter_ms": 1554,
    "exit_ms": 570,
    "upgrade_is_hard_cut": true
  },

  "multiplier": {
    "name": "Jumping Wild",
    "spawn_effect": "green lightning bolt down the full column",
    "impact_flash_ms": 17,
    "impact_to_badge_readable_ms": 117,
    "smoke_clear_ms": 380,
    "total_event_ms": 516,
    "badge_style": "red rounded rect, white text, top-left of symbol",
    "badge_colour_varies_by_value": false,
    "values_listed_on_tutorial": [2, 3, 5, 10, 15, 25],
    "values_observed": [2, 3],
    "multiplied_wild_halo": "red radial glow",
    "plain_wild_halo": "blue/steel",
    "collect_travel_animation": false,
    "appearance_scale_factor": null
  },

  "audio": {
    "capture_av_offset_ms": -55,
    "capture_av_offset_note": "audio ahead of picture; measured on 4 independent events",
    "reel_stop_click_offset_raw_ms": -100,
    "reel_stop_click_offset_corrected_ms": -45,
    "reel_stop_click_fires_at": "brake onset",
    "reel_stop_click_spacing_ms": 377.5,
    "pitch_ladder": false,
    "reel_stop_click_peak_hz": [5382.6, 5387.7, 5391.7, 5391.0, 5388.1],
    "reel_stop_click_pitch_spread_cents": 3,
    "anticipation_audio_type": "sustained broadband bed",
    "anticipation_audio_duration_ms": 7300,
    "anticipation_audio_gain_over_spin_db": 4.5,
    "anticipation_audio_pitch_sweep": false,
    "anticipation_centroid_hz_range": [1284, 1976],
    "pre_reveal_lull_ms": 690,
    "pre_reveal_lull_depth_db": -9,
    "pre_reveal_lull_reproduced": false,
    "pre_ways_rollup_dip_ms": 450,
    "pre_ways_rollup_dip_depth_db": -4,
    "music_duck_db": null,
    "recording_dropouts_s": [[107.0,108.2],[109.6,110.9],[134.0,135.4],[137.6,138.8]]
  }
}
```

---

## NOT MEASURABLE

- **RTP figure.** Never displayed. The loading card shows max win and volatility only; the paytable/info
  screen is never opened during the 141 s recording.
- **Turbo-mode spin timing.** The ⚡ turbo button is present but never engaged — all four base spins run
  the identical 3.28 s cycle. No turbo figures exist in this file.
- **Anticipated-reel spin speed.** The full-column fire overlay dominates the row-mean luminance profile
  (cross-correlation confidence falls to 0.25–0.35), so the strip's displacement behind the flames cannot
  be recovered. Hold durations are exact; the "how much slower" ratio is unavailable.
- **Anticipation marquee pulse period / colour cycle.** The marquee effect is a *text substitution* on an
  already-lit green bar, not a brightness or colour pulse, so there is no periodic photometric signal.
  (The only periodic lighting measured is the intro card's 533.3 ms police strobe.)
- **Multiplier appearance scale factor.** The wild materialises inside an opaque white blow-out; no
  intermediate scale frame is visible.
- **Multiplier colour-by-value above X3.** Only X2 and X3 land. X5/X10/X15/X25 appear on the tutorial card
  as text only.
- **Multiplier collect/apply travel and impact.** No fly-to-counter animation occurs in this recording;
  multipliers stay on the symbol and the top meter.
- **In-board win counter roll-up** (the `GEWINN` / `GESAMTGEWINN` readout at the bottom bar). The capture
  window clips the bottom of the UI, and every large win in the recording is presented via the full-screen
  banner instead, so the small-win in-board roll-up was never observed cleanly.
- **Win-banner minimum threshold.** Both banners in the recording start from 0.00 on wins whose totals
  (60.60 and 43.60) already exceed 25×. No win small enough to establish the "no banner" boundary is
  presented on screen.
- **Music ducking under wins.** No separable music bed exists in this capture — idle, spinning and dead
  time all sit at −50 ± 1 dB, at the recording noise floor.
- **RESPIN/RIOT and ANARCHY features.** Only CIVIL WAR is played. The other two features appear on the
  loading card and buy menu but never run.
- **Base-game spins 2, 3 and 4 stop staggers.** Their reel-stop edges are contaminated by simultaneous
  wild/scatter symbol animations (a full-reel burning Wild on spin 2, a scatter flash on spin 3), so only
  spin 1 gives a clean five-reel stagger. Spin 1 is used as the canonical reference throughout.
- **Anticipation frequency and randomisation.** Only one anticipation sequence occurs, and it is on a
  guaranteed-trigger bonus-buy spin. Nothing here says how often, or how strongly, anticipation fires on
  an ordinary base spin.
