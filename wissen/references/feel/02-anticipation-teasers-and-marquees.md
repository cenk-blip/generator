# Anticipation, Teasers, Near-Miss & Marquee Lighting — Measured Reference

Scope: 2021+ online/HTML5 slots. Two open-source production engines are the measured spine of this document — **Stake Engine web-sdk + math-sdk** (Stake's own RGS toolchain, open source) and **pixi-reels 2.1.0** (MIT, peer dep `pixi.js ^8.18.1`, `latest` tag on npm as of Aug 2026 [MEASURED] [46]). Regulatory numbers are from UKGC RTS (in force 31 Oct 2021), GLI-11 v3.0 and Nevada Reg 14.

Confidence tags: **[MEASURED]** read from a real SDK/spec/source · **[OBSERVED]** from described gameplay · **[DERIVED]** computed by me from measured inputs · **[ESTIMATE]** informed guess.

**[STALE — transfer with care]** marks values sourced from pre-2021 land-based/mechanical patents. Two such sources are used here and both are physical-cabinet documents, not web specs: **US9047740B2** (Multimedia Games/Everi, priority 2010-08-06, granted 2015-06-02) for cabinet anticipation lighting, and **US5934672A** (Digideal, filed 1996-02-20, granted 1999-08-10) for mechanical reel deceleration. They are included because no 2021+ web source publishes equivalent numbers — not because they are current practice.

---

## 1. Anticipation trigger rule — the exact math

The rule that every compliant engine uses:

> `anticipationThreshold = minimumTriggerCount − 1`, evaluated **left-to-right over the already-final board**. The first reel whose cumulative special-symbol count reaches the threshold is `firstScatterReel`; every reel **after** it is anticipated.

### 1.1 Reference implementation (Stake Engine math-sdk, `src/calculations/board.py`) [MEASURED] [13]

| Step | Behaviour |
|---|---|
| Init | `anticipation = [0] * config.num_reels` |
| Scan | left-to-right over reels; count symbols with attribute `scatter` |
| Latch | when `len(special_syms_on_board[sym]) >= config.anticipation_triggers[gametype]` → `first_scatter_reel = reel + 1` |
| Fill | `count = 1`; `for reel in range(first_scatter_reel, num_reels): anticipation[reel] = count; count += 1` |
| No-op | if `first_scatter_reel == num_reels` (threshold reached only on the last reel) → array stays all-zero, no anticipation |

Resulting arrays for a 5-reel game, 3-scatter trigger [MEASURED] [14]:

| 2nd scatter lands on reel | `anticipation` array | Anticipated reels | Escalation index range |
|---|---|---|---|
| 1 (index 0) — impossible with 1 scatter/reel | — | — | — |
| 2 (index 1) | `[0, 0, 1, 2, 3]` | 3, 4, 5 | 1→3 ("triple anticipation") |
| 3 (index 2) | `[0, 0, 0, 1, 2]` | 4, 5 | 1→2 ("double anticipation") |
| 4 (index 3) | `[0, 0, 0, 0, 1]` | 5 | 1 (single) |
| 5 (index 4) | `[0, 0, 0, 0, 0]` | none | — |

The array value is **not boolean** — it is an ordinal escalation index. `1` = first anticipated reel, `n` = nth. This is the field you use to escalate glow intensity, audio pitch and hold length per reel.

### 1.2 Configured thresholds [MEASURED] [16]

`games/0_0_lines/game_config.py`, 5×3, 20 lines, RTP 0.97:

| Key | Value |
|---|---|
| `num_reels` | 5 |
| `num_rows` | `[3,3,3,3,3]` |
| `freespin_triggers['basegame']` | `{3: 8, 4: 12, 5: 15}` spins |
| `freespin_triggers['freegame']` | `{2: 3, 3: 5, 4: 8, 5: 12}` spins |
| `anticipation_triggers['basegame']` | **2** |
| `anticipation_triggers['freegame']` | **1** |

Confirms the `trigger − 1` law: base needs 3 scatters → anticipate at 2; free-spin retrigger needs 2 → anticipate at 1.

The frequency consequence is exact, not approximate. With per-reel scatter probability `p`, 5 reels, at most one scatter per reel [DERIVED]:

- base (threshold 2): `P = p²·[1 + 2(1−p) + 3(1−p)²]`
- free game (threshold 1): `P = 1 − (1−p)⁴` — anticipation fires whenever the *first* scatter lands on reels 1–4

| `p` | Base anticipation rate | Free-game anticipation rate | Ratio |
|---|---|---|---|
| 0.06 | 0.0199 | 0.2193 | **11.0×** |
| 0.08 | 0.0344 | 0.2836 | **8.2×** |
| 0.10 | 0.0523 | 0.3439 | **6.6×** |
| 0.12 | 0.0732 | 0.4003 | **5.5×** |
| 0.15 | 0.1095 | 0.4780 | **4.4×** |

**A retrigger-capable free-spin round anticipates 4.4×–11× more often than the base game, rising as `p` falls.** At the target base band (`p ≈ 0.10`) roughly **one free spin in three** carries a tease. Budget for it — this is the single most common "why does my bonus feel so noisy" bug.

### 1.3 pixi-reels equivalent, `anticipationForScatters()` [MEASURED] [23]

```
anticipationForScatters(grid: ColumnTarget[], opts): number[]
  opts.symbol   : string   (required, e.g. 'SCAT')
  opts.trigger  : number   default 2
  opts.mode     : 'all-remaining' (default) | 'scatter-only'
```
- `'all-remaining'` — every reel after the trigger reel teases (matches Stake behaviour).
- `'scatter-only'` — only reels that actually contain the scatter tease. This is a **weaker, honest-looking variant** but it leaks the outcome: a non-teasing reel tells the player it is dead. Do not use it if you want the tease to carry information-free tension.
- Buffer (padding) symbols are **excluded** from the count — only visible cells count toward the threshold. [MEASURED] [23]

---

## 2. Slow-down factor and added hold — measured values

Two families of implementation exist. They are **not** interchangeable: at shipped defaults Family A adds **450 ms** per anticipated reel and Family B adds **1 056 ms** (`lines`) to **2 680 ms** (`cluster`) — a 2.3×–6× spread (§2.5). They also scale differently: Family A's cost is a constant in milliseconds and is unaffected by symbol size, while Family B's is `distance ÷ speed` and therefore scales with `SYMBOL_SIZE` and row count. Porting a tease between the two by copying numbers will not work; port the *felt duration*.

**Family A — velocity scaling** (pixi-reels): reel speed is multiplied by `speedMultiplier`, held for `anticipationDelay`, then `StopPhase` runs with `preserveSpeed: true` so the reel *crawls* onto its landing frame instead of re-accelerating. [MEASURED] [20][21]

**Family B — distance inflation** (Stake Engine): reel speed is unchanged; the number of padding symbols scrolled before the stop is multiplied. Longer travel at constant speed = longer reel. [MEASURED] [3][4]

### 2.1 pixi-reels 2.1.0 speed presets (`dist/config/SpeedPresets.d.ts`) [MEASURED] [18]

| Field | NORMAL | TURBO | SUPER_TURBO | Unit |
|---|---|---|---|---|
| `spinDelay` (start stagger) | **100** | 30 | 0 | ms per reel index |
| `spinSpeed` | **30** | 50 | 80 | px / frame |
| `stopDelay` (stop stagger) | **140** | 0 | 0 | ms per reel index |
| `anticipationDelay` (hold) | **450** | 250 | 0 | ms |
| `bounceDistance` | **56** | 42 | 14 | px overshoot |
| `bounceDuration` | **600** | 200 | 120 | ms |
| `accelerationDuration` | **300** | 200 | 50 | ms |
| `minimumSpinTime` | **500** | 300 | 100 | ms |
| `accelerationEase` | `power2.in` | — | — | GSAP |
| `decelerationEase` | `power2.out` | — | — | GSAP |

Docs note: "bounce values are tuned for the typical **120–200px symbol range**." [MEASURED] [18]

### 2.2 Anticipation slow-down object (`AnticipationSlowdown`) [MEASURED] [19][20]

| Field | Default | Meaning |
|---|---|---|
| `speedMultiplier` (AnticipationPhase) | **0.3** | 30 % of normal spin speed during the tease |
| `from` | **0.3** | speed multiplier for the **first** teased reel |
| `to` | = `from` | speed multiplier for the **last** teased reel |
| `holdFrom` | **1** | hold-duration multiplier, first teased reel |
| `holdTo` | = `holdFrom` | hold-duration multiplier, last teased reel |
| `duration` | = profile `anticipationDelay` | explicit hold override in ms; a positive value forces the tease even in Turbo profiles where `anticipationDelay: 0` |

**Out of the box the escalation is flat** (`to = from`, `holdTo = holdFrom`). Escalation is opt-in. Recommended production ramp below (§2.5).

### 2.3 Derived spin/tease speeds [DERIVED from 18, 20 at 60 fps]

| Profile | px/s | Symbol 140 px: sym/s | ms per symbol | Under 0.3× tease: px/s | Tease ms per symbol |
|---|---|---|---|---|---|
| NORMAL | 1 800 | 12.86 | 77.8 | 540 | **259** |
| TURBO | 3 000 | 21.4 | 46.7 | 900 | 155.6 |
| SUPER_TURBO | 4 800 | 34.3 | 29.2 | n/a (`anticipationDelay: 0`) | — |

At NORMAL with a 450 ms hold at 0.3×, the reel travels `540 px/s × 0.45 s = 243 px ≈ 1.74 symbols` during the tease. That is the sweet spot: **the player sees roughly two symbols crawl past, slowly enough to read each one.** [DERIVED]

### 2.4 Stake Engine web-sdk constants [MEASURED] [1][2][3]

`apps/lines` (5×3, `SYMBOL_SIZE = 120`):

| Constant | Normal | Fast (turbo) | Unit |
|---|---|---|---|
| `reelSpinDelay` | **145** | 145 | ms × reelIndex (start stagger) |
| `reelPreSpinSpeed` | 2 | 5 | px/ms |
| `reelSpinSpeed` | **3** | 5 | px/ms |
| `reelSpinSpeedBeforeBounce` | 4 | 4 | px/ms |
| `reelBounceSizeMulti` | **0.3** | 0.05 | × symbolHeight |
| `reelBounceBackSpeed` | **0.15** | 0.15 | px/ms |
| `reelPaddingMultiplierNormal` | **1.2** | (fast adds 0) | × reelLength, in symbols |
| `reelPaddingMultiplierAnticipated` | **10** | 10 | × reelLength, in symbols |
| `MOTION_BLUR_VELOCITY` | 31 | 31 | filter velocity |
| `SYMBOL_SIZE` | 120 | | px |
| `REEL_PADDING` | 0.53 | | × SYMBOL_SIZE |

`apps/cluster` (7×7, `SYMBOL_SIZE = 80`, drop-in not scroll):

| Constant | Normal | Fast | Unit |
|---|---|---|---|
| `reelFallInDelay` | **80** | 80 | ms |
| `reelFallOutDelay` | **145** | 145 | ms |
| `symbolFallInSpeed` | **3.5** | 7 | px/ms |
| `symbolFallInInterval` | **30** | 0 | ms per cell |
| `symbolFallOutSpeed` | 3.5 | 7 | px/ms |
| `symbolFallOutInterval` | **20** | 0 | ms per cell |
| `symbolFallInBounceSpeed` | 0.15 | 0.3 | px/ms |
| `symbolFallInBounceSizeMulti` | **0.5** | 0.25 | × cell |
| `reelPaddingMultiplierNormal` | **1.25** | | × reelLength |
| `reelPaddingMultiplierAnticipated` | **18** | | × reelLength |

Speed units are explicitly documented in-source as **pixels per millisecond**. Spin duration is `distance / speed`. [MEASURED] [3]

### 2.5 Derived slow-factor and added-hold table

| Engine / config | Mechanism | Effective slow factor | Added hold per anticipated reel |
|---|---|---|---|
| pixi-reels NORMAL | velocity × 0.3 + hold | **3.33× slower** [MEASURED] | **450 ms** + slower stop-in (StopPhase `preserveSpeed`) [MEASURED] |
| pixi-reels TURBO | velocity × 0.3 + hold | 3.33× | 250 ms |
| pixi-reels SUPER_TURBO | none | 1.0× | 0 ms |
| Stake `lines` | distance × 10 / 1.2 | **8.33× longer travel** [DERIVED] | `(10 − 1.2) × 3 rows × 120 px ÷ 3 px/ms` = **1 056 ms** (if `reelLength = 3`) or **1 760 ms** (if `reelLength = 5` incl. padding) [DERIVED] |
| Stake `cluster` | distance × 18 / 1.25 | **14.4× longer travel** [DERIVED] | `(18 − 1.25) × 7 × 80 ÷ 3.5` = **2 680 ms** [DERIVED] |
| Mechanical-reel convention, US5934672A **[STALE — 1996 mechanical cabinet]** | deceleration-rate split | initial reels decelerate at "**approximately 2-100 times greater than the average rate of deceleration for the final reel**"; the claimed preference ladder is "exceed **3 times** the minimum deceleration rate of the last reel … more preferably **5 times** … even more preferably **6-10 times**" [MEASURED] [45] | derived from the play-period split, below |

US5934672A also fixes the *proportion* of the round the tease is allowed to eat, which is the more transferable number: the initial reels are stopped within "**10-33 percent of the total play period**", leaving "**the remaining 67-90 percent** … to more gradually bring the last reel to stop." [MEASURED] [45]

> Correction note: earlier revisions of this document attributed these deceleration figures to source [36] (US9047740B2). That is the wrong patent — [36] is a cabinet *lighting* patent and contains no deceleration-rate claims. The figures belong to US5934672A, now source [45].

**Three independent sources converge on the same band: 3×–10× longer on the anticipated reel, or ~0.45–1.8 s of extra dwell.** (pixi-reels 3.33×; Stake `lines` 8.33×; US5934672A "more preferably 5 times … 6-10 times".) That is the number to build to.

Floor and ceiling, with the reasoning shown rather than asserted:

- **Floor ≈ 250 ms.** Both reference engines ship a non-zero tease at exactly one value below 450 ms — pixi-reels `TURBO anticipationDelay: 250` — and ship **0 ms** (tease fully suppressed) for `SUPER_TURBO`. 250 ms is therefore the shipped opinion of the lowest hold still worth rendering; there is no engine value between 0 and 250. [DERIVED] [18]
- **Ceiling ≈ 2.5 s per reel**, at which point a 3-reel anticipation adds 7.5 s to a round whose non-anticipated baseline is 1.96 s (§3.4) — a 4.8× round-time inflation. [DERIVED]

I have no perception-research citation for either bound and am not claiming one; both are engine-shipped values and arithmetic, not psychophysics.

### 2.6 Bounce / settle on the anticipated stop [MEASURED] [21][3]

| Engine | Overshoot | Ease | Duration |
|---|---|---|---|
| pixi-reels NORMAL | 56 px = **0.40 cell** @140 px symbol | `power1.out` both legs, equal halves | 600 ms total → **300 ms out + 300 ms back** [DERIVED] |
| pixi-reels TURBO | 42 px = 0.30 cell | `power1.out` | 200 ms → 100 + 100 |
| pixi-reels SUPER_TURBO | 14 px = 0.10 cell | `power1.out` | 120 ms → 60 + 60 |
| Stake `lines` normal | `0.3 × 120` = **36 px = 0.30 cell** | `sineOut` | `36 ÷ 0.15` = **240 ms** [DERIVED] |
| Stake `lines` fast | `0.05 × 120` = 6 px = 0.05 cell | `sineOut` | `6 ÷ 0.15` = 40 ms [DERIVED] |
| Stake `cluster` normal | `0.5 × 80` = 40 px = **0.50 cell** | — | `40 ÷ 0.15` = 267 ms [DERIVED] |

Consensus: **overshoot 0.30–0.40 cell, settle 240–300 ms, ease-out on both legs.** Stake also uses `backIn` on the pre-spin (the "step-back" wind-up) and `linear` during the constant-speed body. [MEASURED] [3]

---

## 3. Multi-reel anticipation, escalation and "double anticipation"

### 3.1 How many reels can be anticipated in a row

| Layout | Trigger | Max anticipated reels | Occurs when |
|---|---|---|---|
| 5-reel, 3-scatter | 3 | **3** (reels 3,4,5) | scatters on reels 1+2 |
| 5-reel, 2-scatter retrigger (free spins) | 2 | **4** (reels 2–5) | scatter on reel 1 |
| 6-reel Megaways-style, 4-scatter | 4 | **3** (reels 4,5,6) | scatters on 1,2,3 |
| 7×7 cluster / scatter-pays | N | up to `numReels − firstScatterReel` | — |

### 3.2 Stagger between anticipated reels [MEASURED] [22][27]

`setAnticipation(reelIndices: number[], options?: AnticipationStagger | AnticipationOptions)`

| `stagger` value | Behaviour |
|---|---|
| `0` (default) | all teased reels begin slowing **simultaneously** — reads as one long dead pause, avoid |
| `number` | teased reel at order `k` starts `k × value` ms after the first. Docs' worked example: **`setAnticipation([2, 3, 4], 450)`** |
| `number[]` | explicit per-order offsets in ms |
| `'sequential'` | each reel waits until the previous one has **fully landed** — this is what "rolling / double anticipation" reads as in modern releases |

`450` in the worked example is not arbitrary: it equals `anticipationDelay`, so each reel's tease begins exactly as the previous one's hold ends. **Set `stagger = anticipationDelay` as the default.** [DERIVED]

### 3.3 Recommended escalation ramp (build target)

Because both reference engines ship flat escalation, this is the ramp to author. The engine linearly interpolates `from`→`to` and `holdFrom`→`holdTo` across however many reels actually tease [MEASURED API] [19] — so **the per-order values are a function of the tease count, not a fixed table.** Authoring one fixed 4-row table is the mistake that makes a 2-reel tease and a 4-reel tease sound identical.

Two endpoint pairs, and the values they interpolate to [DERIVED from the measured defaults, ordinal `a = anticipation[reelIdx]` per §1.1]:

**3 anticipated reels — base-game maximum.** `slowdown: { from: 0.40, to: 0.22, holdFrom: 1.0, holdTo: 1.9 }`

| `a` | `speedMultiplier` | Hold ms | Glow alpha | Audio layer | Pitch offset |
|---|---|---|---|---|---|
| 1 | 0.40 | 450 | 0.55 | riser L1 only | 0 st |
| 2 | 0.31 | 653 | 0.78 | + L2 percussion | +3.51 st |
| 3 | 0.22 | 855 | 1.00 | + L3 siren, sub layer | +7.02 st |

**4 anticipated reels — free-spin retrigger maximum.** `slowdown: { from: 0.40, to: 0.18, holdFrom: 1.0, holdTo: 2.2 }`

| `a` | `speedMultiplier` | Hold ms | Glow alpha | Audio layer | Pitch offset |
|---|---|---|---|---|---|
| 1 | 0.40 | 450 | 0.55 | riser L1 only | 0 st |
| 2 | 0.33 | 630 | 0.70 | + L2 percussion | +2.34 st |
| 3 | 0.25 | 810 | 0.85 | + L3 siren, sub layer | +4.68 st |
| 4 | 0.18 | 990 | 1.00 + screen shake | full stack | +7.02 st |

Pitch offsets are **not** independently chosen — they are `order / (total − 1) × 7.02 st`, the measured pixi-reels ramp driver [26] evaluated at the measured `playbackRate` span of 1.00→1.50 (§8.2). This is why the two tables differ: same formula, different `total`. [DERIVED]

Screen shake on order 4 [ESTIMATE]: **6 px** peak amplitude, **180 ms**, exponential decay, vertical only — sized to stay under the 0.40-cell (56 px) bounce so it reads as tension rather than as a landing artefact.

### 3.4 Total round-time cost [DERIVED]

5-reel NORMAL profile, 140 px symbols, `spinDelay 100`, `stopDelay 140`, `minimumSpinTime 500`, `accelerationDuration 300`, `bounceDuration 600`:

| Case | Approx. reel-phase duration |
|---|---|
| No anticipation | `300 (accel) + 500 (min spin) + 4 × 140 (stop stagger) + 600 (bounce)` ≈ **1 960 ms** |
| 1 anticipated reel | + `450 + ~250` crawl-in ≈ **2 660 ms** |
| 2 anticipated, stagger 450 | + `2 × 450 + 450 stagger + ~500` ≈ **3 810 ms** |
| 3 anticipated, `'sequential'` | ≈ **5 100–5 600 ms** |

UKGC RTS 14D requires a **minimum 2.5 s** from game start to next-cycle availability [MEASURED] [32] — a non-anticipated NORMAL round at 1.96 s already needs ~540 ms of pad, so the anticipation budget is free headroom in UK-facing builds, not a cost.

---

## 4. Marquee / reel-frame lighting

### 4.1 When it lights: **before the stop, on deceleration onset — never on the stop**

| Engine | Signal | Fires when |
|---|---|---|
| pixi-reels | `anticipation:reel` `{ reelIndex, order, total }` | when that reel **begins decelerating**, and only for reels that actually tease. `spin:stopping` fires for *all* reels and is explicitly documented as the wrong hook. [MEASURED] [26][27] |
| pixi-reels | `anticipation:reelEnd` `{ reelIndex }` | end of tease → kill glow/sound |
| Stake web-sdk | `reelState.anticipating = true` is set on reel `n+1` in the `onSpinFinishing` callback of reel `n` | i.e. the glow on the next reel starts **as the previous reel is stopping**, not when the anticipated reel itself stops [MEASURED] [4] |

Payload note: `order / (total − 1)` is documented as the normalised 0→1 ramp driver "without re-deriving anything" — use it for both glow intensity and audio pitch. [MEASURED] [26]

### 4.2 Two distinct lighting objects

| Object | Scope | Stake asset | Animation states | Size |
|---|---|---|---|---|
| **Anticipation column glow** | one reel column | `spines/anticipation/` | `anticipation_intro` (once) → `anticipation_loop` (loop) → `anticipation_out` (once, on stop, then `oncomplete`) [MEASURED] [5][7] | `lines`: **W = 0.56 × SYMBOL_SIZE, H = 1.6 × SYMBOL_SIZE** (67 × 192 px). `cluster` (7 rows): **W = 0.56 × 80 = 44.8 px, H = 3.7 × 80 = 296 px**, y offset `−0.06 × SYMBOL_SIZE` [MEASURED] [5][7] |
| **Board frame / marquee glow** | whole board | `spines/reelhouse/reelhouse_glow` | `reelhouse_glow_start` (once) → `reelhouse_glow_idle` (loop) → `reelhouse_glow_exit` [MEASURED] [8] | atlas page **1913 × 977 @ scale 0.8**; `REEL_GLOW` region **1074 × 934**, `WW_Reelhouse-alpha` mask **977 × 838** rotated 90°, `Red-Particle-1` **18 × 18** [MEASURED] [9] |

Board-frame glow is driven by emitter events `boardFrameGlowShow` / `boardFrameGlowHide`, raised from **feature events** (`freeSpinTrigger`) — i.e. the whole-board marquee is a *resolution* state, the per-column glow is an *anticipation* state. Keep them separate. [MEASURED] [8][10-cluster handler]

Column-glow atlas contents (`anticipation.atlas`, page **1140 × 1036 @ 0.5**) show the layer recipe [MEASURED] [10]:

| Layer group | Regions | Size (px) |
|---|---|---|
| Vertical frame bars | `frame` 172×816, `frame1` 172×172, `frame2` 172×334, `frame3` 172×495, `frame4` 172×656 | staged heights = one bar per row-count, so the same rig serves 1–4 row spans |
| Core glow | `glow3` 174×590 | |
| Payframe | `payframe` 371×371, `payframe_particles` 157×156 | |
| Radials | `radial1` 170×171, `radial2` 107×231 | |
| Motes / debris | `dust1`–`dust4` (101×477 … 55×240), `rock1`–`rock8` (26×29 … 151×162) | |
| Sparks | `sparks_a` 186×368, `sparks_b` 143×236 | |

**Do not derive cell coverage from atlas region sizes.** An earlier revision of this document read the `frame` region's 172 px width against the `lines` 120 px symbol and concluded the glow overhangs the column at 1.43× cell width. That derivation is wrong twice over: (a) `anticipation.atlas` is the **cluster** app's asset, whose `SYMBOL_SIZE` is 80, not 120; (b) the atlas header declares `scale: 0.5`, so region dimensions are export-scaled source art, not render dimensions. Rendered size is set by the Spine skeleton scale and the component's width/height props — **`0.56 × SYMBOL_SIZE` wide**, per §4.2 — which is *narrower* than the cell, not wider. The atlas table above is a layer inventory only; the sole render-size authority is the 0.56 / 1.6 / 3.7 / −0.06 set. [MEASURED] [5][7]

### 4.3 Chase, pulse and colour ramp

Hard numbers here are thin. What is measured — all of it from **US9047740B2, a 2010-priority land-based cabinet patent [STALE — transfer with care]** [36]:

| Value | Verbatim | Tag |
|---|---|---|
| Colour is **positional, not a ramp** — white = idle baseline, red = the reel already showing the qualifying symbol, green = the reels still to resolve | "the reels may initially be illuminated by white colored lights" · "the third or middle reel 110 is illuminated red" · "one or more remaining reels 110 may be illuminated with a different color, such as a green color illumination" | [MEASURED] [36] |
| Intensity floor/ceiling **10 % → 100 %**, fade-in from 10 % | "backlit with dim (such as 10% illumination) white lighting and front lit with full (for example, 100% illumination) white lighting" · "low level (for example, 10% intensity) green or red color light illumination" · "high intensity (full 100% intensity)" | [MEASURED] [36] |
| Per-cluster state dwell **20 ms** in a light-chase state machine | "each cluster may be set to pause for a selected interval, such as twenty milliseconds, in each active state" | [MEASURED] [36] |
| Intensity escalates with qualifying reel count | "as two or more reels 110 display a potentially high reward outcome, the light, color and sound may increase in intensity for those reels" | [MEASURED] [36] |

> Correction note: earlier revisions described this as a "colour ramp white → green → red, escalating with each additional matching reel." That inverts the mechanic. In the patent, red and green are **simultaneous and semantic** — red marks what has already landed, green marks what is still live. Escalation is carried by *intensity*, not by hue progression. A build that cycles a single column white→green→red over time is not implementing this patent's scheme.

Derived / recommended build values:

| Parameter | Value | Basis |
|---|---|---|
| Pulse period | **450 ms** (one full pulse per anticipation hold; 2.22 Hz) | [DERIVED] — locks glow phase to `anticipationDelay` so the glow always completes exactly one cycle per reel [18] |
| Pulse depth (alpha floor → 1.00) | order 1 **0.55 → 1.00**, order 2 **0.78 → 1.00**, order 3 flat **1.00** | [ESTIMATE] — floors taken from the §3.3 interpolated glow-alpha column so the pulse minimum and the static intensity are the same number |
| Chase state dwell | **20 ms** per element → **50 elements/s** | [MEASURED] [36] |
| Chase element pitch | **32 px** | [ESTIMATE] |
| Chase lap speed | **1 600 px/s** = 32 px ÷ 20 ms | [DERIVED] from the measured dwell × the estimated pitch [36] |
| Chase lap time, 5×3 board | perimeter = `2 × (5 + 3) × SYMBOL_SIZE`. @120 px → 1 920 px → **1.20 s/lap** (0.83 Hz). @140 px → 2 240 px → **1.40 s/lap** (0.71 Hz) | [DERIVED] — quote lap *time*, not px/s; px/s does not survive a symbol-size change |
| Colour ramp (digital, 2021+ convention) | order 1 `#FFD24A` amber → order 2 `#FF7A1A` orange → order 3 `#FF2D2D` red, with a `#FFFFFF` 60 ms strobe on the actual scatter land | [ESTIMATE] — **this is a hue-over-time ramp and deliberately does not implement US9047740's positional red/green scheme.** It is a modern-web convention with no measured source. Do not cite [36] for it |
| Glow persistence after resolution — **hit** | glow holds through `anticipation_out`, then board frame `reelhouse_glow_start` takes over; frame idle loops for the full feature-intro duration | [MEASURED] pattern [8] |
| Glow persistence after resolution — **miss** | `anticipation_out` only; documented as **no cancellation logic needed** — "the reel just lands normally"; kill glow/sound on `spin:reelLanded` | [MEASURED] [27 antic-009] |
| Glow-out duration | **200–320 ms** (matched to the 240–300 ms settle, §2.6) | [ESTIMATE] |

**Persistence rule that matters legally:** on a miss the glow must decay, not celebrate. RTS 14F: "The gambling system must not celebrate a return which is less than or equal to the total stake gambled"; the guidance defines celebrate as "auditory or visual effects that are associated with a win". A frame flash that fires on a losing anticipation resolve is a 14F breach in UK markets. [MEASURED] [32][33]

---

## 5. Teaser mechanics

### 5.1 The three teaser types and their measured parameters

| Teaser | How it is produced | Distance | Duration | Tag |
|---|---|---|---|---|
| **Overshoot-and-settle** ("almost frame") | prefill the teased symbol into `bufferStart` so it scrolls into view on the slowed reel, then settles back out | 1.0 cell in, settles by the profile overshoot: **0.30–0.40 cell** | in: `1 cell ÷ 540 px/s` = **259 ms** @140 px; settle: **300 ms** (`power1.out`) | [MEASURED mechanism] [27 antic-006], [DERIVED numbers] |
| **Land-then-dim** | symbol lands normally, then non-participating symbols are dimmed by the win presenter | alpha **1.00 → 0.35** | `WinPresenter` `stagger` 0 ms default; **`cycleGap` 400 ms** between successive wins; `cycles` 1 | [MEASURED] [24] |
| **Nudge / partial land** | symbol lands straddling the cell boundary and is nudged to a full cell (Nolimit City xNudge family) | 1 whole cell per nudge step; caps are **×4** for a standard xNudge wild and **×8** for Super xNudge, which "can land on reels 3 and 4 spanning 2 reels" [MEASURED] [41]. **+1 per nudge step is [DERIVED], not stated** — the vendor publishes only the caps; +1/step is the increment consistent with a wild nudging to fill the reel and topping out at ×4 | per-step nudge: **150–220 ms** [ESTIMATE] | caps [MEASURED] [41]; per-step increment [DERIVED]; ms [ESTIMATE] |

Nudge sub-parameters to build (all [ESTIMATE] unless noted, calibrated against the measured bounce values in §2.6):

| Parameter | Value |
|---|---|
| `nudgeStepCellFraction` | 1.0 (a nudge always resolves to a whole cell) |
| `nudgePartialLandOffsetCellFraction` | 0.35–0.5 (how far off-grid the symbol first lands) |
| `nudgeStepDurationMs` | 180 |
| `nudgeStepEase` | `power2.out` |
| `nudgeInterStepGapMs` | 120 |
| `nudgeMultiplierPopScale` | 1.15 overshoot, 140 ms, `back.out(1.7)` |

### 5.2 Near-miss teaser (scatter just off the payline) — how it is *legitimately* produced

The pixi-reels near-miss recipe is instructive because it is honest about the mechanism [MEASURED] [29][27 antic-003]:

```
reelSet.spin();
setTimeout(() => reelSet.setAnticipation([4]), 220);   // 220 ms after spin start
reelSet.setResult(GRID);                                // scatters on reels 0 and 2, reel 4 = A,B,C
```
Numeric values in that recipe: 5 reels, 3 visible cells, symbol 78 × 78 px, board height 300 px, **220 ms** delay before `setAnticipation`, `anticipationDelay` overridden to **2 000 ms** in the teaching demo with the explicit comment that the shipped default of **450 ms** is the gameplay-tuned value and 2 000 ms exists only because 450 "reads as a blink in a teaching context." [MEASURED] [28][29]

The "scatter just above the line" appearance comes from placing the teased symbol in `bufferStart` — the **buffer/padding row**. Critically, in a compliant build that padding symbol is not chosen: it is whatever sits adjacent to the RNG-selected stop index on the strip. See §6.2.

### 5.3 Fake-out frequency budget — derive it, don't set it

A fake-out (anticipation that does not convert) is **not a tunable**. It falls out of the scatter density. Model: at most one scatter per reel, per-reel probability `p`, 5 reels, 3-scatter trigger, anticipation threshold 2.

- P(anticipation) = Σ over `k ∈ {2,3,4}` of P(2nd scatter lands on reel `k`)
- P(trigger) = P(X ≥ 3), X ~ Binomial(5, p)

Closed forms — `P(anticipation) = p²·[1 + 2(1−p) + 3(1−p)²]`, since the 2nd scatter first appearing on reel `k` has probability `(k−1)·p²·(1−p)^(k−2)` and anticipation requires `k ≤ 4`.

| `p` (scatter/reel) | Anticipation rate | Anticipation as 1-in-N | Trigger rate | Trigger 1-in-N | **Conversion** (trigger ÷ anticipation) | **Fake-out rate** |
|---|---|---|---|---|---|---|
| 0.06 | 0.01991 | 1 in 50.2 | 0.00197 | 1 in 508 | 9.9 % | **90.1 %** |
| 0.08 | 0.03443 | 1 in 29.1 | 0.00453 | 1 in 221 | 13.1 % | **86.9 %** |
| 0.10 | 0.05230 | 1 in 19.1 | 0.00856 | 1 in 117 | 16.4 % | **83.6 %** |
| 0.12 | 0.07320 | 1 in 13.7 | 0.01432 | 1 in 70 | 19.6 % | **80.4 %** |
| 0.15 | 0.10952 | 1 in 9.1 | 0.02661 | 1 in 38 | 24.3 % | **75.7 %** |

All [DERIVED] from the trigger law in §1.1.

> Correction note: the `p = 0.06` and `p = 0.15` rows were wrong in earlier revisions (0.0198/0.00189/9.5 % and 0.1116/23.8 % respectively). The `p = 0.15` anticipation rate had been computed as 0.1116 where the closed form gives 0.10952 — a 1.9 % overstatement that propagated into the conversion column. Rows 0.08–0.12 recompute correctly and are unchanged.

Design reading — **the band below is [ESTIMATE], a design judgement with no measured backing.** No published study maps anticipation-animation frequency to player response; see GAPS. The *rates* it refers to are [DERIVED] and exact; only the verdict attached to each is a guess.

| Anticipation rate | Corresponding `p` | Anticipations per 100 spins | Feel [ESTIMATE] |
|---|---|---|---|
| slower than 1 in 45 | `p` < 0.064 | < 2.2 | flat — the tease never becomes part of the game's rhythm |
| **1 in 15 – 1 in 30** | **`p` ≈ 0.079 – 0.114** | **3.3 – 6.7** | **target band.** 13–18 % of them pay off |
| faster than 1 in 10 | `p` > 0.143 | > 10 | desensitising; the tease stops carrying information |

Time cost at the target band (`p = 0.10`), computed as an exact expectation over the anticipated-reel-count distribution rather than by multiplying a mean [DERIVED]:

| First-scatter reel `k` | P(k) | Anticipated reels | Added ms vs the 1 960 ms baseline (§3.4) | Contribution |
|---|---|---|---|---|
| 4 | 0.0243 | 1 | 700 | 17.0 ms |
| 3 | 0.0180 | 2 | 1 850 | 33.3 ms |
| 2 | 0.0100 | 3 | 3 390 (`'sequential'`) | 33.9 ms |
| — | 0.9477 | 0 | 0 | 0 |

Expected added time = **84.2 ms per spin** = **8.42 s per 100 spins** = **+3.4 %** on a 2.5 s base cycle. With `stagger: 450` instead of `'sequential'` on the 3-reel case the figure falls to ~8.0 s / +3.2 %.

Mean anticipated reels *given* an anticipation = `0.0903 / 0.0523` = **1.73**, not the 1.9 an earlier revision used; the naive `rate × mean × 700 ms` shortcut also understated the cost because the per-reel marginal is not constant (700 ms for one reel, 925 ms/reel for two, 1 130 ms/reel for three sequential).

That is the entire budget. If anticipation costs more than ~5 % of session time, either the rate or the hold is too high.

**The honest lever is `p` and the trigger table, not the presentation.** Raising `p` to make the tease fire more often also raises the trigger rate — the two are locked together by the same binomial. Anything that decouples them (e.g. an extra scatter placed on the padding row that cannot pay) is exactly what RTS 7C, GLI-11 and Nevada 14.040 prohibit.

---

## 6. Near-miss: the legal line and the compliant architecture

### 6.1 The three governing texts

| Jurisdiction / standard | Clause | Verbatim requirement |
|---|---|---|
| UKGC RTS (in force 31 Oct 2021) | **RTS 7C** | "Game designs or features that may reasonably be expected to mislead the customer about the likelihood of particular results occurring are not permitted, including **substituting losing events with near-miss losing events** and simulations of real devices that do not simulate the real probabilities of the device." [MEASURED] [31] |
| UKGC RTS implementation guidance 7C | — | "Games may not falsely display near-miss results, that is, **the event may not substitute one losing outcome with a different losing outcome**." [MEASURED] [31] |
| GLI-11 v3.0 | "No Near Miss" | "After selection of the game outcome, the gaming device shall **not make a variable secondary decision** which affects the result shown to the player." Worked example: the RNG chooses a loser; "the game shall not substitute a particular type of loser to show to the player." [MEASURED] [34] |
| Nevada Reg 14.040 | — | after outcome selection, no variable secondary decision affecting the displayed result. 1989 NGC ruling: algorithms that produce a high number of near-misses **on the payline** are unacceptable; **virtual-reel mapping producing near-misses above/below the payline is acceptable.** [MEASURED] [35] |

### 6.2 The compliant architecture — one decision, slow reveal

```
RNG  ──► per-reel stop index on the strip  ──►  board[][] + paddingPositions[][]
                                                        │
                                                        ├──► anticipation[] = f(board)   ← PURE FUNCTION of the final board
                                                        │
                                                        └──► reveal order = FIXED permutation of reel indices
```

Five invariants. Break any one and you are outside RTS 7C / GLI-11 / Reg 14:

1. **One decision per reel.** The RNG selects a stop position "with uniform probability across each reel strip's length"; everything visible — the 3 (or 7) on-screen symbols *and* the padding rows above/below — is read off the strip at that index. There is no second draw for "what shows just above the line." [MEASURED] [14]
2. **Anticipation is computed, not chosen.** `board.py` runs *after* the board exists and only reads it. `anticipationForScatters(grid, …)` takes the same grid you already passed to `setResult()`. Neither can influence the outcome because both run downstream of it. [MEASURED] [13][23]
3. **The whole board ships in one payload.** The reveal event carries `board`, `paddingPositions`, `gameType` and `anticipation` together. The client is a renderer, not a decision-maker. [MEASURED] [15][17]
4. **Reveal order is a fixed permutation.** Left-to-right in both reference engines. Non-standard orders (outside-in, right-to-left in a reversed-reel game via `direction('reverse')`) are fine — *provided the order is a constant of the game, never a function of this round's result.* The moment `revealOrder = g(outcome)` you have introduced a variable secondary decision. [MEASURED mechanism] [4][22]
5. **Padding symbols are excluded from the trigger count** but included in the render. A scatter in `paddingPositions` is visible and creates the "one row short" picture; it cannot count toward a trigger, and it was never separately selected. This is precisely the Nevada-permitted virtual-reel case. [MEASURED] [23][35]

### 6.3 UK-specific presentation constraints [MEASURED] [32]

| Requirement | Value | Build consequence |
|---|---|---|
| RTS 14D | **min 2.5 s** from game start until next cycle can commence; player must release and re-engage the control | anticipation is free headroom, not overhead |
| RTS 14E | "The gambling system must not permit a customer to reduce the time until the result is presented" — turbo and slam stop prohibited | **`SUPER_TURBO` and `slamStop()` must be disabled in UK builds.** `skip()` / `speed:changed` must be gated by jurisdiction. Applies to the whole system, excluding bonus rounds that take no further stake |
| RTS 14F | must not celebrate a return ≤ total stake | anticipation glow/audio must resolve **neutrally** on a miss and on any sub-stake win |
| RTS 14C | no functionality facilitating simultaneous play of multiple games | — |
| RTS 14G | min **5 s** cycle for non-slot casino games | — |
| Consultation data point | "**61%** of public respondents either agreed or strongly agreed that audio and visual events representative of a win above total stake should not be associated with wins below or equal to stake"; **15 (32 %)** of the public were against; **22 operators** disagreed or strongly disagreed vs **17** in favour; "**Seven operators** estimated an implementation timeframe in excess of **12 months**" [MEASURED] [33] | budget the flag from day one, not as a retrofit |

### 6.4 Anti-patterns — do not ship these

| Anti-pattern | Which clause it breaks |
|---|---|
| Choosing the padding symbol independently of the stop index so a scatter "happens" to sit one row off | GLI-11 No Near Miss; Nevada 14.040; RTS 7C |
| Re-ordering the reveal so the two scatters land first regardless of which reels they occupy | GLI-11 secondary decision |
| Weighting the strip so the scatter is over-represented in padding rows relative to visible rows | RTS 7C ("substituting losing events with near-miss losing events") |
| Firing the anticipation tease on a board with no possible completion, "for pacing" | RTS 7C — misleads about likelihood |
| Frame flash / win stinger when anticipation misses | RTS 14F |
| Player-skippable anticipation in a UK build | RTS 14E |

---

## 7. Anticipation for non-scatter features

| Feature | Trigger predicate | Reference | Tag |
|---|---|---|---|
| **Hold & Win / respin** | `anticipateWhen(({ locked, capacity }) => capacity - locked === 1)` — tease every still-spinning cell when exactly one unlocked cell remains | pixi-reels builder; Hold & Win cells are independent mini-reels so the built-in phase runs on them unchanged | [MEASURED] [27 antic-007, antic-011] |
| **Collect / cash-collect symbols** | tease remaining reels once ≥1 collect symbol is on board **and** ≥1 cash symbol is on board (or vice versa) | same `anticipateWhen` shape, predicate over the final grid | [ESTIMATE] |
| **Multiplier symbols** | tease when the running product would cross a win-tier boundary — e.g. current win × pending multiplier ≥ big-win threshold | requires win-tier thresholds; see §8 | [ESTIMATE] |
| **Bonus wheel / pointer** | slow the wheel by the same 0.3× multiplier when the pointer enters the arc containing the top prize; hold `anticipationDelay` | direct transfer of `AnticipationPhase` | [ESTIMATE] |
| **Free-spin retrigger** | `anticipation_triggers['freegame'] = 1` — a single scatter arms it | Stake `game_config.py` | [MEASURED] [16] |
| **Wild expansion / xNudge** | tease the reel carrying a partially-landed nudge wild before the nudge resolves | Nolimit City family | [OBSERVED] [41] |

Generalised predicate to implement once:

> Anticipate reel `r` iff the set of outcomes reachable from the current partial reveal still contains at least one outcome in a **higher presentation tier** than the best outcome reachable if reel `r` were blank. Evaluate against the already-final board; the predicate is a display filter, never a selector.

### 7.1 Supporting motion values for the non-scatter cases

These back the `holdAndWin*`, `pinMigration*` and `cascade*` keys in the build block. **All [ESTIMATE]** — no engine in this document publishes them; they are authored to sit inside the measured envelopes (§2.1 `accelerationDuration` 300 ms, `bounceDuration` 600 ms) so they read as the same hand.

| Parameter | Value | Note |
|---|---|---|
| Hold & Win tease slow factor | 0.3× | reuses the measured `AnticipationPhase` default (§2.2) |
| Hold & Win tease hold | 600 ms | between the 450 ms NORMAL hold and the 900 ms upper band of §10 |
| Pin/coin migration to its landing cell | 200 ms, `power2.out` | |
| Cascade — losing symbols fall out | 300 ms, `sine.in`, 0 ms per-cell stagger | gravity reads as ease-in |
| Cascade — replacements drop in | 600 ms, `power2.out`, 60 ms per-cell stagger | matches `bounceDuration` 600 ms |
| Buffer symbols per side | 1 | the one non-estimate here: `bufferSymbols: 1` is confirmed from the pixi-reels builder docs [MEASURED] [38] |

---

## 8. Audio and its sync to the visual

### 8.1 Measured audio architecture

| Element | Value | Source | Tag |
|---|---|---|---|
| Anticipation one-shot | `sfx_anticipation_start` | Stake `sound.ts` | [MEASURED] [11] |
| Anticipation loop | `sfx_anticipation` (looped) | Stake | [MEASURED] [11] |
| Loop fade-in | **1 000 ms** | Stake `Anticipations.svelte` — "fades audio in over one second" | [MEASURED] [6] |
| Loop stop | on `anticipating → false` (i.e. reel stopped) | Stake | [MEASURED] [6] |
| Reel-stop SFX | **5 variants**, `reelstop_1..5` | Stake `sound.ts` | [MEASURED] [11] |
| Scatter-stop SFX | **5 variants**, `scatter_1..5` — one per cumulative scatter count, the classic ascending scatter ladder | Stake `sound.ts` | [MEASURED] [11] |
| Win-tier SFX | `sfx_winlevel_small`, `_standard`, `_substantial`, `_nice`, `_end`, `sfx_bigwin_coinloop` | Stake `sound.ts` | [MEASURED] [11] |
| Win-tier BGM | `bgm_winlevel_big`, `_superwin`, `_mega`, `_epic`, `_max` (5 tiers) | Stake | [MEASURED] [11] |
| Pitch-ramp driver | `order / (total − 1)` from the `anticipation:reel` payload — "drives a pitch ramp without re-deriving anything" | pixi-reels events doc | [MEASURED] [26] |
| Riser start | "Start or raise it when you call `setAnticipation`; drive the layers from your audio engine" | pixi-reels FAQ audio-003 | [MEASURED] [30] |
| Count-up pitch | ramp `playbackRate` as the total climbs | pixi-reels FAQ audio-005 | [MEASURED] [30] |
| Music duck | duck on `win:start` (roll-up begin) | pixi-reels FAQ audio-004 | [MEASURED] [30] |
| Per-reel stop hook | `spin:reelLanded` (or `spin:stopping`) | pixi-reels FAQ audio-001 | [MEASURED] [30] |
| Per-cell hook | `cell:landed` / `coin:locked` fire in stagger order | pixi-reels FAQ audio-002 | [MEASURED] [30] |

### 8.2 Derived audio spec

| Parameter | Value | Basis |
|---|---|---|
| Riser fade-in | **1 000 ms**, linear | [MEASURED] [6] |
| Riser fade-out on miss | **250 ms** (fits inside the 240–300 ms settle) | [DERIVED] from §2.6 |
| Pitch ramp range | `playbackRate 1.00 → 1.50` across the tease order = **+7.02 semitones** (`12·log₂1.5`) | [DERIVED] from [26] |
| Per-reel pitch step, 3 anticipated reels | +0, +3.5, +7.0 st | [DERIVED] |
| Scatter-stop ladder | 5 assets ascending; if authored by transposition, **+2 st per step** = `playbackRate` 1.000 / 1.122 / 1.260 / 1.414 / 1.587 | [DERIVED] from [11] |
| Riser layer count | 3 (sustained tone, percussion pulse, noise sweep) | [ESTIMATE] |
| Filter sweep | LPF cutoff **400 Hz → 8 000 Hz** over the tease hold, exponential | [ESTIMATE] |
| Sub-layer | 45–60 Hz sine, entering only on anticipation order ≥ 2 | [ESTIMATE] |
| Riser body band | 250–2 000 Hz (the range that survives phone speakers) | [OBSERVED] [43-adjacent] |
| Duck depth on roll-up | −6 dB on BGM, 120 ms attack, 400 ms release | [ESTIMATE] |
| Anticipation loop bar length | must equal `anticipationDelay` so the loop point lands on the reel stop → **450 ms** loop, or 900 ms loop at 2 reel-holds | [DERIVED] from [18] |

### 8.3 Sync contract (the part that usually breaks)

| Visual moment | Audio moment | Offset |
|---|---|---|
| previous reel `onSpinFinishing` → next reel `anticipating = true` | `sfx_anticipation_start` one-shot | **0 ms** |
| glow `anticipation_intro` begins | `sfx_anticipation` loop begins, fading 0 → 1 over 1 000 ms | **0 ms**, fade 1 000 ms |
| glow `anticipation_loop` | loop sustains, `playbackRate` steps per anticipation order | on order change |
| reel enters StopPhase (`preserveSpeed`) | filter sweep opens to full | ~**−300 ms** before land |
| symbol crosses the payline row | `scatter_n` or `reelstop_n` one-shot | **0 ms** — trigger on the crossing, **not** on tween completion |
| overshoot peak | nothing | — |
| settle complete (240–300 ms later) | riser tail ends | **+250 ms** |
| resolve = HIT | `boardFrameGlowShow` + trigger stinger | **+160 ms** beat after the land [ESTIMATE] |
| resolve = MISS | riser fades out over 250 ms, **no stinger** (RTS 14F) | — |

`timeScale` note: Stake's anticipation spine is driven by `stateBetDerived.timeScale()`, so the whole visual scales with turbo. **Audio does not automatically follow a timescale** — pitch-shifting a riser by the turbo factor is what makes turbo sound broken. Author a separate short riser for the turbo profile instead. [MEASURED mechanism] [5], [ESTIMATE advice]

---

## 9. Payoff / release timing when anticipation resolves

### 9.1 Win-tier presentation durations (Stake `winLevelMap.ts`) [MEASURED] [12]

| Level | Alias | Class | Presentation duration |
|---|---|---|---|
| 1 | zero | small | **0 s** |
| 2 | standard | small | **0.6 s** |
| 3 | small | small | **1.0 s** |
| 4 | nice | medium | **1.5 s** |
| 5 | substantial | medium | **2.0 s** |
| 6 | big | big | **6 s** |
| 7 | superwin | big | **18 s** |
| 8 | mega | big | **20 s** |
| 9 | epic | big | **26 s** |
| 10 | max | big | **32 s** |

Levels 1–5 carry no BGM/animation stack; levels 6–10 add win BGM and the coin loop. The **6 s → 18 s** jump between level 6 and 7 is the real "big win" boundary. [MEASURED] [12]

Supporting values: `WinPresenter` `cycleGap` **400 ms** between successive wins, `cycles` **1**, `dimLosers.alpha` **0.35**, `stagger` **0 ms** default [MEASURED] [24]. Slotplate holds a completed win **1 500 ms** before returning to idle [MEASURED] [39]. Amount fields are transmitted **× 100** (integer minor units) throughout the Stake event stream [MEASURED] [17].

### 9.2 Release timing, both branches

| Branch | Sequence | Timing |
|---|---|---|
| **HIT** | `anticipation_out` (glow burst) → scatter land SFX → **beat** → `boardFrameGlowShow` (`reelhouse_glow_start` → `_idle` loop) → feature intro / free-spin intro | glow-out **300 ms**; beat **160 ms** [ESTIMATE]; frame idle loops for the full intro; level-6+ presentation 6–32 s [MEASURED] [12] |
| **MISS** | `anticipation_out` → reel lands with normal bounce (0.30–0.40 cell, 240–300 ms) → glow decays → **nothing else** | total ~550 ms from land to idle [DERIVED]. Explicitly documented: no cancellation logic — "the reel just lands normally"; kill glow/sound on `spin:reelLanded` [MEASURED] [27 antic-009] |
| **MISS with a sub-stake line win** | as MISS, plus the line highlight, **but no win stinger** | RTS 14F — visual/auditory win-associated effects prohibited for returns ≤ stake; a brief neutral result sound is permitted [MEASURED] [32][33] |

The asymmetry is the point: **the hit gets an added 160 ms beat before the payoff; the miss gets zero.**

---

## 10. Provider / engine comparison table

Rows 1–5 are read from source. Rows 6–10 are conventions inferred from published mechanics and gameplay descriptions — treat the numbers as starting points, not facts.

| Provider / engine | Game / profile | Anticipation trigger | Slow factor | Hold ms | Visual treatment | Audio treatment | Tag |
|---|---|---|---|---|---|---|---|
| **Stake Engine** (open source) | `apps/lines` 5×3 | `anticipation_triggers.basegame = 2` scatters; array `[0,0,1,2,3]` | **8.33×** longer travel (padding 10 vs 1.2 × reelLength) | **≈1 056 ms** added per reel @3 px/ms, 120 px symbol | per-reel spine `anticipation_intro/loop/out`, 0.56 W × 1.6 H × SYMBOL_SIZE; board frame `reelhouse_glow_start/idle/exit` on trigger | `sfx_anticipation_start` + `sfx_anticipation` loop, **1 000 ms** fade-in; `scatter_1..5` ladder | [MEASURED] [1][3][4][5][6][8][11][13][16] |
| **Stake Engine** | `apps/cluster` 7×7 | same threshold, scatter-pays | **14.4×** (padding 18 vs 1.25) | **≈2 680 ms** @3.5 px/ms, 80 px symbol | column spine 0.56 W × **3.7 H** × SYMBOL_SIZE, y −0.06 | as above | [MEASURED] [2][7] |
| **pixi-reels 2.1.0** | `SpeedPresets.NORMAL` | `anticipationForScatters(grid, {trigger: 2, mode: 'all-remaining'})` | **0.3× speed** (3.33× slower), `StopPhase preserveSpeed:true` | **450 ms** | `anticipation:reel {reelIndex, order, total}` on deceleration onset; `anticipation:reelEnd` on end | pitch ramp from `order/(total−1)`; riser raised on `setAnticipation` | [MEASURED] [18][19][20][22][23][26][27][30] |
| **pixi-reels** | `TURBO` | same | 0.3× | **250 ms** | same | same, shorter | [MEASURED] [18] |
| **pixi-reels** | `SUPER_TURBO` | same | **1.0× (none)** | **0 ms** | tease suppressed unless `duration` explicitly overridden | suppressed | [MEASURED] [18][22] |
| Nolimit City | xNudge / Super xNudge titles (2021+) | partial wild land; nudge resolves | reel dwell extended through the nudge chain | ~180 ms per nudge step ×2–4 steps | wild frame lights per nudge, multiplier badge increments +1 per step; caps **×4** standard and **×8** Super, the latter "spanning 2 reels" on **reels 3 and 4** | ascending pitch per nudge step | caps [MEASURED] [41]; +1/step [DERIVED]; ms and step count [ESTIMATE] |
| Hacksaw Gaming | Flash-frame / swap-scatter titles (2022+) | framed positions + swap scatter | reel slows on the reel that can complete the frame set | 400–700 ms | frame outline strobe on the framed cell, then reveal | short riser + reveal stinger | [ESTIMATE] |
| Pragmatic Play | tumble titles (Sweet Bonanza family, 2022+) | scatter count ≥ trigger−1; tumble grids re-evaluate per cascade | drop-in interval extended | 500–900 ms | full-grid glow + scatter counter pulse | scatter ladder per landed scatter | [OBSERVED] [pattern], values [ESTIMATE] |
| Push Gaming / Thunderkick / Playson | 2021+ catalogue | scatter trigger−1 | 3–5× | 400–800 ms | column glow, board-edge pulse | layered riser; audio is explicitly described by these studios' audio leads as feedback for "those tense near-misses" | [OBSERVED] [43], values [ESTIMATE] |
| Generic Hold & Win (all vendors, 2021+) | respin | `capacity − locked === 1` | 0.3× on remaining cells | 450–900 ms | every unlocked cell glows simultaneously | per-cell land SFX in stagger order (`cell:landed` / `coin:locked`) | [MEASURED predicate] [27], values [ESTIMATE] |

---

## 11. Implementation checklist

1. Compute `anticipation[]` server-side from the final board (`trigger − 1` law). Ship it in the reveal event alongside `board` and `paddingPositions`. [MEASURED] [13][15]
2. Client treats `anticipation[r] > 0` as "tease" and `anticipation[r]` as the **escalation ordinal**. Do not collapse it to a boolean — the reference web client does, and that is why its escalation is flat. [MEASURED] [4], [DERIVED critique]
3. Set the tease on reel `r+1` inside reel `r`'s `onSpinFinishing`, not on reel `r`'s stop event. [MEASURED] [4]
4. Reels at index ≥ `firstAnticipatedReelIndex` get `noStop` — they keep spinning rather than taking their normal stop slot. [MEASURED] [4]
5. `stagger = anticipationDelay` (450 ms) for rolling tension; `'sequential'` for maximum drama on 3+ reels. [MEASURED API] [22]
6. Glow on `anticipation:reel` (deceleration onset), off on `anticipation:reelEnd` / `spin:reelLanded`. Never on `spin:stopping`. [MEASURED] [26][27]
7. Loop the riser at exactly `anticipationDelay` so the loop point lands on the reel stop. [DERIVED]
8. Fire land SFX on the payline crossing, not on tween completion — the overshoot means those are 300 ms apart. [DERIVED] from §2.6
9. Jurisdiction flag: `allowTurbo`, `allowSlamStop`, `celebrateSubStakeWins` all **false** for UK. [MEASURED] [32]
10. Anticipation resolution must be visually and sonically **asymmetric in favour of nothing** — hit gets a beat then a stinger; miss gets a 250 ms decay and silence. [MEASURED] [32][27]

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "antiTriggerRule": "scatterCountLandedSoFar >= (minTriggerCount - 1)",
  "antiTriggerCountBase": 2,
  "antiTriggerCountFreeGame": 1,
  "minTriggerCountBase": 3,
  "minTriggerCountFreeGame": 2,
  "antiArrayEscalates": true,
  "antiArrayExampleFiveReel": [0, 0, 1, 2, 3],
  "antiArrayBySecondScatterReel": {
    "2": [0, 0, 1, 2, 3], "3": [0, 0, 0, 1, 2], "4": [0, 0, 0, 0, 1], "5": [0, 0, 0, 0, 0]
  },
  "antiPaddingSymbolsCountTowardTrigger": false,
  "antiMode": "all-remaining",
  "antiModeAlternatives": ["all-remaining", "scatter-only"],
  "antiMaxConsecutiveReelsBase": 3,
  "antiMaxConsecutiveReelsFreeGame": 4,
  "antiMaxConsecutiveReelsSixReelFourScatter": 3,

  "configRtp": 0.97,
  "configPaylines": 20,
  "freeSpinAwardBase": { "3": 8, "4": 12, "5": 15 },
  "freeSpinAwardFreeGame": { "2": 3, "3": 5, "4": 8, "5": 12 },
  "antiRateFreeGameFormula": "1 - (1 - p)^4",
  "antiRateBaseFormula": "p^2 * (1 + 2*(1-p) + 3*(1-p)^2)",
  "antiRateFreeGameOverBaseRatioByP": {
    "0.06": 11.0, "0.08": 8.2, "0.10": 6.6, "0.12": 5.5, "0.15": 4.4
  },

  "reelCount": 5,
  "rowCount": 3,
  "rowCountPerReel": [3, 3, 3, 3, 3],
  "symbolSizePx": 140,
  "targetFps": 60,

  "spinStartStaggerMs": 100,
  "reelStopStaggerMs": 140,
  "accelerationDurationMs": 300,
  "accelerationEase": "power2.in",
  "decelerationEase": "power2.out",
  "minimumSpinTimeMs": 500,
  "spinSpeedPxPerFrame": 30,
  "spinSpeedPxPerSec": 1800,
  "msPerSymbolNormal": 77.8,
  "symbolsPerSecNormal": 12.86,
  "bounceTunedSymbolSizeRangePx": [120, 200],

  "turboSpinStartStaggerMs": 30,
  "turboReelStopStaggerMs": 0,
  "turboSpinSpeedPxPerFrame": 50,
  "turboSpinSpeedPxPerSec": 3000,
  "turboMsPerSymbol": 46.7,
  "turboSymbolsPerSec": 21.4,
  "turboAccelerationDurationMs": 200,
  "turboMinimumSpinTimeMs": 300,
  "turboAntiMsPerSymbolDuringTease": 155.6,
  "superTurboSpinStartStaggerMs": 0,
  "superTurboReelStopStaggerMs": 0,
  "superTurboSpinSpeedPxPerFrame": 80,
  "superTurboSpinSpeedPxPerSec": 4800,
  "superTurboMsPerSymbol": 29.2,
  "superTurboSymbolsPerSec": 34.3,
  "superTurboAccelerationDurationMs": 50,
  "superTurboMinimumSpinTimeMs": 100,

  "antiSlowFactor": 0.3,
  "antiHoldMs": 450,
  "antiHoldMsTurbo": 250,
  "antiHoldMsSuperTurbo": 0,
  "antiEscalationIsInterpolatedAcrossTeaseCount": true,
  "antiEscalationThreeReel": {
    "slowFactorFrom": 0.40, "slowFactorTo": 0.22,
    "holdMultiplierFrom": 1.0, "holdMultiplierTo": 1.9,
    "slowFactorByOrder": [0.40, 0.31, 0.22],
    "holdMsByOrder": [450, 653, 855],
    "glowAlphaByOrder": [0.55, 0.78, 1.00],
    "pitchSemitonesByOrder": [0, 3.51, 7.02]
  },
  "antiEscalationFourReel": {
    "slowFactorFrom": 0.40, "slowFactorTo": 0.18,
    "holdMultiplierFrom": 1.0, "holdMultiplierTo": 2.2,
    "slowFactorByOrder": [0.40, 0.33, 0.25, 0.18],
    "holdMsByOrder": [450, 630, 810, 990],
    "glowAlphaByOrder": [0.55, 0.70, 0.85, 1.00],
    "pitchSemitonesByOrder": [0, 2.34, 4.68, 7.02]
  },
  "antiScreenShakeAtFinalOrderPx": 6,
  "antiScreenShakeMs": 180,
  "antiScreenShakeAxis": "vertical",
  "antiStaggerMs": 450,
  "antiStaggerMode": "perOrder",
  "antiStaggerModeAlternatives": ["simultaneous", "perOrder", "explicitArray", "sequential"],
  "antiPreserveSpeedIntoStop": true,
  "antiMsPerSymbolDuringTease": 259,
  "antiSymbolsVisibleDuringHold": 1.74,
  "antiSetCallDelayAfterSpinMs": 220,

  "stakeEngineLines": {
    "symbolSizePx": 120,
    "reelPaddingCellFraction": 0.53,
    "reelSpinDelayMs": 145,
    "reelSpinDelayMsFast": 145,
    "reelPreSpinSpeedPxPerMs": 2,
    "reelPreSpinSpeedPxPerMsFast": 5,
    "reelSpinSpeedPxPerMs": 3,
    "reelSpinSpeedPxPerMsFast": 5,
    "reelSpinSpeedBeforeBouncePxPerMs": 4,
    "reelBounceSizeMulti": 0.3,
    "reelBounceSizeMultiFast": 0.05,
    "reelBounceBackSpeedPxPerMs": 0.15,
    "reelPaddingMultiplierNormal": 1.2,
    "reelPaddingMultiplierAnticipated": 10,
    "motionBlurVelocity": 31,
    "slowFactorEquivalent": 8.33,
    "addedMsIfReelLength3": 1056,
    "addedMsIfReelLength5": 1760,
    "bounceDistancePx": 36,
    "bounceDistanceCellFraction": 0.30,
    "bounceDurationMs": 240,
    "bounceDistancePxFast": 6,
    "bounceDistanceCellFractionFast": 0.05,
    "bounceDurationMsFast": 40
  },
  "stakeEngineCluster": {
    "gridCols": 7,
    "gridRows": 7,
    "symbolSizePx": 80,
    "reelFallInDelayMs": 80,
    "reelFallOutDelayMs": 145,
    "symbolFallInSpeedPxPerMs": 3.5,
    "symbolFallInSpeedPxPerMsFast": 7,
    "symbolFallInIntervalMs": 30,
    "symbolFallInIntervalMsFast": 0,
    "symbolFallOutSpeedPxPerMs": 3.5,
    "symbolFallOutSpeedPxPerMsFast": 7,
    "symbolFallOutIntervalMs": 20,
    "symbolFallOutIntervalMsFast": 0,
    "symbolFallInBounceSpeedPxPerMs": 0.15,
    "symbolFallInBounceSpeedPxPerMsFast": 0.3,
    "symbolFallInBounceSizeMulti": 0.5,
    "symbolFallInBounceSizeMultiFast": 0.25,
    "reelPaddingMultiplierNormal": 1.25,
    "reelPaddingMultiplierAnticipated": 18,
    "slowFactorEquivalent": 14.4,
    "addedMs": 2680,
    "bounceDistancePx": 40,
    "bounceDistanceCellFraction": 0.50,
    "bounceDurationMs": 267
  },
  "stakeEngineSpeedUnit": "pxPerMs",
  "stakeEngineSpinDurationFormula": "distance / speed",

  "bounceDistancePx": 56,
  "bounceDistanceCellFraction": 0.40,
  "bounceDurationMs": 600,
  "bounceOutMs": 300,
  "bounceBackMs": 300,
  "bounceEase": "power1.out",
  "bounceDistancePxTurbo": 42,
  "bounceDistanceCellFractionTurbo": 0.30,
  "bounceDurationMsTurbo": 200,
  "bounceOutMsTurbo": 100,
  "bounceBackMsTurbo": 100,
  "bounceDistancePxSuperTurbo": 14,
  "bounceDistanceCellFractionSuperTurbo": 0.10,
  "bounceDurationMsSuperTurbo": 120,
  "bounceOutMsSuperTurbo": 60,
  "bounceBackMsSuperTurbo": 60,
  "settleEaseStakeEngine": "sineOut",
  "preSpinEaseStakeEngine": "backIn",
  "spinBodyEase": "linear",
  "consensusOvershootCellFractionRange": [0.30, 0.40],
  "consensusSettleMsRange": [240, 300],
  "mechanicalPatentDecelRatioRangeUS5934672": [2, 100],
  "mechanicalPatentDecelRatioPreferredUS5934672": [6, 10],
  "mechanicalPatentDecelRatioMinimumUS5934672": 3,
  "mechanicalPatentInitialReelsPlayPeriodPct": [10, 33],
  "mechanicalPatentFinalReelPlayPeriodPct": [67, 90],
  "antiHoldFloorMs": 250,
  "antiHoldCeilingPerReelMs": 2500,

  "teaserOvershootCellFraction": 0.40,
  "teaserScrollInMs": 259,
  "teaserSettleMs": 300,
  "teaserSourceRow": "bufferStart",
  "nudgeStepCellFraction": 1.0,
  "nudgePartialLandOffsetCellFraction": 0.42,
  "nudgeStepDurationMs": 180,
  "nudgeStepEase": "power2.out",
  "nudgeInterStepGapMs": 120,
  "nudgeMultiplierPerStep": 1,
  "nudgeMultiplierCapBase": 4,
  "nudgeMultiplierCapSuper": 8,
  "nudgeMultiplierPopScale": 1.15,
  "nudgeMultiplierPopMs": 140,
  "nudgeMultiplierPopEase": "back.out(1.7)",

  "dimLosersAlpha": 0.35,
  "winCycleGapMs": 400,
  "winCycles": 1,
  "winSymbolStaggerMs": 0,
  "winHoldBeforeIdleMs": 1500,

  "frameGlowStates": ["glow_start", "glow_idle", "glow_exit"],
  "antiGlowStates": ["anticipation_intro", "anticipation_loop", "anticipation_out"],
  "antiGlowTriggerEvent": "deceleration-onset",
  "antiGlowWidthCellFraction": 0.56,
  "antiGlowHeightCellMultiplier3Row": 1.6,
  "antiGlowHeightCellMultiplier7Row": 3.7,
  "antiGlowYOffsetCellFraction": -0.06,
  "antiGlowRenderedWidthPxLines": 67,
  "antiGlowRenderedHeightPxLines": 192,
  "antiGlowRenderedWidthPxCluster": 44.8,
  "antiGlowRenderedHeightPxCluster": 296,
  "antiGlowSizeFromAtlasRegions": false,
  "antiGlowPulsePeriodMs": 450,
  "antiGlowPulseHz": 2.22,
  "antiGlowIntensityFloor": 0.10,
  "antiGlowIntensityCeiling": 1.00,
  "antiGlowChaseStateDwellMs": 20,
  "antiGlowChaseElementsPerSec": 50,
  "antiGlowChaseElementPitchPx": 32,
  "antiGlowChaseSpeedPxPerSec": 1600,
  "antiGlowChasePerimeterFormula": "2 * (reelCount + rowCount) * symbolSizePx",
  "antiGlowChaseLapMsAt120PxSymbol": 1200,
  "antiGlowChaseLapMsAt140PxSymbol": 1400,
  "antiGlowChaseCyclesPerSecAt120Px": 0.83,
  "antiGlowChaseCyclesPerSecAt140Px": 0.71,
  "antiGlowColorRamp": ["#FFD24A", "#FF7A1A", "#FF2D2D"],
  "antiGlowColorRampImplementsUS9047740": false,
  "antiGlowStrobeOnLandColor": "#FFFFFF",
  "antiGlowStrobeOnLandMs": 60,
  "antiGlowFadeOutOnMissMs": 250,
  "antiGlowFadeOutOnHitMs": 300,
  "antiGlowFadeOutMsRange": [200, 320],
  "frameGlowPersistsThroughFeatureIntro": true,
  "frameGlowOnMiss": false,
  "us9047740ColorSemantics": {
    "idle": "white", "reelAlreadyShowingQualifier": "red", "reelsStillToResolve": "green",
    "escalationCarriedBy": "intensity", "stale": true, "priorityDate": "2010-08-06"
  },
  "assetAtlas": {
    "reelhouseGlowPagePx": [1913, 977], "reelhouseGlowPageScale": 0.8,
    "reelGlowRegionPx": [1074, 934], "reelhouseAlphaMaskPx": [977, 838],
    "reelhouseAlphaMaskRotationDeg": 90, "redParticlePx": [18, 18],
    "anticipationPagePx": [1140, 1036], "anticipationPageScale": 0.5,
    "framePx": [172, 816], "frame1Px": [172, 172], "frame2Px": [172, 334],
    "frame3Px": [172, 495], "frame4Px": [172, 656], "glow3Px": [174, 590],
    "payframePx": [371, 371], "payframeParticlesPx": [157, 156],
    "radial1Px": [170, 171], "radial2Px": [107, 231],
    "sparksAPx": [186, 368], "sparksBPx": [143, 236]
  },

  "antiRiserFadeInMs": 1000,
  "antiRiserFadeOutMs": 250,
  "antiRiserLoopLengthMs": 450,
  "antiPitchDriverFormula": "order / (total - 1)",
  "antiPitchPlaybackRateStart": 1.0,
  "antiPitchPlaybackRateEnd": 1.5,
  "antiPitchSemitoneSpan": 7.02,
  "antiPitchSemitonesByOrderNote": "see antiEscalationThreeReel / antiEscalationFourReel; the ramp is order/(total-1)*7.02 and depends on tease count",
  "scatterLadderVariants": 5,
  "scatterLadderSemitoneStep": 2,
  "scatterLadderPlaybackRates": [1.000, 1.122, 1.260, 1.414, 1.587],
  "reelStopSfxVariants": 5,
  "antiRiserLayerCount": 3,
  "antiFilterSweepHzStart": 400,
  "antiFilterSweepHzEnd": 8000,
  "antiSubLayerHz": 52,
  "antiSubLayerEntersAtOrder": 2,
  "audioBodyBandHz": [250, 2000],
  "musicDuckDb": -6,
  "musicDuckAttackMs": 120,
  "musicDuckReleaseMs": 400,
  "landSfxTriggerPoint": "payline-crossing",
  "hitBeatBeforePayoffMs": 160,

  "winTierDurationsSec": {
    "1_zero": 0, "2_standard": 0.6, "3_small": 1.0, "4_nice": 1.5, "5_substantial": 2.0,
    "6_big": 6, "7_superwin": 18, "8_mega": 20, "9_epic": 26, "10_max": 32
  },
  "bigWinTierBoundaryLevel": 6,
  "amountTransportMultiplier": 100,

  "targetAntiRateOneInN": 19,
  "acceptableAntiRateBandOneInN": [15, 30],
  "acceptableScatterProbBandPerReel": [0.079, 0.114],
  "antiConversionRate": 0.164,
  "antiFakeOutRate": 0.836,
  "scatterProbabilityPerReel": 0.10,
  "triggerRateOneInN": 117,
  "antiRateTableByP": {
    "0.06": { "antiRate": 0.01991, "antiOneInN": 50.2, "triggerRate": 0.00197, "triggerOneInN": 508, "conversion": 0.099 },
    "0.08": { "antiRate": 0.03443, "antiOneInN": 29.1, "triggerRate": 0.00453, "triggerOneInN": 221, "conversion": 0.131 },
    "0.10": { "antiRate": 0.05230, "antiOneInN": 19.1, "triggerRate": 0.00856, "triggerOneInN": 117, "conversion": 0.164 },
    "0.12": { "antiRate": 0.07320, "antiOneInN": 13.7, "triggerRate": 0.01432, "triggerOneInN": 70, "conversion": 0.196 },
    "0.15": { "antiRate": 0.10952, "antiOneInN": 9.1, "triggerRate": 0.02661, "triggerOneInN": 38, "conversion": 0.243 }
  },
  "antiFirstScatterReelDistributionAtP010": { "2": 0.0100, "3": 0.0180, "4": 0.0243 },
  "antiMeanAnticipatedReelsGivenAnti": 1.73,
  "antiAddedMsByReelCount": { "1": 700, "2": 1850, "3": 3390 },
  "antiTimeCostMsPerSpin": 84.2,
  "antiTimeCostSecPer100Spins": 8.42,
  "antiTimeCostFractionOfSession": 0.034,
  "antiTimeCostSecPer100SpinsStagger450": 8.0,
  "antiTimeCostBudgetCeilingFraction": 0.05,

  "roundDurationNoAntiMs": 1960,
  "roundDurationOneAntiMs": 2660,
  "roundDurationTwoAntiMs": 3810,
  "roundDurationThreeAntiSequentialMs": 5350,
  "roundDurationThreeAntiSequentialMsRange": [5100, 5600],
  "roundPadNeededForRts14dMs": 540,
  "missLandToIdleMs": 550,

  "ukgcMinGameCycleMsSlots": 2500,
  "ukgcMinGameCycleMsCasino": 5000,
  "ukgcRtsInForceDate": "2021-10-31",
  "ukgcConsultationPublicSupportPct": 61,
  "ukgcConsultationPublicAgainstCount": 15,
  "ukgcConsultationPublicAgainstPct": 32,
  "ukgcConsultationOperatorsOpposed": 22,
  "ukgcConsultationOperatorsInFavour": 17,
  "ukgcConsultationOperatorsCitingOver12Months": 7,
  "allowTurboUK": false,
  "allowSlamStopUK": false,
  "celebrateSubStakeWins": false,
  "revealOrderIsFixedPermutation": true,
  "revealOrderMayDependOnOutcome": false,
  "anticipationComputedFromFinalBoardOnly": true,
  "secondaryDecisionAfterOutcome": false,

  "holdAndWinAnticipatePredicate": "capacity - locked === 1",
  "holdAndWinAntiSlowFactor": 0.3,
  "holdAndWinAntiHoldMs": 600,
  "holdAndWinAntiHoldMsRange": [450, 900],
  "pinMigrationDurationMs": 200,
  "pinMigrationEase": "power2.out",
  "cascadeFallDurationMs": 300,
  "cascadeFallEase": "sine.in",
  "cascadeFallCellStaggerMs": 0,
  "cascadeDropInDurationMs": 600,
  "cascadeDropInEase": "power2.out",
  "cascadeDropInCellStaggerMs": 60,
  "bufferSymbolsPerSide": 1,

  "nearMissDemoSymbolPx": 78,
  "nearMissDemoBoardHeightPx": 300,
  "nearMissDemoAntiDelayOverrideMs": 2000,
  "nearMissDemoAntiDelayIsNotProduction": true,

  "providerEstimateBands": {
    "hacksawHoldMs": [400, 700],
    "pragmaticHoldMs": [500, 900],
    "pushThunderkickPlaysonHoldMs": [400, 800],
    "pushThunderkickPlaysonSlowFactor": [3, 5],
    "nolimitNudgeStepMs": [150, 220],
    "nolimitNudgeStepCount": [2, 4]
  },

  "_estimateKeys": [
    "antiScreenShakeAtFinalOrderPx", "antiScreenShakeMs", "antiScreenShakeAxis",
    "antiGlowChaseElementPitchPx", "antiGlowChaseSpeedPxPerSec",
    "antiGlowChaseLapMsAt120PxSymbol", "antiGlowChaseLapMsAt140PxSymbol",
    "antiGlowChaseCyclesPerSecAt120Px", "antiGlowChaseCyclesPerSecAt140Px",
    "antiGlowColorRamp", "antiGlowStrobeOnLandColor", "antiGlowStrobeOnLandMs",
    "antiGlowFadeOutMsRange", "antiGlowFadeOutOnHitMs",
    "nudgePartialLandOffsetCellFraction", "nudgeStepDurationMs", "nudgeStepEase",
    "nudgeInterStepGapMs", "nudgeMultiplierPopScale", "nudgeMultiplierPopMs",
    "nudgeMultiplierPopEase", "nudgeMultiplierPerStep",
    "antiRiserLayerCount", "antiFilterSweepHzStart", "antiFilterSweepHzEnd",
    "antiSubLayerHz", "antiSubLayerEntersAtOrder",
    "musicDuckDb", "musicDuckAttackMs", "musicDuckReleaseMs",
    "hitBeatBeforePayoffMs",
    "acceptableAntiRateBandOneInN", "acceptableScatterProbBandPerReel",
    "targetAntiRateOneInN",
    "holdAndWinAntiHoldMs", "holdAndWinAntiHoldMsRange",
    "pinMigrationDurationMs", "pinMigrationEase",
    "cascadeFallDurationMs", "cascadeFallEase", "cascadeFallCellStaggerMs",
    "cascadeDropInDurationMs", "cascadeDropInEase", "cascadeDropInCellStaggerMs",
    "providerEstimateBands", "missLandToIdleMs"
  ],
  "_staleKeys": [
    "us9047740ColorSemantics", "antiGlowIntensityFloor", "antiGlowIntensityCeiling",
    "antiGlowChaseStateDwellMs", "antiGlowChaseElementsPerSec",
    "mechanicalPatentDecelRatioRangeUS5934672",
    "mechanicalPatentDecelRatioPreferredUS5934672",
    "mechanicalPatentDecelRatioMinimumUS5934672",
    "mechanicalPatentInitialReelsPlayPeriodPct",
    "mechanicalPatentFinalReelPlayPeriodPct"
  ],
  "_staleKeysNote": "Sourced from pre-2021 land-based cabinet patents US9047740B2 (2010) and US5934672A (1996). No 2021+ web-slot source publishes equivalents. Verify against a modern title before shipping.",
  "_everythingElseIsMeasuredOrDerived": true
}
```

**Key-count sanity:** every number appearing in prose or tables above has a key here. Keys listed in `_estimateKeys` are informed guesses; keys in `_staleKeys` are traceable but come from pre-2021 physical-cabinet documents; all remaining keys are [MEASURED] from source or [DERIVED] by arithmetic shown in-line.

---

## GAPS

- **Per-provider timing for commercial titles is not measured anywhere in this document.** No provider publishes `anticipationDelay`, slow factor or glow pulse rate, and I did not frame-count video. Rows 6–10 of §10 are inference. *Settling evidence:* frame-by-frame capture at 60 fps of 30+ anticipation events per title, measuring (a) frames from previous-reel-land to glow-on, (b) symbol-crossings per second during the tease vs the body, (c) frames from land to stinger onset. That is a ~2-hour measurement task per title and would upgrade the whole table to [OBSERVED].
- **`reelLength` in the Stake Engine padding formula is ambiguous** — whether it means visible rows (3) or rows + buffer (5) changes the derived added-hold from 1 056 ms to 1 760 ms. *Settling evidence:* read `createEnhanceBoardPreSpin.ts` / `createGetEmptyPaddedBoard.ts` in `packages/utils-slots/src`, or instrument the `lines` app in Storybook and time a `[0,0,1,2,3]` book.
- **`reelSpinSpeedBeforeBounce = 4` px/ms is numerically *faster* than `reelSpinSpeed = 3`**, which contradicts the "decelerate before bounce" reading of the source. Either the constant is a divisor/duration scalar rather than a speed, or the pre-bounce leg genuinely accelerates. *Settling evidence:* the arithmetic inside `createReelForSpinning.svelte.ts`'s slideDown chain, read line-by-line rather than summarised.
- **Light-chase speed (px/s) and pulse period (Hz) for any shipped 2021+ online slot.** The only hard chase number I found is a **20 ms** per-state dwell from a land-based anticipation-lighting patent; my 1 600 px/s and 450 ms figures are ESTIMATE/DERIVED. *Settling evidence:* a Spine JSON for a commercial anticipation rig (keyframe times are in the file), or high-framerate capture of a frame chase.
- **Colour ramps are guessed.** US9047740 gives a *positional* white/red/green scheme for a physical cabinet (red = already qualified, green = still live) — not a hue-over-time ramp, and not a web title. I have no measured hex ramp for any modern web slot. *Settling evidence:* sample pixels from capture frames at the tease's peak per anticipation order.
- **Nudge step duration in ms, and the per-step multiplier increment.** Nolimit City publishes only the *caps* — "cover a reel with a x4 multiplier" for xNudge and "a maximum of a x8 multiplier" for Super xNudge on reels 3 and 4. The +1-per-step increment is my inference from the cap, and the animation timing is undocumented. *Settling evidence:* frame count on any xNudge title, which settles both at once.
- **Filter-sweep endpoints, riser layer counts, duck depth in dB.** Studio audio leads speak about anticipation risers in interviews but publish no specifications. *Settling evidence:* a GDC/AES talk with a session file, or an FMOD/Wwise soundbank inspection on a title that ships one uncompressed.
- **Whether any live provider actually escalates per anticipated reel** or just repeats the same tease. Both reference engines default to flat; the Stake math layer emits an escalating ordinal that its own reference client discards. *Settling evidence:* measure tease duration on reel 3 vs reel 5 in a `[0,0,1,2,3]` round on a commercial title — if they differ, escalation is live.
- **Empirical desensitisation threshold for anticipation rate.** My 1-in-15 to 1-in-30 band is a design judgement, not a measured result. Published near-miss research uses rates from 2 % to 33 % of trials and measures motivation/persistence, but none of it maps onto "anticipation animation frequency in a commercial slot." *Settling evidence:* A/B session-length and spin-latency data across scatter densities — operator-side data I cannot access.
- **`DEFAULTS` numeric values in pixi-reels** (`bufferSymbols`, `symbolGap`, `initialSpeed`, `maxPoolPerKey`, `zIndexStep`) — the shipped `.d.ts` declares the shape only; values live in the un-published `.js`. `bufferSymbols: 1` and `symbolGap {0,0}` are confirmed from the builder docs; the rest are unknown.
- **GLI-11 v3.0 section number for the No Near Miss clause.** The clause text is confirmed; the PDF would not render to text in this environment so I could not pin the section index. *Settling evidence:* open the GLI-11 v3.0 PDF locally and search "Near Miss".

### Closed in this revision — do not re-research

| Question | Result |
|---|---|
| RTS 14 clause lettering (14C/14D/14E/14F/14G) and the 5 s non-slot cycle | **Confirmed verbatim** against [32]. 14D = 2.5 s slots, 14E = no time reduction, 14F = no sub-stake celebration, 14C = no simultaneous play, 14G = 5 s non-slot. All correct as written. |
| US9047740 lighting values (10 %/100 %, 20 ms dwell, intensity escalation) | **Confirmed verbatim** [36]. But the colour claim was **wrong** — corrected in §4.3. |
| Source of the "3×–10× deceleration" claim | **Was mis-cited to [36].** Real source is US5934672A, now [45], with tighter numbers than the doc had. |
| UKGC consultation statistics (61 %, 22 vs 17, 12 months) | **Confirmed verbatim** [33]; "some operators" sharpened to "seven", and the 15 (32 %) against figure added. |
| Nolimit City xNudge ×4 / Super xNudge ×8 caps | **Confirmed** [41] — but "+1 per nudge step" is **not** published and has been downgraded to [DERIVED]. |
| pixi-reels 2.1.0 exists, is MIT, targets PixiJS v8 | **Confirmed** [46] — `latest` = 2.1.0, peer dep `pixi.js ^8.18.1`. |

---

## Sources

1. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/lines/src/game/constants.ts
2. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/cluster/src/game/constants.ts
3. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/packages/utils-slots/src/createReelForSpinning.svelte.ts
4. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/packages/utils-slots/src/createEnhanceBoardSpin.ts
5. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/lines/src/components/Anticipation.svelte
6. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/lines/src/components/Anticipations.svelte
7. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/cluster/src/components/Anticipation.svelte
8. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/lines/src/components/BoardFrame.svelte
9. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/cluster/static/assets/spines/reelhouse/reelhouse_glow.atlas
10. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/cluster/static/assets/spines/anticipation/anticipation.atlas — and https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/cluster/src/game/bookEventHandlerMap.ts
11. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/lines/src/game/sound.ts
12. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/lines/src/game/winLevelMap.ts
13. https://raw.githubusercontent.com/StakeEngine/math-sdk/main/src/calculations/board.py
14. https://stakeengine.github.io/math-sdk/math_docs/source_section/board_info/
15. https://mintlify.wiki/StakeEngine/math-sdk/concepts/game-format
16. https://raw.githubusercontent.com/StakeEngine/math-sdk/main/games/0_0_lines/game_config.py
17. https://raw.githubusercontent.com/StakeEngine/math-sdk/main/src/events/events.py
18. https://unpkg.com/pixi-reels/dist/config/SpeedPresets.d.ts
19. https://unpkg.com/pixi-reels/dist/config/types.d.ts
20. https://unpkg.com/pixi-reels/dist/spin/phases/AnticipationPhase.d.ts
21. https://unpkg.com/pixi-reels/dist/spin/phases/StopPhase.d.ts
22. https://unpkg.com/pixi-reels/dist/spin/SpinController.d.ts
23. https://unpkg.com/pixi-reels/dist/spin/anticipationRecipes.d.ts
24. https://unpkg.com/pixi-reels/dist/wins/WinPresenter.d.ts
25. https://pixi-reels.schmooky.dev/architecture/spin-lifecycle/
26. https://pixi-reels.schmooky.dev/docs/api-events/
27. https://github.com/schmooky/pixi-reels/tree/main/apps/site/src/content/faq (files `antic-001.yaml` … `antic-011.yaml`)
28. https://raw.githubusercontent.com/schmooky/pixi-reels/main/apps/site/src/components/recipes/AnticipateRecipe.tsx
29. https://raw.githubusercontent.com/schmooky/pixi-reels/main/apps/site/src/components/recipes/NearMissRecipe.tsx
30. https://github.com/schmooky/pixi-reels/tree/main/apps/site/src/content/faq (files `audio-001.yaml` … `audio-005.yaml`)
31. https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-7-generation-of-random-outcomes
32. https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design
33. https://www.gamblingcommission.gov.uk/manual/online-games-design-and-reverse-withdrawals/summary-of-responses-prohibiting-effects-that-give-the-illusion-of-false
34. https://gaminglabs.com/wp-content/uploads/2018/09/GLI-11-Gaming-Devices-V3-0.pdf
35. https://www.gaming.nv.gov/contentassets/d6342a488e944e6aa02337fa9d3c94e5/regulation-14-as-of-02-26.pdf
36. https://patents.google.com/patent/US9047740B2/en
37. https://unpkg.com/pixi-reels/dist/core/ReelSetBuilder.d.ts
38. https://pixi-reels.schmooky.dev/docs/api-builder/
39. https://slotplate.schmooky.dev/llms-full.txt
40. https://unpkg.com/pixi-reels/dist/core/StopSequencer.d.ts
41. https://nolimitcity.com/posts/apocalypse-super-x-nudge-now-live
42. https://psycnet.apa.org/fulltext/2024-81139-001.pdf — *The Near-Miss Effect in Online Slot Machine Gambling: A Series of Conceptual Replications* (near-miss rates 2 %–33 % across the literature)
43. https://slotbeats.com/featured/slots-engagement-and-sound/ — provider audio roundtable (Push Gaming, Thunderkick, Playson)
44. https://www.editionscomplexe.com/what-anticipation-animations-signal-during-online-slot-spins/ — tiered slowdown / near-miss animation taxonomy
45. https://patents.google.com/patent/US5934672A/en — *Slot machine and methods of operation*, Digideal Corp, filed 1996-02-20, granted 1999-08-10. Source of the reel-deceleration split (10-33 % / 67-90 % play period; 2-100× ratio, "more preferably 5 times", "even more preferably 6-10 times"). **Pre-2021, mechanical cabinet.**
46. https://registry.npmjs.org/pixi-reels — npm registry metadata: `latest` = 2.1.0, MIT, peer dep `pixi.js ^8.18.1`
