# Shipping multiple RTP variants from one math model

One math model, N certified configurations, operator picks one. This document is the build
procedure: which levers move RTP, what each does to the distribution and to the *feel*, what
must stay invariant, how the variant is selected at runtime, what must be disclosed, and the
exact rung-by-rung ladder for Chain Games from the measured 95.95% model.

Confidence tags: `[IDENTITY]` mathematically necessary · `[MEASURED]` from our simulator or a
primary source · `[DERIVED]` computed here from stated inputs · `[OFFICIAL]` regulator /
test-lab / studio primary publication · `[ESTIMATE]` informed judgement.

Prerequisite: `01-volatility-and-distribution-shaping.md`. The measured histogram there is the
input to everything below.

---

## 0. What a variant actually is

A variant is **not** a runtime multiplier applied to wins. It is a separate, separately
certified configuration blob over the same game binary.

```
game_binary  (reel evaluator, feature state machine, renderer — identical across variants)
   └── math_config[variant_id]
         ├── symbol weight table          ← lever B / C live here
         ├── paytable                      ← lever A lives here
         ├── feature award table           ← lever D lives here
         ├── multiplier schedule           ← lever D lives here
         ├── buy price(s)                  ← MUST be re-derived per variant
         ├── declared RTP (string, shown to player)
         └── certification reference (lab report ID + config hash)
```

The RGS resolves `variant_id` once, at game-session creation, from operator configuration. It
is never a function of the player, their balance, their history, or their session length —
that is adaptive RTP and it is prohibited in every regulated market (§7, §8).

The three rules that make this work at all:

1. **Every rung is a full certification submission.** A test lab does not certify "the game";
   it certifies each config hash. Four rungs is four PAR sheets, four RNG-verification runs,
   four report IDs. `[OFFICIAL]` GLI-11 treats each distinct theoretical payback configuration
   as a separate approval item.
2. **The client must never know the RTP before the server does.** The declared-RTP string and
   the paytable the client renders both come from the server's variant record.
3. **A config hash mismatch between the certified blob and the deployed blob is a critical
   defect**, not a warning. Ship a startup assertion (§6.4).

---

## 1. Where our 95.95% actually is

```
RTP  =  RTP_base  +  P(trigger) × E[feature payout | trigger]
```
`[IDENTITY]`

Chain Games, measured against `src/math.js` at 50M spins: `[MEASURED]`

```
RTP_base     = 0.2265        (23.6% of total RTP)
RTP_feature  = 0.7330        (76.4% of total RTP)
t = P(trigger) = 1 / 141     = 0.0070841
```

Cross-check the trigger rate analytically. Reels are **independent weighted cells**, 25 cells,
scatter weight 2 of a 126 total, trigger on 3+ scatters anywhere:

```
p_sc = 2/126 = 0.01587302
t    = 1 − BinomCDF(2; n=25, p=p_sc)
     = 1 − (1−p)²⁵ − 25p(1−p)²⁴ − 300p²(1−p)²³
     = 1 − 0.670315 − 0.270288 − 0.052314
     = 0.0070841   →  1 in 141.2
```
`[DERIVED]` — matches the measured 1-in-141 exactly. The analytic model is trustworthy, so the
whole ladder below can be solved in closed form and only *verified* by simulation.

Scatter-count mix at trigger: `[DERIVED]`

| scatters | P(exactly) | share of triggers | spins awarded |
|---|---|---|---|
| 3 | 0.0064692 | 91.32% | 10 |
| 4 | 0.00057389 | 8.10% | 12 |
| 5+ | 0.00004098 | 0.58% | 15 |

```
E[spins awarded]  =  0.9132×10 + 0.0810×12 + 0.0058×15  =  10.19
```
Measured average feature length is 15.3 spins, so **5.1 spins per feature come from retriggers**
— a third of all feature spins, and the highest-multiplier third. `[DERIVED]`

### The two bonus means, and why they differ

```
E[bonus | natural trigger]  =  0.7330 / 0.0070841  =  103.5×      [DERIVED]
E[bonus | bought]           =  0.9572 × 104        =  99.55×      [MEASURED]
```

The buy is a 3-scatter entry (10 spins). Natural triggers are a mixture that includes 12- and
15-spin entries, and because the multiplier climbs `+3` per spin, extra spins are worth more
than proportionally:

```
Σm over 10 spins  =  10×2 + 3×45  =  155
Σm over 12 spins  =  12×2 + 3×66  =  222      ratio 1.432
Σm over 15 spins  =  15×2 + 3×105 =  345      ratio 2.226

E[F]/E[F | 3sc]  =  0.9132 + 0.0810×1.432 + 0.0058×2.226  =  1.0419
99.55 × 1.0419   =  103.7×
```
`[DERIVED]` — agrees with the 103.5× derived from RTP to 0.2%. Two independent routes to the
same number; the model is sound.

### The closed-form bonus distribution

Fitting a lognormal to the two measured moments (median 47.12×, mean 99.55×): `[DERIVED]`

```
σ²    = 2 ln(mean/median)  =  2 ln(99.55/47.12)  =  1.49592     →  σ_ln = 1.2231
μ_ln  = ln(median)         =  ln(47.12)          =  3.8528
```

Validation against percentiles that were **not** used in the fit: `[DERIVED vs MEASURED]`

| | model | measured |
|---|---|---|
| p99 | 804× | 823× |
| p99.9 | 2036× | 1971× |
| p99.99 | 4370× | 3713× |
| CV | 1.861 | 1.77 (from total SD) |

And against the base-game bucket histogram — where the model predicts *frequencies* it was
never shown:

| bucket | t × P(lognormal in bucket) | measured spin frequency |
|---|---|---|
| 20–50× | 0.197% | 0.24% |
| 50–100× | 0.150% | 0.16% |
| 100–500× | **0.172%** | **0.17%** |
| 500–1000× | 0.0145% | 0.015% |
| 1000×+ | 0.0044% | 0.005% |

**Above ~50×, every outcome in Chain Games is a feature outcome, and the feature payout is
lognormal with σ_ln = 1.223.** `[DERIVED]` The model is excellent through p99.9 and slightly
fat beyond it (the real tail thins near the cap). Use it for body work; use simulation for the
last 0.01%.

### Variance is almost entirely the feature

```
X  =  B  +  1{T}·F
Var(X)  =  Var(B) + t·E[F²] − t²·μ_F²
```
`[IDENTITY]` (treating base win on a triggering spin as negligible relative to F)

From measured SD = 17.73× → Var(X) = 314.4: `[DERIVED]`

```
t·E[F²]        ≈ 313.1        →  E[F²] ≈ 44 200,  σ_F ≈ 183×,  CV_F ≈ 1.77
t²·μ_F²        =  0.537
Var(B)         ≈  1.53        →  SD_base-only ≈ 1.24×
```

**99.5% of Chain Games' variance lives in the feature.** That single fact is what makes the
trigger-rate lever nearly volatility-neutral (§2.3) and it is why the ladder in §5 is a
one-lever ladder.

### The body problem, quantified at the reel level

For independent weighted cells, with `q_s = (w_s + w_wild)/W` the per-cell probability of a
symbol-or-wild:

```
E[ways of symbol s with exact length n]  =  (5·q_s)ⁿ × (1 − q_s)⁵     for n = 3,4
E[ways of symbol s with length 5]        =  (5·q_s)⁵
P(5-of-a-kind of s occurs at all)        =  [1 − (1 − q_s)⁵]⁵
```
`[IDENTITY]` for our reel model — exact, no simulation needed.

Applied to our weight table (W = 126, wild = 5): `[DERIVED]`

| symbol | w | q | E[ways, n=3] | E[ways, n=4] | E[ways, n=5] | P(5-OAK occurs) | E[ways given 5-OAK] |
|---|---|---|---|---|---|---|---|
| K | 26 | 0.24603 | 0.4536 | 0.5580 | **2.8173** | **24.73%** | 11.39 |
| Q | 24 | 0.23016 | 0.4121 | 0.4742 | 2.0183 | 20.68% | 9.76 |
| J | 22 | 0.21429 | 0.3683 | 0.3946 | 1.4119 | 16.88% | 8.37 |
| CUFFS | 16 | 0.16667 | 0.2326 | 0.1938 | 0.4019 | 8.03% | 5.01 |
| WHISKEY | 13 | 0.14286 | 0.1686 | 0.1204 | 0.1859 | 4.53% | 4.10 |
| BOSS1 | 10 | 0.11905 | 0.1119 | 0.0666 | 0.0747 | 2.16% | 3.46 |
| BOSS2 | 8 | 0.10317 | 0.0796 | 0.0411 | 0.0365 | 1.24% | 2.95 |

**A five-of-a-kind K lands on 24.7% of all spins, averaging 11.4 ways.** Roughly half of all
spins contain at least one low-symbol 5-of-a-kind. That is the mechanical origin of doc 01's
"95.16% of spins pay ≤ 1×" — and it is a *redesign* problem, not a variant problem. Do not try
to fix it with the variant ladder; the ladder must preserve it, warts and all, so that all
rungs are recognisably the same game.

---

## 2. The levers

Five levers. For each: the formula, the exact effect on RTP, the effect on the four invariants,
and what the player perceives.

### 2.1 Lever A — uniform paytable scale `k`

Multiply every paytable entry by `k`.

```
RTP(k)      =  k · RTP₀                          exact
SD(k)       =  k · SD₀                           exact
CV(k)       =  CV₀                               exact — k cancels
hit rate    =  unchanged                         exact — same spins win
trigger     =  unchanged                         exact
max win cap =  unchanged (hard cap, not scaled)
realistic max win = k × 7702×                    DEGRADED
```
`[IDENTITY]`

**What the player feels:** nothing, in any single session. Every win is `k` times smaller.
An 8% reduction on a game whose median win is 0.18× is invisible. The rhythm — dead spins, near
misses, bonus cadence, multiplier climb — is bit-identical.

**What it costs you:** the top of the distribution moves. Our realistic max (7702× in 50M spins)
becomes `k × 7702×`. At k = 0.917 that is 7064×, and the advertised 10 000× cap goes from
"effectively never" to "further past never". If a regulator or a lab asks you to demonstrate the
advertised max win is achievable, every rung must still be able to reach it. `[ESTIMATE]` This
is the reason cap-advertised studios avoid pure scaling on deep rungs.

**Granularity:** continuous. Any RTP to arbitrary precision. This is the only lever with
unlimited resolution.

### 2.2 Lever B — symbol weight shifts (non-scatter)

Change `w_s` for a paying symbol. The derivative, holding all other weights fixed:

```
q_s      =  (w_s + w_wild) / W          W = Σ w
dq_s/dw_s =  (1 − q_s) / W
d ln E[ways_{s,n}] / d ln w_s  =  n · w_s · (1 − q_s) / (q_s · W)
```
`[IDENTITY]`

For K at n=5: `5 × 26 × 0.7540 / (0.24603 × 126) = 3.16`. A 1% cut in K's weight cuts expected
5-OAK-K ways by 3.16% — *and* raises every other symbol's `q` because `W` shrank. The Jacobian
is dense; there is no closed-form inverse. Solve numerically (§6.2).

```
RTP        →  moves, non-linearly, both base AND feature (shared reel set)
hit rate   →  MOVES SUBSTANTIALLY — this is the lever's problem
CV         →  moves
max win    →  moves (top-symbol weights change the 5-OAK-premium tail)
```

**What the player feels:** a different game. Changing low-symbol weights changes the dead-spin
rate, the near-miss texture and the win cadence — the things a player actually reads.

**Verdict: not a variant lever.** It is a redesign lever (doc 01 §5.1 wants exactly this, to cut
hit rate from 80% to ~24%). Using it for a ladder produces rungs that are perceptibly different
games and forces a full reel-set re-certification per rung. The one exception is the scatter,
which is lever C.

### 2.3 Lever C — scatter weight → feature trigger frequency

The only symbol weight that is a legitimate variant lever, because the feature is a separate
RTP pool.

```
p_sc  =  w_sc / W
t(p)  =  1 − (1−p)²⁵ − 25p(1−p)²⁴ − 300p²(1−p)²³
```

Local elasticity at our operating point, computed by evaluating `t` at p and 0.95p: `[DERIVED]`

```
ε  =  d ln t / d ln p_sc  =  2.730
```

(The naive small-p limit is 3, since `t ≈ C(25,3)p³`; the `(1−p)²²` factor pulls it to 2.73 at
p = 0.0159. Recompute `ε` if you move p far.)

Write `λ = t'/t` for the trigger-rate multiplier. Then:

```
RTP(λ)     =  RTP_base + λ · RTP_feature  =  0.2265 + 0.7330 λ
Var(λ)     =  Var(B) + λ·t·E[F²] − λ²·(t·μ_F)²
           =  1.53 + 313.1 λ − 0.537 λ²
SD(λ)      ≈  SD₀ · √λ                             (feature-dominated)
CV(λ)/CV₀  =  √λ · RTP₀ / RTP(λ)
hit rate   →  +0.07pp at λ = 0.89 (second-order, from the W shift)
max win    →  UNCHANGED, exactly
bonus dist →  UNCHANGED, exactly
buy RTP    →  UNCHANGED — which is a problem, see §5.4
```
`[DERIVED]`

**What the player feels:** every win is exactly the same size; the bonus just comes less often.
At λ = 0.89 the trigger goes 1-in-141 → 1-in-158, which is 0.38 fewer bonuses per 500-spin
session. Perceptible to a tracker, barely perceptible to a player.

**Why it is nearly volatility-neutral here:** because the feature carries 99.5% of the variance
*and* 76% of the RTP, `SD ∝ √λ` while `mean ∝ λ` in its dominant term, and the two nearly
cancel in `CV`. Over an 8-point RTP drop, CV drifts +3.0%. `[DERIVED]` A base-heavy game would
behave completely differently — this conclusion is specific to a feature-dominant model.

**Granularity:** limited by integer weights. See §2.6.

### 2.4 Lever D — multiplier schedule

Our schedule is `m_i = min(s₀ + (i−1)d, M)` with `s₀ = 2`, `d = 3`, `M = 5000` (unreachable —
`maxSpins 400` caps it at `2 + 3×399 = 1199`).

```
Σm over n spins  =  n·s₀ + d·n(n−1)/2
E[feature]       ∝  Σm  (per-spin raw win is independent of spin index)
```
`[IDENTITY]`

Relative sensitivities: `[DERIVED]`

| feature length n | Σm | elasticity to s₀ | elasticity to d |
|---|---|---|---|
| 5 | 40 | 0.250 | 0.750 |
| 10 | 155 | 0.129 | **0.871** |
| 15 (our mean) | 345 | 0.087 | 0.913 |
| 40 (retriggered) | 2420 | 0.033 | **0.967** |

`s₀` is nearly inert; `d` dominates at every length and dominates *more* at long lengths.

```
d ↓   →  RTP ↓,  and the long-feature tail falls harder than the body  →  MAX WIN FALLS
s₀ ↓  →  RTP ↓ barely; needs s₀ = 2 → 1 for −6.5% of feature RTP, and there is no s₀ = 1.5
M ↓   →  pure tail truncation; leaves features under (M−s₀)/d + 1 spins untouched
```

Setting `M = 60` would leave everything up to spin 20 untouched (mean feature is 15.3 spins) and
guillotine the tail. That is the sharpest body/tail separator available — and precisely the
wrong thing to do to a game whose only good property is the tail.

**What the player feels:** the multiplier ladder reads differently. `2, 5, 8, 11…` vs
`2, 4.9, 7.7, 10.6…` is visible on screen every single feature spin. Non-integer multiplier
steps look wrong. **Verdict: usable only at integer values, i.e. only as a coarse rung, and it
costs max win.**

### 2.5 Lever E — max-win cap

Dead lever for us. The 10 000× cap was hit **zero times in 50M spins** and zero times in 500k
bought features (`[MEASURED]`). Lowering the cap to 5000× would truncate outcomes above 5000×,
which the lognormal model puts at:

```
P(F > 5000)  =  1 − Φ((ln 5000 − 3.8528)/1.2231)  =  1 − Φ(3.8171)  =  6.75e-5
RTP recovered  ≈  t × ∫_{5000}^{∞}(x − 5000) f(x) dx  ≈  0.0071 × 0.30×  ≈  0.0021  =  0.21pp
```
`[DERIVED]` — and it destroys the headline spec to buy 0.2 points. Do not use.

For a game that *does* hit its cap regularly, lever E becomes real: cap truncation is a genuine
RTP faucet and it is the one lever that shows up directly on the marketing sheet.

### 2.6 Weight granularity — the constraint everyone hits first

The RTP resolution reachable via lever C is set by the integer resolution of the scatter weight:

```
Δ(RTP) per 1 unit of scatter weight  =  RTP_feature × ε / w_sc
                                      =  0.7330 × 2.730 / w_sc
                                      =  2.001 / w_sc
```
`[DERIVED]`

| scatter weight | non-scatter total | RTP resolution |
|---|---|---|
| 2 (as shipped) | 124 | **1.00 pp** — unusable |
| 200 | 12 400 | 0.100 pp |
| 2 000 | 124 000 | 0.010 pp |
| **20 000** | **1 240 000** | **0.0010 pp** |

**Rescale the entire weight table by 10 000 before building the ladder.** Weights are pure
ratios; nothing else in the game changes. This costs one edit and is the difference between a
ladder you can hit and a ladder you can't.

```
scale_factor  ≥  RTP_feature × ε / target_resolution
              =  0.7330 × 2.730 / 0.0001   /  w_sc_original
              =  20 010 / 2  =  10 005      →  use 10 000
```

### 2.7 Lever comparison

| | A: paytable scale | B: symbol weights | C: scatter weight | D: multiplier | E: cap |
|---|---|---|---|---|---|
| RTP resolution | continuous | continuous | 0.001pp @ ×10⁴ | ~2pp steps | ~0.2pp |
| hit rate | **exact** | breaks | +0.07pp | **exact** | **exact** |
| CV | **exact** | breaks | +3% over 8pp | small | rises |
| trigger rate | **exact** | moves | −12% over 8pp | **exact** | **exact** |
| win magnitudes | all × k | all move | **exact** | feature only | top only |
| realistic max win | × k | moves | **exact** | falls faster than RTP | truncated |
| buy RTP | tracks automatically | moves | **does not move — must re-price** | tracks | tracks |
| re-cert scope | paytable only | full reel set | weight table | feature config | config |
| player-perceptible | no | **yes** | weakly | **yes** (on-screen) | no |

### 2.8 The architectural fix: split the base and free-spins weight tables

Chain Games has **one** symbol weight table, used by both the base game and the free spins. That
is why lever B is unusable: any weight change moves base RTP and feature RTP together, in a fixed
ratio you cannot control, and drags hit rate with it.

```
now:      BASE_WEIGHTS  →  base spins
          BASE_WEIGHTS  →  free spins        (same table)

fix:      BASE_WEIGHTS  →  base spins
          FS_WEIGHTS    →  free spins        (independent table)
```

With two tables the two RTP pools become independently steerable and the lever set changes
completely:

| what you gain | how |
|---|---|
| Move base RTP without touching the feature | edit `BASE_WEIGHTS` only |
| Move feature RTP without touching base hit rate | edit `FS_WEIGHTS` only |
| A base-only paytable scale | scale pays applied under `BASE_WEIGHTS` evaluation only |
| Cut the 22.65 dead base points (doc 01 §5.1) without collapsing the feature | ← the real prize |
| Richer FS reels (the standard modern pattern: low symbols thinned in free spins) | `FS_WEIGHTS` with reduced K/Q/J |

Cost: two weight tables to certify instead of one, and the analytic ways evaluator (§1) must be
run twice. Both are cheap.

**Recommendation: do this before the ladder, not after.** The §5 ladder works without it, but
every future RTP or feel change is twice as expensive while the tables are welded together, and
the doc 01 base-game rework is effectively blocked without it. `[ESTIMATE]`

---

## 3. The invariance contract

State it as acceptance criteria the build must assert, not as a preference.

| invariant | tolerance | why |
|---|---|---|
| Advertised max win | **identical, all rungs** | it is the headline spec; a different max win is a different game to every affiliate, tracker and operator sheet |
| Realistic max win (p99.99 of the tail) | within −10% of top rung | a cap must remain demonstrably achievable at every rung |
| CV per spin | within ±5% of top rung | the volatility rating on the operator sheet must be truthful for all rungs |
| Hit rate | within ±1pp | the second most-quoted number after RTP |
| Feature trigger rate | within −20% | below that the game stops being the same product |
| Bonus mean/median shape | monotone with RTP, no shape inversion | two rungs must not have different-shaped bonus distributions |
| Buy RTP − base RTP | constant offset | otherwise the buy becomes arbitrage at low rungs (§5.4) |
| Bucket histogram shape | rank order of RTP shares preserved | see §4.2 |

**The core tension:** "max win constant" pushes you to lever C. "CV constant" pushes you to
lever A. You cannot have both exactly. §5 shows that for a feature-dominant model the conflict
is soft — lever C alone drifts CV by only 3% over 8 RTP points.

---

## 4. Two variants at the same RTP are not the same game

The task the ladder must not fail: an operator comparing two 93.00% builds must be told *which*
93.00%. Here are three routes to 93.00% from our model, each fully specified.

### 4.1 Three routes to 93.00%

Required cut: 95.95 → 93.00, i.e. −2.95pp.

**Route C** — scatter weight only.
```
λ  =  (0.9300 − 0.2265) / 0.7330  =  0.959754
p  =  p₀ × λ^(1/2.730)  =  0.01587302 × 0.985066  =  0.01563598
w_sc (×10⁴ scale)  =  19 697        (from 20 000)
```

**Route A** — paytable scale only.
```
k  =  0.9300 / 0.9595  =  0.969255
every paytable entry × 0.969255
```

**Route D** — multiplier step only.
```
Σm(n̄=15.3)  =  15.3·s₀ + d·15.3·14.3/2  =  30.6 + 109.4 d
need × 0.959754:   30.6 + 109.4 d  =  0.959754 × 358.8  =  344.4
d  =  2.868         (and 2.868 is not a shippable on-screen multiplier step)
```

### 4.2 What the operator sheet must show

| | Route C | Route A | Route D |
|---|---|---|---|
| RTP | 93.00% | 93.00% | 93.00% |
| Hit rate | 80.05% | 80.03% | 80.03% |
| SD per spin | 17.36 | 17.18 | ~17.0 |
| **CV** | **18.67** | **18.47** | **~18.3** |
| **Feature trigger** | **1 in 147.1** | **1 in 141.2** | **1 in 141.2** |
| **Mean bonus** | **103.5×** | **100.3×** | **99.3×** |
| Bonus median | 49.0× | 47.5× | 47.4× |
| Bonus p99.9 | 2050× | 1985× | 1960× |
| **Realistic max (50M spins)** | **7702×** | **7466×** | **7363×** |
| Advertised max | 10 000× | 10 000× | 10 000× |
| **P(win ≥ 1000×)** | **1 in 20 840** | **1 in 21 400** | **1 in 22 000** |
| Bonuses per 500-spin session | 3.40 | 3.54 | 3.54 |
| Buy cost at 92.77% buy RTP | 107.31× | 107.31× | 107.31× |
| **Player-visible difference** | bonus rarer | none | multiplier ladder reads `2,4.9,7.7…` |

`[DERIVED]` throughout.

Look at the ≥1000× row. All three are 93.00%, and they deliver the headline "big win" **6% apart
in frequency**. Route C leaves the payout distribution alone and only samples it less often, so
every outcome that *was* ≥1000× still is. Routes A and D shrink outcomes across the 1000×
threshold as well as reducing their frequency, so they lose twice:

```
Route A:  P(F ≥ 1000)  →  P(F ≥ 1000/0.969255)  =  P(F ≥ 1031.7×)
          z: 2.4661 → 2.4915,   tail 0.006828 → 0.006357,   ratio 0.931
Route D:  P(F ≥ 1000)  →  P(F ≥ 1000/0.956)     =  P(F ≥ 1046×)
          z: 2.4661 → 2.5027,   tail 0.006828 → 0.006165,   ratio 0.903
```
`[DERIVED]` using the fitted lognormal from §1.

Three legitimately certifiable 93.00% builds. Route C keeps the payout distribution *bit
identical* and pays for it in bonus cadence. Route A keeps the cadence bit identical and pays
for it at the top of the tail — and, counter-intuitively, delivers the *fewest* 1000× wins of
the three. Route D is unshippable at non-integer `d`.

**This is why "RTP 93%" on an operator sheet is not a specification.** The variant record must
carry the full fingerprint (§6.5), not one number.

---

## 5. WORKED EXAMPLE — the Chain Games variant ladder

### 5.1 Ladder definition

Five rungs, chosen against the market bands that actually exist (§9 for which jurisdiction
forces which floor):

| rung | RTP | intended market | Δ from top |
|---|---|---|---|
| V1 | **95.95%** | .com, UK, Ontario, DK, SE, NL — the certified reference build | — |
| V2 | **94.50%** | tier-2 default; most .com operators' standard band | −1.45pp |
| V3 | **93.00%** | third band | −2.95pp |
| V4 | **91.50%** | Italy (ADM floor 90%) with margin | −4.45pp |
| V5 | **88.00%** | deep discount, only where no numeric floor exists | −7.95pp |

Rung spacing mirrors the shape real studios ship (§10): tight at the top, a wide gap to the
bottom rung.

### 5.2 Lever policy

**Lever C alone, all five rungs.** Justification:

- The advertised max win (10 000×) and the realistic max (7702×) are byte-identical on every
  rung — the single hardest invariant to hold, held exactly.
- The bonus payout distribution is untouched: mean 103.5×, median 49.0×, p99 823×, p99.9 1971×,
  p99.99 3713×, P(F ≥ 1000×) = 1 in 157 — **identical on all five rungs**.
- The base game is untouched: hit rate, bucket shape, near-miss texture.
- CV drift at the bottom rung is +2.95%, inside the ±5% contract.
- Only one number changes in the config blob per rung. One number is auditable; five are not.

Cost, stated honestly: at V5 the bonus arrives 12% less often (1-in-141 → 1-in-158, i.e. 3.16
bonuses per 500-spin session instead of 3.54). Given doc 01's diagnosis that the base game is
inert filler, making the only interesting event rarer is the *worst-feeling* way to remove RTP
from this specific game. If the base game is reworked per doc 01 §5.1, revisit this policy —
a reworked base game with real hit-rate structure would make lever A the better choice.

### 5.3 The ladder, fully solved

Weight table rescaled ×10 000: `K 260000 · Q 240000 · J 220000 · CUFFS 160000 · WHISKEY 130000 ·
BOSS1 100000 · BOSS2 80000 · WILD 50000 · SCATTER <per rung>`. Non-scatter total = 1 240 000.

```
λ      =  (RTP_target − 0.2265) / 0.7330
p_sc   =  0.01587302 × λ^(1/2.730)
w_sc   =  p_sc × 1 240 000 / (1 − p_sc)
```

| rung | RTP | λ | p_sc | **w_scatter** | Δw from V1 |
|---|---|---|---|---|---|
| V1 | 95.95% | 1.000000 | 0.01587302 | **20 000** | — |
| V2 | 94.50% | 0.980218 | 0.01575731 | **19 848** | −152 |
| V3 | 93.00% | 0.959754 | 0.01563598 | **19 697** | −303 |
| V4 | 91.50% | 0.939291 | 0.01551305 | **19 539** | −461 |
| V5 | 88.00% | 0.891542 | 0.01521937 | **19 164** | −836 |

`[DERIVED]` — the entire eight-point ladder is a 4.2% change to one integer.

### 5.4 Resulting fingerprints

| | V1 | V2 | V3 | V4 | V5 |
|---|---|---|---|---|---|
| RTP | 95.95% | 94.50% | 93.00% | 91.50% | 88.00% |
| RTP base | 22.65% | 22.65% | 22.65% | 22.65% | 22.65% |
| RTP feature | 73.30% | 71.85% | 70.35% | 68.85% | 65.35% |
| Feature share of RTP | 76.4% | 76.0% | 75.6% | 75.2% | 74.3% |
| **Feature trigger** | 1 in 141.2 | 1 in 144.0 | 1 in 147.1 | 1 in 150.3 | **1 in 158.3** |
| Hit rate | 80.03% | 80.04% | 80.05% | 80.06% | 80.10% |
| SD per spin | 17.72 | 17.55 | 17.36 | 17.18 | 16.74 |
| **CV** | 18.47 | 18.57 | 18.67 | 18.78 | **19.02** (+2.95%) |
| Mean bonus | 103.5× | 103.5× | 103.5× | 103.5× | 103.5× |
| Bonus p99.9 | 1971× | 1971× | 1971× | 1971× | 1971× |
| P(bonus ≥ 1000×) | 1 in 157 | 1 in 157 | 1 in 157 | 1 in 157 | 1 in 157 |
| Advertised max win | 10 000× | 10 000× | 10 000× | 10 000× | 10 000× |
| Realistic max (50M) | 7702× | 7702× | 7702× | 7702× | 7702× |
| P(win ≥ 1000×)/spin | 1 in 20 080 | 1 in 20 450 | 1 in 20 840 | 1 in 21 250 | 1 in 22 270 |
| Bonuses / 500 spins | 3.54 | 3.47 | 3.40 | 3.33 | 3.16 |
| P(≥1000× in 500 spins) | 2.46% | 2.42% | 2.37% | 2.33% | 2.22% |
| Sessions per 1000× | 40.7 | 41.4 | 42.2 | 43.0 | 45.0 |
| House edge | 4.05% | 5.50% | 7.00% | 8.50% | **12.00%** |

`[DERIVED]`

The ≥1000× row uses the §1 finding that ~90.6% of all ≥1000× spins are feature-driven, so only
that share scales with λ:

```
P(≥1000×)(λ)  =  (0.906 λ + 0.094) × (1 / 20 080)
```

Every invariant in §3 holds. The full eight-point ladder costs the player 11% on big-win
cadence and nothing at all on win size, while nearly tripling the operator's hold.

### 5.5 Buy price must be re-derived per rung — the trap

Lever C does **not** touch the buy, because the buy bypasses the trigger. Left alone, the V5
build would ship a 88.00% base game with a **95.72% buy** — a 7.7-point arbitrage that every
bonus-hunting player and every affiliate will find in a day.

Hold the measured V1 relationship (buy RTP = base RTP − 0.23pp) and re-price:

```
buy_cost  =  E[bonus | 3-scatter entry] / RTP_buy_target
          =  99.55 / (RTP_rung − 0.0023)
```
`[DERIVED]`

| rung | base RTP | target buy RTP | **buy cost** | ship as |
|---|---|---|---|---|
| V1 | 95.95% | 95.72% | 104.00× | **104×** |
| V2 | 94.50% | 94.27% | 105.60× | **105.6×** |
| V3 | 93.00% | 92.77% | 107.31× | **107.3×** |
| V4 | 91.50% | 91.27% | 109.07× | **109×** |
| V5 | 88.00% | 87.77% | 113.42× | **113.4×** |

If the game also ships an ante-bet (§8 of `03-bonus-buy-and-ante-design.md`), the ante multiplier
needs the same treatment: an ante that raises the trigger rate by a fixed factor gives a
different ante RTP at every rung unless the ante cost is re-solved.

### 5.6 Verification runs required before any rung ships

Per rung, not once for the ladder.

**Brute force does not work.** At SD = 17.7:

```
SE(RTP)  =  SD / √n
n = 5e7   →  SE = 17.7/7071  = 0.0025   =  0.25 pp    ← useless for a 0.05pp band
n for ±0.05pp at 1σ  =  (17.7 / 0.0005)²  =  1.25e9 spins
```
`[DERIVED]` A 50M-spin run cannot distinguish V1 from a build 0.4pp off target.

**Decompose instead.** Three terms, and one of them has *zero* sampling error because §1 solved
it analytically:

```
RTP  =  RTP_base  +  t · E[F]

t         analytic, exact:  1 − BinomCDF(2; 25, w_sc/W)          SE = 0
RTP_base  50M base spins,  SD_B ≈ 1.24                            SE = 1.24/√5e7   = 0.0175 pp
E[F]      n_F standalone features,  SD_F ≈ 183, scaled by t       SE = 1.2964/√n_F
```
`[DERIVED]`

| feature sims `n_F` | SE from E[F] | combined SE |
|---|---|---|
| 2e6 | 0.092 pp | 0.094 pp |
| 1e7 | 0.041 pp | 0.045 pp |
| 4e7 | 0.020 pp | 0.027 pp |

**Ship target: 50M base spins + 10M standalone features → ±0.045pp at 1σ.** Evaluation cost is
roughly `50M + 10M × 15.3 ≈ 203M` spin-evaluations against `1.25e9` for the brute-force route —
**6.2× cheaper for the same precision**, and the saving comes almost entirely from replacing the
simulated trigger rate with the exact binomial. `[DERIVED]`

Also required per rung:

- Bucket histogram, checked against V1 for shape (rank order of RTP shares must match).
- Max-win probability by importance sampling, not brute force — see §11.2. This is the check
  that decides whether the rung needs odds disclosure.
- Buy RTP measured, not assumed, against the re-derived cost from §5.5.

---

### 5.7 The alternative ladder, if the base game gets reworked first

If doc 01 §5.1 lands and the base game stops being inert filler, lever C becomes the wrong
choice — a reworked base game with real structure makes the *feature* less dominant, so making it
rarer hurts more, and lever A becomes the better trade. That ladder, fully specified:

```
k  =  RTP_target / 0.9595          applied to every paytable entry
```

| rung | RTP | **k** | all wins | realistic max | trigger | CV | buy cost |
|---|---|---|---|---|---|---|---|
| V1 | 95.95% | 1.000000 | — | 7702× | 1 in 141.2 | 18.47 | 104.00× |
| V2 | 94.50% | 0.984887 | −1.51% | 7586× | 1 in 141.2 | 18.47 | 104.00× |
| V3 | 93.00% | 0.969255 | −3.07% | 7465× | 1 in 141.2 | 18.47 | 104.00× |
| V4 | 91.50% | 0.953622 | −4.64% | 7345× | 1 in 141.2 | 18.47 | 104.00× |
| V5 | 88.00% | 0.917145 | −8.29% | 7064× | 1 in 141.2 | 18.47 | 104.00× |

`[DERIVED]`

Note the buy cost column: under lever A the buy tracks automatically, because scaling the
paytable scales `E[bonus | 3sc]` by the same `k` as the target buy RTP.

```
cost(k)  =  99.55 k / (0.9595 k − 0.0023)
k = 1.000000  →  99.55  / 0.9572  =  104.00×
k = 0.917145  →  91.302 / 0.8777  =  104.02×
```
`[DERIVED]` Constant to within 0.02× across the whole ladder — one fewer thing to get wrong, and
one more reason lever A is the cleaner lever once the max-win argument stops being decisive.
Contrast §5.5, where lever C forces the buy from 104.00× to 113.42× and a missed re-price ships
a 7.7-point arbitrage.

### 5.8 How many rungs, and how far apart

From the shipped evidence in §10: `[DERIVED]`

```
rung count      3 (Pragmatic) to 4 (Hacksaw, Nolimit).  5 is the practical ceiling —
                each rung is a full certification submission (§11.1).
top three gaps  1.0 pp (tight, Pragmatic) to 2.0 pp (Hacksaw)
bottom gap      2× the others, when a deep rung exists at all (Hacksaw: 4.0 pp)
bottom rung     88.x — 3 points of margin above the 85% floor cluster (MT / ON / PA)
```

Our ladder uses 1.45 / 1.50 / 1.50 / 3.50 — Hacksaw's shape, slightly tighter at the top.
Dropping V2 or V4 to make it a four-rung ladder costs one submission and loses nothing
structurally; drop V4, since V3 at 93.00% already clears Italy's 90% floor.

## 6. Implementation

### 6.1 Config schema

```jsonc
// math/variants/chain-games.variants.json
{
  "gameId": "chain-games",
  "mathModelVersion": "1.4.0",
  "invariants": {
    "advertisedMaxWinX": 10000,
    "cvTolerancePct": 5,
    "hitRateTolerancePp": 1.0,
    "triggerRateMinRatio": 0.80
  },
  "weightScale": 10000,
  "baseWeights": {
    "K": 260000, "Q": 240000, "J": 220000, "CUFFS": 160000,
    "WHISKEY": 130000, "BOSS1": 100000, "BOSS2": 80000, "WILD": 50000
  },
  "variants": [
    { "id": "V1", "declaredRtp": "95.95", "scatterWeight": 20000,
      "buyCostX": 104.00, "certRef": "GLI-XXXXX-01", "configHash": "…" },
    { "id": "V2", "declaredRtp": "94.50", "scatterWeight": 19848,
      "buyCostX": 105.60, "certRef": "GLI-XXXXX-02", "configHash": "…" },
    { "id": "V3", "declaredRtp": "93.00", "scatterWeight": 19697,
      "buyCostX": 107.31, "certRef": "GLI-XXXXX-03", "configHash": "…" },
    { "id": "V4", "declaredRtp": "91.50", "scatterWeight": 19539,
      "buyCostX": 109.07, "certRef": "GLI-XXXXX-04", "configHash": "…" },
    { "id": "V5", "declaredRtp": "88.00", "scatterWeight": 19164,
      "buyCostX": 113.42, "certRef": "GLI-XXXXX-05", "configHash": "…" }
  ]
}
```

Note what is **not** in the per-variant record: the paytable, the reel model, the feature award
table, the multiplier schedule. One field per rung. That is the whole point of the lever policy.

### 6.2 Solver

```js
// Solve scatter weight for a target RTP. Closed-form seed, then Newton on the exact CDF.
const NON_SCATTER = 1_240_000;      // weight table ×10 000
const RTP_BASE    = 0.2265;         // measured
const RTP_FEATURE = 0.7330;         // measured, at w_sc = 20 000
const P0          = 20000 / 1_260_000;

function triggerProb(p) {           // P(3+ scatters in 25 independent cells)
  const q = 1 - p;
  const q23 = Math.pow(q, 23), q24 = q23 * q, q25 = q24 * q;
  return 1 - q25 - 25 * p * q24 - 300 * p * p * q23;
}

function scatterWeightForRtp(targetRtp) {
  const lambda = (targetRtp - RTP_BASE) / RTP_FEATURE;
  const tTarget = triggerProb(P0) * lambda;

  let p = P0 * Math.pow(lambda, 1 / 2.730);          // closed-form seed
  for (let i = 0; i < 40; i++) {                      // secant on ln t
    const h = p * 1e-6;
    const f  = Math.log(triggerProb(p))     - Math.log(tTarget);
    const fp = (Math.log(triggerProb(p + h)) - Math.log(triggerProb(p - h))) / (2 * h);
    const step = f / fp;
    p -= step;
    if (Math.abs(step) < 1e-14) break;
  }
  return Math.round(p * NON_SCATTER / (1 - p));
}
```

The closed-form seed is within 0.5% for every rung in §5.3; the Newton pass exists so the
procedure survives a change to the reel model.

**Second-order correction.** Removing scatter weight shrinks `W`, which raises every `q_s`,
which raises `RTP_base` by roughly +0.02pp at V5. Absorb it by re-solving against a simulated
RTP rather than the closed form:

```
w  ←  scatterWeightForRtp(target)
loop:
  rtp_sim  ←  simulate(w)                       # decomposed run, §5.6
  err      ←  rtp_sim − target
  w        ←  w − round(err / 0.0000010)        # 0.001pp per unit at w_sc ≈ 20 000
until |err| < 0.0005
```

Two iterations in practice. `[ESTIMATE]`

### 6.3 Runtime resolution

```
POST /game/session/create
  { playerId, operatorId, brandId, jurisdiction, currency }
        │
        ▼
  RGS variant resolver
    key   = (gameId, operatorId, brandId, jurisdiction)
    value = variant_id                       ← operator-configured, stored, versioned
        │
        ▼
  jurisdiction floor check  (§9 table)
    if declaredRtp(variant_id) < floor(jurisdiction): REJECT, do not downgrade silently
        │
        ▼
  session record: { sessionId, variantId, configHash, declaredRtp, resolvedAt }
        │
        ▼
  client init payload: { paytable, weights, buyCostX, declaredRtp, certRef }
```

Hard rules for the resolver: `[OFFICIAL]`/`[ESTIMATE]` — see §7 for sourcing

1. Resolution inputs are **operator/market attributes only**. Never `playerId` balance, session
   history, deposit total, loss streak, VIP tier, or time of day. Any of those makes it adaptive
   RTP and is prohibited.
2. `variantId` is pinned to `sessionId` at creation and is immutable for that session.
3. Changing an operator's variant takes effect only for sessions created after the change, and
   must not affect any in-flight session or unresolved round. Ship it as: mark the mapping
   version superseded, keep the old mapping resolvable until every session referencing it has
   terminated.
4. Every spin record persists `variantId` and `configHash`, because game recall must reproduce
   the exact math that ran.
5. The client's declared-RTP string is read from the session record, never from a client-side
   constant, never from a build-time define.

### 6.4 Startup assertion

```js
// Fails the deploy, not the spin.
for (const v of variants) {
  const hash = sha256(canonicalJson({
    baseWeights, paytable, featureConfig,
    scatterWeight: v.scatterWeight, buyCostX: v.buyCostX
  }));
  assert(hash === v.configHash, `variant ${v.id}: config drifted from certified blob`);
  assert(v.declaredRtp === certifiedRtpFromLabReport(v.certRef));
}
```

### 6.5 The variant fingerprint record

Ship this next to every rung. It is what makes §4 non-ambiguous, it is what a lab wants, and it
is what an operator's game-ops team should be reading instead of the one RTP number.

```
rtp · rtpBase · rtpFeature · hitRate · sdPerSpin · cv · triggerOneInN ·
meanBonusX · medianBonusX · p99BonusX · p999BonusX · p9999BonusX ·
pWinGe1000xOneInN · advertisedMaxWinX · observedMaxWinX(nSpins) ·
buyCostX · buyRtp · bucketHistogram[9] · simSpins · simSeed · configHash
```

---

## 7. Runtime selection — what the standards actually forbid

The prohibitions are narrower and more specific than "you can't cheat". Quoted from primary
sources so you can point at them in a design review.

### 7.1 Adaptive RTP is banned by clause, not by principle

GLI-19 v3.0 §4.5.2(d): `[OFFICIAL]`

> "Except as provided for by the rules of the game, events of chance shall be independent and
> shall not correlate with any other events within the same game, or events within previous
> games: i. A game shall not adjust the likelihood of a bonus/feature occurring, based on the
> history of awards obtained in previous games; ii. A game shall not adapt its theoretical
> return to the player based on past payouts"

Both sub-clauses bite on the variant resolver. Clause (i) means the trigger rate — our *only*
variant lever — must be a constant of the config, never a function of session state. Clause (ii)
means the variant may not be reselected mid-session under any pretext.

AGCO Registrar's Standards for Internet Gaming, Standard 10.31: `[OFFICIAL]`

> "Rules of play shall not be changed during a game session unless the player is made aware of
> the change and no bets have been placed by the player."

That is the operational rule for rolling a variant change out: **only between sessions, only
with zero committed wagers.** It is not enough to change the config between spins.

### 7.2 The resolver contract

```
resolve(gameId, operatorId, brandId, jurisdiction) -> variantId
```

**Permitted inputs:** game, operator, brand, licensed jurisdiction, currency, channel.
**Forbidden inputs:** playerId, account balance, deposit total, lifetime net position, session
length, recent win/loss history, VIP tier, bet size, time of day, A/B bucket.

Bet size deserves a note. It is legitimate for RTP to differ by *wager option* (a bonus buy is a
different wager option with its own RTP). It is not legitimate for the same wager option to
resolve to a different variant at different stake levels — that is bet-size-dependent RTP and
GLI-19 §4.7.1(a) closes it: `[OFFICIAL]`

> "The minimum percentage requirement shall be met for all wagering configurations. If a game is
> continuously played at any single bet level, line configuration, etc. for the life of the game,
> the minimum percentage requirement shall be satisfied."

### 7.3 What must be recorded

GLI-19 §2.8.3 requires the system to maintain, **per paytable**: `[OFFICIAL]`

> "a) Unique game theme/paytable ID; b) Game configuration data …; c) The date and time the game
> theme/paytable was made available for play; d) Theoretical return to player (RTP) percentage;
> … p) The current status of the game theme/paytable (active, disabled, decommissioned, etc.);
> q) The date and time the game theme/paytable was or is scheduled to be decommissioned"

§2.8.2(q) requires **every game transaction record** to carry the "Unique game theme/paytable
ID". §2.9.2(c) requires the game performance report to carry *both* "Theoretical RTP percentage"
and "Actual RTP percentage" per paytable.

Concretely: each rung is a `paytable ID`, every spin row references it, and the operator's
reporting must be able to reconcile actual against theoretical **per rung**. If your telemetry
aggregates all five rungs into one RTP number you cannot produce that report.

§2.8.5(l)(v) additionally requires an audit entry for any "game rule change, paytable change, or
other configuration change related to game outcome". A variant switch is a logged, attributable
event.

### 7.4 Game recall must reproduce the variant

GLI-19 §4.14.2 requires "full and accurate reconstruction of game outcome". §4.14.3 requires
bonus recall covering "at least the last fifty events of completed bonus/feature games".
`[OFFICIAL]`

Our features can reach 400 spins (`maxSpins: 400`), so a 50-event recall buffer is a hard
requirement, and the replay must resolve against the `configHash` that ran, not against
whatever is deployed today. Store `variantId` + `configHash` on the round, not on the session
only — sessions can outlive a config rollout.

### 7.5 Rollout procedure for changing an operator's rung

```
1. Publish new mapping version M+1 with effective_from timestamp. Do not delete M.
2. New sessions created at or after effective_from resolve to M+1.
3. Sessions created before effective_from keep resolving to M until they terminate.
4. Any round with an uncommitted wager blocks the session from terminating — wait it out
   or force-complete under the interrupted-game rules.
5. Retire M only when session_count(M) == 0 AND no unresolved rounds reference it.
6. Never delete M's config blob — game recall and dispute resolution need it indefinitely.
```
`[DERIVED]` from GLI-19 §2.8 + AGCO 10.31.

---

## 8. Disclosure — what the player must be shown

### 8.1 The RTP must be displayed, and it must be the active one

UKGC RTS 3C: `[OFFICIAL]`

> "the return to player (RTP) percentage or the probability (likelihood) of winning events
> occurring"

must be available before the customer commits to gamble, alongside "a description of the way
the game works and the way in which winners are determined and prizes allocated" and "house edge
(or margin)". The implementation guidance names "the average theoretical return to player
percentage" as the acceptable form.

GLI-19 §4.7.2 conditions the *format*: `[OFFICIAL]`

> "a) The artwork shall fully explain how the displayed RTP was determined (i.e., minimum,
> maximum, average, etc.) and thus how the player may realize it (i.e., wager requirements).
> … d) For games that offer bonus/feature games which require extra credits to be wagered, the
> displayed RTP shall consider that an additional wager was placed unless otherwise advertised."

Clause (d) is the bonus-buy clause. If the info screen says "RTP 95.95%" and the buy returns
95.72%, the artwork must say which is which. Our ladder (§5.5) produces a different buy RTP at
every rung, so **the buy RTP is part of the per-rung disclosure string, not a constant.**

AGCO Standard 10.1 goes further for multi-option games: `[OFFICIAL]`

> "For each game, the theoretical payout shall be provided … different betting options require
> disclosure of the lowest theoretical payout percentage"

So in Ontario the info screen for a game with base / buy / ante must lead with the *lowest* of
the three, not the headline.

### 8.2 The disclosure string, per rung

```
RTP 91.50%              ← the ACTIVE variant, resolved server-side, never a build constant
   base game            91.50%
   feature buy (109×)   91.27%
Maximum win  10,000× total stake
Odds of maximum win  1 in <measured>          ← required if worse than 1 in 100,000,000, §11.2
Volatility  5/5
Feature trigger  1 in 150 spins (average)
```

Rules that follow from the standards, and that a build can assert: `[DERIVED]`

1. The string is rendered from `session.declaredRtp`. A grep for a hard-coded RTP literal in the
   client should return zero hits.
2. Where multiple rungs exist, no marketing surface — game tile, lobby, promo, help screen — may
   show the top rung while a lower one is active. That is the single most common compliance
   failure in variant shipping. `[ESTIMATE]`
3. The demo/free-play build must run the same variant as the operator's real-money build.
   GLI-19 §4.9.1(a): "Free play games shall accurately represent the normal operation of a paid
   game. Games played in free play mode shall not mislead the player about the likelihood of
   winning any awards available in the wagered version of the game." `[OFFICIAL]` A studio demo
   at 96% linked from an operator running 88% is a live breach of this clause.
4. Max-win disclosure is mandatory regardless: GLI-19 §4.4.1(r) — "The artwork shall disclose any
   restrictive features of game play, such as any play duration limits, maximum win values, etc.
   which are implemented as an element of game design." `[OFFICIAL]`

---

## 9. Jurisdiction minimum RTP

| jurisdiction | floor | instrument | tag |
|---|---|---|---|
| **GLI-19 baseline** | **75%** | §4.7.1 — "Each house-banked game shall theoretically payout a minimum of seventy-five percent (75%) during the expected lifetime of the game unless otherwise specified by the regulatory body" | `[OFFICIAL]` |
| Italy (ADM) | **90%** | online gambling framework; the strictest common European floor | `[OFFICIAL]` |
| Ontario (AGCO / iGO) | **85%** | Minimum Technical Standards — "The minimum theoretical payout percentage of a Game is eighty-five (85.000) percent" | `[OFFICIAL]` |
| Malta (MGA) | **85%** | Player Protection Directive (Directive 2 of 2018) art. 22, lowered from 92% → 85%, announced 28 May 2021 | `[OFFICIAL]` |
| Pennsylvania | **85%** | 58 Pa. Code §461a.7 | `[OFFICIAL]` |
| New Jersey | **83%** | N.J.A.C. 13:69E-1.28A — theoretical RTP ≥ 83% | `[OFFICIAL]` |
| Michigan | **80%** | MGCB internet gaming rules | `[ESTIMATE]` — widely reported, not verified against the rule text |
| Nevada | **75%** | Reg. 14 minimum theoretical payout | `[OFFICIAL]` |
| **United Kingdom** | **none** | RTS sets no numeric floor. RTS 3C mandates *disclosure*, not a minimum | `[OFFICIAL]` |
| Sweden, Denmark, Netherlands, Germany | **none found** | these markets constrain the product instead (Germany: €1 max stake, 5 s minimum spin, no autoplay, no buy) | `[ESTIMATE]` |
| Curaçao / Anjouan | none | — | `[ESTIMATE]` |

### What this means for our ladder

```
V1 95.95%  → legal everywhere
V2 94.50%  → legal everywhere
V3 93.00%  → legal everywhere
V4 91.50%  → legal everywhere including Italy (90% floor, 1.5pp margin)
V5 88.00%  → BLOCKED in Italy. Legal in MT/ON/PA (85%), NJ (83%), NV (75%), UK (no floor).
```
`[DERIVED]`

A hypothetical 84% rung would be blocked in MT, ON and PA and legal only in NJ/NV/UK/unregulated.
The 85% cluster (Malta, Ontario, Pennsylvania) is why studio ladders bottom out near 88% rather
than lower: 88.x leaves a 3-point margin against the most common floor while still doubling the
house edge relative to the top rung.

**House edge is the number the operator is actually buying.** From 95.95% to 88.00%:

```
edge₁ = 4.05%     edge₅ = 12.00%     ratio = 2.96×
```
`[DERIVED]` — an 8-point RTP cut is a **196% increase in hold**. That is the entire commercial
reason variant ladders exist, and it is why the bottom rung is the one operators in unregulated
markets actually run.

The floor check belongs in the resolver (§6.3), asserted, not documented:

```js
const FLOORS = { IT: 0.90, MT: 0.85, ON: 0.85, PA: 0.85, NJ: 0.83, NV: 0.75, UK: 0, COM: 0 };
if (parseFloat(variant.declaredRtp)/100 < (FLOORS[jurisdiction] ?? 0.75))
  throw new Error(`variant ${variant.id} below ${jurisdiction} floor`);   // never downgrade silently
```

---

## 10. Real shipped ladders

### 10.1 Hacksaw Gaming — four rungs, band-targeted

Published on Hacksaw's own game pages. `[OFFICIAL]`

| game | V1 | V2 | V3 | V4 | gaps | max win | vol |
|---|---|---|---|---|---|---|---|
| Wanted Dead or a Wild | 96.38 | 94.55 | 92.33 | 88.42 | 1.83 / 2.22 / 3.91 | 12 500× | 4/5 |
| R.I.P. City | 96.22 | 94.27 | 92.32 | 88.02 | 1.95 / 1.95 / 4.30 | 12 500× | 3/5 |
| Le Bandit | 96.34 | 94.23 | 92.17 | 88.36 | 2.11 / 2.06 / 3.81 | 10 000× | 3/5 |
| Chaos Crew 2 | 96.27 | 94.22 | 92.41 | 88.28 | 2.05 / 1.81 / 4.13 | 20 000× | 5/5 |
| **band mean** | **96.30** | **94.32** | **92.31** | **88.27** | 1.99 / 2.01 / 4.04 | | |
| **band spread** | ±0.08 | ±0.17 | ±0.12 | ±0.20 | | | |

Read the spread. Hacksaw is aiming at fixed **bands** — 96.3 / 94.3 / 92.3 / 88.3 — and landing
±0.1–0.2pp off. A studio using a continuous lever would hit the band exactly. **The scatter is
evidence of a discrete lever** (weight or reel-strip based), the same constraint §2.6 describes,
and evidence that they accept ~0.2pp of slop rather than distort the model to chase a round
number. `[DERIVED]`

The rung structure is also informative: **−2 / −2 / −4**. The top three rungs are close enough
that the game is recognisably the same product; the fourth is a deliberate cliff aimed at
unregulated markets.

Max win is **identical across all four rungs of every game** — confirming the invariance contract
in §3 is what the market actually enforces. `[OFFICIAL]`

### 10.2 Pragmatic Play — three rungs, exactly 1.00pp apart

| game | V1 | V2 | V3 | gaps | max win |
|---|---|---|---|---|---|
| Sweet Bonanza 2500 | 96.52 | 95.53 | 94.54 | 0.99 / 0.99 | 25 000× |
| Gates of Olympus | 96.50 | 95.51 | 94.50 | 0.99 / 1.01 | 5 000× |

`[OFFICIAL]` (Pragmatic game pages / published game rules)

Every gap is 1.00pp ±0.01. That is a *continuous* lever hitting its target to a hundredth of a
point — paytable scaling or a very high-resolution weight table, and a target set as an exact
decrement rather than a band. Opposite engineering choice from Hacksaw, visible in the numbers.
`[DERIVED]`

Pragmatic's ladder is also **shallower**: 94.54% is the floor, not 88%. A 96.52 → 94.54 ladder is
a 3.48% → 5.46% edge, a 57% hold increase. Hacksaw's 96.30 → 88.27 is 3.70% → 11.73%, a 217%
increase. Different commercial posture, and it shows in one number. `[DERIVED]`

### 10.3 Nolimit City

Nolimit publishes a single headline RTP per game and does not print the ladder on its own game
pages. `[OFFICIAL]` What their pages *do* publish is unusually complete otherwise — Fire in the
Hole: RTP 96.06%, hit frequency 25.98%, free-spins trigger 1 in 200, max win 60 000×, **max-win
probability 1 in 2.4M**.

Reported reduced configurations, third-party sourced: `[ESTIMATE]`

| game | headline | reported reduced |
|---|---|---|
| Mental | 96.08–96.09% | observed as low as 90.05% at one operator |
| Deadwood R.I.P. | 96.09% | reported range 92.03–96.09% |
| San Quentin xWays | 96.03% | reported 94.x / 92.x bands |
| Fire in the Hole | 96.06–96.07% | not published |

The published shape is consistent with a 96.0x / 94.x / 92.x ladder with deeper rungs available
on request, but the exact numbers are not primary-sourced. Treat as `[ESTIMATE]` until a
Nolimit-published sheet is obtained.

### 10.4 Cross-studio benchmark for our reachability argument

| | Nolimit Fire in the Hole | Pragmatic Sweet Bonanza 2500 | **Chain Games** |
|---|---|---|---|
| Max win | 60 000× | 25 000× | 10 000× |
| P(max win) | **1 in 2.4M** | 1 in 66 722 269 | **≈ 1 in 70–100M** `[DERIVED]` |
| Hit rate | 25.98% | 42.9% (1 in 2.33) | **80.03%** |
| Feature trigger | 1 in 200 | 1 in 450.57 | 1 in 141 |
| Buy cost | — | 100× / 500× / 1000× | 104× |

`[OFFICIAL]` for the first two columns, from the studios' own published sheets.

**Nolimit's 60 000× cap is roughly 30× more reachable than our 10 000× cap.** Six times the
headline number, thirty times the odds of getting it. That is the doc-01 reachability defect
expressed against a competitor's published figure rather than against an internal rule of thumb.

### 10.5 The Stake Engine architecture — variants as lookup-table weights

The open-source Stake Engine math SDK implements a fundamentally different variant mechanism
worth knowing before committing to §5's design. `[OFFICIAL]` (StakeEngine/math-sdk)

```
1. Simulate N "books" (complete round outcomes, including full feature transcripts).
2. Write each book to a lookup table with a weight.
3. Run the optimiser: solve for the weight vector that hits the target RTP AND the target
   win-distribution shape simultaneously.
4. At runtime the RGS draws a row from the weighted lookup table and returns the book.
```

Also documented as a first-class RTP lever: multiple reel strips per game type with different
RTP profiles (`BR0`, `BR1` for base; `FR0`, `FR1` for free game), selected by a weighted draw in
`create_board_from_reelstrips()`, with the optimiser choosing the weights.

Why this matters for a variant ladder:

- **A rung is a weight vector, not a math change.** The book set — every reel outcome, every
  feature transcript, the max win itself — is byte-identical across rungs. Only the sampling
  weights differ.
- **You can hold the distribution shape as an explicit constraint** rather than hoping the lever
  is shape-neutral. Target RTP *and* target bucket histogram go into the same solve.
- **Every rung is reproducible from one simulation run.** No re-simulation per rung.
- Cost: the lookup table is large, the RGS must serve books rather than seeds, and game recall
  serves the stored book.

For Chain Games this is a rewrite, not a tweak. But if the base game is reworked per doc 01 §5.1,
that rewrite is the moment to adopt it — the ladder in §5 becomes five weight vectors over one
book set, and the "two variants at the same RTP play differently" problem in §4 becomes an
explicit, solvable constraint instead of a lever-choice argument.

---

## 11. Certification implications

### 11.1 Each rung is a separate submission

GLI-19 treats the paytable — not the game — as the certified unit (§2.8.3, §2.9.2). Budget per
rung: `[ESTIMATE]`

- one PAR sheet / math report
- one RNG-mapping and outcome verification run
- one config hash registered against a lab report ID
- one entry in the operator-facing game sheet with the full fingerprint (§6.5)

A five-rung ladder is five submissions. This is the real cost of a ladder and it is why studios
standardise on 3–4 rungs and reuse band targets across their whole catalogue (§10.1).

### 11.2 The max-win odds trap — this one bites our ladder

GLI-19 §4.7.3: `[OFFICIAL]`

> "The odds of achieving the highest advertised award that is based solely upon chance shall
> occur at least once in one hundred million (100,000,000) games, unless the game artwork
> prominently displays the actual odds of that award to the player. … If the highest advertised
> award can occur within a bonus/feature, the odds calculation shall include the odds of
> obtaining the bonus/feature including the odds to achieve the award. **This rule shall apply to
> all wager categories that can win the highest advertised award.**"

Apply it to Chain Games. The cap was hit **zero times in 50M spins and zero times in 500 000
bought features**; highest observed 9104×. `[MEASURED]` Estimating from the fitted lognormal and
correcting for its known thin-tail bias:

```
P(F ≥ 10 000×)         ≈ 1.4e-6 … 2.0e-6            per bonus
P(cap) per spin  =  t × P(F ≥ 10 000×)
   V1 (t = 1/141.2)    ≈ 1 in 71M … 101M
   V5 (t = 1/158.3)    ≈ 1 in 79M … 113M
```
`[DERIVED]`

**The estimate straddles the 1-in-100M line, and the lower rungs push it across.** Three
consequences, all of which must be resolved before submission:

1. The max-win probability must be **measured per rung**, by importance sampling, not read off a
   brute-force run. 50M spins cannot resolve a 1-in-10⁸ event.
2. If any rung lands worse than 1 in 100M, that rung's artwork must display the actual odds — and
   the number differs per rung, so it joins the per-rung disclosure string (§8.2).
3. Cleanest fix: **lower the advertised cap to a figure the distribution actually reaches.** At
   p99.99 = 3713× and a 500k-feature maximum of 9104×, a 7500× cap sits inside the observed range
   at every rung and passes §4.7.3 comfortably. Doc 01 §5.3 asked for exactly this; §4.7.3 turns
   a design preference into a certification requirement.

The exemption clause — "This odds rule shall not apply to games which make it possible for a
player to win the highest advertised award multiple times through the use of a bonus/feature" —
does **not** obviously cover us, because 10 000× is a truncating cap on total round win, not a
repeatable award. Confirm with the lab; do not assume it.

### 11.3 The other floor: §4.7.1 applies per wagering configuration

> "The minimum percentage requirement shall be met for all wagering configurations."

Every rung × every wager option (base, buy, ante) must clear 75% independently and clear the
jurisdiction floor independently. Our V5 buy at 87.77% is fine; a hypothetical 84% rung's buy at
83.77% would fail Malta/Ontario/Pennsylvania even if the base game at 84% did not — because the
Ontario disclosure rule (§8.1) makes the *lowest* option the disclosed number.

### 11.4 Per-rung acceptance checklist

Nothing ships until every row is green, for every rung:

| check | criterion |
|---|---|
| RTP | within ±0.05pp of declared, by decomposed simulation (§5.6) |
| Simulation size | ≥ 50M base spins + ≥ 2M standalone features |
| Hit rate | within ±1pp of V1 |
| CV | within ±5% of V1 |
| Trigger rate | ≥ 80% of V1 |
| Bucket histogram | rank order of RTP shares matches V1 |
| Max win | identical advertised figure; odds measured by importance sampling |
| §4.7.3 | odds ≥ 1 in 100M, or odds displayed in artwork |
| Buy RTP | re-derived, within ±0.05pp of `RTP_rung − 0.23pp` |
| Buy/ante floor | every wager option ≥ jurisdiction floor |
| Config hash | matches lab report reference (§6.4) |
| Disclosure string | rendered from server variant record, zero client literals |
| Demo build | runs the same variant as the operator's live build |

---

## BUILD PARAMETERS

```json
{
  "measuredModel": {
    "rtp": 0.9595,
    "rtpBase": 0.2265,
    "rtpFeature": 0.7330,
    "hitRate": 0.8003,
    "sdPerSpin": 17.73,
    "cv": 18.47,
    "triggerOneInN": 141.2,
    "triggerProbAnalytic": 0.0070841,
    "scatterCellProb": 0.01587302,
    "cellsPerSpin": 25,
    "scatterMixAtTrigger": { "3": 0.9132, "4": 0.0810, "5plus": 0.0058 },
    "expectedSpinsAwarded": 10.19,
    "meanFeatureLengthSpins": 15.3,
    "meanBonusNaturalX": 103.5,
    "meanBonusBoughtX": 99.55,
    "medianBonusX": 47.12,
    "bonusLognormalMuNatural": 3.8917,
    "bonusLognormalMuBought": 3.8528,
    "bonusLognormalSigma": 1.2231,
    "bonusSecondMoment": 44200,
    "bonusSdX": 183.0,
    "varianceBaseOnly": 1.53,
    "featureShareOfVariance": 0.995,
    "advertisedMaxWinX": 10000,
    "observedMaxWinX_50M": 7702,
    "observedMaxBonusX_500k": 9104,
    "capHitsIn50MSpins": 0
  },
  "leverElasticities": {
    "dLnTrigger_dLnScatterProb": 2.730,
    "dLnWays5OAK_dLnSymbolWeight_K": 3.162,
    "multiplierSumElasticity_step_at_n10": 0.871,
    "multiplierSumElasticity_start_at_n10": 0.129,
    "multiplierSumElasticity_step_at_n40": 0.967
  },
  "weightTable": {
    "requiredScaleFactor": 10000,
    "rtpResolutionPerScatterUnit": 0.000010,
    "nonScatterTotalScaled": 1240000,
    "scaled": {
      "K": 260000, "Q": 240000, "J": 220000, "CUFFS": 160000,
      "WHISKEY": 130000, "BOSS1": 100000, "BOSS2": 80000, "WILD": 50000
    }
  },
  "ladder": [
    { "id": "V1", "rtp": 0.9595, "lambda": 1.000000, "scatterWeight": 20000,
      "triggerOneInN": 141.2, "sdPerSpin": 17.72, "cv": 18.47, "hitRate": 0.8003,
      "buyRtp": 0.9572, "buyCostX": 104.00, "pWinGe1000xOneInN": 20080,
      "bonusesPer500Spins": 3.54, "houseEdge": 0.0405, "blockedIn": [] },
    { "id": "V2", "rtp": 0.9450, "lambda": 0.980218, "scatterWeight": 19848,
      "triggerOneInN": 144.0, "sdPerSpin": 17.55, "cv": 18.57, "hitRate": 0.8004,
      "buyRtp": 0.9427, "buyCostX": 105.60, "pWinGe1000xOneInN": 20450,
      "bonusesPer500Spins": 3.47, "houseEdge": 0.0550, "blockedIn": [] },
    { "id": "V3", "rtp": 0.9300, "lambda": 0.959754, "scatterWeight": 19697,
      "triggerOneInN": 147.1, "sdPerSpin": 17.36, "cv": 18.67, "hitRate": 0.8005,
      "buyRtp": 0.9277, "buyCostX": 107.31, "pWinGe1000xOneInN": 20840,
      "bonusesPer500Spins": 3.40, "houseEdge": 0.0700, "blockedIn": [] },
    { "id": "V4", "rtp": 0.9150, "lambda": 0.939291, "scatterWeight": 19539,
      "triggerOneInN": 150.3, "sdPerSpin": 17.18, "cv": 18.78, "hitRate": 0.8006,
      "buyRtp": 0.9127, "buyCostX": 109.07, "pWinGe1000xOneInN": 21250,
      "bonusesPer500Spins": 3.33, "houseEdge": 0.0850, "blockedIn": [] },
    { "id": "V5", "rtp": 0.8800, "lambda": 0.891542, "scatterWeight": 19164,
      "triggerOneInN": 158.3, "sdPerSpin": 16.74, "cv": 19.02, "hitRate": 0.8010,
      "buyRtp": 0.8777, "buyCostX": 113.42, "pWinGe1000xOneInN": 22270,
      "bonusesPer500Spins": 3.16, "houseEdge": 0.1200, "blockedIn": ["IT"] }
  ],
  "invariantContract": {
    "advertisedMaxWinX": "identical all rungs",
    "realisticMaxWinDriftMaxPct": 10,
    "cvTolerancePct": 5,
    "hitRateTolerancePp": 1.0,
    "triggerRateMinRatio": 0.80,
    "buyRtpOffsetFromBasePp": -0.23,
    "bucketHistogramRankOrder": "must match V1"
  },
  "jurisdictionFloors": {
    "GLI19_BASELINE": 0.75, "IT": 0.90, "MT": 0.85, "ON": 0.85, "PA": 0.85,
    "NJ": 0.83, "MI": 0.80, "NV": 0.75, "UK": null, "SE": null, "DK": null,
    "NL": null, "DE": null, "COM": null
  },
  "regulatoryClauses": {
    "minPayoutPct": "GLI-19 v3.0 4.7.1 — 75% minimum, all wagering configurations",
    "rtpDisplay": "GLI-19 v3.0 4.7.2 — format, buy-wager inclusion",
    "maxWinOdds": "GLI-19 v3.0 4.7.3 — 1 in 100,000,000 or display actual odds",
    "restrictiveFeatureDisclosure": "GLI-19 v3.0 4.4.1(r) — max win values must be disclosed",
    "adaptiveRtpBan": "GLI-19 v3.0 4.5.2(d) — no adaptation to past payouts or award history",
    "freePlayParity": "GLI-19 v3.0 4.9.1(a) — demo must represent the paid game",
    "perPaytableRecords": "GLI-19 v3.0 2.8.3 / 2.8.2(q) / 2.9.2",
    "gameRecall": "GLI-19 v3.0 4.14.2 / 4.14.3 — 50 bonus events minimum",
    "midSessionChange": "AGCO Registrar's Standards iGaming 10.31",
    "lowestOptionDisclosure": "AGCO Registrar's Standards iGaming 10.1",
    "ukRtpDisclosure": "UKGC RTS 3C"
  },
  "competitorLadders": {
    "hacksaw_bands": [96.30, 94.32, 92.31, 88.27],
    "hacksaw_bandSpreadPp": [0.08, 0.17, 0.12, 0.20],
    "hacksaw_wantedDeadOrAWild": [96.38, 94.55, 92.33, 88.42],
    "hacksaw_ripCity": [96.22, 94.27, 92.32, 88.02],
    "hacksaw_leBandit": [96.34, 94.23, 92.17, 88.36],
    "hacksaw_chaosCrew2": [96.27, 94.22, 92.41, 88.28],
    "pragmatic_sweetBonanza2500": [96.52, 95.53, 94.54],
    "pragmatic_gatesOfOlympus": [96.50, 95.51, 94.50],
    "nolimit_reportedRange_mental": [90.05, 96.09],
    "nolimit_reportedRange_deadwoodRip": [92.03, 96.09]
  },
  "competitorReference": {
    "nolimit_fireInTheHole": { "rtp": 0.9606, "hitRate": 0.2598, "triggerOneInN": 200,
      "maxWinX": 60000, "maxWinOneInN": 2400000 },
    "pragmatic_sweetBonanza2500": { "rtp": 0.9652, "hitRate": 0.4292, "triggerOneInN": 450.57,
      "maxWinX": 25000, "maxWinOneInN": 66722269, "buyCostX": [100, 500, 1000],
      "anteCostX": [2.5, 12] }
  }
}
```

---

## GAPS

- **`Var(B)` = 1.53 is a residual, not a measurement.** It was backed out of the measured total
  variance after subtracting the feature term. A base-only simulation (feature suppressed) would
  pin it directly and would also settle whether the ≥1000× bucket is 90% or 100% feature-driven.
  Every CV figure in §5.4 inherits this uncertainty, though the sensitivity is low — `Var(B)` is
  0.5% of the total.
- **`E[F²]` is inferred, not measured.** The lognormal fit gives 49 015; the total-variance
  residual gives 44 200; they disagree by 11% because the real tail is thinner than lognormal
  above p99.9. Emit `E[F²]` directly from the simulator and this disappears.
- **The max-win probability is an estimate spanning 1-in-71M to 1-in-113M.** It decides whether
  §11.2 forces odds disclosure. It cannot be resolved by brute force and needs an importance-
  sampling run per rung. This is the single highest-value missing measurement in this document.
- **The elasticity 2.730 is local.** It was evaluated at p = 0.01587 over a 5% perturbation. It is
  used down to p = 0.01522, where the true value drifts slightly. The Newton solver in §6.2 makes
  this harmless, but do not reuse 2.730 for a different reel geometry or a different scatter
  weight regime.
- **The second-order base-RTP effect of removing scatter weight (~+0.02pp at V5) is estimated,
  not simulated.** The closed-form ladder in §5.3 will therefore land a hair high. The two-pass
  solver in §6.2 corrects it; the table has not yet been re-run through that pass.
- **Nolimit City's exact ladder is not primary-sourced.** They publish one RTP per game. The
  92.03–96.09 and 90.05 figures are third-party observations of live operator configs, not a
  studio sheet. A Nolimit game-info PDF or an operator integration sheet would settle it.
- **Push Gaming, Relax, Play'n GO and Print Studios ladders are not collected.** Play'n GO is
  reported to run the widest ladder in the market (Book of Dead down to ~84%) but this is
  secondary-database sourced and unverified.
- **Sweden, Denmark, Netherlands and Germany are listed as "no numeric floor" on secondary
  evidence.** None of the four regulators' technical standards were read directly. Before shipping
  V5 into any of them, read the instrument.
- **The buy-RTP offset of −0.23pp is inherited from the current build, not chosen.** Whether the
  buy should sit below, at, or above base RTP is a commercial decision this document does not
  make; see `03-bonus-buy-and-ante-design.md`.
- **The ante bet is not modelled.** If Chain Games ships an ante, every rung needs an ante cost
  and an ante RTP solved the same way as the buy, and the ante's trigger-rate boost interacts
  with lever C multiplicatively — the two must be solved jointly, not sequentially.
- **The split-weight-table recommendation (§2.8) is untested.** Splitting `BASE_WEIGHTS` from
  `FS_WEIGHTS` changes the feature's payout distribution — `E[F]`, `σ_F` and the lognormal fit all
  have to be re-measured, and the §5 ladder re-solved against the new `RTP_feature`. It is the
  right architecture and it is not free.
- **`Var(B) ≈ 1.53` and `SD_B ≈ 1.24` feed the §5.6 sample-size arithmetic.** If the base game is
  reworked per doc 01 §5.1, `SD_B` rises sharply (fewer, larger base wins) and the 50M-base-spin
  figure has to be re-derived.
- **No rung has been simulated.** Every number in §5.3, §5.4 and §5.7 is closed-form. They are
  predictions from a model that reproduced the measured trigger rate to 4 significant figures and
  the measured bucket frequencies above 50× to within 15%, but they are still predictions.
  Run the ladder before believing the table.
