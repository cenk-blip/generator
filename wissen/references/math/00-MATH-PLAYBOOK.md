# 00 — THE MATH PLAYBOOK

**The ordered procedure that turns "I want a game that feels like X" into a shipped, verified math
model.** This is the entry point to the math section. Read it end to end once; then work the steps
in order. Every step names the reference document that carries the detail.

You do not need prior slot-math knowledge to follow this. You do need to run the steps **in order**
— each step is invariant under every step that comes after it, which is the whole reason the order
exists. Doing step 5 before step 1 is how a game ends up "too classic" and nobody can say why.

---

## How to read the tags

| Tag | Meaning |
|---|---|
| `[IDENTITY]` | mathematically necessary; cannot be tuned away |
| `[DERIVED]` | computed from stated inputs in one of the reference docs |
| `[MEASURED]` | read from a real simulator run or a shipped game's published data |
| `[BENCHMARK]` | industry reference from `02-benchmark-table-modern-slots.md` (66 titles, 12 studios) |
| `[ESTIMATE]` | informed judgement; the number is a starting point, not a fact |

Numbers in this document without a tag are from the tagged tables in the reference docs; follow the
cross-reference.

---

## The one-page map

```
STEP 0   Build the harness            → nothing below is measurable without it   [12]
STEP 1   Pick the target profile      → RTP, hit rate, split, cap, trigger, SD   [01][02][06]
STEP 2   Pick the pay model           → decides which formulas apply             [07]
STEP 3   Build weights + paytable     → closed form, no simulation               [04]
STEP 4   Build the feature            → criticality gate first, tail second      [08][05]
STEP 5   Simulate + diagnose          → bucket histogram → knob                  [01][12]
STEP 6   Optimise to target           → min-KL allocator, then annealing         [06]
STEP 7   Price the buys               → forced by steps 1 and 4                  [03][02][08]
STEP 8   Verify                       → 28 numeric gates                         [05][12][13]
STEP 9   Document                     → PAR sheet, generated not written         [05][10]
```

Everything before step 5 is arithmetic. If you are simulating before step 5, you are guessing.

**The single most important structural fact in this document:** for a 5×5 independent-weighted-cell
ways game, base RTP, hit rate, trigger rate and feature length all have exact closed forms that run
in milliseconds. Our own game's analytic values match 50-million-spin measurements to 4 significant
figures (`04` §3, `05` §6, `10` §5, `12` §6.1). **A high-volatility slot cannot be certified by
simulation** — at 10⁸ spins the 99% CI on RTP is still ±0.46 pp, and hitting the 0.01% regulatory
bar by brute force needs 1.21 × 10¹¹ spins (`06` §8.2). Compute; simulate only as a cross-check.

---

# STEP 0 — Build the harness before you build the game

**Decide:** whether the numbers you are about to produce can be trusted. Nothing else in this
document means anything if the answer is no.

**Build, in this order** (`12-tuning-harness-and-tooling.md` §3, §4, §7):

| # | Artefact | What it does | Non-negotiable because |
|---|---|---|---|
| 0.1 | One math kernel, injected RNG | the simulator and the runtime are the *same code* | if they differ, nothing measured describes the shipped game |
| 0.2 | `test/differential.js` — 5 levels | proves fast kernel ≡ reference kernel bit-for-bit | `12` §1: a one-keystroke config divergence was worth **−71.77 pp** of RTP |
| 0.3 | A 7-case mutation suite | proves the differential test can *fail* | a differential test that cannot fail is decoration |
| 0.4 | `test/oracle.js` — closed-form constants | catches drift the differential test cannot see | committed constants force config changes into review |
| 0.5 | xoshiro128++ or sfc32 or PCG | RNG with a real period and independent streams | `12` §7.1: mulberry32 seeds 1000 and 1007 produce **byte-identical output after 3.9 M spins** — parallel shards silently duplicate samples |
| 0.6 | Welford + Chan-merge accumulators | sharded runs are statistically identical to single-threaded | you cannot store 10⁹ samples |
| 0.7 | Log-spaced histogram (200 bins/decade) + exact top-K heap (K = 20 000) | percentiles and tail, from one run | exact quantiles above `1 − K/N` |
| 0.8 | Wins stored in **scale units**, not currency | re-derive RTP/SD/buckets/percentiles at any `PAY_SCALE` in O(K) | never sweep `PAY_SCALE` — rescale one run |

**Verify before moving on:**
- Differential test passes bit-identically on ≥ 200 k spins and ≥ 20 000 synthetic boards.
- Every mutation in the suite makes it **fail**.
- RNG: draw 10⁷ symbols, χ² over the weight table, df = n−1; must not reject at either tail.
- Feature-length distribution has the right tail. `04` §11: a 64-bit xorshift implemented with
  32-bit JS bitwise ops produced **RTP 41% and max win 35×** on a model whose truth is 95.3% and
  10 000×. Short-period generators kill long retrigger chains first, and that is where the tail is.

**Detail:** `12-tuning-harness-and-tooling.md` (whole document). RNG correctness and rejection
sampling: `10-certification-rng-and-compliance-math.md` §2.

---

# STEP 1 — Choose the target profile

**Decide:** volatility class, total RTP, hit rate, base/feature RTP split, max win, bonus trigger
rate, buy price, target SD, target bucket histogram. All nine, before anything else. Write them into
`profile.target.json` (`12` §5.1) and treat that file as reviewed code.

**Compute (in this order — each is forced by the one above):**

```
(F1)  avg win per hit           = RTP_total / hit_rate                       [IDENTITY]
(F2)  base avg win per hit      = RTP_base  / hit_rate                       [IDENTITY]
(F3)  SD_min                    = RTP · sqrt(1/hit_rate − 1)                 [IDENTITY]
(F4)  SD_max                    = sqrt( RTP · (X_cap − RTP) )                [IDENTITY]
(F5)  E_feature                 = f · RTP · N          f = feature share, N = 1-in-N trigger
(F6)  buyPrice                  = E_feature / RTP_buy   ≈  f · N             [IDENTITY]
(F7)  P(max win)                ≈ 1 / (468 · X_cap)                          [BENCHMARK]
(F8)  X_cap                     ≈ 12 000 · 1.75^(volClass − 3)               [BENCHMARK]
(F9)  φ = fraction of hits paying ≥ 1×
                                = (RTP_base/hit_rate − μ⁻) / (μ⁺ − μ⁻)       [IDENTITY]
```

**(F1) is the number that decides whether the game feels good.** It is not tunable — it is forced
the moment you pick RTP and hit rate. `01` §1: our shipped game has base `(F2) = 0.28×`, which is
why four spins in five return less than the stake and the product reads as "too classic".

**(F9) is the number everyone forgets.** `13` §8.1: cutting hit rate alone does not fix the body —
it makes the same sub-stake dribble rarer. At base RTP 22.65% and 24% hit rate the mean base hit is
**0.970×, still below stake**, and only 36% of hits could possibly pay above stake. At base RTP 30%
that rises to 60.5%. **A body fix is a hit-rate change AND an RTP-split change.**

## 1.1 The three ready-made target profiles

Pick one row of this table and the whole build has a spec. All three are internally consistent:
frequencies sum to 1, RTP shares sum to the stated RTP, and every identity above closes.

| | **A — HIGH-VOL WAYS** | **B — EXTREME** | **C — TUMBLE / MEDIUM** |
|---|---|---|---|
| Reference houses | Hacksaw, Pragmatic 1000-series | Nolimit City, Relax | Pragmatic Sugar Rush / Gates |
| Volatility class | 4 / 5 | 5 / 5 (Extreme–Insane) | 3–4 / 5 |
| **RTP total** | **96.00%** | **96.00%** | **96.50%** |
| **Hit rate** | **24.00%** | **20.00%** | **30.00%** |
| avg win / hit (F1) | 4.00× | 4.80× | 3.217× |
| **Base RTP / Feature RTP** | **66.2 / 29.8 pp** | **65.5 / 30.5 pp** | **66.6 / 29.9 pp** |
| feature share `f` | 31.0% | 31.8% | 31.0% |
| base avg win / hit (F2) | 2.76× | 3.28× | 2.22× |
| **Max win** | **20 000×** | **30 000×** | **5 000×** |
| P(max win) (F7) | 1 in 9 360 000 | 1 in 14 040 000 | 1 in 2 340 000 |
| max-win RTP budget | 0.214 pp | 0.214 pp | 0.214 pp |
| **Bonus trigger** | **1 in 323** | **1 in 220** | **1 in 323** |
| **Standard buy price** | **100×** | **70×** | **100×** |
| buy tier ladder | 100 / 250 / 500× | 3 / 70 / 200 / 600× | 100 / 500× |
| **SD per spin** | **20 ± 2×** | **29 ± 3×** | **13.5 ± 1.5×** |
| CV | 20.8 | 30.2 | 14.0 |
| SD_min (F3) | 1.71 | 1.92 | 1.47 |
| SD_max (F4) | 138.6 | 169.7 | 69.5 |
| **P(win ≥ 1000×)** | **1 in 9 091 spins** | **1 in 7 640 spins** | **1 in 24 180 spins** |
| P(≥1000× per 500-spin session) | 5.3% | 6.3% | 2.0% |
| **Feature mean** | 96.3× | 67.1× | 96.6× |
| Feature median | 40× | 24× | 48× |
| Feature p99.99 | 7 220× | 10 065× | 1 932× |
| **Shape `S` = p99.99/mean** | **75** | **150** | **20** |
| tail class (`08` §12 step 1) | truncated power law | power law | Weibull β=½ |
| target tail index α | 2.1–2.5 | 1.8–2.0 | — |
| cap / p99.99 (must be 2–3) | **2.77** ✓ | **2.98** ✓ | **2.59** ✓ |
| Spins awarded | 10 | 8 | 10 |
| Retrigger offspring mean `A` | 0.30 | 0.33 | 0.25 |
| E[feature length] `= award/(1−A)` | 14.3 | 11.9 | 13.3 |
| Dead-spin rate (0×) | 76.0% | 80.0% | 70.0% |
| Anticipation rate (≥2 scatters after reel 2) | 1 in 25 | 1 in 30 | 1 in 25 |
| LDW : real-win ratio (gate ≤ 2.0) | 1.35 | 0.83 | 1.32 |

### Target bucket histogram — Profile A (RTP 96.00%, hit 24.00%)

| Bucket | Frequency | Cond. mean μ | RTP points | RTP share |
|---|---:|---:|---:|---:|
| 0× (dead) | 76.0000% | 0 | 0.00 | 0.00% |
| 0–1× | 14.4330% | 0.6554 | 9.46 | 9.85% |
| 1–5× | 8.0000% | 2.00 | 16.00 | 16.67% |
| 5–20× | 1.1000% | 9.00 | 9.90 | 10.31% |
| 20–50× | 0.2400% | 30.0 | 7.20 | 7.50% |
| 50–100× | 0.1000% | 70.0 | 7.00 | 7.29% |
| 100–500× | 0.1000% | 200 | 20.00 | 20.83% |
| 500–1000× | 0.01600% | 690 | 11.04 | 11.50% |
| 1000×+ | 0.01100% | 1 400 | 15.40 | 16.04% |
| **total** | **100.0000%** | | **96.00** | **100.00%** |

### Target bucket histogram — Profile B (RTP 96.00%, hit 20.00%)

| Bucket | Frequency | Cond. mean μ | RTP points | RTP share |
|---|---:|---:|---:|---:|
| 0× | 80.0000% | 0 | 0.00 | 0.00% |
| 0–1× | 11.0007% | 0.7854 | 8.64 | 9.00% |
| 1–5× | 8.0000% | 2.20 | 17.60 | 18.33% |
| 5–20× | 0.6737% | 9.50 | 6.40 | 6.67% |
| 20–50× | 0.1600% | 30.0 | 4.80 | 5.00% |
| 50–100× | 0.0686% | 70.0 | 4.80 | 5.00% |
| 100–500× | 0.0672% | 200 | 13.44 | 14.00% |
| 500–1000× | 0.016696% | 690 | 11.52 | 12.00% |
| 1000×+ | 0.013091% | 2 200 | 28.80 | 30.00% |
| **total** | **100.0000%** | | **96.00** | **100.00%** |

### Target bucket histogram — Profile C (RTP 96.50%, hit 30.00%)

| Bucket | Frequency | Cond. mean μ | RTP points | RTP share |
|---|---:|---:|---:|---:|
| 0× | 70.0000% | 0 | 0.00 | 0.00% |
| 0–1× | 17.3038% | 0.6692 | 11.58 | 12.00% |
| 1–5× | 10.5273% | 2.20 | 23.16 | 24.00% |
| 5–20× | 1.6253% | 9.50 | 15.44 | 16.00% |
| 20–50× | 0.3217% | 30.0 | 9.65 | 10.00% |
| 50–100× | 0.1241% | 70.0 | 8.685 | 9.00% |
| 100–500× | 0.0869% | 200 | 17.37 | 18.00% |
| 500–1000× | 0.0069928% | 690 | 4.825 | 5.00% |
| 1000×+ | 0.0041357% | 1 400 | 5.79 | 6.00% |
| **total** | **100.0000%** | | **96.50** | **100.00%** |

**How to re-derive any of these at a different RTP:** allocate RTP *shares* first (the right-hand
column), pick a conditional mean per bucket, divide to get frequency, then let the 0–1× bucket
absorb whatever hit rate is left over. Its conditional mean falls out of the residual RTP. If that
residual mean lands below ~0.45×, you have allocated too much RTP to the tail for the hit rate you
asked for — raise the 1–5× share, not the hit rate.

**How to get SD from a bucket table** (needed to check the SD row): compute the Jensen lower bound
`M₂ ≥ Σ pₖ μₖ²`, then `SD ≈ 1.075 · sqrt(M₂ − RTP²)`. The 1.075 correction is the measured
within-bucket spread factor on our own game (`13` §10: bucket means alone explain 86.5% of variance).
The conditional mean of the **open top bucket** dominates this sum — it is the single biggest
determinant of SD, and it is set by the tail index, not by the bucket frequency.

## 1.2 Where these numbers come from, and the two traps

- Hit rate 24–26% is `[BENCHMARK]`, not taste. Across 46 titles with published hit frequency, the
  spread between volatility-class medians is **5.21 pp** while the spread *inside* the widest class
  is **29.42 pp** (`02` §3a). **Hit frequency is not a volatility lever.** Every class converges on
  one win per four spins. Do not go below 17% or above 37%.
- Volatility lives in max win and in the RTP share above 500×, not in hit rate (`02` §3c, `06` §7.5).
- Feature share `f ≈ 31%` is the industry median across 20 titles (`02` §3d, `03` §1.3, observed
  range 18–74%). It is also what forces the buy price via (F6).
- **Trap 1 — the two "avg win per hit" numbers are different.** (F1) uses total RTP and attributes
  the feature payout to the trigger spin; (F2) uses base RTP only. `13` §10 proves the histogram in
  `01` §3b is the *total* per-spin distribution, not base-game. Quote which one you mean, always.
- **Trap 2 — the volatility-class bands in `01` §1 are base-segment bands.** At RTP 96% and hit 24%,
  (F1) is 4.00× by identity, which the `01` table would label "extreme". Both are right; they measure
  different things. Use (F1)/(F2) and state the segment.

**Verify before moving on:**
- `SD_min < SD_target < SD_max`. If not, the quadruple `(RTP, hit, SD, X_cap)` is infeasible and no
  reel design will save it (`06` §2.4).
- `X_cap / p99.99(feature) ∈ [2, 3]` (`01` §3b, `06` §2.5). Outside that band the cap is either
  decorative or truncating.
- `ε_min = target lifetime cap hits / lifetime spins` — a mid-tier release doing 6 × 10⁸ spins over
  three years, wanting ~20 cap hits, needs `P(cap) ≥ 3.3 × 10⁻⁸` (`06` §2.5).
- `buyPrice = f · N` lands on a marketing number (100×, 70×, 250×, 500×). If it does not, adjust `N`
  or `f`, not the price.
- Bucket frequencies sum to 1.000000; RTP points sum to the declared RTP.

**Detail:** `01-volatility-and-distribution-shaping.md` (whole doc — read it first),
`02-benchmark-table-modern-slots.md` §3–§4, `06-optimization-and-rtp-allocation.md` §2.

---

# STEP 2 — Choose the pay model and mechanic set

**Decide:** the evaluation rule (what counts as a win), the grid, and whether a tumble sits on top.
This is the largest single decision in the build, because it fixes the hit-rate range you can reach
*at all*.

## 2.1 The pay-model table

| Model | Hit-rate range achievable | Closed form? | Variance profile | Sharpest lever | The trap |
|---|---|---|---|---|---|
| **Fixed paylines** | 15–45% | Yes — full-cycle enumeration whenever `Π stripLengths < 10¹⁰` | moderate; sums concentrate | line count, strip length | naive k-of-a-kind formulas double-count; decompose by first-non-wild position (`07` §1.2) |
| **Ways (iid cells)** | **58–95% on 5×5** | Yes, exact (`07` §2.2) | low–moderate | grid **height**, min-run `k` | **P(any 5-of-a-kind) = 58.1% is a hard floor on 5×5** — `minK` does not touch it |
| **Ways (strips)** | 40–90% | per-symbol yes, joint no | as above | strip length `L`, stacking | `E[count] = H·n/L` is invariant under stacking; only `P(present)` moves |
| **Megaways** | 25–50% | Yes, conditional on height distribution (`07` §3.2) | high | reel-height distribution | RTP scales as `A^N` with `A = E[h]` — the cheapest RTP dial in slot design, and the easiest to break |
| **Cluster** | 30–60% | Exact via lattice-animal placement enumeration (`07` §4.3) | high | grid size, min cluster size, density `q` | wilds must never be marked visited, and each symbol needs its own visited set |
| **Scatter-pays** | **14–96%** | **Yes, trivially — binomial** (`07` §5.2) | **highest of any single-drop model** | **`minCount`** | none; this is the analytically easy one |
| **All-pays / both-ways** | 90%+ | Yes: `P(pays) = 2r³ − r⁵` | low | — | **disqualified for high-vol**: on our weights it gives a 97.3% hit rate |
| **InfiniReels** | 15–30% | Tail exponent `α = ln(1/p)/ln(g)` (`07` §7.2) | Pareto | `p`, `g` | mean finite iff `p·g < 1`, variance finite iff `p·g² < 1` — the cap is a *mathematical requirement* |
| **Tumble (modifier)** | multiplies any base model | drop-0 only | **the only base-game tail source** | continue prob `c` | `dRTP/dc = W/(1−c)²` = **0.28 pp per 0.01 of `c` at c = 0.40**; no weight in a slot has that gearing |

## 2.2 The measured lever ladder (our real weights, 3 M spins per row) `[MEASURED]`

Use this as the lookup table for hitting a target hit rate. `07` §9.

| Configuration | Hit rate |
|---|---:|
| Ways 5×5, minK 3 (plain model) | 88.18% |
| Ways 5×5, minK 4 | 73.47% |
| Ways 5×5, minK 4, 9 pay symbols | 58.71% |
| Ways 5×5, minK 5 | **58.12% — the 5×5 ways floor** |
| **Ways 5×3, minK 4** | **29.32%** |
| Ways 5×3, minK 4, 9 symbols | 19.14% |
| Scatter-pays 5×5, minCount 6 / 7 / 8 / 9 / 10 | 95.98 / 80.40 / 54.78 / **30.12** / 13.75% |
| Scatter-pays 6×5, minCount 10 | 38.27% |
| Both-ways | ~97% |

**Four integers of `minCount` span 96% to 14%.** Scatter-pays `minCount` is the sharpest lever in
any pay model. Note the skew correction: at a flat `q = 0.15` the min-8 union is ~16%, but our real
weights (`q` from 0.143 to 0.246) measure **54.78%** — skewed weights push the whole `minCount`
ladder up by roughly one step.

## 2.3 Reel height is superlinear

`RTP_s ∝ (H·q_s)^k`, so the full-span term scales as `H^N`. Going 5×5 → 5×3 removes ~92% of the
5-of-a-kind RTP contribution and requires a 3–5× paytable rescale — **which is the point**: the same
RTP then arrives in one third as many wins, each three to five times larger (`07` §2.7).

## 2.4 No pay model produces a heavy tail on its own

Ways, lines, cluster and scatter-pays evaluations are all sums of 3–7 roughly-independent terms, and
sums concentrate (`07` §9). The base-game tail must come from **a tumble chain with declining `c_n`
and climbing `m_n`**, or from a multiplicative layer. Plan for one at this step, not later.

**Verify before moving on:**
- The chosen model's floor hit rate (from §2.2 or the closed form) is **below** your step-1 target,
  with headroom. If the floor is above target, the grid or the model is wrong — no weight table will
  rescue it.
- You have a stated source for the base-game tail (tumble, multiplicative layer, or "none, the tail
  is entirely in the feature" — which is a legitimate answer, and is what Profiles A/B/C above assume).
- If tumbling: refill weights are a **separate certified table** from initial-drop weights (`07` §8.5).

**Detail:** `07-pay-model-math.md` (whole doc; §0 is an index by model).

---

# STEP 3 — Construct the initial weights and paytable

**Decide:** symbol count, weight table, minimum run length per symbol, group/stack layout, scatter
weight, `PAY_SCALE`.

**Compute — the six-step algorithm** (`04` §8). Ordering matters: each step is invariant under every
later step, so nothing is ever re-done.

```
1  SCATTER FIRST — the only weight with an independent target.
   Solve  P(≥ k_trigger scatters) = 1/N  for p_sc, then  w_SC = p_sc · W.  FREEZE IT.
     independent cells:  bisect on p_sc against Binomial(R·H, p_sc)
     selected reels:     P = Π p_r over the chosen reels, solve directly

2  MEASURE THE AMPLIFICATION once, by simulating the feature alone:
     A_amp = 1 + P(trigger) · E[Σ multipliers over one feature]
   Depends only on the feature config and p_sc, both now frozen.
   Required base RTP:  ρ_base = ρ_total / A_amp.

3  SHAPE — pay thresholds and group/stack layout. The coarse knobs.
   Pick the coarsest pair that lands ABOVE the target hit rate, so step 4 has room to come down.

4  FINE — bisect on the wild weight w_W. It is the only weight that moves aggregate presence.
   ~1 ms per hit-rate evaluation via the exact DP; ~20 iterations; instant.

5  RTP — one division, no search:
     PAY_SCALE = ρ_base / Σ_s Σ_n pay_s(n) · (H·q_s)^n · (1−q_s)^H · 1[n < R]

6  VERIFY — Monte Carlo the real game code, not the model.
```

## 3.1 The formulas you need (independent weighted cells)

```
(F10) q_s      = (w_s + w_wild) / W                          per-cell match probability
(F11) P(reel contains s)        = 1 − (1 − q_s)^H
(F12) P(run ≥ N)                = Π_{r=1..N} [1 − (1 − q_{s,r})^H]
                                = [1 − (1 − q_s)^H]^N        (uniform reels)
(F13) E[count on a reel]        = H · q_s                    INVARIANT UNDER ANY STACKING
(F14) RTP_s / PAY_SCALE         = Σ_n pay_s(n) · (H·q_s)^n · (1−q_s)^H   [drop the last
                                   factor when n = R]
(F15) exact hit rate            = bitmask DP over matchable-sets, 2^n_pay states  (~1 ms)
(F16) Σ_s q_s                   = 1 − w_SC/W + (n_pay − 1)·w_wild/W       CONSERVATION LAW
(F17) RTP_total                 = RTP_base · (1 + P(trig)·E[Σ multipliers])
(F18) PAY_SCALE_new             = PAY_SCALE_old · RTP_base_old / RTP_base_new
(F19) v_scatter                 = p_sc_target · W_new        RE-SOLVE ON EVERY WEIGHT CHANGE
(F20) strip: E[count] = H·n_s/L ;  P(present, stacks of k) = (n_s/k)(H + k − 1)/L
      spacing feasible iff  H·n_s ≤ L
```

## 3.2 The two theorems that decide what is possible

**The conservation law (F16).** `Σ_s q_s` is pinned by the wild share, the scatter share and the
symbol count. **Reweighting paying symbols cannot move the aggregate hit rate at all** (`04` §4).
This is why most weight-tuning effort is wasted. On our game `Σ q_s = 1.2222` and
`Σ P(reel contains s) = 4.211` — an average reel carries 4.21 of 7 paying symbols, so three
consecutive reels almost always share one. **That single number is the entire 80% hit rate.**

**The clumping theorem.** `E[count] = H·q` is invariant under any grouping, while
`P(present) = 1 − (1 − q)^m` collapses as cells are grouped into `m` draws instead of `H`
(`04` §7.1). **Hit frequency and RTP are therefore separable knobs.** Stacking is the only lever
with enough range to take a ways game from 80% to 24%.

## 3.3 Every lever, ranked (measured at constant RTP, `PAY_SCALE` re-solved) `[DERIVED]`

| # | Lever | Hit rate range | Cost |
|---|---|---|---|
| 1 | **Group / stack layout** `[1,1,1,1,1]`→`[2,1,1,1]`→`[2,2,1]`→`[3,2]`→`[5]` | 79.79 → 61.58 → **37.56** → 14.58 → 1.97% | needs a fill rewrite; scatter must be overlaid separately |
| 2 | **Paying-symbol count** 7 → 9 → 11 → 13 | 81.57 → 70.76 → 60.89 → 52.43% | art budget; re-solve `w_SC` |
| 3 | **Pay thresholds** (royals 5-only, mids/highs 4+) | 79.79 → 63.38% | removes small-win texture; never use alone |
| 3b | 5-of-a-kind only, everything | 79.79 → 58.13% | floor of this lever |
| 4 | **Wild weight** 5 → 3 → 2 → 1 → 0 | 79.79 → 75.38 → 72.80 → 69.94 → 66.76% | wild frequency is a feel parameter; `PAY_SCALE` triples |
| 5 | **Wild banding** (none on reel 1) | 79.79 → 76.87% | **free — do it regardless** |
| 6 | Per-reel asymmetry (royals front, highs back) | 79.79 → 79.62% | ≈ zero effect; use it for presentation only |
| 7 | Reweighting paying symbols | **±0 (conserved)** | none, because it does nothing |

Rows 1 and 2 are the only ones with real headroom. Rows 6 and 7 are where tuning effort goes to die.

## 3.4 Paytable shape rules

- **The top entry must be rare enough to matter.** If `P(any full-span combination) > 25%` of spins,
  the headline paytable row is structurally worthless (`07` §2.6: 58.13% of our spins contain a
  5-of-a-kind, which is the mechanism behind "95.16% of spins pay ≤ 1×").
- **Renormalise, or the problem relocates.** Measured: cutting royals 26/24/22 → 13/12/11 without
  renormalising moved the hit rate only 0.23 pp, because total weight fell 126 → 90 and a mid symbol
  became the new hot symbol (`07` §2.6).
- **Every `pays` key must be ≥ the effective minimum run length.** A symbol with no 3-of-a-kind entry
  has an effective minimum of 4 regardless of what `MIN_WAYS_REELS` says. Modelling that mismatch as
  a flat 3 puts the analytic hit rate **12 pp off** (`04` §3.3 — this is live in our shipped game).
- Choose the paytable *slope* from the target bucket table, not from tradition: the 1–5× and 5–20×
  RTP shares in step 1 are the specification for the low and mid paytable entries.

## 3.5 Strip length, if you use strips instead of cells

`L` must satisfy `H·n_s ≤ L` for every symbol you want spaced (F20). Longer `L` buys weight
granularity; the granularity rule is
`scale_factor ≥ RTP_feature × elasticity / target_resolution` (`09` §2.6). Our shipped table at
`w_SC = 2` has a **minimum RTP step of 1.00 pp** — an RTP ladder is literally unbuildable at that
resolution. Multiply the whole table by 10 000 first.

**Verify before moving on** (`04` §11 — all analytic, all instant):

| # | Check | Pass |
|---|---|---|
| 1 | `Σ` weights = intended `W` | exact |
| 2 | Effective min run per symbol = intended | no symbol whose lowest `pays` key < `MIN_WAYS_REELS` |
| 3 | Analytic base RTP (F14) | matches sim within MC error |
| 4 | Analytic hit rate (F15) | matches sim within ±0.05 pp |
| 5 | Trigger rate (binomial) | within 2% of design |
| 6 | Amplification `A_amp` unchanged | within 1% |
| 7 | `PAY_SCALE` from one division | total RTP within 0.2 pp |
| 8 | Scatter does **not** stack | trigger unchanged (letting it stack took ours 1-in-141 → **1-in-48**) |

**Detail:** `04-reel-construction-and-weight-tuning.md` (whole doc).

---

# STEP 4 — Design the feature to carry its RTP share and its tail

**Decide:** trigger threshold and spins awarded, retrigger rule, multiplier schedule, persistence,
max spins, and — before anything else — that the feature **terminates**.

## 4.0 The criticality gate. Run this first, every time, for every bet mode.

Any retrigger mechanic is a Galton–Watson branching process with offspring mean

```
(F21)  A = Σ_k  spins_added(k) × P(k scatters on one free spin)
(F22)  E[T] = award / (1 − A)          valid only when A < 1
```

| Regime | Condition | Behaviour |
|---|---|---|
| Subcritical | `A < 1` | terminates; `E[T]` finite; RTP finite |
| Critical | `A = 1` | terminates w.p. 1 but `E[T] = ∞` |
| Supercritical | `A > 1` | **does not terminate** — only `maxSpins` stops it, and it does not bound the payout |

**Fail the build at `A ≥ 0.80`**, not at 1.0, because `E[T] = 1/(1−A)` blows up hyperbolically.
`05` §6.3.1 measured our own hyperbola: `A` goes 0.3324 → 0.6886 → 0.8991 → **1.0000** as the scatter
weight goes 2 → 3 → 3.5 → 3.7263. **Between `w = 3` and `w = 3.5` the expected feature length triples
for a 17% weight change.** Our shipped scatter weight of 2 sits only 1.86× below critical.

This gate is one binomial and a dot product. It is the cheapest check in slot math and it catches
the most expensive defect there is.

## 4.1 The master decomposition

```
(F23)  E[W]   = E[X] · E[Q(N)]
(F24)  Var[W] = Var[X] · E[Q₂(N)] + E[X]² · Var[Q(N)]
```
where `X` = per-free-spin raw board win and `Q(N) = Σ multipliers over the feature`. Run (F24) once:
it tells you whether your tail lives in **feature length** or in **single spins**. Ours is 73.9%
length / 26.1% per-spin (`08` §1) — which means the retrigger and the spin counter are the show, and
the presentation budget should follow the math.

**Persistence is the highest-leverage line of code in the free-spins loop.** If our multiplier reset
each spin, `E[Q(T)]` would fall 440.13 → 29.96 and feature RTP would collapse 73.3% → 4.9%
(`08` §8). Carry the multiplier **through the retrigger**.

## 4.2 Feature length, exactly

```
(F25)  E[T]   = n₀ / (1 − m)                              m = offspring mean per spin
(F26)  Var[T] = E[n₀]·σ²/(1−m)³ + Var[n₀]/(1−m)²
(F27)  P(T = n | n₀) = (n₀/n) · P(S_n = n − n₀)           Otter–Dwass, exact to 1e-12
(F28)  P(T ≥ t) ≈ K · t^(−1.5) · e^(−γt)                  γ from f(w*) = w*·f'(w*), γ = ln(w*/f(w*))
```

Our numbers: `m = 0.3324`, `γ = 0.073836`, half-life 9.39 spins, `E[T] = 15.2653` against a measured
15.3 — computed with zero simulation (`08` §3).

## 4.3 The tail-class hierarchy — memorise this

Ranked by how the local Pareto index `α_eff(w)` grows with `w`. Slower growth = heavier tail.

| `α_eff(w)` grows like | Tail class | Structure that produces it |
|---|---|---|
| constant | **Pareto** | multiplicative growth, uncapped |
| `ln w` | lognormal | multiplicative with random factors |
| `√w` | **Weibull β = ½** | **additive persistent multiplier + retriggers** (ours) |
| `w` | exponential | resetting multiplier, any retrigger rule |
| `w²` | Gaussian | no compounding at all |

**`01` §3 was wrong and `08` §4 derives exactly why.** An additive schedule `m_i = m₀ + d(i−1)` makes
`Q(t)` **quadratic** in feature length, because running one more spin both adds a spin *and* raises
the multiplier every later spin uses. Exponential-tailed length composed with a quadratic map gives a
Weibull β=½ tail — which is how our game reaches p99.99 = 3 713× on a mean of 99.55×.

## 4.4 The coupling equation — this is what you actually solve

For a multiplicative feature with growth factor `g`:

```
(F29)  E[g^T] is finite  iff  g < s*        s* = e^γ
(F30)  α = γ / ln g       ⇔       g = exp(γ / α)
(F31)  for random G:  α solves  E[G^α] = s*
```

With our `γ = 0.073836`: `g_max = 1.0766` at α = 1, and the **buildable zone is g ∈ [1.0250, 1.0300]
for α = 2.5–3.0** (`08` §4). Outside it the game is either flat or uncertifiable.

## 4.5 The six-step recipe (`08` §12)

```
INPUTS:  μ = RTP_feature / P(trigger)      target feature mean
         C = max win cap
         R = cap reached once per R features
         S = p99.99 / μ                    target shape

1  Pick the tail class from S:
     S < 10   exponential        S 10–40   Weibull β=½
     S 40–150 truncated power law, α ≈ 2–3  ← the buildable target zone
     S 150–500 power law α ≈ 1.3–2          S > 500 not buildable
2  α = ln(R / R_anchor) / ln(C / w_anchor)        anchor on a payout you already like
3  g = exp(γ / α)                                 recompute γ first if the retrigger rule changed
4  m₀ = scale knob; Q(t) is linear in m₀, so solve one division to hit μ
5  cap loss = C / (R · (α − 1) · μ)               budget ≤ 0.5%; abort above 1%
6  verify against the acceptance list — do not trust the closed form on the tail alone
```

## 4.6 Multiplier growth rules, compared on real numbers (`08` §6, 19 rows condensed)

| Rule | Mean | p99.99 | Shape | Cap 1-in | Cap loss | Verdict |
|---|---:|---:|---:|---:|---:|---|
| Additive constant `d = 3` (ours) | 99.82× | 3 835× | 38.4 | 3 000 000 | 0.000% | flat tail, cap decorative |
| Additive + rare boost `d=2.53, q=.02, G=1.8` | 99.75× | 6 280× | 63.0 | 38 462 | 0.151% | conservative pick |
| **Additive + rare boost `d=2.42, q=.02, G=2.0`** | **99.86×** | **7 539×** | **75.5** | **19 900** | **0.312%** | **recommended** |
| Additive + boost `d=2.05, q=.03, G=2.0` | 95.94× | 10 000×c | 104.2 | 8 850 | 0.908% | over-caps; needs `d≈2.13` |

**Do not retune `PAY_SCALE` to restore RTP after a multiplier change.** The base game shares that
scale; a −2.9% paytable change costs ~0.66 pp of *total* RTP while only fixing the feature. **Tune
`d`, not the pay table** (`08` §12).

## 4.7 Second-order effects worth knowing

- **Scatter displacement:** every scatter on the board costs about 20% of that spin's raw win.
  `E[X|S] = 0.2447 / 0.1974 / 0.1578 / 0.1255 / 0.0982 / 0.0663` for `S = 0..5` (`08` §5).
  Retriggering spins pay only ~70% of average. This is why the naive Wald calculation runs 3.7% high.
- **Jensen on the boost frequency:** `1 − E[0.98^T]`, not `1 − 0.98^E[T]`. The naive version is 3%
  too generous.
- **Hold-and-win** (if you build one, `08` §10): `P(full grid)` is hypersensitive to the fill
  probability `p` alone; extra starting coins barely move EV (+6% for 5→6); the grand prize's share
  of EV is set by `p`, not by prize size.

**Verify before moving on:**
- `A < 0.80` for **every** bet mode, including modes that exist only in the front end.
- `E[T]`, `E[T²]` and `E[Σm]` from the exact DP (400 × 460 states, milliseconds — `05` §6.3.1).
- Feature RTP `= P(trigger) × E[feature win]` reconciles with the step-1 split to 0.1 pp.
- `p99.99 / μ` matches the target shape `S` within 15%.
- `cap / p99.99 ∈ [2, 3]`.
- Cap loss ≤ 0.5% of feature value.
- **Every config parameter is reachable.** `multiplier.max = 5000` when `m₀ + d(maxSpins−1) = 1199`
  is a dead parameter and a direct GLI-19 4.4.1(f) fail (`05` §15 item 6, `10` §5.6).

**Detail:** `08-feature-math-design.md` (whole doc), `05-par-sheets-and-math-documentation.md` §6.3.

---

# STEP 5 — Simulate, read the bucket histogram, diagnose

**Decide:** which knob to turn next. Nothing else.

**Compute — the artefact.** `01` §6: *a design review that does not include this table is not a
design review.* Emit it from every run, always with the RTP-share column, always tagged with which
population it describes (base / total / bonus / buy — `12` §4.1).

| Bucket | Frequency | Cond. mean | RTP share |
|---|---|---|---|
| 0× · 0–1× · 1–5× · 5–20× · 20–50× · 50–100× · 100–500× · 500–1000× · 1000×+ | | | |

Alongside it, the ten summary numbers: RTP, hit rate, SD, CV, skewness, kurtosis, trigger 1-in-N,
E[feature length], p99.99(feature), max observed. **Every estimate ships its standard error**
(`12` §4.4); the assertion gate has three outcomes — PASS / FAIL / **INCONCLUSIVE** — and
INCONCLUSIVE on a `critical` assertion blocks the merge (`12` §5.2).

## 5.1 Run sizes

| Purpose | Spins | Why |
|---|---:|---|
| Shape / bucket histogram | 10 M | ±0.77 pp on RTP at SD 24 — enough to see shape |
| Coarse tuning | 10–50 M | `01` §7 |
| ±0.1 pp on RTP, SD ≈ 18 | 1.21 × 10⁹ naive | or **7.02 × 10⁷ units stratified** (17.2× cheaper, `10` §5.4) |
| Regulatory 0.01% half-width | 1.21 × 10¹¹ | **do not attempt — compute the RTP instead** |
| Feature tail | 10⁶–10⁷ **bonuses**, not base spins | 141× cheaper per event |
| Buy RTP to ±0.1 pp | `n = (SD/(tol·price))²` = 2.85 M buys at SD 175 | rises to 4.75 M after a tail change |

**Never simulate the base game.** Compute it. Measured variance budget: the base game carries 23.6%
of RTP but **0.11% of variance**; the top 0.02% of spins carry ~60% of it (`12` §7.2).

## 5.2 THE DIAGNOSIS TABLE — histogram looks like X, turn knob Y

| # | Symptom in the histogram / summary | Root cause | Knob to turn | Doc |
|---|---|---|---|---|
| 1 | **0–1× band > 25% of spins** | hit rate too high *and* base RTP too low | group/stack layout (lever 1), **then** move RTP from feature to base | `04` §7, `13` §8.1 |
| 2 | 0× dead band < 60% | hit rate too high | group layout, then minimum run length | `04` §9 |
| 3 | `RTP/hit` (F1) < 1.5× | forced by identity | either raise RTP share or cut hit rate — there is no third option | `01` §1 |
| 4 | `RTP_base/hit` (F2) < 1.0× **after** the hit rate is on target | RTP split wrong | move 5–8 RTP points from feature to base; requires split BASE/FS weight tables | `13` §8.1, `09` §2.8 |
| 5 | **100–500× band carries > 30% of RTP** | the game is a 200× game with a decorative cap | multiplier structure — additive→boost or multiplicative. **Weights cannot reach this.** | `01` §5.2, `08` §6 |
| 6 | 1000×+ band carries < 10% of RTP | tail underfunded | same as 5; and run the min-KL allocator to see what the constraints already imply | `06` §3.4 |
| 7 | `p99.99(feature) < cap/3` | cap decorative | raise `g`, or add the rare ×G boost, or lower the cap | `01` §5.3, `08` §12 |
| 8 | `p99.99(feature) > cap/2` | cap truncating | measure cap loss; if > 1% raise `C` or raise `α` | `08` §12 step 5 |
| 9 | **SD within 20% of `SD_min`** | you hand-tuned to the flattest game the constraints permit | stop hand-tuning; solve min-KL. A hand-tuned alternative hitting the *same* RTP and hit rate scored SD 16.84 where min-KL gives 31.11 | `06` §3.4 |
| 10 | Feature-length distribution spikes at `maxSpins` | **`A ≥ 1` — supercritical.** Emergency. | cut scatter weight or retrigger awards until `A < 0.80` | `05` §6.3.1 |
| 11 | Trigger rate drifted after a weight change | scatter weight not renormalised | `v_scatter = p_target · W_new` (F19) — re-solve every time | `06` §7.6 |
| 12 | **Hit rate did not move after reweighting** | conservation law (F16) | reweighting paying symbols *cannot* move aggregate hit rate. Change structure. | `04` §4 |
| 13 | Hit rate went **up** after thinning a symbol | you thinned paying symbols but not the wild, or did not renormalise | thin the wild too; renormalise `W` | `04` §9, `07` §2.6 |
| 14 | 5–20× and 20–50× bands nearly empty | no "that felt like a win" band | pay thresholds and paytable slope; keep 3-of-a-kind on the two premiums (costs 1.8 pp of hit rate, buys the whole mid band) | `04` §10.5 |
| 15 | Bonus mean/median < 1.8 | tail too light | shape `S` is the target; raise it via §4.6 | `08` §6 |
| 16 | Full-span combination lands on > 25% of spins | the headline paytable row is worthless | reel **height** (superlinear) or grid change; `minK` will not do it | `07` §2.6–2.7 |
| 17 | Simulated RTP will not stabilise | SD too high for `n`; or the RNG period is exhausted | compute the RTP; and check the RNG (27.7 draws/spin exhausts mulberry32 at 155 M spins) | `06` §8.2, `12` §7.1 |
| 18 | Max win never observed in the cert run | either genuinely rare or unreachable | fit the tail + report the estimate with ESS, or force it in the published library (`force_wincap`) | `10` §5.5, `05` §16 |
| 19 | Buy RTP differs from base RTP by > 0.5 pp | arbitrage | re-price the buy (step 7); industry band is −0.05 to +0.40 pp | `03` §2.2 |
| 20 | Dead runs long, no-profit runs longer | body defect, not tail | the four session gates in `13` §9 — they fail before the histogram looks wrong | `13` §4 |

## 5.3 Elasticities — how hard to turn each knob

| Parameter | Elasticity / gearing | Consequence |
|---|---|---|
| **Scatter weight** | **5.204 on feature RTP** | a 1% weight change moves **total RTP by 3.90 pp**; 0.26% moves it a full point. The most dangerous number in any config. |
| Wild weight | +12.6% on a royal's 5-reel contribution for 5→6 | `v` adds to every symbol's `m_S` |
| `PAY_SCALE` | linear on everything | never sweep it; rescale one stored run |
| Tumble continue prob `c` | `dRTP/dc = W/(1−c)²` | **0.28 pp per 0.01 at c = 0.40**, 0.63 pp at c = 0.60 |
| Multiplier step `d` | 0.871 at 10 spins, 0.967 at 40 | almost purely a *tail* lever — cuts max win faster than RTP |
| Reel height `H` | `RTP ∝ (H·q)^k`; full-span term `∝ H^N` | 5×5 → 5×3 removes ~92% of full-span RTP |
| Group layout | 79.79% → 1.97% hit rate | the only lever with 78 pp of range |
| Scatter-pays `minCount` | 96% → 14% over four integers | sharpest lever in any pay model |

**Verify before moving on:**
- The simulator's drop-0 / base RTP matches the closed form to **3 decimal places**. If it does not,
  the simulator is wrong, not the formula (`07` §10). This single check catches most evaluation bugs.
- Every reported figure carries an interval.
- The population tag on every number is explicit (base / total / bonus / buy).

**Detail:** `01` §6–§7, `12-tuning-harness-and-tooling.md` §4–§7.

---

# STEP 6 — Optimise to the target

**Decide:** nothing. This step is a solve, not a judgement — provided step 1 was done honestly.

## 6.1 Two levels, and the leverage is in level 2

- **Level 2 — allocate RTP across *outcomes*.** Convex, solvable in under a second, exact.
- **Level 1 — realise that allocation with *generator parameters*** (weights, thresholds, layout).
  Non-convex, needs search.

Do level 2 first. It tells you whether level 1 is even worth attempting, and it hands level 1 a
target vector instead of a vibe.

## 6.2 The enabling identity

With RTP pinned by an equality constraint, `Var = M₂ − RTP²`, so **a volatility target is a linear
constraint**. That turns "hit RTP + hit rate + volatility simultaneously" from a search into a
linear feasibility problem (`06` §2).

## 6.3 Minimum-KL reweighting — the solver to actually use

Minimise `D(p‖q)` (I-projection onto the constraint set) subject to your moment constraints. Damped
Newton on the K-dimensional convex dual, with row scaling, log-sum-exp stabilisation and a 2-nat step
limiter. Converges to `|gradient| < 1e-12` in well under a second (`06` §3.3, runnable code given).
Then `to_integer_weights()` — largest-remainder rounding to a 10¹² integer total for a certifiable
lookup table; round-trip verified at RTP 0.959999999530.

**The headline result, and the reason to trust the method:** solving min-KL on our own measured
9-bucket histogram with **only two constraints — RTP 0.96 and hit rate 0.24 — automatically
multiplies the 1000×+ frequency by 7.00 and lifts the SD floor from 16.49× to 31.11×.** Nobody asked
for a bigger tail. It is what minimum distortion *requires*. Doc 01's entire prescription, derived
rather than argued (`06` §3.4). `λ_rtp = +0.002024`, `λ_hit = −2.545011`.

**The negative result that matters just as much:** the problem is massively underdetermined — 9
buckets, 3 constraints, 6 free dimensions. A hand-tuned alternative hitting the *same* RTP and *same*
hit rate scores SD 16.84 where min-KL gives 31.11. **Hand-tuning silently picks the flattest game the
constraints permit.** That is the mechanism behind "our games are too classic."

## 6.4 The volatility dial

Add one row to `G`: `Σ_{k ≥ 7} p_k μ_k = s · RTP`, where `s` = share of RTP living above 500×.

| `s` | SD lower bound | P(win ≥ 1000×) | per 500-spin session | KL |
|---:|---:|---:|---:|---:|
| 0.15 | 17.69× | 1 in 17 500 | 2.82% | 0.7301 |
| 0.25 | 20.69× | 1 in 9 310 | 5.23% | 0.7294 |
| **0.35** | **23.38×** | **1 in 6 249** | **7.69%** | 0.7288 |
| 0.50 | 26.97× | 1 in 4 144 | 11.37% | 0.7281 |
| 0.6957 | 31.11× | 1 in 2 859 | 16.07% | 0.7276 |

**KL varies by 0.35% across the entire sweep.** Every one of these games is equally far from the
current build; there is no "natural" answer hiding in the maths. **`s` is a pure product decision.**
Recommended first target: `s = 0.35`.

## 6.5 Level 1 — simulated annealing over generator parameters

`06` §5.3, complete implementation. The single most important detail: **pre-draw a common-random-number
uniform matrix** so `J(θ)` is deterministic and smooth. Without it the optimiser chases sampling
noise. Objective:

```
(F32)  J(θ) = Σ_m w_m ((T_m − T*_m)/σ_m)² + barriers
```

Log-space multiplicative proposals, total-weight-preserving repair, geometric cooling, reheat-on-stall
with incumbent re-evaluation.

## 6.6 Rare-event estimation without brute force

- **Stratify first — it is free.** `P(W ≥ T) = P(trigger) · Σ_k P(k|trigger) · P(W ≥ T|k)`.
  **141× speedup at zero variance cost** on our game (`06` §6.2). Measured overall variance reduction
  from stratifying on the exact trigger probability plus the closed-form base: **12.26×** (`12` §7.3).
- **Then tilt.** Exponential tilting on the grid; the exact likelihood ratio for independent cells is
  `L = (T/S)^25 · Π_c (W_sc/V_sc)`, reducing to `L = ((124+v)/126)^25 · (2/v)^a` for a scatter-only
  tilt. Verified variance reduction 5.8× / 14.4× / 36.0× at `v = 4 / 6 / 10`.
- **Stop rule:** `ESS = (Σ L)² / Σ L²`. Tilt until `ESS/n` is 0.1–0.3; abort below 0.05.

**Verify before moving on:**
- The allocator's output satisfies every constraint to 1e-9.
- No hidden conflict in the constraint set. (Ours had one: `p₈ ≥ 2×10⁻⁴` forces `s ≈ 0.425`, not the
  `s = 0.35` recommended two sections earlier. Flag conflicts explicitly rather than discovering them
  three weeks later — `06` §7.2.)
- Level-1 parameters reproduce the level-2 target vector within tolerance on a 50 M-spin run.
- The winning parameter vector is **stored with the output**, or the run is not reproducible.

**Detail:** `06-optimization-and-rtp-allocation.md` (whole doc).

---

# STEP 7 — Price the bonus buys from the measured feature distribution

**Decide:** number of tiers, price per tier, buy RTP relative to base, and whether an ante/booster
exists.

**Compute:**

```
(F33)  P = E[min(W, C)] / RTP_buy                     the fair price. Use E[min(W,C)], not E[W].
(F34)  P ≈ f · N                                      the build form — price is forced by step 1
(F35)  k = P / N = 0.3096                             median across 20 shipped titles [BENCHMARK]
(F36)  k_neutral = c + (c − 1)(1 − f)/f               ante neutrality: stake ×c, trigger ×k
```

## 7.1 The rules, from 66 shipped titles

| Rule | Value | Source |
|---|---|---|
| `buyPrice = 0.31 × triggerOneInN` | median `k` = 0.3096, IQR 0.299–0.344 | `02` §3b |
| Inverse: `triggerOneInN = 3.23 × buyPrice` | | |
| Modal buy price | **100×** (24 of 66 titles) | `02` §2 |
| Implied trigger for a 100× buy | **1 in 323** — and Sugar Rush ships exactly 1-in-323 with a 100× buy | `02` §3b |
| Buy RTP vs base RTP | **+0.10 pp typical**, band −0.05 to +0.40, 75% of 40 measured tiers inside ±0.15 pp | `03` §2.2 |
| "+1 guaranteed scatter" price step | **×2.0–3.0, centre ×2.75** | `03` §3.2 |
| Super : standard ratio | **×5.00 exactly** (7 of 17 titles); secondary cluster ×2.0–2.5 | `03` §3.3 |
| Bonus-hunt tier | **3× bet buys ×5 trigger odds** — a cross-studio constant | `02` §4 |
| Ante convention | +25% stake for ×2 trigger is RTP-neutral **iff `f` = 25.0%** (F36) | `03` §4.2 |
| Max-win-hunt tier | price = `maxWinEV × 1.05`; consolation pays supply the last ~1 pp of RTP | `03` §3.4 |

## 7.2 The two traps

**Trap 1 — a forced-scatter buy is worth less than a natural trigger.** If the buy forces exactly the
minimum scatter count, it skips the richer 4- and 5-scatter branches. Measured on our game:
`E[Q] = 440.131` forced vs `456.544` natural — the forced buy is worth **3.60% less** (`08` §11).
Either draw the buy's scatter count from `P(S = s | S ≥ 3)`, or price off the forced number. **Never
mix.**

**Trap 2 — re-price at every RTP rung.** A rung built by moving the trigger rate bypasses the buy
entirely. Leaving the buy at 104× while shipping an 88.00% base game creates a **7.7-point arbitrage**
(`09` §5.5). Our own ladder needs 104.00 / 105.60 / 107.31 / 109.07 / 113.42×.

## 7.3 What the buy does to the session

At equal turnover the outcome distribution is almost identical (P(up) 37.1% vs 36.0%, median 1831 vs
1827) — but it compresses into **1/11th the wall-clock time**, raises bonus frequency 15× (7.3/hr →
112/hr) and turnover 11.4×. Also: **74.1% of individual buys lose money, and three losing buys in a
row happens 40.7% of the time** (`13` §6.4). That is a first-contact retention risk the buy UI must
cover.

**Verify before moving on:**
- `P × RTP_buy = E[min(W,C)]` closes to 0.1%.
- Buy RTP is within +0.00 to +0.15 pp of base (default), never below −0.05 pp.
- Tier ladder ratios land on ×2.0 / ×2.5 / ×5.0.
- Every (booster × tier × RTP rung) combination has a declared RTP. Nolimit's Mental 2 has up to
  **80 certified combinations**; if you ship an additive booster, that is your number too (`03` §3.5).
- Simulation budget: `n = (SD/(tol·price))²`.

**Detail:** `03-bonus-buy-and-ante-design.md`, `02` §3b, `08` §11.

---

# STEP 8 — Verify

Every threshold below is numeric and every one has a source. **Fail the build on any FAIL.**

## 8.1 Math correctness gates

| # | Gate | Threshold | Doc |
|---|---|---|---|
| M1 | Analytic RTP vs declared RTP | exact match | `05` §18 G1 |
| M2 | Simulated RTP vs analytic | inside the run's own 95% CI | `05` G2 |
| M3 | Win-table column sum vs declared RTP | exact to 4 dp | `05` G3 |
| M4 | **Retrigger offspring mean `A`, every bet mode** | **< 0.80** | `05` §6.3.1 |
| M5 | Analytic hit rate vs simulated | ±0.05 pp | `04` §11 |
| M6 | Trigger rate analytic vs simulated | within 2% | `04` §11 |
| M7 | Simulator base RTP vs closed form | 3 decimal places | `07` §10 |
| M8 | Differential test, clean | 0 mismatches over 200 k spins | `12` §3.3 |
| M9 | Differential test, all mutations | must **FAIL** on every mutation | `12` §8.2 |
| M10 | Every config parameter reachable | no dead ceilings | `05` G7 |
| M11 | Max base board win < cap | assertion, exact | `12` §6.1 |
| M12 | Weight sum = intended `W` | exact | `04` §11 |

## 8.2 Distribution gates

| # | Gate | Threshold | Doc |
|---|---|---|---|
| D1 | RTP vs target | ±0.2 pp (coarse) / inside CI (final) | `01` §7 |
| D2 | Hit rate vs target band | inside the step-1 band | `06` §7.2 |
| D3 | Bucket histogram present, all 9 bands, with RTP shares | attached | `01` §6 |
| D4 | Every bucket frequency and RTP share | inside its step-1 band | `06` §8.4 |
| D5 | SD | inside `[SD_min, SD_max]` and within 10% of target | `06` §2.4 |
| D6 | `X_cap / p99.99(feature)` | **∈ [2, 3]** | `01` §5.3 |
| D7 | `P(win ≥ 0.9 · X_cap)` | `≥ ε_min`, **with the estimation method and ESS stated** | `06` §2.5 |
| D8 | Max win observed at least once, or forced into the published library | yes | `05` G8 |
| D9 | Cap truncation cost | ≤ 0.5% of feature value | `08` §12 |
| D10 | Mode RTP spread | all modes within ±1 pp of base | `05` G9 |

## 8.3 Session-experience gates (`13` §9)

| # | Gate | Threshold |
|---|---|---|
| S1 | `ldwToRealRatio` = P(0 < win ≤ 1×) / P(win > 1×) | **≤ 2.0** |
| S2 | `honestCelebrationShare` | **≥ 0.33** |
| S3 | `longestNoProfitRun.mean` (500 spins) | ≤ 45 spins |
| S4 | `longestNoEventRun.mean` (win ≥ 5×) | ≤ 160 spins |
| S5 | `P(session contains no ≥5× win)` | ≤ 3% |
| S6 | `P(session contains no bonus)` | ≤ 5% |
| S7 | median gap to a ≥5× win @ 3.5 s/spin | ≤ 3 min |
| S8 | p90 gap to a ≥5× win | ≤ 8 min |
| S9 | anticipation rate (≥2 scatters after reel 2) | 1-in-20 to 1-in-40 |
| S10 | anticipation conversion | 10–25% |
| S11 | `feltEdgeRatio` = (bankroll / median spins to bust) / (1 − RTP) | ≤ 12 (report always) |
| S12 | `P(up)` at B = 200, 500 spins | ≥ 25% |

**Never use a normal approximation at session scale.** Our per-spin skewness is 91.7, so the CLT needs
~210 000 spins. At `n = 500` the normal approximation overstates `P(up)` by **15.3 pp**, and the
Brownian "double before bust" formula overstates by **2×** (`13` §1.2). Use Cornish–Fisher for `P(up)`
(cuts the error to 3.2 pp) and simulate the median.

## 8.4 Certification gates (`05` §15, `10` §8)

| # | Gate | Threshold |
|---|---|---|
| C1 | Player-facing paytable derives byte-exactly from the math | yes — bake `PAY_SCALE` in |
| C2 | Every mode reachable in the UI has a declared RTP | no nulls |
| C3 | Every mode is simulated by the runtime's own code | no renderer-only math |
| C4 | RNG scaling is rejection-sampled, not `raw % n` | source review |
| C5 | No `Math.random` / `Date` anywhere in the outcome path | CI grep + ESLint `no-restricted-properties` |
| C6 | Outcome fully determined at bet time | architecture review |
| C7 | Documented rounding rule, applied once at end of round, never against the player | yes |
| C8 | Max-win odds including the route through the bonus | derived, not "not observed" |
| C9 | Every simulated figure carries an interval | no bare point estimates |
| C10 | Jurisdiction RTP floor asserted as a hard throw | GLI-19 75%, Italy 90%, Malta/Ontario/PA 85%, NJ 83%, MI 80% |

## 8.5 The five-command CI gate (`12` §8.2)

```
node test/oracle.js                            # closed forms match committed constants  — hard fail
node test/differential.js                      # bit-identity, clean + all mutations     — hard fail
node test/differential.js --tilt-scatter 6     # rare-path coverage                      — hard fail
node sim/cli.js --spins 50e6 --workers 8 --out profile.measured.json
node test/assert-profile.js profile.target.json profile.measured.json
```

**Rule: loosening a tolerance to make CI pass is the failure mode this entire step exists to
prevent.** `profile.target.json` diffs get reviewed like code.

## 8.6 What must be re-verified when a parameter changes (`12` §8.1)

`O` = closed-form oracle (ms) · `D` = differential test (4 s) · `S` = 50 M shape run · `C` =
certification run (31 s stratified).

| Changed | Gate |
|---|---|
| `PAY_SCALE` | O + rescale stored top-K; **no new run** |
| any symbol weight | O + D + S + **C** |
| **scatter weight** | O + D + S + **C**, and **re-derive the buy price** |
| any `pays` entry | O + D + S |
| `MIN_WAYS_REELS` | O + D + S — and confirm it is not inert |
| feature trigger / retrigger table | O (DP) + S |
| `multiplier.*` | O (DP) + S + C |
| max-win cap | rescale top-K |
| the kernel itself | **everything** |
| RNG | D only |

---

# STEP 9 — Document: the PAR sheet

**Decide:** nothing. **Generate** the document from the build — never hand-maintain it, or it drifts
from the code within a week (`05` §18).

## 9.1 The 13 sections

| § | Content |
|---|---|
| 1 | Identification — game, id, math version, **source hash**, grid, reel model, declared RTP, max win, volatility index, bet range, **every bet mode** |
| 2 | Symbol table — id, class, weight, `P(cell)`, pays at every count (final values, scale applied) |
| 3 | Reel table — strips or weight matrix; any rejection-resample disclosed |
| 4 | Paytable — per way/line, × total bet |
| 5 | **Win table** — `E[ways_n]` and RTP contribution per symbol per count, columns summing to the declared RTP |
| 6 | RTP reconciliation — base / feature / retrigger split, cap truncation, total |
| 7 | Hit frequency — base, overall, ≥1×, trigger, retrigger, band table |
| 8 | Volatility — σ, `E[X²]`, CV, `VI = z·σ` at 90/95/99% |
| 9 | Max win — cap, theoretical max, attainable max observed, `P(cap)`, RTP truncated, reachability ratio |
| 10 | Simulation — engine, run sizes, seeds, CIs on every figure, analytic cross-check |
| 11 | Bet modes — cost, RTP, `A`, note, **for every mode including front-end-only ones** |
| 12 | RNG — algorithm, period, seeding, scaling method, test vectors |
| 13 | Change log |

The filled template with real numbers is in `05` §17 — copy it.

## 9.2 The confidence-interval toolkit (`05` §11)

| Quantity | Method |
|---|---|
| RTP (a mean) | normal CI `z·σ/√n`; sample size `n = (z·σ/halfwidth)²` |
| Hit rate, trigger rate (a proportion) | **Wilson**, not normal |
| Rare events | Poisson / Clopper–Pearson; **rule of three** for zero observations |
| Heavy-tail percentiles | **bootstrap**, never normal |
| Volatility index | `VI = z · σ`; RTP ± `VI/√n` |

## 9.3 The 16 rejection causes, ordered by frequency (`05` §15)

1. Help-screen paytable ≠ math paytable · 2. RTP declared ≠ RTP reconciled · 3. Simulation not
reproducible · 4. **Undocumented configurable option** · 5. **Non-terminating feature (`A ≥ 1`)** ·
6. Dead or unreachable parameter · 7. Simulator and runtime are different code · 8. Top award not
attainable · 9. Rounding in the house's favour · 10. Modulo bias in RNG scaling · 11. Losses
disguised as wins · 12. Near-miss engineering · 13. Outcome changes after commit · 14. Missing
max-win cap disclosure · 15. Feature probabilities absent · 16. Inconsistent bet-mode RTPs without
declaration.

## 9.4 If the target is Stake Engine (`05` §16, `14`)

You ship **pre-generated outcomes**, not a math engine: `index.json`, per-mode `lookUpTable_*.csv`
(simulation id, weight, integer payout multiplier), and `books_*.jsonl.zst` event lists. RTP becomes
an exact finite sum with zero variance, max-win reachability becomes a grep, and replay is one
integer. Two consequences: (a) our runtime "draw live" model is *not* their model, and (b) our 50 M-spin
run never produced a 10 000× round, so a naive library would make the declared max win a lie — use a
`Distribution` with `force_wincap: True` and `win_criteria: self.wincap`. For a tail like ours,
Stake's 100 k-rounds-per-mode floor yields only ~5 distinct big-win replays; **target 10⁶–10⁷ rounds
for the base mode.**

**Detail:** `05-par-sheets-and-math-documentation.md`, `10-certification-rng-and-compliance-math.md`,
`14-porting-chain-games-to-stake-engine-math.md`, `09-rtp-variants-and-operator-config.md`.

---
---

# THE REBUILD PLAN FOR CHAIN GAMES

Applying the playbook to the measured game. **This is the deliverable to act on first.**

## R.0 The starting position, measured

```
RTP 95.95% @ 50M spins  ·  base 22.65% / feature 73.30%
hit rate 80.03%  ·  avg win per hit 1.19× total, 0.28× base-only
SD 17.73× (CV 18.6)  ·  trigger 1 in 141  ·  avg feature length 15.3 spins
max observed in 50M spins 7 702×; the 10 000× cap hit ZERO times
P(win ≥ 1000×) 1 in 20 080 spins  ·  P(bonus ≥ 1000×) 1 in 157
bonus mean 99.55×, median 47.12×, p99 823×, p99.99 3 713×
buy RTP @ 104× cost: 95.72%
95.16% of all spins pay ≤ 1×
```

Analytics now close on this build: base RTP 22.6453% (measured 22.65%), hit rate 79.790% ways-only /
80.008% ways-or-trigger (measured 79.793 / 80.010), trigger 1-in-141.17 (measured 1-in-141),
E[T] 15.2653 (measured 15.3), feature RTP 73.2365% (measured 73.30%), total 95.8818%.
**The closed form is exact for our architecture. Stop simulating the base game.**

**Two open items in the reference set are hereby resolved:**
- `07` §9's "blocking prerequisite" (plain model predicts 88.18%, game measures 80.03%) is explained:
  K/Q/J have **no 3-of-a-kind pay entry**, so the effective minimum run is 4 for royals and 3 for
  mids/highs. Modelling it as a flat 3 is what produced the 8 pp gap. `04` §3 models it correctly and
  lands on 79.79%. Every row of `07` §9's option table should be re-read as applying to the flat-min-3
  model, not to our game.
- The `80.03%` figure is `P(ways win OR feature trigger)`. The pure ways hit rate is **79.79%**.
  Reporting these interchangeably makes the analytic look 0.22 pp wrong.

## R.1 The four defects, named

| # | Defect | Evidence | Fixed in |
|---|---|---|---|
| **1** | **The body.** 75.19% of spins pay 0–1× and that band carries only 13.95% of RTP. Base avg win per hit 0.28×. LDW:real ratio **15.54 : 1** — the game plays a win sound ~400× per session and 376 of those are losses. | `01` §3b, `13` §5.2 | Phase 2 |
| **2** | **The tail is in the wrong place.** 0.17% of spins (100–500×) carry 36% of RTP. The cap has never been reached in 50 M spins. Feature shape 38.4. | `01` §3b, `08` §6 | Phase 3 |
| **3** | **`BUY.boost` returns 101 191% RTP.** Tripling scatter weight 2 → 6 pushes the retrigger branching process supercritical: `A = 2.1414`. The feature never terminates naturally, 96.36% of features hit the cap. It lives in `src/grid.js:542`, not `src/math.js`, so **it was never simulated** — every measured number in the repo describes a mode the player can turn off with one tap. | `05` §12.1 | **Phase 1 — today** |
| **4** | **The harness cannot be trusted at scale.** mulberry32 seeds 1000 and 1007 are byte-identical after 3.9 M spins; `simfast.js` does not read `PAY_SCALE` from config; `maxSpins` fallback missing (−71.77 pp, one keystroke away). | `12` §1, §7.1 | **Phase 1 — today** |

## R.2 THE ORDERED CHANGE LIST

Each row states the change, the file, the expected effect on measured numbers, and its confidence.
Do not reorder: phases 1 and 2 are prerequisites for everything after them.

### PHASE 1 — Make the numbers trustworthy (do this week; nothing below is valid until it is done)

| # | Change | Expected effect | Tag |
|---|---|---|---|
| 1.1 | **Delete or fix `BUY.boost`.** If kept, it must be re-tuned so `A < 0.80` and it must move into `src/math.js`. At scatter weight 6, `A = 2.1414`. | Removes a 101 191%-RTP mode from the shipped product. No effect on any other number. **This is the single largest liability in the build — larger than every design issue combined.** | `[MEASURED]` |
| 1.2 | **Add the criticality gate (F21) to the build script**, run for every bet mode, fail at `A ≥ 0.80`. | Base mode `A = 0.3324` PASS. Would have caught 1.1 in one binomial. | `[DERIVED]` |
| 1.3 | Make `simfast.js` read `PAY_SCALE` from config; add the `\|\| 400` `maxSpins` fallback; delete the dead `sim.js`. | No change today (differential test passes bit-identically). Removes a latent −71.77 pp divergence. | `[MEASURED]` |
| 1.4 | Replace `mulberry32` with `xoshiro128++` + `splitmix32` stream seeding. | 19% measured throughput cost. Parallel shards stop duplicating samples; reported standard errors become honest. **Mandatory before any run above 150 M spins.** | `[MEASURED]` |
| 1.5 | Add `test/differential.js` (5 levels) + the 7-case mutation suite + `test/oracle.js` with the committed constants `72.256732`, `P(trigger) = 7.083826e-3`, `E[T] = 15.2653`. | Turns every later change in this list into a verifiable one. | `[MEASURED]` |
| 1.6 | Set `FREESPINS.multiplier.max` to a reachable value (structural ceiling is `2 + 3×399 = 1199`; the practical p99.9999 ceiling is 449). | Removes a dead parameter that is a direct GLI-19 4.4.1(f) fail and a 3.2.1 undisclosed-parameter flag. | `[DERIVED]` |
| 1.7 | Fix `MIN_WAYS_REELS` / `pays` disagreement — either add 3-of-a-kind entries for K/Q/J or set `MIN_WAYS_REELS = 4`. | No RTP change (`waysWin` already guards with `if (pay > 0)`), but it makes the config match the math and closes the 12 pp analytic-modelling error. | `[MEASURED]` |

### PHASE 2 — Rebuild the body (defect 1 — the owner's actual complaint)

| # | Change | Expected effect | Tag |
|---|---|---|---|
| 2.1 | **Split `BASE_WEIGHTS` from `FS_WEIGHTS`.** One shared table is why no lever can move base RTP without moving feature RTP in a fixed uncontrollable ratio. | Enables 2.3. Do it **before** the ladder, not after. | `[DERIVED]` |
| 2.2 | **Ship CG-24.** Fill model → three groups per reel `[2,2,1]` (3 draws instead of 5). Wild weight **5 → 2**. Scatter moved out of the group table to a **per-cell overlay at `p = 2/126`**. `MIN_WAYS_REELS` **3 → 4**, all 3-of-a-kind pays removed. Paying-symbol weights and pay values **unchanged**. `PAY_SCALE` 0.003134 → **0.005785827**. | **hit rate 80.03% → 24.21%** · avg win per hit 1.19× → **3.94×** · SD 17.73 → **24.45** · P(win ≥ 1000×) 1 in 20 080 → **1 in 11 403** · max observed 7 702× → **10 000× (cap reached for the first time)** · **0–1× band 75.19% of spins / 13.95% of RTP → 18.30% / 5.34%** · 1000×+ band RTP share 8.12% → **16.93%** · trigger and feature length **unchanged**. Measured over 10 M spins. | `[MEASURED]` |
| 2.3 | **Move 6.6 RTP points from feature to base: base 22.65% → 29.95%, feature 73.30% → 66.05%.** With split tables, raise the base paytable scale to `0.2995 / 39.1391 = 0.0076522` and cut the multiplier schedule to compensate: `E[Σm]` must fall 456.9 → **311.1**, i.e. `perSpin` 3 → **≈1.97** (solve exactly with the `05` §6.3.1 DP). | `13` §8: **profitable spins per session 24.2 → 73.8 (×3.05)** · LDW:real **15.54 → 0.63** · honest celebration share **6.05% → 61.5%** · longest no-profit run **75 → 30 spins** · median end bankroll from B=200 **0.9 → 20.3 (×22.6)** · felt house edge 44.1% → 37.7%. RTP, P(up) and P(double) all unchanged within a point. | `[DERIVED]` — needs a confirming run |
| 2.4 | **Do not skip 2.3 because 2.2 looks like enough.** CG-24 alone leaves base avg win per hit at **0.956×** — 75.6% of its own hits are still sub-stake. (F9): at base RTP 22.65% only 36% of hits *could* pay above stake; at 30% it is 60.5%. | **CG-24 fixes the frequency. The re-split fixes the size. Neither alone fixes the body.** | `[IDENTITY]` |
| 2.5 | **Remove the wild from reel 1**; keep it on reel 5. Reel 5 cannot affect the hit rate at all (the longest required run is 4), and stripping the wild there moves RTP out of the tail into the body. | Hit rate −2.9 pp on the shipped shape (79.79 → 76.87). Free. Recompute under CG-24. | `[DERIVED]` |
| 2.6 | **Front-load scatter weight to reels 1–2 at zero RTP cost.** Raise scatter weight on reels 1–2 from 2 to **3.76** (of 126) and solve reels 3–5 downward to hold `P(≥3 scatters) = 0.0070838`. | Anticipation rate **1-in-96 → 1-in-30** — the only session gate the rebuild still fails. Conversion stays at 21.3%, which is already correct. Trigger rate bit-identical. | `[DERIVED]` |

### PHASE 3 — Rebuild the tail (defect 2)

| # | Change | Expected effect | Tag |
|---|---|---|---|
| 3.1 | **Add the rare multiplicative boost to the free-spins loop.** Two lines: `m = min(max, m + perSpin)` then `if (rng() < boost.p) m = min(max, m * boost.factor)`. Shipped-split values: `perSpin 3 → 2.42`, `boost { p: 0.02, factor: 2.0 }`. **Combined with 2.3's re-split, seed `perSpin ≈ 1.55` and re-solve.** `PAY_SCALE` untouched by this change. | Validated over 4 000 000 bought features on the real rules: **p99.99 3 835× → 7 539× (+97%)** · shape 38.4 → **75.5** · P(bonus ≥ 1000×) 1 in 158 → **1 in 115** · P(bonus ≥ 5000×) 1 in 36 140 → **1 in 3 735 (×9.7)** · **10 000× cap 1-in-3 000 000 → 1-in-19 900 features (×151)**. Cost: median 47.2× → 42.0× and 0.312% cap loss. | `[MEASURED]` |
| 3.2 | Conservative alternative if certification appetite is low: `perSpin 2.53`, `boost { p: 0.02, factor: 1.8 }`. | shape 63.0, cap 1-in-38 462, cap loss 0.151%, median only −9%. | `[MEASURED]` |
| 3.3 | **Keep the 10 000× cap** for the RGS build. After 3.1 the cap is hit 1 in 19 900 features ≈ **1 in 2.8 M spins** — comfortably inside GLI-19 4.7.3's 1-in-100-million rule, which resolves the disclosure problem `09` §11.2 flagged. `cap / p99.99 = 1.33`, so also raise the cap to ~18 000× **or** accept a 0.31% truncation; pick one and document it. | Turns the cap from mythological into something a streamer will hit. | `[DERIVED]` |
| 3.4 | **On-chain build only:** cap at **5 000×** instead, and cap the max bet at `vault / 200 000` (φ = 0.05). | Cutting 10 000× → 5 000× costs **0.018 pp of RTP** (it would have truncated ~5 spins in 50 million) and halves the vault requirement from $20 M to $10 M for a $100 max bet. Highest-leverage decision in the on-chain build. | `[DERIVED]` |
| 3.5 | Do **not** retune `PAY_SCALE` to restore RTP after a multiplier change. Tune `perSpin`. | A −2.9% paytable change costs ~0.66 pp of *total* RTP while only fixing the feature. | `[IDENTITY]` |

### PHASE 4 — Pricing, variants, certification

| # | Change | Expected effect | Tag |
|---|---|---|---|
| 4.1 | **Re-price the buy** from the post-change distribution. Current fair 3SC price is **103.95×** against the shipped 104×, and 4SC fair is **143.82×** against 144× — essentially perfect today. After phases 2–3 the feature mean moves to ~93×, so the fair price moves to ~97×. | Prevents a silent arbitrage. Also: our buy forces exactly 3 scatters, so it is worth **3.60% less** than a natural trigger — either draw the count from `P(S|S≥3)` or price off `E[Q] = 440.131`. Never mix. | `[DERIVED]` |
| 4.2 | **Rescale the entire weight table ×10 000** (scatter 20 000, non-scatter total 1 240 000). | At `w_SC = 2` the smallest possible RTP step via the trigger lever is **1.00 pp** — the variant ladder is literally unbuildable at current resolution. ×10 000 gives 0.001 pp. | `[DERIVED]` |
| 4.3 | Ship the 5-rung RTP ladder. **Before** the base rework: one integer per rung, scatter weight **20000 / 19848 / 19697 / 19539 / 19164** → 95.95 / 94.50 / 93.00 / 91.50 / 88.00%, with buy re-priced at **104.00 / 105.60 / 107.31 / 109.07 / 113.42×**. **After** the base rework: switch to lever A (uniform paytable scale `k = 1.000000 / 0.984887 / 0.969255 / 0.953622 / 0.917145`) — CV becomes exactly invariant, the trigger stays 1-in-141 at every rung, and the buy price stays 104× automatically. | Do not use the multiplier step `d` as a ladder lever (elasticity 0.871–0.967: it cuts max win faster than RTP and non-integer steps are visible on screen). Do not use non-scatter weights (forces a full reel re-certification per rung). | `[DERIVED]` |
| 4.4 | V5 at 88.00% is **blocked in Italy** (ADM 90% floor). Everything down to 91.50% is legal in every listed jurisdiction. Put the floor check in the resolver as a **hard throw**, never a silent downgrade. | | `[OFFICIAL]` |
| 4.5 | Emit the **22-field variant fingerprint** per rung, not just RTP. Three different 93.00% builds of our own game differ by 6% in 1000× frequency and by 240× in realistic max win. | "RTP 93%" on an operator sheet is not a specification. | `[DERIVED]` |
| 4.6 | Persist `variantId` + `configHash` on every spin record; read the client's declared-RTP string from `session.declaredRtp`. A grep for a hard-coded RTP literal in the client must return **zero** hits. The public demo must run the operator's active variant (GLI-19 4.9.1(a)). | | `[OFFICIAL]` |
| 4.7 | **Bake `PAY_SCALE` into the published paytable** before submission. Set it to **0.00313786** for a true 96.00% on the current build (0.003134 is 0.12 pp low) — solvable analytically, never by sweeping. | Rejection cause #1 in `05` §15. | `[DERIVED]` |
| 4.8 | Reconcile the three mutually inconsistent reported numbers: feature RTP 73.30% vs `trigger 0.007083823 × mean bonus 99.55 = 70.52%` — a **2.78 pp** gap. Either the mean bonus excludes the triggering spin's scatter pay, or the placement is not `Binomial(25, 2/126)`, or one measurement is stale. | **This is the first arithmetic a reviewer performs.** | `[DERIVED]` |
| 4.9 | Move the outcome math server-side, or commit to Stake Engine. GLI-19's published failure mode 4 (RNG output not authoritative, client-side influence) disqualifies the current browser-side `math.js` architecture for real money. | If Stake Engine: sections 1–3 and 6 of `10` become the platform's problem, RTP becomes exact, max-win reachability becomes a grep. **Nobody has made this decision, and it gates half the P0 list.** | `[OFFICIAL]` |
| 4.10 | Adopt the stratified certification plan: **50 M base spins + 10 M standalone features**, not 1.25 × 10⁹ spins. Measured variance reduction 12.26×. | ±0.045 pp at 1σ for 6.2× less compute. Our current 50 M-spin 95.95% has a 95% CI of **±0.4915 pp** — it cannot distinguish 95.95% from 96.0%. | `[DERIVED]` |

## R.3 Expected end state

| Metric | Shipped (measured) | After R.2 | Confidence |
|---|---:|---:|---|
| RTP total | 95.95% | **96.00%** | `[DERIVED]` |
| base / feature RTP | 22.65 / 73.30 | **29.95 / 66.05** | `[DERIVED]` |
| Hit rate | 80.03% | **24.2%** | `[MEASURED]` (CG-24, 10 M) |
| avg win per hit (total) | 1.19× | **3.97×** | `[IDENTITY]` |
| avg win per hit (base only) | 0.28× | **1.24×** | `[IDENTITY]` |
| 0–1× band, freq / RTP share | 75.19% / 13.95% | **≈9% / ≈5%** | `[DERIVED]` |
| 1000×+ band RTP share | 8.12% | **≈17%** | `[MEASURED]` (CG-24) |
| SD per spin | 17.73× | **24–26×** | `[MEASURED]` + `[DERIVED]` |
| Trigger | 1 in 141 | **1 in 141 (unchanged, by design)** | `[MEASURED]` |
| Feature mean | 99.55× | **≈93×** | `[DERIVED]` |
| Feature p99.99 | 3 713× | **≈7 000×** | `[MEASURED]` (boost probe) |
| Feature shape `S` | 38.4 | **≈75** | `[MEASURED]` |
| P(win ≥ 1000×) | 1 in 20 080 spins | **≈1 in 9 000 spins** | `[DERIVED]` |
| P(bonus ≥ 1000×) | 1 in 157 | **≈1 in 120** | `[MEASURED]` |
| 10 000× cap reached | never in 50 M spins | **≈1 in 2.8 M spins** | `[MEASURED]` |
| LDW : real-win ratio | 15.54 : 1 | **≈0.6 : 1** | `[DERIVED]` |
| Session gates passed (of 12) | **4** | **11–12** | `[DERIVED]` |
| PAR-sheet gates passed (of 12) | **6** | **12** | `[DERIVED]` |
| Pre-submission audit passed (of 10) | **2** | **10** | `[DERIVED]` |

## R.4 What NOT to do

- **Do not tune per-reel weights for hit rate.** Measured: realistic royal-front/high-back asymmetry
  moves 79.79% → 79.62%. Starving premiums on reel 1 *raises* it to 80.31%. Thinning reel 3 by 0.25×
  *raises* it to 84.88%. AM–GM shows a 38.5% hit cut buys a 38.9% RTP cut — there is no separation.
- **Do not try to reach 24% by reweighting.** `Σ_s q_s` is pinned at 1.2222 by the wild share, the
  scatter share and the symbol count. Even the degenerate best case — wild weight 0, seven identical
  symbols, 5-of-a-kind-only pays — floors at **26.1%**. Structure has to change.
- **Do not let scatters stack.** Leaving scatter in the group table takes the trigger from 1-in-141 to
  **1-in-48** and the feature RTP runs away. The per-cell overlay keeps the scatter count distribution
  bit-identical, which is what preserves the 4.2366 amplification.
- **Do not hand-tune the bucket distribution.** It converges on the flattest game the constraints
  permit (SD 16.84 vs min-KL's 31.11 at identical RTP and hit rate). That is the mechanism behind
  "too classic".
- **Do not quote a max-win frequency from simulation.** 96% of the variance comes from 0.19% of
  spins. Fit the tail and report the estimate with its ESS.
- **Do not use a normal approximation at session scale.** Skewness 91.7; the CLT needs ~210 000 spins.
- **Do not sweep `PAY_SCALE`.** Solve it: `PAY_SCALE_new = PAY_SCALE_old · RTP_base_old / RTP_base_new`.

## R.5 The two decisions only the owner can make

1. **`s` — the share of RTP living above 500×.** The maths is indifferent (KL varies 0.35% across the
   entire 0.15–0.70 sweep). At `s = 0.35`: SD 23.4×, one 1000× per ~13 sessions of 500 base spins.
   At `s = 0.6957`: SD 31.1×, one per ~6 sessions, and 57% of the game's money sits above 1000×.
   Recommendation: **`s = 0.35`** as the first target, with `s = 0.50` as the stretch.
2. **RGS or Stake Engine.** This gates half the P0 list. On Stake Engine we ship no RNG at all,
   RTP becomes an exact finite sum, max-win reachability becomes a grep, and replay is one integer —
   but the runtime model changes from "draw live" to "pre-generated outcome library" and we need
   10⁶–10⁷ rounds per mode, not the platform's 100 k floor.

---

## FORMULA INDEX

| # | Formula | Step |
|---|---|---|
| F1 | `avg win per hit = RTP / hit_rate` | 1 |
| F2 | `base avg win per hit = RTP_base / hit_rate` | 1 |
| F3 | `SD_min = RTP·sqrt(1/h − 1)` | 1 |
| F4 | `SD_max = sqrt(RTP·(X_cap − RTP))` | 1 |
| F5 | `E_feature = f · RTP · N` | 1 |
| F6 | `buyPrice = E_feature / RTP_buy ≈ f·N` | 1, 7 |
| F7 | `P(max win) ≈ 1/(468·X_cap)` | 1 |
| F8 | `X_cap ≈ 12000·1.75^(volClass−3)` | 1 |
| F9 | `φ = (RTP_base/h − μ⁻)/(μ⁺ − μ⁻)` | 1 |
| F10 | `q_s = (w_s + w_wild)/W` | 3 |
| F11 | `P(reel contains s) = 1 − (1−q_s)^H` | 3 |
| F12 | `P(run ≥ N) = Π_r [1 − (1−q_{s,r})^H]` | 3 |
| F13 | `E[count] = H·q_s` (stacking-invariant) | 3 |
| F14 | `RTP_s/PAY_SCALE = Σ_n pay(n)·(Hq)^n·(1−q)^H` | 3 |
| F15 | exact hit rate = bitmask DP, `2^n_pay` states | 3 |
| F16 | `Σ_s q_s = 1 − w_SC/W + (n_pay−1)w_wild/W` | 3 |
| F17 | `RTP_total = RTP_base·(1 + P(trig)·E[Σm])` | 3 |
| F18 | `PAY_SCALE_new = PAY_SCALE_old·RTP_old/RTP_new` | 3 |
| F19 | `v_scatter = p_sc_target · W_new` | 3 |
| F20 | strip identities: `E[count]=H·n/L`, `P(present)=(n/k)(H+k−1)/L`, `H·n ≤ L` | 3 |
| F21 | `A = Σ_k spins_added(k)·P(k scatters)` | 4 |
| F22 | `E[T] = award/(1 − A)` | 4 |
| F23 | `E[W] = E[X]·E[Q(N)]` | 4 |
| F24 | `Var[W] = Var[X]·E[Q₂(N)] + E[X]²·Var[Q(N)]` | 4 |
| F25 | `E[T] = n₀/(1−m)` | 4 |
| F26 | `Var[T] = E[n₀]σ²/(1−m)³ + Var[n₀]/(1−m)²` | 4 |
| F27 | `P(T=n|n₀) = (n₀/n)·P(S_n = n−n₀)` (Otter–Dwass) | 4 |
| F28 | `P(T ≥ t) ≈ K·t^(−1.5)·e^(−γt)` | 4 |
| F29 | `E[g^T]` finite iff `g < s* = e^γ` | 4 |
| F30 | `α = γ/ln g` ⇔ `g = exp(γ/α)` | 4 |
| F31 | random growth: `α` solves `E[G^α] = s*` | 4 |
| F32 | `J(θ) = Σ w_m((T_m − T*_m)/σ_m)² + barriers` | 6 |
| F33 | `P = E[min(W,C)]/RTP_buy` | 7 |
| F34 | `P ≈ f·N` | 7 |
| F35 | `k = P/N = 0.3096` (benchmark median) | 7 |
| F36 | `k_neutral = c + (c−1)(1−f)/f` (ante) | 7 |

Additional closed forms live in the per-model sections of `07` (Megaways `A^N` gearing, cluster
lattice-animal enumeration, scatter-pays binomial, InfiniReels `α = ln(1/p)/ln(g)`, tumble
`E[total] = Σ_n (Π_{j<n} c_j) c_n W_n m_n` and `dRTP/dc = W/(1−c)²`), in `06` §3.3 (min-KL dual), in
`05` §11 (CI toolkit) and in `11` (ruin, Kelly, vault sizing, gas floor).

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "playbookSteps": [
    "0-harness", "1-target-profile", "2-pay-model", "3-weights-and-paytable",
    "4-feature", "5-simulate-and-diagnose", "6-optimise", "7-price-buys",
    "8-verify", "9-document"
  ],

  "targetProfiles": {
    "A_highVolWays": {
      "volClass": 4, "rtp": 0.9600, "hitRate": 0.2400,
      "avgWinPerHit": 4.00, "baseRtp": 0.662, "featureRtp": 0.298, "featureShare": 0.310,
      "baseAvgWinPerHit": 2.76,
      "maxWinX": 20000, "pMaxWin": 1.0684e-7, "maxWinRtpBudgetPp": 0.214,
      "triggerOneInN": 323, "buyPriceX": 100, "buyLadderX": [100, 250, 500],
      "sdPerSpin": 20.0, "cv": 20.8, "sdMin": 1.71, "sdMax": 138.6,
      "p1000xOneInSpins": 9091,
      "featureMeanX": 96.3, "featureMedianX": 40, "featureP9999X": 7220,
      "featureShapeS": 75, "tailClass": "truncated-power-law", "alpha": [2.1, 2.5],
      "capOverP9999": 2.77, "spinsAwarded": 10, "offspringMeanA": 0.30, "eFeatureLength": 14.3,
      "buckets": {
        "0":        { "freq": 0.760000,  "condMean": 0,      "rtpShare": 0.0000 },
        "0-1":      { "freq": 0.144330,  "condMean": 0.6554, "rtpShare": 0.0985 },
        "1-5":      { "freq": 0.080000,  "condMean": 2.00,   "rtpShare": 0.1667 },
        "5-20":     { "freq": 0.011000,  "condMean": 9.00,   "rtpShare": 0.1031 },
        "20-50":    { "freq": 0.002400,  "condMean": 30.0,   "rtpShare": 0.0750 },
        "50-100":   { "freq": 0.001000,  "condMean": 70.0,   "rtpShare": 0.0729 },
        "100-500":  { "freq": 0.001000,  "condMean": 200,    "rtpShare": 0.2083 },
        "500-1000": { "freq": 0.000160,  "condMean": 690,    "rtpShare": 0.1150 },
        "1000+":    { "freq": 0.000110,  "condMean": 1400,   "rtpShare": 0.1604 }
      }
    },
    "B_extreme": {
      "volClass": 5, "rtp": 0.9600, "hitRate": 0.2000,
      "avgWinPerHit": 4.80, "baseRtp": 0.655, "featureRtp": 0.305, "featureShare": 0.318,
      "baseAvgWinPerHit": 3.28,
      "maxWinX": 30000, "pMaxWin": 7.123e-8, "maxWinRtpBudgetPp": 0.214,
      "triggerOneInN": 220, "buyPriceX": 70, "buyLadderX": [3, 70, 200, 600],
      "sdPerSpin": 29.0, "cv": 30.2, "sdMin": 1.92, "sdMax": 169.7,
      "p1000xOneInSpins": 7640,
      "featureMeanX": 67.1, "featureMedianX": 24, "featureP9999X": 10065,
      "featureShapeS": 150, "tailClass": "power-law", "alpha": [1.8, 2.0],
      "capOverP9999": 2.98, "spinsAwarded": 8, "offspringMeanA": 0.33, "eFeatureLength": 11.9,
      "buckets": {
        "0":        { "freq": 0.800000,  "condMean": 0,      "rtpShare": 0.0000 },
        "0-1":      { "freq": 0.110007,  "condMean": 0.7854, "rtpShare": 0.0900 },
        "1-5":      { "freq": 0.080000,  "condMean": 2.20,   "rtpShare": 0.1833 },
        "5-20":     { "freq": 0.006737,  "condMean": 9.50,   "rtpShare": 0.0667 },
        "20-50":    { "freq": 0.001600,  "condMean": 30.0,   "rtpShare": 0.0500 },
        "50-100":   { "freq": 0.000686,  "condMean": 70.0,   "rtpShare": 0.0500 },
        "100-500":  { "freq": 0.000672,  "condMean": 200,    "rtpShare": 0.1400 },
        "500-1000": { "freq": 0.00016696,"condMean": 690,    "rtpShare": 0.1200 },
        "1000+":    { "freq": 0.00013091,"condMean": 2200,   "rtpShare": 0.3000 }
      }
    },
    "C_tumbleMedium": {
      "volClass": 3, "rtp": 0.9650, "hitRate": 0.3000,
      "avgWinPerHit": 3.217, "baseRtp": 0.666, "featureRtp": 0.299, "featureShare": 0.310,
      "baseAvgWinPerHit": 2.22,
      "maxWinX": 5000, "pMaxWin": 4.2735e-7, "maxWinRtpBudgetPp": 0.214,
      "triggerOneInN": 323, "buyPriceX": 100, "buyLadderX": [100, 500],
      "sdPerSpin": 13.5, "cv": 14.0, "sdMin": 1.47, "sdMax": 69.5,
      "p1000xOneInSpins": 24180,
      "featureMeanX": 96.6, "featureMedianX": 48, "featureP9999X": 1932,
      "featureShapeS": 20, "tailClass": "weibull-beta-half",
      "capOverP9999": 2.59, "spinsAwarded": 10, "offspringMeanA": 0.25, "eFeatureLength": 13.3,
      "tumble": { "c0": 0.42, "cDeclining": true, "multiplierPerCascade": 1, "persistentInFs": true },
      "buckets": {
        "0":        { "freq": 0.700000,  "condMean": 0,      "rtpShare": 0.0000 },
        "0-1":      { "freq": 0.173038,  "condMean": 0.6692, "rtpShare": 0.1200 },
        "1-5":      { "freq": 0.105273,  "condMean": 2.20,   "rtpShare": 0.2400 },
        "5-20":     { "freq": 0.016253,  "condMean": 9.50,   "rtpShare": 0.1600 },
        "20-50":    { "freq": 0.003217,  "condMean": 30.0,   "rtpShare": 0.1000 },
        "50-100":   { "freq": 0.001241,  "condMean": 70.0,   "rtpShare": 0.0900 },
        "100-500":  { "freq": 0.000869,  "condMean": 200,    "rtpShare": 0.1800 },
        "500-1000": { "freq": 0.000069928,"condMean": 690,   "rtpShare": 0.0500 },
        "1000+":    { "freq": 0.000041357,"condMean": 1400,  "rtpShare": 0.0600 }
      }
    }
  },

  "sdFromBuckets": {
    "method": "M2 >= sum p_k mu_k^2 ; SD ~= 1.075 * sqrt(M2 - RTP^2)",
    "withinBucketSpreadFactor": 1.075,
    "varianceExplainedByBucketMeans": 0.865,
    "note": "the conditional mean of the OPEN top bucket dominates M2"
  },

  "payModelHitRateRanges": {
    "linesFixed": [0.15, 0.45],
    "ways5x5": [0.581, 0.95],
    "ways5x3minK4": 0.2932,
    "megaways": [0.25, 0.50],
    "cluster": [0.30, 0.60],
    "scatterPaysByMinCount": { "6": 0.9598, "7": 0.8040, "8": 0.5478, "9": 0.3012, "10": 0.1375 },
    "bothWays": 0.97,
    "infiniReels": [0.15, 0.30]
  },

  "leverRanking": [
    { "rank": 1, "lever": "groupStackLayout", "hitRateRange": [0.0197, 0.7979] },
    { "rank": 2, "lever": "payingSymbolCount", "hitRateRange": [0.5243, 0.8157] },
    { "rank": 3, "lever": "payThresholds", "hitRateRange": [0.5813, 0.7979] },
    { "rank": 4, "lever": "wildWeight", "hitRateRange": [0.6676, 0.7979] },
    { "rank": 5, "lever": "wildBanding", "hitRateRange": [0.7687, 0.7979], "cost": "free" },
    { "rank": 6, "lever": "perReelAsymmetry", "hitRateRange": [0.7962, 0.7979] },
    { "rank": 7, "lever": "reweightPayingSymbols", "hitRateRange": [0.7979, 0.7979], "note": "conserved - does nothing" }
  ],

  "elasticities": {
    "scatterWeightOnFeatureRtp": 5.204,
    "scatterWeight1pctOnTotalRtpPp": 3.90,
    "multiplierStepD_at10Spins": 0.871,
    "multiplierStepD_at40Spins": 0.967,
    "tumbleDRtpDc_atC040_pp": 0.28,
    "tumbleDRtpDc_atC060_pp": 0.63,
    "reelHeightExponentOnFullSpan": 5
  },

  "criticalityGate": {
    "formula": "A = sum_k spinsAdded(k) * P(k scatters on one free spin)",
    "failThreshold": 0.80,
    "nonTerminatingAt": 1.00,
    "eT": "award / (1 - A)",
    "runForEveryBetMode": true
  },

  "buyPricing": {
    "fairPrice": "E[min(W,C)] / RTP_buy",
    "buildForm": "P ~= f * N",
    "benchmarkK": 0.3096,
    "kIqr": [0.299, 0.344],
    "modalPriceX": 100,
    "impliedTriggerFor100x": 323,
    "buyRtpPremiumPp": 0.10,
    "buyRtpPremiumBandPp": [-0.05, 0.40],
    "plusOneScatterStep": [2.0, 3.0],
    "plusOneScatterCentre": 2.75,
    "superOverStandard": 5.00,
    "huntTierPriceX": 3,
    "huntTierOddsMultiplier": 5.0,
    "anteNeutrality": "k = c + (c-1)(1-f)/f",
    "forcedScatterDiscount": 0.0360
  },

  "runSizes": {
    "shapeHistogramSpins": 10000000,
    "coarseTuningSpins": [10000000, 50000000],
    "rtpPlusMinus0_1pp_naiveSpins": 1210000000,
    "rtpPlusMinus0_1pp_stratifiedUnits": 70200000,
    "stratifiedVarianceReduction": 12.26,
    "regulatory0_01pctHalfWidthSpins": 121000000000,
    "featureTailBonuses": [1000000, 10000000],
    "buyRtpPlusMinus0_1pp_buys": 2850000,
    "stakeEngineRoundsPerMode": [1000000, 10000000]
  },

  "gateCount": { "math": 12, "distribution": 10, "session": 12, "certification": 10, "total": 44 },

  "chainGamesRebuild": {
    "phase1_trust": [
      "delete-or-fix-BUY.boost (A=2.1414 supercritical, RTP 101191%)",
      "add-criticality-gate-A<0.80-every-mode",
      "simfast-read-PAY_SCALE-from-config + maxSpins||400 fallback + delete sim.js",
      "mulberry32 -> xoshiro128++ with splitmix32 streams",
      "differential test 5 levels + 7 mutations + oracle constants",
      "multiplier.max 5000 -> reachable (structural ceiling 1199)",
      "MIN_WAYS_REELS vs pays keys reconciled"
    ],
    "phase2_body": [
      "split BASE_WEIGHTS from FS_WEIGHTS",
      "CG-24: groups [2,2,1], wild 5->2, scatter per-cell overlay p=2/126, MIN_WAYS_REELS 3->4, PAY_SCALE 0.003134->0.005785827",
      "move 6.6 RTP points feature->base: base 0.2265->0.2995, feature 0.7330->0.6605, E[sum m] 456.9->311.1, perSpin 3->~1.97",
      "remove wild from reel 1, keep on reel 5",
      "front-load scatter to reels 1-2 (weight 2->3.76) holding P(>=3)=0.0070838"
    ],
    "phase3_tail": [
      "multiplier boost: perSpin 2.42 (or ~1.55 after re-split), boost {p:0.02, factor:2.0}",
      "keep 10000x cap for RGS (cap now 1-in-2.8M spins, clears GLI-19 4.7.3)",
      "on-chain only: cap 5000x, maxBet = vault/200000"
    ],
    "phase4_ship": [
      "re-price buy from post-change distribution (fair 3SC currently 103.95x)",
      "rescale weight table x10000 for 0.001pp RTP resolution",
      "5-rung ladder: pre-rework scatter 20000/19848/19697/19539/19164; post-rework paytable scale k",
      "jurisdiction floor as a hard throw (Italy 90% blocks the 88.00% rung)",
      "22-field variant fingerprint per rung",
      "bake PAY_SCALE into published paytable; PAY_SCALE 0.00313786 for true 96.00%",
      "reconcile the 2.78pp feature-RTP inconsistency",
      "decide RGS vs Stake Engine",
      "stratified cert plan: 50M base spins + 10M standalone features"
    ],
    "expectedEndState": {
      "rtp": 0.9600, "baseRtp": 0.2995, "featureRtp": 0.6605,
      "hitRate": 0.242, "avgWinPerHitTotal": 3.97, "avgWinPerHitBase": 1.24,
      "sdPerSpin": [24, 26], "triggerOneIn": 141,
      "featureMeanX": 93, "featureP9999X": 7000, "featureShapeS": 75,
      "p1000xOneInSpins": 9000, "pBonus1000xOneIn": 120,
      "capReachedOneInSpins": 2800000,
      "ldwToRealRatio": 0.6,
      "sessionGatesPassed": [11, 12], "parGatesPassed": [12, 12]
    },
    "ownerDecisions": {
      "s_rtpShareAbove500x": { "recommended": 0.35, "stretch": 0.50, "range": [0.15, 0.6957],
                               "klVariationAcrossRange": 0.0035 },
      "platform": ["licensed-RGS-server-side", "stake-engine-lookup-table"]
    }
  }
}
```

---

## GAPS

- **Step 2.3's `perSpin ≈ 1.97` (and `≈1.55` with the boost) is derived, not measured.** It follows
  from `E[Σm] = m₀·E[T] + (d/2)·E[T(T−1)]` with `E[T(T−1)] = 284.25` back-solved from the shipped
  `E[Σm] = 456.9` — which is itself back-solved from `73.30/(0.00708383 × 0.226453)` rather than
  measured directly. Run the feature-only DP and a 4 M-feature probe before shipping the number.
  Everything in `04` §8 and §10 that claims "RTP is preserved" rests on the same 456.9.
- **CG-24 and the 6.6-point re-split have never been run together.** CG-24 was measured at the
  *shipped* 22.65/73.30 split; the re-split was measured on a *bucket-model* simulator, not on the
  real `src/math.js`. The combined build's histogram is a projection.
- **CG-24 makes the 10 000× cap bind for the first time and the truncation was not quantified.**
  Re-run with the cap disabled and measure how much RTP the cap eats before shipping.
- **`s` and constraint C6 conflict in `06` §7.2** (`p₈ ≥ 2×10⁻⁴` forces `s ≈ 0.425`, not 0.35).
  Pick one before writing `profile.target.json`, not after.
- **The three target profiles' bucket tables are constructed, not measured.** They are arithmetically
  consistent and their anchors (max-win probability, trigger/buy pairing, hit-rate band, feature share)
  are all `[BENCHMARK]` — but no shipped title's measured 9-bucket histogram exists to validate them
  against. `02` §GAPS notes that no studio publishes one. Profile C's max-win row is the exception: it
  reproduces Sugar Rush's published 1-in-2 340 000 exactly.
- **Randomised stack offsets are untested.** `04` §10 measured fixed group boundaries `[2,2,1]`; a
  randomised offset changes `P(present)` and has not been modelled.
- **No measured `E[payout | bucket]` for a redesigned tail.** The conditional means used in the
  profile tables (especially the open 1000×+ bucket) are the single biggest determinant of SD, and
  they are `[ESTIMATE]`. Measure them from the first 10 M-spin run and re-solve the profile.
- **The RGS-vs-Stake-Engine decision is unmade** and it gates steps 0, 8 and 9 materially. Half the
  certification work in step 8 disappears on Stake Engine; the other half becomes a library-generation
  problem instead.
```
