# 00 — FEEL GAP REPORT

What the ten measured commercial games DO that our builds do not, as implementable behaviour with
numbers, organised by moment in the round.

**Tags.** `[EXT]` measured from a commercial recording · `[SDK]` read from
`C:\Users\noski\Downloads\GENERATOR PREVIEW` (Vite/TS/Pixi, the advanced build) · `[S1]` read from
`C:\Users\noski\Desktop\SLOT 1` (old vanilla build — **baseline to beat, never a target**) ·
`[ESTIMATE]` reasoned, never presented as measured. Where `[EXT]` and `[S1]`/`[SDK]` disagree,
`[EXT]` wins and both are shown.

**Corpus and its bias.** mental · tombstone · punk-rocker · san-quentin · blood-shadow-2 · bushido ·
true-grit (Nolimit City, 7) · hazakura (Relax Gaming, 1) · motor-ways (Paperclip Gaming, 1) ·
graffiti-ways (Colorful Play, 1) · gates-of-olympus-1000 (Pragmatic Play, spec + partial capture).
**Seven of ten are Nolimit City.** Where all ten agree, that is a market convention. Where only the
seven agree, it is a Nolimit house style — flagged as such below.

**Recordings are VFR.** Every `[EXT]` value is derived from presentation timestamps, never from
frame counts. Practical resolution 16.7 ms best case, 33.3–67 ms worst case.

---

## M0 — Press → first reel motion

| Game | Studio | ms | Note |
|---|---|---:|---|
| hazakura | Relax | **0** | button graphic and reel motion swap in the same tick |
| motor-ways | Paperclip | 17 | 1 frame |
| graffiti-ways | Colorful Play | 17 | measured from bet debit; press→motion is RGS-gated at 767–1184 ms |
| punk-rocker | Nolimit | 33 | |
| blood-shadow-2 | Nolimit | 33 | |
| tombstone | Nolimit | 42 | range 33–50 |
| true-grit | Nolimit | 50 | |
| bushido | Nolimit | 55 | range 40–72 |
| mental, san-quentin | Nolimit | — | not measurable (control bar auto-hides / feature-only capture) |

**Range 0–55 ms. Every measured game is inside the ≤100 ms "caused by me" perceptual window.** [EXT]

Ours: `[S1] buttonPressToFirstMotionMs = 0`; `[SDK]` `Reel.startSpin()` creates the roll tween in the
same tick as the click. **No gap. Do not spend time here.**

---

## M1 — Spin-up: the backswing, the start stagger, the ramp

### M1.1 The backswing (reels wind UP before they drop)

| Game | Studio | Amplitude (cell) | Amplitude (px) | Duration | Apex hold | Press→full speed |
|---|---|---:|---:|---:|---:|---:|
| punk-rocker | Nolimit | **0.085** | 25.2 | 100 ms | — | 267 ms |
| motor-ways | Paperclip | **0.16** | 35 | 217 ms | 2 frames (33 ms) | 350 ms |
| bushido | Nolimit | **0.374** | 92 | 150 ms | — | 317 ms (zero-cross 230 ms) |
| blood-shadow-2 | Nolimit | **0.401** | 68.4 | 200 ms, ease-out | 42 ms | 433 ms |
| hazakura | Relax | **none** | — | — | — | 415 ms, linear accel 2.19 px/frame² |
| mental | Nolimit | not reported | — | — | — | 320 ms, S-curve |
| tombstone | Nolimit | not reported | — | — | — | 150 ms |
| san-quentin | Nolimit | not reported | — | — | — | 429 ms |

**Four of the six games where a reel actually spins and a windup could be resolved have one.
Range 0.085–0.401 cell over 100–217 ms.** [EXT] Divergence is real: punk-rocker's 0.085 cell is
almost subliminal, blood-shadow-2's 0.401 cell is a visible pull. Relax (hazakura) deliberately has
none and puts everything into a 415 ms linear ramp instead.

Ours: **neither build has a backswing.** `[SDK]` `reels.roll.direction = "down"`, `ease: "none"`, the
tween decreases position from frame 1; no windup key exists anywhere in the 227 KB tuning file.
`[S1]` symbols are placed at `y − 524` and fall (`grid.js:567`).

> **SPEC M1.1.** Prepend to every reel's spin-up: translate the reel container **+0.16 cell upward
> over 180 ms** on `power2.out`, **hold 33 ms (2 frames)**, then release into the roll with a
> **133 ms** `power1.in` acceleration to cruise speed. Total press→cruise **346 ms**. Values are
> motor-ways' [EXT] (0.16 cell / 217 ms / 2-frame hold / 133 ms accel), rounded to the 60 Hz grid;
> they sit at the median of the 0.085–0.401 cell measured band.

### M1.2 Start stagger vs stop stagger — the asymmetry

| Game | Studio | Start stagger | Stop stagger | Ratio start:stop |
|---|---|---:|---:|---:|
| hazakura | Relax | **0** | 210 | 0 |
| blood-shadow-2 | Nolimit | 12.5 (spread 50) | 216.7 / 200 / 150 / 150 | **0.07** |
| mental | Nolimit | 29 (17–50, design 33) | 292 median (233–434) | 0.10 |
| tombstone | Nolimit | 50 (spread) | 341 (last reel 242) | 0.15 |
| true-grit | Nolimit | 52 (drop-out) / 95 (drop-in) | 95 | 0.55 (drop model) |
| punk-rocker | Nolimit | 83.3 (mean 87.5) | 375 base / 356.7 FS | **0.22** |
| motor-ways | Paperclip | 133 | 467 | **0.28** |
| bushido | Nolimit | — | 300 base; FS 654/446/400/417 | — |
| san-quentin | Nolimit | — | 956 (feature only) | — |
| graffiti-ways | Colorful Play | 0 (all columns drop out together) | 55 mean per row, bottom-up | — |

**Convention: reels leave together and arrive apart. Start stagger is 0–0.28× of the stop stagger in
every game that has both.** [EXT]
**Normal stop stagger range 150–467 ms, median ≈ 300 ms.** Studio positions: Nolimit 150–375,
Relax 210, Paperclip 467 (the slowest), san-quentin 956 inside its feature only.

Ours: `[SDK] perReelDelayStep = 0.15 s`, all five reels launched in the same tick from
`stopOnStops()`, land times `[1.00, 1.15, 1.30, 1.45, 1.60] s`, cascade span **1.6 s**. Asymmetry is
correct; **150 ms is at the absolute floor of the measured band** and matches only blood-shadow-2's
front-loaded tail (150/150).
`[S1] dropStagger = 70 ms` used for **both** start and stop. 70 ms is **2.1× to 6.7× faster than any
measured game's stop stagger**, and the game therefore has no arrival choreography at all.

> **SPEC M1.2.** Stop stagger **280 ms** per reel (median of the 150–467 ms [EXT] band; five reels →
> 1120 ms cascade). Start stagger **40 ms** (0.14× the stop stagger, inside the measured 0–0.28×
> band). Front-load the arrival like blood-shadow-2 if the total must stay short:
> **[300, 300, 260, 260] ms** — same 1120 ms total, last two reels 13 % tighter. [EXT] blood-shadow-2
> uses 217/200/150/150 = a 31 % tightening.

### M1.3 Cruise speed and motion blur

| Game | Studio | Cruise (cells/s) | Cruise (px/s) | Symbol pass | Motion blur |
|---|---|---:|---:|---:|---|
| motor-ways | Paperclip | **7.5** | 1 643 | 133 ms | yes |
| hazakura | Relax | **14.94** | 3 474 | 66.9 ms | yes, vertical |
| punk-rocker | Nolimit | 20.4 | 6 060 | ~49 ms | yes, symbol art NOT legible |
| bushido | Nolimit | **29.3** | 7 200 | ~34 ms | yes |
| mental | Nolimit | ~1 cell/frame | — | — | yes; **already-stopped reels stay pixel-crisp in the same frame** |
| graffiti-ways | Colorful Play | n/a (gravity drop) | — | — | **no** |

**Range 7.5–29.3 cells/s — a 3.9× spread, and it is a deliberate studio signature.** [EXT]
Motion blur present in 9 of 10; the one exception has no reels. Type is always **vertical
directional smear, applied per reel**, and mental proves it is per-reel and not a full-screen filter.

Ours: `[SDK]` the roll law is **`positionsPerSecond = stripLength × 1.5 × speedMul`** — 1.5 full
*strip rotations* per second, not a fixed cells/s. Resolved:

| Strip | Length | cells/s | px/s | vs fastest [EXT] (29.3 cells/s) |
|---|---:|---:|---:|---:|
| base | 40 | 60 | 6 960 | **2.0×** |
| free spins (natural) | 1 170 | **1 755** | 203 580 | **60×** |
| buy tier 2 free spins | 2 406 | **3 609** | 418 644 | **123×** |

At 3 609 cells/s on a 116 px cell the reel advances **6 977 px per frame at 60 Hz — 60 whole cells
per frame.** No symbol is on screen for a single frame. `[SDK]` also fixes the blur at a **constant
`BlurFilter.strengthY = 9`, explicitly "not scaled by strip length, speedMul or reel index"**, so the
same 9 px blur covers 60 cells/s and 3 609 cells/s. The free-spins reel is not a fast reel — it is
undifferentiated grey noise, and the free-spins round is the highest-attention moment in the game.

> **SPEC M1.3.** Replace the rotations-per-second law with a **cells-per-second law: 20 cells/s**
> (`pxPerSecond = 20 × cellH`; at 116 px = 2 320 px/s), identical for base and free spins regardless
> of strip length. 20 cells/s sits between hazakura's 14.94 and punk-rocker's 20.4 [EXT] and gives a
> **50 ms symbol pass**, close to punk-rocker's ~49 ms. Scale blur with speed:
> `strengthY = clamp(cellsPerSecond × 0.45, 0, 12)` → 9 px at 20 cells/s, which preserves the current
> look at the corrected speed. [ESTIMATE] on the 0.45 coefficient; it is chosen to leave the shipped
> value unchanged at the new cruise speed.

---

## M2 — Reel stop: deceleration and overshoot

### M2.1 Overshoot amplitude

| Game | Studio | Overshoot (cell) | Overshoot (px) | Return / settle | Oscillations |
|---|---|---:|---:|---:|---:|
| tombstone | Nolimit | **0.000** | 0 | 0 (stops dead, post-stop frames pixel-identical) | 0 |
| true-grit | Nolimit | **0.000** | 0 (floor 0.005) | 200 ms monotonic ease-out tail | 0 |
| san-quentin | Nolimit | **0.000** | terminal ease only, 0.06 cell | 33 ms | 0 |
| blood-shadow-2 | Nolimit | **0.053** | 9 | 33–100 ms | 0 |
| motor-ways | Paperclip | **0.11** | 17–37 | 200–250 ms | 1 |
| punk-rocker | Nolimit | **0.121** | 35.8 | 150 ms from peak | 1 + a 2.0 px counter-bounce at +83 ms (6.0 Hz, ζ ≈ 0.6) |
| hazakura | Relax | **0.173** | 40.3 | 150 ms, parabolic | 1 |
| mental | Nolimit | **0.195** (0.13–0.21) | 60 | 50 ms median (33–84) | 1 |
| bushido | Nolimit | **0.215** | 53 ± 1 | 133 ms peak→rest, 1 px undershoot | 1 |

**Divergence — but bounded.** Three Nolimit titles (tombstone, true-grit, san-quentin) have **zero**
overshoot; six games overshoot between 0.053 and 0.215 cell. **No measured game exceeds 0.215 cell
and no measured game oscillates more than once.** [EXT] The only counter-bounce with a number is
punk-rocker's **2.0 px on a 297 px cell = 0.0067 cell**.

Two mechanisms worth copying verbatim:
- **hazakura**: `offset(s) = 40.3 × 4s(1−s)` over **150.0 ms** — a parabola, launch velocity
  966 px/s, linear decel 14 400 px/s², **non-zero endpoint velocity so it hard-snaps to rest**. Not a
  damped spring. [EXT]
- **bushido**: **53 px ± 1 on every reel, base and free spins, fast reel and 4.3×-slower anticipated
  reel.** The landing is authored as a constant, not simulated from velocity. [EXT]

Ours: `[SDK] overshootSymbols = 0.2` (23.2 px on a 116 px cell) — **exactly inside the band, at
mental's 0.195 and bushido's 0.215.** Correct. The problem is the return: `bounceDuration = 0.18 s`
with `back.out(2.5)`. `back.out(s)` peaks at `1 − 2s/(3(s+1))`; at s = 2.5 the peak value is
**1.18896**, so the spring back up overshoots the target by **18.9 % of 23.2 px = 4.39 px =
0.038 cell** — **5.6× punk-rocker's measured 0.0067 cell counter-bounce**, on top of four games that
have none at all.

`[S1]` the drop tween is `outBack` over a 524 px fall. `outBack` peaks at **+10.00 % at t = 0.580**,
so every symbol overshoots by **52.4 px = 0.61 cell** and does not cross its resting line until
t = 0.370 — **271 ms, 63 % of the tween, spent past the target.** That is **2.8× the largest
overshoot in the corpus** and ~44 px of the bottom row is clipped by the grid mask while it happens.

> **SPEC M2.1.** Keep `[SDK]`'s 0.2 cell overshoot — it is already inside the measured band.
> Change `bounceEase` from `back.out(2.5)` to **`back.out(1.0)`**, whose peak is **1.03704** → a
> counter-bounce of 0.859 px on a 116 px cell = **0.0074 cell**, matching punk-rocker's measured
> 0.0067 cell to within 10 %. `back.out(2.5)` peaks at 1.18896 → 0.038 cell, **5.6× too large**.
> Set `bounceDuration = 0.15 s` — punk-rocker 150 ms, hazakura 150.0 ms, bushido 133 ms; the shipped
> 180 ms is 20 % above the top of the measured 33–150 ms settle band.
> `[S1]`: replace `outBack` on the drop with `power2.out` and add a separate 0.2-cell overshoot leg —
> never let the fall tween's own overshoot scale with fall distance.

### M2.2 Deceleration profile

| Game | Studio | Decel behaviour |
|---|---|---|
| hazakura | Relax | **Zero easing frames.** Constant 57.9 px/frame right to the landing frame, then the 150 ms parabola. |
| blood-shadow-2 | Nolimit | **Single frame.** ≥72 px/frame → 0 across one 16.7 ms interval; settle is a 9 px snap-back over 1–2 frames. |
| tombstone | Nolimit | 135 px (0.49 cell) of travel in the final ~90–95 ms, no bounce. |
| bushido | Nolimit | arrival→rest 167 ms, peak→rest 133 ms. |
| mental | Nolimit | overshoot peak → settled in 33–84 ms, profile peak → ~27 % of peak → 0. |

**Convention: the deceleration is short. The longest measured "final approach" is 200 ms
(motor-ways settle) and two games use effectively zero.** [EXT]

Ours: `[SDK] decelDuration = 0.82 s` on a normal stop, `power2.out`. **That is 4.1× tombstone's
95 ms final approach and 5.5× hazakura's zero.** The reel spends 820 ms visibly slowing. This is the
single largest contributor to the "mushy, not crisp" read on the stop.

> **SPEC M2.2.** `decelDuration = 0.18 s`, ease `power3.out`, with the last **0.5 cell** of travel
> covered in the final **95 ms** (tombstone's measured figure). Total stop = 0.18 decel + 0.15 bounce
> = **0.33 s**, replacing 1.00 s. The reel then rolls at full speed for 0.67 s longer before braking,
> which preserves the existing 1.0 s land time per reel without changing the stagger schedule.

---

## M3 — Landing settle: the strongest convention in the corpus

**Squash / stretch on symbol landing, all ten games:**

| Game | Studio | Squash/stretch | What happens instead |
|---|---|---|---|
| mental | Nolimit | **NO** | brightness transient decays in place, 267–366 ms (median 300). Cross-correlation matches at a single integer vertical shift throughout the settle — impossible if height changed. |
| tombstone | Nolimit | **NO** | single-frame, **non-translating** pop **33 ms after rest, lasting 33 ms**. |
| punk-rocker | Nolimit | **NO** | scatter-land white blow-out: onset→peak **17 ms**, decay **166 ms**, total **183 ms**. |
| san-quentin | Nolimit | **NO** | `symbolLandScaleOvershoot = 1.0`. Life added **170 ms later** by a selective dim (220 ms). |
| blood-shadow-2 | Nolimit | **NO** | red chroma tint, **attack 0 ms, linear decay 167 ms**, ΔV 7.9 / ΔY 5.2. "Symbol geometry never deforms anywhere in this game." |
| bushido | Nolimit | **NO** | rigid whole-reel translation; post-settle correlation floor **0.9957**. |
| true-grit | Nolimit | **NO** | **13 consecutive pixel-identical frames** after lock. Impact comes from the blur and a 117 ms alpha fade during the drop. |
| hazakura | Relax | **NO** | "rigid whole-reel translation only". |
| motor-ways | Paperclip | **NO** | a **non-translating** landing animation runs **233 / 250 / 317 / 217 ms after the reel is positionally at rest**. |
| graffiti-ways | Colorful Play | **NO** | post-rest **swell**: arrives at scale **1.000**, grows to **1.155** (range 1.139–1.167) over **179 ms** (150–217), eases back over **243 ms** (183–267). Total **430 ms**. Monotonic — **never goes below 1.0**. |

**10 / 10. Not one measured commercial game deforms a symbol on landing.** [EXT] This is the
strongest agreement in the entire corpus and it crosses all four studios.

Three replacement families, all of which run **after** the reel is at rest and **do not translate**:
1. **Nothing** (bushido, hazakura, punk-rocker, san-quentin, true-grit).
2. **A colour/luma transient in place** — blood-shadow-2 (0 ms attack, 167 ms linear decay),
   mental (267–366 ms glow), punk-rocker (17 ms attack, 166 ms decay).
3. **A post-rest uniform scale swell** — graffiti-ways (1.000 → 1.155 → 1.000 over 430 ms),
   tombstone (33 ms delay, 33 ms pop), motor-ways (217–317 ms).

Ours: **both builds deform, hard.**

`[SDK]` `landingRich` (fires on every visible symbol of a teased reel, and on every wild/scatter):
`compressScaleY 0.626 / compressScaleX 1.597` over **45 ms** `power3.in` → `overshootScaleY 1.288 /
X 0.626` over **180 ms** `back.out(3)` → settle **140 ms** `elastic.out(1.2, 0.5)`, plus a
**5.4° rotation kick** over 90 ms. That is a **37.4 % squash, a 28.8 % stretch and a rotation**.
`landBounceSubtle` (every other symbol): `0.83 / 1.2048` then `1.096 / 0.9124`, 312.5 ms total.
No measured game has any of it, and **no measured game rotates a landing symbol at all.**

`[S1]` `1.18 / 0.82` for 70 ms → `0.92 / 1.10` for 95 ms → `outBack` 160 ms = 325 ms, and it is
fired **after the drop tween resolves, i.e. at zero velocity** (`grid.js:666`).

`[SDK]` also translates the whole board on every reel stop: `boardThud` 2.2 px, **4 px on the last
reel**, return 0.2 s / 0.45 s `elastic.out(1.1, 0.4)`, plus a per-reel `columnThunk` dip of 3 px.
A board-wide translation on each reel stop is **ruled out** by three games: bushido reports a
post-settle correlation floor of 0.9957, true-grit reports 13 pixel-identical frames after lock, and
mental reports already-stopped reels pixel-crisp in the same frame a later reel is still smearing.
If the board jolted on reel 3's stop, reels 1 and 2 could not be pixel-identical. [EXT]-derived.

> **SPEC M3.** Set every landing scale to **1.000** — `compressScaleY/X`, `overshootScaleY/X`,
> `squashScaleY/X`, `stretchScaleY/X`, `rotationKickDeg`. Set `boardThud.ampPx` and
> `columnThunk.dipPx` to **0**.
> Replace with **one** non-translating beat, chosen per symbol class:
> - **Royals / low symbols**: additive white flash, **attack 0 ms, linear decay 167 ms**, peak
>   alpha 0.35. (blood-shadow-2's measured envelope. [EXT])
> - **Premium symbols**: uniform scale swell **1.000 → 1.155 over 179 ms `power2.out` → 1.000 over
>   243 ms `power2.inOut`**, total 430 ms, starting **on the frame the reel reaches rest**, never
>   dipping below 1.000. (graffiti-ways' measured envelope. [EXT])
> - **Scatter**: white blow-out over the full cell, **17 ms attack, 166 ms decay, 183 ms total**.
>   (punk-rocker's measured envelope. [EXT])
>
> The whole point of the swell family is that it starts **after** motion has stopped. `[S1]`'s squash
> already fires at zero velocity — that timing was right; the deformation was wrong.

---

## M4 — Anticipation

### M4.1 Which school

| School | Games | Mechanism |
|---|---|---|
| **Hold** (reel keeps full speed, lands later) | tombstone, punk-rocker, blood-shadow-2, motor-ways | `anticipated_reel_slows_down: false`. The reel is simply not told to stop yet. |
| **Slowdown** (reel legibly slows) | bushido, mental | bushido: **120 → 28 px/frame, a 4.3× step change to a new constant speed**, so individual symbols become readable. mental: the **whole spin** is slowed from reel 1. |
| **None** | true-grit, hazakura, san-quentin, graffiti-ways | true-grit: 7 stop sequences, all 95 ms, including the one that buys a 239× feature. hazakura: replaced by a **2733 ms post-settle scatter hold**. san-quentin: replaced by **subtractive dimming of the already-stopped reels**. |

**4 hold / 2 slowdown / 4 none.** [EXT] There is no majority mechanism. What every game that does
tease agrees on: **the anticipated reel never ramps — it either holds one constant speed or steps to
another constant speed.** No measured game decelerates continuously through the tease.

### M4.2 Added hold and escalation

| Game | Studio | Baseline gap | Anticipated gaps | Ratio | Escalates? |
|---|---|---:|---|---:|---|
| blood-shadow-2 | Nolimit | ~105 | +350, +217 ms | 3.33, 2.44 | **backwards** — reel 5 gets less than reel 4 |
| mental | Nolimit | 292 | 467 / 483 / 450 ms | 1.61 | **no — flat across all four reels** |
| motor-ways | Paperclip | 467 | +2530 (r3), +3760 (r4) | 2.1, 2.4 | **yes, 1.49×**; and the leading reels **compress to 333–380 ms (0.76× normal)** |
| tombstone | Nolimit | 341 | +2422 ms | **7.1** | n/a — 1 reel only, and it is **reel 4, not the last** |
| punk-rocker | Nolimit | 375 | 517 / 933 / 3482 / 3420 | 1.38 / 2.49 / **9.29** / 9.12 | **yes, then plateaus** |
| bushido | Nolimit | 300 | +2784 ms | 4.3 (speed) | 1 reel only |

**Added hold range 217 ms → 3760 ms. Ratio vs normal gap 1.38× → 9.29×.** [EXT]
Escalation shape: **two games escalate multiplicatively then plateau** (punk-rocker, motor-ways),
**one is flat** (mental), **one runs backwards** (blood-shadow-2). **Nobody escalates linearly.**

motor-ways' compression of the *leading* reels (0.76× normal) is unique in the corpus and is the
cheapest single anticipation idea in it: get the boring reels out of the way faster to reach the
interesting one sooner.

Ours: `[SDK]` `extra = 1.1 × (teaseIdx + 1) × intensityScale` where `intensityScale = 1.4` at
3+ scatters, `stopDuration = 1.4 + extra`, `teaseDelay = reelIdx × 0.15 + 0.35 × (teaseIdx + 1)`:

| teaseIdx | extra (2 SC) | stopDuration | decelDuration | added hold vs the 0.15 s normal gap |
|---:|---:|---:|---:|---:|
| 0 | 1.10 | 2.50 s | 2.32 s | +1.50 s = **10.0×** |
| 1 | 2.20 | 3.60 s | 3.42 s | +2.60 s = 17.3× |
| 2 | 3.30 | 4.70 s | 4.52 s | +3.70 s = 24.7× |
| 3 | 4.40 | 5.80 s | 5.62 s | +4.80 s = 32.0× |

Worst case (2+ scatters stacked on reel 0, intensity 1.4): reel 4 lands **9.56 s** after
`stopOnStops`. punk-rocker's full anticipated spin is comparable (1600 + 517 + 933 + 3482 + 3420 ≈
9.95 s), so the **total** is defensible. Two things are not:

1. **The very first teased reel is already at 10.0× the normal gap** — above punk-rocker's 9.29×
   *maximum*, which it only reaches on reel 4 after two mild reels at 1.38× and 2.49×. There is no
   ramp-in.
2. **`decelDuration` is `stopDuration − 0.18`, so the teased reel decelerates continuously for
   2.32–7.38 s**, with the blur release tween stretched over the same window. No measured game does
   this. bushido steps to a new constant speed; the four hold-school games change nothing about the
   motion at all.

`[S1]` anticipation is 1.7× slow + a 200 ms pause per reel, wall clock to resolution up to
**5954 ms**, and the trigger is purely retrospective (`cum >= 2` scatters already landed) with **no
forward-looking "can it still hit?" gate** — 2 scatters on reels 3+4 produce no tease at all.

> **SPEC M4.2.** Hold school, constant speed, no ramp:
> - Keep the reel at **cruise speed** through the whole tease; run the **normal 0.18 s
>   decel + 0.15 s bounce** at the end. `decelDuration` must never scale with the tease.
> - Added hold ladder, 4 reels: **+0.55 s, +1.10 s, +3.10 s, +3.10 s** (ratios 4.7× / 8.4× /
>   22× / 22× against a 280 ms gap). This reproduces punk-rocker's measured shape: two mild reels,
>   then a jump, then a plateau. [EXT] punk-rocker added holds were 142 / 558 / 3107 / 3045 ms.
> - **Compress the leading (non-teased) reels to 0.76× the normal stagger — 213 ms instead of 280 ms**
>   once the tease is armed. [EXT] motor-ways, measured 333–380 ms against its 467 ms normal.
> - Add a forward-looking gate: only tease reel *r* if a scatter landing on *r* can still complete a
>   trigger. `[S1]` marks every remaining reel unconditionally.

### M4.3 Anticipation lighting

| Game | Studio | Marker | Pulse period | Measured detail |
|---|---|---|---:|---|
| bushido | Nolimit | vertical flame strips on both reel edges | **700 ms (630–780)** | luminance mean 208, swing **±2.5 %**, RGB peak (232,220,120) → trough (231,211,105). **Ignition is a 1-frame hard cut, 81 → 203 luma. Extinction is a 1-frame hard cut, 203 → 99, fired 15 ms after the deepest overshoot and 152 ms BEFORE the reel finishes settling** — the light goes out on the logical stop, not the visual one. |
| tombstone | Nolimit | amber-gold vertical beam | **none** | +50 % luminance, onset 33 ms, flicker ±12 % around mean 133 with **no periodic component**. |
| punk-rocker | Nolimit | full-column fire overlay + **the header marquee scrambles its own copy** | not measurable | "243 Win ways" degrades to a punctuation string **10 glyphs long at low tension, 22 at high**. The escalation is encoded in the length of the garbage. |
| mental | Nolimit | per-cell **Fire Frame**, persists for the whole round | not measurable | up to 5 positions per run; a scatter landing *into* an existing frame is the payoff. |
| motor-ways | Paperclip | **no marquee** — event-driven flash per landing scatter | **none** | attack **17 ms**, peak **+63 %** luma, decay to 50 % **250 ms**, to baseline **400 ms**; between flashes the board sits at a **−7 % dim**. |
| blood-shadow-2 | Nolimit | **nothing** | — | anticipated reels are **pixel-indistinguishable** from a normal spin. The whole tease is 350 ms of hold plus a hiss layer. |
| san-quentin | Nolimit | **subtractive** — the already-stopped reels fade down | — | dim latency **57 ms** (30–80) after reel 3 rests, ramp **372 ms** (350–400), luminance drop **7–61 % and content-aware**: participating symbols, wilds and multipliers stay at full brightness. |

**There is exactly one measured marquee pulse period in the entire corpus: bushido's 700 ms.**
Three games have no periodic pulse; two have no lighting at all; one directs attention by taking
light away instead of adding it. Do not build a pulsing marquee on the assumption that it is
standard — it is one game out of ten.

Ours: `[S1]` police lights alternate red/blue every **230 ms** at α 0.6 ↔ 0.12 across **0.95 × grid
width, 1.5 × grid height**, plus a siren, plus per-column dim/glow/frame at α 0.2/0.85/1.0. That is a
3.0× faster alternation than the only measured pulse (700 ms) and a full-screen treatment where six
of seven measured teases are per-reel or absent.
`[SDK]` has a `tease` block with camera POV dolly and a `postTeaseHoldMs = 400`, and the audio event
`tease-riser` exists at volume 0.26 but **`devRuntimeDispatches: false` — it never fires.**

> **SPEC M4.3.** Per-reel, not full-screen. Vertical strips on both edges of the pending reel.
> **Ignite in 1 frame (16.7 ms) as a hard cut** from board luma to +150 %; **extinguish in 1 frame,
> 150 ms before the reel finishes settling**. If pulsing at all: **period 700 ms, luminance swing
> ±2.5 %** — a barely-moving shimmer, not a blink. All values bushido [EXT].
> Additionally dim the already-settled reels **content-aware**: ordinary symbols to 0.55 alpha over
> **372 ms starting 57 ms after the previous reel rests**; scatters, wilds and multiplier cells stay
> at 1.0. [EXT] san-quentin.

### M4.4 Anticipation audio

| Game | Studio | Type | Duration | Level | Pitch sweep |
|---|---|---|---:|---|---|
| bushido | Nolimit | repeating drum, 340–550 Hz band | — | bed **−40 dB, flat** | **no** |
| punk-rocker | Nolimit | sustained broadband bed | **7300 ms** | **+4.5 dB** over spin, centroid 1284–1976 Hz | **no** |
| motor-ways | Paperclip | sustained ~1200 Hz tone + sub-bass rumble | **4300 ms** | hush **−10 dB**, then build **+11 dB** | **no** |
| blood-shadow-2 | Nolimit | broadband noise, 500–8000 Hz | **860 ms** | **0 dB** change | **no** |
| graffiti-ways | Colorful Play | hit, then **decay to silence** | 1000 ms decay | **−39.9 → −62.3 dBFS**, then a 200 ms silent trough | **no** |
| san-quentin | Nolimit | **none** — `anticipationAudio: false` | — | spinning-phase and stopping-phase band levels within **0.7 dB** | — |

**Five games have a measurable anticipation bed. Not one of them is a pitched riser.** [EXT] Four are
flat or sustained broadband; one decays into silence — the opposite of a crescendo.

Miss resolution: motor-ways has **no miss stinger at all**, cut in **250 ms**. graffiti-ways decays
into silence over 1000 ms. bushido's resolve hit is **−31.4 dB, leading the deepest overshoot by
10 ms**.

Ours: `[S1] tension(step)` is a **saw at 280 + 55·step Hz gliding ×1.25 (+3.863 st) over 340 ms** —
a pitched riser, which no measured game uses — and `stopSweat()` is a hard `src.stop()` with no fade.

> **SPEC M4.4.** One looping broadband bed, **500–8000 Hz**, no pitch movement, faded in over
> **1000 ms** at tease arm. Level **+5 dB over the base spin bed** (punk-rocker's measured 4.5 dB).
> On a **miss**: fade to zero over **250 ms** with **no stinger** (motor-ways [EXT]).
> On a **hit**: a single broadband transient at **+9 dB over the bed**, fired **10 ms before the
> reel's deepest overshoot frame** (bushido [EXT]: resolve hit −31.4 dB against a −40 dB bed, leading
> the overshoot peak by 10 ms).

---

## M5 — Win reveal

### M5.1 Settle → reveal: the beat before anything happens

| Game | Studio | Board settled → first highlight | Board settled → amount visible |
|---|---|---:|---:|
| motor-ways | Paperclip | **100 ms** | +100 ms label gap, stage-1 label 570 ms |
| bushido | Nolimit | 116 ms dim (factor 0.90), then **733 ms frozen** | **900 ms** |
| hazakura | Relax | 233–317 ms (dim transition 130 ms) | 233–317 ms |
| tombstone | Nolimit | **388 ms** frozen board | **1723 ms** (388 freeze + 1333 ms kill animation) |
| san-quentin | Nolimit | **880 ms** | 880 ms |
| blood-shadow-2 | Nolimit | 0 ms (meter fills immediately, 367 ms) | **833 ms** (win label) |
| punk-rocker | Nolimit | 1 frame dim, highlight draws in **150 ms** | — |

**Range 100–900 ms of held, still board between the last reel settling and the win appearing.
Median ≈ 300 ms.** [EXT] bushido's is explicitly a **pixel-frozen** board, not a slow animation.

Ours: `[S1]` win presentation begins immediately after `Promise.all(normals)` resolves — **0 ms**.
`[SDK]` `preTallyQuietBeatMs = 450` exists but is `payModel === 'lines'` only and
**`preTallyQuietBeatActiveInVice: false`** — the ways build has **no pause before the first reveal.**

> **SPEC M5.1.** Insert a **300 ms** frozen hold between the last reel settling and the first
> highlight, on every winning spin, in both builds. Nothing moves during it. `[SDK]` already has the
> constant (450 ms) and the code path — remove the `payModel === 'lines'` gate and set it to 300 ms.

### M5.2 Reveal mode and highlight style

**All-at-once: 7 of 10** (mental, tombstone, punk-rocker, blood-shadow-2, bushido, true-grit,
hazakura). **Sequential: 3 of 10** (san-quentin, motor-ways, graffiti-ways). [EXT]

Sequential cadence where measured:
- **san-quentin**: first connection holds **675 ms**, every subsequent one advances at **350 ms**,
  **`connectionGapMs: 0` with a crossfade — both labels on screen at the handover, no dead frame.**
- **graffiti-ways**: connection display 350–750 ms, gap 150–500 ms.
- **motor-ways**: stage 1 (`0.10×7`) **570 ms**, then it flips to the product (`0.70`).

Highlight geometry — this is where our builds are most obviously "generic":
- **bushido**: **one contiguous outline path** enclosing every contributing cell. Ignites white on
  all cells simultaneously, then **sweeps orange left→right over 420 ms in lockstep with the
  counter.** Not 36 lines for a 36-way win.
- **hazakura**: **single continuous polyline** around the connected group, all ways simultaneously.
- **punk-rocker**: gold ornate picture frame per winning cell, drawn in **150 ms**, then **left
  alone** — no cycling, persists ≥2100 ms.
- **san-quentin**: frame colour tracks the **symbol tier, not the win size** — blue for low, green/
  yellow for mid, red/pink for high. "A deliberate refusal to use colour as a value channel."
- **motor-ways**: per-way **label** colour tiers by value instead — green below ~10× bet, magenta
  above (threshold bracketed 8.5–11.4× bet).
- **gates-of-olympus-1000** (Pragmatic): cyan rounded-rect outline per cell with the value printed
  inside the cluster.

**Divergence on the colour channel is total and deliberate: san-quentin refuses to encode value in
colour, motor-ways encodes it only in the label, Pragmatic uses one fixed colour.** Pick one and be
consistent; do not do all three.

Non-winner dim: present in **7 of 10** (san-quentin, motor-ways, graffiti-ways, hazakura,
punk-rocker, bushido, true-grit). Depth **−10 %** (bushido, `dimFactor 0.90`) to **−61 %**
(san-quentin, content-aware). Fade-in **130 ms** (hazakura) to **372 ms** (san-quentin).

Ours: `[SDK]` **`waysImmersiveConfig.dimAlpha = 1.0` — there is no dim at all**, and the tuning file
explicitly instructs "the classic non-immersive path would snap non-winners to 0.25 — do not build
that." The rejection was right (0.25 is deeper than any measured game); the replacement is missing.
`[S1]` has no dim either.

> **SPEC M5.2.** Non-winner alpha **0.60** (−40 %, inside the measured −10 % to −61 % band), tween in
> over **200 ms** `power2.out`, restore over **250 ms**. Content-aware: **scatters, wilds and
> multiplier cells stay at 1.0** [EXT] san-quentin.
> Highlight: **one contiguous outline path** around all cells of a connection (bushido, hazakura
> [EXT]), drawn in **150 ms** (punk-rocker [EXT]), then static — no cycling, no per-cell boxes.
> Sequential builds only: first connection **675 ms**, subsequent **350 ms**, **crossfade with 0 gap
> and 80 ms of label overlap** [EXT] san-quentin. `[SDK]` currently uses 600 ms / 380 ms flat with a
> hard `clearWinLines()` swap — the cadence is inside the band, the crossfade is missing.

### M5.3 Symbol win animation

| Source | Frames | fps | Duration |
|---|---:|---:|---:|
| tombstone [EXT] | — | — | **1333 ms** bespoke per-character kill animation |
| bushido [EXT] | — | — | 420 ms outline sweep, no per-symbol animation |
| true-grit [EXT] | — | — | symbol pulse period **142 ms ± 17** |
| Stake Engine reference (`feel/06`) | 60 | 30 | 2000 ms (high), 1966.7 ms (low) |
| **`[SDK]` `prem_a/b_win`, `car_win`, `koffer_win`** | **48** | **12** | **4000 ms** |
| **`[SDK]` `scatterwin`** | **67** | **15** | **4467 ms** |
| **`[SDK]` `scatteridle`** | 90 | 10 | 9000 ms seamless loop |
| `[SDK]` `landSheets` | — | — | **`[]` — empty, no landing sheets exist** |
| `[S1]` `SYMBOL_ANIM` | — | — | **`{}` — all symbol animation disabled; every symbol is a static PNG** |

`[SDK]`'s win sheets run at **12 fps**, against a 30 fps authoring convention in the Stake reference
and **3.0× tombstone's measured 1333 ms**. A 12 fps sheet on a 60 Hz display holds each frame for
**5 frames** — that is the "schlecht animiert" read, and it is a re-export, not a code change.

`[S1]`'s fallback when `SYMBOL_ANIM = {}` is `_juiceWin`, whose only differentiation between symbol
kinds is a scale factor spanning **1.18 (royal) → 1.32 (scatter)** — a **12 % spread**, visually
indistinguishable. The scatter, the most important symbol in the game, gets the same procedural pop
as a K.

> **SPEC M5.3.** Re-export every win sheet at **30 fps** and **40 frames = 1333 ms** (tombstone's
> measured per-symbol win animation [EXT]). Scatter win at **30 fps × 40 frames = 1333 ms**.
> Keep the 9 s idle loop; add **no** landing sheets (see M3 — landing is a flash or a swell, not an
> animation). Per `feel/06` [MEASURED from the Stake SDK], premium symbols differ from lows by
> **bone/layer count (1.3–3.2×, centre ≈ 2.0×), not by a bigger scale envelope** — so do not widen
> `[S1]`'s 1.18–1.32 pop spread; replace it with real art.

---

## M6 — Multiplier feedback

This is the owner's stated primary complaint. It is also the moment where the corpus agrees most
sharply and where our two builds diverge most from it.

### M6.1 The punch

| Game | Studio | Peak scale | Rise | Settle | Total event | Undershoot |
|---|---|---:|---:|---:|---:|---|
| true-grit | Nolimit | **1.15 ± 0.05** | 150 ms to peak | — | **500 ms** | — |
| tombstone | Nolimit | **1.16** | — | **317 ms** | 317 ms | **no** |
| san-quentin | Nolimit | **1.6 ± 0.15** | **200 ms** | **200 ms** | **533 ms** (reveal total) | — |
| motor-ways | Paperclip | scale-in with overshoot | 166 ms in | — | **270 ms** (whole swap) | — |
| punk-rocker | Nolimit | — | impact→badge readable **117 ms** | smoke clear 380 ms | **516 ms** | — |
| blood-shadow-2 | Nolimit | badge scale-in **0 ms — hard cut**, 67 ms after land | — | — | 733 ms (full transform) | — |
| Stake reference (`feel/06`) | — | 1.16 | 366.7 ms | 633.3 ms | 1000 ms | yes (0.90 second squash) |

**Two independent measurements agree at 1.15–1.16. One (san-quentin) sits at 1.6.
Total event duration 270–533 ms in five of six games.** [EXT]

Ours: `[SDK] expandWildMultiPop = 1.45` over `expandWildMultiPopTime = 0.42 s`. **1.45 is 25 % above
the 1.15–1.16 convention** and 420 ms is at the top of the 270–533 ms band. That is literally
"poppt langsamer, weirder" — bigger than the reference and slower than four of the five games.
`[S1]` has **no multiplier punch that runs at all**: `setFSMultiplier(m)` is
`multBoxText.text = "x" + m` (`ui.js:1049`), an instant text assignment with no tween and no sound.
`flashMultiplier()` — a fully implemented 130/180/150/240/170 ms pop — **is never called.**

### M6.2 The value swap must be hidden

| Game | Studio | Mechanism |
|---|---|---|
| true-grit | Nolimit | **50 ms blank frame** — the old value is gone and the new one has not appeared. "The blank gap is what sells the change." Then 150 ms rise to a starburst peak, 500 ms total. |
| motor-ways | Paperclip | **shrink-out 66 ms → 33 ms (2 frames) with both values absent → scale-in 166 ms with overshoot.** Total swap **270 ms**. |
| Stake reference | — | swap at **peak scale 2.0** (upgrade path) or at **minimum scale 0.1** (combine path). |

**Three mechanisms, one principle: never cross-fade a digit. Hide the swap behind a gap or an
extreme scale.** [EXT] + [MEASURED, `feel/06`]

Ours: neither build hides anything. `[S1]` assigns the text directly. `[SDK]`'s tower-multiplied
combo shows the **final** amount immediately and the tuning file records the resulting bug verbatim:
*"a Vice tower win holds 1250 ms while showing a static final amount"* — **1250 ms of dead hold with
nothing on screen changing.**

### M6.3 Multipliers do not travel

| Game | Studio | Collect/travel animation |
|---|---|---|
| tombstone | Nolimit | `collect_travel_ms: null` |
| san-quentin | Nolimit | `travelToTarget: false` — "The multiplier never travels." |
| true-grit | Nolimit | `collect_travel_animation: false`, `collect_travel_ms: 0` — "xBomb collects **in place**" |
| punk-rocker | Nolimit | `collect_travel_animation: false` |
| blood-shadow-2 | Nolimit | `collect_travel_exists: false` |
| graffiti-ways | Colorful Play | none |
| motor-ways | Paperclip | none |
| mental | Nolimit | not measurable |
| bushido, hazakura | Nolimit / Relax | no multiplier mechanic |

**Seven of seven games with a multiplier and a measurable answer: no travel, no flight path, no
collect ceremony.** [EXT]

This directly contradicts the Stake Engine reference, whose collect is a **500 ms `quartInOut`
convergence with 0 ms stagger** and a **4300 ms total ceremony** (`feel/06` §3), and contradicts
`feel/06`'s recommended 60–120 ms stagger ladder. **Per rule 3, `[EXT]` wins.** The commercial
answer is that values resolve **in their own cells** and the multiplication is shown as a two-stage
label, not as motion.

Where the two-stage reveal is measured:
- **motor-ways**: per-way label shows `0.10x7` for **570 ms**, then flips to `0.70` after a
  **50–100 ms** gap. "The player is shown the multiplier being applied before they see the money."
- **true-grit** (xBomb): detonation → multiplier update **300 ms** → colour ignite **400 ms** →
  raw values shown **900 ms** → multiplied values **+200 ms** → total event **2100 ms**.

Ours: `[S1] multiplyWin()` is a **1608 ms** ceremony built entirely around a **320 ms `inQuad` token
travel** from the badge to the centre — the one thing no measured game does — with **no shake, no
flash, no ring, no particle**, and the arrival sound is `win(2)`, the same 5-note arpeggio used for a
15× base win. `[SDK]` declares `multi-fly`, `multi-collect` and `multi-apply` as sound events and
sets **all three to `volume: 0, enabled: false`, with `devRuntimeDispatches: false`** — the runtime
never fires them.

### M6.4 Placement in the round, and colour

| Game | Studio | When the increment fires | Colour by value |
|---|---|---|---|
| motor-ways | Paperclip | **deferred 1450 ms**, until after the last win label clears | no (badge colour fixed) |
| true-grit | Nolimit | **420 ms after board lock**, *before* the win is evaluated | **yes** — steel blue-grey at low values, **red-orange with an outer glow** at high; flip observed between **6× and 25×**; the ignition is a separate beat **400 ms after the value itself updated** |
| tombstone | Nolimit | — | no |
| punk-rocker | Nolimit | — | no (red rounded rect, white text, at every value 2–25) |
| graffiti-ways | Colorful Play | — | no (white at every value 2–10) |

**Opposite placements (before the win vs. 1450 ms after it) but the same rule: the multiplier
increment never shares a frame with the win reveal.** [EXT] motor-ways' doc states the reason:
"Incrementing it at the same time as the win would bury the game's core mechanic."
**Colour-by-value: 1 yes, 3 no.** Nolimit's own titles disagree with each other. If you build it,
build true-grit's version — the colour flip is a **separate 400 ms beat after** the number changes,
not simultaneous with it.

> **SPEC M6.** One `playMultiplierEvent(oldValue, newValue)`, total **500 ms**, never overlapping the
> win reveal:
> | t (ms) | Beat |
> |---:|---|
> | 0 | old value scales out to 0 over **66 ms** `power2.in` |
> | 66 | **33 ms with neither value on screen** (2 frames at 60 Hz) |
> | 99 | new value scales in **0 → 1.16** over **166 ms** `back.out(1.7)` |
> | 265 | settle **1.16 → 1.00** over **235 ms** `power2.out`, **no undershoot below 1.00** |
> | 500 | done |
>
> Sources: swap gap 33 ms and scale-in 166 ms = motor-ways [EXT]; peak 1.16 = tombstone [EXT],
> corroborated by true-grit 1.15 and the Stake reference 1.16; settle to 317 ms total = tombstone
> [EXT]; no undershoot = tombstone [EXT].
> **Fire it 1450 ms after the win reveal starts, or 420 ms after board lock on a dead spin.** [EXT]
> **Build no travel path.** Delete `[S1]`'s 320 ms token flight. Where a multiplier applies to a win,
> show the two-stage label in place: `<base>x<mult>` for **570 ms**, a **75 ms** gap, then the
> product. [EXT] motor-ways.
> Change `[SDK] expandWildMultiPop` from **1.45 → 1.16** and `expandWildMultiPopTime` from
> **0.42 → 0.32 s**.
> Wire and unmute `multi-apply` at the 99 ms frame. Leave `multi-fly` and `multi-collect` deleted —
> nothing travels.
> Colour ramp, only if built: two states, low = desaturated, high = red-orange with outer glow,
> flip at **10×** (inside true-grit's measured 6–25 bracket), ignition **400 ms after** the digit
> changes. [EXT]

---

## M7 — Counter roll-up

### M7.1 Curve — a genuine three-way split

| Curve family | Games | Detail |
|---|---|---|
| **Linear** | true-grit (Nolimit), blood-shadow-2 (Nolimit), motor-ways (Paperclip), gates-of-olympus (Pragmatic) | true-grit: rate = `segment amount / 4.80 s`, **constant inside the segment**, rates 3.08 / 3.25 / 5.20 / 5.30 / 10.60 / 30.0 ×bet/s, **rate step is a single frame**, and it **can step down** (5.20 → 3.08). motor-ways: **36.7 ×bet/s** flat with a hard clamp, completion punch 130 ms. blood-shadow-2: constant per-frame increment, rate 3.37 and 4.68 ×/s. Gates: linear with **one** decelerating final step, ≈580 ms for a 0.25× win. |
| **Ease-out** | tombstone (Nolimit), san-quentin (Nolimit) | tombstone: power ease-out, **exponent k = 3.4 ± 0.2**. san-quentin: **easeOutQuad, fitted exponent 2.00 ± 0.03** across three independent roll-ups; `value = start + (target−start)·(1 − (1 − t/D)²)`. |
| **Symmetric S / accelerate-then-decelerate** | mental (Nolimit), punk-rocker (Nolimit), bushido per-spin (Nolimit), hazakura (Relax), graffiti-ways (Colorful Play) | hazakura: **smoothstep `3s² − 2s³`**, fit error ≤3.3 % at every sample. bushido: `u^2.7 / (u^2.7 + (1−u)^2.7)`, 6.2 % of value in the first quarter of the time, 50 % at half. punk-rocker: peak rate lands exactly at the segment midpoint. graffiti-ways: front-loaded — 8 % in the first 200 ms, 50 % at 41 % of duration, peak velocity at 42–48 %. mental: peak rate at 0.55 of the segment. |

**bushido runs two opposite curves in the same game**: the per-spin counter is a symmetric S; the
feature-total counter is front-loaded ease-out with **64 % of the value inside the first 100 ms** and
a 450 ms trickle for the last 10 %.

**No convention on curve. Pick one and never mix within a screen.** [EXT]

### M7.2 What they DO agree on

**(a) Duration is set by tier or segment, not by amount — 8 of 10.**

| Game | Segment / tier duration | Amount-dependent? |
|---|---:|---|
| san-quentin | 1545 ms normal (1420–1680), 4450 ms big win | **no** — explicitly `durationScalesWithAmount: false`; 15.95× rolled in 1.42 s, 15.00× in 1.67 s |
| tombstone | **4100 ms per band** (measured 3925 / 3890 / 4150 / 4300) | no — a 3009× win gets four bands, a 60× win gets two |
| true-grit | **4800 ms per segment** (measured 4.55 / 4.79 / 4.82 / 4.82 / 4.85 / 9.60) | no |
| graffiti-ways | **900–950 ms** | **no** — 28× and 43× take the same time |
| hazakura | **1850 ms** | no |
| punk-rocker | 5000 ms (tier 1), 7667 ms (tier 2) | no — and the **rate falls per tier**: peak 9.6 ×/s → 4.83 ×/s |
| mental | 1283 / 3670 / 3333 ms per segment | no |
| blood-shadow-2, motor-ways | — | **yes** — fixed rate, so duration = amount / rate |

**(b) The counter freezes on the exact round threshold — three independent measurements:**

| Game | Freeze duration | Detail |
|---|---:|---|
| tombstone | **470 ms** | lands dead on 50.00, 100.00, 500.00 |
| mental | **583 ms** at 15×, **700 ms** at 100× | eases out into it: 99.93 → 99.96 → 99.98 → 99.99 → 100.00 (deltas 0.03/0.02/0.01/0.01) |
| punk-rocker | — | the banner upgrade frames read **exactly 25.00** and **exactly 50.00** |

**Convention: freeze on the threshold for 470–700 ms.** [EXT] tombstone's doc puts it best: "the
value **is** the choreography."

**(c) The tier word swap is a hard cut with a hole in the middle — three independent measurements:**

| Game | Shape |
|---|---|
| tombstone | old word scales **up** and out **140 ms** → **150 ms with no word at all and the number frozen** → new word slams in oversized and shrinks **150 ms** → **the counter resumes on the exact frame the new word lands**. Audio does the same: **140 ms dip, 370 ms riser, hit on the word frame.** |
| mental | **hard cut to near-black for 67–83 ms**, number already reading the threshold; fire bloom ignites +33 ms, peaks +117–200 ms; new title readable +66–500 ms; counting resumes +516–583 ms. Two independent measurements, same shape. |
| punk-rocker | `upgrade_is_hard_cut: true`; banner entrance **165 ms from scale 1.6**, exit **185 ms** |

**(d) Tick rate.** hazakura ticks at exactly **20 Hz (50.0 ms, 38 updates)** and its doc states
"rendering it per-frame would be smoother and would look wrong." true-grit updates **every rendered
frame** (0.088 per frame at 5.2 ×/s). Divergence, but hazakura's is the reproducible one.

**(e) Above the top tier, the segments keep coming.** mental's top named tier is 100× on a **66 666×**
game — **0.15 % of cap** — and its final segment ran 100 → 673.20 over **3333 ms with no new tier**.
punk-rocker's top tier is 50× on a **15 000×** game (0.33 % of cap). true-grit generates **one comic
panel per 4.8 s segment**: 1 panel for 15.6×, 2 for 39.8×, 4 for 244.3×. tombstone ran **four bands**
for a 3009× win with only four named cards.

**This reframes the "ladder stops at 120× on a 10 000× game" defect.** Commercial ladders stop just
as early. The defect is not too few names — it is that **above the top threshold nothing changes at
all**: `[S1]` counts 120× and 10 000× in the **same 2500 ms**, with the same word, the same pill
colour and the **same six-note arpeggio** (`sound.js:224`, `min(6, 3+3) = min(6, 3+4)`).

### M7.3 Tier thresholds

| Game | Studio | Thresholds (× bet) | Cap | Top tier as % of cap |
|---|---|---|---:|---:|
| mental | Nolimit | 0 / **15** / 25 / 50 / **100** | 66 666× | 0.15 % |
| punk-rocker | Nolimit | 0 / **25** / **50** | 15 000× | 0.33 % |
| tombstone | Nolimit | entry / **50** / **100** / **500** | — | — |
| san-quentin | Nolimit | plain / explosion (2–15.95) / banner (**15.95–27** bracket) | 150 000× | — |
| motor-ways | Paperclip | one tier, **BIG WIN**, bracketed **16.9–23.6** (likely 20) | 10 000× | — |
| true-grit | Nolimit | panels start **between 10.0 and 15.6** | — | — |
| graffiti-ways | Colorful Play | NICE WIN at 28× and 43.2×; **a 115.3× total got no banner** | 25 000× | — |
| blood-shadow-2 | Nolimit | **none** — a 215.5× win got a 500 ms crossfade panel with no tier label | — | — |
| bushido | Nolimit | none observed to 42.85× | — | — |
| hazakura | Relax | none observed to 14.8× | 50 000× | — |

**Convention: the first big-win banner fires between 10× and 28× bet. Median ≈ 20×.** [EXT]

Ours: `[S1]` 15 / 75 / 120, count-up 1800 / 2150 / 2500 ms, **48 steps with `outQuad` applied to
progress** — so the counter jumps to **4.13 % of the total on tick 1** and decelerates from there,
the opposite of every measured curve except san-quentin's easeOutQuad (which is applied to value, not
to a discrete step index). No mid-count upgrade. Not cancellable.
`[SDK]` marquee gate **15× / 25× / 100× / max** on `MAX_WIN_MULTIPLIER = 5000`, `countDur
[2.6, 3.6, 4.6, 5.6] s`, `holdDur [1.0, 1.2, 1.4, 1.8] s`, `shake [0, 5, 8, 12] px`, `tierScale
[1, 1.16, 1.34, 1.6]`. Below-gate jingles at r<2 / 2–8 / 8–15. **The 15× gate matches mental exactly
and sits at the bottom of the measured 10–28 band — this is correct and should not be touched.**
The `winScreenTiers` registry declares six tiers (0 / 2 / 10 / 50 / 250 / 1000) but the top two are
`implemented: false`, so the highest live band is **50–250× on a 5000× game**.

> **SPEC M7.** Rebuild the roll-up as a **segment generator**, not a tween:
> - Fixed **segment clock of 4100 ms** (tombstone's measured band duration; true-grit uses 4800,
>   punk-rocker 5000/7667 — 4100 is the low, safe end).
> - Segment boundaries at the tier thresholds **15 / 25 / 50 / 100 ×** (mental's measured ladder
>   [EXT]), and **above 100×, a new segment every 4100 ms** until the total is reached — with a new
>   card/panel each time even if there is no new tier word. [EXT] true-grit generates 4 panels for a
>   244.3× win from a 4.8 s clock.
> - Within a segment: **`easeOutQuad`, exponent 2.00**,
>   `value = start + (target−start)·(1 − (1 − t/D)²)` — san-quentin's measured formula, fitted to
>   ±0.03. Tick at **20 Hz (50 ms)**, not per frame [EXT] hazakura.
> - **Freeze on the exact threshold for 500 ms** (band 470–700 [EXT]).
> - Tier word swap during the freeze: old word scales **1.0 → 1.4 and fades over 140 ms** →
>   **150 ms with no word and the number frozen** → new word enters at scale **1.6** and settles over
>   **150 ms** → counter resumes **on the frame the new word lands**. [EXT] tombstone, exact.
> - Audio on the swap: **140 ms dip, 370 ms riser, hit on the word frame.** [EXT] tombstone.
> - **Skip advances one segment, not to the end.** [EXT] punk-rocker: 22.04 → 25.00, then
>   28.15 → 50.00, then 50.09 → 60.60. Only the final segment jumps to the total.
> - Balance commits **once, after the count completes + 50 ms** [EXT] san-quentin — never during.
>   `[S1]` currently shows the feature total twice (FS end screen ≤3500 ms, then the celebration
>   counts the same number again over 3110–3810 ms = up to **7.3 s** of the same figure). Delete one.

---

## M8 — Marquee, running totals and live diegetic numbers

Six of ten games render a **live, animated state number that changes during the spin**:

| Game | Studio | The live number |
|---|---|---|
| mental | Nolimit | "Ways / n" in the gap above reel 2, **animating during the spin** (108 → 324 observed mid-spin). Reels 2 and 4 carry **n/4** and **n/6** progress plates. |
| san-quentin | Nolimit | ways counter is **live, eased and bidirectional** — reaches its final value **before the last reel lands**, then eases **back down to 243 over 550–700 ms** once the win is paid. |
| punk-rocker | Nolimit | ways counter ease-outs **243 → 729 over 500 ms** on the trigger, sampled every 50 ms: 243, 335, 416, 491, 553, 608, 651, 685, 710, 724, 729. During anticipation the same plaque **scrambles into a punctuation string, 10 glyphs at low tension → 22 at high**. |
| bushido | Nolimit | ways banner recomputes as `256 × rows` as the wild subdivides (1024 → 1536 → 2048 → 2560 → 4096); banner is **blue in base, red in free spins**. |
| blood-shadow-2 | Nolimit | collection meter **n/20** in base, **n/80** in the feature; fill animates **367 ms** starting the frame the board settles. |
| graffiti-ways | Colorful Play | per-cell ways badges (2–10) that **escalate across a cascade chain**; white at every value. |
| gates-of-olympus-1000 | Pragmatic | **`TUMBLE-GEWINN` banner, top centre, persisting across the whole cascade chain**, separate from the main win field. Plus a **rotating marquee ticker** along the top edge cycling six instructional/state messages. |

Ours: `[S1]` has **no marquee, no ticker, no running total, no live ways count** — the only
spin-in-progress feedback in the entire product is a texture swap `clusterIdle → clusterStop`
(`ui.js:1039`).
`[SDK]` has a big-win **banner plate** (6 layered 1920×1080 PNGs — big/mega/epic/max/win/plate) which
is what the code calls "marquee". It has **no ticker and no persistent chain total.** The per-combo
float shows `+amount` plus a `N WAYS` subline (15 px Poppins 800 italic, letterSpacing 2, fill
`0xFFF1B0`), but the value disappears with the combo.

> **SPEC M8.**
> 1. **Live ways/state counter** above the grid, updated **during** the spin as each reel settles,
>    eased over **500 ms** `power2.out` per change [EXT] punk-rocker; eased **back down to the base
>    value over 625 ms** once the win is paid [EXT] san-quentin (measured 550–700 ms).
> 2. **Persistent chain total** top-centre, separate from the main win field, accumulating across a
>    whole cascade/tumble sequence and cleared only when the sequence ends. [EXT]
>    gates-of-olympus-1000.
> 3. **Rotating ticker** along the top edge, **6 messages**, one every **4000 ms** with a 300 ms
>    crossfade, showing mechanic explanations, the max-win figure and idle prompts.
>    [EXT] gates-of-olympus-1000 confirms the element and its content; the 4000 ms cycle is
>    [ESTIMATE] — the recording does not resolve the dwell.
> 4. During anticipation, degrade the ticker/ways text into a scrambled string, **10 glyphs at the
>    first teased reel scaling to 22 at the last**. [EXT] punk-rocker. This is the cheapest
>    escalation channel in the corpus: it needs no new art.

---

## M9 — Feature entry

### M9.1 The hold on the settled board

| Game | Studio | Last scatter settles → transition starts |
|---|---|---:|
| tombstone | Nolimit | flash at **17 ms**, decay 250 ms, **freeze hold 1467 ms**, blackout **17 ms cut** (luma −63 %) |
| bushido | Nolimit | rail banner **115 ms** hard cut; scatter glow ends 531 ms; **350 ms of byte-identical frozen board**; flash starts 881 ms, rise 100 ms to **2.14× luma**, decay 434 ms; board dims to 0.41 at 567 ms |
| true-grit | Nolimit | **2140 ms** hold, then **dim to black over 133 ms — never a flash**; card grows in 250 ms; transition total 433 ms |
| hazakura | Relax | board settled → highlight 250 ms; **hold 2733 ms**; dim lift 283 ms; gap before card 250 ms; **no flash frame** |
| motor-ways | Paperclip | **2800 ms** total: flash decay + dim 665 ms, un-dim at 700 ms, **scatter celebration pulse 1398 ms**, fade to black 367 ms |
| punk-rocker | Nolimit | board dim **598 ms** (1-frame step to luma ×0.79), scatter burn **600 ms**, ways roll-up starts at 952 ms and runs 500 ms, reel-6 unlock 650 ms |
| graffiti-ways | Colorful Play | last scatter → flash 333 ms, → transition **600 ms**; then a **1030 ms** full-screen train wipe |

**Convention: 1.5–2.8 s of held, celebrated, settled board before anything transitions.** [EXT]
Measured: 1467 / ~1500 / 2140 / 2733 / 2800 ms. bushido's includes **350 ms of pixel-identical
frozen frames** — the renderer outputs nothing new at all.

Transition style **diverges**: hard cut 17 ms (tombstone), dim to black 133 ms (true-grit),
fade 250 ms (blood-shadow-2), fade 367 ms (motor-ways), full-screen wipe 1030 ms (graffiti-ways).
**Range 17 ms → 1030 ms.** No convention; pick per theme.

Ours: `[S1] scatterTension()` holds **320 ms** for 3+ scatters and **160 ms** for exactly 2 —
**4.6× to 8.8× shorter than the shortest measured hold**, and the config values that were meant to
be there (`scatterTension: 1300`, `scatterTensionShort: 350`) are **dead**, silently replaced by
hardcoded 320/160 at `grid.js:847`.

> **SPEC M9.1.** Hold the settled board **2000 ms** after the last scatter comes to rest before any
> transition begins (median of the 1467–2800 ms [EXT] band). Fill it: scatter flash at **+17 ms /
> 250 ms decay** [EXT] tombstone, then a **1400 ms celebration pulse** on the scatter cells [EXT]
> motor-ways, then dim. Restore `[S1]`'s dead config values, corrected: **2000 ms**, not 1300.

### M9.2 The intro card

| Game | Studio | Entrance | Hold | Exit |
|---|---|---:|---|---:|
| hazakura | Relax | **66.7 ms** to first visible, 600 ms to full settle | click-to-dismiss (observed 4715 ms) | 217 ms |
| mental | Nolimit | 184 ms (button +200 ms later) | until input (observed 2700 ms) | 350 ms to board |
| motor-ways | Paperclip | 268 ms | player-gated (observed 1998 ms) | 602 ms |
| blood-shadow-2 | Nolimit | 330 ms crossfade | player-gated (observed 3320 ms) | 500 ms + 1000 ms black gap |
| true-grit | Nolimit | 383 ms | player-gated, 3600 ms | 300 ms crossfade |
| graffiti-ways | Colorful Play | **400 ms to peak (11 % overshoot), 600 ms settled** | user-gated, 1083–4000 ms | 383 ms |
| punk-rocker | Nolimit | 650 ms | 3117 ms | 183 ms |
| bushido | Nolimit | **784 ms — 117 ms held blank, then a 650 ms multi-element build** | player-gated, 1880 ms | **67 ms hard cut** |
| tombstone | Nolimit | card A **4784 ms** (never stops moving), card B 750 ms | card B **3948 ms held bone still** | 880 ms |

**Entrance 66.7–784 ms (median ≈ 380 ms). Hold is player-gated in 9 of 9.** [EXT]
punk-rocker's structural trick: **the free-spins board is fully built behind the card before the card
leaves**, so the 183 ms crossfade lands on a populated board with **no dead frame**.

Ours: `[S1]` FS intro blocks on a manual START click with no timeout, then
`restoreFromTransition()` is called **with no argument**, so the 520 ms spin-in at `grid.js:810–814`
**never runs** — the board **snaps instantly**. That is the dead frame punk-rocker specifically
engineers away.

> **SPEC M9.2.** Card entrance **380 ms**. Build the free-spins board **behind the card while it is
> held**, then crossfade the card out over **183 ms** onto the already-populated board [EXT]
> punk-rocker. `[S1]`: pass the `animate` argument at both `restoreFromTransition()` call sites so
> the existing 520 ms spin-in runs, or delete the dead path.

### M9.3 The silence beat

| Game | Studio | Placement | Depth | Duration | Shape |
|---|---|---|---:|---:|---|
| hazakura | Relax | pre-reveal | **3 dB** | 250 ms | dip |
| bushido | Nolimit | pre-reveal | **11.5 dB** | 310 ms | explicitly **"a duck, not silence"** |
| san-quentin | Nolimit | before the big reveal | **8 dB** | **600 ms** | explicitly **"decrescendo, not gate"** |
| punk-rocker | Nolimit | pre-reveal lull | **9 dB** | 690 ms | — |
| true-grit | Nolimit | before big win | **10 dB** | **1000 ms**, then stinger **+15 dB** above the floor | — |
| graffiti-ways | Colorful Play | inside the intro-card hold | to near-silence | **1000 ms** | — |
| blood-shadow-2 | Nolimit | before the intro card | **14.5 dB** | 400 fade + 460 floor (560 ms below −8 dB) | sting leads the card by **230 ms** |
| mental | Nolimit | before the feature reveal | **~20 dB** | **2300 ms** decrescendo | music re-enters within 10 ms of card dismissal |
| tombstone | Nolimit | after trigger | **12 dB** | **3100 ms**; intro card quiet hold 4400 ms at **18 dB** | — |
| motor-ways | Paperclip | inside the frozen intro card | **to −82 dBFS (a true gate)** | **625 ms**, fade-in 250 ms | the only real silence in the corpus |

**Nine of ten games have a measured pre-reveal duck. Eight of them are ducks of 3–20 dB, not
silence; one (motor-ways) gates to −82 dBFS.** Duration **250–3100 ms**. Two games explicitly
document the shape as a decrescendo rather than a gate. [EXT]

Ours: `[S1] silenceBeatBeforeTransitionMs = 0` — `whoosh()` fires immediately (`grid.js:796`).
`musicGain.gain` is written once at unlock (`sound.js:36`) and **never automated again**; there is no
send, no sidechain, no `setTargetAtTime`. The music bus **bypasses the master bus entirely**, so the
music bed peaks at **−8.45 dBFS** while the win celebration cue peaks at **−21.36 dBFS** — the
biggest moment in the game sits **12.9 dB below the background music.**

> **SPEC M9.3.** Duck the music bus **−10 dB over 400 ms** before every reveal (feature trigger, tier
> upgrade, big-win banner), hold **600 ms**, release over **1000 ms**. Depth is the median of the
> 3–20 dB [EXT] band; release matches hazakura's measured **1000 ms recovery, deliberately slower
> than the 400 ms visual un-dim**. Implement as `musicBus.gain.setTargetAtTime(target, now, τ)` with
> **τ = duration / 3** for a 95 % settle. Route music **through** the master bus first.

---

## M10 — Feature exit and balance

| Game | Studio | Behaviour |
|---|---|---|
| mental | Nolimit | **balance credited 8 996 → 9 876 at 16.067 s, the summary card's text appears at 16.900 s — the money lands 833 ms before the player is told about it.** Board dims from 16.283, panel in by 16.467 (184 ms), summary text at 16.900 (617 ms after the dim starts), fade out 200 ms. |
| san-quentin | Nolimit | balance commits **on complete + 50 ms**, never during the roll-up. Round summary: board fade 330 ms, amount fade-in 400 ms, button after **267 ms**, hold 1730 ms, exit 140 ms; **the amount does not roll up.** |
| hazakura | Relax | the `GEWINN` field **never rolls up** — it snaps once, **617 ms after** the centre counter has finished and vanished. Outro card shows the total fully formed on its first legible frame. |
| bushido | Nolimit | feature **end** card is a **single-frame hard cut** and lets the roll-up carry all the motion — the opposite of the 784 ms intro card build. |
| blood-shadow-2 | Nolimit | settled → balance update **1133 ms**, update takes 200 ms. |
| motor-ways | Paperclip | balance rolls up **on return to base**, not on the total-win card. |

**Convention: the balance moves exactly once, after the count, 50–1133 ms later. It never tracks the
counter. Two games show the money before the summary text.** [EXT]

Ours: `[S1]` debits at t = 0 of the spin and credits at `engine.js:183`; the FS end screen and the
win celebration then present the same figure consecutively for up to **7.3 s**.

> **SPEC M10.** Credit the balance **once**, **800 ms before** the summary card's text becomes
> readable [EXT] mental (833 ms measured). Card in **184 ms**, text at **+617 ms**, hold until input,
> fade out **200 ms**. Present the feature total **once** — either on the end card or in the
> celebration, never both.

---

## M11 — Audio spine

### M11.1 There is no reel-stop pitch ladder anywhere in the corpus

| Game | Studio | Pitch ladder | Evidence |
|---|---|---|---|
| punk-rocker | Nolimit | **NO** | five clicks at 5382.6 / 5387.7 / 5391.7 / 5391.0 / 5388.1 Hz — a spread of **3 cents** |
| san-quentin | Nolimit | **NO** | `reelStopPitchStepSemitones: 0` |
| blood-shadow-2 | Nolimit | **NO** | stop centroids 413–473 Hz, non-monotonic |
| true-grit | Nolimit | **NO** | centroids 589 / 698 / 1119 / 946 / 612 / 657 Hz — non-monotonic |
| graffiti-ways | Colorful Play | **NO** | `reel_stop_pitch_ladder: false` |
| tombstone | Nolimit | not resolvable | centroids 456 / 705 / 584 / 540 Hz, non-monotonic, capture ~40 dB down |
| mental, bushido, hazakura, motor-ways | — | not measurable | transients not separable from the bed |

**Five games where it could be measured. Five answers: no ladder.** [EXT]

This contradicts the recommendation in `references/_audit/02-current-audio.md` §10c (ascending
+1.5 st/reel from 140 Hz). **Per rule 3, `[EXT]` wins.** The escalation is carried by **level**:

| Game | Studio | Level ladder |
|---|---|---|
| true-grit | Nolimit | **+3.4 dB per reel, +17 dB total** across six landings (trigger spin) |
| bushido | Nolimit | mid-reel hit **+11 dB** over the bed, **final reel +20 dB**. "The audio spends its dynamic range on the reel that matters." Reels 1, 3 and 4 have **no distinguishable transient at all.** |
| blood-shadow-2 | Nolimit | last reel stop amplitude ratio **2.5 = +8.0 dB** |
| san-quentin | Nolimit | **+2 dB** escalation (not confirmed) |

Ours: `[S1] base = 165 − col·8` Hz → 165 / 157 / 149 / 141 / 133, a **descending** ladder of
**−3.734 semitones** across the spin — the wrong direction of a channel that measured games do not
use at all, at constant gain. `[SDK]` uses **one file at volume 0.16 with no variation of any kind.`

> **SPEC M11.1.** One reel-stop sample, **no pitch change between reels**. Gain ladder
> **−6 / −4 / −2 / 0 dB relative to the last reel, with the last reel at 0** — a **+2 dB per reel**
> ladder (san-quentin's measured figure, conservative end of the +2 to +3.4 dB [EXT] band). On a
> **trigger** spin, widen it: **+3.4 dB per reel, +17 dB total** [EXT] true-grit. The anticipated
> reel's stop gets **+9 dB over its normal level** [EXT] bushido (final reel +20 dB vs mid-reel
> +11 dB over the same bed).

### M11.2 Audio/visual offset

| Event class | Measured offsets (negative = audio leads) |
|---|---|
| **Reel stop** | punk-rocker **−45 ms** (fires at **brake onset**, not the settle frame) · blood-shadow-2 **−18 ms** (range −22 to −2) · bushido **0 to −33 ms** · san-quentin **+23 ms** (−10 to +50) · true-grit **+35 ms** (11–58) · hazakura **+26.6 ms** (spin start) |
| **Big reveals** | true-grit big-win stinger **−300 ms** before the counter · san-quentin win stinger **−320 ms**, banner stinger **−60 ms** · blood-shadow-2 sting **−230 ms** before the card · motor-ways card-exit audio **−373 ms** · graffiti-ways feature transition **−172 ms** · tombstone big-win banner **−18 ms**, player confirm **−48 ms** |

**Convention: reel stops sit inside ±45 ms. Big reveals lead the picture by 60–373 ms.** [EXT]
blood-shadow-2's doc explains why: the −18 ms lead "is what makes the hard one-frame stop read as an
impact rather than a glitch."

Ours: `[S1] sound.drop(c)` fires at `dur × 0.8` — **86 ms early on a normal reel and 146 ms early on
an anticipated reel**. Against ITU-R BT.1359-1 (detectability +45 ms audio-ahead, acceptability
+90 ms), the normal stop is **1.9× over detectability** and the anticipated stop — the most scrutinised
moment in the game — is **1.6× outside acceptability**.

> **SPEC M11.2.** Fire the reel-stop cue at **brake onset**, i.e. at the start of the 180 ms decel,
> giving a **−40 ms** lead against the settle frame [EXT] punk-rocker (−45 ms, fires at brake onset).
> Fire every reveal stinger **250 ms before** the first frame of its visual [EXT] median of the
> 60–373 ms band.

### M11.3 What is silent that should not be

`[S1]`: **33 of 56 game moments make no sound at all (59 %)**, including — scatters #1 and #2
landing, the anticipated reel landing (identical cue to a normal stop), the win counter roll-up
(1800–2500 ms of silent counting), the multiplier increment (2 → 5 → 8 → … → 5000, mute), the
free-spin spin start, the FS counter update, the balance credit, and the max-win cap.
`win(3)` and `win(4)` are **byte-identical** — 120× and 10 000× play the same six notes.

`[SDK]`: the event registry declares 27 events, but **five of them ship at `volume: 0,
enabled: false` with `devRuntimeDispatches: false`** — `multi-fly`, `multi-collect`, `multi-apply`,
`tier-up`, `win-tally-tick`. A sixth, `tease-riser`, has a volume (0.26) but is never dispatched.
So **the multiplier is silent, the tier upgrade is silent, the counter tick is silent and the
anticipation riser is silent in the advanced build too** — which is the audio half of the owner's
"Multi poppt … weirder" complaint.

Roll-up tick, measured: none of the ten recordings resolves an individual counter tick. What is
measured is that the roll-up **sound decays while the counter accelerates** in two games
(tombstone `rollup_sfx_decays_with_count: true`; graffiti-ways
`rollup_audio_decays_while_counter_accelerates: true`) — sound and motion deliberately run in
opposite directions.

> **SPEC M11.3.** Dispatch and unmute `multi-apply` (M6), `tier-up` (M7, on the word frame),
> `win-tally-tick` and `tease-riser` (M4.4). Tick the counter at **20 Hz**, driven by the **displayed
> value**, not the loop index — and **ramp the tick gain DOWN by 6 dB across the segment** while the
> value accelerates. [EXT] tombstone + graffiti-ways, two independent measurements of the same
> inversion.

### M11.4 Music

| Game | Studio | Base-game music | Duck | Feature lift |
|---|---|---|---:|---:|
| blood-shadow-2 | Nolimit | **none** — room tone only | no | **+15 dB** |
| graffiti-ways | Colorful Play | **none anywhere** — "silence is the default state and every sound is an event" | — | — |
| hazakura | Relax | yes | **−15 dB**, recovery **1000 ms** | — |
| bushido | Nolimit | yes, **133.3 BPM (450 ms beat)** | **−8 to −11 dB**, reveal hit lands **+9 to +17 dB above the ducked floor** | +9 dB |
| san-quentin | Nolimit | yes | −3 dB under banner, −4 dB under interstitial | **+8 dB** |
| mental | Nolimit | yes | — | big-win section **+7 to +9 dB** over the FS loop |
| motor-ways | Paperclip | yes | — | big win **+13.7 dB** |
| true-grit | Nolimit | yes | **0 dB** under an ordinary win | — |

**Duck depth 0–15 dB, median ≈ 8 dB. Two of ten games ship no music bed at all.** [EXT]
bushido's is the instructive one: "the punch is engineered from the duck, not from the hit level
alone."

Ours: `[S1]` one **12.000 s** loop (`music_loop.ogg`, 165 635 bytes, 2ch/44.1 kHz), `loop = true`,
repeating **every 6–11 spins**, no FS variant, no duck, no layer, and it bypasses the master bus.
The only other audio asset is `sweat_loop.ogg` (16.000 s), of which **24.2 % ever plays** — the
anticipation window is 3873 ms.

> **SPEC M11.4.** Base loop **≥ 90 s**. Separate free-spins loop **+8 dB** over the base bed [EXT]
> san-quentin (measured `featureVsBaseBoostDb: 8`, corroborated by mental +7–9 and bushido +9).
> Duck **−8 dB** under every reveal, with the reveal hit landing **+12 dB above the ducked floor**
> [EXT] bushido (9–17 dB). Route music through the master bus.

---

## THE FIVE HIGHEST-LEVERAGE FIXES

Ranked by (perceived-quality gain) / (implementation cost). The ranking argument for each is the
count of independent measurements behind it and the size of the measured gap, not an opinion about
how it looks.

### 1 — Delete every landing deformation · ~2 hours · 10/10 measurements

**Why first.** This is the only parameter in the corpus where **all ten games, across all four
studios, agree**, and both our builds violate it on **every symbol of every spin**. `[SDK]` squashes
to **0.626 (−37.4 %)**, stretches to **1.288 (+28.8 %)** and adds a **5.4° rotation**; `[S1]` squashes
to 0.82/1.18. **Zero measured games deform a landing symbol** and **zero rotate one.** No other fix
touches this many frames per session for this little work — the change is a set of constants in one
file, with no timing schedule to re-derive.

**Build:**
- `[SDK] vicePresentationTuning.reels.landingBeat.perSymbol` — set `landingRich.compressScaleY/X`,
  `overshootScaleY/X`, `rotationKickDeg`, and `landBounceSubtle.squashScaleY/X`,
  `stretchScaleY/X` all to **1.000 / 0 °**. Set `boardThud.ampPx = 0`, `lastReelAmpPx = 0`,
  `perReelColumnThunk.dipPx = 0`.
- `[S1] grid.js:225–236` — delete `_squashLand`'s three beats.
- Replace with one non-translating beat, keyed by symbol class, starting on the rest frame:
  - low: additive white flash, **attack 0 ms, linear decay 167 ms**, peak α 0.35 [EXT] blood-shadow-2
  - premium: uniform scale **1.000 → 1.155 over 179 ms `power2.out` → 1.000 over 243 ms
    `power2.inOut`**, never below 1.000 [EXT] graffiti-ways
  - scatter: white cell blow-out, **17 ms attack, 166 ms decay** [EXT] punk-rocker

### 2 — Fix the reel roll speed law and the stop profile · ~4 hours · 6 measurements + a 60× error

**Why second.** `[SDK]`'s roll is defined as **1.5 strip rotations per second**, so swapping to the
1170-stop free-spins strip multiplies the speed by 29× to **1 755 cells/s** — and to **3 609 cells/s
(418 644 px/s)** on the tier-2 buy. The fastest measured commercial reel is **bushido at 29.3
cells/s**. Our free-spins reels run **60× to 123× faster than any shipped game**, at a **constant
blur strength of 9** that was tuned for the base speed. The free-spins round — the highest-attention
moment in the product — currently renders as grey noise. The fix is one formula. Alongside it, the
**820 ms deceleration** is 8.6× tombstone's measured 95 ms final approach and is the direct cause of
the "mushy stop" read.

**Build:**
- Roll law → **cells per second**: `pxPerSecond = 20 × cellHeight` (2 320 px/s at 116 px), identical
  for base and free spins. 20 cells/s sits between hazakura's 14.94 and punk-rocker's 20.4 [EXT] and
  yields a **50 ms symbol pass** vs punk-rocker's ~49 ms.
- Blur: `strengthY = clamp(cellsPerSecond × 0.45, 0, 12)` — 9 px at the new cruise speed, unchanged
  from today's look. [ESTIMATE] on the coefficient.
- `decelDuration` **0.82 → 0.18 s**, ease `power3.out`, final **0.5 cell in the last 95 ms**
  [EXT] tombstone.
- `bounceDuration` **0.18 → 0.15 s** [EXT] punk-rocker 150 / hazakura 150.0 / bushido 133.
- `bounceEase` **`back.out(2.5)` → `back.out(1.0)`**: peak 1.03704 → a counter-bounce of
  **0.859 px = 0.0074 cell**, matching punk-rocker's measured **0.0067 cell** to within 10 %.
  The current 2.5 gives 1.18896 → **0.038 cell, 5.6× too large**.
- Add the backswing: **+0.16 cell over 180 ms `power2.out`, hold 33 ms, release** [EXT] motor-ways.
- Stop stagger **150 → 280 ms** (median of the 150–467 ms [EXT] band); start stagger **40 ms**.
- `[S1]`: replace the `outBack` fall (0.61 cell overshoot, 63 % of the tween past target) with
  `power2.out` plus a separate 0.2-cell overshoot leg.

### 3 — Build the multiplier event to spec · ~6–8 hours · 7 measurements, and it is the owner's #1

**Why third.** The owner's exact words are *"Multi poppt langsamer, weirder, schlecht animiert."*
The measurements explain all three words. **Langsamer**: `[SDK]` runs 420 ms against tombstone's
**317 ms** and motor-ways' **270 ms**. **Weirder**: `[SDK]` peaks at **1.45** against a **1.15–1.16**
convention from two independent games plus the Stake reference. **Schlecht animiert**: the digit
swap is not hidden — the corpus hides it behind a **33–50 ms blank gap** (motor-ways, true-grit) or
an extreme scale, and `[S1]` just reassigns the text. On top of that, `[SDK]`'s three multiplier
sound events are **volume 0 and never dispatched**, and `[S1]` has **no multiplier timing constant
anywhere in the codebase**. It ranks below 1 and 2 only because it is a new function rather than a
constant change.

**Build** — one `playMultiplierEvent()`, **500 ms total**, fired **1450 ms after the win reveal
starts** [EXT] motor-ways, or **420 ms after board lock** on a dead spin [EXT] true-grit:

| t (ms) | Beat | Source |
|---:|---|---|
| 0 | old value scale → 0 over **66 ms** `power2.in` | [EXT] motor-ways |
| 66 | **33 ms with neither value visible** | [EXT] motor-ways (2 frames), true-grit (50 ms) |
| 99 | new value **0 → 1.16** over **166 ms** `back.out(1.7)`; fire `multi-apply` on this frame | [EXT] motor-ways timing, tombstone/true-grit scale |
| 265 | **1.16 → 1.00** over **235 ms** `power2.out`, **no undershoot** | [EXT] tombstone 317 ms settle, no undershoot |

Plus: **delete every travel path** — 7/7 measurable games have none. `[S1]`'s 320 ms token flight and
`[SDK]`'s `multi-fly` / `multi-collect` events both go. Where a multiplier applies to a win, show
`<base>x<mult>` for **570 ms**, gap **75 ms**, then the product [EXT] motor-ways. Change
`expandWildMultiPop` **1.45 → 1.16** and `expandWildMultiPopTime` **0.42 → 0.32 s**.

### 4 — Re-shape the roll-up as a segment generator · ~10–12 hours · 8+3+3 measurements

**Why fourth.** The roll-up is the longest single moment in the game (`[S1]` 1800–2500 ms,
`[SDK]` 2.6–5.6 s) and it is currently a shapeless tween with no sound. Three things are measured
independently enough to build from without watching anything: **8 of 10 games set duration by
segment, not by amount**; **3 games freeze on the exact round threshold for 470–700 ms**; **3 games
swap the tier word as a hard cut with a 150 ms hole in the middle and resume counting on the exact
frame the new word lands**. It ranks below 3 because it is a rewrite of the presentation loop rather
than a new leaf function.

**Build:**
- Segment clock **4100 ms** [EXT] tombstone (measured 3925 / 3890 / 4150 / 4300).
- Thresholds **15 / 25 / 50 / 100 ×** [EXT] mental; **above 100×, a new segment (and a new card)
  every 4100 ms** until the total is reached [EXT] true-grit's 4.8 s panel generator (1 panel at
  15.6×, 2 at 39.8×, 4 at 244.3×).
- Within a segment: `value = start + (target − start) × (1 − (1 − t/D)²)` — **easeOutQuad,
  exponent 2.00 ± 0.03** [EXT] san-quentin, fitted across three roll-ups.
- Tick at **20 Hz / 50.0 ms** [EXT] hazakura (38 updates over 1850 ms).
- **Freeze on the threshold for 500 ms** [EXT] band 470 (tombstone) – 700 (mental).
- Word swap inside the freeze: **out 140 ms scaling up → 150 ms with no word → in 150 ms from
  scale 1.6 → counter resumes on the landing frame** [EXT] tombstone, exact.
- Audio on the swap: **140 ms dip → 370 ms riser → hit on the word frame** [EXT] tombstone.
- **Skip advances one segment only** [EXT] punk-rocker (22.04→25.00, 28.15→50.00, 50.09→60.60).
- `[S1]`: replace `p = outQuad(i/48)` on the step index — it puts **4.13 % of the total on tick 1**.

### 5 — The audio spine: level ladder, offsets, duck, unmute · ~8 hours · 5+6+9 measurements

**Why fifth.** Highest measurement density of anything left, but it is spread across the mixer, the
scheduler and the asset list rather than one file. Three findings carry it. **(a)** Five games where
a reel-stop pitch ladder could be measured all say **no ladder** — the escalation is **level**, +2 to
+3.4 dB per reel with the last reel +8 to +20 dB above the rest. `[S1]`'s ladder **descends 3.734
semitones**; `[SDK]` has no variation at all. **(b)** `[S1]` fires the reel-stop cue **86 ms early
(146 ms on an anticipated reel)**, against a measured band of ±45 ms and an ITU acceptability limit
of +90 ms. **(c)** Nine of ten games duck **3–20 dB** before every reveal; `[S1]` never automates its
music gain and its music sits **12.9 dB above** the biggest win cue.

**Build:**
- Reel-stop gain ladder **−6 / −4 / −2 / 0 dB**, last reel loudest; **+3.4 dB/reel, +17 dB total** on
  a trigger spin [EXT] true-grit; anticipated stop **+9 dB** over its normal level [EXT] bushido.
  **No pitch change between reels.**
- Reel-stop cue fires at **brake onset** = **−40 ms** vs the settle frame [EXT] punk-rocker.
- Reveal stingers fire **250 ms before** their first visual frame [EXT] median of the 60–373 ms band.
- Music duck **−10 dB, 400 ms attack, 600 ms hold, 1000 ms release**, via
  `setTargetAtTime(target, now, duration/3)`; route the music bus **through** master.
- Anticipation bed: broadband **500–8000 Hz**, no pitch movement, **+5 dB** over the spin bed, fade
  in 1000 ms; **miss = 250 ms fade to zero with no stinger** [EXT] motor-ways; **hit = one transient
  at +9 dB, 10 ms before the deepest overshoot frame** [EXT] bushido.
- Unmute and dispatch `multi-apply`, `tier-up`, `win-tally-tick`, `tease-riser` — all four currently
  `volume: 0` / `devRuntimeDispatches: false` in `[SDK]`.
- Counter tick at 20 Hz driven by the **displayed value**, with gain **falling 6 dB** across the
  segment as the value accelerates [EXT] tombstone + graffiti-ways.

---

## GAPS

Things this report could **not** settle, and what would settle each.

1. **Marquee pulse period.** Exactly one measurement exists in the whole corpus (bushido, 700 ms,
   ±2.5 % luminance swing). Three games have an aperiodic flicker or none; two have no lighting.
   Any pulse we build on the strength of one sample is a guess. *Settled by:* a capture where an
   anticipation marquee runs over a fully idle reel with nothing else animating.
2. **Reveal order for sequential wins.** `[SDK]` sorts ascending by amount (smallest first). No
   measurement doc states the ordering rule for san-quentin, motor-ways or graffiti-ways.
   *Settled by:* re-reading the sequential captures with the per-connection amounts logged.
3. **Skip behaviour in `[SDK]`.** `WinCelebration.ts:618–654` has a marquee click-advance; whether it
   advances one tier (punk-rocker's measured behaviour) or jumps to the total was not read.
   *Settled by:* reading those 36 lines.
4. **Turbo timings.** Not measurable in any of the ten recordings — the turbo control is present in
   at least six and never engaged. `[SDK]` turbo is a hard snap that suppresses stagger, decel,
   overshoot, bounce, landing, thunk and tease; `[S1]` compresses everything by ×0.55/×0.30. There is
   **no external reference for either approach.**
5. **Roll-up tick rate as an audible event.** Measured visually (hazakura 20 Hz, true-grit
   per-frame). No recording resolves an individual tick *sound*. The 20 Hz figure in SPEC M11.3 is
   the visual rate, applied to audio by assumption.
6. **Colour-by-value on multipliers.** One game does it (true-grit, flip bracketed 6×–25×), three
   explicitly do not, two are unmeasurable because every observed chip carried the same value
   (mental ×15, san-quentin ×2, blood-shadow-2 ×2). The 10× flip point in SPEC M6 is a midpoint of
   one game's bracket.
7. **Whether `[SDK]`'s free-spins strip swap is required at all.** The 29× speed error is a direct
   consequence of `ReelSet.rebuildReels` onto a 1170-stop strip. Whether the long strip is needed for
   the maths or is only a display artefact was not established.
8. **Ticker dwell time.** gates-of-olympus-1000 confirms a six-message rotating ticker and its
   content; the capture does not resolve the per-message dwell. The 4000 ms in SPEC M8 is
   `[ESTIMATE]`.
9. **RTP is not shown on screen in any of the ten recordings.** Every `rtp_shown` field is null.
   Nothing in this report depends on it, but no external RTP reference exists in the corpus.
10. **Non-winner dim depth as a single number.** Measured range is −10 % (bushido) to −61 %
    (san-quentin, and content-aware). The 0.60 alpha in SPEC M5.2 is the midpoint, not a measurement.
