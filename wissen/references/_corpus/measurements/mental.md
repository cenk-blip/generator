# Mental — Nolimit City — frame measurements

Measured from four macOS screen captures of a live German-locale demo session.
All timings are derived from presentation timestamps, never from frame counts × 1/60.

**Studio attribution: CONFIRMED as Nolimit City**, from two in-game UI elements:
- the bonus-buy panel is headed **"Nolimit Bonus"** with the Nolimit lightning-bolt chip [EXT: mental no limit part 2.mp4 @ 00:18.600]
- the loading carousel carries the registered feature marks **xSPLIT® xWAYS® xNUDGE®** and the **VOLATILITY EXTREME** thermometer badge, Nolimit's house feature branding [EXT: mental no limit.mp4 @ 00:00.020]

No "Nolimit City" wordmark or corporate logo appears in any frame I sampled (no operator loading screen, no paytable footer credit). Attribution rests on the two elements above, which are Nolimit-specific. The filenames are consistent with what is on screen.

---

## Source files

| File | Duration | Reported r_frame_rate | Real avg_frame_rate | Timebase | Resolution limit |
|---|---|---|---|---|---|
| `mental no limit.mp4` | 12.272 s | 60/1 (false) | 41700/737 = **56.58 fps** | 1/600 | **17.7 ms** |
| `mental no limit part 2.mp4` | 160.300 s | 60/1 (false) | 1009800/24049 = **41.99 fps** | 1/600 | **23.8 ms** (see note) |
| `mental no limit part 3.mp4` | 14.933 s | 60/1 (false) | 340200/8969 = **37.93 fps** | 1/600 | **26.4 ms** |
| `mental no limit part 4.mp4` | 30.268 s | 60/1 (false) | 810600/18169 = **44.61 fps** | 1/600 | **22.4 ms** |

All four: H.264, 2114×1178, AAC 48 kHz stereo.

**Note on the effective grid.** Every frame PTS in this corpus lands exactly on a 1/60 s grid; the sub-60 average rate comes from *dropped* frames, not from irregular spacing. In the windows I measured, consecutive frames are 16.7 ms apart where no frame was dropped and 33.3 ms apart where one was. So the practical resolution is **16.7 ms best case, 33.3 ms worst case**, and every reel-event time below carries that ±1 frame uncertainty. File 2's *local* rate over 0–17 s is ~50 fps and over 12.9–15.4 s is ~55 fps, better than its whole-file average of 42 fps.

Verified: `-frame_pts 1` numbers output frames in 1/60 s units on these files (f_183 ↔ pts_time 3.050), cross-checked against `ffprobe frame=pts_time` and `signalstats` metadata.

---

## Observable game spec

Everything here is read off the screen. Nothing is from external research.

**Identity.** Title watermark "Mental" top-right on every frame; "DEMO" top-left. Loading carousel shows the MENTAL logo (blood-stained tiled-wall plate), 5 pages of feature previews, a FORTFAHREN button, and bottom-right badges xSPLIT® / xWAYS® / xNUDGE® / VOLATILITY EXTREME [EXT: mental no limit.mp4 @ 00:00.020].

**Grid.** 5 reels with **unequal, variable row counts**. Base idle state is **3-2-3-2-3**, which matches the on-screen "Ways 108" exactly (3×2×3×2×3 = 108) [EXT: mental no limit part 2.mp4 @ 00:02.000]. Reels are vertically centred: reels 1/3/5 span y≈148–1060 px, reels 2/4 span y≈305–895 px. Cell height ≈ **307 px** at 2114×1178. Reel heights expand in play; observed Ways values in base game: 108, 125, 136, 144, 160, 162, 180, 201, 209, 210, 216, 257, 286, 315, 324. In Mental Freespins: up to **798 336** [EXT: mental no limit part 2.mp4 @ 01:44] and 492 800 / 673 320-cell boards.

**Pay model.** **Ways** (adjacent reels, left to right). The live ways count is rendered as red stencil text "Ways / <n>" in the gap above reel 2 and animates during the spin. Wins are announced as "<amount> / N Ways won" (e.g. "5.40 / 8 Ways won", "673.20 / 612 Ways won").

**Reels 2 and 4 are special.** They are one row shorter than their neighbours and each carries a progress counter plate below it: reel 2 shows **n/4**, reel 4 shows **n/6** (observed 1/4→4/4 and 1/6→6/6). The xWays / xSplit / xNudge logo cluster sits in the gap above reel 4.

**Mechanic set** (from the in-game info screens, [EXT: mental no limit.mp4 @ 00:03.200–00:11.500]):
- **xWays** — contains 3 identical symbols and increases reel height; can show any symbol except Scorpion, Spider, Dead Patient; multiple xWays all reveal the same symbol
- **xSplit** — splits a symbol on every reel and duplicates it; splits into 2 Wilds
- **Wild** — standard wild
- **xNudge Wild** — always nudges to fully visible; win multiplier +1 per nudge step; multiple wild multipliers add into one total
- **Dead Patient** — feeds per-Patient Dead multipliers; the counter does not reset when transferred to a Patient symbol, it keeps climbing on each new Dead Patient
- **Mental Transform** — a Spider on reel 2 or reel 4 transforms into xWays, xSplit, Dead Patient, Wild or Patient
- **Fire Frames** — up to 5 random reel positions per run get a Fire Frame; once shown, Fire Frames **persist for the whole round**
- **Scorpion** (scatter) appears on **reels 1, 3, 5**

**Feature entries** (from the info screens):
- 3 Scorpions → **8 Autopsy Freespins**; each Scorpion in a Fire Frame adds a run
- 3 Scorpions + 1 Spider → **9 Lobotomy Freespins**
- 3 Scorpions + 2 Spiders → **10 Mental Freespins**

**Paytable at EINSATZ 1.00** [EXT: mental no limit.mp4 @ 00:03.200]:

| Symbol | ×5 | ×4 | ×3 |
|---|---|---|---|
| PATIENT-1 | 5.00 | 1.50 | 0.75 |
| PATIENT-2 | 3.75 | 1.25 | 0.60 |
| PATIENT-3 | 2.50 | 1.10 | 0.50 |
| PATIENT-4 | 2.00 | 1.00 | 0.45 |
| PATIENT-5 | 1.50 | 0.90 | 0.40 |

**Max win: 66,666× base bet.** Shown as a "THIS IS MENTAL / 66 666x" panel with the text "Die maximale Auszahlung des Spiels beträgt das 66.666-fache des Basiseinsatzes" [EXT: mental no limit.mp4 @ 00:11.500].

**RTP: not shown** in any info screen reached in this recording.

**Bet / balance display format.** German locale.
- `EINSATZ  🍒 1.00` bottom-left (bet)
- `GUTHABEN  🍒 10 000.00` bottom-right (balance) — space thousands separator, dot decimal, cherry glyph as the currency mark
- `GESAMTGEWINN  🍒 880.90` bottom-centre (total feature win), rendered in yellow
- `GESAMTKOSTEN  🍒 1 000` bottom-left, replacing EINSATZ, while a bought feature runs (total cost)

**Control bar.** Auto-hiding; it fades out during spin and returns at idle.
- Left column (top to bottom): star/favourite, hamburger menu, speaker toggle, support bubble
- Right column: large circular spin button, small play (autoplay) button, lightning bolt (turbo)
- Free-spin counter: a rounded-rect chip on the right edge showing remaining spins (11 → 0)
- Info overlay side rail: clock/history, (i) info, gear settings, ✕ close

**Bonus buy — "Nolimit Bonus"** [EXT: mental no limit part 2.mp4 @ 00:18.600], prices at bet 1.00:

| Buy | Spins | Price |
|---|---|---|
| Autopsy Freespins | 8–11 | 80 |
| Lobotomy Freespins | 9–13 | 230 |
| Mental Freespins | 10–15 | 1 000 |
| Mixed (Autopsy 50% / Lobotomy 40% / Mental 10%) | — | 232 |

Buying arms the spin button: it is redrawn with a pink outline and the price chip "🍒 1 000" beneath it.

---

## Event timeline

| # | Event | File | Time |
|---|---|---|---|
| 1 | Loading carousel, MENTAL logo + feature badges | part 1 | 00:00.020 |
| 2 | Paytable — Patient symbol pays | part 1 | 00:03.200 |
| 3 | Info: xWays / xSplit / xNudge / Mental Transform | part 1 | 00:06.500 |
| 4 | Info: THIS IS MENTAL, 66 666x max win | part 1 | 00:11.500 |
| 5 | Base spin A | part 2 | 00:01.967 → 00:04.200 |
| 6 | Base spin B (win, fire glow on reel 1) | part 2 | 00:05.233 → 00:07.700 |
| 7 | Base spin C | part 2 | 00:08.300 → 00:10.717 |
| 8 | Base spin D — **Scorpions land in Fire Frames on reels 1 and 5** | part 2 | 00:11.567 → 00:14.950 |
| 9 | Bonus-buy panel "Nolimit Bonus" open | part 2 | 00:18.600 |
| 10 | Mental Freespins buy confirm dialog | part 2 | 00:20.5 |
| 11 | Trigger transition — board to blackout | part 2 | 00:27.700 → 00:27.900 |
| 12 | Red MENTAL FREESPINS splash | part 2 | 00:28.183 → 00:29.783 |
| 13 | "11 / Mental Freespins" intro card in | part 2 | 00:29.783 → 00:30.167 |
| 14 | Card dismissed, first free spin | part 2 | 00:32.867 → 00:33.217 |
| 15 | Free spins, Dead-multiplier rail x15 chips | part 2 | 00:56 onward |
| 16 | Big win roll-up, "Before the noise" card in | part 3 | 00:09.417 |
| 17 | Tier upgrade to "Tragic state" at exactly 15.00 | part 3 | 00:10.700 → 00:11.300 |
| 18 | Tier upgrade to "Full on crazy" at exactly 100.00 | part 4 | 00:00.617 → 00:01.333 |
| 19 | Roll-up completes at 673.20 | part 4 | 00:04.700 |
| 20 | Big-win card fade out | part 4 | 00:05.850 → 00:06.167 |
| 21 | Free spins end, balance credited 8 996 → 9 876 | part 4 | 00:16.067 |
| 22 | Feature-out red panel + summary card | part 4 | 00:16.283 → 00:16.900 |
| 23 | Summary dismissed, base game restored | part 4 | 00:18.633 → 00:18.917 |

---

## Measurements

### Method

Two independent measurements per reel event:

1. **Motion signal** — per-reel column crop → `tblend=all_mode=difference` → `signalstats` → per-frame YAVG with PTS. Detects when a reel is moving.
2. **Position signal** — 4 px-wide slit-scan of each reel column, one column per frame, then per-frame vertical cross-correlation against the settled frame. Returns the reel's vertical displacement in pixels and a match residual. This is what resolves overshoot; the motion signal alone cannot, because the landing glow keeps the diff non-zero after the reel has stopped.

Where the two disagree, the position signal is authoritative — the motion signal is contaminated by landing glow and by the pulsing Fire Frames.

### Spin-up

First frame with reel motion, per reel [EXT: mental no limit part 2.mp4]:

| Spin | R1 | R2 | R3 | R4 | R5 | Start stagger (ms) |
|---|---|---|---|---|---|---|
| A | 1.967 | 1.983 | 2.017 | 2.050 | 2.083 | 17 / 33 / 33 / 33 |
| B | 5.233 | 5.250 | 5.283 | 5.317 | 5.350 | 17 / 33 / 34 / 33 |
| C | 8.300 | 8.317 | 8.367 | 8.400 | 8.417 | 17 / 50 / 33 / 17 |
| D | 11.567 | 11.600 | 11.650 | 11.667 | 11.683 | 33 / 50 / 17 / 16 |

**Mean start stagger ≈ 29 ms** (range 17–50 ms, at the 16.7 ms grid limit — the true design value is most likely a uniform 2 frames = 33 ms). All five reels are in motion within **117 ms** of the first.

**Spin-up ramp.** The slit-scan shows a smooth S-shaped acceleration curve over the first ~19 frames (~320 ms) before the reel reaches full scroll speed [EXT: mental no limit part 2.mp4 @ 00:01.967–00:02.283].

**Motion blur: YES, real vertical directional blur.** At [EXT: mental no limit part 2.mp4 @ 00:13.900] reel 4's symbols are visibly smeared along the reel axis while reels 1, 2 and 3 — already stopped in the same frame — are pixel-crisp. Per-frame displacement at full speed is close to one cell, so blur is doing real work rather than being decorative.

### Reel stop times and stagger

First frame at the final position (position signal) [EXT: mental no limit part 2.mp4]:

| Spin | R1 | R2 | R3 | R4 | R5 | Stop stagger (ms) |
|---|---|---|---|---|---|---|
| A | 3.150 | 3.383 | 3.650 | 3.950 | 4.200 | 233 / 267 / 300 / 250 |
| B | 6.283 | 6.717 | 7.117 | 7.400 | 7.700 | 434 / 400 / 283 / 300 |
| C | 9.517 | 9.883 | 10.183 | 10.450 | 10.717 | 366 / 300 / 267 / 267 |
| D (scatter) | 13.250 | 13.550 | 14.017 | 14.500 | 14.950 | 300 / **467** / **483** / **450** |

**Normal per-reel stop stagger: 233–434 ms, median ≈ 292 ms** (spins A, B, C; n = 12 intervals).

### Reel stop overshoot

The reels **do bounce**, consistently, and the bounce is one-sided (past the target, then back — no second oscillation).

| Spin / reel | Overshoot peak (px past final) | As fraction of a 307 px cell | Peak time | Settled | Return |
|---|---|---|---|---|---|
| A / R5 | +40 | 0.13 | 4.133–4.167 | 4.200 | 33–67 ms |
| B / R1 | +64 | 0.21 | 6.233 | 6.283 | 50 ms |
| B / R3 | +65 | 0.21 | 7.033 | 7.117 | 84 ms |
| B / R4 | +65 | 0.21 | 7.317 | 7.400 | 83 ms |
| B / R5 | +60 | 0.20 | 7.650 | 7.700 | 50 ms |
| D / R1 | +60 | 0.20 | 13.200 | 13.250 | 50 ms |
| D / R2 | +60 | 0.20 | 13.500 | 13.550 | 50 ms |
| D / R3 | +60 | 0.20 | 13.967 | 14.017 | 50 ms |
| D / R4 | +60 | 0.20 | 14.450 | 14.500 | 50 ms |
| D / R5 | +60 | 0.20 | 14.917 | 14.950 | 33 ms |

All [EXT: mental no limit part 2.mp4].

**Median overshoot 60 px = 0.195 cell. Median return 50 ms** (3 frames at 60 Hz). The return profile is peak → ~25–30 % of peak → 0, i.e. two visible intermediate steps, never a re-overshoot.

### Symbol landing animation

Once the reel is at its final position, a brightness transient decays in place. Measured as the frame-match residual against the fully settled frame:

- [EXT: mental no limit part 2.mp4 @ 00:09.517] reel 1 position final, residual 16.1 → below 1.0 by **00:09.800**, zero by 00:09.883. **Landing glow ≈ 283–366 ms.**
- [EXT: mental no limit part 2.mp4 @ 00:04.200] reel 5 position final, residual 15.8 → below 1.0 by **00:04.467**, zero by 00:04.500. **≈ 267–300 ms.**

**No squash or stretch.** The cross-correlation matches at a single integer vertical shift with a low residual through the whole settle, which is impossible if symbol height changes. Confirmed by eye on full-resolution frames [EXT: mental no limit part 2.mp4 @ 00:04.083–00:04.250] — symbols land at constant size.

### Total base spin cycle

First reel motion → last reel settled [EXT: mental no limit part 2.mp4]:

| Spin | Cycle | Reel-1 spin time |
|---|---|---|
| A | 1.967 → 4.200 = **2233 ms** | 1183 ms |
| B | 5.233 → 7.700 = **2467 ms** | 1050 ms |
| C | 8.300 → 10.717 = **2417 ms** | 1217 ms |
| D (scatter) | 11.567 → 14.950 = **3383 ms** | 1683 ms |

Add the ~280–370 ms landing glow to get board-fully-idle: **normal base spin ≈ 2.5–2.8 s** press-equivalent to idle.

**Turbo: not measurable.** The turbo (lightning bolt) control is present in the control bar throughout but is never engaged in this recording. No turbo spin exists to measure.

### Anticipation

The recording contains exactly **one** spin that lands Scorpion scatters: spin D, with Scorpions landing into Fire Frames on **reels 1 and 5** [EXT: mental no limit part 2.mp4 @ 00:13.900]. Against the three non-scatter spins:

| Quantity | Spins A/B/C | Spin D | Ratio |
|---|---|---|---|
| Reel-1 spin time | 1050–1217 ms | 1683 ms | **1.38–1.60×** |
| Per-reel stop stagger (R2→R5) | 233–434 ms, median 292 | 467 / 483 / 450 ms | **1.61×** |
| Total cycle | 2233–2467 ms | 3383 ms | **1.38–1.51×** |

**Added hold per anticipated reel ≈ +170 ms** over the median normal stagger.

Three things about *how* this game does it that matter for implementation:

1. **The slowdown is applied from the very start, not from the teased reel onwards.** Reel 1 itself already spins 470 ms longer than normal, before any reel has stopped.
2. **It does not escalate reel over reel.** The three extended intervals are 467 / 483 / 450 ms — flat within measurement noise. There is no "each reel is slower than the last" ramp.
3. **All four remaining reels are affected**, so the effective chain length is 4.

**n = 1.** This is a single observed scatter spin. The direction and rough magnitude are solid; treat the exact ratios as one sample.

**Anticipation visuals.** The marker is the **Fire Frame**: a bright orange/yellow rectangular border drawn tight around an individual cell, visible on reels 1, 3 and 5 at [EXT: mental no limit part 2.mp4 @ 00:13.900]. It is a **per-cell** treatment, not a full-screen frame or marquee, and per the info text it persists for the whole round rather than flashing for one spin. **Pulse period and colour cycle: not measurable in isolation** — the frames sit on top of the reel content and my per-reel difference signal cannot separate the frame's own pulse from reel motion or from the landing glow.

### Win reveal

**All-at-once, with a summary plaque.** Every contributing cell lights simultaneously with an animated fire-frame border, and a central plaque shows the amount above the ways count:
- "5.40 / 8 Ways won" [EXT: mental no limit part 2.mp4 @ 01:00.000]
- "5.00 / 4 Ways won" [EXT: mental no limit part 2.mp4 @ 01:26.000]
- "673.20 / 612 Ways won" [EXT: mental no limit part 4.mp4 @ 00:05.000]

Highlight dwell before the big-win card takes over: cells lit from **00:08.333** to **00:09.383**, i.e. **≈ 1050 ms** [EXT: mental no limit part 3.mp4].

**Per-connection duration and inter-connection gap: not measurable — there is no sequencing.** I sampled the highlight phase at 84–100 ms intervals and found no stepping between distinct ways; the frame-to-frame variation is the fire animation on the borders, not a cycle through connections.

### Counter roll-up and win tier banners

The big-win presentation is a **full-screen card** (patient case-file art) that blacks out the board entirely, with a large fire-textured number.

**Tier ladder** — the tiers are named as patient case files, with a patient number and an age, not "Big Win / Mega Win":

| # | Card title | Patient | Age | Threshold (× bet) | Evidence |
|---|---|---|---|---|---|
| 1 | Before the noise | 5 | 27 | entry (from 0.00) | [EXT: part 3 @ 00:09.450] |
| 2 | Tragic state | 4 | 19 | **15×** (exact) | counter froze on 15.00 [EXT: part 3 @ 00:10.717] |
| 3 | Never give up | 3 | 67 | **25×** (bracketed 24.91–25.00) | [EXT: part 2 @ 02:10.0 / 02:38.0] |
| 4 | Last chance for improvement | 2 | 45 | **50×** (bracketed 49.48–61.49) | [EXT: part 2 @ 02:14.0] |
| 5 | Full on crazy | 1 | 39 | **100×** (exact) | counter froze on 100.00 [EXT: part 4 @ 00:00.617] |

Bet is 1.00 throughout, so displayed value = × bet directly.

**Card entrance: a hard cut.** Board present at [EXT: mental no limit part 3.mp4 @ 00:09.383], the full card is present at **00:09.417** — **≤ 34 ms, no slide, no scale, no fade.** The number appears one frame later at 00:09.450 reading 0.00.

**Tier upgrade — measured twice, same shape both times:**

*15× upgrade* [EXT: mental no limit part 3.mp4]:
- last old-card frame 10.700 (showing 2.99)
- hard cut to near-black at **10.717**, number already reading **15.00**
- blackout 10.717 → ~10.783 (**67–83 ms**)
- fire bloom ignites 10.800, peaks 10.850–10.933
- new card title readable 11.217, burst fully gone 11.133
- counting resumes 11.300 (15.01)
- **number frozen at exactly 15.00 for 583 ms**

*100× upgrade* [EXT: mental no limit part 4.mp4]:
- counter reaches 100.00 at **0.617**, easing out into it (99.93 → 99.96 → 99.98 → 99.99 → 100.00, deltas 0.03/0.02/0.01/0.01)
- old card holds to 0.783
- cut to near-black 0.800–0.817
- fire bloom 0.833, title "Full on crazy" readable 0.883, burst decays to sparks by 1.000, card clean 1.067
- counting resumes ~1.333 (101.91 at 1.367)
- **number frozen at exactly 100.00 for ≈ 700 ms**

**Roll-up curve shape: S-curve per tier segment — accelerate, then decelerate onto the threshold.** Sampled displayed values:

*Segment 15 → 25* [EXT: mental no limit part 3.mp4], value @ time:
15.00@11.233 · 15.04@11.333 · 15.11@11.433 · 15.22@11.550 · 15.35@11.633 · 15.49@11.733 · 15.65@11.817 · 15.90@11.933 · 16.23@12.050 · 16.53@12.150 · 16.83@12.250 · 17.16@12.350 · 17.47@12.417 · 17.92@12.533 · 18.41@12.633 · 18.79@12.733 · 19.33@12.817 · 19.93@12.933 · 20.50@13.050 · 21.36@13.200 · 21.88@13.333 · 22.27@13.417 · 22.64@13.517 · 23.10@13.617 · 23.48@13.733 · 23.88@13.883 · 24.28@14.033 · 24.60@14.217 · 24.72@14.300
Rate: 0.3 ×/s at the start → **peak ≈ 5.7 ×/s at 13.0–13.2 s** → 1.4 ×/s at 14.30. Segment runs ≥ 3.67 s (file ends before it completes).

*Segment 100 → 673.20 (final)* [EXT: mental no limit part 4.mp4]:
101.91@1.367 · 110.21@1.550 · 129.31@1.767 · 154.56@1.967 · 182.85@2.167 · 218.96@2.333 · 269.19@2.567 · 337.27@2.800 · 410.87@3.050 · 483.57@3.267 · 539.30@3.517 · 576.46@3.700 · 619.17@3.917 · 644.48@4.133 · 661.46@4.333 · 671.06@4.517 · 672.76@4.617 · **673.20@4.700**
Rate: 30 ×/s at the start → **peak ≈ 350 ×/s at 2.9–3.2 s** → final approach 11 → 6.7 → 4.1 → 1.7 → 0.5 × per 100 ms. Segment duration **3333 ms**.

*Entry segment 0 → 15* [EXT: mental no limit part 3.mp4]:
0.00@9.450 · 0.01@9.483 · 0.05@9.583 · 0.14@9.683 · 0.28@9.817 · 0.44@9.900 · 0.65@10.017 · 0.90@10.117 · 1.12@10.200 · 1.43@10.300 · 1.76@10.400 · 2.06@10.483 · 2.40@10.567 · 2.87@10.667 · 2.99@10.700 → **snapped to 15.00**
The first card is **time-boxed at ≈ 1283 ms** (9.417 → 10.700) and the counter is force-completed to the tier threshold when the box expires. It only reached 2.99 of a 15.00 target. This is different behaviour from the higher segments, which reach their threshold by counting and ease out onto it.

**Roll-up upgrades the banner mid-count: yes** — and the upgrade is what gates the count, not the other way round. The number is pinned to the threshold value for the whole card swap.

**Card dwell after the roll-up completes** [EXT: mental no limit part 4.mp4]: number final at 4.700, card and number unchanged to **5.850**, fade out 5.850 → **6.167** (**≈ 317 ms**), board fully back at 6.167. **Hold = 1150 ms.**

**Card lifetimes:** "Before the noise" 1283 ms [EXT: part 3 @ 00:09.417–00:10.700]; "Full on crazy" 5350 ms [EXT: part 4 @ 00:00.817–00:06.167].

### Feature trigger and intro

The feature in this recording was **bought**, not naturally triggered, so the scatter-landing freeze cannot be isolated.

[EXT: mental no limit part 2.mp4], sampled every 8 frames (≈190 ms) in this window:
- last board frame **27.700**, full blackout by **27.900** → transition start is between those two, **±190 ms**
- red MENTAL FREESPINS splash (patient strapped to a table, bloody hand-prints on the wall) present **28.183 → 29.783 ≈ 1600 ms**
- "11 / Mental Freespins" card fades in over the splash **29.783 → 29.967 ≈ 184 ms**
- FORTFAHREN button appears by **30.167**, ≈ 200 ms after the card body
- card waits for user input, held 30.167 → 32.867
- dismissed, first free-spin board up by **33.217** (≈ 350 ms card-out to board)

**Freeze/hold after the last scatter settles: not measurable in this recording** — no natural trigger occurs.

### Feature exit

[EXT: mental no limit part 4.mp4]:
- last free-spin board settled ~15.0, spin counter at 0
- **balance credited 8 996 → 9 876 at 16.067**, i.e. ~1.0 s after the last board settles and *before* any summary UI
- board dims from **16.283**; red "hands on glass" panel fully in by **16.467** (**≈ 184 ms**)
- summary text "Sie haben gewonnen: 880.90 / Gespielte Spins: 11" + FORTFAHREN at **16.900** (**≈ 617 ms** after the dim starts)
- held until user click ~18.533
- fade out **18.633 → 18.833** (**≈ 200 ms**)
- base game restored **18.917**, spin button already re-armed with the pink bonus-buy outline and the "🍒 1 000" price chip

### Multiplier events

Free spins run a right-edge rail of per-Patient **Dead multipliers**, drawn as numbered rows (1, 2, 3) each with an "×15" chip, and matching ×15 chips are stamped onto board cells [EXT: mental no limit part 2.mp4 @ 00:56 onward; part 4 @ 00:02.000].

**Appearance punch (scale factor + ms), colour by value, and collect/apply travel duration: not measurable.** The chips are ≈40 px at this capture size and no clean single multiplier appearance was captured with enough frames on either side to time the punch. Colour-by-value cannot be tested — every multiplier chip observed in this recording reads ×15.

---

## Audio

All four files carry 48 kHz stereo AAC, but at a level that limits what can be extracted:

| File | mean_volume | max_volume |
|---|---|---|
| part 1 | −43.6 dBFS | −30.1 dBFS |
| part 2 | −42.7 dBFS | −23.7 dBFS |
| part 3 | −42.4 dBFS | −26.7 dBFS |
| part 4 | −39.6 dBFS | 0.0 dBFS (44 samples, in the non-game desktop tail) |

Boosted spectrograms (+25 to +30 dB) show broadband energy concentrated below ~800 Hz with **no resolvable tonal partials and no discrete transients**. This is game audio captured near the recorder's noise floor and then run through lossy AAC.

**What could be measured:**

- **Big-win presentation is louder, not the music ducked.** 50 ms RMS envelope [EXT: mental no limit part 4.mp4]: the roll-up + card section 0.05–6.15 s sits at **−33 to −41 dBFS**; normal free-spin play 6.5–16.5 s sits at **−42 to −49 dBFS**. The big-win section runs **≈ 7–9 dB hotter** than the free-spin loop. Whether that is a stinger over an unducked bed, or a ducked bed under a louder stinger, cannot be separated at this SNR.

- **There IS a silence beat before the feature reveal, and it is long.** 10 ms RMS envelope [EXT: mental no limit part 2.mp4, 25–36 s]: base game 25.0–27.95 s = −36 to −48 dBFS; from **30.40** the level falls steadily to a floor of **−68 dBFS at 32.70**; it jumps back to **−42 dBFS at 32.80**. So the "11 Mental Freespins" intro card sits over a **≈ 2.3 s decrescendo bottoming ~20 dB below base-game level**, and the free-spins music enters within one 10 ms sample of the card dismissal at 32.80.

- **Feature-end fanfare.** Envelope rises from −48 dBFS at 16.35 to −38 dBFS across 16.75–17.15 [EXT: mental no limit part 4.mp4], coinciding with the summary card at 16.900. **+10 dB.**

**Not measurable in this recording:**

- **Reel-stop pitch ladder.** A 5 ms RMS envelope over spin A [EXT: mental no limit part 2.mp4 @ 00:01.800–00:04.600] is flat at −40 to −50 dBFS with no onset exceeding a 9 dB rise over 15 ms. There is no detectable click at any of the five measured reel-stop times (3.150 / 3.383 / 3.650 / 3.950 / 4.200). Nothing to pitch-track.
- **Per-event A/V offset** for reel stops, roll-up ticks, tier bursts or landing hits — the same reason. The only correlation I can state is coarse: the free-spins music onset (32.80) and the intro-card dismissal (visually between 32.867 and 33.067, sampled at 190 ms) agree to within the visual sampling interval.
- **Anticipation audio** — type (riser / siren / drum), duration, and how it resolves. Spin D's audio window [EXT: mental no limit part 2.mp4 @ 00:11.5–00:15.0] is indistinguishable from the base-game bed at this level.

---

## What this game does that a naive implementation would not

1. **The big-win counter is not one continuous roll-up.** It is segmented by tier, and it **freezes on the exact threshold value** — 15.00, 100.00, never 15.03 or 100.14 — for **583–700 ms** before the card swaps. The number stopping dead on a round number is the whole beat.
2. **Tier cards swap with a hard cut to near-black** (67–83 ms) followed by a fire bloom, not a cross-fade. Two independent measurements, same shape.
3. **The first tier card is time-boxed and its count is decorative.** "Before the noise" runs a fixed ≈1283 ms; the counter got to 2.99 of a 15.00 target and was force-completed on the swap. Everything after tier 1 reaches its threshold honestly by counting.
4. **Big-win cards enter with a hard cut — ≤34 ms, no entrance animation at all.** The board is there, then the full card is there. All the motion budget is spent on the fire bloom at the *upgrades*, not the entrance.
5. **Win tiers are named patient case files with a patient number and an age** ("Tragic state / Patient: 4 / Age: 19"), not Big/Mega/Epic. The escalation reads as a dossier being flipped through, and the top tier's portrait is the same face as the game's key art.
6. **Reels overshoot by a consistent ~0.20 cell and return in ~50 ms** (3 frames at 60 Hz), one-sided, with no second oscillation. 10 measurements, 8 of them at exactly 60 px.
7. **Reels 2 and 4 are structurally different** — one row shorter than their neighbours, with n/4 and n/6 progress plates below them and the feature-logo cluster above reel 4. The base grid is 3-2-3-2-3 = 108 ways, not a uniform rectangle.
8. **The ways count is a live diegetic number** rendered in the gap above reel 2 and animating during the spin (108 → 324 was observed mid-spin), not a static label.
9. **Motion blur is real vertical directional blur**, and already-stopped reels stay crisp in the same frame — visible side by side at [EXT: mental no limit part 2.mp4 @ 00:13.900].
10. **The scatter spin slows every reel from the start** (+38 to +60 % on reel 1's own spin time) rather than only holding the teased reel, and the extra hold is **flat across reels** (467 / 483 / 450 ms) rather than escalating.
11. **The Fire Frame is a persistent per-position marker, not a one-shot flash.** Up to 5 positions get one per run and they stay for the whole round; a Scorpion landing into one is what buys extra spins. The anticipation payoff is a symbol landing into a pre-existing frame, not a frame lighting up around a symbol.
12. **The feature-end balance credit lands ~1.0 s before the summary card appears** (8 996 → 9 876 at 16.067, card text at 16.900), so the player sees the money before they are told about it.

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "game": "Mental",
  "studio": "Nolimit City",
  "attribution_evidence": ["bonus-buy panel headed 'Nolimit Bonus'", "xSPLIT/xWAYS/xNUDGE registered feature badges on loading carousel"],
  "capture": {
    "resolution": [2114, 1178],
    "cell_height_px": 307,
    "files": [
      {"name": "mental no limit.mp4", "duration_s": 12.272, "avg_fps": 56.58, "timebase": "1/600", "resolution_limit_ms": 17.7},
      {"name": "mental no limit part 2.mp4", "duration_s": 160.300, "avg_fps": 41.99, "timebase": "1/600", "resolution_limit_ms": 23.8},
      {"name": "mental no limit part 3.mp4", "duration_s": 14.933, "avg_fps": 37.93, "timebase": "1/600", "resolution_limit_ms": 26.4},
      {"name": "mental no limit part 4.mp4", "duration_s": 30.268, "avg_fps": 44.61, "timebase": "1/600", "resolution_limit_ms": 22.4}
    ],
    "pts_grid_ms": 16.667,
    "worst_case_frame_gap_ms": 33.3
  },
  "spec": {
    "reels": 5,
    "base_row_counts": [3, 2, 3, 2, 3],
    "base_ways": 108,
    "pay_model": "ways",
    "ways_max_observed": 798336,
    "max_win_x": 66666,
    "rtp_shown": null,
    "locale": "de-DE",
    "bet_label": "EINSATZ",
    "balance_label": "GUTHABEN",
    "total_win_label": "GESAMTGEWINN",
    "total_cost_label": "GESAMTKOSTEN",
    "number_format": "space thousands separator, dot decimal, cherry currency glyph",
    "short_reels_with_counters": {"reel2": "n/4", "reel4": "n/6"},
    "scatter_reels": [1, 3, 5],
    "mechanics": ["xWays", "xSplit", "xNudge Wild", "Wild", "Dead Patient", "Mental Transform", "Fire Frames", "Dead multipliers"],
    "paytable_x_bet": {
      "PATIENT-1": {"5": 5.00, "4": 1.50, "3": 0.75},
      "PATIENT-2": {"5": 3.75, "4": 1.25, "3": 0.60},
      "PATIENT-3": {"5": 2.50, "4": 1.10, "3": 0.50},
      "PATIENT-4": {"5": 2.00, "4": 1.00, "3": 0.45},
      "PATIENT-5": {"5": 1.50, "4": 0.90, "3": 0.40}
    },
    "features": {
      "autopsy_freespins": {"trigger": "3 scorpion", "spins": 8, "extra_per_fireframe_scatter": 1},
      "lobotomy_freespins": {"trigger": "3 scorpion + 1 spider", "spins": 9},
      "mental_freespins": {"trigger": "3 scorpion + 2 spider", "spins": 10}
    },
    "bonus_buy_x_bet": {
      "autopsy_freespins": 80,
      "lobotomy_freespins": 230,
      "mental_freespins": 1000,
      "mixed_50_40_10": 232
    }
  },
  "spin": {
    "reel_start_stagger_ms": {"mean": 29, "min": 17, "max": 50, "design_estimate": 33},
    "all_reels_moving_within_ms": 117,
    "spin_up_ramp_ms": 320,
    "spin_up_easing": "ease-in S-curve",
    "motion_blur": true,
    "motion_blur_type": "vertical directional, per-reel, stopped reels stay crisp",
    "reel1_spin_time_ms": {"min": 1050, "max": 1217, "median": 1183},
    "reel_stop_stagger_ms": {"min": 233, "max": 434, "median": 292},
    "total_cycle_ms": {"min": 2233, "max": 2467, "median": 2417},
    "board_idle_after_last_stop_ms": 300,
    "turbo_cycle_ms": null
  },
  "reel_stop": {
    "overshoot": true,
    "overshoot_px_median": 60,
    "overshoot_cell_fraction_median": 0.195,
    "overshoot_cell_fraction_range": [0.13, 0.21],
    "overshoot_return_ms_median": 50,
    "overshoot_return_ms_range": [33, 84],
    "overshoot_oscillations": 1,
    "return_profile": ["peak", "0.27 of peak", "0"],
    "landing_glow_ms": {"min": 267, "max": 366, "median": 300},
    "landing_squash_stretch": false
  },
  "anticipation": {
    "sample_size": 1,
    "trigger": "scorpion scatters landing in persistent Fire Frames (reels 1 and 5)",
    "applies_from_reel": 1,
    "affects_whole_spin": true,
    "reel1_spin_time_ms": 1683,
    "anticipated_stagger_ms": [467, 483, 450],
    "normal_stagger_ms_median": 292,
    "slowdown_ratio": 1.61,
    "added_hold_per_reel_ms": 170,
    "max_chained_reels": 4,
    "escalates_reel_over_reel": false,
    "total_cycle_ms": 3383,
    "cycle_ratio_vs_normal": 1.45,
    "visual_marker": "per-cell orange/yellow Fire Frame border, persistent for the whole round",
    "marquee_or_fullscreen_frame": false,
    "pulse_period_ms": null
  },
  "win_reveal": {
    "mode": "all_at_once",
    "summary_plaque": "<amount> over 'N Ways won'",
    "highlight_dwell_before_bigwin_card_ms": 1050,
    "per_connection_ms": null,
    "inter_connection_gap_ms": null
  },
  "win_tiers": [
    {"index": 1, "title": "Before the noise", "patient": 5, "age": 27, "threshold_x": 0, "exact": true},
    {"index": 2, "title": "Tragic state", "patient": 4, "age": 19, "threshold_x": 15, "exact": true},
    {"index": 3, "title": "Never give up", "patient": 3, "age": 67, "threshold_x": 25, "exact": false, "bracket": [24.91, 25.00]},
    {"index": 4, "title": "Last chance for improvement", "patient": 2, "age": 45, "threshold_x": 50, "exact": false, "bracket": [49.48, 61.49]},
    {"index": 5, "title": "Full on crazy", "patient": 1, "age": 39, "threshold_x": 100, "exact": true}
  ],
  "bigwin_presentation": {
    "board_blackout": true,
    "card_entrance_ms": 34,
    "card_entrance_style": "hard_cut",
    "number_appears_after_card_ms": 33,
    "entry_card_timeboxed_ms": 1283,
    "entry_card_counter_force_completed": true,
    "tier_upgrade": {
      "counter_freeze_at_threshold_ms": {"at_15x": 583, "at_100x": 700},
      "blackout_cut_ms": [67, 83],
      "fire_bloom_start_after_cut_ms": 33,
      "fire_bloom_peak_after_cut_ms": [117, 200],
      "new_title_readable_after_cut_ms": [66, 500],
      "burst_fully_gone_after_cut_ms": 416,
      "count_resumes_after_cut_ms": [516, 583]
    },
    "segment_duration_ms": {"0_to_15": 1283, "15_to_25": 3670, "100_to_673": 3333},
    "curve": "accelerate_then_decelerate",
    "peak_rate_position_in_segment": 0.55,
    "peak_rate_x_per_s": {"15_to_25": 5.7, "100_to_673": 350},
    "ease_out_into_threshold": true,
    "final_hold_ms": 1150,
    "card_fade_out_ms": 317
  },
  "feature_in": {
    "board_to_blackout_ms": 200,
    "blackout_to_splash_ms": 283,
    "splash_hold_ms": 1600,
    "intro_card_entrance_ms": 184,
    "intro_card_button_delay_ms": 200,
    "intro_card_hold": "until_user_input",
    "card_out_to_first_spin_ms": 350,
    "scatter_settle_freeze_ms": null
  },
  "feature_out": {
    "board_settle_to_balance_credit_ms": 1050,
    "board_dim_to_panel_ms": 184,
    "dim_to_summary_text_ms": 617,
    "summary_hold": "until_user_input",
    "summary_fade_out_ms": 200,
    "panel_out_to_base_game_ms": 284
  },
  "multiplier": {
    "rail": "per-Patient Dead multiplier column, right edge, rows 1..n with xN chips",
    "on_cell_chips": true,
    "observed_values": [15],
    "appearance_punch_scale": null,
    "appearance_punch_ms": null,
    "colour_by_value": null,
    "collect_travel_ms": null
  },
  "audio": {
    "usable": "envelope_only",
    "mean_dbfs": {"part1": -43.6, "part2": -42.7, "part3": -42.4, "part4": -39.6},
    "bigwin_vs_freespin_loop_db": 8,
    "pre_reveal_silence_beat_ms": 2300,
    "pre_reveal_silence_depth_db": -20,
    "feature_end_fanfare_db": 10,
    "music_start_to_card_dismiss_offset_ms": 0,
    "reel_stop_pitch_ladder": null,
    "per_event_av_offset_ms": null,
    "anticipation_audio": null
  }
}
```

---

## NOT MEASURABLE

- **Spin button press → first reel motion.** The control bar auto-hides during play and the pointer is off the spin button in the frames preceding every recorded spin. There is no visible button-down state to time against.
- **Turbo spin cycle.** The turbo (lightning bolt) control is present throughout but never engaged in this recording.
- **Feature-trigger freeze / hold after the last scatter settles.** The feature was bought from the Nolimit Bonus panel, so no natural scatter-landing beat exists in the corpus. The 27.700→27.900 board-to-blackout figure is a buy transition, not a trigger freeze, and is only resolved to ±190 ms because I sampled that window every 8 frames.
- **Anticipation frame pulse period and colour cycle.** The Fire Frame sits over the reel content; my per-reel difference signal cannot separate the frame's own pulse from reel motion or from the landing glow, and I found no window where a Fire Frame pulses over a fully idle reel with no other animation running.
- **Anticipation sample size.** Exactly one scatter spin exists in the corpus (spin D). Direction and rough magnitude are solid; the exact ratios are n = 1.
- **Multiplier appearance punch, colour-by-value, collect/apply travel and impact.** Chips are ≈40 px at this capture size and no clean single appearance was captured with enough frames either side. Every multiplier chip observed reads ×15, so colour-by-value cannot be tested at all.
- **Reel-stop pitch ladder, and every per-event audio/visual offset.** The audio sits at −40 to −50 dBFS with no onset exceeding a 9 dB rise over 15 ms anywhere in a base spin. There is no detectable click at any measured reel-stop time. Spectrograms boosted 30 dB show no tonal partials.
- **Anticipation audio** — type, duration, resolution. Spin D's audio is indistinguishable from the base-game bed at this level.
- **RTP.** Not shown in any info screen reached in this recording (the info overlay covers paytable, mechanics, feature rules and max win; there is no RTP page in the frames sampled).
- **Win-reveal per-connection duration and inter-connection gap.** No sequencing exists — all contributing cells light simultaneously.
- **Never give up (25×) and Last chance for improvement (50×) exact thresholds.** Both are bracketed rather than measured: no roll-up in the corpus froze on those values in a window I could sample. 24.91–25.00 and 49.48–61.49 respectively.
- **Natural (non-bought) free-spin count and Fire Frame extra-spin behaviour.** Only a bought Mental Freespins run at 11 spins was recorded.
