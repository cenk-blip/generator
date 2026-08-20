# Diagnosis — why the current build feels AI-made and pays flat

Derived directly from `SLOT 1/src/config.js` and `generator-export/`. This is the *starting
position*. Nothing here is a target. Every finding below is a defect to be closed against
externally sourced values in `references/feel/`, `references/mechanics/` and `references/math/`.

Confidence: `[MEASURED]` = read from the config/source. `[DERIVED]` = computed from measured
values. `[ASSESSMENT]` = judgement, flagged as such.

---

## A. Feel defects

### A1. Symbol animations are switched off entirely — build blocker

`src/config.js:70` — `const SYMBOL_ANIM = {};` `[MEASURED]`

The template exists (`SYMBOL_ANIM_OLD`, 6×5 sheets, 30 frames, 256 px, 60 fps, 500 ms) but is
disabled. The comment records why: the baked sheets were made for a previous character set
(rapper / biker / handcuffs / whiskey), do not match the current prison symbols, and the 38 MB
of assets were deleted from the repo. Nothing replaced them.

Consequence: no landing animation, no win animation. Wins fall back to a generic pulse.
`[DERIVED]`

**A slot with static symbols cannot feel good at any timing quality.** This alone accounts for
a large share of the "AI-made" impression. It is listed as hard rule 6 in `SKILL.md`.

### A2. No multiplier feedback exists at any level

The entire `TIMING` block (`src/config.js:140-155`) contains **zero** constants for multiplier
increment, pop, collect, travel or impact. `[MEASURED]`

The free-spins multiplier is a HUD number that changes. There is no punch, no colour ramp by
value, no sound, no collect animation. `[DERIVED]`

This is the owner's stated complaint verbatim ("kein pop animation auf multi") and it is
structurally true — the parameters do not exist to be tuned.

### A3. Win tier ladder tops out at 120× on a 10 000× game

Tiers: 15× / 75× / 120×. `[MEASURED]`

A 130× win and a 2 000× win present identically. There is no escalation above the third tier,
so the game has no way to communicate that something extraordinary happened — precisely the
moments that make a slot memorable. `[ASSESSMENT]`

Modern builds run 5–6 tiers with the top tier positioned near the cap. `[BASE]` — real
per-studio thresholds pending in `references/feel/03-win-presentation-and-celebration-tiers.md`.

### A4. Audio is two loops plus procedural synthesis

`assets/audio/` contains exactly `music_loop.ogg` (165 KB) and `sweat_loop.ogg` (153 KB).
Everything else is generated in `src/sound.js` via Web Audio. `[MEASURED]`

Missing by inspection: per-reel-stop pitch ladder, distinct anticipation stop, scatter land
cue, tumble escalation, multiplier pop, per-tier stingers, counter roll-up tick that tracks
the count, music layer swap on big wins, and music ducking. `[DERIVED]`

Procedural audio is a legitimate choice — it ships zero assets and is a real advantage for
fast reskinning. The defect is not the method, it is the coverage.

### A5. Anticipation was tuned *down*, and only fires on scatter

`sweatSlow` was reduced from 2.4 to 1.7. `[MEASURED]`

Anticipation triggers only on `>= 2 scatters`. No anticipation exists for any other outcome —
no multiplier symbol tease, no collect tease, no near-complete-way tease. `[MEASURED]`

Reducing the slow factor is the classic reaction to anticipation that *feels bad* — but the
usual cause is a missing audio/visual payoff, not excessive duration. Cutting the duration
removes the tension without fixing the payoff. `[ASSESSMENT]`

---

## B. Math defects — the 1000× problem

Stated profile in `src/config.js:174`: RTP 96.0%, hit rate 80%, FS trigger 1-in-141,
base RTP ~22.5%, FS RTP ~73.5%, `PAY_SCALE 0.003134`, `MAX_WIN_X 10000`. `[MEASURED]`

### B1. An 80% hit rate is the primary defect

```
avg win per hitting spin = base RTP / hit rate = 0.225 / 0.80 = 0.28x bet
```
`[DERIVED]`

Four spins in five return **less than the stake**. The base game is spending 22.5 percentage
points of RTP to produce a stream of sub-stake returns that feel like activity but are
economically a slow loss. That RTP is then unavailable to fund the tail.

An 80% hit rate is a *low-volatility* figure. It is structurally incompatible with the
high-volatility, fat-tail behaviour the owner wants. `[ASSESSMENT]`

Target zone pending in `references/math/02-benchmark-table-modern-slots.md`; the working
baseline for a modern high-volatility slot is 20–28%, and for the Nolimit tier 12–20%.

### B2. Additive multiplier growth cannot produce a heavy tail

`FREESPINS.multiplier = { start: 2, perSpin: 3, max: 5000 }` `[MEASURED]`

Over a 10-spin feature the multiplier takes the values 2, 5, 8, 11, 14, 17, 20, 23, 26, 29.
Sum 155, mean 15.5×. Growth is **linear in spin count**. `[DERIVED]`

For the mean feature to approach the 10 000× cap under linear multiplier growth, the
underlying pre-multiplier win would have to be implausibly large. The cap is therefore
approached only through very long retriggered features, which are themselves rare —
the tail decays fast and the cap is effectively decorative. `[ASSESSMENT]`

A heavy, roughly lognormal tail requires **compounding**, not summation:

- multipliers that multiply rather than add
- retriggers that carry the accumulated multiplier forward
- upgrade/level structures scaling the entire payout
- a multiplier *value* distribution that is itself heavy-tailed rather than uniform

Test: if the largest realistic feature outcome is not within ~2–3× of the cap, the cap is
decorative and its RTP allocation is being consumed elsewhere. `[ASSESSMENT]`

### B3. Feature RTP concentration is right, base is wrong

A 22.5 / 73.5 base/feature split is directionally correct for a high-volatility design — most
of the money should live in the feature. The problem is not the split, it is that the base's
22.5% is delivered at an 80% hit rate instead of being concentrated into fewer, larger hits.
`[ASSESSMENT]`

### B4. Retrigger and multiplier ceiling interaction is unverified

`retriggerByScatters: { 2: 5, 3: 10 }`, `maxSpins: 400`, `multiplier.max: 5000`. `[MEASURED]`

With +3 per spin and a 400-spin cap, the multiplier reaches at most 2 + 3×399 = 1199 — the
5000 ceiling is unreachable. `[DERIVED]` Dead parameter, or the growth rule is meant to be
different from what is implemented. Needs confirmation against the simulator.

---

## C. What is actually good and should be kept

- **Single shared math module.** `src/math.js` runs identically in browser and Node simulator,
  so a measured RTP applies to the shipped game 1:1. `[MEASURED]` This is the correct
  architecture and many studios do worse.
- **Injected RNG.** All outcome randomness comes from an injected `rng() -> [0,1)`; the only
  `Math.random()` in the codebase is cosmetic audio noise. `[MEASURED]` Provably-fair and
  on-chain ready.
- **Grid-relative export discipline.** `generator-export/` expresses every effect as a fraction
  of cell/grid, never raw pixels, so presets survive grid changes. `[MEASURED]`
- **Config-driven everything.** Every tunable sits in one file. `[MEASURED]`
- **Simulation tooling already exists.** `sim.js`, `simfast.js`, `tune.js`, `calibrate.js`,
  `measure.js`. `[MEASURED]` The instrument is there; it has been pointed at the wrong target.

The engine is not the problem. The **parameter choices** and the **missing animation and audio
layers** are the problem — and both are fixable without an architecture rewrite.

---

## GAPS

- Real measured bucket histogram for the current build — the audit agent is running
  `simfast.js` / `sim.js`; until those numbers land, section B rests on the config's own stated
  profile rather than an independent measurement.
- Whether `multiplier.max: 5000` is dead or the growth rule differs from the config comment.
- Externally measured hit-rate, tier-threshold and anticipation values to replace every
  `[BASE]` marker above.
- Frame-counted timing from real modern games — needs the owner's screen recordings.
