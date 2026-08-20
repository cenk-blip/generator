# ARCHITECTURE-FUSION

How `GENERATOR PREVIEW` (the SDK), `SLOT SKILL/references` (the measured knowledge) and
`SLOT SE` (the Stake Engine port) fuse into one system that ships a AAA-feeling slot per theme.

**Source tags — on every number, no exceptions.**

| Tag | Meaning |
|---|---|
| `[EXT]` | frame-measured from a commercial recording (`references/_corpus/measurements/*.md`) |
| `[SDK]` | read from `GENERATOR PREVIEW` source or `vicePresentationTuning.json` |
| `[SE]` | read from `SLOT SE` |
| `[S1]` | old vanilla build — **baseline to beat, never a target** |
| `[EST]` | derived by arithmetic from tagged values; the derivation is shown |
| `[GAP]` | not known. Must be measured before it is used. Never filled with a guess. |

When `[EXT]` and `[S1]`/`[SDK]` disagree, `[EXT]` wins and both are shown so the gap stays visible.
When the ten `[EXT]` docs disagree with each other, the **range** is given with the studio positions —
divergence is a design choice, agreement is a convention we must follow.

---

## 0. The diagnosis in one paragraph

The math is solved. The presentation data is **written but not wired**. `vicePresentationTuning.json`
is 227 KB of correct, source-cited, resolved timings — and it is imported at exactly one place
(`src/studio/buildPresets.ts:17`) where it is copied verbatim into an **export document for a human
developer** (`buildPresets.ts:305 presentationTuning: viceTuning`). **Nothing in the runtime reads a
single value from it.** Every live timing is a literal inside `Reel.ts`, `ReelSet.ts`, `PixiApp.ts`,
`WinCelebration.ts` and the 1478-line `App.tsx` wiring branch. So the file is a *description of the
code*, not a *configuration of the code*, and the moment either drifts nobody finds out. That is
failure mode #1. Failure mode #2 is that four of the specific literals the runtime does use are
outside the measured commercial range in the direction that reads as "slow / weird": the reel-stop
bounce (180 ms vs 33–150 ms `[EXT]`), the per-combination tally chain (7 of 9 measured games reveal
**all at once**), the tease deceleration model (we lengthen a decel ramp to 7.4 s; the measured games
hold a **constant reduced speed** and then hard-cut), and the total absence of a spin-start windup
(4 of 10 measured games have one, 0.085–0.401 cells). Failure mode #3 is that the multiplier
subsystem does not exist at all outside the expanding-wild tower.

### 0.1 The owner's four words, mapped to a fix

> "vom **Timing**, vom **Spin**, **Marquees**, **Spritesheets** … nicht dieses smoothe Web2-Ding.
> **Multi** poppt langsamer, weirder, schlecht animiert."

| His word | The measurable cause | The fix | § |
|---|---|---|---|
| **Timing** | Timings are literals in five files; the one document that lists them is not read by anything and has already drifted 13% out of date | One authority, one loader, a Proxy read-audit that fails CI on an unread key | §2 |
| **Spin** | The reel **decelerates for 820 ms** where the two games that report a brake take 0 ms and 75 ms. No windup (4 of 10 measured games have one, 0.085–0.401 cells). 180 ms overshoot recovery against a measured max of 150 ms | `stop.decel.durationMs` 820 → 75, `stop.settle.durationMs` 180 → 90, add `spin.windup` | §1.2, §1.3a, §2.6 |
| **Marquees** | An *anticipation* marquee does not exist at all — no edge strips, no pulse, no frame lighting. The *win* marquee is good but its BIG tier counts for 2.6 s where the measured floor is 3.3 s | `anticipation.marquee` (bushido: edge flame strips, pulse period 700 ms, range 630–780) + tier count durations | §1.2, §2.3 |
| **Spritesheets** | 5 of 10 symbols have a win sheet, 1 has an idle, **0 have a landing**. And the sheets that exist are 4.0 s long while the presentation gives them 380–600 ms | `landing.mode: 'glow'` + an atlas validator that fails a build with a missing clip; reveal `allAtOnce` so the sheet gets the whole reveal | §1.3d, §6 step 9 |
| **Multi** | The subsystem does not exist outside the expanding-wild tower. The art (499 PNGs) and the loader both already exist | Full state machine + measured timings: land 467 ms, increment 500 ms with a 1.15 punch | §5 |

---

## 1. Inventory — what we already have

### 1.1 Production quality. Keep untouched.

| Asset | Where | Why it stays |
|---|---|---|
| Reel roll law | `src/game/Reel.ts` (marked FROZEN) | `positionsPerSecond = stripLength × 1.5 × speedMul` `[SDK]`. Roll speed is defined as **1.5 full strip rotations/second**, so an FS strip of 1170 rolls ~29× faster than a base strip of 40 on identical code. Tween duration is a strip-length-independent constant `200 / (1.5 × speedMul) = 133.33 s`, killed by `stopOn`. This is correct and non-obvious. |
| Reel buffering + mask | `Reel.ts:19,65-111`, `ReelSet.ts:349-359` | `BUFFER_SYMBOLS = 4`, `bufferAbove = 2`, `cellsPerReel = rows + 4 = 9`; mask `rect(0, −2, gridW, gridH + 4)` — 2 px overbleed top and bottom, **zero** horizontal bleed `[SDK]`. Content re-read only when `floor(pos)` changes; `y` updated every frame. |
| Motion blur | `Reel.ts:21-23,128-136,255-257` | `BlurFilter` strengthX 0 / strengthY 9, per-reel container, engaged before the roll tween, released over `decelDuration`, dropped to `filters = []` on landing `[SDK]`. `[EXT]` confirms vertical directional per-reel blur with stopped reels crisp in 8 of 10 games (mental, bushido, hazakura, blood-shadow-2, san-quentin, motor-ways, punk-rocker, true-grit); the two exceptions are cascade games with no reel strip. |
| Renderer sharpness pin | `PixiApp.ts:328` | `resolution = max(2, min(devicePixelRatio, 2))` = always exactly 2 `[SDK]`. A floor *and* a cap. |
| Two-root scaling | `PixiApp.ts:613,625` | `bgRoot` COVER `max(sw/1920, sh/1080)`, `fgRoot` CONTAIN `min(sw/1920, sh/1080)`, then `gameFactor` by pay model: ways 0.98, scatterpays 0.99, lines 0.85, compact (<520 px) 0.98 `[SDK]`. |
| Marquee timeline | `src/game/WinCelebration.ts` (872 lines) | A complete, tier-promoting, click-advanceable, skip-safe, reduced-motion-safe celebration with a trauma-decay shake model. Full absolute timeline in §1.4. This is the best single piece of code in the repo. |
| BigInt max-win gate | `PixiApp.ts:4013-4022` | `capAmount = BigInt(capX) * wager; isMax = capAmount > 0n && winAmount >= capAmount` `[SDK]`. Exact, never a float ratio. The retired `r >= capX * 0.999` form is documented as a bug in-source. Keep this discipline everywhere. |
| Audio bus + duck contract | `src/audio/SoundManager.ts`, `viceSoundPreset.json` | duck 300 ms / unduck 700 ms around the marquee, exclusive groups, `reel-spin-loop` `fadeStop` 450 ms on reel-0 stop with a 90 ms safety, scatter ding ladder `rate = 1 + min(n,3) × 0.14`, win-step ladder `rate = 1 + min(i,8) × 0.09` `[SDK]`. |
| Multiplier art loader | `src/config/multiArt.ts` | On-demand, cached, in-flight-shared `Assets.load` of `x<n>.webp`, mipmaps on, `maxAnisotropy 8`. Sizing rule `heightFrac 0.30` of cell, `maxWidthFrac 0.62`, **`minHeightFrac 0.30` floor** `[SDK]`. The floor exists because without it the width clamp inverted the feature: measured on the live board a ×3 stood 85 px tall while a ×500 was 42 px. Keep this file verbatim; it is the loader the new subsystem needs. |
| Stake Engine port | `SLOT SE/math/`, `frontend/src/rgs.js` | Working book generator, lookup tables, calibrator, verifier, parity test, mock RGS `[SE]`. Money is integer ×100 base-bet multiples, monotone-non-decreasing cumulative quantization so displayed deltas always sum to `setTotalWin`. |

### 1.2 Close — right shape, wrong number

| Parameter | `[SDK]` today | `[EXT]` measured | Verdict |
|---|---|---|---|
| **Deceleration ramp** | **820 ms**, `power2.out` (`decel = max(0.1, 1.0 − 0.18)`) | **0 ms — the stop is a single frame** (blood-shadow-2, NLC: `deceleration_ramp_ms: 0`, `stop_is_single_frame: true`) · **75 ms** brake (punk-rocker) | **The single worst number in the build.** Two of two games that report a brake stop in 0–75 ms. We glide for 820 ms — 11× the slowest measured brake. A commercial reel runs at full cruise and then *slams*; ours visibly decelerates for four fifths of a second. This is "nicht dieses smoothe Web2-Ding" in one value. |
| Reel-stop overshoot | 0.2 cells = 23.2 px on a 116 px cell | 0.053 (blood-shadow-2, NLC) · 0.121 (punk-rocker) · 0.195 median, range 0.13–0.21 (mental, NLC) · 0 (true-grit) | At the **top** of the range. Legal, but see the next row. |
| Overshoot return / settle | 180 ms, `back.out(2.5)` | 50 ms median, range 33–84 (mental) · 33–100 (blood-shadow-2) · 150 from overshoot peak (punk-rocker, damping ζ 0.6, 6 Hz, half-period 83.3 ms) | **Out of range, too slow.** Max measured is 150 ms; we sit at 180 ms. A 0.2-cell overshoot recovered over 180 ms is a float, not a snap. This is the single clearest cause of "Multi poppt langsamer, weirder". |
| Reel stop stagger | 150 ms/reel, uniform, absolute from one tick | 95 (true-grit, 6 reels) · 150→216.7 **decreasing** (blood-shadow-2: `[216.7, 200, 150, 150]`) · 292 median, 233–434 (mental) · 375 base / 356.7 FS (punk-rocker) · 283 column span (graffiti-ways) | At the **floor** of the range and uniform where two studios taper. `[S1]` 70 ms is below every measured value. |
| Marquee count duration | `[2.6, 3.6, 4.6, 5.6]` s by tier | per-band 3.3–5.0 s: 4.45 s (san-quentin big win) · 4.10 s nominal ×4 bands (tombstone) · 5.0 s tier 1 (punk-rocker) · 4.8 s/segment (true-grit) — and 0.75–1.32 s for sub-big wins (motor-ways 750 ms, graffiti-ways 1317 ms) | BIG at 2.6 s is **below** the 3.3 s floor for a real celebration; but our gate fires the full marquee at 15× where Relax/Paperclip use a 0.75–1.3 s inline counter. Two fixes, opposite directions. |
| Tease added hold | `extra = 1.1 × (idx+1) × intensity`, worst case reel 4 lands **9.56 s** after `stopOnStops` | 170 ms/reel (mental, ratio 1.61) · 350 / 217 ms (blood-shadow-2, ratio 3.33 / 2.44) · 2784 ms single reel (bushido, slowdown 4.3×) · 2530 / 3760 ms (motor-ways, escalation 1.49×) · `[142, 558, 3107, 3045]` ms (punk-rocker, escalates then plateaus) | Magnitude is inside the range. **Escalation depth is not**: max chained reels measured is 4 (mental, punk-rocker), 2 (motor-ways, blood-shadow-2), 1 (bushido, san-quentin). Our linear ×4 ladder with no plateau exceeds punk-rocker's own plateau shape. |
| Landing punch | rich: scaleY 0.626 / scaleX 1.597, rotation kick 5.4°, `back.out(3)` up 180 ms, `elastic.out(1.2, 0.5)` settle 140 ms | `landing_squash_stretch: **false**` in mental, blood-shadow-2, punk-rocker, true-grit. Zero of four report it. What they do instead: landing **glow** 300 ms median, 267–366 (mental) · landing flash attack 0 ms, decay 167 ms, red (blood-shadow-2) · `symbol_landing_anim_ms 117` (true-grit) | **Wrong mechanism.** We deform the symbol art; the commercial games light it. Deforming baked art is exactly what reads as cheap. |
| Turbo | hard `snapTo()` — kills stagger, decel, overshoot, landing, thunk, board thud and the tease entirely `[SDK]` | not measured in any file (`turbo_cycle_ms: null` everywhere) `[GAP]` | Fails our own checklist item "turbo compresses rather than skips". No `[EXT]` number to copy — the compression ratio is a `[GAP]`. |

### 1.3 The problem parts

**a. Spin start has no windup.** `Reel.startSpin()` engages the blur and starts a constant-speed
tween. There is no backswing, no acceleration ramp, no start stagger `[SDK]`. Four of ten measured
games open with a visible counter-move:

| Game | Studio | Amplitude (cells) | Amplitude (px) | Duration | Notes |
|---|---|---|---|---|---|
| blood-shadow-2 | Nolimit City | 0.401 | 68.4 | 200 ms, `ease_out` | apex hold 42 ms, return to origin 133 ms, press→full speed 433 ms |
| bushido | Nolimit City | 0.374 | 92 | 150 ms, up | zero-cross 230 ms after press, spin-up total 317 ms |
| motor-ways | Paperclip | 0.16 | 35 | 217 ms, up | 2-frame hold at apex, then 133 ms accel to top speed |
| punk-rocker | — | 0.085 | 25.2 | 100 ms, up | spin-up to top speed 267 ms |
| hazakura | Relax | none | — | — | linear spin-up 415 ms, accel 7880 px/s² |
| true-grit | — | none | — | — | exit ramp to full speed 83 ms |
| mental | Nolimit City | not reported | — | — | spin-up ramp 320 ms, "ease-in S-curve" |

**Convention:** press → first pixel of motion is `[0, 55]` ms across every game that reports it —
0–16.7 (hazakura), 17 (motor-ways, graffiti-ways), 33 (blood-shadow-2, punk-rocker), 50 (true-grit),
55 (bushido). Our `[BASE]` "≤ 60 ms" is confirmed; tighten it to **≤ 33 ms**, which 4 of 7 hit.
**Divergence:** windup is a Nolimit-heavy house style (0.37–0.40 cells) that Paperclip does at
0.16 and Relax does not do at all. It is not a universal law — but it is the loudest "hochwertig"
cue in the corpus and we have none of it.

**b. The per-combination tally chain is minority behaviour.** `PixiApp.playWinSequence` reveals
one winning connection at a time at 380 ms (>5 combos) or 600 ms, holding 1250 ms on any combo with
`multApplied > 1` `[SDK]`. `[S1]` chains at ~910 ms per connection + 150 ms gap. The corpus:

| Mode | Games |
|---|---|
| **all at once** | blood-shadow-2, bushido, hazakura, mental, punk-rocker, tombstone, true-grit — **7 of 9** |
| sequential | motor-ways (per-way, label stage 1 `<base>×<mult>` for 570 ms then the product) · san-quentin (first connection hold 675 ms, subsequent step 350 ms, crossfade, flash-in 100 ms) |

Board-settled → reveal delay `[EXT]`: 100 ms (motor-ways) · 233–317 ms (hazakura) · 880 ms
(san-quentin) · 900 ms total = 116 ms dim + 733 ms frozen hold (bushido) · 1050 ms dwell before the
big-win card (mental). **Convention: a deliberate held beat between the last reel landing and the
win reveal, 100–1050 ms, median ≈ 880 ms.** We have none — `highlightWins` fires immediately.

**c. Theme code is not separable.** Grep count of the strings `vice|crackfarm|fruitstacks|sushi`:

| File | Occurrences |
|---|---|
| `src/game/PixiApp.ts` | 119 |
| `src/App.tsx` (1478 lines) | 58 |
| `src/game/ReelSet.ts` | 53 |
| `src/ui/BonusBuyOverlay.tsx` | 21 |
| `src/ui/controlbar/BottomBar.tsx` | 1 |
| `src/game/AnimatedSymbol.ts` | 0 |
| **total** | **252** |

252 theme-name branches inside the engine. A new theme today is a code fork, not a manifest.

**d. The spritesheets are half-present and almost never seen.** Full inventory `[SDK]`:

| Sheet class | Symbols covered | Geometry |
|---|---|---|
| **win** | 5 of 10 — ids 1 (scatter), 2, 3, 4, 5 | ids 2–5: 7×7 grid, 48 frames @ 12 fps = **4.00 s**. id 1: 8×9, 67 frames @ 15 fps = **4.47 s** |
| **idle** | 1 of 10 — id 1 (scatter) | 10×9, 90 frames @ 10 fps = **9.00 s** seamless loop |
| **landing** | **0 of 10** | — |
| none at all | ids 0 (WILD), 6, 7, 8, 9 have no win sheet | fall back to a programmatic pulse |

Two consequences, both visible:

1. **The board speaks two win languages at once.** `ReelSet.ts:2624` skips the leap-dance for any
   symbol that has a win sheet (`if (SYMBOL_WIN_SHEETS.has(cell.symbol)) continue;`) `[SDK]`. So on
   a winning board, ids 1–5 play a sheet dead still on position while ids 0, 6, 7, 8 jump 0.155 cells
   (18 px on a 116 px cell), tilt 0.08 rad, slam back 0.043 cells and settle over 0.63 s. Half the
   grid dances, half stands still. Nothing in the corpus mixes two win treatments on one board.
2. **90% of the authored animation is never rendered.** A 48-frame sheet is 4.00 s. The per-combo
   tally gives each reveal 380 ms (>5 combos) or 600 ms `[SDK]`, and the next step calls
   `clearAllStates()` on the reel and restarts the sheet. At 380 ms the player sees **frames 1–5 of
   48**; at 600 ms, frames 1–8. This is art paid for and thrown away, and it is a second reason the
   `allAtOnce` reveal (§1.3b) is the right call — it hands the sheet the whole reveal window instead
   of a 380 ms slice.

Also unclear at a glance: `SYMBOL_SIZE_MULS` sets ids 0–9 to 0.8, then overwrites id 1 to 0.96, and
a separate `symbolSize` enum multiplies everything by 1.3 (`large`, the default) `[SDK]`. The net
symbol scale is `0.8 × 1.3 = 1.04` for everything except the scatter at `0.96 × 1.3 = 1.248`. Two
knobs in two files producing one number that neither one states. In §2 this becomes one
`symbol.scaleByKind` map.

**e. `adjustableParams.ts` is a colour picker, not a timing authority.** 46 entries. Counting by
type: 0 control a duration except `expandWildMultiPopTime` (0.1–1.2 s) and one enum
`reelSpeed: relaxed|normal|snappy`. Everything else is hue/saturation/lightness/opacity/border-width
on the reel background, cell pockets, frame, badges and plaques. Useful; orthogonal to feel.

### 1.4 `vicePresentationTuning.json` — verdict

**Is the data good, unapplied, incomplete, or wrong? It is good and unapplied.**

Size by section, 227 KB total `[SDK]`:

| Section | Bytes | What it encodes |
|---|---|---|
| `winPresentation` | 64 021 | marquee timeline (29 sub-blocks), per-combo tally, immersive leap-dance detail, ways-light, tally hooks |
| `transitions` | 27 210 | iris geometry, tempo multiplier S = 1.3, game intro, FS intro, total-win outro, return-to-base |
| `expandingWildReveal` | 24 473 | tower phases, panel, shine border, idle breath, **multiplier badge lock-pop** |
| `bonusBuy` | 23 048 | buy overlay |
| `controlBar` | 19 685 | bottom bar |
| `reels` | 18 264 | roll law, blur, buffers, stop maths, stagger, landing beat, tease ladder, turbo, skip |
| `audio` | 8 253 | 26 events with resolved volumes + 9 mixing rules |
| `layout` | 3 941 | logo, frame window, backgrounds, game factor, renderer |
| `symbols` | 2 085 | size muls, static-look/no-idle sets, spritesheet inventory |
| `landing` | 1 079 | `LandingImpact` config, state preset |
| `tease` | 687 | preset id, camera POV dolly `scale = 1.06 + 0.05 × step` |

Quality is high: every block carries `_source` down to `file:line`, formulas are given **both**
symbolically and resolved (`overshootPx: 23.2` next to `overshootSymbols: 0.2`), and inert paths are
explicitly flagged `activeInVice: false` with a `doNotBuild` instruction. Examples of the depth —
the marquee's absolute timeline, derived and stated `[SDK]`:

| Tier | countStart | countEnd | maxBeat | exitAt | timelineEnd |
|---|---|---|---|---|---|
| BIG (≥15×) | 0.56 s | 3.16 s | 0 | 4.16 s | 4.76 s |
| MEGA (≥25×) | 0.56 s | 4.16 s | 0 | 5.36 s | 5.96 s |
| EPIC (≥100×) | 0.56 s | 5.16 s | 0 | 6.56 s | 7.16 s |
| MAX (= cap, BigInt) | 0.56 s | 6.16 s | 0.18 s | 8.14 s | 8.74 s |

**Why the result still does not feel right, in four bullets:**

1. **It is downstream, not upstream.** It was generated *from* the code. Changing a number in it
   changes nothing. There is no loader, no schema, no validator, no test. The only import writes it
   into an export blob. **It has already drifted:** `marqueeTimeline._source` cites
   "`src/game/WinCelebration.ts` (whole file, **771 lines**)"; the file on disk is **872 lines**
   `[SDK]`. 101 lines — 13% of the file — changed after the snapshot was taken and nothing
   detected it. Every number downstream of those 101 lines is now unverified.
2. **It documents the Vice branch, not the engine.** Roughly a third of its keys are
   `activeInVice: false` / `inertForVice` — configuration for code paths Vice never runs
   (`waysLightComet`, `flashWinCells`, `buildDecoration`, `boardDim`, `towerMultiplierPlaqueRamp`,
   the `lines` pay-model branch). It is a per-game snapshot, not a per-engine contract.
3. **It has no `[EXT]` column.** Every value is `[SDK]` — a faithful record of choices nobody
   benchmarked. `bounceDuration: 0.18` is recorded correctly and is 20% slower than the slowest
   measured settle.
4. **Its biggest section describes a presentation the corpus says to delete.** 64 KB on a
   per-combination tally that 7 of 9 commercial games do not do.

**Therefore: keep the data, invert the direction.** It becomes the seed corpus for the timing
authority in §2 — not by being rewritten, but by being *migrated key by key*, with each key either
(a) confirmed against an `[EXT]` measurement, (b) replaced by one, or (c) marked `[GAP]`.

---

## 2. The timing authority

**One file. One loader. One typed accessor. A read-audit that fails the build on an unread key.**

### 2.1 Where it lives

```
packages/engine/
  tuning/
    engine.tuning.json          ← engine defaults, theme-independent  (the authority)
    schema/tuning.schema.ts     ← the TypeScript interfaces below + a runtime validator
    provenance.json             ← path → SourceTag, one entry per leaf; CI-enforced complete
  src/tuning/
    TimingAuthority.ts          ← load, deep-merge, freeze, proxy-audit, expose `T`
games/<theme>/
  theme.tuning.json             ← per-theme OVERRIDE layer, sparse; may only override
                                   keys whose schema entry has `themeOverridable: true`
```

Resolution order at boot, last wins:
`engine.tuning.json` → `theme.tuning.json` → `?tuningOverride=` URL patch (dev only, never in a
publish build) → `adjustableParams` live setters (colour/geometry only — see §2.5).

### 2.2 Reconciliation with what exists

| Existing artefact | Fate |
|---|---|
| `vicePresentationTuning.json` | **Becomes the seed.** A one-time migration script walks it, emits `engine.tuning.json` for every key that is engine-generic and `games/vice/theme.tuning.json` for every key that is Vice-specific (`activeInVice`, `viceValue`, `viceResolved*`, `theme/vice/*` paths). Keys flagged `activeInVice: false` are **dropped**, not migrated. The file is then deleted (§7). |
| `adjustableParams.ts` | **Kept, narrowed, and re-pointed.** It stays the NL-chat whitelist, but every entry gains `tuningPath: string` and `applyVisualParam` writes through the TimingAuthority instead of calling a bespoke setter. Its 44 colour/geometry params are unaffected; its 2 timing params (`expandWildMultiPopTime`, `reelSpeed`) become plain views onto `multiplier.land.totalMs` and `spin.cruise.speedMul`. **No third system.** |
| `src/config/symbolAnimations.ts` `FALLBACK_TIMINGS` | **Absorbed** into `tuning.symbol.*`. It is already the right shape (nested per-state durations + easing constants); it is simply in TypeScript instead of JSON and only reachable as a fallback. |
| `src/game/effects/LandingImpact.ts` defaults | **Absorbed** into `tuning.stop.landing.*`. |
| `src/data/viceSoundPreset.json` | **Kept as-is** and referenced by path from `theme.tuning.json`. It is Noski's finished mix and is already the live table; the docs note it supersedes `defaultSoundConfig.ts`, which had 10 contradicting values. Do not merge them — delete the loser (§7). |

### 2.3 The schema

```ts
// packages/engine/tuning/schema/tuning.schema.ts

/** Provenance. Every leaf in provenance.json carries exactly one of these. */
export type SourceTag =
  | 'EXT'   // frame-measured from a commercial recording; cite the game
  | 'SDK'   // read from GENERATOR PREVIEW source
  | 'SE'    // read from SLOT SE
  | 'S1'    // old vanilla build — baseline only, ILLEGAL as a shipped value
  | 'EST'   // arithmetic from tagged values; `derivation` is mandatory
  | 'GAP';  // unknown. A GAP-tagged key MUST NOT be read at runtime.

export interface Provenance {
  readonly src: SourceTag;
  /** For EXT: which measurement doc. e.g. 'mental' | 'blood-shadow-2'. */
  readonly game?: string;
  /** For EXT where the corpus diverges: the full observed range. */
  readonly range?: readonly [number, number];
  /** For EST: how it was computed. Rejected by CI if absent. */
  readonly derivation?: string;
  readonly note?: string;
}

/** Units. The type system carries the unit so a ms can never be assigned to a sec. */
export type Ms      = number & { readonly __u: 'ms' };
export type Sec     = number & { readonly __u: 's' };
export type Cells   = number & { readonly __u: 'cell' };   // fraction of ONE cell height
export type CellsW  = number & { readonly __u: 'cellW' };  // fraction of ONE cell width
export type Scale   = number & { readonly __u: 'scale' };  // multiplier on 1.0
export type Hz      = number & { readonly __u: 'hz' };
export type Ratio   = number & { readonly __u: 'ratio' };
export type XBet    = number & { readonly __u: 'xbet' };

/** A GSAP ease string. Constants are ALWAYS inline — 'back.out(2.5)', never 'back.out'. */
export type Ease = string;

// ────────────────────────────────────────────────────────────────────────────
export interface EngineTuning {
  readonly meta: TuningMeta;
  readonly grid: GridTuning;
  readonly spin: SpinTuning;
  readonly stop: StopTuning;
  readonly anticipation: AnticipationTuning;
  readonly win: WinTuning;
  readonly multiplier: MultiplierTuning;   // §5
  readonly transition: TransitionTuning;
  readonly audio: AudioTuning;
  readonly speed: SpeedTuning;             // turbo + reduced motion, one place
}

export interface TuningMeta {
  readonly schemaVersion: 2;
  readonly engineVersion: string;
  /** Design canvas every ART-SPACE pixel below is expressed against. */
  readonly designCanvas: { readonly w: 1920; readonly h: 1080 };
}

/** Nothing below is in raw px. Everything is a fraction of cell or of the design canvas. */
export interface GridTuning {
  readonly cols: number;
  readonly rows: number;
  /** cellH = symbolH + symbolGap. All Cells values multiply THIS. */
  readonly symbolHFrac: number;   // of cellH; SDK 110/116 = 0.9483
  readonly symbolGapFrac: number; // of cellH; SDK 6/116  = 0.0517
  readonly reelGapFrac: number;   // of cellW; SDK 8/120  = 0.0667
  readonly maskOverbleedCells: Cells; // SDK 2/116 = 0.01724
  readonly bufferSymbols: number;     // SDK 4
  /** min(availW/totalW, availH/totalH, cap) * factor, by pay model. */
  readonly fit: Readonly<Record<PayModel, { readonly factor: number; readonly cap: number; readonly sceneMarginFrac: number }>>;
}
export type PayModel = 'ways' | 'lines' | 'scatterpays' | 'cluster';

// ── SPIN ────────────────────────────────────────────────────────────────────
export interface SpinTuning {
  readonly pressToFirstMotionMs: Ms;
  readonly windup: WindupTuning;
  readonly rampUp: { readonly durationMs: Ms; readonly ease: Ease };
  readonly cruise: {
    /** Roll speed as FULL STRIP ROTATIONS per second. Keeps the law strip-length-relative. */
    readonly rotationsPerSecond: number;
    readonly speedMul: number;
    readonly speedMulPresets: Readonly<Record<'relaxed' | 'normal' | 'snappy', number>>;
    readonly speedMulClampMin: number;
    readonly direction: 'down' | 'up';
    readonly ease: Ease;         // 'none'
  };
  readonly blur: {
    readonly enabled: boolean;
    readonly strengthX: number;
    readonly strengthY: number;
    readonly quality: number;
    /** Release tween duration = the reel's own decel duration. */
    readonly releaseFollowsDecel: boolean;
  };
  /** Per-reel START delay, left→right, absolute from the spin tick. */
  readonly startStaggerMs: Ms;
  /** Host-latency mask. NOT a feel value — the real settle time dictates it. */
  readonly minRollBeforeStopMs: Ms;
}

export interface WindupTuning {
  readonly enabled: boolean;
  /** Counter-move BEFORE the roll, as a fraction of cell height. Positive = up. */
  readonly amplitudeCells: Cells;
  readonly durationMs: Ms;
  readonly ease: Ease;
  readonly apexHoldMs: Ms;
  readonly returnMs: Ms;
}

// ── STOP ────────────────────────────────────────────────────────────────────
export interface StopTuning {
  /** Absolute per-reel delays from the ONE stopOnStops tick, index = reel. */
  readonly staggerMs: readonly Ms[];
  readonly decel: { readonly durationMs: Ms; readonly ease: Ease };
  /** Extra full strip rotations below the congruent landing position. */
  readonly extraRotations: number;
  readonly overshootCells: Cells;
  readonly settle: { readonly durationMs: Ms; readonly ease: Ease };
  readonly landing: LandingTuning;
  readonly columnThunk: ImpulseTuning;
  readonly boardThud: BoardThudTuning;
  /** Held beat between the LAST reel resting and the win reveal starting. */
  readonly settleToRevealMs: Ms;
}

export interface LandingTuning {
  /** 'glow' = light the cell (EXT convention). 'squash' = deform the art (SDK legacy). */
  readonly mode: 'glow' | 'squash' | 'none';
  readonly glow: {
    readonly attackMs: Ms;
    readonly holdMs: Ms;
    readonly decayMs: Ms;
    /** Additive-blend clone of the symbol; peak alpha of the clone. */
    readonly peakAlpha: number;
    readonly peakScale: Scale;
  };
  /** Only read when mode === 'squash'. Kept so the legacy look stays reproducible. */
  readonly squash: {
    readonly downMs: Ms; readonly downEase: Ease; readonly compressScaleY: Scale;
    readonly upMs: Ms;   readonly upEase: Ease;   readonly overshootScaleY: Scale;
    readonly settleMs: Ms; readonly settleEase: Ease;
    readonly rotationKickDeg: number; readonly rotationKickMs: Ms; readonly rotationKickEase: Ease;
  };
  /** Which symbol kinds get the RICH landing vs the subtle settle. */
  readonly richFor: readonly SymbolKind[];
  readonly exemptFor: readonly SymbolKind[];
}
export type SymbolKind = 'royal' | 'low' | 'mid' | 'high' | 'wild' | 'scatter' | 'multiplier' | 'coin' | 'blocker';

export interface ImpulseTuning {
  readonly enabled: boolean;
  readonly amplitudeCells: Cells;
  readonly downMs: Ms; readonly downEase: Ease;
  readonly returnMs: Ms; readonly returnEase: Ease;
}
export interface BoardThudTuning extends ImpulseTuning {
  readonly lastReelAmplitudeCells: Cells;
  readonly lastReelReturnMs: Ms;
  readonly lastReelReturnEase: Ease;
  readonly oneAtATime: true;
}

// ── ANTICIPATION ────────────────────────────────────────────────────────────
export interface AnticipationTuning {
  readonly arm: {
    readonly minTriggerSymbols: number;
    readonly requiresPendingReel: boolean;
    readonly armDelayAfterPrevReelRestMs: Ms;
  };
  /**
   * 'constantSlow' = hold the reel at a REDUCED CRUISE SPEED, then stop normally (EXT).
   * 'longDecel'    = stretch the deceleration ramp (SDK legacy, produces a 7 s grind).
   */
  readonly mode: 'constantSlow' | 'longDecel';
  readonly constantSlow: {
    /** Cruise speed during the tease as a ratio of normal cruise. */
    readonly speedRatio: Ratio;
    readonly ignition: 'hardCut' | 'ramp';
    readonly ignitionMs: Ms;
  };
  /** Added hold per chained reel, index = tease index (0 = first teased reel). */
  readonly addedHoldMs: readonly Ms[];
  /** Hard cap. Beyond this index the ladder PLATEAUS at the last value. */
  readonly maxChainedReels: number;
  readonly intensityScale: Readonly<Record<'near' | 'trigger', number>>;
  readonly marquee: MarqueeTuning;
  readonly postResolveHoldMs: Ms;
}

export interface MarqueeTuning {
  readonly enabled: boolean;
  readonly form: 'edgeStrips' | 'fullFrame' | 'cellBorder' | 'none';
  readonly pulsePeriodMs: Ms;
  readonly luminanceSwingPct: number;
  readonly colourPeak: number;   // 0xRRGGBB
  readonly colourTrough: number;
  /** Camera dolly during the tease: scale = base + perStep * teaseIndex. */
  readonly cameraDolly: { readonly base: Scale; readonly perStep: number; readonly inMs: Ms; readonly releaseMs: Ms };
}

// ── WIN ─────────────────────────────────────────────────────────────────────
export interface WinTuning {
  readonly reveal: RevealTuning;
  readonly rollup: RollupTuning;
  readonly tiers: readonly WinTierTuning[];
  readonly marquee: WinMarqueeTuning;
  readonly floatingAmount: FloatingAmountTuning;
}

export interface RevealTuning {
  /** EXT convention is 'allAtOnce' (7 of 9 measured games). */
  readonly mode: 'allAtOnce' | 'sequential';
  readonly dimNonWinnersTo: number;       // 1 = no dim
  readonly dimMs: Ms;
  readonly dimEase: Ease;
  readonly highlightDrawInMs: Ms;
  readonly symbolPulsePeriodMs: Ms;
  readonly highlightPersists: boolean;
  /** Only read when mode === 'sequential'. */
  readonly sequential: {
    readonly firstConnectionHoldMs: Ms;
    readonly stepMs: Ms;
    readonly gapMs: Ms;
    readonly crossfade: boolean;
    readonly flashInMs: Ms;
    readonly order: 'ascendingAmount' | 'descendingAmount' | 'evaluatorOrder';
    /** Extra hold when a connection carries a multiplier. */
    readonly multipliedHoldMs: Ms;
  };
}

export interface RollupTuning {
  /** The counter must LAND ON and HOLD AT a tier threshold — EXT convention. */
  readonly landsExactlyOnThreshold: boolean;
  readonly thresholdHoldMs: Ms;
  readonly curve: 'linear' | 'easeOutPow' | 'smoothstep' | 'symmetricSigmoid' | 'piecewiseLinear';
  /** For 'easeOutPow': value = start + (target-start) * (1 - (1-t)^k). */
  readonly exponentK: number;
  /** For 'symmetricSigmoid': u^k / (u^k + (1-u)^k). */
  readonly sigmoidK: number;
  /** Per-band wall-clock. A band is one tier segment, not the whole win. */
  readonly bandDurationMs: Ms;
  /** Sub-tier (inline, no marquee) counter duration. */
  readonly inlineDurationMs: Ms;
  readonly updateHz: Hz;
  readonly balanceCommit: 'onComplete' | 'perTick';
  readonly balanceCommitDelayMs: Ms;
  readonly completionPunch: { readonly scale: Scale; readonly ms: Ms; readonly ease: Ease };
}

export interface WinTierTuning {
  readonly id: string;
  readonly thresholdXBet: XBet;
  readonly scale: Scale;            // marquee size step
  readonly shakePx: number;         // trauma max, DESIGN-CANVAS px
  readonly shakeRotRad: number;
  readonly countDurationMs: Ms;
  readonly holdDurationMs: Ms;
  readonly promotesMidCount: boolean;
}

export interface WinMarqueeTuning {
  readonly gateXBet: XBet;
  readonly stampLandMs: Ms;
  readonly countStartOffsetMs: Ms;
  readonly entranceFromScale: Scale;
  readonly entranceMs: Ms; readonly entranceEase: Ease;
  readonly entranceRotationRad: number;
  readonly promotion: { readonly punchScale: Scale; readonly ms: Ms; readonly ease: Ease; readonly flashScale: Scale; readonly flashMs: Ms };
  readonly restingPulse: { readonly amp: number; readonly omegaRadPerSec: number; readonly kickDecayPerSec: number };
  readonly trauma: { readonly decayPerSec: number; readonly exponent: 2 };
  readonly exitMs: Ms; readonly exitEase: Ease;
  readonly contentHeightFracOfShortEdge: number;
  readonly clickAdvanceDebounceMs: Ms;
}

export interface FloatingAmountTuning {
  readonly fontSizeCells: Cells;
  readonly riseCells: Cells;
  readonly fadeInMs: Ms;
  readonly scaleInFromScale: Scale; readonly scaleInMs: Ms; readonly scaleInEase: Ease;
  readonly riseMs: Ms; readonly riseEase: Ease;
  readonly fadeOutAtMs: Ms; readonly fadeOutMs: Ms;
}

// ── TRANSITIONS / AUDIO / SPEED ─────────────────────────────────────────────
export interface TransitionTuning {
  /** Multiplies BOTH durations AND timeline insert positions. 1 = original tempo. */
  readonly tempoScale: number;
  readonly iris: {
    readonly rDiagFormula: 'halfHypot';
    readonly outerFieldMul: number;
    readonly closeMs: Ms; readonly closeEase: Ease;
    readonly holdMs: Ms;
    readonly openMs: Ms;  readonly openEase: Ease;
  };
  readonly featureIn: {
    readonly boardToBlackoutMs: Ms;
    readonly blackoutToSplashMs: Ms;
    readonly splashHoldMs: Ms;
    readonly introCardEntranceMs: Ms;
    readonly introCardButtonDelayMs: Ms;
    readonly cardOutToFirstSpinMs: Ms;
    /** Silence beat before the reveal. Depth in dB relative to the bed. */
    readonly preRevealSilenceMs: Ms;
    readonly preRevealSilenceDb: number;
  };
  readonly featureOut: {
    readonly boardSettleToCreditMs: Ms;
    readonly boardDimToPanelMs: Ms;
    readonly dimToSummaryTextMs: Ms;
    readonly summaryFadeOutMs: Ms;
    readonly panelOutToBaseMs: Ms;
  };
}

export interface AudioTuning {
  readonly masterVolume: number;
  readonly duckMs: Ms;
  readonly unduckMs: Ms;
  readonly marqueeDuckMs: Ms;
  readonly marqueeUnduckMs: Ms;
  readonly spinLoopFadeStopMs: Ms;
  readonly spinLoopSafetyFadeMs: Ms;
  /** rate = 1 + min(n, clamp) * step. One entry per ladder. */
  readonly ladders: Readonly<Record<'scatterLand' | 'winStep' | 'tallyTick' | 'tierUp' | 'multiIncrement',
    { readonly step: number; readonly clamp: number; readonly humanizeRange: readonly [number, number] }>>;
}

export interface SpeedTuning {
  /** Turbo COMPRESSES. It never skips a beat class. */
  readonly turbo: {
    readonly mode: 'compress' | 'snap';
    /** Every duration in spin/stop is multiplied by this. */
    readonly durationScale: number;
    /** Every stagger is multiplied by this (may differ from durationScale). */
    readonly staggerScale: number;
    /** Beats that are DROPPED entirely in turbo, by name. Keep this list short. */
    readonly dropped: readonly string[];
    /** Slam-stop: second press while spinning. */
    readonly slamStopMs: Ms;
  };
  readonly reducedMotion: {
    readonly durationScale: number;
    readonly dropped: readonly string[];
    readonly marqueeHoldMs: Ms;
    readonly marqueeFadeMs: Ms;
  };
}
```

### 2.4 How the runtime reads it

```ts
// packages/engine/src/tuning/TimingAuthority.ts

import type { EngineTuning, Provenance, SourceTag } from '../../tuning/schema/tuning.schema';

export interface TuningLoadOptions {
  readonly engine: unknown;              // engine.tuning.json
  readonly theme?: unknown;              // games/<theme>/theme.tuning.json (sparse)
  readonly provenance: Readonly<Record<string, Provenance>>;
  readonly devOverride?: unknown;        // ?tuningOverride= — dev builds only
  /** Cell height in SCREEN px for the CURRENT layout. All Cells values resolve against it. */
  readonly cellHeightPx: number;
  readonly cellWidthPx: number;
  readonly mode: 'dev' | 'publish';
}

export interface TuningHandle {
  /** Deep-frozen, fully merged, schema-validated. Read it like a plain object. */
  readonly T: EngineTuning;
  /** Cells → screen px, at the CURRENT layout. Re-derived on resize. */
  px(cells: number): number;
  pxW(cellsW: number): number;
  /** ms → GSAP seconds, with the active speed profile already applied. */
  sec(ms: number, cls?: BeatClass): number;
  /** Every path read since boot. Dev + CI only. */
  readPaths(): ReadonlySet<string>;
  /** Paths in the schema that were never read. CI FAILS if non-empty. */
  unreadPaths(): readonly string[];
  /** Paths whose provenance is GAP and which were read anyway. Throws in publish builds. */
  gapReads(): readonly string[];
}

export type BeatClass =
  | 'spin' | 'stop' | 'landing' | 'anticipation'
  | 'reveal' | 'rollup' | 'marquee' | 'multiplier' | 'transition';

export function loadTuning(o: TuningLoadOptions): TuningHandle;

/** Speed profile is a PROPERTY OF THE AUTHORITY, not of each call site. */
export function setSpeedProfile(p: 'normal' | 'turbo' | 'reducedMotion'): void;
```

Three rules that make this different from `vicePresentationTuning.json`:

1. **The Proxy read-audit.** In `mode: 'dev'` the returned `T` is a recursive `Proxy` that records
   every accessed dotted path. `unreadPaths()` is asserted empty by a Playwright run that exercises
   base spin, tease, win tiers 1–4, feature in/out and multiplier land/increment/collect. **A key
   that nothing reads is a lie and fails CI.** This is the exact defect `vicePresentationTuning.json`
   has today, mechanised away.
2. **`GAP` is a runtime error, not a comment.** Reading a `GAP`-tagged path throws in a publish
   build. You cannot ship a fabricated timing because there is nothing to fabricate it into.
3. **`S1` is illegal.** The validator rejects `engine.tuning.json` if any leaf resolves to a
   provenance of `S1`. The old build can inform, never populate.

### 2.5 Boundary with `adjustableParams.ts`

`adjustableParams` keeps its 46-entry whitelist and its NL keyword mapping. It gains one field and
loses its bespoke setters:

```ts
export interface AdjustableParam {
  readonly id: string;
  readonly label: string;
  readonly layer: string;
  readonly type: 'enum' | 'number' | 'boolean' | 'color';
  readonly options?: readonly string[];
  readonly min?: number; readonly max?: number; readonly step?: number;
  readonly default: string | number | boolean;
  readonly description: string;
  readonly keywords?: readonly string[];
  /** NEW — dotted path into EngineTuning, or into the theme's style block. */
  readonly tuningPath: string;
  /** NEW — false for anything that changes a duration, easing or scale factor.
   *  Feel is authored, not chat-tunable. Colour and geometry are chat-tunable. */
  readonly liveAdjustable: boolean;
}
```

Rule: **`liveAdjustable: true` for colour, opacity, hue, border width, corner radius, art size.
`false` for every `Ms`, `Ease`, `Scale` and `Cells` value.** A chat prompt cannot retune the feel;
it can retheme the look. That is the whole point of having one authority.

### 2.6 The shipping base-spin cycle, resolved

5 reels, 116 px cell height at the current layout. `t = 0` is the button press. **Default house
style: blood-shadow-2 (Nolimit City)** — the most completely specified spin in the corpus. Every
row is either `[EXT]` from that game, `[EXT]` from a named other game where blood-shadow-2 is
silent, or `[SDK]` where the corpus does not speak.

| t (ms) | Event | Value | Src |
|---|---|---|---|
| 0 | press; `spin-start` audio | — | — |
| 33 | first pixel of motion | 33 ms | `[EXT blood-shadow-2]`; corpus range `[0, 55]` |
| 33 → 233 | **windup**: reels move UP against the roll | 0.401 cells = 46.5 px, `ease_out`, 200 ms | `[EXT blood-shadow-2]` |
| 233 → 275 | apex hold | 42 ms | `[EXT blood-shadow-2]` |
| 275 → 408 | return to origin | 133 ms | `[EXT blood-shadow-2]` |
| 408 → 433 | accelerate through origin to cruise | 25 ms | `[EST]` = 433 − 408, both `[EXT blood-shadow-2]` |
| 433 | cruise reached | `press_to_full_speed_ms 433` | `[EXT blood-shadow-2]` |
| per reel | start stagger, left→right | 12.5 ms/reel, total spread 50 ms | `[EXT blood-shadow-2]` |
| cruise | roll law | `positionsPerSecond = stripLen × 1.5 × speedMul` | `[SDK]` — keep, it is strip-length-relative |
| cruise | motion blur | `BlurFilter` X 0 / Y 9, per-reel container | `[SDK]`; blur presence `[EXT]` 8 of 10 |
| — | minimum roll before `stopOn` | host latency, not a feel value | `[SDK]` mock 900 ms |
| **stop cascade**, absolute from the one `stopOnStops` tick | | | |
| +0 | reel 0 brakes | brake 75 ms | `[EXT punk-rocker]`; blood-shadow-2 stops in a single frame — 75 is the conservative end of `[0, 75]` |
| +75 | reel 0 overshoots | 0.12 cells = 13.9 px, downward | `[EXT punk-rocker 0.121]`; corpus range `[0.053, 0.195]` |
| +75 → +165 | reel 0 settles back | 90 ms, damped, ζ ≈ 0.6, 6 Hz | `[EXT punk-rocker]` settle 150 ms from peak; `[EXT mental]` 50 ms median, 33–84; 90 = midpoint `[EST]` |
| +75 | reel 0 landing **glow** (not squash) | attack 0 ms, decay 167 ms | `[EXT blood-shadow-2]`; `[EXT mental]` glow 300 ms median, 267–366 |
| +217 / +417 / +567 / +717 | reels 1–4 brake, tapering gaps `[216.7, 200, 150, 150]` | last reel brakes at +717 | `[EXT blood-shadow-2]` |
| +807 | board at rest | = 717 + 75 + 15 | `[EST]` |
| +807 → +1687 | **held beat** before the win reveal | 880 ms | `[EXT san-quentin]`; corpus range `[100, 1050]`, median ≈ 880 |
| +1687 | reveal, **all at once** | non-winner dim 1.0 (no dim), draw-in 150 ms | `[EXT punk-rocker]` highlight_draw_in_ms; mode `[EXT]` 7 of 9 |
| +1687 | symbol win sheets start and are **allowed to finish** | 48 frames @ 12 fps = 4.00 s | `[SDK]` |
| +1687 → +2437 | inline counter, sub-15× wins | 750 ms | `[EXT motor-ways]`; `[EXT graffiti-ways]` 1317 ms |
| +1687 | marquee gate, wins ≥ 15× bet | see §1.4 absolute timeline | `[SDK]` gate + `[EXT]` band durations |

Resulting base cycle, press → board at rest: **433 + 717 + 90 ≈ 1240 ms** `[EST]`, against the
measured corpus: 1350–1534 (graffiti-ways), 1563 (true-grit), 2233–2467 median 2417 (mental),
3283 (punk-rocker). We land at the fast end, which is correct for a game whose stop is a slam.
Today the same cycle is **433 (none) + 600 stagger + 820 decel + 180 bounce = 1600 ms of which
1000 ms is one reel slowing down** `[SDK]`.

---

## 3. The theme boundary

**Goal: a new theme is a manifest plus an atlas swap.** Here is the exact file list, and then the
exact places it breaks down today.

### 3.1 Engine-generic — written once, never per theme

```
packages/engine/
  tuning/engine.tuning.json          the authority (§2)
  tuning/schema/tuning.schema.ts
  tuning/provenance.json
  src/tuning/TimingAuthority.ts
  src/reel/Reel.ts                   roll law, buffers, mask, stop maths       [SDK, FROZEN]
  src/reel/ReelSet.ts                stagger, tease ladder, board thud
  src/reel/Symbol.ts                 states: idle|landing|win|featured|static
  src/reel/SymbolAtlas.ts            atlas loader + spritesheet clip resolver
  src/fx/LandingGlow.ts              replaces LandingImpact (mode:'glow')
  src/fx/Anticipation.ts             constantSlow + marquee + camera dolly
  src/fx/Trauma.ts                   shake model: offset = max * trauma^2 * rand
  src/win/Reveal.ts                  allAtOnce | sequential
  src/win/Rollup.ts                  5 curves, threshold landing + hold
  src/win/Marquee.ts                 ex-WinCelebration.ts, de-Viced
  src/multiplier/MultiplierField.ts  §5 — the state machine
  src/multiplier/MultiplierArt.ts    ex-multiArt.ts, verbatim
  src/round/RoundPlayer.ts           §4 — the event interpreter
  src/round/adapters/StakeBook.ts    §4 — book/event → RoundScript
  src/round/adapters/ChainSession.ts §4 — on-chain session → RoundScript
  src/audio/SoundManager.ts          bus, duck, exclusive groups, ladders
  src/ui/*                           control bar, buy overlay, paytable, autoplay
```

### 3.2 Per theme — authored

```
games/<theme>/
  theme.manifest.json         identity, grid, pay model, symbol table, feature set
  theme.tuning.json           SPARSE override of engine.tuning.json (see the rule below)
  math/                       reel strips, paytable, feature model, sim output
    manifest.json
    books_<mode>.jsonl.zst    (Stake target only)
    lookUpTable_<mode>_0.csv  (Stake target only)
  audio/
    sound.preset.json         event → file + volume + rate (the viceSoundPreset shape)
    *.ogg
  art/
    symbols.atlas.json        + symbols.atlas.png   — one atlas, clips named by SymbolState
    multi/x2.png … x500.png   — the 499 badge PNGs (already exist, Downloads\multi.zip)
    frame.webp                + frame.window.json (the alpha-measured transparent hole)
    bg_base.webp  bg_fs.webp  (+ optional *_anim_N.webp loop frames)
    logo.webp
    tiers/{big,mega,epic,max}.webp  + plate.webp + win.webp
    intro/*.webp              + intro.layers.json (cx/cy on the 1920×1080 design canvas)
```

**The sparse-override rule.** `theme.tuning.json` may only contain keys whose schema entry is
`themeOverridable: true`. That set is deliberately small:

| Overridable | Not overridable |
|---|---|
| `grid.cols`, `grid.rows`, `grid.fit[payModel]` | every `Ms`, `Ease` and `Cells` in `spin`, `stop`, `anticipation.constantSlow` |
| `win.tiers[].thresholdXBet` and `.id` | `win.tiers[].countDurationMs`, `.holdDurationMs`, `.scale`, `.shakePx` |
| `multiplier.colourRamp` (art-driven) | `multiplier.land.*`, `multiplier.increment.*` |
| `anticipation.marquee.form`, `.colourPeak`, `.colourTrough` | `anticipation.marquee.pulsePeriodMs`, `anticipation.addedHoldMs` |
| `transition.featureIn.splashHoldMs` (content-length-driven) | `transition.iris.*`, `transition.tempoScale` |
| `audio` file paths and per-event volumes | `audio.duckMs`, `audio.ladders.*` |

Rationale: **feel is engine property, identity is theme property.** If reel-stop settle can be
overridden per theme, we will have five different settle values within a month and the "AAA feel"
becomes per-theme luck again.

### 3.3 Where it breaks down — precisely

1. **252 theme-name branches in the engine** (`PixiApp.ts` 119, `App.tsx` 58, `ReelSet.ts` 53,
   `BonusBuyOverlay.tsx` 21, `BottomBar.tsx` 1) `[SDK]`. Every one is a place a new theme forks
   code instead of writing a manifest. These must go to zero before "manifest + atlas" is true.
   `AnimatedSymbol.ts` at 0 occurrences proves it is achievable.

2. **Feature mechanics are not manifestable and will not be.** `viceSpin.ts` (545 lines),
   `plantFeature.ts`, `holdAndWin.ts`, `sushiClusterSpin.ts`, `fruitStacksSpin.ts` implement
   *different games*, not different skins. A tumbling cluster game and a ways game with expanding
   wild towers do not share a spin body. **Honest boundary: the manifest covers grid, symbols, pay
   model, art, audio, tiers, thresholds and the multiplier field. It does NOT cover the feature
   body.** A new mechanic is a new `FeatureModule` implementing the §4 interface — code, reviewed,
   with its own tests. Budget it as such. Reskinning an existing mechanic is a manifest; inventing
   one is not.

3. **Symbol count and roles are hard-wired.** `src/config/symbols.ts` fixes a 10-symbol enum
   (`WILD, SCATTER, HIGH_A, HIGH_B, MID_C, MID_D, LOW_E, LOW_F, LOW_G, COIN`) `[SDK]`, and
   `AnimatedSymbol.ts:842` special-cases `scatter 1.2, others 1.0` on top of the per-id size map.
   A theme with 12 symbols or two scatters needs a code change. Fix: symbols become a manifest array
   with a `kind: SymbolKind` field, and every special case keys off `kind`, never off an id.

4. **Art geometry that must be measured, not declared.** The frame's transparent window is passed
   explicitly (`App.tsx:412`) because it was measured from the 1500×1500 art's alpha channel `[SDK]`.
   The expanding-wild column art must be exactly 512×2560 (5×5) or 512×1484 (5×3) `[SDK]`. These are
   real per-theme authoring constraints; they belong in `theme.manifest.json` with a **build-time
   validator that opens the PNG and checks them**, not in a README.

5. **Intro screens are hand-placed layer sets.** `introLayers.json` places 18 layers for the Vice
   game intro by `cx/cy` on the 1920×1080 canvas `[SDK]`. This is per-theme authoring work of a few
   hours, not an atlas swap. Accept it; keep it declarative.

6. **500 multiplier PNGs at ~750 KB each is 392 MB of source art** `[SDK: Downloads\multi.zip,
   501 files, 392 035 164 bytes]`. Shipping it raw is not viable. It must go through a build step
   (WebP q80 + a value-bucketed subset — see §5.6).

---

## 4. The event model

One round description, three producers, one consumer. The presentation layer never talks to a
wallet, a chain or an RGS.

### 4.1 The contract

```ts
// packages/engine/src/round/RoundScript.ts

/** Money is always integer minor units. Never a float, never a Number for a total. */
export type Minor = bigint;

/** WHAT HAPPENED. Produced by math (local sim, Stake book, or on-chain session).
 *  Contains NO timing. Timing comes from the TimingAuthority. */
export interface RoundScript {
  readonly roundId: string;
  readonly mode: string;                 // 'base' | 'bonus3' | 'bonus4' | 'ante' | ...
  readonly wager: Minor;
  readonly currencyDecimals: number;
  /** Authoritative. The presentation must end on exactly this. */
  readonly totalWin: Minor;
  readonly capped: boolean;
  readonly steps: readonly RoundStep[];
}

export type RoundStep =
  | RevealStep
  | WinStep
  | MultiplierStep
  | TumbleStep
  | FeatureEnterStep
  | FeatureSpinStep
  | FeatureExitStep
  | TotalStep;

export interface StepBase {
  readonly index: number;
  /** For Stake resume: the book event index this step maps to. */
  readonly bookEventIndex?: number;
}

export interface RevealStep extends StepBase {
  readonly kind: 'reveal';
  /** [reel][row] symbol ids. Ragged rows allowed (Mental-style variable heights). */
  readonly board: readonly (readonly number[])[];
  /** Cells the presentation should treat as anticipation triggers. */
  readonly triggerCells: readonly CellRef[];
  /** True when this board is scored. Cosmetic buy-mode boards are false. */
  readonly evaluated: boolean;
}

export interface CellRef { readonly reel: number; readonly row: number }

export interface WinStep extends StepBase {
  readonly kind: 'win';
  readonly connections: readonly Connection[];
  /** Sum of connections AFTER multipliers. */
  readonly amount: Minor;
  /** Running round total after this step. Monotone non-decreasing. */
  readonly cumulative: Minor;
}

export interface Connection {
  readonly cells: readonly CellRef[];
  readonly symbol: number;
  readonly count: number;
  readonly ways?: number;
  readonly baseAmount: Minor;
  readonly multiplier: number;       // 1 = none
  readonly amount: Minor;            // baseAmount * multiplier, already quantized
}

export interface MultiplierStep extends StepBase {
  readonly kind: 'multiplier';
  readonly op: 'land' | 'increment' | 'collect' | 'apply' | 'clear';
  readonly targets: readonly MultiplierTarget[];
  /** For 'collect'/'apply': where the value goes. */
  readonly sink?: MultiplierSink;
  /** Global multiplier AFTER this step, when the field is global rather than per-cell. */
  readonly globalAfter?: number;
}

export interface MultiplierTarget {
  readonly cell: CellRef;
  readonly from: number;             // 1 when landing
  readonly to: number;
  readonly sticky: boolean;
}

export type MultiplierSink =
  | { readonly kind: 'globalMeter' }
  | { readonly kind: 'cell'; readonly cell: CellRef }
  | { readonly kind: 'winLabel' }
  | { readonly kind: 'totalWin' };

export interface TumbleStep extends StepBase {
  readonly kind: 'tumble';
  readonly removed: readonly CellRef[];
  readonly refill: readonly (readonly number[])[];
}

export interface FeatureEnterStep extends StepBase {
  readonly kind: 'featureEnter';
  readonly featureId: string;
  readonly spinsAwarded: number;
  readonly triggerCells: readonly CellRef[];
}

export interface FeatureSpinStep extends StepBase {
  readonly kind: 'featureSpin';
  readonly spinIndex: number;
  readonly spinsRemaining: number;
  readonly retriggerAdded: number;
  readonly inner: readonly RoundStep[];   // reveal / win / multiplier for this spin
}

export interface FeatureExitStep extends StepBase {
  readonly kind: 'featureExit';
  readonly featureId: string;
  readonly featureTotal: Minor;
}

export interface TotalStep extends StepBase {
  readonly kind: 'total';
  readonly amount: Minor;                 // MUST equal RoundScript.totalWin
}
```

### 4.2 The producers

```ts
export interface RoundSource {
  readonly id: 'local' | 'stake' | 'chain';
  authenticate(): Promise<SourceConfig>;
  play(wager: Minor, mode: string): Promise<RoundScript>;
  /** Stake: POST /wallet/end-round. Chain: no-op. Local: no-op. */
  endRound(): Promise<void>;
  /** Stake: POST /bet/event with the last played index — resume checkpoint. */
  checkpoint?(bookEventIndex: number): void;
}

export interface SourceConfig {
  readonly balance: Minor;
  readonly currency: string;
  readonly decimals: number;
  readonly betLevels: readonly Minor[];
  readonly jurisdiction: { readonly disabledTurbo: boolean; readonly socialCasino: boolean };
  /** A round left open by a previous session — must be replayed before a new spin. */
  readonly resumeRound: RoundScript | null;
}
```

**Stake adapter — the mapping is 1:1 with the existing `SLOT SE` book schema** `[SE]`:

| Stake book event | `RoundStep` |
|---|---|
| `{type:'reveal', board, scatters, evaluated}` | `RevealStep` (`triggerCells` = scatter cells) |
| `{type:'winInfo', wins[...]}` | `WinStep` |
| `{type:'freeSpinTrigger', scatters, spins}` | `FeatureEnterStep` |
| `{type:'fsSpin', baseWin, multWin, multiplier, ...}` | `FeatureSpinStep` + inner `MultiplierStep{op:'increment'}` |
| `{type:'setTotalWin', amount}` | `FeatureExitStep` |
| `{type:'finalWin', amount, capped}` | `TotalStep` |

Money rule inherited verbatim from `SLOT SE` `[SE]`: amounts are integer ×100 base-bet multiples;
`cumWin_k = round(cumFloat_k × 100)` is monotone non-decreasing and every displayed per-step win is
the **delta of that cumulative quantization**, so displayed wins always sum to `setTotalWin`. Port
this to `Minor` and keep the invariant as an assertion in `RoundPlayer`.

Chain adapter: `HostApiV1.openSession({wager, gameData})` → poll `HostSnapshotV1.sessions.items` for
`isSettled` → decode `raw.gameState` into the same `RoundScript` `[SDK: src/bridge/types.ts]`. The
existing `decodeVice.ts` is exactly this decoder; it just needs to emit `RoundScript` instead of a
bespoke outcome object.

### 4.3 The consumer

```ts
export interface RoundPlayer {
  /** Plays a script to completion. Resolves when the board is at rest and the
   *  balance has been committed. Rejects only on abort. */
  play(script: RoundScript, ctx: PlayContext): Promise<void>;
  /** Second spin-button press. Compresses the remaining schedule; never skips a beat class. */
  slamStop(): void;
  /** New round / navigation. Kills every tween and resolves play() silently. */
  abort(): void;
}

export interface PlayContext {
  readonly speed: 'normal' | 'turbo' | 'reducedMotion';
  readonly onBalanceCommit: (amount: Minor) => void;
  readonly onCheckpoint: (bookEventIndex: number) => void;
  readonly onPhase: (p: RoundPhase) => void;
}

export type RoundPhase =
  | 'idle' | 'windup' | 'rolling' | 'stopping' | 'anticipating'
  | 'settled' | 'revealing' | 'rollingUp' | 'marquee'
  | 'featureIn' | 'inFeature' | 'featureOut';
```

Abort discipline, ported from `PixiApp` `[SDK]`: a monotonically increasing `_winRevealId` token is
captured at sequence start and re-checked before every step; a stale token returns silently
mid-step. Keep it — it is the only reason the current build survives fast re-spinning.

### 4.4 Why one game ships to both

`RoundScript` carries no timing, no easing and no asset reference. `SLOT SE` produces it from a
pre-computed book; the chain host produces it from a settled session; the local simulator produces
it from `math.js` directly. The presentation layer is byte-identical across all three, so parity
testing is a diff of `RoundScript` streams, not a visual comparison. `SLOT SE/math/test-parity.js`
and `test-round-parity.js` already do exactly this at the math layer `[SE]` — extend them to assert
`RoundScript` equality.

---

## 5. The multiplier subsystem

The loudest complaint, and it does not exist. What exists today `[SDK]`: a badge that rides on an
**expanding wild tower only**, driven by `ReelSet.setTowerMultiplier(Map<reelIdx, mult>)`, art from a
5-frame strip (x1…x5), lock-pop 0.42 s. There is no per-cell multiplier field, no increment, no
value-tier ramp, no collect, no impact and no sticky idle.

**The art already exists:** `Downloads\multi.zip`, 501 entries, `multi/x2.png` … `multi/x500.png`,
392 035 164 bytes total, ~460 KB (low values) to ~960 KB (3-digit values) each `[SDK]`. The loader
already exists: `src/config/multiArt.ts` — on-demand, cached, in-flight-shared, with the
`minHeightFrac` floor that keeps a ×500 from rendering flatter than a ×3 `[SDK]`. **What is missing
is the timing and the state machine.**

### 5.1 The measured evidence, in full

Ten games. Seven report a multiplier. Here is every number the corpus contains:

| Game | Studio | Land / reveal | Increment | Colour by value | Collect travel | Sticky |
|---|---|---|---|---|---|---|
| san-quentin | Nolimit City | total **533 ms**: punch-up **200 ms**, settle **200 ms**, peak scale **1.6 ±0.15** | — | `null` | **false** | persists across round |
| blood-shadow-2 | Nolimit City | badge appears **67 ms** after land, scale-in **0 ms** (hard cut), orange-on-black | — | only ×2 observed | **explicitly false** | true |
| punk-rocker | — | impact flash **17 ms**, badge readable **117 ms**, smoke clear **380 ms**, total event **516 ms** | — | **false** (red rect always) | **false** | — |
| tombstone | Nolimit City | — | punch scale **1.16**, settle **317 ms**, no undershoot, **value already correct on the punch frame** | **false** | `null` | global, persistent, rising 1→19 |
| true-grit | — | — | blank gap **50 ms**, value-swap→punch-peak **150 ms**, total **500 ms**, scale **1.15 ±0.05**, delay after board lock **420 ms**, yellow starburst rays | **true** — steel-blue-grey low → red-orange + outer glow high, flip observed between **6× and 25×** | **0 ms** | — |
| mental | Nolimit City | — | — | `null` | `null` | rail of ×N chips, right edge |
| graffiti-ways | Colorful Play | — | — | **false** (white) | `null` | per-cell ways badge |

**Conventions — where the corpus agrees, non-negotiable:**

- **Increment punch scale is 1.15.** true-grit 1.15 ±0.05 and tombstone 1.16, two independent
  studios, no overlap in mechanic. This is the tightest agreement in the entire corpus.
- **The value is correct on the punch frame.** tombstone states it explicitly; true-grit's 50 ms
  blank gap achieves the same thing by hiding the old value before showing the new one. **Do not
  count up inside the punch.** The number swaps, then the badge punches.
- **There is no collect-travel animation.** Four of four games that report it say no
  (`collect_travel_exists: false`, `collect_travel_animation: false`, `travelToTarget: false`,
  `collect_travel_ms: 0`). The value is applied where it stands.
- **Colour does not vary by value** in 4 of 5 games that report it. true-grit is the lone exception.

**Divergences — pick one, state which studio you are copying:**

- Land reveal: **hard cut, 0 ms scale-in** (blood-shadow-2, Nolimit) vs **200 ms punch to 1.6**
  (san-quentin, also Nolimit) vs **516 ms with a smoke clear** (punk-rocker). Same studio, two
  answers — this is a per-game choice, not a house rule.
- Colour ramp: one flip somewhere in `[6, 25]` (true-grit) vs none.

**Gaps — do not invent:**

- Sticky idle animation on a resting badge: **`[GAP]`**. Not one measurement doc records an idle
  loop on a multiplier badge. The nearest tagged value we own is the marquee resting pulse
  (`amp 0.03`, `ω 2.6 rad/s`) `[SDK]`, which is a different object.
- Collect travel duration, path shape and impact: **`[GAP]`**, because no measured game does it.
- Multi-step colour ramp breakpoints above one flip: **`[GAP]`**.
- Turbo compression ratio for multiplier beats: **`[GAP]`**.

### 5.2 The state machine

```ts
// packages/engine/src/multiplier/MultiplierField.ts

export type MultiplierPhase =
  | 'absent'      // no badge on this cell
  | 'landing'     // land tween running
  | 'resting'     // sticky, on board, idle
  | 'incrementing'// value change tween running
  | 'collecting'  // travelling to a sink (OFF by default — see §5.1)
  | 'applying'    // impact at the sink
  | 'clearing';   // fade out

export interface MultiplierCellState {
  readonly cell: CellRef;
  readonly value: number;          // >= 2. 1 means no badge.
  readonly phase: MultiplierPhase;
  readonly sticky: boolean;
  /** Index into MultiplierTuning.colourRamp. Recomputed on every value change. */
  readonly tier: number;
}

export interface MultiplierFieldApi {
  /** Idempotent. Called from a MultiplierStep{op:'land'}. */
  land(targets: readonly MultiplierTarget[]): Promise<void>;
  /** from → to on existing badges. Never animates the digits. */
  increment(targets: readonly MultiplierTarget[]): Promise<void>;
  /** Default no-op travel: fires impact() at the sink immediately (EXT convention). */
  collect(targets: readonly MultiplierTarget[], sink: MultiplierSink): Promise<void>;
  /** The receiving object's reaction. Always runs, travel or not. */
  applyImpact(sink: MultiplierSink, total: number): Promise<void>;
  clear(cells: readonly CellRef[]): Promise<void>;
  /** Every non-sticky badge, at end of spin. */
  clearNonSticky(): Promise<void>;
  readonly states: ReadonlyMap<string, MultiplierCellState>;
}
```

Legal transitions — anything else throws in dev:

```
absent      → landing
landing     → resting
resting     → incrementing | collecting | clearing
incrementing→ resting
collecting  → applying
applying    → resting (sticky) | clearing (non-sticky)
clearing    → absent
```

Ordering rule: within one `MultiplierStep`, targets fire **left→right, then top→bottom**, staggered
by `tuning.multiplier.cellStaggerMs`. Never simultaneously — "nothing moves in perfect unison" is a
checklist item and the corpus has stagger everywhere it has a group.

### 5.3 The tuning block

```ts
export interface MultiplierTuning {
  /** Art sizing. Ported verbatim from multiArt.ts — it is already correct. */
  readonly art: {
    readonly heightFrac: number;      // of cell height
    readonly maxWidthFrac: number;    // of cell width
    readonly minHeightFrac: number;   // FLOOR — beats maxWidthFrac on conflict
    readonly anchor: readonly [number, number];
    /** Where the badge sits inside the cell, as a fraction of cell w/h. */
    readonly slotXFrac: number;
    readonly slotYFrac: number;
  };

  readonly cellStaggerMs: Ms;

  readonly land: {
    /** 'hardCut' = blood-shadow-2 (Nolimit). 'punch' = san-quentin (Nolimit). */
    readonly mode: 'hardCut' | 'punch';
    readonly delayAfterCellRestMs: Ms;
    readonly dropCells: Cells;          // fall-in distance; 0 = no drop
    readonly dropMs: Ms;  readonly dropEase: Ease;
    readonly punchToScale: Scale;
    readonly punchMs: Ms; readonly punchEase: Ease;
    readonly settleMs: Ms; readonly settleEase: Ease;
    /** The cell under the badge flexes once so both read as one impact. */
    readonly hostFlex: { readonly fromScaleX: Scale; readonly fromScaleY: Scale; readonly ms: Ms; readonly ease: Ease };
  };

  readonly increment: {
    /** Old value hidden before the new one appears. NEVER tween the digits. */
    readonly blankGapMs: Ms;
    readonly swapToPeakMs: Ms;
    readonly peakScale: Scale;
    readonly peakEase: Ease;
    readonly settleMs: Ms;
    readonly settleEase: Ease;
    readonly totalMs: Ms;
    readonly delayAfterBoardLockMs: Ms;
    readonly burst: { readonly enabled: boolean; readonly style: 'starburst' | 'flash' | 'none'; readonly ms: Ms };
  };

  readonly colourRamp: readonly ColourStop[];

  readonly collect: {
    /** DEFAULT FALSE. 0 of 4 measured games animate a travel. */
    readonly travelEnabled: boolean;
    readonly travelMs: Ms;              // GAP-tagged until measured
    readonly travelEase: Ease;
    readonly travelArcCells: Cells;
    readonly ghostMatchesRestingSize: boolean;  // true — size must not jump on lift-off
  };

  readonly impact: {
    readonly sinkPunchScale: Scale;
    readonly sinkPunchMs: Ms;
    readonly sinkPunchEase: Ease;
    /** Board-wide trauma kick when the total lands. Uses the §3.1 Trauma model. */
    readonly traumaPx: number;
    readonly traumaDecayPerSec: number;
  };

  readonly stickyIdle: {
    /** GAP: no measured game shows an idle on a resting badge. Default OFF. */
    readonly enabled: boolean;
    readonly amp: number;
    readonly omegaRadPerSec: number;
  };

  readonly clear: { readonly ms: Ms; readonly ease: Ease; readonly liftCells: Cells };
}

export interface ColourStop {
  /** Applies to values >= this. Ramp is sorted ascending, first match from the top wins. */
  readonly minValue: number;
  readonly id: string;
  /** Art directory for this band. Our 499 PNGs bake the colour in, so this is
   *  a DIRECTORY switch, not a tint. */
  readonly artDir: string;
  /** Optional additive glow behind the badge for the high band. */
  readonly glow: { readonly enabled: boolean; readonly colour: number; readonly alpha: number; readonly radiusCells: Cells } | null;
}
```

### 5.4 Shipping values

Every one tagged. Where the corpus diverges the chosen value is named with its studio.

```jsonc
// engine.tuning.json  →  multiplier
{
  "art": {
    "heightFrac":    0.30,   // [SDK] multiArt.ts
    "maxWidthFrac":  0.62,   // [SDK]
    "minHeightFrac": 0.30,   // [SDK] the floor; without it x500 rendered 42px vs x3 at 85px
    "anchor": [0.5, 0.5],
    "slotXFrac": 0.50,       // [SDK] tower badge is centred
    "slotYFrac": 0.86        // [SDK] lower third, clears vertical symbol lettering
  },

  "cellStaggerMs": 70,       // [SDK] waysImmersive stagger 0.07s — the only group stagger we own

  "land": {
    "mode": "punch",                 // [EXT san-quentin]. hardCut is [EXT blood-shadow-2]; pick one per theme.
    "delayAfterCellRestMs": 67,      // [EXT blood-shadow-2] badge_appear_after_land_ms
    "dropCells": 0.10,               // [SDK] expandingWildReveal lockPop dropDistance = reelH * 0.10
    "dropMs": 176,                   // [SDK] 0.42s * 0.42
    "dropEase": "power3.out",        // [SDK]
    "punchToScale": 1.50,            // [EXT san-quentin 1.6 ±0.15] ∩ [SDK 1.45] → 1.50 sits in both
    "punchMs": 200,                  // [EXT san-quentin] punchUpMs
    "punchEase": "power2.out",       // [SDK]
    "settleMs": 200,                 // [EXT san-quentin] punchSettleMs
    "settleEase": "back.out(3)",     // [SDK]
    "hostFlex": { "fromScaleX": 1.05, "fromScaleY": 0.95, "ms": 294, "ease": "elastic.out(1, 0.45)" } // [SDK] towerFlex
  },
  // Total land = 67 + 200 + 200 = 467 ms  [EST]. Corroborated by [EXT san-quentin] 533 ms
  // and [EXT punk-rocker] 516 ms total event.

  "increment": {
    "blankGapMs": 50,                // [EXT true-grit]
    "swapToPeakMs": 150,             // [EXT true-grit] value_swap_to_punch_peak_ms
    "peakScale": 1.15,               // [EXT true-grit 1.15 ±0.05] AND [EXT tombstone 1.16] — CONVENTION
    "peakEase": "back.out(2.2)",     // [SDK] rampValuesIfEverEnabled scaleInEase
    "settleMs": 300,                 // [EST] 500 total − 50 blank − 150 rise. Corroborated by [EXT tombstone] 317 ms.
    "settleEase": "power2.out",      // [SDK]
    "totalMs": 500,                  // [EXT true-grit] increment_total_ms
    "delayAfterBoardLockMs": 420,    // [EXT true-grit]
    "burst": { "enabled": true, "style": "starburst", "ms": 300 }  // [EXT true-grit] yellow starburst rays; duration [EST] = settleMs
  },

  "colourRamp": [
    { "minValue": 2,  "id": "low",  "artDir": "art/multi/",      "glow": null },
    { "minValue": 10, "id": "high", "artDir": "art/multi-hot/",
      "glow": { "enabled": true, "colour": 16729156, "alpha": 0.55, "radiusCells": 0.22 } }
  ],
  // [EXT true-grit] is the ONLY colour ramp in the corpus: steel-blue-grey low →
  // red-orange + outer glow high, flip observed between 6x and 25x. 10 is [EST],
  // chosen inside that bracket. 4 of 5 other games do NOT colour by value —
  // a theme may set colourRamp to a single stop and be correct.
  // A ramp with more than 2 bands is [GAP]: nothing measured supports it.

  "collect": {
    "travelEnabled": false,          // [EXT] 0 of 4 games animate a travel
    "travelMs": null,                // [GAP] — reading this in a publish build throws
    "travelEase": "power2.inOut",
    "travelArcCells": 0.0,
    "ghostMatchesRestingSize": true  // [SDK] multiArt.ts: "they have to be the same size or the value visibly jumps"
  },

  "impact": {
    "sinkPunchScale": 1.22,          // [SDK] pulseTowerBadges tickPulse
    "sinkPunchMs": 160,              // [SDK]
    "sinkPunchEase": "power2.out",   // [SDK]
    "traumaPx": 5,                   // [SDK] WinCelebration shake[1] (MEGA) — design-canvas px
    "traumaDecayPerSec": 1.6         // [SDK] trauma model
  },

  "stickyIdle": { "enabled": false, "amp": 0.03, "omegaRadPerSec": 2.6 },
  // [GAP]. amp/omega are [SDK] marquee restingPulse, kept only so a theme that
  // switches it on has a tagged starting point. Default OFF.

  "clear": { "ms": 260, "ease": "power2.in", "liftCells": 0.16 }
  // [SDK] marquee skip fade 0.26s + tierWord exit lift 18px on a ~116px cell = 0.155
}
```

### 5.5 The four beats, written out

**Land** (cell rests at `t = 0`):

| t (ms) | What |
|---|---|
| 0 | reel cell reaches its integer stop |
| 67 | badge spawns at `slotY − 0.10 cell`, alpha 0, scale 0.35 |
| 67→243 | drop to `slotY`, alpha→1, `power3.out`; **in parallel** scale 0.35→1.50, `power2.out`, 200 ms |
| 267 | host cell flexes `(1.05, 0.95) → (1.0, 1.0)`, `elastic.out(1, 0.45)`, 294 ms |
| 267→467 | scale 1.50→1.00, `back.out(3)` |
| 467 | at rest. Audio `multi-land` fires at **t = 67**, not at 0. |

**Increment** (board locked at `t = 0`):

| t (ms) | What |
|---|---|
| 420 | increment armed `[EXT true-grit]` |
| 420→470 | badge alpha→0 (**blank gap**, 50 ms). The old value must not be visible when the new one appears. |
| 470 | texture swapped to `x<newValue>`, alpha→1 at scale 1.0. **The digits never tween.** |
| 470→620 | scale 1.00→1.15, `back.out(2.2)`; starburst spawns at 470 |
| 620→920 | scale 1.15→1.00, `power2.out`; starburst decays over 300 ms |
| 920 | at rest. Audio `multi-increment` at 470, rate `1 + min(step, 8) × 0.09` `[SDK ladder]` |

**Collect** (default path — no travel):

| t (ms) | What |
|---|---|
| 0 | `applyImpact(sink, total)` |
| 0→160 | sink punches 1.00→1.22→1.00, `power2.out` `[SDK]` |
| 0 | board trauma 5 px, decay 1.6/s → fully settled at **625 ms** `[EST: 1/1.6]` |
| 0 | audio `multi-apply` |

If a theme sets `travelEnabled: true` it must supply `travelMs` with its own `[EXT]` measurement.
The engine will refuse to read a `[GAP]` value in a publish build.

**Sticky idle:** nothing. The badge sits still. This is the measured behaviour and it is also the
cheapest correct answer. If it must move, that requires a new measurement first.

### 5.6 The 499 PNGs — build pipeline

392 MB of source art cannot ship. The build step:

1. `art/multi/x<n>.png` → WebP q80, longest edge clamped so that at a 116 px cell and
   `heightFrac 0.30` the badge is 34.8 px tall at `resolution: 2` → **target 128 px tall source**
   `[EST: 34.8 × 2 = 69.6 px, rounded to the next power-of-two-friendly 128 for mipmaps]`.
2. Ship **only the values the math can produce.** Read `math/manifest.json`, collect the reachable
   multiplier set, and emit exactly those files. A game whose ladder is 2,3,5,10,15,25 ships 6 files,
   not 499. The loader is already on-demand and cached, so unreachable values simply never resolve.
3. For a game that genuinely counts every integer 2…500 (the Sushi case the loader was written for),
   emit the full set at 128 px WebP and lean on the existing on-demand cache. Budget check:
   499 × ~14 KB at 128 px q80 `[EST]` ≈ 7 MB, versus 392 MB raw.
4. A build-time validator asserts every value in the reachable set has a file, and that no file
   exists outside it.

---

## 6. Build order, with the verification gate at each step

Every step has a **machine-checkable** exit condition. "Looks better" is not an exit condition.

| # | Step | Verified by |
|---|---|---|
| 0 | **Extract the engine.** Move `Reel.ts`, `ReelSet.ts`, `AnimatedSymbol.ts`, `WinCelebration.ts`, `SoundManager.ts`, `multiArt.ts` into `packages/engine`. Nothing else. | `grep -c 'vice\|crackfarm\|fruitstacks\|sushi'` over `packages/engine/src` returns **0**. Today over these six files it returns **54** (`ReelSet.ts` 53, `WinCelebration.ts` 1, the other four already 0) `[SDK]` — so this step is 54 edits, not a rewrite. The 198 remaining hits live in `PixiApp.ts` and `App.tsx`, which are §7 demolition targets, not engine files. |
| 1 | **Stand up the TimingAuthority.** Migrate `vicePresentationTuning.json` → `engine.tuning.json` + `provenance.json`. Every leaf tagged. Delete every `activeInVice:false` key. | Schema validator passes. `provenance.json` covers 100% of leaves. No leaf tagged `S1`. Migration script output diffed against the source JSON by a human once, then the source is deleted. |
| 2 | **Wire the authority.** Replace every timing literal in the engine with a `T.` read. | `unreadPaths()` is empty after the Playwright feel-suite. `grep -nE '\b(0\.[0-9]+\|[0-9]{2,4})\s*[,)]' packages/engine/src` finds no bare duration outside `tuning/`. |
| 3 | **Math in the simulator, no art.** Pay model → weights → paytable → feature model. | Bucket histogram (SKILL.md §Verification targets) matches the target volatility class over ≥10 M spins. RTP within 0.2 pp. `P(maxWin) > 0`. Criticality gate: free-spin branching factor **A < 0.80** — the `BUY.boost` defect in `STATUS.md` was exactly this, 3076% RTP two taps from the lobby. |
| 4 | **RoundScript adapters.** Local sim, Stake book, chain session all emit `RoundScript`. | `test-round-parity.js` extended: the three sources produce byte-identical `RoundScript` for the same seed. `sum(WinStep.amount) === TotalStep.amount` asserted on 100 k rounds. |
| 5 | **Engine skeleton, coloured boxes.** Full spin lifecycle, windup, stop cascade, tease, reveal, rollup, marquee, multiplier field — all on labelled rectangles. | **The board must already feel right as boxes.** Gate: a 60 fps capture of 20 base spins, PTS-measured, agrees with `engine.tuning.json` within ±1 frame on: press→first motion, windup apex, per-reel land times, overshoot recovery, settle→reveal beat. This is the same measurement protocol as the corpus, turned on ourselves. |
| 6 | **Anticipation + win presentation.** `constantSlow` tease, `allAtOnce` reveal, threshold-landing rollup, 5-tier marquee. | Automated tier walk: force wins at 0.9×, 2×, 8×, 14.9×, 15×, 24.9×, 25×, 99×, 100×, cap−1, cap. Assert the correct tier fires, the counter **lands exactly on** each threshold and holds `thresholdHoldMs`, and MAX is decided in BigInt. |
| 7 | **Multiplier subsystem.** §5, on boxes, with the badge PNGs. | State-machine transition test: every illegal transition throws. Timing capture of land/increment matches §5.5 within ±1 frame. `collect.travelMs` read attempt in a publish build throws. |
| 8 | **Audio.** Every event in the manifest wired. | Event-coverage test: play 500 rounds headless, assert every `soundEvents` registry id fired at least once and no event fired at volume 0 unless explicitly `muted: true` in the theme preset. (Today 6 of the tally family ship at volume 0 — that is 6 silent moments.) |
| 9 | **Art swap.** Atlas, backgrounds, frame, tiers, intro layers. Symbol animations are part of this step. | Manifest validator: atlas contains a clip for every declared `SymbolState` of every symbol; frame alpha window matches `frame.window.json`; wild-column art dimensions match the grid; every reachable multiplier value has a file. |
| 10 | **Screens.** Intro, paytable, rules, buy menu, autoplay, history. | Compliance checklist from `references/ux/01`. Portrait + landscape render with safe-area insets. |
| 11 | **Feel checklist + math re-verify.** | All 19 items in `SKILL.md` pass/fail list. Bucket histogram re-run against the shipped math module, not a copy. |

Steps 0–2 are the whole thesis. If they are skipped, step 5's gate cannot be met, because there is
nothing authoritative to compare a capture against.

---

## 7. What to delete

Direct list. Each of these is a liability, not an asset.

| Delete | Why |
|---|---|
| `src/data/vicePresentationTuning.json` | **After** the §2 migration, not before. Keeping both is how the two contradicting audio tables happened (`defaultSoundConfig.ts` shipped 10 values that disagreed with the live preset — `ambient-music` 0.06 vs 0.35, `wild-land` 0.8 vs 0.09, `free-spin-trigger` 1.0 vs 0.59). Two sources of truth always produce a wrong one. |
| `src/audio/defaultSoundConfig.ts` volume table | Superseded by `viceSoundPreset.json`, which is the table the app actually loads. The file's own documentation says so. Keep the *event id list*, delete the volumes. |
| The per-combination tally in `PixiApp.playWinSequence` (lines ~3693–3764) | 7 of 9 measured games reveal **all at once**. 64 KB of the tuning file describes this path. It is the largest single source of "the game feels slow". Replace with `RevealTuning.mode = 'allAtOnce'` + the `settleToRevealMs` held beat. Keep the sequential path behind the flag for the two studios that do use it (motor-ways, san-quentin) — but it is **off by default**. |
| `LandingImpact` squash/stretch as the default (`squashMul 1.7`, `stretchMul 1.6`, `rotationMul 1.8`, resulting in `scaleY 0.626 / scaleX 1.597 / 5.4°`) | `landing_squash_stretch: false` in every game that reports it (mental, blood-shadow-2, punk-rocker, true-grit). Deforming baked symbol art is the single most "AI-made" tell in the build. Replace with `LandingTuning.mode = 'glow'`; keep `mode:'squash'` reachable so the old look is reproducible but never default. |
| The `longDecel` tease model (`ReelSet.ts:1836-1876`) | It produces a worst case of **9.56 s** from `stopOnStops` to the last reel resting, with the reel visibly grinding down over a 7.38 s deceleration ramp. Nothing in the corpus decelerates for longer than ~1 s; they hold a **constant reduced speed** (bushido: 0.233× normal, hard-cut ignition, 1 frame) and then stop normally. Replace with `AnticipationTuning.mode = 'constantSlow'`. |
| `Reel.snapTo()` as the turbo implementation | Turbo currently deletes stagger, deceleration, overshoot, per-symbol landing, column thunk, board thud **and the entire near-miss tease**. That is not a fast game, it is a different game. Replace with `SpeedTuning.turbo.mode = 'compress'`. (The compression ratio is `[GAP]` — measure a turbo session before shipping a number.) |
| `BUY.boost` / `MODE.BOOST` in the `SLOT 1` lineage and anything that inherits it | 3076% buy RTP, 95.94% cap-hit rate, reachable in two taps, and mapped to an on-chain slot at `onchain.js:47`. `STATUS.md` documents it fully. Do not port it. If a boost mode is wanted, it goes in `math.js` where the simulator covers it, with `A < 0.80`. |
| `src/data/math_vice_heat.json.bak` and `.precert` | Two stale copies of the live math next to the live math. Version control is the archive. |
| `src/config/noskiVisualParamsSnapshot.json` | A localStorage dump committed as source. It is state, not configuration. |
| The 252 theme-name branches | Not one delete, but the standing rule: **every new `if (game === '<theme>')` in `packages/engine` is rejected in review.** Themes configure; they do not branch. |
| `src/shims/react-i18next.tsx` | A shim for a dependency the build does not use. Either adopt i18n properly (it is a compliance requirement in most jurisdictions) or remove the shim. |
| `scratchpad_presets/`, `scratchpad_sushi/`, `scratchpad_sushi_wave2/`, `scratchpad_vice_bonus/`, `dev-inbox/`, `extracted/`, `dist/`, `dist-vice/` | Build output and scratch committed to the repo. |

**Not deleted, explicitly:** `Reel.ts` (frozen and correct), `WinCelebration.ts` (the best code in the
repo — it moves and gets de-Viced, it does not get rewritten), `multiArt.ts` (moves verbatim),
`viceSoundPreset.json` (the real mix), the whole `SLOT SE/math` pipeline, and `adjustableParams.ts`
(narrowed, not removed).

---

## 8. Open gaps — measure, never invent

These are the values a build session will reach for and not find. Each one blocks a specific
decision. None of them may be filled with a plausible number.

| Gap | Blocks | How to close |
|---|---|---|
| Turbo compression ratio | `SpeedTuning.turbo.durationScale` / `.staggerScale` | Record a turbo session on 2 of the corpus games. `turbo_cycle_ms` is `null` in all 10 docs. |
| Multiplier collect travel (duration, path, impact) | `multiplier.collect.*` | No measured game does it. Either find a game that does (Hacksaw's collect-style features are the likely candidate) and measure it, or ship `travelEnabled: false` and stop asking. |
| Sticky-badge idle | `multiplier.stickyIdle.*` | Frame-measure a resting badge over ≥3 s in any game that has one (mental's Dead rail, tombstone's global meter). |
| Colour-ramp breakpoints beyond one flip | `multiplier.colourRamp[2..]` | Only true-grit ramps, and only once, somewhere in `[6, 25]`. A 3+ band ramp has zero support. |
| Reel-stop stagger **taper** | `stop.staggerMs[]` | blood-shadow-2 tapers `[216.7, 200, 150, 150]`; mental does not (median 292, spread 233–434). Is the taper a Nolimit house rule or per-game? Needs 3 more Nolimit measurements. |
| Windup as a house rule | `spin.windup.enabled` per theme | 4 of 10 have it (0.085–0.401 cells). It correlates with Nolimit (0.374, 0.401). Confirm against Hacksaw and Pragmatic before making it the engine default. |
| Pragmatic timings entirely | the `[EXT]` column for tumble/ante games | `STATUS.md`: 4 Pragmatic measurements are missing (dog house, big bass splash, wild storm, savage santa). `references/games/gates-of-olympus-1000/CLONE-SPEC.md` is fully specified and is the only Pragmatic source we own. |
| Anticipation audio | `audio` events during a tease | Only blood-shadow-2 characterises it (broadband noise bed, 500–8000 Hz, onset −13 ms from trigger, 860 ms, resolves when the last reel lands). Mental reports `anticipation_audio: null`. |
| Per-event A/V offset | audio scheduling | `per_event_av_offset_ms: null` in every doc. Every corpus file is VFR (32–57 fps against a 60 fps container), so this cannot be recovered from the existing recordings — it needs a 60 fps CFR OBS capture per `references/_corpus/01-CAPTURE-PROTOCOL.md`. |

One process note that belongs here: **the existing corpus is variable frame rate.** Frame counting
is invalid on every current file; all timings above are PTS-derived and carry ±1 frame at
16.7 ms best case, 33.3 ms worst. Any new measurement must be OBS at 60 fps CFR before it is
allowed into `provenance.json` as `[EXT]`.
