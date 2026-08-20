# Simulator drift — the math tooling does not do what the README says

Found while trying to produce the bucket histogram called for in
`../math/01-volatility-and-distribution-shaping.md`.

## The claim

`SLOT 1/README.md` states:

> "Spiel und Simulator nutzen **dieselbe** Logik (`src/math.js`), der gemessene RTP gilt also
> 1:1 fürs Spiel."

That is the single most important guarantee a slot codebase can make. If it holds, a simulated
RTP is the shipped RTP. If it does not, every math number is unverified.

## What is actually true `[MEASURED]`

### `sim.js` — dead

```
$ node sim.js 2000000
TypeError: M.newBoard is not a function
    at Object.<anonymous> (SLOT 1/sim.js:33:17)
```

`sim.js:33` calls `M.newBoard(rng)`. `src/math.js` exposes no such function — its API is
`buildCum`, `buildCumP`, `fillReels(rng)`, `countScattersReels(reels)` and the rest of `M`.
`newBoard` belonged to the older 6×5 tumble/scatter-pays version of the game. When the game was
rewritten to 5×5 ways, `sim.js` was not updated and has been broken since.

Consequence: **the detailed statistics tool — the one that reports hit rate and the win
distribution — has not run since the ways rewrite.** Every distributional claim about the
current game is therefore unverified by it.

### `simfast.js` — works, but is a second implementation

`simfast.js` runs and is ways-aware. But it does **not** import `src/math.js`. It reads
`src/config.js` and then reimplements the evaluation itself, for speed:

> "Identische Regeln wie math.js (waysEval) — Indizes + vorberechnete Pay-Tabelle für ~10x Speed."

"Identische Regeln" is an assertion maintained by hand, not a property enforced by the code.
Two implementations of the same rules drift. `sim.js` is the proof that drift happens here.

## Why this matters more than it looks

The RTP figure the game ships with — `PAY_SCALE: 0.003134`, calibrated to 96.0% — comes from
`simfast.js`. If `simfast.js` and `math.js` disagree anywhere (ways counting, wild substitution,
scatter capping, the free-spins multiplier schedule, the max-win cap), then the calibrated
`PAY_SCALE` is calibrated to a game that is not the one being played.

Nobody would notice. The game would still run, still pay, and still look approximately right.
The error surfaces only as an RTP that is quietly wrong — which is a certification failure and,
on an on-chain game with a bankroll vault, a solvency risk.

## Required fixes

Ordered by importance.

1. **Make `simfast.js` prove equivalence rather than assert it.** Add a differential test: run
   N spins through both `math.js` and the `simfast.js` fast path from the same seeded RNG and
   assert identical outcomes spin by spin. Any divergence fails the build. Until this exists,
   the shipped RTP is unverified. `[REQUIRED]`
2. **Repair or delete `sim.js`.** A broken tool in the repo is worse than no tool — it implies a
   capability that does not exist. Port it to the ways model, or remove it and move its
   statistics output into `simfast.js`.
3. **Add the bucket histogram to whichever simulator survives.** RTP alone cannot detect the
   distribution defect described in `../math/01-volatility-and-distribution-shaping.md`. The
   required buckets: `0`, `0-1`, `1-5`, `5-20`, `20-50`, `50-100`, `100-500`, `500-1000`,
   `1000+`, each with frequency and share of RTP.
4. **Report SD per spin and P(win ≥ 1000×).** Both per spin and per bonus.
5. **Verify max win is reachable.** The simulator should report the largest outcome observed and
   how many times the cap was hit. A cap never reached in hundreds of millions of spins is
   decorative.

## Generalised rule for the skill

> A slot codebase must have exactly **one** implementation of the pay evaluation, imported by
> both the game and the simulator. If performance forces a second fast path, it must be covered
> by a differential test against the reference implementation that runs in CI.

Added to the hard rules in `../../SKILL.md`.

## BUILD PARAMETERS (machine-readable)

```json
{
  "simulatorStatus": {
    "sim.js": { "state": "broken", "error": "M.newBoard is not a function", "line": 33, "brokenSince": "ways rewrite" },
    "simfast.js": { "state": "working", "sharesMathModule": false, "reimplementsRules": true, "equivalenceTested": false }
  },
  "requiredSimulatorOutputs": [
    "rtp", "sdPerSpin", "hitRate", "bonusTriggerOneInN", "meanBonusPayoutX",
    "p99_99BonusPayoutX", "pWinGte1000xPerSpin", "pWinGte1000xPerBonus",
    "largestObservedX", "capHitCount", "bucketHistogram"
  ],
  "bucketEdges": [0, 1, 5, 20, 50, 100, 500, 1000]
}
```

## GAPS

- No differential test exists yet, so the magnitude of any `math.js` vs `simfast.js` divergence
  is unknown. It could be zero. It could be the reason the profile feels wrong. Writing the test
  is the only way to find out, and it is cheap.
- `simfast.js` output format has not been inspected yet — whether it already reports hit rate
  and any distribution data, or only RTP, is unconfirmed at the time of writing.
