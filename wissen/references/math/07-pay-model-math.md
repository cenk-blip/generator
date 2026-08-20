# Per-pay-model math machinery

Every pay model is a different evaluation function over the same random board. The evaluation
function determines which analytic tools apply, what the hit rate *must* be, and what shape the
win distribution *can* have. Choosing a pay model is choosing a variance ceiling before you have
written a line of paytable.

This document gives, per model: the evaluation algorithm, the analytic probability computation,
the characteristic hit-rate range, the variance profile, and the tuning levers.

Confidence tags: `[IDENTITY]` mathematically necessary · `[DERIVED]` computed here from stated
inputs · `[MEASURED]` from our own simulator against `src/math.js` · `[OFFICIAL]` from a vendor,
regulator or standards document · `[BENCHMARK]` industry reference · `[ESTIMATE]` judgement.

Prerequisite: `01-volatility-and-distribution-shaping.md`. This document is the *mechanism*
behind the diagnosis in that one.

---

## 0. Index by model

| Model | Board draw | Analytic tractability | Typical hit rate | Natural SD/spin | Primary volatility lever |
|---|---|---|---|---|---|
| Fixed paylines | reel strips | exact per line, closed form | 20–35% | 5–15× | paytable steepness, wild placement |
| Ways (left-to-right) | strips or independent cells | **exact closed form if cells independent** | 25–45% | 8–25× | reel height, min-ways, symbol density |
| Megaways | strips + random reel heights | closed form conditional on heights, then average | 20–30% | 20–60× | reel-height distribution |
| Cluster pays | independent cells | **no closed form** — DP or Monte Carlo | 25–40% pre-tumble | 15–60× | per-symbol density vs percolation threshold |
| Scatter-pays | independent cells | **exact binomial, trivial** | 10–25% pre-tumble | 20–80× | grid size, min-count, range-table steps |
| All-pays / both-ways | strips or cells | exact, = 2×one-way − full-span | 40–65% | 5–12× | min-ways (must be ≥4) |
| InfiniReels | recursive strips | geometric recursion, **Pareto tail** | 15–30% | 50–500×, often infinite variance | connect probability × per-reel growth |
| Tumble (modifier) | any of the above, recursive | per-level decomposition; no closed form | raises hit rate, raises SD | ×2–×6 on the base model | refill weights, per-tumble multiplier |

`[ESTIMATE]` for the hit-rate and SD bands; `[IDENTITY]` for the tractability column.

Our game — **Chain Games, 5×5 ways, 3125 ways, independent weighted cells, min-3** — sits in
row 2 and is therefore fully analytically solvable. Section 2 solves it. `[MEASURED]`

---

## 1. Fixed paylines

### 1.1 Evaluation algorithm

```
function evaluateLines(board, lines, paytable, WILD):
  total = 0
  for L in lines:                       # L = [(reel0,row0), (reel1,row1), ...]
    cells = [board[r][c] for (r,c) in L]

    # find first non-wild position
    j = 0
    while j < N and cells[j] == WILD: j += 1

    bestWild = (j > 0) ? paytable[WILD][j] : 0     # leading wild run pays as wild

    bestSym = 0
    if j < N:
      s = cells[j]
      k = j + 1
      while k < N and (cells[k] == s or cells[k] == WILD): k += 1
      bestSym = paytable[s][k]                      # k = run length counted from reel 0

    total += max(bestWild, bestSym)                 # ONE win per line, take the larger
  return total
```

Three rules that are easy to get wrong and that test labs check:
1. **Leftmost only.** A run must start on reel 0. `[OFFICIAL]` GLI-11 requires the paytable
   display to match the evaluation rule exactly.
2. **One win per line.** Not one per symbol per line.
3. **Wild-vs-symbol max.** If the wild has its own paytable entry, a leading wild run competes
   with the substituted symbol run. If wild has no pay, drop `bestWild`.

### 1.2 Exact analytic RTP

Condition on the position of the first non-wild symbol. This decomposition is exact and removes
the double-counting that naive "P(k of a kind)" formulas suffer.

Notation for line `L`, with `p_i(s)` = P(reel `i` shows `s` at the line's row), `w_i` = P(wild),
`q_i(s) = p_i(s) + w_i`:

```
P(first non-wild at position j, symbol s)  =  ( ∏_{i<j} w_i ) · p_j(s)

P(run ends at exactly k | first non-wild at j, symbol s)
   =  ( ∏_{i=j+1..k} q_i(s) ) · ( 1 − q_{k+1}(s) )        for k < N
   =  ( ∏_{i=j+1..N} q_i(s) )                              for k = N

RTP(L) = Σ_{j=0..N-1} Σ_{s≠W} Σ_{k=j..N}
             (∏_{i<j} w_i) · p_j(s) · P(run ends at k | ·) · max( pay_W(j), pay_s(k+1) )
       + Σ_{k=1..N} [ (∏_{i<k} w_i)(1 − w_k) ] · pay_W(k)      # all-wild leading runs
```
`[IDENTITY]`

Total RTP = Σ over lines. Lines are correlated (they share cells) but **expectation is linear
regardless of correlation**, so summing per-line RTP is exact. Hit rate and variance are *not*
linear and require enumeration or simulation.

### 1.3 Full-cycle enumeration is usually feasible — use it

With reel strips of length `L_i`, the number of distinct boards is `∏ L_i`. This is the exact
"cycle" and enumerating it gives RTP, hit rate, variance and the full win distribution with zero
sampling error.

| Configuration | Cycle size | Enumerable? |
|---|---|---|
| 5 reels × 40-symbol strips | 40⁵ = 1.024 × 10⁸ | yes, seconds in Rust |
| 5 reels × 60-symbol strips | 60⁵ = 7.78 × 10⁸ | yes, ~1 min |
| 5 reels × 100-symbol strips | 10¹⁰ | yes with parallelism, ~hours |
| 6 reels × 60-symbol strips | 4.67 × 10¹⁰ | borderline |
| 6 reels × 100-symbol strips | 10¹² | no — sample |

`[DERIVED]`

**Rule: if the cycle is under ~10¹⁰, never Monte Carlo a line game.** Enumerate. You get exact
tail probabilities for free, which is precisely what simulation is worst at.
(`01-volatility-and-distribution-shaping.md` §7 shows that a Monte Carlo run needs 4 × 10⁸ spins
just to pin RTP to ±0.1pp on a high-volatility game — enumeration of 10⁸ boards is *cheaper* and
*exact*.)

### 1.4 Hit rate and variance profile

Hit rate is driven by line count and by low-symbol density on reels 1–3. With `n` lines each
having per-line hit probability `h`, the union is bounded by `n·h` and in practice runs
0.6–0.8 × `n·h` because lines overlap heavily near the centre row. `[ESTIMATE]`

Characteristic profile: **hit rate 20–35%, SD/spin 5–15×.** `[BENCHMARK]` Line games have the
lowest natural variance of any model because the number of scoring opportunities is fixed and
small, and each pays at most one combination.

### 1.5 Tuning levers, ranked

1. **Per-reel strip composition.** The single strongest lever. Load reel 1 with low symbols and
   reels 4–5 with high symbols: 3-of-a-kind rate barely moves, 5-of-a-kind rate collapses.
2. **Wild restriction to reels 2–4.** Cuts the leading-wild path entirely, killing cheap wins
   without touching the paytable.
3. **Paytable steepness** `pay(5)/pay(3)`. Modern high-volatility line games run 20–60×;
   classic games ran 5–15×. `[BENCHMARK]`
4. **Minimum combination length.** Moving royals from pay-at-3 to pay-at-4 is the bluntest and
   most effective hit-rate cut available. See §2.6 for the measured arithmetic.
5. **Line count.** Reducing lines cuts hit rate proportionally but also cuts RTP, so it must be
   paired with a paytable increase — nearly a wash on variance. Weakest lever.

---

## 2. Ways (left-to-right adjacent) — our model, solved exactly

### 2.1 Evaluation algorithm

```
function evaluateWays(board, paytable, WILD, minK):
  total = 0
  for s in paySymbols:
    ways = 1; k = 0
    for reel in 0..N-1:
      c = count(board[reel], x -> x == s or x == WILD)
      if c == 0: break
      ways *= c; k += 1
    if k >= minK:
      total += paytable[s][k] * ways
  return total
```

`ways` is the product of per-reel match counts across the leading connected reels. Multiple
symbols pay simultaneously off the same board — this is the defining feature and the reason ways
games run hot.

**Implementation decision that changes the math:** does a reel that contains only wilds (no
actual `s`) count toward `s`'s run? Almost all shipping games say yes for *substitution* but
require `s` to appear at least once in the run for the win to exist. Stake Engine's `ways.py`
seeds the symbol loop from symbols present on the board, which implies the same. §2.3 gives the
correction term. `[DERIVED]`

Second decision: **multipliers on wilds multiply, they do not add.** Stake Engine's `ways.py`
comment states it explicitly — "multipliers on subsequent reels multiply (not add, like in lines
games)". `[OFFICIAL]` This is a large RTP difference and must match the front end.

### 2.2 Exact closed form for independent weighted cells

Our game does not use reel strips. Every cell is an independent weighted draw. `[MEASURED]`
That makes the whole model solvable in closed form, with no simulation required for the base
game.

Let, per cell:
- `p_s` = P(cell = s) = `weight_s / W`
- `w` = P(cell = WILD)
- `q_s = p_s + w` (probability a cell counts toward `s`)
- `H` = reel height (rows), `N` = number of reels

Because the `H` cells of a reel are iid, the per-reel match count is
`c_i(s) ~ Binomial(H, q_s)`, and reels are independent.

The three quantities that generate everything:

```
a_s  =  E[c_i(s)]                       =  H · q_s               # ways contribution per reel
t_s  =  P(c_i(s) = 0)                   =  (1 − q_s)^H           # truncation probability
r_s  =  P(c_i(s) ≥ 1)                   =  1 − t_s               # reel-connect probability
```
`[IDENTITY]`

The key step: `E[c · 1{c ≥ 1}] = E[c] = a_s`, because the `c = 0` term contributes zero to the
product anyway. So the expected ways of a run that stops at exactly reel `k` factorises:

```
E[ways · 1{run length exactly k}]  =  a_s^k · t_s      for k < N
                                   =  a_s^N            for k = N
```

Therefore, for homogeneous reels:

```
RTP_s  =  t_s · Σ_{k=minK}^{N−1} pay_s(k) · a_s^k   +   pay_s(N) · a_s^N
```
`[IDENTITY]` — exact, no approximation.

Non-homogeneous reels (different weights per reel) generalise directly:

```
RTP_s  =  Σ_{k=minK}^{N−1} pay_s(k) · ( ∏_{i=1..k} a_{s,i} ) · t_{s,k+1}
       +  pay_s(N) · ∏_{i=1..N} a_{s,i}
```

Hit rate per symbol:

```
P(symbol s pays)  =  ∏_{i=1..minK} r_{s,i}   =  r_s^{minK}   (homogeneous)
P(s spans all reels)  =  r_s^N
```
`[IDENTITY]`

### 2.3 The pure-wild correction

If the rule requires at least one real `s` in the run, subtract the all-wild path. Define the
"wild-only ways contribution" of a reel:

```
z_s  =  E[ c_i(s) · 1{no s on reel i} ]  =  H · w · (1 − p_s)^{H−1}
```
`[IDENTITY]` — a given cell is wild (prob `w`) and the other `H−1` cells avoid `s`.

Then replace `a_s^k` with `(a_s^k − z_s^k)` throughout §2.2.

For our game (K, `w = 5/126`, `p_K = 26/126`, `H = 5`):
`z_K = 5 × 0.0396825 × 0.793651⁴ = 0.198413 × 0.396751 = 0.078715`, against `a_K = 1.230159`.
`z³/a³ = 0.000488 / 1.8614 = 0.026%`. `[DERIVED]`

**Rule of thumb: the correction is below 0.1% of RTP whenever `w / q_s < 0.25`. Above that —
sticky-wild features, wild-heavy free spins — you must include it.** `[DERIVED]`

### 2.4 Chain Games solved — the ways-expectation table

Weights: `K 26 · Q 24 · J 22 · CUFFS 16 · WHISKEY 13 · BOSS1 10 · BOSS2 8 · WILD 5 · SCATTER 2`.
Total `W = 126`. `H = 5`, `N = 5`, `minK = 3`. `[MEASURED]`

Coefficients `C_s(k)` such that **base RTP = Σ_s Σ_k pay_s(k) · C_s(k)** — paytable-independent,
so the engineer plugs in his own pays:

| Symbol | w | q = (w+5)/126 | a = 5q | t = (1−q)⁵ | **C(3)** | **C(4)** | **C(5)** |
|---|---|---|---|---|---|---|---|
| K | 26 | 0.246032 | 1.230159 | 0.243646 | 0.453520 | 0.557929 | **2.817069** |
| Q | 24 | 0.230159 | 1.150794 | 0.270390 | 0.411977 | 0.474155 | **2.018054** |
| J | 22 | 0.214286 | 1.071429 | 0.299449 | 0.368307 | 0.394616 | **1.411939** |
| CUFFS | 16 | 0.166667 | 0.833333 | 0.401878 | 0.232565 | 0.193814 | 0.401878 |
| WHISKEY | 13 | 0.142857 | 0.714286 | 0.462661 | 0.168612 | 0.120437 | 0.185934 |
| BOSS1 | 10 | 0.119048 | 0.595238 | 0.530594 | 0.111902 | 0.066608 | 0.074723 |
| BOSS2 | 8 | 0.103175 | 0.515873 | 0.580131 | 0.079639 | 0.041083 | 0.036534 |

`[DERIVED]` — exact, from §2.2.

And the corresponding probabilities:

| Symbol | r = 1 − t | **P(pays) = r³** | **P(5-of-a-kind) = r⁵** | E[ways \| 5-OAK] = a⁵/r⁵ |
|---|---|---|---|---|
| K | 0.756354 | **43.27%** | **24.75%** | 11.38 |
| Q | 0.729610 | **38.84%** | **20.68%** | 9.76 |
| J | 0.700551 | **34.38%** | **16.87%** | 8.37 |
| CUFFS | 0.598122 | 21.40% | 7.66% | 5.25 |
| WHISKEY | 0.537339 | 15.52% | 4.48% | 4.15 |
| BOSS1 | 0.469406 | 10.34% | 2.28% | 3.28 |
| BOSS2 | 0.419869 | 7.40% | 1.30% | 2.80 |

`[DERIVED]`

### 2.5 Validation — the closed form checked against simulation

Before drawing conclusions, the formulas in §2.2 were checked against 5 000 000 simulated spins
of the exact model (5×5, independent weighted cells, min-3, the weights above). Every
coefficient `C_s(k)` and every probability matched within **0.5%**:

| | K | Q | J | CUFFS | WHISKEY | BOSS1 | BOSS2 |
|---|---|---|---|---|---|---|---|
| `C(3)` closed form | 0.4536 | 0.4121 | 0.3683 | 0.2326 | 0.1686 | 0.1119 | 0.0796 |
| `C(3)` simulated | 0.4547 | 0.4111 | 0.3685 | 0.2327 | 0.1692 | 0.1119 | 0.0797 |
| `C(5)` closed form | 2.8171 | 2.0183 | 1.4119 | 0.4019 | 0.1859 | 0.0747 | 0.0365 |
| `C(5)` simulated | 2.8132 | 2.0184 | 1.4130 | 0.4024 | 0.1860 | 0.0744 | 0.0364 |
| `P(pays)` closed form | 0.43268 | 0.38838 | 0.34381 | 0.21398 | 0.15514 | 0.10343 | 0.07401 |
| `P(pays)` simulated | 0.43291 | 0.38833 | 0.34356 | 0.21392 | 0.15532 | 0.10323 | 0.07402 |

`[MEASURED]` — 5 M spins. **The closed form is correct; use it instead of simulating.**

### 2.6 What this proves about our game

**Finding 1 — K alone hits 43.3% of spins.** Not the game. One symbol.

**Finding 2 — the independence approximation is good, and it does not explain our hit rate.**
This corrects a claim made earlier in this document's drafting.

```
P(dead)  ≈  ∏_s (1 − r_s³)  =  0.12553        →  hit rate ≈ 87.45%   [DERIVED]
P(dead)  simulated          =  0.11877        →  hit rate = 88.12%   [MEASURED, 5M spins]
```

The independence product is accurate to **0.7pp**, and it errs by *overstating* dead spins —
the "s pays" events are mildly **negatively** correlated, because symbols compete for the same
25 cells. So correlation is a small effect and it points the wrong way to explain anything.

The consequence is important: **a pure 5×5 ways game on these weights with min-3 has an 88.1%
hit rate, but our game measures 80.03%** `[MEASURED]`. The 8pp gap is *not* a modelling artefact.
Something in `src/math.js` already restricts wins beyond "5×5 ways, min-3" — a minimum-reel
constraint, a per-symbol minimum, or different wild handling. That mechanism must be identified
before any weight is retuned, because every prediction below assumes the plain model.

**Finding 3 — over half of all spins contain a 5-of-a-kind.**

```
P(≥1 five-of-a-kind)  ≈  1 − ∏_s (1 − r_s⁵)  =  57.79%   [DERIVED]
                          simulated          =  58.14%   [MEASURED]
```

The maximum combination the game can produce occurs on **more than one spin in two**. A 5-OAK
therefore *must* pay near-nothing or the RTP explodes — so the headline event of the paytable is
structurally worthless. This is the mechanism behind the measured "95.16% of spins pay ≤ 1×".
It is not a paytable mistake. It is a consequence of `H = 5`, `minK = 3`, and only 7 pay symbols.

**Finding 4 — the levers are not equally strong, and the obvious one barely works.**
All rows below are 3 M-spin simulations of the exact model, not estimates. `[MEASURED]`

| Configuration | hit rate | P(any 5-OAK) | paying combos/spin |
|---|---|---|---|
| **5×5, minK 3, current weights** | **88.18%** | **58.13%** | **1.712** |
| 5×5, minK 4 | 73.47% | 58.09% | 1.143 |
| 5×5, minK 4, royals cut to 13/12/11 + flattened | 72.45% | 56.10% | 1.267 |
| 5×5, minK 4, 9 pay symbols | 58.71% | 40.16% | 0.969 |
| 5×5, minK 5 | 58.12% | 58.12% | 0.780 |
| 5×4, minK 3 | 74.14% | 36.17% | 1.164 |
| 5×4, minK 4 | 53.12% | 36.07% | 0.691 |
| 5×3, minK 3 | 51.42% | 15.98% | 0.662 |
| **5×3, minK 4** | **29.32%** | **16.04%** | **0.331** |
| 5×3, minK 4, 9 pay symbols | 19.14% | 8.48% | 0.231 |
| 5×3, minK 5 | 16.03% | 16.03% | 0.170 |

Three things fall out of this table, and two of them contradict the intuitive plan:

**(a) Cutting royal weights alone does almost nothing.** Dropping K/Q/J from 26/24/22 to
13/12/11 while leaving the rest untouched moved the hit rate from 88.12% to **87.89%** — a
0.2pp change. `[MEASURED]` The reason is a renormalisation trap: total weight fell from 126 to
90, so CUFFS's density *rose* from `21/126 = 0.167` to `21/90 = 0.233` and it simply became the
new hot symbol, `P(CUFFS pays)` going 21.4% → 39.7%. **Weight cuts must be renormalised against
the new total or they relocate the problem instead of solving it.** Cutting the royals *and*
flattening the rest gets to 72.45% — still nowhere near target.

**(b) `minK` is worth about 15pp per step, and it saturates.** 3→4 buys 14.7pp; 4→5 buys another
15.4pp but at minK 5 the game pays *only* full-span combinations, so `hit rate = P(any 5-OAK)`
and the two collapse into the same number. There is nothing beyond minK 5 on a 5-reel game.

**(c) Reel height is the only lever that reaches the target.** On a 5×5 grid, **no combination of
weights and `minK` gets below ~58%** — the floor is `P(any 5-OAK) = 58.1%`, and that quantity is
insensitive to `minK` entirely. Dropping to 5×3 collapses `P(any 5-OAK)` to 16.0% and unlocks
everything else: **5×3 with minK 4 lands at 29.3%**, squarely in the target band from
`01-volatility-and-distribution-shaping.md` §5.1, using the **current weights unchanged**.

The binding constraint on our base game is the grid, not the paytable and not the weights.

### 2.7 Reel height is a superlinear RTP lever

From §2.2, `RTP_s` scales as `a_s^k = (H q_s)^k`. The 5-of-a-kind term scales as **`H⁵`**.

| H | a_K = 5-row basis | a_K⁵ | relative 5-OAK RTP | P(K 5-OAK) = r⁵ |
|---|---|---|---|---|
| 3 | 0.738095 | 0.219 | 0.078 | 6.09% |
| 4 | 0.984127 | 0.923 | 0.328 | 14.20% |
| **5** | **1.230159** | **2.817** | **1.000** | **24.75%** |
| 6 | 1.476190 | 7.010 | 2.488 | 35.55% |
| 7 | 1.722222 | 15.15 | 5.378 | 45.62% |

`[DERIVED]` (q_K = 0.246032 fixed; `r = 1 − (1−q)^H`)

**Going from a 5×5 to a 5×3 ways grid cuts the top-symbol RTP contribution by 92% and the
5-of-a-kind rate by 75%, without touching a single weight.** That is the largest single lever in
the model and it is the one nobody reaches for. It is also the mechanism behind Megaways (§3).

Confirmed by simulation: 5×3 at the current weights gives `P(K 5-OAK) = 6.10%` against the
closed form's 6.09%, and `P(any 5-OAK) = 16.00%` against 15.94%. `[MEASURED]`

The cost is RTP. Cutting `H` from 5 to 3 removes ~92% of the full-span contribution and ~65% of
the 3-of-a-kind contribution, so the paytable must be re-scaled upward by roughly **3–5×** to
hold 95.95%. That is the point — the same RTP now arrives in one third as many, three to five
times larger, wins.

### 2.8 Variance profile

Ways games are mid-variance by construction in the base game: many symbols pay off one board, so
the win is a *sum* of 3–7 roughly-independent terms, and sums concentrate. Characteristic:
**hit rate 25–45%, SD/spin 8–25×** `[BENCHMARK]`. Ours measures SD 17.73× with CV 18.6
`[MEASURED]` — and essentially all of that SD comes from the feature, not the base.

To get a heavy tail out of a ways model you must add a multiplicative layer (multiplier wilds
that multiply across reels, per-spin multiplier growth, or a tumble chain). The ways evaluation
itself cannot produce one.

---

## 3. Megaways — reel-height randomisation

Patented by Big Time Gaming, first shipped in Dragon Born (2016); licensed to third-party
studios. `[OFFICIAL]` Standard configuration: 6 reels, each showing 2–7 symbols, max ways
`7⁶ = 117 649`, min ways `2⁶ = 64`. `[OFFICIAL]`

### 3.1 Evaluation

Identical to §2.1 — it *is* a ways game. The only addition is that `H` is drawn per reel per
spin. Two implementations:

**(A) Explicit height draw.** Per reel, draw `h_i` from a weighted table, then draw `h_i` cells
(from a strip window or independent weights). Simple; the height table is a first-class RTP
parameter.

**(B) Block strips.** The strip carries symbols of variable cell-height (1, 2 or 3 cells tall);
the visible window is fixed and the *count* of distinct symbols varies. This is how the top
horizontal reel in Bonanza-style games and most "tall symbol" implementations work. Harder to
tune because height and symbol identity are coupled. `[ESTIMATE]`

Use (A) unless the art demands tall symbols.

### 3.2 Exact RTP conditional on the height distribution

Let heights `h_1..h_N` be iid from distribution `π` over `{2..7}`, independent of cell contents,
with cells iid at per-cell probability `q_s`. Apply §2.2 conditionally, then take expectation
over heights. Because heights are independent across reels the expectation factorises:

```
Define   A  =  E_π[h]                    # mean reel height
         T_s =  E_π[(1 − q_s)^h]         # mean truncation probability

RTP_s  =  Σ_{k=minK}^{N−1} pay_s(k) · q_s^k · A^k · T_s
       +  pay_s(N) · q_s^N · A^N
```
`[IDENTITY]`

Two consequences that matter:

```
E[ways]      =  E[∏ h_i]  =  A^N               # NOT the headline number
P(max ways)  =  π(7)^N
```

### 3.3 The ways-count distribution

Under **uniform** `π` on `{2..7}` (the naive baseline):

```
A = E[h] = 4.5                    E[h²] = (4+9+16+25+36+49)/6 = 23.16667
E[ways] = 4.5⁶ = 8 303.77
E[ways²] = 23.16667⁶ = 1.5459 × 10⁸
Var(ways) = 1.5459e8 − 8303.77² = 8.564 × 10⁷      SD(ways) = 9 254
CV(ways) = 9254 / 8304 = 1.114
```
`[DERIVED]`

Log-scale (the product of 6 iid factors is close to lognormal):

```
E[ln h]   = (ln2+ln3+ln4+ln5+ln6+ln7)/6 = 1.42085
Var(ln h) = 2.19941 − 1.42085² = 0.18060
ln(ways) ≈ Normal(6 × 1.42085, 6 × 0.18060) = N(8.5251, 1.0836),  SD 1.041

median ways = e^8.5251  =  5 039
p90  ways   = e^(8.5251 + 1.282×1.041) = e^9.859  = 19 100
p99  ways   = e^(8.5251 + 2.326×1.041) = e^10.947 = 56 800
P(ways = 117 649) = (1/6)⁶ = 1 / 46 656
```
`[DERIVED]`

**The advertised 117 649 is 23× the median spin and occurs once in 46 656 spins under uniform
heights.** The number a player actually plays is ~5 000. `[DERIVED]`

Cross-check on the uniform assumption: published commentary on Megaways games puts the long-run
average ways count "somewhere around 5 000 to 15 000" `[BENCHMARK]`. The uniform model predicts
mean 8 304 and median 5 039 — both inside that band, at its lower end. That is consistent with
uniform-or-slightly-short-weighted heights and inconsistent with the 20 000–40 000 figure quoted
elsewhere, which appears to be an error (it would require `A = E[h] ≈ 5.4–5.9`, i.e. heights
concentrated at 6–7, which would also make `P(117 649)` far too common). Treat uniform as the
working baseline until measured. `[ESTIMATE]`

### 3.4 The reel-height table is the cheapest RTP dial in slot design

`RTP` scales as `A^N` for full-span wins — `A⁶` on a 6-reel Megaways. A modest reweighting
toward short reels:

| π | A = E[h] | A⁶ = E[ways] | relative full-span RTP |
|---|---|---|---|
| uniform {2..7} | 4.500 | 8 304 | 1.000 |
| {2:.30, 3:.20, 4:.15, 5:.15, 6:.12, 7:.08} | 3.830 | 3 159 | **0.380** |
| {2:.10, 3:.12, 4:.15, 5:.18, 6:.20, 7:.25} | 4.960 | 14 890 | **1.793** |

`[DERIVED]`

**A 15% change in mean reel height moves the top-symbol RTP contribution by a factor of 2.6.**
No other single table in a slot has that gearing. Corollary: get the height table right *first*,
then tune the paytable; doing it the other way round means re-tuning everything.

This also explains the standard Megaways feature design: **lock all reels to 7 during free
spins.** `A` jumps from 4.5 to 7.0, `E[ways]` from 8 304 to 117 649 — a **14.2× increase in the
full-span RTP contribution** at unchanged paytable. Combined with an unlimited progressive
multiplier, the feature carries essentially all of the game's tail. `[DERIVED]`

### 3.5 Hit rate and variance

The per-symbol connect probability now averages over heights:
`r_s = 1 − E_π[(1 − q_s)^h] = 1 − T_s`, and `P(s pays) = r_s^{minK}`.

Uniform `{2..7}` with `q_s = 0.20`:
```
T_s = (1/6)[0.8² + 0.8³ + 0.8⁴ + 0.8⁵ + 0.8⁶ + 0.8⁷]
    = (1/6)[0.64 + 0.512 + 0.4096 + 0.32768 + 0.262144 + 0.2097152] = 0.393523
r_s = 0.606477      P(pays at minK=3) = 0.2231
```
`[DERIVED]`

That is already 22.3% for one symbol, which is why Megaways games ship with **`minK = 3` but
paytables where 3-of-a-kind on a low symbol pays 0.1–0.2×**, and why almost all of them run a
tumble on top: the base evaluation alone is a hit machine with nothing to give.

Characteristic profile: **hit rate 20–30%, SD/spin 20–60×.** `[BENCHMARK]` The variance comes
from `CV(ways) = 1.11` multiplying into every full-span win, plus tumbles, plus the feature
multiplier — not from the base evaluation.

### 3.6 Tuning levers, ranked

1. **Reel-height distribution `π`** — gearing `A^N`. Nothing else is close.
2. **Per-reel height tables.** Making reel 1 short and reel 6 tall cuts full-span RTP hard while
   leaving the 3-of-a-kind rate untouched — the Megaways analogue of strip loading.
3. **Feature height lock.** Binary, worth ~14× on full-span RTP at 6 reels.
4. **Symbol density `q_s`** — standard ways lever, gearing `q^k`.
5. **`minK`** — Megaways almost always needs 3 for the low symbols to exist at all; raise it and
   the base game goes dead.

---

## 4. Cluster pays — the hard one

### 4.1 Evaluation algorithm

Flood fill on the grid graph. 4-connectivity (orthogonal) is the near-universal standard;
8-connectivity exists but changes the math dramatically (§4.5).

```
function evaluateClusters(grid, W, H, paytable, minSize, WILD):
  wins = []
  visited = {}                                # visited[s] = set of cells, PER SYMBOL

  for cell p in grid:
    s = grid[p]
    if s == WILD: continue                    # never seed from a wild
    if p in visited[s]: continue

    # BFS / flood fill
    C = {}; queue = [p]
    while queue not empty:
      x = pop(queue)
      if x in C: continue
      C.add(x)
      for n in neighbours4(x, W, H):
        if n in C: continue
        if grid[n] == s or grid[n] == WILD:
          queue.push(n)

    for x in C:
      if grid[x] != WILD: visited[s].add(x)   # do NOT mark wilds visited

    if |C| >= minSize[s]:
      wins.append((s, C, paytable[s][clamp(|C|)]))

  return wins
```

Two rules that are load-bearing and that engineers get wrong:

- **A wild belongs to every cluster it touches.** It is not consumed by the first one found.
  Hence `visited` is per-symbol and wilds are never marked. Stake Engine's `cluster.py` does
  exactly this: it seeds only on non-wild symbols and expands through wilds. `[OFFICIAL]`
- **A cell can pay twice** if it is a wild adjacent to two different symbols' clusters. This is
  intended and it is a real RTP contributor at high wild density. If your spec says otherwise,
  the flood fill must consume wilds and the analytic model in §4.3 no longer applies.

Payout is a function of cluster size, usually a step table with a terminal "N+" band:
`{(5,6):0.5, (7,8):1.5, (9,11):5, (12,14):20, (15,49):100}`.

### 4.2 There is no closed form. Say so and mean it.

The cluster-size distribution on a finite grid of iid cells is the **finite-lattice site
percolation cluster-size distribution**. No closed form exists for general `p` and general grid
size. This is not a gap in slot literature — it is an open problem in statistical mechanics.
What *does* exist:

- exact enumeration by lattice-animal placement, valid up to moderate cluster size (§4.3);
- an exact transfer-matrix DP over columns for threshold questions (§4.4);
- asymptotic percolation theory, which gives the design intuition and the critical constants
  (§4.5);
- Monte Carlo for everything else (§4.6).

### 4.3 Exact analytic method: lattice-animal placement enumeration

This gives the **exact** expected number of clusters of each size, on the real finite grid, with
correct boundary handling. Most people do not know it exists.

A cluster of size `s` occupies a *fixed polyomino* (lattice animal) `P`. For a placement of `P`
inside the grid, the cluster is exactly `P` iff every cell of `P` carries the symbol (or a wild)
and every in-grid neighbour of `P` does not. Therefore:

```
E[ # clusters of size s ]  =  Σ_{fixed animals A of size s}  Σ_{placements P of A in grid}
                                 q^s · (1 − q)^{ |∂P ∩ grid| }
```
`[IDENTITY]` — where `∂P` is the set of cells orthogonally adjacent to `P` but not in `P`, and
`q` is the per-cell probability of "symbol or wild".

Fixed-polyomino counts `A_s`: 1, 2, 6, 19, 63, 216, 760, 2725, 9910, 36446, 135268 for
`s = 1..11`. `[OFFICIAL]` (OEIS A001168.) Placements per animal ≤ `W·H`. On a 7×7 grid the
enumeration through `s = 10` is ~1.8 M animal-placements — **milliseconds**.

**Worked example — singletons on a 7×7 grid at `q = 0.20`.** By cell degree:
4 corners (degree 2), 20 edge cells (degree 3), 25 interior cells (degree 4).
```
E[#size-1] = q·[ 4(1−q)² + 20(1−q)³ + 25(1−q)⁴ ]
           = 0.2·[ 4(0.64) + 20(0.512) + 25(0.4096) ]
           = 0.2·[ 2.56 + 10.24 + 10.24 ]  =  0.2 × 23.04  =  4.608
```
Dominoes, same grid, by boundary size (20 placements with 6 in-grid boundary cells, 10 with 5,
8 with 4, 4 with 3 — per orientation, two orientations):
```
E[#size-2] = 2q²·[ 20(1−q)⁶ + 10(1−q)⁵ + 8(1−q)⁴ + 4(1−q)³ ]
           = 0.08·[ 5.24288 + 3.2768 + 3.2768 + 2.048 ]  =  1.107558
```
`[DERIVED]` — both verified against the enumerator in §4.3b to 6 decimal places.

Total occupied cells = `49 × 0.20 = 9.80`. So **47% of all occurrences of the symbol are isolated
singletons** — dead cells that can never pay. That ratio is the number to watch when setting
densities.

### 4.3b The exact table, computed

The enumeration above was implemented (connected-subset growth over the 7×7 grid, each subset
counted once via its minimum-index cell) and run to size 14. Connected-subset counts of the 7×7
grid, as a correctness check on the enumerator: 49, 84, 214, 572, 1 603, 4 628, 13 616, 40 401,
119 932, 353 790, 1 031 180, 2 955 643, 8 299 072, 22 753 300 for sizes 1–14. `[DERIVED]`

**Exact `E[#clusters of size s]` on a 7×7 grid, 4-connectivity:**

| s | q=0.10 | q=0.15 | q=0.20 | q=0.25 | q=0.30 | q=0.35 |
|---|---|---|---|---|---|---|
| 1 | 3.422250 | 4.233398 | 4.608000 | 4.649414 | 4.446750 | 4.075805 |
| 2 | 0.493970 | 0.837567 | 1.107558 | 1.268921 | 1.318766 | 1.272829 |
| 3 | 0.111854 | 0.267565 | 0.442945 | 0.594562 | 0.693709 | 0.729355 |
| 4 | 0.026559 | 0.089567 | 0.185453 | 0.291292 | 0.380976 | 0.435540 |
| 5 | 0.006635 | 0.031599 | 0.081958 | 0.150846 | 0.221411 | 0.275478 |
| 6 | 0.001714 | 0.011547 | 0.037592 | 0.081256 | 0.134189 | 0.182238 |
| 7 | 0.000453 | 0.004323 | 0.017697 | 0.044997 | 0.083724 | 0.124256 |
| 8 | 0.000121 | 0.001644 | 0.008477 | 0.025406 | 0.053368 | 0.086727 |
| 9 | 0.000033 | 0.000630 | 0.004104 | 0.014531 | 0.034533 | 0.061568 |
| 10 | 0.000009 | 0.000242 | 0.001998 | 0.008380 | 0.022595 | 0.044309 |
| **≥5** | **0.008967** | **0.050131** | **0.153606** | **0.335605** | **0.585250** | **0.860123** |
| **≥6** | 0.002332 | 0.018532 | 0.071648 | 0.184759 | 0.363839 | 0.584644 |
| **≥8** | 0.000166 | 0.002662 | 0.016359 | 0.058506 | 0.145926 | — |

`[DERIVED]` — exact, by enumeration.

**The conservation identity checks out.** At `q = 0.10`, `Σ s·E[#_s]` over `s ≤ 14` = 4.90000
against `49q = 4.9000`, residual `< 10⁻⁶`. At `q = 0.20`: 9.7985 against 9.8000, residual
0.00146 — i.e. **0.015% of occupied cells sit in clusters larger than 14** at that density. At
`q = 0.35` the residual is 0.5299 of 17.15, or 3.1%. Use the residual as the exact measure of how
much the enumeration is missing; when it is small, the enumeration *is* the answer. `[DERIVED]`

**How well does `E[#≥m]` approximate `P(at least one cluster ≥ m)`?** They differ because a grid
can hold two qualifying clusters. Checked against 10⁷ Monte Carlo grids per cell:

| q | `P(∃ ≥5)` MC | `E[#≥5]` exact | ratio | `P(∃ ≥8)` MC | `E[#≥8]` exact | ratio |
|---|---|---|---|---|---|---|
| 0.10 | 0.008941 | 0.008967 | 0.997 | 0.000166 | 0.000166 | 0.998 |
| 0.15 | 0.049636 | 0.050131 | 0.990 | 0.002655 | 0.002662 | 0.998 |
| 0.20 | 0.148440 | 0.153606 | 0.966 | 0.016426 | 0.016359 | 1.004 |
| 0.25 | 0.310549 | 0.335605 | 0.925 | 0.059231 | 0.058506 | 1.012 |
| 0.30 | 0.509965 | 0.585250 | 0.871 | 0.151019 | 0.145926 | 1.035 |

`[MEASURED]` — 10⁷ grids each.

**Rule: `E[#≥m]` is within 1% of the true hit probability for `q ≤ 0.15`, within 4% at `q ≤ 0.20`,
and degrades to 13% by `q = 0.30`.** Since shipping cluster games operate at `q = 0.10–0.25`
(§4.5), the exact expectation is a usable substitute for the hit probability across the whole
practical range, and it is *free* where Monte Carlo costs 10⁷ grids.

**The conservation identity that closes the tail.** Cell count is conserved:

```
Σ_{s≥1}  s · E[#clusters of size s]  =  W · H · q
```
`[IDENTITY]`

So once you have enumerated exactly up to `s = S`:

```
Σ_{s>S} s · E[#_s]  =  W·H·q  −  Σ_{s≤S} s · E[#_s]
```

If the paytable's terminal band is flat per cell above `S` (a "per-symbol" pay, common in
cluster games) this makes the tail contribution **exactly** computable. If the terminal band is
a flat amount rather than per-cell, it bounds it:
`E[#_{s>S}] ≤ (1/(S+1)) Σ_{s>S} s E[#_s]`, giving a hard upper bound on the tail RTP.
`[DERIVED]`

### 4.4 Exact threshold questions: column transfer-matrix DP

For "does a cluster of size ≥ m exist" — which is what `minSize` actually asks — build a DP that
sweeps column by column. State:

```
( occupancy bitmask of the current column          : 2^H
, connectivity partition of the occupied cells     : Bell(H) at most
, running size of each open component, capped at m : (m+1)^H worst case
, flag: has a component already reached m          : 2 )
```

Transition: for each of the `2^H` occupancy patterns of the next column, weight
`q^{ones} (1−q)^{zeros}`, merge components through horizontal adjacency, close components that
have no cell in the new column (record their final size), cap sizes at `m`.

For `H = 7`, `m = 5`: `2⁷ × Bell(7)=877 × 6⁷` is far too large naively, but the reachable state
space after canonicalising partitions and capping sizes is in the low millions and the DP runs
in under a second. `[ESTIMATE]` This is the standard technique for exact polyomino/percolation
counting on strips and it transfers directly.

**Use the DP for `P(hit)` and the animal enumeration for `E[win]`. Use Monte Carlo only for the
joint distribution and the tumble chain.**

### 4.5 Percolation theory is the design intuition — use the real constants

Site percolation on the square lattice:

| Connectivity | Critical density `p_c` | Source |
|---|---|---|
| 4-neighbour (orthogonal) | **0.59274602(4)** | `[OFFICIAL]` high-precision Monte Carlo; no exact solution exists |
| 8-neighbour (with diagonals) | **0.40725398** | `[DERIVED]` see below |

The 8-connectivity value is not an independent measurement. The 8-connected square lattice is
the **matching lattice** of the 4-connected square lattice, and for a planar lattice and its
matching pair the Sykes–Essam relation gives `p_c(L) + p_c(L*) = 1` exactly. Hence

```
p_c(8-connectivity)  =  1 − 0.59274602  =  0.40725398
```
`[DERIVED]` — exact given the 4-connectivity value, to the same precision.

(Contrast with *bond* percolation on the square lattice, which is self-dual and therefore has the
exactly-known `p_c = 1/2`. `[OFFICIAL]` Site percolation has no closed form — which is the same
reason cluster-size distributions do not.)

Fisher exponent at criticality (2D): `τ = 187/91 ≈ 2.0549` `[OFFICIAL]`, giving
`n_s ∼ s^{−τ}` — a power law.

What this means for a slot designer:

- **Below `p_c`**, cluster sizes decay **exponentially**: `n_s ∼ e^{−s/ξ}`. Big clusters are
  effectively impossible and the game lives entirely on the minimum cluster size.
- **Near `p_c`**, cluster sizes follow a **power law** — genuinely heavy tail, huge wins
  reachable, RTP wildly sensitive to density.
- **Above `p_c`**, a spanning cluster appears with high probability. The whole grid pays every
  spin. Unplayable.

Every shipping cluster game runs **subcritical**, typically at `q_s = 0.10–0.25` against
`p_c = 0.593`. `[ESTIMATE]` The distance to `p_c` is the volatility dial:

| `q_s` | `q_s / p_c` | regime | cluster-size character |
|---|---|---|---|
| 0.10 | 0.17 | deep subcritical | almost all clusters size 1–3 |
| 0.20 | 0.34 | subcritical | tail decays fast; min-size 5 is rare |
| 0.30 | 0.51 | subcritical | tail starting to fatten |
| 0.40 | 0.67 | approaching | large clusters materially likely |
| 0.50 | 0.84 | near-critical | power-law-ish; RTP unstable to ±0.01 in q |
| 0.593 | 1.00 | critical | spanning clusters, unshippable |

`[DERIVED]` from percolation theory + `[ESTIMATE]` on the labels.

**Design consequence: a cluster game cannot get its tail from the base drop.** At any density
low enough to be subcritical, big clusters are exponentially suppressed. The tail must come from
tumbles (§8) or from multipliers. This is why *every* commercially significant cluster game is a
tumble game.

**Switching to 8-connectivity moves `p_c` from 0.5927 to 0.4073** — a 31% reduction in the
density needed for the same clustering behaviour. At a fixed `q_s = 0.20` that changes `q/p_c`
from 0.34 to 0.49, materially fattening the cluster-size tail without touching a weight. It is a
free volatility lever and it is under-used. `[DERIVED]`

Reference configurations actually shipping — all 4-connectivity, all min-5:

| Game | Studio | Grid | Min cluster | Adjacency | RTP | Max win |
|---|---|---|---|---|---|---|
| Reactoonz | Play'n GO (2017) | 7×7 | 5 | horizontal + vertical | — | — |
| Sugar Rush | Pragmatic Play | 7×7 | 5 | horizontal + vertical | 96.50% | 5 000× |
| Aloha! Cluster Pays | NetEnt (2016) | — | — | horizontal + vertical | — | — |

`[BENCHMARK]` **7×7 with min-5 and 4-connectivity is the de facto standard.** The tables in §4.3b
are computed for exactly that configuration, so they are directly usable.

### 4.6 Monte Carlo, done properly

For anything the DP and the animal enumeration do not cover:

```
draw grid (iid cells)  →  flood fill  →  record per-symbol cluster sizes
```

Sample-size guidance, from `SE = SD/√n`:
- cluster-size histogram to ±1% relative on bins with `P ≥ 10⁻³`: **10⁷ grids**
- `P(cluster ≥ 15)` at a true value near `10⁻⁵`: needs `≈ 10⁸` grids for 10% relative error, or
  use the DP.
- full tumble-chain RTP to ±0.1pp at SD 30×: `(30/0.001)² = 9 × 10⁸` chains. Decompose instead
  (§8.5).
`[DERIVED]`

Variance reduction that actually works here: **condition on the occupancy pattern of the target
symbol only.** For a single symbol the grid reduces to a binary field, so you can enumerate by
occupancy count `n ~ Binomial(WH, q)` and sample uniformly among the `C(WH, n)` arrangements,
which shrinks the effective state space and lets you importance-sample high `n`. `[DERIVED]`

### 4.7 Full-game hit rate, measured — and the wild-density trap

The per-symbol numbers above are the building blocks; the game hit rate is the union across
symbols. Simulated, 10⁷ spins each, 7×7 grid, min cluster 5, 4-connectivity: `[MEASURED]`

| Configuration | weights | per-symbol `P(≥5)` | **hit rate** | paying clusters/spin |
|---|---|---|---|---|
| 7 pay symbols **+ wild(4)** | 12·12·12·10·10·8·8 + W4 (tot 76) | 17.8/17.7/17.8/11.0/11.0/6.1/6.1 % | **59.83%** | 0.874 |
| 7 pay symbols, **no wild** | 12·12·12·10·10·8·8 (tot 72) | 7.5/7.5/7.5/3.6/3.6/1.4/1.4 % | **29.55%** | 0.327 |
| 6 pay symbols + wild(4) | 16·14·12·10·8·6 + W4 (tot 70) | 45.2/33.8/23.4/14.8/8.4/4.0 % | **79.58%** | 1.296 |

Two findings worth more than the table:

**A wild at 5.3% density doubles the hit rate.** Adding a single wild at weight 4 out of 76 takes
the game from 29.55% to 59.83% — a **2.02× multiplier on hit rate from a 5.3% cell density**.
`[MEASURED]` The mechanism is that the wild enters `q_s` for *every* symbol at once, so its
effect compounds across the union, and because `P(≥5)` is steeply convex in `q` near these
densities, a small `q` bump produces a large probability bump. For K-equivalent symbols,
`q` goes 0.167 → 0.211 (+27%) and `P(≥5)` goes 7.5% → 17.8% (**+136%**).

**Wild density in a cluster game is a stronger lever than any pay-symbol weight, and it is the
one most likely to be set by art direction rather than math.** Budget it first.

**Fewer symbol types is the same trap as in ways.** Six symbols instead of seven pushes the hit
rate to 79.58% — the identical mechanism that gives our 5×5 ways game an 88% hit rate (§2.6).
Across both models the governing quantity is per-symbol density, and symbol count is the
cheapest way to control it.

### 4.8 Variance and levers

Characteristic profile before tumbles: **hit rate 25–40%, SD/spin 15–60×** `[BENCHMARK]`. The
"no wild" row above lands at 29.55%, in that band; the wild-bearing rows do not, which is why
real cluster games pair a wild with a higher min-size or a lower symbol density.

Levers, ranked:
1. **`q_s / p_c`** — the density relative to the percolation threshold. Everything else is
   second order. Wild density enters here for every symbol simultaneously.
2. **`minSize`** — sits on the exponential part of the size distribution, so it is extremely
   sharp. Moving min-5 to min-6 on a subcritical grid typically halves the hit rate.
   `[ESTIMATE]`
3. **Connectivity (4 vs 8)** — worth a 31% shift in effective threshold.
4. **Pay-curve convexity** — `pay(s)` growing faster than linearly in `s` is the only way the
   base game produces a tail; growing slower than linearly makes the game a grinder.
5. **Grid size** — a 7×7 has 49 cells against a 6×6's 36; large clusters need room. Bigger grid
   = fatter tail at equal density. `[DERIVED]`
6. **Wild density** — enters `q_s` for *every* symbol simultaneously, so it moves all densities
   toward `p_c` at once. Powerful and easy to overshoot.

---

## 5. Scatter-pays / pay-anywhere — the analytically trivial one

Pragmatic's Sweet Bonanza / Gates of Olympus family. Position is irrelevant; only the count of
each symbol on the grid matters.

### 5.1 Evaluation

```
function evaluateScatterPays(grid, paytable, minCount, WILD):
  total = 0
  for s in paySymbols:
    n = count(grid, x -> x == s or x == WILD)
    if n >= minCount[s]:
      total += rangeLookup(paytable[s], n)
  return total
```

Paytables are **range tables**, not per-count tables:
`{ (8,9): 2.0, (10,11): 5.0, (12,30): 25.0 }`. Stake Engine exposes this as
`convert_range_table()` with keys `((min,max), symbolName)`. `[OFFICIAL]`

### 5.2 Exact closed form — binomial, and that is the whole story

With `M = W·H` independent cells and per-cell probability `q_s`:

```
count_s  ~  Binomial(M, q_s)

P(count = n)  =  C(M,n) · q_s^n · (1 − q_s)^{M−n}

RTP_s  =  Σ_{n=minCount}^{M}  C(M,n) q_s^n (1−q_s)^{M−n} · pay_s(n)

P(s pays)  =  1 − Σ_{n<minCount} C(M,n) q_s^n (1−q_s)^{M−n}
```
`[IDENTITY]`

**No simulation is needed for a single drop, ever.** This is the model's defining advantage and
the reason it dominates the modern high-volatility catalogue: you can retune the paytable and
read the exact new RTP instantly.

### 5.3 Worked example — 6×5 grid, min 8, `q = 0.12`

`M = 30`. Recurrence `P(n) = P(n−1) · (M−n+1)/n · q/(1−q)`, with `q/(1−q) = 0.1363636` and
`P(0) = 0.88³⁰ = 0.021600`:

| n | P(n) | | n | P(n) |
|---|---|---|---|---|
| 0 | 0.021600 | | 8 | **0.015115** |
| 1 | 0.088364 | | 9 | **0.005038** |
| 2 | 0.174717 | | 10 | **0.001443** |
| 3 | 0.222368 | | 11 | **0.000358** |
| 4 | 0.204680 | | 12 | **0.0000773** |
| 5 | 0.145136 | | 13 | 0.0000146 |
| 6 | 0.082463 | | 14 | 0.0000024 |
| 7 | 0.038554 | | | |

```
P(count ≥ 8)  =  1 − 0.977882  =  2.212%
P(8–9)  = 0.020153      P(10–11) = 0.001801      P(12+) = 0.0000945
```
`[DERIVED]`

With `pay(8–9) = 2×, pay(10–11) = 5×, pay(12+) = 25×`:
```
RTP_s = 0.020153×2 + 0.001801×5 + 0.0000945×25
      = 0.040306 + 0.009005 + 0.002363  =  5.17%
```
`[DERIVED]`

Note the shape: the 8–9 band carries 78% of the symbol's RTP but the 12+ band carries 4.6% at
1/230th the frequency. **The range-table step sizes are the volatility dial and they are exact
and independent** — you can move RTP between bands without touching a weight and without a
simulation. No other pay model gives you that.

### 5.4 Why scatter-pays is structurally high-variance

`P(pays)` is a **binomial upper-tail probability**, which decays roughly like
`exp(−M·D(n/M ‖ q))` — much faster than the polynomial decay of ways/lines. The hit rate is
therefore naturally low and the pays naturally large, at the same RTP.

Compare against ways at matched density on the same 25-cell 5×5 grid, `q = 0.15`:

| Model | Rule | P(one symbol pays) | 
|---|---|---|
| Ways, min-3, H=5 | `r³` with `r = 1 − 0.85⁵ = 0.55629` | **17.21%** |
| Scatter-pays, min-8 | `P(Bin(25, 0.15) ≥ 8)` | **2.54%** |

`[DERIVED]` (Binomial(25,0.15): `P(0)=0.85²⁵=0.017198`, cumulative to 7 = 0.974563.)

A **6.8× difference in per-symbol hit rate at identical density, purely from the evaluation
rule.** `[DERIVED]`

The union across all seven symbols depends on the actual weight spread, so it was simulated
rather than assumed. Applying **our real Chain Games weights unchanged** to the same 5×5 grid,
3 M spins per row: `[MEASURED]`

| Rule on our 5×5 grid, our weights | hit rate | paying combos/spin |
|---|---|---|
| Ways, minK 3 (**current**) | **88.18%** | 1.712 |
| Scatter-pays, min 6 | 95.98% | 2.059 |
| Scatter-pays, min 7 | 80.40% | 1.247 |
| Scatter-pays, min 8 | 54.78% | 0.679 |
| **Scatter-pays, min 9** | **30.12%** | **0.330** |
| Scatter-pays, min 10 | 13.75% | 0.142 |
| Scatter-pays, min 8, 9 pay symbols | 23.47% | 0.303 |

**Correction to an earlier estimate in this document:** the ways-vs-scatter comparison was first
written using a flat `q = 0.15` for every symbol, which predicted a ~16% union for scatter-pays
at min-8. Our real weights are far more skewed (`q` runs 0.143 to 0.246), and the measured
figure at min-8 is **54.78%**. The rule change is still worth 33–58pp of hit rate, but it needs
`minCount = 9`, not 8, to reach the target band on our weights. Skewed weights push the whole
ladder up by roughly one step.

Characteristic profile: **hit rate 10–25% before tumbles, SD/spin 20–80×.** `[BENCHMARK]`

### 5.5 Levers

1. **`minCount`** — sits on the binomial tail, so it is the sharpest lever in any pay model.
   Measured on our own weights and grid, each `+1` costs roughly a third to a half of the
   remaining hit rate: `[MEASURED]`

   | minCount | 6 | 7 | 8 | 9 | 10 |
   |---|---|---|---|---|---|
   | hit rate | 95.98% | 80.40% | 54.78% | 30.12% | 13.75% |
   | × previous | — | 0.838 | 0.681 | 0.550 | 0.456 |

   **Four integers span 96% to 14%.** No other single parameter in any pay model in this
   document has that range. Analytically, on the 6×5 `q = 0.12` example, min 8 → 9 takes
   `P(pays)` from 2.212% to 0.694%, a 68% cut. `[DERIVED]`
2. **Grid size `M`** — `P(≥k)` at fixed `q` rises steeply in `M`. Measured on our weights,
   5×5 → 6×5 at min-8 takes the hit rate from 54.78% to **83.96%**; at min-10, from 13.75% to
   38.27%. **A 20% increase in cells is worth roughly two steps of `minCount`.** `[MEASURED]`
3. **Range-table band boundaries and step sizes** — exact RTP reallocation, no re-simulation.
4. **Symbol count** — 7 → 9 pay symbols at min-8 takes 54.78% → 23.47%. `[MEASURED]`
5. **Per-cell density `q_s`** and **wild density** — standard; wild raises every `q_s` at once.

---

## 6. All-pays / both-ways

"Win both ways": combinations count from the leftmost reel **and** from the rightmost reel.
Distinct from "all-pays" used loosely to mean scatter-pays — check the spec.

### 6.1 Evaluation

Run §2.1 twice, once on the board and once on the reel-reversed board, and sum. A run that spans
**all** reels must be counted once, not twice.

```
function evaluateBothWays(board, paytable, WILD, minK):
  L = evaluateWays(board, ...)
  R = evaluateWays(reverse(board), ...)
  F = fullSpanComponent(board, ...)       # the pay(N)·ways terms
  return L + R − F
```

### 6.2 Analytic

For homogeneous reels, right-to-left has the same distribution as left-to-right, so:

```
RTP_both  =  2 · t_s · Σ_{k=minK}^{N−1} pay_s(k) a_s^k   +   pay_s(N) a_s^N
```
`[IDENTITY]` — the full-span term is **not** doubled.

Hit rate per symbol, exactly (the two events overlap only when the symbol spans everything from
reel `N−minK+1` leftward and reel `minK−1` rightward; for `N=5, minK=3` the intersection is the
full span):

```
P(s pays either direction)  =  2 r_s^{minK}  −  r_s^{2·minK − N}
```
For `N = 5, minK = 3`: `2r³ − r⁵`. `[DERIVED]`

### 6.3 Applied to our weights — why both-ways is disqualified

| Symbol | `r` | one-way `r³` | **both-ways `2r³ − r⁵`** |
|---|---|---|---|
| K | 0.756354 | 43.27% | **61.79%** |
| Q | 0.729610 | 38.84% | **57.01%** |
| J | 0.700551 | 34.38% | **51.89%** |
| CUFFS | 0.598122 | 21.40% | **35.14%** |
| WHISKEY | 0.537339 | 15.52% | **26.55%** |

`[DERIVED]`

Adding BOSS1 (18.41%) and BOSS2 (13.50%), the independence union across all seven symbols is

```
∏(1 − h_s) = 0.382141 × 0.429962 × 0.481115 × 0.648590 × 0.734472 × 0.815930 × 0.865005
           = 0.026579   →   hit rate ≈ 97.3%
```
`[DERIVED]`

**Both-ways is a hit-rate inflator and is structurally incompatible with a high-volatility
design unless `minK ≥ 4`.** At `minK = 4, N = 5` the formula becomes `2r⁴ − r³·r⁴/…` — in
practice recompute directly, but the union drops to the 55–65% range. `[ESTIMATE]`

Characteristic profile: **hit rate 40–65%, SD/spin 5–12×.** `[BENCHMARK]` It is a
low-volatility mechanic that reads as generous. Correct use: a low-volatility product, or a
feature modifier that turns on for a few spins.

---

## 7. InfiniReels

ReelPlay's Infinity Reels™ mechanic (El Dorado Infinity Reels, 2019; Cygnus family). `[OFFICIAL]`
Start with 3 reels. Every time a newly revealed reel extends the current winning combination,
another reel is added and a multiplier increments. Unbounded in principle.

### 7.1 Evaluation

```
function spinInfini(paytable, WILD):
  reels = [draw(), draw(), draw()]
  s = connectingSymbol(reels)               # symbol present on all 3, wilds substitute
  if s == none: return 0

  n = 0                                     # extra reels beyond the third
  while true:
    next = draw()
    if not contains(next, s or WILD): break
    reels.push(next); n += 1

  ways = ∏ count(reel, s or WILD)
  return paytable[s][3 + n] * ways * multiplier(n)
```

`multiplier(n)` is typically `n + 1` (one increment per added reel).

### 7.2 The tail is a Pareto power law — derive it, do not simulate it

Let `p` = P(a newly drawn reel contains the connecting symbol or a wild). Then the number of
extra reels is geometric:

```
P(n extra reels)  =  p^n (1 − p)
```
`[IDENTITY]`

Let `g` = the multiplicative growth in win per added reel — the product of the paytable step,
the ways factor from the new reel, and the multiplier increment:

```
g  =  [pay(4)/pay(3)]  ×  E[count | ≥1]  ×  [mult(n+1)/mult(n)]
```

Win at depth `n` is `W_n ≈ W_0 · g^n`. Substituting `n = log_g(w/W_0)`:

```
P(W > w)  =  p^{log_g(w/W_0)}  =  (w/W_0)^{ln p / ln g}   =   (w/W_0)^{−α}

α  =  ln(1/p) / ln(g)
```
`[IDENTITY]`

**This is an exact Pareto tail.** It is the only pay model that produces one by construction,
and it is why Infinity Reels games advertise five-figure max wins.

The convergence conditions are hard design constraints:

| Condition | Consequence |
|---|---|
| `α > 1` ⟺ `p·g < 1` | **E[win] is finite.** Violate it and RTP is undefined. |
| `α > 2` ⟺ `p·g² < 1` | **Var(win) is finite.** Violate it and simulated RTP never converges. |
| `α ≤ 2` | Max-win cap is **mathematically mandatory**, not a product choice. |

`[IDENTITY]`

### 7.3 Worked example

Take `p = 0.35` (connecting symbol appears on a freshly drawn reel) and per-reel growth
`g = 2.2` (paytable step 1.6 × mean ways factor 1.25 × multiplier step 1.1):

```
α = ln(1/0.35) / ln(2.2) = 1.049822 / 0.788457 = 1.3315
p·g  = 0.770  < 1  →  mean finite
p·g² = 1.694  > 1  →  variance INFINITE
```
`[DERIVED]`

With a cap at `C` and a base scale `W_0`, the fraction of the uncapped mean sitting above level
`L` is `(L/W_0)^{1−α}`:

```
L/W_0 = 100:   100^{−0.3315} = 0.2175   →  21.8% of E[win] lies above 100·W_0
L/W_0 = 1000:  1000^{−0.3315} = 0.1017  →  10.2% above 1000·W_0
L/W_0 = 10000: 10000^{−0.3315} = 0.0473 →  4.7% above 10000·W_0
```
`[DERIVED]`

**Nearly a fifth of the RTP sits above 100× the typical win.** That is the opposite of our
measured profile (75.19% of spins in the 0–1× band carrying 13.95% of RTP `[MEASURED]`), and it
is what a genuinely tail-weighted game looks like numerically.

Capping at `C` removes `(C/W_0)^{1−α}` of the mean, which must be added back into the body or
the RTP misses. Budget it explicitly.

### 7.4 Levers

1. **`p`** — the connect probability of the drawn reel. `α` is logarithmic in it, so small
   changes in `p` move the tail exponent a lot. The dominant lever.
2. **`g`** — paytable step per reel. Raising `g` *lowers* `α` (fatter tail) but pushes toward
   infinite variance.
3. **Multiplier growth rule.** Linear (`n+1`) is standard. Making it multiplicative raises `g`
   and can push `α` below 1 — never do this without checking `p·g < 1`.
4. **Cap.** Sets where the Pareto is truncated and therefore how much RTP the tail is allowed.

Characteristic profile: **hit rate 15–30%, SD/spin 50–500× and frequently unbounded before the
cap.** `[ESTIMATE]`

---

## 8. Tumble / cascade

A modifier, not a pay model. It composes with any of §1–§7 and it changes the variance more than
anything else in the list.

### 8.1 The recursion

```
function tumbleSpin():
  board = drawInitial()                     # initial-drop weight set
  total = 0
  n = 0                                     # tumble index
  while true:
    wins = evaluate(board)                  # §1–§7 evaluation
    if wins is empty: break
    total += sum(wins) * m(n)               # per-tumble multiplier
    board = removeAndRefill(board, wins, n) # REFILL weight set, possibly depth-dependent
    n += 1
    if n >= maxTumbles: break               # hard stop, always have one
  return total
```

Refill has two variants and they are not equivalent:

- **Gravity refill.** Winning cells are removed; symbols above fall down; new symbols enter at
  the top of each column. Survivors keep their relative order. Column-local.
- **Full re-random of removed cells.** Every removed cell is redrawn independently in place.
  Simpler, and the only variant for which the analytic approximations below are close.

Gravity refill preserves vertical adjacency among survivors, which materially raises the
continue probability in cluster games. If your spec says gravity, do not model it as
re-randomisation. `[DERIVED]`

### 8.2 Expected total win over a chain

Define, per tumble index `n`:
- `c_n` = P(the board at index `n` produces at least one win)
- `W_n` = E[win at index `n` | a win occurs at index `n`]
- `m_n` = the multiplier applied at index `n`

Then, exactly:

```
E[total]  =  Σ_{n≥0}  ( ∏_{j<n} c_j ) · c_n · W_n · m_n
```
`[IDENTITY]`

`c_n` and `W_n` are cheap to instrument in simulation and they are the right tuning surface —
they tell you *which tumble depth* is spending your RTP. **Every tumble game should ship a
per-depth table:**

| depth n | reach P = ∏_{j<n} c_j | c_n | W_n | m_n | RTP contribution |
|---|---|---|---|---|---|

If (and only if) the refilled board were an iid draw with a constant continue probability `c`,
this collapses to the familiar geometric result:

```
E[total]  =  W · Σ_{n≥0} c^n m_n
E[chain length]  =  1 / (1 − c)          with constant m:  E[total] = W / (1 − c)
```
`[DERIVED]`

**Sensitivity — why `c` is the most dangerous number in the game:**
```
d(RTP)/dc  =  W / (1 − c)²
```
At `W = 0.10` and `c = 0.40`: `0.10 / 0.36 = 0.278`. A **0.01 error in `c` moves RTP by
0.28pp.** At `c = 0.60` the same error moves it by **0.63pp**. `[DERIVED]` No weight in the game
has that gearing. It is why refill weights must be a separately certified table.

### 8.3 Why the analytic version is only an approximation

Three dependencies break it, all in the same direction (they make real tumble games heavier than
the geometric model):

1. **Survivor conditioning.** The cells that survive a tumble are conditioned on *not* having
   formed a win. In a scatter-pays game the survivors carry fewer than `minCount` of every
   symbol by construction. In a cluster game the survivors are anti-clustered. The post-tumble
   board is therefore **not** an iid draw and `c_1 ≠ c_0`, always.
2. **Depletion.** After an 8-of-a-kind scatter-pays win is removed, the board has *zero* of that
   symbol among survivors. The next win of that symbol requires `minCount` fresh cells among the
   `8` refilled plus whatever the other symbols left — a structurally different and much smaller
   probability than the initial drop.
3. **Positive dependence between win size and chain length.** A big win removes many cells,
   which means more refilled cells, which means a higher chance of the next win. `X_n` and `N`
   are positively correlated, and that correlation is exactly what builds the tail.

Consequence: **you cannot compute a tumble game's RTP analytically.** You can compute the
initial drop analytically (§1–§7) and you must measure `c_n`, `W_n` empirically. Say this in the
math report; a lab will ask.

### 8.4 Variance — the structural difference from single-drop games

Write the total as `T = Σ_{n<N} m_n X_n`. Under the (optimistic) assumption that `X_n` are iid
and independent of `N`:

```
M   =  Σ_{n<N} m_n          M₂  =  E[ Σ_{n<N} m_n² ]

E[T]    =  E[X] · E[M]
Var(T)  =  M₂ · Var(X)  +  E[X]² · Var(M)
```
`[IDENTITY]`

**Worked example.** `c = 0.40`, `N ~ Geometric on {1,2,...}`, `m_n = n+1` (multiplier climbs by
one per tumble — the Sweet Bonanza / Fruit Party family shape).

Geometric moments at `c = 0.4`, `q = 0.6`:
```
E[N] = 1/q = 1.66667                 E[N²] = (1+c)/q² = 3.88889
E[N³] = (1+4c+c²)/q³ = 12.7778       E[N⁴] = (1+11c+11c²+c³)/q⁴ = 55.7407
```
With `M = N(N+1)/2` and `Σm_n² = N(N+1)(2N+1)/6`:
```
E[M]   = (E[N²]+E[N])/2 = 2.77778
E[M²]  = (E[N⁴] + 2E[N³] + E[N²])/4 = (55.7407 + 25.5556 + 3.88889)/4 = 21.2963
Var(M) = 21.2963 − 2.77778² = 13.5802
M₂     = (2E[N³] + 3E[N²] + E[N])/6 = (25.5556 + 11.6667 + 1.66667)/6 = 6.48148
```
`[DERIVED]`

So `E[T] = 2.778·E[X]` and `Var(T) = 6.481·Var(X) + 13.580·E[X]²`.

At `E[X] = 1, SD(X) = 3`: `Var(T) = 58.33 + 13.58 = 71.91`, `SD(T) = 8.48`, `E[T] = 2.78`,
`CV(T) = 3.05` against `CV(X) = 3.00`. `[DERIVED]`

**Read that honestly: the geometric model barely moves the CV.** Chain length inflates the mean
almost as much as it inflates the SD. If a tumble game were really this, it would not be more
volatile than its base model.

The real variance comes from the three effects in §8.3 that the model above assumes away, plus:

4. **Multiplier accumulation across the whole chain.** Gates-of-Olympus-style games collect
   multiplier orbs during the chain and apply their **sum** to the **whole chain total** at the
   end. That is `T = M_collected × Σ X_n` — a *product* of two random variables, not a weighted
   sum. Products build lognormal tails; sums do not. This is the same argument as
   `01-volatility-and-distribution-shaping.md` §3, and it is the reason those games have the
   tails they do.

**Design rule: a per-tumble multiplier that multiplies the running total is worth an order of
magnitude more tail than one that weights each tumble additively.** `[DERIVED]`

### 8.5 Refill weights must differ from initial-drop weights

**What the reference implementation does, and why it is not enough.** Stake Engine's
`tumble.py` refills by *continuing the same reel strip*: for each exploding symbol the reel
position decrements, `reel_pos = (reel_positions[reel] - 1) % len(reelstrip[reel])`, and the
symbol at that position is inserted at the top of the reel. `[OFFICIAL]` There is no separate
refill strip and no weighting — refills are the same strip, scrolled.

That choice is deliberate and it has a specific consequence: the **marginal** symbol distribution
of a refilled cell equals the initial distribution, so drop-0 RTP arithmetic carries over. But it
also means (a) refill symbols are correlated with the initial draw through strip adjacency, and
(b) you have exactly one table controlling both the initial board and the entire chain. It is the
right default for a reference SDK and the wrong default for a game you are tuning for tail shape.

Four reasons to split the tables. The first two are non-negotiable.

**(1) Depletion makes identical weights produce a collapsing chain.** After a win removes `k`
cells of symbol `s`, the survivors contain none of `s` in those positions. If the refill uses the
initial weights, `P(next win of s)` requires `minCount` fresh `s` among only the refilled cells.
On a 30-cell scatter-pays grid with `q = 0.12`, an 8-symbol win refills 8 cells, and
`P(≥8 of s among 8 fresh cells) = 0.12⁸ = 4.3 × 10⁻⁸`. `[DERIVED]` The chain effectively cannot
continue on the same symbol. Continuation therefore depends entirely on *other* symbols reaching
their threshold from the combination of survivors and refill — and that probability is what the
refill table exists to control.

**(2) `c_n` is the RTP dial and it needs its own knob.** From §8.2, `d(RTP)/dc = W/(1−c)²`.
If refill weights are locked to initial weights, you have exactly one table controlling both the
initial-drop RTP and the chain length, and they pull in opposite directions: making the initial
drop richer also makes chains longer, so RTP moves superlinearly and you lose control. Splitting
the tables makes the two effects orthogonal and tunable. `[DERIVED]`

**(3) Runaway prevention.** With a single weight table near the continue-probability sweet spot,
`P(chain length > n) = c^n` has no upper bound. At `c = 0.6`, `P(> 20 tumbles) = 0.6²⁰ = 3.7e−5`
— one spin in 27 000 runs over 20 tumbles, and at ~1.2 s per tumble that is a 25-second spin.
`[DERIVED]` Production practice: taper the refill weights with depth (`refillWeights[n]`) and
impose a hard `maxTumbles`. Both must be in the certified config, not the client.

**(4) The volatility lever nobody uses.** Deliberately make the **initial drop poorer and the
refill richer**. RTP is conserved by construction if you retune, but the money moves out of drop
0 (multiplier `m_0 = 1`) and into deep tumbles (multiplier `m_n` large). Same RTP, materially
heavier tail, and the game *feels* like it escalates because it actually does. `[DERIVED]`

Concretely, for a 3-band refill schedule:

```
refillWeights[0..1] = initialWeights × {high symbols: 0.85, low symbols: 1.10}
refillWeights[2..4] = initialWeights × {high symbols: 1.15, low symbols: 0.92}
refillWeights[5+]   = initialWeights × {high symbols: 1.35, low symbols: 0.80}
```
`[ESTIMATE]` — a starting shape, to be solved against a target `c_n` profile, not shipped as is.

### 8.6 Target `c_n` profile

What a tuned tumble game looks like per depth `[ESTIMATE]`, for a high-volatility target:

| depth | `c_n` | reach P | `m_n` |
|---|---|---|---|
| 0 | 0.35 | 1.000 | 1 |
| 1 | 0.30 | 0.350 | 2 |
| 2 | 0.28 | 0.105 | 3 |
| 3 | 0.27 | 0.029 | 5 |
| 4 | 0.26 | 0.0079 | 8 |
| 5+ | 0.25 | 0.0021 | 15, 25, 50 … |

`c_n` should **decline** with depth (depletion is real and fighting it entirely is what causes
runaway), while `m_n` climbs faster than `c_n` falls. The product `c_n · m_n / m_{n−1} > 1` is
the condition for deep tumbles to be worth reaching. `[DERIVED]`

---

## 9. Choosing the model for Chain Games

Our constraint set: 5×5 grid, PixiJS v7, independent weighted cells, existing art with 7 pay
symbols, RTP 95.95%, target a genuinely heavy tail without losing the 73/23 feature/base split.
`[MEASURED]`

Every hit rate below is **measured** at our real weights, 3 M spins per configuration — not
estimated. Target band from `01-volatility-and-distribution-shaping.md` §5.1 is **22–26%**;
anything in the 25–40% range is a large improvement on the current 88%.

| Option | Base hit rate | Grid/art change | Weight change | Verdict |
|---|---|---|---|---|
| Ways 5×5 minK 3 (**current**) | **88.18%** | — | — | the defect |
| Ways 5×5, minK 4 | 73.47% | none | none | insufficient alone |
| Ways 5×5, minK 4 + royals cut & flattened | 72.45% | none | yes | insufficient — grid is binding |
| Ways 5×5, minK 4, 9 pay symbols | 58.71% | 2 new symbols | yes | insufficient |
| Ways 5×5, minK 5 | 58.12% | none | none | floor of the 5×5 ways model |
| **Scatter-pays 5×5, min 9** | **30.12%** | none — rule swap only | **none** | **best value** |
| Scatter-pays 5×5, min 8, 9 symbols | 23.47% | 2 new symbols | none | on target, more work |
| **Ways 5×3, minK 4** | **29.32%** | grid 5×5 → 5×3 | **none** | **best if ways must stay** |
| Ways 5×3, minK 4, 9 symbols | 19.14% | grid + 2 symbols | yes | slightly under target |
| Scatter-pays 6×5, min 10 | 38.27% | grid 5×5 → 6×5 | none | viable, bigger build |
| Both-ways | ~97% `[DERIVED]` §6.3 | none | — | **disqualified** |
| Cluster pays 7×7 | 30–60% §4.7 | full rebuild | full retune | wrong fit for our art |
| InfiniReels | 15–30% | licensed mechanic | — | not available |

`[MEASURED]` except the last three rows.

**Two options reach the target without changing a single weight**, and they are the two nobody
proposed:

1. **Change the evaluation rule to scatter-pays with `minCount = 9`.** Same 5×5 grid, same nine
   symbol weights, same wild. Hit rate 88.18% → 30.12%. The paytable must be rebuilt as a range
   table (§5.1) and re-solved for 95.95% RTP — which is a *closed-form* exercise (§5.2), not a
   simulation loop. This is the cheapest large change available.
2. **Keep ways and drop the grid to 5×3 with `minK = 4`.** Hit rate 88.18% → 29.32%, and
   `P(any 5-of-a-kind)` collapses from 58.13% to 16.04%, which is what makes the top combination
   mean something again. Costs a layout change; the paytable re-scales ~3–5× upward (§2.7).

The measured evidence against the intuitive plan: **minK and weight cuts alone cannot get a 5×5
ways game below 58%**, because `P(any 5-OAK) = 58.1%` is a floor that `minK` does not touch. Any
plan that leaves the 5×5 ways grid intact is capped there.

Whichever route is taken, two changes stack on top and are independent of the pay model:
- Add a tumble to the base game with declining `c_n` and climbing `m_n` (§8.6) — this is where
  the base-game tail comes from, and no pay model in §1–§6 produces one on its own.
- Convert the free-spins multiplier from `+3` additive to multiplicative
  (`01-volatility-and-distribution-shaping.md` §5.2).

**Blocking prerequisite.** §2.6 Finding 2 showed that the plain model predicts 88.18% while the
shipping game measures 80.03%. Until that 8pp discrepancy in `src/math.js` is explained, every
row of this table is a prediction about a model that is not quite the game. Resolve it first.

---

## 10. Verification harness — what to compute per model

| Model | Compute exactly | Simulate only for |
|---|---|---|
| Lines | full-cycle enumeration if `∏L_i < 10¹⁰` | nothing |
| Ways (iid cells) | RTP and per-symbol hit rate via §2.2 | joint hit rate, win distribution |
| Ways (strips) | per-line-equivalent RTP | hit rate, distribution |
| Megaways | RTP via §3.2 conditional on `π` | ways distribution, feature |
| Cluster | `E[#clusters of size s]` via §4.3; `P(≥m)` via §4.4 | size joint distribution, tumbles |
| Scatter-pays | everything, via §5.2 | tumble chain only |
| Both-ways | RTP via §6.2, hit rate via `2r³ − r⁵` | joint hit rate |
| InfiniReels | tail exponent `α`, cap loss via §7.2 | body |
| Tumble | initial drop only | `c_n`, `W_n` per depth |

**Cross-check rule: every simulated RTP must be reconciled against the analytic initial-drop
RTP.** If the simulator's drop-0 RTP does not match §2.2 / §5.2 to 3 decimal places, the
simulator is wrong — not the formula. This single check catches most evaluation bugs before a
lab does.

---

## BUILD PARAMETERS

```json
{
  "ourGame": {
    "model": "ways",
    "grid": { "reels": 5, "rows": 5 },
    "ways": 3125,
    "cellModel": "independentWeighted",
    "minK": 3,
    "weights": { "K": 26, "Q": 24, "J": 22, "CUFFS": 16, "WHISKEY": 13, "BOSS1": 10, "BOSS2": 8, "WILD": 5, "SCATTER": 2 },
    "weightTotal": 126,
    "measured": {
      "rtp": 0.9595, "rtpBase": 0.2265, "rtpFeature": 0.7330,
      "hitRate": 0.8003, "sdPerSpin": 17.73, "cv": 18.6,
      "featureTriggerOneIn": 141, "avgFeatureSpins": 15.3,
      "maxObservedX": 7702, "capX": 10000, "capHits50M": 0
    }
  },

  "waysClosedForm": {
    "perCell": "q_s = (weight_s + weight_WILD) / weightTotal",
    "a": "H * q_s",
    "t": "(1 - q_s)^H",
    "r": "1 - t",
    "rtpPerSymbol": "t * SUM_{k=minK..N-1} pay(k)*a^k  +  pay(N)*a^N",
    "hitPerSymbol": "r^minK",
    "fullSpanProb": "r^N",
    "pureWildCorrection": "z = H*w*(1-p_s)^(H-1); replace a^k with (a^k - z^k)",
    "correctionNegligibleWhen": "w / q_s < 0.25"
  },

  "ourGameCoefficients": {
    "_note": "baseRTP = SUM_s SUM_k pay_s(k) * C_s(k)",
    "K":       { "q": 0.246032, "a": 1.230159, "t": 0.243646, "r": 0.756354, "C3": 0.453520, "C4": 0.557929, "C5": 2.817069, "pPays": 0.432693, "p5OAK": 0.247527 },
    "Q":       { "q": 0.230159, "a": 1.150794, "t": 0.270390, "r": 0.729610, "C3": 0.411977, "C4": 0.474155, "C5": 2.018054, "pPays": 0.388396, "p5OAK": 0.206754 },
    "J":       { "q": 0.214286, "a": 1.071429, "t": 0.299449, "r": 0.700551, "C3": 0.368307, "C4": 0.394616, "C5": 1.411939, "pPays": 0.343809, "p5OAK": 0.168733 },
    "CUFFS":   { "q": 0.166667, "a": 0.833333, "t": 0.401878, "r": 0.598122, "C3": 0.232565, "C4": 0.193814, "C5": 0.401878, "pPays": 0.213980, "p5OAK": 0.076550 },
    "WHISKEY": { "q": 0.142857, "a": 0.714286, "t": 0.462661, "r": 0.537339, "C3": 0.168612, "C4": 0.120437, "C5": 0.185934, "pPays": 0.155163, "p5OAK": 0.044798 },
    "BOSS1":   { "q": 0.119048, "a": 0.595238, "t": 0.530594, "r": 0.469406, "C3": 0.111902, "C4": 0.066608, "C5": 0.074723, "pPays": 0.103430, "p5OAK": 0.022790 },
    "BOSS2":   { "q": 0.103175, "a": 0.515873, "t": 0.580131, "r": 0.419869, "C3": 0.079639, "C4": 0.041083, "C5": 0.036534, "pPays": 0.074022, "p5OAK": 0.013049 },
    "unionHitRateIndependenceApprox": 0.87447,
    "unionHitRateSimulatedPlainModel": 0.88123,
    "unionHitRateMeasuredShippingGame": 0.8003,
    "unexplainedGapPp": 8.1,
    "unionAnyFiveOfAKindApprox": 0.57787,
    "unionAnyFiveOfAKindSimulated": 0.58135,
    "closedFormValidatedTo": "0.5% on every C_s(k) and every probability, 5M spins"
  },

  "configSweepMeasured": {
    "_note": "3M spins each, our real weights, independent weighted cells",
    "_columns": ["hitRate", "pAnyFiveOfAKind", "payingCombosPerSpin"],
    "ways_5x5_minK3_current":      [0.8818, 0.5813, 1.712],
    "ways_5x5_minK4":              [0.7347, 0.5809, 1.143],
    "ways_5x5_minK4_royalsCutFlat":[0.7245, 0.5610, 1.267],
    "ways_5x5_minK4_9symbols":     [0.5871, 0.4016, 0.969],
    "ways_5x5_minK5":              [0.5812, 0.5812, 0.780],
    "ways_5x4_minK3":              [0.7414, 0.3617, 1.164],
    "ways_5x4_minK4":              [0.5312, 0.3607, 0.691],
    "ways_5x3_minK3":              [0.5142, 0.1598, 0.662],
    "ways_5x3_minK4":              [0.2932, 0.1604, 0.331],
    "ways_5x3_minK4_9symbols":     [0.1914, 0.0848, 0.231],
    "ways_5x3_minK5":              [0.1603, 0.1603, 0.170],
    "scatter_5x5_min6":            [0.9598, 0, 2.059],
    "scatter_5x5_min7":            [0.8040, 0, 1.247],
    "scatter_5x5_min8":            [0.5478, 0, 0.679],
    "scatter_5x5_min9":            [0.3012, 0, 0.330],
    "scatter_5x5_min10":           [0.1375, 0, 0.142],
    "scatter_5x5_min7_9symbols":   [0.4832, 0, 0.767],
    "scatter_5x5_min8_9symbols":   [0.2347, 0, 0.303],
    "scatter_5x5_min9_9symbols":   [0.0904, 0, 0.103],
    "scatter_6x5_min8":            [0.8396, 0, 1.355],
    "scatter_6x5_min9":            [0.6196, 0, 0.803],
    "scatter_6x5_min10":           [0.3827, 0, 0.433]
  },

  "ourGameFix": {
    "targetHitRate": [0.22, 0.26],
    "acceptableHitRate": [0.25, 0.40],
    "fiveByFiveWaysFloor": 0.5812,
    "fiveByFiveWaysFloorReason": "P(any 5-of-a-kind) = 0.5813 is insensitive to minK",
    "recommendedA": { "change": "evaluation rule -> scatterPays", "minCount": 9, "grid": "5x5", "weightChange": "none", "hitRate": 0.3012 },
    "recommendedB": { "change": "grid 5x5 -> 5x3, minK 4", "model": "ways", "weightChange": "none", "hitRate": 0.2932, "paytableRescale": [3, 5] },
    "renormalisationTrap": "cutting royals 26/24/22 -> 13/12/11 without renormalising moved hit rate only 0.23pp (88.12% -> 87.89%); CUFFS q rose 0.167 -> 0.233 and became the new hot symbol",
    "blockingPrerequisite": "explain the 8.1pp gap between plain-model 88.18% and shipping 80.03% before retuning"
  },

  "megaways": {
    "reels": 6, "heightRange": [2, 7],
    "maxWays": 117649, "minWays": 64,
    "uniformHeights": {
      "meanHeight": 4.5, "eWays": 8303.77, "sdWays": 9254, "cvWays": 1.114,
      "medianWays": 5039, "p90Ways": 19100, "p99Ways": 56800,
      "pMaxWays": 0.0000214
    },
    "rtpFormula": "SUM_k pay(k)*q^k*A^k*T  +  pay(N)*q^N*A^N   where A=E[h], T=E[(1-q)^h]",
    "rtpGearing": "A^N",
    "featureHeightLockGain": 14.17
  },

  "cluster": {
    "standardConfig": { "grid": [7, 7], "minCluster": 5, "connectivity": 4 },
    "connectivity4_pc": 0.59274602,
    "connectivity8_pc": 0.40725398,
    "connectivity8_pcDerivation": "Sykes-Essam matching-lattice relation p_c(L) + p_c(L*) = 1; exact given the 4-connectivity value",
    "bondPercolationSquare_pc": 0.5,
    "fisherExponentTau": 2.0549,
    "operatingDensityRange": [0.10, 0.25],
    "fixedPolyominoCounts": [1, 2, 6, 19, 63, 216, 760, 2725, 9910, 36446, 135268],
    "connectedSubsetCounts7x7": [49, 84, 214, 572, 1603, 4628, 13616, 40401, 119932, 353790, 1031180, 2955643, 8299072, 22753300],
    "exactMethod": "E[#clusters size s] = SUM over connected-subset placements of q^s (1-q)^(in-grid boundary size)",
    "conservationIdentity": "SUM_s s*E[#_s] = W*H*q",
    "closedFormExists": false,
    "thresholdMethod": "column transfer-matrix DP over (occupancy mask, connectivity partition, capped sizes)",
    "exactECountsGE5_7x7_by_q": { "0.10": 0.008967, "0.15": 0.050131, "0.20": 0.153606, "0.25": 0.335605, "0.30": 0.585250, "0.35": 0.860123 },
    "exactECountsGE8_7x7_by_q": { "0.10": 0.000166, "0.15": 0.002662, "0.20": 0.016359, "0.25": 0.058506, "0.30": 0.145926 },
    "eCountApproximatesHitProbTo": { "q<=0.15": 0.01, "q<=0.20": 0.04, "q=0.30": 0.13 },
    "measuredFullGame7x7min5": {
      "sevenSymbolsPlusWild4": { "hitRate": 0.59826, "clustersPerSpin": 0.8737 },
      "sevenSymbolsNoWild":    { "hitRate": 0.29553, "clustersPerSpin": 0.3265 },
      "sixSymbolsPlusWild4":   { "hitRate": 0.79582, "clustersPerSpin": 1.2960 }
    },
    "wildHitRateMultiplier": 2.02,
    "wildDensityThatCausedIt": 0.0526,
    "monteCarloGrids": { "sizeHistogram1pct": 10000000, "tailProb1e-5": 100000000 }
  },

  "scatterPays": {
    "distribution": "Binomial(gridCells, q_s)",
    "rtpFormula": "SUM_{n>=minCount} C(M,n) q^n (1-q)^(M-n) * pay(n)",
    "closedForm": true,
    "worked_6x5_q012_min8": {
      "M": 30, "pAtLeast8": 0.02212,
      "p8_9": 0.020153, "p10_11": 0.001801, "p12plus": 0.0000945,
      "rtpAt_2_5_25": 0.05167
    },
    "minCountSharpness_8to9_6x5_q012": { "from": 0.02212, "to": 0.00694, "cut": 0.686 },
    "worked_5x5_q015_min8": { "M": 25, "pAtLeast8": 0.025437 },
    "waysComparison_5x5_q015_min3": { "r": 0.55629, "pPays": 0.17213, "ratio": 6.77 },
    "measuredMinCountLadder_ourWeights_5x5": { "6": 0.9598, "7": 0.8040, "8": 0.5478, "9": 0.3012, "10": 0.1375 },
    "measuredMinCountStepFactors": [0.838, 0.681, 0.550, 0.456],
    "gridSizeWorthTwoMinCountSteps": true
  },

  "bothWays": {
    "rtpFormula": "2*t*SUM_{k=minK..N-1} pay(k)*a^k + pay(N)*a^N",
    "hitFormula_N5_minK3": "2*r^3 - r^5",
    "ourWeightsUnionHitRate": 0.973,
    "verdict": "disqualified below minK=4"
  },

  "infiniReels": {
    "extraReelsDistribution": "Geometric(p)",
    "tailExponent": "alpha = ln(1/p) / ln(g)",
    "meanFiniteIff": "p*g < 1",
    "varianceFiniteIff": "p*g^2 < 1",
    "worked": { "p": 0.35, "g": 2.2, "alpha": 1.3315, "pg": 0.770, "pg2": 1.694, "varianceFinite": false },
    "rtpShareAbove100x": 0.2175,
    "rtpShareAbove1000x": 0.1017,
    "rtpShareAbove10000x": 0.0473
  },

  "tumble": {
    "expectedTotal": "SUM_n (PROD_{j<n} c_j) * c_n * W_n * m_n",
    "geometricCollapse": "W / (1 - c) for constant c and m=1",
    "rtpSensitivity": "dRTP/dc = W / (1-c)^2",
    "sensitivityAt_W010_c040": 0.278,
    "sensitivityAt_W010_c060": 0.625,
    "varianceFormula": "Var(T) = M2*Var(X) + E[X]^2*Var(M)",
    "workedGeometric_c040_mLinear": { "eM": 2.77778, "varM": 13.5802, "M2": 6.48148 },
    "refillWeightsMustDiffer": true,
    "stakeEngineDefault": "continues the same reelstrip: reel_pos = (reel_positions[reel] - 1) % len(reelstrip[reel]); no separate refill strip, no weights",
    "stakeEngineDefaultConsequence": "refill marginal equals initial marginal, but refills correlate with the initial draw via strip adjacency and one table controls both drop-0 RTP and chain length",
    "refillReasons": ["depletion", "c_n is the RTP dial and needs its own knob", "runaway prevention", "volatility reallocation into deep tumbles"],
    "targetCn": [0.35, 0.30, 0.28, 0.27, 0.26, 0.25],
    "targetMn": [1, 2, 3, 5, 8, 15],
    "deepTumbleWorthReachingIff": "c_n * m_n / m_(n-1) > 1",
    "maxTumblesRequired": true,
    "chainLengthTail_c060_n20": 0.000037
  },

  "profilesByModel": {
    "lines":       { "hitRate": [0.20, 0.35], "sdPerSpin": [5, 15] },
    "ways":        { "hitRate": [0.25, 0.45], "sdPerSpin": [8, 25] },
    "megaways":    { "hitRate": [0.20, 0.30], "sdPerSpin": [20, 60] },
    "cluster":     { "hitRate": [0.25, 0.40], "sdPerSpin": [15, 60] },
    "scatterPays": { "hitRate": [0.10, 0.25], "sdPerSpin": [20, 80] },
    "bothWays":    { "hitRate": [0.40, 0.65], "sdPerSpin": [5, 12] },
    "infiniReels": { "hitRate": [0.15, 0.30], "sdPerSpin": [50, 500] }
  },

  "enumerationFeasibility": {
    "rule": "enumerate the full cycle instead of simulating whenever PROD(stripLengths) < 1e10",
    "5reels_40strip": 102400000,
    "5reels_60strip": 777600000,
    "5reels_100strip": 10000000000,
    "6reels_100strip": 1000000000000
  }
}
```

---

## GAPS

**Blocking — resolve before acting on §9.**

- **The plain model does not reproduce our own game.** §2.2's closed form is validated to 0.5%
  against a simulation of "5×5 ways, min-3, independent weighted cells, these weights", and that
  model gives an **88.18%** hit rate. The shipping game measures **80.03%**. Correlation is ruled
  out as the explanation (it accounts for 0.7pp and points the other way). Something in
  `src/math.js` restricts wins beyond the plain rule — a minimum-reel constraint, a per-symbol
  minimum, different wild handling, or scatter cells excluded from ways. Until it is identified,
  every hit-rate prediction in §9 describes a model that is not quite the game. This is the
  single highest-value open item in the document and it is answerable by reading one file.
- **No paytable.** Every `C_s(k)` coefficient in §2.4 is exact and paytable-independent, which is
  why the table is useful — but without `pay_s(k)` the *RTP* decomposition per symbol cannot be
  computed, only the probabilities. Supplying the paytable turns §2.4 into a complete base-game
  RTP attribution with no further work.

**Known unknowns.**

- **Megaways reel-height tables are not public.** §3.3 assumes uniform `π` on `{2..7}`. The
  formulas in §3.2 are exact for any `π`, but every number derived from uniformity
  (`E[ways] = 8304`, `median = 5039`, `P(max) = 1/46656`) is a baseline, not a measurement. The
  published "average 5 000–15 000 ways" band is consistent with it, which is corroboration, not
  confirmation. TODO: derive `π` empirically from the frame-measured video corpus by tallying
  observed reel heights across a few hundred spins of a reference Megaways title — measure by
  PTS, not frame index, per the corpus convention. This is directly measurable from material we
  already have and would replace the largest assumption in this document.
- **`c_n` and `W_n` for a tumble on our game do not exist** because the game has no tumble. §8.6's
  target profile is `[ESTIMATE]` throughout and must be replaced with measured values before it
  is used to tune anything.
- **The variance formula in §8.4 understates real tumble games and is not corrected.** The worked
  example shows CV moving 3.00 → 3.05, which is honest but also demonstrates that the independent
  model is the wrong model. The three dependencies in §8.3 are described qualitatively; none is
  quantified. A simulation of a real tumble chain would settle it and has not been run.
- **The cluster transfer-matrix DP** (§4.4) is described but **not implemented**. Its state-space
  size and runtime are `[ESTIMATE]`. The connected-subset enumeration (§4.3, §4.3b) *is*
  implemented, exact, and validated against Monte Carlo — use that. The DP is only needed if you
  want `P(∃ cluster ≥ m)` exactly at densities above ~0.25, where the expectation approximation
  degrades past 5%.
- **Cluster tables cover 7×7 only.** §4.3b is computed for the industry-standard 7×7 grid. A 6×6
  or 8×8 needs a re-run of the enumerator; the method is identical but the numbers are not
  transferable (boundary effects are large at these sizes).
- **InfiniReels `p` and `g` for real games are unknown.** §7.3's worked example uses plausible
  values, not measured ones. The Pareto derivation and the convergence conditions are exact; the
  numbers illustrating them are invented.
- **No PAR sheet in this document is from a real certified game.** All paytables in worked
  examples are constructed to make the arithmetic concrete. §5.3 and §7.3 should be redone
  against a real PAR sheet when one is available.
- **Gravity refill vs full re-random** (§8.1): the claim that gravity materially raises the
  continue probability in cluster games follows from adjacency preservation but has not been
  quantified. A 10⁶-grid simulation comparing the two settles it in minutes and it matters for
  any tumble we ship.
- **Line-game §1 is the least worked section.** The decomposition in §1.2 is exact and the
  enumeration argument in §1.3 is solid, but there is no worked numeric example because our game
  is not a line game and no real strip set was available. If a line game is ever built, §1.2
  needs one worked line before it is trusted.
