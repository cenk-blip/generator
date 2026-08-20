# 06 — Multiplier, Symbol & Feature Feedback Animation

Scope: modern (2021+) online video slots. Every timing below is either read directly out of an open-source
slot SDK's shipped Spine skeletons and Svelte tween code, computed from those, observed in published game
behaviour, or explicitly flagged as an estimate.

**Confidence tags:** `[MEASURED]` = read out of a real spec/SDK/asset file · `[OBSERVED]` = from published
game behaviour / review descriptions · `[DERIVED]` = computed by me from measured values · `[ESTIMATE]` =
informed guess, not fact.

---

## 0. Measurement basis (read this before trusting a number)

| Fact | Value | Tag | Source |
|---|---|---|---|
| Primary measured corpus | Stake Engine `web-sdk` monorepo, 5 reference slot apps (`cluster`, `lines`, `price`, `scatter`, `ways`), incl. shipped Spine `.json` skeletons | [MEASURED] | [1] |
| Spine editor version of shipped skeletons | 4.1.20 – 4.1.24 | [MEASURED] | [1] |
| **Staleness warning on that version** | Spine **4.2 released 16 Apr 2024** (headline change: **physics constraints**); **Spine 4.3 released 26 Mar 2026** — the SDK's assets are two versions behind. **Three claims in a prior revision of this row were wrong and are corrected here:** 4.3 did *not* ship on 14 May 2026; 4.2 did *not* introduce separate X/Y bone transform timelines (those landed in **4.0**); and 4.3's curve change is *"Bézier handles are adjusted when key values change so curves keep their shape"*, **not** "flat at start/end instead of pointing at the adjacent key". 4.3's breaking *runtime* change is a **pose-system refactor** (`bone.getPose()` / `bone.getAppliedPose()`). **Re-exporting these skeletons from 4.2/4.3 can still shift the curve shapes quoted below.** Treat every bézier in this doc as a 4.1-authored curve. | [MEASURED] | [24][27][28] |
| **Authoring frame rate of every shipped skeleton** | **30 fps** — every keyframe time in every skeleton is an exact multiple of 1/30 s (0.0333, 0.0667, 0.1, …, 0.4333 = 13/30, 1.9667 = 59/30, 23.9667 = 719/30) | [DERIVED] | [1] |
| Frame quantum | 33.333 ms (1 frame @30fps) = 2 frames @60fps | [DERIVED] | [1] |
| Runtime tween library | `svelte/motion` `Tween` (class API, available since Svelte **5.8.0**; supersedes the deprecated `tweened` store) | [MEASURED] | [1][5] |
| `Tween` defaults when options omitted | `duration: 400 ms`, `easing: linear`, `delay: 0` — read from the Svelte source, **not** from the docs page, which does not publish the defaults: `let { delay = 0, duration = 400, easing = linear, interpolate = get_interpolator } = { ...defaults, ...opts };` | [MEASURED] | [25] |
| Turbo handling | global `timeScale = isTurbo ? 2 : 1`; applied to Spine `SpineTrack.timeScale` and as a divisor on tween durations | [MEASURED] | [1] |
| Spine animation blending in the SDK | **none** — `SpineTrack` calls `state.setEmptyAnimation(trackIndex, 0)` before `setAnimation`, i.e. mix duration 0 s. Animation states hard-cut. | [MEASURED] | [1] |
| Spine runtime default mix if you *do* enable it | `AnimationStateData.defaultMix` — **the runtime's own default is 0 s.** `0.2 s` is the value used in Esoteric's example code, not a library default; do not cite it as one. | [ESTIMATE] (the 0.2 s figure) | [6] |
| Regulatory floor on spin cycle (UK) | **RTS 14D: ≥ 2.5 s** from the start of one game cycle to the start of the next, for slots. In force **31 Oct 2021**. | [MEASURED] | [12][29] |
| UK bans in the same 2021 tranche | **RTS 8C** autoplay · **RTS 14E** any player-led reduction of the time to the result (turbo, quick spin, slam stop) · **RTS 14C** simultaneous slot games · reverse withdrawals. All in force **31 Oct 2021** for slots. | [MEASURED] | [12][29] |
| **UK ban on losses-disguised-as-wins** | **RTS 14F**: the system "must not celebrate a return which is less than or equal to the total stake gambled". Directly constrains §7.3: win levels 1–3 (bands 0 – 2.0× bet) contain returns ≤ 1.0× stake and must not fire celebratory audio/visual in a UK-facing build. See §10. | [MEASURED] | [29] |
| **UK tranche 2 — in force 17 Jan 2025** (absent from a prior revision of this doc) | RTS **8**, **14C**, **14E**, **14F** extended from slots to **all** online casino games · new **RTS 14G**: minimum **5 s** between game cycles for non-slot casino games (slots stay at 2.5 s) · new **RTS 2E / 13C**: the game must display the player's **net position** (cumulative wins minus losses) and **elapsed session time**. | [MEASURED] | [30] |
| Perceptual "caused by me" threshold | ≤ 100 ms | [MEASURED] | [10] |
| Photosensitivity ceiling | ≤ 3 flashes in any 1 s; **or** concurrent flashing area ≤ 25 % of any 10° visual field on screen (the 10° field itself is ≈ 341 × 256 px on a 1024 × 768 viewport, so the flashing-area cap is ≈ 21 800 px²) | [MEASURED] | [11] |

> **Interpreting scale numbers:** Spine bone `scale` is multiplicative on the symbol's rendered size.
> `1.16` means 116 % of cell-normal. Spine `translate` is in *skeleton units*; each skeleton's own
> width/height is given so you can convert to cell fractions.

---

## 1. Multiplier symbol LAND — the punch

Source of truth: `symbols2/M.json`, animations `low_multiplier_land` / `mid_multiplier_land` /
`high_multiplier_land`, plus `2x_land … 10x_land`. Skeleton frame 400 × 400 units. All three tiers share
one identical envelope — **only the VFX layer count differs, not the timing.** [MEASURED] [1]

### 1.1 The scale envelope (bone `global`)

| Beat | t (ms) | Frame @30fps | Scale | Δ vs base | Segment easing (normalised cubic-bézier, derived from Spine curve handles) |
|---|---|---|---|---|---|
| Contact | 0 | 0 | 1.000 | — | — |
| **Squash bottom** | 100 | 3 | **0.900** | −10 % | `cubic-bezier(0.61, 0.00, 0.70, 1.00)` |
| **Punch peak** | 366.7 | 11 | **1.160** | +16 % | `cubic-bezier(0.19, 0.00, 0.54, 1.10)` ← overshoot ≈ 1.10 |
| Second squash | 633.3 | 19 | 0.900 | −10 % | `cubic-bezier(0.25, 0.05, 0.75, 1.00)` |
| Settle | 1000 | 30 | 1.000 | 0 | `cubic-bezier(0.33, 0.00, 0.75, 0.63)` |

**Hold at peak = 0 ms.** [MEASURED] The skeleton never dwells on the peak scale — it is a single keyframe
and the curve immediately reverses. The perceived "hold" is carried by the radial flash (§1.3), which is
still at full brightness while the symbol is already easing back down.

### 1.2 The vertical hop (bone `global`, translate.y, skeleton height 400 u)

| t (ms) | Frame | y (skel. units) | y as fraction of skeleton height | Reading |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | contact |
| 100 | 3 | −48.00 | −12.0 % | drives into the cell (down) with the squash |
| 366.7 | 11 | +54.44 | +13.6 % | pops up on the stretch peak |
| 633.3 | 19 | −18.00 | −4.5 % | small counter-dip |
| 1000 | 30 | 0 | 0 | rest |

Total travel range 102.44 u = **25.6 % of the symbol's own height**, i.e. the badge overshoots roughly a
quarter of a cell in each direction across the 1 s land. [DERIVED]

### 1.3 The accompanying flash (bone `exp_radial`)

| t (ms) | Frame | Radial scale | Note |
|---|---|---|---|
| 200 | 6 | 0.24 | flash spawns *after* the squash bottom |
| 266.7 | 8 | **1.20** | peak — **5.0× its own rest scale** |
| 433.3 | 13 | 0.24 | fully decayed |

- **Flash ramp-up: 66.7 ms (2 frames). Flash decay: 166.7 ms (5 frames). Flash lifetime: 233.3 ms.** [MEASURED]
- **The flash peaks 100 ms BEFORE the scale peak** (266.7 ms vs 366.7 ms). [DERIVED] This is the single
  most important number in this section: the light hits first, the mass follows. Sync them and the land
  goes flat.
- Sparkle emitters — **6 of them**, `SPARKLES9`–`SPARKLES14`: spawn scale 0.80, decay to 0.10 over 300 ms,
  launched on a staggered ladder at t = 300 / 366.7 / 400 ms (i.e. **66.7 ms stagger, 2 frames**),
  travelling (86.3, 76.3) skeleton units ≈ 21 % / 19 % of skeleton size. [MEASURED]
  **Count correction:** a prior revision put this at 8 emitters in §5.2, §9 and the parameter block while
  simultaneously listing only the six names `SPARKLES9`–`SPARKLES14`. `SPARKLES9…14` is **6**. The 8 figure
  belongs to the *global multiplier panel* burst (§2.2), a different skeleton. Multiplier land = **6**.

### 1.4 Screenshake budget for the multiplier land

The Stake Engine reference **ships no camera shake at all** on multiplier land — the punch is carried
entirely by squash/stretch + radial flash + particles. [MEASURED] [1]

> **Provenance warning — read before using this table.** Every number below comes from source [8], an
> action-game feel blog post. Source [8] presents these as **the author's own playtest conclusions**, not
> as measurements from any shipped title and not from any slot. The one figure it attributes externally
> ("Sony Labs data") is uncited and unverifiable. Under this doc's own tag definitions these are
> **[OBSERVED] published guidance, never [MEASURED]** — an earlier revision of this file tagged them
> [MEASURED], which was wrong. The amplitudes are also in raw px with no stated reference resolution,
> so they are only meaningful if you assume roughly a 1080p-class viewport.

| Impact class | Amplitude | Duration | Decay | Tag | Source |
|---|---|---|---|---|---|
| Light (low-tier multiplier ≤ 4×) | 2–3 px | 50–100 ms | exponential | [OBSERVED] | [8] |
| Heavy (high-tier ≥ 25×) | 8–10 px | 50–100 ms | exponential, directional along impact vector | [OBSERVED] | [8] |
| Hit-stop / freeze on impact | **50–100 ms** = 3.0–6.0 frames @60fps | — | — | [OBSERVED] | [8] |
| Flash element duration | 50–100 ms (source states 30 ms reads as imperceptible, 150 ms reads as blur) | — | — | [OBSERVED] | [8] |
| Feedback density ceiling | ≤ 3–5 distinct feedback events per second | — | — | [OBSERVED] | [8] |

Correction to a prior revision: the hit-stop range was previously written as "40–80 ms (up to 90 ms) =
3–5 frames @60fps". Source [8] actually says **0.05–0.1 s**, i.e. 50–100 ms, and 40 ms is 2.4 frames
@60fps, not 3. Both the range and the frame conversion were wrong; use 50–100 ms = 3–6 frames.

The `≤ 4×` / `≥ 25×` multiplier thresholds in the table's first column are **this document's mapping onto
the §2.5 colour ramp, not [8]'s** — [8] is not slot-specific and names no multiplier values. Only the
amplitude and duration columns come from [8]. [ESTIMATE] (the thresholds)

Coordination offsets, per [8]: **sound + haptic at t=0 → flash at t=+20 ms → particles at t=+50 ms →
floating text at t=+100 ms.** [OBSERVED] [8]

**Haptics (mobile builds).** [8] gives these and the doc previously omitted them entirely, despite
anchoring the coordination ladder on "sound + haptic at t=0":

| Haptic parameter | Normal impact | Heavy impact | Tag | Source |
|---|---|---|---|---|
| Pulse duration | 80–120 ms | 150–200 ms | [OBSERVED] | [8] |
| Amplitude (of device max) | 30 % | 70 % | [OBSERVED] | [8] |
| Drive frequency | ≈ 40 Hz | ≈ 40 Hz | [OBSERVED] | [8] |

### 1.5 Sound on multiplier land

| Event | SFX key in SDK | Fires | Tag |
|---|---|---|---|
| Any `M` symbol lands | `sfx_multiplier_landing` | on `onSymbolLand`, i.e. at the moment the drop tween resolves, before the land Spine finishes | [MEASURED] [1] |
| Scatter lands (1st…5th) | `sfx_scatter_stop_1` … `sfx_scatter_stop_5` | pitched/indexed ladder, one distinct asset per scatter count | [MEASURED] [1] |
| Royal/low lands | `sfx_royals_landing` | declared in the sound enum | [MEASURED] [1] |

---

## 2. Multiplier VALUE change — increment, upgrade, reset

Source: `globalMultiplier/multiframe.json` (skeleton 725 × 450 u) + `GlobalMultiplier.svelte`. [MEASURED] [1]

### 2.1 Digit roll (`increment`) — total 433.3 ms / 13 frames

Two bones, an outgoing digit and an incoming digit, over-lapped.

| Bone | Start t | End t | Duration | Travel (skel. u) | Travel as % of panel height (450 u) | Easing (derived) |
|---|---|---|---|---|---|---|
| `bone_multi` (old value) | 0 | 200 ms | **200 ms / 6 f** | 0 → +252.69 (rolls out) | 56.2 % | `cubic-bezier(0.52, 0.28, 0.70, 0.55)` |
| `bone_multi_next` (new value) | 0 | 333.3 ms | **333.3 ms / 10 f** | −285.54 → 0 (rolls in) | 63.5 % | `cubic-bezier(0.30, 0.07, 0.62, 1.00)` |
| Overlap window | 0 | 200 ms | 200 ms both moving | — | — | — |

Practical rule: **the new digit takes 1.67× as long as the old digit to travel, and both start on the same
frame** — the incoming value arrives 133 ms after the outgoing one has left. [DERIVED]

### 2.2 Scale pulse when a multiplier is *applied* (`win`) — total 433.3 ms / 13 frames

| Element | t=0 | 66.7 ms | 133.3 ms | 266.7 ms | 300 ms | 433.3 ms |
|---|---|---|---|---|---|---|
| Panel root scale | 1.000 | **0.900** | — | **1.200** | — | 1.000 |
| Number bone (`bone_multi`, `bone_multi_next`) | 1.000 | — | 1.000 (starts) | — | **1.400** | 1.000 |

- Panel anticipation dip: **−10 % over 66.7 ms (2 frames)**, easing `cubic-bezier(0.32, −0.43, 0.66, 1.00)`
  (note the negative control — it lifts *up* 4.3 % before dipping). [DERIVED]
- Panel punch: 0.90 → **1.20 over 200 ms (6 frames)**, `cubic-bezier(0.33, 0.00, 0.46, 1.00)`. [DERIVED]
- Panel settle: 1.20 → 1.00 over 166.7 ms, `cubic-bezier(0.63, 0.00, 0.81, 1.56)` — control-point y of
  **1.56 means it undershoots below 1.0 and springs back**. [DERIVED]
- Number punch is **larger and later than the panel**: number peaks 1.40 at 300 ms, panel peaks 1.20 at
  266.7 ms. **33.3 ms (1 frame) offset, +0.20 scale differential.** [DERIVED] This parallax between frame
  and digit is what makes the number read as "bursting out of" the panel.
- Number-bone segment easings: rise 1.00 → 1.40 on `cubic-bezier(0.33, 0.17, 0.66, 1.00)` (133.3 → 300 ms),
  settle 1.40 → 1.00 on `cubic-bezier(0.33, 0.00, 0.67, 0.83)` (300 → 433.3 ms). [DERIVED] (These two
  curves were present in the parameter block of a prior revision but appeared nowhere in the prose, so they
  were unverifiable against the doc; they are stated here so the block is traceable.)
- Sparkle burst: **8 emitters** on this skeleton — note this is the panel burst, *not* the 6-emitter
  multiplier-land burst of §1.3 — spawn scale 0.80 → 0.10, staggered 33.3–66.7 ms apart, launched from
  t = 33.3 ms to t = 400 ms. [MEASURED]

### 2.3 Multiplier *upgrade* (value swaps in place, e.g. sticky wild multiplier increases)

From `ExpandingWilds.svelte` — the only place in the SDK where a multiplier's numeric value is upgraded
live: [MEASURED] [1]

```
await multiplierScale.set(2, { duration: 600 });   // grow to 200 % over 600 ms, LINEAR (Tween default)
wild.mult = newValue;                              // swap the digits AT PEAK (t = 600 ms)
await multiplierScale.set(1, { duration: 200 });   // snap back to 100 % over 200 ms, LINEAR
```

| Phase | Scale | Duration | Easing | Tag |
|---|---|---|---|---|
| Grow | 1.0 → **2.0** | **600 ms** | linear (`Tween` default) | [MEASURED] |
| Value swap | — | 0 ms (instant, at peak) | — | [MEASURED] |
| Return | 2.0 → 1.0 | **200 ms** | linear | [MEASURED] |
| **Total upgrade beat** | | **800 ms** | | [DERIVED] |

3:1 grow-to-return ratio. The digit change is hidden at maximum scale. The masking claim — that a viewer
cannot resolve a glyph swap at 200 % scale — is **[ESTIMATE]**, not a measured perceptual result; what is
measured is only that the SDK chooses to swap at the peak. Copy the 600 / 0 / 200 ms pattern for any
"x2 → x4" upgrade.

### 2.4 Reset (`reset`) — total 1000 ms / 30 frames

| Detail | Value | Tag |
|---|---|---|
| Spine `reset` animation length | 1000 ms | [MEASURED] |
| `sfx_multiplier_reset` fires at | **t = +300 ms** after the reset animation starts (`await waitForTimeout(300)` before broadcasting) | [MEASURED] |
| Motion | `bone_multi` bounces on a 5-hop decaying ladder: +54.6 → −194.0 → +162.4 → −203.1 → +162.4 → −225.1 skeleton units, hop period ≈ 166.7–200 ms | [MEASURED] |
| New value settles | `bone_multi_next` travels −84.98 → 0 between 900 ms and 1000 ms (100 ms) | [MEASURED] |

The 300 ms sound delay is deliberate: the audio lands **mid-ladder, not on the first impact.** Working the
arithmetic — 5 hops across the 915 ms before the new value slides in gives a mean period of 183 ms, so hop
peaks fall at ≈ 0 / 183 / 366 / 549 / 732 ms. **t = 300 ms sits between hop 2 and hop 3**, not on hop 2.
[DERIVED] (A prior revision claimed it "lands on the second bounce"; that does not survive the arithmetic.)

### 2.5 Multiplier value tiers and where the colour must change

The SDK's own tier bands (asset-level, three background states — `low`, `mid`, `high`): [MEASURED] [1]

| Tier | x-values bound to it in the reference game | Background Spine state | Static sprite atlas |
|---|---|---|---|
| **low** | 2×, 4× | `low_multiplier_static / _land / _pay` | `m1_2x.png`, `m1_4x.png` (sizeRatio 0.88) |
| **mid** | 5×, 7× | `mid_multiplier_*` | `m2_5x.png`, `m2_7x.png` (sizeRatio 1.00) |
| **high** | 10× | `high_multiplier_*` | `m3_10x.png` (sizeRatio 1.00) |

Note the mid/high sprites are rendered **13.6 % larger** than the low sprites (1.00 vs 0.88 cell ratio) —
tier is signalled by *size* as well as colour. [DERIVED]

Published commercial tier ladders to calibrate a colour ramp against:

| Game / provider | Tier | x-values | Tag | Source |
|---|---|---|---|---|
| Le Bandit (Hacksaw) | Bronze | 0.2×, 0.5×, 1×, 2×, 3×, 4× | [OBSERVED] | [14] |
| Le Bandit (Hacksaw) | Silver | 5×, 10×, 15×, 20× | [OBSERVED] | [14] |
| Le Bandit (Hacksaw) | Gold | 25×, 50×, 100×, 250×, 500× | [OBSERVED] | [14] |
| Gates of Olympus 1000 (Pragmatic) | single ladder, additive | 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 50, 100, 250, 500, 1000× | [OBSERVED] | [16] |
| Sugar Rush 1000 (Pragmatic) | per-cell doubling | 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024× (cap) | [OBSERVED] | [13] |
| Wanted Dead or a Wild (Hacksaw) | VS symbol | 2× … 100×, additive across symbols | [OBSERVED] | [15] |
| Stake Engine `0_0_lines` wild multiplier weights | — | 2 (w100), 3 (w50), 4 (w50), 5 (w50), 10 (w30), 20 (w20), 50 (w5) | [MEASURED] | [2] |
| Stake Engine `0_0_expwilds` freegame mult weights | — | 2 (w300), 3 (w100), 4 (w30), 5 (w20), 10 (w5), 20 (w5), 50 (w1) | [MEASURED] | [2] |

**Recommended 4-band colour ramp.** Every band boundary sits on a value that actually appears in the
tables above — no invented thresholds:

| Band | x-range | Colour | Glow `outerStrength` | Flash peak scale | Shake (px) | Hit-stop (ms) | Tag |
|---|---|---|---|---|---|---|---|
| T0 | 2× – 4× | desaturated / bronze, no bloom | 0 (none) | 1.2 | 0 | 0 | [ESTIMATE] |
| T1 | 5× – 20× | silver-blue | 4 | 1.5 | 0 | 0 | [ESTIMATE] |
| T2 | 25× – 99× | gold | 6 | 1.5 | 2 | 0 | [ESTIMATE] |
| T3 | ≥ 100× | red/white hot | 8 | 1.8 | 9 (range 8–10) | 60 | [ESTIMATE] |

Band boundaries at **5×, 25×, 100×** are chosen because those are exactly the tier breaks Hacksaw uses
between bronze→silver→gold on Le Bandit and the point where Gates' ladder jumps by 2× steps. [DERIVED] [14][16]

---

## 3. COLLECT / APPLY — gathering multipliers onto a win

Source of truth: `bookEventHandlerMap.ts` → `boardMultiplierInfo`, `MultiplierBoard.svelte`,
`MultiplierTotal.svelte`, `tumbleWin/tumble_multiplier.json`. [MEASURED] [1]

### 3.1 The exact ordered sequence

| # | Step (SDK emitter event) | Duration | Blocking? | Sound |
|---|---|---|---|---|
| 1 | `tumbleWinAmountShow` + `tumbleWinAmountUpdate` (pre-collect total, `animate: false`) | 0 ms | no | — |
| 2 | `multiplierBoardShow` + `multiplierBoardInit` (clone every `M` into an overlay board) | 0 ms | no | `tumble_win_4` |
| 3 | `multiplierBoardAnimate` — every `M` plays its `*_multiplier_pay` Spine, awaited via `Promise.all` | **2000 ms** (Spine length) | yes | — |
| 4 | `boardWithMovingMultiplierTexts` — underlying board symbols swap to `M_TAKEN_*` (spent state) | 0 ms | no | — |
| 5 | `multiplierBoardMove` — all badges tween to board centre | **500 ms** | yes | — |
| 6 | `multiplierBoardReset` + `multiplierBoardHide` | 0 ms | no | — |
| 7 | `multiplierTotalShow` + `multiplierTotalUpdate` (sum) | 0 ms | no | `sfx_multiplier_win` |
| 8 | `multiplierTotalAnimate` — `tumble_multiplier` `explosion` Spine | **1800 ms** | yes | — |
| 9 | `multiplierTotalHide` | 0 ms | no | `sfx_multiplier_explosion_a` |
| 10 | `tumbleWinAmountUpdate` (post-multiplier total, `animate: true`) | count-up | yes | — |
| | **Total collect ceremony** | **4300 ms** = 2000 (step 3) + 500 (step 5) + 1800 (step 8) | | [DERIVED] |

The 4300 ms figure is the sum of the three blocking steps only. **It excludes step 10's count-up**, whose
length is `presentDuration` for the win level reached (0 – 32 000 ms, §7.3). Worst case the full ceremony
is 4300 + 32 000 + 300 = **36 600 ms**. [DERIVED]

### 3.2 Travel leg — exact parameters

| Parameter | Value | Tag |
|---|---|---|
| Duration | **500 ms** | [MEASURED] |
| Easing | `quartInOut` — `t < 0.5 ? 8t⁴ : −8(t−1)⁴ + 1` | [MEASURED] [4] |
| Path | straight line; X and Y tweened as two independent tweens with identical options (`Promise.all([moveX(), moveY()])`) | [MEASURED] |
| Destination | board centre: `(boardWidth × 0.5, boardHeight × 0.5)` | [MEASURED] |
| **Stagger when N multipliers collect** | **0 ms — all N fire simultaneously** (`Promise.all` over a flattened array) | [MEASURED] |
| Trail / ribbon | none in the reference; travel is a bare transform tween | [MEASURED] |

**Zero stagger is the reference implementation's weakest feel decision.** A simultaneous 500 ms
`quartInOut` convergence reads as one soft event regardless of whether 2 or 9 multipliers collect: the
count is never made legible, because every badge departs and arrives on the same frame. Published
commercial behaviour instead
sequences them — Big Bass's fisherman collect has money symbols "fly across the screen toward him" one
after another. [OBSERVED] [18]

**Recommended stagger ladder** (keeps total ceremony bounded while making count legible):

| N multipliers | Per-item stagger | Per-item travel | Total collect span | Tag |
|---|---|---|---|---|
| 2 | 120 ms | 500 ms | 620 ms | [ESTIMATE] |
| 3–4 | 100 ms | 450 ms | 650–750 ms | [ESTIMATE] |
| 5–8 | 80 ms | 400 ms | 720–960 ms | [ESTIMATE] |
| 9+ | 60 ms, capped so total ≤ 1200 ms | 380 ms | ≤ 1200 ms | [ESTIMATE] |

Rationale: 60–120 ms is above the 100 ms "instant" perceptual bucket only at the top of the range, so each
item still registers as a discrete event without the sequence dragging. [DERIVED] [10]
Stagger should be **ordered by value ascending** so the biggest multiplier arrives last. [ESTIMATE]

### 3.3 The `*_multiplier_pay` (collect-source) animation — 2000 ms / 60 frames

| Beat | t (ms) | Frame | Scale | Note |
|---|---|---|---|---|
| Idle breath | 0 → 400 | 0–12 | 1.000 → 1.010 | almost nothing happens for the first 400 ms — this is the "queue" window |
| Wind-up squash | 533.3 | 16 | **0.900** | |
| Pop | 733.3 | 22 | **1.160** | same +16 % as the land punch (§1.1) |
| Fall | 1200 | 36 | 0.900 | |
| Settle | 1500 | 45 | 1.000 | |
| Shockwave ring | 500 → 1133.3 | 15–34 | **1.000 → 3.676** | 633.3 ms expansion, 3.68× |
| Tier-specific `pick_l` / `pick_r` arms (mid/high only) | 0 → 1067 | | 1.010 → 0.920 → **1.120** → 0.980 | extra 2-bone flourish absent from `low` tier |

**Tier differentiation in the pay animation is purely additive VFX bones, not a bigger scale.** Low tier =
`global` + `shockwave` (2 animated bones). Mid/high = `global` + `shockwave` + `pick_l` + `pick_r`
(4 bones). [MEASURED] [1]

### 3.4 Impact at the destination — `tumble_multiplier` `explosion`, 1800 ms / 54 frames

| Layer | Timeline | Tag |
|---|---|---|
| Total-value glyph scale | 0.55 → 1.00 @233 ms → hold to 333 ms → 0.50 @533 ms → 0.55 @667 ms → hold to 867 ms | [MEASURED] |
| `radial` dim-scrim alpha (`#1b1e28`) | 0 → α167/255 @733 ms → α117 @1500 ms → 0 @1800 ms | [MEASURED] |
| `radial2` purple flash (`#a16ef7`) | 0 → α35 @200 ms → 0 @300 ms; second pulse → α43 @1467 ms → 0 @1800 ms | [MEASURED] |
| `tumblemultiplier_add` glyph | invisible until 133 ms, α255 @433 ms, gone @633 ms — **300 ms fade-in + 200 ms fade-out, 500 ms total on screen** (a prior revision called this "a 200 ms ghost", which counted only the fade-out) | [MEASURED] |
| Main glyph fade-out | α255 @1700 ms → α0 @1766.7 ms — **66.7 ms hard cut-out** | [MEASURED] |
| Renders at | `boardWidth × 4` wide, centred on the board | [MEASURED] |

The destination impact is therefore **a full-board darkening scrim (peak α 0.655 at 733 ms) plus two
purple flashes**, not a particle burst. The scrim stays at or above α 0.459 from **733 ms to 1500 ms —
a 767 ms legibility window** — then releases to 0 over the final 300 ms. [DERIVED]

### 3.5 The mid-collect "combine" pulse (per-win multiplier applied to a cluster)

From `ClusterWinAmount.svelte` — how a `win × mult` label collapses into a single result: [MEASURED] [1]

| Step | Timing | Detail |
|---|---|---|
| Show `£X × M` label | t = 0 | label carries both operands |
| Wait | **1000 ms** (÷ timeScale) | |
| Play `sfx_multiplier_combine_a` | t = 1000 ms | |
| Collapse | scale 1.0 → **0.1 over 200 ms** (÷ timeScale) | linear |
| Re-expand with the *product* | scale 0.1 → **1.0 over 200 ms** | linear; text swapped while tiny |
| Float | y → −1 cell over **2000 ms** (÷ timeScale) | linear, runs concurrently |
| Fade out | `FadeContainer`, 400 ms default | linear |

Same trick as §2.3 in reverse: the value swap happens at the **minimum** of the scale curve (0.1) instead
of the maximum. 400 ms round trip either way. [DERIVED]

---

## 4. Sticky / persistent multipliers

Source: `price` app — `StickyBoard.svelte`, `StickySymbol.svelte`, `symbolsSpecial/symbols.json`. [MEASURED] [1]

### 4.1 State machine

| State | Spine animation | Length | Loops? |
|---|---|---|---|
| Arriving / locking in | `scatter_open` | 2000 ms | no |
| **Locked idle** | `scatter_loop` | **2000 ms** | **yes** |
| Re-hit / reactivation | `scatter_hit` | 667 ms | no |
| Pays out / triggers | `scatter_trigger` | 2000 ms | no |
| Closing | `scatter_close` | 2000 ms | no |

### 4.2 Idle pulse — the "this is locked" read

`scatter_loop`, bone `scatter_box`: [MEASURED]

| t (ms) | Frame | scale.x | scale.y | translate.y (u) |
|---|---|---|---|---|
| 0 | 0 | 1.000 | 1.000 | 0 |
| 500 | 15 | **1.040** | **0.920** | −4.0 |
| 1000 | 30 | 1.000 | 1.000 | 0 |
| 1500 | 45 | 1.040 | 0.920 | −4.0 |
| 2000 | 60 | 1.000 | 1.000 | 0 |

- **Idle pulse period = 1000 ms (2 beats inside a 2000 ms loop).** [MEASURED]
- Amplitude: **+4 % X / −8 % Y** — a *non-uniform* squash, not a uniform breathe. This is what makes it
  read as "held down / compressed" rather than "glowing". [DERIVED]
- Sub-layers (`scatter_bg_spring`, `_spring2`, `_spring3`) counter-scale to 0.96 X on the same 1000 ms
  period — an anti-phase spring. [MEASURED]
- Background radial slowly ramps 1.00 → 1.30 across the full 2000 ms and snaps back at loop — a 2 s
  secondary breath under the 1 s primary. [MEASURED]

**Frequency check:** 1 Hz pulse is well inside the ≤ 3 flashes/s photosensitivity limit. [DERIVED] [11]
Do not go above 2 Hz on a persistent locked-state pulse.

### 4.3 Reactivation flash — `scatter_hit`, 667 ms / 20 frames

| t (ms) | Frame | `scatter_box_closed` scale x/y | translate.y (u) | `scatter_radial` scale |
|---|---|---|---|---|
| 0 | 0 | 1.00 / 1.00 | 0 | 0.10 |
| 133.3 | 4 | **1.10 / 0.90** | **−136.0** | **1.00** ← flash peak |
| 266.7 | 8 | **0.90 / 1.10** | +12.0 | — |
| 466.7 | 14 | 1.04 / 0.96 | −6.0 | — |
| 667 | 20 | 1.00 / 1.00 | 0 | 0.10 |

- **Reactivation flash: 0.10 → 1.00 in 133.3 ms (4 frames), decays back to 0.10 over the remaining 533.7 ms.** [MEASURED]
- The symbol body does a **full squash/stretch inversion**: wide-and-flat (1.10/0.90) at 133 ms, then
  tall-and-thin (0.90/1.10) at 267 ms — a **133.3 ms half-period wobble**, then two decaying beats. [DERIVED]
- The −136.0 u lift at the squash frame is **17.3 % of the 785 u skeleton height** (§8.1 gives the skeleton
  dimensions for this same file). That is a far bigger displacement than the idle pulse's −4.0 u
  (**0.51 % of skeleton height**) — a **26.7× jump**, which is what separates "reactivated" from "idling".
  [DERIVED]
- Bow/ribbon secondary bone lags the body by **66.7 ms** (peaks at 200 ms vs body's 133.3 ms). [MEASURED]
- Wipe mask sweeps 0 → 540 u X and 1.00 → 1.60 X-scale between 66.7 ms and 600 ms — a 533 ms shine sweep. [MEASURED]

### 4.4 Trigger / payout — `scatter_trigger`, 2000 ms

Ten-keyframe decaying wobble on `scatter_box`: scale.x/y goes
1.00 → 0.98/1.04 → **1.16/0.80** (200→500 ms) → **0.90/1.20** (633 ms) → 1.00 (767 ms) → 0.88/1.22 (967 ms)
→ 1.00 (1167 ms) → 0.88/1.22 (1433 ms) → 1.16/0.80 (1700 ms) → settle. [MEASURED]
Peak deformation **±20–22 %** (extremes 1.16/0.80 and 0.88/1.22). Counting local extrema in `scale.x` —
0.98, 1.16, 0.90, 0.88, 0.88, 1.16 — gives **6 extrema = 3 full oscillations**, not 5 as a prior revision
claimed. Minima-to-minima spacing 967 → 1433 ms puts the **wobble period at ≈ 400–470 ms**. [DERIVED]
`scatter_radial` halo: 0.60 → **1.60** @1000 ms → 0.60 @1833 ms (500 ms rise, 833 ms fall). [MEASURED]

---

## 5. Symbol feedback

### 5.1 Landing weight — the drop tween itself

Two engine families ship in the SDK. Numbers are engine parameters, not durations, because durations are
computed as `distance / speed` at runtime. [MEASURED] [1]

**Cascade / tumble engines (`cluster`, `scatter`, `ways`):**

| Parameter | Default | Turbo ("fast") | Unit | Tag |
|---|---|---|---|---|
| `reelFallInDelay` | 80 | 80 | ms between reels | [MEASURED] |
| `reelFallOutDelay` | 145 | 145 | ms between reels | [MEASURED] |
| `symbolFallInSpeed` | 3.5 | 7 | px/ms | [MEASURED] |
| `symbolFallInInterval` | 30 | 0 | ms between symbols in a reel | [MEASURED] |
| `symbolFallInBounceSpeed` | 0.15 | 0.3 | px/ms | [MEASURED] |
| `symbolFallInBounceSizeMulti` | 0.5 | 0.25 | × symbol height | [MEASURED] |
| `symbolFallOutSpeed` | 3.5 | 7 | px/ms | [MEASURED] |
| `symbolFallOutInterval` | 20 | 0 | ms | [MEASURED] |
| `reelPaddingMultiplierNormal` | 1.25 | 1.25 | × | [MEASURED] |
| `reelPaddingMultiplierAnticipated` | **18** | 18 | × (14.4× the normal padding) | [MEASURED] |
| `MOTION_BLUR_VELOCITY` | 31 | 31 | filter velocity | [MEASURED] |

**Spinning-reel engine (`lines`):**

| Parameter | Default | Turbo | Unit | Tag |
|---|---|---|---|---|
| `reelPreSpinSpeed` | 2 | 5 | px/ms | [MEASURED] |
| `reelSpinSpeed` | 3 | 5 | px/ms | [MEASURED] |
| `reelSpinSpeedBeforeBounce` | 4 | 4 | px/ms | [MEASURED] |
| `reelBounceBackSpeed` | 0.15 | 0.15 | px/ms | [MEASURED] |
| `reelBounceSizeMulti` | **0.30** | **0.05** | × symbol height | [MEASURED] |
| `reelSpinDelay` | 145 | 145 | ms between reels | [MEASURED] |
| `reelPaddingMultiplierNormal` | **1.2** | 1.2 | × | [MEASURED] |
| `reelPaddingMultiplierAnticipated` | 10 | 10 | × (8.3× the normal padding) | [MEASURED] |

The lines engine's `reelPaddingMultiplierNormal = 1.2` was quoted in §6.4 by a prior revision but was
missing from this table, which made §6.4's **8.3×** figure (= 10 / 1.2) impossible to reproduce from the
doc. It is listed here so the derivation closes.

Spin-phase easings for the lines engine: spin-up `backIn`, spin loop `linear`, bounce-back `sineOut`
(`sin(t·π/2)`). [MEASURED] [1][4]

**Derived landing durations** at cell height 100 px (the `scatter` app's `SYMBOL_SIZE`):

| Quantity | Formula | Default | Turbo | Tag |
|---|---|---|---|---|
| Bounce distance | `cellH × bounceSizeMulti` | 50 px | 25 px | [DERIVED] |
| Bounce duration | `bounceDist / bounceSpeed` | **333 ms** | **83 ms** | [DERIVED] |
| Bounce easing | `backOut`, `s = 1.70158` → `--t·t·((s+1)t + s) + 1` | — | — | [MEASURED] [4][19] |
| Tumble slide-down settle | fixed `bounceDuration = 200 ms`, `backOut` | 200 ms | 200 ms | [MEASURED] |
| Reel-to-reel stagger | `reelFallInDelay` / `reelSpinDelay` | 80 / 145 ms | same | [MEASURED] |
| Symbol-to-symbol stagger in a reel | `symbolFallInInterval` | 30 ms | 0 ms | [MEASURED] |

`backOut(s = 1.70158)` is `f(t) = u²((s+1)u + s) + 1` with `u = t − 1`. Solving `f'(t) = 0` gives
`u* = −2s / (3(s+1)) = −0.41990`, so the overshoot peaks at **exactly 1.10000 of the travel distance at
t = 0.5801**. [DERIVED] [4][19]

A prior revision stated "≈ 1.099 … at t ≈ 0.60"; both figures were slightly off. The peak is 1.1000 (the
constant 1.70158 is chosen precisely to make it a clean 10 % overshoot) and it occurs at t = 0.580, not
0.60. So a 50 px bounce overshoots **5.00 px** past rest before settling; a 25 px turbo bounce overshoots
**2.50 px**. [DERIVED]

### 5.2 Low symbol vs premium symbol landing — the real difference

**There is none in the transform envelope.** The SDK gives L1–L4 and H1–H5 *identical* `land` assets
(both are plain static sprites, `sizeRatios {1,1}`) and identical win-pulse envelopes. [MEASURED] [1]

The differentiation is entirely in asset complexity and in which symbols get a bespoke land animation:

| Symbol class | `land` asset type | Land animation length | Animated bones in win anim | Animated slots in win anim | Tag |
|---|---|---|---|---|---|
| Low (L1–L4) | static sprite | 0 ms (none) | 6–7 | 10 | [MEASURED] |
| High (H1–H5) | static sprite | 0 ms (none) | 9–19 | 8–31 | [MEASURED] |
| Multiplier (M) | Spine `*_land` | **1000 ms** | 2–4 (+**6** sparkle emitters, §1.3) | — | [MEASURED] |
| Wild (W) | Spine `wild_dynamite_land` | **1000 ms** | spark emitters from t=300 ms | — | [MEASURED] |
| Scatter (S) | Spine `scatter_land` | **500 ms** | 6 | — | [MEASURED] |

**Actionable rule from this:** premium symbols are not "bigger", they carry **more animated bones at an
identical scale envelope**. Taking the table's own ranges, the bone-count ratio spans **1.3× (9 high vs 7
low) to 3.2× (19 high vs 6 low)** — so the honest rule is "**1.3–3.2× the bone count, centre ≈ 2.0×**".
The 2.0× centre is the **geometric mean** of the two endpoints, `√(1.286 × 3.167) = 2.018` — it is *not* a
median of a measured distribution, because only the endpoints were counted. [DERIVED]

A prior revision said "2–3× denser in animated layers"; that overstates the floor and, more importantly,
**does not hold for slot counts at all**. The cited example proves the opposite: H1 drives 19 bones but
only **8** slots, against L1's 6 bones and **10** slots — the premium symbol has *fewer* animated slots
than the low symbol. Differentiate on **bone count**, not slot count. [DERIVED]

If you want a *transform* difference between low and premium landing (the SDK has none), the safe
authored deltas are:

| Class | Squash depth | Punch peak | Land total | Tag |
|---|---|---|---|---|
| Low | 0.94 | 1.06 | 260 ms | [ESTIMATE] |
| Premium | 0.90 | 1.12 | 380 ms | [ESTIMATE] |
| Special (W / M / S) | 0.90 | 1.16 | 500–1000 ms (matches SDK) | [MEASURED] |

### 5.3 Win pulse envelope — identical across all paying tiers

`symbols/h1.json`…`l4.json`, bone `global` / `scale/rotate`. Every one of the nine paying symbols shares
this exact curve. [MEASURED] [1]

| t (ms) | Frame | Scale | Beat |
|---|---|---|---|
| 0 | 0 | 1.000 | |
| 66.7 | 2 | **0.960** | anticipation dip (−4 %) |
| 166.7 | 5 | 1.100 | first pop |
| 466.7 | 14 | 1.200 | settle-up plateau begins |
| 1466.7 | 44 | 1.240 | slow creep across a 1 s hold |
| 1666.7 | 50 | **0.800** | hard collapse (−20 %) over 200 ms |
| 1866.7 | 56 | 1.040 | rebound |
| 2000 | 60 | 1.000 | rest |

- Total win animation **2000 ms / 60 frames** for high symbols, **1966.7 ms / 59 frames** for lows. [MEASURED]
- Scatter win (`scatter_win`) is the same shape at reduced amplitude: 0.98 → 1.05 → 1.10 → 1.12 → 0.901 →
  1.021 → 1.00 over 1966.7 ms. [MEASURED]
- Peak-to-trough range: paying symbols **0.80 → 1.24 (Δ 0.44)**; scatter **0.901 → 1.12 (Δ 0.22)**. [DERIVED]

**Recommended tier-scaled win pulse** if you want tiers to differ (the SDK does not):

| Tier | Anticipation dip | Peak | Hold at peak | Collapse | Total | Tag |
|---|---|---|---|---|---|---|
| Low (L) | 0.97 | 1.12 | 400 ms | 0.90 | 1200 ms | [ESTIMATE] |
| High (H) | 0.96 | 1.20 | 1000 ms | 0.80 | 2000 ms (= SDK) | [MEASURED] envelope, [ESTIMATE] assignment |
| Wild / Scatter / Multiplier | 0.90 | 1.24 | 1000 ms | 0.80 | 2000 ms | **[ESTIMATE]** |

The special-symbol row is **[ESTIMATE], not [MEASURED]** — a prior revision tagged it measured and quoted
a "1.24–1.40" peak, which contradicts three measured facts in this same document: the SDK's `scatter_win`
peaks at **1.12** and collapses to **0.901** over **1966.7 ms** (§5.3 above), the multiplier land peaks at
**1.16** over **1000 ms** (§1.1), and the **1.40** figure belongs to the global-multiplier *number bone*
over **433.3 ms** (§2.2) — a HUD element, not a board symbol. No SDK board symbol is authored to 1.40.

### 5.4 Glow radius as a fraction of cell size

The SDK does not use a runtime glow filter on symbols — glow is baked into Spine slot artwork. Measurable
proxies: [MEASURED] [1]

| Element | Rendered size | As fraction of cell (`SYMBOL_SIZE`) | Tag |
|---|---|---|---|
| Scatter symbol footprint (`sSizeRatios`) | 2.50 × 2.30 cells | **250 % / 230 %** | [MEASURED] |
| Wild symbol footprint (`wSizeRatios`) | 1.35 × 1.15 cells | 135 % / 115 % | [MEASURED] |
| Scatter static sprite | 1.243 × 1.243 cells | 124 % | [MEASURED] |
| Wild static sprite | 1.12 × 1.12 cells | 112 % | [MEASURED] |
| Multiplier badge (`M_SIZE`) | 0.30 × 0.30 cells | 30 % | [MEASURED] |
| Explosion VFX | 1.00 × 1.00 cells | 100 % | [MEASURED] |
| Board frame glow panel (`reelhouse_glow`) | full board | breathes 0.974→1.111 X / 1.054→1.198 Y on a **1000 ms** loop | [MEASURED] |
| Scatter land shockwave ring | 1.0 → **20.0** over 166.7 ms | exactly 20× authored radius; expansion rate 114× /s | [MEASURED] |
| Multiplier pay shockwave | 1.0 → **3.676** over 633 ms | | [MEASURED] |

**Glow-radius rule:** a symbol's "hot" halo needs the sprite drawn at **112–124 % of cell** for a subtle
special-symbol read, and **230–250 % of cell** when the symbol must dominate the board (scatter). Both
ranges are [DERIVED] — they are read straight off the measured footprints above.

The further claim that **anything under 110 % of cell disappears against a busy background** is
**[ESTIMATE]**, not derived: no legibility test was run, and the SDK simply happens to have no special
symbol authored below 112 %. Treat 110 % as a convention, not a threshold.

If you use `pixi-filters` `GlowFilter` instead of baked art, the documented defaults are
`outerStrength: 4`, `innerStrength: 0`, `color: 0xffffff`, `alpha: 1`, `quality: 0.1`, `knockout: false`.
[MEASURED] [7]

> **Caveat on `distance`.** A prior revision stated `distance: 10` as the library default. The published
> API page renders the `distance` default as **`false`**, not `10`. The `10` appears in the filter's
> `DEFAULT_OPTIONS` constant but the two do not agree in the shipped docs, so **set `distance` explicitly
> at construction and do not rely on the default**. `distance` is also baked into the shader at
> construction time and **cannot be changed after the filter is created** — budget it up front.

At a 100 px cell, `distance: 10` = **10 % of cell**; to match the SDK's baked halo you want
`distance ≈ 0.12–0.25 × cellPx`. [DERIVED]

### 5.5 Dim treatment for non-winning symbols

**The Stake Engine reference does not dim non-winning symbols at all.** Winning symbols switch
`symbolState` to `'win'` (playing a Spine) and afterwards to `'postWinStatic'`; every other symbol is left
untouched at full alpha. [MEASURED] [1] The only dimming anywhere in the pipeline is:

| Dim usage | Colour | Alpha | Fade | Tag |
|---|---|---|---|---|
| Big-win / FS-intro full-screen scrim (`CanvasSizeRectangle`) | `0x000000` | **0.50** | via `FadeContainer`, **400 ms** default, linear | [MEASURED] |
| Board mask overlay (`lines/BoardMask`) | — | 0.50 | — | [MEASURED] |
| Multiplier-total board scrim (`tumble_multiplier` `radial` slot) | `#1b1e28` | 0 → **0.655** @733 ms → 0.459 @1500 ms → 0 @1800 ms | Spine-authored | [MEASURED] |
| Disabled UI button | — | 0.50 | — | [MEASURED] |

**Recommended non-winner dim** (the SDK has none, so this is a build decision):

| Parameter | Value | Rationale | Tag |
|---|---|---|---|
| Non-winning symbol alpha during a win presentation | **0.35–0.45** | matches the SDK's established 0.50 scrim convention while leaving symbols identifiable | [ESTIMATE] |
| Fade-in to dim | **150 ms**, `cubicOut` | fast enough that the dim reads as part of the win hit, not a separate event | [ESTIMATE] |
| Hold | duration of the win pulse (see §5.3: 1200–2000 ms) | | [ESTIMATE] |
| Fade back to 1.0 | **250 ms**, linear | | [ESTIMATE] |
| Desaturation alongside alpha | 0.4–0.6 saturation | optional; alpha alone loses colour-blind users' read | [ESTIMATE] |
| **Do not** dim | during a cascade/tumble drop, or during the anticipation window | dimming a moving board reads as a frame drop | [ESTIMATE] |

---

## 6. Feature trigger impact — 3 scatters land

### 6.1 What the SDK actually does, in order

`freeSpinTrigger` handler, `bookEventHandlerMap.ts`: [MEASURED] [1]

| # | Step | Duration | Blocking | Sound at this step |
|---|---|---|---|---|
| 1 | `sfx_scatter_win_v2` broadcast | 0 ms | no | `sfx_scatter_win_v2` |
| 2 | `boardShow` + `boardWithAnimateSymbols` on the scatter positions → each scatter plays `scatter_win` | **1966.7 ms** | **yes** | — |
| 3 | `sfx_superfreespin` broadcast | 0 ms | no | `sfx_superfreespin` |
| 4 | `uiHide` (awaited) | `FadeContainer` 400 ms | yes | — |
| 5 | `transition` — `transition.json` `animation` | **1666.7 ms** | yes | — |
| 6 | `freeSpinIntroShow` + `jng_intro_fs` + `bgm_freespin` | 0 ms | no | `jng_intro_fs`, music swap |
| 7 | `freeSpinIntroUpdate` — intro card | **667 ms intro + 2800 ms idle loop, held until player input** | yes | — |
| 8 | `boardFrameGlowShow` (`reelhouse_glow_start` 500 ms → `_idle` 1000 ms loop) | 500 ms then loops | no | — |
| 9 | `globalMultiplierShow` + `globalMultiplierUpdate(1)` | reset anim 1000 ms | yes | `sfx_multiplier_reset` @+300 ms |
| 10 | `freeSpinCounterShow` / `Update`, `uiShow`, `drawerButtonShow`, `drawerFold` | 400 ms fades | mixed | — |
| | **Trigger → first free spin, minimum** | **4700.4 ms pre-tap + player tap + 1400 ms post-tap = 6100.4 ms** | | [DERIVED] |

Arithmetic, because a prior revision asserted "≈ 5.1 s" without a derivation that reproduces:

- **Pre-tap (blocking, steps 2 → 7):** 1966.7 + 400 + 1666.7 + 667 = **4700.4 ms**
- **Player tap** — unbounded; the SDK has no auto-advance (§7.2)
- **Post-tap (blocking, steps 9 → 10):** 1000 + 400 = **1400 ms**
- **Total machine time = 6100.4 ms**, excluding all player reaction time

The old 5.1 s figure appears to have counted steps 2/4/5/7/10 while silently dropping step 9's blocking
1000 ms reset animation. Use 6.1 s as the machine-time floor. [DERIVED]

### 6.2 Freeze, flash, camera

| Element | SDK reference | Recommended build value | Tag |
|---|---|---|---|
| **Board freeze on 3rd scatter** | none — no explicit freeze; the blocking `scatter_win` (1966.7 ms) *is* the freeze | 250–400 ms hard freeze before the scatter win animation starts | [MEASURED] / [ESTIMATE] |
| **Hit-stop on the 3rd scatter landing** | none | **60–90 ms** (**3.6–5.4 frames @60fps**), the upper-middle of [8]'s 50–100 ms range because this is the game's biggest single moment | [ESTIMATE] from [8] |
| **Flash** | `scatter_land` `ring` bone 1.0 → **20.0 over 166.7 ms**; `scatter_glow` 0.92 → 1.04 → 1.00 over 500 ms | keep the 166.7 ms ring; add a 60 ms full-screen white flash at ≤ 15 % alpha | [MEASURED] / [ESTIMATE] |
| **Camera zoom / punch** | none in the SDK | zoom 1.00 → **1.06** over 180 ms `backOut(1.70158)`, hold 120 ms, return over 320 ms `cubicOut` | [ESTIMATE] |
| **Screen shake** | none | 8–10 px amplitude, 90 ms, exponential decay, directional downward | [ESTIMATE] from [8][9] |
| **Flash-rate ceiling** | — | ≤ 3 flashes/s; a trigger sequence must not stack ring + white flash + shake flashes into more than 3 luminance transitions inside 1 s | [MEASURED] [11] |

### 6.3 The sound gap

| Parameter | Value | Tag | Source |
|---|---|---|---|
| SDK behaviour | `sfx_scatter_win_v2` fires, then `sfx_superfreespin`, then `jng_intro_fs` — **three sequential one-shots, no authored silence** | [MEASURED] | [1] |
| Anticipation loop handling | `sfx_anticipation` loops and fades **0 → 1 over 1000 ms** on mount; hard-stopped on unmount (no fade-out) | [MEASURED] | [1] |
| Published technique | a brief complete silence immediately before a big win is revealed creates the anticipation gap | [OBSERVED] | [20][21] |
| Recommended gap | **cut music + all loops to 0 for 220–350 ms** starting on the 3rd scatter's contact frame, then hit the trigger stinger | [ESTIMATE] | — |
| Music duck instead of cut | −12 to −18 dB, 40 ms attack, 600 ms release | [ESTIMATE] | — |
| UI/microinteraction one-shot length | **80–120 ms** (button press animation, `zoomScale` 0.90–0.92) | [OBSERVED] | [8] |

**Sound-to-visual sync — corrected, and the correction matters.** A prior revision of this file stated
"≤ 12 ms ideal, 15 ms maximum" and tagged it [MEASURED] from [8]. **Both halves are wrong.** Source [8]
says only "below 15 ms, player action confirmation speed improves by 22 %", attributes it to unnamed
"Sony Labs data", and cites nothing — the "12 ms ideal" appears nowhere in it and was invented. Use the
actual broadcast standards instead, which are public, numeric, and **asymmetric**:

| Standard | Audio LEADS video (early) | Audio LAGS video (late) | What it means | Tag | Source |
|---|---|---|---|---|---|
| ITU-R BT.1359-1 — **detectability** threshold, expert viewers | **45 ms** | **125 ms** | beyond this, desync is *noticed* | [MEASURED] | [26] |
| ATSC IS-191 — **acceptability** limit | **15 ms** | **45 ms** | production target you should hold | [MEASURED] | [26] |
| EBU R37 — end-to-end | **40 ms** | **60 ms** | whole-chain budget | [MEASURED] | [26] |
| EBU R37 — per individual stage | **5 ms** | **15 ms** | per-stage budget | [MEASURED] | [26] |

**The actionable asymmetry: ears are roughly 3× less forgiving of early audio than late audio.** Never
fire a land/collect SFX ahead of its visual frame. Build target for slot feedback: **audio on the visual
frame, drifting late by up to 45 ms if the mixer forces a choice, never early by more than 15 ms.**
[DERIVED] [26] At 60 fps one frame = 16.7 ms, so a one-frame *late* SFX is inside every standard above;
a one-frame *early* SFX already exceeds ATSC and EBU per-stage limits.

The 220–350 ms gap number is chosen to sit between the 100 ms "instant" bucket (too short to register as
silence) and 1 s (long enough to read as a bug). [DERIVED] [10]

### 6.4 Anticipation (reels 4/5 teasing a scatter)

| Parameter | Value | Tag |
|---|---|---|
| `anticipation_intro` | 1333.3 ms / 40 frames | [MEASURED] |
| `anticipation_loop` | 1333.3 ms / 40 frames, loops | [MEASURED] |
| `anticipation_out` | 666.7 ms / 20 frames | [MEASURED] |
| `payframe` variant | 2000 ms | [MEASURED] |
| Reel padding multiplier while anticipating | **18×** normal (cascade engines) / **10×** (lines engine) vs 1.25× / 1.2× normal | [MEASURED] |
| → Effective reel-stop delay multiplier | **14.4×** (cascade), **8.3×** (lines) | [DERIVED] |
| Anticipation SFX fade-in | 0 → 1 over **1000 ms** | [MEASURED] |
| Anticipation graphic width | `SYMBOL_SIZE × 0.56` per reel column, offset y `−0.06 × SYMBOL_SIZE` | [MEASURED] |

---

## 7. Feature intro card ("10 FREE SPINS")

`fsIntro/fs_screen.json` + `fs_screen_number.json` + `fs_total_number.json`, all three identical lengths. [MEASURED] [1]

### 7.1 Entrance — `intro`, 666.7 ms / 20 frames

| Element | t (ms) | Value | Note |
|---|---|---|---|
| `FS_Frame_A` scale | 0 | **0.03** | starts at 3 % — effectively a point |
| | 266.7 | **1.10** | overshoot +10 %, easing `cubic-bezier(0.33, 0.00, 0.67, 1.00)` |
| | 533.3 | 0.96 | undershoot −4 % |
| | 666.7 | 1.00 | settle |
| `FS_Frame_A` alpha | 0 → 233.3 | 0 → 255 | **233.3 ms fade-in (7 frames)** |
| `particles` scale | 0 → 666.7 | 0.80 → 1.00 | |
| `particles2` scale | 0 → 666.7 | 1.30 → 1.53 | |
| `particles` / `particles2` alpha (`#ffd330`) | 0 → 666.7 | 0 → 255 / 0 → 221 | |
| `radial`, `radial3` scale | 0 → 666.7 | 0.30 → 1.00 | |
| Backdrop scrim | on show | `0x000000` @ **α 0.50** | via `FadeContainer` |

**Entrance signature: 0.03 → 1.10 → 0.96 → 1.00 across 667 ms, with a 233 ms alpha ramp that finishes
before the scale peak.** [DERIVED]

### 7.2 Hold — `idle`, 2800 ms / 84 frames, looping

| Element | Behaviour | Tag |
|---|---|---|
| `FS_Frame_A` scale | 1.000 → **1.020** @1300 ms → 1.000 @2800 ms — a **±2 % breathe on a 2.8 s period** | [MEASURED] |
| `FS_Frame_A2` (secondary sheen) alpha | 0 until 600 ms, → α134 @1466.7 ms, oscillating | [MEASURED] |
| `particles` scale | 1.00 → 2.00 across 2800 ms, alpha 255 @1266.7 ms → 0 @2800 ms | [MEASURED] |
| `particles2` | 1.53 → 2.00 @1300 ms → reset @1333.3 ms → 1.53 @2800 ms (a 1.3 s re-emit cycle) | [MEASURED] |
| **How long the card actually holds** | **indefinitely** — `freeSpinIntroUpdate` awaits a promise resolved only by `PressToContinue` (Space key or full-screen tap) | [MEASURED] |

The reference implementation **has no auto-advance timer.** Commercial titles almost universally do.
Recommended: hold the idle loop for **1 full loop (2800 ms) then auto-advance**, with tap-to-skip active
from the moment the intro animation completes at 667 ms. [ESTIMATE]

| Recommended | Value | Tag |
|---|---|---|
| Entrance | 667 ms (= SDK) | [MEASURED] |
| Minimum hold before skip is accepted | 400 ms | [ESTIMATE] |
| Auto-advance | 2800 ms after entrance completes (total 3467 ms) | [ESTIMATE] |
| Exit | 300–400 ms fade (`FadeContainer` default 400 ms, linear) | [MEASURED] default / [ESTIMATE] choice |
| Transition wipe into the feature | 1666.7 ms (`transition.json`) — run it *before* the card, as the SDK does | [MEASURED] |

### 7.3 Feature-exit (`freeSpinEnd`) presentation lengths

Driven by `winLevelMap.ts` `presentDuration`, which doubles as the count-up tween duration; `Win.svelte`
adds a fixed **300 ms** hold after the count-up resolves. [MEASURED] [1]

| Level | Alias | Type | Banner text | Win band (× bet) | `presentDuration` | +hold | Total | Intro/idle/exit Spine |
|---|---|---|---|---|---|---|---|---|
| 1 | zero | small | — | 0 – 0.1 | 0 ms | 300 | 300 ms | — |
| 2 | standard | small | — | 0.1 – 1.0 | 600 ms | 300 | 900 ms | — |
| 3 | small | small | — | 1.0 – 2.0 | 1000 ms | 300 | 1300 ms | — |
| 4 | nice | medium | — | 2.0 – 5.0 | 1500 ms | 300 | 1800 ms | — |
| 5 | substantial | medium | — | 5.0 – 15.0 | 2000 ms | 300 | 2300 ms | — |
| 6 | big | big | BIG WIN | 15 – 30 | 6000 ms | 300 | 6300 ms | 1333 / 12000 / 467 ms |
| 7 | superwin | big | SUPER WIN | 30 – 50 | 18000 ms | 300 | 18300 ms | 1367 / 12000 / 467 ms |
| 8 | mega | big | MEGA WIN | 50 – 100 | 20000 ms | 300 | 20300 ms | 1367 / 12000 / 467 ms |
| 9 | epic | big | EPIC WIN! | 100 – wincap | 26000 ms | 300 | 26300 ms | 1667 / 12000 / 467 ms |
| 10 | max | big | MAX WIN | ≥ wincap | 32000 ms | 300 | 32300 ms | 1667 / 12000 / 467 ms |

Win-band thresholds are the math SDK's `get_win_level(winlevel_key="standard")` table. [MEASURED] [2][3]
End-of-feature uses a different table (`endFeature`): 0–1, 1–5, 5–10, 10–20, 20–50, 50–100, 100–500,
500–2000, 2000–wincap, ≥wincap. [MEASURED] [2]

Coin particle emitters scale with level: [MEASURED] [1]

| Level | Emit speed (px/s) | Frequency (s) | Spawn rect width (px) |
|---|---|---|---|
| substantial | 300–400 | 0.20 | 300 |
| big | 650–700 | 0.18 | 300 |
| superwin | 750–800 | 0.15 | 400 |
| mega | 850–900 | 0.12 | 400 |
| epic | 950–1050 | 0.11 | 500 |
| max | 1100–1200 | 0.10 | 500 |

Read as emission rate (1 / frequency) and midpoint speed: **5.0 / 5.6 / 6.7 / 8.3 / 9.1 / 10.0 coins per
second** at **350 / 675 / 775 / 875 / 1000 / 1150 px/s**. Rate climbs a near-uniform ~1 coin/s per level;
**speed does not climb linearly** — the substantial→big step is +325 px/s, every later step is +100 to
+150 px/s. The max tier emits **10 coins/s at 1100–1200 px/s across a 500 px band**. [DERIVED]

---

## 8. Wild transform mechanics — expansion, nudge, split, morph

### 8.1 Expanding wild (measured)

`symbolsSpecial/symbols.json`, `price` app. Skeleton 785 × 785 u. [MEASURED] [1]

| Animation | State | Length | Loops | Key motion |
|---|---|---|---|---|
| `wild_static` | pre-expand | 0 ms | — | pose only |
| **`wild_expand`** | expanding | **1000 ms / 30 f** | no | frame_bottom translates **−2288.28 u** (2.91× skeleton height) between 333 ms and 833 ms; `spine` bone squashes 1.00 → 0.96/1.02 @133 ms → 1.04/0.98 @333 ms → 0.94/1.04 @667 ms → 1.04/0.98 @833 ms → 1.00 @1000 ms |
| `wild_loop` | expanded idle | **1000 ms**, loops | yes | ±2 % squash, 2-beat: 0.98/1.02 @267 ms, 1.02/0.98 @733 ms |
| `wild_reveal` | expanded win | **1000 ms** | no | 3-beat: 0.98/1.02 @167 ms, **1.04/0.98 @433 ms**, 0.98/1.02 @700 ms, rest @1000 ms |
| `wild_event` | short win variant | 1000 ms | no | — |
| `wild_comp_hit` | companion wild hit | **500 ms** | no | — |
| `wild_comp_win` | companion wild win | 2000 ms | no | — |

**Expansion body deformation is only ±4–6 %** — the drama comes from the 2.91-skeleton-height curtain
travel (`frame_bottom`), not from stretching the symbol. [DERIVED] The curtain travel occupies
**333 → 833 ms (500 ms)** of the 1000 ms animation, i.e. the first third is wind-up and the last sixth is
settle. [DERIVED]

Wild renders at `SYMBOL_SIZE × 1.2` wide by `SYMBOL_SIZE × 1.3` tall — **120 % / 130 % of cell.** [MEASURED]

### 8.2 Explosive / dynamite wild (cascade engines)

`symbols3/W.json`, skeleton 1800 × 1800 u. [MEASURED] [1]

| Animation | Length | Detail |
|---|---|---|
| `wild_dynamite_land` | **1000 ms** | spark emitters spawn at **t = 300 ms**; `exp_sparks` scale 1.0 → 1.1 and translate y 0 → −14 u between 300 ms and 1000 ms; individual sparks scale 0.14/0.06 → 0.24/0.12 @366.7 ms → 0.10 @833 ms, travelling up to (365.6, −172.0) u = **20 % / 9.6 % of skeleton** |
| `wild_dynamite` (win/detonate) | **2000 ms** | |
| `wild_dynamite_exploded_static` | 0 ms | post-explosion residue sprite (`explodedW.png`, 0.85 cell) |
| Generic `explosion` VFX (all symbols) | **533.3 ms / 16 f** | played on `symbolState = 'explosion'` during a tumble |

Fuse-lag rule: sparks do not appear for the first **300 ms (9 frames)** of the land — the symbol arrives,
*then* ignites. [DERIVED]

### 8.3 Nudge / split / transform — no measured SDK asset; published mechanics only

| Mechanic | Definition | Numbers | Tag | Source |
|---|---|---|---|---|
| **xNudge** (Nolimit City) | a partially-visible wild nudges up or down until fully visible; **each nudge step adds +1× to that wild's multiplier** | Deadwood: wilds are **4 rows tall** on the **central three reels**; **+1× per nudge step**, capped at **4× per wild**. Apocalypse **Super xNudge**: spans **reels 3–4** and caps at **8×**. Multiple xNudge wilds are **ADDITIVE** — 2× and 2× make **4×**, not 4× × 4×. | [OBSERVED] | [23][31][32] |
| **Nudge animation timing** | per-step discrete translate + multiplier tick | **160–200 ms per step, `backOut`**, with the multiplier digit tick landing on the settle frame of each step. At the verified **4-step maximum** the whole sequence is **640–800 ms**, so no compression is needed; only compress (to 90 ms/step) if you author a ladder deeper than **6 steps**, and cap any sequence at **1200 ms**. | [ESTIMATE] | — |
| **Symbol transform / morph** | a symbol converts into a higher-paying symbol or a wild | crossfade the two attachments rather than scaling; **200–260 ms crossfade**, with a 1.0 → 0.88 → 1.12 → 1.0 squash-through over 360 ms so the swap happens at minimum scale | [ESTIMATE] | [derived from §2.3 / §3.5 technique] |
| **Split / xWays** (Nolimit City) | one symbol slot reveals 2–4 stacked instances of the same symbol | **split reveal 300–400 ms**; each revealed instance staggered 60 ms; height re-layout eased `quartInOut` (matching the SDK's collect easing) | [ESTIMATE] | — (see note) |
| **Wild reel conversion** | wild expands to cover the whole reel with a random multiplier | use the measured `wild_expand` shape: 1000 ms total, curtain travel occupying the middle 500 ms | [MEASURED] shape / [ESTIMATE] mapping | [1] |
| **Collect / magnet** (Big Bass style) | a collector symbol pulls money-symbol values toward itself | published behaviour: values "fly across the screen toward him"; use §3.2's stagger ladder | [OBSERVED] | [18] |
| **Per-cell multiplier doubling** (Sugar Rush style) | a grid cell's multiplier doubles on each repeat win at that cell | 2→4→8→…→1024 cap; use the §2.3 upgrade pulse (600 ms grow / swap / 200 ms return), compressed to 300/100 ms once the same cell upgrades ≥ 4 times in one round | [OBSERVED] ladder / [ESTIMATE] timing | [13] |
| **Line-crossing multiplier** (SuperSpinners, Print/Relax) | a multiplier applies when a paying line crosses it; one line can cross several | multiple crossings should collect with the §3.2 stagger, ordered along the line left→right | [OBSERVED] mechanic / [ESTIMATE] timing | [22] |

**Two corrections to this table, both material.**

1. **xNudge multipliers combine ADDITIVELY, not multiplicatively.** A prior revision stated they "multiply
   with each other". Published behaviour is the opposite: two 2× wilds give **4×**, not 16×. Getting this
   wrong inverts the tail of any math model built from this doc. It also stated "0–9 extra nudge steps",
   which appears in no published source — the documented cap is **4× per wild** (so at most 4 steps), and
   **8×** for Apocalypse's Super xNudge. [31][32]
2. **Source [17] (the Nolimit City xWays/xNudge trademark PDF) is cited nowhere in this table any more.**
   The GAPS section already admits that PDF "could not be text-extracted in this environment" — so citing
   it as the authority for these rows was a citation to an unread document. The xNudge row now rests on
   sources that were actually fetched and read [23][31][32]; the xWays/split row rests on **nothing** and
   is marked as such.

## 9. MASTER TABLE — event / scale / duration / easing / fx / sound

Durations are default (non-turbo). Divide by `timeScale = 2` for turbo. `[M]` = measured from the
Stake Engine SDK, `[D]` = derived, `[E]` = estimate.

| Event | Scale factors | Duration (ms) | Easing | Accompanying FX | Accompanying sound | Tag |
|---|---|---|---|---|---|---|
| Symbol drop settle (cascade) | — | 333 (bounce leg) | `backOut` s=1.70158 | motion blur velocity 31 | `sfx_reel_stop_1..5` | [M] |
| Symbol drop settle (tumble slide) | — | 200 | `backOut` | — | — | [M] |
| Reel-to-reel stagger | — | 80 (cascade) / 145 (lines) | — | — | one stop SFX per reel | [M] |
| Symbol-to-symbol stagger in reel | — | 30 (0 turbo) | — | — | — | [M] |
| Anticipation intro | — | 1333.3 | Spine-authored | column glow 0.56 cell wide | `sfx_anticipation` fade 0→1 over 1000 | [M] |
| Anticipation loop | — | 1333.3, loops | — | — | loop continues | [M] |
| Anticipation out | — | 666.7 | — | — | hard stop | [M] |
| **Multiplier symbol land** | 1.00 → 0.90 → **1.16** → 0.90 → 1.00 | **1000** | seg: `(.61,0,.70,1)` / `(.19,0,.54,1.10)` / `(.25,.05,.75,1)` / `(.33,0,.75,.63)` | radial flash ×5.0 (200→433 ms, peak 266.7 ms); **6** sparkles, 66.7 ms stagger; hop ±12–13.6 % of height | `sfx_multiplier_landing` | [M] |
| Multiplier land — hold at peak | — | **0** | — | flash carries the hold | — | [M] |
| Scatter land | 1.00 → 0.90 → **1.10** → 1.00 | **500** | `(.44,0,.10,1)` on the pop | ring 1 → **20** over 166.7 ms; glow 0.92→1.04 over 500 ms | `sfx_scatter_stop_N` (indexed 1–5) | [M] |
| Wild (dynamite) land | body ~1.00 | **1000** | — | sparks ignite at t=300 ms, travel 20 % of skeleton | — | [M] |
| Symbol win pulse (all paying tiers) | 1.00 → 0.96 → 1.10 → 1.20 → 1.24 → **0.80** → 1.04 → 1.00 | **2000** (1966.7 lows) | Spine-authored | high symbols drive 9–19 bones vs lows' 6–7 | `sfx_winlevel_small` | [M] |
| Scatter win | 1.00 → 0.98 → 1.05 → 1.10 → 1.12 → 0.901 → 1.021 → 1.00 | **1966.7** | Spine-authored | rays 0.5 → 1.0 over 300→833 ms | `sfx_scatter_win_v2` | [M] |
| Cluster/line win frame | — | 1200 (`win`) / 2533 (`multiwin`) | — | payframe 2000 ms | — | [M] |
| Symbol explosion (tumble) | — | **533.3** | — | 1.0 cell VFX | `sfx_multiplier_explosion_b` | [M] |
| **Global multiplier increment (digit roll)** | — | **433.3** (out 200 / in 333.3, 200 overlap) | `(.52,.28,.70,.55)` out / `(.30,.07,.62,1)` in | no particle layer | `sfx_multiplier_update` | [M] |
| **Global multiplier applied (pulse)** | panel 1.00→0.90→**1.20**→1.00; number 1.00→**1.40**→1.00 | **433.3** | panel `(.32,-.43,.66,1)` / `(.33,0,.46,1)` / `(.63,0,.81,1.56)`; number `(.33,.17,.66,1)` / `(.33,0,.67,.83)` | number peaks 33.3 ms after panel, +0.20 larger; **8 sparkles**, 33.3–66.7 ms stagger, launched 33.3→400 ms | `sfx_multiplier_win` | [M] |
| **Global multiplier reset** | 5-hop decaying bounce | **1000** | Spine-authored | new value slides in over final 100 ms | `sfx_multiplier_reset` at **+300 ms** | [M] |
| **Multiplier value upgrade (in place)** | 1.0 → **2.0** → 1.0 | **800** (600 + 200) | linear / linear | digits swapped at peak | `sfx_multiplier_up` | [M] |
| Multiplier collect — source pop | 1.00 → 1.01 → 0.90 → **1.16** → 0.90 → 1.00 | **2000** | Spine-authored | shockwave 1.0 → **3.676** over 633 ms; mid/high add 2 extra flourish bones | `tumble_win_4` | [M] |
| **Multiplier collect — travel** | — | **500** | **`quartInOut`** | none (no trail in SDK) | — | [M] |
| Multiplier collect — stagger (SDK) | — | **0** | — | — | — | [M] |
| Multiplier collect — stagger (recommended) | — | 60–120 per item, total ≤ 1200 | — | value-ascending order | one tick per arrival | [E] |
| **Multiplier collect — destination impact** | glyph 0.55 → 1.00 → 0.50 → 0.55 | **1800** | Spine-authored | board scrim `#1b1e28` to **α 0.655** @733 ms; 2 purple flashes; glyph cut-out in 66.7 ms | `sfx_multiplier_explosion_a` | [M] |
| Per-win multiplier combine | 1.0 → **0.1** → 1.0 | 400 (200 + 200) + 1000 pre-delay | linear | label floats −1 cell over 2000 ms | `sfx_multiplier_combine_a` | [M] |
| **Sticky idle pulse (locked state)** | 1.00 → **1.04 X / 0.92 Y** → 1.00 | **1000 period**, 2000 loop | Spine-authored | anti-phase springs at 0.96 X; bg radial 1.0→1.3 over 2000 ms | — | [M] |
| **Sticky reactivation flash** | 1.00/1.00 → **1.10/0.90** → 0.90/1.10 → 1.04/0.96 → 1.00 | **667** | Spine-authored | radial 0.10 → **1.00** in 133.3 ms; shine wipe 66.7→600 ms | — | [M] |
| Sticky open / lock-in | — | **2000** | — | rays 0.32 → **1.72** over 333 ms then to 0.20 by 1000 ms | — | [M] |
| Sticky trigger / pay | ±20–22 % wobble, **3 full oscillations (6 extrema)**, period ≈ 400–470 ms | **2000** | Spine-authored | halo 0.60 → **1.60** @1000 ms → 0.60 @1833 ms | — | [M] |
| Wild expand | body ±4–6 % | **1000** | Spine-authored | curtain travels 2.91× skeleton height during 333–833 ms | — | [M] |
| Wild expanded idle | ±2 % | **1000**, loops | — | 2-beat | — | [M] |
| Wild expanded win | ±4 % | **1000** | — | 3-beat | — | [M] |
| Wild nudge step | — | 160–200/step, cap 1200 total | `backOut` | multiplier digit ticks on settle frame | one click per step, pitch-rising | [E] |
| Symbol transform / morph | 1.0 → 0.88 → 1.12 → 1.0 | 360 (200–260 crossfade inside) | `backOut` on the pop | swap attachments at min scale | — | [E] |
| Symbol split (xWays-like) | — | 300–400, 60 stagger per instance | `quartInOut` | — | — | [E] |
| Feature trigger — scatter win phase | see scatter win | **1966.7** | — | — | `sfx_scatter_win_v2` | [M] |
| Feature trigger — hit-stop | — | **60–90** | — | — | silence gap 220–350 ms | [E] |
| Feature trigger — camera punch | 1.00 → **1.06** → 1.00 | 180 up / 120 hold / 320 down | `backOut(1.70158)` / `cubicOut` | 8–10 px shake, 90 ms, exp decay | trigger stinger | [E] |
| Feature trigger — transition wipe | — | **1666.7** | Spine-authored | — | `sfx_superfreespin` | [M] |
| **FS intro card entrance** | **0.03** → **1.10** → 0.96 → 1.00 | **666.7** | `(.33,0,.67,1)` on the pop | alpha 0→255 over 233.3 ms; radials 0.30→1.00; scrim α 0.50 | `jng_intro_fs` + music swap to `bgm_freespin` | [M] |
| **FS intro card hold** | ±2 % breathe | **2800** loop (SDK: infinite until tap) | Spine-authored | particles 1.0→2.0, re-emit at 1300 ms | — | [M] |
| FS intro card exit | — | 400 (`FadeContainer` default) | linear | — | — | [M] |
| Board frame glow on (feature active) | 0.974→1.111 X / 1.054→1.198 Y | 500 start, **1000 loop**, 500 exit | Spine-authored | colour `#c26dff` @ α255 → α128 | — | [M] |
| UI show/hide | alpha 0↔1 | **400** | linear (`Tween` default) | — | — | [M] |
| Big win intro / idle / exit | — | 1333–1667 / 12000 / 467 | Spine-authored | coin emitters, see §7.3 | `bgm_winlevel_*` + `sfx_bigwin_coinloop` | [M] |
| Win count-up | — | = `presentDuration` (600 → 32000) | linear | interruptible on tap | level BGM | [M] |
| Win count-up trailing hold | — | **300** | — | — | — | [M] |
| Buy-bonus button click | — | 367–500 | Spine-authored | idle 3333–6667 ms loop, hover 1667 ms | `sfx_btn_general` | [M] |

---

## 10. Turbo, accessibility and pacing constraints

| Constraint | Value | Tag | Source |
|---|---|---|---|
| SDK turbo scaling | `timeScale = 2` — Spine plays at 2× and tween durations are divided by 2 | [MEASURED] | [1] |
| Turbo also swaps parameter sets | `SPIN_OPTIONS_FAST`: fall speed 3.5 → 7 px/ms, intervals → 0, bounce size 0.5 → 0.25 (cascade) / 0.30 → 0.05 (lines) | [MEASURED] | [1] |
| UK legal floor | **RTS 14D** ≥ 2.5 s per slot game cycle; **RTS 14E** turbo/quick-spin/slam-stop and **RTS 8C** autoplay prohibited since **31 Oct 2021** | [MEASURED] | [12][29] |
| Consequence | a UK-facing build must not ship `timeScale = 2` as a player-facing toggle; keep it as a dev/QA flag or a jurisdiction-gated feature | [DERIVED] | [12] |
| Flash limit | ≤ 3 flashes in any 1 s window; **or** concurrent flashing area ≤ 25 % of any 10° visual field. The 10° field is ≈ 341 × 256 px = 87 296 px² on a 1024 × 768 viewport, so the area cap is **≈ 21 800 px²** | [MEASURED] | [11] |
| Sticky idle pulse frequency | 1.0 Hz (SDK) — safe | [MEASURED]/[DERIVED] | [1][11] |
| Board glow loop frequency | 1.0 Hz (SDK) — safe | [MEASURED] | [1] |
| Combined trigger sequence | ring flash (166.7 ms) + recommended white flash (60 ms) = **2 flashes** inside 1 s — safe if you do not add a third. (WCAG counts one *flash* as a **pair** of opposing luminance changes, so 2 flashes = 4 transitions; the limit is on flashes, not transitions. A prior revision said "2 luminance transitions", which understates the count by 2×.) | [DERIVED] | [11] |
| Perceptual budget | ≤ **0.1 s** for "I caused that"; **0.1–1.0 s** reads as "the machine is working"; > **10 s** needs a progress affordance. (Corrected: a prior revision gave the middle band as 0.2–1.0 s. Source [10] states the three limits as **0.1 / 1.0 / 10 s**; the 0.2 lower bound is not in it.) | [MEASURED] | [10] |
| Feedback density | ≤ 3–5 discrete feedback events per second | [OBSERVED] (blog guidance, not a spec) | [8] |
| Audio/visual sync — audio **early** | ≤ 15 ms (ATSC IS-191); ≤ 5 ms per stage (EBU R37); detectable at 45 ms (ITU-R BT.1359-1) | [MEASURED] | [26] |
| Audio/visual sync — audio **late** | ≤ 45 ms (ATSC IS-191); ≤ 15 ms per stage (EBU R37); detectable at 125 ms (ITU-R BT.1359-1) | [MEASURED] | [26] |
| **UK: losses disguised as wins (RTS 14F)** | The system "must not celebrate a return which is less than or equal to the total stake gambled". §7.3 win levels 1–3 span 0 – 2.0× bet, so a UK build must gate celebratory audio/visual on `win > stake`, not on `win > 0`. Levels 1 and 2 (0 – 1.0× bet) are **entirely** at or below stake and must never celebrate; level 3 (1.0 – 2.0×) must gate per-outcome. | [MEASURED] | [29] |
| UK: features that speed up play (RTS 14E) | Prohibited outright — covers turbo, quick spin and slam-stop, not merely autoplay | [MEASURED] | [29] |
| **UK: 17 Jan 2025 tranche** | RTS 8 / 14C / 14E / 14F extended from slots to **all** online casino games; new **RTS 14G** sets a **5 s** minimum game cycle for non-slot casino games (**slots remain at 2.5 s**); new **RTS 2E / 13C** require the game to display **net position** and **elapsed session time**. A prior revision of this doc knew only the 2021 tranche. | [MEASURED] | [30] |
| Consequence for this doc's numbers | Nothing in §§1–9 changes for a **slot**: the 2025 tranche widens scope and adds two HUD readouts. Budget screen space for the net-position and session-timer readouts alongside the §2 multiplier panel. | [DERIVED] | [30] |

---

## 11. Diagnosis checklist — why a multiplier land reads as "no pop"

Ranked by expected impact, each tied to a number above.

| # | Likely cause | Evidence | Fix (with number) |
|---|---|---|---|
| 1 | **Flash synced to the scale peak instead of leading it** | SDK peaks the radial flash at 266.7 ms and the scale at 366.7 ms — a 100 ms lead | Move the flash 3 frames (100 ms) ahead of the scale peak |
| 2 | **No anticipation squash** | SDK squashes to 0.90 for 100 ms *before* any growth | Insert a 0.90 dip over 100 ms, then punch to 1.16 over 266.7 ms |
| 3 | **Collect has zero stagger** | `Promise.all` over all badges, 500 ms `quartInOut`, no ordering | Stagger 60–120 ms per badge, value-ascending, cap total at 1200 ms |
| 4 | **No hold, and nothing filling the hold** | SDK hold at peak is genuinely 0 ms — but a 233 ms flash and 8 staggered sparkles cover it | If you have neither flash nor particles, add 80–120 ms of hold at peak instead |
| 5 | **Value change is a text swap, not a motion** | SDK grows to 2.0× over 600 ms, swaps digits at peak, returns over 200 ms | Adopt the 600/0/200 pattern verbatim |
| 6 | **Animation states crossfade** | SDK explicitly sets mix to 0 (`setEmptyAnimation(track, 0)`) | Hard-cut between symbol states; never crossfade land→win |
| 7 | **No audio gap before the feature** | SDK has three back-to-back stingers with no silence | Cut all loops for 220–350 ms on the 3rd scatter's contact frame |
| 8 | **No tier differentiation** | SDK tiers differ by animated-bone count (2 vs 4) and sprite size (0.88 vs 1.00 cell), not by envelope | Add bones/particles per tier and scale sprites 0.88 → 1.00 → 1.00, keep the envelope constant |
| 9 | **SFX fires early to "feel responsive"** | Audio leading video is ≈ 3× more detectable than lagging: ATSC allows 15 ms early vs 45 ms late (§6.3) | Fire the land SFX **on** the contact frame or up to 45 ms after it — never before |
| 10 | **Celebrating a sub-stake return** | §7.3 levels 1–3 include returns ≤ 1.0× stake; UK prohibits win imagery/sound there | Gate all celebration on `win > stake`; hard-mute level 2 (0.1 – 1.0× bet) |

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "_meta": {
    "authoringFps": 30,
    "frameQuantumMs": 33.333,
    "runtimeTargetFps": 60,
    "frameMs60fps": 16.667,
    "measuredFrom": "StakeEngine/web-sdk reference apps (cluster, lines, price, scatter, ways) + StakeEngine/math-sdk",
    "tweenDefaultDurationMs": 400,
    "tweenDefaultEasing": "linear",
    "tweenDefaultDelayMs": 0,
    "svelteTweenAvailableSinceVersion": "5.8.0",
    "spineAnimationMixSecondsInSdk": 0,
    "spineRuntimeDefaultMixSeconds": 0,
    "spineExampleMixSeconds": 0.2,
    "spineExampleMixSecondsIsLibraryDefault": false,
    "spineEditorVersionOfAssets": "4.1.20-4.1.24",
    "spineLatestEditorVersion": "4.3",
    "spineLatestEditorReleaseDate": "2026-03-26",
    "spine42ReleaseDate": "2024-04-16",
    "spine42HeadlineFeature": "physicsConstraints",
    "spine43HeadlineRuntimeChange": "poseSystemRefactor (bone.getPose / bone.getAppliedPose)",
    "spine43CurveChange": "Bezier handles adjusted when key values change so curves keep their shape",
    "spineSeparateXYTimelinesIntroducedInVersion": "4.0",
    "spineAssetsVersionsBehind": 2,
    "spineCurveShapesMayShiftOnReexport": true,
    "_spineCorrections": "A prior revision of this block claimed spineLatestEditorReleaseDate 2026-05-14, attributed separate X/Y bone transform timelines to 4.2 (they are 4.0), and described the 4.3 curve change as 'flat at start/end instead of pointing at the adjacent key'. All three were wrong; corrected against [24][27][28].",
    "turboTimeScale": 2,
    "ukgcMinSpinCycleMs": 2500,
    "ukgcMinSpinCycleRts": "14D",
    "ukgcMeasuresInForceDate": "2021-10-31",
    "ukgcAutoplayBanned": true,
    "ukgcAutoplayRts": "8C",
    "ukgcSpeedUpFeaturesBanned": true,
    "ukgcSpeedUpFeaturesRts": "14E",
    "ukgcSimultaneousGamesBanned": true,
    "ukgcSimultaneousGamesRts": "14C",
    "ukgcReverseWithdrawalBanned": true,
    "ukgcCelebrationOfSubStakeReturnBanned": true,
    "ukgcCelebrationRts": "14F",
    "ukgcTranche2InForceDate": "2025-01-17",
    "ukgcTranche2ExtendsToAllCasinoGames": ["8", "14C", "14E", "14F"],
    "ukgcNonSlotMinCycleMs": 5000,
    "ukgcNonSlotMinCycleRts": "14G",
    "ukgcNonSlotMinCycleAppliesToSlots": false,
    "ukgcNetPositionDisplayRequired": true,
    "ukgcNetPositionDisplayRts": ["2E", "13C"],
    "ukgcElapsedSessionTimeDisplayRequired": true
  },

  "easings": {
    "backOutOvershoot": 1.70158,
    "backOutPeakRatio": 1.10000,
    "backOutPeakAtT": 0.5801,
    "backOutFormula": "u=t-1; u*u*((s+1)*u+s)+1",
    "backInFormula": "t*t*((s+1)*t - s), s=1.70158",
    "scatterLandPopBezier": [0.44, 0.0, 0.10, 1.0],
    "quartInOut": "t<0.5 ? 8*t^4 : -8*(t-1)^4 + 1",
    "cubicOut": "(t-1)^3 + 1",
    "sineOut": "sin(t*PI/2)",
    "multiplierLandSquashBezier": [0.61, 0.0, 0.70, 1.0],
    "multiplierLandPunchBezier": [0.19, 0.0, 0.54, 1.10],
    "multiplierLandFallBezier": [0.25, 0.05, 0.75, 1.0],
    "multiplierLandSettleBezier": [0.33, 0.0, 0.75, 0.63],
    "multiplierPanelDipBezier": [0.32, -0.43, 0.66, 1.0],
    "multiplierPanelPunchBezier": [0.33, 0.0, 0.46, 1.0],
    "multiplierPanelSettleBezier": [0.63, 0.0, 0.81, 1.56],
    "multiplierNumberPunchBezier": [0.33, 0.17, 0.66, 1.0],
    "multiplierNumberSettleBezier": [0.33, 0.0, 0.67, 0.83],
    "digitRollOutBezier": [0.52, 0.28, 0.70, 0.55],
    "digitRollInBezier": [0.30, 0.07, 0.62, 1.0],
    "fsIntroPopBezier": [0.33, 0.0, 0.67, 1.0]
  },

  "multiplierLand": {
    "skeletonUnits": [400, 400],
    "tiersShareIdenticalEnvelope": true,
    "tierDifferenceIsVfxLayerCountOnly": true,
    "totalMs": 1000,
    "squashScale": 0.90,
    "squashAtMs": 100,
    "punchScale": 1.16,
    "punchPeakAtMs": 366.7,
    "punchRiseMs": 266.7,
    "holdAtPeakMs": 0,
    "secondSquashScale": 0.90,
    "secondSquashAtMs": 633.3,
    "settleToRestMs": 366.7,
    "hopDownUnits": -48.00,
    "hopUpUnits": 54.44,
    "hopCounterDipUnits": -18.00,
    "hopDownFractionOfHeight": -0.120,
    "hopUpFractionOfHeight": 0.136,
    "hopCounterDipFractionOfHeight": -0.045,
    "hopTotalTravelUnits": 102.44,
    "hopTotalTravelFractionOfHeight": 0.256,
    "flashBone": "exp_radial",
    "flashRestScale": 0.24,
    "flashPeakScale": 1.20,
    "flashStartMs": 200,
    "flashPeakMs": 266.7,
    "flashEndMs": 433.3,
    "flashRiseMs": 66.7,
    "flashDecayMs": 166.7,
    "flashLifetimeMs": 233.3,
    "flashPeakScaleMultiple": 5.0,
    "flashLeadsScalePeakByMs": 100,
    "sparkleCount": 6,
    "_sparkleCountCorrection": "Was 8 in a prior revision while the name list held only 6 entries. SPARKLES9-14 is 6. The 8-emitter burst belongs to multiplierValueChange.appliedSparkleCount (the global multiplier panel), a different skeleton.",
    "sparkleEmitterNames": ["SPARKLES9","SPARKLES10","SPARKLES11","SPARKLES12","SPARKLES13","SPARKLES14"],
    "sparkleStaggerMs": 66.7,
    "sparkleLaunchTimesMs": [300, 366.7, 400],
    "sparkleSpawnScale": 0.80,
    "sparkleEndScale": 0.10,
    "sparkleLifetimeMs": 300,
    "sparkleTravelUnits": [86.3, 76.3],
    "sparkleTravelFractionOfSkeleton": [0.21, 0.19],
    "recommendedHoldAtPeakIfNoFlashOrParticlesMs": [80, 120],
    "sfx": "sfx_multiplier_landing"
  },

  "multiplierLandShakeRecommended": {
    "_provenance": "OBSERVED, not MEASURED. Every value here comes from source [8], an action-game feel blog stating its own playtest conclusions. Not slot-specific, no reference resolution stated (assume ~1080p), no citable study behind it. The SDK ships zero camera shake.",
    "sdkShipsCameraShake": false,
    "lowTierAmplitudePx": 2,
    "lowTierMaxAmplitudePx": 3,
    "highTierAmplitudePx": 8,
    "highTierMaxAmplitudePx": 10,
    "tierThresholdsAreThisDocsMappingNotSource8": true,
    "lowTierAppliesUpToX": 4,
    "highTierAppliesFromX": 25,
    "shakeDurationMsRange": [50, 100],
    "_shakeDurationNote": "A prior revision also carried a scalar shakeDurationMs: 90 here. Source [8] gives only the 50-100 ms range for a multiplier land; the 90 ms figure belongs to featureTrigger.recommendedShakeMs (a different, bigger moment). Scalar removed to stop the two disagreeing.",
    "shakeDecay": "exponential",
    "hitStopMsMin": 50,
    "hitStopMsMax": 100,
    "hitStopFramesAt60fps": [3.0, 6.0],
    "flashElementMsMin": 50,
    "flashElementMsMax": 100,
    "flashTooShortMs": 30,
    "flashReadsAsBlurMs": 150,
    "coordinationOffsetsMs": { "soundAndHaptic": 0, "flash": 20, "particles": 50, "floatingText": 100 },
    "hapticNormalMs": [80, 120],
    "hapticHeavyMs": [150, 200],
    "hapticNormalAmplitude": 0.30,
    "hapticHeavyAmplitude": 0.70,
    "hapticFrequencyHz": 40,
    "feedbackEventsPerSecondCeilingRange": [3, 5],
    "_feedbackKeyCorrection": "A prior revision keyed the lower bound as minFeedbackEventsPerSecond, which inverts its meaning. Source [8] states 3-5 events/s as a CEILING range, not a floor. Do not read 3 as a minimum."
  },

  "multiplierValueChange": {
    "panelSkeletonUnits": [725, 450],
    "digitRollTotalMs": 433.3,
    "digitRollOutMs": 200,
    "digitRollInMs": 333.3,
    "digitRollOverlapMs": 200,
    "digitRollOutTravelUnits": 252.69,
    "digitRollInTravelUnits": -285.54,
    "digitRollOutTravelFractionOfPanelHeight": 0.562,
    "digitRollInTravelFractionOfPanelHeight": 0.635,
    "digitRollInToOutDurationRatio": 1.67,
    "digitRollInArrivesAfterOutLeavesMs": 133.3,
    "digitRollBothStartOnSameFrame": true,
    "appliedPulseTotalMs": 433.3,
    "panelDipScale": 0.90,
    "panelDipAtMs": 66.7,
    "panelDipPreLiftPct": 4.3,
    "panelPunchScale": 1.20,
    "panelPunchAtMs": 266.7,
    "panelPunchRiseMs": 200,
    "panelSettleMs": 166.7,
    "panelSettleUndershoots": true,
    "numberPunchScale": 1.40,
    "numberPunchAtMs": 300,
    "numberPunchStartMs": 133.3,
    "numberLagsPanelByMs": 33.3,
    "numberScaleDeltaOverPanel": 0.20,
    "appliedSparkleCount": 8,
    "appliedSparkleSpawnScale": 0.80,
    "appliedSparkleEndScale": 0.10,
    "appliedSparkleStaggerMsRange": [33.3, 66.7],
    "appliedSparkleFirstLaunchMs": 33.3,
    "appliedSparkleLastLaunchMs": 400,
    "upgradeGrowScale": 2.0,
    "upgradeGrowMs": 600,
    "upgradeGrowEasing": "linear",
    "upgradeValueSwapAtMs": 600,
    "upgradeValueSwapDurationMs": 0,
    "upgradeReturnMs": 200,
    "upgradeReturnEasing": "linear",
    "upgradeTotalMs": 800,
    "upgradeGrowToReturnRatio": 3,
    "upgradeMaskingClaimIsEstimate": true,
    "resetTotalMs": 1000,
    "resetSfxDelayMs": 300,
    "resetBounceCount": 5,
    "resetBouncePeriodMs": 183,
    "resetBouncePeriodMsRange": [166.7, 200],
    "resetBounceTravelUnits": [54.6, -194.0, 162.4, -203.1, 162.4, -225.1],
    "resetHopPeakTimesMs": [0, 183, 366, 549, 732],
    "resetSfxFallsBetweenHops": [2, 3],
    "resetNewValueSlideStartMs": 900,
    "resetNewValueSlideMs": 100,
    "resetNewValueSlideTravelUnits": -84.98,
    "sfxIncrement": "sfx_multiplier_update",
    "sfxApplied": "sfx_multiplier_win",
    "sfxReset": "sfx_multiplier_reset",
    "sfxUpgrade": "sfx_multiplier_up"
  },

  "multiplierTierColourRamp": {
    "sdkTierBands": { "low": [2, 4], "mid": [5, 7], "high": [10] },
    "sdkTierSpriteCellRatio": { "low": 0.88, "mid": 1.00, "high": 1.00 },
    "sdkMidHighSpriteUpliftPct": 13.6,
    "sdkTierSprites": { "low": ["m1_2x.png","m1_4x.png"], "mid": ["m2_5x.png","m2_7x.png"], "high": ["m3_10x.png"] },
    "recommendedThresholdsX": [2, 5, 25, 100],
    "recommendedBandNames": ["bronze", "silver", "gold", "hot"],
    "recommendedBandRangesX": [[2,4],[5,20],[25,99],[100,null]],
    "recommendedGlowOuterStrength": [0, 4, 6, 8],
    "recommendedFlashPeakScale": [1.2, 1.5, 1.5, 1.8],
    "recommendedShakePx": [0, 0, 2, 9],
    "recommendedShakePxRangeTopBand": [8, 10],
    "recommendedHitStopMs": [0, 0, 0, 60],
    "allRecommendedBandValuesAreEstimates": true,
    "referenceLaddersObserved": {
      "leBanditBronzeX": [0.2, 0.5, 1, 2, 3, 4],
      "leBanditSilverX": [5, 10, 15, 20],
      "leBanditGoldX": [25, 50, 100, 250, 500],
      "gatesOfOlympus1000X": [2,3,4,5,6,8,10,12,15,20,25,50,100,250,500,1000],
      "sugarRush1000CellDoublingX": [2,4,8,16,32,64,128,256,512,1024],
      "wantedDeadOrAWildVsSymbolXRange": [2, 100],
      "wantedDeadOrAWildCombination": "additive across symbols",
      "stakeEngineLinesWildMultWeights": {"2":100,"3":50,"4":50,"5":50,"10":30,"20":20,"50":5},
      "stakeEngineExpWildsFreegameMultWeights": {"2":300,"3":100,"4":30,"5":20,"10":5,"20":5,"50":1}
    }
  },

  "multiplierCollect": {
    "sourcePopTotalMs": 2000,
    "sourcePopIdleLeadMs": 400,
    "sourcePopIdleBreathScale": 1.010,
    "sourcePopSquashScale": 0.90,
    "sourcePopSquashAtMs": 533.3,
    "sourcePopPeakScale": 1.16,
    "sourcePopPeakAtMs": 733.3,
    "sourcePopFallScale": 0.90,
    "sourcePopFallAtMs": 1200,
    "sourcePopSettleAtMs": 1500,
    "shockwaveStartMs": 500,
    "shockwaveEndMs": 1133.3,
    "shockwaveDurationMs": 633.3,
    "shockwaveEndScale": 3.676,
    "animatedBoneCountLowTier": 2,
    "animatedBoneCountMidHighTier": 4,
    "lowTierBones": ["global", "shockwave"],
    "midHighTierExtraBones": ["pick_l", "pick_r"],
    "midHighArmTimelineMs": [0, 1067],
    "midHighArmScaleSequence": [1.010, 0.920, 1.120, 0.980],
    "tierDifferenceIsAdditiveVfxBonesNotScale": true,
    "travelDurationMs": 500,
    "travelEasing": "quartInOut",
    "travelPath": "linear",
    "travelTargetXFractionOfBoard": 0.5,
    "travelTargetYFractionOfBoard": 0.5,
    "sdkStaggerMs": 0,
    "recommendedStaggerMs": { "n2": 120, "n3to4": 100, "n5to8": 80, "n9plus": 60 },
    "recommendedTravelMs": { "n2": 500, "n3to4": 450, "n5to8": 400, "n9plus": 380 },
    "recommendedTotalCollectSpanCapMs": 1200,
    "recommendedOrder": "valueAscending",
    "destinationImpactMs": 1800,
    "destinationGlyphKeyframes": [
      { "tMs": 0, "scale": 0.55 },
      { "tMs": 233, "scale": 1.00 },
      { "tMs": 333, "scale": 1.00 },
      { "tMs": 533, "scale": 0.50 },
      { "tMs": 667, "scale": 0.55 },
      { "tMs": 867, "scale": 0.55 }
    ],
    "destinationScrimColor": "#1b1e28",
    "destinationScrimPeakAlpha": 0.655,
    "destinationScrimPeakAtMs": 733,
    "destinationScrimMidAlpha": 0.459,
    "destinationScrimMidAtMs": 1500,
    "destinationScrimEndMs": 1800,
    "destinationScrimReleaseMs": 300,
    "destinationScrimLegibilityWindowMs": 767,
    "destinationFlashColor": "#a16ef7",
    "destinationFlash1PeakAtMs": 200,
    "destinationFlash1PeakAlpha": 0.137,
    "destinationFlash1EndMs": 300,
    "destinationFlash2PeakAtMs": 1467,
    "destinationFlash2PeakAlpha": 0.169,
    "destinationFlash2EndMs": 1800,
    "destinationGhostGlyphStartMs": 133,
    "destinationGhostGlyphInMs": 433,
    "destinationGhostGlyphOutMs": 633,
    "destinationGhostGlyphFadeInMs": 300,
    "destinationGhostGlyphFadeOutMs": 200,
    "destinationGhostGlyphOnScreenMs": 500,
    "destinationGlyphFadeStartMs": 1700,
    "destinationGlyphCutOutMs": 66.7,
    "destinationRenderWidthBoardMultiple": 4,
    "totalCeremonyMs": 4300,
    "totalCeremonyExcludesCountUp": true,
    "totalCeremonyComponentsMs": { "sourcePop": 2000, "travel": 500, "destinationImpact": 1800 },
    "totalCeremonyWorstCaseWithCountUpMs": 36600,
    "sfxSourcePop": "tumble_win_4",
    "sfxTotalShow": "sfx_multiplier_win",
    "sfxTotalExplode": "sfx_multiplier_explosion_a",
    "sfxCascadeExplode": "sfx_multiplier_explosion_b",
    "combineLabelPreDelayMs": 1000,
    "combineCollapseMs": 200,
    "combineCollapseScale": 0.1,
    "combineExpandMs": 200,
    "combineRoundTripMs": 400,
    "combineEasing": "linear",
    "combineValueSwapAtScaleMinimum": true,
    "combineFloatMs": 2000,
    "combineFloatCells": -1,
    "combineFadeOutMs": 400,
    "combineAllDurationsDividedByTimeScale": true,
    "sfxCombine": "sfx_multiplier_combine_a"
  },

  "stickyMultiplier": {
    "stateAnimations": {
      "scatter_open": 2000,
      "scatter_loop": 2000,
      "scatter_hit": 667,
      "scatter_trigger": 2000,
      "scatter_close": 2000
    },
    "closeMs": 2000,
    "idleLoopMs": 2000,
    "idleLoops": true,
    "idlePulsePeriodMs": 1000,
    "idlePulseHz": 1.0,
    "idlePulseBeatsPerLoop": 2,
    "idlePulseScaleX": 1.04,
    "idlePulseScaleY": 0.92,
    "idlePulseAmplitudeXPct": 4,
    "idlePulseAmplitudeYPct": -8,
    "idlePulseIsNonUniform": true,
    "skeletonUnits": [785, 785],
    "idlePulseTranslateYUnits": -4.0,
    "idlePulseTranslateYFractionOfSkeleton": -0.0051,
    "_idlePulseTranslateCorrection": "A prior revision keyed this as idlePulseTranslateYFractionOfCell: -0.04, which is arithmetically impossible: this skeleton is 785 units tall (same symbolsSpecial/symbols.json as wildTransforms.expandSkeletonUnits), so -4.0 u is -0.51% of skeleton height, not -4%. The old value overstated the idle displacement by ~8x.",
    "idleSpringCounterScaleX": 0.96,
    "idleSpringBones": ["scatter_bg_spring", "scatter_bg_spring2", "scatter_bg_spring3"],
    "idleBgRadialScaleStart": 1.0,
    "idleBgRadialScaleEnd": 1.30,
    "idleBgRadialPeriodMs": 2000,
    "lockInMs": 2000,
    "lockInRayPeakScale": 1.72,
    "lockInRayPeakAtMs": 333,
    "reactivationTotalMs": 667,
    "reactivationFlashRiseMs": 133.3,
    "reactivationFlashPeakScale": 1.0,
    "reactivationFlashRestScale": 0.10,
    "reactivationFlashDecayMs": 533.7,
    "reactivationSquashX": 1.10,
    "reactivationSquashY": 0.90,
    "reactivationSquashAtMs": 133.3,
    "reactivationTranslateYUnits": -136.0,
    "reactivationTranslateYFractionOfSkeleton": -0.173,
    "reactivationToIdleDisplacementRatio": 26.7,
    "reactivationStretchX": 0.90,
    "reactivationStretchY": 1.10,
    "reactivationStretchAtMs": 266.7,
    "reactivationHalfPeriodMs": 133.3,
    "reactivationThirdBeatScaleX": 1.04,
    "reactivationThirdBeatScaleY": 0.96,
    "reactivationThirdBeatAtMs": 466.7,
    "reactivationSecondaryLagMs": 66.7,
    "reactivationSecondaryPeakAtMs": 200,
    "reactivationShineSweepStartMs": 66.7,
    "reactivationShineSweepEndMs": 600,
    "reactivationShineSweepDurationMs": 533.3,
    "reactivationShineSweepTravelUnits": 540,
    "reactivationShineSweepScaleX": [1.00, 1.60],
    "triggerTotalMs": 2000,
    "triggerPeakDeformation": 0.20,
    "triggerPeakDeformationRange": [0.20, 0.22],
    "triggerWobblePeriodMs": 435,
    "triggerWobblePeriodMsRange": [400, 470],
    "triggerWobbleExtremaCount": 6,
    "triggerWobbleFullOscillations": 3,
    "triggerHaloStartScale": 0.60,
    "triggerHaloPeakScale": 1.60,
    "triggerHaloPeakAtMs": 1000,
    "triggerHaloRiseMs": 500,
    "triggerHaloFallMs": 833,
    "triggerHaloEndAtMs": 1833,
    "lockInRayEndScale": 0.20,
    "lockInRayEndAtMs": 1000,
    "lockInRayStartScale": 0.32,
    "maxSafePulseHz": 2.0
  },

  "symbolLanding": {
    "cascade": {
      "reelFallInDelayMs": 80,
      "reelFallOutDelayMs": 145,
      "symbolFallInSpeedPxPerMs": 3.5,
      "symbolFallInIntervalMs": 30,
      "symbolFallInBounceSpeedPxPerMs": 0.15,
      "symbolFallInBounceSizeMulti": 0.5,
      "symbolFallOutSpeedPxPerMs": 3.5,
      "symbolFallOutIntervalMs": 20,
      "reelPaddingMultiplierNormal": 1.25,
      "reelPaddingMultiplierAnticipated": 18,
      "tumbleSlideDownBounceMs": 200,
      "tumbleSlideDownEasing": "backOut"
    },
    "cascadeTurbo": {
      "symbolFallInSpeedPxPerMs": 7,
      "symbolFallInIntervalMs": 0,
      "symbolFallInBounceSpeedPxPerMs": 0.3,
      "symbolFallInBounceSizeMulti": 0.25,
      "symbolFallOutSpeedPxPerMs": 7,
      "symbolFallOutIntervalMs": 0
    },
    "spinningReel": {
      "reelPreSpinSpeedPxPerMs": 2,
      "reelSpinSpeedPxPerMs": 3,
      "reelSpinSpeedBeforeBouncePxPerMs": 4,
      "reelBounceBackSpeedPxPerMs": 0.15,
      "reelBounceSizeMulti": 0.30,
      "reelSpinDelayMs": 145,
      "reelPaddingMultiplierNormal": 1.2,
      "reelPaddingMultiplierAnticipated": 10,
      "spinUpEasing": "backIn",
      "spinLoopEasing": "linear",
      "bounceBackEasing": "sineOut"
    },
    "spinningReelTurbo": {
      "reelPreSpinSpeedPxPerMs": 5,
      "reelSpinSpeedPxPerMs": 5,
      "reelBounceSizeMulti": 0.05
    },
    "motionBlurVelocity": 31,
    "referenceCellHeightPx": 100,
    "derivedAt100pxCell": {
      "bounceDistancePx": 50,
      "bounceDurationMs": 333,
      "bounceOvershootPx": 5.00,
      "turboBounceDistancePx": 25,
      "turboBounceDurationMs": 83,
      "turboBounceOvershootPx": 2.50
    },
    "landAssetByClass": {
      "low": { "assetType": "staticSprite", "landAnimationMs": 0, "winBones": [6, 7], "winSlots": 10 },
      "high": { "assetType": "staticSprite", "landAnimationMs": 0, "winBones": [9, 19], "winSlots": [8, 31] },
      "multiplier": { "assetType": "spine", "landAnimationMs": 1000, "winBones": [2, 4], "sparkleEmitters": 8 },
      "wild": { "assetType": "spine", "landAnimationMs": 1000, "sparkIgniteAtMs": 300 },
      "scatter": { "assetType": "spine", "landAnimationMs": 500, "winBones": 6 }
    },
    "sdkHasNoTransformDifferenceBetweenLowAndHigh": true,
    "recommendedTierDelta": {
      "lowSquash": 0.94, "lowPunch": 1.06, "lowTotalMs": 260,
      "premiumSquash": 0.90, "premiumPunch": 1.12, "premiumTotalMs": 380,
      "specialSquash": 0.90, "specialPunch": 1.16, "specialTotalMs": 1000
    }
  },

  "symbolWinPulse": {
    "sdkEnvelopeSharedAcrossAllTiers": true,
    "keyframes": [
      { "tMs": 0, "scale": 1.000 },
      { "tMs": 66.7, "scale": 0.960 },
      { "tMs": 166.7, "scale": 1.100 },
      { "tMs": 466.7, "scale": 1.200 },
      { "tMs": 1466.7, "scale": 1.240 },
      { "tMs": 1666.7, "scale": 0.800 },
      { "tMs": 1866.7, "scale": 1.040 },
      { "tMs": 2000, "scale": 1.000 }
    ],
    "highSymbolTotalMs": 2000,
    "lowSymbolTotalMs": 1966.7,
    "peakToTroughRangePaying": [0.80, 1.24],
    "peakToTroughDeltaPaying": 0.44,
    "scatterWinTotalMs": 1966.7,
    "scatterWinSequence": [1.00, 0.98, 1.05, 1.10, 1.12, 0.901, 1.021, 1.00],
    "scatterWinPeakScale": 1.12,
    "scatterWinCollapseScale": 0.901,
    "peakToTroughRangeScatter": [0.901, 1.12],
    "peakToTroughDeltaScatter": 0.22,
    "scatterWinRayScale": [0.5, 1.0],
    "scatterWinRayWindowMs": [300, 833],
    "animatedBoneCountLow": 6,
    "animatedBoneCountLowRange": [6, 7],
    "animatedBoneCountHigh": 19,
    "animatedBoneCountHighRange": [9, 19],
    "animatedSlotCountLow": 10,
    "animatedSlotCountHigh": 31,
    "animatedSlotCountHighRange": [8, 31],
    "boneCountRatioHighOverLowRange": [1.3, 3.2],
    "boneCountRatioGeometricMean": 2.018,
    "_boneCountRatioNote": "Keyed as 'median' in a prior revision. Only the two endpoints were counted, so no median exists. 2.018 = sqrt(1.286 * 3.167), the geometric mean of the endpoint ratios.",
    "slotCountDoesNotDifferentiateTiers": true,
    "recommendedTierScaledAllEstimates": true,
    "recommendedTierScaled": {
      "lowDip": 0.97, "lowPeak": 1.12, "lowHoldMs": 400, "lowCollapse": 0.90, "lowTotalMs": 1200,
      "highDip": 0.96, "highPeak": 1.20, "highHoldMs": 1000, "highCollapse": 0.80, "highTotalMs": 2000,
      "specialDip": 0.90, "specialPeak": 1.24, "specialHoldMs": 1000, "specialCollapse": 0.80, "specialTotalMs": 2000
    }
  },

  "glow": {
    "scatterFootprintCellRatioW": 2.50,
    "scatterFootprintCellRatioH": 2.30,
    "wildFootprintCellRatioW": 1.35,
    "wildFootprintCellRatioH": 1.15,
    "scatterStaticSpriteCellRatio": 1.243,
    "wildStaticSpriteCellRatio": 1.12,
    "multiplierBadgeCellRatio": 0.30,
    "explosionVfxCellRatio": 1.00,
    "scatterLandRingStartScale": 1.0,
    "scatterLandRingEndScale": 20.0,
    "scatterLandRingMs": 166.7,
    "scatterLandRingExpansionRatePerSecond": 114,
    "multiplierPayShockwaveEndScale": 3.676,
    "boardFrameGlowStartMs": 500,
    "boardFrameGlowIdleLoopMs": 1000,
    "boardFrameGlowExitMs": 500,
    "boardFrameGlowScaleXRange": [0.974, 1.111],
    "boardFrameGlowScaleYRange": [1.054, 1.198],
    "boardFrameGlowColor": "#c26dff",
    "boardFrameGlowColorAlphaRange": [255, 128],
    "sdkUsesRuntimeGlowFilterOnSymbols": false,
    "pixiGlowFilterDefaults": { "outerStrength": 4, "innerStrength": 0, "color": 16777215, "alpha": 1, "quality": 0.1, "knockout": false },
    "pixiGlowFilterDistanceDefaultDisputed": true,
    "pixiGlowFilterDistanceDocumentedAs": false,
    "pixiGlowFilterDistanceInDefaultOptions": 10,
    "pixiGlowFilterDistanceMustBeSetAtConstruction": true,
    "recommendedGlowDistanceAsCellFraction": [0.12, 0.25],
    "subtleSpecialSymbolHaloCellRatio": [1.12, 1.24],
    "dominantSymbolHaloCellRatio": [2.30, 2.50],
    "minimumVisibleHaloCellRatio": 1.10,
    "minimumVisibleHaloCellRatioIsEstimate": true
  },

  "dimTreatment": {
    "sdkDimsNonWinners": false,
    "bigWinScrimAlpha": 0.50,
    "bigWinScrimColor": "#000000",
    "fadeContainerDefaultMs": 400,
    "fadeContainerEasing": "linear",
    "multiplierTotalScrimColor": "#1b1e28",
    "multiplierTotalScrimPeakAlpha": 0.655,
    "boardMaskOverlayAlpha": 0.50,
    "disabledUiButtonAlpha": 0.50,
    "recommendedNonWinnerAlpha": 0.40,
    "recommendedNonWinnerAlphaRange": [0.35, 0.45],
    "recommendedDimFadeInMs": 150,
    "recommendedDimFadeInEasing": "cubicOut",
    "recommendedDimHoldMsRange": [1200, 2000],
    "recommendedDimFadeOutMs": 250,
    "recommendedDimFadeOutEasing": "linear",
    "recommendedDesaturation": 0.5,
    "recommendedDesaturationRange": [0.4, 0.6],
    "allDimRecommendationsAreEstimates": true,
    "doNotDimDuringCascade": true,
    "doNotDimDuringAnticipation": true
  },

  "featureTrigger": {
    "scatterLandTotalMs": 500,
    "scatterLandSquashScale": 0.90,
    "scatterLandSquashAtMs": 100,
    "scatterLandPunchScale": 1.10,
    "scatterLandPunchAtMs": 233.3,
    "scatterLandRingMs": 166.7,
    "scatterLandGlowMs": 500,
    "scatterWinPhaseMs": 1966.7,
    "uiHideMs": 400,
    "transitionWipeMs": 1666.7,
    "globalMultResetMs": 1000,
    "boardGlowStartMs": 500,
    "fsIntroEntranceMs": 667,
    "triggerToFirstSpinPreTapMs": 4700.4,
    "triggerToFirstSpinPostTapMs": 1400,
    "triggerToFirstSpinMachineTotalMs": 6100.4,
    "triggerToFirstSpinPreTapComponentsMs": [1966.7, 400, 1666.7, 667],
    "triggerToFirstSpinPostTapComponentsMs": [1000, 400],
    "sdkHasNoBoardFreezeOnTrigger": true,
    "sdkHasNoHitStop": true,
    "sdkHasNoCameraMotion": true,
    "recommendedFreezeMs": 300,
    "recommendedFreezeRangeMs": [250, 400],
    "recommendedHitStopMs": 75,
    "recommendedHitStopRangeMs": [60, 90],
    "recommendedWhiteFlashMs": 60,
    "recommendedWhiteFlashAlpha": 0.15,
    "recommendedCameraZoom": 1.06,
    "recommendedCameraZoomInMs": 180,
    "recommendedCameraZoomInEasing": "backOut(1.70158)",
    "recommendedCameraZoomHoldMs": 120,
    "recommendedCameraZoomOutMs": 320,
    "recommendedCameraZoomOutEasing": "cubicOut",
    "recommendedShakePx": 9,
    "recommendedShakeMs": 90,
    "recommendedSoundGapMs": 285,
    "recommendedSoundGapRangeMs": [220, 350],
    "recommendedMusicDuckDb": -15,
    "recommendedMusicDuckDbRange": [-18, -12],
    "recommendedMusicDuckAttackMs": 40,
    "recommendedMusicDuckReleaseMs": 600,
    "anticipationSfxFadeInMs": 1000,
    "anticipationSfxHasNoFadeOut": true,
    "uiMicrointeractionMsRange": [80, 120],
    "uiMicrointeractionZoomScale": [0.90, 0.92],
    "audioVisualSync": {
      "_note": "Replaces a fabricated '12 ms ideal / 15 ms max' from a prior revision. Thresholds are ASYMMETRIC: early audio is ~3x more detectable than late audio.",
      "atscAudioEarlyMaxMs": 15,
      "atscAudioLateMaxMs": 45,
      "ituDetectabilityAudioEarlyMs": 45,
      "ituDetectabilityAudioLateMs": 125,
      "ebuR37EndToEndEarlyMs": 40,
      "ebuR37EndToEndLateMs": 60,
      "ebuR37PerStageEarlyMs": 5,
      "ebuR37PerStageLateMs": 15,
      "buildTargetNeverFireSfxEarly": true,
      "buildTargetMaxLateMs": 45
    },
    "sfxScatterStopIndexed": ["sfx_scatter_stop_1","sfx_scatter_stop_2","sfx_scatter_stop_3","sfx_scatter_stop_4","sfx_scatter_stop_5"],
    "sfxScatterWin": "sfx_scatter_win_v2",
    "sfxTrigger": "sfx_superfreespin",
    "jingleIntro": "jng_intro_fs",
    "musicFeature": "bgm_freespin"
  },

  "anticipation": {
    "introMs": 1333.3,
    "loopMs": 1333.3,
    "outMs": 666.7,
    "payframeMs": 2000,
    "reelPaddingMultiplierNormalCascade": 1.25,
    "reelPaddingMultiplierNormalLines": 1.2,
    "reelPaddingMultiplierCascade": 18,
    "reelPaddingMultiplierLines": 10,
    "effectiveDelayMultiplierCascade": 14.4,
    "effectiveDelayMultiplierLines": 8.3,
    "_effectiveDelayDerivation": "14.4 = 18 / 1.25; 8.3 = 10 / 1.2. The lines-engine normal padding (1.2) was missing from a prior revision of both this block and the SS5.1 table, making 8.3 unreproducible.",
    "sfxFadeInMs": 1000,
    "graphicWidthCellRatio": 0.56,
    "graphicYOffsetCellRatio": -0.06
  },

  "featureIntroCard": {
    "entranceMs": 666.7,
    "entranceStartScale": 0.03,
    "entrancePeakScale": 1.10,
    "entrancePeakAtMs": 266.7,
    "entranceUndershootScale": 0.96,
    "entranceUndershootAtMs": 533.3,
    "entranceAlphaRampMs": 233.3,
    "entranceRadialStartScale": 0.30,
    "entranceRadialEndScale": 1.00,
    "entranceParticlesScale": [0.80, 1.00],
    "entranceParticles2Scale": [1.30, 1.53],
    "entranceParticleColor": "#ffd330",
    "entranceParticlesAlphaEnd": 255,
    "entranceParticles2AlphaEnd": 221,
    "backdropScrimAlpha": 0.50,
    "backdropScrimColor": "#000000",
    "idleLoopMs": 2800,
    "idleBreatheScale": 1.020,
    "idleBreatheAmplitudePct": 2,
    "idleBreathePeakAtMs": 1300,
    "idleSheenAlphaStartMs": 600,
    "idleSheenPeakAlpha": 134,
    "idleSheenPeakAtMs": 1466.7,
    "idleParticleGrowth": [1.0, 2.0],
    "idleParticleAlphaPeakAtMs": 1266.7,
    "idleParticleReemitAtMs": 1300,
    "idleParticles2ResetAtMs": 1333.3,
    "sdkHoldsUntilPlayerInput": true,
    "recommendedAutoAdvanceAfterMs": 2800,
    "recommendedMinHoldBeforeSkipMs": 400,
    "recommendedTotalCardMs": 3467,
    "exitFadeMs": 400
  },

  "wildTransforms": {
    "expandSkeletonUnits": [785, 785],
    "wildStaticMs": 0,
    "expandTotalMs": 1000,
    "expandCurtainStartMs": 333,
    "expandCurtainEndMs": 833,
    "expandCurtainDurationMs": 500,
    "expandCurtainTravelUnits": -2288.28,
    "expandCurtainTravelSkeletonHeights": 2.91,
    "expandBodyDeformation": 0.06,
    "expandBodyDeformationRange": [0.04, 0.06],
    "expandBodyKeyframes": [
      { "tMs": 0,    "scaleX": 1.00, "scaleY": 1.00 },
      { "tMs": 133,  "scaleX": 0.96, "scaleY": 1.02 },
      { "tMs": 333,  "scaleX": 1.04, "scaleY": 0.98 },
      { "tMs": 667,  "scaleX": 0.94, "scaleY": 1.04 },
      { "tMs": 833,  "scaleX": 1.04, "scaleY": 0.98 },
      { "tMs": 1000, "scaleX": 1.00, "scaleY": 1.00 }
    ],
    "expandedIdleLoopMs": 1000,
    "expandedIdleDeformation": 0.02,
    "expandedIdleBeats": 2,
    "expandedIdleKeyframes": [
      { "tMs": 267, "scaleX": 0.98, "scaleY": 1.02 },
      { "tMs": 733, "scaleX": 1.02, "scaleY": 0.98 }
    ],
    "expandedWinMs": 1000,
    "expandedWinDeformation": 0.04,
    "expandedWinBeats": 3,
    "expandedWinPeakAtMs": 433,
    "expandedWinKeyframes": [
      { "tMs": 167,  "scaleX": 0.98, "scaleY": 1.02 },
      { "tMs": 433,  "scaleX": 1.04, "scaleY": 0.98 },
      { "tMs": 700,  "scaleX": 0.98, "scaleY": 1.02 },
      { "tMs": 1000, "scaleX": 1.00, "scaleY": 1.00 }
    ],
    "wildEventVariantMs": 1000,
    "wildRenderCellRatioW": 1.20,
    "wildRenderCellRatioH": 1.30,
    "companionWildHitMs": 500,
    "companionWildWinMs": 2000,
    "dynamiteSkeletonUnits": [1800, 1800],
    "dynamiteLandMs": 1000,
    "dynamiteSparkIgniteAtMs": 300,
    "dynamiteSparkIgniteAtFrame": 9,
    "dynamiteSparkPeakAtMs": 366.7,
    "dynamiteSparkDecayAtMs": 833,
    "dynamiteSparkTravelUnits": [365.6, -172.0],
    "dynamiteSparkTravelFractionOfSkeleton": [0.20, 0.096],
    "dynamiteExpSparksScale": [1.0, 1.1],
    "dynamiteExpSparksTranslateYUnits": -14,
    "dynamiteDetonateMs": 2000,
    "genericExplosionMs": 533.3,
    "genericExplosionFrames": 16,
    "explodedResidueSpriteCellRatio": 0.85,
    "xNudgeMultiplierPerStep": 1,
    "xNudgeWildRowHeight": 4,
    "xNudgeReels": "central three (Deadwood)",
    "xNudgeMaxMultiplierPerWild": 4,
    "xNudgeMaxStepsPerWild": 4,
    "superXNudgeMaxMultiplierPerWild": 8,
    "superXNudgeReelSpan": [3, 4],
    "xNudgeMultipleWildsCombine": "additive",
    "_xNudgeCorrection": "A prior revision had xNudgeMultipleWildsCombine: 'multiplicative' and xNudgeExtraStepsRange: [0,9]. Both are wrong. Published behaviour is ADDITIVE (2x + 2x = 4x) and the documented cap is 4x per wild (8x for Apocalypse Super xNudge). The [0,9] range appears in no source and has been removed. Sources [23][31][32].",
    "nudgeStepMsRecommended": 180,
    "nudgeStepMsRange": [160, 200],
    "nudgeStepEasing": "backOut",
    "nudgeMaxSequenceMsAt4Steps": [640, 800],
    "nudgeSequenceCapMs": 1200,
    "nudgeCompressedStepMsBeyondStep6": 90,
    "nudgeMultiplierPerStep": 1,
    "morphTotalMsRecommended": 360,
    "morphCrossfadeMsRecommended": 230,
    "morphSquashScale": 0.88,
    "morphStretchScale": 1.12,
    "splitRevealMsRecommended": 350,
    "splitPerInstanceStaggerMs": 60,
    "splitLayoutEasing": "quartInOut"
  },

  "winPresentation": {
    "winLevelThresholdsX": {
      "standard": [[0,0.1],[0.1,1.0],[1.0,2.0],[2.0,5.0],[5.0,15.0],[15.0,30.0],[30.0,50.0],[50.0,100.0],[100.0,"wincap"],["wincap","inf"]],
      "endFeature": [[0,1],[1,5],[5,10],[10,20],[20,50],[50,100],[100,500],[500,2000],[2000,"wincap"],["wincap","inf"]]
    },
    "winLevelAliases": ["zero","standard","small","nice","substantial","big","superwin","mega","epic","max"],
    "winLevelBannerText": [null, null, null, null, null, "BIG WIN", "SUPER WIN", "MEGA WIN", "EPIC WIN!", "MAX WIN"],
    "presentDurationMs": [0, 600, 1000, 1500, 2000, 6000, 18000, 20000, 26000, 32000],
    "postCountUpHoldMs": 300,
    "totalPerLevelMs": [300, 900, 1300, 1800, 2300, 6300, 18300, 20300, 26300, 32300],
    "countUpEasing": "linear",
    "countUpInterruptibleOnTap": true,
    "bigWinIntroMs": { "big": 1333.3, "super": 1366.7, "mega": 1366.7, "epic": 1666.7, "max": 1666.7 },
    "bigWinIdleMs": 12000,
    "bigWinExitMs": 466.7,
    "clusterLineWinFrameMs": 1200,
    "clusterLineMultiWinFrameMs": 2533,
    "payFrameMs": 2000,
    "ukSubStakeCelebrationBanned": true,
    "ukLevelsRequiringMutedPresentation": [1, 2, 3],
    "ukLevelsFullyAtOrBelowStake": [1, 2],
    "ukCelebrationGateCondition": "win > stake",
    "coinEmitter": {
      "substantial": { "speedPxPerS": [300,400], "frequencyS": 0.20, "spawnRectW": 300 },
      "big":         { "speedPxPerS": [650,700], "frequencyS": 0.18, "spawnRectW": 300 },
      "superwin":    { "speedPxPerS": [750,800], "frequencyS": 0.15, "spawnRectW": 400 },
      "mega":        { "speedPxPerS": [850,900], "frequencyS": 0.12, "spawnRectW": 400 },
      "epic":        { "speedPxPerS": [950,1050], "frequencyS": 0.11, "spawnRectW": 500 },
      "max":         { "speedPxPerS": [1100,1200], "frequencyS": 0.10, "spawnRectW": 500 }
    },
    "coinEmitRatePerSecond": { "substantial": 5.0, "big": 5.6, "superwin": 6.7, "mega": 8.3, "epic": 9.1, "max": 10.0 },
    "coinSpeedMidpointPxPerS": { "substantial": 350, "big": 675, "superwin": 775, "mega": 875, "epic": 1000, "max": 1150 }
  },

  "buyBonusButton": {
    "clickMsRange": [367, 500],
    "idleLoopMsRange": [3333, 6667],
    "hoverMs": 1667,
    "sfx": "sfx_btn_general"
  },

  "soundKeys": {
    "multiplierLanding": "sfx_multiplier_landing",
    "royalsLanding": "sfx_royals_landing",
    "scatterStopIndexed": ["sfx_scatter_stop_1","sfx_scatter_stop_2","sfx_scatter_stop_3","sfx_scatter_stop_4","sfx_scatter_stop_5"],
    "reelStopIndexed": ["sfx_reel_stop_1","sfx_reel_stop_2","sfx_reel_stop_3","sfx_reel_stop_4","sfx_reel_stop_5"],
    "multiplierUpdate": "sfx_multiplier_update",
    "multiplierWin": "sfx_multiplier_win",
    "multiplierReset": "sfx_multiplier_reset",
    "multiplierUp": "sfx_multiplier_up",
    "multiplierCombineA": "sfx_multiplier_combine_a",
    "multiplierExplosionA": "sfx_multiplier_explosion_a",
    "multiplierExplosionB": "sfx_multiplier_explosion_b",
    "tumbleWin4": "tumble_win_4",
    "scatterWin": "sfx_scatter_win_v2",
    "superFreeSpin": "sfx_superfreespin",
    "introJingle": "jng_intro_fs",
    "featureMusic": "bgm_freespin",
    "anticipation": "sfx_anticipation",
    "winLevelSmall": "sfx_winlevel_small",
    "bigWinCoinLoop": "sfx_bigwin_coinloop",
    "buttonGeneral": "sfx_btn_general",
    "declaredButNeverBroadcast": ["sfx_multiplier_explosion_c","sfx_multiplier_combine_b","sfx_fs_respins","sfx_scatter_reveal"]
  },

  "accessibility": {
    "maxFlashesPerSecond": 3,
    "maxFlashAreaFractionOf10DegField": 0.25,
    "tenDegreeFieldPxAt1024x768": [341, 256],
    "tenDegreeFieldAreaPx": 87296,
    "maxFlashAreaPxAt1024x768": 21824,
    "oneFlashEqualsTwoOpposingLuminanceChanges": true,
    "recommendedTriggerSequenceFlashCount": 2,
    "sdkStickyIdlePulseHz": 1.0,
    "sdkBoardGlowLoopHz": 1.0,
    "perceivedInstantMs": 100,
    "perceivedWorkingRangeMs": [100, 1000],
    "_perceivedWorkingRangeCorrection": "Was [200, 1000]. Source [10] states the three limits as 0.1 s / 1.0 s / 10 s; the 200 ms lower bound is not in it.",
    "attentionLimitMs": 10000,
    "maxFeedbackEventsPerSecond": 5,
    "audioVisualEarlyMaxMs": 15,
    "audioVisualLateMaxMs": 45,
    "ukgcMinSpinCycleMs": 2500,
    "ukgcNonSlotMinCycleMs": 5000,
    "turboAllowedInUk": false,
    "autoplayAllowedInUk": false,
    "celebrateSubStakeReturnAllowedInUk": false,
    "ukgcNetPositionAndSessionTimeDisplayRequired": true,
    "ukgcTranche2InForceDate": "2025-01-17"
  }
}
```

---

## GAPS

- **No commercial game's actual animation source was measured.** Every `[MEASURED]` number comes from the
  Stake Engine open-source SDK and its shipped reference Spine assets, not from Pragmatic, Hacksaw, Nolimit
  or Push builds. Those are proprietary and were deliberately not decompiled. What would settle it:
  frame-by-frame capture of a demo game at 60 fps with a frame counter overlay, or a provider-published
  motion spec.
- **Screenshake and camera-punch values for slots specifically are unverified.** The 2–3 px / 8–10 px /
  50–100 ms figures come from general action-game feel writing [8][9], not from any slot. Source [8] was
  fetched and read directly for this revision: it presents these as **the author's own playtest
  conclusions**, cites no study, and states no reference resolution — so the px values are only meaningful
  at roughly 1080p. The Stake Engine reference ships zero camera motion. What would settle it:
  pixel-diffing consecutive frames of a captured Gates of Olympus / Sugar Rush multiplier land to measure
  actual viewport displacement.
- **Source [8] is the single weakest load-bearing dependency in this document.** Everything in §1.4, the
  coordination ladder, the haptic table, the feedback-density ceiling and the UI one-shot length trace to
  it alone. It is a blog post. Treat every number derived from it as a starting hypothesis to playtest,
  not as a spec. Numbers that were found to be *misquoted* from it during this revision are called out
  inline (hit-stop range, UI one-shot length, audio sync).
- **Freeze / hit-stop duration on a 3-scatter trigger is an estimate.** The SDK has no freeze at all — the
  1966.7 ms blocking scatter-win animation is the only pause. Whether commercial titles insert a true frame
  freeze, and for how long, is unmeasured. What would settle it: frame-stepping a capture across the third
  scatter's contact frame.
- **The silence gap before a feature trigger (220–350 ms) is an estimate.** Sources describe the technique
  qualitatively [20][21] but give no duration. What would settle it: waveform analysis of a captured
  trigger sequence, measuring RMS floor duration between the last reel-stop transient and the trigger
  stinger onset.
- **Music ducking depth (−12 to −18 dB) and envelope are estimates.** No slot audio spec with dB values was
  found. What would settle it: loudness-metering a demo capture through a feature trigger.
- **Feature intro card auto-advance duration is unresolved.** The SDK holds indefinitely until Space or a
  full-screen tap; it has no timer at all. The 2800 ms recommendation is simply "one idle loop". Real
  commercial hold times were not measured. What would settle it: timing 10+ demo triggers with the player
  not touching the screen.
- **Multiplier collect stagger in commercial games is unquantified.** Big Bass's collect is described as
  symbols flying toward the fisherman [18], but no per-item delay is published. The 60–120 ms ladder is
  derived from perceptual thresholds [10], not observation. What would settle it: frame-counting the gap
  between successive money-symbol departures in a Big Bass free-spin capture.
- **The non-winning-symbol dim (alpha 0.35–0.45, 150 ms in / 250 ms out) is entirely invented.** The Stake
  Engine reference does not dim non-winners at any point. What would settle it: sampling pixel alpha of a
  non-winning symbol before and during a win presentation in a captured frame pair.
- **Colour-ramp thresholds (5× / 25× / 100×) are derived from published *value* ladders, not from observed
  *colour changes*.** Le Bandit's bronze/silver/gold boundaries at 5× and 25× are documented [14]; the
  100× boundary is inferred. What would settle it: screenshot sampling of multiplier symbol hues across a
  full value range in a demo.
- **Nudge, split and morph *timings* are all estimates — but the xNudge *mechanics* are now sourced.**
  This revision settled the mechanic numbers (4-row wilds, central three reels, +1× per step, **4× cap per
  wild**, **8×** for Super xNudge, multipliers **additive**) from [23][31][32], and corrected a prior
  revision that had them multiplicative with a fabricated 0–9 step range. What remains unmeasured is purely
  **per-step animation duration**: no open-source asset implementing xNudge or xWays was available, and the
  Nolimit City trademark PDF [17] still could not be text-extracted. What would settle it: frame-counting a
  Deadwood / Apocalypse xNudge sequence at 60 fps.
- **xWays / split timings rest on nothing at all.** Unlike the xNudge row, the split row's 300–400 ms
  reveal and 60 ms per-instance stagger have no source — not even a weak one. They are this document's
  invention, carried forward because they are internally consistent with §3.2's easing choice. Treat as a
  starting hypothesis only.
- **Per-symbol Spine asset file sizes, atlas dimensions and texture budgets were not gathered**, so there
  is no guidance on how many animated bones a mobile target can afford. What would settle it: profiling the
  SDK apps on a mid-tier Android device with the Pixi devtools frame timer.
- **`sfx_multiplier_explosion_c`, `sfx_multiplier_combine_b`, `sfx_fs_respins` and `sfx_scatter_reveal` are
  declared in the SDK's sound enum but never broadcast** by any handler in the reference apps — their
  intended trigger points are unknown.

---

## Sources

1. StakeEngine `web-sdk` (open source, cloned and read directly; apps `cluster`/`lines`/`price`/`scatter`/`ways`, packages `utils-slots`, `components-pixi`, `state-shared`, `constants-shared`, `pixi-svelte`; Spine skeletons under `apps/*/static/assets/spines/`) — https://github.com/StakeEngine/web-sdk
2. StakeEngine `math-sdk` (open source; `src/config/config.py` `get_win_level`, `src/events/events.py`, sample games `0_0_lines`, `0_0_cluster`, `0_0_expwilds`) — https://github.com/StakeEngine/math-sdk
3. Stake Development Kits documentation — https://stakeengine.github.io/math-sdk/
4. Svelte easing function source (exact constants) — https://github.com/sveltejs/svelte/blob/main/packages/svelte/src/easing/index.js
5. `svelte/motion` documentation (Tween defaults) — https://svelte.dev/docs/svelte/svelte-motion
6. Esoteric Software — spine-pixi runtime documentation (`AnimationStateData.defaultMix`, `setMix`) — https://en.esotericsoftware.com/spine-pixi
7. PixiJS Filters — `GlowFilter` API defaults — https://pixijs.io/filters/docs/GlowFilter.html
8. BetterLink Blog — "Where Does Game Feel Come From: Flash, Shake, Floating Text, Sound, Particle Feedback" — https://eastondev.com/blog/en/posts/dev/20260521-game-feedback-feel/
9. **UNVERIFIED — do not lean on this.** Oreate AI — "Research on the Mechanism of Screen Shake and Hit Stop Effects on Game Impact" — https://www.oreateai.com/blog/research-on-the-mechanism-of-screen-shake-and-hit-stop-effects-on-game-impact/decf24388684845c565d0cc48f09fa24 · Despite the title, this is marketing-blog content on an AI-content domain, not a study. It was **not** re-fetched or read during this revision. It is cited only in §6.2 alongside [8], and every number it would support is already tagged [ESTIMATE]. Treat §6.2's shake row as resting on [8] alone.
10. Nielsen Norman Group — "Response Time Limits: 0.1s, 1s, 10s" — https://www.nngroup.com/articles/response-times-3-important-limits/
11. W3C WAI — Understanding SC 2.3.1 / 2.3.2 Three Flashes — https://www.w3.org/WAI/WCAG22/Understanding/three-flashes.html
12. CasinoBeats — "UKGC introduces package of enhanced protections for online slots" (2.5 s minimum spin, autoplay ban, effective 31 Oct 2021) — https://casinobeats.com/2021/02/02/ukgc-introduces-package-of-enhanced-protections-for-online-slots/
13. Bigwinboard — Sugar Rush 1000 (Pragmatic Play) review (per-cell multiplier doubling ladder to 1024×) — https://www.bigwinboard.com/sugar-rush-1000-pragmatic-play-slot-review/
14. Bigwinboard — Le Bandit (Hacksaw Gaming) review (bronze/silver/gold multiplier tiers) — https://www.bigwinboard.com/le-bandit-hacksaw-gaming-slot-review/
15. Bigwinboard — Wanted Dead or a Wild (Hacksaw Gaming) review (VS multiplier 2×–100×, additive) — https://www.bigwinboard.com/wanted-dead-or-a-wild-hacksaw-gaming-slot-review/
16. MSport — Gates of Olympus 1000 game guide (multiplier value ladder, additive tumble multipliers) — https://msportsupport.zendesk.com/hc/en-us/articles/39774921309335-GATES-OF-OLYMPUS-1000-GAME-GUIDE
17. **NEVER SUCCESSFULLY READ — cited by nothing in this doc as of this revision.** Nolimit City — xWays / xNudge trademark & mechanics document — https://static.nolimitcity.com/documents/internal/Nolimit_City_xWays_xNudge_Trademark_2020.pdf · Could not be text-extracted (see GAPS). A prior revision cited it as the authority for the §8.3 xNudge and xWays rows, which was a citation to an unread document; those rows now cite [23][31][32] or nothing. Retained in the list only so the failed attempt is on record.
18. Big Bass Bonanza — Fisherman Wild & Money Symbol collect reference — https://big-bass-bonanza-australia.readme.io/reference/big-bass-bonanza-fisherman-wild
19. PixiJS — Slots advanced example (`backout` easing implementation) — https://pixijs.com/examples/advanced/slots
20. Wayline — "The Power of Silence: Mastering Audio Deprivation in Game Design" — https://www.wayline.io/blog/power-of-silence-game-audio
21. Achisoch — "How Game Sound Effects Build Suspense In Seconds" — https://www.achisoch.com/how-game-sound-effects-build-suspense-in-seconds.html
22. Fruity Slots — Print Studios provider review (SuperSpinners line-crossing multipliers) — https://fruityslots.com/slots/providers/print-studios-review/
23. Nolimit City — Apocalypse Super xNudge release post (standard xNudge covers a reel at up to ×4; Super xNudge spans reels 3–4 to a maximum of ×8) — https://nolimitcity.com/posts/apocalypse-super-x-nudge-now-live

**Sources 24–32 were added in this revision.** 24, 25 and 26 were *cited in the body but missing from this
list* — three dangling references. 27–32 back the corrections made to the Spine, UKGC and xNudge claims.

24. Esoteric Software — "Spine 4.3 released!" blog announcement (release **26 Mar 2026**; Bézier handles now adjusted on key-value change to preserve curve shape) — https://esotericsoftware.com/blog/Spine-4.3-released
25. Svelte — `motion/tweened.js` source, the authoritative `Tween` defaults (`delay = 0, duration = 400, easing = linear, interpolate = get_interpolator`); the published docs page does **not** list them — https://github.com/sveltejs/svelte/blob/main/packages/svelte/src/motion/tweened.js
26. EDN — "Audio-Video Synchronization" (consolidates ATSC IS-191 +15/−45 ms and ITU-R BT.1359-1 45/125 ms detectability) — https://www.edn.com/audio-video-synchronization/ · Primary standard for the EBU figures: EBU Recommendation **R37-2007**, "The relative timing of the sound and vision components of a television signal" (+40 ms / −60 ms at the transmitter feed; +5 ms / −15 ms per stage) — https://tech.ebu.ch/docs/r/r037.pdf
27. Esoteric Software — `spine-runtimes` CHANGELOG, 4.3 branch (4.3's breaking runtime change is the pose-system refactor: `bone.getPose()` / `bone.getAppliedPose()`) — https://github.com/EsotericSoftware/spine-runtimes/blob/4.3/CHANGELOG.md
28. Esoteric Software — "Spine 4.2: The physics revolution" (4.2's headline feature is physics constraints, **not** separate X/Y transform timelines) — https://en.esotericsoftware.com/blog/Spine-4.2-The-physics-revolution
29. UK Gambling Commission — Online games design and reverse withdrawals, Annex 1: summary of changes to the RTS (verbatim RTS 8C, 14C, 14D, 14E, 14F wording) — https://www.gamblingcommission.gov.uk/consultation-response/online-games-design-and-reverse-withdrawals/ogdrw-annex-1-summary-of-changes-to-rts
30. Wiggin LLP — "Remote game design changes: taking effect 17 January 2025" (RTS 14G 5 s non-slot cycle; RTS 2E/13C net position and elapsed time; extension of RTS 8/14C/14E/14F to all casino games) — https://www.wiggin.co.uk/insight/remote-game-design-changes-taking-effect-17-january-2025/
31. Evolution — Deadwood xNudge game page (xNudge wilds nudge to full visibility, +1× per nudge, **max ×4 each**, multiple wild multipliers **added** together) — https://games.evolution.com/slots/deadwood-xnudge/
32. Fruity Slots — Deadwood review (4-row-high wilds on the central three reels; each nudge increment adds 1× to that wild's multiplier) — https://fruityslots.com/slots/reviews/deadwood/
