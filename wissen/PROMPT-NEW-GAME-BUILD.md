# Prompt for the new build chat — copy everything below the line

---

## MISSION

Build the complete raw game — engine, grid, spin, multipliers, win presentation, bonus buy cards,
intro, rules — for a modern slot that feels **smooth and expensive**. Theme-swappable, no bespoke
per-theme edits.

**The math is solved and documented. Do not re-tune it. FEEL is the entire job.**

The owner's complaint, verbatim:

> "Mein Problem liegt nicht an Math, sondern dass sich die Games vom Timing, vom Spin, Marquees,
> Spritesheets einfach hochwertiger anfühlen. Die Spritesheet-Settings sind nie clean genug,
> abgehackt, Timing laggy, es ist einfach weird, Spin nicht ultra clean. Multi poppt langsamer,
> weirder, schlecht animiert."

**This is two separate diseases and they have two separate cures.**

*Wrong values* feel wrong but run smoothly. Fixed by the Golden Timing Table.
*Choppiness* feels cheap no matter how perfect the values are. Fixed by the render pipeline.

Both have now been diagnosed against real measurements and against the actual code. Nothing below
is a guess. **Do not invent a single timing value.** If a number is not in the library, measure it
from the corpus and add it — that is what the library is for.

---

## THE FIVE THINGS THAT ARE ACTUALLY BROKEN

Each is confirmed with a file and line, or measured across the corpus. Fix these and most of the
problem is gone.

### 1. The reel speed is derived from the math strip length — `Reel.ts:149`

```ts
const speed = len * 1.5   // len = math strip length
```

Vice's strips are 42 / 652 / 2577 entries, so the same code rolls at **1.05 / 16.3 / 64.4 cell
heights per frame**. Past ~0.5 cells/frame this is temporal aliasing, not motion — no blur filter
can rescue it. Every one of those frames also rebuilds all 35 visible cells.

Fastest measured commercial reel in the whole corpus: **Bushido 29.3 cells/s**. Then Punk Rocker
20.4, Hazakura 14.9, Motor Ways 7.5. **Per second, not per frame.**

**Fix:** define cruise speed in **cells per second**, identical for base and free spins, decoupled
from strip length. Target 20 cells/s (≈50 ms per symbol pass).

### 2. Every spritesheet frame gets its own GPU texture — `PixiApp.ts:1773-1796`

`sliceSheetHD` gives each animation frame its own `<canvas>`, its own `TextureSource` and its own
lazily-generated mip chain. A 48-frame win sheet is **48 separate GPU textures, uploaded one per
frame while the animation is playing** — 48 hitches on first playthrough, and one broken batch per
frame forever after.

This is the direct, sufficient cause of "Spritesheets nie clean genug, abgehackt".

**Fix:** one atlas texture, frames as sub-rectangles (`Texture` with a `frame` rect on a shared
`TextureSource`), uploaded once via `renderer.prepare` before first play.

### 3. The brake opens faster than the roll — `Reel.ts`, documented at `ReelSet.ts:2069-2074`

The stop opens at `v0 = 3D/T` with `D = mod + 2·len`, i.e. **5–7× the roll velocity at the exact
frame it should begin slowing**. The lurch is already described in a comment in your own repo and
was never fixed, because `Reel.ts` is treated as frozen. Unfreeze it.

### 4. Symbols squash, stretch and rotate on landing. Real slots never do.

**10 of 10 measured games have zero squash/stretch on landing.** Bushido's cross-correlation floor
is 0.9957 — arithmetically impossible if symbol height changed. No measured game rotates a landing
symbol at all.

GENERATOR PREVIEW squashes to `scaleY 0.626` (−37.4%), stretches to `1.288` (+28.8%), and adds a
**5.4° rotation kick**. SLOT 1 does 1.18/0.82 → 0.92/1.10.

**This is the single loudest "AI-made" tell in the build.**

**Fix — a post-rest, non-translating beat:**
- low symbols: white flash, 0 ms attack, **167 ms linear decay**
- premium: uniform swell **1.000 → 1.155 over 179 ms**, back over 243 ms, never below 1.0
- scatter: **17 ms attack, 166 ms decay** blow-out

### 5. The multiplier pop is 25% too big and missing the beat that makes it read

Measured increment, `[EXT n=5]`:

```
old value shrinks out              66 ms
BOTH VALUES ABSENT             33–50 ms   ← the hole is what makes the punch land
new value scales in           150–200 ms, peak ×1.15–1.16
settles                       200–317 ms, NO undershoot
──────────────────────────────────────────
total                         270–533 ms
```

The digits already read the **new** number on the punch frame. No count-up, no tween. **Never a
cross-fade** — the 33–50 ms gap is the whole effect.

Yours: `expandWildMultiPop = 1.45 over 0.42 s`. Too big, and no gap.

**First appearance is a different, much bigger event:** ×1.60 ±0.15 peak, 200 ms up, 200 ms settle,
533 ms total. Four times the increment punch.

**And multipliers never travel.** 7 of 7 games with a measurable answer have no collect or flight
animation — they apply in place. SLOT 1's 1608 ms `multiplyWin`, built around a 320 ms token
flight, must be deleted. This overrules the older recommendation in `references/feel/06`, which was
pre-measurement reasoning; measured beats derived.

---

## READ THESE FIRST

The `slot-forge` skill is installed globally and loads automatically. Source:
`C:\Users\noski\Desktop\SLOT SKILL`.

**Tier 1 — before writing any code:**

1. `SKILL.md` — the Golden Timing Table, now filled with `[EXT]` measured values alongside the
   `[S1]` baseline so every gap is visible. Plus hard rules and the feel checklist.
2. `references/feel/07-render-pipeline-smoothness.md` — the render diagnosis, every finding with
   file:line, real TypeScript for each fix, plus a runtime instrumentation module with pass criteria
3. `references/_corpus/measurements/00-CROSS-GAME-TIMING.md` — every timing parameter across 11
   games, each row marked **convention** (they agree, copy it) or **choice** (they diverge, we decide)
4. `references/_corpus/measurements/00-FEEL-GAP-REPORT.md` — what the recordings do, what our build
   does instead, ranked by quality gain per hour of work
5. `ARCHITECTURE-FUSION.md` — how the existing SDK and the discovered knowledge combine: the timing
   authority, the theme boundary, the event model, the multiplier subsystem, what to delete

**Tier 2 — when you reach that part:**

- `references/feel/06-multiplier-symbol-and-feature-feedback.md`
- `references/feel/02-anticipation-teasers-and-marquees.md`
- `references/feel/04-sound-design-and-audio-layering.md`
- `references/feel/05-animation-tech-spritesheets-spine-pixi.md`
- `references/games/gates-of-olympus-1000/CLONE-SPEC.md` — a complete commercial game specified
  from its own rules screens, with measured timings and a runnable math model in `model/`
- `references/ux/02-production-pipeline-and-asset-generation.md`

---

## MEASURED CONVENTIONS — copy these, they are not preferences

From 11 frame-measured commercial games. Full per-game spread in `00-CROSS-GAME-TIMING.md`.

| Moment | Measured | Ours today |
|---|---|---|
| Press → first reel motion | **≤55 ms, target 33 ms** | ≤60 ms — fine |
| Spin-up to cruise | **83–433 ms, median 317** | n/a |
| Cruise speed | **7.5–29.3 cells/s** | 60 cells **per frame** |
| Reel start stagger | **0–133 ms** | 70 ms |
| Per-reel stop stagger | **95–467 ms, median 292** | 70 ms |
| Stop overshoot | **0.05–0.22 cell, median 0.12** — in *cells*, never % of travel | 4.87% of travel |
| Overshoot bounces | **exactly 1** | — |
| Bounce curve | `offset(s) = A·4·s·(1−s)`, A = 0.12·cell, 150 ms | outBack on whole fall |
| Landing effect | **brightness transient in place, 33–300 ms** | squash/stretch/rotate |
| Squash/stretch | **never** (8 of 8 tested) | −37% / +29% |
| Press → board settled | **1350–3434 ms, median 2165** | 710 ms |
| Anticipation, family B | **one reel held +2422 to +3760 ms** (7–9× normal gap), 4 of 6 games | 200 ms |
| Win reveal | **all-at-once in 8 of 11.** Sequenced: 350–675 ms/connection, 0–150 ms gap | 910 ms + 150, minority mode |
| Roll-up | **fixed duration per band**, rate derived. Normal 580–1850 ms (median 900), big ~4000±800 | — |
| Counter freeze at tier swap | **470–700 ms pinned on the exact round number** (15.00, not 15.03) | none |
| First win tier | **10–25× bet**, steps ≈×2, top 100–500× | 15/75/120, tops at 120× |
| Feature trigger freeze | **600–2800 ms** | none |
| Silence/duck before big reveal | **200–3100 ms at −3 to −20 dB, 10 of 10 games**, sting returns +7 to +19 dB | none |
| Blinking marquee | **does not exist** (6 of 6 measured have none) | — |
| Scatter land flash | **17 ms attack, +63 to +114% luminance, 166–434 ms decay** | 600 ms glow loop |

**Turbo is a total blank** — every game shows the control, not one recording ever presses it. Do
not scale tweens by a guessed factor. Adjacent evidence: Hazakura's *bought* spin runs the stop
cadence at 120 ms/reel instead of 210 (×0.57) with turbo off, which suggests these games
**compress rather than skip** — but that is not a turbo number.

---

## CODEBASES

### `C:\Users\noski\Downloads\GENERATOR PREVIEW` — build on this

Vite + TypeScript + React + PixiJS.

- `src/data/vicePresentationTuning.json` — 227 KB of GSAP timelines, eases and geometry on a
  **1920×1080 art canvas**, times in seconds, eases as verbatim GSAP strings. Read it fully.
  `ARCHITECTURE-FUSION.md` assesses which parts are good and which are the problem.
- `src/game/` — `PixiApp.ts` 327 KB · `ReelSet.ts` 285 KB · `AnimatedSymbol.ts` 64 KB ·
  `WinCelebration.ts` 42 KB · `viceSpin.ts` · `effects/tease/teasePack.ts`
- `src/ui/BonusBuyOverlay.tsx` 55 KB · `src/ui/controlbar/BottomBar.tsx` 49 KB
- `src/audio/SoundManager.ts` + `src/data/themeSoundLibrary.json` 163 KB
- `src/registries/` · `src/config/adjustableParams.ts` · `src/studio/`

Canonical scaling — keep it:

```ts
ART_W = 1920, ART_H = 1080
bgRootScale = Math.max(sw / 1920, sh / 1080)          // COVER
fgRootScale = Math.min(sw / 1920, sh / 1080) * 0.98   // CONTAIN
badgeScale  = Math.max(0.6, Math.min(2, Math.min(sw, sh) / 720)) * sizeMul
```

Known render defects to fix, all confirmed: two competing rAF clocks (a third on
`visibilitychange`) · **zero `renderer.prepare` calls anywhere** · blur attached and detached per
spin with no `filterArea`, running at 2× resolution · per-frame allocation · `sortableChildren`
with a `zIndex` write per symbol change · `resolution` hardcoded to exactly 2, the DPR read is
decorative.

Done right already, do not "fix": reel integration is genuinely time-based (GSAP `ease:'none'`),
no `roundPixels` anywhere, float Y preserved, sheet players are ms-driven. Two residuals: an
off-by-one bucket width at `AnimatedSymbol.ts:697-703`, and a hardcoded `animationSpeed = 0.25`
(15 fps) that beats badly against 144 Hz.

The **old** `SLOT 1` build handles resolution correctly — exact device-pixel mapping with integer
CSS sizes at `main.js:68-84`. Port that back.

### `C:\Users\noski\Downloads\SLOT SE` — the Stake Engine integration to inherit

Working: `math/` with generated books and lookup tables (`books_base.jsonl.zst`,
`lookUpTable_base_0.csv`, plus bonus3/bonus4/boost), `frontend/`, `mock-rgs/`, `publish/`, and
`calibrate.js` / `verify.js` / `test-parity.js`.

Take: the RGS client (`frontend/src/rgs.js`), the book/event consumption pattern, the mock RGS, the
parity tests. Do not take its rendering.

### `C:\Users\noski\Downloads\vice-heat-GAME-2026-08-05` — the host contract

```json
{ "presentation": { "mode": "full-iframe", "minHeight": 720 },
  "capabilities": { "openSession": true, "cancelStuckRandomness": true, "resize": true } }
```

Match exactly. Handoff notes in `vice-heat-HANDOFF-2026-08-05`.

### Themes and assets that already exist

Vice Heat art under `GENERATOR PREVIEW/dist-vice` and `scratchpad_vice_bonus`. Fruit-stacks and
sushi assets in `C:\Users\noski\Downloads`. **Multiplier badge art for every value from ×2 to ×500
is already done** — 500 PNGs in `multi.zip`, coloured variants in `multis_2x_500x_farbig.zip`. The
art is not the gap. The timing and the state machine are.

---

## REFERENCE FOOTAGE

`C:\Users\noski\Desktop\SLOT REF CORPUS`

- `pragmatic-08-08/` — 10 Pragmatic games, videos **plus the rules and paytable screens already
  isolated as PNGs**
- `ways/` and `pay lines/` — 23 recordings from Nolimit City, Relax, Paperclip, Colorful Play

**All recordings are variable frame rate.** Containers claim 60/1; real rates are 32–57.6 fps.
Frame counting is invalid. Measure via presentation timestamps, or normalise only the segment under
measurement with `-vsync cfr -r 60`. Commands in `references/_corpus/00-reference-recordings-index.md`.

ffmpeg: `C:\Users\noski\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.1-full_build\bin`

Low-CPU method: fast-seek single frames (`-ss` before `-i`). 15 seeks across a 2-minute file takes
about 7 seconds. **The owner games on this machine — do not decode whole files, do not run long
builds without saying so first.**

Caveat on the corpus: **7 of the 11 measured games are Nolimit City.** Rows resting on that bloc
alone are flagged in the cross-game table. Pragmatic is represented by Gates of Olympus 1000 only.

---

## HARD CONSTRAINTS

- **Max win 10 000×.** Not 15 000×.
- **1920×1080 design canvas**, cover for background, contain for foreground.
- **`full-iframe`, minHeight 720.**
- **No `Math.random()` in the outcome path.** Injected `rng() -> [0,1)`. Cosmetic randomness must
  be commented as such.
- **Grid-relative sizing only.** Fractions of cell or grid, never raw pixels.
- **One implementation of the pay evaluation**, imported by both game and simulator. A fast path
  needs a differential test. See `references/_audit/04-simulator-drift.md` for what happens
  otherwise: a shipped mode returning thousands of percent RTP went unnoticed for exactly this
  reason, because it lived in the render layer where no simulator could see it.
- **Every rule lives inside the math module.** A rule in the render layer is invisible to
  simulation and will not be caught.

---

## DELIVERABLE

The complete raw game, theme-swappable:

grid and reels with the full spin lifecycle · symbol landing and win animations for every symbol ·
multiplier land, increment, value-tier colour ramp, in-place apply, impact · anticipation ·
win presentation with the full tier ladder and roll-up · free spins with trigger beat, intro card,
round, outro · bonus buy cards and confirmation · intro screen, rules, paytable, bet menu, autoplay ·
sound wired for every event · responsive desktop / mobile landscape / mobile portrait.

A new theme must be a manifest plus an atlas swap.

## BEFORE DECLARING IT DONE

1. Run the feel checklist in `SKILL.md`. Every item is pass/fail against a number.
2. Run the runtime instrumentation module from `references/feel/07-render-pipeline-smoothness.md`
   and meet its pass criteria. **Smoothness gets measured, not asserted.** Frame time, GC pauses,
   draw calls, texture uploads.

---

## THE RULE THAT MATTERS MOST

If a timing value is missing from the library, **measure it from the corpus and add it to the
library**. Do not pick something that looks right. Picking something that looks right is exactly
what produced every previous disappointing build.
