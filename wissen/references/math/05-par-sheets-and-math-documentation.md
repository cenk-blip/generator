# PAR sheets and the formal math specification

A PAR sheet (Probability Accounting Report) is the document that makes a slot's math *auditable*:
every outcome the game can produce, the probability of each, and the contribution of each to the
return. It is not a marketing sheet and not a design brief. It is the thing a test lab, an
operator, and a future version of you all read to answer the question "is this game actually what
it claims to be".

Three audiences, three uses of the same document:

| Audience | Reads it to answer |
|---|---|
| Us, during tuning | where is the RTP sitting, and is the shape what we intended |
| Test lab (GLI/BMM/eCOGRA/iTech) | does the declared RTP match the model, is the top award attainable, is the paytable in the game the same as the paytable in the math |
| Operator / platform (Stake Engine, aggregators) | RTP variants, max win, volatility class, bonus-buy pricing, jurisdiction flags |

Confidence tags: `[OFFICIAL]` from a standard, regulator or vendor doc · `[MEASURED]` read from
our own simulator against `SLOT 1/src/math.js` · `[DERIVED]` computed here in closed form from
stated inputs · `[ESTIMATE]` informed judgement.

Related: `01-volatility-and-distribution-shaping.md` (why our distribution is shaped the way it
is), `03-bonus-buy-and-ante-design.md` (buy pricing).

### What writing this PAR sheet produced

Building the document against the real `SLOT 1` build turned up four things a simulation histogram
alone had not:

1. **A closed form for the whole base game.** `E[ways_n(S)] = (R·m_S)^n · (1−m_S)^R` (§6.1) gives
   base RTP 22.6453% exactly, against 22.65% measured over 50M spins — seven multiplications
   replacing 1.2 billion spins of brute force (§11.1).
2. **`BUY.boost` returns 101 191% RTP** (§12.1). Tripling scatter weight pushes the retrigger
   branching process supercritical (`A = 2.14 > 1`), so the feature runs to `maxSpins` and 96.4%
   of features hit the 10 000× cap. It was never simulated because it is implemented in
   `grid.js`, not `math.js`.
3. **The criticality gate** (§6.3.1) — one binomial and a dot product that would have caught it.
   Our shipped scatter weight of 2 sits only **1.86×** below the critical value of 3.7263.
4. **The base game carries 23.6% of the RTP and 0.11% of the variance** (§9). Reshaping it will
   change how the game feels and will barely move σ.

---

## 1. The section map

A modern online video-slot PAR sheet has thirteen sections. Land-based PAR sheets (IGT/WMS/Bally
format) have a different section list built around mechanical reel strips, hopper/coin accounting
and hand-pay thresholds — ignore those; they do not apply. `[ESTIMATE]`

| § | Section | Contains | Blocks certification if missing? |
|---|---|---|---|
| 1 | Identification header | game id, version, build hash, RTP variant, jurisdiction flags | yes |
| 2 | Symbol table | every symbol, class, substitution rules, per-cell probability | yes |
| 3 | Reel table | strips or weight matrices, per-reel per-position distributions | yes |
| 4 | Paytable | payout per symbol per count, in units of total bet | yes |
| 5 | Win table | every distinct winning outcome: probability × payout = contribution | yes |
| 6 | RTP breakdown | contribution by feature, summing exactly to the declared RTP | yes |
| 7 | Hit frequency | hit rate overall, per feature, per win band | yes |
| 8 | Volatility index | σ, VI at stated confidence, class label | usually |
| 9 | Max win analysis | theoretical max, attainable max, cap policy, RTP truncated by cap | yes |
| 10 | Confidence intervals | simulation size, method, CI on every simulated number | usually |
| 11 | Bet modes | base, ante, buy — cost and RTP for each | yes if present |
| 12 | RNG & fairness | RNG source, scaling method, outcome determination point | yes |
| 13 | Change log | what changed vs the last certified version and why | yes on resubmission |

**Rule for the whole document: every number is either closed-form or has a confidence interval
attached. A bare simulated point estimate is not evidence.** See §10 — our own 50-million-spin
RTP measurement has a 95% interval of ±0.49 percentage points, which is wide enough to be useless
as a certification value on its own. `[DERIVED]`

---

## 2. §1 — Identification header

```
Game name            Chain Games
Game ID              chaingames
Math version         1.0.0
Build hash           <git sha of src/math.js + src/config.js>
Grid                 5 reels x 5 rows, 3125 ways, left-to-right, no tumble
Reel model           independent weighted cells (not strips)
Declared RTP         95.88%          <- analytic, see §6
Max win              10 000x total bet (hard cap)
Volatility class     Extreme (VI@95% = 34.75)
Min / max bet        0.10 / 100.00
Bet modes            base | buy 3SC @104x | buy 4SC @144x | boost (3x bet, 3x scatter weight)
Currency handling    all payouts computed as multiples of total bet; rounding: round-half-up
                     to the smallest currency unit, applied once at the end of a round
Jurisdiction flags   bonus buy: ON/OFF switch required for UK, DE, NL, BE
                     autoplay: OFF required for UK
                     min spin duration: 2.5s required for UK
```
`[MEASURED]` grid/reel model/bet modes from `SLOT 1/src/config.js`; `[DERIVED]` RTP and VI.

The **build hash is the load-bearing field**. A PAR sheet not bound to a specific build is a
liability: the test lab certifies a binary, and the PAR sheet must name it. Hash `math.js`,
`config.js` and any table files, concatenated, and record the digest.

---

## 3. §2 — Symbol table

Columns a lab expects: symbol id, display name, class, per-cell probability, substitution
behaviour, whether it pays, whether it appears in all game states.

### Chain Games symbol table `[MEASURED]` from `src/config.js:81-96`

Reel model is **independent weighted cells**: each of the 25 cells is drawn independently from one
weight table. Total weight W = 126.

| Symbol | Class | Weight | P(cell) | 1 in | Pays | Substitutes | In free spins |
|---|---|---|---|---|---|---|---|
| K | royal | 26 | 0.20634921 | 4.846 | 4,5 | — | yes |
| Q | royal | 24 | 0.19047619 | 5.250 | 4,5 | — | yes |
| J | royal | 22 | 0.17460317 | 5.727 | 4,5 | — | yes |
| CUFFS | mid | 16 | 0.12698413 | 7.875 | 3,4,5 | — | yes |
| WHISKEY | mid | 13 | 0.10317460 | 9.692 | 3,4,5 | — | yes |
| BOSS1 | high | 10 | 0.07936508 | 12.600 | 3,4,5 | — | yes |
| BOSS2 | high | 8 | 0.06349206 | 15.750 | 3,4,5 | — | yes |
| W (Wild) | wild | 5 | 0.03968254 | 25.200 | no own pay | all paying symbols | yes |
| SC (Scatter) | scatter | 2 | 0.01587302 | 63.000 | no pay, triggers FS | — | yes (retriggers) |
| | | **126** | **1.00000000** | | | | |

`[DERIVED]` probabilities = weight / 126.

Two behaviours a lab will ask about and that must be stated explicitly:

1. **Scatter cap.** `MAX_SCATTERS = 5`. During the board fill, a scatter draw is rejected and
   redrawn from the scatter-free table once five scatters are already placed. This makes the true
   scatter count distribution a truncated binomial, not a binomial. The perturbation is
   P(Binomial(25, 2/126) ≥ 6) = **2.18 × 10⁻⁶** `[DERIVED]` — negligible for RTP, but it must be
   documented because it is a deviation from the stated independent-cell model.
2. **Wild is not a pay symbol.** `pays: null`. A board of 25 wilds pays via the *other* seven
   symbols, each with 3125 ways. See §9.

---

## 4. §3 — Reel table

There are two reel models in modern slots and the PAR sheet must say which one is in use, because
the win-table math differs.

### Model A — reel strips (classic, still the majority)

Each reel is an ordered strip of stops. A spin draws a stop index per reel uniformly (or from a
weight table over stop indices), and the visible window is `strip[i], strip[i+1], … strip[i+rows-1]`
modulo the strip length. The PAR sheet lists the full strip, indexed.

```
Reel 1 (len 42):  0:K  1:Q  2:W  3:J  4:CUFFS  …  41:BOSS2
Symbol distribution reel 1:  K×9  Q×8  J×8  CUFFS×6  WHISKEY×5  BOSS1×4  BOSS2×1  W×1  SC×0
```

Strips create **within-reel dependence**: adjacent cells are correlated, so a symbol's count in
the window is not binomial. The win table must be computed by enumerating the `∏ len(reel_r)`
stop combinations (or by a per-reel window enumeration + convolution), not by a binomial formula.

### Model B — independent weighted cells (ours, and most crypto-native/instant games)

Each cell drawn independently from a weight table. There is no strip and no stop index. The
symbol count on a reel is exactly Binomial(rows, p). This model is what makes the closed-form win
table in §5 possible.

**PAR sheet entry for Model B** is the weight matrix. Ours is degenerate — one column, because
every reel uses the same table:

| Symbol | Reel 1 | Reel 2 | Reel 3 | Reel 4 | Reel 5 |
|---|---|---|---|---|---|
| K | 26 | 26 | 26 | 26 | 26 |
| Q | 24 | 24 | 24 | 24 | 24 |
| J | 22 | 22 | 22 | 22 | 22 |
| CUFFS | 16 | 16 | 16 | 16 | 16 |
| WHISKEY | 13 | 13 | 13 | 13 | 13 |
| BOSS1 | 10 | 10 | 10 | 10 | 10 |
| BOSS2 | 8 | 8 | 8 | 8 | 8 |
| W | 5 | 5 | 5 | 5 | 5 |
| SC | 2 | 2 | 2 | 2 | 2 |
| **Total** | 126 | 126 | 126 | 126 | 126 |

`[MEASURED]`

Uniform-across-reels is a design weakness worth flagging in the PAR sheet itself, because it is
the reason the 5-of-a-kind hits are as frequent as they are (§5). Real ways games nearly always
taper wild and high-symbol weight on reels 4–5.

### Conversion between models

To express a weighted-cell game as strips (some labs and some platforms only accept strips):
build a strip of length L per reel with `count(symbol) = round(L × weight/W)`, then verify the
window distribution. With `L = 126` the counts are exact. The window distribution will *not* match
the independent model (adjacency correlation), so the win table must be recomputed. Do not do this
conversion silently. `[ESTIMATE]`

---

## 5. §4 — Paytable

Payouts stated as a multiple of **total bet**, not of line bet or coin. State the unit explicitly;
mixing units is one of the most common rejection causes (§15).

### Chain Games paytable `[MEASURED]`

Ways pay is **per way**, scaled by `PAY_SCALE = 0.003134`, multiplied by the number of ways.

| Symbol | 3 reels | 4 reels | 5 reels | 3 reels ×scale | 4 reels ×scale | 5 reels ×scale |
|---|---|---|---|---|---|---|
| K | — | 1 | 4 | — | 0.003134 | 0.012536 |
| Q | — | 1.2 | 5 | — | 0.0037608 | 0.015670 |
| J | — | 1.5 | 6 | — | 0.004701 | 0.018804 |
| CUFFS | 0.8 | 4 | 26 | 0.0025072 | 0.012536 | 0.081484 |
| WHISKEY | 1 | 5 | 35 | 0.003134 | 0.015670 | 0.109690 |
| BOSS1 | 2 | 14 | 140 | 0.006268 | 0.043876 | 0.438760 |
| BOSS2 | 3 | 25 | 250 | 0.009402 | 0.078350 | 0.783500 |

`MIN_WAYS_REELS = 3` gates evaluation, but royals have no 3-reel entry, so a 3-reel royal chain
pays 0. That asymmetry must be in the PAR sheet and in the in-game help screen identically.

**The `PAY_SCALE` hack is a certification problem.** A single global multiplier applied to a
hand-authored integer paytable produces player-facing pay values like `0.003134 × 3125 ways`. The
help screen has to display *something*, and whatever it displays must be exactly reproducible from
the math. Bake the scale into the table before submission: publish the seven scaled values above
as the paytable, and delete `PAY_SCALE` from the runtime. See §15.

---

## 6. §5 — The win table (probability × payout = contribution)

This is the section that makes the document a PAR sheet rather than a design doc. For every
distinct winning outcome: its probability, its payout, and `P × payout` — the RTP it contributes.
The column must sum to the declared RTP exactly.

### 6.1 Closed form for a ways game on independent weighted cells

Let, for paying symbol `S`:

```
a_S = weight(S) / W                    probability a cell shows S
v   = weight(WILD) / W                 probability a cell shows a wild
m_S = a_S + v                          probability a cell "matches" S
R   = rows per reel                    (5 for us)
```

Matching cells on one reel: `N ~ Binomial(R, m_S)`, so `E[N] = R·m_S` and `P(N = 0) = (1 - m_S)^R`.

A ways win for `S` over exactly `n` leading reels requires `N_r ≥ 1` for `r = 1..n` and `N_{n+1} = 0`.
The number of ways is `∏_{r=1..n} N_r`. Because reels are independent and `N·1{N≥1} = N`:

```
E[ways_n(S)]  =  (R·m_S)^n · (1 - m_S)^R        for n < reels
E[ways_R(S)]  =  (R·m_S)^R                       for the full-length case
```
`[DERIVED]` — identity, exact, no simulation.

```
RTP_base  =  Σ_S  Σ_n  pay_S(n) · E[ways_n(S)]
```
`[DERIVED]` — exact by linearity of expectation. Cross-symbol dependence does **not** matter
here: the game pays every symbol independently and sums, so the expectation of the sum is the sum
of the expectations even though the terms are correlated.

This is the single highest-leverage formula in the document. It replaces a 400-million-spin
simulation with seven lines of arithmetic.

### 6.2 Chain Games base-game win table `[DERIVED]`

`v = 5/126 = 0.03968254`, `R = 5`.

| Symbol | m = a+v | E[N] = 5m | (1−m)⁵ | E[ways₃] | E[ways₄] | E[ways₅] |
|---|---|---|---|---|---|---|
| K | 0.2460317 | 1.230159 | 0.2436494 | 0.453575 | 0.557969 | 2.817123 |
| Q | 0.2301587 | 1.150794 | 0.2703995 | 0.412096 | 0.474237 | 2.018307 |
| J | 0.2142857 | 1.071429 | 0.2994493 | 0.368309 | 0.394617 | 1.411940 |
| CUFFS | 0.1666667 | 0.833333 | 0.4018776 | 0.232568 | 0.193807 | 0.401878 |
| WHISKEY | 0.1428571 | 0.714286 | 0.4626644 | 0.168609 | 0.120435 | 0.185934 |
| BOSS1 | 0.1190476 | 0.595238 | 0.5305938 | 0.111901 | 0.066608 | 0.074723 |
| BOSS2 | 0.1031746 | 0.515873 | 0.5801489 | 0.079647 | 0.041088 | 0.036535 |

Worked line, BOSS2:

```
m      = 8/126 + 5/126 = 13/126 = 0.10317460
E[N]   = 5 × 0.10317460 = 0.51587302
(1-m)^5= 0.89682540^5   = 0.58014893
E[ways_3] = 0.51587302^3 × 0.58014893 = 0.13727 × 0.58015 = 0.0796472
E[ways_4] = 0.51587302^4 × 0.58014893 = 0.07081 × 0.58015 = 0.0410876
E[ways_5] = 0.51587302^5                                   = 0.0365348

contribution = 0.009402×0.0796472 + 0.078350×0.0410876 + 0.783500×0.0365348
             = 0.00074883 + 0.00321921 + 0.02862500
             = 0.03259304   →  3.25930%
```

Full contribution table, split by chain length — this is the shape diagnosis:

| Symbol | 3-reel | 4-reel | 5-reel | Total | % of base RTP |
|---|---|---|---|---|---|
| K | 0.00000% | 0.17487% | 3.53155% | 3.70641% | 16.37% |
| Q | 0.00000% | 0.17835% | 3.16269% | 3.34104% | 14.75% |
| J | 0.00000% | 0.18551% | 2.65501% | 2.84052% | 12.54% |
| CUFFS | 0.05831% | 0.24296% | 3.27466% | 3.57592% | 15.79% |
| WHISKEY | 0.05284% | 0.18872% | 2.03951% | 2.28108% | 10.07% |
| BOSS1 | 0.07014% | 0.29225% | 3.27854% | 3.64093% | 16.08% |
| BOSS2 | 0.07488% | 0.32192% | 2.86255% | 3.25936% | 14.39% |
| **Total** | **0.25617%** | **1.58459%** | **20.80452%** | **22.64527%** | **100%** |

**Analytic base RTP = 22.6453%. Measured (50M spins) = 22.65%.** `[MEASURED]` vs `[DERIVED]` —
agreement to 4 significant figures. The model is validated.

Three things this table shows that a simulation histogram alone would not:

- **91.9% of base RTP comes from 5-reel hits** (20.80 / 22.65). Base wins are almost entirely
  full-length chains. The 3-reel band contributes 0.26 percentage points — one percent of the
  base game's budget — while generating a large share of the *events*. That is the mechanical
  origin of the "75% of spins pay 0–1×" problem in `01-volatility-and-distribution-shaping.md`.
- **The royals out-earn the premiums.** K alone contributes more base RTP (3.71%) than BOSS2
  (3.26%), because `E[ways₅]` for K is 2.817 against 0.0365 for BOSS2 — a factor of 77 in
  frequency against a factor of 62.5 in pay. The paytable spread does not compensate for the
  weight spread. This is a tuning bug, not a design choice.
- **Wild weight is doing most of the work.** `v = 0.0397` adds to every `m_S`. Raising wild
  weight from 5 to 6 lifts `m_K` from 0.2460 to 0.2520 and `E[ways₅(K)]` by
  `(0.2520/0.2460)^5 = 1.126` — a 12.6% jump in K's 5-reel contribution from a single point of
  weight. Wild weight is the most sensitive parameter in the entire model. `[DERIVED]`

### 6.3 The feature win table

The free-spins feature is a branching process. Per free spin:

```
E[ways win]            = RTP_base = 0.2264527        (same board distribution)
multiplier on spin j   = min(5000, 2 + 3(j-1))
retrigger              = +5 spins if scatters == 2, +10 if scatters >= 3
```

Scatter counts, `p = 2/126 = 0.01587302` over 25 cells, Binomial(25, p): `[DERIVED]`

| k scatters | P(k) | 1 in |
|---|---|---|
| 0 | 0.6703143 | 1.49 |
| 1 | 0.2702880 | 3.70 |
| 2 | 0.0523138 | 19.12 |
| 3 | 0.00646891 | 154.59 |
| 4 | 0.000573855 | 1 742.60 |
| 5 | 0.0000388741 | 25 724.10 |
| ≥6 | 0.00000218 | 458 000 |

```
P(trigger) = P(k >= 3) = 7.083826e-3   =>  1 in 141.17
```
`[DERIVED]` — measured 1 in 141. Agreement.

Trigger mix: 3 scatters 91.319% (10 FS), 4 scatters 8.101% (12 FS), 5 scatters 0.580% (15 FS).
`E[award] = 10.191 spins`. `[DERIVED]`

**Mean added spins per free spin** (branching offspring mean):

```
A = 5 × P(k=2) + 10 × P(k>=3)
  = 5 × 0.0523138 + 10 × 0.0070838
  = 0.2615690 + 0.0708383
  = 0.3324073
```

`A < 1`, so the process terminates. Expected total spins without the 400-spin cap:

```
E[T] = award / (1 - A) = award / 0.6675927 = award × 1.497919
```
`[DERIVED]` — 10 → 14.979, 12 → 17.975, 15 → 22.469. Measured average feature length 15.3.

### 6.3.1 The criticality gate — the single most important safety check in slot math

Any retrigger mechanic is a Galton–Watson branching process. The offspring mean is

```
A = Σ_k  spins_added(k) × P(k scatters on a free spin)
```

and the process behaves in three regimes: `[DERIVED]` — standard branching-process result.

| Regime | Condition | Behaviour |
|---|---|---|
| Subcritical | `A < 1` | terminates; `E[T] = award/(1−A)`; RTP finite |
| Critical | `A = 1` | terminates with probability 1 but `E[T] = ∞`; RTP infinite |
| Supercritical | `A > 1` | **does not terminate**; only the hard `maxSpins` cap stops it |

**`maxSpins` is not a safety net. It is the only thing standing between a supercritical feature
and an unbounded payout, and it does not bound the payout — it bounds the spin count, after which
the multiplier is already at `2 + 3(maxSpins−1)`.**

`dA/d(scatter weight)` is steep because the retrigger thresholds sit in the body of the scatter
distribution, not its tail. For our game:

`A(w_SC) = 5·P(k=2 | w_SC) + 10·P(k≥3 | w_SC)`, with the non-scatter weights fixed at 124:

| w_SC | W | P(SC cell) | A | E[T \| award 10] | trigger 1 in |
|---|---|---|---|---|---|
| **2** (shipped base) | 126 | 0.015873 | **0.3324** | 14.98 | 141.17 |
| 2.5 | 126.5 | 0.019763 | 0.4985 | 19.94 | 77.96 |
| 3 | 127 | 0.023622 | 0.6886 | 32.12 | 48.63 |
| 3.5 | 127.5 | 0.027451 | 0.8991 | 99.07 | 32.98 |
| **3.7263** | 127.73 | 0.029173 | **1.0000** | **∞** | 28.9 |
| 4 | 128 | 0.031250 | 1.1262 | ∞ → maxSpins 400 | 23.79 |
| 5 | 129 | 0.038760 | 1.6178 | ∞ → maxSpins 400 | 14.08 |
| **6** (boost mode) | 130 | 0.046154 | **2.1414** | ∞ → maxSpins 400 | 9.40 |

`[DERIVED]`

**The critical scatter weight is 3.7263 — only 1.863× the shipped weight of 2.** Between w=3 and
w=3.5 the expected feature length triples (32 → 99 spins) for a 17% weight change. That is the
hyperbola, and it is why hand-tuning scatter weight without this gate is dangerous.

Gate to put in the build, failing the build on violation:

```js
function criticalityGate(pScatterCell, cells, retriggerTable) {
  // P(k scatters) under the shipped fill model
  const pk = binomialPmf(cells, pScatterCell);
  let A = 0;
  for (let k = 0; k < pk.length; k++) A += retriggerSpins(k, retriggerTable) * pk[k];
  if (A >= 0.80) throw new Error(
    `retrigger offspring mean A=${A.toFixed(4)} — must be < 0.80 for headroom; ` +
    `>= 1.0 is a non-terminating feature`);
  return { A, lengthFactor: 1 / (1 - A) };
}
```

Threshold 0.80 rather than 1.0 because `E[T] = 1/(1−A)` blows up hyperbolically: at `A = 0.9` the
feature is 10× the award and the RTP is 10× what a naive reading of the config suggests.
`[ESTIMATE]` on the 0.80; the `A < 1` boundary itself is `[DERIVED]`.

Run this gate for **every bet mode**, including modes that only exist in the front end.

But the *multiplier* is a function of the spin index, so `E[feature win] ≠ E[T] × E[m] × RTP_base`
naively — you need the survival probability per index:

```
E[feature win] = RTP_base × Σ_{j=1..400} P(spin j occurs) × m_j
```

`P(spin j occurs)` comes from a two-dimensional DP over (spin index, spins remaining). Exact,
~400×460 states, milliseconds to evaluate:

```js
function featureStats(award, pRe0, pRe5, pRe10, MAXS = 400, LCAP = 460) {
  let dist = new Float64Array(LCAP + 1); dist[award] = 1;
  let ET = 0, sumMult = 0, mult = 2;
  for (let j = 1; j <= MAXS; j++) {
    let pAlive = 0; for (let l = 1; l <= LCAP; l++) pAlive += dist[l];
    if (pAlive < 1e-15) break;
    ET += pAlive; sumMult += pAlive * mult;
    const nx = new Float64Array(LCAP + 1); nx[0] = dist[0];
    for (let l = 1; l <= LCAP; l++) { const p = dist[l]; if (!p) continue;
      nx[Math.min(LCAP, l - 1)]      += p * pRe0;
      nx[Math.min(LCAP, l - 1 + 5)]  += p * pRe5;
      nx[Math.min(LCAP, l - 1 + 10)] += p * pRe10; }
    dist = nx; mult = Math.min(5000, mult + 3);
  }
  return { ET, sumMult, avgMult: sumMult / ET };
}
```

Results `[DERIVED]`:

| Award | E[spins] | Σⱼ P(j)·mⱼ | avg multiplier | E[feature win] |
|---|---|---|---|---|
| 10 (3 SC) | 14.979 | 440.131 | 29.38 | **99.669×** |
| 12 (4 SC) | 17.975 | 608.932 | 33.88 | 137.894× |
| 15 (5 SC) | 22.469 | 912.620 | 40.62 | 206.665× |

Blended over the trigger mix: **E[feature win | trigger] = 103.386×**. Measured mean bonus
99.55× (that figure is the 3-scatter/natural-trigger mix in our sim harness; the 3-SC row, 99.669×,
is the direct comparison). `[MEASURED]` vs `[DERIVED]` — agreement to 0.1%.

```
Feature RTP = P(trigger) × E[feature win | trigger]
            = 0.007083826 × 103.386
            = 0.732365   →  73.2365%
```

Measured 73.30%. `[MEASURED]` vs `[DERIVED]`.

### 6.4 Total

```
RTP_total (analytic, uncapped) = 22.6453% + 73.2365% = 95.8818%
RTP_total (measured, 50M spins, capped at 10 000x) = 95.95%
```

The measured value is *higher* than the analytic uncapped value, which is impossible if the model
were exact — so the 0.07pp gap is model approximation plus Monte-Carlo noise, not the cap. The
95% interval on the measured value is ±0.49pp (§10), so 95.88% sits comfortably inside. **Report
the analytic number, use the simulation as the cross-check.** The residual sources of the gap:

1. Scatter-cap redistribution (2.2 × 10⁻⁶ of boards) `[DERIVED]`
2. Correlation between scatter count and ways win on the same board — a triggering board has 3+
   cells occupied by scatters, which slightly *reduces* its ways win. Sign is negative; magnitude
   ~0.3% of the trigger band. `[ESTIMATE]`
3. Monte-Carlo error ±0.49pp at 95% `[DERIVED]` — larger than the gap, so nothing else needs
   explaining.

---

## 7. §6 — RTP breakdown by feature

The breakdown must partition the RTP with no overlap and no gap.

### Chain Games RTP breakdown

| Component | Contribution | Share of RTP | Source |
|---|---|---|---|
| Base game ways wins — 3-reel chains | 0.2562% | 0.27% | `[DERIVED]` |
| Base game ways wins — 4-reel chains | 1.5846% | 1.65% | `[DERIVED]` |
| Base game ways wins — 5-reel chains | 20.8045% | 21.70% | `[DERIVED]` |
| **Base game subtotal** | **22.6453%** | **23.62%** | `[DERIVED]` |
| Free spins — the awarded spins only | 25.9118% | 27.03% | `[DERIVED]` |
| Free spins — retriggered spins | 47.3247% | 49.36% | `[DERIVED]` |
| **Feature subtotal** | **73.2365%** | **76.38%** | `[DERIVED]` |
| Max-win cap truncation | −0.000% | 0.00% | `[MEASURED]`, §9 |
| **Total** | **95.8818%** | **100%** | |

Retrigger split derivation `[DERIVED]`. Set `A = 0` (no retriggers). Each award length then has a
deterministic multiplier sum `Σ_j m_j` with `m_j = 2 + 3(j−1)`:

```
award 10 :  2+5+8+11+14+17+20+23+26+29                    = 155
award 12 :  155 + 32 + 35                                  = 222
award 15 :  222 + 38 + 41 + 44                             = 345

blended over the trigger mix (91.319% / 8.101% / 0.580%)   = 161.5297
E[feature | no retrigger] = 161.5297 × 0.2264527           = 36.5788x
RTP from the awarded spins = 0.007083826 × 36.5788         = 25.9118%
RTP from retriggers        = 73.2365% − 25.9118%           = 47.3247%
```

**Retriggers carry 64.6% of the feature's value and 49.4% of the whole game's RTP.** Half the
game's return lives in a mechanic the config describes in one line.

That is the answer to the question `01-volatility-and-distribution-shaping.md` left open: the
additive multiplier *does* produce a tail, because retriggers multiply spin count and multiplier
together. It is also why §6.3.1 exists — a mechanic carrying half the RTP through a branching
process with `A = 0.33` is one careless weight change away from `A > 1`.

---

## 8. §7 — Hit frequency tables

Three distinct hit-frequency numbers, all required, frequently confused:

| Metric | Definition | Chain Games |
|---|---|---|
| **Base hit rate** | P(base spin's ways evaluation pays > 0) | 79.79% `[DERIVED]` |
| **Overall hit rate** | P(a paid round returns > 0, incl. feature) | 80.03% `[MEASURED]` |
| **Meaningful hit rate** | P(round returns ≥ 1× total bet) | 4.84% `[MEASURED]` |

The third one is the one that describes the player's experience and it is almost never published.
Ours: 100% − 19.97% (dead) − 75.19% (0–1×) = 4.84%. `[MEASURED]`

### Computing base hit rate exactly

Simulation is unnecessary here too. A reel's *relevant state* is which paying symbols are
"present" (own symbol or wild in the reel). Enumerate the 1287 multisets of 5 cells over 9
symbols, map each to a 7-bit present-mask (a wild sets all bits), aggregate by multinomial
probability, then run a subset DP over the 128 alive-sets across reels:

```js
// present-mask distribution for one reel, exact
const maskDist = new Float64Array(1 << 7);
enumerateMultisets(5, SYMS, (counts, prob) => {
  let mask = counts[WILD] > 0 ? 0x7F : 0;
  if (!counts[WILD]) PAYIDS.forEach((id,i) => { if (counts[id]) mask |= 1 << i; });
  maskDist[mask] += prob;                       // multinomial 5!/(∏n!) ∏p^n
});
// chain DP: alive set after each reel
let state = new Float64Array(128); state[0x7F] = 1;
for (let reel = 1; reel <= 3; reel++) {
  const nx = new Float64Array(128);
  for (let a = 0; a < 128; a++) if (state[a])
    for (let mk = 0; mk < 128; mk++) if (maskDist[mk]) nx[a & mk] += state[a] * maskDist[mk];
  state = nx;
}
// after 3 reels: any mid/high alive => win (they pay at 3).
// royals alive still need reel 4 to survive.
```

Result: `P(no ways win) = 0.20210068`, **hit rate 79.7899%, 1 in 1.2533**. `[DERIVED]`
`P(win already decided by reel 3 via a mid/high chain) = 42.3192%.` `[DERIVED]`

The gap to the 80.03% measured overall hit rate is the free-spins rounds: a triggering spin that
lost its ways evaluation still returns > 0 if any free spin pays. `[DERIVED]`

### Hit-frequency band table (the one that matters)

| Band | Frequency | 1 in | Share of RTP |
|---|---|---|---|
| 0× (dead) | 19.97% | 5.01 | 0.00% |
| 0–1× | 75.19% | 1.33 | 13.95% |
| 1–5× | 3.89% | 25.7 | 7.64% |
| 5–20× | 0.36% | 278 | 3.64% |
| 20–50× | 0.24% | 417 | 8.15% |
| 50–100× | 0.16% | 625 | 11.82% |
| 100–500× | 0.17% | 588 | 35.97% |
| 500–1000× | 0.015% | 6 667 | 10.71% |
| 1000×+ | 0.005% | 20 000 | 8.12% |

`[MEASURED]` — 5M base-game spins. **95.16% of spins pay ≤ 1×, carrying 13.95% of the RTP.**
0.17% of spins carry 35.97%. Every PAR sheet we ship must contain this table; it is the single
most diagnostic artefact in the document.

### Feature hit frequencies

| Event | Probability | 1 in |
|---|---|---|
| Free spins trigger (natural) | 0.00708383 | 141.17 `[DERIVED]` |
| — via 3 scatters | 0.00646891 | 154.59 `[DERIVED]` |
| — via 4 scatters | 0.000573855 | 1 742.60 `[DERIVED]` |
| — via 5 scatters | 0.0000388741 | 25 724 `[DERIVED]` |
| Retrigger on a given free spin | 0.0594 | 16.83 `[DERIVED]` |
| Win ≥ 1000× (per paid spin) | 0.0000498 | 20 080 `[MEASURED]` |
| Win ≥ 1000× (per bonus) | 0.00637 | 157 `[MEASURED]` |
| Max win 10 000× | < 2 × 10⁻⁸ | > 50 000 000 `[MEASURED]`, §9 |

---

## 9. §8 — Volatility index

### The formula labs use

```
σ  = sqrt( Σ_i P(i) · payout(i)²  −  RTP² )        standard deviation per unit bet
VI = z · σ                                          volatility index at confidence z
```

`z = 1.645` (90%), `1.96` (95%), `2.576` (99%). Land-based PAR sheets historically used 90%;
online submissions usually quote 95%. **State the z you used** — a VI without its confidence level
is meaningless, and the same game can be quoted with a 40% different VI by switching z.
`[OFFICIAL]` (Harrigan & Dixon, *PAR Sheets, probabilities, and slot machine play*, and the
GLI-11 volatility-index appendix.)

The CI on observed return over `n` rounds:

```
RTP_observed  ∈  RTP ± VI / sqrt(n)
```

### Chain Games

```
σ    = 17.73          [MEASURED], per spin, units of total bet
RTP  = 0.9595
E[X²] = σ² + μ² = 314.35 + 0.9207 = 315.27      [DERIVED]
CV   = σ / μ = 17.73 / 0.9595 = 18.48            [DERIVED]

VI@90% = 1.645 × 17.73 = 29.166
VI@95% = 1.960 × 17.73 = 34.751
VI@99% = 2.576 × 17.73 = 45.673
```

### Variance decomposition — which half of the game carries the volatility

`σ` alone does not say where the volatility lives. Decompose it. For a two-stage game
(base ways win `B`, feature win `F` occurring with probability `q`):

```
Var(total) = Var(B) + q·E[F²] − (q·E[F])²  + 2·Cov(B, q·F)
```
`[DERIVED]` — the covariance term is small here (a triggering board's ways win is only weakly
related to its feature outcome) and measures below 0.1% of total variance.

Measured, 3 000 000 spins against the real `math.js`: `[MEASURED]`

| Component | Mean | Variance | σ | Share of total variance |
|---|---|---|---|---|
| Base ways win | 0.226370 | 0.3533 | 0.594 | **0.112%** |
| Feature contribution | 0.7328 | 314.52 | 17.73 | **99.93%** |
| Feature payout given trigger | 103.53× | 33 860 | 184.0 | — |
| **Total spin** | 0.958070 | 314.73 | 17.741 | 100% |

Higher moments, same run: **skewness γ₁ = 72.86, excess kurtosis ≈ 9761.** `[MEASURED]`

Two consequences:

- **The base game contributes 23.6% of the RTP and 0.11% of the variance.** It is, statistically,
  a flat fee the player pays between features. Everything the player experiences as "this game is
  volatile" is the 1-in-141 feature. Reshaping the base game (the prescription in
  `01-volatility-and-distribution-shaping.md` §5.1) will barely move σ — it will move the *felt*
  experience, which is the point, but do not expect the volatility number to change.
- **Skewness 72.86 is why normal confidence intervals fail at small n** (§11.1). It is also why
  the `n = 1000` row below produces a negative lower bound.

| Rounds n | ± VI/√n @95% | Return interval |
|---|---|---|
| 1 000 | 109.89 pp | [−13.9%, 205.8%] |
| 10 000 | 34.75 pp | [61.2%, 130.7%] |
| 100 000 | 10.99 pp | [85.0%, 106.9%] |
| 1 000 000 | 3.48 pp | [92.5%, 99.4%] |
| 10 000 000 | 1.10 pp | [94.9%, 97.0%] |
| 100 000 000 | 0.35 pp | [95.6%, 96.3%] |

`[DERIVED]`

The `n = 1000` row producing a negative lower bound is not an arithmetic error; it is the normal
approximation failing. At small `n` for a distribution this skewed, the return distribution is
not remotely normal — it is a spike at ~0 with a long right tail. **Do not quote normal CIs below
about n = 10⁵ for a game with σ > 10.** Use the bootstrap or an exact bound (§10).

### Volatility class labels

| Class | σ per spin | CV | Typical hit rate |
|---|---|---|---|
| Low | < 3 | < 3 | 35–45% |
| Medium | 3–6 | 3–6 | 25–35% |
| High | 6–12 | 6–12 | 20–28% |
| Very high | 12–20 | 12–20 | 15–24% |
| Extreme | > 20 | > 20 | 12–20% |

`[ESTIMATE]` — no regulator defines these; each studio/aggregator has its own. Ours: **σ = 17.73,
CV = 18.48 → "Very high"**, but with an 80% hit rate, which does not belong anywhere on this
table. That mismatch is the diagnosis from `01-volatility-and-distribution-shaping.md` restated in
PAR-sheet form: **σ from an extreme-volatility game, hit rate from a low-volatility game.**

---

## 10. §9 — Max win analysis

Four numbers, all required, all different:

| Quantity | Definition | Chain Games |
|---|---|---|
| **Cap** | the hard ceiling applied by code | 10 000× `[MEASURED]` |
| **Theoretical max** | largest value the math can produce before the cap | 5 472 116× `[DERIVED]` |
| **Attainable max** | largest observed in the certification simulation | 7 702× in 50M spins `[MEASURED]` |
| **RTP truncated by cap** | RTP lost to clipping | ≤ 0.0006pp `[DERIVED]` |

### Theoretical max derivation `[DERIVED]`

Best possible board: 25 wilds. Every paying symbol then has 5 matching cells on all 5 reels, so
3125 ways each, and all seven pay simultaneously:

```
sum of 5-reel per-way pays = (4 + 5 + 6 + 26 + 35 + 140 + 250) × 0.003134
                           = 466 × 0.003134 = 1.460444
board win                  = 1.460444 × 3125 = 4563.89x
```

Maximum reachable multiplier: `m_j = 2 + 3(j-1)`, `maxSpins = 400`, so `m_max = 2 + 3×399 = 1199`
— the configured ceiling of 5000 is unreachable, a dead parameter. `[DERIVED]`

```
theoretical single-free-spin max = 4563.89 × 1199 = 5 472 106x
```

So the cap is not a truncation of an unreachable region — the math *can* exceed it by three orders
of magnitude. It just does so with probability ~10⁻³⁰.

P(all-wild board) = `(5/126)^25 = 3.4 × 10⁻³⁶`. `[DERIVED]` A useful sanity anchor: at 100 spins
per second continuously, that is 10²⁶ years.

### Cap truncation cost — how to bound it without observing a single cap hit

Zero cap hits in 50 000 000 spins. The **rule of three** gives the 95% upper confidence bound on
an unobserved event:

```
p_upper(95%) = 3 / n = 3 / 5×10^7 = 6.0 × 10^-8
```
`[OFFICIAL]` — standard result (Hanley & Lippman-Hand, 1983).

Bound the RTP loss:

```
RTP_lost  =  P(uncapped win > cap) × E[uncapped − cap | uncapped > cap]
```

We do not know the conditional excess, but we can bound it with the observed tail shape. The
bonus distribution's p99.99 is 3713× and its observed max in 500 000 bought features is 9104×;
a Pareto fit to the top 0.1% gives tail index α ≈ 2.1 `[ESTIMATE]`, so
`E[X − c | X > c] = c/(α−1) = 10000/1.1 = 9091×`. Then:

```
RTP_lost ≤ 6.0e-8 × 9091 = 5.5e-4  →  0.055pp  (95% upper bound)
```

That bound is loose. Tighten it by simulating *bonuses only* rather than spins: 500 000 bonuses
with zero cap hits gives `p_upper = 3/5e5 = 6e-6` per bonus, `× P(trigger) = 4.25e-8` per spin —
the same order. To get a bound below 0.01pp you need ~10⁷ bonuses. **Budget for that run; it is a
line item the lab will ask about.** `[ESTIMATE]`

### The reachability test

> A cap that is never reached in the certification run must be declared as such. A cap that is
> reached frequently must have its truncated RTP quantified and *included in the declared RTP*.

Ours: 7702× observed against a 10 000× cap in 50M spins; the 500 000-bought-feature run reached
9104×. Reachability ratio `cap / p99.99(bonus) = 10000 / 3713 = 2.69`. `[DERIVED]` That passes the
2–3× rule from `01-volatility-and-distribution-shaping.md`. The cap is honest: rare, but not a lie.

### Max-win probability — what to publish

| Threshold | Per spin | Per bonus | 1 in (spins) |
|---|---|---|---|
| ≥ 100× | 0.192% | ~30% | 521 `[MEASURED]` |
| ≥ 500× | 0.020% | ~2.9% | 5 000 `[MEASURED]` |
| ≥ 1 000× | 0.00498% | 0.637% | 20 080 `[MEASURED]` |
| ≥ 5 000× | ~4 × 10⁻⁷ | ~5 × 10⁻⁵ | ~2 500 000 `[ESTIMATE]` |
| = 10 000× (cap) | < 6 × 10⁻⁸ | < 6 × 10⁻⁶ | > 16 700 000 `[DERIVED]` |

---

## 11. §10 — Confidence intervals on simulated values

Every simulated number in the PAR sheet needs an interval. The method depends on what kind of
statistic it is.

### 11.1 A mean (RTP) — normal CI, and when it lies

```
SE = σ / sqrt(n)
CI_95 = mean ± 1.96 × SE
```

Chain Games at n = 5 × 10⁷, σ = 17.73:

```
SE = 17.73 / 7071.07 = 0.0025074
CI_95 = 95.95% ± 0.4915pp = [95.46%, 96.44%]
```
`[DERIVED]`

**Our 50-million-spin run cannot distinguish 95.95% from 96.0%, and barely from 95.5%.** Sample
sizes for a target precision:

```
n = (z σ / target)²
```

| Target half-width | n at σ = 17.73, 95% |
|---|---|
| ±1.00 pp | 1.21 × 10⁷ `[DERIVED]` |
| ±0.25 pp | 1.93 × 10⁸ `[DERIVED]` |
| ±0.10 pp | 1.21 × 10⁹ `[DERIVED]` |
| ±0.05 pp | 4.83 × 10⁹ `[DERIVED]` |

This is why the closed forms in §6 matter. 1.2 billion spins to reach ±0.10pp by brute force
versus seven multiplications for the exact answer.

**When the normal CI lies.** The CLT converges at rate `1/√n`, but the leading correction to the
normal quantile is the Edgeworth skewness term `γ₁/(6√n)`. Our payout distribution has
**γ₁ = 72.86** `[MEASURED]` (3M spins), so the relative distortion of a nominal 95% quantile is:

```
γ₁ / (6√n)  at n = 10^4 :  72.86 / 600      = 0.121   -> 12% distortion, CI is wrong
            at n = 10^6 :  72.86 / 6000     = 0.0121  -> 1.2%,  borderline
            at n = 10^8 :  72.86 / 60000    = 0.0012  -> 0.12%, fine
```
`[DERIVED]` Practical rule:

> The normal CI on RTP is trustworthy once the simulation has produced at least ~1000 independent
> observations from the band that carries the largest RTP share.

For us that band is 100–500× at frequency 0.17%, so `n ≥ 1000/0.0017 = 590 000` spins minimum for
the CI to be meaningful at all, and the ≥1000× band (8.12% of RTP, freq 0.005%) needs
`n ≥ 2 × 10⁷` before its contribution is stable. `[DERIVED]`

### 11.2 A proportion (hit rate, trigger frequency) — Wilson interval

Do not use the normal approximation for rare proportions; use Wilson:

```
                p̂ + z²/2n  ±  z·sqrt( p̂(1-p̂)/n + z²/4n² )
CI_Wilson  =    ──────────────────────────────────────────
                              1 + z²/n
```
`[OFFICIAL]` — Wilson 1927, the interval GLI-adjacent statistical appendices reference.

Chain Games hit rate, n = 5 × 10⁶, p̂ = 0.8003:

```
SE = sqrt(0.8003 × 0.1997 / 5e6) = sqrt(3.1964e-8) = 1.7879e-4
CI_95 ≈ 80.03% ± 0.035pp = [79.995%, 80.065%]
```
`[DERIVED]` — tight enough that the 79.79% analytic base hit rate is provably *different*, which
is the correct conclusion: they measure different things (§8).

Feature trigger at n = 5 × 10⁷, p̂ = 1/141:

```
count ≈ 354 610,  SE = sqrt(0.0070838 × 0.9929 / 5e7) = 1.1861e-5
relative SE = 0.167%  →  1 in 141.17 ± 0.24  at 95%
```
`[DERIVED]`

### 11.3 A rare-event probability — Poisson / Clopper–Pearson

For `k` observed events in `n` trials with `k` small, use the exact Poisson interval on the count:

```
k_lower = 0.5 × χ²(α/2; 2k)          k_upper = 0.5 × χ²(1-α/2; 2k+2)
```

Quick 95% factors, count → multiply/divide the observed rate: `[DERIVED]`

| k observed | 95% CI on count | relative width |
|---|---|---|
| 0 | [0, 3.69] | rule of three |
| 1 | [0.03, 5.57] | ×5.6 |
| 10 | [4.80, 18.4] | ×1.8 |
| 100 | [81.4, 121.6] | ±20% |
| 1 000 | [939, 1064] | ±6% |
| 10 000 | [9 804, 10 198] | ±2% |

**Rule: you need ~1000 observations of an event before its probability is worth publishing to two
significant figures.** Our `P(bonus ≥ 1000×) = 1 in 157` came from ~355 000 features → ~2261
events → 95% CI `[2168, 2354]` → **1 in 157 ± 3.3**. Publishable. `[DERIVED]`

### 11.4 Percentiles of a heavy tail — bootstrap, not normal

p99, p99.9, p99.99 of the bonus distribution have no closed-form SE. Use a nonparametric
bootstrap over the simulated bonus payouts:

```js
// 1000 bootstrap resamples of the bonus payout array, percentile of interest
function bootstrapPercentile(payouts, q, B = 1000) {
  const n = payouts.length, out = new Float64Array(B);
  for (let b = 0; b < B; b++) {
    const s = new Float64Array(n);
    for (let i = 0; i < n; i++) s[i] = payouts[(Math.random() * n) | 0];
    s.sort(); out[b] = s[Math.min(n - 1, Math.floor(q * n))];
  }
  out.sort();
  return { lo: out[Math.floor(0.025 * B)], hi: out[Math.floor(0.975 * B)] };
}
```

Rough guide for the SE of an empirical quantile `q` from `n` samples:
`SE(x_q) ≈ sqrt(q(1-q)/n) / f(x_q)`. For p99.99 from 500 000 bonuses, only 50 samples exceed the
quantile, so the interval is wide — expect ±25% or worse. Our p99.99 = 3713× is really
"3713× ± ~900×". `[ESTIMATE]` Publish it that way.

### 11.5 Variance reduction — get the same precision for less compute

Three techniques that work on slot math, in order of payoff:

1. **Conditional expectation (Rao–Blackwellisation).** Never simulate what you can integrate.
   Replace the base-game ways draw with its exact expectation (§6.1) and simulate only the
   feature's branching structure. Variance drops by the base game's entire contribution.
2. **Stratification on the trigger.** Simulate `N_base` non-triggering spins and `N_bonus`
   features separately, then recombine:
   `RTP = RTP_base_analytic + P(trigger) × mean(bonus_payouts)`. With `P(trigger) = 1/141`, this
   buys ~141× the tail resolution per unit of compute. This is what our `sim.js` bought-feature
   run already does; formalise it.
3. **Control variates.** Use the analytic base RTP `B = 0.2264527` as a control:
   `RTP_adj = RTP_sim − c(B_sim − B)` with `c = Cov(RTP_sim, B_sim)/Var(B_sim)`. Typically cuts
   variance 20–40% for free on a ways game. `[ESTIMATE]`

### 11.6 The simulation declaration block

Every PAR sheet carries this verbatim:

```
Simulation engine     simfast.js, integer path, shares src/math.js with the runtime
RNG                   xoshiro256** seeded from crypto.randomBytes, period 2^256-1
Seeds                 <list of seeds, one per shard>
Shards                <n threads> x <spins per thread>
Base run              50 000 000 spins
Feature run           500 000 bought features (3-scatter award)
Determinism           re-running with the listed seeds reproduces every figure exactly
Wall clock            <hh:mm>
Analytic cross-check  §6 closed form, agreement within 0.07pp
```

---

## 12. §11 — Bet modes and bonus buy

Every purchasable or modified bet mode is a separate RTP that must be declared separately.

| Mode | Cost (× base bet) | RTP | Hit rate | Max win | Source |
|---|---|---|---|---|---|
| Base | 1.0 | 95.88% | 79.79% base / 80.03% overall | 10 000× | `[DERIVED]`/`[MEASURED]` |
| Buy 3 SC (10 FS) | 104 | 95.84% | ~99.5% | 10 000× | `[DERIVED]` |
| Buy 4 SC (12 FS) | 144 | 95.76% | ~99.6% | 10 000× | `[DERIVED]` |
| Boost (3× scatter weight) | 3.0 | **101 191%** | 99.9% | 10 000× | `[MEASURED]`, §12.1 |

Buy RTP derivation `[DERIVED]`:

```
E[feature | 10 FS award] = 99.669x        (§6.3)
buy RTP @ 104x           = 99.669 / 104 = 0.958354  →  95.84%
fair price at 95.88% RTP = 99.669 / 0.95882 = 103.95x
```

Measured buy RTP 95.72%; analytic 95.84%. Check the gap against the measurement's own precision —
500 000 bought features, bonus payout σ = 184.0 `[MEASURED]`:

```
SE(mean bonus)  = 184.0 / sqrt(500 000) = 184.0 / 707.11 = 0.2602x
SE(buy RTP)     = 0.2602 / 104          = 0.002502  = 0.250pp
CI_95           = 95.72% +/- 0.49pp     = [95.23%, 96.21%]
```
`[DERIVED]` The analytic 95.84% is inside. Nothing to explain.

The chosen price of 104× is 0.05× above the exactly-fair price — effectively perfect.

The 4-scatter buy at 144× is slightly *worse* for the player (95.76% vs 95.84%). Fair price would
be `137.894 / 0.95882 = 143.82×`. Rounding to 144 costs the player 0.13pp. Acceptable, but the
PAR sheet must show both so the operator can see the modes are not equal-RTP. Several
jurisdictions and most aggregators require buy-mode RTP to be within a stated band of base RTP —
typically ±1pp. `[ESTIMATE]`

### 12.1 The boost mode: a worked example of why undeclared modes get games rejected

`BUY.boost` was carried as "RTP unknown" in the first draft of this document. It has now been
computed, and the result is the strongest argument in this whole reference for the discipline it
describes.

**What the mode does.** `engine.js:63` calls `grid.setScatterBoost(3)`, which rebuilds the fill
table with `scatter.weight × 3`, i.e. 2 → 6, `W` 126 → 130. Bet is tripled
(`engine.js:39 effectiveBet`). Nothing else changes. `[MEASURED]` `SLOT 1/src/grid.js:542-546`.

**What that does to the math.** `P(SC cell)` goes from 0.015873 to 0.046154 — and the boosted fill
table is used for *every* fill, including free-spin fills, because `fillSymbols` is set once on the
grid and never reverted for the duration of the feature. So the retrigger offspring mean becomes:

```
p = 6/130 = 0.046154 ,  n = 25 cells

P(0)=0.306873  P(1)=0.371217  P(2)=0.215545  P(3)=0.079960  P(4)=0.021280  P(5)=0.004325
P(k>=3) = 0.106365                                    ->  trigger 1 in 9.40

A = 5 × P(k=2) + 10 × P(k>=3)
  = 5 × 0.215545 + 10 × 0.106365
  = 1.077725 + 1.063650
  = 2.1414                                            SUPERCRITICAL
```
`[DERIVED]`

The feature no longer terminates. It runs until `maxSpins = 400`, by which time the multiplier is
`2 + 3×399 = 1199`. `[DERIVED]`

**Measured, against the real `math.js` with the boost table applied** — 60 000 spins `[MEASURED]`:

| Quantity | Base mode | Boost mode |
|---|---|---|
| Trigger rate | 1 in 141.17 | **1 in 9.53** |
| Retrigger offspring mean A | 0.3324 | **2.1414** |
| Avg feature length | 15.0 spins | **386.0 spins** (cap 400) |
| Features hitting the 10 000× cap | 0 in 355 000 | **96.36%** |
| Spins hitting the cap | 0 in 50 000 000 | **10.11%** |
| E[win per spin] | 0.959× | **1011.9×** |
| **RTP** | **95.88%** | **101 191%** |
| σ | 17.73 | 3014.88 |

**Boost mode returns 101 191% — the player wins roughly 1012× their (already tripled) stake per
spin, on average.** One in every ten boosted spins pays the 10 000× cap. A player who finds this
button empties the operator's float in minutes.

**Why nobody noticed.** `src/math.js` has no boost code path at all. `M.pick()` reads
`LF.CONFIG.SYMBOLS` directly (`math.js:20-25`); the boost lives entirely in `grid.js`, the
*renderer*. So `sim.js` and `simfast.js` have never simulated this mode. Every measured number in
this repository — 95.95% RTP, 1-in-141 trigger, σ 17.73 — describes a mode the player can turn off
with one tap. `[MEASURED]`

**The three failures, in the order they should be fixed:**

1. **The simulator and the runtime diverged.** The whole premise of sharing `math.js` between game
   and sim ("der gemessene RTP gilt 1:1 fürs echte Spiel", `math.js:5`) is defeated the moment a
   mode is implemented outside it. Move `setScatterBoost` into `math.js` as a mode parameter and
   delete the renderer's copy.
2. **No criticality gate.** §6.3.1 would have caught this at `A = 2.14` before the mode ever
   rendered.
3. **No per-mode RTP declaration.** §12's table had a blank cell. A blank cell in a PAR sheet is
   not "TBD" — it is an unbounded liability.

**The general rule this establishes, worth more than the specific bug:**

> Every code path that can change a symbol weight, a trigger threshold, a multiplier rule or a
> retrigger rule is a separate bet mode with its own RTP, its own criticality check and its own
> row in the PAR sheet — regardless of which file it lives in or whether it costs the player
> anything.

Front-end-only "modes" are the most dangerous kind precisely because the math team never sees them.

---

## 13. §12 — RNG and fairness statement

```
RNG algorithm         <name>, period, seeding source
Scaling method        how a raw 32/64-bit draw becomes a symbol index
Bias                  statement that scaling introduces no modulo bias
Outcome determination when in the round the outcome is fixed
Reseeding             policy and frequency
Cycling / background  whether the RNG free-runs between rounds
Test vectors          seed -> first 100 outputs, for the lab to reproduce
```

The scaling method is where real submissions fail. `Math.floor(rng() * total)` on a float is
acceptable if `rng()` produces a uniform in [0,1) with ≥53 bits; `raw % total` on a 32-bit integer
is **not** acceptable when `total` does not divide 2³² — it introduces modulo bias. Our
`M.pick()` uses `rng() * _cumTotal` with a float RNG, which is fine, but the linear scan over the
cumulative array must be documented as the selection method. `[MEASURED]` `src/math.js:27-32`

Required statements for online, mapped to GLI-19 clauses: `[OFFICIAL]` clause numbers,
`[ESTIMATE]` on the wording.

| Statement | Clause |
|---|---|
| The outcome of a round is determined when the round is committed; no later player action changes it | §4.6 |
| A disconnect mid-round preserves the outcome and the round is recoverable | §4.3 / §4.14 |
| Every RNG selection is equally likely; any designed non-uniformity is verified unbiased | §3.2.3 |
| Values discarded to remove bias are documented | §3.2.3 |
| Knowledge of one draw does not inform any other | §3.2.4 |
| The RNG is not influenced by bet size, player identity, balance or session history | §4.6 |
| No adaptive behaviour — probabilities do not respond to past results | §4.6 |
| Predicting the next output without full knowledge of algorithm and seed is computationally infeasible | §3.2.1, UKGC RTS 7A |

Our **documented discard** under §3.2.3 is the scatter cap: `math.js:107` rejects a scatter draw
once five are placed and resamples from `pickNoSc`. Frequency `2.18 × 10⁻⁶` of boards. That is a
legitimate, disclosable design non-uniformity — but only if it is disclosed. `[MEASURED]`

The no-adaptive-behaviour statement is worth making explicitly even though it is obviously true of
our implementation, because it is the single most common regulator question about a crypto-native
game.

---

## 14. Test lab submission

### 14.1 Which standard applies

| Standard | Scope | Relevant to us |
|---|---|---|
| **GLI-11** | Gaming devices in casinos (land-based cabinets) | the *math* chapters apply by analogy; hardware chapters do not |
| **GLI-19** | Interactive gaming systems (online) | **this is our standard** |
| GLI-33 | Event wagering | no |
| BMM / iTech / eCOGRA equivalents | same scope, different lab | interchangeable in practice |
| WLA / jurisdictional | Malta MGA, UKGC RTS, Ontario AGCO, Curaçao | layered on top |

`[OFFICIAL]` GLI publishes GLI-11 and GLI-19 as free PDFs. Online slot math is certified against
GLI-19 plus the target jurisdiction's technical standards; GLI-11 is where the *math report*
conventions (theoretical return, volatility index, top-award odds) originated and where the
vocabulary comes from.

### 14.2 The submission package

`[OFFICIAL]` from GLI's published submission-requirements document, plus `[ESTIMATE]` on
online-specific items:

| Item | Notes |
|---|---|
| Request letter on company letterhead | dated within one week of receipt |
| Complete source code | *entire* program, not a diff — even for a one-line change |
| Build instructions | must reproduce the submitted binary byte-for-byte |
| Signature/hash of every file | the lab verifies the binary matches the source |
| **Math report / PAR sheet** | this document |
| Paytable / help screens | exactly as the player sees them |
| Game rules document | player-facing rules, must match the math |
| RNG documentation + test vectors | or reference to a previously certified RNG |
| Simulation results | with seeds, so the lab can reproduce |
| List of configurable options | every RTP variant, every switch, and their allowed values |
| Previous certification reference | on a resubmission |
| Change log | on a resubmission, what changed and why |

**Reproducibility is the hard requirement.** The lab will re-run your simulation from your seeds
and expect the same numbers. If `simfast.js` and `math.js` can diverge — different rounding, a
different code path, a float-vs-integer difference — you fail. Our design (simulator and runtime
share `src/math.js`) is exactly right and should be stated prominently in the submission.

### 14.3 How the math report is structured for GLI

Order matters less than completeness, but the conventional order is: `[ESTIMATE]`

1. Cover page: game, version, hash, declared RTP, max win, date, author
2. Summary of key figures (one page — RTP, hit rate, volatility, max win, trigger rates)
3. Game rules restated formally (what pays, what triggers, in what order)
4. Symbol and reel tables
5. Paytable
6. Win table with probability × payout = contribution, summing to the declared RTP
7. Feature analysis, one subsection per feature
8. RTP reconciliation (the sum, explicitly, to the declared figure)
9. Volatility and distribution
10. Max win analysis
11. Simulation methodology, seeds, confidence intervals
12. Statement of configurable options and their RTPs
13. Appendices: full reel strips / weight matrices, raw histograms

Item 8 — the explicit reconciliation — is the one people forget. The lab wants a line that reads
`22.6453% + 73.2365% = 95.8818% = declared RTP` with nothing unaccounted for.

### 14.4 The clauses that actually constrain the math

`[OFFICIAL]` GLI-19 v3.0 clause numbers as published; GLI-11 requirements as summarised in the
v1.3→v2.0 rule-difference document and jurisdictional restatements.

| Clause | Requirement | What it means for our PAR sheet |
|---|---|---|
| **GLI-19 §4.7.1** | Minimum RTP must be met "using a strategy of play that provides the greatest return to the player over a period of continuous play" | If any player-selectable option raises RTP, the *highest* achievable RTP is the one evaluated — and any option that lowers it below the floor fails. Our boost mode is player-selectable and returns 101 191%; the "greatest return" strategy is *always press boost*. That is the number a lab would evaluate. |
| **GLI-19 §4.7.1** (progressives) | minimum computed at the **lowest** jackpot parameters over the game's lifetime, not average | n/a for us — no progressive |
| **GLI-19 §4.7.2** | if RTP is displayed, the artwork must state whether it is min, max or average | our help screen must say "95.88% average" and, if boost ships, disclose its own figure |
| **GLI-19 §4.6** | "The game shall not modify or discard outcomes selected by the RNG due to adaptive behavior… After selection of the game outcome, the game shall not display a 'near miss' where it makes a variable secondary decision which affects the result shown to the player." | our anticipation/tension logic (`TIMING.scatterTension`, `sweatSlow`) must be a pure function of the already-drawn board — it is, but the PAR sheet must say so |
| **GLI-19 §4.6** | no adapting feature likelihood or theoretical return based on award history | must be stated explicitly |
| **GLI-19 §4.3** | a game cycle spans one wager to the next; **linked feature games (free spins) are part of a single cycle**; wager subtracted immediately; no wager that would make the balance negative | our 400-spin feature is one cycle — relevant to the Stake `auto_close_disabled` setting (§16.2b) |
| **GLI-19 §4.2** | the default display on entry must not show the highest advertised award unless it was the player's last result | affects the idle/attract board |
| **GLI-19 §3.2.1** | the lab **must review the source** of all core-randomness, **scaling** and shuffling algorithms — black-box testing is not a substitute | `M.pick()`'s cumulative-scan scaling is in scope; document it |
| **GLI-19 §3.2.3** | every RNG selection equally likely; designed non-uniformity must be verified unbiased; **discarding values to remove bias is allowed if documented** | our scatter-cap rejection resample (§3) is exactly a documented discard — declare it |
| **GLI-19 §3.2.4** | knowing one draw must not inform future draws | seeded PRNG per session, state not exposed |
| **GLI-19 §3.2.2** | chi-square, overlaps, coupon-collector, runs, correlation, duplicate tests; **the supplier may not pre-select which tests apply** | supply raw RNG streams, not curated ones |
| **GLI-19 §4.14.1** | game recall for recent completed cycles: outcomes, funds, amounts wagered/won, player choices | must be implemented; not currently present |
| **GLI-19 App. B §2.3.2** | critical components verified by ≥128-bit cryptographic digest at least every 24 h | the build hash in §1 is the input to this |
| **GLI-11** | theoretical return floor of **75%**, "shall be met at all times", and met **at the lowest end of a non-linear paytable** | our paytable is linear in bet, so one figure covers all bet levels — state that |
| **GLI-11** | **top award must be attainable**; the near-miss rule "eliminates the possibility of simulating a near-miss where the odds of the top award symbol landing on the payline are limited but it frequently appears above or below the payline" | with independent weighted cells there is no above/below-payline weighting to abuse — a genuine structural advantage of Model B, worth saying |
| GLI-12 | advertised progressive must hit at least once in 100 000 000 games | n/a |
| AGCO (Ontario) | top-award odds worse than **17 000 000 : 1** must be disclosed to the player | ours: `< 6 × 10⁻⁸` = worse than 16 700 000 : 1 — **at the threshold**, so disclose |
| UKGC RTS | min 2.5 s spin, no autoplay, no turbo, no losses-disguised-as-wins celebration | our `TIMING` budget and the 0–1× band both interact with this |
| UK / DE / NL / BE | bonus buy prohibited or restricted | buy modes must be switchable off per jurisdiction |

**The §4.7.1 "greatest return strategy" clause is the one that converts our boost bug from a
liability into a certification failure.** It is not enough that the *base* mode returns 95.88%.
The evaluated figure is the best a player can do, and a player can press a button and get
101 191%.

### 14.5 Documented failure modes GLI publishes

`[OFFICIAL]` — listed as common certification failures for GLI-19 v3.0:

1. Games applying a secondary selection to modify displayed losing outcomes (near-miss violation)
2. Adaptive paytable behaviour based on award history
3. RNG source code that does not undergo full lab review
4. Games where the RNG output is not authoritative — client-side influence on outcomes
5. RTP not meeting the minimum using the lowest jackpot parameters

Item 4 is the structural risk in a PixiJS client game: if the browser determines the outcome, the
outcome is not authoritative. For real-money operation the math must run server-side (or, for
Stake Engine, be pre-generated and served — §16), with the client replaying a result it did not
choose. Our current architecture has `math.js` running in the browser. That is fine for a demo and
disqualifying for certification. `[MEASURED]`/`[ESTIMATE]`

### 14.6 Change management

`[OFFICIAL]` — "Any material change to RNG, paytables, or game logic triggers re-evaluation
requirements. Operators should maintain change logs mapped against certified components to
identify re-submission triggers before deployment."

Practical consequence: keep a per-file certified-hash manifest. Changing `config.js` weights is a
resubmission. Changing `ui.js` colours is not. Changing `grid.js` — which, as §12.1 shows, can
contain math — is a resubmission, and the fact that it can contain math is itself the problem.

---

## 15. What gets rejected

Ordered by how often it actually happens. `[ESTIMATE]` on ordering; each item is a real failure
mode.

1. **Help-screen paytable ≠ math paytable.** The single most common rejection. Ours is a live
   risk: `PAY_SCALE = 0.003134` means the config integers are not the payouts. Whatever the help
   screen prints must be derivable exactly. **Fix before submission: bake the scale in.**
2. **RTP declared ≠ RTP reconciled.** The win table does not sum to the declared figure, or sums
   to it only "approximately". A 0.07pp discrepancy like ours is fine *if explained*; unexplained
   it is a fail.
3. **Simulation not reproducible.** No seeds, or the simulator is a different code path from the
   game. 
4. **Undocumented configurable option.** A mode, toggle or RTP variant that exists in code but not
   in the report. Our `BUY.boost` was exactly this, and it turned out to return 101 191% (§12.1).
   The lesson generalises: an undeclared mode is not a paperwork problem, it is an unmeasured
   liability, and the reason it is unmeasured is the same reason it is dangerous.
5. **Non-terminating feature (supercritical retrigger).** A retrigger offspring mean `A ≥ 1`
   (§6.3.1). The game "works" in QA because `maxSpins` stops it; the RTP is nonetheless broken by
   three orders of magnitude. No lab will accept a feature whose length is determined by a safety
   cap rather than by its own probability structure.
6. **Dead or unreachable parameter.** `multiplier.max = 5000` when `2 + 3×399 = 1199` is the
   ceiling. Labs read the config. Either the parameter is wrong or the growth rule is, and both
   answers cost a resubmission cycle.
7. **Simulator and runtime are different code.** If the certified math model is not the code that
   runs in production, nothing measured means anything. Ours shares `math.js` — except for the
   boost, which lives in `grid.js` and was therefore never simulated.
8. **Top award not attainable.** If no RNG sequence produces the advertised max win, the game is
   misrepresenting itself. Ours is attainable (§10) — prove it in the report with the
   all-wild-board arithmetic, do not assert it.
9. **Rounding in the house's favour.** Any truncation of a payout must round toward the player or
   be provably neutral. Rounding must be applied once, at the end of the round, not per win line.
10. **Modulo bias in RNG scaling.** `raw % n` on an integer RNG when `n` does not divide 2³².
11. **Losses disguised as wins celebrated as wins.** A 0.4× return presented with full win
    animation and sound. UKGC and Ontario both address this; our 75.19% band of 0–1× wins makes
    this a *design* exposure, not just a compliance one.
12. **Near-miss engineering.** Deliberately over-weighting a symbol on the reel *above* or *below*
    the payline, or stopping the reel to show almost-wins more often than chance. Illegal
    essentially everywhere. Our anticipation logic must be driven only by the already-determined
    outcome, never by an intent to display a near miss.
13. **Outcome changes after commit.** Any code path where a player choice after the spin alters
    the result.
14. **Missing max-win cap disclosure.** If a cap exists it must be in the player-facing rules.
15. **Feature probabilities absent.** Trigger rates and retrigger rates must be stated numerically.
16. **Inconsistent bet-mode RTPs without declaration.** Our buy modes differ (95.84 / 95.76) —
    legal, but both must be published.

### The pre-submission self-audit

Run this against the build before anyone external sees it. Chain Games' current answers included.

| Check | Chain Games |
|---|---|
| Does every mode in the UI have a row in §11 with a number in it? | **NO** — boost had none |
| Is `A < 0.8` for every mode? | **NO** — boost A = 2.14 |
| Is every mode simulated by the same code the player runs? | **NO** — boost lives in `grid.js` |
| Does the analytic RTP equal the declared RTP exactly? | yes, 95.8818% |
| Is the simulated RTP inside its own CI of the analytic? | yes, 95.95% ± 0.49pp |
| Is every config parameter reachable? | **NO** — `multiplier.max = 5000`, ceiling is 1199 |
| Has the max win been observed at least once? | **NO** — 0 hits in 50M spins |
| Does the help screen paytable derive exactly from the math? | **NO** — `PAY_SCALE` not baked |
| Is there a documented rounding rule? | **NO** |
| Does every simulated figure carry an interval? | partially |

Eight of ten fail. That is normal for a build that has never been through this process, and it is
the entire argument for having the checklist.

---

## 16. Stake Engine publication requirements

Stake Engine does not want a PAR sheet as such. It wants **pre-generated outcomes**. This changes
the shape of the deliverable in a way that is easy to underestimate.

### 16.1 The model

`[OFFICIAL]` — `stakeengine.github.io/math-sdk`.

> All possible game outcomes must be generated ahead of time and stored in compressed files before
> a game can be published.

You do not ship a math engine to Stake. You ship a **library of pre-simulated rounds** plus a
weighted lookup table that selects among them. The RGS draws a row from the lookup table; the row
names a simulation id; the id resolves to a stored event list and a payout multiplier. The game
front-end replays the stored events.

Consequence: our `math.js` runtime model (draw symbols live) is **not** the Stake model. Porting
means generating N rounds offline and publishing them.

### 16.2 Required files

All in `library/publish_files/`. `[OFFICIAL]`

**`index.json`** — strictly enforced shape:

```json
{
  "modes": [
    {
      "name": "base",
      "cost": 1.0,
      "events": "books_base.jsonl.zst",
      "weights": "lookUpTable_base.csv"
    },
    {
      "name": "bonus",
      "cost": 104.0,
      "events": "books_bonus.jsonl.zst",
      "weights": "lookUpTable_bonus.csv"
    }
  ]
}
```

**Lookup table CSV** — three columns of unsigned integers, no header:

```
simulation number, round probability (weight), payout multiplier
1,199895486317,0
2,25668581149,20
3,126752606,140
```

The payout multiplier is an **integer**. Stake's convention is that the multiplier is expressed in
hundredths (i.e. `20` = 0.20×, `140` = 1.40×) — confirm against the SDK for the exact scale before
generating, because getting this wrong scales the whole game's RTP by 100. `[ESTIMATE]`

**Books** — `.jsonl.zst`, one JSON object per line, three required keys. A Chain Games round
would serialise roughly as:

```json
{"id": 4711, "payoutMultiplier": 3920, "events": [
  {"index": 0, "type": "reveal", "board": [["K","W","J","Q","BOSS1"],["K","K","SC","J","Q"],["W","K","Q","J","J"],["K","Q","BOSS2","W","J"],["K","J","Q","CUFFS","SC"]]},
  {"index": 1, "type": "winInfo", "wins": [{"symbol": "K", "reels": 5, "ways": 108, "amount": 135}], "totalWin": 135},
  {"index": 2, "type": "freeSpinTrigger", "scatters": 3, "spinsAwarded": 10},
  {"index": 3, "type": "updateGlobalMult", "multiplier": 2},
  {"index": 4, "type": "setTotalWin", "amount": 3920},
  {"index": 5, "type": "finalWin", "amount": 3920}
]}
```
`[ESTIMATE]` on the event vocabulary — take the exact `type` names from the SDK's `ways` sample
game rather than inventing them; the front-end SDK dispatches on them.

`[OFFICIAL]` — "The three JSON key fields: id, events, payoutMultipler are required for every
round returned." (Note the typo `payoutMultipler` appears in the official docs; the actual key is
`payoutMultiplier` — verify against the SDK.)

**Hard constraint:** the third CSV column must exactly match `payoutMultiplier` in the book for
the same id. A mismatch fails publication. `[OFFICIAL]`

### 16.2b The BetMode object — the SDK's version of §11

`[OFFICIAL]` — `math_docs/gamestate_section/configuration_section/betmode_overview`.

| Field | Type | Meaning |
|---|---|---|
| `name` | str | mode identifier, appears in `index.json` |
| `cost` | float | bet wager multiplier |
| `rtp` | float | **target** RTP for this mode — the optimiser drives weights to hit it |
| `max_win` | float | payout cap for this mode |
| `auto_close_disabled` | bool | `False` → RGS calls `/endround` automatically; `True` → the front end must close, which is what lets a player resume an interrupted feature |
| `is_feature` | bool | front end keeps this bet-mode selected on the next spin |
| `is_buybonus` | bool | front end treats it as a direct purchase |
| `distributions` | list[Distribution] | how the mode's simulations are split by outcome type |

Each `Distribution` `[OFFICIAL]`:

| Field | Meaning |
|---|---|
| `criteria` | one-word name for the outcome class (`"0"`, `"basegame"`, `"freegame"`, `"wincap"`) |
| `quota` | share of this mode's simulations that must satisfy the criteria; auto-normalised, min 1 sim |
| `win_criteria` | optional exact payout the simulation must produce — commonly `0.0` or `self.wincap` |
| `conditions.reel_weights` | reelset weighting for this class |
| `conditions.force_wincap` | force the simulation to reach the cap |
| `conditions.force_freegame` | force the feature to trigger |

**`force_wincap` is the answer to §10's problem.** Our 50-million-spin run never produced a
10 000× outcome, so a naively generated Stake library would not contain one and the declared max
win would be a lie. The SDK's intended solution is a dedicated `wincap` distribution with
`force_wincap: True` and `win_criteria: self.wincap`, given a tiny quota. The optimiser then
assigns it the weight that reproduces the intended max-win frequency. Our Chain Games port must
include such a distribution.

Mapping our modes:

```python
BetMode(name="base",  cost=1.0,   rtp=0.9588, max_win=10000, is_buybonus=False,
        distributions=[
            Distribution(criteria="wincap",   quota=0.001, win_criteria=self.wincap,
                         conditions={"reel_weights": ..., "force_wincap": True,  "force_freegame": True}),
            Distribution(criteria="freegame", quota=0.20,
                         conditions={"reel_weights": ..., "force_wincap": False, "force_freegame": True}),
            Distribution(criteria="basegame", quota=0.60,
                         conditions={"reel_weights": ..., "force_wincap": False, "force_freegame": False}),
            Distribution(criteria="0",        quota=0.19,  win_criteria=0.0,
                         conditions={"reel_weights": ..., "force_wincap": False, "force_freegame": False}),
        ])
BetMode(name="bonus", cost=104.0, rtp=0.9584, max_win=10000, is_buybonus=True,  ...)
BetMode(name="bonus4",cost=144.0, rtp=0.9576, max_win=10000, is_buybonus=True,  ...)
```
`[ESTIMATE]` on the quota values — they control *simulation diversity*, not the shipped
probabilities (those come from the optimised weights), so over-sampling the rare classes is
correct and deliberate. Give the `0`-win class a quota far below its 19.97% shipped frequency;
you do not need 200 000 distinct ways to render an empty board.

### 16.3 The optimisation step

The SDK's optimiser adjusts the **weights** column so the weighted mean payout hits the target
RTP. This means:

```
RTP = Σ_i  w_i × payout_i  /  Σ_i w_i
```

and the tuning knob at publication time is `w`, not the symbol weights. `[OFFICIAL]`

That is a genuinely different tuning workflow from ours. It also means the distribution shape is
directly editable: you can reweight the lookup table to move RTP between bands without touching
the game math at all. For the body/tail problem in
`01-volatility-and-distribution-shaping.md`, this is a very sharp tool — reweight the 0–1× rows
down and the 5–50× rows up, hold RTP constant, and the shape changes with zero code change.

### 16.4 Volume

`[OFFICIAL]` — "Production-ready games typically require 100k+ simulations per mode."

100 000 rounds per mode is the floor for outcome diversity. For a game with our tail
(P(≥1000×) = 1 in 20 080), 100 000 base rounds contains ~5 rounds above 1000×, which is not enough
distinct big-win experiences — a player who hits one twice sees the identical replay. **Target
10⁶–10⁷ rounds for the base mode of a high-volatility game**, and check the duplicate rate in the
top band explicitly. `[ESTIMATE]`

### 16.5 Our porting checklist

| Step | Status |
|---|---|
| Generate N base rounds via `math.js` under a seeded RNG, capture the event stream | TODO |
| Serialise events to the SDK's event schema (reveal / win / freespin / multiplier events) | TODO |
| Emit `books_base.jsonl` + zstd compress | TODO |
| Build `lookUpTable_base.csv` with uniform weights, then run the optimiser to 95.88% | TODO |
| Run the §6.3.1 criticality gate on every mode before generating anything | **do first** |
| Repeat per bet mode (base, buy 3SC, buy 4SC) — **boost excluded until fixed, §12.1** | TODO |
| Verify CSV column 3 == book `payoutMultiplier` for all ids | TODO |
| Verify max win in the published set reaches the declared 10 000× at least once | TODO |
| Write `index.json` with all four modes and their costs | TODO |

The second-to-last row is the one that bites: our 50M-spin run never hit 10 000×. If the published
outcome library never contains a 10 000× round, then **10 000× is not the max win — the largest
value in the library is.** Either declare the real library maximum, or deliberately include a
max-win round and weight it correctly. `[DERIVED]`

---

## 17. The filled template — Chain Games PAR sheet v1.0

Copy this block for every game. Fields marked `<>` are per-game.

```
================================================================================
PROBABILITY ACCOUNTING REPORT
================================================================================
§1  IDENTIFICATION
    Game                 Chain Games
    Game ID              chaingames
    Math version         1.0.0
    Source hash          <sha256(src/math.js || src/config.js)>
    Date                 <yyyy-mm-dd>
    Author               <name>
    Grid                 5x5, 3125 ways, LTR, no tumble, MIN_WAYS_REELS = 3
    Reel model           independent weighted cells, identical table on all reels
    Declared RTP         95.8818%   (analytic; simulated 95.95% +/- 0.49pp)
    Max win              10 000x total bet (hard cap)
    Volatility           sigma 17.73, CV 18.48, VI@95% 34.75  -> Very high
    Bet range            0.10 - 100.00
    Bet modes            base | buy3 104x | buy4 144x | boost 3x  [boost RTP 101191% - BROKEN]

§2  SYMBOLS                                       (W = 126)
    id        class    weight   P(cell)      pays@3   pays@4   pays@5
    K         royal      26     0.20634921      -     0.003134  0.012536
    Q         royal      24     0.19047619      -     0.003761  0.015670
    J         royal      22     0.17460317      -     0.004701  0.018804
    CUFFS     mid        16     0.12698413  0.002507  0.012536  0.081484
    WHISKEY   mid        13     0.10317460  0.003134  0.015670  0.109690
    BOSS1     high       10     0.07936508  0.006268  0.043876  0.438760
    BOSS2     high        8     0.06349206  0.009402  0.078350  0.783500
    W         wild        5     0.03968254   substitutes all paying symbols, no own pay
    SC        scatter     2     0.01587302   triggers free spins, no pay, cap 5/board

§3  REELS
    Weight matrix identical on reels 1-5 (see §2). No strips.
    Scatter placement: rejection-resample above 5 per board (perturbation 2.18e-6).

§4  PAYTABLE
    Per way, x total bet. Values above are final (PAY_SCALE already applied).

§5  WIN TABLE  (base game, exact)
    symbol   E[ways3]  E[ways4]  E[ways5]   RTP@3      RTP@4      RTP@5      total
    K        0.453575  0.557969  2.817123   0.00000%   0.17487%   3.53155%   3.70641%
    Q        0.412096  0.474237  2.018307   0.00000%   0.17835%   3.16269%   3.34104%
    J        0.368309  0.394617  1.411940   0.00000%   0.18551%   2.65501%   2.84052%
    CUFFS    0.232568  0.193807  0.401878   0.05831%   0.24296%   3.27466%   3.57592%
    WHISKEY  0.168609  0.120435  0.185934   0.05284%   0.18872%   2.03951%   2.28108%
    BOSS1    0.111901  0.066608  0.074723   0.07014%   0.29225%   3.27854%   3.64093%
    BOSS2    0.079647  0.041088  0.036535   0.07488%   0.32192%   2.86255%   3.25936%
    TOTAL                                   0.25617%   1.58459%  20.80452%  22.64527%

§6  RTP RECONCILIATION
    Base game ways                                        22.6453%
      of which 3-reel                                      0.2562%
      of which 4-reel                                      1.5846%
      of which 5-reel                                     20.8045%
    Free spins                                            73.2365%
      of which awarded spins                              25.9118%
      of which retriggered spins                          47.3247%
    Max-win cap truncation                                -0.0000%
    ------------------------------------------------------------
    DECLARED RTP                                          95.8818%

§7  HIT FREQUENCY
    Base ways hit                    79.7899%   1 in 1.2533   [analytic]
    Overall round hit                80.03%     1 in 1.2495   [simulated]
    Hit >= 1x total bet               4.84%     1 in 20.7     [simulated]
    Free spins trigger                0.708383% 1 in 141.17   [analytic]
    Retrigger per free spin           5.94%     1 in 16.83    [analytic]
    Band table                        see §7 of the reference doc

§8  VOLATILITY
    sigma 17.73  E[X^2] 315.27  CV 18.48
    VI@90% 29.17   VI@95% 34.75   VI@99% 45.67
    Class: Very high (sigma), Low (hit rate) -- MISMATCH, see design notes

§9  MAX WIN
    Cap                       10 000x
    Theoretical max            5 472 106x  (25-wild board 4563.89x  x  mult 1199)
    Attainable max observed        7 702x  in 50 000 000 spins
    Bonus max observed             9 104x  in 500 000 bought features
    P(cap)                       < 6.0e-8  (rule of three, 0 hits in 5e7)
    RTP truncated               <= 0.055pp (95% upper bound)
    Reachability ratio              2.69   (cap / bonus p99.99 3713x)  PASS

§10 SIMULATION
    Engine        simfast.js integer path, shares src/math.js with runtime
    Base run      50 000 000 spins    RTP 95.95% +/- 0.4915pp @95%
    Feature run   500 000 bought features
    Bucket run     5 000 000 base spins
    Seeds         <list>
    Analytic cross-check: 95.8818% vs 95.95% simulated -- inside CI

§11 BET MODES
    mode      cost     RTP         A (criticality)  note
    base      1.0      95.8818%    0.3324  PASS     analytic
    buy3      104x     95.8354%    0.3324  PASS     fair price 103.95x
    buy4      144x     95.7600%    0.3324  PASS     fair price 143.82x
    boost     3.0      101191%     2.1414  FAIL     *** SUPERCRITICAL - DO NOT SHIP ***
                                                     scatter w 2->6, A>1, feature runs to
                                                     maxSpins 400, 96.4% of features hit
                                                     the 10 000x cap. Not modelled by
                                                     src/math.js at all (lives in grid.js).

§12 RNG
    <algorithm, period, seeding, scaling method, test vectors>
    Selection: cumulative-weight linear scan, M.pick(), src/math.js:27

§13 CHANGE LOG
    1.0.0  initial
================================================================================
```

---

## 18. The generator — produce the PAR sheet from the build

The PAR sheet must be *generated*, never hand-maintained, or it will drift from the code. The
generator is roughly 300 lines and has four stages.

```js
// par.js -- run: node par.js > par-sheet.txt
const LF = require('./src/config.js');
const M  = require('./src/math.js');

// ---- stage 1: analytic tables (no simulation) --------------------------
const C = LF.CONFIG, W = C.SYMBOLS.reduce((a,s)=>a+s.weight,0);
const P = {}; C.SYMBOLS.forEach(s => P[s.id] = s.weight / W);
const v = P[C.SYMBOLS.find(s=>s.kind==='wild').id];
const R = C.ROWS;

function analyticBaseRTP() {
  let total = 0; const rows = [];
  for (const s of C.SYMBOLS) {
    if (!s.pays) continue;
    const m = P[s.id] + v, EN = R * m, dead = (1 - m) ** R;
    const e = {}; let c = 0;
    for (let n = C.MIN_WAYS_REELS; n <= C.COLS; n++) {
      e[n] = (n === C.COLS) ? EN ** n : (EN ** n) * dead;
      c += M.waysPay(s, n) * e[n];              // waysPay already applies PAY_SCALE
    }
    total += c; rows.push({ id: s.id, m, EN, dead, e, c });
  }
  return { total, rows };
}

// ---- stage 2: exact hit rate + scatter distribution --------------------
//   present-mask enumeration + subset DP  (see section 8)
//   binomial scatter distribution         (see section 6.3)

// ---- stage 3: feature DP ----------------------------------------------
//   featureStats(award, pRe0, pRe5, pRe10)    (see section 6.3)

// ---- stage 4: simulation for the things that have no closed form ------
//   bucket histogram, sigma, percentiles, max observed, cap hits
//   -> attach Wilson / Poisson / bootstrap intervals to each
```

Acceptance gates the generator should enforce and fail the build on: `[ESTIMATE]`

| # | Gate | Threshold | Chain Games |
|---|---|---|---|
| G1 | analytic RTP vs declared | exact match | PASS |
| G2 | simulated RTP vs analytic | inside the simulation's own 95% CI | PASS |
| G3 | win table column sum vs declared RTP | exact to 4 dp | PASS |
| G4 | **retrigger offspring mean, every mode** | `A < 0.80` | **FAIL** (boost 2.14) |
| G5 | every mode reachable in the UI has a declared RTP | no nulls | **FAIL** (boost) |
| G6 | every mode is simulated by the runtime's own code | no renderer-only math | **FAIL** (boost) |
| G7 | every config parameter is reachable | no dead ceilings | **FAIL** (`multiplier.max`) |
| G8 | max win observed | ≥1 in the cert run or forced into the published library | **FAIL** |
| G9 | mode RTP spread | all modes within ±1pp of base | **FAIL** (boost) |
| G10 | bucket histogram present | all 9 bands | PASS |
| G11 | every simulated figure has an interval | no bare point estimates | partial |
| G12 | player-facing paytable derives from the math | byte-exact | **FAIL** (`PAY_SCALE`) |

G4 is the cheapest gate in the list — one binomial and a dot product — and it is the one that
would have caught the most expensive defect. Put it first in the build script.

Reference implementation of G4, generalised beyond our retrigger table:

```js
// A = sum over scatter counts k of  spinsAdded(k) * P(k on one free spin)
function offspringMean(cfg) {
  const W = cfg.SYMBOLS.reduce((a, s) => a + s.weight, 0);
  const p = cfg.SYMBOLS.find(s => s.kind === 'scatter').weight / W;
  const n = cfg.COLS * cfg.ROWS;
  const rt = cfg.FREESPINS.retriggerByScatters || {};
  let A = 0, tail = 1;
  const pmf = k => {                       // binomial pmf, cells independent
    let c = 1; for (let i = 0; i < k; i++) c = c * (n - i) / (i + 1);
    return c * p ** k * (1 - p) ** (n - k);
  };
  const kMax = Math.min(n, cfg.MAX_SCATTERS ?? n);
  for (let k = 0; k < kMax; k++) { const pk = pmf(k); tail -= pk; A += spinsAdded(k, rt) * pk; }
  A += spinsAdded(kMax, rt) * tail;        // MAX_SCATTERS absorbs the upper tail
  return A;
}
function spinsAdded(k, rt) { let a = 0; for (const t in rt) if (k >= +t) a = rt[t]; return a; }
```

---

## BUILD PARAMETERS

```json
{
  "parSheetSections": [
    "identification", "symbols", "reels", "paytable", "winTable",
    "rtpBreakdown", "hitFrequency", "volatility", "maxWin",
    "confidenceIntervals", "betModes", "rng", "changeLog"
  ],
  "chainGames": {
    "grid": { "cols": 5, "rows": 5, "ways": 3125, "minWaysReels": 3, "tumble": false },
    "reelModel": "independentWeightedCells",
    "totalWeight": 126,
    "payScale": 0.003134,
    "symbols": {
      "K":       { "weight": 26, "p": 0.20634921, "m": 0.24603175, "pays": { "4": 1,   "5": 4   }, "rtpContrib": 0.0370641 },
      "Q":       { "weight": 24, "p": 0.19047619, "m": 0.23015873, "pays": { "4": 1.2, "5": 5   }, "rtpContrib": 0.0334104 },
      "J":       { "weight": 22, "p": 0.17460317, "m": 0.21428571, "pays": { "4": 1.5, "5": 6   }, "rtpContrib": 0.0284052 },
      "CUFFS":   { "weight": 16, "p": 0.12698413, "m": 0.16666667, "pays": { "3": 0.8, "4": 4,  "5": 26  }, "rtpContrib": 0.0357592 },
      "WHISKEY": { "weight": 13, "p": 0.10317460, "m": 0.14285714, "pays": { "3": 1,   "4": 5,  "5": 35  }, "rtpContrib": 0.0228108 },
      "BOSS1":   { "weight": 10, "p": 0.07936508, "m": 0.11904762, "pays": { "3": 2,   "4": 14, "5": 140 }, "rtpContrib": 0.0364093 },
      "BOSS2":   { "weight": 8,  "p": 0.06349206, "m": 0.10317460, "pays": { "3": 3,   "4": 25, "5": 250 }, "rtpContrib": 0.0325936 },
      "W":       { "weight": 5,  "p": 0.03968254, "substitutes": true, "pays": null },
      "SC":      { "weight": 2,  "p": 0.01587302, "capPerBoard": 5, "pays": null }
    },
    "rtp": {
      "analyticTotal": 0.958818,
      "analyticBase": 0.2264527,
      "analyticFeature": 0.732365,
      "measuredTotal": 0.9595,
      "measuredBase": 0.2265,
      "measuredFeature": 0.7330,
      "base3reel": 0.0025617,
      "base4reel": 0.0158459,
      "base5reel": 0.2080452,
      "featureAwardedSpins": 0.259118,
      "featureRetriggeredSpins": 0.473247,
      "retriggerShareOfFeature": 0.6462,
      "retriggerShareOfTotalRtp": 0.4936
    },
    "hitRate": {
      "baseAnalytic": 0.797899,
      "overallMeasured": 0.8003,
      "atLeast1xMeasured": 0.0484,
      "pNoWinAnalytic": 0.20210068
    },
    "scatter": {
      "pCell": 0.01587302,
      "cells": 25,
      "dist": { "0": 0.6703143, "1": 0.2702880, "2": 0.0523138, "3": 0.00646891, "4": 0.000573855, "5": 0.0000388741 },
      "pTrigger": 0.007083826,
      "oneInTrigger": 141.17,
      "triggerMix": { "3sc": 0.91319, "4sc": 0.08101, "5sc": 0.00580 },
      "expectedAward": 10.191
    },
    "feature": {
      "retriggerOffspringMean": 0.3324073,
      "lengthMultiplier": 1.497919,
      "award10": { "expectedSpins": 14.9792, "sumPjMj": 440.1308, "avgMult": 29.3828, "expectedWinX": 99.669 },
      "award12": { "expectedSpins": 17.9750, "sumPjMj": 608.9324, "avgMult": 33.8766, "expectedWinX": 137.894 },
      "award15": { "expectedSpins": 22.4688, "sumPjMj": 912.6195, "avgMult": 40.6172, "expectedWinX": 206.665 },
      "blendedExpectedWinX": 103.386,
      "measuredMeanBonusX": 99.55,
      "measuredMedianBonusX": 47.12,
      "measuredP99X": 823, "measuredP999X": 1971, "measuredP9999X": 3713
    },
    "volatility": {
      "sigmaPerSpin": 17.73,
      "cv": 18.48,
      "eX2": 315.27,
      "vi90": 29.166, "vi95": 34.751, "vi99": 45.673,
      "class": "veryHigh"
    },
    "maxWin": {
      "capX": 10000,
      "theoreticalMaxX": 5472106,
      "allWildBoardX": 4563.89,
      "maxReachableMultiplier": 1199,
      "configuredMultiplierMax": 5000,
      "observedMaxX": 7702,
      "observedMaxBonusX": 9104,
      "capHitsIn50M": 0,
      "pCapUpper95": 6.0e-8,
      "rtpTruncatedUpperPp": 0.055,
      "reachabilityRatio": 2.69
    },
    "betModes": {
      "base":  { "cost": 1,   "rtp": 0.958818 },
      "buy3":  { "cost": 104, "rtp": 0.958354, "fairPriceX": 103.95, "measuredRtp": 0.9572 },
      "buy4":  { "cost": 144, "rtp": 0.957600, "fairPriceX": 143.82 },
      "boost": { "cost": 3, "rtp": 1011.91, "measuredRtpPct": 101190.92,
                 "scatterWeight": 6, "totalWeight": 130, "pScatterCell": 0.046154,
                 "offspringMeanA": 2.1414, "supercritical": true,
                 "triggerOneIn": 9.40, "avgFeatureSpins": 386.0,
                 "featuresHittingCapPct": 96.36, "spinsHittingCapPct": 10.11,
                 "sigma": 3014.88,
                 "status": "BROKEN_DO_NOT_SHIP",
                 "implementedIn": "src/grid.js:542 setScatterBoost -- NOT in src/math.js" }
    },
    "criticality": {
      "formula": "A = sum_k spinsAdded(k) * P(k scatters per free spin)",
      "regimes": { "subcritical": "A < 1", "critical": "A = 1", "supercritical": "A > 1" },
      "expectedLength": "E[T] = award / (1 - A)",
      "gateThreshold": 0.80,
      "criticalScatterWeight": 3.7263,
      "shippedScatterWeight": 2,
      "marginToCritical": 1.8632,
      "byWeight": {
        "2":      { "W": 126,    "p": 0.015873, "A": 0.3324, "ET10": 14.98, "triggerOneIn": 141.17 },
        "2.5":    { "W": 126.5,  "p": 0.019763, "A": 0.4985, "ET10": 19.94, "triggerOneIn": 77.96 },
        "3":      { "W": 127,    "p": 0.023622, "A": 0.6886, "ET10": 32.12, "triggerOneIn": 48.63 },
        "3.5":    { "W": 127.5,  "p": 0.027451, "A": 0.8991, "ET10": 99.07, "triggerOneIn": 32.98 },
        "3.7263": { "W": 127.73, "p": 0.029173, "A": 1.0000, "ET10": null,  "triggerOneIn": 28.9 },
        "4":      { "W": 128,    "p": 0.031250, "A": 1.1262, "ET10": null,  "triggerOneIn": 23.79 },
        "6":      { "W": 130,    "p": 0.046154, "A": 2.1414, "ET10": null,  "triggerOneIn": 9.40 }
      }
    },
    "moments": {
      "mean": 0.958070,
      "variance": 314.73,
      "sigma": 17.741,
      "skewness": 72.86,
      "excessKurtosis": 9761.4,
      "varianceShareBase": 0.00112,
      "varianceShareFeature": 0.99934,
      "varBase": 0.3533,
      "varFeatureContribution": 314.52,
      "featureGivenTriggerMean": 103.533,
      "featureGivenTriggerVar": 33860.2,
      "featureGivenTriggerSd": 184.011,
      "source": "3,000,000 spins against src/math.js"
    },
    "bands": {
      "0":         { "freq": 0.1997,   "rtpShare": 0.0000 },
      "0-1":       { "freq": 0.7519,   "rtpShare": 0.1395 },
      "1-5":       { "freq": 0.0389,   "rtpShare": 0.0764 },
      "5-20":      { "freq": 0.0036,   "rtpShare": 0.0364 },
      "20-50":     { "freq": 0.0024,   "rtpShare": 0.0815 },
      "50-100":    { "freq": 0.0016,   "rtpShare": 0.1182 },
      "100-500":   { "freq": 0.0017,   "rtpShare": 0.3597 },
      "500-1000":  { "freq": 0.00015,  "rtpShare": 0.1071 },
      "1000+":     { "freq": 0.00005,  "rtpShare": 0.0812 }
    }
  },
  "formulas": {
    "waysExpectedN": "E[ways_n(S)] = (R*m_S)^n * (1-m_S)^R  for n < reels; (R*m_S)^R for n = reels",
    "matchProb": "m_S = weight(S)/W + weight(WILD)/W",
    "baseRtp": "sum over S, n of pay_S(n) * E[ways_n(S)]",
    "sigma": "sqrt(sum_i P(i)*payout(i)^2 - RTP^2)",
    "volatilityIndex": "VI = z * sigma,  z = 1.645/1.960/2.576 for 90/95/99%",
    "returnCI": "RTP +/- VI/sqrt(n)",
    "sampleSizeForPrecision": "n = (z*sigma/halfwidth)^2",
    "wilson": "(p + z^2/2n +/- z*sqrt(p(1-p)/n + z^2/4n^2)) / (1 + z^2/n)",
    "ruleOfThree": "p_upper(95%) = 3/n  when 0 events observed",
    "branchingLength": "E[T] = award / (1 - A),  A = sum_k k_added * P(k)",
    "featureWin": "RTP_base * sum_j P(spin j occurs) * m_j",
    "fairBuyPrice": "E[feature win] / target RTP",
    "capTruncation": "P(X > cap) * E[X - cap | X > cap]",
    "paretoMeanExcess": "E[X - c | X > c] = c/(alpha - 1)"
  },
  "sampleSizes": {
    "rtpHalfWidth1_00pp": 12076000,
    "rtpHalfWidth0_25pp": 193220000,
    "rtpHalfWidth0_10pp": 1207600000,
    "rtpHalfWidth0_05pp": 4830000000,
    "eventsBeforePublishing2sf": 1000,
    "minSpinsForBandStability": 20000000,
    "stakeEngineMinRoundsPerMode": 100000,
    "stakeEngineRecommendedHighVol": 10000000
  },
  "stakeEngine": {
    "requiredFiles": ["index.json", "books_<mode>.jsonl.zst", "lookUpTable_<mode>.csv"],
    "indexSchema": { "modes": [{ "name": "string", "cost": "float", "events": "string", "weights": "string" }] },
    "lookupColumns": ["simulationNumber", "roundProbabilityWeight", "payoutMultiplier"],
    "bookKeys": ["id", "events", "payoutMultiplier"],
    "compression": "zstd",
    "hardConstraint": "csv column 3 must exactly equal book payoutMultiplier for the same id",
    "tuningKnob": "lookup table weights, not symbol weights"
  },
  "standards": {
    "onlineSlots": "GLI-19 v3.0",
    "mathVocabularyOrigin": "GLI-11",
    "progressives": "GLI-12",
    "clauses": {
      "minRtpGreatestReturnStrategy": "GLI-19 4.7.1",
      "rtpDisplayMustStateMinMaxAvg": "GLI-19 4.7.2",
      "noAdaptiveBehaviourNoNearMiss": "GLI-19 4.6",
      "gameCycleFreeSpinsAreOneCycle": "GLI-19 4.3",
      "defaultDisplayNotTopAward": "GLI-19 4.2",
      "rngSourceReviewIncludesScaling": "GLI-19 3.2.1",
      "rngUniformityDocumentedDiscards": "GLI-19 3.2.3",
      "rngIndependence": "GLI-19 3.2.4",
      "rngStatisticalTestSuite": "GLI-19 3.2.2",
      "gameRecall": "GLI-19 4.14.1",
      "componentHashEvery24h": "GLI-19 App B 2.3.2",
      "playerInfoAccess": "GLI-19 2.6.9"
    },
    "numericFloors": {
      "gli11MinRtpPct": 75,
      "gli11MinRtpAtLowestEndOfNonlinearPaytable": true,
      "gli12ProgressiveMaxGamesBetweenHits": 100000000,
      "agcoTopAwardDisclosureOdds": 17000000,
      "ukgcMinSpinSeconds": 2.5,
      "ukgcAutoplay": false,
      "buyBonusRestrictedJurisdictions": ["UK", "DE", "NL", "BE"]
    },
    "publishedFailureModes": [
      "secondarySelectionModifyingLosingOutcome",
      "adaptivePaytableOnAwardHistory",
      "rngSourceNotFullyReviewed",
      "rngOutputNotAuthoritativeClientSideInfluence",
      "rtpBelowMinimumAtLowestJackpotParameters"
    ],
    "mandatoryIn": {
      "ontario": "AGCO Standard 4.08",
      "uk": "UKGC RTS 7",
      "denmark": "Spillemyndigheden SCP.07.03 / SCP.01.00",
      "malta": "MGA approved lab certification"
    }
  },
  "rejectionCauses": [
    "helpScreenPaytableMismatch", "rtpNotReconciled", "simulationNotReproducible",
    "undocumentedConfigurableOption", "deadOrUnreachableParameter", "topAwardNotAttainable",
    "roundingInHouseFavour", "moduloBiasInRngScaling", "lossesDisguisedAsWins",
    "nearMissEngineering", "outcomeChangesAfterCommit", "missingCapDisclosure",
    "featureProbabilitiesAbsent", "undeclaredBetModeRtpDifference"
  ],
  "acceptanceGates": {
    "G1_analyticVsDeclared": "exact",
    "G2_simulatedVsAnalytic": "inside 95% CI",
    "G3_winTableSum": "exact to 4dp",
    "G4_offspringMean": "A < 0.80 for every bet mode",
    "G5_everyModeHasRtp": true,
    "G6_everyModeSimulatedByRuntimeCode": true,
    "G7_noDeadParameters": true,
    "G8_maxWinObserved": ">= 1 occurrence in cert run or forced into library",
    "G9_modeRtpSpreadPp": 1.0,
    "G10_bucketHistogram": "9 bands",
    "G11_intervalsOnEverySimulatedFigure": true,
    "G12_paytableDerivesFromMath": "byte-exact"
  },
  "chainGamesBlockers": [
    "CRITICAL: BUY.boost returns 101191% RTP -- supercritical retrigger (A=2.14), not modelled by src/math.js, implemented only in src/grid.js:542",
    "PAY_SCALE 0.003134 not baked into the published paytable",
    "FREESPINS.multiplier.max = 5000 unreachable (ceiling is 2 + 3*399 = 1199)",
    "max win 10000x never observed in 50M spins -- must be attainable or redeclared",
    "top award odds > 16.7M:1 triggers Ontario disclosure requirement",
    "no documented currency rounding rule",
    "no help screen text exists, so paytable-vs-math parity cannot be checked",
    "outcome determined client-side in the browser -- GLI-19 published failure mode 4",
    "no game recall facility (GLI-19 4.14.1)",
    "GLI-19 4.7.1 evaluates the greatest-return strategy, which with boost enabled is 101191%"
  ]
}
```

---

## GAPS

- ~~`BUY.boost` RTP is unknown.~~ **Closed — see §12.1. It is 101 191%.** What remains open is the
  *fix*: whether to delete the mode, drop the scatter multiplier to a subcritical value
  (`≤ 2.5` gives `A = 0.499`, trigger 1 in 78, and needs its own RTP retune), or replace it with a
  mechanic that does not touch the retrigger loop at all.
- **The Stake Engine payout-multiplier scale is unverified.** The docs show integer values
  (`0`, `20`, `140`) without stating the divisor, and the official page's own key name is
  misspelled (`payoutMultipler`). If the scale is hundredths and we assume units, RTP is wrong by
  100×. Read `src/write_data/` and `utils/` in the SDK repo before generating any library.
- **`is_feature` / `auto_close_disabled` semantics for a 400-spin feature are untested.** A
  boosted or long retriggered feature spanning hundreds of spins interacts with the RGS round
  lifecycle in ways the docs describe only abstractly.
- **GLI-19 clause numbers in §14.4 come from a secondary summary of v3.0, not from the standard
  PDF itself.** The substance is right and the section numbers are consistent across sources, but
  before a real submission pull the GLI-19 v3.0 PDF and the target jurisdiction's technical
  standard and verify each clause verbatim. The GLI-11 items (75% floor, top-award attainability,
  near-miss rule) are quoted from the v1.3→v2.0 rule-difference document and are second-hand.
- **The client-side-authority problem is identified but not solved.** §14.5 item 4 disqualifies
  the current architecture for real money. Whether we move to a server RGS, to Stake Engine's
  pre-generated model, or to the on-chain path in `SLOT 1/onchain/` is an open architectural
  decision that this document only frames.
- **The Pareto tail index α ≈ 2.1 in §10 is fitted by eye** from three percentiles. Fit it
  properly (Hill estimator on the top 0.1% of bonus payouts) to tighten the cap-truncation bound.
  The bound is currently 0.055pp, which is larger than the whole analytic-vs-measured gap — it is
  the loosest number in the document.
- **The volatility class table in §9 has no authority behind it.** Different aggregators use
  different bands. If a specific platform's classification matters commercially, get their
  definition.
- ~~No measured σ decomposition.~~ **Closed — §9. Base 0.11%, feature 99.93%.**
- **Rounding policy is not implemented.** The runtime computes floats; there is no documented
  rounding rule for converting to currency. That is a submission blocker and a real-money bug.
- **No help-screen text exists yet**, so the §15-item-1 risk cannot be closed.
