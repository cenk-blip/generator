# Optimisation and RTP allocation — computing the distribution instead of guessing it

Hand-tuning a slot is: change a symbol weight, run 10 M spins, look at RTP, repeat. That loop is
minutes per iteration and it has no notion of *which* knob to turn. This document replaces it
with the loop studios actually use: **enumerate outcomes once, then solve for the weights.**
Weight-solving is a convex problem with an exact answer in milliseconds. Only the parts that
cannot be reduced to a weight vector need a search algorithm.

Confidence tags: `[IDENTITY]` mathematically necessary · `[DERIVED]` computed here, arithmetic
shown · `[MEASURED]` from our simulator against `src/math.js` · `[OFFICIAL]` from a regulator
standard, SDK source or published spec · `[ESTIMATE]` informed judgement.

Read `01-volatility-and-distribution-shaping.md` first. This document takes its measured target
profile as the input and turns it into a constraint set.

---

## 1. The two-level structure — and why level 2 is where the leverage is

Every slot math model factors into two layers. Confusing them is the reason hand-tuning is slow.

| | **Level 1 — the generator** | **Level 2 — the selector** |
|---|---|---|
| Decision variables | symbol weights, reel strips, paytable, multiplier rules, trigger tables, retrigger rules | the probability (or integer weight) attached to each already-enumerated outcome |
| Dimension | 10–200 | 10³–10⁷ |
| Objective landscape | non-linear, non-convex, discrete, expensive (needs simulation to evaluate) | **linear in the decision variables** |
| Cost per evaluation | 10⁶–10⁸ spins | one dot product |
| Right tool | simulated annealing, differential evolution, CMA-ES, VNS | linear program / convex program, solved exactly |

The load-bearing fact:

> **RTP, hit rate, every bucket frequency, every bucket RTP share, and the second moment are all
> LINEAR functions of the outcome probability vector.** `[IDENTITY]`

Let outcome *i* have payout `xᵢ` (in units of bet) and probability `pᵢ`.

```
RTP        = Σ pᵢ xᵢ                                  linear in p
hit rate   = Σ pᵢ · 1[xᵢ > 0]                         linear in p
bucket freq= Σ_{i∈B_k} pᵢ                             linear in p
bucket RTP = Σ_{i∈B_k} pᵢ xᵢ                          linear in p
2nd moment = Σ pᵢ xᵢ²                                 linear in p
variance   = Σ pᵢ xᵢ²  −  (Σ pᵢ xᵢ)²                  quadratic, but see below
```

Variance looks quadratic, but if RTP is pinned by an equality constraint at `R`, then
`Var = M₂ − R²` with `R` a constant — so **constraining variance is constraining M₂, which is
linear.** `[IDENTITY]` This is the single most useful trick in the document: it turns "hit RTP,
hit hit-rate, hit volatility" from a search problem into a linear feasibility problem.

Skewness and kurtosis are also linear in `p` once the lower moments are pinned (`M₃`, `M₄` are
linear functionals). So is `P(win ≥ T)` for any threshold. So is max-win reachability. Practically
everything a math report contains is a linear functional of `p`.

**Consequence for how you work:** push as much of the model as possible down into level 2. The
Stake Engine math SDK is a machine built entirely around this idea — it simulates rounds with
weight 1, records them, and then only ever changes the weights (§4).

---

## 2. The problem stated formally

### 2.1 Decision variables

Given an enumerated outcome set `{1..N}` with known payouts `x ∈ ℝ^N_{≥0}` (produced by
simulating the level-1 generator), choose `p ∈ ℝ^N` — or integer weights `w ∈ ℤ^N_{≥0}` with
`pᵢ = wᵢ / Σⱼ wⱼ`.

Integer weights matter in practice: certification labs and RGS lookup tables want exact rational
probabilities, not floats. Solve in `p`, then round to `wᵢ = round(pᵢ · Wtotal)` with
`Wtotal ≈ 10⁹`–`10¹²` and repair the RTP drift by adjusting one high-frequency, low-payout row.
`[ESTIMATE]`

### 2.2 The canonical constraint set

```
find   p ∈ ℝ^N

s.t.   (C0)  Σ pᵢ = 1,                       pᵢ ≥ 0                 normalisation
       (C1)  Σ pᵢ xᵢ                  = R*                          target RTP
       (C2)  Σ pᵢ 1[xᵢ>0]             ∈ [h_lo, h_hi]                hit rate band
       (C3)  Σ pᵢ xᵢ²                 ∈ [M₂_lo, M₂_hi]              volatility band
       (C4)  Σ_{i∈B_k} pᵢ xᵢ          = s_k · R*      ∀k            per-bucket RTP share
       (C5)  Σ_{i∈B_k} pᵢ             ∈ [f_k_lo, f_k_hi] ∀k         per-bucket frequency
       (C6)  Σ_{i: xᵢ ≥ αX_cap} pᵢ    ≥ ε                           max-win reachability
       (C7)  Σ pᵢ xᵢ 1[i ∈ base]      = R*_base                     base/feature RTP split
       (C8)  L_i ≤ pᵢ ≤ U_i           ∀i                            per-outcome box
```

Every one of C1–C7 is linear. C8 keeps the solver from putting absurd mass on one lucky
simulated round — without it, LPs love degenerate two-point solutions.

### 2.3 Picking the constants

| Constant | How to set it | Our value |
|---|---|---|
| `R*` | licence / operator requirement | 0.96 |
| `h_lo, h_hi` | volatility class band, doc 01 §1 | 0.22–0.26 base |
| `M₂_lo` | from a target SD: `M₂_lo = SD²_target + R*²` | — |
| `s_k` | the RTP-share row of the target bucket table | §7 |
| `α` | fraction of cap counted as "reaching" it | 0.90 `[ESTIMATE]` |
| `ε` | `target_cap_hits / lifetime_spins` | §2.5 |

### 2.4 The feasibility envelope — check before you solve

Three closed-form bounds tell you whether a target quadruple `(R, h, SD, X_cap)` is achievable
*at all*, before writing any reel code.

**Mean win per hit is forced.** `[IDENTITY]`

```
E[win | win > 0]  =  R / h
```

If your volatility class says "avg win per hit 1.5–2.5×" and you also demand `R = 0.96, h = 0.24`,
you are asking for `0.96/0.24 = 4.00×`. Infeasible by inspection, no solver required. `[DERIVED]`

**Minimum SD** — attained when every winning spin pays exactly `R/h`: `[IDENTITY]`

```
M₂_min = h · (R/h)² = R²/h
SD_min = R · √(1/h − 1)
```

**Maximum SD** — attained when all RTP is concentrated at the cap, `p(X_cap) = R/X_cap`:
`[IDENTITY]`

```
M₂_max = R · X_cap
SD_max = √( R · (X_cap − R) )
```

Note `SD_max` does **not** depend on hit rate. Volatility is a tail property; hit rate is a body
property. They are nearly orthogonal controls.

Worked, our game: `[DERIVED]`

| Profile | R | h | X_cap | SD_min | SD_max | R/h |
|---|---|---|---|---|---|---|
| Current, measured | 0.9595 | 0.8003 | 10 000 | 0.479 | 97.95 | 1.199× |
| Doc-01 target | 0.96 | 0.24 | 10 000 | 1.708 | 97.97 | 4.000× |
| Same, 5 000× cap | 0.96 | 0.24 | 5 000 | 1.708 | 69.28 | 4.000× |
| Nolimit-class | 0.96 | 0.20 | 25 000 | 1.920 | 154.92 | 4.800× |

Our measured SD is 17.73× — 18% of the way from floor to ceiling on a 10 000× cap. There is a
lot of headroom, and the cap is not the binding constraint. `[DERIVED]`

### 2.5 Max-win reachability as a real constraint

"The cap must be reachable" becomes a number once you decide how many times, across the game's
commercial life, a player should hit it.

```
ε_min  =  target_lifetime_cap_hits  /  lifetime_spins
```
`[IDENTITY]`

A mid-tier release doing 2 × 10⁸ spins/year over 3 years is 6 × 10⁸ spins. Wanting ~20 cap hits
over that life (enough for the clips to exist, rare enough to be legendary):

```
ε_min = 20 / 6×10⁸ = 3.3 × 10⁻⁸    → 1 in 30 000 000 spins
```
`[DERIVED]`

Our measured `P(win ≥ 10 000×) = 0` in 5 × 10⁷ spins, with a highest-ever of 9 104× in 500 000
bought features. `[MEASURED]` So `ε ≲ 2 × 10⁻⁸` — right at the boundary. It is not decorative,
but it will produce roughly a dozen hits in the game's life, not zero and not many.

Add the doc-01 reachability rule as a second, softer constraint:

```
(C6b)   2 ≤ X_cap / q₀.₉₉₉₉(win | feature)  ≤ 3
```
Ours: 10 000 / 3 713 = 2.69. `[MEASURED]` Passes.

---

## 3. Solving level 2 — three formulations, in increasing order of usefulness

### 3.1 Pure LP (simplex / HiGHS)

Feed C0–C8 to any LP solver with a trivial objective. It works, and it will hand you a **vertex**
solution: at most `K` outcomes with non-trivial probability, where `K` is the number of active
constraints. That is a game where 6 outcomes carry all the mass. Do not ship a vertex.

Pure LP earns its keep for two things:

1. **Extremal questions.** "Given RTP 96%, hit 24%, and bucket bounds within 0.25×–4× of today,
   what is the *most* frequent I can make 1000×+?" Set `objective = max p_{1000x+}`.

   Run against our measured bucket table, bounds `[0.25q, 4q]`: `[DERIVED]`

   ```
   P(1000×+) = 2.00 × 10⁻⁴  =  1 in 5 000 spins      (today: 1 in 20 000)
   resulting SD lower bound = 28.17×                 (today: 16.49×)
   ```

   A 4× improvement in the headline tail statistic is available *without changing RTP or hit rate*
   and without exceeding a 4× move on any bucket. That number is the business case for doing this
   at all.

2. **Infeasibility diagnosis.** Phase-1 LP with an explicit slack on every constraint:

```
min  Σ_k (u_k + v_k)
s.t. A_k p − u_k + v_k = b_k     ∀ constraints k
     u, v ≥ 0,  C0, C8
```

   Any constraint with `u_k + v_k > 0` at the optimum is one the target set cannot satisfy, and
   the magnitude tells you by how much. Print that table before you argue with anyone about
   whether a spec is achievable.

### 3.2 Minimum-KL reweighting — the one to actually use `[OFFICIAL: standard I-projection]`

The natural objective is: *stay as close as possible to the distribution the generator already
produces*, subject to the constraints. Measured with KL divergence against the empirical
simulation frequencies `q`, this is a strictly convex problem with a **closed-form solution
family** and a dual of dimension `K` (number of constraints), not `N`.

```
minimise   D(p ‖ q) = Σ pᵢ ln(pᵢ / qᵢ)
s.t.       Σ pᵢ = 1,   Σ pᵢ g_k(i) = c_k   for k = 1..K
```

where `g_k` is the *k*-th constraint functional (`g₁(i) = xᵢ` for RTP, `g₂(i) = 1[xᵢ>0]` for hit
rate, `g₃(i) = xᵢ²` for M₂, indicator functions for buckets…).

Solution: `[IDENTITY]`

```
pᵢ(λ) = qᵢ · exp( Σ_k λ_k g_k(i) )  /  Z(λ)
Z(λ)  = Σⱼ qⱼ · exp( Σ_k λ_k g_k(j) )
```

An **exponential tilt of the empirical distribution.** Find `λ` by maximising the concave dual

```
Ψ(λ) = Σ_k λ_k c_k − ln Z(λ)
∇Ψ    = c − E_{p(λ)}[g]                    K-vector
∇²Ψ   = − Cov_{p(λ)}(g)                    K×K, negative definite
```

Newton: `λ ← λ + Cov⁻¹ (c − E[g])`. Converges in 5–15 iterations for K ≤ 20. `[DERIVED]`

Three properties that make this the right default:

- Never produces zero probabilities, so no outcome is silently deleted.
- Weight depends on the outcome **only through the constraint functionals** — two rounds with
  the same payout always get the same weight. That is exactly the invariance a certifier wants,
  and it is exactly the parameterisation the Stake optimiser uses (§4.3).
- It is the same mathematics as exponential-tilt importance sampling (§6). One implementation
  serves both.

### 3.3 Runnable: min-KL RTP allocator

```python
import numpy as np

def kl_allocate(q, G, c, iters=60, tol=1e-12, ridge=1e-12):
    """
    Minimum-KL reweighting of an enumerated outcome set.

    q : (N,)   prior probabilities  (empirical frequencies from the unweighted sim;
               for a Stake-style LUT with all weights 1, q = 1/N)
    G : (K,N)  constraint functionals. Row k is g_k(i) evaluated on every outcome.
               RTP row      -> x
               hit-rate row -> (x > 0)
               M2 row       -> x**2
               bucket rows  -> (x in bucket) or x*(x in bucket)
    c : (K,)   target values for those functionals.
    returns p (N,), lam (K,)

    Normalisation (sum p = 1) is handled implicitly by Z; do NOT put it in G.
    """
    q   = np.asarray(q, float); q = q / q.sum()
    G   = np.asarray(G, float); c = np.asarray(c, float)
    K   = G.shape[0]
    lam = np.zeros(K)
    # scale rows so Newton is well conditioned (x**2 rows are ~10^6 x the hit-rate row)
    sc  = np.maximum(np.abs(G).max(axis=1), 1e-300)
    Gs, cs = G / sc[:, None], c / sc

    for _ in range(iters):
        t   = Gs.T @ lam
        t  -= t.max()                       # log-sum-exp stabilisation
        z   = q * np.exp(t)
        p   = z / z.sum()
        Ep  = Gs @ p
        r   = cs - Ep                       # gradient of the dual
        if np.abs(r).max() < tol:
            break
        Gc  = Gs - Ep[:, None]              # centred
        H   = (Gc * p) @ Gc.T               # Cov_p(g), K x K
        H  += ridge * np.eye(K) * max(1.0, np.trace(H) / K)
        step = np.linalg.solve(H, r)
        # damped Newton: never let the tilt exponent move more than ~2 nats in one step
        m = np.abs(Gs.T @ step).max()
        if m > 2.0:
            step *= 2.0 / m
        lam += step

    t = Gs.T @ lam; t -= t.max()
    p = q * np.exp(t); p /= p.sum()
    return p, lam / sc


def to_integer_weights(p, total=10**12):
    """Largest-remainder rounding, then repair RTP drift on the highest-freq row."""
    raw  = p * total
    w    = np.floor(raw).astype(np.int64)
    rem  = raw - w
    short = total - w.sum()
    if short > 0:
        w[np.argsort(-rem)[:short]] += 1
    return w
```

Cost: `O(K²N)` per iteration. `N = 10⁷`, `K = 12` → about 1.4 GFLOP per Newton step, under a
second in NumPy. Compare to one 10 M-spin re-simulation. `[DERIVED]`

### 3.4 Verified on our game

Prior `q` = the measured 9-bucket distribution. Constraints: RTP = 0.96, hit rate = 0.24.
Two duals. Result: `[DERIVED]` — run in `scipy`, dual gradient converged to 9.7 × 10⁻⁹

```
λ_rtp = +0.002024      (tilt on payout:      weight ×= e^{0.002024·x})
λ_hit = −2.545011      (flat penalty on any winning outcome: ×= 0.0785)
```

| Bucket | E[x \| bucket] `[DERIVED]` | q (measured) | p (min-KL) | ratio |
|---|---|---|---|---|
| 0× | 0 | 19.9700% | **76.0000%** | 3.81 |
| 0–1× | 0.1780 | 75.1900% | 22.4630% | 0.299 |
| 1–5× | 1.8845 | 3.8900% | 1.1662% | 0.300 |
| 5–20× | 9.7016 | 0.3600% | 0.10964% | 0.305 |
| 20–50× | 32.5830 | 0.2400% | 0.07656% | 0.319 |
| 50–100× | 70.8831 | 0.1600% | 0.05515% | 0.345 |
| 100–500× | 203.0189 | 0.1700% | 0.07657% | 0.450 |
| 500–1000× | 685.0830 | 0.01500% | 0.017925% | **1.195** |
| 1000×+ | 1558.2280 | 0.00500% | 0.034983% | **6.997** |

```
RTP  0.960000     hit rate 0.240000     SD (lower bound) 31.11×     D(p‖q) = 0.7276 nats
```

**Read that result.** Nobody asked for a bigger tail. The only inputs were "RTP 96%, hit rate 24%".
The minimum-distortion way to remove three quarters of the winning spins while holding RTP is to
multiply the 1000×+ frequency by **7.0** and lift the SD floor from 16.49× to 31.11×.

That is doc 01's entire prescription, derived rather than argued.

Compare against a hand-built target hitting the *same* RTP and hit rate by stuffing the 1–5×
bucket instead: `[DERIVED]`

| | min-KL | hand-tuned "make hits feel like hits" |
|---|---|---|
| f(1–5×) | 1.17% | 13.58% |
| f(1000×+) | 0.0350% | 0.0055% |
| SD lower bound | **31.11×** | 16.84× |

Identical RTP, identical hit rate, and a game that is nearly twice as volatile. **The LP is
massively underdetermined — 9 buckets, 3 constraints, 6 free dimensions — so the objective you
pick decides what kind of product you get.** Hand-tuning silently picks "spread it evenly", which
is the flattest game the constraints permit.

### 3.5 Deriving the conditional bucket means (and a check on the accounting)

The `E[x | bucket]` column above is not measured, it is recovered from the two measured rows:
`[DERIVED]`

```
E[x | B_k]  =  share_k × RTP_total  /  f_k
```

e.g. `0–1× bucket: 0.1395 × 0.9595 / 0.7519 = 0.1780×`

Every recovered mean lands strictly inside its own bucket — 0.178 ∈ (0,1), 1.8845 ∈ (1,5),
9.70 ∈ (5,20), … 1558 ∈ (1000,∞). That is a nine-way consistency check that passes, and it proves
the shares in doc 01 are shares of **total** RTP (0.9595), not base RTP. The table labelled
"base-game bucket distribution" is therefore the **per-spin all-outcome distribution** with
feature payouts attributed to the triggering spin. `Σ f = 1.00000`, `Σ f·μ = 0.9595`. Note this
when writing constraints — C7 (the base/feature split) needs a different, un-merged table.

Two more facts fall out:

- The average payout inside the 0–1× bucket is **0.178× stake**. Three quarters of all spins pay
  about 18 cents on the dollar. `[DERIVED]`
- Jensen on the bucket means gives `M₂ ≥ 272.96`, i.e. `SD ≥ 16.494×`. Measured SD is 17.73×
  (`M₂ = 315.27`). So **86.5% of total variance is explained by the bucket means alone**;
  within-bucket spread contributes 13.5%. `[DERIVED]`

That last number justifies the whole method: a nine-dimensional bucket vector is a sufficient
control surface for volatility. You do not need to optimise over 10⁷ outcomes to control SD — you
need to optimise over nine bucket masses and let level 1 realise them.

---

## 4. The Stake Engine math SDK optimiser

`[OFFICIAL]` — read from `github.com/StakeEngine/math-sdk`, `main` branch. Paths given are
repo-relative. Do not copy game code from `games/`; the machinery below is the SDK itself.

### 4.1 Architecture: books + lookup table

The SDK is a pure level-2 machine.

```
game logic (Python)  ──simulate──▶  books_<mode>.jsonl        one JSON record per round,
                                                              the complete replayable event list
                     ──record───▶  lookUpTable_<mode>_0.csv   simulation_id, weight, payout
```

`[OFFICIAL]` LUT columns are `Simulation:int, Weight:int, Payout:float`, and **all simulations
start with weight 1**. At runtime the RGS draws a row proportional to `Weight` and replays the
stored book. Therefore:

```
RTP_mode = Σᵢ wᵢ · xᵢ / Σᵢ wᵢ
```
`[IDENTITY]`

Two consequences a builder must internalise:

1. **You can hit any distribution exactly** — to the resolution of the integer weights. There is
   no simulate-check-adjust loop for RTP at all.
2. **You can only ever emit outcomes you simulated.** If no book in the set pays 10 000×, the cap
   is unreachable no matter what the weights say. Getting rare rounds *into* the book set is a
   separate problem, and it is solved by forcing (§4.2) — which is importance sampling with the
   correction deferred to the optimiser.

### 4.2 Driving the sampler: bet modes, distributions, criteria, quota

Each bet mode owns a list of `Distribution` objects. A distribution says *what kind of round to
generate* and *how many of the mode's simulations to spend on it*. `[OFFICIAL]`

```python
BetMode(
    name="base",
    cost=1.0,
    rtp=0.96,
    max_win=10000,
    auto_close_disabled=False,
    is_feature=True,
    is_buybonus=False,
    distributions=[
        Distribution(criteria="wincap",   quota=0.001, conditions={
            "reel_weights": {...}, "force_wincap": True, "force_freegame": True}),
        Distribution(criteria="freegame", quota=0.10,  conditions={
            "reel_weights": {...}, "force_wincap": False, "force_freegame": True}),
        Distribution(criteria="basegame", quota=0.889, conditions={
            "reel_weights": {...}, "force_wincap": False, "force_freegame": False}),
        Distribution(criteria="0",        quota=0.01,  win_criteria=0.0, conditions={...}),
    ],
)
```

- `quota` = fraction of the mode's simulation budget spent generating that criterion. It is a
  **sampling allocation, not a probability.** The realised probability is set later by the
  optimiser.
- `force_wincap` / `force_freegame` = repeat-until-satisfied generation. This is what puts
  1-in-30 000 000 rounds into a 10⁵-book set.
- `win_criteria` pins an exact payout for that stratum (e.g. exactly 0 for the dead-spin bucket).
- `reel_weights` lets a stratum use a different sampling distribution entirely.

**Set quotas by where you need resolution, not by target frequency.** A `wincap` stratum with
target probability 3 × 10⁻⁸ should still get a quota of ~10⁻³ so that a few hundred distinct
wincap books exist; the optimiser will crush the weight back down. Over-sampling costs nothing but
sim time, and under-sampling makes the tail a single repeated book — visible to players and to
certifiers. `[ESTIMATE]`

### 4.3 The optimiser itself — read from source

`[OFFICIAL]` — `optimization_program/src/main.rs` (1 635 lines), `setup.rs`, `exes.rs`. Rust,
`cargo build --release`. Config in `src/config/optimization_paramaters.py` and
`optimization_program/optimization_config.py`. Everything below is verbatim from the source, not
from the docs.

**Books are grouped by exact payout.** `sort_wins_by_parameter()` builds
`fence.win_dist: Map<payout, Vec<book_id>>` keyed on the f64 payout and ordered by it. So the
optimiser's decision variable is **one weight per distinct payout value**, not per book, and the
list is sorted ascending. Two books paying exactly 47.12× are indistinguishable to the optimiser.

**Weight parameterisation.** A mixture of `variables ∈ [5, max_trial_dist]` bumps over the payout
axis, evaluated at each distinct payout `x`:

```rust
weight = amps[n]
       * (1.0 + 20000.0
              * (1.0 / ((stds[n] * (2.0 * 3.14)).sqrt()))
              * (2.71_f64).powf(-0.5 * ((x - mus[n]) / stds[n]).powf(2.0)))
```

Three implementation facts that matter if you replicate it: `[OFFICIAL]`

- The normaliser is `1/√(σ · 6.28)`, **not** `1/(σ·√(2π))` — σ is *inside* the square root. The
  bump height therefore scales as `σ^(−1/2)`, not `σ^(−1)`. It is not a normalised Gaussian and
  the amplitude/width coupling is weaker than you would assume.
- The base is the literal `2.71`, not `e`. `ln(2.71) = 0.996949`, so the effective exponent is
  `−0.4985 z²` — equivalent to widening every σ by a factor 1.00153.
- `20000.0` is a fixed gain, so any bump within ~4σ of a payout completely dominates the flat
  `1.0` term. The `1.0` only sets a weight floor far from every bump.

Scaling factors are applied on top as triples in a flat `params` vector — `params[3k]` = win range
low, `params[3k+1]` = high, `params[3k+2]` = multiplier — gated by `apply_parms[k]`, the set of
mixture components the scaling applies to. This is `ConstructScaling`'s `win_range` /
`scale_factor` reaching the kernel.

Then a **per-payout deterministic jitter**:

```rust
random_num = rng.gen_range(-100..=100) as f64;            // StdRng::seed_from_u64(random_seeds[j])
random_weights_to_apply[j][i] = 1.0 + (random_num / 100.0) * random_weights[j];
weight *= random_weights_to_apply[j][i];
```

So weight is *not* purely a smooth function of payout: a seeded ±`random_weights[j]` multiplicative
roughness is layered on. It is reproducible given the seed, and it exists to stop the LUT from
looking like a smooth analytic curve.

Compared to the exponential tilt of §3.2: bumps buy **locality** (inflate 200–500× without
touching 1000×+), the tilt buys **exactness** and a closed-form dual. Use §3.3 when you need a
moment vector hit exactly; use the SDK's when you want to paint a shape.

**Search — the genetic algorithm.** `[OFFICIAL]`

| Stage | Source | What it does |
|---|---|---|
| Ancestors | `create_ancestors()` | draws random mixtures, computes RTP via `get_weights_no_weight_array()`, files each as a **pos_pig** (RTP > target) or **neg_pig** (RTP < target). Runs until it has `√num_pigs` of each. |
| Breeding | `breed_pigs()` → `combine_distributions()` | see below |
| Volatility gate | inside the fence loop | reject if `median > 0 && (avg_win/median ≤ min_m2m ‖ avg_win/median ≥ max_m2m)` |
| Score | `run_simulation()` | session-experience score, below |
| Select | `create_show_pigs()` | keep if `score != 0.0 && score >= best_score`; finalists sorted by `success_score` descending |

Random draws in `create_ancestors()`: `[OFFICIAL]`

```
variables (mixture size) ~ U{5 .. max_trial_dist}          default max_trial_dist = 15
amps[n]                  ~ U{1 .. 14}   (integers)
mus[n]                    placed relative to pig_heaven.avg_win (the fence's target RTP),
                          or inside ConstructFenceBias.range with probability .prob
std_weight                oscillates 20 ↔ 400 on a breathing schedule,
                          step factor (1 ± 1/num_pigs^0.9) per iteration
random_seed              ~ U{0 .. 1e9}
```

The `std_weight` breathing is a width sweep: the search deliberately scans from narrow bumps
(sharp spikes on individual payouts) to wide ones (broad reshaping) and back, so it explores both
"add a specific prize" and "reshape the whole band".

**The exact-RTP trick.** `combine_distributions()`:

```rust
let w = (pig_heaven.avg_win - neg_pig.rtp) / (pos_pig.rtp - neg_pig.rtp);
new_amps = [ pos.amps * w / pos.sum_dist ,  neg.amps * (1-w) / neg.sum_dist ]
new_mus  = concat(pos.mus, neg.mus);   new_stds = concat(pos.stds, neg.stds)
rtp      = w * pos.rtp + (1-w) * neg.rtp        // == avg_win exactly, by construction
```

Each parent's amps are divided by that parent's `sum_dist`, so each parent contributes a
*normalised* weight vector and the child's weights sum to 1. RTP is then exactly affine in `w`,
and `w` is chosen to land on target. **RTP is never searched — it is solved.** The GA only ever
searches shape. This is the same decomposition as §3.2, where the RTP dual `λ_rtp` is solved and
only the prior `q` is a design choice.

**Failure mode to recognise.** `create_ancestors()` gives up after `num_pigs × 100` iterations with

```
ERROR: create_ancestors failed to converge ... Target avg_win=..., fence RTP may be unreachable
from sim distribution.
```

That is the SDK's version of §3.1's infeasibility diagnosis, and it means exactly one thing: **no
reweighting of the books you generated can reach the target RTP for that criterion.** Fix it by
changing quotas or forcing, never by nudging the optimiser parameters.

**The objective is a session-experience score, not a moment.** `run_simulation()`: `[OFFICIAL]`

```rust
// sample `spins` payouts from the weighted LUT, `trials` independent sessions
for trial in 0..trials { for i in 0..spins { banks[trial*spins + i] = wins[weighted_index.sample()] } }

for trial in 0..trials {
    for (i, &test_spin) in test_spins.iter().enumerate() {
        total_bank = sum(banks[trial*spins .. trial*spins + test_spin]);
        if (total_bank / (test_spin as f64 * bet)) >= pmb_rtp { success[i] += 1.0 }
    }
}
final_score = Σ_i  success[i] / trials * test_spins_weights[i]
```

In words: run `simulation_trials` synthetic sessions, and for each length in `test_spins` count the
fraction that were **at or above `pmb_rtp` of money staked at that point**. This optimises
`P(a session of length L has returned at least pmb_rtp)` — the shape of the player-outcome
distribution — rather than variance or kurtosis. It is a far better proxy for "does this game feel
good" than SD, and it is trivially portable to any engine. Steal it even if you never run the SDK.

`run_enhanced_simulation()` does the same but scores **every** prefix length `1..max(test_spins)`
in parallel with rayon, returning the full curve rather than a scalar. Use it for the report, not
the search.

**Cost.** `trials × max(test_spins)` weighted samples per candidate, and one `WeightedIndex`
rebuild per trial in the enhanced variant. With `test_spins = [50,100,500,2000]` and
`simulation_trials = 10⁴` that is 2 × 10⁷ samples per candidate — the dominant cost of the whole
run. `[DERIVED]`

### 4.3b Two source-verified traps

**Trap 1 — the volatility gate is inert on any high-volatility game.** The rejection is

```rust
if !(median > 0.0 && (avg_win/median <= min_m2m || avg_win/median >= max_m2m)) { satisfied = true }
```

`median` is the payout at the point where the cumulative weight first reaches 0.5. **If more than
half of all spins pay zero, `median == 0.0`, the guard short-circuits, and every candidate passes
the volatility gate regardless of `min_m2m` / `max_m2m`.** `[OFFICIAL]`

Our target has 76% dead spins (§7.3). So for our game — and for essentially every modern
high-volatility slot — `min_mean_to_median` and `max_mean_to_median` **do nothing at all**. If you
want volatility controlled in the SDK you must get it from `pmb_rtp` + `test_spins` shaping the
score, or by adding explicit `ConstructConditions` per win-range criterion, or by constraining M₂
yourself outside the SDK using §3.3. Do not set an m2m band and assume it bound.

The workaround if you want the gate live: define the mode's criteria so that the fence being
optimised excludes zero-pay books (`win_criteria=0.0` as its own distribution, optimised
separately). Then the median within the winning fence is positive and the gate engages.

**Trap 2 — scoring is not reproducible.** `run_simulation()` uses `thread_rng()`, unseeded. Two
runs of the optimiser on identical inputs produce different finalists. Combined with
`create_ancestors()` also using `thread_rng()`, the whole pipeline is non-deterministic. Store the
winning `(amps, mus, stds, params, random_seeds, random_weights)` vector alongside the CSV, or you
cannot regenerate your own LUT. `[OFFICIAL]`

### 4.4 Config schema, verbatim

`[OFFICIAL]` — `optimization_program/optimization_config.py`

```python
ConstructConditions(
    rtp: float = None,          # any TWO of rtp / av_win / hr; the third is derived
    av_win: float = None,       #   rtp = av_win * hr
    hr: float = None,           # hit rate; hit-rates over all criteria must sum to 1
    search_conditions = None,   # float | (min,max) tuple | dict — which sims this applies to
)  ->  {"search_range": (min,max) | (-1,-1), "force_search": dict,
        "rtp": float, "av_win": float, "hr": float}

ConstructScaling([                     # bias a win-range up or down
    {"criteria": str, "scale_factor": float, "win_range": (lo, hi), "probability": float},
    ...
])

ConstructFenceBias(
    applied_criteria: list[str],
    bias_ranges:      list[tuple[float, float]],
    bias_weights:     list[float],
)  ->  [{"criteria": str, "range": (lo,hi), "prob": float}, ...]

ConstructParameters(
    num_show:      int,     # -> num_show_pigs        : how many finalists to output
    num_per_fence: int,     # -> num_pigs_per_fence   : population per RTP fence
    min_m2m:       float,   # -> min_mean_to_median   : lower volatility gate
    max_m2m:       float,   # -> max_mean_to_median   : upper volatility gate
    pmb_rtp:       float,   # session return threshold used by the score
    sim_trials:    int,     # -> simulation_trials
    test_spins:    list,    # session lengths to score, e.g. [50, 100, 500, 2000]
    test_weights:  list,    # weight per session length, same length as test_spins
    score_type:    str = "rtp",
    max_trial_dist:int = 15,
)
```

Assembled per bet mode as:

```python
opt_params = {
  "<mode_name>": {
      "conditions": {...},   # ConstructConditions per criteria
      "scaling":    [...],   # ConstructScaling
      "parameters": {...},   # ConstructParameters
  }
}
```

Output: several viable LUTs into `<game>/library/optimization_files/`, which
`<game>/library/lookup_tables/lookUpTable_<mode>_0.csv` weights are swapped from.

### 4.5 Driving it — a checklist

1. `conditions`: give **two of three** of `rtp / av_win / hr` per criterion. Hit rates across all
   criteria must sum to exactly 1. This is C1+C2 of §2.2 restated per stratum. `[OFFICIAL]`
2. `min_m2m / max_m2m`: **verify it is not inert first** (§4.3b trap 1). If your median spin pays
   zero, this gate does nothing. Our target has 76% dead spins, so it does nothing for us. If you
   split the zero-pay books into their own distribution and optimise the winning fence separately,
   the median within that fence is positive and the gate engages — then compute the target from
   the conditional distribution: `E[x|win] = 4.00`, `median(x|win) ≈ 0.6` → m2m ≈ 6.7, band
   `[5, 9]`. `[DERIVED]`
3. `test_spins` / `test_weights`: pick the session lengths your players actually play. This is the
   *real* volatility control in this SDK (see 2). Short lengths reward a generous body; long
   lengths reward the tail. Weighting `[50, 100, 500, 2000]` as `[0.15, 0.25, 0.40, 0.20]` says
   "a 500-spin session is what we are designing for".
4. `pmb_rtp`: the "did this session feel OK" threshold. 0.5 (got half your money back) is a
   defensible default. Note the interaction: **a low `pmb_rtp` with short `test_spins` rewards a
   high hit rate**, which is exactly the failure mode of our current game. If you are trying to
   cut hit rate, push `test_spins` long and `pmb_rtp` up. `[ESTIMATE]`
5. `max_trial_dist` (default 15) caps the mixture size; the actual draw is `U{5..max_trial_dist}`.
   Raise it if you need many independent bumps (one per bucket edge); lower it to force smoother
   LUTs.
6. `num_pigs_per_fence` drives both population size and `create_ancestors()`'s give-up threshold
   (`num_pigs × 100`). If you see the convergence error, the fix is quotas/forcing, not more pigs.
7. Build with `cargo build --release` and run through `optimization_program/run_script.py`.
8. **Verify the output LUT independently.** Recompute `Σwx/Σw`, the bucket table, and
   `P(x ≥ αX_cap)` from the CSV. Never trust an optimiser's own report — especially one whose
   scoring RNG is unseeded.

### 4.6 Where the SDK's approach is weaker than §3.3

- **Weight is keyed on exact payout.** Books are grouped by f64 payout in `win_dist`, so two
  rounds paying identically but arriving differently (a 200× from base vs a 200× from a 40-spin
  feature) get the same weight. Controlling the base/feature RTP split (C7) independently of the
  payout distribution therefore needs a separate bet mode or criterion, not a constraint.
- **Only RTP is hit exactly.** `combine_distributions()` solves RTP analytically; hit rate lands
  wherever the shape puts it, and volatility is gated (badly — §4.3b) rather than constrained.
  §3.3 hits every moment in the constraint set simultaneously and exactly.
- **Non-deterministic** (§4.3b trap 2).
- **No infeasibility report, only a hard exit.** §3.1's phase-1 LP tells you *which* constraint is
  impossible and by how much; `create_ancestors()` tells you only that something is.
- The Gaussian kernel's `1/√(σ·6.28)` normalisation means bump amplitude and width are coupled in
  a non-obvious way — reasoning about `amps` vs `stds` analytically is harder than it looks.

**Recommended hybrid.** Run §3.3 to get the exact target weight-per-payout curve from your moment
constraints. Fit the SDK's Gaussian mixture to that curve (least squares on `log weight` over the
payout axis) to get `amps/mus/stds`. Feed those as the starting population. You get the SDK's
output format and the convex solver's exactness. `[ESTIMATE]` — not yet attempted here.

---

## 5. Level 1 — non-linear search over generator parameters

Use this only for what level 2 cannot express: symbol weights, reel strips, paytable entries,
multiplier growth rules, trigger tables. The published academic work on exactly this problem is
Balabanov et al. (Institute of Information and Communication Technologies, Bulgarian Academy of
Sciences) on reel-strip symbol distribution — genetic algorithms, discrete differential evolution,
and a 2021 variable-neighbourhood-search treatment. `[ESTIMATE]` on the detail; the papers were
located but not read in full (paywalled). The reported finding worth acting on is that **discrete
DE converges faster than a GA here because the search space is integer symbol counts**, so if you
are optimising reel strips rather than continuous cell weights, reach for DE first.

### 5.1 The objective

Never optimise RTP alone; you will get RTP and a dead game. Use a normalised multi-target
penalty so all terms are commensurable:

```
J(θ)  =  Σ_m  ω_m · ( (T_m(θ) − T*_m) / σ_m )²   +   Σ_b  β_b · barrier_b(θ)
```

- `T_m(θ)` — a measured statistic from a simulation at parameters `θ`
- `T*_m` — its target, `σ_m` — its acceptable tolerance (so each term is "in units of tolerance")
- barriers — one-sided penalties for things that must not happen at all
  (`max win unreachable`, `hit rate above cap`, `any symbol weight ≤ 0`)

**Do not invent the targets. Read them off the level-2 solution.** `T*` is whatever `p*` from §3.3
says it is, which guarantees the two levels are chasing the same game. Our instance, taken from
the recommended `s = 0.35` row of §7.5: `[DERIVED]`

| m | statistic | `T*_m` | `σ_m` | `ω_m` | comes from |
|---|---|---|---|---|---|
| 1 | total RTP | 0.9600 | 0.0020 | 3.0 | C1 |
| 2 | base hit rate | 0.2400 | 0.0200 | 2.0 | C2 |
| 3 | base RTP share | 0.2250 | 0.0150 | 1.0 | doc 01 §5.4 |
| 4 | SD per spin | 23.38 | 2.00 | 1.5 | §7.5, `s = 0.35` |
| 5 | feature trigger 1-in-N | 141 | 15 | 1.0 | hold at measured |
| 6 | ln P(win ≥ 1000×) | ln(1/6249) | 0.35 | 2.0 | §7.5, `s = 0.35` |
| 7 | E[x \| win] | 4.00 | 0.40 | 0.5 | `R/h`, forced |

Rows 4 and 6 move together when you change `s` — regenerate both from the sweep, never edit one
by hand. If you take the unconstrained optimum instead (`s = 0.6957`), they become 31.11 and
`ln(1/2859)`.

Use `ln` for probabilities spanning orders of magnitude (row 6), otherwise the squared error is
meaningless at 10⁻⁴: at a target of 1.6 × 10⁻⁴, being off by a factor of 3 is a squared error of
about 1 × 10⁻⁷ in linear units and 1.2 in tolerance-normalised log units. Only the second one is
a usable gradient signal.

### 5.2 The single most important implementation detail: common random numbers

If you re-seed the RNG for every candidate `θ`, the objective is stochastic and the optimiser
spends its entire budget fighting Monte-Carlo noise. Instead:

> **Fix one RNG seed (or one pre-drawn uniform stream) and reuse it for every candidate in a
> generation.** The objective becomes a deterministic function of `θ`, differences between
> neighbours are real, and the effective sample size for *comparisons* rises by 10–100×.
> Re-seed only between generations, and re-evaluate the incumbent under the new seed.

`[ESTIMATE]` on the 10–100× figure; the technique itself is standard variance reduction and is
non-negotiable for slot tuning.

Second: our reels are **independent weighted cells**, so a spin is 25 independent categorical
draws. Pre-draw a matrix `U` of shape `(n_spins, 25)` of uniforms once and reuse it across all
candidates — changing `θ` only changes the inverse-CDF lookup, not the randomness. That makes
`J(θ)` genuinely smooth in the weights.

### 5.3 Runnable: simulated annealing over symbol weights

```python
import numpy as np

# ---------- problem definition ----------
SYMBOLS = ["K","Q","J","CUFFS","WHISKEY","BOSS1","BOSS2","WILD","SCATTER"]
THETA0  = np.array([26,24,22,16,13,10,8,5,2], float)      # measured, src/math.js
LO      = np.array([ 4, 4, 4, 2, 2, 1,1,1,0.5])           # never let a symbol vanish
HI      = np.array([80,80,80,60,60,40,40,25,8])

# Targets are READ OFF the level-2 solution (section 7.5, s = 0.35 row).
# Regenerate rows "sd" and "p1000x" together whenever s changes.
TARGETS = [  # (name, target, tolerance, weight, transform)
    ("rtp",        0.9600, 0.0020, 3.0, None),
    ("base_hr",    0.2400, 0.0200, 2.0, None),
    ("base_share", 0.2250, 0.0150, 1.0, None),
    ("sd",        23.3770, 2.0000, 1.5, None),
    ("trig_1_in",141.1700,15.0000, 1.0, None),
    ("p1000x", 1.600261e-4,   None, 2.0, "log"),   # tolerance is LOG_TOL below
    ("ewin",       4.0000, 0.4000, 0.5, None),
]
LOG_TOL = 0.35

def objective(stats):
    J = 0.0
    for name, tgt, tol, w, tf in TARGETS:
        v = stats[name]
        if tf == "log":
            J += w * ((np.log(max(v, 1e-12)) - np.log(tgt)) / LOG_TOL) ** 2
        else:
            J += w * ((v - tgt) / tol) ** 2
    # barriers: one-sided, large
    if stats["max_observed"] < 0.90 * 10000:      # cap must be reachable
        J += 50.0 * (1.0 - stats["max_observed"] / (0.90 * 10000)) ** 2
    if stats["base_hr"] > 0.35:                   # never ship a low-vol hit pattern
        J += 200.0 * (stats["base_hr"] - 0.35) ** 2
    return J


# ---------- common random numbers ----------
class Sim:
    """Pre-draws the uniform stream once; theta only changes the inverse-CDF lookup."""
    def __init__(self, n_spins, cells=25, seed=12345):
        rng = np.random.default_rng(seed)
        self.U     = rng.random((n_spins, cells))   # grid symbol draws
        self.Ufeat = rng.random((n_spins, 8))       # feature-side draws, reused per spin
        self.n     = n_spins

    def reseed(self, seed):
        rng = np.random.default_rng(seed)
        self.U     = rng.random(self.U.shape)
        self.Ufeat = rng.random(self.Ufeat.shape)

    def run(self, theta):
        cdf  = np.cumsum(theta) / theta.sum()
        grid = np.searchsorted(cdf, self.U)         # (n, 25) symbol indices — vectorised
        return evaluate_rounds(grid, self.Ufeat, theta)   # <- your engine; returns stats dict


# ---------- simulated annealing ----------
def anneal(sim, theta0, lo, hi,
           n_iter=4000, T0=1.0, T_end=1e-3,
           step0=0.35, step_end=0.02,
           reheat_after=400, seed=0):
    """
    Log-space multiplicative proposals: symbol weights are scale parameters, so a
    +/-20% move should cost the same wherever you are. Never propose in linear space.
    """
    rng   = np.random.default_rng(seed)
    theta = theta0.copy()
    J     = objective(sim.run(theta))
    best, Jbest = theta.copy(), J
    stall = 0

    for k in range(n_iter):
        frac = k / max(n_iter - 1, 1)
        T    = T0 * (T_end / T0) ** frac              # geometric cooling
        s    = step0 * (step_end / step0) ** frac

        # propose: perturb 1-3 coordinates multiplicatively
        cand = theta.copy()
        for j in rng.choice(len(theta), size=rng.integers(1, 4), replace=False):
            cand[j] = float(np.clip(cand[j] * np.exp(rng.normal(0.0, s)), lo[j], hi[j]))
        cand *= theta.sum() / cand.sum()               # keep total weight fixed: pure reshape
        cand  = np.clip(cand, lo, hi)

        Jc = objective(sim.run(cand))
        d  = Jc - J
        if d <= 0 or rng.random() < np.exp(-d / T):
            theta, J = cand, Jc
        if J < Jbest - 1e-9:
            best, Jbest, stall = theta.copy(), J, 0
        else:
            stall += 1

        if stall >= reheat_after:                      # reheat + fresh CRN seed
            theta, J = best.copy(), Jbest
            T0, stall = T0 * 2.0, 0
            sim.reseed(int(rng.integers(1 << 30)))
            J = objective(sim.run(theta))              # re-evaluate incumbent under new stream

    return best, Jbest
```

**Sizing.** `n_spins` per evaluation is a bias/cost trade. With CRN you can go far lower than
intuition says because only *differences* matter: `n = 2 × 10⁵` for coarse annealing,
`n = 5 × 10⁶` for the top-20 finalists, `n = 5 × 10⁷` for the winner. `[ESTIMATE]` The 4 × 10⁸
spins doc 01 derives for ±0.1 pp is only needed for the final certification number, not for
search.

### 5.4 When to use what

| Situation | Algorithm | Why |
|---|---|---|
| ≤ 12 continuous params, smooth-ish, CRN available | **CMA-ES** | learns the covariance; typically 5–10× fewer evaluations than SA |
| Discrete symbol counts on reel strips | **Differential evolution** (integer-repaired) | matches the search space; the published result for this exact problem |
| Mixed discrete + continuous, hard constraints | **Simulated annealing** with the repair step above | simplest to get right; degrades gracefully |
| Large neighbourhoods, combinatorial strip layout | **Variable neighbourhood search** | published 2021 result for reel-strip RTP |
| Objective is a moment vector on an enumerated set | **Don't search — solve.** §3.3 | exact, milliseconds |

The last row is the point. Before reaching for any of the first four, ask whether the thing you
are searching over could be a weight vector instead.

---

## 6. Importance sampling — tuning the tail without simulating billions of spins

### 6.1 Why you need it

Crude Monte-Carlo sample size for relative standard error `δ` on a probability `π`: `[IDENTITY]`

```
n  =  (1 − π) / (π · δ²)
```

| Quantity | π | n for δ = 10% | at 15.3 spins/feature |
|---|---|---|---|
| P(bonus ≥ 1000×) `[MEASURED]` | 1/157 | 1.6 × 10⁴ bonuses | 2.4 × 10⁵ spins — free |
| P(bonus ≥ 5000×) `[ESTIMATE]` | ~1/2 × 10⁴ | 2.0 × 10⁶ bonuses | 3 × 10⁷ spins — an hour |
| P(win ≥ cap) `[DERIVED]` | ~10⁻⁶/bonus | 10⁸ bonuses | 1.4 × 10¹⁰ base spins — days |

The tail is the part you most need to iterate on and the part crude MC makes slowest. Every
iteration of §5 that touches multiplier structure needs a fresh tail estimate.

### 6.2 Stratification first — it is free, tilting is not

Before tilting anything, **condition on the rare structural event and weight by its exact
probability.** No likelihood ratios, no variance penalty, and for slots the strata probabilities
are usually available in closed form.

Our game: reels are independent weighted cells, so the scatter count on a 5×5 grid is
`Binomial(25, p_scatter)` exactly. `[DERIVED]`

```
S = 26+24+22+16+13+10+8+5+2 = 126
p_scatter = 2 / 126 = 0.0158730       (1 cell in 63)
```

| k scatters | P(k) | |
|---|---|---|
| 0 | 0.67031433 | |
| 1 | 0.27028803 | |
| 2 | 0.05231381 | ← retrigger source, +5 spins |
| 3 | 0.00646891 | |
| 4 | 0.00057386 | |
| 5 | 0.00003887 | |
| 6 | 0.00000209 | |

```
P(trigger) = P(k ≥ 3) = 0.007083826  =  1 in 141.17
```

**This reproduces our measured 1-in-141 trigger rate exactly** `[MEASURED vs DERIVED]` — which
validates the independent-cell binomial model and means every trigger-side quantity can be
computed analytically rather than sampled.

Conditional strata: `[DERIVED]`

| k \| trigger | P | spins awarded |
|---|---|---|
| 3 | 0.9131946 | 10 |
| 4 | 0.0810092 | 12 |
| 5 | 0.0054877 | 15 |
| ≥6 | 0.0002950 | 15 |

```
E[spins awarded] = 10.191
```

And the retrigger driver, per free-spin: `P(exactly 2) = 0.0523138` (+5 spins),
`P(≥3) = 0.0070838` (+10 spins) → `E[extra spins per FS spin] = 0.3324`. `[DERIVED]`

A branching process with mean offspring 0.3324 per spin gives an expected total feature length of
`10.191 / (1 − 0.3324) = 15.27` spins — against **15.3 measured**. `[DERIVED vs MEASURED]` The
model is confirmed end to end, analytically, with zero simulation.

Estimator:

```
P(W ≥ T)  =  P(trigger) · Σ_k P(k | trigger) · P(W ≥ T | k)
```

Simulate each `P(W ≥ T | k)` directly by starting the feature at `k`. **141× speedup, zero
variance penalty.** This is exactly what Stake's `force_freegame` / `force_wincap` does (§4.2).
Do this before anything else.

### 6.3 Exponential tilting on the grid

When stratification runs out — you need the *deep* tail inside the feature, which comes from long
retrigger chains — tilt the sampling distribution and correct with a likelihood ratio.

Independent weighted cells make the likelihood ratio exact and cheap. Original weights `W_s`
(sum `S`), tilted weights `V_s` (sum `T`), grid of 25 cells:

```
L(grid)  =  ∏_{c=1}^{25}  [ (W_{s_c}/S) / (V_{s_c}/T) ]  =  (T/S)^25 · ∏_c (W_{s_c} / V_{s_c})
```
`[IDENTITY]`

If only SCATTER is tilted from 2 to `v`, and the grid has `a` scatters:

```
L  =  ((124 + v)/126)^25 · (2/v)^a
```
`[DERIVED]`

Three tilts, computed exactly (all recover `P(trigger)` to 8 digits, confirming unbiasedness):
`[DERIVED]`

| SCATTER 2 → | T | q_scatter | P_q(k≥3) | base factor `(T/S)^25` | L(a=3) | L(a=4) | variance reduction |
|---|---|---|---|---|---|---|---|
| 4 | 128 | 0.031250 | 1 in 23.79 | 1.4825 | 0.185309 | 0.092654 | **5.8×** |
| 6 | 130 | 0.046154 | 1 in 9.40 | 2.1843 | 0.080901 | 0.026967 | **14.4×** |
| 10 | 134 | 0.074627 | 1 in 3.50 | 4.6597 | 0.037277 | 0.007455 | **36.0×** |

Estimator and diagnostic:

```
π̂  =  (1/n) Σ_j  L_j · 1[W_j ≥ T]                                   unbiased
ESS =  ( Σ_j L_j )² / Σ_j L_j²                                       effective sample size
```

Rule: **tilt until `ESS/n` falls to about 0.1–0.3, then stop.** `[ESTIMATE]` Below that the
estimate is being carried by a handful of samples with huge weights and the *variance of the
variance* explodes — you get a confident wrong answer, which is worse than a noisy one.

Always report `ESS` next to any importance-sampled number. An IS tail probability without an ESS
is not a measurement.

### 6.4 Tilting the multiplier path (where our tail actually lives)

Our tail comes from feature length × multiplier, both random and multiplying. Tilt the *retrigger*
probability, not the base grid:

1. During free spins only, raise SCATTER 2 → 6. Retrigger rate goes 1-in-19.1 → far higher; chains
   get long.
2. Accumulate `ln L` per free-spin as `25·ln(130/126) + a·ln(2/6)`; never multiply raw ratios over
   a 400-spin feature — you will underflow. Work in logs, exponentiate once at the end.
3. Correct: `π̂ = mean( exp(ln L) · 1[W ≥ T] )`.
4. Report ESS. If `ESS/n < 0.05`, drop the tilt to 2 → 4 and re-run.

Because the multiplier is deterministic given spin index (`2 + 3·t`) `[MEASURED]`, tilting the
scatter is the *only* thing that moves the tail — which makes this an unusually clean IS problem.
If §5 replaces the additive multiplier with a multiplicative one, tilt the multiplier draw as well,
by exponential tilting on `ln(multiplier)`.

### 6.5 The unification

The exponential tilt in §3.2 and the importance-sampling tilt in §6.3 are the same object.
Sampling tilt = generate from `q`, correct with `p/q`. Allocation tilt = generate from `q`, *keep*
the reweighting as the shipped distribution. One implementation, two uses. If your sampler already
computes likelihood ratios, you already have the LUT weights.

---

## 7. Worked example — Chain Games as an optimisation problem

### 7.1 Current state, measured `[MEASURED]`

```
RTP 0.9595   base 0.2265 / feature 0.7330      hit rate 0.8003
SD 17.73×    CV 18.6                            E[x|win] 1.199×  (base-only 0.28×)
feature trigger 1 in 141    E[feature length] 15.3 spins
max in 5×10⁷ spins: 7 702×  ·  cap 10 000× hit 0 times
P(win ≥ 1000×) 1 in 20 080 spins  ·  P(bonus ≥ 1000×) 1 in 157
bonus mean 99.55  median 47.12  p99 823  p99.9 1 971  p99.99 3 713
buy RTP @ 104× : 0.9572
```

### 7.2 The problem, fully instantiated

Nine buckets. Prior `q` = the measured frequency vector. `μ` = the conditional means derived in
§3.5.

```
index k :   0      1        2        3        4        5        6         7         8
bucket  :  0x    0-1x     1-5x    5-20x   20-50x  50-100x 100-500x 500-1000x  1000x+
q       : .1997  .7519    .0389   .0036   .0024   .0016   .0017    .00015    .00005
μ       : 0      0.1780   1.8845  9.7016  32.5830 70.8831 203.0189 685.0830  1558.2280
```

```
minimise    D(p ‖ q)                                                     [§3.2]

subject to
  (C0)  Σ p_k = 1,   p_k ≥ 0
  (C1)  Σ p_k μ_k                       = 0.9600                         RTP
  (C2)  Σ_{k≥1} p_k                     = 0.2400                         hit rate  [doc 01 §5.1]
  (C3)  Σ p_k μ_k²                      ≥ 900 + 0.9216 = 900.92          SD ≥ 30×
  (C5)  p_0                             ∈ [0.70, 0.80]                   dead-spin band
        p_2  (1–5×)                     ≥ 0.030                          "a hit reads as a hit"
  (C6)  p_8  (1000×+)                   ≥ 2.0 × 10⁻⁴                     1 in 5 000 spins
  (C6b) p_8                             ≤ 1.0 × 10⁻³                     don't hollow out the body
  (C8)  0.25 q_k ≤ p_k ≤ 4 q_k          for k ∈ {3,4,5,6}                mid-band stays recognisable
```

Notes on each choice:

- **C1 = 0.96 not 0.9595.** The measured value is 5 bp light. Fix it in the allocator, not by
  hand.
- **C2 = 0.24.** Doc 01 §5.1, midpoint of the 0.22–0.26 band. This is the single largest change
  in the whole program: 0.8003 → 0.2400.
- **C3.** `SD ≥ 30×` chosen because min-KL under C1+C2 alone *already* delivers 31.11× (§3.4).
  Setting the constraint just below what the unconstrained solution gives makes it non-binding but
  guards against a level-1 realisation that drifts flat.
- **C6.** `2 × 10⁻⁴` is exactly the LP optimum from §3.1 under ±4× bucket bounds — the most tail
  the structure delivers without deforming anything else. **Note this conflicts with the `s = 0.35`
  recommendation of §7.5**, which yields `1.60 × 10⁻⁴`. Reading the sweep backwards,
  `p₈ ≥ 2 × 10⁻⁴` forces `s ≈ 0.425`. `[DERIVED]` Pick one: either drop C6 to `1.6 × 10⁻⁴` and
  keep `s = 0.35`, or keep C6 and accept `s = 0.425`. Do not carry both — a constraint set with
  a hidden conflict is how a spec quietly becomes infeasible three weeks later.
- **C7 is deliberately absent.** The measured bucket table merges base and feature (§3.5), so the
  0.2265/0.7330 split cannot be constrained on this vector. It needs a separate two-mode
  formulation with disjoint outcome sets.

### 7.3 The answer

Solving §3.3 with C1 and C2 as equalities (C3, C5, C6, C8 all slack at the optimum): `[DERIVED]`

```
λ_rtp = +0.002024      λ_hit = −2.545011
```

| bucket | q | p* | change | RTP share before | RTP share after |
|---|---|---|---|---|---|
| 0× | 19.9700% | 76.0000% | ×3.81 | 0.00% | 0.00% |
| 0–1× | 75.1900% | 22.4630% | ×0.30 | 13.95% | 4.16% |
| 1–5× | 3.8900% | 1.1662% | ×0.30 | 7.64% | 2.29% |
| 5–20× | 0.3600% | 0.10964% | ×0.30 | 3.64% | 1.11% |
| 20–50× | 0.2400% | 0.07656% | ×0.32 | 8.15% | 2.60% |
| 50–100× | 0.1600% | 0.05515% | ×0.34 | 11.82% | 4.07% |
| 100–500× | 0.1700% | 0.07657% | ×0.45 | 35.97% | 16.19% |
| 500–1000× | 0.01500% | 0.017925% | ×1.20 | 10.71% | 12.79% |
| 1000×+ | 0.00500% | 0.034983% | **×7.00** | 8.12% | **56.78%** |

```
RTP 0.960000   hit 0.240000   E[x|win] 4.000×   SD ≥ 31.11×   D(p‖q) 0.7276 nats
P(win ≥ 1000×) = 1 in 2 859 spins       (today 1 in 20 080)
```

The RTP-share column is the real output. Today 36% of the game's money is in the 100–500× band
and 8% is above 1000×. After: 57% is above 1000×. **The game stops being a 200× game with a
decorative cap and becomes a 1000×+ game.**

### 7.4 Sanity-checking the answer against the player experience

`P(≥1000×) = 1 in 2 859 spins`. Over a 500-spin session: `1 − (1 − 1/2859)^500 = 16.1%`.
`[DERIVED]` One 1000× roughly every 6 sessions on the base game alone — versus doc 01's measured
one every 40 sessions today, and against the owner's "once in 20 sessions" benchmark.

Cross-check the cost, doc 01 §2 style: the 1000×+ bucket now consumes
`0.00034983 × 1558.23 = 0.5451` of RTP, i.e. **56.8% of the entire 96%**; buckets ≥ 500× together
take **69.57%**. That is a Nolimit-class allocation, and it is a product decision, not a maths one.

### 7.5 The volatility dial — one extra constraint, swept

Add a third functional pinning the share of RTP living above 500×:

```
(C4')   Σ_{k ≥ 7} p_k μ_k  =  s · R*
```

`G` gains one row, `μ · 1[k ≥ 7]`, and `c` gains one entry. Everything else is unchanged. Full
sweep, each solve converging in well under a second: `[DERIVED]`

| s = RTP share above 500× | SD lower bound | P(win ≥ 1000×) | 1 in N spins | P(≥1000× in a 500-spin session) | D(p‖q) |
|---|---|---|---|---|---|
| 0.15 | 17.69× | 5.714 × 10⁻⁵ | 1 in 17 500 | 2.82% | 0.7301 |
| 0.20 | 19.23× | 8.188 × 10⁻⁵ | 1 in 12 213 | 4.01% | 0.7297 |
| 0.25 | 20.69× | 1.074 × 10⁻⁴ | 1 in 9 310 | 5.23% | 0.7294 |
| 0.30 | 22.07× | 1.335 × 10⁻⁴ | 1 in 7 490 | 6.46% | 0.7291 |
| **0.35** | **23.38×** | **1.600 × 10⁻⁴** | **1 in 6 249** | **7.69%** | 0.7288 |
| 0.40 | 24.63× | 1.869 × 10⁻⁴ | 1 in 5 351 | 8.92% | 0.7285 |
| 0.50 | 26.97× | 2.413 × 10⁻⁴ | 1 in 4 144 | 11.37% | 0.7281 |
| 0.6957 | 31.11× | 3.498 × 10⁻⁴ | 1 in 2 859 | 16.07% | 0.7276 |

The last row is the unconstrained optimum of §7.3 — the constraint is exactly non-binding there,
which is the arithmetic check that the third functional was implemented correctly.

Note the KL column: it moves from 0.7301 to 0.7276 across the entire sweep, **a range of 0.35%**.
Every one of these games is essentially equally far from the current build. There is no
"natural" answer hiding in the maths; the whole range is available at the same structural cost,
and picking `s` is purely a product call.

At `s = 0.35` (the middle row, and a defensible first target): SD 23.4× — a 32% lift on today's
17.73× — and a 1000× roughly every 13 sessions of 500 spins on the base game alone, against once
every 40 today. `[DERIVED]`

Two more single-line constraints worth knowing:

- **Pin SD directly.** Add row `μ²` with `c = SD² + R*²`. Forcing SD = 35× gives
  `λ = (−0.003889, −2.53979, +3.9357 × 10⁻⁶)` and `P(1000×+) = 4.953 × 10⁻⁴` = 1 in 2 019, with
  80.4% of RTP above 1000×. `[DERIVED]` Note `λ_rtp` goes **negative** once M₂ is pinned — the
  quadratic term does the tail-lifting and the linear term has to pull back.
- **Floor the body.** Add row `1[k = 2]` with `c = 0.03` to force the 1–5× bucket to 3%. Costs
  RTP that must come from somewhere; the solver will tell you where.

That is the entire tuning interface: **one row of `G`, one entry of `c`, one sub-second solve.**
Compare with a 10 M-spin re-simulation per hand-tweak.

### 7.6 Handing the target down to level 1

`p*` is a *target*, not a build. Level 1 must realise it. The mapping for our engine:

| Target movement | Level-1 lever | Direction |
|---|---|---|
| `p_0` 19.97% → 76% | low-symbol weights K/Q/J up; minimum-ways payline entries removed | raise K,Q,J; delete 3-of-a-kind pays on K/Q/J |
| `p(0–1×)` 75.2% → 22.5% | same — the 0.178× dribble *is* the low-symbol 3-of-a-kind | |
| `p(1000×+)` ×7 | multiplier structure: additive → multiplicative (doc 01 §5.2) | the only lever that reaches |
| trigger 1-in-141 held | SCATTER weight 2 must move with `S` | if `S` rises from 126 to 160, SCATTER must go 2 → 2.54 to hold `p_scatter = 0.015873` |

That last row is the kind of coupling hand-tuning always gets wrong and §6.2's closed form gets
right instantly: raising K/Q/J changes the denominator, which silently changes the trigger rate.
Solve `v_scatter = 0.015873 · S_new` every time you touch any other weight. `[IDENTITY]`

Then: run §5.3 annealing with `p*`'s bucket frequencies as targets 1–7, and verify with a
50 M-spin run plus the doc-01 bucket table.

---

## 8. Verification and certification — why simulation cannot certify a volatile game

### 8.1 The regulatory numbers

`[OFFICIAL]` Missouri 11 CSR 45-5.193 (effective 2025-07-31) is the most explicitly numeric of the
statistical-performance rules and is representative of the family (GLI-11 §3 and the Nevada/NJ
equivalents impose the same structure):

- PAR sheets are calculated **by theoretical analysis where feasible.**
- Where RTP cannot feasibly be computed theoretically, it must be computed such that
  **the half-width of the 95% confidence interval is not more than 0.01%.**
- Independent test labs must supply **99%** confidence intervals at
  **10⁴, 10⁵, 10⁶, 10⁷ and 10⁸ games played.**
- The **Volatility Index** must be reported, at 95% confidence and at one line played
  (`VI = 1.96 × SD_per_game`, the standard PAR-sheet definition).
- Each paytable must carry min and max theoretical RTP, every winning combination and award, the
  VI, and those CIs.
- The base-game top award **and the odds of winning it** must be identified. Where the top
  advertised award can occur inside a bonus, **the odds calculation must include the odds of
  reaching the bonus.**

### 8.2 What that costs, for our game

`VI = 1.96 × SD`. Ours: `1.96 × 17.73 = 34.75`. Target build: `1.96 × 31.11 = 60.98`. `[DERIVED]`

Confidence half-width on measured RTP, `z · SD / √n`, in percentage points: `[DERIVED]`

| n games | 99% CI, SD = 17.73 (current) | 99% CI, SD = 31.11 (target) |
|---|---|---|
| 10⁴ | ± 45.67 pp | ± 80.14 pp |
| 10⁵ | ± 14.44 pp | ± 25.34 pp |
| 10⁶ | ± 4.567 pp | ± 8.014 pp |
| 10⁷ | ± 1.444 pp | ± 2.534 pp |
| 10⁸ | ± 0.457 pp | ± 0.801 pp |
| 10⁹ | ± 0.144 pp | ± 0.253 pp |

**At one hundred million spins the 99% confidence interval on our RTP is still ±0.46 percentage
points.** Our 50 M-spin figure of 95.95% is, statistically, "somewhere between about 95.3% and
96.6%".

And the regulatory bar, if you try to satisfy it by simulation: `[DERIVED]`

```
n  =  (1.96 · SD / 0.0001)²

SD = 17.73  →  n = 1.21 × 10¹¹    (121 billion spins)
SD = 31.11  →  n = 3.72 × 10¹¹    (372 billion spins)
```

That is not a tuning inconvenience, it is a structural fact: **a high-volatility slot cannot be
certified by simulation. Its RTP must be computed exactly.** Which is precisely what the
lookup-table architecture of §4.1 delivers for free — `Σwx/Σw` over the LUT is an exact rational
number, computed in one pass, with no confidence interval at all.

That is the strongest argument in this document for building level-2-first. Simulation becomes a
*cross-check* on the exact number, not the source of it.

### 8.3 Max-win odds, including the route through the bonus

The rule requires the odds of the top award **including the odds of reaching the bonus.** Written
out for our game, with the §6.2 stratification: `[IDENTITY]`

```
P(top award per spin)
  =  P(trigger) · Σ_k P(k | trigger) · P(W ≥ X_cap | k)
  +  P(top award from base, no trigger)

   =  0.007083826 · Σ_k P(k|trigger) · P(W ≥ 10000 | k)    (+ base term ≈ 0)
```

Each `P(W ≥ 10000 | k)` is estimated by starting the feature at `k` scatters — 141× cheaper than
base-game simulation, and unbiased. If even that is too slow, tilt (§6.3) and report the ESS.

`P = 0 observed in 5 × 10⁷ spins` is not an acceptable submission. `P = 1.9 × 10⁻⁸ ± 12%,
ESS/n = 0.18, method: stratified on trigger + scatter tilt v = 6` is. `[ESTIMATE]` on the value,
`[OFFICIAL]` on the requirement.

### 8.4 Acceptance gate before a build is called done

| Check | Gate | Source |
|---|---|---|
| LUT re-derived RTP `Σwx/Σw` | exact, to 1e-9, computed by a script that did not produce the LUT | §4.1 |
| `\|RTP_sim − RTP_exact\|` | inside the 99% CI for the n you ran — from the table in §8.2, not from a guess | §8.2 |
| Hit rate | inside the C2 band | §7.2 |
| Every bucket frequency and RTP share | inside its C5 band | §7.2 |
| SD and VI | reported; SD inside `[SD_min, SD_max]` from §2.4 | §2.4 |
| `P(x ≥ 0.9·X_cap)` | ≥ ε_min, **with the estimation method and ESS stated** | §2.5, §6.3 |
| `X_cap / p99.99(feature)` | ∈ [2, 3] | doc 01 |
| Top-award odds including bonus route | derived, not "not observed" | §8.3 |
| Optimiser reproducibility | winning parameter vector stored with the CSV | §4.3b |
| Bucket histogram | attached | doc 01 §6 |

---

## BUILD PARAMETERS

```json
{
  "feasibilityEnvelope": {
    "meanWinPerHitIdentity": "R / h",
    "sdMinFormula": "R * sqrt(1/h - 1)",
    "sdMaxFormula": "sqrt(R * (Xcap - R))",
    "secondMomentIsLinearInP": true,
    "varianceGivenPinnedRtp": "M2 - R^2",
    "ourCurrent":  { "R": 0.9595, "h": 0.8003, "Xcap": 10000, "sdMin": 0.479, "sdMax": 97.95, "meanWinPerHit": 1.199, "sdMeasured": 17.73 },
    "ourTarget":   { "R": 0.96,   "h": 0.24,   "Xcap": 10000, "sdMin": 1.708, "sdMax": 97.97, "meanWinPerHit": 4.000, "sdTarget": 30.0 }
  },

  "bucketModel": {
    "note": "measured shares are of TOTAL rtp 0.9595; table is per-spin all-outcome, feature attributed to trigger spin",
    "buckets":            ["0x","0-1x","1-5x","5-20x","20-50x","50-100x","100-500x","500-1000x","1000x+"],
    "qMeasured":          [0.1997, 0.7519, 0.0389, 0.0036, 0.0024, 0.0016, 0.0017, 0.00015, 0.00005],
    "rtpShareMeasured":   [0.0, 0.1395, 0.0764, 0.0364, 0.0815, 0.1182, 0.3597, 0.1071, 0.0812],
    "condMeanDerived":    [0.0, 0.1780, 1.8845, 9.7016, 32.5830, 70.8831, 203.0189, 685.0830, 1558.2280],
    "m2LowerBoundJensen": 272.9607,
    "sdLowerBoundFromBucketMeans": 16.4936,
    "m2Measured": 315.2735,
    "varianceExplainedByBucketMeans": 0.8654
  },

  "minKlSolution": {
    "constraints": { "rtp": 0.96, "hitRate": 0.24 },
    "lambdaRtp": 0.002024,
    "lambdaHit": -2.545011,
    "pStar":     [0.760000, 0.2246301, 0.0116616, 0.00109643, 0.00076560, 0.00055154, 0.00076570, 0.00017925, 0.00034983],
    "rtpShareAfter": [0.0, 0.0416, 0.0229, 0.0111, 0.0260, 0.0407, 0.1619, 0.1279, 0.5678],
    "sdLowerBoundAfter": 31.111,
    "klDivergenceNats": 0.7276,
    "pWin1000xPerSpin": 0.00034983,
    "oneIn1000xSpins": 2859,
    "sessionProb500Spins": 0.161,
    "rtpShareAbove500x": 0.695739
  },

  "volatilityDialSweep": {
    "extraConstraint": "row mu*(k>=7) in G, c = s * 0.96   (share of RTP above 500x)",
    "note": "codeVerified; KL varies only 0.35% across the whole sweep - s is a pure product decision",
    "rows": [
      { "s": 0.15,     "sdLowerBound": 17.686, "p1000x": 5.714172e-05, "oneInN": 17500, "sessionProb500": 0.0282, "kl": 0.7301 },
      { "s": 0.20,     "sdLowerBound": 19.232, "p1000x": 8.187835e-05, "oneInN": 12213, "sessionProb500": 0.0401, "kl": 0.7297 },
      { "s": 0.25,     "sdLowerBound": 20.689, "p1000x": 1.074144e-04, "oneInN":  9310, "sessionProb500": 0.0523, "kl": 0.7294 },
      { "s": 0.30,     "sdLowerBound": 22.067, "p1000x": 1.335107e-04, "oneInN":  7490, "sessionProb500": 0.0646, "kl": 0.7291 },
      { "s": 0.35,     "sdLowerBound": 23.377, "p1000x": 1.600261e-04, "oneInN":  6249, "sessionProb500": 0.0769, "kl": 0.7288, "recommendedFirstTarget": true },
      { "s": 0.40,     "sdLowerBound": 24.627, "p1000x": 1.868692e-04, "oneInN":  5351, "sessionProb500": 0.0892, "kl": 0.7285 },
      { "s": 0.50,     "sdLowerBound": 26.974, "p1000x": 2.413038e-04, "oneInN":  4144, "sessionProb500": 0.1137, "kl": 0.7281 },
      { "s": 0.695739, "sdLowerBound": 31.110, "p1000x": 3.497957e-04, "oneInN":  2859, "sessionProb500": 0.1607, "kl": 0.7276, "unconstrainedOptimum": true }
    ]
  },

  "sdPinnedVariant": {
    "extraConstraint": "row mu^2 in G, c = SD^2 + R^2",
    "sdTarget": 35.0,
    "lambda": [-0.003888881, -2.539787650, 3.93571893e-06],
    "p1000x": 4.9531e-04,
    "oneInN": 2019,
    "rtpShareAbove1000x": 0.804,
    "note": "lambda_rtp goes NEGATIVE once M2 is pinned - the quadratic term lifts the tail and the linear term pulls back"
  },

  "lpExtremal": {
    "objective": "max P(1000x+)",
    "bucketBoundsRelativeToMeasured": [0.25, 4.0],
    "deadSpinBounds": [0.50, 0.85],
    "result_p1000x": 0.0002,
    "result_oneInSpins": 5000,
    "result_sdLowerBound": 28.175,
    "conflictNote": "demanding p1000x >= 2e-4 forces s ~ 0.425 in volatilityDialSweep, not the recommended 0.35 - pick one"
  },

  "reachability": {
    "alphaFractionOfCapCounted": 0.90,
    "epsMinFormula": "target_lifetime_cap_hits / lifetime_spins",
    "worked": { "lifetimeSpins": 600000000, "targetHits": 20, "epsMin": 3.3e-8 },
    "ourEpsUpperBound": 2e-8,
    "capOverP9999Rule": [2.0, 3.0],
    "ourCapOverP9999": 2.693
  },

  "scatterModel": {
    "model": "independent weighted cells, Binomial(25, p)",
    "symbolWeights": { "K":26,"Q":24,"J":22,"CUFFS":16,"WHISKEY":13,"BOSS1":10,"BOSS2":8,"WILD":5,"SCATTER":2 },
    "weightSum": 126,
    "pScatterPerCell": 0.015873016,
    "pmf_k0_to_k6": [0.67031433, 0.27028803, 0.05231381, 0.00646891, 0.00057386, 0.00003887, 0.00000209],
    "pTrigger": 0.007083826,
    "oneInSpins": 141.17,
    "condGivenTrigger": { "3": 0.9131946, "4": 0.0810092, "5": 0.0054877, "6plus": 0.0002950 },
    "spinsAwarded": { "3": 10, "4": 12, "5": 15 },
    "eSpinsAwarded": 10.191,
    "retriggerPerFsSpin": { "pExactly2": 0.0523138, "pAtLeast3": 0.0070838, "eExtraSpins": 0.3324 },
    "eFeatureLengthBranching": 15.27,
    "eFeatureLengthMeasured": 15.3,
    "scatterWeightInvariant": "v_scatter = 0.015873016 * S_new  (re-solve whenever any other weight changes)"
  },

  "importanceSampling": {
    "crudeMcSampleSize": "n = (1 - pi) / (pi * delta^2)",
    "likelihoodRatioIndependentCells": "L = (T/S)^25 * prod_c (W_sc / V_sc)",
    "scatterOnlyTilt": "L = ((124+v)/126)^25 * (2/v)^a",
    "tiltTable": [
      { "v": 4,  "T": 128, "qScatter": 0.031250, "pqTrigger": 0.042040, "baseFactor": 1.4825, "L_a3": 0.185309, "L_a4": 0.092654, "vrf": 5.84 },
      { "v": 6,  "T": 130, "qScatter": 0.046154, "pqTrigger": 0.106365, "baseFactor": 2.1843, "L_a3": 0.080901, "L_a4": 0.026967, "vrf": 14.38 },
      { "v": 10, "T": 134, "qScatter": 0.074627, "pqTrigger": 0.285445, "baseFactor": 4.6597, "L_a3": 0.037277, "L_a4": 0.007455, "vrf": 36.01 }
    ],
    "essFormula": "(sum L)^2 / sum L^2",
    "essOverNTargetBand": [0.10, 0.30],
    "essOverNAbortBelow": 0.05,
    "stratifyFirst": true,
    "stratificationSpeedup": 141
  },

  "annealer": {
    "theta0": [26, 24, 22, 16, 13, 10, 8, 5, 2],
    "lo":     [4, 4, 4, 2, 2, 1, 1, 1, 0.5],
    "hi":     [80, 80, 80, 60, 60, 40, 40, 25, 8],
    "proposal": "log-space multiplicative, sigma from 0.35 -> 0.02",
    "temperature": { "T0": 1.0, "Tend": 0.001, "schedule": "geometric" },
    "nIter": 4000,
    "reheatAfterStall": 400,
    "commonRandomNumbers": true,
    "spinsPerEval": { "coarse": 200000, "finalists": 5000000, "winner": 50000000 },
    "targetsSourcedFrom": "volatilityDialSweep row s=0.35; regenerate sd and p1000x together if s changes",
    "targets": [
      { "name": "rtp",        "target": 0.96,        "tol": 0.002, "weight": 3.0 },
      { "name": "base_hr",    "target": 0.24,        "tol": 0.02,  "weight": 2.0 },
      { "name": "base_share", "target": 0.225,       "tol": 0.015, "weight": 1.0 },
      { "name": "sd",         "target": 23.377,      "tol": 2.0,   "weight": 1.5 },
      { "name": "trig_1_in",  "target": 141.17,      "tol": 15.0,  "weight": 1.0 },
      { "name": "p1000x",     "target": 1.600261e-4, "logTol": 0.35, "weight": 2.0 },
      { "name": "ewin",       "target": 4.0,         "tol": 0.4,   "weight": 0.5 }
    ],
    "barriers": { "maxObservedBelowFractionOfCap": 0.90, "baseHitRateCeiling": 0.35 }
  },

  "stakeEngineSdk": {
    "repo": "github.com/StakeEngine/math-sdk",
    "sourceRead": ["optimization_program/src/main.rs", "optimization_program/src/setup.rs", "optimization_program/optimization_config.py"],
    "requires": { "python": ">=3.12", "rust": "cargo build --release for optimization_program" },
    "lutColumns": ["Simulation:int", "Weight:int", "Payout:float"],
    "initialWeight": 1,
    "rtpFromLut": "sum(w*x) / sum(w)",
    "outputs": ["config.json", "config_fe.json", "config_math.json", "books_<mode>.jsonl", "lookUpTable_<mode>_0.csv"],
    "decisionVariable": "one weight per DISTINCT payout value (books grouped in fence.win_dist keyed on f64 payout, sorted ascending)",
    "weightKernelVerbatim": "amps[n] * (1.0 + 20000.0 * (1.0/((stds[n]*(2.0*3.14)).sqrt())) * (2.71).powf(-0.5*((x-mus[n])/stds[n]).powf(2.0)))",
    "kernelQuirks": {
      "normaliser": "1/sqrt(std*6.28)  -- std is INSIDE the sqrt, not a true Gaussian normaliser; bump height scales as std^-0.5",
      "expBase": 2.71,
      "effectiveExponentFactor": 0.996949,
      "equivalentSigmaWidening": 1.00153,
      "gain": 20000
    },
    "scalingParamsLayout": "flat triples: params[3k]=win_lo, params[3k+1]=win_hi, params[3k+2]=multiplier; gated by apply_parms[k] = set of mixture components",
    "perPayoutJitter": "weight *= 1.0 + (U{-100..100}/100) * random_weights[j], StdRng seeded by random_seeds[j]",
    "ancestorDraws": {
      "mixtureSize": "U{5 .. max_trial_dist}",
      "amps": "U{1 .. 14} integers",
      "mus": "relative to fence target avg_win, or inside ConstructFenceBias.range with prob .prob",
      "stdWeightBreathing": { "min": 20, "max": 400, "stepFactor": "1 +/- 1/num_pigs^0.9" },
      "randomSeed": "U{0 .. 1000000000}",
      "giveUpAfter": "num_pigs * 100 iterations -> hard exit, means target RTP unreachable from the book set"
    },
    "geneticStages": ["create_ancestors", "breed_pigs -> combine_distributions", "volatility gate", "run_simulation", "create_show_pigs"],
    "breedInterpolation": "w = (avg_win - neg.rtp)/(pos.rtp - neg.rtp); new_amps = [pos.amps*w/pos.sum_dist, neg.amps*(1-w)/neg.sum_dist]; rtp = w*pos.rtp + (1-w)*neg.rtp EXACTLY",
    "rtpIsSolvedNotSearched": true,
    "selectRule": "keep if score != 0.0 && score >= best_score; finalists sorted by success_score desc",
    "scoreFunction": "final_score = sum_i (success[i]/trials) * test_spins_weights[i]; success counted when total_bank/(test_spins[i]*bet) >= pmb_rtp",
    "scoreCostPerCandidate": "trials * max(test_spins) weighted samples",
    "enhancedSimulation": "run_enhanced_simulation scores EVERY prefix length 1..max(test_spins) in parallel; use for reporting not search",
    "TRAP_m2mInert": "gate is `if !(median > 0.0 && (ratio<=min || ratio>=max))`. median==0 whenever >50% of spins pay zero, so min/max_mean_to_median are INERT on any high-volatility game. Ours: 76% dead spins -> inert.",
    "TRAP_nonDeterministic": "run_simulation and create_ancestors use thread_rng() (unseeded). Store the winning (amps,mus,stds,params,random_seeds,random_weights) vector, not just the CSV.",
    "constructParameters": ["num_show_pigs","num_pigs_per_fence","min_mean_to_median","max_mean_to_median","pmb_rtp","simulation_trials","test_spins","test_spins_weights","score_type","max_trial_dist"],
    "setupConfigFields": ["game_name","bet_type","num_show_pigs","num_pigs_per_fence","threads_for_fence_construction","threads_for_show_construction","score_type","test_spins","test_spins_weights","simulation_trials","run_1000_batch","path_to_games","min_mean_to_median","max_mean_to_median","pmb_rtp","max_trial_dist"],
    "constructConditions": ["rtp","av_win","hr","search_range","force_search"],
    "conditionsRule": "supply any TWO of rtp/av_win/hr (rtp = av_win * hr); hit rates across all criteria must sum to 1",
    "constructScalingKeys": ["criteria","scale_factor","win_range","probability"],
    "constructFenceBiasKeys": ["criteria","range","prob"],
    "distributionKeys": ["criteria","quota","win_criteria","conditions"],
    "forceKeys": ["force_wincap","force_freegame","reel_weights","mult_values"],
    "quotaIsSamplingNotProbability": true,
    "suggestedForOurGame": {
      "min_m2m": 5.0,
      "max_m2m": 9.0,
      "m2mNote": "inert unless zero-pay books are split into their own fence",
      "pmb_rtp": 0.5,
      "test_spins": [50, 100, 500, 2000],
      "test_spins_weights": [0.15, 0.25, 0.40, 0.20],
      "max_trial_dist": 15,
      "wincapQuota": 0.001,
      "freegameQuota": 0.10,
      "hitRateLever": "long test_spins + high pmb_rtp pushes the optimiser AWAY from a high hit rate"
    },
    "recommendedHybrid": "solve exact weight-per-payout curve with kl_allocate (3.3), least-squares fit a Gaussian mixture to log(weight) over the payout axis, seed the SDK population with it"
  },

  "solverRecipe": {
    "klAllocate": "p_i = q_i * exp(sum_k lambda_k g_k(i)) / Z; dual Psi(lam) = lam.c - lnZ; Newton with H = Cov_p(g)",
    "newtonIterationsTypical": [5, 15],
    "rowScalingRequired": true,
    "dampedStepMaxNats": 2.0,
    "integerWeightTotal": 1000000000000,
    "roundingMethod": "largest remainder, repair drift on highest-frequency low-payout row"
  },

  "certification": {
    "source": "Missouri 11 CSR 45-5.193 eff 2025-07-31; GLI-11 ch.3 equivalent structure",
    "theoreticalPreferred": "PAR sheets calculated by theoretical analysis where feasible",
    "simulationBar95CiHalfWidthPct": 0.01,
    "itlConfidenceLevel": 0.99,
    "itlRequiredSampleSizes": [10000, 100000, 1000000, 10000000, 100000000],
    "volatilityIndexFormula": "VI = 1.96 * SD_per_game, at 95% confidence, one line played",
    "ourViCurrent": 34.75,
    "ourViTarget": 60.98,
    "ciHalfWidthPp": {
      "formula": "z * SD / sqrt(n) * 100",
      "sd17_73_99pct": { "1e4": 45.67, "1e5": 14.44, "1e6": 4.567, "1e7": 1.444, "1e8": 0.457, "1e9": 0.144 },
      "sd31_11_99pct": { "1e4": 80.14, "1e5": 25.34, "1e6": 8.014, "1e7": 2.534, "1e8": 0.801, "1e9": 0.253 }
    },
    "spinsToMeetRegBarBySimulation": { "sd17_73": 1.21e11, "sd31_11": 3.72e11 },
    "conclusion": "a high-volatility slot cannot be certified by simulation; compute RTP exactly from the LUT",
    "topAwardOddsMustIncludeBonusRoute": true,
    "topAwardOddsFormula": "P(trigger) * sum_k P(k|trigger) * P(W >= Xcap | k)  +  P(Xcap from base)"
  },

  "acceptanceGates": {
    "lutRederivedRtpTolerance": 1e-9,
    "lutRederivedByIndependentScript": true,
    "rtpSimMustSitInsideCiForN": true,
    "reportEssWithAnyIsEstimate": true,
    "storeWinningParameterVectorWithCsv": true,
    "bucketHistogramAttached": true,
    "capOverP9999Band": [2.0, 3.0]
  }
}
```

---

## GAPS

- **`optimization_program/src/main.rs` was read line-by-line** for the kernel, the GA stages, the
  breeding interpolation, the volatility gate and both scoring functions — those are `[OFFICIAL]`
  and exact. Still unread: `exes.rs`'s fence/force parsing (only its struct list was seen), the
  interaction between `ConstructFenceBias` and `ConstructScaling` when both target the same
  win-range, and `docs/math_docs/optimization_section/distribution_optimization.pdf`, which is the
  authors' own derivation and may explain *why* the `1/√(σ·6.28)` kernel was chosen.
- **The m2m-inertness finding (§4.3b trap 1) is read from source but not empirically confirmed.**
  Run the SDK on a game with >50% dead spins, set an impossible m2m band, and check that
  candidates still pass. Ten minutes of work and it either confirms a real trap or retracts it.
- **`E[x | bucket]` is recovered, not measured.** The nine-way in-bucket consistency check passes,
  which is strong evidence, but within-bucket shape is unknown and it carries 13.5% of the
  variance. Re-run the simulator emitting per-bucket `E[x]` and `E[x²]` directly and this whole
  section becomes exact rather than bounded.
- **C7 (base/feature RTP split) cannot be expressed on the measured bucket vector** because that
  vector merges base and feature. Needs a two-mode formulation with disjoint outcome sets, which
  needs a re-run of the simulator emitting the split histogram.
- **`s`, the share of RTP above 500×, is an unmade product decision.** §7.5 sweeps it and shows
  the whole range 0.15–0.70 costs essentially the same KL, so the maths will not choose for you.
  `s = 0.35` is flagged as a defensible first target on judgement alone `[ESTIMATE]`. What is
  missing is the comparison data: measure `s` for three or four reference games (Nolimit, Hacksaw,
  Push) from their published bucket tables and pick by benchmark, not by taste.
  `02-benchmark-table-modern-slots.md` is where that belongs.
- **No level-1 realisation has been attempted.** Everything in §7.3 is a target vector. Whether
  the current engine — independent weighted cells, ways pays, additive multiplier — can *reach*
  `p(1000×+) = 3.5 × 10⁻⁴` is unknown, and doc 01 §5.2 suggests it cannot without a multiplicative
  multiplier. The annealer in §5.3 has not been run.
- **The variance-reduction factors in §6.3 are computed on the trigger indicator only**
  (`1[k ≥ 3]`), not on the payout tail `1[W ≥ T]`. The true VRF for the deep tail will differ —
  probably larger, since the tail correlates more strongly with scatter count. Measure it.
- **The certification numbers in §8.1 are from Missouri 11 CSR 45-5.193**, which is explicit and
  numeric. GLI-11 v2.1 chapter 3 was fetched but the PDF did not decode, so **no GLI-11 clause
  number is quoted anywhere in this document** — the claim that GLI-11 imposes the same structure
  is `[ESTIMATE]`. Get a readable copy of GLI-11 v3.0 and v2.1 ch.3 and replace §8.1 with clause
  numbers before showing it to a lab. The same applies to the target market's own rules: MGA,
  UKGC RTS, and Ontario iGO each differ on whether simulated RTP is admissible at all.
- **The volatility-index definition `VI = 1.96 × SD` is the standard PAR-sheet convention** and
  matches the regulation's "95% confidence, one line played" wording, but the exact per-jurisdiction
  definition (some use SD of net result rather than of payout) has not been checked.
- **`SD_max = √(R(X_cap − R))` assumes the cap is a hard truncation at a single value.** Games that
  cap by clamping (paying exactly `X_cap` and no more) satisfy this; games that cap by terminating
  the feature early have a slightly different bound. Ours clamps. `[MEASURED]`
