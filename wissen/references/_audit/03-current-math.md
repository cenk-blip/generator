# Audit 03 — Current math: exact pay model, measured distribution, and the tail diagnosis

Read-only audit of the math layer of `C:\Users\noski\Desktop\SLOT 1` (src last modified
2026-06-26). **No file in `SLOT 1` was modified.** All simulation was run from throwaway
harnesses in the session scratchpad that `require()` the project's own `src/config.js` and
`src/math.js`; the project's own `simfast.js` was also executed unmodified.

Confidence tags:
`[MEASURED]` read from the named file:line, or produced by an actual simulation run reported here ·
`[DERIVED]` computed from measured values (arithmetic shown) ·
`[OBSERVED]` from published game-info / platform documentation ·
`[ESTIMATE]` informed guess, never presented as fact.

**Total simulated volume behind this document: 665 million base spins + 8 million isolated
feature runs.** Every table below carries its own N.

---

## 0. Headline — the twelve numbers that matter

| # | Metric | Value | Tag |
|---|---|---:|---|
| 1 | RTP, capped, 8 seeds × 20 M spins | **95.914 %** ± 0.351 pp (1σ per 20 M block) | `[MEASURED]` |
| 2 | Hit rate (any win > 0) | **80.010 %** | `[MEASURED]` |
| 3 | Spins returning **less than the stake** | **95.14 %** (19.99 % dead + 75.15 % at 0–1×) | `[MEASURED]` |
| 4 | Median **winning** spin (base game) | **0.1003×** stake | `[MEASURED]` |
| 5 | Base RTP / FS RTP split | 22.65 % / 73.03 % → **23.7 % / 76.3 %** of RTP | `[MEASURED]` |
| 6 | FS trigger | 0.70838 % = **1 in 141.2** | `[MEASURED]` + `[DERIVED]` closed form |
| 7 | Standard deviation per spin (volatility index) | **17.544×** | `[MEASURED]` |
| 8 | Share of total variance living inside the feature | **99.89 %** | `[DERIVED]` |
| 9 | P(win ≥ 1000×) | **1 in 20,956** spins · 1 in 164 features | `[MEASURED]` |
| 10 | Mean size of a ≥1000× win | **1523×** (there is no depth above 1000×) | `[DERIVED]` |
| 11 | P(win = MAX_WIN_X 10000×) | **1 in ≈ 423,600,000 spins** | `[MEASURED]` 1 cap in 3 M features |
| 12 | RTP under **Bonus Boost** (`BUY.boost`) | **≈ 102,000 %** — the boost is a live money bug | `[MEASURED]` |

Three verdicts, stated up front:

- **The 10000× cap is decorative.** Funded at ~1/400th of the industry reference allocation
  (§7.3). It is not a "rare" prize; it is an unreachable one.
- **The owner's hit-rate hypothesis is half right.** 80 % hit is a genuine *feel* defect, but
  cutting it does **not** move the tail: `PAY_SCALE` is a pure x-axis scaling, so RTP freed at
  the bottom is re-absorbed proportionally across the *existing shape* (§7.2, variant B —
  hit rate 80.01 % → 72.25 %, P(≥1000×) 1 in 20,956 → 1 in 20,627, i.e. **unchanged**).
- **The tail is governed by the multiplier growth law and the retrigger branching factor**,
  not by the hit rate. Switching the multiplier from `+3 additive` to `×1.4 multiplicative` at
  identical 96 % RTP moves P(≥1000×) from 1 in 20,956 to **1 in 3,514** (§7.4).

---

## 1. Simulator inventory — what actually runs

| Script | Entry API used | Status | Evidence |
|---|---|---|---|
| `simfast.js` | own indexed re-implementation of `math.js` | **WORKS** | ran 2 M and 50 M spins |
| `sim.js` | `M.newBoard()`, `M.resolveArr()` | **DEAD** | `TypeError: M.newBoard is not a function` at `sim.js:33` |
| `tune.js` | `M.newBoard()`, `M.resolveArr()` | **DEAD** | same error at `tune.js:25` |
| `calibrate.js` | `M.newBoard()`, `M.resolveArr()` | **DEAD** | same error at `calibrate.js:26` |
| `measure.js` | `M.newBoard()`, `M.resolveArr()` | **DEAD** | same error at `measure.js:25` |
| `bake.js` | `pngjs` spritesheet downscaler | works, unrelated to math | — |

`[MEASURED]` — `node v24.13.1`, run 2026-08-07 from `C:\Users\noski\Desktop\SLOT 1`.

**4 of the 5 math tools are dead.** `src/math.js` was rewritten from a tumble model
(`newBoard` / `resolveArr` returning `{winX, scatters}`) to a ways model
(`newBoardReels` / `waysEval` / `playSpinX`) and the four consumers were never updated. The
exact command the task requested — `node sim.js 200000` — produces a stack trace, not numbers.

Two further consequences worth flagging:

1. `tune.js:43` and `calibrate.js:48` set `C.FREESPINS.multiplier.factor`. **`math.js` never
   reads `factor`** — the current multiplier law is `start / perSpin / max`. Even if those two
   scripts were repaired they would sweep a parameter that does not exist. `[MEASURED]`
2. `simfast.js` does **not** import `math.js`; it re-implements the rules (`simfast.js:63-102`).
   The architectural guarantee written at the top of `math.js` ("dieselbe Datei wird vom Spiel
   und vom Simulator benutzt → der gemessene RTP gilt 1:1") is therefore **not exercised by the
   only working simulator**. `[DERIVED]`

### 1.1 Parity proof — simfast vs the canonical module

Ran `M.playSpinX(rng)` and the indexed engine side by side off the **same seed** (mulberry32,
seed 424242), 200,000 spins:

```
spins differing by >1e-9 : 0
max abs difference       : 0
RTP math.js 97.4521%   RTP simfast 97.4521%
verdict: BIT-IDENTICAL
```

`[MEASURED]` — the re-implementation is faithful (identical RNG draw order: column-major,
`pick(FULL)` per cell, `pick(NO_SCATTER)` only on the scatter-cap re-draw). The parity risk is
latent, not currently realised. It is still a defect: nothing in the repo detects future drift.

---

## 2. The exact pay model

### 2.1 Grid and the ways constant

| Constant | Value | Source |
|---|---:|---|
| `COLS` | 5 | `config.js:16` |
| `ROWS` | 5 | `config.js:17` |
| Theoretical max ways | 5⁵ = **3125** | `[DERIVED]`, not stored in config |
| `MIN_WAYS_REELS` | **3** | `config.js:164` |
| `MAX_WIN_X` | **10000** | `config.js:166` |
| `MAX_SCATTERS` | **5** per board | `config.js:168` |
| `PAY_SCALE` | **0.003134** | `config.js:175` |
| Bet levels | 0.10 … 100, 19 steps | `config.js:133` |
| Default bet | index 1 = **0.20** | `config.js:134` |

Actual ways for a given symbol = **product of per-reel match counts**, each 1…5, over the
leading consecutive reels. 3125 is only reached on a full 5×5 board of one symbol (or of wilds).

### 2.2 Symbols — weights and the paytable, raw and scaled

`config.js:81-96`. Weight total **126** (124 without scatter, used by the no-scatter re-draw).

| id | kind | weight | weight share | pays[3] | pays[4] | pays[5] | ×SCALE [3] | ×SCALE [4] | ×SCALE [5] |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| K | royal | 26 | 20.63 % | — | 1 | 4 | — | 0.003134 | 0.012536 |
| Q | royal | 24 | 19.05 % | — | 1.2 | 5 | — | 0.003761 | 0.015670 |
| J | royal | 22 | 17.46 % | — | 1.5 | 6 | — | 0.004701 | 0.018804 |
| CUFFS (Hammer) | mid | 16 | 12.70 % | 0.8 | 4 | 26 | 0.002507 | 0.012536 | 0.081484 |
| WHISKEY (Messer) | mid | 13 | 10.32 % | 1 | 5 | 35 | 0.003134 | 0.015670 | 0.109690 |
| BOSS1 (Wärter) | high | 10 | 7.94 % | 2 | 14 | 140 | 0.006268 | 0.043876 | 0.438760 |
| BOSS2 (Häftling) | high | 8 | 6.35 % | 3 | 25 | 250 | 0.009402 | 0.078350 | 0.783500 |
| W (Wild) | wild | 5 | 3.97 % | — substitutes every pay symbol, no own pay | | | | | |
| SC (Scatter) | scatter | 2.0 | 1.59 % | — triggers FS, never pays a line | | | | | |

`[MEASURED]` for weights/pays, `[DERIVED]` for the scaled columns.

**Royals occupy 57.14 % of the reel weight** (72/126). Wild + scatter together are 5.56 %.

**The paytable the player sees is the scaled column.** `ui.js:570` renders
`def.pays[k] * C.PAY_SCALE`, so the "250×" headline symbol displays as **0.78× per way**.
`[MEASURED]` That is honest, but it is also a presentation dead end — a top symbol whose
paytable line reads `5 → 0.7835×` communicates nothing.

### 2.3 Evaluation — the exact formulae

`math.js:54-97`.

```
waysPay(def, n) = max{ def.pays[t] : t <= n } × PAY_SCALE          // 0 if no threshold fits

waysEval(reels):
  per reel c:  wildR[c] = #wilds ;  cntR[c][id] = #of each pay symbol ; scatters ignored
  for each pay symbol s:
      ways = 1 ; nr = 0
      for c = 0..4:
          cnt = cntR[c][s] + wildR[c]
          if cnt == 0: break                       // consecutive FROM THE LEFT only
          ways *= cnt ; nr++
      if nr >= MIN_WAYS_REELS(3) and waysPay(s,nr) > 0:
          totalX += waysPay(s,nr) × ways           // EVERY symbol pays, results are SUMMED
```

Three structural notes:

- **Wilds are counted for every symbol simultaneously.** A wild on reel 2 extends K, Q, J,
  CUFFS, WHISKEY, BOSS1 and BOSS2 in the same evaluation. This is standard for ways games and
  is the mechanical reason the hit rate is high.
- **Royals cannot win on 3 reels** even though `MIN_WAYS_REELS = 3`: `waysPay` returns 0 for
  n = 3 (their lowest threshold is 4), and `waysEval` requires `pay > 0` before pushing a line.
  `MIN_WAYS_REELS` is effectively 4 for royals, 3 for mid/high. `[DERIVED]`
- **Total win of a board is a sum over up to 7 independent symbol wins.** There is no
  "best line only" rule.

### 2.4 `PAY_SCALE` is a pure x-axis scaling — the single most important structural fact

`PAY_SCALE` multiplies **every** pay identically inside `waysPay`. Therefore, ignoring the
`MAX_WIN_X` clip (which fires 0 times in 50 M spins), for any bucket boundary `b`:

```
X(scale) = scale/scale₀ · X(scale₀)     for every spin, pointwise
RTP(scale) = scale/scale₀ · RTP(scale₀)
P( X ≥ b ) at scale = P( X ≥ b·scale₀/scale ) at scale₀
```

`[DERIVED]` — the **shape** of the distribution, measured in units of "mean win", is invariant
to `PAY_SCALE`. Calibrating RTP with it cannot change volatility, cannot change the hit rate,
and cannot change how often 1000× lands *relative to the mean*. It only stretches the axis.

This is why "free up RTP by cutting small wins, then re-calibrate" fails (§7.2): the freed RTP
is re-injected into the same shape.

### 2.5 Analytic reel-hit probabilities (closed form, validated against simulation)

For symbol s, `q = (w_s + 5)/126` (its own weight plus wild); a reel of 5 iid cells contains at
least one match with probability `a = 1 − (1−q)⁵`; reels are independent, so
`P(≥ n leading reels) = aⁿ`.

| sym | w | q | P(one reel hits) | P(≥3 reels) | P(all 5 reels) | E[ways \| 5 reels] | pay/way ×SCALE (5) | typical 5-reel win |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| K | 26 | 0.246032 | 0.7564 | 43.27 % | **24.752 %** (1 in 4) | 11.38 | 0.0125 | **0.143×** |
| Q | 24 | 0.230159 | 0.7296 | 38.84 % | 20.674 % (1 in 5) | 9.76 | 0.0157 | 0.153× |
| J | 22 | 0.214286 | 0.7006 | 34.38 % | 16.873 % (1 in 6) | 8.37 | 0.0188 | 0.157× |
| CUFFS | 16 | 0.166667 | 0.5981 | 21.40 % | 7.655 % (1 in 13) | 5.25 | 0.0815 | 0.428× |
| WHISKEY | 13 | 0.142857 | 0.5373 | 15.51 % | 4.479 % (1 in 22) | 4.15 | 0.1097 | 0.455× |
| BOSS1 | 10 | 0.119048 | 0.4694 | 10.34 % | 2.279 % (1 in 44) | 3.28 | 0.4388 | 1.439× |
| BOSS2 | 8 | 0.103175 | 0.4199 | 7.40 % | **1.305 %** (1 in 77) | 2.80 | 0.7835 | **2.194×** |

`[DERIVED]` closed form; `E[ways|5] = (5q/a)⁵`.

**Read the last column.** A full five-reel line of the top symbol — the event the art, the
sound and the paytable all present as the jackpot — pays **2.19× the stake on average**, and
happens once every 77 spins. A five-reel K pays **0.14×** and happens once every 4 spins.
That is the entire "pays too classically" complaint in one row.

### 2.6 Hit rate decomposition — where 80 % comes from

`P(no win) = Π_s (1 − P(s reaches its paying reel count))`, treating symbols as independent
(the wild-induced correlation turns out to be worth < 0.4 pp):

| symbol | pays from | P(reaches) | running P(no win) |
|---|---|---:|---:|
| K | 4 reels | 32.724 % | 0.67276 |
| Q | 4 reels | 28.334 % | 0.48214 |
| J | 4 reels | 24.082 % | 0.36603 |
| CUFFS | 3 reels | 21.398 % | 0.28771 |
| WHISKEY | 3 reels | 15.510 % | 0.24309 |
| BOSS1 | 3 reels | 10.346 % | 0.21794 |
| BOSS2 | 3 reels | 7.401 % | 0.20181 |

→ **analytic base hit rate 79.82 %**, measured **79.79 %** (100 M spins). `[DERIVED]` + `[MEASURED]`

The three royals alone account for `1 − 0.36603 = 63.40 %` of all spins hitting. Removing only
their 4-reel pay drops the analytic hit rate to **72.6 %** — measured 72.25 % (§7.4 variant B).

### 2.7 Base-game RTP attribution by symbol (10 M spins, base only)

| symbol | base RTP pts | % of base RTP | % of total RTP |
|---|---:|---:|---:|
| K | 3.711 | 16.41 % | 3.87 % |
| Q | 3.335 | 14.75 % | 3.48 % |
| J | 2.837 | 12.54 % | 2.96 % |
| **royals subtotal** | **9.883** | **43.70 %** | **10.30 %** |
| CUFFS | 3.577 | 15.81 % | 3.73 % |
| WHISKEY | 2.277 | 10.07 % | 2.37 % |
| BOSS1 | 3.631 | 16.06 % | 3.79 % |
| BOSS2 | 3.248 | 14.36 % | 3.39 % |
| **TOTAL base** | **22.616** | 100 % | 23.58 % |

`[MEASURED]`

---

## 3. The reel-fill contract — independent weighted cells, **not** strips

### 3.1 The contract, exactly

`math.js:100-112` (`fillReels`) and `grid.js:573-584` (`spawnAll`) implement the same rule:

```
for c in 0..4:
  for r in 0..4:
    s = weightedPick(all 9 symbols, weight total 126)      // ONE independent draw per cell
    if s is SCATTER and scattersSoFar >= MAX_SCATTERS(5):
        s = weightedPick(8 symbols excluding scatter, total 124)
    grid[c][r] = s
```

**There are no reel strips.** No strip array, no stop position, no reel length, no
per-reel symbol set, no positional adjacency. Each of the 25 cells is an iid draw from one
global 9-symbol categorical distribution. `[MEASURED]`

### 3.2 Why that matters — eight consequences, with numbers

| # | Consequence | Number | Tag |
|---|---|---|---|
| 1 | **Every reel has identical composition.** Reel 1 and reel 5 draw from the same weights. Real ways games weight reel 1 toward lows and reel 5 toward highs to shape ways counts. That lever does not exist here. | 0 per-reel parameters | `[MEASURED]` |
| 2 | **No near-miss can be authored.** Anticipation can only key off scatter *count* (`grid.js` sweat at ≥2 SC). There is no "high symbol stacked just above the payline" event to tease. | 1 anticipation trigger condition total | `[MEASURED]` |
| 3 | **No stacks, no full-reel symbols, no nudges.** A stacked reel is a strip construct. Everything Nolimit/Hacksaw-class does with xNudge / xWays / stacked wilds is structurally unavailable. | — | `[DERIVED]` |
| 4 | **Symbol count per reel is Binomial(5, w/126)** — fixed variance, no shaping. For BOSS2: P(0 on a reel) = 0.6482, P(≥2) = 0.0587. | — | `[DERIVED]` |
| 5 | **Full-screen events are impossible, not rare.** P(25 wilds) = (5/126)²⁵ = **9.2 × 10⁻³⁶**. The theoretical max base win (full wild screen, all 7 symbols pay 3125 ways) = 466 × 3125 × 0.003134 = **4563.9×** — and even that is below half the 10000× cap. | 4563.9× absolute base ceiling | `[DERIVED]` |
| 6 | **Observed base ceiling is far lower still:** max base win in 100 M spins = **105.97×**; nothing ≥150× ever occurred. | 1 in 100,000,000 for ≥100× | `[MEASURED]` |
| 7 | **RNG budget is exactly 25 draws per board** (plus ~2.2 × 10⁻⁶ re-draws), in a fixed column-major order. Excellent for provably-fair replay and on-chain verification — the whole board is a deterministic function of 25 stream positions. | 25 rng() calls/board | `[MEASURED]` |
| 8 | **The model is fully analytic.** Every probability in §2.5–2.6 and §4.1 is closed form and matched simulation to < 0.4 pp. A strip game would require strip enumeration. This is a genuine strength and should be preserved. | analytic ↔ measured Δ < 0.4 pp | `[DERIVED]` |

### 3.3 Two fill implementations, one of them unmodelled

| | outcome board fill | scatter boost applied? | used by |
|---|---|---|---|
| `math.js` `fillReels` (`math.js:100`) | `M.pick(rng)` over `C.SYMBOLS` | **no** — `_cum` is built once, lazily (`math.js:19-26`) and never rebuilt | simulators only |
| `grid.js` `spawnAll` (`grid.js:573`) | `this.rng.weightedPick(this.fillSymbols)` | **yes** — `setScatterBoost()` rewrites `fillSymbols` (`grid.js:542-546`) | **the shipped game** |

`[MEASURED]`. `engine.js:194` evaluates the *visual* grid — `LF.Math.evaluate(this.grid.toIdGrid())`
— so the board the player sees is the board that pays, and it is produced by `grid.js`, never
by `math.js`. The two fills are statistically identical **when boost is off**. When boost is on
they are not, and no simulator can see it (§5.2).

Minor latent divergence: `grid.js:575` defaults `C.MAX_SCATTERS || 4`, `math.js:101` defaults
`|| 5`. Currently both resolve to 5 because the config sets it. `[MEASURED]`

---

## 4. The free-spins model

### 4.1 Trigger — closed form and measured

Scatter cell probability `p = 2/126 = 0.0158730`, 25 iid cells → Binomial(25, p):

| scatters | P(exactly) | share of triggers | FS awarded |
|---:|---:|---:|---:|
| 0 | 67.03143 % | — | — |
| 1 | 27.02880 % | — | — |
| 2 | **5.23138 %** | — | — (retrigger only, inside FS) |
| 3 | 0.64689 % | **91.32 %** | 10 |
| 4 | 0.05739 % | 8.10 % | 12 |
| 5 | 0.00389 % | 0.55 % | 15 |
| 6+ | 0.00021 % | 0.03 % | 15 (clamped by `MAX_SCATTERS`) |
| **≥3 (trigger)** | **0.70838 %** | | **1 in 141.2** |

`[DERIVED]` closed form; `[MEASURED]` 1 in 141 over 50 M spins.

**Weighted mean award = 10.191 free spins.** 91.3 % of all triggers give the bare minimum.
`[DERIVED]`

### 4.2 Retrigger — the branching factor

`retriggerByScatters: { 2: 5, 3: 10 }` (`config.js:109`) — highest matching threshold wins, so
exactly-2 scatters adds 5 spins and 3+ adds 10.

```
r = P(=2)·5 + P(≥3)·10 = 0.0523138·5 + 0.0070838·10 = 0.33241 extra spins per FS spin
E[feature length] = E[award] / (1 − r) = 10.191 / 0.66759 = 15.27 spins
```

`[DERIVED]` — measured 15.25 (50 M spins) and 15.272 (20 M spins). Exact agreement.

`r = 0.332` is a strongly **sub-critical** branching process (critical at r = 1.0). Feature
length has a light tail:

| feature length | P | measured N |
|---|---:|---|
| E[len] | 15.27 spins | 354,001 features |
| SD(len) | 8.17 spins | 141,909 features |
| ≥ 20 spins | 24.222 % | 354,001 |
| ≥ 30 spins | 7.386 % | 354,001 |
| ≥ 50 spins | 0.8825 % | 354,001 |
| ≥ 100 spins | 0.00593 % | 354,001 |
| longest seen | 185 spins | 3,000,000 features |

`[MEASURED]`

### 4.3 The multiplier law — and why it cannot build a tail

`multiplier: { start: 2, perSpin: 3, max: 5000 }` (`config.js:113`), applied in
`math.js:141-148`: `fsWin += spinWin × m; m = min(max, m + perSpin)` — **every** spin, win or
not; feature-wide; reset at feature start.

`m_k = 3k − 1`, so the total multiplier weight of an n-spin feature is
`Σ m = n(3n+1)/2` — **quadratic in n**, i.e. linear growth of a linear quantity.

| n spins | last multiplier | Σ m | E[feature win] = 0.2264 × Σm | single-spin win needed on the best spin to reach 10000× |
|---:|---:|---:|---:|---:|
| 8 | 23× | 100 | 22.6× | 435× |
| **10** (91.3 % of triggers) | **29×** | **155** | **35.1×** | **345×** |
| 12 | 35× | 222 | 50.3× | 286× |
| **15.27** (mean) | 44× | 345 | 78.1× | 227× |
| 20 | 59× | 610 | 138.1× | 169× |
| 30 | 89× | 1365 | 309.0× | 112× |
| 50 | 149× | 3775 | 854.7× | 67× |
| 100 | 299× | 15050 | 3407.3× | 33× |
| 400 (`maxSpins`) | 1199× | 240200 | 54381.3× | 8× |

`[DERIVED]`

**Answer to "what can a 10-spin feature actually reach":** its expectation is **35.1×**; to
reach 1000× it needs a single spin worth **34.5×** landing on the final spin (m = 29), or an
equivalent spread. From the measured base-win tail (§6.2), P(base spin ≥ 30×) = **1 in 135,685**
and P(≥ 40×) = **1 in 523,560**. To reach the 10000× cap a 10-spin feature needs a **345×** base
spin — an event that did not occur once in 100,000,000 base spins (ceiling observed: 105.97×).
A 10-spin feature **cannot** reach the cap. `[DERIVED]` + `[MEASURED]`

Measured `E[Σm] per feature = 457.5` → `E[feature win] = 0.22619 × 457.5 = 103.49×`, versus
measured mean feature win **103.15× / 103.39×**. The model closes. `[MEASURED]` + `[DERIVED]`

### 4.4 Dead parameters

| parameter | declared | reachable? | proof |
|---|---:|---|---|
| `multiplier.max` | 5000 | **NO** | `maxSpins = 400` caps `m` at `3·400 − 1 = 1199`. Highest `m` observed in 3 M features: **557×**. `[DERIVED]` + `[MEASURED]` |
| `maxSpins` | 400 | practically no (unboosted) | longest feature in 3 M: 185 spins. Becomes live only under boost, where mean length is 386. `[MEASURED]` |
| `scatterInFreeSpins` | true | yes, but redundant | ways model has no tumble; every FS spin is a fresh drop regardless. `[MEASURED]` |
| `FREESPINS.multiplier.factor` | set by `tune.js` / `calibrate.js` | **NO** | never read by `math.js`. `[MEASURED]` |

### 4.5 What the feature actually pays

3,000,000 isolated features at the natural trigger mix (91.32 % / 8.10 % / 0.58 %):

| feature win | % of features | 1 in N features | 1 in N base spins |
|---|---:|---:|---:|
| ≥ 1× | 99.9970 % | 1 | 141 |
| ≥ 10× | 96.0796 % | 1 | 147 |
| ≥ 52× (½ buy price) | 48.0168 % | 2 | 294 |
| **≥ 104× (buy price)** | **26.0411 %** | **4** | 542 |
| ≥ 208× (2× buy) | 11.5685 % | 9 | 1,221 |
| ≥ 312× (3× buy) | 6.4800 % | 15 | 2,179 |
| ≥ 520× (5× buy) | 2.7143 % | 37 | 5,202 |
| **≥ 1040× (10× buy)** | **0.6107 %** | **164** | 23,122 |
| ≥ 2080× (20× buy) | 0.0866 % | 1,154 | 162,986 |
| ≥ 5200× (50× buy) | 0.0026 % | 38,961 | 5,501,299 |
| = 10000× (cap) | 0.000033 % | **3,000,000** | **423,600,000** |

`[MEASURED]`. Mean feature 103.39×, max seen 10000× (exactly one), mean length 15.27,
**20.21 % of individual free spins pay nothing at all**.

Bucketed (354,001 natural features from the 50 M-spin run):

| feature win bucket | count | % |
|---|---:|---:|
| 0–1× | 10 | 0.0028 % |
| 1–10× | 13,886 | 3.9226 % |
| **10–50×** | **165,014** | **46.6140 %** |
| 50–100× | 79,230 | 22.3813 % |
| 100–500× | 85,566 | 24.1711 % |
| 500–1000× | 7,943 | 2.2438 % |
| 1000–5000× | 2,340 | 0.6610 % |
| 5000×+ | 12 | 0.0034 % |

**93.17 % of all features land between 10× and 500×.** `[DERIVED]` That is not a
high-volatility feature distribution; it is a tightly clustered one wearing a 10000× badge.

---

## 5. Bonus buy and the Boost

### 5.1 Buy pricing — correctly priced, badly shaped

`config.js:118-123`, `engine.js:85-123`. Cost = `costMult × base bet`; the buy is charged at the
**base** bet (`engine.js:99`), never the boosted bet.

| tier | cost (× bet) | FS | EV measured | buy RTP | mean len | P(≥ cost) | P(≥ 10× cost) | cap hits |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 3 SC | 104× | 10 | **100.0×** | **96.1 %** | 15.0 | 24.95 % | 0.582 % | 0 in 1,000,000 |
| 4 SC | 144× | 12 | **137.7×** | **95.6 %** | 18.0 | 26.26 % | 0.400 % | 1 in 1,000,000 |
| 5 SC (not sold) | — | 15 | 206.7× | fair price 215× | 21.6 | — | — | 6 in 2,000,000 |

`[MEASURED]` (1 M features/tier; the 5 SC row is from `node simfast.js 2000000 0.003134 buy`,
2 M features/tier). Both sold tiers price within 0.5 pp of the 96 % base-game RTP — **the
pricing is correct.**

The problem is the shape, not the price:

- The modal buy outcome is **10–50×** on a 104× ticket — the player loses 52–90 % of the
  purchase **46.6 %** of the time. `[DERIVED]`
- Only **1 in 4** buys returns the cost. `[MEASURED]`
- **1 in 164** buys returns 10× the cost. `[MEASURED]`
- The 4 SC tier is *worse* on the tail than the 3 SC tier (0.400 % vs 0.582 % at 10× cost)
  because 12 FS at the same additive step buys length, and length above the mean is where the
  quadratic multiplier sum pays — but the price rises faster than the tail does. `[DERIVED]`

### 5.2 Bonus Boost — a live, catastrophic money bug

`config.js:124-129`: `boost = { betMultiplier: 3, scatterWeightMultiplier: 3 }`.
UI label (`ui.js:1297`): **"3× scatter chance / Bet ×3 per spin"**.
Wiring: `engine.js:39` `effectiveBet = bet × 3`; `engine.js:63`
`grid.setScatterBoost(3)` → `grid.js:542` rewrites `fillSymbols` so `SC.weight = 6.0`.

Scatter cell probability goes `2/126 = 0.015873` → `6/130 = 0.046154`. That is **not** 3×
the trigger chance:

| | scatter weight | P(SC per cell) | P(≥3 SC on board) | FS trigger | retrigger branching r |
|---|---:|---:|---:|---:|---:|
| normal | 2.0 | 0.015873 | 0.70838 % | 1 in 141.2 | **0.3324** (sub-critical) |
| boost | 6.0 | 0.046154 | 10.62 % | **1 in 9.4** | **2.140** (super-critical) |

`[DERIVED]`, confirmed by simulation.

Because `r = 2.14 > 1`, the free-spins branching process **never terminates on its own** — every
boosted feature runs to `maxSpins = 400`, where `Σm = 240,200` and the multiplier reaches 1199×.
Measured over 300,000 boosted base spins:

```
RTP under boost  = 101,994 %       (base part 19.39 %)
FS trigger       = 1 in 9.46 spins  (label says "3x more often"; it is 15.1x more often)
avg FS length    = 386.4 spins  (max 400)   max multiplier reached 1202x
10000x cap hits  = 30,579 in 300,000 spins = 1 in 9.8 spins
max win          = 10000x
```

`[MEASURED]` — reproduced at 120,000 spins: RTP 102,927 %, 1 in 9.37, cap 1 in 9.7.

**Every ~10th boosted spin pays the 10000× cap on a 3× stake.** The house edge inverts by a
factor of roughly 1,060.

And it compounds with the buy, because `engine.js:85-123` **never resets the scatter boost**
when a feature is purchased, while `engine.js:99` charges the purchase at the *base* bet:

| tier | boost | cost (× bet) | EV | buy RTP | mean len | P(≥ cost) | P(≥ 10× cost) | cap hits |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 3 SC | off | 104× | 100.0× | 96.1 % | 15.0 | 24.95 % | 0.582 % | 0 in 1,000,000 |
| **3 SC** | **ON** | **104×** | **9598.0×** | **9228.9 %** | 384.4 | 96.97 % | **95.955 %** | **1 in 1** (rounded; 60,000 buys) |
| 4 SC | off | 144× | 137.7× | 95.6 % | 18.0 | 26.26 % | 0.400 % | 1 in 1,000,000 |
| **4 SC** | **ON** | **144×** | **9794.3×** | **6801.6 %** | 392.0 | 98.48 % | 97.922 % | 1 in 1 |

`[MEASURED]` (60,000 boosted buys/tier, 1 M unboosted).

Root cause of why this was never caught: **no simulator exercises `grid.js`'s fill.** `math.js`
builds its weighted cumulative table once, lazily, and caches it (`math.js:18-26`) — it has no
concept of a runtime weight change. The boost lives entirely in the renderer's fill path, which
the math layer never sees. `[DERIVED]`

---

## 6. THE MEASURED DISTRIBUTION

### 6.1 Total spin win — the primary table

**N = 50,000,000 spins**, `PAY_SCALE = 0.003134`, seed 987654321, capped at `MAX_WIN_X`.
Measured RTP for this block: **95.685 %**.

| bucket | count | frequency | 1 in N spins | RTP points | **share of RTP** | mean win in bucket |
|---|---:|---:|---:|---:|---:|---:|
| **0×** (dead) | 9,994,938 | 19.9899 % | 5.0 | 0.00 | **0.00 %** | — |
| **0–1×** | 37,577,274 | **75.1545 %** | 1.3 | 13.34 | **13.94 %** | **0.1775×** |
| **1–5×** | 1,952,927 | 3.9059 % | 26 | 7.33 | 7.66 % | 1.877× |
| **5–20×** | 180,809 | 0.3616 % | 277 | 3.47 | 3.63 % | 9.60× |
| **20–50×** | 118,623 | 0.2372 % | 422 | 7.83 | 8.19 % | 33.0× |
| **50–100×** | 79,448 | 0.1589 % | 629 | 11.26 | 11.77 % | 70.9× |
| **100–500×** | 85,681 | 0.1714 % | 584 | 34.59 | **36.15 %** | 201.8× |
| **500–1000×** | 7,948 | 0.0159 % | 6,291 | 10.70 | 11.18 % | 673× |
| **1000×+** | 2,352 | 0.0047 % | **21,259** | 7.16 | **7.49 %** | **1523×** |

`[MEASURED]`

Cross-check on the canonical `math.js` path (`M.playSpinX`, N = 1,000,000, seed 20260807):
0× 19.9834 %, 0–1× 75.1724 %, 1–5× 3.8991 %, 5–20× 0.3650 %, 20–50× 0.2393 %, 50–100× 0.1551 %,
100–500× 0.1668 %, 500–1000× 0.0144 %, 1000–5000× 0.0045 %, 5000×+ 0. Same shape.
(RTP 93.11 % at N = 1 M is within 1.6 σ of 95.91 %; with σ = 17.5 the standard error at 1 M
spins is 1.75 pp — see §8.) `[MEASURED]`

**Four readings of that table:**

1. **95.14 % of spins return less than the stake** (19.99 % + 75.15 %). `[DERIVED]`
2. **13.94 % of all RTP is spent inside the 0–1× bucket** at a mean of 0.1775× — 13.34
   percentage points of RTP buying no emotional event whatsoever. `[DERIVED]`
3. **The 100–500× band is the real top of the game**: 36.15 % of RTP, 1 in 584 spins. A player
   grinding a session experiences 100–500× as "the big one".
4. **1000×+ carries only 7.49 % of RTP, and its mean is 1523×.** There is no depth: crossing
   1000× almost always means landing *just past* it. `[DERIVED]`

### 6.2 Base game only — the ceiling

**N = 100,000,000 spins**, base win only (feature excluded). Base EV **22.637 %**,
**maximum base win observed: 105.97×**.

| threshold | 1 in N spins | | threshold | 1 in N spins |
|---|---:|---|---|---:|
| ≥ 0.5× | 10 | | ≥ 20× | 27,450 |
| ≥ 1× | 24 | | ≥ 30× | 135,685 |
| ≥ 2× | 73 | | ≥ 40× | 523,560 |
| ≥ 3× | 131 | | ≥ 50× | 1,408,451 |
| ≥ 5× | 408 | | ≥ 75× | 20,000,000 |
| ≥ 10× | 2,552 | | ≥ 100× | **100,000,000** |
| | | | ≥ 150× | **never** |

`[MEASURED]`

Bucketed (from the 50 M run):

| bucket | frequency | 1 in N | RTP points |
|---|---:|---:|---:|
| 0× | 20.2087 % | 4.95 | 0 |
| 0–1× | 75.6313 % | 1.3 | 13.40 |
| 1–5× | 3.9143 % | 26 | 7.34 |
| 5–20× | 0.2419 % | 413 | 1.81 |
| 20–50× | 0.0038 % | 26,261 | 0.10 |
| 50–100× | 0.0001 % | 1,351,351 | 0.005 |
| 100×+ | **0.0000 %** | **never in 50 M** | 0 |

`[MEASURED]`

**The base game has a hard practical ceiling near 100×.** Since the feature's payout is
`Σ (base spin win × m)`, and `m` tops out around 44 in a mean-length feature, the *product* of
the two realistic ceilings is what bounds the game. That is the mechanical origin of the thin
tail.

### 6.3 The sub-1× dribble, in detail

**N = 20,000,000 spins**, canonical `M.waysEval`, base only:

```
base hit rate 79.788%   base EV 22.647%
spins paying >0 and <=1x: 75.631%   mean 0.1772x   = 94.79% of all hits
sub-1x percentiles: p10 0.0125  p25 0.0376  p50 0.1003  p75 0.2351  p90 0.4576  p99 0.9089
```

| threshold | % of ALL spins | % of HITS | 1 in |
|---|---:|---:|---:|
| ≥ 0.02× | 67.463 % | 84.55 % | 1.5 |
| ≥ 0.05× | 56.682 % | 71.04 % | 1.8 |
| ≥ 0.10× | 42.851 % | 53.71 % | 2.3 |
| ≥ 0.15× | 34.489 % | 43.23 % | 2.9 |
| ≥ 0.20× | 27.088 % | 33.95 % | 3.7 |
| ≥ 0.30× | 19.338 % | 24.24 % | 5.2 |
| ≥ 0.50× | 10.478 % | 13.13 % | 9.5 |
| ≥ 0.75× | 6.583 % | 8.25 % | 15 |
| ≥ 1.00× | 4.157 % | 5.21 % | 24 |

`[MEASURED]`

- **The median winning spin pays 0.1003× the stake.** `[MEASURED]`
- **12.33 % of all spins pay more than 0 but less than 0.02×.** At the default bet of 0.20 that
  is under 0.004 currency and renders as **0.00** — a full win presentation (sequential connect
  pops, rising connect tones at `engine.js:205`, win counter update) for a displayed win of
  zero. At the 0.10 minimum bet the zero-display band widens to < 0.05×, i.e. **23.1 % of all
  spins**. `[DERIVED]` from the table above.
- 94.79 % of all "wins" are sub-stake. `[MEASURED]`

### 6.4 Volatility

**N = 20,000,000 spins:**

| metric | value |
|---|---:|
| Mean win per spin | 0.95974× |
| **SD per spin (volatility index)** | **17.544×** |
| Base-only mean | 0.22619× |
| Base-only SD | 0.5909× |
| **Share of total variance from the feature** | **99.89 %** |
| Spins needed for 95 % CI of ±1 pp on RTP | **11,823,731** |

`[MEASURED]` / `[DERIVED]`

The paradox this document exists to explain: **the game's volatility index of 17.5 is squarely
in high-volatility territory, yet it feels low-volatility**, because (a) 95 % of spins are
sub-stake dribble that reads as "low variance", and (b) the entire variance budget is spent
inside a 1-in-141 event whose own output is clustered in 10–500×.

### 6.5 Session model — the owner's complaint, quantified

**400,000 sessions × 500 spins = 200,000,000 spins.**

| metric | value |
|---|---:|
| Average session return | 95.88 % of total stake |
| Average **best single win** in a session | **223.2×** |
| Sessions ending in profit | 33.24 % (1 in 3.0) |
| Sessions containing a ≥ 100× win | 61.80 % (1 in 1.6) |
| Sessions containing a ≥ 500× win | 9.736 % (1 in 10.3) |
| **Sessions containing a ≥ 1000× win** | **2.346 % (1 in 42.6)** |

Session return distribution:

| session return | share |
|---|---:|
| < 10 % | **0.00 %** |
| 10–50 % | 28.34 % |
| 50–100 % | 38.42 % |
| 100–200 % | 25.24 % |
| 200–1000 % | 7.98 % |
| > 1000 % | 0.02 % |

`[MEASURED]`

**Direct test of the owner's benchmark ("a 1000× roughly once every ~20 heavy sessions"):**

| definition of "heavy session" | required P(≥1000×) per spin | current | verdict |
|---|---|---|---|
| 500 spins | 1 in 10,000 | 1 in 20,956 | **2.10× short** |
| 750 spins | 1 in 15,000 | 1 in 20,956 | 1.40× short |
| 1,000 spins | 1 in 20,000 | 1 in 20,956 | on target |

`[DERIVED]`

The frequency gap is real but modest. **The depth gap is the severe one**: when 1000× does
land, its mean is 1523×, the 5000× level is 1 in ~3.6 M spins (21 events across 75 M spins,
Poisson ±22 % at 1σ), and 10000× is 1 in ~424 M. And **0.00 % of sessions return under 10 %** —
the game cannot deliver a devastating session either. 92.0 % of all sessions land between 10 %
and 200 % return. That flatness at both ends is exactly what "pays too classically" describes.

---

## 7. Diagnosis

### 7.1 The five mechanisms that flatten the distribution

| # | Mechanism | Measured evidence | Severity |
|---|---|---|---|
| **M1** | **Additive multiplier.** `Σm = n(3n+1)/2` is quadratic in feature length; feature length is a sub-critical branching process with `r = 0.332`, so length itself has a light tail. Product = thin tail. | E[Σm] = 457.5; 93.17 % of features land 10–500× | **primary** |
| **M2** | **Base-win ceiling ≈ 100×.** The feature multiplies a quantity that never gets large. Max base win in 100 M spins = 105.97×. | ≥100× base: 1 in 100 M; ≥150×: never | **primary** |
| **M3** | **Royal-dominated hit rate.** 57.14 % of reel weight sits on three symbols that pay ~0.14× and land 5 reels once every 4–6 spins. | 63.40 % of all hits are royal-driven; royals = 43.70 % of base RTP | secondary (feel) |
| **M4** | **`PAY_SCALE` is scale-invariant.** RTP freed anywhere is re-injected proportionally into the same shape; it cannot be steered into the tail. | variant B: hit 80.01→72.25 %, P(≥1000×) 1 in 20,956 → 1 in 20,627 | **structural** |
| **M5** | **One RTP knob for two games.** Base and feature share `PAY_SCALE`, so any change to the feature's multiplier law immediately destroys the base game's pay level. | variant E: FS RTP 95.86 %, base RTP collapses to **1.64 %**, >1× spins fall to 0.64 % | **structural** |

### 7.2 Testing the owner's hypothesis directly

Hypothesis as stated: *"hit rate 80 % is the core problem — RTP spent on dead-ish small wins
cannot fund the tail."*

**Half true, and the false half matters more.**

| claim | verdict | evidence |
|---|---|---|
| 80 % is extremely high for a high-volatility game | **TRUE** | measured 80.010 %; 94.79 % of hits are sub-stake; median hit 0.1003× |
| RTP is being spent on dead-ish small wins | **TRUE, but bounded** | the 0–1× bucket consumes 13.34 RTP points = **13.94 % of RTP** — meaningful, not dominant |
| Freeing that RTP would fund the tail | **FALSE as stated** | removing the royal 4-reel pays (variant B) frees only ~2.4 % of total RTP and, after re-calibration, leaves P(≥1000×) statistically unchanged: 1 in 20,627 vs 1 in 20,956 |

The reason is M4. `PAY_SCALE` scales everything; re-calibration after cutting small wins lifts
*all* buckets by the same 2.5 %, so the freed money goes right back into the 100–500× band that
already holds 36 % of RTP.

**Upper bound if the freed RTP could be steered perfectly:** redirecting the entire 13.34-point
0–1× budget into 1000×+ wins at the current mean of 1523× adds
`0.1334 / 1523 = 8.76 × 10⁻⁵` per spin, taking P(≥1000×) from 1 in 20,956 to **1 in 7,460** —
which would beat the owner's 500-spin benchmark. `[DERIVED]` **So the hit-rate budget is large
enough to matter — but only in combination with a mechanism that can actually place money above
1000×.** On its own it does nothing.

### 7.3 Is `MAX_WIN_X = 10000` reachable? No — it is decorative

Reference benchmark, Stake Engine math-sdk documentation [1]: *"if the hit-rate for a max-win is
1 % of the available RTP for a game with a 5000x payout would be 1 in 500,000 outcomes"*
`[OBSERVED]`. Restated: a properly funded max win consumes ≈ 1 % of RTP, so
`P(max win) = 0.01 × RTP / maxWinX`.

| | reference (1 % of RTP) | this game (measured) | ratio |
|---|---:|---:|---:|
| max win | 10000× | 10000× | — |
| P(max win) per spin | 0.0096 / 10000 = **1 in 1,041,667** | **1 in 423,600,000** | **407× too rare** |
| RTP consumed by the max win | 0.96 pp (1.00 % of RTP) | 0.00236 pp (**0.00246 % of RTP**) | **1/407** |

`[DERIVED]` from [1] and the 3,000,000-feature run (exactly 1 cap event).

At 4 spins/minute of continuous play, 423.6 M spins is **≈ 201 player-years**. The cap is not
rare; it is unreachable. Corroborating evidence: 0 cap events in 50 M spins; the highest total
win observed across 8 independent 20 M-spin blocks was 10000× exactly once (seed 3) and
5,980–7,849× otherwise.

The single-spin theoretical maxima confirm there is no path from below either:

| event | win | probability |
|---|---:|---:|
| full 5×5 wild screen (all 7 symbols, 3125 ways each) | 4563.9× | (5/126)²⁵ = 9.2 × 10⁻³⁶ |
| full 5×5 BOSS2 screen | 2448.4× | (8/126)²⁵ = 1.2 × 10⁻³⁰ |
| best base spin actually observed in 100 M | 105.97× | 1 in 100,000,000 |

`[DERIVED]` / `[MEASURED]`. **The base game cannot produce a spin worth even half the cap**, so
the cap is reachable only through a feature long enough for the quadratic multiplier sum to
compensate — measured requirement ≈ 100+ spins, which occurs in 0.00593 % of features.

### 7.4 Counterfactual sweep — which lever actually moves the tail

Each variant re-calibrated to 96 % RTP by binary-stepping `PAY_SCALE` (3 iterations × 3 M
spins), then measured at **25,000,000 spins**, seed 31337. Everything else identical.

| variant | change | PAY_SCALE | RTP % | hit % | >1× % | ≥100× | **≥1000×** | ≥5000× | cap | RTP ≤1× | RTP ≥100× | **RTP ≥1000×** |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **A** | **baseline (shipped)** | 0.003128 | 96.14 | **80.01** | 4.85 | 1 in 518 | **1 in 20,956** | 1 in 2.8 M | never | 13.85 % | 55.10 % | **7.77 %** |
| B | royals pay 5 reels only | 0.003205 | 96.16 | **72.25** | 5.11 | 1 in 518 | 1 in 20,627 | 1 in 2.5 M | never | 13.37 % | 55.30 % | 7.90 % |
| C | `MIN_WAYS_REELS = 4` | 0.003165 | 96.16 | 73.75 | 4.87 | 1 in 518 | 1 in 20,678 | 1 in 2.5 M | never | 13.73 % | 55.18 % | 7.87 % |
| D | multiplier `+5`/spin | 0.002121 | 96.19 | 80.01 | 3.25 | 1 in 476 | 1 in 16,098 | 1 in 1.7 M | never | 10.74 % | 62.84 % | 10.29 % |
| **E** | **multiplier `×1.4`/spin** | 0.000227 | 97.50 | 80.01 | **0.64** | 1 in 932 | **1 in 3,514** | **1 in 102,881** | **1 in 2.27 M** | 1.72 % | 91.91 % | **60.73 %** |
| F | 8/10/12 FS, `+6`/spin | 0.002538 | 96.43 | 80.01 | 3.92 | 1 in 537 | 1 in 13,007 | 1 in 892,857 | 1 in 12.5 M | 12.06 % | 61.29 % | 13.53 % |
| G | B + D combined | 0.002173 | 96.22 | 72.25 | 3.31 | 1 in 477 | 1 in 15,893 | 1 in 1.7 M | never | 10.56 % | 63.01 % | 10.43 % |
| H | scatter weight 1.2, 12/15/20 FS | 0.008190 | 94.81 | 80.42 | 15.02 | 1 in 887 | 1 in 52,301 | never | never | 20.11 % | 31.49 % | 2.88 % |
| **I** | **retrigger `2→+8, 3→+15`** | 0.001253 | 96.86 | 80.01 | 1.73 | 1 in 657 | **1 in 6,296** | **1 in 120,773** | **1 in 735,294** | 7.45 % | 75.95 % | **35.07 %** |
| J | G + H | 0.006861 | 94.40 | 72.72 | 12.07 | 1 in 755 | 1 in 23,697 | 1 in 6.3 M | never | 18.73 % | 44.22 % | 6.73 % |

`[MEASURED]` — variants H and J did not fully converge on RTP (94.4–94.8 %) because their base
RTP dominates and the 3 M-spin calibration is noisy at that shape; their *shape* conclusions
still hold.

**What the sweep proves:**

1. **Hit-rate levers (B, C) do nothing to the tail.** Both drop the hit rate 6–8 pp and leave
   P(≥1000×) inside noise of baseline.
2. **Linear multiplier increases (D, F) are weak.** `+3 → +5` buys 1.30× more 1000× hits;
   `+3 → +6` with a shorter feature buys 1.61×.
3. **Compounding is the lever (E).** `×1.4`/spin at identical RTP gives **5.96× more 1000×
   hits**, makes 5000× 27× more likely, and makes the 10000× cap reachable at 1 in 2.27 M —
   within a factor of 2.2 of the Stake Engine reference allocation.
4. **Branching factor is the second lever (I).** Pushing `r` from 0.332 to 0.525 (mean feature
   length 15.3 → 21.5) gives **3.33× more 1000× hits** and puts the cap at 1 in 735 k, with no
   change to the multiplier law at all.
5. **Rarer scatters are counter-productive (H, J).** Moving RTP back into the base game to pay
   for a rarer trigger *flattens* the game: RTP above 1000× drops from 7.77 % to 2.88 %.
6. **E and I both cost the base game.** In E, base RTP falls to 1.64 % and only 0.64 % of spins
   pay over 1×. This is the M5 defect — one `PAY_SCALE` for two games. **Any rebuild must split
   the pay scale (base vs feature) or use separate paytables**, otherwise the tail fix
   guts the base game.

### 7.5 Prescription — target profile for the rebuild

Derived from the owner's benchmark plus the Stake Engine max-win reference [1]:

| parameter | current `[MEASURED]` | target `[DERIVED]` | how to get there |
|---|---:|---:|---|
| RTP | 95.91 % | 96.0 ± 0.2 pp | unchanged; re-calibrate |
| Hit rate | 80.01 % | **22–26 %** | royals pay 5 reels only + `MIN_WAYS_REELS = 4` + cut royal weight from 72/126 to ~50/126 |
| Avg win per hitting spin (base) | 0.2835× | **1.5–2.5×** | consequence of the above |
| Spins paying < 0.02× | 12.33 % | **0 %** | floor: never emit a win under 0.10× |
| Base RTP / FS RTP | 22.65 / 73.03 | 25 / 71 | split the pay scale |
| FS trigger | 1 in 141 | 1 in 140–180 | unchanged |
| Multiplier law | `+3` additive | **`×1.3–1.4` multiplicative**, or additive with a per-win *step* that itself grows | variant E |
| Retrigger branching `r` | 0.332 | 0.45–0.55 | variant I |
| P(≥ 1000×) | 1 in 20,956 | **1 in 8,000–10,000** | E or I; E+I combined overshoots |
| P(≥ 5000×) | 1 in ~3.6 M | 1 in 150,000–400,000 | E or I |
| P(max win 10000×) | 1 in 424 M | **1 in 1.0–2.5 M** (≈1 % of RTP) | E or I; verify against [1] |
| RTP share above 1000× | 7.77 % | **25–35 %** | E gives 60.7 % (too much), I gives 35.1 % |
| Volatility index (SD/spin) | 17.544× | 25–40× | consequence |
| Win-tier ladder top | 120× (`ui.js`) | ≥ 5000× | see audit 01 §win tiers |

`[DERIVED]` from the sweep. **Closest single-change candidate: variant I** (retrigger
`{2:+8, 3:+15}`) — it reaches 1 in 6,296 for 1000×, 1 in 735 k for the cap, and 35.07 % of RTP
above 1000×, while keeping a recognisable base game (base RTP 9.05 %, 1.73 % of spins over 1×).
It still needs the split pay scale to restore the base game.

---

## 8. Verification methodology — what a valid math sign-off requires here

| requirement | number | reason |
|---|---:|---|
| Minimum spins for ±1 pp RTP at 95 % confidence | **11,823,731** | `N = (1.96·σ/0.01)²`, σ = 17.544 `[DERIVED]` |
| Minimum spins for ±0.2 pp (the `SKILL.md` gate) | **295,593,000** | same formula `[DERIVED]` |
| Observed spread over 8 × 20 M blocks | 95.31 – 96.19 % | `[MEASURED]` |
| Spins needed to see 30 cap events at the target 1-in-1.04 M rate | 31,250,000 | `[DERIVED]` |
| Spins needed to see 30 cap events at the **current** rate | 12,708,000,000 | `[DERIVED]` — i.e. the cap cannot be validated by brute force; it must be forced via a criteria-quota split as [1] describes |

The last row is the practical argument for adopting the Stake Engine criteria/quota approach [1]
(separate simulation pools for `wincap`, `freegame`, `basegame`, `0`) rather than a single
undifferentiated Monte-Carlo loop.

---

## 9. Defects found, ranked

| # | Defect | Impact | File:line |
|---|---|---|---|
| **D1** | **Bonus Boost inverts the house edge** — scatter weight ×3 makes the FS retrigger branching super-critical (r = 2.14), every feature runs to `maxSpins`, RTP ≈ 102,000 %, cap hit 1 in ~10 spins | catastrophic / money | `config.js:124-129`, `grid.js:542-546`, `engine.js:39,63` |
| **D2** | **Buy does not reset the boost** and is charged at the base bet → 104× buy with 9229 % RTP | catastrophic / money | `engine.js:85-99` |
| **D3** | **Boost is mislabelled** — UI says "3× scatter chance", actual trigger frequency multiplier is **15.1×** | compliance / trust | `ui.js:1297` |
| **D4** | `MAX_WIN_X = 10000` unreachable: 1 in 424 M, 0.0025 % of RTP vs the 1 % reference | product | `config.js:166` |
| **D5** | 4 of 5 math tools dead (`M.newBoard` / `M.resolveArr` removed) | tooling | `sim.js:33`, `tune.js:25`, `calibrate.js:26`, `measure.js:25` |
| **D6** | `multiplier.max = 5000` unreachable (`maxSpins=400` caps m at 1199; max observed 557) | dead param | `config.js:113` |
| **D7** | `FREESPINS.multiplier.factor` swept by two tools, never read by the math | dead param | `tune.js:43`, `calibrate.js:48` |
| **D8** | 12.33 % of spins pay a non-zero win that displays as 0.00 at the default 0.20 bet | feel | `math.js:66-97` + bet levels |
| **D9** | `simfast.js` re-implements rather than imports `math.js`; nothing detects drift (currently bit-identical, verified) | tooling risk | `simfast.js:63-102` |
| **D10** | `math.js` caches its weight table lazily and never rebuilds → the math layer structurally cannot model a runtime weight change such as the boost | architecture | `math.js:18-26` |
| **D11** | Paytable renders `pays × PAY_SCALE`, so the top symbol reads "0.7835×" | presentation | `ui.js:570` |
| **D12** | `grid.js` defaults `MAX_SCATTERS || 4`, `math.js` defaults `|| 5` | latent | `grid.js:575` vs `math.js:101` |

---

## Sources

[1] Stake Engine — Math SDK, "Simulation Acceptance / max-win scenarios" (max-win hit-rate ≈ 1 % of available RTP worked example) — https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/repeat_info/
[2] Stake Engine — Math SDK, Distribution / BetMode criteria & quotas — https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/configuration_section/betmode_dist/
[3] Stake Engine — Math SDK, Utilities / analytics `.xlsx` (hit-rates, RTP contributions per win-range) — https://stakeengine.github.io/math-sdk/math_docs/utils_section/utilities/
[4] Stake Engine — Math SDK, home / overview — https://stakeengine.github.io/math-sdk/math_home/
[5] StakeEngine `math-sdk` source (open source) — https://github.com/StakeEngine/math-sdk

Primary source for everything tagged `[MEASURED]`: the files under
`C:\Users\noski\Desktop\SLOT 1\src\`, `C:\Users\noski\Desktop\SLOT 1\*.js`, and
`C:\Users\noski\Desktop\SLOT 1\generator-export\`, read on 2026-08-07, plus simulation runs
executed on the same date against those exact files (`node v24.13.1`). No file in `SLOT 1` was
modified. Simulation harnesses used: the project's own `simfast.js`, plus read-only harnesses in
the session scratchpad (`fastdist.js`, `measure2.js`, `sweep.js`, `sigma.js`, `parity.js`,
`dist_canon.js`, `subone.js`) that `require()` the project's `src/config.js` and `src/math.js`.

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "_meta": {
    "source": "C:\\Users\\noski\\Desktop\\SLOT 1 — src/config.js + src/math.js, read 2026-08-07",
    "simulatedSpins": 665000000,
    "simulatedFeatures": 8000000,
    "node": "v24.13.1",
    "status": "BASELINE — this is what exists today, not a target. Target block at the bottom."
  },

  "grid": { "cols": 5, "rows": 5, "maxWaysTheoretical": 3125, "model": "ways-left-to-right" },
  "minWaysReels": 3,
  "maxWinX": 10000,
  "maxScattersPerBoard": 5,
  "payScale": 0.003134,
  "payScaleIsGlobalXAxisScaling": true,

  "reelFillContract": {
    "type": "independentWeightedCells",
    "strips": false,
    "drawsPerBoard": 25,
    "drawOrder": "column-major",
    "weightTotalWithScatter": 126,
    "weightTotalWithoutScatter": 124,
    "scatterCapRedrawUsesNoScatterTable": true,
    "perReelWeightOverrides": 0,
    "rngContract": "() => number in [0,1), injected"
  },

  "symbols": [
    { "id": "K",       "kind": "royal",   "weight": 26,  "weightShare": 0.2063, "pays": { "4": 1,   "5": 4 },   "paysScaled": { "4": 0.003134, "5": 0.012536 }, "pFiveReels": 0.24752, "eWaysAtFive": 11.38, "typicalFiveReelWinX": 0.143 },
    { "id": "Q",       "kind": "royal",   "weight": 24,  "weightShare": 0.1905, "pays": { "4": 1.2, "5": 5 },   "paysScaled": { "4": 0.003761, "5": 0.015670 }, "pFiveReels": 0.20674, "eWaysAtFive": 9.76,  "typicalFiveReelWinX": 0.153 },
    { "id": "J",       "kind": "royal",   "weight": 22,  "weightShare": 0.1746, "pays": { "4": 1.5, "5": 6 },   "paysScaled": { "4": 0.004701, "5": 0.018804 }, "pFiveReels": 0.16873, "eWaysAtFive": 8.37,  "typicalFiveReelWinX": 0.157 },
    { "id": "CUFFS",   "kind": "mid",     "weight": 16,  "weightShare": 0.1270, "pays": { "3": 0.8, "4": 4,  "5": 26 },  "paysScaled": { "3": 0.002507, "4": 0.012536, "5": 0.081484 }, "pFiveReels": 0.07655, "eWaysAtFive": 5.25, "typicalFiveReelWinX": 0.428 },
    { "id": "WHISKEY", "kind": "mid",     "weight": 13,  "weightShare": 0.1032, "pays": { "3": 1,   "4": 5,  "5": 35 },  "paysScaled": { "3": 0.003134, "4": 0.015670, "5": 0.109690 }, "pFiveReels": 0.04479, "eWaysAtFive": 4.15, "typicalFiveReelWinX": 0.455 },
    { "id": "BOSS1",   "kind": "high",    "weight": 10,  "weightShare": 0.0794, "pays": { "3": 2,   "4": 14, "5": 140 }, "paysScaled": { "3": 0.006268, "4": 0.043876, "5": 0.438760 }, "pFiveReels": 0.02279, "eWaysAtFive": 3.28, "typicalFiveReelWinX": 1.439 },
    { "id": "BOSS2",   "kind": "high",    "weight": 8,   "weightShare": 0.0635, "pays": { "3": 3,   "4": 25, "5": 250 }, "paysScaled": { "3": 0.009402, "4": 0.078350, "5": 0.783500 }, "pFiveReels": 0.01305, "eWaysAtFive": 2.80, "typicalFiveReelWinX": 2.194 },
    { "id": "W",       "kind": "wild",    "weight": 5,   "weightShare": 0.0397, "pays": null, "substitutesAllPaySymbols": true },
    { "id": "SC",      "kind": "scatter", "weight": 2.0, "weightShare": 0.0159, "pays": null, "triggersFreeSpins": true }
  ],
  "wildId": "W",
  "scatterId": "SC",
  "royalWeightShare": 0.5714,

  "freeSpins": {
    "triggerByScatters": { "3": 10, "4": 12, "5": 15 },
    "retriggerByScatters": { "2": 5, "3": 10 },
    "multiplierStart": 2,
    "multiplierStepPerSpin": 3,
    "multiplierMax": 5000,
    "multiplierMaxReachable": 1199,
    "multiplierMaxObserved": 557,
    "multiplierGrowsOnLosingSpins": true,
    "multiplierLaw": "additive: m_k = 3k - 1, sum over n spins = n(3n+1)/2",
    "maxSpins": 400,
    "scatterInFreeSpins": true,
    "triggerProbability": 0.0070838,
    "triggerOneInN": 141.2,
    "triggerMixShare": { "3": 0.9132, "4": 0.0810, "5plus": 0.0058 },
    "meanAwardSpins": 10.191,
    "retriggerBranchingFactor": 0.33241,
    "meanFeatureLengthSpins": 15.27,
    "sdFeatureLengthSpins": 8.17,
    "pFeatureLenGte20": 0.24222,
    "pFeatureLenGte30": 0.07386,
    "pFeatureLenGte50": 0.008825,
    "pFeatureLenGte100": 0.0000593,
    "maxFeatureLengthObserved": 185,
    "meanMultiplierSumPerFeature": 457.5,
    "meanFeatureWinX": 103.39,
    "deadFreeSpinShare": 0.2021
  },

  "buy": {
    "tier3": { "costX": 104, "scatters": 3, "freeSpins": 10, "evX": 100.0, "buyRtp": 0.961, "pReturnCost": 0.2495, "pTenXCost": 0.00582 },
    "tier4": { "costX": 144, "scatters": 4, "freeSpins": 12, "evX": 137.7, "buyRtp": 0.956, "pReturnCost": 0.2626, "pTenXCost": 0.00400 },
    "tier5NotSold": { "scatters": 5, "freeSpins": 15, "evX": 206.7, "fairCostX": 215 },
    "chargedAtBaseBetIgnoringBoost": true
  },

  "boost": {
    "betMultiplier": 3,
    "scatterWeightMultiplier": 3,
    "labelledTriggerMultiplier": 3,
    "actualTriggerMultiplier": 15.1,
    "scatterWeightBoosted": 6.0,
    "pScatterCellBoosted": 0.046154,
    "triggerOneInNBoosted": 9.46,
    "retriggerBranchingFactorBoosted": 2.140,
    "meanFeatureLengthBoosted": 386.4,
    "rtpUnderBoost": 1019.94,
    "capHitOneInNSpinsBoosted": 9.8,
    "buyWithBoostRtpTier3": 92.289,
    "buyWithBoostRtpTier4": 68.016,
    "STATUS": "BROKEN — do not ship"
  },

  "betLevels": [0.10, 0.20, 0.30, 0.40, 0.50, 0.80, 1, 1.5, 2, 2.5, 4, 5, 8, 10, 20, 40, 60, 80, 100],
  "defaultBetIndex": 1,
  "startBalance": 1000,

  "measuredProfile": {
    "rtpMean": 0.95914,
    "rtpSdPer20MBlock": 0.00351,
    "rtpRangeOver8Blocks": [0.9531, 0.9619],
    "baseRtp": 0.22652,
    "featureRtp": 0.73033,
    "baseRtpShareOfTotal": 0.237,
    "featureRtpShareOfTotal": 0.763,
    "hitRate": 0.80010,
    "baseOnlyHitRate": 0.79791,
    "shareOfSpinsBelowStake": 0.9514,
    "medianWinningSpinX": 0.1003,
    "meanSubStakeWinX": 0.1772,
    "shareOfHitsBelowStake": 0.9479,
    "shareOfSpinsPayingUnder002X": 0.1233,
    "sdPerSpin": 17.544,
    "baseOnlySdPerSpin": 0.5909,
    "featureShareOfVariance": 0.9989,
    "maxBaseWinObservedIn100M": 105.97,
    "maxTotalWinObservedIn50M": 7849.1,
    "theoreticalMaxBaseSpinX": 4563.9,
    "spinsFor95CiPlusMinus1pp": 11823731,
    "spinsFor95CiPlusMinus0p2pp": 295593000
  },

  "winBucketsMeasured": {
    "_n": 50000000,
    "_columns": ["frequency", "oneInN", "rtpPoints", "shareOfRtp", "meanWinInBucketX"],
    "0x":         [0.199899, 5.0,    0.00,  0.0000, 0.0],
    "0-1x":       [0.751545, 1.3,   13.34,  0.1394, 0.1775],
    "1-5x":       [0.039059, 26,     7.33,  0.0766, 1.877],
    "5-20x":      [0.003616, 277,    3.47,  0.0363, 9.60],
    "20-50x":     [0.002372, 422,    7.83,  0.0819, 33.0],
    "50-100x":    [0.001589, 629,   11.26,  0.1177, 70.9],
    "100-500x":   [0.001714, 584,   34.59,  0.3615, 201.8],
    "500-1000x":  [0.000159, 6291,  10.70,  0.1118, 673.0],
    "1000x+":     [0.000047, 21259,  7.16,  0.0749, 1523.0]
  },

  "baseOnlyBucketsMeasured": {
    "_n": 50000000,
    "0x":       [0.202087, 4.95,      0.00],
    "0-1x":     [0.756313, 1.3,      13.40],
    "1-5x":     [0.039143, 26,        7.34],
    "5-20x":    [0.002419, 413,       1.81],
    "20-50x":   [0.000038, 26261,     0.10],
    "50-100x":  [0.00000074, 1351351, 0.005],
    "100x+":    [0.0, null, 0.0]
  },

  "tailMeasured": {
    "pWinGte100xOneIn": 518,
    "pWinGte1000xOneIn": 20956,
    "pWinGte5000xOneIn": 3600000,
    "pWinMaxWinOneIn": 423600000,
    "meanWinAbove1000x": 1523,
    "rtpShareAbove100x": 0.5510,
    "rtpShareAbove1000x": 0.0777,
    "maxWinRtpAllocation": 0.0000246,
    "maxWinRtpAllocationReference": 0.01,
    "maxWinUnderfundedFactor": 407
  },

  "sessionModel": {
    "spinsPerSession": 500,
    "sessionsSimulated": 400000,
    "avgSessionReturn": 0.9588,
    "avgBestSingleWinX": 223.2,
    "pSessionProfit": 0.3324,
    "pSessionContains100x": 0.6180,
    "pSessionContains500x": 0.09736,
    "pSessionContains1000x": 0.02346,
    "sessionsPer1000xHit": 42.6,
    "returnBuckets": { "lt10pct": 0.0000, "10-50pct": 0.2834, "50-100pct": 0.3842, "100-200pct": 0.2524, "200-1000pct": 0.0798, "gt1000pct": 0.0002 }
  },

  "counterfactualSweep": {
    "_n": 25000000,
    "_recalibratedTo": 0.96,
    "_columns": ["payScale", "rtpPct", "hitPct", "over1xPct", "gte100xOneIn", "gte1000xOneIn", "gte5000xOneIn", "capOneIn", "rtpShareLte1x", "rtpShareGte100x", "rtpShareGte1000x", "avgFsLen"],
    "A_baseline":            [0.003128, 96.14, 80.01, 4.85, 518, 20956, 2777778, null,     0.1385, 0.5510, 0.0777, 15.3],
    "B_royals5only":         [0.003205, 96.16, 72.25, 5.11, 518, 20627, 2500000, null,     0.1337, 0.5530, 0.0790, 15.3],
    "C_minWaysReels4":       [0.003165, 96.16, 73.75, 4.87, 518, 20678, 2500000, null,     0.1373, 0.5518, 0.0787, 15.3],
    "D_multPlus5":           [0.002121, 96.19, 80.01, 3.25, 476, 16098, 1666667, null,     0.1074, 0.6284, 0.1029, 15.3],
    "E_multTimes1p4":        [0.000227, 97.50, 80.01, 0.64, 932,  3514,  102881, 2272727,  0.0172, 0.9191, 0.6073, 15.3],
    "F_8fsPlus6":            [0.002538, 96.43, 80.01, 3.92, 537, 13007,  892857, 12500000, 0.1206, 0.6129, 0.1353, 12.3],
    "G_royals5_multPlus5":   [0.002173, 96.22, 72.25, 3.31, 477, 15893, 1666667, null,     0.1056, 0.6301, 0.1043, 15.3],
    "H_scatter1p2":          [0.008190, 94.81, 80.42, 15.02, 887, 52301, null,   null,     0.2011, 0.3149, 0.0288, 13.9],
    "I_retriggerHot":        [0.001253, 96.86, 80.01, 1.73, 657,  6296,  120773, 735294,   0.0745, 0.7595, 0.3507, 21.5],
    "J_G_plus_H":            [0.006861, 94.40, 72.72, 12.07, 755, 23697, 6250000, null,    0.1873, 0.4422, 0.0673, 13.9]
  },

  "TARGET_PROFILE_FOR_REBUILD": {
    "rtp": 0.96,
    "rtpTolerancePp": 0.2,
    "hitRate": [0.22, 0.26],
    "avgWinPerHittingSpinX": [1.5, 2.5],
    "minEmittedWinX": 0.10,
    "baseRtpShare": 0.25,
    "featureRtpShare": 0.71,
    "fsTriggerOneIn": [140, 180],
    "multiplierLaw": "multiplicative",
    "multiplierStepFactor": [1.30, 1.40],
    "multiplierStart": 2,
    "retriggerBranchingFactor": [0.45, 0.55],
    "pWinGte1000xOneIn": [8000, 10000],
    "pWinGte5000xOneIn": [150000, 400000],
    "pMaxWinOneIn": [1000000, 2500000],
    "maxWinRtpAllocation": 0.01,
    "rtpShareAbove1000x": [0.25, 0.35],
    "sdPerSpin": [25, 40],
    "winTierCount": 6,
    "topWinTierThresholdX": 5000,
    "separatePayScaleForBaseAndFeature": true,
    "verificationSpinsMinimum": 295593000,
    "verificationMethod": "criteria-quota split per Stake Engine math-sdk (wincap / freegame / basegame / zero pools)"
  }
}
```

---

## GAPS

- **Live-game verification.** Everything here was measured against `src/math.js` and a
  bit-identical re-implementation. The *shipped* board is produced by `grid.js`
  `rng.weightedPick` (`grid.js:533/573`), which I verified matches by inspection (same weights,
  same no-scatter re-draw) but **did not measure end-to-end in the browser**.
  *Settled by:* instrumenting `engine.js:194` to log `res.totalX` over ≥ 1 M headless spins and
  comparing the bucket histogram against §6.1.
- **Boost RTP under the real renderer.** The 102,000 % figure is from a simulation that applies
  `scatterWeightMultiplier: 3` to the same fill contract. If `grid.js` re-applies the cap or the
  boost differently at runtime the exact number will move — the *direction* (super-critical
  branching, `r = 2.14 > 1`) is arithmetic and will not.
  *Settled by:* toggling boost in the browser and logging 10,000 spins.
- **Whether the boost is meant to be a bet-multiplied ante or a scatter-frequency ante.** Two
  different products; the config implements both at once. Owner decision required.
- **P(5000×) precision.** 21 events across 75 M spins → 1 in ~3.6 M with a Poisson 1σ of ±22 %.
  *Settled by:* a forced-criteria run (Stake-Engine-style quota pools) rather than brute force.
- **Exact P(max win).** Based on **one** cap event in 3 M features. The 1-in-424 M figure carries
  a Poisson 1σ of ±100 %. The conclusion ("decorative, ~400× underfunded") is robust to that
  error bar; the point estimate is not.
  *Settled by:* a `force_wincap` simulation pool per [1].
- **Competitor benchmark values.** I could not find a published, citable per-game table of
  hit rate / P(≥1000×) / max-win hit frequency for named 2021+ high-volatility releases. The
  only hard external anchor used here is the Stake Engine 1 %-of-RTP max-win allocation [1].
  Every comparison to "competitor slots at the same RTP" in this document is therefore framed
  against the owner's own stated benchmark (1000× per ~20 heavy sessions) and against [1],
  never against an invented competitor number.
  *Settled by:* published math/PAR sheets or provider RTP reports for 3–5 named modern titles →
  `references/math/02-benchmark-table-modern-slots.md`.
- **Whether `MIN_WAYS_REELS = 3` was intended to apply to royals.** Royals have no 3-reel pay,
  so the constant is effectively 4 for them. Config comment does not say which was intended.
- **Whether the 4 dead simulators should be repaired or deleted.** They encode an older tumble
  model; repairing them means rewriting them against `waysEval`. Recommend deleting `sim.js`,
  `tune.js`, `calibrate.js`, `measure.js` and extending `simfast.js` with the bucket histogram
  (which it currently does not print) — but that is an owner call, and this audit changed
  nothing.
- **Buy price after the tail fix.** The 104× / 144× prices are correct *for the current shape*.
  Any change to the multiplier law or branching factor invalidates them and they must be
  re-derived (`EV / 0.96`).
