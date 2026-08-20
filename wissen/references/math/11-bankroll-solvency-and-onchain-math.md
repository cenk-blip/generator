# Bankroll, solvency and risk for an on-chain slot

A casino absorbs a max win out of a balance sheet. A vault cannot — it either has the money in
the contract at the instant `settle()` executes or the round bricks. This document derives the
controls that make that impossible, in the order an engineer needs them.

Confidence tags: `[IDENTITY]` mathematically necessary · `[DERIVED]` computed here from stated
inputs · `[MEASURED]` from our own simulator against `SLOT 1/src/math.js` · `[OFFICIAL]` from a
regulator, test lab or protocol documentation · `[ESTIMATE]` informed judgement.

Notation used throughout. All money is expressed in **base-stake units** `x`.

| Symbol | Meaning | Our value |
|---|---|---|
| `X` | player return per spin, in units of base stake | random |
| `R` | RTP = `E[X]` | 0.9595 `[MEASURED]` |
| `e` | house edge per unit staked = `1 − R` | 0.0405 `[MEASURED]` |
| `σ` | SD of `X` | 17.73 `[MEASURED]` |
| `σ²` | variance of `X` | 314.353 `[DERIVED]` |
| `W` | contractual max-win multiplier | 10 000 `[MEASURED]` |
| `V` | vault balance | design variable |
| `b` | bet size (base stake) | design variable |
| `φ` | max fraction of `V` a single max win may consume | design variable |
| `κ` | Kelly fraction (1.0 = full Kelly) | design variable |
| `ε` | target probability of ruin / target drawdown exceedance | design variable |

---

## 1. The answer first: three constraints, take the minimum

The max bet an on-chain slot may accept is the **smallest** of three independent bounds. Every
other section of this document exists to derive one of them.

```
b_max  =  min(  φ·V / W                       … 1. no-brick   (jump risk)
              , κ·e·V / σ²                    … 2. Kelly      (growth rate)
              , 2·e·V / (σ²·ln(1/ε))  )       … 3. drawdown   (diffusion risk)
```
`[DERIVED]` — derivations in §5, §7, §4 respectively.

Inverted, for sizing a vault against a stated max bet:

```
V_min  =  b_max · max(  W/φ ,  σ²/(κ·e) ,  σ²·ln(1/ε)/(2·e)  )
```
`[IDENTITY]`

### Our game, the three multipliers evaluated `[DERIVED]`

With `e = 0.0405`, `σ² = 314.353`, `W = 10 000`:

| Constraint | Formula | φ / κ / ε | Vault multiple `V/b` |
|---|---|---|---|
| No-brick, vault survives one max win with 90% left | `W/φ` | φ = 0.10 | **100 000** |
| No-brick, vault survives with 75% left | `W/φ` | φ = 0.25 | **40 000** |
| No-brick, one max win exactly empties vault | `W/φ` | φ = 1.00 | 10 000 |
| Full Kelly | `σ²/(κe)` | κ = 1.00 | 7 762 |
| Quarter Kelly | `σ²/(κe)` | κ = 0.25 | 31 050 |
| Drawdown, 1% ruin | `σ²ln(1/ε)/(2e)` | ε = 10⁻² | 17 871 |
| Drawdown, 0.1% ruin | `σ²ln(1/ε)/(2e)` | ε = 10⁻³ | 26 806 |
| Drawdown, 0.01% ruin | `σ²ln(1/ε)/(2e)` | ε = 10⁻⁴ | 35 741 |

**The no-brick constraint dominates.** At any φ ≤ 0.25 it is the binding bound, and it is not
close: 40 000 vs 31 050 for the next tightest. For a 10 000× game, *jump risk sets the bet cap,
not variance.* Every intuition imported from a low-multiplier game (dice, crash, roulette) is
wrong here, because those games have `W ≤ 100` and their Kelly bound binds instead.

### This is what the shipping protocols do, and they call `φ` something else

**BetSwirl** (`Bank.sol`, multi-chain, live since 2022): `getMaxBetAmount(token, multiplier)`
returns bet size from "the token balance, the balance risk, and the game multiplier", where
`balanceRisk` "defines the maximum bank payout" and `multiplier` is in basis points with
`10000 = no profit`. `[OFFICIAL]` That is algebraically

```
maxBet = balance × balanceRisk / multiplier        ⇒  maxPayout = balance × balanceRisk
```

— identical to constraint 1, with `balanceRisk ≡ φ`.

**WINR Protocol** bankroll: "2% maximum payout per bet, relative to bankroll size"; when daily
losses exceed 3% "max payouts drop to 1%"; a 10% drawdown triggers "withdrawal-only mode".
`[OFFICIAL]` So WINR runs **φ = 0.02**, halving to 0.01 under stress, with a hard stop at 0.10
drawdown.

### The recommended operating point `[ESTIMATE]`

| φ | `V/b` at W=10 000 | Character | Source |
|---|---|---|---|
| 0.02 | 500 000 | WINR-equivalent, very conservative | `[OFFICIAL]` WINR |
| **0.05** | **200 000** | **recommended at launch** | `[ESTIMATE]` |
| 0.10 | 100 000 | mature vault with a track record | `[ESTIMATE]` |
| 0.25 | 40 000 | aggressive ceiling; quarter-Kelly (§7.2) | `[ESTIMATE]` |
| 1.00 | 10 000 | **unsafe** — 24% chance of emptying within a year (§3.3) | `[DERIVED]` |

Launch rule: **max base stake = vault / 200 000.**

| Vault | Max base stake @ W=10 000 | Max base stake @ W=5 000 | Max single payout |
|---|---|---|---|
| $250 000 | $1.25 | $2.50 | $12 500 (5% of vault) |
| $1 000 000 | $5.00 | $10.00 | $50 000 |
| $4 000 000 | $20.00 | $40.00 | $200 000 |
| $10 000 000 | $50.00 | $100.00 | $500 000 |
| $20 000 000 | $100.00 | $200.00 | $1 000 000 |

`[DERIVED]`

**A $100 max bet on a 10 000× slot needs a $20 M vault. On a 5 000× slot it needs $10 M.** The
max-win cap is the primary determinant of the money that has to be raised before the game can
open — see §5.3, where halving it costs 0.018 pp of RTP.

---

## 2. The loss distribution, written down explicitly

Every formula below consumes a distribution, so pin it first. Our 9-bucket base-game histogram
`[MEASURED]` (5 M spins) converted into a discrete model.

`m_i = s_i · R / f_i` where `f_i` is bucket frequency and `s_i` is the bucket's share of RTP.
`[IDENTITY]`

| Bucket | `f_i` (freq) | `s_i` (RTP share) | `m_i` = E[X \| bucket] | `f_i·m_i²` | share of E[X²] |
|---|---|---|---|---|---|
| 0× dead | 0.199 70 | 0 | 0 | 0 | 0% |
| 0–1× | 0.751 90 | 0.1395 | 0.1780 | 0.0238 | 0.01% |
| 1–5× | 0.038 90 | 0.0764 | 1.8845 | 0.1381 | 0.05% |
| 5–20× | 0.003 60 | 0.0364 | 9.7017 | 0.3388 | 0.12% |
| 20–50× | 0.002 40 | 0.0815 | 32.583 | 2.5480 | 0.93% |
| 50–100× | 0.001 60 | 0.1182 | 70.883 | 8.0390 | 2.94% |
| 100–500× | 0.001 70 | 0.3597 | 203.02 | 70.069 | 25.67% |
| 500–1000× | 0.000 15 | 0.1071 | 685.09 | 70.402 | 25.79% |
| 1000×+ | 0.000 05 | 0.0812 | 1558.2 | 121.40 | 44.48% |
| **Σ** | 0.999 90 | 1.0000 | E[X]=0.9595 ✓ | **272.96** | 100% |

`[DERIVED]` from `[MEASURED]` inputs.

```
Var_model  =  272.96 − 0.9595²  =  272.04     →  σ_model = 16.49
Var_measured                     =  314.35     →  σ       = 17.73
```

The 9-point model recovers **86.5%** of the measured variance. The missing 42.3 is
within-bucket spread, essentially all of it inside the 1000×+ bucket (a bucket spanning
1000–7702× modelled as a point mass at 1558× is obviously too tight). `[DERIVED]`

> **Build rule.** Never build a bucket model for risk work with an open-ended top bucket. Split
> the top decade into at least three bins, or fit a parametric tail (§2.2) and use that.

### 2.1 The exceedance curve — the input every risk formula actually wants

| `x` | `P(X ≥ x)` | 1 in N spins |
|---|---|---|
| 1× | 0.048 40 | 21 |
| 5× | 0.009 50 | 105 |
| 20× | 0.005 90 | 169 |
| 50× | 0.003 50 | 286 |
| 100× | 0.001 90 | 526 |
| 500× | 0.000 200 | 5 000 |
| 1000× | 0.000 049 8 | 20 080 |
| 5000× | 1.05 × 10⁻⁷ | 9 560 000 |
| 10 000× (cap) | 7.4 × 10⁻⁹ | 136 000 000 |

`[MEASURED]` down to 1000×; `[DERIVED]` above it from the tail fit in §2.2.

**The contractual cap is hit roughly once per 136 million spins.** At 100 000 spins/day that is
once every 3.7 years — and yet the entire vault-sizing exercise is dominated by it, because the
contract must be able to honour it on the very first spin.

### 2.2 The tail is *steepening*, not power-law — and that is the whole reason this is fundable

Local Hill-style tail index between consecutive exceedance points, `α = ln(P₁/P₂)/ln(x₂/x₁)`:
`[DERIVED]`

| Range | α |
|---|---|
| 20 → 50× | 0.57 |
| 50 → 100× | 0.88 |
| 100 → 500× | 1.40 |
| 500 → 1000× | 2.01 |
| 1000 → 7702× (max observed) | **3.83** |

Fitting the top segment: with 2 490 spins ≥ 1000× in 50 M `[MEASURED]` and an observed maximum
of 7702×, `1000 · 2490^(1/α) = 7702` gives `α = 3.83`. `[DERIVED]` Check: expected count above
10 000× = `2490 × 10^−3.83 = 0.37`, consistent with the **zero** cap hits observed in 50 M
spins. Expected count above 5000× = 5.2, consistent with a maximum of 7702×. The fit is
self-consistent on two independent statistics.

Three consequences an engineer must act on:

1. **α > 2 above 1000× ⇒ finite variance.** The measured `σ = 17.73` is a real, stable number,
   not an artefact of truncation. Diffusion approximations are legitimate here (§3).
2. **α ≈ 1.4 in the 100–500× region ⇒ that region, not the cap, carries the variance.** 51.5% of
   `E[X²]` sits in 100–1000×, which occurs 1-in-540 spins. This is where the vault's day-to-day
   pain comes from.
3. **The cap is out of reach by a wide margin**, which makes it *cheap to lower* — see §5.3,
   where lowering it from 10 000× to 5000× costs 0.018 pp of RTP and halves the vault
   requirement.

### 2.3 The bonus distribution is lognormal, and this fit is worth having

Measured bonus payouts: mean 99.55×, median 47.12×, p99 823×, p99.9 1971×, p99.99 3713×.
`[MEASURED]`

Fit `Bonus ~ LogNormal(μ, s)`:
```
μ = ln(median) = ln(47.12) = 3.8528
s² / 2 = ln(mean/median) = ln(99.55/47.12) = 0.7481  →  s² = 1.4962,  s = 1.2232
```
`[DERIVED]`

| Quantile | Lognormal fit | Measured | Error |
|---|---|---|---|
| p99 | 811.7× | 823× | −1.4% |
| p99.9 | 2064× | 1971× | +4.7% |
| p99.99 | 4456× | 3713× | +20% (truncation bites) |

Two-parameter fit, three-decade agreement. Use it. Variance:
```
Var[Bonus] = (e^{s²} − 1)·mean²  =  (4.4646 − 1) × 99.55²  =  34 335
SD[Bonus]  =  185.3×      (in base-stake units)
```
`[DERIVED]`

**Per dollar wagered, a bonus buy is ten times less volatile than a base spin.** Buy cost 104×,
SD 185.3× → SD per unit staked = 1.78, CV = 1.86. A base spin has CV 18.5. This inverts the
usual intuition and it matters for the vault (§5.4).

---

## 3. Risk of ruin

### 3.1 The diffusion (Lundberg / Brownian) result

Model house profit as a random walk: per round, mean `+e·b`, variance `σ²b²`. Starting bankroll
`V`, absorbing barrier at 0. For a Brownian motion with drift the classical ruin probability is

```
ψ(V)  =  exp( − 2·e·V / (σ²·b) )
```
`[IDENTITY]` (Cramér–Lundberg diffusion limit / Wald)

In bet units `n = V/b`:

```
ψ(n)  =  exp( − 2·e·n / σ² )   =   exp( − n / 3880.9 )
```
`[DERIVED]` for our game.

Inverting: `n = ln(1/ε) · σ²/(2e) = 3880.9 · ln(1/ε)`.

| Target ruin ε | Bankroll in max bets |
|---|---|
| 5% | 11 625 |
| 1% | 17 871 |
| 0.1% | 26 806 |
| 0.01% | 35 741 |
| 0.001% | 44 677 |

`[DERIVED]`

### 3.2 Is the diffusion approximation valid for a 10 000× game? — check it, do not assume

The exact criterion is the **Lundberg adjustment coefficient** `R`, the positive root of

```
E[ e^{R·(X − 1)} ]  =  1          ⇒     ψ(n) ≤ e^{−R·n}
```
`[IDENTITY]` (Cramér–Lundberg)

Solved numerically against the 9-point model of §2:

```
R_Lundberg  =  2.9 × 10⁻⁴
2e/σ²_model =  2×0.0405/272.04  =  2.98 × 10⁻⁴      (0.4% apart)
2e/σ²_meas  =  2×0.0405/314.35  =  2.58 × 10⁻⁴
```
`[DERIVED]`

**The exponential (jump) correction is negligible for our distribution.** The Lundberg
coefficient matches the diffusion value to within the modelling error of the histogram itself.
That is a direct consequence of §2.2: because the tail steepens to α ≈ 3.8, the moment
generating function exists comfortably and the heavy-tail penalty never materialises.

Solver — 12 lines, run it on every rebuild:

```js
// Lundberg adjustment coefficient for a discrete payout model.
// dist: [{p, x}] with Σp = 1, x = payout in units of bet. Returns R > 0.
function lundbergR(dist) {
  const mgf = R => dist.reduce((s, d) => s + d.p * Math.exp(R * (d.x - 1)), 0);
  let lo = 1e-12, hi = 1e-2;
  while (mgf(hi) < 1) hi *= 2;              // bracket the upper root
  for (let i = 0; i < 200; i++) {           // bisection on mgf(R) - 1
    const mid = (lo + hi) / 2;
    if (mgf(mid) < 1) lo = mid; else hi = mid;
  }
  return (lo + hi) / 2;
}
const ruinProb = (R, bankrollInBets) => Math.exp(-R * bankrollInBets);
```

### 3.3 Where the diffusion formula *does* break: `V/b` below the max win

`ψ(n) = e^{−n/3881}` is a statement about many small increments. It is meaningless when a single
round can end the game. The regimes:

| Regime | Condition | What governs ruin |
|---|---|---|
| **Single-jump** | `n < W` (i.e. `n < 10 000`) | `P(X ≥ n)` per spin. One win ends it. |
| **Few-jump** | `W ≤ n ≲ 3W` | 1–3 large wins clustered. Monte Carlo only. |
| **Diffusion** | `n ≫ 3W` (`n ≳ 30 000`) | §3.1 formula is accurate. |

`[DERIVED]`

Our recommended `n = 200 000` (φ = 0.05) sits deep in the diffusion regime — by design.
`n = 17 871` (the "1% ruin" figure) sits in the few-jump regime at 1.8× the max win, where the
formula is *optimistic* and must not be used as a design point. **This is why §1 recommends a
vault multiple of 200 000 and not 17 871: the two numbers come from different physics, and only
the larger one is computed with a model that is valid at its own answer.**

Single-jump ruin probability over `N` spins, for the record:
```
ψ_jump(N)  =  1 − (1 − P(X ≥ n))^N
```
At `n = 10 000` (φ = 1.0, one max win exactly empties the vault), `P = 7.4×10⁻⁹`, so over
100 M spins `ψ_jump = 52%`. Over one year at 100 000 spins/day (36.5 M spins), `ψ_jump = 24%`.
`[DERIVED]` **A vault sized at exactly `W·b` has a one-in-four chance of being emptied within a
year.** φ = 1.0 is not a safety margin, it is a coin flip on a slow timer.

### 3.4 Monte Carlo ruin — the ground truth

```js
// Empirical ruin probability. Feed it the real sim's payout stream, not a fitted model.
// payoutSample(): returns one X drawn from the game (use the actual math.js path).
function ruinMC(payoutSample, { vaultInBets, spins, trials }) {
  let ruined = 0;
  for (let t = 0; t < trials; t++) {
    let v = vaultInBets;
    for (let i = 0; i < spins; i++) {
      v += 1 - payoutSample();            // house profit in bet units
      if (v <= 0) { ruined++; break; }
    }
  }
  return ruined / trials;
}
```

Run it with `spins` = the number the vault must survive **without top-up**, not "infinity". A
vault that is refilled from GGR weekly faces a one-week horizon, and the answer is very
different. See §5.5.

---

## 4. Drawdown distribution — the number LPs actually feel

Ruin is the wrong metric for an LP vault, because LPs redeem at NAV; they experience drawdown,
not absorption. For a drifting random walk the all-time maximum drawdown from the running peak
is **exponentially distributed**:

```
P( maxDrawdown ≥ D )  =  exp( − 2·e·D / (σ²·b) )
E[ maxDrawdown ]      =  σ²·b / (2·e)
```
`[IDENTITY]` (Brownian drawdown, Taylor 1975 / Magdon-Ismail et al.)

Same exponent as ruin, which is the point: **ruin is just the drawdown distribution evaluated at
`D = V`.**

For our game, in max-bet units: `E[maxDrawdown] = 314.353/(2×0.0405) = 3881 bets`. `[DERIVED]`

| Drawdown (in max bets) | P(ever exceeded) |
|---|---|
| 1 000 | 77.4% |
| 3 881 (the mean) | 36.8% |
| 10 000 | 7.6% |
| 17 871 | 1.0% |
| 26 806 | 0.1% |
| 40 000 | 0.0035% |

`[DERIVED]`

### 4.1 Fixed-fraction betting: the version that actually applies

The above assumes `b` stays constant while the vault shrinks. If — as §6 mandates — the contract
recomputes `b_max = φV/W` **at every `placeBet`**, the process becomes multiplicative and
strict ruin is impossible. Only relative drawdown remains. With `f = b/V`:

```
P( vault ever falls to fraction q of its peak )  =  q^( 2e/(f·σ²) − 1 )
```
`[IDENTITY]` (geometric Brownian first-passage)

| `f` = b/V | 1/f | φ at W=10⁴ | exponent `2e/(fσ²) − 1` | P(halve) | P(→10%) | P(→1%) |
|---|---|---|---|---|---|---|
| 1/10 000 | 10 000 | 1.00 | 1.577 | 33.5% | 2.65% | 7.0×10⁻⁴ |
| 1/17 871 | 17 871 | 0.56 | 3.605 | 8.2% | 2.5×10⁻⁴ | 6.2×10⁻⁸ |
| 1/40 000 | 40 000 | 0.25 | 9.30 | 0.16% | 5.0×10⁻¹⁰ | ~0 |
| 1/100 000 | 100 000 | 0.10 | 24.76 | 3.5×10⁻⁸ | ~0 | ~0 |
| **1/200 000** | **200 000** | **0.05** | **50.53** | **6.4×10⁻¹⁶** | ~0 | ~0 |
| 1/500 000 | 500 000 | 0.02 | 127.8 | ~0 | ~0 | ~0 |

`[DERIVED]`

At `f = 1/40 000` the vault has a 0.16% lifetime probability of ever halving; at the recommended
`f = 1/200 000` diffusion drawdown is not a risk at all and the entire risk budget is spent on
jump risk. **That is the correct allocation for a 10 000× game** — the diffusion term is a
rounding error against a single max win, so do not "save" vault by trading it away.

### 4.2 Daily value-at-risk

At `N` spins/day, house profit has mean `N·e·b̄`, SD `σ·√(N·E[b²])`, skewness `γ/√N` with
`γ ≈ −45` (§9.1). Cornish–Fisher quantile:

```
q_p  =  N·e·b̄  +  σ·√(N·E[b²])·[ z_p + (z_p² − 1)·γ_N/6 ]
```
`[IDENTITY]`

Note `E[b²]`, not `b̄²` — a bet mix with a few whales has a much larger VaR than its average bet
suggests. The worst case is all volume at max bet, tabulated here for `N` = 100 000,
`γ_N = −45.1/316.2 = −0.1426`: `[DERIVED]`

| | z | z_CF | profit (bet units) | % of vault @ φ=0.25 | % of vault @ φ=0.05 |
|---|---|---|---|---|---|
| mean | — | — | +4 050 | +10.1% | +2.03% |
| median | — | — | +4 183 | +10.5% | +2.09% |
| 5th pct | −1.645 | −1.685 | −5 400 | −13.5% | −2.70% |
| 1st pct | −2.326 | −2.431 | −9 580 | **−24.0%** | **−4.79%** |
| 0.1st pct | −3.090 | −3.181 | −13 785 | −34.5% | −6.89% |

At φ = 0.25 a one-in-a-hundred day removes a quarter of the vault. At φ = 0.05 it removes 4.8% —
inside WINR's 3%-daily-loss stress trigger about once a month, which is the right frequency for a
circuit breaker to fire (§13.5). Note the median house profit (+4 183) exceeds the mean (+4 050):
the house wins slightly more often than average and loses rarely and hugely. That asymmetry is
the entire risk profile in one line.

---

## 5. Sizing the vault for a 10 000× max win

### 5.1 The hard bound: the contract must be able to pay

```
V  ≥  b_max · W / φ                    φ ∈ (0,1] = fraction of vault a max win may consume
```
`[IDENTITY]`

The only value of `φ` that guarantees the contract never bricks is `φ ≤ 1`. The values above 0.25
are not safe in practice because the vault will not be at its peak when the max win lands — it
will be mid-drawdown. Compose the two:

```
V_effective_at_worst  =  V · (1 − expected drawdown fraction)
```

Using §4.1's exponent `λ = 2e/(fσ²) − 1`, the 1%-probability drawdown level is
`q₁% = 0.01^(1/λ)`, and the payout fraction *conditional on the max win landing there* is
`φ / q₁%`: `[DERIVED]`

| φ | λ | `q₁%` (1-in-100 vault level) | conditional payout fraction | solvent? |
|---|---|---|---|---|
| 1.00 | 1.577 | 5.3% of peak | 1900% | **no** |
| 0.25 | 9.30 | 61.4% | 40.8% | yes |
| 0.10 | 24.76 | 83.0% | 12.0% | yes |
| **0.05** | **50.53** | **91.3%** | **5.5%** | **yes, comfortably** |

At φ = 1.0 the vault is insolvent against a max win **at any realistic drawdown level** — the
naive "vault = max bet × max win" rule fails not by a little but by an order of magnitude, because
it implicitly assumes the max win arrives when the vault is at its peak. It will not.

### 5.2 Worked example — our measured distribution, target ruin, stated max bet

**Inputs.** `[MEASURED]` `R = 0.9595`, `e = 0.0405`, `σ = 17.73`, `σ² = 314.353`,
`W = 10 000`, max observed 7702×. Stated max base stake `b = $100`. Target: lifetime ruin
`ε = 10⁻³`, φ = 0.05, κ = 0.25.

```
1. No-brick     V ≥ 100 × 10 000 / 0.05              = $20 000 000
2. Kelly ¼      V ≥ 100 × 314.353 / (0.25×0.0405)    =  $3 104 967
3. Drawdown 1‰  V ≥ 100 × 314.353 × 6.9078/(2×0.0405)=  $2 680 600
```
`[DERIVED]`

```
V_min = $20 000 000       ← constraint 1 binds, by 6.4×
```

Verification at that vault:
- one max win = $1 000 000 = 5.0% of vault ✓
- `n = V/b = 200 000` bets → deep diffusion regime (`n = 20W`) ✓ §3.3
- `ψ_diffusion = exp(−200 000/3881) = 4×10⁻²³` ✓ far inside target
- lifetime P(vault halves) = 6.4×10⁻¹⁶ ✓ §4.1
- 1-in-100 day at 100 k spins all at max bet = −4.8% of vault ✓ §4.2
- expected daily GGR at 100 k spins, $10 average bet = `100 000 × 0.0405 × $10 = $40 500`
  = 0.20% of vault/day = **74% gross LP APR** ✓ §10.4

### 5.2b The same exercise run backwards — what a realistic raise buys

Most builds start from "we can raise `V`", not from "the max bet must be $100". Inverted, at
φ = 0.05:

| Vault raised | Max base stake, W=10 000 | Max base stake, W=5 000 | Max base stake, W=2 000 |
|---|---|---|---|
| $100 000 | $0.50 | $1.00 | $2.50 |
| $250 000 | $1.25 | $2.50 | $6.25 |
| $1 000 000 | $5.00 | $10.00 | $25.00 |
| $4 000 000 | $20.00 | $40.00 | $100.00 |
| $20 000 000 | $100.00 | $200.00 | $500.00 |

`[DERIVED]`

Read the row for the money that actually exists. A $250 k launch vault on the current 10 000×
build supports a **$1.25 max bet** — which, against the gas floor of §11.2, leaves a bet ladder
of roughly 3:1. That combination is not a product. Either the vault goes up, the cap comes down,
or settlement gets batched. §11.3 makes that trade-off explicit.

### 5.3 The cheapest lever available: lower the contractual cap

From the α = 3.83 tail fit (§2.2), the RTP given up by capping at `u` instead of 10 000×:

```
ΔRTP(u)  =  ∫_u^{10000} P(X > x) dx  =  (K/2.83)·[ u^{−2.83} − 10000^{−2.83} ] ,
K = P(X ≥ 1000)·1000^{3.83} = 4.98×10⁻⁵ × 3.09×10¹¹ = 1.539×10⁷
```
`[DERIVED]`

| New cap `u` | ΔRTP cost | Vault multiple `W/φ` at φ=0.05 | Vault for $100 max bet |
|---|---|---|---|
| 10 000× | — | 200 000 | $20 000 000 |
| **5 000×** | **0.018 pp** | 100 000 | **$10 000 000** |
| 3 000× | 0.088 pp | 60 000 | $6 000 000 |
| 2 000× | 0.283 pp | 40 000 | $4 000 000 |
| 1 000× | 1.05 pp | 20 000 | $2 000 000 |

(Values scaled by 1.16 to reconcile the fit's 6.74 pp tail RTP against the measured 7.79 pp.)

**Halving the cap to 5000× halves the vault requirement and costs 0.018 percentage points of
RTP** — 1/50th of the RTP acceptance band in `01-volatility-and-distribution-shaping.md`. Since
zero cap hits occurred in 50 M spins and the maximum ever observed was 7702×, a 5000× cap would
have truncated approximately **5 spins in 50 million**. `[DERIVED]`

This is the single highest-leverage decision in the whole on-chain build. Marketing wants
"10 000×"; the vault costs 2× for it; the player experience is identical. Decide it explicitly,
do not inherit it.

> Counter-argument to weigh: `01-…-shaping.md` §5.2 recommends converting the free-spins
> multiplier from additive to multiplicative, which would *thicken* the tail above 1000× and
> lower α. If that change lands, re-run this table — the 0.018 pp figure is a property of the
> current, steepening tail and will not survive a multiplicative rework. `[ESTIMATE]`

### 5.4 Sizing for modes: the cap must be denominated in base stake, not in `msg.value`

Our game has four wager modes with different costs per round: `[MEASURED]`

| Mode | cost multiplier `c` | max payout | max payout / cost |
|---|---|---|---|
| BASE | 1× | 10 000× base | 10 000× |
| BOOST (feature bet) | 3× | 10 000× base | 3 333× |
| BUY3 | 100× (104× effective) | 10 000× base | 96.2× |
| BUY4 | 200× | 10 000× base | 50× |

The cap is `10 000 × base stake` in all four cases — it does **not** scale with what the player
paid. So the correct exposure control is:

```
baseStake      =  msg.value / c[mode]
maxLiability   =  baseStake × W
require( maxLiability ≤ φ · vaultBalance )
```
`[DERIVED]`

Denominating the cap in `msg.value` — which is what `SlotSpin.settle` does today — permits a
BUY4 round to pay `200 × 10 000 = 2 000 000×` base stake. See §14, defect **S-1**.

Consequence for max bet: a buy is allowed at `c ×` the base max bet, because it carries the same
maximum liability. At `V = $4 M`, base max bet $100, a BUY4 may take `$100 × 200 = $20 000` of
stake. The vault's exposure is unchanged, and its expected profit from that round is
`$20 000 × 0.0428 = $856` instead of `$100 × 0.0405 = $4.05`. `[DERIVED]`

**Buys are the vault's best product: 211× the GGR per unit of liability.** Price and surface them
accordingly.

### 5.5 Vault sizing against a finite horizon, not against eternity

Lifetime ruin is the wrong target if the vault is topped up from GGR. Define horizon `T` spins
between top-ups. Then:

```
P(ruin within T)  ≈  exp(−2eV/(σ²b)) · [ 1 − Φ( (V − TeB)/(σb√T) ) ] ... use MC (§3.4)
```

Practical shortcut `[ESTIMATE]`: size the vault to survive the **0.1% worst week** at expected
volume, plus one max win landing at the bottom of it.

```
V/b  ≥  W/φ  +  [ σ·√N_week · 3.09  −  N_week·e ]
        └ jump ┘  └──────── diffusion shortfall over the horizon ────────┘
```
At `N_week = 700 000` spins all at max bet: `σ√N·3.09 = 17.73 × 836.66 × 3.09 = 45 831` bets,
`N·e = 28 350` bets → weekly shortfall term = **17 481 bets**. `[DERIVED]`

| φ | jump term `W/φ` | weekly shortfall | total `V/b` | shortfall as % of total |
|---|---|---|---|---|
| 0.25 | 40 000 | 17 481 | 57 481 | 30.4% |
| 0.10 | 100 000 | 17 481 | 117 481 | 14.9% |
| **0.05** | **200 000** | **17 481** | **217 481** | **8.0%** |
| 0.02 | 500 000 | 17 481 | 517 481 | 3.4% |

`[DERIVED]` At the recommended φ = 0.05 the horizon term adds only 8%. Round the launch rule to
`V/b = 220 000` if there is no automated top-up, or keep 200 000 and **write the top-up rule into
the contract** (§13.4) — sweeping GGR to the vault every settlement makes `N_week` effectively
zero and the horizon term vanishes.

---

## 6. The max-bet cap implied by a vault size — the practical control

This is the only lever the contract actually enforces every round, and it must be a *view
function of live state*, not a constant.

### 6.1 The formula

```
b_max(V, L)  =  ( φ·(V − L) )  /  ( W · c[mode] )
```

where `L` = **outstanding liability**, the sum over all unsettled rounds of `baseStake_i × W`.
`[DERIVED]`

Without the `− L` term, `k` simultaneous bets each individually within the cap can jointly exceed
the vault. With 4 concurrent max bets at φ = 0.25, the joint max-win liability is exactly 100% of
the vault; a fifth bricks it. **Reserving liability at `placeBet` and releasing it at `settle` is
mandatory, not an optimisation.** See §14, defect **S-2**.

### 6.2 Reference implementation

```solidity
// ---- exposure accounting -------------------------------------------------
uint256 public constant W          = 10_000;      // max win multiplier
uint256 public phiBps              = 500;         // φ = 5% of vault per round; §13.7 for governance
uint256 public outstandingLiability;              // Σ baseStake_i * W over PLACED bets
mapping(uint8 => uint256) public costMul;         // BASE=1, BOOST=3, BUY3=100, BUY4=200

function availableVault() public view returns (uint256) {
    uint256 v = vault.balance() + heldHouseFunds;     // see §13.2 on segregation
    return v > outstandingLiability ? v - outstandingLiability : 0;
}

/// @notice Max acceptable msg.value for `mode`, given live vault and open bets.
function maxBet(uint8 mode) public view returns (uint256) {
    uint256 headroom = (availableVault() * phiBps) / 10_000;
    return (headroom / W) * costMul[mode];            // scale by cost, cap is per base stake
}

function placeBet(uint64 seedId, uint32 clientSeed, uint8 mode) external payable {
    require(msg.value > 0 && msg.value <= maxBet(mode), "bet out of range");
    require(msg.value >= minBet, "below gas floor");   // §11.3
    uint256 baseStake = msg.value / costMul[mode];
    uint256 liab      = baseStake * W;
    require(liab <= availableVault() * phiBps / 10_000, "no headroom");
    outstandingLiability += liab;                      // RESERVE
    // … store bet with baseStake and liab recorded on the struct …
}

function _release(uint256 liab) internal {
    outstandingLiability -= liab;                      // RELEASE on settle OR refund
}
```

`maxBet()` being a public view is also the front-end contract: the UI must read it and clamp the
bet slider, or players will submit reverting transactions and pay gas for nothing.

### 6.3 What this does to bet levels in the UI

`b_max` moves with `V`. A bet slider with fixed notches will silently disable its top notches as
the vault drains. Two workable designs `[ESTIMATE]`:

- **Ladder clamp** — fixed notches (0.10, 0.20, 0.50, 1, 2, 5, 10, 20, 50, 100), highest
  affordable notch is the ceiling, higher ones greyed with "vault capacity". Honest, slightly
  ugly.
- **Quantised float** — `b_max` rounded down to 1 significant figure, slider spans
  `[minBet, b_max_rounded]`. Smoother, harder to explain.

Either way `b_max` must be re-read on every vault event, and the front-end must handle the
`placeBet` revert path — the vault can move between the read and the mine.

---

## 7. Kelly, from the house side

### 7.1 Derivation

The house's per-round profit on a bet of fraction `f` of its vault is `f·(1 − X)·V`. Maximising
expected log growth:

```
maximise  E[ ln( 1 + f·(1 − X) ) ]
⇒  d/df:  E[ (1 − X) / (1 + f·(1 − X)) ]  =  0
```
`[IDENTITY]`

That is the exact condition — solve it numerically against the real distribution. The standard
second-order approximation, valid when `f·(X−1)` is small, is

```
f*  ≈  E[1 − X] / E[(1 − X)²]  ≈  e / σ²
```
`[IDENTITY]`

### 7.2 Our numbers

```
f*_full     =  0.0405 / 314.353  =  1.2883 × 10⁻⁴     →   b = V / 7 762
f*_half     =                                          →   b = V / 15 524
f*_quarter  =                                          →   b = V / 31 049
```
`[DERIVED]`

**Full Kelly for this game is a bet of V/7762 — which is larger than the no-brick bound V/10 000.**
So the growth-optimal bet is one the vault literally cannot pay out on. Kelly is not the binding
constraint for a 10 000× slot; it is a sanity floor that confirms the no-brick bound is not
absurdly conservative.

Where the approximation fails: `f·(X−1)` is *not* small when `X = 10 000`. At `f = 1.288×10⁻⁴`,
`f·(X−1) = 1.288` — the log term is `ln(1 − 1.288)`, undefined. **The exact Kelly objective is
`−∞` for any `f ≥ 1/W`.** `[DERIVED]` The true Kelly optimum for a capped-payout game is therefore
strictly below `1/W = 10⁻⁴`, and the quadratic approximation `e/σ²` is simply invalid above it.

Exact solver:

```js
// Exact house-side Kelly against a discrete payout model. Returns f in (0, 1/maxX).
function houseKelly(dist) {            // dist: [{p, x}]
  const maxX = Math.max(...dist.map(d => d.x));
  const g = f => dist.reduce((s, d) => s + d.p * (1 - d.x) / (1 + f * (1 - d.x)), 0);
  let lo = 1e-12, hi = 1 / maxX * (1 - 1e-9);   // hard singularity at f = 1/maxX
  if (g(hi) > 0) return hi;                     // optimum pinned at the cap
  for (let i = 0; i < 200; i++) {
    const mid = (lo + hi) / 2;
    if (g(mid) > 0) lo = mid; else hi = mid;
  }
  return (lo + hi) / 2;
}
```

Run against the 9-point model of §2 the objective is still positive at `f → 1/W⁻`, i.e. the
optimum is **pinned at the singularity**: `f*_exact = 1/10 000⁻`. `[DERIVED]` Kelly says "bet as
much as you can while remaining able to pay". Which is exactly the no-brick constraint, arrived
at from the growth side. The two frameworks agree, and `φ` is the fractional-Kelly discount.

**`φ = 0.25` is quarter-Kelly for a capped game.** That is the clean way to state the design
choice.

---

## 8. Variance of house profit over N bets

### 8.1 The basic quantities

```
E[profit_N]   =  N · e · b                     =  0.0405·N·b
SD[profit_N]  =  σ · √N · b                    =  17.73·√N·b
CV[profit_N]  =  σ / (e·√N)                    =  437.8 / √N
P(profit > 0) ≈  Φ( e·√N / σ )                 = Φ(0.002285·√N)
```
`[IDENTITY]` / `[DERIVED]`

| N spins | E[profit] (bets) | SD (bets) | CV | P(house ahead), normal | P(house ahead), **Monte Carlo** |
|---|---|---|---|---|---|
| 100 | 4.05 | 177.3 | 4377% | 50.9% | **77.2%** |
| 1 000 | 40.5 | 560.7 | 1384% | 52.9% | **65.1%** |
| 10 000 | 405 | 1 773 | 438% | 59.0% | **63.3%** ← minimum |
| 100 000 | 4 050 | 5 607 | 138% | 76.5% | **79.1%** |
| 1 000 000 | 40 500 | 17 730 | 43.8% | 98.88% | ~98.9% |
| 10 000 000 | 405 000 | 56 070 | 13.8% | 1 − 2.5×10⁻¹³ | ≈1 |

`[DERIVED]` — Monte Carlo run against the §2 nine-point model (400 000 trials at N ≤ 10⁴,
6 000 at 10⁵; ±0.25 pp or better). The model's σ is 16.86 against a measured 17.73, so the true
curve sits a little flatter than shown.

**The Monte Carlo column is not monotonic, and that is the most useful fact in this section.**
The house is *more* likely to be ahead after 100 spins (77%) than after 10 000 (63%). The reason
is structural: at N = 100 the 100×+ region fires with probability `1 − 0.9981¹⁰⁰ = 17.3%`, so in
five games out of six the house simply collects 100 stakes against a dribble of sub-stake wins.
By N ≈ 10 000 the tail fires reliably — 19 hits ≥ 100× expected — and the median is dragged down
to the mean before the drift `N·e` is large enough to lift it back. The minimum sits around
**N ≈ 10 000 spins**, and it is exactly the horizon of a launch weekend, a stream, or a marketing
demo. `[DERIVED]`

Do not reassure an LP with a short-horizon simulation. The short horizon flatters the house, the
medium horizon punishes it, and only the long horizon tells the truth.

### 8.2 The volume required before the edge is visible

For house profit to be positive with confidence `1 − p`:

```
N*  =  ( z_p · σ / e )²
```
`[IDENTITY]`

| Confidence | z | N* spins | wagered volume (base stakes) |
|---|---|---|---|
| 90% | 1.2816 | 314 900 | 314 900 |
| **95%** | **1.6449** | **518 600** | **518 600** |
| 99% | 2.3263 | 1 037 200 | 1 037 200 |
| 99.9% | 3.0902 | 1 829 700 | 1 829 700 |

`[DERIVED]`

**Half a million base-stake units of volume before the house is 95% likely to be in profit.** At
a $1 average stake that is $500 000 of handle. Below that, the vault's P&L is noise.

Same calculation on the buy product: edge per buy `= 104 × 0.0428 = 4.451` base units, SD 185.3.
`N* = (1.6449 × 185.3 / 4.451)² = 4 690 buys`, i.e. `4 690 × 104 = 487 800` base-stake units of
volume. `[DERIVED]` **Within 6% of the base-game figure.** The required *volume* is a property of
the edge and the per-unit-staked variance, not of the bet size — a useful invariant when
comparing products.

### 8.3 The half-life of an LP's patience

An LP who deposits and watches for `N` spins sees a P&L whose SD exceeds its mean until
`N > (σ/e)² = 191 600` spins. `[DERIVED]` At 10 000 spins/day that is **19 days before the
expected return exceeds one standard deviation.** Any LP product with a shorter lockup is selling
a coin flip and calling it yield. Size lockups against this number (§10.3).

---

## 9. Why a heavy-tailed win distribution wrecks short-run house results

### 9.1 Skewness, computed

```
E[X³] (9-point model)   =  252 278
E[(X−μ)³] = E[X³] − 3μE[X²] + 2μ³  =  252 278 − 785.7 + 1.77  =  251 494
γ = E[(X−μ)³]/σ³        =  251 494 / 17.73³  =  45.1        (model floor; true value higher)
```
`[DERIVED]`

House profit per round is `1 − X`, so its skewness is **−45**. For comparison: a fair coin flip
has γ = 0; a European roulette single-number bet has γ ≈ +5.8; a 1% crash game bet has γ ≈ +10.
Our slot is an order of magnitude further out.

### 9.2 The CLT does not apply where people assume it does

Skewness of a sum of `N` i.i.d. draws is `γ_N = γ/√N`. `[IDENTITY]` The Berry–Esseen / Edgeworth
rule of thumb is that the normal approximation is usable for the body when `γ_N ≲ 0.1`, i.e.

```
N_CLT  ≳  (γ/0.1)²  =  100·γ²  =  100 × 2034  =  203 400 spins
```
`[DERIVED]`

**Two hundred thousand spins before house P&L is even approximately normal.** Every
"expected RTP after 10 000 spins" chart shown to an investor is a lie of a specific, computable
size.

First-order Edgeworth correction, which is what to use in the 10³–10⁵ range:

```
P(S_N ≤ s)  ≈  Φ(z) − φ(z)·γ_N·(z² − 1)/6 ,      z = (s − Nμ)/(σ√N)
median(S_N) ≈  N·e·b − γ_N·σ√N·b/6
```
`[IDENTITY]`

Worked at N = 10 000, `γ_N = −45.1/100 = −0.451`: `[DERIVED]`
```
mean      = +405 bets
median    = 405 − (−0.451)(1773)/6      = 405 + 133  = +538 bets
P(loss)   = Φ(−0.2285) − φ(−0.2285)·(−0.451)(0.0522−1)/6
          = 0.4096 − 0.3883 × 0.07128   = 0.382       (normal said 0.410)
5th pct   = 405 + 1773 × [−1.6449 + (2.7057−1)(−0.451)/6] = 405 − 3 143 = −2 738 bets
            (normal said −2 511 — 9% understated)
```

Cross-checked against Monte Carlo (§8.1): MC gives `P(loss) = 36.7%` at N = 10 000 against
Edgeworth's 38.2% and the normal approximation's 41.0%. **The first-order Edgeworth correction
removes about 60% of the normal approximation's error at N = 10⁴ and is the right tool in the
10³–10⁵ range.** Below N ≈ 10³ it fails badly in the other direction (`γ_N > 1`) — MC gives 77.2%
house-ahead at N = 100 where Edgeworth would say 80.9% and the normal 50.9%. Use MC below 10³.
`[DERIVED]`

The pattern, and it is the whole point of this section:

> **The house wins more often than the normal approximation predicts, and loses harder when it
> loses.** Median > mean; left tail fatter than Gaussian. An operator who models P&L as normal
> will be pleasantly surprised most months and catastrophically surprised occasionally.

### 9.3 Where the variance physically lives

From §2's table: the 1000×+ bucket contributes 44.5% of `E[X²]`, the 100–1000× region another
51.5%. Combined, **96% of the variance comes from 0.19% of spins.** `[DERIVED]`

In a 50 M-spin simulation, 2 490 spins pay ≥ 1000×. Those 2 490 outcomes — 0.005% of the run —
determine roughly 40% of the reported SD. The **relative standard error on that variance
component is `1/√2490 = 2.0%`**; on the ≥5000× component (5 expected observations in 50 M) it is
`1/√5 = 45%`. `[DERIVED]`

Practical consequence for the build pipeline:

| Statistic | Spins needed for ±2% relative SE |
|---|---|
| RTP | 4 × 10⁸ (see `01-…-shaping.md` §7) |
| σ | ~5 × 10⁷ (dominated by the 1000×+ count) |
| P(X ≥ 1000×) | 5 × 10⁷ |
| P(X ≥ 5000×) | 2.4 × 10¹⁰ — **use the fitted tail, not brute force** |
| max-win frequency | 3.4 × 10¹¹ — fit only |

**Never quote a max-win frequency from a simulation.** Fit the tail above 1000× (α = 3.83 for our
game) and extrapolate; state it as `[DERIVED]`.

---

## 10. LP vault economics

### 10.1 The share math and its known failure mode

`SlotVault.depositLP` mints `msg.value × supply / (balance − msg.value)`. Standard ERC-4626-style
share math with the classic first-deposit inflation bug: deposit 1 wei, donate `Z` directly to
the contract (the `receive()` fallback accepts it), and the second depositor's shares round to
zero. See §14, defect **V-3**. Fix is the OpenZeppelin ERC-4626 virtual-offset pattern or a dead
seed deposit at deploy.

### 10.2 The free option every open-withdrawal vault gives its LPs

`placeBet` is public. An LP watching the mempool sees a max bet placed and can call `withdrawLP`
before `settle` lands, exiting at a NAV that does not yet reflect the round's outcome. That is a
one-sided option on every pending round, written by the remaining LPs. `[DERIVED]`

Value of the option, per pending max-bet round: the LP avoids their share of a payout whose
downside tail is `−φ·V = −0.25V` with probability `7.4×10⁻⁹`, and more usefully avoids the
100–1000× region (`P = 0.0019`, mean 203×) worth `−0.0019 × 203 × b = −0.386 b` in expectation…
which is already inside the RTP. The *real* exploit is not per-round; it is:

> **An LP who withdraws only when `outstandingLiability` is high and deposits only when it is
> zero captures the edge without the variance.** Over many rounds this is worth the entire
> variance risk premium.

Fix: withdrawals must be queued past the settlement horizon (§10.3).

### 10.3 Lockup and queue design

```
withdrawalDelay  ≥  revealTimeout + settlementSlack        (hard requirement)
withdrawalDelay  ≥  (σ/e)² / spinsPerDay                   (economic requirement)
```
`[DERIVED]`

For our game the economic requirement is `191 600 / spinsPerDay`:

| Volume | Economic lockup |
|---|---|
| 1 000 spins/day | 192 days |
| 10 000 spins/day | 19.2 days |
| 100 000 spins/day | 1.9 days |
| 1 000 000 spins/day | 4.6 hours |

`[DERIVED]` **The correct LP lockup is a function of volume, not a round number.** A low-volume
launch needs a long lockup or LPs are gambling, not providing liquidity. Implement as a queue:

```solidity
struct Exit { uint256 shares; uint64 readyAt; }
mapping(address => Exit) public exits;

function requestExit(uint256 sharesAmount) external {
    require(sharesAmount <= shares[msg.sender], "bad shares");
    shares[msg.sender] -= sharesAmount;              // burn now: no option value
    exits[msg.sender] = Exit(sharesAmount, uint64(block.timestamp + withdrawalDelay));
    escrowedShares += sharesAmount;                  // still bears P&L until claimed
}

function claimExit() external {
    Exit memory x = exits[msg.sender];
    require(x.shares > 0 && block.timestamp >= x.readyAt, "not ready");
    delete exits[msg.sender];
    uint256 amount = (x.shares * assetsUnderManagement()) / (totalShares + escrowedShares);
    escrowedShares -= x.shares;
    _send(msg.sender, amount);
}
```

Key property: the exiting LP **keeps bearing P&L until `claimExit`**. Burning shares at request
time while paying out at request-time NAV would just relocate the option, not remove it.

### 10.4 LP return, quantified

```
E[LP APR]  =  ( 365 × spinsPerDay × e × avgBet  −  365 × spinsPerDay × G_house ) / V
```
`[IDENTITY]` — `G_house` = the house's share of gas per settled round (§11.1).

The important structural point: **LP risk per round is set by φ alone and is independent of
volume; LP return is linear in volume.** So higher volume is unambiguously good for LPs at a
fixed φ, and the only volume-coupled risk is the √N term in daily VaR (§4.2).

At `V = $20 M`, φ = 0.05 (max base stake $100), Base gas: `[DERIVED]`

| Spins/day | Avg bet | Gross GGR/yr | House gas/yr | Net LP APR |
|---|---|---|---|---|
| 10 000 | $5 | $739 k | $12.4 k | 3.6% |
| 50 000 | $10 | $7.39 M | $62 k | 36.6% |
| 100 000 | $10 | $14.78 M | $124 k | 73.3% |
| 100 000 | $25 | $36.9 M | $124 k | 184% |

(House gas `G_house` = $0.0034/round on Base, §11.1.)

Two readings, both actionable:

1. **A 10 000× slot needs a big vault, and a big vault needs volume to pay its LPs.** $20 M at
   10 000 spins/day returns 3.7% — worse than a stablecoin lending pool, for slot-tail risk. The
   vault/volume pair must be raised together.
2. **The lever that fixes both at once is the max-win cap.** At W = 2 000 the same $100 max bet
   needs only $4 M, and 10 000 spins/day at $5 becomes an 18.5% APR on a vault a fifth the size —
   for 0.28 pp of RTP (§5.3).

Inverting for a target APR:
```
requiredSpinsPerDay  =  V × targetAPR / (365 × e × avgBet)
```
At `V = $20 M`, 40% APR, $10 average bet: `20e6 × 0.40/(365 × 0.0405 × 10) = 54 100 spins/day`.
`[DERIVED]` That is the volume the business plan has to deliver for the vault to be worth
funding. Write it down before raising, not after.

---

## 11. On-chain settlement: per-spin vs batched

### 11.1 What one round actually costs

Gas accounting for the current three-transaction design, from EVM opcode costs (Cancun/Prague
pricing: cold `SSTORE` 0→nonzero = 22 100, warm nonzero→nonzero = 2 900, `CALL` with value
= 2 600 + 9 000, tx base 21 000). `[DERIVED]`

| Call | Paid by | Storage writes | Gas |
|---|---|---|---|
| `commitServerSeed` | house | 2 cold (commitment, packed times) + 1 warm (`nextServerSeedId`) | ~68 000 |
| `placeBet` | player | 3 cold (`Bet` struct) + 2 warm (`s.used`, `nextBetId`) | ~94 500 |
| `settle` | house | 1 cold (`revealed`) + 3 warm, plus 3 value-bearing CALLs | ~90 000 |
| `refund` (unhappy path) | player | 1 warm + 1 value CALL | ~40 000 |
| **Total, happy path** | | | **~252 500** |
| of which house-paid | | | 158 000 |
| of which player-paid | | | 94 500 |

An optimised design — hash-chain seed commitment amortised over 256 rounds, `Bet` packed into
2 slots, pull-payment credit instead of three value CALLs — lands at **~120 000 gas/round**,
of which ~50 000 is house-paid. `[DERIVED]`

Cost = `gas × gasPrice_gwei × 10⁻⁹ × ETH_USD`. At **ETH = $3 000** `[ESTIMATE]`:

| Chain | Gas price | Source | L2 exec, 252 500 gas | + L1 data | **Total/round** | House share |
|---|---|---|---|---|---|---|
| **Base** | 0.005 gwei (min base fee, Jovian) | `[OFFICIAL]` basescan | $0.00379 | ~$0.0015 | **$0.0053** | $0.0034 |
| Base, 10× congested | 0.05 gwei | `[ESTIMATE]` | $0.0379 | ~$0.0015 | $0.0394 | $0.0248 |
| **Arbitrum One** | 0.10 gwei (floor) | `[OFFICIAL]` arbitrum docs | $0.0758 | ~$0.005 | **$0.081** | $0.050 |
| Ethereum L1 | 0.139 gwei (Aug 2026) | `[OFFICIAL]` etherscan | $0.105 | — | $0.105 | $0.066 |
| Ethereum L1, busy | 10 gwei | `[ESTIMATE]` | $7.58 | — | $7.58 | $4.74 |

Randomness alternatives, if the commit–reveal oracle is replaced:

| Source | Model | Added gas | Note |
|---|---|---|---|
| Chainlink VRF v2.5 (subscription) | `L2Gas × (verification + callback + L1 buffer)` — verification ≤ 200 000, ~115 000 typical; L1 calldata buffer = 720 bytes | +115 000 to +200 000, plus your callback | `[OFFICIAL]` chain.link docs |
| Chainlink VRF v2.5 (direct funding) | coordinator overhead 90 000 (native) / 112 000 (LINK) + wrapper 13 400 + 435/word | +105 000 | `[OFFICIAL]` |
| Pyth Entropy | 2-party commit–reveal on a provider hash chain; `r = hash(x_i, x_u)`; provider fee + protocol fee per chain, no reveal fee | provider callback gas | `[OFFICIAL]` pyth docs |
| Own commit–reveal (current) | oracle hash chain | 0 extra | but see §12 |

**VRF roughly doubles the house-paid gas per round and removes the oracle's abort option
(§12.1) — that is the actual trade being made, not "decentralisation".**

### 11.2 The minimum bet implied by gas

Two independent floors. `[IDENTITY]`

**Player floor** — gas must not eat a meaningful slice of the player's expected value. The
player's effective RTP is `R − G_player/b`; requiring the loss to stay under `δ` pp of RTP:

```
b_min,player  =  G_player / δ                    δ = 0.005  (0.5 pp)  [ESTIMATE]
```

**House floor** — settlement gas must not eat a meaningful slice of GGR:

```
b_min,house   =  G_house / (θ · e)               θ = 0.25 (gas ≤ 25% of GGR at the min bet)
```

```
b_min  =  max( b_min,player , b_min,house )
```

| Chain | `G_player` | `b_min,player` @δ=0.5pp | `G_house` | `b_min,house` @θ=0.25 | **`b_min`** |
|---|---|---|---|---|---|
| Base | $0.0019 | $0.38 | $0.0034 | $0.336 | **$0.40** |
| Base, congested | $0.0146 | $2.92 | $0.0248 | $2.45 | $2.92 |
| Arbitrum One | $0.030 | $6.00 | $0.050 | $4.94 | **$6.00** |
| Ethereum L1 @10 gwei | $2.84 | $568 | $4.74 | $468 | $568 |

`[DERIVED]`

**An on-chain slot has a minimum bet as well as a maximum, and nobody designs for it.** On
Ethereum L1 at normal congestion the minimum viable bet is over $500 — which is why no one
settles slot spins on L1.

### 11.3 The bet ladder, and the minimum viable vault

The whole product lives between the two floors. Define the ladder span:

```
ρ  =  b_max / b_min  =  ( φ·V / W ) / b_min
```
`[IDENTITY]`

Inverted, the vault needed for a target ladder:

```
V_min  =  ρ · b_min · W / φ
```
`[IDENTITY]`

At φ = 0.05, W = 10 000, Base `b_min` = $0.40: `[DERIVED]`

| Vault | `b_max` | `b_min` | ladder ρ | verdict |
|---|---|---|---|---|
| $100 000 | $0.50 | $0.40 | 1.25 : 1 | not a product |
| $250 000 | $1.25 | $0.40 | 3.1 : 1 | not a product |
| $1 000 000 | $5.00 | $0.40 | 12.5 : 1 | thin |
| **$4 000 000** | **$20.00** | **$0.40** | **50 : 1** | workable |
| $20 000 000 | $100.00 | $0.40 | 250 : 1 | comfortable |

**Per-spin settlement of a 10 000× slot on Base needs roughly a $4 M vault before the bet ladder
is wide enough to be a real game.** On Arbitrum, `b_min` = $6 pushes the same 50:1 ladder to a
$60 M vault — settle a slot on Arbitrum One and the economics do not close.

Three levers, and only three:

| Lever | Effect on `V_min` | Cost |
|---|---|---|
| Lower `W` to 5 000 | halves it → $2 M | 0.018 pp RTP (§5.3) |
| Lower `W` to 2 000 | ÷5 → $800 k | 0.283 pp RTP |
| Batch `k` spins per settlement | ÷k → $80 k at k = 50 | complexity + channel risk (§11.4) |
| Raise φ to 0.25 | ÷5 → $800 k | 4× the drawdown risk (§4.1) |

`[DERIVED]` **Cap reduction and batching stack multiplicatively.** W = 5 000 with k = 20 batching
takes the minimum viable vault from $4 M to $100 k, at a cost of 0.018 pp of RTP.

### 11.4 Batching: the session-channel design

Per-spin settlement is the wrong default. The structure that works:

```
open      → player deposits D; oracle commits hash-chain head x₀ = h(x₁), x₁ = h(x₂), …
            vault reserves maxLiability = b_max × W for the session (ONE live spin at a time)
spin i    → player signs   (sessionId, i, bet_i, clientSeed_i)                    [off-chain]
            oracle returns (i, x_i, payout_i, runningBalance_i) signed             [off-chain]
            player verifies h(x_i) == x_{i-1}  →  proves the whole prefix at once
close     → either party submits the latest mutually-signed state + x_i
            challenge window: counterparty may post a strictly later signed state
            settle: transfer runningBalance, release the reservation
```

Why the hash chain is the load-bearing part: revealing `x_i` proves every `x_j` for `j < i` by
repeated hashing. One on-chain reveal at close verifies all `k` spins. `[OFFICIAL]` — this is the
Pyth Entropy construction, applied to a session instead of a single request.

Solvency property worth stating explicitly: **batching does not increase liability.** Only one
spin is live at a time inside a session, so the reservation is `b_max × W` regardless of `k`. The
vault sizing of §1 is unchanged.

Griefing surface and the fix for each: `[DERIVED]`

| Grief | Who | Fix |
|---|---|---|
| Player stops counter-signing after a loss | player | oracle closes on the player's last signature; the losing spin was signed *before* the outcome was knowable, so it counts |
| Player stops signing after a win they can't verify | player | payout is recomputable by anyone from `x_i` + the player's signed bet; the oracle closes unilaterally |
| Oracle stops responding mid-session | oracle | after `sessionTimeout` the player closes at the last state they hold; if the oracle owes an unrevealed outcome, pay max win (§12.4) |
| Both submit stale states | either | challenge window + monotonic `i`; later signed state always wins |
| Player opens thousands of sessions to lock reservations | player | require a deposit ≥ `k × b_min` and cap concurrent sessions per address; reservations are released on timeout |

Choose `k` from the ladder requirement, not from taste:
```
k  ≥  ρ_target · b_min,perSpin · W / (φ · V)
```
At `V = $250 k`, ρ = 50, `b_min` = $0.40, W = 10 000, φ = 0.05: `k ≥ 50 × 0.40 × 200 000/250 000
= 16`. **Sixteen spins per settlement makes a $250 k vault a viable product.** `[DERIVED]`

---

## 12. Commit–reveal: timing, free options and griefing

The governing principle, and it is the only thing to remember:

> **Whoever acts last, knowing the outcome, holds a free option. Price it, remove it, or lose to
> it.**

Our current design gives that option to the oracle. A naive fix gives it to the player. Both are
quantified below against our measured distribution.

### 12.1 Attack A — oracle abort. Player RTP 95.95% → 18.2%

`SlotSpin.settle` is `onlyOracle`. The oracle computes the outcome off-chain before submitting.
If it simply does not submit, the player calls `refund` after `revealTimeout` and receives the
**stake back**. The oracle therefore settles every round with `X ≤ 1` and abandons every round
with `X > 1`, at a cost of one hour of the player's capital and nothing of its own.

```
money out per attempted spin  =  E[X · 1{X ≤ 1}]  +  1 · P(X > 1)
                              =  0.13383          +  0.04840
                              =  0.18223
```
`[DERIVED]` from the §2 model.

**Effective RTP 18.2%. House edge 4.05% → 81.8%.** This is not a subtle exploit; it converts the
game into a confiscation machine and it is invisible on-chain unless someone audits the ratio of
`BetRefunded` to `BetSettled` events by payout size.

Detection signature, worth building into monitoring regardless of the fix:
```
expected refund rate  =  (oracle downtime fraction)          ~0
observed refund rate  →  P(X > 1) = 4.84%    if the attack is running
```

### 12.2 Attack B — player abort via a reverting `receive`. Player RTP → 157.8%

`settle` ends with `require(ok, "payout failed")`. A player contract whose `receive()` reverts
when `msg.value < stake` makes settlement impossible for exactly those rounds; the player then
calls `refund` and recovers the full stake. Rounds paying `X = 0` cannot be blocked (no transfer
is attempted), and rounds paying `X ≥ 1` are accepted.

```
money out per attempted spin  =  E[X · 1{X ≥ 1}]  +  1 · P(0 < X < 1)  +  0 · P(X = 0)
                              =  0.82567          +  0.75190           +  0
                              =  1.57757
```
`[DERIVED]`

**Effective RTP 157.8%.** Our distribution is uniquely vulnerable here because 75.19% of spins
pay strictly between 0 and 1× — the exact band where a refund beats the payout. The defect
`01-volatility-and-distribution-shaping.md` identifies as a *product* problem is also the thing
that makes this exploit maximally profitable.

Profitability threshold: refund beats settle when `X < 1 − G_refund/b`. On Base
`G_refund ≈ $0.0008`, so at a $1 stake the exploit is profitable on 75.1% of spins and nets
**+0.82 stakes per griefed spin**.

Fix, one line of architecture: **pull payments.**
```solidity
mapping(address => uint256) public credit;
// in settle:  credit[b.player] += payout;   emit BetSettled(...);      // never .call
function withdraw() external { uint256 a = credit[msg.sender]; credit[msg.sender] = 0; _send(a); }
```
A failing `withdraw` now harms only the caller and cannot block settlement.

### 12.3 Attack C — bet-ID grinding. Player RTP → 12.0% with two grinding slots

`onchain/src/provableRng.ts` derives the spin seed as

```ts
deriveSeed(serverSeed, clientSeed, nonce)   // nonce = betId
```

and `betId = nextBetId++` is assigned **at mine time**. The oracle knows `serverSeed` from the
moment it committed. Seeing a pending `placeBet` in the mempool, it can front-run with its own
`placeBet` to shift the victim's `betId` by one, and it can evaluate the outcome for
`betId = n, n+1, n+2, …` in advance and pick the one it likes.

This is the failure mode Pyth documents for its own protocol: providers observing user
transactions "can manipulate the result by inserting additional requests". `[OFFICIAL]`

Cost of the attack: one extra `placeBet` per grinding slot (≈ $0.002 on Base). Effect, with `k`
selection slots, is that the player receives `min(X₁ … X_k)`:

```
E[min of k]  =  ∫ S(x)^k dx        S(x) = P(X > x)
```
`[IDENTITY]`

| `k` (grinding slots) | Effective player RTP |
|---|---|
| 1 (honest) | 95.95% |
| 2 | **12.05%** |
| 3 | **9.15%** |
| 4 | 7.30% |

`[DERIVED]` from the §2 survival function. **Two slots is enough to destroy the game**, because
19.97% of spins already pay zero and `P(min = 0) = 1 − 0.8003² = 35.9%`.

Fix: remove every oracle-influenceable input from the seed.
```
seed  =  keccak256( serverSeed ‖ clientSeed )        // serverSeed is single-use
```
With a single-use server seed, `betId` adds nothing (the seed is already unique per round) and
its presence is pure attack surface. If a nonce is genuinely needed, use one **fixed at commit
time**, not at mine time.

### 12.4 The timeout rule: what a missed reveal must cost

`refund(betId)` returning the stake is what makes Attack A free. The rule that removes it:

> **On reveal timeout, the player is paid the maximum win, not refunded.**

Aborting then costs the oracle `W × b` — strictly worse than settling any possible outcome, so
the free option has negative value and the strategy disappears. It costs nothing in normal
operation because the vault already reserves `W × b` for the round (§6.1), so the payment is
always affordable.

Consequences to design around, honestly stated:

| Consequence | Mitigation |
|---|---|
| A chain halt or sequencer outage would pay max win on every open round | `revealTimeout` generous (12–24 h, not 1 h); a timelocked `emergencyPause` that converts pending rounds to refunds, with the timelock long enough that it cannot be used reactively (≥ 7 days) |
| Oracle key loss becomes catastrophic | hot key with a small mandate + a second reveal key in a multisig; hash-chain commitment means the chain can be re-derived from a backed-up tail secret |
| Griefer places many max bets then forces timeouts | they cannot force a timeout — only the oracle's own failure triggers it |

Softer variants, in increasing order of how much they leak back to the oracle: `[ESTIMATE]`

| Timeout payout | Oracle's free-option value | Verdict |
|---|---|---|
| stake refunded (current) | +0.777 stakes/round | broken |
| stake × `1/R` (RTP-neutral) | +0.735 stakes/round | still broken — the option is on the tail, not the mean |
| `E[X \| X > 1]` = 17.06× stake | +0.0021 stakes/round | acceptable if the oracle cannot pick rounds; it can, so no |
| **max win, `W × stake`** | **negative** | **correct** |

The middle rows are the trap: any timeout payout below the max win still lets the oracle dodge
exactly the rounds above it, and those rounds are where the money is.

### 12.5 Attack D — seed-inventory griefing

`placeBet` lets the *player* choose `serverSeedId` and sets `s.used = true`. An attacker can burn
the oracle's entire committed seed inventory with 1-wei bets, forcing a fresh `commitServerSeed`
transaction per burned seed and denying legitimate players a usable seed in the meantime. Cost to
the attacker: ~$0.002/seed. Cost to the house: ~$0.001/seed plus a stalled game. `[DERIVED]`

There is also a plain race: two players targeting the same `seedId` in the same block, one
reverts and pays gas for nothing.

Fix: **players do not select seeds.** Use the Pyth-style hash chain where the seed index *is* the
bet index, so there is no inventory to exhaust and no race to lose:
```
seedIndex = betId ;  reveal x_{betId} ;  verify  h^(betId - lastRevealed)(x_betId) == x_lastRevealed
```
One on-chain commitment covers 2³² rounds and the reveal of any index proves all earlier ones.

### 12.6 Should you use commit–reveal at all?

| | Own commit–reveal | Chainlink VRF v2.5 | Pyth Entropy |
|---|---|---|---|
| Extra gas/round | 0 | +105 k–200 k `[OFFICIAL]` | provider callback gas `[OFFICIAL]` |
| Abort/censor option | **yours, and free unless §12.4 is implemented** | none — callback is pushed | provider "could compute r off-chain before they reveal and withhold" `[OFFICIAL]` |
| Front-run/insert-request attack | §12.3, real | none | documented as present `[OFFICIAL]` |
| Latency | 1 block | 2 blocks + node | 2 blocks + provider |
| Player-verifiable off-chain | yes (this is the provably-fair story) | no, opaque | partial |

`[OFFICIAL]` / `[DERIVED]`

**Recommendation:** keep commit–reveal — it is the only option that preserves the provably-fair
player experience and it is free — but implement §12.3 (seed derivation), §12.4 (max-win timeout)
and §12.5 (hash chain) together. Without all three it is worse than VRF; with all three it is
better. `[ESTIMATE]`

---

## 13. Structuring the vault so a max win cannot brick the contract

Seven properties. A design missing any one of them has a reachable brick state.

### 13.1 Reserve at bet, release at settle

Covered in §6.2. Without `outstandingLiability`, `1/φ` concurrent max bets jointly commit 100% of
the vault and the next one bricks — 4 bets at φ = 0.25, 20 at φ = 0.05. On a chain with 2-second
blocks and a 1-hour reveal timeout, "concurrent" means up to 1 800 blocks of open rounds, so this
is not a theoretical race. **The check must happen at `placeBet`, when the bet can still be
rejected — at `settle` it is too late, the player already holds a winning ticket.**

### 13.2 Segregate player escrow from house funds

`SlotSpin.settle` currently pays from `address(this).balance`, which is
`Σ pending stakes + un-swept house edge`. A payout can therefore consume another player's stake
and make their `refund` revert. `[DERIVED]`

```solidity
uint256 public playerEscrow;      // Σ amount over PLACED bets — untouchable for payouts
uint256 public houseFloat;        // settled edge awaiting sweep

function _payoutSource() internal view returns (uint256) {
    return address(this).balance - playerEscrow;    // never dip into escrow
}
```

### 13.3 Settlement must never revert — turn a shortfall into an IOU

Even with §13.1 correct, an unforeseen shortfall must not brick the round. Make `settle`
total:

```solidity
function settle(...) external {
    // ... verify, cap, mark SETTLED, release reservation ...
    uint256 avail = _payoutSource();
    if (avail < payout) {
        uint256 pulled = vault.fundUpTo(payout - avail);      // partial fill, never reverts
        avail += pulled;
    }
    uint256 paid    = payout <= avail ? payout : avail;
    uint256 deficit = payout - paid;
    credit[player]  += paid;
    if (deficit > 0) { deficits[player] += deficit; totalDeficit += deficit; emit Deficit(betId, deficit); }
}
```

and `SlotVault.fundUpTo` returns `min(requested, balance)` instead of `require`-ing. The deficit
path should be unreachable if §13.1 holds; it exists so that a bug in §13.1 costs an IOU rather
than a permanently stuck bet. `totalDeficit` must rank **senior to LP withdrawals** in
`assetsUnderManagement`.

### 13.4 Continuous top-up, not manual sweeps

`sweepToVault` is `onlyOwner` and manual. Between sweeps the vault's balance understates its
assets, so `maxBet()` is too tight, `withdrawLP` prices shares wrong, and LP NAV is stale.
Sweep on every settlement:

```solidity
// tail of settle():
uint256 float_ = address(this).balance - playerEscrow - _reservedCredits();
if (float_ >= sweepThreshold) { vault.deposit{value: float_}(); }
```
`sweepThreshold` exists only to amortise the ~9 000 gas of the transfer; set it so the sweep
costs under 1% of the amount swept. At Base gas that is a threshold of about $0.02. `[DERIVED]`

### 13.5 Circuit breakers

Copy WINR's, which are the only published ones: `[OFFICIAL]`

| Trigger | Action |
|---|---|
| rolling 24 h loss > 3% of vault | φ halves (0.05 → 0.025) until the 24 h window is green |
| drawdown from high-water mark > 10% | **withdrawal-only mode**: no new `placeBet`, pending rounds settle normally |
| `totalDeficit > 0` | no new `placeBet` until cleared |
| oracle silent > `revealTimeout` on any open round | no new `placeBet` (stops the bleed while §12.4 pays out) |

For our game, a 3% daily loss at φ = 0.05 and 100 000 spins/day corresponds to roughly the 2nd
percentile (§4.2 puts the 1st percentile at −4.79%), so the first breaker fires about **7 times a
year** at saturation volume. `[DERIVED]` That is the right frequency: often enough to be tested,
rare enough not to be the normal state.

### 13.6 High-water-mark recovery before LP profit

"While the bankroll is below its previous high-water mark, all net revenue goes toward restoring
it first — liquidity providers recover before anything else." `[OFFICIAL]` WINR. Implement as a
share-price floor: no performance fee, no incentive emission and no protocol revenue share
accrues while `sharePrice < highWaterSharePrice`. Without it, an operator taking a revenue share
is being paid for the upside of a process whose downside sits entirely with LPs.

### 13.7 Authority: the vault's largest single risk is its own admin

`SlotVault.setSpin` is `onlyOwner` with no delay. The owner sets `spin` to an attacker contract
and calls `fund(balance)`. That is a one-transaction drain of the entire vault and it dwarfs every
game-math risk in this document. `[DERIVED]`

| Function | Required control |
|---|---|
| `setSpin`, `setVault`, `setOracle` | ≥ 48 h timelock + multisig, events on schedule and execute |
| `revealTimeout` | bounded `[1 h, 48 h]` in code, timelocked |
| `MAX_WIN_MULTIPLIER` | make it settable (§5.3 is the highest-leverage lever) but timelocked, and **new value applies only to bets placed after it takes effect** |
| `balanceRisk` / φ | settable within `[0.01, 0.25]`, timelocked upward, instant downward (tightening is always safe) |
| `sweepToVault` | remove; automate per §13.4 |
| emergency pause | multisig, blocks `placeBet` only — never blocks `settle`, `refund` or `withdraw` |

The asymmetry in the φ row is the general rule: **controls that reduce risk may act instantly;
controls that increase it must be timelocked.**

---

## 14. Assessment of `SLOT 1/onchain`

Files read: `contracts/SlotSpin.sol`, `contracts/SlotVault.sol`, `src/provableRng.ts`,
`INTEGRATION.md`, `README.md`.

The architecture is sound — commit–reveal, an engine-agnostic settlement contract, an LP vault,
a hard cap check, a refund path. Nothing needs to be thrown away. But **there is no solvency
layer at all**: no max bet, no liability accounting, no vault headroom check. The contract will
accept a bet it cannot pay.

### 14.1 Defect table

Severity: **C** = funds at risk / game-breaking · **H** = exploitable for material EV ·
**M** = operational or economic defect · **L** = hygiene.

| # | Sev | File:line | Defect | Consequence | Fix |
|---|---|---|---|---|---|
| **S-1** | **C** | `SlotSpin.sol:144` | Cap is `b.amount × 10 000`, i.e. denominated in `msg.value` | A `BUY4` round (200× base stake) may pay **2 000 000× base stake**; `BUY3` 1 040 000×; `BOOST` 30 000× | denominate in base stake: `baseStake = msg.value / costMul[mode]; cap = baseStake * W` (§5.4) |
| **S-2** | **C** | `SlotSpin.sol:96` | No `outstandingLiability`; no headroom check | `k` concurrent bets jointly exceed the vault → the last winner cannot be paid and the bet bricks | reserve at `placeBet`, release at settle/refund (§6.2) |
| **S-3** | **C** | `SlotSpin.sol:105` | `require(msg.value > 0)` is the only bet-size check | Any player can bet an amount whose max win exceeds the entire vault | `maxBet(mode)` view + require (§6.2) |
| **S-4** | **C** | `SlotSpin.sol:128,165` | Oracle may abandon a round; `refund` returns the stake | **Player RTP 95.95% → 18.2%** (§12.1) | max-win payout on timeout (§12.4) |
| **S-5** | **C** | `SlotSpin.sol:155` | `require(ok, "payout failed")` — push payment | Reverting `receive` converts sub-stake wins into refunds; **player RTP → 157.8%** (§12.2) | pull payments (§12.2) |
| **S-6** | **C** | `provableRng.ts:8`, `SlotSpin.sol:109` | `betId` (assigned at mine time) enters `deriveSeed` | Oracle grinds outcomes by inserting bets; **RTP → 12.0% at k=2** (§12.3) | `seed = keccak(serverSeed ‖ clientSeed)`; drop the nonce |
| **S-7** | **H** | `SlotSpin.sol:152` | Payout sourced from `address(this).balance`, which includes pending stakes | Player A's win consumes Player B's stake; B's `refund` reverts | `playerEscrow` segregation (§13.2) |
| **S-8** | **H** | `SlotSpin.sol:107` | `s.used = true` — one committed seed per bet, player-selected | 3 tx/spin (~252 500 gas), seed-inventory grief, seed-ID race (§12.5) | hash chain indexed by `betId` (§12.5) |
| **S-9** | **H** | `SlotSpin.sol:153` | `vault.fund` reverts on shortfall → `settle` reverts forever | The winning bet is permanently stuck; the player can only refund the stake | `fundUpTo` + deficit IOU (§13.3) |
| **S-10** | **M** | `SlotSpin.sol:13` | `MAX_WIN_MULTIPLIER` is `constant` | The single highest-leverage risk lever (§5.3) requires a redeploy | timelocked setter, applies to future bets only (§13.7) |
| **S-11** | **M** | `SlotSpin.sol:178` | `sweepToVault` manual, `onlyOwner`, unbounded | Vault NAV stale → `maxBet` too tight, LP shares mispriced; owner can also sweep player escrow | automate per §13.4, bound by `_payoutSource()` |
| **S-12** | **L** | `SlotSpin.sol:57` | `resultHash` is emitted but never verified or committed against anything on-chain | "Provably fair" is off-chain replay + trust; no dispute path exists | optimistic settlement: challenge window + on-chain replay (§14.3) |
| **V-1** | **C** | `SlotVault.sol:25` | `setSpin` has no timelock | Owner sets `spin` to an attacker and calls `fund(balance)` — **one-tx drain of the whole vault** | 48 h timelock + multisig (§13.7) |
| **V-2** | **H** | `SlotVault.sol:40` | `withdrawLP` is instant, unbounded, and prices on `address(this).balance` | LP free option on every pending round (§10.2); NAV ignores `outstandingLiability`, `totalDeficit` and un-swept float | exit queue (§10.3) + correct `assetsUnderManagement` |
| **V-3** | **H** | `SlotVault.sol:34,61` | First-deposit share inflation: mint 1 wei, donate via `receive()` | Second depositor's shares round to zero | OZ ERC-4626 virtual offset, or a dead seed deposit at deploy |
| **V-4** | **M** | `SlotSpin.sol:73` | `revealTimeout` settable with no bounds | Owner sets it to 100 years → refunds unreachable | bound `[1 h, 48 h]` in code |
| **V-5** | **M** | `SlotVault.sol` | No circuit breakers, no high-water mark, no withdrawal-only mode | Nothing stops a drawdown from running to zero | §13.5, §13.6 |
| **V-6** | **L** | `SlotVault.sol` | Native-token only | LP NAV swings with ETH; LPs cannot size risk in the unit they think in | stablecoin vault, or per-token `balanceRisk` like BetSwirl `[OFFICIAL]` |

Reviewed and found **not** to be defects, to avoid churn: `withdrawLP` reentrancy is safe (CEI
followed, and `CALL` debits balance before the callee runs, so a reentrant redemption prices
correctly); `settle`'s external call is after the status update; the `INTEGRATION.md` claim that
the engine already caps `totalX` at `MAX_WIN_X` is correct **for `BASE` mode only** — it is
exactly what S-1 breaks for the other three modes.

### 14.2 `INTEGRATION.md` — the cap-reconciliation claim is wrong

> "`SlotSpin.MAX_WIN_MULTIPLIER = 10_000` entspricht exakt unserem `CONFIG.MAX_WIN_X = 10000`.
> … daher gilt immer `payout ≤ amount × 10_000` — der Contract-Cap wird nie verletzt. Kein
> Eingriff nötig."

The engine caps `totalX` at 10 000 × **base stake**. The contract caps at 10 000 × **`msg.value`**.
For `BASE` these coincide; for `BOOST`/`BUY3`/`BUY4` they differ by 3×/104×/200×. The contract
check is therefore not redundant with the engine's — it is 200× looser, and it is the *only*
check that would catch a compromised oracle. "Kein Eingriff nötig" is the single most dangerous
sentence in the file. `[DERIVED]`

### 14.3 What to build, in order

1. **`maxBet(mode)` + `outstandingLiability` + base-stake denomination.** S-1, S-2, S-3 together.
   Nothing else matters until the contract cannot accept an unpayable bet.
2. **Pull payments.** S-5. One mapping, kills a 157.8%-RTP exploit.
3. **Seed derivation without `betId`; hash-chain seeds.** S-6, S-8.
4. **Max-win payout on reveal timeout.** S-4.
5. **Timelock + bounds on all admin functions.** V-1, V-4.
6. **LP exit queue + correct NAV.** V-2, V-3.
7. **Circuit breakers + high-water mark.** V-5.
8. **Optimistic settlement with an on-chain replay dispute path.** S-12. Cost estimate: a base
   spin replays in ~30 000–50 000 gas (25 weighted picks over 9 symbols + ways evaluation), a
   15-spin feature in ~500 000, a 400-spin feature in ~13 M — affordable on Base as a *dispute*
   path, not as the default. `[DERIVED]`

Items 1–5 are prerequisites for deploying with real money. Items 6–8 are prerequisites for taking
outside LP capital.

---

## BUILD PARAMETERS

```json
{
  "gameConstants": {
    "rtp": 0.9595,
    "houseEdge": 0.0405,
    "sdPerSpin": 17.73,
    "variancePerSpin": 314.353,
    "cvPerSpin": 18.48,
    "skewnessPlayerReturn": 45.1,
    "skewnessHouseProfit": -45.1,
    "maxWinMultiplier": 10000,
    "maxObservedIn50MSpins": 7702,
    "hitRate": 0.8003,
    "deadSpinRate": 0.1997,
    "pWinBelow1x": 0.7519,
    "pWinAtLeast1x": 0.0484
  },
  "lossModel9Point": [
    { "bucket": "0x",        "p": 0.19970,  "mean": 0.0     },
    { "bucket": "0-1x",      "p": 0.75190,  "mean": 0.1780  },
    { "bucket": "1-5x",      "p": 0.03890,  "mean": 1.8845  },
    { "bucket": "5-20x",     "p": 0.00360,  "mean": 9.7017  },
    { "bucket": "20-50x",    "p": 0.00240,  "mean": 32.583  },
    { "bucket": "50-100x",   "p": 0.00160,  "mean": 70.883  },
    { "bucket": "100-500x",  "p": 0.00170,  "mean": 203.02  },
    { "bucket": "500-1000x", "p": 0.00015,  "mean": 685.09  },
    { "bucket": "1000x+",    "p": 0.00005,  "mean": 1558.2  }
  ],
  "exceedance": {
    "1x": 4.84e-2, "5x": 9.5e-3, "20x": 5.9e-3, "50x": 3.5e-3, "100x": 1.9e-3,
    "500x": 2.0e-4, "1000x": 4.98e-5, "5000x": 1.05e-7, "10000x": 7.4e-9,
    "oneInNAtCap": 136000000
  },
  "tailFit": {
    "model": "pareto above 1000x",
    "alpha": 3.83,
    "K": 1.539e7,
    "localAlpha": { "20-50": 0.57, "50-100": 0.88, "100-500": 1.40, "500-1000": 2.01, "1000-7702": 3.83 },
    "note": "tail STEEPENS; variance is finite; Lundberg == diffusion"
  },
  "bonusFit": {
    "model": "lognormal",
    "mu": 3.8528,
    "sigma": 1.2232,
    "meanX": 99.55,
    "medianX": 47.12,
    "sdX": 185.3,
    "buyCostX": 104,
    "buyRtp": 0.9572,
    "cvPerUnitStaked": 1.86
  },
  "maxBetControl": {
    "formula": "b_max = min(phi*V/W, kappa*e*V/sigma2, 2*e*V/(sigma2*ln(1/eps)))",
    "bindingConstraint": "no-brick (phi)",
    "phiLaunch": 0.05,
    "phiMature": 0.10,
    "phiAggressiveCeiling": 0.25,
    "phiIndustryConservative": 0.02,
    "phiUnsafe": 1.00,
    "vaultMultipleAtLaunchPhi": 200000,
    "kappaKelly": 0.25,
    "epsRuinTarget": 0.001,
    "liabilityFormula": "b_max = phi*(V - outstandingLiability)/(W*costMul[mode])",
    "costMul": { "BASE": 1, "BOOST": 3, "BUY3": 100, "BUY4": 200 },
    "capDenomination": "base stake, NOT msg.value"
  },
  "vaultSizing": {
    "vaultMultiples": {
      "noBrick_phi_0_02": 500000,
      "noBrick_phi_0_05": 200000,
      "noBrick_phi_0_10": 100000,
      "noBrick_phi_0_25": 40000,
      "fullKelly": 7762,
      "quarterKelly": 31049,
      "ruin_1pct": 17871,
      "ruin_0_1pct": 26806,
      "ruin_0_01pct": 35741
    },
    "weeklyHorizonAddOnInBets": 17481,
    "vaultForMaxBet100_W10000_phi0_05": 20000000,
    "vaultForMaxBet100_W5000_phi0_05": 10000000,
    "vaultForMaxBet20_W10000_phi0_05": 4000000,
    "diffusionValidWhen": "V/b > 3*W"
  },
  "ruinAndDrawdown": {
    "ruinFormula": "psi = exp(-2*e*n/sigma2), n = V/b",
    "expectedMaxDrawdownInBets": 3881,
    "lundbergR": 2.9e-4,
    "diffusionR": 2.58e-4,
    "fixedFractionFormula": "P(fall to fraction q) = q^(2e/(f*sigma2) - 1)",
    "pHalveAtPhi0_05": 6.4e-16,
    "pHalveAtPhi0_25": 0.0016,
    "pHalveAtPhi1_00": 0.335,
    "pEmptyWithinOneYearAtPhi1_00": 0.24
  },
  "capReduction": {
    "rtpCostPp": { "5000x": 0.018, "3000x": 0.088, "2000x": 0.283, "1000x": 1.05 },
    "vaultMultiplier": { "5000x": 0.5, "3000x": 0.3, "2000x": 0.2, "1000x": 0.1 },
    "spinsTruncatedPer50M_at5000x": 5,
    "recommendation": "cut W to 5000 unless the feature is reworked to be multiplicative"
  },
  "houseProfitStatistics": {
    "spinsForEdge95pctConfident": 518600,
    "spinsForEdge99pctConfident": 1037200,
    "spinsUntilMeanExceedsSD": 191600,
    "spinsUntilCLTValid": 203400,
    "buysForEdge95pctConfident": 4690,
    "volumeInvariantBaseStakeUnits": 500000,
    "pHouseAheadMonteCarlo": { "100": 0.772, "1000": 0.651, "10000": 0.633, "100000": 0.791, "1000000": 0.989 },
    "pHouseAheadNormal":     { "100": 0.509, "1000": 0.529, "10000": 0.590, "100000": 0.765, "1000000": 0.9888 },
    "worstHorizonForHouseSpins": 10000,
    "dailyVaR": {
      "spins": 100000, "allAtMaxBet": true,
      "meanBets": 4050, "medianBets": 4183,
      "p5Bets": -5400, "p1Bets": -9580, "p01Bets": -13785,
      "p1PctOfVaultAtPhi0_05": -0.0479,
      "cornishFisher": "q = N*e*b + sigma*sqrt(N*E[b^2])*(z + (z^2-1)*gamma_N/6)"
    }
  },
  "gas": {
    "ethUsdAssumed": 3000,
    "perRoundGasCurrent": 252500,
    "perRoundGasOptimised": 120000,
    "breakdown": { "commitServerSeed": 68000, "placeBet": 94500, "settle": 90000, "refund": 40000 },
    "housePaidGas": 158000,
    "playerPaidGas": 94500,
    "costPerRoundUsd": { "base": 0.0053, "baseCongested": 0.0394, "arbitrumOne": 0.081, "ethL1_0_139gwei": 0.105, "ethL1_10gwei": 7.58 },
    "gasPriceGwei": { "base": 0.005, "arbitrumOne": 0.10, "ethL1": 0.139 },
    "minBetUsd": { "base": 0.40, "baseCongested": 2.92, "arbitrumOne": 6.00, "ethL1_10gwei": 568 },
    "minBetFormula": "max(G_player/0.005, G_house/(theta*e)), theta = 0.25",
    "ladderFormula": "rho = theta*e*phi*V/(G*W)",
    "minViableVaultFormula": "V_min = rho*b_min*W/phi",
    "minViableVaultBase_rho50_W10000_phi0_05": 4000000,
    "batchFactorForVault250k_rho50": 16,
    "onChainReplayGas": { "baseSpin": 40000, "feature15Spins": 500000, "feature400Spins": 13000000 }
  },
  "exploitRtp": {
    "honest": 0.9595,
    "oracleAbort": 0.1822,
    "playerAbortRevertingReceive": 1.5776,
    "betIdGrinding_k2": 0.1205,
    "betIdGrinding_k3": 0.0915
  },
  "circuitBreakers": {
    "dailyLossTriggerPct": 0.03,
    "phiUnderStress": 0.025,
    "withdrawalOnlyDrawdownPct": 0.10,
    "expectedTriggersPerYearAt100kSpins": 7,
    "source": "WINR Protocol bankroll, [OFFICIAL]"
  },
  "lpTerms": {
    "exitQueueDelayFormula": "max(revealTimeout + slack, 191600/spinsPerDay)",
    "exitDelayDays": { "1000spinsPerDay": 192, "10000": 19.2, "100000": 1.9, "1000000": 0.19 },
    "highWaterMarkRule": "no fee or revenue share below HWM share price",
    "aprFormula": "(365*spinsPerDay*(e*avgBet - G_house))/V",
    "requiredVolumeFor40pctApr_V20M_avgBet10": 54100
  },
  "industryReference": {
    "betswirl": { "formula": "maxBet = balance*balanceRisk/multiplier", "maxPayout": "balance*balanceRisk", "source": "[OFFICIAL]" },
    "winr": { "maxPayoutPctOfBankroll": 0.02, "stressedPct": 0.01, "withdrawalOnlyDrawdown": 0.10, "source": "[OFFICIAL]" }
  },
  "buildOrder": [
    "maxBet(mode) + outstandingLiability + base-stake denomination",
    "pull payments",
    "seed derivation without betId; hash-chain seeds",
    "max-win payout on reveal timeout",
    "timelock + bounds on admin",
    "LP exit queue + correct NAV",
    "circuit breakers + high-water mark",
    "optimistic settlement with on-chain replay dispute"
  ]
}
```

## GAPS

- **ETH at $3 000 is an assumption**, not a measurement. Every USD figure in §11 scales linearly
  with it and with the gas price. Re-run the table at deploy time; the *formulas* are the
  deliverable, not the dollar amounts.
- **`E[b²]` is unknown.** Daily VaR (§4.2) is tabulated for the worst case, all volume at max bet.
  The real bet-size distribution from a live game would tighten it substantially, and nothing in
  our data constrains it. First week of production data fixes this.
- **The α = 3.83 tail fit rests on two statistics** — 2 490 spins ≥ 1000× and a single observed
  maximum of 7702×. The 5000× and 10 000× exceedance probabilities, and therefore the entire
  §5.3 cap-reduction table, inherit that fit's error. A 500 M-spin run targeting only the ≥1000×
  stratum would pin it properly; importance sampling would do it faster.
- **The 9-point loss model captures 86.5% of the measured variance.** Every ruin, Kelly and
  drawdown number computed from it is therefore mildly optimistic. Rebuild it with the top decade
  split into three bins and re-run §3.2 and §7.2 before committing φ.
- **Kelly is computed against per-spin outcomes, but rounds are not independent** — a free-spins
  feature is one correlated block of 15.3 spins. The effective per-*round* variance is higher than
  `σ²` and the correct Kelly denominator is the variance of the whole feature outcome, not of a
  spin. This makes the Kelly bound tighter than stated. It does not change the conclusion (§1's
  no-brick bound still binds) but the numbers in §7.2 are optimistic.
- **Gas figures are derived from opcode costs, not measured.** No contract has been deployed
  (`INTEGRATION.md`: "Es ist nichts deployed"). Deploy to Base Sepolia, run 1 000 rounds, and
  replace §11.1 with measured `gasUsed` before believing the min-bet table.
- **No dispute mechanism is specified in enough detail to build.** §14.3 item 8 sketches
  optimistic settlement with on-chain replay; the challenge-window length, bond size and the
  exact on-chain re-implementation of `math.js` are all unspecified. That is a full sub-project.
- **Regulatory bankroll requirements are absent.** GLI-11 and the equivalent test-lab standards
  cover RNG, payout tables and max-win disclosure, but none of the material found addresses a
  smart-contract vault's solvency obligations. Whether a licensed jurisdiction would accept an
  on-chain vault as a segregated player-funds arrangement at all is unresolved and is a legal
  question, not a math one.
- **The interaction with `01-…-shaping.md`'s recommended rework is untested.** Converting the
  free-spins multiplier from additive to multiplicative would lower α, raise `σ`, and invalidate
  §5.3 entirely. Re-run this whole document against the reworked distribution before sizing
  anything.
- **ERC-20/stablecoin vault accounting is not covered.** Everything here assumes a single
  native-token denomination. A multi-token vault needs per-token `balanceRisk` (BetSwirl's
  approach) and a cross-token exposure rule that is not derived here.
