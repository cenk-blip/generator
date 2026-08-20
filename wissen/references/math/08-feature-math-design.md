# Feature math design — building a payout distribution with the shape you want

Read `01-volatility-and-distribution-shaping.md` first. That document diagnoses *what is wrong*
with Chain Games. This one is the construction manual: how to make a free-spins or bonus feature
land on a chosen payout distribution instead of whatever the parameters happen to produce.

Everything here is validated against the real `SLOT 1/src/math.js`. The analytic model in §3–§5
reproduces the owner's 50M-spin measurement to within 1% on the mean and 5% on p99.9. That
matters: it means you can **design the tail on paper and only simulate to confirm**, instead of
guessing parameters and re-running 50M spins each time.

Confidence tags: `[IDENTITY]` mathematically necessary · `[DERIVED]` computed here from stated
inputs · `[MEASURED]` from our own engine or the owner's 50M-spin run · `[PROBE]` measured here
by running `src/config.js` rules over 3 000 000 bought features · `[BENCHMARK]` industry
reference · `[ESTIMATE]` informed judgement.

---

## 1. The feature is a random sum of random products

Every free-spins feature, without exception, is this object:

```
W  =  Σ (i = 1 … N)   M_i · X_i
```
`[IDENTITY]`

- `N` — number of spins actually played. Random if retriggers exist.
- `M_i` — multiplier in force on spin `i`. May be deterministic in `i` (a schedule), random, or
  a state variable that depends on history.
- `X_i` — raw win on spin `i` before the multiplier, in units of stake.

Three distributions, one product, one sum. Every design decision you can make is a decision
about one of the three, and the whole art is knowing which one controls the tail.

### The two scheduling quantities you actually need

If the multiplier is a deterministic function of the spin index (which covers additive,
multiplicative-constant and any fixed ladder), define:

```
Q(n)   =  Σ (i = 1 … n)  m_i          "multiplier-spins"
Q₂(n)  =  Σ (i = 1 … n)  m_i²
```
`[IDENTITY]`

Then, with `X` independent of `N`:

```
E[W]    =  E[X] · E[Q(N)]
Var[W]  =  Var[X] · E[Q₂(N)]   +   E[X]² · Var[Q(N)]
              ↑ per-spin win channel      ↑ length / multiplier channel
```
`[IDENTITY]` (conditional-variance decomposition on `N`)

**The two variance terms are the whole design conversation.** If the first term dominates, your
tail is the tail of a single big spin and the feature is basically a base spin with extra steps.
If the second dominates, your tail is the tail of *feature length*, and the retrigger rule is
your real volatility knob.

### Our game, decomposed — every input measured `[PROBE]`

Per free-spin board, over 20 000 000 boards run against `src/config.js` rules:
```
E[X]  = 0.226370×      Var[X] = 0.35049      SD[X] = 0.5920×      CV = 2.615
largest single raw board win observed in 20M boards:  76.0×
```

With `E[Q(T)] = 440.131`, `Var[Q(T)] = 451 892`, `E[Q₂(T)] = 23 373` `[DERIVED]`:

| Term | Value | Share of Var[W] |
|---|---|---|
| `E[X]² · Var[Q(T)]` — length / multiplier channel | 23 157 | **73.9%** |
| `Var[X] · E[Q₂(T)]` — per-spin win channel | 8 192 | 26.1% |
| Total `Var[W]` | 31 348 → **SD = 177.05×** | 100% |

Direct measurement of `SD[W]` over 3 000 000 bought features: **175.49×** `[PROBE]`. The
identity reproduces it to 0.9%.

Three quarters of Chain Games' feature variance comes from *how long the feature runs*, not from
what any single spin pays. That single fact is why §3 (the retrigger branching process) is the
longest section in this document.

There is also no "one lucky spin" escape route: the largest raw board win in 20 million boards
was 76×, so even the single-big-jump path needs a high multiplier, which needs a long feature.
**Both routes to a big feature go through length.**

### When the sum is *not* separable

`X ⊥ N` fails whenever the thing that extends the feature also occupies grid space. In our game
scatters do exactly that — they take a cell that could have held a paying symbol:

| Scatters on the spin | `E[X | S=s]` | relative to average |
|---|---|---|
| 0 | 0.2447× | 1.080 |
| 1 | 0.1974× | 0.872 |
| 2 (retrigger +5) | 0.1578× | 0.697 |
| 3 (retrigger +10) | 0.1255× | 0.554 |
| 4 | 0.0982× | 0.434 |
| 5 | 0.0663× | 0.293 |
| all spins | 0.2265× | 1.000 |

`[PROBE]` — 45.0M free-spin boards.

Each scatter on the board costs about **20% of that spin's raw win** `[PROBE]`. So long features
are built out of slightly below-average spins. The effect is real but second-order: it moves the
effective per-spin win from 0.2311× at `T=10` to 0.2202× at `T=120`, a 4.7% decline over a 12×
change in length `[PROBE]`. Ignore it in design, restore it in the final simulation.

---

## 2. Feature length as a branching process — the general machinery

A retrigger rule is a Galton–Watson branching process. Each spin played is an "individual"; the
extra spins it awards are its "offspring". The total number of spins played is the **total
progeny**. This is not an analogy — the map is exact, and it hands you closed forms for
everything.

### Setup

Let each spin award `c_k` extra spins with probability `p_k`. Offspring pgf:

```
f(s)  =  Σ_k  p_k · s^(c_k)          m = f'(1) = Σ_k p_k c_k
```
`[IDENTITY]`

`m` is the mean extra spins per spin. **`m` must be < 1.** At `m ≥ 1` the feature has positive
probability of never ending and only `maxSpins` stops it — the distribution becomes a spike at
the cap and the RTP is set by the cap, not by the design. Check this first, always.

### Moments

With an award of `n₀` spins on trigger:

```
E[T]    =  n₀ / (1 − m)
Var[T]  =  E[n₀] · σ² / (1 − m)³   +   Var[n₀] / (1 − m)²
```
where `σ² = Var(offspring) = Σ p_k c_k² − m²`. `[IDENTITY]`

Note the `(1−m)³`. Variance blows up *cubically* as you approach the critical point, while the
mean only blows up linearly. Pushing `m` from 0.33 to 0.50 raises `E[T]` by 50% and raises
`Var[T]` by 240%. Retrigger rate is a volatility knob far more than a length knob.

### Exact distribution — Otter–Dwass

```
P(T = n | n₀ ancestors)  =  (n₀ / n) · P(S_n = n − n₀)
```
where `S_n` is the sum of `n` i.i.d. offspring draws. `[IDENTITY]`

For a three-valued offspring `{0, +u, +v}` with probabilities `{c, a, b}` this is a finite
double sum you can evaluate in closed form — no simulation:

```python
from math import lgamma as lgam, exp, log
def P_T(n, n0, a, b, c, u=5, v=10):
    d = n - n0
    if d % u: return 0.0            # support is n0, n0+u, n0+2u, ...
    k, s = d // u, 0.0
    for j in range(0, k // 2 + 1):          # j spins awarded +v
        i = k - 2 * j                        # i spins awarded +u  (u=5, v=10 => v=2u)
        z = n - i - j                        # spins awarding nothing
        if z < 0: continue
        s += exp(lgam(n+1) - lgam(i+1) - lgam(j+1) - lgam(z+1)
                 + i*log(a) + j*log(b) + z*log(c))
    return (n0 / n) * s
```
`[DERIVED]` — this is the whole feature-length distribution, exact to machine precision, for any
`n` you care about including `n = 200` where simulation would need 10¹⁰ features.

### Tail of the feature length

The total progeny of a subcritical branching process has an **exponential tail with a `n^(−3/2)`
correction**:

```
P(T ≥ t)  ≈  K · t^(−3/2) · e^(−γ t)
```
`[IDENTITY]` (Otter–Dwass + saddle point)

`γ` is the single most important number in feature design. Get it from the singularity of the
total-progeny pgf:

```
solve  f(w*) = w* · f'(w*)      for w* > 1
then   s* = w* / f(w*)          and   γ = ln s*
```
`[IDENTITY]`

`s*` is the radius of convergence of the total-progeny pgf `F(s)`, which means:

> **`E[g^T]` is finite if and only if `g < s*`.**

That one line is the bridge between the retrigger rule and the multiplier rule, and §6 is built
on it.

### γ for candidate retrigger rules in our game `[DERIVED]`

Computed with our measured scatter probabilities (`P(S=2) = 0.052314`, `P(S≥3) = 0.0070838`):

| Retrigger rule | `m` | `E[T]/n₀` | `s*` | `γ` | length half-life | `g_max` at α=2.5 |
|---|---|---|---|---|---|---|
| 3sc:+5 only | 0.0354 | 1.037 | 1.6410 | 0.4953 | 1.4 spins | 1.219 |
| 2sc:+2, 3sc:+5 | 0.1400 | 1.163 | 1.4565 | 0.3760 | 1.8 spins | 1.162 |
| 3sc:+10 only | 0.0708 | 1.076 | 1.1928 | 0.1763 | 3.9 spins | 1.073 |
| 2sc:+3, 3sc:+5 | 0.1924 | 1.238 | 1.3096 | 0.2697 | 2.6 spins | 1.114 |
| **OURS 2sc:+5, 3sc:+10** | **0.3324** | **1.4979** | **1.07663** | **0.073836** | **9.39 spins** | **1.0300** |
| 2sc:+8, 3sc:+15 | 0.5248 | 2.104 | 1.0191 | 0.01891 | 36.7 spins | 1.0076 |
| 2sc:+10, 3sc:+20 | 0.6648 | 2.983 | 1.0063 | 0.00631 | 109.8 spins | 1.0025 |

Read the table as: **every extra 9.39 spins of feature length is half as likely as the previous
9.39** in our game `[DERIVED]`. Awarding retriggers on 2 scatters (not just 3) is what pushed us
from `γ = 0.176` to `γ = 0.0738` — it more than doubled the length half-life and is the single
reason the feature has a tail at all.

---

## 3. Our retrigger rule, derived exactly

Chain Games fills **25 independent weighted cells**, not reel strips. Symbol weights sum to
`26+24+22+16+13+10+8+5+2 = 126`, so `p = 2/126 = 0.0158730` per cell for a scatter `[MEASURED]`.
Scatter count per board is `Binomial(25, 2/126)`, truncated at `MAX_SCATTERS = 5`.

| `s` | `P(S = s)` derived | `P(S = s)` probe |
|---|---|---|
| 0 | 0.670314 | 0.670180 |
| 1 | 0.270288 | 0.270380 |
| 2 | 0.052314 | 0.052354 |
| 3 | 0.0064689 | 0.0064804 |
| 4 | 0.00057385 | 0.00057400 |
| 5+ | 0.0000411 | 0.0000400 |

`[DERIVED]` vs `[PROBE]` (45.0M boards). Four-digit agreement.

```
P(trigger)  =  P(S ≥ 3)  =  0.0070838   =  1 in 141.2
```
`[DERIVED]` — the owner measured 1 in 141. `[MEASURED]`

### The branching numbers

Offspring distribution during free spins (`retriggerByScatters = {2:+5, 3:+10}`):

```
0  extra spins  w.p.  c = 0.9406024
+5 extra spins  w.p.  a = 0.0523138      (exactly 2 scatters)
+10 extra spins w.p.  b = 0.0070838      (3 or more scatters)

m   = 5a + 10b = 0.3324073
σ²  = 25a + 100b − m² = 1.9057333
```
`[DERIVED]`

```
E[T] / n₀      = 1 / (1 − 0.3324073)          = 1.497919
Var[T] / n₀    = 1.9057333 / (1 − 0.3324073)³ = 6.405123
```

**Bought feature** (forced 3 scatters, `n₀ = 10`):
```
E[T]  = 14.9792 spins        SD[T] = 8.0032 spins
```
`[DERIVED]` — probe measured `E[T] = 14.9861` `[PROBE]`.

**Natural trigger** — `n₀` is itself random: 10 spins w.p. 0.913195, 12 w.p. 0.081009,
15 w.p. 0.005796 (conditioning `P(S=3),P(S=4),P(S≥5)` on trigger):
```
E[n₀] = 10.19109      Var[n₀] = 0.43292
E[T]  = 15.2653 spins
```
`[DERIVED]` — the owner measured **15.3** `[MEASURED]`. Match to 0.2%.

### The length distribution, exact `[DERIVED]`

Support is `{10, 15, 20, 25, …}` for a bought feature (every retrigger is a multiple of 5).

| `t` | `P(T = t)` | `P(T ≥ t)` |
|---|---|---|
| 10 | 0.542077 | 1.000000 |
| 15 | 0.221974 | 0.457923 |
| 20 | 0.108481 | 0.235950 |
| 30 | 0.0298 | 0.0714775 |
| 40 | 0.00977 | 0.0242218 |
| 60 | 0.00128 | 0.0033260 |
| 80 | 1.94e−4 | 5.21692e−4 |
| 100 | 3.20e−5 | 8.83826e−5 |
| 120 | 5.55e−6 | 1.57489e−5 |
| 150 | 4.30e−7 | 1.26293e−6 |
| 200 | 6.9e−9 | 2.10241e−8 |

Asymptotic fit, accurate to ±12% for `t ∈ [50, 150]`:
```
P(T ≥ t)  ≈  140 · t^(−3/2) · e^(−0.073836 t)
```
`[DERIVED]`

**54.2% of bought features are exactly 10 spins.** The other 45.8% carry essentially the whole
tail.

---

## 4. Multiplier schedule × feature length — why our additive game *does* have a tail

The claim "additive multipliers cannot produce a heavy tail" (asserted in
`01-volatility-and-distribution-shaping.md` §3) is **false when retriggers exist**, and here is
exactly why.

Our schedule is `m_i = 2 + 3(i−1) = 3i − 1` `[MEASURED]`. So:

```
Q(t)  =  Σ (i=1…t) (3i − 1)  =  (3t² + t) / 2
```
`[IDENTITY]`

**`Q` is quadratic in `T`.** Spin count and multiplier do not add — they multiply, because
running one more spin both adds a spin *and* raises the multiplier that every later spin will
use. That is the compounding mechanism, and it is present in an "additive" design.

Sanity: `Q(10) = 155` — the multipliers 2, 5, 8, …, 29 sum to 155. ✓

### The mean falls straight out `[DERIVED]`

```
E[Q(T)] | n₀ = 10        =  440.131
E[Q(T)] | natural trigger =  456.544
E[X] per free spin        =  0.2265×   (same reels as base game — verified in math.js)

E[W | buy]      = 0.2265 × 440.131 = 99.69×      probe: 99.82×   owner: 99.55×
E[W | natural]  = 0.2265 × 456.544 = 103.41×
feature RTP     = 0.0070838 × 103.41 = 73.25%    owner: 73.30%
```

**A closed form written on paper reproduces a 50-million-spin measurement to 0.05 percentage
points.** No simulation was needed to get the feature RTP.

### The tail class

`T` has an exponential tail (rate `γ`). `W ≈ X̄ · Q(T) ≈ (3X̄/2) T²`. Invert:

```
T(w)  =  sqrt( 2w / (3 X̄) )  =  1.71562 · sqrt(w)          (X̄ = 0.2265)

P(W > w)  ≈  K · T(w)^(−3/2) · e^(−γ T(w))
          ≈  62.3 · w^(−3/4) · exp( −0.126674 · sqrt(w) )
```
`[DERIVED]`

This is a **stretched exponential — a Weibull tail with shape parameter β = 1/2.** Much heavier
than exponential, lighter than a power law. Every moment is finite, so RTP and SD both exist and
simulations converge, but the p99.99 sits 31× above the mean.

### The local Pareto index — the number to quote in design reviews

For any distribution define the *local* tail index:

```
α_eff(w)  =  −d ln P(W > w) / d ln w
```
`[IDENTITY]`

It is the power-law exponent the tail is behaving like *at that payout*. For our game:

```
α_eff(w)  =  0.75  +  0.063337 · sqrt(w)
```
`[DERIVED]`

| `w` | `α_eff` | reading |
|---|---|---|
| 100× | 1.38 | locally heavier than Pareto-1.5 |
| 500× | 2.17 | |
| 1 000× | 2.75 | Nolimit-class locally |
| 3 713× (our p99.99) | 4.61 | stiffening |
| 10 000× (our cap) | 7.08 | effectively a wall |

**The tail stiffens as you go out.** That is the signature of a Weibull tail and it is exactly
why the 10 000× cap is never hit: by the time you reach it, the distribution is behaving like
Pareto-7.

### The hierarchy every designer should memorise `[IDENTITY]`

| Structure | Tail | `α_eff(w)` grows like | Heaviness |
|---|---|---|---|
| Multiplier multiplies by constant `g` each spin, length geometric | Pareto | **constant** | heaviest |
| Multiplier is a product of random factors, length fixed | Lognormal | `ln w` | very heavy |
| **Multiplier additive, length exponential-tailed (OURS)** | **Weibull β=½** | **`√w`** | **heavy** |
| Multiplier constant, length exponential-tailed | Exponential | `w` | moderate |
| Multiplier constant, length fixed | Gaussian-ish | `w²` | light |

Whether a design has a tail is *not* "additive vs multiplicative". It is **which channel is
exponential and how the schedule maps that channel onto payout.** Additive schedule + random
length = quadratic map = √w. Multiplicative schedule + random length = exponential map =
constant α. Additive schedule + fixed length = no tail at all.

---

## 5. The full analytic feature distribution, validated

### Method: analytic `T`, empirical `X`

```
P(W > w)  =  Σ_t  P(T = t) · P( Σ(i=1..t) m_i X_i  >  w )
```
`[IDENTITY]`

- `P(T = t)` from Otter–Dwass — exact, no sampling, valid to 1e−12.
- The inner term by FFT convolution of the empirical `X` distribution scaled by each `m_i`, or —
  much cheaper and good enough for design — by treating `X` as its mean.

### Deterministic-`X` approximation vs the real engine `[DERIVED]` vs `[PROBE]`

| Quantile | `W = X̄·Q(T)` (paper) | real engine, 3M buys | ratio | owner, 500k buys |
|---|---|---|---|---|
| mean | 99.69× | 99.82× | 1.001 | 99.55× |
| p50 | 35.1× | 47.18× | 1.34 | 47.12× |
| p90 | 215.2× | 223.3× | 1.04 | — |
| p99 | 693.1× | 822.8× | 1.19 | 823× |
| p99.9 | 1 672.7× | 1 956.3× | 1.17 | 1 971× |
| p99.99 | 3 077.0× | 3 834.5× | 1.25 | 3 713× |
| p99.999 | 5 322.8× | 6 407.9× | 1.20 | — |
| SD | 152.3× | 175.5× | 1.15 | — |
| P(W ≥ 1000×) | — | 1 in 158 | — | 1 in 157 |
| P(W ≥ 5000×) | — | 1 in 36 140 | — | — |
| cap hits | 1 in 6.2M | 1 in 3.0M | — | 0 in 500k |

**Design rule:** compute the deterministic-`X` quantile analytically, then multiply by **1.19**
for anything above p99 `[DERIVED, calibration]`. That gets you within 5% without simulating.
The median needs the full convolution (the point-mass artefact at `T=10` distorts it badly) —
but nobody designs against a median.

### The effective per-spin win is flat in `T` `[PROBE]`

| `T` | `P(T)` | `E[W \| T]` | `E[W\|T] / Q(T)` |
|---|---|---|---|
| 10 | 0.5418 | 35.82× | 0.2311 |
| 20 | 0.1079 | 138.29× | 0.2267 |
| 40 | 0.00976 | 542.39× | 0.2241 |
| 60 | 0.00124 | 1 207.81× | 0.2224 |
| 80 | 1.80e−4 | 2 133.83× | 0.2214 |
| 120 | 8.33e−6 | 4 769.76× | 0.2202 |

`W = X̄ · Q(T)` holds with `X̄` drifting only 4.7% across a 12× range of `T`. The
`W ≈ X̄ Q(T)` model is not an approximation you tolerate — it is essentially the truth.

### What a p99.99 feature actually is

`W = 3 713×` needs `Q(T) = 3713/0.2265 = 16 393`, i.e. `T ≈ 104 spins`, i.e. **six to eight
retrigger events in one feature** `[DERIVED]`. `P(T ≥ 105) = 5.72e−5` `[DERIVED]` — order 1e−4
once per-spin win variance is included. Consistent.

This is worth saying plainly to anyone designing the presentation layer: **our biggest wins are
long features, not big spins.** The counter reading "spin 87 of 104, multiplier 260×" is the
whole show. Design the retrigger celebration accordingly.

---

## 6. Multiplier growth rules compared, with real math

All rows below run on **our exact `T` distribution** (`n₀ = 10`, `γ = 0.073836`) and our
`X̄ = 0.2265`, so they are directly comparable to our shipped game. Cap = 10 000×.

`shape = p99.99 / mean` — the scale-free measure of tail heaviness. It is invariant to pay-table
scaling, which makes it the only honest cross-design comparison.

| # | Rule | `Q(t)` | mean | p99 | p99.9 | p99.99 | **shape** | cap loss |
|---|---|---|---|---|---|---|---|---|
| A | **additive +3, start 2 (OURS)** | `(3t²+t)/2` | 99.69× | 693× | 1 673× | 3 077× | **30.9** | 0.000% |
| A′ | additive +1, start 1 | `t(t+1)/2` | 34.36× | 234× | 563× | 1 033× | 30.1 | 0.000% |
| A″ | additive +6, start 2 | `3t²−t` | 388.6× | 2 742× | 6 643× | 12 244× | 31.5 | 0.19% |
| R | resetting flat ×2 | `2t` | 6.79× | 20× | 32× | 43× | 6.3 | 0.000% |
| R′ | resetting random, mean 15.5 | `15.5t` | 52.59× | 158× | 246× | 334× | 6.3 | 0.000% |
| C | mult ×1.020/spin, start 2 | `2(g^t−1)/(g−1)` | 8.27× | 33× | 68× | 126× | 15.2 | 0.00% |
| C | mult ×1.030/spin, start 2 | ″ | 9.28× | 42× | 105× | 235× | 25.3 | 0.00% |
| C | mult ×1.040/spin, start 2 | ″ | 10.56× | 55× | 165× | 459× | 43.4 | 0.01% |
| C | mult ×1.050/spin, start 2 | ″ | 12.28× | 72× | 267× | 924× | 75.3 | 0.21% |
| C | mult ×1.060/spin, start 2 | ″ | 14.82× | 96× | 439× | 1 907× | 128.7 | 1.56% |
| C | mult ×1.070/spin, start 2 | ″ | 19.43× | 129× | 731× | 3 997× | 205.7 | 8.23% |
| C | mult ×1.0766/spin (α→1) | ″ | 28.81× | 158× | 1 031× | 6 556× | 227.6 | **28.4%** |
| D | mult random, ×1.30 w.p. 0.25 | — | 19.88× | 165× | 930× | 4 617× | 232.2 | 4.21% |
| D | mult random, ×1.55 w.p. 0.15 | — | 23.96× | 200× | 1 267× | 7 523× | 313.9 | 8.56% |
| D | mult random, ×2.00 w.p. 0.08 | — | 21.22× | 180× | 1 190× | 8 635× | 406.9 | 4.23% |
| E | ladder ×2 per level, λ=0.10, K=6 | — | 17.21× | 137× | 688× | 1 412× | 82.1 | 0.00% |
| E | ladder ×2 per level, λ=0.10, K=10 | — | 18.72× | 137× | 802× | 4 564× | 243.8 | 1.08% |
| E | ladder ×3 per level, λ=0.06, K=5 | — | 8.42× | 61× | 332× | 1 446× | 171.7 | 0.00% |
| E | ladder ×1.5 per level, λ=0.20, K=12 | — | 22.32× | 201× | 1 278× | 2 748× | 123.1 | 0.00% |

`[DERIVED]` — rows A, A′, A″, R, R′, C, E exact; rows D by 200k-trial Monte Carlo on the exact
`T` distribution.

### A — additive constant

```
m_i = m₀ + d(i−1)        Q(t) = m₀ t + d·t(t−1)/2
E[W] = X̄ (m₀ E[T] + d(E[T²] − E[T])/2)
```
Tail: **Weibull, β = ½**. `α_eff(w) = 3/4 + (γ/2)·√(2w/d X̄)`.
Mean scales linearly in `m₀` and `d`; shape is **invariant** to both — rows A, A′, A″ all sit at
shape ≈ 30–31 `[DERIVED]`. **You cannot buy tail with a bigger additive increment.** You only buy
RTP, which you then have to give back by lowering the pay table.

### B — additive random

```
m_i = m₀ + Σ(j<i) D_j ,  D_j i.i.d.
```
`E[Q(t)]` is identical to case A with `d = E[D]`. The extra variance from the increment path is
`O(t^1.5)` against a `O(t²)` mean, so it vanishes asymptotically.

> **Randomising an additive increment does not change the tail class.** Shape stays ≈ 31.

The one exception that matters: if `D` is itself heavy-tailed with index `α_D` (e.g. a rare
"+500 multiplier" symbol), the multiplier inherits `α_D` and `W` becomes power-law with index
`α_D`. A rare huge additive jump is a *different mechanism* from a random additive increment.
That is how you use case B to get a tail — one jackpot-sized addend, not a wider uniform.

### C — multiplicative constant

```
m_i = m₀ g^(i−1)        Q(t) = m₀ (g^t − 1)/(g − 1)
E[Q(T)] = m₀ ( F(g)^n₀ − 1 ) / (g − 1)      F = total-progeny pgf
```
`[IDENTITY]`

**Convergence condition: `E[g^T] < ∞  ⟺  g < s*`.** For our retrigger rule `s* = 1.076630`, so a
per-spin growth factor above **+7.66%** makes the feature's expected value infinite before the
cap `[DERIVED]`.

**Tail index:**
```
α  =  γ / ln g          ⟺        g  =  exp(γ / α)
```
`[IDENTITY]` — this is the central design equation of multiplicative features.

For our `γ = 0.073836` `[DERIVED]`:

| target `α` | `g` | what it means |
|---|---|---|
| 1.0 | 1.0766 | mean diverges. Unbuildable. |
| 1.5 | 1.0501 | mean finite, variance infinite. Sim never converges. |
| 2.0 | 1.0376 | variance just barely finite |
| 2.5 | 1.0300 | **buildable heavy-tail zone** |
| 3.0 | 1.0250 | Hacksaw-ish |
| 4.0 | 1.0186 | tail starts to feel thin |

**The retrigger rule and the growth factor are not independent knobs.** They trade off through
`α = γ / ln g`. Make retriggers more generous (lower `γ`) and you must make the multiplier grow
*more slowly* or the game becomes uncertifiable. This is the single most useful relation in the
document.

### D — multiplicative random

```
m_i = m₀ · Π(j<i) G_j ,  G_j i.i.d. ≥ 1
```
Tail index solves
```
E[ G^α ]  =  s*  =  e^γ
```
`[IDENTITY]` (Kesten / Goldie-type: `Σ_n P(T=n) E[G^α]^n` converges iff `E[G^α] < s*`).

Case C is the special case `G ≡ g`, giving `g^α = e^γ` ⟹ `α = γ/ln g`. ✓

**Jensen's direction, and it flips at α = 1:**

| | `E[G]` | `α` |
|---|---|---|
| `G ≡ 1.0376` deterministic | 1.0376 | **2.000** |
| `G ∈ {1, 1.2}`, p(1.2) = 0.1882 | 1.0376 | **1.874** |
| `G ≡ 1.08` deterministic | 1.08 | 0.959 |
| `G ∈ {1, 2}`, p(2) = 0.08 | 1.08 | 0.969 |

`[DERIVED]`

> **At the same mean growth rate, a randomised multiplicative factor gives a heavier tail
> whenever `α > 1`, and a lighter one when `α < 1`.** Every buildable design has `α > 1`.
> Therefore: randomise the growth factor. It is free tail.

Concretely — replacing a flat ×1.0376/spin with "×1.2 on 18.8% of spins, ×1 otherwise" drops
`α` from 2.000 to 1.874 at identical RTP `[DERIVED]`. And it is also a far better *feel*: a
discrete upgrade event beats an invisible 3.76% drift.

### E — level-based / upgrade ladders

```
L_k = L₀ g^k ,  advance one level w.p. λ per spin,  hard cap at level K
```
While below the cap this behaves as case C with effective per-spin growth `g^λ`:
```
α  =  γ / (λ ln g)          (uncapped region)
```
`[DERIVED]`

Above the cap the multiplier is constant at `L_K` and `Q(t)` reverts to linear — the tail
collapses back to **exponential**. So:

> **A capped ladder is a power-law tail with a deliberate off-switch.** `K` sets the payout at
> which the tail stops being a power law:
> ```
> W_crossover  ≈  X̄ · L₀ (g^K − 1) / (g^λ − 1)
> ```

Compare rows E in the table: identical `L₀=2, g=2, λ=0.10`, only `K` changes from 6 to 10 —
p99.99 moves from 1 412× to 4 564×, shape from 82 to 244, cap loss from 0.00% to 1.08%
`[DERIVED]`. **`K` is the cleanest tail knob in the entire document** because it moves the tail
without moving the mean much (17.21× → 18.72×, +8.8%).

This is why level systems are everywhere in modern design. They give you an explicitly bounded
heavy tail: heavy where the player lives, controlled where the regulator looks.

---

## 7. Design levers ranked by effect on the tail

Ranked by `∂(shape) / ∂(lever)`, holding RTP fixed by rescaling the pay table. `[DERIVED]`

| # | Lever | Effect on shape | Effect on mean | Cost to change |
|---|---|---|---|---|
| 1 | **Multiplier growth law** (additive → mult / ladder) | 31 → 80–400 | rescale | rewrite the FS loop |
| 2 | **Ladder cap `K`** (if level-based) | 82 → 244 for `K` 6→10 | +9% | one constant |
| 3 | **Growth factor `g`** | `α = γ/ln g`, shape ∝ roughly `e^(3/α)` | large | one constant |
| 4 | **Retrigger generosity** (`γ`) | changes `α` for every rule at once | `1/(1−m)` on length | one table |
| 5 | **Randomise `G`** at fixed mean | +7% heavier per unit of `Var(G)` when `α>1` | 0 | one weight table |
| 6 | **Persistence** (reset → carry) | 6.3 → 30.9 | ×14.7 | one line |
| 7 | Rare heavy additive jump | converts Weibull → Pareto | small | one symbol |
| 8 | Spin award `n₀` | ~flat (shape is scale-free) | ∝ `n₀²` when additive | one table |
| 9 | Starting multiplier `m₀` | ~flat | ∝ `m₀` | one constant |
| 10 | Per-spin win distribution `X` | 25% of our variance; moves p99+ by ~19% | 0 | reel weights |
| 11 | Win cap `C` | truncates only | −cap loss | one constant |

Levers 8, 9 and 11 are the ones people reach for first and they are the three that do the least.

---

## 8. Persistent vs resetting multipliers

**Resetting** (multiplier applies to one spin then reverts): `W = Σ M_i X_i` with `M_i` i.i.d.
```
E[W]   = E[N] · E[M] · E[X]
Var[W] = E[N]·Var(MX) + Var(N)·E[MX]²
P(W>w) ≈ E[N] · P(M X > w)          for large w  (single-big-jump principle)
```
`[IDENTITY]`

The tail of a resetting feature is the tail of **one spin**. Retriggers barely help: they add a
linear factor `E[N]` in front, not an exponent. Rows R and R′ both sit at shape **6.3** —
identical, because shape is scale-free and neither rule has a compounding channel `[DERIVED]`.

**Persistent** (multiplier carries across spins): `Q(T)` is a superlinear function of `T` and the
whole analysis of §4–§6 applies.

### What persistence is worth in our game `[DERIVED]`

| Model | `E[Q(T)]` | `E[W]` | feature RTP | shape |
|---|---|---|---|---|
| multiplier resets to 2 every spin | 29.96 | 6.79× | 4.9% | 6.3 |
| our persistent +3 additive | 440.13 | 99.69× | 73.3% | 30.9 |
| ratio | **×14.7** | ×14.7 | | ×4.9 |

Turning off persistence in Chain Games would collapse the feature from 73.3% of RTP to 4.9%.
Persistence is not a flourish — in an additive design it *is* the feature.

### Does the multiplier persist across a retrigger?

This is the design question that actually decides whether an additive game has a tail.

- **Carries through retriggers (ours)** — `Q(T)` quadratic → Weibull β=½ → shape 30.9.
- **Resets on retrigger** — each retrigger segment is an independent `Q(n₀)`, so
  `W = Σ_segments X̄·Q(n₀_j)` — a compound sum of *bounded* terms → tail reverts to
  **exponential**, shape drops to roughly `E[T]/n₀ · shape(fixed length)` ≈ 8–10 `[ESTIMATE]`.

Same increment, same retrigger rate, three-fold difference in tail. **Carrying the multiplier
through the retrigger is the single highest-leverage line of code in an additive free-spins
feature.**

---

## 9. Feature levels and upgrades — buildable spec

A level system is a second, coarser state machine layered on the multiplier. Three parameters
control everything:

```
L_k   = level values             (usually L₀ g^k, sometimes hand-authored)
λ     = P(advance one level per spin)   — or a collect-N-symbols rule
K     = number of levels
```

### Collect-N advancement

If a level needs `c` collect symbols and each spin lands `Y ~ Poisson(μ_c)` of them, the number
of spins to advance is `NegBin`-ish with mean `c/μ_c`, so `λ = μ_c / c`. Level after `t` spins is
`min(K, Binomial-ish(t, λ))` and:

```
E[Q(t)]  =  Σ (i=0…t−1)  Σ (k=0…K)  P(level = k at spin i) · L₀ g^k
```
`[IDENTITY]` — a `t × K` DP, ~microseconds. Exact, no simulation.

### Worked ladder for Chain Games `[DERIVED]`

Target: keep RTP, move shape from 31 to ~120, keep cap loss under 0.5%.

```
L₀ = 2,  g = 1.5,  λ = 0.20,  K = 12       →  L_K = 2 × 1.5^12 = 259.4
E[W] = 22.32×    p99 = 201×   p99.9 = 1 278×   p99.99 = 2 748×   shape = 123   cap loss 0.00%
```
Rescale the pay table by `99.69/22.32 = 4.47×` to restore the current feature RTP; every quantile
scales with it:
```
mean 99.7×   p99 897×   p99.9 5 710×   p99.99 12 280×    (cap loss then ≈ 1.9%)
```

`λ = 0.20` with a collect rule means one collect symbol every 5 spins on average, or `c = 3`
collects with `μ_c = 0.6` collect symbols per spin `[DERIVED]`. That is a legible, animatable
rate — the player sees a level-up roughly twice in a 10-spin feature.

### Why the ladder beats raw multiplicative growth

Raw multiplicative growth at the same shape (`g = 1.06`, α = 1.27) loses **1.56%** of feature RTP
to the cap and has infinite variance. The capped ladder at shape 123 loses 0.00% before rescaling
and has finite everything `[DERIVED]`. You get the tail without the certification problem,
because `L_K` puts a hard ceiling on the per-spin multiplier while `T` still supplies randomness.

---

## 10. Hold-and-win expected value

Different structure entirely, and worth understanding as the *contrast* case: hold-and-win is
**self-limiting** where retriggers are not. Each coin that lands removes an empty cell, so the
hit probability falls as the feature progresses — a subcritical process that gets *more*
subcritical. Its tail is therefore shorter than exponential, and the grand jackpot is not a tail
event but a discrete atom.

### The exact DP

```
state (f, r) = f filled cells, r respins remaining
K ~ Binomial(C − f, p)  new coins this respin

V(f, r)  =  P(K=0)·V(f, r−1)
          + Σ(k≥1) P(K=k) · [ k·E[coin] + V(f+k, R) + jackpot(f+k) ]
V(f, 0)  =  0
V(C, ·)  =  GRAND

EV_feature  =  f_start · E[coin]  +  V(f_start, R)
```
`[IDENTITY]`

```python
from functools import lru_cache
from math import comb
def holdwin_ev(C, p, f_start, R, coin_mean, grand, jackpot=None):
    jackpot = jackpot or {}
    @lru_cache(None)
    def V(f, r):
        if f >= C: return grand
        if r == 0: return 0.0
        e, tot = C - f, 0.0
        for k in range(e + 1):
            pr = comb(e, k) * p**k * (1 - p)**(e - k)
            tot += pr * (V(f, r-1) if k == 0
                         else k*coin_mean + V(f+k, R) + jackpot.get(f+k, 0.0))
        return tot
    return f_start * coin_mean + V(f_start, R)
```
Runs in milliseconds for a 15-cell grid. Replace `coin_mean` with a convolution over the coin
value distribution if you need the full payout distribution rather than the EV.

### Worked grid `[DERIVED]`

Coin values `{1×:0.40, 2×:0.30, 5×:0.18, 10×:0.08, 25×:0.03, 100×:0.01}`, mean **4.45×**.
`R = 3` respins, reset on any new coin.

| cells | `p` | start | grand | **EV** | E[coins] | P(full grid) | grand's share of EV |
|---|---|---|---|---|---|---|---|
| 15 | 0.05 | 6 | 500× | — | — | 1 in 610 | — |
| 15 | 0.06 | 5 | 500× | 39.43× | 8.40 | 1 in 243 | 5.2% |
| 15 | 0.06 | 6 | 500× | 41.79× | 8.87 | 1 in 216 | 5.5% |
| 15 | 0.06 | 6 | 1 000× | 44.10× | 8.87 | 1 in 216 | 10.5% |
| 15 | 0.08 | 6 | 500× | 54.33× | 10.01 | 1 in 51 | 18.0% |
| 15 | 0.10 | 5 | 500× | 72.92× | 10.86 | 1 in 20 | 33.7% |
| 15 | 0.12 | 4 | 500× | 99.63× | 11.71 | 1 in 11 | 47.7% |
| 20 | 0.07 | 6 | 1 000× | 65.99× | 13.02 | 1 in 124 | 12.2% |

### Three non-obvious results, all buildable

1. **`P(full grid)` is hypersensitive to `p` and nothing else.** `p` from 0.05 → 0.12 (a 2.4×
   change) moves full-grid from 1 in 610 to 1 in 11 — a 55× change `[DERIVED]`. Every other knob
   is a rounding error next to it. Tune `p` first, then everything else.

2. **More starting coins barely helps.** 5 → 6 starting coins moves EV only 39.43× → 41.79×
   (+6%) `[DERIVED]`, because filling a cell also removes a chance to fill a cell. Presentation
   value: high. Math value: low. Use it as a free "generosity" dial that does not cost RTP.

3. **The grand's share of EV is set by `p`, not by the grand's size.** At `p=0.06` the 500×
   grand is 5.5% of EV; at `p=0.12` it is 47.7% `[DERIVED]`. If you want the jackpot to *matter*
   you must raise the landing rate, not the prize. Raising the prize alone just makes it rarer
   in relative terms and worsens the simulation variance.

### Contrast with our free-spins feature

| | hold & win (15 cells, p=0.06) | our free spins |
|---|---|---|
| length process | self-limiting Markov chain | subcritical branching, memoryless |
| tail class | sub-exponential (bounded by grid size) | Weibull β=½ |
| max payout | hard-bounded: `C × max coin + grand` | soft-bounded by cap only |
| shape (p99.99/mean) | ~10–25 `[ESTIMATE]` | 30.9 `[DERIVED]` |

**Hold-and-win cannot produce a long tail without a jackpot atom.** That is why it always ships
with one. Free spins with carried multipliers produce a tail without any atom at all.

---

## 11. Pricing a bonus buy from the distribution

### The price

```
price  =  E[ min(W_buy, C) ]  /  RTP_target
```
`[IDENTITY]`

Note `min(·, C)`. Pricing off the uncapped mean overprices by exactly the cap loss. For our
current design the cap loss is 0.000% so it does not bite `[DERIVED]`; for any redesign at
`α < 2` it bites hard (28.4% at `α = 1`, see §6 row C).

Chain Games today:
```
E[W_buy] = 99.82×   (probe)      price = 104×
buy RTP  = 99.82 / 104 = 95.98%      owner measured 95.72%
base-game RTP = 95.95%
```
`[PROBE]` / `[MEASURED]` — the buy is priced within 0.03pp of the base game. Correct.

### The trap: buy distribution ≠ natural-trigger distribution

A buy that forces **exactly 3 scatters** awards `n₀ = 10`. A natural trigger awards
`E[n₀] = 10.191` because 8.1% of triggers land 4 scatters and 0.58% land 5 `[DERIVED]`.

```
E[Q(T)] | forced 3sc   =  440.131
E[Q(T)] | natural      =  456.544        ratio 0.9640
```

**A forced-3-scatter buy is worth 3.60% less than a natural trigger** `[DERIVED]`. Price a buy
off natural-trigger EV and you overprice by 3.6%, which at our numbers is 3.45pp of buy RTP —
enough on its own to fail a `±1pp` acceptance band.

Two correct fixes, pick one and document it:
- **(a)** draw the buy's scatter count from `P(S=s | S≥3)` so the buy is statistically identical
  to a natural trigger, or
- **(b)** force 3 scatters and price off `E[Q(T) | n₀=10] = 440.131`.

Do not mix them.

### Buy volatility, and what the player is buying

```
E[W_buy] = 99.82×      SD = 175.5×      CV = 1.758      median = 47.2×
P(W < price = 104×)  ≈  0.70            [PROBE]
```

**Seven bought features in ten return less than they cost.** That is normal and correct for a
high-volatility buy, but it must be a deliberate choice, and the buy screen's messaging should
match it. Compare against the shape ratio: p99.99/mean = 30.9, so the top 1-in-10 000 buy returns
~37× the price.

### Multi-tier buys

Price each tier from **its own** distribution. Keep RTP equal across tiers and differentiate on
*shape*, never on RTP — a tier with higher RTP is strictly dominant and turns the game into a
single-button EV machine.

| Tier | typical construction | expected shape effect |
|---|---|---|
| Standard | `n₀ = 10`, `m₀ = 2` | shape 30.9 (ours) |
| Super | `n₀ = 10`, `m₀ = 10` | mean ×1.4, shape ↓ (start dominates) |
| Super (better) | `n₀ = 10`, `d = 3`, ladder unlocked at level 3 | mean flat, shape ↑ |
| Max | `n₀ = 15`, guaranteed first retrigger | mean ×1.9, shape ~flat |

`[ESTIMATE]` for all but row 1 — these need running through the probe before shipping.

The design mistake to avoid: building the "super" tier by raising `m₀`. Raising `m₀` scales
`Q(t)` by roughly a constant, which raises the mean and *flattens* the shape — the expensive
tier ends up **less** exciting per unit of stake. Build super tiers by raising `d`, unlocking
levels, or guaranteeing retriggers.

### Regulatory frame

- Bonus buys are prohibited in UK (GB), Netherlands, Belgium, Germany (DE OASIS regime) and
  several others; assume the game must ship with the buy disabled per-jurisdiction, not removed.
  `[BENCHMARK]`
- Test labs (GLI-11, BMM) require **each purchasable bet mode to declare its own theoretical
  RTP**, and the submitted math report must contain the mode's RTP, hit frequency, max win and
  the simulation volume behind them. `[BENCHMARK]`
- Stake Engine's math SDK models this natively: each `BetMode` has its own
  `Distribution` set with a `criteria`, a `quota`, and `conditions` including `force_freegame`
  and `force_wincap`, and quotas are normalised across criteria. The buy mode is a separate
  `BetMode` with its own cost and its own RTP. `[OFFICIAL]`
  (`stakeengine.github.io/math-sdk/math_docs/gamestate_section/configuration_section/betmode_dist/`)

---

## 12. From a target distribution to parameters — the recipe

Inputs you must state before touching a parameter:

```
μ      target feature mean, in x        (comes from the RTP budget: μ = RTP_feature / P(trigger))
C      max win cap, in x
R      target: cap reached once per R features
S      target shape = p99.99 / μ
```

### Step 1 — pick the tail class from `S` `[ESTIMATE]` bands, `[DERIVED]` anchors

| `S` | tail class | structures that land there |
|---|---|---|
| < 10 | exponential | resetting multiplier, any retrigger rule (ours would be 6.3) |
| 10–40 | Weibull β=½ | **additive persistent multiplier + retriggers — ours, measured 38.4** |
| 40–150 | truncated power law, α ≈ 2–3 | capped level ladder; additive + rare ×G boost (recommended: 75.5, α_local 2.41) |
| 150–500 | power law α ≈ 1.3–2 | uncapped multiplicative growth; needs a cap and cap-aware pricing |
| > 500 | α < 1.3 | not buildable — RTP becomes cap-determined and the sim never converges |

`[ESTIMATE]` bands, `[PROBE]` anchors in bold and in the α-annotated row.

### Step 2 — solve for `α` from `C` and `R`

Anchor on a payout you already like. For us, `P(W ≥ 1000×) = 1/157` is the number the owner is
happy with `[MEASURED]`. Then:
```
(C / 1000)^(−α)  =  (1/R) / (1/157)
α  =  ln(R / 157) / ln(C / 1000)
```
`[DERIVED]`

Worked: `C = 10 000×`, want the cap once per `R = 20 000` features:
```
α = ln(20000/157) / ln(10) = ln(127.4)/2.3026 = 4.8475/2.3026 = 2.105
```

### Step 3 — solve for the growth factor

```
g  =  exp( γ / α )  =  exp( 0.073836 / 2.105 )  =  1.03570
```
`[DERIVED]` — with our current retrigger rule. If you also change the retrigger rule, recompute
`γ` from §2 first; the two are coupled.

### Step 4 — set the scale to hit `μ`

`Q(t) = m₀ (g^t − 1)/(g − 1)` is linear in `m₀`, so `m₀` is a pure scale knob. From the §6 table,
`g ≈ 1.036` at `m₀ = 2` gives `E[W] ≈ 9.9×`; to reach `μ = 99.7×` set
```
m₀  =  2 × 99.7 / 9.9  =  20.1   →   use m₀ = 20
```
`[DERIVED]`. Or keep `m₀ = 2` and multiply `PAY_SCALE` by 10 — mathematically identical, very
different on screen. Prefer `m₀` when you want the multiplier readout to feel big; prefer
`PAY_SCALE` when you want the multiplier to stay legible.

### Step 5 — check the cap loss

For a Pareto tail with index `α` and `P(W ≥ C) = 1/R`:
```
E[ (W − C)⁺ ]  =  C · (1/R) / (α − 1)
cap loss       =  C / (R (α−1) μ)
```
`[IDENTITY]`

Worked: `10 000 / (20 000 × 1.105 × 99.7) = 0.45%` of feature value `[DERIVED]`. Under the 0.5%
budget. Ship it.

If the cap loss exceeds ~1%, either raise `C`, raise `α`, or accept that the RTP is
cap-determined and be able to defend that to a test lab.

### Step 6 — verify, do not trust

Run the probe. Acceptance criteria in §13.

### The concrete alternative for Chain Games — validated end to end `[PROBE]`

The cheapest structural change that moves the tail is **case B's exception plus case D**: keep
the additive schedule, add a rare multiplicative boost.

```
m ← m + d        every spin
m ← m × G        with probability q per spin
```

All rows below were run through the **real `src/config.js` rules**, 3–4 million bought features
each, with `PAY_SCALE` left at its shipped value of **0.003134** and `d` tuned instead so the
capped feature mean lands back on 99.8×. That matters: retuning `PAY_SCALE` would drag the base
game's 22.65% down with it and cost ~0.66pp of total RTP. **Tune `d`, not the pay table.**

| `d` | `q` | `G` | mean | p50 | p99 | p99.9 | p99.99 | **shape** | SD | CV | cap 1-in | cap loss | ≥1000× | ≥5000× |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **3** | — | — | 99.82× | 47.2× | 823× | 1 956× | 3 835× | **38.4** | 175.5 | 1.76 | 3 000 000 | 0.000% | 1 in 158 | 1 in 36 140 |
| 2.53 | 0.02 | 1.8 | 99.75× | 43.1× | 905× | 2 589× | 6 280× | **63.0** | 218.0 | 2.19 | 38 462 | 0.151% | 1 in 122 | 1 in 5 270 |
| **2.42** | **0.02** | **2.0** | **99.86×** | **42.0×** | **928×** | **2 836×** | **7 539×** | **75.5** | **234.1** | **2.34** | **19 900** | **0.312%** | **1 in 115** | **1 in 3 735** |
| 2.05 † | 0.03 | 2.0 | 95.94× | 37.8× | 942× | 3 269× | 10 000×c | **104.2** | 259.8 | 2.71 | 8 850 | 0.908% | 1 in 111 | 1 in 2 338 |

`[PROBE]` — row 1: 3M features. Rows 2–4: 4M features. † row 4 lands 3.9% under RTP; it needs
`d ≈ 2.13` to be RTP-neutral, which was not re-run.

**Recommended: `d = 2.42, q = 0.02, G = 2.0`. One config line. `PAY_SCALE` untouched.**

```json
"FREESPINS": {
  "multiplier": { "start": 2, "perSpin": 2.42, "boost": { "p": 0.02, "factor": 2.0 }, "max": 5000 }
}
```

Implementation is two lines inside the existing free-spins loop, immediately after the current
`m = Math.min(mc.max, m + mc.perSpin)`:

```js
if (rng() < mc.boost.p) m = Math.min(mc.max, m * mc.boost.factor);
```

What it buys, against the shipped game, at identical RTP and identical pay table `[PROBE]`:

| | shipped | recommended | change |
|---|---|---|---|
| mean bonus | 99.82× | 99.86× | — |
| median bonus | 47.2× | 42.0× | −11% (the price) |
| p99 | 823× | 928× | +13% |
| p99.9 | 1 956× | 2 836× | +45% |
| p99.99 | 3 835× | 7 539× | **+97%** |
| shape (p99.99/mean) | 38.4 | 75.5 | **×1.97** |
| `P(bonus ≥ 1 000×)` | 1 in 158 | 1 in 115 | **+37% more often** |
| `P(bonus ≥ 5 000×)` | 1 in 36 140 | 1 in 3 735 | **×9.7** |
| 10 000× cap reached | 1 in 3 000 000 | **1 in 19 900** | **×151** |
| RTP lost to the cap | 0.000% | 0.312% of feature | acceptable |
| CV of a bought feature | 1.76 | 2.34 | sim cost ×1.78 |

The cap goes from *mythological* to *a streamer will hit it*. The median drops from 47.2× to
42.0× — that is where the tail is paid for, out of the middle of the bonus distribution where
it is least noticed, which is exactly where §7 says to take it from.

The gentler option (`d = 2.53, q = 0.02, G = 1.8`) is the conservative pick: shape 63.0, cap
once per 38 500, cap loss 0.151%, median only −9%. Take it if the certification appetite is low.

Local tail index of the recommended build, measured between 5 000× and 10 000×:
```
α_local  =  ln(19 900 / 3 735) / ln(10 000 / 5 000)  =  1.673 / 0.693  =  2.41
```
`[DERIVED]` — comfortably above 2, so the variance is finite and simulations converge. Compare
the shipped build over the same range: `ln(3 000 000/36 140)/ln 2 = 6.38` — a wall.

Both fix the dead parameter noted in `01-…md`: with a ×2 boost the `multiplier.max = 5000`
ceiling becomes reachable instead of decorative.

Reproduce with:
```
node "C:\Users\noski\Desktop\SLOT 1\_featprobe2.js" hy 2.42 0.02 2.0 2 4000000
node "C:\Users\noski\Desktop\SLOT 1\_featprobe2.js" varx 20000000   # E[X], Var[X] per FS board
node "C:\Users\noski\Desktop\SLOT 1\_featprobe.js" 3000000          # joint (T,W), shipped rules
# env PS=<value> overrides PAY_SCALE for a run
```

### Presentation consequence, not an afterthought

A ×2 boost firing on 2% of free spins is roughly **one boost every four bought features**
(`1 − E[0.98^T] = 1 − 0.747 = 0.253` per feature) `[DERIVED]` — note `E[0.98^T]`, not
`0.98^E[T]`; Jensen makes the naive version 3% too generous. It is rare enough to be an event and common
enough that the player learns it exists. That is the right frequency band for a celebrated
moment. Contrast the current `+3` — invisible, and by design uncelebrated.

The boost is also *the* moment in the whole feature, because it is where the tail comes from.
Give it the 1 300 ms tension hold that currently goes to the scatter trigger.

---

## 13. Simulation and acceptance

### Sample size for the mean

```
n  =  ( SD / (tol × price) )²
```
`[IDENTITY]`

Our buy: `SD = 175.5×`, price 104×:

| tolerance on buy RTP | features needed |
|---|---|
| ±0.5pp | 114 000 |
| ±0.2pp | 712 000 |
| ±0.1pp | **2 850 000** |

`[DERIVED]`

### Sample size for a tail probability

To resolve `P(W ≥ w) = p` to ±10% relative you need `n ≈ 100/p` `[IDENTITY]`. For `p = 1e−6`
that is 100 million features — hours of compute, and it will still be noisy.

**Do not brute-force the tail. Use the hybrid method:**

```
1. Simulate M ≈ 10⁶ free-spin BOARDS only (no feature loop). Record the raw win x_j.
   Cost: seconds.
2. Compute P(T = t) exactly from Otter–Dwass for every t with P > 1e-12.
   Cost: milliseconds. Valid out to P = 1e-12, i.e. a 1-in-10¹² event.
3. For each t, get the distribution of  Σ m_i X_i  by FFT-convolving the empirical X,
   scaled by each m_i.  (Or, for design work, use W = X̄·Q(t) and multiply the
   resulting quantile by 1.19 — validated in §5 to within 5% above p99.)
4. Mix:  P(W > w) = Σ_t P(T = t) · P(W > w | T = t).
```
`[DERIVED]`

This gives a 1-in-10⁸ tail probability from a 10⁶-spin sample. It is the reason §3's exact
`P(T=n)` is worth having.

### Acceptance checklist — a feature is not done until all of these are attached

- [ ] `m < 1` for the retrigger process (feature is guaranteed to terminate) — state `m`.
- [ ] `E[T]` analytic vs measured, agreeing to <1%.
- [ ] `E[W]` analytic vs measured, agreeing to <1%.
- [ ] Feature RTP = `P(trigger) × E[W|natural]`, reconciled against the total RTP.
- [ ] Buy RTP within ±0.5pp of base RTP, computed from the **capped** mean and the **buy's own**
      `n₀` distribution.
- [ ] `γ` stated. `α` stated (or "Weibull β=½" for additive designs).
- [ ] Shape ratio p99.99/mean stated.
- [ ] Cap loss stated as % of feature value, and < 1%.
- [ ] `P(hit cap)` stated as 1-in-N features, and the cap observed at least once in simulation.
- [ ] Bucket histogram attached (per `01-…md` §6).
- [ ] Every configured parameter demonstrably reachable — no `max: 5000` that tops out at 1 199.

---

## BUILD PARAMETERS

```json
{
  "measuredGame": {
    "grid": "5x5 ways, 3125 ways, independent weighted cells",
    "symbolWeightTotal": 126,
    "scatterWeight": 2,
    "pScatterPerCell": 0.015873016,
    "cells": 25,
    "maxScattersPerBoard": 5,
    "payScale": 0.003134,
    "scatterCountPmf": {
      "0": 0.670314, "1": 0.270288, "2": 0.052314,
      "3": 0.0064689, "4": 0.00057385, "5plus": 0.0000411
    },
    "pTrigger": 0.0070838,
    "triggerOneInN": 141.2,
    "eRawWinPerFreeSpinX": 0.226370,
    "varRawWinPerBoard": 0.35049,
    "sdRawWinPerBoard": 0.5920,
    "cvRawWinPerBoard": 2.615,
    "maxRawBoardWinIn20MBoards": 76.0,
    "eRawWinByScatterCount": [0.2447, 0.1974, 0.1578, 0.1255, 0.0982, 0.0663],
    "winCostPerScatterOnBoard": 0.20
  },
  "branching": {
    "offspring": { "0": 0.9406024, "5": 0.0523138, "10": 0.0070838 },
    "m": 0.3324073,
    "sigma2": 1.9057333,
    "eTPerAncestor": 1.497919,
    "varTPerAncestor": 6.405123,
    "wStar": 1.2045474,
    "sStar": 1.0766298,
    "gamma": 0.0738356,
    "lengthHalfLifeSpins": 9.388,
    "perSpinDecayFactor": 0.928824,
    "tailFit": "P(T>=t) = 140 * t^-1.5 * exp(-0.073836*t), +-12% for t in [50,150]"
  },
  "featureLength": {
    "buy_n0": 10,
    "buy_ET": 14.9792,
    "buy_SDT": 8.0032,
    "buy_P_T_equals_10": 0.542077,
    "natural_En0": 10.19109,
    "natural_varN0": 0.43292,
    "natural_ET": 15.2653,
    "survival": {
      "15": 0.457923, "20": 0.235950, "30": 0.0714775, "40": 0.0242218,
      "60": 0.0033260, "80": 5.21692e-4, "100": 8.83826e-5,
      "120": 1.57489e-5, "150": 1.26293e-6, "200": 2.10241e-8
    }
  },
  "multiplierSchedule": {
    "rule": "additive",
    "start": 2, "perSpin": 3, "max": 5000, "maxSpins": 400,
    "m_i": "3i - 1",
    "Q_t": "(3t^2 + t)/2",
    "Q2_t": "1.5*t*(t+1)*(2t+1) - 3*t*(t+1) + t",
    "EQ_buy": 440.131,
    "EQ_natural": 456.544,
    "VarQ_buy": 451891.6,
    "SDQ_buy": 672.229,
    "EQ2_buy": 23372.9,
    "reachableCeilingAt400Spins": 1199
  },
  "featureDistribution": {
    "source": "3,000,000 bought features against src/config.js rules",
    "meanX": 99.82, "sdX": 175.49, "cv": 1.758, "medianX": 47.18,
    "p90": 223.3, "p99": 822.8, "p999": 1956.3, "p9999": 3834.5, "p99999": 6407.9,
    "shapeRatio_p9999_over_mean": 38.4,
    "shapeRatio_deterministicX": 30.9,
    "pGe1000_oneIn": 158,
    "pGe5000_oneIn": 36140,
    "capHits_oneIn": 3000000,
    "varianceSplit": { "lengthChannel": 0.739, "perSpinWinChannel": 0.261 },
    "sdPredictedFromIdentity": 177.05,
    "sdMeasured": 175.49,
    "closedForm": "P(W>w) ~ 62.3 * w^-0.75 * exp(-0.126674*sqrt(w))",
    "alphaEff": "0.75 + 0.063337*sqrt(w)",
    "deterministicXQuantileCorrectionAboveP99": 1.19,
    "tailClass": "Weibull, shape beta = 0.5"
  },
  "designEquations": {
    "meanW": "E[X] * E[Q(N)]",
    "varW": "Var[X]*E[Q2(N)] + E[X]^2*Var[Q(N)]",
    "ET": "n0 / (1 - m)",
    "varT": "E[n0]*sigma2/(1-m)^3 + Var[n0]/(1-m)^2",
    "exactPT": "P(T=n|n0) = (n0/n) * P(S_n = n - n0)   [Otter-Dwass]",
    "sStarCondition": "f(w*) = w* f'(w*) ; s* = w*/f(w*) ; gamma = ln s*",
    "multiplicativeConvergence": "E[g^T] finite  <=>  g < s*",
    "paretoIndexConstantG": "alpha = gamma / ln g",
    "paretoIndexRandomG": "alpha solves E[G^alpha] = s*",
    "gFromAlpha": "g = exp(gamma / alpha)",
    "capLossPareto": "C / (R * (alpha-1) * mu)",
    "buyPrice": "E[min(W,C)] / RTP_target",
    "simN": "(SD / (tol * price))^2",
    "tailSimN": "100 / p  for +-10% relative"
  },
  "gFromAlpha_ourGamma": {
    "1.0": 1.0766, "1.5": 1.0501, "2.0": 1.0376,
    "2.5": 1.0300, "3.0": 1.0250, "4.0": 1.0186
  },
  "gammaByRetriggerRule": {
    "3sc:+5":            { "m": 0.0354, "sStar": 1.6410, "gamma": 0.4953 },
    "2sc:+2,3sc:+5":     { "m": 0.1400, "sStar": 1.4565, "gamma": 0.3760 },
    "3sc:+10":           { "m": 0.0708, "sStar": 1.1928, "gamma": 0.1763 },
    "2sc:+3,3sc:+5":     { "m": 0.1924, "sStar": 1.3096, "gamma": 0.2697 },
    "2sc:+5,3sc:+10":    { "m": 0.3324, "sStar": 1.07663, "gamma": 0.073836 },
    "2sc:+8,3sc:+15":    { "m": 0.5248, "sStar": 1.0191, "gamma": 0.01891 },
    "2sc:+10,3sc:+20":   { "m": 0.6648, "sStar": 1.0063, "gamma": 0.00631 }
  },
  "ruleComparison_ourT_ourX_cap10000": {
    "additive_d3_m2_OURS":      { "mean": 99.69, "p99": 693,  "p999": 1673, "p9999": 3077,  "shape": 30.9,  "capLoss": 0.0000 },
    "additive_d1_m1":           { "mean": 34.36, "p99": 234,  "p999": 563,  "p9999": 1033,  "shape": 30.1,  "capLoss": 0.0000 },
    "additive_d6_m2":           { "mean": 388.6, "p99": 2742, "p999": 6643, "p9999": 12244, "shape": 31.5,  "capLoss": 0.0019 },
    "resetting_flat2":          { "mean": 6.79,  "p99": 20,   "p999": 32,   "p9999": 43,    "shape": 6.3,   "capLoss": 0.0000 },
    "resetting_randmean15_5":   { "mean": 52.59, "p99": 158,  "p999": 246,  "p9999": 334,   "shape": 6.3,   "capLoss": 0.0000 },
    "mult_g1.03_m2":            { "mean": 9.28,  "p99": 42,   "p999": 105,  "p9999": 235,   "shape": 25.3,  "capLoss": 0.0000, "alpha": 2.50 },
    "mult_g1.04_m2":            { "mean": 10.56, "p99": 55,   "p999": 165,  "p9999": 459,   "shape": 43.4,  "capLoss": 0.0001, "alpha": 1.88 },
    "mult_g1.05_m2":            { "mean": 12.28, "p99": 72,   "p999": 267,  "p9999": 924,   "shape": 75.3,  "capLoss": 0.0021, "alpha": 1.51 },
    "mult_g1.06_m2":            { "mean": 14.82, "p99": 96,   "p999": 439,  "p9999": 1907,  "shape": 128.7, "capLoss": 0.0156, "alpha": 1.27 },
    "mult_g1.0766_m2":          { "mean": 28.81, "p99": 158,  "p999": 1031, "p9999": 6556,  "shape": 227.6, "capLoss": 0.2843, "alpha": 1.00 },
    "multrand_G1.3_q0.25":      { "mean": 19.88, "p99": 165,  "p999": 930,  "p9999": 4617,  "shape": 232.2, "capLoss": 0.0421, "alpha": 1.019 },
    "multrand_G1.55_q0.15":     { "mean": 23.96, "p99": 200,  "p999": 1267, "p9999": 7523,  "shape": 313.9, "capLoss": 0.0856, "alpha": 0.942 },
    "multrand_G2.0_q0.08":      { "mean": 21.22, "p99": 180,  "p999": 1190, "p9999": 8635,  "shape": 406.9, "capLoss": 0.0423, "alpha": 0.969 },
    "ladder_g2_lam0.10_K6":     { "mean": 17.21, "p99": 137,  "p999": 688,  "p9999": 1412,  "shape": 82.1,  "capLoss": 0.0000 },
    "ladder_g2_lam0.10_K10":    { "mean": 18.72, "p99": 137,  "p999": 802,  "p9999": 4564,  "shape": 243.8, "capLoss": 0.0108 },
    "ladder_g3_lam0.06_K5":     { "mean": 8.42,  "p99": 61,   "p999": 332,  "p9999": 1446,  "shape": 171.7, "capLoss": 0.0000 },
    "ladder_g1.5_lam0.20_K12":  { "mean": 22.32, "p99": 201,  "p999": 1278, "p9999": 2748,  "shape": 123.1, "capLoss": 0.0000 }
  },
  "recommendedChange": {
    "rule": "m <- min(max, m + d) each spin;  then m <- min(max, m * G) with probability q",
    "payScale": 0.003134,
    "payScaleUnchanged": true,
    "multiplier": { "start": 2, "perSpin": 2.42, "boost": { "p": 0.02, "factor": 2.0 }, "max": 5000 },
    "measured": {
      "n": 4000000, "mean": 99.86, "sd": 234.1, "cv": 2.344,
      "p50": 42.0, "p90": 212.9, "p99": 928.2, "p999": 2835.7, "p9999": 7538.6,
      "shape": 75.5, "pHitCapOneIn": 19900, "capLossOfFeature": 0.00312,
      "pGe1000_oneIn": 115, "pGe5000_oneIn": 3735,
      "alphaLocal_5k_to_10k": 2.41,
      "pBoostFiresPerFeature": 0.261
    },
    "conservativeAlternative": {
      "multiplier": { "start": 2, "perSpin": 2.53, "boost": { "p": 0.02, "factor": 1.8 }, "max": 5000 },
      "payScale": 0.003134,
      "measured": {
        "n": 4000000, "mean": 99.75, "sd": 218.0, "cv": 2.185,
        "p50": 43.1, "p99": 904.6, "p999": 2588.7, "p9999": 6279.9,
        "shape": 63.0, "pHitCapOneIn": 38462, "capLossOfFeature": 0.00151,
        "pGe1000_oneIn": 122, "pGe5000_oneIn": 5270
      }
    },
    "aggressiveAlternative": {
      "multiplier": { "start": 2, "perSpin": 2.13, "boost": { "p": 0.03, "factor": 2.0 }, "max": 5000 },
      "note": "measured at perSpin 2.05 -> mean 95.94 (3.9% under RTP); shape 104.2, cap 1 in 8850, capLoss 0.908%. perSpin 2.13 not re-run.",
      "status": "DERIVED, needs a confirming run"
    },
    "shippedBaseline": {
      "multiplier": { "start": 2, "perSpin": 3, "max": 5000 },
      "measured": {
        "n": 3000000, "mean": 99.82, "sd": 175.49, "cv": 1.758,
        "p50": 47.18, "p99": 822.8, "p999": 1956.3, "p9999": 3834.5,
        "shape": 38.4, "pHitCapOneIn": 3000000, "capLossOfFeature": 0.0,
        "pGe1000_oneIn": 158, "pGe5000_oneIn": 36140
      }
    },
    "status": "measured end to end against src/config.js rules; BUY MODE ONLY"
  },
  "probeTools": {
    "jointTandW_shippedRules": "C:\\Users\\noski\\Desktop\\SLOT 1\\_featprobe.js <N>",
    "varXAndHybrids": "C:\\Users\\noski\\Desktop\\SLOT 1\\_featprobe2.js varx <N> | hy <d> <q> <G> <m0> <N>   (env PS overrides PAY_SCALE)"
  },
  "shapeBandsByStructure": {
    "resetting_multiplier":        [4, 10],
    "additive_persistent_retrig":  [10, 40],
    "capped_level_ladder":         [40, 150],
    "multiplicative_growth":       [150, 500],
    "unbuildable_alpha_below_1_3": [500, null]
  },
  "holdAndWin": {
    "coinValueDist": { "1": 0.40, "2": 0.30, "5": 0.18, "10": 0.08, "25": 0.03, "100": 0.01 },
    "coinMeanX": 4.45,
    "respins": 3,
    "grids": [
      { "cells": 15, "p": 0.06, "start": 5, "grand": 500,  "ev": 39.43, "eCoins": 8.40,  "pFullOneIn": 243, "grandShareOfEv": 0.052 },
      { "cells": 15, "p": 0.06, "start": 6, "grand": 500,  "ev": 41.79, "eCoins": 8.87,  "pFullOneIn": 216, "grandShareOfEv": 0.055 },
      { "cells": 15, "p": 0.06, "start": 6, "grand": 1000, "ev": 44.10, "eCoins": 8.87,  "pFullOneIn": 216, "grandShareOfEv": 0.105 },
      { "cells": 15, "p": 0.08, "start": 6, "grand": 500,  "ev": 54.33, "eCoins": 10.01, "pFullOneIn": 51,  "grandShareOfEv": 0.180 },
      { "cells": 15, "p": 0.10, "start": 5, "grand": 500,  "ev": 72.92, "eCoins": 10.86, "pFullOneIn": 20,  "grandShareOfEv": 0.337 },
      { "cells": 15, "p": 0.12, "start": 4, "grand": 500,  "ev": 99.63, "eCoins": 11.71, "pFullOneIn": 11,  "grandShareOfEv": 0.477 },
      { "cells": 20, "p": 0.07, "start": 6, "grand": 1000, "ev": 65.99, "eCoins": 13.02, "pFullOneIn": 124, "grandShareOfEv": 0.122 }
    ],
    "pFullGridSensitivity": "p 0.05->0.12 moves full-grid from 1 in 610 to 1 in 11",
    "startCoinSensitivity": "start 5->6 moves EV only +6%"
  },
  "buyPricing": {
    "currentPriceX": 104,
    "eWBuyX": 99.82,
    "buyRtp": 0.9598,
    "baseRtp": 0.9595,
    "pBuyBelowCost": 0.70,
    "forcedThreeScatterDiscount": 0.0360,
    "EQ_forced3": 440.131,
    "EQ_natural": 456.544,
    "rule": "price = E[min(W,C)] / RTP_target, using the BUY's own n0 distribution"
  },
  "simulation": {
    "buysFor_0_1pp": 2850000,
    "buysFor_0_2pp": 712000,
    "buysFor_0_5pp": 114000,
    "tailSampleRule": "n = 100/p for +-10% relative on P(W>=w)",
    "hybridMethod": "exact P(T=n) via Otter-Dwass + empirical X by FFT convolution; 1e-8 tails from a 1e6 sample"
  }
}
```

---

## GAPS

- **The recommended change in §12 was validated on the BUY mode only** — 4 000 000 bought
  features with a forced 3 scatters. It has not been run over a full base-game session. The
  natural-trigger feature mean will be ~3.7% higher than the buy mean (per the `n₀` argument in
  §11), so total RTP should land at 95.95% ± 0.05, but that needs a `simfast.js` run at
  50M spins to confirm. Do that before shipping.
- **`PAY_SCALE` was deliberately left alone in the recommendation.** Earlier drafts of this
  document restored RTP by retuning it; that is wrong, because the base game shares the same
  scale and a −2.9% pay-table change would cost ~0.66pp of *total* RTP while only fixing the
  feature. Tune `perSpin` instead. The §6 rule-comparison table still uses pay rescaling as a
  normalising device — that is fine for comparing shapes, but it is not an implementation
  instruction.
- **The `α` values for rows D (multiplicative random) in §6 come from `E[G^α] = s*`, which is the
  asymptotic index.** At the payouts we actually care about (1 000–10 000×) the tail has not
  reached its asymptote and the *local* index is larger. The shape ratios in the table are
  measured and correct; the `α` column is asymptotic and should not be used for cap-loss
  arithmetic below ~50 000×. The recommended hybrid measures a *local* index of ≈ 1.97 between
  5 000× and 10 000× `[DERIVED]` — finite variance, but only just.
- **The level-ladder rows (E) use a deterministic level-advance approximation**
  (`level = min(K, λ·i)`) rather than the stochastic advance. That understates the variance of
  the ladder path and therefore slightly understates the tail. The exact `t × K` DP in §9 is
  correct and should replace it.
- **Hold-and-win numbers are for a generic 15/20-cell design, not for anything in Chain Games.**
  The coin value distribution is an `[ESTIMATE]` chosen to be representative. If a hold-and-win
  is actually built, re-derive with the real coin table — the grand's share of EV is the number
  that moves most.
- **No competitor feature distributions have been measured.** Every shape-ratio band in §12
  step 1 is `[ESTIMATE]`. `02-benchmark-table-modern-slots.md` should eventually supply real
  shape ratios for Nolimit / Hacksaw / Print features so the bands stop being judgement calls.
- **Regulatory citations in §11 are `[BENCHMARK]` from general knowledge, not from a fetched
  copy of GLI-11 or a BMM standard.** The requirement that each purchasable bet mode declares its
  own RTP is near-universal, but the exact clause numbers and the per-jurisdiction buy bans need
  a primary source before they go in a submission document.
- **`P(W < price)` = 0.70 is a single probe number** and depends on the pay scale being exactly
  0.003134. It moves if the RTP is retuned.
