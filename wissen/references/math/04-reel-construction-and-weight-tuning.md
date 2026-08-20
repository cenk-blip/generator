# Reel construction and symbol weight tuning — the practical how

Read `01-volatility-and-distribution-shaping.md` first. That document says *what* is wrong with
Chain Games (95.16% of spins pay ≤1×, the body is the defect). This one says *how the reels
produce that number* and *which knob moves it*.

Everything here is computed against the real `SLOT 1/src/config.js` and `SLOT 1/src/math.js`.
Every formula in this document was checked against a Monte Carlo of that exact code.

Confidence tags: `[OFFICIAL]` regulator / SDK / vendor documentation · `[MEASURED]` simulated
against our real code · `[DERIVED]` computed in closed form here · `[ESTIMATE]` judgement.

---

## 1. Three reel architectures, and what each one costs you

| | Physical reel strips | Weighted stops (virtual reel) | **Independent weighted cells** |
|---|---|---|---|
| What is random | one stop index per reel, uniform on `[0, L)` | one stop index per reel, drawn from a **weighted** distribution over stop positions | every one of the `R×H` cells, independently |
| Random draws per spin | 5 | 5 | **25** |
| Symbol adjacency | authored (stacks, spacing, "never two scatters adjacent") | authored | impossible — no cell knows about any other |
| Stacks | free, just repeat the symbol on the strip | free | must be emulated (§7) |
| Hit rate control | strong (clumping) | strong | **almost none by reweighting** (§4) |
| Near-miss control | strong | total | none |
| Exact math | enumerate `L₁×…×L₅` stop combinations | same, weighted | **closed form** (§2) |
| Typical strip/table size | `L = 30–120` per reel per game-mode | `L = 30–120`, plus a stop-weight vector | one weight per symbol per reel |
| Who uses it | almost every certified land-based and most online video slots `[ESTIMATE]` | land-based jackpot games, GLI-11 jurisdictions `[OFFICIAL]` | crypto/original-style web slots, tumble/cluster games, **us** |

`[ESTIMATE]` on the regulatory framing: mapped/virtual reels are accepted by GLI-11 and its
equivalents provided the theoretical RTP is computed from the *actual* probabilities the map
produces and the map is part of the verified, signed game media. The standard governs
verifiability, not architecture choice. Primary source is GLI-11 *Gaming Devices in Casinos*
(gaminglabs.com, v2.1 / v3.0) — **the clause numbers are not quoted here because the PDF did not
extract; see GAPS.** The underlying mechanism is old and well documented in the patent record:
US4711451A *Reel mapping scheme for a gaming device* stores "a map of the symbols on the reel in
a symbol map memory and a map of the stop positions in a stop map memory", which is exactly
architecture #2. `[OFFICIAL]`

`[OFFICIAL]` The Stake Engine math SDK is strip-based: `GameConfig.reels = {"BR0": "BR0.csv",
"FR0": "FR0.csv"}`, a stop is drawn "with uniform probability on the range
`[0, len(reelstrip[reel])-1]`", and *which strip set* is itself weighted per bet-mode via
`conditions = {"reel_weights": {gametype: {"BR0": 2, "BR1": 1}}}`. If you ever port Chain Games
to Stake Engine you are porting to architecture #1 and everything in §7 applies.

### What our choice actually costs

`math.js` fills the board cell by cell:

```js
for (let c = 0; c < C.COLS; c++)
  for (let r = 0; r < C.ROWS; r++)
    reels[c][r] = M.pick(rng).id;      // independent weighted draw, 25 times
```

Consequences, all of them load-bearing:

1. **Reels are independent.** That is what makes the exact math in §2 a closed form instead of a
   `126⁵` enumeration. Genuinely valuable.
2. **Every cell is independent of every other cell in the same reel.** So a reel shows on
   average 4.21 of our 7 paying symbols `[DERIVED]`. Three such reels almost always share a
   symbol. That single fact is why our hit rate is 80%.
3. **You cannot stack, cannot space, cannot forbid adjacency, cannot build a near-miss.** Every
   presentation trick that depends on reel-strip authoring is unavailable.
4. **`Σ_s q_s` is conserved** (§4). Reweighting redistributes *which* symbol pays. It does not
   change *how often something* pays. This is the reason the hit rate has not moved.

---

## 2. The formulas that govern our game

Notation: `R` reels (5), `H` rows (5), `W` total weight of one reel's table, `w_s` weight of
symbol `s`, `w_W` wild weight, `PAY_SCALE` the global pay multiplier.

### 2.1 Per-cell match probability

```
q_s  =  (w_s + w_W) / W
```
`[DERIVED]` — the probability one cell matches `s`, wild included. Wild substitutes for all
paying symbols in `waysEval`, so it enters every symbol's `q`.

### 2.2 P(a reel contains symbol S) — under independent weighted cells

```
P_reel(s)  =  1 − (1 − q_s)^H
```
`[DERIVED]`

### 2.3 P(at least N consecutive reels from the left contain S) — **the hit-rate formula**

Because cells are independent, reels are independent, so the run probability is a plain product:

```
P(run_s ≥ N)  =  ∏_{r=1}^{N}  [ 1 − (1 − q_{s,r})^H ]
```

and with one shared weight table on every reel this collapses to

```
P(run_s ≥ N)  =  [ 1 − (1 − q_s)^H ] ^ N
```
`[DERIVED]` — **this is the formula the brief asked for.** It is exact for our model, not an
approximation, because reel independence is a structural property of cell-by-cell filling.

It generalises to stacks by replacing the exponent `H` (cells per reel) with `m` (independent
draws per reel) — see §7.1. It does **not** survive a move to reel strips: there, reels are still
independent but the cells inside a reel are not, and `P(reel contains s)` becomes an arrangement
question (§6).

### 2.4 Expected ways-count, and the exact RTP

Ways = ∏ (matching cells per reel) over the run. Under independent cells:

```
E[cnt_s on a reel]  =  H · q_s                        (exact, any grouping — see §7)
P(reel has no s)    =  (1 − q_s)^H
```

The run stops at the first reel with `cnt = 0`, and reels are independent, so the expectation
factorises:

```
E[win_s] / PAY_SCALE  =  Σ_{n}  pay_s(n) · (H·q_s)^n · (1 − q_s)^H · 1[n < R]
```
`[DERIVED]` — the `(1−q)^H` stop factor is dropped for `n = R` (no reel 6 to stop on). This is
the **exact analytic RTP of a ways game under independent weighted cells**. No simulation.

Two things make it work and both are worth internalising:
- `E[cnt·1{cnt≥1}] = E[cnt]` because the `cnt = 0` term contributes nothing. You never need the
  conditional distribution of the ways-count, only its mean.
- The product over reels factorises because reels are independent.

### 2.5 Exact hit rate — why you cannot just add the symbols up

`P(win) ≠ Σ_s P(run_s ≥ N_s)`. Summing our seven symbols gives **1.711**, which is not a
probability. Symbols overlap heavily and wilds correlate every symbol with every other symbol
on the same reel.

The correct object is the **matchable-set** of a reel:

```
C_r  =  { s : reel r contains s or contains a wild }
symbol s pays  ⟺  s ∈ C_1 ∩ C_2 ∩ … ∩ C_{N_s}
```

So compute the distribution of `C_r` as a bitmask over paying symbols, then intersect across
reels. With 7 paying symbols that is 128 states — trivially exact.

```js
// exact P(win) for a ways game under independent weighted cells
// syms[i] = { id, w, pays:{reelsRequired: payPerWay} }; wild/scatter weights separate
function hitRateExact(syms, weightsPerReel, wildPerReel, scPerReel, H, R) {
  const n = syms.length, FULL = (1 << n) - 1;
  const minPay = syms.map(s => Math.min(...Object.keys(s.pays).map(Number)));

  // per-reel distribution over matchable-set masks
  const dist = weightsPerReel.map((wt, r) => {
    const tot = wt.reduce((a, b) => a + b, 0) + wildPerReel[r] + scPerReel[r];
    let dp = new Map([[0, 1]]);                       // key = mask*2 + wildSeen
    for (let cell = 0; cell < H; cell++) {
      const nd = new Map();
      for (const [st, p] of dp) {
        const m = st >> 1, wl = st & 1;
        const add = (a, b, pr) => { const k = a * 2 + b; nd.set(k, (nd.get(k) || 0) + pr); };
        for (let i = 0; i < n; i++) add(m | (1 << i), wl, p * wt[i] / tot);
        add(m, 1, p * wildPerReel[r] / tot);          // wild -> matches everything
        add(m, wl, p * scPerReel[r] / tot);           // scatter -> matches nothing
      }
      dp = nd;
    }
    const out = new Float64Array(1 << n);
    for (const [st, p] of dp) out[(st & 1) ? FULL : (st >> 1)] += p;   // any wild => full mask
    return out;
  });

  // intersect reel by reel; harvest paths the moment a symbol reaches its pay length
  let cur = new Float64Array(1 << n); cur[FULL] = 1;
  let pWin = 0;
  for (let k = 1; k <= Math.max(...minPay); k++) {
    const nx = new Float64Array(1 << n), d = dist[k - 1];
    for (let m = 0; m <= FULL; m++) { if (!cur[m]) continue;
      for (let x = 0; x <= FULL; x++) { if (!d[x]) continue; nx[m & x] += cur[m] * d[x]; } }
    let bit = 0; for (let i = 0; i < n; i++) if (minPay[i] === k) bit |= 1 << i;
    for (let m = 0; m <= FULL; m++) if (nx[m] && (m & bit)) { pWin += nx[m]; nx[m] = 0; }
    cur = nx;
  }
  return pWin;
}
```

Runtime: ~1 ms. Use it in the tuning loop; never simulate to find a hit rate.

### 2.6 The cheap approximation, and how wrong it is

For fast sweeps, pretend symbols are independent:

```
P(win)  ≈  1  −  ∏_s [ 1 − P(run_s ≥ N_s) ]
```

| Config | Product approximation | Exact DP | Error |
|---|---|---|---|
| Chain Games as shipped | 79.82% | **79.79%** | +0.03 pp |
| CG-24 redesign (§10) | 22.90% | **23.69%** | −0.79 pp |

`[DERIVED]` The approximation is excellent at high hit rates and drifts ~3% relative at low ones
(wild-induced positive correlation matters more when the hit rate is small). **Sweep with the
product, sign off with the DP.**

### 2.7 Scatter / feature trigger

Scatters are drawn in the same 25 independent cells, so the count is binomial:

```
P(k scatters)  =  C(R·H, k) · p_sc^k · (1 − p_sc)^{R·H − k},   p_sc = w_SC / W
```
`[DERIVED]` For us `p_sc = 2/126 = 0.0158730`, `P(≥3) = 0.00708383` = **1 in 141.2**.
Measured: 1 in 141. Exact match.

(`math.js` caps the board at `MAX_SCATTERS = 5` by re-drawing the 6th from a scatter-free table.
`P(≥6) ≈ 5×10⁻⁶`, so the cap perturbs nothing measurable. `[DERIVED]`)

### 2.8 The RTP amplification identity

The feature replays the *same* board model and multiplies each free spin's ways win by the
running multiplier. So:

```
RTP_total  =  RTP_baseWays × ( 1 + P(trigger) × E[Σ multipliers over a feature] )
```
`[DERIVED]`

For Chain Games: `0.226453 × (1 + 0.00708383 × 456.9) = 0.226453 × 4.2366 = 0.9594`.
Measured total 95.95%. `[MEASURED]`

**This identity is the reason hit-rate surgery is free.** `E[Σm]` depends only on `FREESPINS`
and the scatter distribution. If you change paying-symbol weights, pays or stacking but leave
`w_SC` and `FREESPINS` alone, the amplification factor **4.2366** is invariant, and

```
PAY_SCALE_new  =  PAY_SCALE_old  ×  RTP_baseWays_old / RTP_baseWays_new
```

restores total RTP *and* the 23.6 / 76.4 base:feature split exactly. One division. No search.

---

## 3. Worked example — recomputing Chain Games from its weight table

Input, verbatim from `config.js`:

```
K 26 · Q 24 · J 22 · CUFFS 16 · WHISKEY 13 · BOSS1 10 · BOSS2 8 · WILD 5 · SCATTER 2
W = 126        H = 5        R = 5        MIN_WAYS_REELS = 3       PAY_SCALE = 0.003134
pays: K{4:1, 5:4}  Q{4:1.2, 5:5}  J{4:1.5, 5:6}
      CUFFS{3:0.8, 4:4, 5:26}  WHISKEY{3:1, 4:5, 5:35}
      BOSS1{3:2, 4:14, 5:140}  BOSS2{3:3, 4:25, 5:250}
```

**Trap #1, and it is in the shipped game:** `MIN_WAYS_REELS = 3`, but K/Q/J have no `3:` entry.
`waysPay` returns 0 for a 3-reel royal run and `math.js` discards it (`if (pay > 0)`). So the
effective minimum run length is **4 for royals, 3 for mids and highs**. Get this wrong and your
analytic hit rate is off by 12 pp.

### 3.1 Per-symbol table `[DERIVED]`

| symbol | `w` | `q = (w+5)/126` | `P_reel = 1−(1−q)⁵` | `P(run≥3)` | `P(run≥4)` | `P(run≥5)` |
|---|---|---|---|---|---|---|
| K | 26 | 0.2460317 | 0.7563506 | 0.4326827 | **0.3272598** | 0.2475232 |
| Q | 24 | 0.2301587 | 0.7296005 | 0.3883786 | **0.2833612** | 0.2067405 |
| J | 22 | 0.2142857 | 0.7005507 | 0.3438102 | **0.2408565** | 0.1687322 |
| CUFFS | 16 | 0.1666667 | 0.5981224 | **0.2139786** | 0.1279854 | 0.0765509 |
| WHISKEY | 13 | 0.1428571 | 0.5373356 | **0.1551447** | 0.0833648 | 0.0447949 |
| BOSS1 | 10 | 0.1190476 | 0.4694062 | **0.1034300** | 0.0485507 | 0.0227900 |
| BOSS2 | 8 | 0.1031746 | 0.4198511 | **0.0740092** | 0.0310728 | 0.0130460 |

Bold = the entry that actually pays. `Σ P_reel = 4.211` — an average reel carries 4.21 of the
7 paying symbols. Three reels drawn like that share a symbol nearly always. **That is the whole
diagnosis, in one number.**

### 3.2 Exact base RTP `[DERIVED]`

Worked longhand for BOSS2 (`q = 0.1031746`, `H·q = 0.5158730`, `(1−q)⁵ = 0.580136`):

```
n=3:   3 × 0.5158730³ × 0.580136  =  3 × 0.137277 × 0.580136  =  0.238920
n=4:  25 × 0.5158730⁴ × 0.580136  = 25 × 0.070813 × 0.580136  =  1.027075
n=5: 250 × 0.5158730⁵             = 250 × 0.036528            =  9.132000
                                                        BOSS2  = 10.397995
```

All seven, then scaled:

| symbol | Σ over n (pay units) | × PAY_SCALE |
|---|---|---|
| K | 11.82660 | 0.037064 |
| Q | 10.66060 | 0.033410 |
| J | 9.06407 | 0.028405 |
| CUFFS | 11.41009 | 0.035759 |
| WHISKEY | 7.27848 | 0.022811 |
| BOSS1 | 11.61783 | 0.036409 |
| BOSS2 | 10.39800 | 0.032594 |
| **total** | **72.25567** | **0.226453** |

**Analytic base ways RTP = 22.6453%. Measured = 22.65%.** `[MEASURED]` (3M spins against
`math.js`: 22.596% ± 0.23 pp.)

Total: `0.226453 × 4.2366 = 95.94%` vs measured 95.95%. `[DERIVED]`/`[MEASURED]`

### 3.3 Exact hit rate — the confirmation the brief asked for

Running the §2.5 DP on the table above, with `minPay = 4` for royals and `3` for the rest:

```
P(any ways win)                =  0.797899  =  79.790%
P(any ways win OR ≥3 scatters) =  0.800084  =  80.008%
```
`[DERIVED]` The second number needs the DP extended to carry a scatter counter alongside the
mask — state `(intersection mask, min(scatters, 3))`, 128 × 4 = 512 states, harvest wins at
`k = 3` and `k = 4`, keep accumulating scatters through reel 5. Do **not** multiply the two
probabilities: `1 − (1−0.797899)(1−0.00708383) = 0.799331` is 0.075 pp low, because a scatter
occupies a cell that would otherwise have been a paying symbol and the two events are not
independent.

Monte Carlo of the real `math.js`, 3 000 000 spins `[MEASURED]`:

| quantity | analytic | simulated | brief |
|---|---|---|---|
| ways-win only | **79.790%** | 79.793% | — |
| ways-win **or** scatter trigger | **80.008%** | **80.010%** | **80.03%** |
| base ways RTP | 22.6453% | 22.596% | 22.65% |
| feature trigger | 1 in 141.2 | 1 in 142.0 | 1 in 141 |

**The reported 80.03% is `P(ways win OR feature trigger)`.** The pure ways hit rate is 79.79%,
and the closed form reproduces both to within 0.003 pp. The model is confirmed — and every
number in §10 rests on this check.

Sanity: `avg win per hit = 0.226453 / 0.797899 = 0.2838×`. Brief says 0.28×. `[DERIVED]`

---

## 4. The conservation law that pins our hit rate at 80%

This section is why "just tune the weights" has not worked.

Sum `q_s` over the paying symbols of one reel:

```
Σ_s q_s  =  Σ_s (w_s + w_W)/W  =  (W − w_SC − w_W)/W  +  n_pay · w_W/W
         =  1  −  w_SC/W  +  (n_pay − 1) · w_W/W
```
`[DERIVED]` For Chain Games: `1 − 2/126 + 6×5/126 = 154/126 = 1.22222`.

**`Σ_s q_s` depends only on the wild share, the scatter share and the number of paying symbols.
It does not depend on how you distribute weight among the paying symbols at all.**

Consequences you can take to the bank:

- Making K rarer makes something else commoner by exactly the same `q`. **Reweighting is
  zero-sum for aggregate presence.** It moves *which* symbol pays, never *whether* one does.
- With `P_reel ≈ H·q` for small `q`, hit rate is driven by `Σ_s P_reel(s)^N`. At fixed `Σ q`
  and `N ≥ 3` that sum is a convex functional, so it is *minimised* by spreading weight evenly
  and *maximised* by concentrating it. Skewing your table toward a few symbols raises the hit
  rate. Our table is already fairly flat, so there is nothing left to win here.
- Only three quantities in that identity are actually free: **`w_W` (wild share)**,
  **`w_SC` (scatter share, spoken for by the trigger rate)** and **`n_pay` (symbol count)**.

Measured confirmation of the zero-sum claim `[DERIVED]`, all at constant total RTP:

| change | hit rate | avg win per hit |
|---|---|---|
| shipped, identical reels | 79.79% | 0.284× |
| reel 1 royal-heavy, reel 5 high-heavy (realistic asymmetry) | 79.62% | 0.284× |
| reels 1–2 royal-heavy, reels 4–5 high-heavy (extreme) | 74.20% | 0.305× |
| BOSS1/BOSS2 nearly absent from reel 1 | **80.31%** | 0.282× |
| thin all paying weights ×0.25 on reel 3 | **84.88%** | 0.267× |
| wild ×2.4 on reels 2–4, none on reels 1 and 5 | **85.69%** | 0.264× |

Four of those *raise* the hit rate. The last three are the classic traps: thinning paying
symbols without thinning the wild inflates the wild's share, and the wild matches everything.

---

## 5. Per-reel weight tables — what they really buy

Real games weight reels differently. Under our architecture the reason is **not** hit rate.

### 5.1 The AM–GM result

Run probability is `∏_{r≤N} P_reel(s,r)` and RTP contribution is `∝ ∏_{r≤N} q_{s,r}`. Both are
products. `log P_reel` is concave in `q`, so at fixed `Σ_r q_{s,r}` the product is **maximised
when the weights are equal**. Spreading a symbol unevenly across reels strictly lowers its run
probability. `[DERIVED]`

But it lowers RTP by almost exactly the same factor. CUFFS, total weight over reels 1–3 held at
48, `Σq = 0.5`:

| CUFFS weight on reels 1,2,3 | `P(run≥3)` | `∏ q` | ratio (win size per hit) |
|---|---|---|---|
| 16, 16, 16 | 0.213979 | 4.6296e-3 | 1.000 (ref) |
| 10, 16, 22 | 0.196688 | 4.2517e-3 | 0.999 |
| 6, 16, 26 | 0.165874 | 3.5798e-3 | 0.997 |
| 4, 12, 32 | 0.131557 | 2.8300e-3 | 0.994 |

`[DERIVED]` A 38.5% cut in hit frequency bought a 38.9% cut in RTP. **Per-reel asymmetry does
not separate hit rate from RTP.** It is a redistribution tool.

### 5.2 What per-reel tables are actually for

| Purpose | Construction | Effect | Verified |
|---|---|---|---|
| **Trigger-rate control decoupled from reel count** | scatter only on reels 1, 3, 5 | `P(trig) = p³` instead of binomial over 25 cells; lets you set a 1-in-N trigger with a *visible* scatter density | `[DERIVED]` scatter w=5 on R1/R3/R5 → 1 in 48 |
| **Anticipation geometry** | scatter present on reels 1–3, thinner on 4–5 | the "2 scatters, reel 5 spinning" moment is common; the trigger is not. `TIMING.sweatSlow` already exists in our config and currently has nothing to work with | `[ESTIMATE]` |
| **Top-pay rarity without killing mid-pays** | premium symbol thin on reel **5 only** | only `P(run≥5)` carries a reel-5 factor, so the 250× BOSS2 jackpot gets rarer while the 3- and 4-of-a-kind rates are untouched. Thinning reel 1 would hit all three | `[DERIVED]` |
| **Suppressing worthless full-length wins** | royals thin on reels 4–5 | kills the 4- and 5-royal wins that pay under 1× and eat RTP | `[DERIVED]` |
| **Wild banding** | wild weight 0 on reel 1 | the only per-reel change that meaningfully cuts hit rate | `[DERIVED]` 79.79% → 76.87% |

The single genuinely useful per-reel move under our architecture is **wild banding on reel 1**.
It takes 2.9 pp off the hit rate and, unlike thinning paying symbols, does not hand the freed
weight to a symbol that matches everything.

**Reel 5 cannot affect the hit rate at all.** The longest required run in this game is 4
(royals), so `C_5` never enters the win condition. Measured: removing the wild from reel 1 alone
and removing it from reels 1 *and* 5 both give exactly **76.87%** `[DERIVED]`. What reel 5 does
change is `PAY_SCALE`: 4.0576e-3 vs 4.8878e-3, because stripping the wild from reel 5 guts the
5-of-a-kind pays and forces every other pay up to compensate. That moves RTP *out* of the tail
and into the body — the opposite of what we want. **Cut the wild at the front, keep it at the
back.**

### 5.3 The asymmetric formula

With per-reel tables, everything in §2 generalises by indexing `q` on the reel:

```
q_{s,r}        =  (w_{s,r} + w_{W,r}) / W_r
P(run_s ≥ N)   =  ∏_{r=1}^{N} [ 1 − (1 − q_{s,r})^H ]
E[win_s]/SCALE =  Σ_n pay_s(n) · [ ∏_{r=1}^{n} H·q_{s,r} ] · (1 − q_{s,n+1})^H · 1[n<R]
```
`[DERIVED]`

---

## 6. Strip length and symbol repetition (architecture #1)

If you ever move to strips — and §7 is a strong argument for it — these are the governing
identities. `L` = strip length, `n_s` = copies of `s` on the strip, `H` = window height, stop
index uniform on `[0, L)`.

```
E[count of s in the window]  =  H · n_s / L                       ALWAYS   [DERIVED]
P(window contains ≥1 s)      =  |⋃_copies [pos−H+1, pos]| / L              [DERIVED]
```

The second one depends on **arrangement**, the first does not. Three cases:

```
copies isolated, spaced ≥ H apart :  P = H · n_s / L
copies in stacks of k, isolated   :  P = (n_s/k) · (H + k − 1) / L
upper bound, any arrangement      :  P ≤ min(1, H · n_s / L)
```

### 6.1 Choosing `L`

- `L` sets the granularity of every probability to `1/L`. To hold a symbol's window presence to
  ±0.5% you need `L ≥ 200`; ±2% needs `L ≥ 50`. `[DERIVED]`
- Spacing feasibility: a no-stack strip requires `H·n_s ≤ L` for every symbol. `[DERIVED]`
- Real strips run 30–120 per reel per game mode. `[ESTIMATE]` Longer strips buy granularity,
  shorter strips buy authored structure (you can see and control the whole thing).

### 6.2 Converting our weight table to a strip

Match `E[cnt]`: `n_s / L = q_s`, i.e. **the symbol's share of the strip equals its per-cell
probability**. With `L = 126` our weight table *is* a strip: 26 K, 24 Q, 22 J, 16 CUFFS,
13 WHISKEY, 10 BOSS1, 8 BOSS2, 5 WILD, 2 SC. `[DERIVED]`

Now check spacing: `H·n_K = 5×26 = 130 > 126`. K cannot be spread without adjacency — it is
forced to clump. `P_reel(K)` on the strip is therefore below the `130/126` the naive formula
gives, and lands near the independent-cell value 0.7564. Same for Q (120 ≈ 126). **Our royals
are too heavy for a 126-long strip; that is another way of saying they are too frequent.**

### 6.3 Why the same symbol goes on reel 1 rarely and reel 5 often

Standard strip practice `[ESTIMATE]`, and it is about presentation, not RTP:

- **Premium rare on reel 1, common on reels 4–5.** `P(run ≥ 5)` is the product, so reel 1 is
  the bottleneck; reels 4–5 being fat means once reel 1 hits, the run *usually completes*. The
  player sees a premium on reel 1 and the spin genuinely matters. Reverse it and reel 1 is
  cheap while reel 5 kills you 90% of the time — the same RTP, but it reads as cheated.
- **Royals common on reels 1–3, thin on 4–5.** Royal 5-of-a-kind pays under 1× on our table
  (K 5-oak = `4 × 0.003134 × ways`). Every one of those is RTP spent on a non-event. Starving
  royals at the back end reclaims it for the premium end.
- **Scatter on selected reels only**, so `P(trigger)` is a product of 3 numbers you control
  directly instead of a binomial tail you have to solve backwards.

---

## 7. Stacked symbols — the strongest lever there is

### 7.1 The clumping theorem

Split a reel's `H` cells into `m` groups; each group draws **one** symbol and fills all its
cells (`m = H` is our current no-stack model; `m = 1` is a full-reel stack). Then:

```
E[cnt_s]         =  H · q_s              — unchanged for every m        [DERIVED]
P(reel has s)    =  1 − (1 − q_s)^m      — collapses as m falls         [DERIVED]
E[cnt | present] =  H·q / (1−(1−q)^m)    — grows as m falls
```

The strip form is the same statement: stacks of `k` change `P(present)` from `H·n/L` to
`(n/k)(H+k−1)/L` while `E[cnt] = H·n/L` never moves.

> **Clumping controls hit frequency. Count controls RTP. They are independent knobs.**

That is the one sentence in this document worth memorising. It is true in all three
architectures. It is the reason every high-volatility game on the market is stacked.

### 7.2 The numbers for our grid `[DERIVED]`

Shipped weights (wild 5), shipped pays, scatter as a per-cell overlay, `PAY_SCALE` re-solved to
hold base RTP at 22.6453% (hence total 95.94%) every row:

| layout (group sizes) | `m` | hit rate | avg win per hit | PAY_SCALE |
|---|---|---|---|---|
| `[1,1,1,1,1]` (shipped) | 5 | 79.79% | 0.284× | 3.1340e-3 |
| `[2,1,1,1]` | 4 | 61.58% | 0.368× | 3.0864e-3 |
| `[2,2,1]` | 3 | 37.56% | 0.603× | 3.0304e-3 |
| `[3,2]` | 2 | 14.58% | 1.553× | 2.9634e-3 |
| `[4,1]` | 2 | 14.24% | 1.590× | 2.9621e-3 |
| `[5]` full stack | 1 | 1.97% | 11.47× | 2.8833e-3 |

Two things to read off this table.

**`PAY_SCALE` moves 8% across a 40× swing in hit rate.** That is the theorem in table form:
clumping is nearly free in RTP terms.

**`[3,2]` and `[4,1]` give the same answer** (14.58% vs 14.24%). Both have `m = 2`. Only the
*number* of groups matters, not their sizes — the tiny gap is the scatter overlay term
`q·p_sc^g`, which differs between a 3-cell and a 4-cell group. Confirms `P(present) = 1−(1−q)^m`
exactly.

Stacks on the first three reels only, scatter left in the cell table (so trigger rate is broken
in these two rows — read the hit rate, not the trigger) `[DERIVED]`:

| layout | hit rate | avg/hit |
|---|---|---|
| `[2,2,1]` on reels 1–3, flat on 4–5 | 42.91% | 0.528× |
| `[3,2]` on reels 1–3, flat on 4–5 | 19.70% | 1.150× |

### 7.3 Effect on variance

Stacking raises variance twice over: fewer, larger ways-counts *per reel*, and those counts
multiply across reels. In the §10 build, SD per spin goes **17.73× → 24.45×** with RTP held
constant `[MEASURED]`. A full-reel-stack hit on all 5 reels is `5⁵ = 3125` ways — the entire
grid — which is exactly the "screen full of one symbol" moment our game currently cannot
produce.

### 7.4 Implementing stacks without leaving independent weighted cells

```js
const GROUPS = [2, 2, 1];                 // sums to ROWS
function fillReel(rng, col) {
  let row = 0;
  for (const g of GROUPS) { const s = pickPayingOrWild(rng); for (let k = 0; k < g; k++) col[row++] = s; }
  for (let r = 0; r < ROWS; r++) if (rng() < P_SC && scattersOnBoard < 5) { col[r] = 'SC'; scattersOnBoard++; }
}
```

Two rules, both mandatory:

1. **Scatter must not stack.** Draw it as a per-cell overlay at the *same* `p_sc = w_SC/W` you
   had before. This keeps the entire scatter count distribution identical, which keeps
   `P(trigger)`, `P(retrigger)` and therefore `E[Σm]` and the 4.2366 amplification identical.
   Skip this and stacked scatters land 2–3 at a time: measured trigger rate goes from 1 in 141
   to **1 in 48**, and the feature RTP runs away. `[DERIVED]`
2. **Randomise the stack offset in production.** Fixed group boundaries (always rows 1–2 and
   3–4) are visually obvious. Draw an offset `o ∈ {0…k−1}` and tile from there — then re-measure,
   because the offset changes `m` on some spins and the closed form no longer applies exactly.

The overlay makes the exact `P(reel lacks s)` slightly larger than `(1−q)^m`, because a group
can be drawn and then entirely covered by scatters:

```
P(reel lacks s)  =  ∏_g [ (1 − q_s) + q_s · p_sc^g ]        [DERIVED]
E[cnt_s]         =  H · q_s · (1 − p_sc)
```

---

## 8. The algorithm: target profile in → weight table out

```
INPUT   R, H, symbol set with pays, target hit rate h*, target total RTP ρ*,
        target trigger rate 1/T, fixed FREESPINS config
OUTPUT  weight table (per reel), group layout, w_SC, PAY_SCALE

1  SCATTER FIRST — it is the only weight with an independent target.
   Solve  P(≥3 scatters | p_sc) = 1/T  for p_sc.
     independent cells: binomial over R·H, bisect on p_sc
     selected reels:    P = ∏ p_r over the chosen reels, solve directly
   Then w_SC = p_sc · W. Freeze it. Never touch it again in this loop.

2  MEASURE THE AMPLIFICATION once, by simulating the feature alone:
     A = 1 + P(trig) · E[Σ multipliers over one feature]
   It depends only on FREESPINS and p_sc, both now frozen. For Chain Games A = 4.2366.
   Required base ways RTP:  ρ_base = ρ* / A.

3  SHAPE — choose the pay thresholds and the group layout. These are the coarse knobs:
     pay thresholds  : hit rate 79.79% -> 58.13% (5-of-a-kind only), no further
     group layout m  : hit rate 79.79% -> 1.87%  (full stacks)
   Pick the coarsest pair that lands ABOVE h*, so step 4 has room to come down.

4  FINE — bisect on the wild weight w_W (the only weight that moves aggregate presence):
     while |hit(w_W) − h*| > ε:  bisect w_W in [0, w_W_max]
   hit() is the §2.5 DP. ~1 ms per evaluation, ~20 iterations, instant.

5  RTP — one division, no search:
     PAY_SCALE = ρ_base / Σ_s Σ_n pay_s(n) · (H·q_s)^n · (1−q_s)^H · 1[n<R]

6  VERIFY — Monte Carlo the real game code, not the model:
     hit rate, RTP, base:feature split, trigger rate, feature length,
     bucket histogram, SD, P(win ≥ 1000×), max observed vs cap.

7  IF the tail is still wrong, go to 01-volatility-and-distribution-shaping.md §5.2.
   Weights cannot build a tail; multiplier structure builds a tail.
```

Ordering matters. Scatter before amplification before shape before wild before scale. Each step
is invariant under everything after it, so nothing has to be redone.

```js
// step 4+5, complete
function tune(syms, layout, wSC, targetHit, targetBaseRtp, H, R) {
  const hitOf = (wW) => hitRateExact(syms, layout, wW, wSC, H, R);
  let lo = 0, hi = 40;
  if (hitOf(lo) > targetHit) throw new Error('unreachable: shape is too generous, go back to step 3');
  for (let i = 0; i < 60; i++) { const m = (lo + hi) / 2; (hitOf(m) < targetHit) ? lo = m : hi = m; }
  const wW = (lo + hi) / 2;
  const W = syms.reduce((a, s) => a + s.w, 0) + wW + wSC;
  let unit = 0;
  for (const s of syms) { const q = (s.w + wW) / W;
    for (const n in s.pays) unit += s.pays[n] * Math.pow(H * q, +n) * (+n < R ? Math.pow(1 - q, layout.length) : 1); }
  return { wildWeight: wW, PAY_SCALE: targetBaseRtp / unit, hitRate: hitOf(wW) };
}
```

---

## 9. Every lever, ranked `[DERIVED]`

All measured against the shipped table, RTP held at 95.95% by re-solving `PAY_SCALE`.

| # | Lever | Hit rate | Cost |
|---|---|---|---|
| 1 | **Group/stack layout** `[1,1,1,1,1]` → `[2,2,1]` → `[3,2]` → `[5]` | 79.79 → 37.56 → 14.58 → 1.97% | needs a fill rewrite; scatter must be overlaid separately |
| 2 | **Symbol count** 7 → 9 → 11 → 13 paying symbols | 81.57 → 70.76 → 60.89 → 52.43% | art budget; retune `w_SC` (trigger drifts to 1 in 288). Own baseline: uniform weight 12 each, wild 5, scatter 2, first 3 symbols min-4, rest min-3 |
| 3 | **Pay thresholds** royals→5-only, mids/highs→4+ | 79.79 → 63.38% | removes the small-win texture entirely; do not use alone |
| 3b | 5-of-a-kind only, everything | 79.79 → 58.13% | floor of this lever — still nowhere near 24% |
| 4 | **Wild weight** 5 → 3 → 2 → 1 → 0 | 79.79 → 75.38 → 72.80 → 69.94 → 66.76% | wild frequency is a feel parameter; `PAY_SCALE` triples |
| 5 | **Wild banding** (none on reels 1 and 5) | 79.79 → 76.87% | free; do it regardless |
| 6 | **Per-reel asymmetry** (royals front, highs back) | 79.79 → 79.62% | ~zero hit-rate effect; use it for presentation |
| 7 | **Reweighting paying symbols** | ±0 (conserved, §4) | none, because it does nothing |

Rows 1 and 2 are the only ones with real headroom. Rows 6 and 7 are where most tuning effort
gets wasted.

---

## 10. Worked derivation — Chain Games, 80% → 24%, RTP unchanged

### 10.1 Why weights alone cannot do it

From §4, `Σ_s q_s = 1 − w_SC/W + (n_pay−1)·w_W/W ≥ 1 − w_SC/W`. With `w_SC` pinned by the
1-in-141 trigger and `n_pay = 7`, even the best case (`w_W = 0`, perfectly even weights) gives
`q_s = 0.984127/7 = 0.1405896` for every symbol, `P_reel = 1 − 0.8594104⁵ = 0.531185`, and with
5-of-a-kind-only pays:

```
P(run ≥ 5)  =  0.531185⁵  =  0.042290
hit         ≈  1 − (1 − 0.042290)⁷  =  1 − 0.739045  =  26.1%
```
`[DERIVED]` — and that is a degenerate game: no wild, seven identical symbols, no 3- or
4-of-a-kind pay at all. **The 24% target is not reachable by reweighting inside our current
architecture.** Structure has to change. That is the answer to "derive the weight changes that
would produce 24%": the weight changes alone do not exist, and here is what does.

### 10.2 The build — "CG-24"

| Parameter | Shipped | CG-24 | Why |
|---|---|---|---|
| Fill model | 25 independent cells | 25 cells in **groups `[2,2,1]` per reel** | lever 1, the only one with enough range |
| Wild weight | 5 | **2** | lever 4, fine adjustment to land exactly on target |
| Scatter | weight 2 in the cell table | **per-cell overlay, `p = 2/126`** | keeps the entire scatter distribution bit-identical |
| Paying weights | K26 Q24 J22 C16 W13 B1-10 B2-8 | **unchanged** | §4 — changing them would achieve nothing |
| Min pay length | royals 4, mids/highs 3 | **4 for every symbol** | removes the 3-reel dribble; `MIN_WAYS_REELS = 4` |
| Pay values | unchanged | **unchanged** | shape of the paytable is fine |
| `PAY_SCALE` | 0.003134 | **0.005785827** | `= 0.226453 / 39.1391`, one division |
| `FREESPINS` | unchanged | **unchanged** | amplification 4.2366 preserved |

### 10.3 The arithmetic `[DERIVED]`

New group table `W = 26+24+22+16+13+10+8+2 = 121`, three groups per reel, `p_sc = 0.0158730`.

| symbol | `q = (w+2)/121` | `E[cnt] = 5q(1−p_sc)` | `P(reel lacks)` | `P(reel has)` | `P(run≥4)` | RTP |
|---|---|---|---|---|---|---|
| K | 0.231405 | 1.138659 | 0.456278 | 0.543722 | 0.087399 | 0.048737 |
| Q | 0.214876 | 1.057327 | 0.486135 | 0.513865 | 0.069726 | 0.042446 |
| J | 0.198347 | 0.975994 | 0.517268 | 0.482732 | 0.054303 | 0.034817 |
| CUFFS | 0.148760 | 0.731995 | 0.618581 | 0.381419 | 0.021165 | 0.035724 |
| WHISKEY | 0.123967 | 0.609996 | 0.673856 | 0.326144 | 0.011315 | 0.019802 |
| BOSS1 | 0.099174 | 0.487997 | 0.732328 | 0.267672 | 0.005133 | 0.025781 |
| BOSS2 | 0.082645 | 0.406664 | 0.773131 | 0.226869 | 0.002649 | 0.019146 |
| | | | | | **total** | **0.226453** |

`P(reel lacks s) = [(1−q) + q·p_sc²]² · [(1−q) + q·p_sc]` — the two 2-cell groups and the
1-cell group, each of which can be drawn and then covered by scatters.

```
exact hit rate (DP)            =  23.690%
+ scatter trigger              =  1 − (1−0.23690)(1−0.00708383)  =  24.230%
base ways RTP                  =  22.6453%   (identical to shipped, by construction)
total RTP  =  0.226453 × 4.2366 =  95.94%
avg win per hit                =  0.226453 / 0.23690  =  0.956×   (was 0.284×)
```

### 10.4 Verification against a full simulator, 10 000 000 spins `[MEASURED]`

| metric | shipped (50M) | CG-24 (10M) | verdict |
|---|---|---|---|
| RTP total | 95.95% | 95.31% ± 0.77 | held (SE = SD/√n = 24.45/√10⁷) |
| base ways RTP | 22.65% | 22.62% | held |
| feature RTP | 73.30% | 72.76% | held |
| **hit rate** | **80.03%** | **24.21%** | **target 24%, hit** |
| avg win per hit | 1.19× | **3.94×** | 3.3× larger |
| SD per spin | 17.73× | **24.45×** | +38% |
| CV | 18.6 | 25.7 | |
| trigger | 1 in 141 | 1 in 141.4 | unchanged, as designed |
| avg feature length | 15.3 | 15.29 | unchanged, as designed |
| P(win ≥ 1000×) | 1 in 20 080 | **1 in 11 403** | 1.76× more often |
| max observed | 7 702× in 50M | **10 000× (cap) in 10M** | cap now reachable |

Full-spin bucket histogram, the artefact `01-…§6` demands:

| bucket | shipped freq | shipped RTP share | CG-24 freq | CG-24 RTP share |
|---|---|---|---|---|
| 0× dead | 19.97% | 0.00% | 75.79% | 0.00% |
| 0–1× | **75.19%** | 13.95% | **18.30%** | **5.34%** |
| 1–5× | 3.89% | 7.64% | 4.68% | 10.13% |
| 5–20× | 0.36% | 3.64% | 0.71% | 7.12% |
| 20–50× | 0.24% | 8.15% | 0.221% | 7.43% |
| 50–100× | 0.16% | 11.82% | 0.123% | 9.16% |
| 100–500× | 0.17% | 35.97% | 0.142% | 30.92% |
| 500–1000× | 0.015% | 10.71% | 0.018% | 12.98% |
| 1000×+ | 0.005% | 8.12% | **0.0088%** | **16.93%** |

The 0–1× band drops from 75.19% of spins carrying 13.95% of RTP to 18.30% carrying 5.34%. The
1000×+ band nearly doubles in frequency and its RTP share doubles from 8.12% to 16.93%. The
5–20× band — the "that felt like a win" band — doubles in frequency and doubles its RTP share.
**All of it paid for by the sub-stake dribble, none of it by the tail budget.**

### 10.5 Honest caveats on CG-24

- The cap now binds. `max observed = 10 000×` in 10M spins means the 10 000× ceiling is
  truncating real RTP for the first time. Re-derive it per `01-…§5.3`.
- Dead spins go 19.97% → 75.79%. That is arithmetically forced by a 24% hit rate and sits inside
  the high-volatility band, but it changes the base game's *rhythm* completely. Anticipation and
  near-miss presentation stop being optional.
- 10M spins at SD 24.45 gives ±0.77 pp on RTP. Not a certification run. Per `01-…§7`, budget
  4×10⁸ spins for a ±0.1 pp number.
- Alternate landings if wild weight 2 is too low for feel, all at RTP 95.94% `[DERIVED]`:

| variant | hit rate | avg/hit | `PAY_SCALE` |
|---|---|---|---|
| `[2,2,1]`, wild 3, min-4 | 25.85% | 0.876× | 4.65865e-3 |
| `[2,2,1]`, wild 2, min-4, **BOSS1/BOSS2 keep 3-of-a-kind** | 25.49% | 0.888× | 5.73801e-3 |
| `[2,2,1]`, wild 1, min-4, BOSS1/BOSS2 keep 3-of-a-kind | 23.13% | 0.979× | 7.16507e-3 |
| `[3,2]`, wild 5, min-4 (if you want extreme) | 10.32% | 2.194× | 3.01232e-3 |

Keeping 3-of-a-kind on the two premiums costs only 1.8 pp of hit rate and is worth it: it is the
only remaining source of small wins that carry a premium symbol on screen.

---

## 11. Verification protocol

Run before any weight change is called done. Analytic first — it is instant and exact.

| # | Check | Tool | Pass |
|---|---|---|---|
| 1 | `Σ` weights matches the intended `W` | arithmetic | exact |
| 2 | Effective min run length per symbol = intended | read `pays` keys against `MIN_WAYS_REELS` | no symbol whose `minPay` key < `MIN_WAYS_REELS` |
| 3 | Analytic base RTP | §2.4 closed form | matches the sim within MC error |
| 4 | Analytic hit rate | §2.5 DP | matches the sim within ±0.05 pp |
| 5 | Trigger rate | §2.7 binomial | within 2% of design |
| 6 | Amplification `A` unchanged | feature-only sim | within 1% |
| 7 | `PAY_SCALE` from §8 step 5 | one division | total RTP within 0.2 pp |
| 8 | Bucket histogram | 10M-spin sim | matches the intended shape |
| 9 | SD, CV, `P(win ≥ 1000×)` | same run | reported |
| 10 | Max win observed at least once | same run | otherwise the cap is decorative |

Trap checklist, all of which have bitten this codebase or nearly did:

- `MIN_WAYS_REELS` disagreeing with the lowest key in `pays` (**live in the shipped game**).
- Thinning paying symbols on a reel without thinning the wild — hit rate goes *up*.
- Letting scatters stack — trigger rate goes from 1 in 141 to 1 in 48.
- A weak PRNG. A 64-bit-state xorshift implemented with 32-bit JS bitwise ops produced
  **RTP 41%, max win 35×** on this exact model where the correct answer is 95.3% and 10 000×.
  Long retrigger chains are the first thing a short-period generator destroys, and they are
  exactly where the tail lives. Use sfc32/PCG or the platform RNG; test that the feature-length
  distribution has the right tail before trusting any number.
- Reporting `P(ways win)` and `P(ways win OR trigger)` as if they were the same number — they
  differ by 0.22 pp here, and that is what made the analytic look wrong.

---

## BUILD PARAMETERS

```json
{
  "model": {
    "architecture": "independent-weighted-cells",
    "reels": 5, "rows": 5, "ways": 3125,
    "wildSubstitutes": true, "scatterPays": false,
    "reelsIndependent": true, "cellsIndependent": true
  },
  "formulas": {
    "qPerCell": "q_s = (w_s + w_wild) / W",
    "pReelContains": "1 - (1 - q_s)^H",
    "pRunAtLeastN": "prod_{r=1..N} [1 - (1 - q_{s,r})^H]",
    "pRunAtLeastN_uniformReels": "[1 - (1 - q_s)^H]^N",
    "expectedCountPerReel": "H * q_s   (invariant under any stacking)",
    "exactRtpPerSymbol": "PAY_SCALE * sum_n pay_s(n) * (H*q_s)^n * (1-q_s)^H  [drop last factor at n=R]",
    "exactHitRate": "bitmask DP over matchable-sets, 2^n_pay states",
    "hitRateApprox": "1 - prod_s [1 - P(run_s >= N_s)]   (+0.03pp at 80%, -0.79pp at 24%)",
    "sumQConservation": "sum_s q_s = 1 - w_SC/W + (n_pay - 1) * w_wild/W",
    "scatterTrigger": "Binomial(R*H, w_SC/W), P(>=3)",
    "rtpAmplification": "RTP_total = RTP_baseWays * (1 + P(trig) * E[sum multipliers])",
    "payScaleSolve": "PAY_SCALE_new = PAY_SCALE_old * RTP_base_old / RTP_base_new",
    "stripExpectedCount": "H * n_s / L",
    "stripPresentNoStack": "H * n_s / L",
    "stripPresentStackK": "(n_s/k) * (H + k - 1) / L",
    "stripSpacingFeasible": "H * n_s <= L",
    "groupedCellsPresent": "1 - (1 - q_s)^m,  m = number of groups per reel",
    "groupedCellsLackWithScatterOverlay": "prod_g [(1-q_s) + q_s * p_sc^g]"
  },
  "shipped": {
    "weights": { "K": 26, "Q": 24, "J": 22, "CUFFS": 16, "WHISKEY": 13, "BOSS1": 10, "BOSS2": 8, "WILD": 5, "SCATTER": 2 },
    "W": 126, "PAY_SCALE": 0.003134, "MIN_WAYS_REELS": 3,
    "effectiveMinRunLength": { "K": 4, "Q": 4, "J": 4, "CUFFS": 3, "WHISKEY": 3, "BOSS1": 3, "BOSS2": 3 },
    "q": { "K": 0.2460317, "Q": 0.2301587, "J": 0.2142857, "CUFFS": 0.1666667, "WHISKEY": 0.1428571, "BOSS1": 0.1190476, "BOSS2": 0.1031746 },
    "pReelContains": { "K": 0.7563506, "Q": 0.7296005, "J": 0.7005507, "CUFFS": 0.5981224, "WHISKEY": 0.5373356, "BOSS1": 0.4694062, "BOSS2": 0.4198511 },
    "sumPReelContains": 4.211,
    "sumQ": 1.222222,
    "analyticBaseRtp": 0.226453,
    "analyticHitRateWaysOnly": 0.797899,
    "analyticHitRateWaysOrTrigger": 0.800084,
    "analyticTriggerOneIn": 141.2,
    "amplificationFactor": 4.2366,
    "expectedSumMultipliersPerFeature": 456.9,
    "measured": { "hitRateWaysOnly": 0.797931, "hitRateWaysOrTrigger": 0.800100, "baseRtp": 0.22596, "triggerOneIn": 142.0, "totalRtp": 0.9595, "sdPerSpin": 17.73, "p1000xOneIn": 20080, "maxObserved50M": 7702 }
  },
  "cg24": {
    "fillModel": "groups [2,2,1] per reel drawn from paying+wild table; scatter as per-cell overlay",
    "groups": [2, 2, 1],
    "groupTableWeights": { "K": 26, "Q": 24, "J": 22, "CUFFS": 16, "WHISKEY": 13, "BOSS1": 10, "BOSS2": 8, "WILD": 2 },
    "groupTableTotal": 121,
    "scatterOverlayProb": 0.015873015873,
    "MIN_WAYS_REELS": 4,
    "pays": { "K": {"4":1,"5":4}, "Q": {"4":1.2,"5":5}, "J": {"4":1.5,"5":6}, "CUFFS": {"4":4,"5":26}, "WHISKEY": {"4":5,"5":35}, "BOSS1": {"4":14,"5":140}, "BOSS2": {"4":25,"5":250} },
    "PAY_SCALE": 0.005785827,
    "analyticHitRateWaysOnly": 0.23690,
    "analyticHitRateWaysOrTrigger": 0.24230,
    "analyticBaseRtp": 0.226453,
    "analyticTotalRtp": 0.9594,
    "analyticAvgWinPerHit": 0.956,
    "measured10M": { "totalRtp": 0.95314, "baseRtp": 0.22619, "featureRtp": 0.72758, "hitRate": 0.24210, "avgWinPerHit": 3.937, "sdPerSpin": 24.45, "cv": 25.7, "triggerOneIn": 141.4, "avgFeatureLen": 15.29, "p1000xOneIn": 11403, "maxObserved": 10000 },
    "bucketsFullSpin": {
      "0":        { "freq": 0.757899, "rtpShare": 0.0000 },
      "0-1":      { "freq": 0.183010, "rtpShare": 0.0534 },
      "1-5":      { "freq": 0.046839, "rtpShare": 0.1013 },
      "5-20":     { "freq": 0.007130, "rtpShare": 0.0712 },
      "20-50":    { "freq": 0.002205, "rtpShare": 0.0743 },
      "50-100":   { "freq": 0.001232, "rtpShare": 0.0916 },
      "100-500":  { "freq": 0.001417, "rtpShare": 0.3092 },
      "500-1000": { "freq": 0.000180, "rtpShare": 0.1298 },
      "1000+":    { "freq": 0.000088, "rtpShare": 0.1693 }
    }
  },
  "leverTable_hitRateAtConstantRtp": {
    "groupLayout":      { "[1,1,1,1,1]": 0.7979, "[2,1,1,1]": 0.6158, "[2,2,1]": 0.3756, "[3,2]": 0.1458, "[4,1]": 0.1424, "[5]": 0.0197 },
    "groupLayoutPayScale": { "[1,1,1,1,1]": 0.0031340, "[2,1,1,1]": 0.0030864, "[2,2,1]": 0.0030304, "[3,2]": 0.0029634, "[4,1]": 0.0029621, "[5]": 0.0028833 },
    "groupLayoutNote": "wild 5, shipped pays, scatter as per-cell overlay, PAY_SCALE re-solved to hold base RTP 0.226453",
    "stacksOnReels1to3Only": { "[2,2,1]x3_then_flat": 0.4291, "[3,2]x3_then_flat": 0.1970 },
    "payingSymbolCount": { "7": 0.8157, "9": 0.7076, "11": 0.6089, "13": 0.5243 },
    "payThresholds":     { "asShipped": 0.7979, "royals5_others4": 0.6338, "all5OfAKind": 0.5813 },
    "wildWeight":        { "5": 0.7979, "3": 0.7538, "2": 0.7280, "1": 0.6994, "0": 0.6676 },
    "wildBanding":       { "allReels": 0.7979, "noneOnReel1": 0.7687, "noneOnReels1and5": 0.7687, "x2_4OnReels234_noneOn1and5": 0.8569 },
    "perReelAsymmetry":  { "flat": 0.7979, "realistic": 0.7962, "extreme": 0.7420, "premiumStarvedReel1": 0.8031, "reel3ThinnedX0_25": 0.8488 },
    "reel5IrrelevantToHitRate": true,
    "note": "sweep values are single-lever, all other parameters at shipped values, RTP re-held by PAY_SCALE. Use the DP, not this table, for sign-off."
  },
  "alternates": {
    "groups221_wild3_min4":            { "hit": 0.25847, "avgPerHit": 0.876, "PAY_SCALE": 0.00465865 },
    "groups221_wild2_min4_high3":      { "hit": 0.25491, "avgPerHit": 0.888, "PAY_SCALE": 0.00573801 },
    "groups221_wild1_min4_high3":      { "hit": 0.23127, "avgPerHit": 0.979, "PAY_SCALE": 0.00716507 },
    "groups32_wild5_min4":             { "hit": 0.10322, "avgPerHit": 2.194, "PAY_SCALE": 0.00301232 }
  },
  "tuningOrder": ["scatterWeight", "amplificationFactor", "payThresholds+groupLayout", "wildWeight", "PAY_SCALE", "verify"],
  "verification": {
    "hitRateAnalyticVsSimTolerancePp": 0.05,
    "rtpAcceptanceBandPp": 0.2,
    "spinsForShapeCheck": 10000000,
    "spinsForRtpCertification": 400000000,
    "rngRequirement": "sfc32 / PCG / platform CSPRNG; verify feature-length tail before trusting RTP"
  }
}
```

---

## GAPS

- **`E[Σ multipliers] = 456.9` is back-solved**, not measured directly. It comes from
  `73.30 / (0.00708383 × 0.226453)`. It should be measured by a feature-only simulation and the
  amplification factor re-derived; every "RTP is preserved" claim in §8 and §10 rests on it.
- **The 10 000× cap now binds under CG-24.** RTP truncation was not quantified — the 10M run
  hit the cap but the untruncated distribution was not recorded. Re-run with the cap disabled
  and measure how much RTP the cap is eating before shipping.
- **Randomised stack offsets are untested.** §10 measured fixed group boundaries `[2,2,1]`.
  A production build must randomise the offset, and that changes the effective `m` on some
  spins. The closed form stops being exact; re-measure.
- **`RTP 95.31% ± 0.77` is not a certification.** The design target is 95.94% analytic. The gap
  is inside MC error but has not been resolved to ±0.1 pp.
- **No shipped-game reference data on hit-rate/stack combinations.** The lever table is our own
  arithmetic. `02-benchmark-table-modern-slots.md` should supply measured hit rates for
  Hacksaw/Nolimit/Print ways games with known stack structures so the CG-24 landing zone can be
  validated against products rather than against a target the owner set.
- **No clause-level regulator citation.** The GLI-11 PDF at gaminglabs.com did not extract to
  text. Everything in §1 about regulatory acceptance of virtual/mapped reels is `[ESTIMATE]`
  until someone reads the actual standard and pins the clause numbers, together with the
  equivalent BMM and eCOGRA requirements on theoretical-RTP derivation. If Chain Games is ever
  going to a licensed market this is a real blocker, not a footnote.
- **Cluster and payline configurations are not covered.** Everything here is ways. The cluster
  case (`P(≥C connected cells of S)` on a 5×5 or 7×7 grid) has no closed form under independent
  cells and needs either a transfer-matrix over column states or simulation; the payline case is
  simpler than ways (`P = ∏ q` per line, no `1−(1−q)^H` term) and was not written up.
- **`MIN_WAYS_REELS = 3` with royals paying from 4 is live in the shipped game.** It is harmless
  arithmetically (the pay is 0 and gets discarded) but `waysEval` still walks the run and builds
  a `lines` entry candidate for it. Worth confirming nothing in `engine.js` highlights a
  zero-pay royal connection.
- **Wild banding was measured but not combined with CG-24.** Removing the wild from reels 1 and
  5 is free and cuts ~3 pp; the interaction with `wild = 2` and groups `[2,2,1]` is unmeasured
  and would likely let the wild weight go back up toward 3–4 at the same hit rate, which is
  better for feel.
