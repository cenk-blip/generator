# Session experience and player-facing variance — what the distribution feels like from the seat

RTP and SD describe an infinite sequence. Nobody plays an infinite sequence. A player plays
300–800 spins from a bankroll of 100–500 stakes and forms an opinion in the first ninety
seconds. This document converts long-run math into the numbers that opinion is made of, and
gives the code to compute all of them.

Confidence tags: `[IDENTITY]` mathematically necessary · `[DERIVED]` computed here from stated
inputs · `[MEASURED]` from our simulator against `src/math.js` · `[SIMULATED]` Monte Carlo run
for this document (code in §10, reproducible) · `[BENCHMARK]` industry reference ·
`[ESTIMATE]` judgement.

Prerequisite: `01-volatility-and-distribution-shaping.md`. The bucket histogram used throughout
comes from there.

**Reconciliation note.** Reference 01 labels its histogram "base-game". It is not — it is the
**total per-spin payout distribution**, feature payouts folded in. Proof: `0.9595 / 0.8003 =
1.1989`, exactly the reported "avg win per hit 1.19x overall", and the bucket RTP shares
multiply out to 0.95950 against total RTP, not against base RTP 0.2265. Every number below uses
that reading. `[DERIVED]`

| Bucket | Freq | RTP share | RTP points | Mean in bucket |
|---|---|---|---|---|
| 0x | 19.970% | 0.00% | 0.0000 | 0 |
| 0–1x | 75.190% | 13.95% | 0.13385 | 0.1780 |
| 1–5x | 3.890% | 7.64% | 0.07331 | 1.8845 |
| 5–20x | 0.360% | 3.64% | 0.03493 | 9.7017 |
| 20–50x | 0.240% | 8.15% | 0.07820 | 32.583 |
| 50–100x | 0.160% | 11.82% | 0.11341 | 70.883 |
| 100–500x | 0.170% | 35.97% | 0.34513 | 203.02 |
| 500–1000x | 0.015% | 10.71% | 0.10276 | 685.08 |
| 1000x+ | 0.005% | 8.12% | 0.07791 | 1558.2 |

`[MEASURED]` / `[DERIVED]` (mean-in-bucket column). Sums to RTP 0.95950, hit rate 80.030%.

---

## 1. The session is a stopped random walk, and the CLT does not save you

### 1.1 Setup `[IDENTITY]`

Let `X` be the per-spin payout in stake units, `Y = X − 1` the per-spin net. Over `n` spins:

```
S_n  =  Σ Y_i
E[S_n]   =  n·(RTP − 1)          = −n·h            h = house edge
SD[S_n]  =  σ·√n                                    σ = per-spin SD of X
skew[S_n] =  γ₁ / √n                                γ₁ = per-spin skewness
```

The bankroll adds an absorbing barrier at `−B`, so the observable is the *stopped* walk
`S_{n∧τ}` where `τ = inf{k : B + S_k < 1}`.

### 1.2 The normal approximation and exactly how wrong it is

Everyone reaches for `P(up) = P(S_n > 0) ≈ 1 − Φ(√n·h/σ)`. For our game at n = 500:

```
√500 · 0.0405 / 18.31  =  0.04946      →  P(up) ≈ 1 − Φ(0.04946) = 0.4803
```
`[DERIVED]`

Measured by simulation, **unbounded** bankroll (no absorbing barrier, so the only error source
is the approximation itself), 120 000 sessions: **P(up) = 0.3277**, median P&L **−143.7**.
`[SIMULATED]` The normal approximation overstates P(up) by **15.3 percentage points** and puts
the median at −20.3 when it is −143.7. It is not slightly wrong, it is useless.

Full comparison, unbounded P&L after n spins `[SIMULATED]`:

| Game | n | E[S_n] | SD[S_n] | median | **P(up) true** | **P(up) normal** | p05 | p95 | p99 | skew γ_n |
|---|---|---|---|---|---|---|---|---|---|---|
| low | 500 | −19.6 | 48.2 | −22.6 | 0.3201 | 0.3422 | −95 | 63 | 103 | 0.33 |
| medium | 500 | −19.1 | 143.7 | −43.9 | 0.3536 | 0.4470 | −186 | 214 | 429 | 5.41 |
| high | 500 | −20.4 | 298.5 | −86.0 | 0.3200 | 0.4728 | −266 | 405 | 1014 | 8.09 |
| extreme | 500 | −20.2 | 590.7 | −143.5 | 0.2795 | 0.4864 | −340 | 605 | 1815 | 16.39 |
| **ours** | **100** | −4.1 | 183.1 | −64.9 | **0.2443** | **0.4911** | −84 | 288 | 742 | 9.17 |
| **ours** | **500** | −20.3 | 409.5 | **−143.7** | **0.3277** | **0.4802** | −366 | 705 | 1465 | 4.10 |
| **ours** | **2000** | −81.3 | 818.9 | −241.9 | 0.3704 | 0.4605 | −1034 | 1381 | 2613 | 2.05 |

The normal error is 2 pp for the low-volatility game and 25 pp for ours at n = 100. The
approximation degrades exactly in proportion to `γ_n`.

The cause is skewness, and it is enormous:

| Game | mean | SD | CV | skew γ₁ | excess kurtosis | n for CLT (25γ₁²) |
|---|---|---|---|---|---|---|
| low-vol ref | 0.9608 | 2.16 | 2.24 | 7.3 | 144 | 1 332 |
| medium ref | 0.9617 | 6.43 | 6.68 | 121.0 | 59 737 | 365 915 |
| high ref | 0.9592 | 13.35 | 13.92 | 180.9 | 82 687 | 818 519 |
| extreme ref | 0.9597 | 26.42 | 27.53 | 366.6 | 257 766 | 3 359 306 |
| **ours (current)** | 0.9594 | 18.31 | 19.09 | **91.7** | 19 011 | **210 303** |
| ours (rebuild) | 0.9634 | 16.88 | 17.52 | 98.4 | 25 296 | 242 290 |

`[SIMULATED]` 8M draws each. The last column is the standard Cochran rule
`n ≳ 25·γ₁²` for the sample mean to be usable as normal. `[BENCHMARK]`

> **Rule: the CLT becomes usable for our game at ~210 000 spins. A session is 500. Never use a
> normal approximation for anything a player will experience. Simulate.**

### 1.3 The one closed form that does work: Cornish–Fisher `[DERIVED]`

If you need P(up) without a simulator, the first-order Cornish–Fisher expansion corrects the
normal quantile for skewness. Note it must be **inverted**, not applied forward:

```
γ_n  =  γ₁ / √n
quantile:   x_α  =  E[S_n] + SD[S_n]·( z_α + (γ_n/6)·(z_α² − 1) )
P(S_n > 0): solve  z + (γ_n/6)(z² − 1) = −E[S_n]/SD[S_n]  for z,  then P = 1 − Φ(z)
            i.e.  (γ_n/6)z² + z − (γ_n/6) − E' = 0,  E' = −E[S_n]/SD[S_n]
```
`[IDENTITY]` given the expansion.

Our game, n = 500: `γ_n = 91.7/√500 = 4.101`, `E = −20.3`, `SD = 409.5`, `E' = 0.04957`.

```
0.6835 z² + z − 0.73307 = 0   →   z = 0.5364   →   P(up) ≈ 1 − Φ(0.5364) = 0.2958
median (z = 0): −20.3 − 0.6835·409.5 = −300.1
```
`[DERIVED]`

| | normal | Cornish–Fisher | **simulated truth** |
|---|---|---|---|
| P(up), n=500 | 0.4802 (+15.3 pp) | **0.2958 (−3.2 pp)** | 0.3277 |
| median, n=500 | −20.3 | −300.1 (2.1x too low) | −143.7 |

**Use Cornish–Fisher for P(up) — it cuts the error five-fold. Do not use it for the median; it
over-corrects by a factor of two.** For the median there is no shortcut: simulate.

---

## 2. Session outcome distribution: median, P(up), P(bust), expected length

### 2.1 The algorithm (this is the whole of §2 — everything else is output)

```js
// One session. Returns end bankroll, spins survived, and the run-length telemetry of §4.
function session(draw, rng, { bankroll, spins, bet = 1, profitX = 1, eventX = 5 }) {
  let bal = bankroll, peak = bankroll, i = 0;
  let rDead = 0, rNoProfit = 0, rNoEvent = 0, mDead = 0, mNoProfit = 0, mNoEvent = 0;
  for (; i < spins; i++) {
    if (bal < bet) break;                       // absorbing barrier
    bal -= bet;
    const w = draw(rng);                        // payout in stake units
    bal += w;
    if (bal > peak) peak = bal;
    if (w === 0)        { if (++rDead     > mDead)     mDead     = rDead; }     else rDead = 0;
    if (w <= profitX)   { if (++rNoProfit > mNoProfit) mNoProfit = rNoProfit; } else rNoProfit = 0;
    if (w <  eventX)    { if (++rNoEvent  > mNoEvent)  mNoEvent  = rNoEvent; }  else rNoEvent = 0;
  }
  return { end: bal, spinsPlayed: i, peak, mDead, mNoProfit, mNoEvent };
}
// Run 100k+ of these. Report percentiles of `end`, not the mean — the mean is a lie (§2.3).
```

100 000 sessions is enough for percentiles up to p99; use 1M for p99.9. `[ESTIMATE]`

### 2.2 Our game, 500 spins, bankroll 200 stakes, bet 1 `[SIMULATED]`

150 000 sessions per row. All values in stake units. Bankroll 200 = a €0.20 player with €40.

| Game (all RTP ≈ 95.95%) | P(bust) | P(up) | P(2x) | p05 | p25 | **median** | p75 | p90 | p95 | p99 | p99.9 | mean end | median spins |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| low-vol ref (SD 2.16) | 0.00% | 32.1% | 0.01% | 105 | 146 | **177** | 211 | 242 | 263 | 304 | 354 | 180 | 500 |
| medium ref (SD 6.43) | 4.5% | 35.7% | 5.6% | 8 | 90 | **157** | 240 | 338 | 413 | 622 | 1175 | 180 | 500 |
| high ref (SD 13.35) | 25.9% | 31.2% | 11.4% | 0.2 | 1.0 | **107** | 242 | 429 | 604 | 1205 | 3109 | 181 | 500 |
| extreme ref (SD 26.4) | 49.0% | 24.9% | 12.5% | 0.1 | 0.5 | **9** | 199 | 474 | 757 | 1884 | 6390 | 183 | 500 |
| **OURS, current** | **53.8%** | **27.6%** | 16.1% | 0.1 | 0.5 | **0.9** | 238 | 572 | 859 | 1609 | 3245 | 184 | **456** |
| OURS, rebuild (§8) | 47.6% | 29.0% | 15.2% | 0.1 | 0.5 | **20.3** | 245 | — | 778 | 1495 | — | — | 500 |

Dashes are percentiles the rebuild run did not emit, not missing data points of interest.

**Read the median column.** The median player of our current build ends a 500-spin session with
**0.9 stakes** — busted. The median player of the low-vol game at the *same RTP* ends with 177,
having lost 12% of their bankroll. Identical RTP. Identical expected end bankroll (180–184 in
every row, as it must be: `200 − 500×0.0405 = 179.8` `[IDENTITY]`).

### 2.3 Why you must never quote the mean

Every row above has mean end bankroll ≈ 180. That number describes **nobody**. For our current
build the mean sits at the 74th percentile of the outcome distribution — three players in four
end below the "average" outcome. `[SIMULATED]`

The reporting rule: **median, p05, p25, p75, p95, P(bust), P(up), P(2x). Never the mean alone.**

### 2.4 Bankroll sweep `[SIMULATED]`

60 000 sessions per row, 500 spins.

| Bankroll | Game | P(bust) | P(up) | P(2x) | median | p95 | p99 |
|---|---|---|---|---|---|---|---|
| 50 | current | 90.5% | 8.8% | 8.0% | 0.6 | 301 | 1011 |
| 50 | rebuild | 89.5% | 9.5% | 8.5% | 0.6 | 294 | 899 |
| 50 | low-vol | 44.4% | 30.2% | 7.5% | 18.1 | 112 | 153 |
| 50 | extreme | 90.6% | 8.4% | 7.2% | 0.6 | 228 | 965 |
| 100 | current | 79.7% | 16.7% | 13.2% | 0.7 | 594 | 1326 |
| 100 | rebuild | 77.1% | 18.0% | 13.7% | 0.7 | 549 | 1213 |
| 100 | low-vol | 6.5% | 31.8% | 1.1% | 77.2 | 163 | 203 |
| 100 | extreme | 79.0% | 15.8% | 11.4% | 0.6 | 487 | 1392 |
| 200 | current | 53.8% | 27.8% | 16.3% | 0.9 | 867 | 1616 |
| 200 | rebuild | 47.6% | 29.0% | 15.2% | 20.3 | 778 | 1495 |
| 200 | low-vol | 0.0% | 32.0% | 0.02% | 177 | 263 | 305 |
| 200 | extreme | 49.1% | 24.9% | 12.5% | 8.1 | 762 | 1877 |
| 500 | current | 0.0% | 33.3% | 8.6% | 357 | 1218 | 2000 |
| 500 | rebuild | 0.0% | 32.9% | 6.9% | 377 | 1120 | 1886 |
| 1000 | current | 0.0% | 33.3% | 2.6% | 857 | 1718 | 2500 |

Two things fall out of this table. `[DERIVED]`

1. **P(up) is pinned near 1/3 for every high-volatility configuration and every bankroll.**
   That is a structural constant of a ~96% RTP game with a heavy tail: roughly one session in
   three ends in profit no matter what you do to the body. It cannot be tuned upward without
   moving RTP out of the tail.
2. **Bankroll 500 (2 500 spins of runway at 500 spins played) is the threshold where bust stops
   happening.** Below ~2.5x the session's total wager, bust dominates the experience. Our
   current build needs `bankroll ≥ 500 stakes` for a 500-spin session to be bust-free — that is
   a €100 bankroll at €0.20. Most players do not have it.

### 2.5 Expected session length, and why `B/(1−RTP)` is a fiction

The classic "time on device" formula: `[IDENTITY]`

```
E[spins to bust]  =  B / (bet · (1 − RTP))       // valid only if the walk is nearly deterministic
```

For B = 200, RTP = 0.9595 this gives **4 938 spins**. Measured, playing to bust with no spin
cap (6 000 sessions, 50 000-spin ceiling): `[SIMULATED]`

| B | Game | **median spins** | p05 | p25 | p75 | mean spins | `B/(1−RTP)` | median / formula |
|---|---|---|---|---|---|---|---|---|
| 100 | current | **166** | 119 | 129 | 350 | 1 508 | 2 469 | 0.067 |
| 100 | rebuild | 185 | 124 | 142 | 462 | 1 660 | 2 469 | 0.075 |
| 100 | low-vol | 1 610 | 466 | 912 | 3 052 | 2 523 | 2 469 | 0.652 |
| 100 | extreme | 198 | 113 | 140 | 412 | 1 206 | 2 469 | 0.080 |
| 200 | current | **454** | 249 | 296 | 1 160 | 3 048 | 4 938 | 0.092 |
| 200 | rebuild | 530 | 268 | 335 | 1 428 | 3 065 | 4 938 | 0.107 |
| 200 | low-vol | 3 825 | 1 397 | 2 436 | 6 173 | 4 991 | 4 938 | 0.775 |
| 200 | extreme | 523 | 255 | 341 | 1 145 | 2 376 | 4 938 | 0.106 |
| 500 | current | **1 910** | 722 | 1 049 | 5 297 | 7 106 | 12 346 | 0.155 |
| 500 | rebuild | 2 153 | 786 | 1 173 | 5 881 | 7 272 | 12 346 | 0.174 |
| 500 | low-vol | 11 054 | 5 485 | 8 220 | 14 943 | 12 386 | 12 346 | 0.895 |

The formula is accurate for the low-volatility game (mean 4 991 vs 4 938) and **off by a factor
of eleven at the median for ours**. It is a statement about the mean of a distribution whose
mean is carried by the 3% of sessions that hit the tail.

### 2.6 Felt house edge — the single number that explains "this game is tight" `[DERIVED]`

```
felt_edge  =  bankroll / median_spins_to_bust
```

This is the loss rate the median player actually experiences, as opposed to the nominal edge.

| Game | nominal edge | felt edge (B=200) | ratio |
|---|---|---|---|
| low-vol ref | 4.05% | 200/3825 = **5.2%** | 1.29x |
| extreme ref | 4.05% | 200/523 = **38.2%** | 9.4x |
| **ours, current** | 4.05% | 200/454 = **44.1%** | **10.9x** |
| ours, rebuild | 4.05% | 200/530 = **37.7%** | 9.3x |

**Our 80% hit rate produces the shortest median session of every game tested, at every
bankroll.** Sub-stake wins do not slow the drain; they decorate it. The felt edge is 10.9x the
nominal edge, and that gap — not the 95.95% on the info screen — is what the player is
responding to when they say the game is stingy.

### 2.7 "Can I double it?" — P(reach a target before busting) `[DERIVED]` / `[SIMULATED]`

The Brownian approximation with drift `μ = RTP − 1` and variance `σ²` per spin:

```
P(hit +W before −B)  =  (1 − e^{2μB/σ²}) / (e^{−2μW/σ²} − e^{2μB/σ²})
```
`[IDENTITY]` for Brownian motion. It is the standard formula and, like the normal
approximation, it fails on our distribution. 30 000 unlimited-length runs per row:

| B | W | Game | **simulated** | Brownian | median spins to resolve |
|---|---|---|---|---|---|
| 200 | 200 | current | **28.6%** | 48.8% | 319 |
| 200 | 800 | current | **12.5%** | 18.2% | 420 |
| 500 | 500 | current | **33.3%** | 47.0% | 1 136 |
| 200 | 200 | rebuild | **29.7%** | 48.7% | 357 |
| 200 | 800 | rebuild | **12.3%** | 17.9% | 487 |
| 200 | 200 | low-vol | **3.6%** | 2.9% | 3 677 |
| 200 | 800 | low-vol | **0.0%** | 0.0% | 3 796 |
| 200 | 200 | extreme | **24.1%** | 49.6% | 379 |
| 500 | 500 | extreme | **26.1%** | 49.0% | 1 317 |

The Brownian formula is accurate at low volatility (2.9% vs 3.6%) and **overstates by a factor
of two at high volatility** — same failure mode, same cause. Use it only as an upper bound.

Two usable results: **"double or bust" from a 200-stake bankroll resolves in a median 319
spins and the player doubles 28.6% of the time**, and the low-volatility game at identical RTP
gives 3.6%. That 8-fold difference in the chance of doubling is the entire commercial argument
for volatility, expressed as one number.

---

## 3. Same RTP, different volatility — the comparison, with numbers

### 3.1 A parametric family you can actually build against `[DERIVED]`

Model a spin as: miss with probability `1−h`; on a hit, payout is lognormal(μ, σ). Then

```
RTP  =  h · exp(μ + σ²/2)                    →   μ = ln(RTP/h) − σ²/2
SD   =  RTP · sqrt( exp(σ²)/h − 1 )                                     ← closed form
median payout given a hit  =  exp(μ)
avg win per hit            =  RTP / h
```

`[IDENTITY]` given the model. Two knobs — hit rate `h` and log-spread `σ` — reach the whole
volatility space at fixed RTP. This is the fastest way to answer "what if we made it more
volatile" before writing any reel math.

Fitting our measured game: solve `SD = 17.73` at `h = 0.8003`, `RTP = 0.9595`:

```
(17.73/0.9595)² + 1  =  342.4   →   exp(σ²) = 342.4 × 0.8003 = 274.1   →   σ = 2.369
```
`[DERIVED]` The fit reproduces the measured SD exactly.

### 3.2 The ladder at identical RTP 95.95% `[DERIVED]` / `[SIMULATED]`

| Class | h | σ | SD | CV | median win per hit | avg win per hit |
|---|---|---|---|---|---|---|
| low | 45% | 1.0 | 2.15 | 2.25 | 1.293x | 2.13x |
| medium | 30% | 1.6 | 6.23 | 6.49 | 0.889x | 3.20x |
| high | 24% | 2.0 | 14.44 | 15.05 | 0.541x | 4.00x |
| extreme | 18% | 2.3 | 31.84 | 33.18 | 0.379x | 5.33x |
| **ours** | **80.03%** | **2.369** | **17.72** | **18.47** | **0.0725x** | **1.199x** |

Our game is the anomaly this table exists to expose: `h = 0.80` is *low-volatility* territory,
`σ = 2.37` is *beyond-extreme* territory. We pay for the volatility of a Nolimit game and
deliver the hit pattern of a fruit machine. The median winning spin returns **7.25% of stake**.

### 3.3 What changes and what does not, at constant RTP

From §2.2, low-vol (SD 2.15) versus extreme (SD 31.8), both 95.95%, both 500 spins, B = 200:

| | low-vol | extreme | change |
|---|---|---|---|
| mean end bankroll | 179.8 | 182.9 | **unchanged** (identity) |
| P(up) | 32.1% | 24.9% | −7 pp |
| median end | 177 | 9 | **−95%** |
| P(bust) | 0.0% | 49.0% | +49 pp |
| P(double) | 0.01% | 12.5% | **×1250** |
| p95 end | 263 | 757 | ×2.9 |
| p99.9 end | 354 | 6 390 | ×18 |
| median spins to bust (B=200) | 3 825 | 523 | −86% |
| longest dead run in session | 9.5 | 24.2 | ×2.5 |
| longest no-profit run | 16.9 | 60.5 | ×3.6 |

`[SIMULATED]`

**The trade, stated exactly:** at constant RTP, volatility converts *median outcome* into
*P(double)*. Going from low to extreme costs the median player 168 stakes of end bankroll and
buys a 1250-fold increase in the chance of doubling. There is no third option — the mean is
fixed by RTP, so any probability mass you add to the top comes out of the middle.

The design question is therefore never "how volatile", it is **"which percentile of the player
base are we designing the median experience for"**.

---

## 4. Dead runs and drought runs — the underused design number

### 4.1 The distribution `[IDENTITY]` / `[BENCHMARK]`

For an event with per-spin probability `p` (`q = 1−p`), in a session of `n` spins, the longest
run of *non*-events `L_n` is asymptotically Gumbel. Schilling's result:

```
E[L_n]   ≈  ln(n·p)/ln(1/q)  +  γ/ln(1/q)  −  1/2          γ = 0.5772156649
SD[L_n]  ≈  sqrt( π²/(6·ln²(1/q)) + 1/12 )                  ≈ 1.283/ln(1/q)
P(L_n ≥ x)  =  1 − exp( −n·p·q^x )                          ← the useful one
quantile:  L_α  =  ln( −ln(α) / (n·p) ) / ln(q)
```

Sanity check against the textbook case: fair coin, n = 200 → `E[L] = 6.98`, `SD = 1.87`, i.e.
"about 7 heads in a row, ±3". `[DERIVED]` Matches the published result.

`P(L_n ≥ x) = 1 − exp(−n·p·q^x)` is the line to put in your tuning script. It answers the
question a designer actually has: *what fraction of players will sit through a 100-spin
drought?*

### 4.2 Our current game, n = 500 `[DERIVED]`

In each row `p` is the probability of the *event that breaks the streak*, so the dead-spin row
uses `p = P(hit) = 0.80025`.

| Non-event streak | p (breaking event) | E[L] | SD | p95 | P(L≥25) | P(L≥50) | P(L≥100) | P(L≥200) |
|---|---|---|---|---|---|---|---|---|
| dead spins (payout 0) | 80.025% | **3.6** | 0.8 | 5.6 | ~0 | ~0 | ~0 | ~0 |
| no profitable spin (≤1x) | 4.840% | **75.4** | 25.9 | 124.1 | 99.9% | 86.8% | 15.6% | 0.1% |
| no win ≥5x | 0.949% | **223.3** | 134.5 | 474.8 | 97.6% | 94.7% | 83.9% | 50.6% |
| no bonus | 0.709% | **258.4** | 180.2 | 595.2 | 94.9% | 91.7% | 82.5% | 57.4% |
| no win ≥20x | 0.445% | **308.2** | 287.6 | 845.3 | 86.3% | 83.1% | 75.9% | 59.8% |

`[DERIVED]` from `[MEASURED]` rates.

Read the third row. **In a typical 500-spin session the player sits through a 223-spin stretch —
45% of the entire session — with no win of 5x or more.** At 3.5 s/spin that is **13.0 minutes**
of nothing. At the 95th percentile it is 475 spins: a player can complete an entire session and
never see a 5x.

Empirically, inside the actual simulated sessions the runs come out *shorter* than Schilling
predicts — longest no-profit run mean **70.8** (vs 75.4), longest no-≥5x run mean **193.8**
(vs 223.3) — because 53.8% of sessions bust before spin 500 and a truncated session cannot
contain a 400-spin drought. `[SIMULATED]` The same truncation makes the *session-level* miss
probability much worse than the analytic figure:

```
P(no ≥5x in 500 spins played)  =  (1 − 0.00949)⁵⁰⁰  =  0.85%      [DERIVED]
P(no ≥5x in a real session)    =  9.1%                             [SIMULATED]
```

The 10-fold gap is bust. **Always compute drought statistics on the stopped walk, not the free
one** — the analytic number understates the problem by an order of magnitude.

**The 80% hit rate buys a 3.6-spin dead run and pays for it with a 75-spin no-profit run.**
That is the trade, and it is a bad one — a 3.6-spin dead streak is invisible to the player
because the alternative is a 0.18x "win" that is also nothing.

### 4.3 The design table: E[longest drought] versus event rate, n = 500 `[DERIVED]`

This is the table to design against. Pick the drought you are willing to inflict, read off the
event rate you must build.

| Event rate | p | E[longest drought] | p95 | E[L] in minutes @3.5s | p95 minutes |
|---|---|---|---|---|---|
| 1 in 5 | 0.2000 | 22.7 | 33.9 | 1.3 | 2.0 |
| 1 in 10 | 0.1000 | 42.1 | 65.3 | 2.5 | 3.8 |
| 1 in 15 | 0.0667 | 58.7 | 93.9 | 3.4 | 5.5 |
| 1 in 20 | 0.0500 | 73.5 | 120.7 | 4.3 | 7.0 |
| 1 in 25 | 0.0400 | 87.0 | 146.1 | 5.1 | 8.5 |
| 1 in 30 | 0.0333 | 99.5 | 170.6 | 5.8 | 10.0 |
| 1 in 40 | 0.0250 | 122.1 | 217.1 | 7.1 | 12.7 |
| 1 in 50 | 0.0200 | 142.0 | 261.0 | 8.3 | 15.2 |
| 1 in 75 | 0.0133 | 183.8 | 362.6 | 10.7 | 21.2 |
| 1 in 100 | 0.0100 | 217.1 | 455.7 | 12.7 | 26.6 |
| **1 in 141 (our bonus)** | 0.0071 | **258.4** | **595.2** | **15.1** | **34.7** |
| 1 in 200 | 0.0050 | 297.5 | 775.4 | 17.4 | 45.2 |
| 1 in 300 | 0.0033 | 325.4 | 1042.6 | 19.0 | 60.8 |

Session length matters less than you would guess, because the growth is logarithmic:

| Event rate | E[L] n=200 | n=500 | n=1000 | n=2000 |
|---|---|---|---|---|
| 1 in 20 | 55.6 | 73.5 | 87.0 | 100.5 |
| 1 in 50 | 96.7 | 142.0 | 176.4 | 210.7 |
| 1 in 141 | 129.7 | 258.4 | 355.8 | 453.2 |

`[DERIVED]`

> **Design rule `[ESTIMATE]`: the top-tier "meaningful event" must fire at 1-in-25 or better if
> you want the worst drought in a session to stay under 90 spins (≈5 minutes). Every halving of
> the event rate roughly doubles the drought. Because `E[L] ≈ (1/p)·ln(np)`, buying a shorter
> drought costs event frequency linearly — there is no clever way around it.**

### 4.4 P(zero bonuses in a session) — the number that kills casual retention `[DERIVED]`

```
P(no trigger in n spins)  =  (1 − p_trigger)^n
```

At our 1-in-141:

| Session length | 100 | 200 | 300 | 500 | 1000 |
|---|---|---|---|---|---|
| P(zero bonuses) | 49.1% | 24.1% | 11.8% | 2.85% | 0.08% |

**A player who does 200 spins has a 24% chance of never seeing the feature.** For a game whose
73 RTP points live in that feature, one casual session in four is a demo of the base game only.

---

## 5. Psychology anchors that are actually measurable

Three, all computable from the paytable and symbol weights with no play data.

### 5.1 Near-miss frequency — computed from our actual symbol weights `[DERIVED]`

Weights: `K26 Q24 J22 CUFFS16 WHISKEY13 BOSS1-10 BOSS2-8 WILD5 SCATTER2`, total **126**.
Reels are independent weighted cells, so scatter count on a 5x5 grid is Binomial(25, 2/126):

```
P(scatter | cell) = 2/126 = 0.0158730
```

| Scatters | P | 1 in |
|---|---|---|
| 0 | 0.6703143 | 1.5 |
| 1 | 0.2702880 | 3.7 |
| **2 (near miss)** | **0.0523138** | **19.1** |
| 3 | 0.0064689 | 154.6 |
| 4 | 0.0005739 | 1 742.6 |
| 5 | 0.0000389 | 25 724 |
| **≥3 (trigger)** | **0.0070838** | **141.2** |

The computed trigger rate of **1 in 141.2** matches the measured 1-in-141 exactly. The model is
correct, so every derived number below is trustworthy.

```
near-miss : trigger  =  0.0523138 / 0.0070838  =  7.38 : 1
```

**The anticipation number is the one that matters.** A 2-scatter grid is only a near miss if the
player *sees it developing*. With left-to-right reel stops, the anticipation condition is
"≥2 scatters visible after reel 2 stops" — 10 cells:

```
P(≥2 scatters in reels 1–2)  =  1 − (1−p)¹⁰ − 10p(1−p)⁹  =  0.010417  =  1 in 96.0
P(converts | anticipation)   =  1 − (1−p)¹⁵              =  0.2134
```
`[DERIVED]`

So a 500-spin session contains **5.2 anticipations and 1.1 conversions**. One tease every
5.6 minutes is far below the modern band.

`[BENCHMARK]` `[ESTIMATE]` — shipping high-volatility titles run anticipation at roughly
1-in-20 to 1-in-40 spins with 10–25% conversion. Our conversion rate (21.3%) is already right;
our **frequency is 3–5x too low**.

**The fix, and it costs zero RTP:** front-load scatter weight onto reels 1–2 and cut it on 3–5
to hold the trigger rate constant. Required per-cell scatter probability on reels 1–2:

| Target anticipation rate | P(scatter\|cell) reels 1–2 | scatter weight (of 126) | vs current |
|---|---|---|---|
| 1 in 20 | 0.03677 | 4.73 | 2 |
| 1 in 25 | 0.03252 | 4.17 | 2 |
| **1 in 30** | **0.02944** | **3.76** | **2** |
| 1 in 40 | 0.02521 | 3.21 | 2 |

`[DERIVED]` Then solve reels 3–5 scatter weight downward so that total `P(≥3 scatters)` stays at
0.0070838. This is a pure redistribution — the trigger rate, the feature RTP and the game RTP
are all unchanged, and the player gets 3x more teases.

### 5.2 The sub-stake-to-real-win ratio (LDW) `[MEASURED]` / `[DERIVED]`

A "loss disguised as a win" is a spin that pays more than 0 and less than the stake but is
presented with win sound and animation. The 2023 replication work on LDWs found players
significantly overestimate their number of genuine wins when LDWs are present, and the effect
holds for experienced players. `[BENCHMARK]`

| | current | rebuild (§8) |
|---|---|---|
| dead spins | 19.97% | 76.00% |
| LDW (0 < win ≤ 1x) | **75.19%** | 9.24% |
| real wins (> 1x) | **4.84%** | **14.76%** |
| **LDW : real** | **15.54 : 1** | **0.63 : 1** |
| celebratory events per spin | 0.8003 | 0.2400 |
| honest share of celebrations | **6.05%** | **61.5%** |
| LDWs per 500-spin session | **376** | 46 |

**Our game plays a win sound 400 times per session and 376 of those are losses.** Six percent of
our celebrations are honest. That is the mechanism by which an 80% hit rate makes a game feel
*worse*, not better: the win presentation is trained to mean nothing, so when a real win lands
the player's response to the same sound is already extinguished.

The buildable target: `[ESTIMATE]`

```
LDW : real  ≤  2 : 1        (honest share of celebrations ≥ 33%)
```

and presentation must be tiered so that sub-stake outcomes get a *visibly different* treatment
(no coin sound, no count-up, no anticipation frame) — see the win-presentation reference.

### 5.3 Time between meaningful events `[DERIVED]`

Gaps are geometric: `P(gap > k) = (1−p)^k`, `median gap = ln(0.5)/ln(1−p)`.

| Event | p | mean gap | median | p90 | p99 | median min | p90 min | p99 min |
|---|---|---|---|---|---|---|---|---|
| **current: win ≥5x** | 0.00949 | 105.4 | **72.7** | **241.5** | 483.1 | **4.2** | **14.1** | 28.2 |
| current: bonus | 0.00709 | 141.0 | 97.4 | 323.5 | 647.0 | 5.7 | 18.9 | 37.7 |
| current: win ≥20x | 0.00445 | 224.7 | 155.4 | 516.3 | 1032.6 | 9.1 | 30.1 | 60.2 |
| **rebuild: win ≥5x** | 0.01784 | 56.1 | **38.5** | **127.9** | 255.8 | **2.2** | **7.5** | 14.9 |
| rebuild: bonus | 0.00709 | 141.0 | 97.4 | 323.5 | 647.0 | 5.7 | 18.9 | 37.7 |
| rebuild: win ≥20x | 0.00524 | 190.7 | 131.9 | 438.1 | 876.2 | 7.7 | 25.6 | 51.1 |

Minutes at 3.5 s/spin. `[DERIVED]` from `[MEASURED]` rates; `[ESTIMATE]` on the spin duration —
measure it from the build.

> **Design rule `[ESTIMATE]`: median time between meaningful events ≤ 3 minutes, p90 ≤ 8
> minutes. Our current build is 4.2 / 14.1 and fails both. The rebuild is 2.2 / 7.5 and passes
> both — without changing the bonus trigger rate at all.**

---

## 6. Bonus buys change the session shape entirely

### 6.1 A closed-form model of our bonus `[DERIVED]`

The measured bonus distribution is very well fitted by a lognormal. Solve from median and mean:

```
μ = ln(median) = ln(47.12) = 3.8528
σ = sqrt( 2·ln(mean/median) ) = sqrt(2·ln(99.55/47.12)) = 1.2231
```

| | fitted | measured |
|---|---|---|
| mean | 99.56 | 99.55 |
| median | 47.12 | 47.12 |
| p99 | 810.9 | 823 |
| p99.9 | 2 064 | 1 971 |
| p99.99 | 4 454 | 3 713 |
| P(≥1000x) | 1 in 160 | 1 in 157 |

`[DERIVED]` against `[MEASURED]`. The fit is good to p99.9 and slightly over-predicts beyond it
(the real distribution is capped and thins faster). **Use `LN(3.8528, 1.2231)` as the analytic
model of our feature anywhere you need speed instead of a full feature simulation.**

### 6.2 The single buy at 104x `[DERIVED]`

| Payout ≥ | P | 1 in |
|---|---|---|
| 1x | 0.999184 | 1.0 |
| 5x | 0.966685 | 1.0 |
| 10x | 0.897502 | 1.1 |
| 20x | 0.758266 | 1.3 |
| 50x | 0.480691 | 2.1 |
| **104x (break-even)** | **0.258751** | **3.9** |
| 200x | 0.118633 | 8.4 |
| 500x | 0.026741 | 37.4 |
| 1000x | 0.006250 | 160.0 |
| 2000x | 0.001091 | 917 |
| 5000x | 0.000069 | 14 597 |

**Three buys in four lose money. 31.3% of buys return less than a quarter of the cost.** Buy RTP
checks out at `99.56/104 = 95.73%` against the measured 95.72%.

### 6.3 Buy sessions `[SIMULATED]`

400 000 sessions per row. Bankroll in stake units; "n buys" is the intended plan.

| n buys | bankroll | P(bust) | P(up) | P(2x) | p05 | p25 | median | p75 | p90 | p99 | mean end | P(saw ≥500x) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 104 | 74.1% | 25.9% | 11.3% | 6.3 | 20.7 | 47.2 | 107.8 | 226.0 | 809 | 99.7 | 2.7% |
| 5 | 520 | 1.5% | 32.8% | 7.3% | 141.9 | 255.4 | 390.2 | 605.5 | 920.1 | 2 044 | 498.3 | 12.7% |
| 10 | 1040 | 0.0% | 34.7% | 4.5% | 405.2 | 627.6 | 859.4 | 1 196.5 | 1 642.3 | 3 082 | 994.0 | 23.7% |
| 10 | 520 | 31.1% | 33.3% | 11.5% | 40.6 | 92.7 | 312.8 | 659.2 | 1 109.5 | 2 552 | 479.1 | 22.0% |
| 20 | 2080 | 0.0% | 36.0% | 2.1% | 1 049.6 | 1 446.3 | 1 827.3 | 2 338.0 | 2 969.7 | 4 822 | 1 992.7 | 42.0% |
| 20 | 1040 | 10.7% | 35.7% | 8.0% | 69.5 | 392.8 | 780.6 | 1 293.7 | 1 923.9 | 3 789 | 951.6 | 41.1% |
| 50 | 5200 | 0.0% | 36.0% | 0.4% | 3 302 | 4 087 | 4 774 | 5 625 | 6 603 | 9 129 | 4 977 | 74.2% |
| 50 | 2080 | 5.4% | 36.0% | 5.2% | 99.3 | 957.8 | 1 650 | 2 505 | 3 480 | 5 983 | 1 857 | 73.4% |

### 6.4 What actually changes — equal-turnover comparison `[SIMULATED]`

2 080 stakes of handle, spent two ways. Same RTP within 0.2pp, same money through the machine.

| | 2 080 base spins @1x | 20 buys @104x |
|---|---|---|
| P(up) | 37.1% | 36.0% |
| P(double) | 2.0% | 2.1% |
| median end | 1 831 | 1 827 |
| p05 | 1 014 | 1 050 |
| p25 | 1 425 | 1 446 |
| p75 | 2 378 | 2 338 |
| p90 | 3 028 | 2 970 |
| p99 | 4 764 | 4 822 |
| **bonuses seen** | **14.8** | **20** |
| **wall-clock** | **121 min** @3.5 s | **10.7 min** @32 s |
| **bonuses per hour** | **7.3** | **112** |
| **turnover per hour** | **1 029x** | **11 700x** |

`[ESTIMATE]` on 32 s per buy round and 3.5 s per base spin — measure both from the build.

**The outcome distribution is nearly identical. The experience is not.** Buys compress the same
statistical session into **1/11th the wall-clock time**, raise bonus frequency **15x**, and
raise turnover per hour **11.4x**. Every session-shape number in this document changes by an
order of magnitude, and none of the long-run numbers change at all.

Consequences to build for: `[DERIVED]`

1. **Droughts stop existing.** In a buy session `p_event = 1` per round. Every §4 number goes to
   zero. This is why buys feel good and why they are the only place our tail is reachable —
   `P(≥1000x)` per bonus is 1 in 160, so a 20-buy session has `1 − (1−0.00625)²⁰ = 11.8%`
   chance of a 1000x, versus **2.5%** for a 500-spin base session. `[DERIVED]`
2. **Bust becomes a cliff, not a slope.** With bankroll < ~10x the buy cost the session is one
   or two rounds long: P(bust) at 1 buy from 104 is 74.1%. A buy price of 104x means a
   200-stake bankroll is a **two-round session**. Price the buy against the bankroll you expect,
   not only against the feature RTP.
3. **The 74% loss rate per buy is the retention risk.** Three consecutive losing buys has
   probability `0.741³ = 40.7%` `[DERIVED]` — it happens in two sessions out of five. If the
   buy UI does not give the player something on those rounds (a visible multiplier meter, a
   collected-symbol tracker), the buy loop is 41% likely to feel broken on first contact.
4. **Volatility of the buy is lower than the base game's per-unit-wagered.** Buy SD per 104x
   round is `104·sqrt(...)` — in stake units the round SD is about **175x** on a 104x wager
   (CV 1.76 versus the base game's 18.5 per 1x wager). Per unit of money risked, buying is
   *less* volatile. That is the honest reason buys are popular: they trade tail-chasing for
   throughput.

---

## 7. Worked example: our current build, one 500-spin session

Bankroll 200 stakes, bet 1, 3.5 s/spin. Everything below is computed, not asserted.

**Composition of the 500 spins** `[DERIVED]` from the measured histogram:

| Outcome | Expected count in 500 spins |
|---|---|
| dead (0x) | 99.9 |
| sub-stake win (0–1x), median 0.04x | **375.9** |
| 1–5x | 19.5 |
| 5–20x | 1.80 |
| 20–50x | 1.20 |
| 50–100x | 0.80 |
| 100–500x | 0.85 |
| 500–1000x | 0.075 |
| 1000x+ | 0.025 |
| bonus triggers | 3.55 |
| 2-scatter near misses | 26.2 |
| reel-3 anticipations | 5.2 |

**What the session feels like** `[SIMULATED]` / `[DERIVED]`:

- The player wins on 400 of 500 spins and **loses money on 476 of them**.
- Win presentation fires 400 times; 376 of those are losses. Honest celebration rate 6.05%.
- Longest stretch with no profitable spin: **75 spins**, p95 **124 spins** (7.2 minutes).
- Longest stretch with no win ≥5x: **223 spins** — 13.0 minutes, 45% of the session. There is a
  **9.1% chance the whole session contains no 5x at all**.
- A tease (reel-3 anticipation) arrives once every 96 spins — **once per 5.6 minutes** — and
  converts 21% of the time.
- 2.85% of sessions contain zero bonuses. At 200 spins that rises to 24.1%.
- **Median end bankroll: 0.9 stakes.** P(bust before 500 spins) = **53.8%**. Median spins
  survived: **456**, so more than half of players never reach spin 500.
- P(leaving up) = 27.6%. P(doubling) = 16.1%.
- Felt house edge 44.1% against a nominal 4.05%.
- P(seeing a 1000x+) in the session = `1 − (1 − 0.000049)⁵⁰⁰ = 2.42%`. `[DERIVED]`
- P(doubling before busting, playing on) = 28.6%, resolved in a median 319 spins.

**The diagnosis in one line:** the player is shown 400 wins, 376 of which are losses, waits 13
minutes between anything worth watching, and busts with probability 54%.

---

## 8. Worked example: the 24% hit-rate rebuild

### 8.1 The budget constraint nobody states out loud `[IDENTITY]`

```
mean win per hit  =  base_RTP / base_hit_rate
```

This is not tunable. At the reference-01 split (base RTP 22.65%) and a 24% hit rate, the mean
base hit is `0.2265/0.2334 = 0.970x` — **still below stake**. Cutting the hit rate alone does
not fix the body; it just makes the same sub-stake dribble rarer.

More precisely, if a fraction `φ` of hits pay ≥1x with mean `μ⁺` and the rest pay mean `μ⁻`:

```
φ  =  (base_RTP/base_hit_rate  −  μ⁻) / (μ⁺ − μ⁻)
```
`[IDENTITY]`

At `base_RTP = 0.2265`, `h = 0.2334`, `μ⁻ = 0.5`, `μ⁺ = 1.8`: `φ = (0.970 − 0.5)/1.3 = 0.362`.
Only 36% of hits could pay above stake. **Reference 01 §5.4 ("keep the 22.65/73.30 split") is
wrong, and this identity is why.** The rebuild must move RTP from feature to base.

At `base_RTP = 0.30`: `φ = (1.286 − 0.5)/1.3 = 0.605`. That is a shippable body.

### 8.2 The rebuild specification `[DERIVED]`

Feature trigger **unchanged** at 1-in-141 (§4.4 shows lowering it is expensive), feature mean
trimmed from 99.55x to 93.06x to free 6.6 RTP points for the base game.

```
base RTP            0.2995      (was 0.2265)
feature RTP         0.6600      (was 0.7330)
feature trigger     1 in 141    (unchanged)
feature payout      LN(μ=3.78530, σ=1.2231)   mean 93.06x, median 44.06x
total hit rate      24.0%       (was 80.03%)
```

Resulting per-spin histogram, side by side `[SIMULATED]` (20M spins each):

| Bucket | current freq | rebuild freq | current RTP pts | rebuild RTP pts |
|---|---|---|---|---|
| 0x | 19.977% | **75.997%** | 0.00 | 0.00 |
| 0–1x | **75.183%** | **9.246%** | 13.39 | 4.62 |
| 1–5x | 3.892% | **12.973%** | 7.33 | 16.54 |
| 5–20x | 0.359% | **1.256%** | 3.48 | 10.74 |
| 20–50x | 0.240% | 0.201% | 7.81 | 6.68 |
| 50–100x | 0.160% | 0.147% | 11.29 | 10.51 |
| 100–500x | 0.171% | 0.163% | 34.89 | 32.41 |
| 500–1000x | 0.0148% | 0.0127% | 10.20 | 8.48 |
| 1000x+ | 0.0049% | 0.0037% | 7.41 | 5.86 |
| **profitable spins (>1x)** | **4.840%** | **14.757%** | | |
| **wins ≥5x** | **0.949%** | **1.784%** | | |
| total RTP | 0.9579 | 0.9584 | | |
| SD per spin | 18.46 | 16.35 | | |

`[SIMULATED]` 20M spins each, same RNG stream. The tail is essentially untouched — the ≥100x
buckets move by 5–7% in frequency. The body is rebuilt: the 0–1x band collapses 8-fold and its
RTP is moved into 1–5x and 5–20x.

### 8.3 The same 500-spin session, rebuilt `[SIMULATED]` / `[DERIVED]`

| | current | rebuild | change |
|---|---|---|---|
| RTP | 95.79% | 95.84% | — |
| hit rate | 80.03% | 24.01% | −56 pp |
| bonus trigger | 1 in 141 | 1 in 141 | **unchanged** |
| **profitable spins per session** | **24.2** | **73.8** | **×3.05** |
| LDWs per session | 375.9 | 46.2 | ÷8.1 |
| LDW : real | 15.54 : 1 | 0.63 : 1 | ÷24.7 |
| honest share of celebrations | 6.05% | 61.5% | ×10.2 |
| **longest no-profit run** | **75.4** | **30.1** | **÷2.5** |
| longest no-profit run, p95 | 124.1 | 45.5 | ÷2.7 |
| longest dead run | 3.6 | 19.0 | ×5.3 (the cost) |
| longest no-≥5x run (Schilling) | 223.3 | 153.1 | ÷1.46 |
| longest no-≥5x run (simulated) | 193.8 | 141.9 | ÷1.37 |
| median gap between ≥5x wins | 72.7 spins (4.2 min) | 38.5 spins (2.2 min) | ÷1.89 |
| p90 gap between ≥5x wins | 241.5 spins (14.1 min) | 127.9 spins (7.5 min) | ÷1.89 |
| wins ≥5x per session | 4.75 | 8.92 | ×1.88 |
| P(session contains no ≥5x) | 9.1% | 1.04% | ÷8.8 |
| **median end bankroll (B=200)** | **0.9** | **20.3** | ×22.6 |
| P(bust in 500 spins, B=200) | 53.8% | 47.6% | −6.2 pp |
| median spins survived | 456 | 500 | +10% |
| median spins to bust (B=200, uncapped) | 454 | 530 | +17% |
| felt house edge | 44.1% | 37.7% | −6.4 pp |
| P(up) | 27.6% | 29.0% | +1.4 pp |
| P(double) | 16.1% | 15.2% | −0.9 pp |
| P(double before bust, unlimited) | 28.6% | 29.7% | +1.1 pp |
| SD per spin | 18.46 | 16.35 | −11% |

### 8.4 Why the second is more fun despite 3.3x fewer wins

Four claims, each with the number that supports it. `[DERIVED]` from the tables above.

1. **The player wins money three times as often.** 24.2 → 73.8 profitable spins per session.
   The current game's 80% hit rate delivers *fewer* net-positive spins than a 24% hit rate does,
   because 75.19 of every 80.03 hits are losses.

2. **The worst stretch of the session is 2.5x shorter.** 75 spins without profit → 30. The dead
   run gets 5x longer (3.6 → 19) but a dead spin and a 0.04x spin are the same event to the
   player; only one of them wastes RTP and win presentation on it.

3. **Meaningful events arrive at nearly twice the rate — with the bonus trigger untouched.**
   4.75 → 8.92 wins of ≥5x, median gap 4.2 min → 2.2 min, p90 gap 14.1 min → 7.5 min, and the
   probability of a session containing nothing at all drops from 9.1% to 1.04%. Both time gates
   in §5.3 flip from fail to pass.

4. **The win sound starts meaning something again.** Honest celebration share 6.05% → 61.5%.
   This is the only change on the list that improves every *other* item on the list, because the
   presentation budget stops being spent on nothing.

**And it costs nothing where it matters:** RTP unchanged, P(up) unchanged within a point,
P(double) unchanged within a point, tail buckets within 5% of their current frequency. The
median session outcome improves by 11.6x and the felt house edge drops 6.4 points.

### 8.5 The one regression, stated honestly `[DERIVED]`

Trimming the feature mean from 99.55x to 93.06x lowers `P(bonus ≥1000x)` from 1-in-160 to
1-in-187 (σ held at 1.2231). Measured in the histogram, the 1000x+ bucket frequency drops from
0.0049% to 0.0037%, so `P(≥1000x in a 500-spin session)` goes **2.42% → 1.83%**. `[DERIVED]`

Three ways to buy that back, all costing something else: `[ESTIMATE]`

1. Take the 6.6 RTP points from the 20–100x band instead of the feature mean — costs mid-win
   frequency, which is what §8.4 claim 3 is buying.
2. Raise σ from 1.2231 to ≈1.29 while holding the mean at 93.06x — holds `P(≥1000x)` at
   1-in-160 and lowers the bonus median from 44.1x to ≈41.5x. **This is the cheapest option**:
   it pays for the tail out of the bonus *median*, which players do not measure.
3. Accept it. 2.42% → 1.83% per session is one 1000x per 41 sessions instead of one per 55 —
   against the owner's stated "one per 20 sessions" target, both fail on the base-game route and
   both succeed on the buy route (§6.4: 11.8% per 20-buy session).

---

## 9. The session-experience report every build must emit

Add this to the simulator alongside the bucket histogram. It is ~60 lines and it is the
difference between "the math is right" and "the game is good".

```js
// sessionReport(draw, rng, opts) -> the block below. Run 200k sessions.
{
  config:            { bankroll: 200, spins: 500, bet: 1, spinSeconds: 3.5 },

  longRun: {
    rtp, hitRate, sdPerSpin, cv, skewness, kurtosis,
    nForCLT: 25 * skewness ** 2,            // if < spins, you may use normal approx. You may not.
    avgWinPerHit: rtp / hitRate
  },

  outcome: {                                 // percentiles of end bankroll. NEVER report mean alone.
    p05, p25, median, p75, p90, p95, p99, p999, mean,
    pBust, pUp, pDouble, pTenX,
    medianSpinsSurvived, medianSpinsToBustUncapped,
    feltHouseEdge: bankroll / medianSpinsToBustUncapped,
    feltEdgeRatio: feltHouseEdge / (1 - rtp)          // flag if > 5
  },

  drought: {                                 // both simulated and Schilling-predicted
    longestDeadRun:      { mean, p50, p95 },
    longestNoProfitRun:  { mean, p50, p95 },   // payout <= 1x. The one that matters.
    longestNoEventRun:   { mean, p50, p95 },   // payout <  5x
    pSessionWithNoEvent,                       // flag if > 3%
    pSessionWithNoBonus                        // (1-pTrigger)^spins. flag if > 5%
  },

  psychology: {
    ldwRate,                                   // P(0 < win <= 1x)
    realWinRate,                               // P(win > 1x)
    ldwToRealRatio: ldwRate / realWinRate,     // flag if > 2
    honestCelebrationShare: realWinRate / (ldwRate + realWinRate),   // flag if < 0.33
    nearMissRate, anticipationRate, anticipationConversion,          // from symbol weights
    medianGapToEventSpins: Math.log(0.5) / Math.log(1 - pEvent),
    p90GapToEventSpins:    Math.log(0.1) / Math.log(1 - pEvent)      // flag if > 8 min
  },

  buy: { cost, buyRtp, pProfit, pSubQuarter, pGe500x, pGe1000x,
         sessionAt10Buys: { pBust, pUp, median } }
}
```

Acceptance gates `[ESTIMATE]` — fail the build if:

| Metric | Gate |
|---|---|
| `ldwToRealRatio` | ≤ 2.0 |
| `honestCelebrationShare` | ≥ 0.33 |
| `longestNoProfitRun.mean` | ≤ 45 spins |
| `longestNoEventRun.mean` | ≤ 160 spins |
| `pSessionWithNoEvent` (500 spins) | ≤ 3% |
| `pSessionWithNoBonus` (500 spins) | ≤ 5% |
| `medianGapToEventSpins` @3.5s | ≤ 3 min |
| `p90GapToEventSpins` @3.5s | ≤ 8 min |
| `anticipationRate` | 1-in-20 to 1-in-40 |
| `anticipationConversion` | 10–25% |
| `feltEdgeRatio` | ≤ 12 (report always; it will be high for any high-vol game) |
| `pUp` @ B=200/500 spins | ≥ 25% |

Scored against the two builds `[DERIVED]`:

| Gate | Current | Rebuild |
|---|---|---|
| `ldwToRealRatio` ≤ 2.0 | 15.54 **FAIL** | 0.63 pass |
| `honestCelebrationShare` ≥ 0.33 | 0.061 **FAIL** | 0.615 pass |
| `longestNoProfitRun.mean` ≤ 45 | 75.4 **FAIL** | 30.1 pass |
| `longestNoEventRun.mean` ≤ 160 | 223.3 **FAIL** | 153.1 pass |
| `pSessionWithNoEvent` ≤ 3% | 9.1% **FAIL** | 1.04% pass |
| `pSessionWithNoBonus` ≤ 5% | 2.85% pass | 2.85% pass |
| `medianGapToEvent` ≤ 3 min | 4.2 **FAIL** | 2.2 pass |
| `p90GapToEvent` ≤ 8 min | 14.1 **FAIL** | 7.5 pass |
| `anticipationRate` 1-in-20..40 | 1-in-96 **FAIL** | 1-in-96 **FAIL** |
| `anticipationConversion` 10–25% | 21.3% pass | 21.3% pass |
| `feltEdgeRatio` ≤ 12 | 10.9 pass | 9.3 pass |
| `pUp` ≥ 25% | 27.6% pass | 29.0% pass |

**Current: fails 8 of 12. Rebuild: fails 1 of 12**, and that one failure —
`anticipationRate` — is fixed by the zero-RTP scatter redistribution in §5.1, independently of
everything else in this document.

---

## 10. Reproducing every number here

The simulator is four files, no dependencies, Node 18+:

- `session.js` — RNG (xoshiro128\*\*), bucket-model compiler (power-law within closed buckets,
  truncated Pareto for the open top bucket, lognormal for feature payouts), `runSessions`,
  Schilling run-length analytics.
- `games.js` — the CURRENT model (measured 9-bucket histogram), the REBUILD model, and the
  parametric lognormal-per-hit volatility ladder.
- `s1..s5.js` — the analytics, session sweeps, buy sessions and run-length tables.

Model validation against the measured build `[SIMULATED]` (20M draws):

| | model (20M spins) | measured target | error |
|---|---|---|---|
| RTP | 0.95794 | 0.95950 | −0.16 pp |
| SD | 18.46 | 17.73 | +4.1% |
| hit rate | 0.80025 | 0.80030 | −0.005 pp |
| computed scatter trigger | 1 in 141.2 | 1 in 141 | exact |
| bonus lognormal fit p99 | 811 | 823 | −1.5% |
| max in 20M | 9 911 | 7 702 in 50M | tail slightly heavy |
| bucket frequencies | all within 0.02 pp | — | — |

The +4% SD comes from the within-bucket spread assumption in the 100–500x and 1000x+ buckets,
which the source histogram does not pin down. Every session statistic here is therefore a
**mild over-estimate of volatility** — bust probabilities are if anything 1–2 points high, and
the direction of every comparison is unaffected.

---

## BUILD PARAMETERS

```json
{
  "sessionDefinition": {
    "spins": 500,
    "bankrollStakes": 200,
    "betUnits": 1,
    "spinSeconds": 3.5,
    "buyRoundSeconds": 32,
    "sessionsPerReport": 200000,
    "sessionsForP999": 1000000
  },

  "formulas": {
    "sessionMean": "E[S_n] = n*(RTP-1)",
    "sessionSD": "SD[S_n] = sigma*sqrt(n)",
    "sessionSkew": "gamma_n = gamma_1/sqrt(n)",
    "cltThreshold": "n >= 25*gamma_1^2",
    "cornishFisherMedian": "median(S_n) ~= n*(RTP-1) - (gamma_n/6)*sigma*sqrt(n)",
    "cornishFisherQuantile": "z_cf = z + (gamma_n/6)*(z^2-1)",
    "lognormalHitModel_SD": "SD = RTP*sqrt(exp(sigma^2)/h - 1)",
    "lognormalHitModel_mu": "mu = ln(RTP/h) - sigma^2/2",
    "avgWinPerHit": "RTP_segment / hit_rate",
    "bodyBudgetPhi": "phi = (base_RTP/base_hit_rate - mu_minus)/(mu_plus - mu_minus)",
    "timeOnDevice_lowVolOnly": "E[spins] = B/(bet*(1-RTP))",
    "feltHouseEdge": "B / median_spins_to_bust",
    "longestRunMean": "E[L_n] = ln(n*p)/ln(1/q) + 0.5772156649/ln(1/q) - 0.5",
    "longestRunSD": "sqrt(pi^2/(6*ln(1/q)^2) + 1/12)",
    "longestRunTail": "P(L_n >= x) = 1 - exp(-n*p*q^x)",
    "longestRunQuantile": "L_alpha = ln(-ln(alpha)/(n*p))/ln(q)",
    "gapMedian": "ln(0.5)/ln(1-p)",
    "gapQuantile": "ln(1-alpha)/ln(1-p)",
    "pNoTrigger": "(1-p_trigger)^n",
    "brownianTargetHit": "P(hit +W before -B) = (1-exp(2*mu*B/s2))/(exp(-2*mu*W/s2)-exp(2*mu*B/s2))"
  },

  "currentBuild": {
    "rtp": 0.9595, "hitRate": 0.8003, "sdPerSpin": 17.73, "cv": 18.47,
    "skewness": 91.7, "excessKurtosis": 19011, "nForCLT": 210303,
    "featureTriggerOneIn": 141, "featureRtp": 0.7330, "baseRtp": 0.2265,
    "lognormalHitFit": { "h": 0.8003, "sigma": 2.369, "medianWinPerHit": 0.0725 },
    "bonusFit": { "dist": "lognormal", "mu": 3.8528, "sigma": 1.2231,
                  "mean": 99.55, "median": 47.12, "p99": 823, "p999": 1971, "p9999": 3713,
                  "pGe1000x": 0.00625, "oneIn": 160 },
    "unboundedPnL500": { "mean": -20.3, "sd": 409.5, "median": -143.7,
                         "pUpTrue": 0.3277, "pUpNormalApprox": 0.4802, "pUpCornishFisher": 0.2958,
                         "skewAtN500": 4.10 },
    "session500_B200": {
      "pBust": 0.5384, "pUp": 0.2758, "pDouble": 0.1608,
      "p05": 0.1, "p25": 0.5, "median": 0.9, "p75": 237.8, "p90": 571.5,
      "p95": 859.2, "p99": 1608.7, "p999": 3245, "meanEnd": 183.5,
      "medianSpinsSurvived": 456, "medianSpinsToBustUncapped": 454,
      "feltHouseEdge": 0.441, "feltEdgeRatio": 10.9,
      "pDoubleBeforeBustUnlimited": 0.286, "medianSpinsToResolveDoubleOrBust": 319,
      "pQuadrupleBeforeBustUnlimited": 0.125,
      "pSee1000xInSession": 0.0242
    },
    "eventCountsPer500Spins": {
      "dead": 99.9, "ldw": 375.9, "profitable": 24.2, "winGe5x": 4.75,
      "bonusTriggers": 3.55, "nearMiss2Scatter": 26.2, "reel3Anticipations": 5.21
    },
    "droughts500": {
      "longestDeadRun": 3.6,
      "longestNoProfitRun": 75.4, "longestNoProfitRunP95": 124.1,
      "longestNoEventRun5x": 223.3, "longestNoEventRun5xP95": 474.8,
      "longestNoEventRun5xSimulated": 193.8,
      "longestNoBonusRun": 258.4, "longestNoEventRun20x": 308.2,
      "pSessionNoEvent5xAnalytic": 0.0085, "pSessionNoEvent5xSimulated": 0.091,
      "pSessionNoBonus": 0.0285, "pNoBonusIn200": 0.2409, "pNoBonusIn100": 0.4908
    },
    "psychology": {
      "ldwRate": 0.7519, "realWinRate": 0.0484, "ldwToRealRatio": 15.54,
      "honestCelebrationShare": 0.0605, "ldwPerSession": 376,
      "scatterPerCell": 0.0158730, "totalSymbolWeight": 126,
      "nearMissRate": 0.0523138, "nearMissOneIn": 19.1, "nearMissToTriggerRatio": 7.38,
      "computedTriggerOneIn": 141.2,
      "anticipationRate": 0.010417, "anticipationOneIn": 96.0, "anticipationConversion": 0.2134,
      "anticipationsPerSession": 5.21,
      "winGe5xRate": 0.00949,
      "medianGapEvent5xSpins": 72.7, "p90GapEvent5xSpins": 241.5,
      "medianGapEvent5xMinutes": 4.2, "p90GapEvent5xMinutes": 14.1,
      "medianGapBonusSpins": 97.4, "p90GapBonusSpins": 323.5
    },
    "buy": {
      "cost": 104, "buyRtp": 0.9573, "pProfit": 0.2588, "pReturnUnderQuarterCost": 0.3134,
      "pGe200x": 0.118633, "pGe500x": 0.026741, "pGe1000x": 0.006250,
      "pThreeLosingBuysInARow": 0.407,
      "session1buy_B104":    { "pBust": 0.741, "pUp": 0.259, "median": 47.2 },
      "session10buys_B520":  { "pBust": 0.311, "pUp": 0.333, "median": 312.8, "pSaw500x": 0.220 },
      "session10buys_B1040": { "pBust": 0.000, "pUp": 0.347, "median": 859.4, "pSaw500x": 0.237 },
      "session20buys_B1040": { "pBust": 0.107, "pUp": 0.357, "median": 780.6, "pSaw500x": 0.411 },
      "session20buys_B2080": { "pBust": 0.000, "pUp": 0.360, "median": 1827.3, "pSaw500x": 0.420 },
      "session50buys_B2080": { "pBust": 0.054, "pUp": 0.360, "median": 1650.0, "pSaw500x": 0.734 },
      "session50buys_B5200": { "pBust": 0.000, "pUp": 0.360, "median": 4773.6, "pSaw500x": 0.742 },
      "pGe1000xIn20BuySession": 0.1178,
      "pGe1000xIn500BaseSpinSession": 0.0242,
      "bonusesPerHour": 112, "baseBonusesPerHour": 7.3, "turnoverRatioBuyVsBase": 11.4,
      "buyRoundSdStakes": 175, "buyRoundCv": 1.76
    }
  },

  "rebuildSpec": {
    "note": "generator input; the measured result of these inputs is in measuredResult below",
    "totalHitRate": 0.2400,
    "baseRtp": 0.2995, "featureRtp": 0.6600, "totalRtp": 0.9584,
    "featureTriggerOneIn": 141,
    "featurePayout": { "dist": "lognormal", "mu": 3.78530, "sigma": 1.2231,
                       "mean": 93.06, "median": 44.05, "pGe1000x": 0.005341, "oneIn": 187 },
    "generatorBuckets": [
      { "range": "0x",      "freq": 0.7600000, "mean": 0 },
      { "range": "0-1x",    "freq": 0.0925000, "mean": 0.500 },
      { "range": "1-5x",    "freq": 0.1294078, "mean": 1.270 },
      { "range": "5-20x",   "freq": 0.0110000, "mean": 8.000 },
      { "range": "feature", "freq": 0.0070922, "dist": "LN(3.78530,1.2231)", "cap": 10000 }
    ],
    "measuredResult": {
      "rtp": 0.95836, "sdPerSpin": 16.354, "hitRate": 0.24005,
      "histogram": {
        "0x": 0.759966, "0-1x": 0.092464, "1-5x": 0.129734, "5-20x": 0.012561,
        "20-50x": 0.002009, "50-100x": 0.001474, "100-500x": 0.001627,
        "500-1000x": 0.000127, "1000x+": 0.000037
      },
      "rtpPoints": { "0-1x": 4.62, "1-5x": 16.54, "5-20x": 10.74, "20-50x": 6.68,
                     "50-100x": 10.51, "100-500x": 32.41, "500-1000x": 8.48, "1000x+": 5.86 },
      "profitableSpinRate": 0.14757, "winGe5xRate": 0.01784
    },
    "session500_B200": { "pBust": 0.4763, "pUp": 0.2895, "pDouble": 0.1517, "median": 20.3,
                         "p05": 0.1, "p25": 0.5, "p75": 245.0, "p95": 777.6, "p99": 1495.1,
                         "medianSpinsSurvived": 500, "medianSpinsToBustUncapped": 530,
                         "feltHouseEdge": 0.377, "feltEdgeRatio": 9.3,
                         "pDoubleBeforeBustUnlimited": 0.297 },
    "session500_bankrollSweep": {
      "50":  { "pBust": 0.8950, "pUp": 0.0952, "median": 0.6,   "p95": 294.2 },
      "100": { "pBust": 0.7708, "pUp": 0.1804, "median": 0.7,   "p95": 549.3 },
      "200": { "pBust": 0.4763, "pUp": 0.2895, "median": 20.3,  "p95": 777.6 },
      "500": { "pBust": 0.0000, "pUp": 0.3287, "median": 377.2, "p95": 1119.8 }
    },
    "droughts500": { "longestDeadRun": 19.0, "longestNoProfitRun": 30.1,
                     "longestNoProfitRunP95": 45.5,
                     "longestNoEventRun5xSchilling": 153.1, "longestNoEventRun5xSimulated": 141.9,
                     "pSessionNoEvent5x": 0.0104,
                     "medianGapEvent5xSpins": 38.5, "p90GapEvent5xSpins": 127.9,
                     "medianGapEvent5xMinutes": 2.2, "p90GapEvent5xMinutes": 7.5 },
    "psychology": { "ldwRate": 0.092464, "realWinRate": 0.14757, "ldwToRealRatio": 0.63,
                    "honestCelebrationShare": 0.615, "ldwPerSession": 46.2 },
    "regression": { "pGe1000xPerSession": 0.0183, "wasBefore": 0.0242,
                    "fix": "raise feature sigma 1.2231 -> ~1.29 holding mean 93.06" }
  },

  "scatterRedistribution": {
    "rule": "raise scatter weight on reels 1-2, lower on reels 3-5, hold P(>=3 scatters)=0.0070838",
    "currentWeightAllReels": 2,
    "targets": [
      { "anticipationOneIn": 20, "pScatterPerCellReels12": 0.03677, "weightReels12": 4.73 },
      { "anticipationOneIn": 25, "pScatterPerCellReels12": 0.03252, "weightReels12": 4.17 },
      { "anticipationOneIn": 30, "pScatterPerCellReels12": 0.02944, "weightReels12": 3.76 },
      { "anticipationOneIn": 40, "pScatterPerCellReels12": 0.02521, "weightReels12": 3.21 }
    ],
    "rtpCost": 0
  },

  "volatilityLadderAtRtp0_9595": {
    "low":     { "h": 0.45,   "sigma": 1.0,   "sd": 2.15,  "cv": 2.25,  "medianWinPerHit": 1.2933,
                 "session500_B200": { "pBust": 0.0000, "pUp": 0.3207, "pDouble": 0.0001, "median": 177.4 } },
    "medium":  { "h": 0.30,   "sigma": 1.6,   "sd": 6.23,  "cv": 6.49,  "medianWinPerHit": 0.8893,
                 "session500_B200": { "pBust": 0.0449, "pUp": 0.3566, "pDouble": 0.0563, "median": 156.8 } },
    "high":    { "h": 0.24,   "sigma": 2.0,   "sd": 14.44, "cv": 15.05, "medianWinPerHit": 0.5411,
                 "session500_B200": { "pBust": 0.2585, "pUp": 0.3119, "pDouble": 0.1141, "median": 106.9 } },
    "extreme": { "h": 0.18,   "sigma": 2.3,   "sd": 31.84, "cv": 33.18, "medianWinPerHit": 0.3785,
                 "session500_B200": { "pBust": 0.4896, "pUp": 0.2486, "pDouble": 0.1252, "median": 9.0 } },
    "ours":    { "h": 0.8003, "sigma": 2.369, "sd": 17.72, "cv": 18.47, "medianWinPerHit": 0.0725,
                 "session500_B200": { "pBust": 0.5384, "pUp": 0.2758, "pDouble": 0.1608, "median": 0.9 } }
  },

  "targetBeforeBust_unlimitedSpins": {
    "note": "simulated vs Brownian formula; Brownian overstates ~2x at high volatility",
    "current_B200_W200":   { "simulated": 0.2864, "brownian": 0.4881, "medianSpinsToResolve": 319 },
    "current_B200_W800":   { "simulated": 0.1248, "brownian": 0.1815, "medianSpinsToResolve": 420 },
    "current_B500_W500":   { "simulated": 0.3329, "brownian": 0.4703, "medianSpinsToResolve": 1136 },
    "rebuild_B200_W200":   { "simulated": 0.2972, "brownian": 0.4866, "medianSpinsToResolve": 357 },
    "lowVol_B200_W200":    { "simulated": 0.0355, "brownian": 0.0292, "medianSpinsToResolve": 3677 },
    "extreme_B200_W200":   { "simulated": 0.2414, "brownian": 0.4960, "medianSpinsToResolve": 379 }
  },

  "pZeroBonusesBySessionLength": {
    "trigger1in141": { "100": 0.4908, "200": 0.2409, "300": 0.1182, "500": 0.0285, "1000": 0.0008 },
    "trigger1in80":  { "100": 0.2843, "200": 0.0808, "300": 0.0230, "500": 0.0019, "1000": 0.0000 },
    "trigger1in200": { "100": 0.6058, "200": 0.3670, "300": 0.2223, "500": 0.0816, "1000": 0.0067 },
    "trigger1in250": { "100": 0.6698, "200": 0.4486, "300": 0.3005, "500": 0.1348, "1000": 0.0182 }
  },

  "timeOnDeviceMeasured": {
    "note": "median spins to bust, uncapped; compare to B/(1-RTP)",
    "B100": { "current": 166, "rebuild": 185, "lowVol": 1610, "extreme": 198, "formula": 2469 },
    "B200": { "current": 454, "rebuild": 530, "lowVol": 3825, "extreme": 523, "formula": 4938 },
    "B500": { "current": 1910, "rebuild": 2153, "lowVol": 11054, "extreme": 1879, "formula": 12346 }
  },

  "droughtDesignTable_n500": {
    "note": "E[longest run with no event] and p95, by event rate",
    "1in5":   { "E": 22.7,  "p95": 33.9 },
    "1in10":  { "E": 42.1,  "p95": 65.3 },
    "1in20":  { "E": 73.5,  "p95": 120.7 },
    "1in25":  { "E": 87.0,  "p95": 146.1 },
    "1in30":  { "E": 99.5,  "p95": 170.6 },
    "1in50":  { "E": 142.0, "p95": 261.0 },
    "1in100": { "E": 217.1, "p95": 455.7 },
    "1in141": { "E": 258.4, "p95": 595.2 },
    "1in200": { "E": 297.5, "p95": 775.4 }
  },

  "acceptanceGates": {
    "ldwToRealRatioMax": 2.0,
    "honestCelebrationShareMin": 0.33,
    "longestNoProfitRunMaxSpins": 45,
    "longestNoEventRunMaxSpins": 160,
    "pSessionWithNoEventMax": 0.03,
    "pSessionWithNoBonusMax": 0.05,
    "medianGapToEventMaxMinutes": 3,
    "p90GapToEventMaxMinutes": 8,
    "anticipationRateBand": [0.025, 0.05],
    "anticipationConversionBand": [0.10, 0.25],
    "feltEdgeRatioMax": 12,
    "pUpMin_B200_500spins": 0.25
  },

  "structuralConstants": {
    "pUpForHighVol96pctGame": 0.33,
    "note": "P(leaving up) sits near 1/3 for every high-vol ~96% configuration at every bankroll tested; it is not tunable without moving RTP out of the tail",
    "bankrollForBustFreeSession": "bankroll >= 2.5x total session wager (500 stakes for 500 spins @1x)"
  }
}
```

---

## GAPS

- **Spin duration is an estimate.** Every minutes figure in §4, §5.3 and §6.4 rests on 3.5 s per
  base spin and 32 s per buy round. Both must be measured from the actual build (PTS-based, per
  the VFR note on the reference corpus) before any of the time-based gates are enforced.
- **The within-bucket shape of the 100–500x and 1000x+ buckets is assumed**, not measured. It is
  the source of the +4% SD error in §10. The simulator should emit finer buckets (deciles inside
  each band) so this can be replaced with measurement.
- **The rebuild is a specification, not a measurement.** No reel configuration has been built
  that produces the §8.2 histogram. The base-game structural work — which symbol combinations to
  kill, how to get from 3125 ways to a 24% hit rate without collapsing the 1–5x band — is
  unspecified here and is the actual engineering task.
- **The lognormal-per-hit ladder in §3 is a modelling device.** Real games are mixtures (base +
  feature) and their per-hit distribution is bimodal, not lognormal. The ladder is correct for
  reasoning about SD-at-constant-RTP and wrong in the fine structure. Replace the four reference
  rows with measured histograms from real titles as `02-benchmark-table-modern-slots.md` fills.
- **Anticipation benchmark band (1-in-20 to 1-in-40, 10–25% conversion) is `[ESTIMATE]`.** It
  should be replaced with frame-accurate measurements from the video corpus — anticipation
  frequency and conversion rate are directly observable from recordings and nobody has counted
  them yet. This is the cheapest high-value measurement left on the list.
- **P(up) ≈ 1/3 is an empirical constant across everything tested here**, not a proven result.
  It should be checked against a low-RTP (94%) and a high-RTP (97%) configuration before being
  treated as structural.
- **No player data.** Every "what a session looks like" number assumes a fixed 500-spin budget
  and no stop-loss, stop-win, or bet-size change. Real players quit on tilt and chase after
  wins. Session-length distributions from live telemetry would replace the fixed-N assumption
  and change §2.5 materially.
- **The buy-round SD (≈175x on a 104x wager, CV 1.76) is derived from the lognormal fit**, not
  measured directly from bought features. Confirm against the 500 000-bought-feature run.
- **The felt-house-edge ratio has no published benchmark.** It is defined here (§2.6) and is
  useful, but there is no external number to calibrate the gate of 12 against. Compute it for
  three shipping competitor titles before trusting the threshold.
