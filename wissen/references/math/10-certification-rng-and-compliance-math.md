# Certification, RNG and the math a test lab checks

How to build a slot so it passes an independent test lab, and how to tell — before you submit —
that it will not.

Confidence tags: `[OFFICIAL]` quoted or paraphrased from a published standard, clause cited ·
`[MEASURED]` from our own simulator against `src/math.js` · `[DERIVED]` computed here from stated
inputs, arithmetic shown · `[ESTIMATE]` informed judgement.

Primary sources used throughout:
- GLI-19 *Standards for Interactive Gaming Systems* v3.0 (2020) — the online/RGS standard.
- GLI-11 *Standards for Gaming Devices* v3.0 (2016) — still the reference for RNG mechanics;
  GLI-19 Chapter 3 is a near-verbatim descendant of GLI-11 Chapter 3.
- NIST SP 800-90A Rev.1 (DRBG constructions), SP 800-22 Rev.1a (statistical test suite),
  SP 800-90B (entropy sources).
- Stake Engine `math-sdk` public docs (the lookup-table architecture).
- Stake provably-fair published implementation.

Read `01-volatility-and-distribution-shaping.md` first — the distribution numbers used here come
from that measurement run.

---

## 0. The five separable claims

A certification submission is not one claim. It is five, and they are tested by different people
with different tools. Confusing them is the most common reason a first submission bounces.

| # | Claim | Tested by | Evidence you must ship |
|---|---|---|---|
| 1 | The RNG is unpredictable and unbiased | source-code review + statistical battery on raw output | RNG design doc, entropy source, seeding path |
| 2 | The mapping from RNG to game symbols is unbiased | source-code review + battery on *final outcome output* | the scaling/weighted-draw functions |
| 3 | The outcome is fixed at bet time and nothing downstream can change it | source-code review + architecture review | outcome/presentation split, server authority |
| 4 | The theoretical RTP is what you claim, and every advertised outcome is reachable | math report review + independent re-simulation | analytic RTP derivation + simulation + histogram |
| 5 | Any completed game can be reconstructed | log schema review + replay demo | game recall, seed/outcome records |

Claims 1 and 2 are the RNG chapter. Claim 3 is the game-requirements chapter. Claim 4 is the math
report. Claim 5 is the logging chapter. **Our game currently has a defect in 2, 4 and 5, and an
architectural question mark on 1.** Section 8 is the itemised verdict.

---

## 1. What the standard actually requires of the RNG

### 1.1 The clause list, condensed

`[OFFICIAL]` GLI-19 v3.0 Chapter 3 / GLI-11 v3.0 Chapter 3.

| Clause | Requirement | What it means for code |
|---|---|---|
| GLI-19 3.2.1 | Lab reviews source for **all** core randomness, scaling and shuffling algorithms; looks for bias, implementation errors, malicious code, "undisclosed switches or parameters having a possible influence on randomness and fair play" | every function between entropy and symbol must be reviewable, and there must be no config flag that changes odds |
| GLI-19 3.2.2 | Statistical tests applied to **final outcome output** (after scaling/shuffling/mapping), evaluated collectively at a **99% confidence level** | you are not tested on `rng()`; you are tested on the symbols that land on the reels |
| GLI-19 3.2.3 | Each possible selection equally likely; where the design is non-uniform, the outcome must conform to the *intended* distribution. "All scaling, mapping, and shuffling algorithms used shall be unbiased, as verified by source code review. The discard of RNG values is permissible in this context and may be necessary to eliminate bias." | rejection sampling is explicitly blessed |
| GLI-11 3.2.3(a) | phrased harder: "**entirely free of bias**" | "small bias" is not a defence |
| GLI-19 3.2.4 | Knowledge of one draw gives no information about a future draw; RNG must not discard or modify selections based on previous selections except by design | no "cooling off", no pity timer, no streak-breaker |
| GLI-19 3.2.5 | The set of possible outcomes (the RNG period) shall be "sufficiently large to ensure that all outcomes shall be available on every draw with the appropriate likelihood" | period must exceed the outcome space by a wide margin — see 1.2 |
| GLI-11 3.2.6 | The RNG **state must be modified between every game** unless a cryptographic RNG is implemented | with a CSPRNG this clause is satisfied for free; with a PRNG you need background cycling |
| GLI-11 3.3.2 | Initial seed "randomly determined by an uncontrolled and unpredictable event"; games must not synchronise even when booted simultaneously; seed set "sufficiently large" | no `seed = Date.now()`, no shared constant seed |
| GLI-19 3.3.1 | The RNG used for outcome determination **shall be cryptographically strong** | this is not optional for online. Mersenne Twister, xorshift, LCG, `Math.random` — all fail here |
| GLI-19 3.3.2 | Resistant to (a) direct cryptanalytic attack, (b) known-input attack, (c) state-compromise extension attack | see 1.3 |

### 1.2 Period and state space — what number is big enough

GLI does not name a number. `[OFFICIAL]` It says "sufficiently large". The operative test is
derivable, and it is this:

```
required period  >>  (number of distinct outcomes) × (draws consumed per outcome)
```

More precisely, a period `P` and a per-spin consumption of `d` draws means the RNG can produce at
most `P` distinct spin sequences; any outcome whose probability is below `1/P` is **unreachable**,
which directly violates 3.2.5 ("all outcomes shall be available on every draw").

**Our game, worked.** `[DERIVED]`

- Base spin: 5 reels × 5 cells = **25 independent weighted draws**, each from a 126-weight table.
- Free spins: average feature length 15.3 spins `[MEASURED]` → 15.3 × 25 = 382.5 draws.
- Feature rate 1 in 141 `[MEASURED]` → expected extra draws per paid spin = 382.5 / 141 = 2.71.
- **Expected draws per paid spin ≈ 27.7.** Worst case (400-spin feature cap): 25 + 400×25 = 10 025.

Distinct base boards = 126²⁵ = 10^52.6. `[DERIVED]` (log₁₀126 = 2.1004, ×25 = 52.51 → 3.2×10⁵².)

A 32-bit PRNG has period ≤ 2³² ≈ 4.3×10⁹. It can therefore generate at most 4.3 billion of the
3.2×10⁵² possible boards — **it cannot produce 99.99999...% of them.** A 64-bit state gives
1.8×10¹⁹, still nowhere near. This is the single clearest reason `Math.random` (xorshift128+,
128-bit state, ~10³⁸ period, and not cryptographically strong) fails: not the statistics, the
*reachability*.

`[DERIVED]` Rule to build to: **use a CSPRNG with ≥256-bit internal state.** Period ≥ 2²⁵⁶ ≈
10⁷⁷ > 10⁵² by 25 orders of magnitude. Every board is reachable, with margin, and the clause
stops being a discussion.

NIST SP 800-90A Rev.1 operational limits, Tables 2 and 3: `[OFFICIAL]`

| DRBG | Security strength | seedlen | Max bits per request | Reseed interval (requests) |
|---|---|---|---|---|
| Hash_DRBG (SHA-256) | 256 | 440 bits | 2¹⁹ (65 536 bytes) | ≤ 2⁴⁸ |
| HMAC_DRBG (SHA-256) | 256 | — (outlen 256) | 2¹⁹ | ≤ 2⁴⁸ |
| CTR_DRBG (AES-256, df) | 256 | 384 bits (outlen+keylen) | min(B, 2¹⁹), B = (2^ctr_len − 4)·blocklen | ≤ 2⁴⁸ |

Minimum entropy for instantiate and reseed = `security_strength` = **256 bits**. `[OFFICIAL]`

`[DERIVED]` At one request per spin (100 bytes for a base spin, 800 bits — well under the 2¹⁹-bit
cap), 2⁴⁸ requests = 2.8×10¹⁴ spins between mandatory reseeds. At 500 spins/second sustained that
is **17 800 years**. The reseed interval is never the binding constraint; ship the reseed anyway
because clause 3.3.2(c) requires periodic state modification regardless.

### 1.3 The three attacks, and what each one forbids

`[OFFICIAL]` GLI-19 3.3.2 / GLI-11 3.6.2.

**(a) Direct cryptanalytic attack.** Given past outputs, predicting future outputs must be
computationally infeasible. "This shall be ensured through the appropriate use of a recognized
cryptographic algorithm (RNG algorithm, hash, cipher, etc.)."

Forbids: LCG, Mersenne Twister (state recoverable from 624 consecutive 32-bit outputs), xorshift /
xoshiro / PCG (state recoverable from a handful of outputs), and `Math.random` in every engine.
V8's `Math.random` is xorshift128+ — its state is recoverable from two consecutive outputs, and
published exploits do exactly this.

Permits: HMAC_DRBG, CTR_DRBG, Hash_DRBG, ChaCha20-based CSPRNGs, `crypto.randomBytes` /
`crypto.getRandomValues` / `getrandom(2)`, and HMAC-SHA256 keyed-stream constructions (the
provably-fair family, section 7).

**(b) Known-input attack.** "It shall be infeasible to computationally determine or reasonably
estimate the state of the RNG after initial seeding. **In particular, the RNG shall not be seeded
from a time value alone.** The manufacturer shall ensure that games will not have the same initial
seed."

Forbids, concretely:
```js
// every one of these is an automatic fail
const rng = mulberry32(Date.now());
const rng = mulberry32(performance.now() | 0);
const rng = mulberry32(playerId ^ Date.now());   // playerId is public
const rng = mulberry32(1234);                     // "we'll change it before launch"
```
`[DERIVED]` A millisecond timestamp over a one-year window is log₂(3.15×10¹⁰) = **34.9 bits** of
entropy, and an attacker who knows the spin happened at 14:03:22 ±2 s has 4000 candidates — 12
bits. That is brute-forceable in microseconds.

Correct: seed from the OS entropy pool, 256 bits minimum, per process, and never from a value
derivable from anything the player or the network can observe.

**(c) State-compromise extension attack.** "The RNG shall periodically modify its state, through
the use of external entropy, limiting the effective duration of any potential exploit by a
successful attacker."

This is the clause that mandates **reseeding**, and it is the one most often missed. A CSPRNG
seeded once at process start and run for a month satisfies (a) and (b) and fails (c): if the state
leaks (core dump, heap read, side channel) every future spin for the life of the process is
predictable. Build a reseed on a policy — see 2.5.

**Background cycling** `[OFFICIAL]` GLI-11 3.2.6(a): if you discard an unpredictable number of RNG
values between games to satisfy the "state modified between every game" clause, the count of
discarded values **may not come from the primary RNG** — it must come from a *secondary RNG,
independent and asynchronous to the primary*. This is a land-based-era mechanism and is unnecessary
for a CSPRNG (3.2.6 exempts cryptographic RNGs explicitly). Do not implement it. If you do
implement it and wire the discard count to the primary RNG, that is a documented fail.

---

## 2. Scaling without bias — the code

Claim 2 from section 0. This is where most first submissions actually fail, and it is entirely a
code problem with a known correct answer.

### 2.1 The modulo bias, made vivid

Take a 3-bit RNG producing 0..7 uniformly, and map it to 3 outcomes with `r % 3`:

| r | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| r % 3 | 0 | 1 | 2 | 0 | 1 | 2 | 0 | 1 |

`[DERIVED]` Outcome 0: {0,3,6} → 3/8 = 0.3750. Outcome 1: {1,4,7} → 3/8 = 0.3750.
Outcome 2: {2,5} → 2/8 = 0.2500.

Outcome 2 is **25% under-represented** (0.25 vs 0.3333). If outcome 2 were the scatter, the feature
trigger rate would be 25% off and the RTP with it.

**The general statement.** `[DERIVED]` For `r` uniform on `{0 … 2^B − 1}` and `q = floor(2^B / n)`,
`m = 2^B mod n`:

```
P(r mod n = j)  =  (q + 1) / 2^B      for j < m        ← over-represented
                =   q      / 2^B      for j >= m
relative excess =  1 / q
```

Real magnitudes at 32 bits are small but structurally identical. Our reel weight total is 126:

`[DERIVED]`
```
2^32                       = 4 294 967 296
q = floor(2^32 / 126)      =    34 087 042
126 × 34 087 042           = 4 294 967 292
m = 2^32 mod 126           =             4
```

Residues {0, 1, 2, 3} occur 34 087 043 times; residues {4 … 125} occur 34 087 042 times.

```
P(residue 0)    = 34 087 043 / 2^32 = 7.9365082e-3
P(residue 125)  = 34 087 042 / 2^32 = 7.9365079e-3
relative excess = 1 / 34 087 042     = 2.934e-8
```

2.9 parts per hundred million. Statistically undetectable in any feasible test. **It still fails.**
GLI-11 3.2.3(a) says *entirely free of bias, as verified by source code review* — the review, not
the test, is what catches it, and the reviewer's finding is binary.

The failure mode that *is* detectable: the same `%` applied to a small RNG output. `getRandomValues`
into a `Uint8Array` and `byte % 126` gives `q = floor(256/126) = 2`, `m = 256 mod 126 = 4` — so
residues {0,1,2,3} get **3** chances out of 256 while {4…125} get **2**. A **50% relative excess on
four residues**, and with our weight table sorted descending all four land inside K:

`[DERIVED]` cumulative residue ranges — K 0–25, Q 26–49, J 50–71, CUFFS 72–87, WHISKEY 88–100,
BOSS1 101–110, BOSS2 111–118, WILD 119–123, SCATTER 124–125.

| Symbol | byte-count / 256 | P actual | P fair (w/126) | relative error |
|---|---|---|---|---|
| K | 4×3 + 22×2 = 56 | 0.21875 | 0.2063492 | **+6.01%** |
| Q | 24×2 = 48 | 0.1875 | 0.1904762 | −1.56% |
| J | 44 | 0.171875 | 0.1746032 | −1.56% |
| CUFFS | 32 | 0.125 | 0.1269841 | −1.56% |
| WHISKEY | 26 | 0.1015625 | 0.1031746 | −1.56% |
| BOSS1 | 20 | 0.078125 | 0.0793651 | −1.56% |
| BOSS2 | 16 | 0.0625 | 0.0634921 | −1.56% |
| WILD | 10 | 0.0390625 | 0.0396825 | −1.56% |
| SCATTER | 4 | 0.015625 | 0.0158730 | −1.56% |

A 6.01% excess on the lowest-paying symbol and a 1.562% deficit on the wild and the scatter.
`[DERIVED]` The feature trigger falls from 1 in 141.167 to 1 in 147.40:

```
p_scatter = 4/256 = 0.015625 = 1/64        (fair: 2/126 = 0.0158730)
P(>=3 scatters | Binomial(25, 1/64)) = 0.00678448
1 / 0.00678448 = 147.40
```

A **4.23% relative fall in feature rate** — `(0.00708382 − 0.00678448) / 0.00708382` — which at a
73.30% feature RTP costs **3.10 percentage points of RTP**. This is not a rounding concern; it is a
broken game.

### 2.2 The correct fix: rejection sampling

```js
/**
 * Uniform integer in [0, n) with provably zero bias.
 * nextU32() must return a uniformly distributed unsigned 32-bit integer
 * from a cryptographic source.
 */
function randBelow(n, nextU32) {
  if (!Number.isInteger(n) || n <= 0 || n > 0x100000000) {
    throw new RangeError('randBelow: n must be an integer in [1, 2^32]');
  }
  if (n === 0x100000000) return nextU32();
  // Largest multiple of n that fits in 32 bits. Values >= limit are rejected.
  const limit = 0x100000000 - (0x100000000 % n);
  let r;
  do { r = nextU32(); } while (r >= limit);
  return r % n;
}
```

**Why it is exactly unbiased.** `[DERIVED]` The accepted set `{0 … limit−1}` has exactly `limit`
elements and `limit` is an exact multiple of `n`, so each residue class contains exactly `limit/n`
values. Conditional on acceptance, every residue has probability `(limit/n)/limit = 1/n`. Exactly.
Rejection is independent across attempts, so the conditional distribution is the unconditional one.

**Cost.** `[DERIVED]` Acceptance probability = `limit / 2³²`. For n = 126:
`limit = 4 294 967 296 − 4 = 4 294 967 292`, acceptance = 0.99999999907, expected draws per call =
1.00000000093. For the pathological case n = 2³¹ + 1: acceptance = 0.5000000002, expected draws = 2.
**Worst case is 2 draws in expectation, always.** Never loop-bound it with a fallback that returns a
biased value on timeout — that reintroduces the bias and is a review finding.

**The 64-bit variant** (needed if `n` can exceed 2³², e.g. selecting from a giant lookup table):

```js
function randBelow64(n, nextU64 /* returns BigInt */) {
  const TWO64 = 1n << 64n;
  const limit = TWO64 - (TWO64 % n);
  let r;
  do { r = nextU64(); } while (r >= limit);
  return r % n;
}
```

**Lemire's alternative** (multiply-shift, one division in the rare path — the standard fast
unbiased method, and accepted by reviewers because the proof is published):

```js
function randBelowLemire(n, nextU32) {
  let x = nextU32();
  let m = BigInt(x) * BigInt(n);      // 64-bit product
  let l = Number(m & 0xFFFFFFFFn);    // low 32 bits
  if (l < n) {
    const t = (0x100000000 - n) % n;  // 2^32 mod n
    while (l < t) {
      x = nextU32();
      m = BigInt(x) * BigInt(n);
      l = Number(m & 0xFFFFFFFFn);
    }
  }
  return Number(m >> 32n);
}
```
Cite the source in the design doc (Lemire, *Fast Random Integer Generation in an Interval*, ACM
TOMACS 2019) — reviewers compare against published references, GLI-19 3.2.1 says so explicitly.

### 2.3 The weighted draw, exact — our reel

Our reels are **independent weighted cells**, not strips. `[MEASURED]` Weights:

| Symbol | Weight |
|---|---|
| K | 26 |
| Q | 24 |
| J | 22 |
| CUFFS | 16 |
| WHISKEY | 13 |
| BOSS1 | 10 |
| BOSS2 | 8 |
| WILD | 5 |
| SCATTER | 2 |
| **Total** | **126** |

The float implementation everyone writes first:

```js
// BIASED and non-reproducible across platforms — do not ship in the outcome path
function pickSymbolFloat(rng, weights, total) {
  let r = rng() * total;                  // float multiply
  for (const [sym, w] of weights) {
    r -= w;                               // accumulating FP error
    if (r < 0) return sym;
  }
  return weights[weights.length - 1][0];  // silent fallthrough on FP edge
}
```

Three separate findings in one function: (1) the float-to-index map is not provably uniform,
(2) repeated subtraction accumulates rounding error that is weight-order-dependent, (3) the
fallthrough `return` is a *silent* correction that changes the distribution — exactly the "modify
outcomes" pattern GLI-19 4.5.2(b) prohibits.

The exact version:

```js
// Provably uniform. Every symbol receives exactly weight/total.
const REEL = [
  ['K', 26], ['Q', 24], ['J', 22], ['CUFFS', 16], ['WHISKEY', 13],
  ['BOSS1', 10], ['BOSS2', 8], ['WILD', 5], ['SCATTER', 2],
];
const REEL_TOTAL = 126;   // assert this at load: REEL.reduce((s,[,w])=>s+w,0) === REEL_TOTAL

function pickSymbol(nextU32) {
  let r = randBelow(REEL_TOTAL, nextU32);   // exact integer in [0,126)
  for (let i = 0; i < REEL.length; i++) {
    const w = REEL[i][1];
    if (r < w) return REEL[i][0];
    r -= w;
  }
  throw new Error('unreachable: weight table does not sum to REEL_TOTAL');
}
```

`[DERIVED]` P(SCATTER) = 2/126 = 0.015873015873…, exactly, on every draw, forever. The `throw` is
correct: it can only fire if the table and the total disagree, which is a build error, not a game
event. A reviewer reading `throw` sees "cannot silently corrupt the distribution"; a reviewer
reading `return lastSymbol` sees a bias sink.

**Alias method** for large tables (O(1) instead of O(k)) — safe if and only if both the column draw
and the coin flip are unbiased integers:

```js
// build once; then each draw is 2 unbiased integer draws
function aliasDraw(prob, alias, nextU32) {
  const k = prob.length;
  const col = randBelow(k, nextU32);          // uniform column
  const coin = randBelow(1 << 24, nextU32);   // 24-bit fixed-point comparison
  return coin < prob[col] ? col : alias[col]; // prob[] stored as round(p * 2^24)
}
```
`[DERIVED]` Fixed-point at 2²⁴ gives a per-outcome error ≤ 2⁻²⁴ = 5.96e-8 unless you rescale the
`prob` table so the integers sum exactly — do the rescale, and the alias table becomes exact.
Reviewers do check this.

### 2.4 Shuffles

If you shuffle anything (pick-bonus prize pools, card-style features), Fisher-Yates with an
unbiased `randBelow`, iterating **downward**:

```js
function shuffle(a, nextU32) {
  for (let i = a.length - 1; i > 0; i--) {
    const j = randBelow(i + 1, nextU32);   // note: i+1, inclusive of i
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}
```
`[DERIVED]` The two classic bugs a reviewer looks for: `randBelow(a.length)` instead of
`randBelow(i+1)` (produces a non-uniform permutation — for n=3 it generates 27 equally likely
paths over 6 permutations, so 3 permutations get 5/27 and 3 get 4/27, a 25% skew), and
`sort(() => rng() - 0.5)` (wildly non-uniform, engine-dependent, an instant fail).

### 2.5 Reseeding policy that satisfies 3.3.2(c)

```js
class OutcomeRng {
  #drbg;              // HMAC_DRBG(SHA-256) or crypto.getRandomValues wrapper
  #requestsSinceReseed = 0;
  #seededAt = 0;

  static RESEED_REQUESTS = 1 << 20;      // 1 048 576 spins
  static RESEED_SECONDS  = 3600;         // 1 hour

  next32() {
    if (this.#requestsSinceReseed >= OutcomeRng.RESEED_REQUESTS ||
        Date.now() - this.#seededAt > OutcomeRng.RESEED_SECONDS * 1000) {
      this.#reseed();                     // 256 bits from the OS entropy pool
    }
    this.#requestsSinceReseed++;
    return this.#drbg.next32();
  }
}
```
`[ESTIMATE]` The thresholds are policy, not standard — GLI names no number. 2²⁰ requests / 1 hour
is defensible and cheap; it bounds the exploit window after a hypothetical state compromise to at
most one hour. Document the chosen numbers and the rationale in the RNG design doc; an
undocumented reseed is worse than a documented conservative one.

Reseed entropy must be **external**: `crypto.randomBytes(32)` on Node, `getrandom(2)` /
`/dev/urandom` on Linux, `BCryptGenRandom` on Windows. Not the primary RNG's own output — that is
a no-op that a reviewer will call out.

### 2.6 Why `rng() -> [0,1)` is the wrong primitive

This is the direct answer to our architecture question, and it has three parts.

**(a) A float in [0,1) cannot carry a bias proof.** `Math.floor(rng() * n)` is unbiased only if the
set of values `rng()` can return is (i) known, (ii) uniform on that set, and (iii) of size divisible
by `n`. A double has a 53-bit mantissa; if `rng()` is built as `u53 / 2⁵³` the bias is bounded by
`n / 2⁵³` = 126 / 9.007e15 = **1.4e-14** `[DERIVED]` — negligible, but still nonzero, and the
reviewer must reconstruct that argument from your float construction. If `rng()` is built as
`u32 / 2³²` the bias is `n / 2³²` = 2.9e-8 — the same as the modulo bias you were trying to avoid.
If `rng()` is `Math.random()`, you cannot make the argument at all because the engine does not
guarantee the construction.

**(b) It destroys reproducibility.** Claim 5 requires bit-exact replay. Float multiplication and
`Math.floor` are IEEE-754 deterministic *in principle*, but the number of `rng()` calls consumed by
a spin becomes the only replay state, and any code path that consumes a conditional extra call
(a rejection, a retry, an early return) desynchronises the stream. With an integer primitive you
log the draw count and the assertion is checkable.

**(c) It hides the draw count.** A rejection-sampling `randBelow` consumes a variable number of
underlying draws. Wrapped behind `rng() -> [0,1)` you cannot expose that, so you cannot implement
rejection at all — which is why the float interface pushes you toward the biased implementation.

`[DERIVED]` **The certifiable primitive is `nextBytes(k) -> Uint8Array` or `nextU32() -> uint32`.**
Keep `rng() -> [0,1)` as a *simulation-only* convenience for tuning runs; never in the outcome path.

The adapter, if you must keep the float interface for the tuning harness:

```js
// simulation / tuning only. Documented as NOT the production outcome path.
function rngFromU32(nextU32) {
  return () => nextU32() / 0x100000000;   // 32-bit granularity, [0,1)
}
// 53-bit version if the tuning harness needs finer resolution
function rng53(nextU32) {
  return () => {
    const hi = nextU32() >>> 5;   // 27 bits
    const lo = nextU32() >>> 6;   // 26 bits
    return (hi * 67108864 + lo) / 9007199254740992;  // (hi*2^26 + lo)/2^53
  };
}
```

---

## 3. The statistical batteries

### 3.1 What GLI actually runs

`[OFFICIAL]` GLI-19 3.2.2 names seven tests and says the lab picks "on a case-by-case basis",
evaluated **collectively at a 99% confidence level**, on the **final outcome output** (post-scaling):

| Test | What it detects | Applied to our game as |
|---|---|---|
| Total Distribution / Chi-square | wrong marginal probabilities | symbol frequency per cell vs the 126-weight table |
| Overlaps | repeated substrings in the stream | repeated board patterns |
| Coupon Collector | short-period or missing outcomes | draws until all 9 symbols seen on a cell |
| Runs | serial dependence, clustering | runs of identical symbols on a cell across spins |
| Interplay Correlation | dependence between values inside one draw | cell (r,c) vs cell (r',c') within a board |
| Serial Correlation | dependence between successive draws | cell (r,c) on spin t vs spin t+1 |
| Duplicates | collisions above/below expectation | duplicate full boards vs birthday expectation |

Note "collectively at 99%": with a battery of 7 tests you expect roughly 7 × 0.01 = 0.07 spurious
failures per run at α = 0.01. `[DERIVED]` Labs handle this with a two-level procedure (run the test
many times, then chi-square or Kolmogorov-Smirnov the resulting p-value distribution against
Uniform(0,1)). **Build the same two-level harness yourself** — a single test run that "passes" tells
you almost nothing.

### 3.2 The chi-square you should run before submitting

Symbol frequency on a single cell, 9 categories, 8 degrees of freedom:

```
χ² = Σ_i (O_i − E_i)² / E_i        E_i = N × w_i / 126
```

`[DERIVED]` Worked, N = 10 000 000 draws on one cell:

| Symbol | w | E = N·w/126 |
|---|---|---|
| K | 26 | 2 063 492.06 |
| Q | 24 | 1 904 761.90 |
| J | 22 | 1 746 031.75 |
| CUFFS | 16 | 1 269 841.27 |
| WHISKEY | 13 | 1 031 746.03 |
| BOSS1 | 10 | 793 650.79 |
| BOSS2 | 8 | 634 920.63 |
| WILD | 5 | 396 825.40 |
| SCATTER | 2 | 158 730.16 |

Critical values, df = 8: χ²₀.₉₉ = **20.090**, χ²₀.₉₅ = 15.507, χ²₀.₀₅ = 2.733, χ²₀.₀₁ = 1.646.
`[OFFICIAL]` (standard tables). Reject on *either* tail — a χ² that is suspiciously *small* means
the output is too uniform, which is the signature of a stratified or "corrected" generator, and
labs flag it.

**Sensitivity, worked against the byte-modulo bug of 2.1.** `[DERIVED]` At N = 10⁷ draws on one
cell:

| Symbol | O (byte%126) | E (fair) | O−E | (O−E)²/E |
|---|---|---|---|---|
| K | 2 187 500 | 2 063 492.06 | +124 007.94 | 7 452.4 |
| Q | 1 875 000 | 1 904 761.90 | −29 761.90 | 465.0 |
| J | 1 718 750 | 1 746 031.75 | −27 281.75 | 426.3 |
| CUFFS | 1 250 000 | 1 269 841.27 | −19 841.27 | 310.0 |
| WHISKEY | 1 015 625 | 1 031 746.03 | −16 121.03 | 251.9 |
| BOSS1 | 781 250 | 793 650.79 | −12 400.79 | 193.8 |
| BOSS2 | 625 000 | 634 920.63 | −9 920.63 | 155.0 |
| WILD | 390 625 | 396 825.40 | −6 200.40 | 96.9 |
| SCATTER | 156 250 | 158 730.16 | −2 480.16 | 38.8 |
| **χ²** | | | | **9 390.0** |

Against a critical value of 20.090. `[DERIVED]` χ² scales linearly in N, so the minimum sample that
detects this bug at 99% is `N = 10⁷ × 20.090 / 9390.0` = **21 395 draws**. Twenty-one thousand.
Any smoke test catches it — which is exactly why it is worth having one in CI.

A subtler defect: a 0.5% relative weight error on K alone. O − E = 0.005 × 2 063 492 = 10 317.46.
χ² contribution = 10 317.46² / 2 063 492.06 = **51.59** at N = 10⁷ — past the threshold on its own.
At N = 10⁵ the same relative error gives 0.516 — invisible. `[DERIVED]` **10⁷ draws per cell
detects a 0.5% weight error; 10⁵ does not.** Run 10⁷ per cell, all 25 cells, and pool the
per-cell statistics into a second-level uniformity test on the 25 p-values.

`[DERIVED]` The detection threshold in closed form — the smallest relative weight error `ε` on
symbol `s` detectable at N draws and significance α:

```
chi2 contribution = N · w_s/126 · epsilon^2       (single-cell, first order)
epsilon_min = sqrt( chi2_crit · 126 / (N · w_s) )
```
For SCATTER (`w = 2`) at N = 10⁷, α = 0.01 single-cell (χ²₍₁₎ = 6.635):
`ε_min = √(6.635 × 126 / (10⁷ × 2))` = √(4.180e-5) = **0.647%**. For K (`w = 26`): **0.179%**.
Rare symbols need more samples for the same relative precision — which is the whole reason the
scatter is the hardest thing to verify and the most damaging thing to get wrong.

### 3.3 NIST SP 800-22 and Dieharder — where they apply and where they do not

`[OFFICIAL]` NIST SP 800-22 Rev.1a defines 15 tests on **binary sequences** (Frequency, Block
Frequency, Runs, Longest Run, Rank, Spectral/DFT, Non-overlapping Template, Overlapping Template,
Universal, Linear Complexity, Serial, Approximate Entropy, Cumulative Sums, Random Excursions,
Random Excursions Variant). Recommended sequence length varies by test; the demanding ones need
**≥ 10⁶ bits per sequence**, and the suite wants **≥ 55 sequences** for the second-level
proportion-of-passes analysis (so ≥ 5.5×10⁷ bits ≈ 7 MB), with pass proportion inside
`p̂ ± 3√(p̂(1−p̂)/m)` where p̂ = 1 − α.

`[DERIVED]` At α = 0.01, m = 55: bound = 0.99 ± 3√(0.99×0.01/55) = 0.99 ± 0.0403 → **at least
50.2 of 55 sequences must pass** each test. Round up: 51/55.

Dieharder (the maintained successor to Diehard) and TestU01 BigCrush are the industry defaults for
raw-stream vetting. `[ESTIMATE]` BigCrush consumes ~2³⁸ bits (~32 GB) and takes hours; run it once
on the raw DRBG output, not per build.

**Where they do *not* apply:** none of these test your *game*. GLI-19 3.2.2 is explicit that the
battery goes on the *final outcome output*. A DRBG that passes BigCrush and a `% 126` scaler
downstream still produces a biased slot. `[DERIVED]` **Test the symbols, not the bytes** — and test
the bytes too, but do not confuse the two.

Practical harness split:

| Layer | Stream tested | Suite | Volume |
|---|---|---|---|
| Entropy source | raw OS entropy | SP 800-90B health tests (Repetition Count, Adaptive Proportion) | continuous, in-process |
| DRBG | raw output bytes | SP 800-22 (55×10⁶ bits) + Dieharder + TestU01 Crush | once per RNG version |
| Scaler | `randBelow(126)` output | chi-square, serial correlation | 10⁷ per call site |
| Game | landed symbols, per cell and per board | all seven GLI tests | 10⁷ boards |
| Math | win distribution | RTP/CI, histogram, tail (section 5) | 10⁸–10⁹ spins or stratified |

---

## 4. Outcome at bet time, and the outcome/presentation split

### 4.1 The rule

`[OFFICIAL]` GLI-19 4.5.2 "Game Selection Process". Determination of events of chance that result
in a monetary award "shall not be influenced, affected, or controlled by anything other than the
values selected by an approved RNG", specifically:

- (a) the game **shall not limit the outcomes available for selection**, except by design;
- (b) the game **shall not modify or discard outcomes selected by the RNG due to adaptive
  behavior**; outcomes shall be used as directed by the rules;
- (c) after selection, the game **shall not display a "near miss"** produced by a variable secondary
  decision — "if the RNG chooses a losing outcome, the game shall not substitute a different losing
  outcome to show to the player";
- (d) events of chance shall be independent and not correlate with prior games:
  - (i) **shall not adjust the likelihood of a bonus/feature based on the history of awards**;
  - (ii) **shall not adapt its theoretical return based on past payouts**;
- (f) outcomes **shall not be affected by bandwidth, latency, bit error rate** or any other property
  of the client-server channel.

`[OFFICIAL]` GLI-19 4.6.5: "the mathematical probability of any chance event occurring for a paid
game shall be constant."

`[OFFICIAL]` GLI-11 4.3.2(a): the game cycle begins "after the player places a wager or commits a
bet". Everything after that instant is presentation.

### 4.2 The architecture this forces

```
                   ┌──────────────── SERVER (certified boundary) ────────────────┐
  bet request  ──▶ │ 1. validate wager, debit balance                            │
                   │ 2. draw N unbiased integers from the certified RNG          │
                   │ 3. evaluate → complete outcome record (board, wins,         │
                   │    feature sequence, every free spin, final total)          │
                   │ 4. persist outcome record + rngRecord (seed id, draw index) │
                   │ 5. credit balance                                           │
                   └──────────────────────────┬─────────────────────────────────┘
                                              │ full outcome, already final
                   ┌──────────────────────────▼─────────────────────────────────┐
   PixiJS client   │ replay it. Timing, anticipation, tiers, sound.              │
                   │ ZERO calls to any RNG that can change a payout.             │
                   └────────────────────────────────────────────────────────────┘
```

**The whole feature is resolved at step 3, before the reels spin visually.** Not "the trigger is
decided and the free spins run later" — every free spin, every multiplier step, every retrigger.
A 400-spin maximum feature is 400 × 25 = 10 000 draws resolved inside the bet request. `[DERIVED]`
At 25 ns per `randBelow` that is 250 µs; the cost argument against pre-resolution does not survive
contact with arithmetic.

### 4.3 What this forbids in our client, concretely

| Client pattern | Verdict | Clause |
|---|---|---|
| `Math.random()` anywhere in `src/` reachable from a payout | fail | 3.3.1, 4.5.2 |
| choosing *which* near-miss board to show when the outcome is a loss | fail | 4.5.2(c) |
| a "teaser" that decides at animation time whether reel 4 lands a scatter | fail | 4.5.2(a)(c) |
| picking the anticipation *duration* from `Math.random()` | **pass** — no payout influence | — |
| picking which of 3 equivalent big-win animations plays | **pass** | — |
| choosing symbol *idle* animation phase randomly | **pass** | — |
| client re-rolling on a dropped websocket frame | fail | 4.5.2(f) |
| any "the player is down, soften the next feature" logic | fail | 4.5.2(d)(i)(ii) |

`[DERIVED]` The clean rule to enforce with a lint rule: **`Math.random` is permitted only in files
under `src/presentation/**` and forbidden everywhere reachable from `src/math.js`.** Add an ESLint
`no-restricted-globals` / `no-restricted-properties` rule scoped by path, plus a CI grep. A lab
reviewer will run exactly that grep.

```js
// .eslintrc — outcome path
{
  "files": ["src/math.js", "src/engine/**", "src/server/**"],
  "rules": {
    "no-restricted-properties": ["error", {
      "object": "Math", "property": "random",
      "message": "Outcome path must use the injected certified RNG."
    }],
    "no-restricted-globals": ["error", { "name": "Date", "message": "No wall-clock in outcome path." }]
  }
}
```

The `Date` ban matters more than it looks: any time value in the outcome path is both a 3.3.2(b)
seeding hazard and a 4.5.2(f) latency-dependence hazard.

### 4.4 Bonus buy is a separate wager with the same rule

`[MEASURED]` Our buy is 104× stake, buy RTP 95.72%. Certification consequences:

- `[OFFICIAL]` GLI-19 4.7.1(a): the minimum percentage requirement "shall be met for all wagering
  configurations". The buy is a wagering configuration. 95.72% clears the 75% floor comfortably.
- `[DERIVED]` The buy RTP and the base RTP must **both** be stated in the math report, and the
  0.23 pp gap (95.95% vs 95.72%) must be explained. It is not automatically a problem — buys are
  routinely priced a fraction below base — but an unexplained gap gets a question.
- The buy outcome is determined at the moment the buy is confirmed. A buy that streams free spins
  one at a time from the server, drawing as it goes, is *also* acceptable provided each draw is from
  the certified RNG and no state outside the RNG influences it — but pre-resolution is far easier to
  prove and far easier to replay.
- `[OFFICIAL]` GLI-19 4.7.2(d): if the buy has a different RTP from the base game and the artwork
  displays an RTP, the artwork must say which is which and how the player realises it.

---

## 5. What the lab verifies about the math

### 5.1 Theoretical RTP must be *computed*, not simulated

The lab compares your **theoretical** RTP against **its own** simulation. If your "theoretical" RTP
is itself a simulation result, there is nothing to compare and the submission is incomplete.

For our game the base-game RTP is exactly computable in closed form, because reels are independent
weighted cells and pays are left-to-right ways.

**Setup.** `[DERIVED]` Each of the 5 cells on a reel is an independent draw from the 126-weight
table. For a paying symbol `s`, let `p_s = (w_s + w_WILD) / 126` be the per-cell probability that
the cell counts toward `s`. The number of contributing cells on one reel is `C_s ~ Binomial(5, p_s)`.

Because the reels are independent, and a ways win of length `k` pays
`pay(s,k) × Π_{r=1..k} C_{s,r}` and requires `C_{s,k+1} = 0`:

```
E[win from s]  =  Σ_{k=3}^{5}  pay(s,k) · ( Π_{r=1..k} E[C_{s,r}] ) · P(C_{s,k+1} = 0)
```
with the trailing factor omitted for k = 5, and
```
E[C_s] = 5 · p_s          P(C_s = 0) = (1 − p_s)^5
```

The product-of-expectations step is valid because `C_{s,1} … C_{s,k}` are independent and
`C_{s,k+1}` is independent of all of them. **No simulation, no approximation.**

`[DERIVED]` The table for our weights (total 126, WILD = 5):

| Symbol | w+5 | p_s | E[C_s] = 5p_s | P(C_s=0) = (1−p_s)⁵ |
|---|---|---|---|---|
| K | 31 | 0.2460317 | 1.2301587 | 0.2436494 |
| Q | 29 | 0.2301587 | 1.1507937 | 0.2703995 |
| J | 27 | 0.2142857 | 1.0714286 | 0.2994493 |
| CUFFS | 21 | 0.1666667 | 0.8333333 | 0.4018776 |
| WHISKEY | 18 | 0.1428571 | 0.7142857 | 0.4626644 |
| BOSS1 | 15 | 0.1190476 | 0.5952381 | 0.5305938 |
| BOSS2 | 13 | 0.1031746 | 0.5158730 | 0.5801489 |
| WILD (own line) | 5 | 0.0396825 | 0.1984127 | 0.8167190 |

Expected ways coefficients — multiply these by `pay(s,k)` and sum:

| Symbol | k=3 coeff | k=4 coeff | k=5 coeff |
|---|---|---|---|
| K | 0.453575 | 0.557969 | 2.817123 |
| Q | 0.412096 | 0.474237 | 2.018307 |
| J | 0.368309 | 0.394617 | 1.411940 |
| CUFFS | 0.232568 | 0.193807 | 0.401878 |
| WHISKEY | 0.168609 | 0.120435 | 0.185934 |
| BOSS1 | 0.111901 | 0.066608 | 0.074723 |
| BOSS2 | 0.079647 | 0.041088 | 0.036535 |

Worked, K at k=3: `E[C]³ × P(C=0)` = `(155/126)³ × (95/126)⁵` = 1.8615875 × 0.2436494 =
**0.453575**. K at k=5: `(155/126)⁵` = **2.817123** (no trailing zero-factor). Compute these as
exact rationals — 126⁵ = 31 757 969 376 fits in a double, so the whole table is exact to the last
digit if you use `Fraction`, and a lab reviewer reproducing it will get the same digits.

**Units.** `pay(s,k)` must be the payout **per way, in units of total bet**. Get this wrong and the
whole derivation is off by a factor of 3125 or by the line-bet denominator. State the convention
explicitly in the math report; it is a routine source of a first-round query.

The identity to solve:

```
RTP_base  =  Σ_s Σ_k  pay(s,k) · coeff(s,k)   +   scatterPay + (base-only modifiers)
0.2265    =  ...                                                            [MEASURED target]
```

**Worked, with a plausible paytable.** `[DERIVED]` — the pays below are a *reconstruction* consistent
with our measured 22.65% base RTP, not the real `src/math.js` values; substitute the real ones and
the arithmetic is unchanged.

| Symbol | pay(3) | pay(4) | pay(5) | contribution |
|---|---|---|---|---|
| K | 0.002 | 0.006 | 0.020 | 0.060597 |
| Q | 0.002 | 0.006 | 0.020 | 0.044036 |
| J | 0.003 | 0.008 | 0.025 | 0.039560 |
| CUFFS | 0.005 | 0.015 | 0.050 | 0.024164 |
| WHISKEY | 0.008 | 0.025 | 0.080 | 0.019235 |
| BOSS1 | 0.015 | 0.050 | 0.150 | 0.016217 |
| BOSS2 | 0.020 | 0.070 | 0.250 | 0.013603 |
| **Σ** | | | | **0.217412** |

K's line: `0.002 × 0.453575 + 0.006 × 0.557969 + 0.020 × 2.817123` =
`0.000907 + 0.003348 + 0.056342` = **0.060597**. Plus ~0.9 pp of scatter pays → 22.65%.

**Read what this table says about the game.** `[DERIVED]`

- **K alone is 6.06 pp of the 22.65 pp base RTP — 26.8% of the whole base game** (27.9% of the
  ways-pay component).
- **K + Q + J = 0.144194 = 66.3% of the ways-pay component.** Two thirds of the base game's return
  is card royals paying two hundredths of a stake per way.
- **93.0% of K's contribution comes from its 5-of-a-kind coefficient (2.817123).** Not from rare
  big hits — from the fact that `E[C_K] = 1.23` per reel means a 5-reel K connection happens on
  `(1 − 0.2436494)⁵ = 24.75%` of spins.

That is the "95.16% of spins pay ≤ 1×" diagnosis from
`01-volatility-and-distribution-shaping.md`, expressed as a closed form instead of a histogram.
**The coefficient table is where the body problem is visible before you simulate anything.** Halving
the royals' per-way pays and moving 4 pp of RTP into the feature is a two-line change whose effect
is computable to seven digits without running the simulator once.

### 5.1b Exact hit rate — the algorithm

The independence approximation is not good enough here and the exact computation is cheap.

`[DERIVED]` Naive independence: `P(symbol s connects ≥3) = (1 − P(C_s = 0))³`:

| Symbol | 1 − P₀ | P(connects ≥3) |
|---|---|---|
| K | 0.7563506 | 0.432683 |
| Q | 0.7296005 | 0.388379 |
| J | 0.7005507 | 0.343810 |
| CUFFS | 0.5981224 | 0.213979 |
| WHISKEY | 0.5373356 | 0.155145 |
| BOSS1 | 0.4694062 | 0.103430 |
| BOSS2 | 0.4198511 | 0.074009 |

Treating the seven as independent gives `P(dead) = Π(1 − p_s) = 0.125529` → hit rate 87.447%.
**Measured dead rate is 19.97%, hit rate 80.03%.** `[MEASURED]` The approximation is off by
7.42 pp, and in a predictable direction: "K dead" and "Q dead" both require *no wild on the reel*,
so the dead events are **positively correlated** and the true dead rate is higher. Never quote the
independence figure in a math report — and note that the size of the gap is itself diagnostic: a
7.4 pp discrepancy says the wild is doing a lot of the connecting work, which is worth knowing
before you retune the weights.

**Exact algorithm — per-reel enumeration plus an AND-convolution over alive-masks.** 128 states,
runs in microseconds, gives the hit rate to full precision.

```
1. Enumerate one reel.
   All compositions of 5 cells into the 9 symbol types: C(5+9-1, 9-1) = C(13,8) = 1287.
   For composition n = (n_K … n_SCATTER):
       weight(n) = 5! / Π n_i!  ×  Π (w_i / 126)^{n_i}
       c_s       = n_s + n_WILD              for each of the 7 paying symbols
       mask(n)   = bitset of { s : c_s >= 1 }        (7 bits, 0..127)
   Accumulate R[mask] += weight(n).      // 128-entry reel distribution, sums to 1

2. AND-convolve R with itself k times to get the alive-mask distribution after k reels.
   Use the superset-sum (zeta) transform, which turns AND-convolution into pointwise product:
       Z[m]  = sum over m' superset of m of R[m']          // 7 * 128 additions
       Zk[m] = Z[m]^k
       A_k   = Mobius-invert(Zk)                            // 7 * 128 subtractions

3. P(no win) = A_3[ empty mask ]   ... but careful: A_3[0] is P(alive-set is empty after 3
   reels), which is exactly P(no symbol connects on reels 1-3) = P(dead spin, ignoring scatters).

4. Hit rate = 1 - A_3[0] - (adjust for scatter-only pays if scatters pay without a way).
```

`[DERIVED]` Extend the same DP to the full RTP by carrying, alongside the mask, the running product
`Π c_s` per surviving symbol. The state space grows, but for a 5-cell reel `c_s ∈ {0…5}`, so per
symbol the product after 5 reels is bounded by 5⁵ = 3125 and the whole thing stays enumerable —
or, more simply, use the closed form of 5.1 for the RTP (which is exact) and this DP only for the
hit rate and the dead rate (which the closed form does not give).

**This pair — closed-form RTP + exact-DP hit rate — is the math report's core.** It converts
"we simulated and got 22.65% / 80.03%" into "we computed 22.65% / 80.03% and the simulation agrees",
which is exactly the comparison the lab performs.

### 5.2 The trigger probability — computed, and it matches

`[DERIVED]` SCATTER weight 2, total 126, and scatters land anywhere on the 5×5 grid, so the number
of scatters on a board is `Binomial(25, 2/126)` with `p = 0.0158730`.

```
P(k) = C(25,k) · p^k · (1−p)^(25−k)
```

| k | C(25,k) | P(k) | spins awarded |
|---|---|---|---|
| 0 | 1 | 0.670314326 | — |
| 1 | 25 | 0.270288035 | — |
| 2 | 300 | 0.052313813 | — |
| 3 | 2 300 | 0.006468912 | 10 |
| 4 | 12 650 | 0.000573855 | 12 |
| 5 | 53 130 | 0.000038874 | 15 |
| 6 | 177 100 | 0.000002090 | 15 |
| ≥7 | — | 0.000000091 | 15 |

```
P(trigger) = P(>=3) = 0.006468912 + 0.000573855 + 0.000038874
                    + 0.000002090 + 0.000000091
            = 0.007083823
1 / 0.007083823 = 141.167
```

`[MEASURED]` simulator reports **1 in 141**. `[DERIVED]` closed form gives **1 in 141.167**. They
agree to 0.12%. *That* is what a passing math report looks like: the analytic number, the simulated
number, and the gap.

### 5.2b Feature length in closed form — and what it says about the multiplier

`[DERIVED]` Expected initial award:
```
E[award | trigger] = ( 10×0.006468912 + 12×0.000573855
                     + 15×(0.000038874 + 0.000002090 + 0.000000091) ) / 0.007083823
                   = 0.07219121 / 0.007083823
                   = 10.191 spins
```

Retriggers make the feature a **branching process**. Each free spin uses the same board
distribution, so each one independently adds `Δ` spins with `{2 scatters: +5, ≥3 scatters: +10}`:

```
r = E[Δ] = 5 × P(2) + 10 × P(>=3)
         = 5 × 0.052313813 + 10 × 0.007083823
         = 0.26156907 + 0.07083823  =  0.3324073
```

Since `r < 1` the process is subcritical and the total length has a closed form:

```
E[L] = E[award] / (1 − r) = 10.191 / 0.6675927 = 15.2653 spins
```

`[MEASURED]` The simulator reports **15.3**. `[DERIVED]` Closed form: **15.2653**. Agreement to
0.23%, from two lines of algebra.

**The length distribution, computed exactly by DP over `(remaining, total)`:** `[DERIVED]`

| Percentile | Feature length L | multiplier at end = 2 + 3(L−1) |
|---|---|---|
| p50 | 12 | 35 |
| p90 | 25 | 74 |
| p99 | 45 | 134 |
| p99.9 | 70 | 209 |
| p99.99 | 95 | 284 |
| p99.999 | 125 | 374 |
| p99.9999 | 150 | 449 |
| p99.99999 | 180 | 539 |

```
P(L >= 400) = 3.17e-15
```

**This kills the `multiplier.max: 5000` parameter twice over.** `[DERIVED]` The structural ceiling
is 1199 (at L = 400), which is a 3.17×10⁻¹⁵ event. The *practical* ceiling — the multiplier a
one-in-a-million feature actually reaches — is **449**. The configured 5000 is 11× above that and
4.2× above a value that itself occurs three times in a quadrillion features. See 5.6.

It also confirms `maxSpins: 400` is a safety rail, not a design parameter: it truncates
3.17×10⁻¹⁵ of the distribution. That is fine — a cap that never binds is harmless; an *advertised
award* that never occurs is not.

Do the same for every advertised probability. If a number in the report has no closed form and no
stated simulation size, it will be queried.

### 5.3 Simulated RTP vs theoretical RTP: the confidence interval

`[DERIVED]` The estimator is a sample mean; the standard error is

```
SE = σ / √n
```

with σ = per-spin payout standard deviation in units of stake. `[MEASURED]` **σ = 17.73**.

| n (spins) | SE (pp) | 95% CI half-width (1.96·SE) | 99% CI half-width (2.576·SE) |
|---|---|---|---|
| 1 × 10⁶ | 1.773 | ±3.475 pp | ±4.567 pp |
| 1 × 10⁷ | 0.5607 | ±1.099 pp | ±1.444 pp |
| 5 × 10⁷ | 0.2507 | ±0.4915 pp | ±0.6459 pp |
| 1 × 10⁸ | 0.1773 | ±0.3475 pp | ±0.4567 pp |
| 1 × 10⁹ | 0.05607 | ±0.1099 pp | ±0.1444 pp |
| 1.21 × 10⁹ | 0.0510 | ±0.1000 pp | ±0.1314 pp |
| 4.83 × 10⁹ | 0.02551 | ±0.0500 pp | ±0.0657 pp |

Worked: n = 5×10⁷ → SE = 17.73 / 7071.07 = 0.0025074 in payout units = 0.2507 pp;
95% half-width = 1.96 × 0.2507 = **0.4915 pp**.

**Our headline number in context.** `[MEASURED]` RTP 95.95% at 50 M spins. `[DERIVED]` The 95%
confidence interval is **[95.46%, 96.44%]**. If the design target is 96.00%, the measurement is
completely consistent with it — and equally consistent with 95.50% and 96.40%. **The 50 M-spin
figure does not have the precision to support a two-decimal RTP claim.** Quoting "95.95%" without
the interval is the kind of thing that gets a report kicked back.

Required n for a stated precision:
```
n = (z · σ / d)²
```
`[DERIVED]` For d = 0.10 pp = 0.001 at 95%: n = (1.96 × 17.73 / 0.001)² = 34 750.8² = **1.208×10⁹**.
For d = 0.05 pp: n = (1.96 × 17.73 / 0.0005)² = **4.83×10⁹**.

### 5.4 Variance reduction — how to get there without 1.2 billion spins

`[DERIVED]` Stratify on the event that is both rare and dominant: the feature.

```
RTP  =  RTP_base_only  +  P(trigger) · E[bonus]
```
`P(trigger)` is **analytic** (5.2, 0.007083823 — zero variance). So

```
Var(RTP̂)  =  Var(RTP̂_base_only)  +  P(trigger)² · Var( Ê[bonus] )
          =  σ_base²/n_base       +  p² σ_bonus²/n_bonus
```

Simulate the base game with features *suppressed* (n_base spins, small σ) and the feature alone
conditioned on trigger (n_bonus features). The `p²` factor is **5.018×10⁻⁵** — it crushes the
feature's variance contribution by four and a half orders of magnitude. `[DERIVED]`

**First, derive σ_bonus instead of guessing it.** `[DERIVED]` From `Var(F) = p(σ_B² + μ²) − p²μ²`:

```
sigma_B^2  =  Var(F) / p  -  mu^2 (1 - p)
```
With `Var(F) = Var_spin − Var_base = 314.353 − Var_base` and `μ = 0.7330/p = 103.475`:

| assumed Var_base | σ_bonus |
|---|---|
| 0 | 183.7 |
| 10 | 179.8 |
| 20 | 175.8 |
| 50 | 163.4 |

`[DERIVED]` **σ_bonus ≈ 180**, not the 300 one would guess from the p99.9 of 1971×. Use 180 until
it is measured — and note that this derivation is itself a reconciliation check: if a direct
measurement comes back at 400, the reported per-spin σ of 17.73 and the mean bonus of 99.55× cannot
both be right.

**Budget, equal n.** `[DERIVED]` σ_base ≈ 3 `[ESTIMATE]`, σ_bonus = 180:
```
n_base  = 10^7  ->  sigma_base^2 / n     = 9 / 10^7                   = 9.000e-7
n_bonus = 10^7  ->  p^2 sigma_B^2 / n    = 5.018e-5 x 32400 / 10^7    = 1.626e-7
Var total = 1.0626e-6  ->  SE = 0.1031 pp  ->  95% CI +/-0.2020 pp
```
against ±1.0989 pp for a naive 10⁷-spin run — a **5.44× narrower interval for the same sample
count**, and the two runs parallelise independently.

**Optimal allocation (Neyman).** `[DERIVED]` Minimising `n_base + n_bonus` subject to a variance
budget `V`:
```
n_base / n_bonus  =  sqrt( sigma_base^2 / (p^2 sigma_B^2) )  =  sqrt(9 / 1.62585)  =  2.3528
```
To reach ±0.10 pp (`V ≤ (0.001/1.96)² = 2.6031e-7`):
```
n_bonus = 2.094e7 features
n_base  = 4.927e7 spins
total   = 7.021e7 units          vs 1.2076e9 naive spins
```
**A 17.2× saving.** `[DERIVED]` An equal-variance split instead of the optimal one costs
8.164×10⁷ — still 14.8×, so the exact allocation is not critical; *doing the stratification at
all* is what matters.

Both runs are reusable: the same 2.09×10⁷-feature run supplies the RTP estimate, the bonus
histogram, σ_bonus and — with 2.3× more features — the max-win demonstration of 5.5.

### 5.5 Is the max win achievable? The 100-million rule

`[OFFICIAL]` GLI-19 4.7.3: "The odds of achieving the highest advertised award that is based solely
upon chance shall occur **at least once in one hundred million (100 000 000) games**, unless the
game artwork prominently displays the actual odds of that award to the player… If the highest
advertised award can occur within a bonus/feature, the odds calculation shall include the odds of
obtaining the bonus/feature including the odds to achieve the award."
GLI-11 4.8.2 is the same rule for devices.

**Our number.** `[MEASURED]` inputs: mean bonus 99.55×, p99 823×, p99.9 1971×, p99.99 3713×,
max observed 9104× in 500 000 bought features, **zero cap hits in 50 M spins.**

`[DERIVED]` Fit a Pareto tail to the top decade. With `P(X > x) = C·x^(−α)`:

```
p99.9 -> p99.99:   alpha = ln(10) / ln(3713 / 1971) = 2.302585 / 0.633269 = 3.6359
```
(the previous decade, p99 → p99.9, gives α = 2.302585 / 0.873384 = **2.6365** — the tail is
*thinning*, so using the last decade is the conservative-but-honest choice.)

```
P(bonus >= 10000)  =  1e-4 · (10000 / 3713)^(-3.6359)
                   =  2.7263e-6      ->  1 in 366 791 bonuses
```

Calibration check: `P(bonus ≥ 9104)` under the same fit = **3.8354e-6**. Over 500 000 features that
is an expected count of **1.92**; we observed a maximum of 9104× — one exceedance. Consistent, and
this check is what turns a fit into an argument. `[DERIVED]`

Per spin:
```
P(cap per paid spin) = 0.007083823 × 2.7263e-6 = 1.9313e-8   ->  1 in 51 778 662 spins
```

`[DERIVED]` **1 in 51.8 million passes the 1-in-100-million rule — by a factor of 1.93.**

That is not comfortable. Three things follow:

1. **The estimate is an extrapolation with zero direct observations.** A lab will not accept a
   fitted tail as proof of reachability. It will ask you to *demonstrate* the max win in simulation.
2. **The margin is under 2×.** The fit rests on four percentile points, and the two decades
   disagree (α = 2.64 then α = 3.64). Sensitivity:

   | assumed α | P(bonus ≥ 10000) | per spin | 1 in N spins | verdict |
   |---|---|---|---|---|
   | 3.00 | 5.119e-6 | 3.626e-8 | 27.6 M | pass, comfortably |
   | 3.6359 (fitted) | 2.726e-6 | 1.931e-8 | 51.8 M | pass |
   | 4.20 | 1.559e-6 | 1.104e-8 | 90.5 M | pass, marginally |
   | 4.60 | 1.049e-6 | 7.430e-9 | 134.6 M | **fail** |

   `[DERIVED]` **The verdict flips inside the uncertainty band of the fit.** This is a real
   submission risk, not a formality.
3. **Zero cap hits in 50 M spins is itself a line item in the report.** Expected count at our
   estimate is `50e6 × 1.9313e-8` = **0.966**; observing zero has probability `e^(−0.966)` = 0.381.
   Not evidence of a bug — but not evidence of reachability either.

**How to demonstrate it properly.** `[DERIVED]` Simulate features directly, not base spins.

```
n for >=1 observation with 95% probability:  n = ln(20) / p = 2.9957 / 2.7263e-6 = 1 098 807 features
n for +/-20% relative precision (25 events): n = 25 / 2.7263e-6           = 9 169 772 features
```
**9.2 million bonuses.** The equivalent base-spin run is `9.17e6 × 141.167` = **1.29×10⁹ spins**.
The stratified route is **141× cheaper** and gives the lab a directly observed frequency instead of
an extrapolation. Run it.

**And prove the maximal path analytically**, independent of any simulation. `[DERIVED]` Using the
exact length distribution from 5.2b:

```
p99.9999 feature length     = 150 spins  ->  multiplier at end = 449
max ways for one symbol     = 5^5 = 3125  (all 25 cells the same symbol)
required per-spin base win at multiplier ~449 to reach the cap = 10000 / 449 = 22.3x
```
`[DERIVED]` So the cap is reachable through the **joint** tail — a long feature *and* a large win
inside it — not through either alone. The structural ceiling `1199 × (max single-spin base win)` is
irrelevant because `L = 400` is a 3.17×10⁻¹⁵ event (5.2b). **State the joint path in the report;
"the cap is 10 000× and here is the config" is not a reachability argument.**

### 5.6 No outcome that is advertised but impossible

`[OFFICIAL]` GLI-19 4.4.1(d): "Paytable information shall include all possible winning outcomes and
combinations, along with their corresponding payouts." 4.4.1(f): where artwork "explicitly
advertis[es] a credit award or merchandise prize, it shall be possible to win the advertised
award/prize from a single game, or series of games enabled by an initiating game… or the artwork
shall clearly specify the criteria necessary to win the advertised award/prize."
GLI-11 4.4.1 adds that rules "shall not be misleading".

**Our live defect.** `[MEASURED]` `FREESPINS.multiplier = { start: 2, perSpin: 3, max: 5000 }` with
`maxSpins: 400`.

`[DERIVED]` The parameter is dead **three times over**:

| Bound on the multiplier | Value | Probability of reaching it |
|---|---|---|
| Configured `max` | 5000 | **0** — no code path produces it |
| Structural ceiling `2 + 3×(400−1)` | 1199 | 3.17×10⁻¹⁵ (needs L = 400) |
| p99.9999 of the actual length distribution | **449** | 1 in 10⁶ features |
| p99 | 134 | 1 in 100 features |
| Median | 35 | — |

The configured 5000 is **11.1× above what a one-in-a-million feature reaches** and 4.17× above a
structural ceiling that itself occurs three times in a quadrillion.

Two failure modes, and which one you have depends on the artwork:
- If any help screen, paytable or marketing asset shows "multiplier up to 5000×" → **direct
  GLI-19 4.4.1(f) fail**: an advertised value that cannot occur.
- If nothing advertises it → not a compliance fail, but the reviewer will still flag it under
  3.2.1 as an "undisclosed switch or parameter having a possible influence on randomness and fair
  play" and ask what it does. Dead parameters in the outcome path invite exactly the wrong kind of
  attention.

Either way: **set `max` to the structural ceiling (1199), or change the growth rule so 5000 is
attainable at a stated probability.** Do not ship a number in the outcome path that the game cannot
produce.

Same audit applied to the rest of our configuration:

| Advertised / configured value | Attainable? | Evidence |
|---|---|---|
| 10 000× max win | yes, ~1 in 51.8 M spins `[DERIVED]` | passes 4.7.3 by 1.93×; needs a **demonstrated** hit — 5.5 |
| multiplier max 5000 | **no** — nothing produces it | fix the config |
| multiplier 1199 (structural) | 3.17e-15 `[DERIVED]` | never advertise it |
| maxSpins 400 | P(L ≥ 400) = 3.17e-15 `[DERIVED]` | safety rail, not a design parameter — fine |
| trigger {3:10, 4:12, 5:15} spins | 5-scatter case P = 3.8874e-5 `[DERIVED]` = 1 in 25 724 | fine, must be in the report |
| 3125 ways | structurally yes | P(all 25 cells K-or-wild) = (31/126)²⁵ = **5.95×10⁻¹⁶** `[DERIVED]`. Advertising "3125 ways" as a *count* is a structural description and is fine; **never advertise a specific 3125-way payout figure** — it would be an advertised award at 1-in-10¹⁶ |

### 5.7 Reconcile the numbers against each other — the lab does

`[DERIVED]` Three of our published numbers are mutually inconsistent, and this is precisely the
arithmetic a reviewer performs first:

```
feature RTP  =  P(trigger) × E[bonus]
0.7330       =?  0.007083823 × 99.55
                 = 0.70519  =  70.52%
```
Stated feature RTP `[MEASURED]` is **73.30%**. Computed from trigger × mean bonus: **70.52%**.
**Gap: 2.78 pp**, which is 2.9% of total RTP.

Inverting: the mean bonus implied by a 73.30% feature RTP at a 1-in-141.167 trigger is
`0.7330 / 0.007083823 = 103.48×`, not 99.55×. Or, holding the mean bonus at 99.55×, the implied
trigger rate is `0.7330 / 99.55 = 0.0073631` = **1 in 135.81**, not 1 in 141.

One of three things is true and the report must say which:
1. The mean-bonus figure excludes something the feature-RTP figure includes — most likely the
   **scatter pay on the triggering spin**, or base-game wins landed on the triggering spin, or the
   retrigger accounting.
2. The trigger rate in `src/math.js` is not `Binomial(25, 2/126)` — e.g. scatters are restricted to
   certain reels, or there is a scatter-count modifier.
3. One of the three measurements is stale (different build, different sim).

`[DERIVED]` **Resolve it before submission.** A 2.78 pp unexplained gap in a 95.95% game is 2.9% of
the whole return, and it is the first thing an independent re-simulation will surface.

A second, cheaper reconciliation — the bucket histogram against the reported SD:

`[DERIVED]` Using bucket mean `m_i = share_i × 0.9595 / freq_i`:

| Bucket | freq | RTP share | implied mean m | f·m | f·m² |
|---|---|---|---|---|---|
| 0× | 0.19970 | 0.0000 | 0 | 0 | 0 |
| 0–1× | 0.75190 | 0.1395 | 0.1780 | 0.133850 | 0.02383 |
| 1–5× | 0.03890 | 0.0764 | 1.8845 | 0.073306 | 0.13814 |
| 5–20× | 0.00360 | 0.0364 | 9.7016 | 0.034926 | 0.33884 |
| 20–50× | 0.00240 | 0.0815 | 32.5830 | 0.078199 | 2.54797 |
| 50–100× | 0.00160 | 0.1182 | 70.8831 | 0.113413 | 8.03905 |
| 100–500× | 0.00170 | 0.3597 | 203.0189 | 0.345132 | 70.06835 |
| 500–1000× | 0.00015 | 0.1071 | 685.0830 | 0.102762 | 70.40081 |
| 1000×+ | 0.00005 | 0.0812 | 1558.2280 | 0.077911 | 121.40372 |
| **Σ** | **1.00000** | **1.0000** | | **0.959500** | **272.961** |

Mean checks out **exactly**: `Σ f·m = 0.95950` against the reported 0.9595. `[DERIVED]` (It must —
the bucket means were derived from the shares — but it confirms the shares sum to 1 and no bucket
was dropped.)

Variance lower bound (bucket means only — Jensen, so it must undershoot):
```
Var >= 272.961 - 0.9595^2 = 272.961 - 0.920640 = 272.040   ->   sigma >= 16.4936
```
Reported σ = **17.73** → Var = 314.35. `[DERIVED]` The 42.3 gap is within-bucket variance,
concentrated in the open-ended 1000×+ bucket. **Consistent.** Had the reported σ come in *below*
16.4936, one of the two artefacts would be provably wrong.

`[DERIVED]` You can go further and bound the *top* bucket's conditional variance:
```
Var_within_top  <=  (Var_reported - Var_lower_bound) / f_top
                 =  (314.35 - 272.040) / 0.00005  =  846 200
                 ->  sigma within the 1000x+ bucket <= 920x
```
against a conditional mean of 1558×. `[DERIVED]` A CV of 0.59 inside the top bucket is plausible
for a bucket spanning 1000× to 10 000×; a value above ~1.5 would mean the reported σ and the
histogram cannot both be right. Run both checks on every build — they cost nothing and catch
transcription errors before a reviewer does.

### 5.8 Minimum RTP and jurisdictional constraints

`[OFFICIAL]` GLI-19 4.7.1: each house-banked game "shall theoretically payout a minimum of
seventy-five percent (75%) during the expected lifetime of the game unless otherwise specified by
the regulatory body", and the minimum "shall be met for all wagering configurations".

Jurisdictional constraints that actually bind for online slots (verify per market at submission time
— these move; MGA moved 7 points in 2021):

| Market | RTP floor | Other binding constraints |
|---|---|---|
| GLI baseline | **≥ 75%** `[OFFICIAL]` GLI-19 4.7.1 | — |
| Malta / MGA | **≥ 85%** `[OFFICIAL]` — lowered from 92% in 2021 (Player Protection Directive amendment), explicitly to let studios ship one build into high-tax markets like Germany | bonus buy permitted without restriction |
| Italy | ≥ 90% `[ESTIMATE]` | — |
| UK (GC RTS) | no numeric floor; RTP must be disclosed | **RTS 14D: ≥ 2.5 s per slot game cycle** (since Oct 2021) `[OFFICIAL]`; **RTS 14E: no turbo, quick spin or slam stop** `[OFFICIAL]`; RTS 14G: ≥ 5 s for non-slot casino games (since 17 Jan 2025); autoplay prohibited for slots |
| Germany (GlüStV 2021) | no floor | **€1 max stake per spin**, **≥ 5 s per game round**, no autoplay, no bonus buy, no jackpots `[OFFICIAL]` |
| Sweden, Denmark, Netherlands, Ontario | per-licence, generally no floor | strict disclosure, various speed/autoplay rules |

`[MEASURED]` Our 95.95% clears every floor with 11 points of headroom over the strictest (Italy).
**RTP is not our constraint.** `[DERIVED]` The constraints that actually reshape the product are:

- **Germany: no bonus buy.** Our buy is 104× and 95.72% RTP. A German build is a *different game*
  and, per GLI-19 4.7.1(a), a **different wagering configuration that must be certified as one**.
- **Germany: €1 stake cap on a game whose 100–500× bucket carries 36% of RTP** `[MEASURED]`. The
  ceiling on a real win becomes €10 000 at cap. That is a marketing problem, not a math one, but it
  changes which markets the 10 000× headline is worth building for.
- **UK: 2.5 s minimum cycle and no turbo.** Our spin choreography must therefore hit its beats
  inside a floor, not a ceiling — the anticipation budget is *guaranteed* rather than fought for.
- **UK and Germany: no autoplay.** Session-length assumptions in the volatility model (500-spin
  sessions in `01-…`) are optimistic for those markets.

### 5.9 The documentation pack

`[OFFICIAL]` GLI-19 A.6.1 requires the operator to maintain PAR-sheet-equivalent documentation, and
2.8.3 lists what must be recorded per game theme/paytable. `[DERIVED]` What the lab expects in the
submission, itemised:

1. **Game rules document** — every mechanic, every trigger condition, every award, unambiguous.
2. **Paytable** — all symbols, all lengths, all modifiers, all wager options.
3. **Math model / PAR sheet**:
   - reel/weight tables in full (all 126-weight tables, per reel, per game state);
   - closed-form derivation of theoretical RTP (5.1) with the base/feature split;
   - closed-form trigger probability (5.2);
   - RTP per wagering configuration (base 95.95%, buy 95.72%) `[MEASURED]`;
   - hit rate 80.03%, avg win per hit 1.19× `[MEASURED]`;
   - SD per spin 17.73, CV 18.6 `[MEASURED]`;
   - **win distribution histogram** with frequency and RTP share per bucket;
   - max win 10 000× with its probability **and the simulation that observed it**;
   - feature length distribution (mean 15.3, max 400) `[MEASURED]`;
   - odds of every explicitly advertised award (4.7.3 / GLI-11 4.8.2).
4. **RNG design document** — algorithm and its published reference, state size, period, entropy
   source, seeding path, reseed policy, the scaling function source, the bias proof.
5. **Simulation report** — n, RNG used for the sim, RTP with confidence interval, comparison to
   theoretical, seed for reproducibility.
6. **Source code** for the outcome path.
7. **Game recall / log schema** (section 6).
8. **Jurisdiction matrix** — which config flags are set per market and what each one changes.

`[DERIVED]` The single most common gap in a first submission is item 3's closed-form derivation.
Simulations alone are not a math model.

---

## 6. Reproducibility and dispute resolution

### 6.1 What must be recorded

`[OFFICIAL]` GLI-19 2.8.2, per game played:

date/time · denomination · **the display associated with the final outcome, graphically or as clear
text** · funds before/after · total wagered incl. incentive credits · total won incl. incentives,
jackpots · non-wager purchases during the cycle · rake/fees · results of any player choices ·
**results of any intermediate game phases such as gamble or bonus/feature games** · jackpot
indication · advice offered · jackpot contributions · location · **current status (in progress,
complete, interrupted, cancelled)** · unique game cycle ID · unique game theme/paytable ID · unique
player ID.

`[OFFICIAL]` GLI-19 4.14.1–4.14.3: a **game recall** facility must let the player re-view the
previous game as a re-enactment or description, clearly marked as a replay, permitting "full and
accurate reconstruction of game outcome and/or player actions". For bonus/feature games, recall
must reflect **at least the last fifty events** — each of the x events up to fifty, with its
outcome, win or loss.

`[DERIVED]` Our features average 15.3 spins and cap at 400. The 50-event rule means a 400-spin
feature must retain at least the last 50 spins individually. Store all of them — 400 × (board +
win + multiplier) is a few kB.

### 6.2 The replay contract

Two designs satisfy "reconstruct the game". Pick one and be strict about it.

**A — Store the outcome.** Persist the full evaluated outcome record. Replay is a read.
- Pros: trivially correct, immune to code changes, immune to RNG changes.
- Cons: large. `[DERIVED]` A 400-spin feature at 25 symbol bytes + 4 win bytes + 2 multiplier bytes
  per spin = 400 × 31 = 12.4 kB before compression; a base spin is 31 B.

**B — Store the seed and re-derive.** Persist `(rngVersion, seedId, drawIndexStart, drawCount,
gameVersion, paytableId)` and re-run the engine.
- Pros: 32 bytes per spin.
- Cons: **any change to the engine, the draw order, or the RNG breaks every historical replay.**
  Requires versioned, immutable engine binaries retained for the record-retention period.

**Storage budget for A, our game.** `[DERIVED]`

```
base spin outcome                  = 25 symbol bytes + 4 win + 2 multiplier   =  31 B
feature, average (15.2653 spins)   = 15.2653 x 31                             = 473 B
feature amortised over paid spins  = 473 / 141.167                            = 3.35 B
metadata (ids, versions, balances, timestamps, JSON keys)                     ~ 250 B
-------------------------------------------------------------------------------------
average record per paid spin                                                  ~ 285 B
```

| Volume | Per day | Per year | 5-year retention |
|---|---|---|---|
| 10⁵ spins/day | 28.5 MB | 10.4 GB | 52 GB |
| 10⁶ spins/day | 285 MB | 104 GB | 520 GB |
| 10⁷ spins/day | 2.85 GB | 1.04 TB | 5.2 TB |

`[DERIVED]` Design B is ~9× cheaper (32 B vs 285 B) and it is still the wrong trade: 520 GB for a
million-spin-a-day game is a rounding error against the cost of one dispute you cannot resolve
because the engine was refactored.

`[DERIVED]` **Ship A for the payout record and B as a cross-check.** Store the outcome (authoritative
for disputes) *and* the seed record, and run a nightly job that re-derives a sample of stored
outcomes from their seeds and asserts equality. That job is the strongest single piece of evidence
you can hand a reviewer: it proves determinism continuously, in production, and it catches an
engine change that silently breaks replay on the day it ships rather than at the first dispute.

```js
// the record. Everything needed to both replay and re-derive.
{
  gameCycleId: "01J7...",           // ULID, unique, monotonic
  playerId:    "...",
  themeId:     "chaingames",
  paytableId:  "cg-v3.2.1",         // 2.8.3(a) — bumps on ANY math change
  engineVersion: "3.2.1+f0a91c",    // git sha of the outcome path
  rng: {
    algo: "HMAC_DRBG-SHA256",
    version: "1.0.0",
    seedId: "seed-2026-08-08T00:00Z-7f3a",   // NOT the seed value
    drawIndexStart: 918273645,
    drawCount: 25
  },
  bet: { stake: 100, currency: "EUR", config: "base" },  // or "buy104"
  status: "complete",
  outcome: {
    board: [[...],[...],[...],[...],[...]],   // 5x5 symbol ids
    baseWin: 0,
    feature: {
      trigger: { scatters: 3, spinsAwarded: 10 },
      spins: [ { board: [...], win: 240, multiplier: 2 }, ... ],  // ALL of them
      retriggers: [ { atSpin: 7, scatters: 2, added: 5 } ],
      totalWin: 4820
    },
    totalWin: 4820,
    capped: false
  },
  balanceBefore: 250000,
  balanceAfter:  254720,
  startedAt: "...", completedAt: "..."
}
```

`[DERIVED]` Note what is **not** stored: the seed *value*. GLI-11 5.x-family requirements forbid
seeds and keys from being viewable through any display; store the seed in a key-management system
keyed by `seedId`, and let the replay job fetch it under audit.

### 6.3 Interrupted games

`[OFFICIAL]` GLI-19 4.16.2/4.16.3: wagers on an interrupted game that can be continued shall be held
until the game completes; an interrupted game shall be resolved **before the player may start
another instance of the same game**; where no player input is needed, the game may return directly
to a completion state provided history and balance reflect a completed game. A.6.4: if a game
cannot be continued due to a system action, **return all wagers**, update history and balance,
inform the regulator, and disable the game if the same failure is likely to recur.

`[DERIVED]` For our game this is easy *because* the outcome is fully resolved at bet time
(section 4.2): an interruption during the free-spins animation is a presentation failure, not a
game failure. On reconnect, read the persisted outcome and either fast-forward or replay. There is
nothing to re-draw. **Pre-resolution is not just a compliance nicety — it makes recovery trivial.**
A design that draws each free spin lazily has to persist partial feature state and prove the
remaining draws were not influenced by the interruption (4.5.2(f)).

### 6.4 Production monitoring

`[OFFICIAL]` GLI-19 A.6.2: the operator shall monitor game and RNG output on a defined periodic or
volume basis; abnormalities — "the actual RTP percentage for the period falling outside the expected
range" — shall log an error and escalate. Best practice named in the clause: "independent mapping
between RNG output and game symbols should verify game symbol usage."
A.6.1(d): procedures to periodically compare theoretical and actual RTP and investigate variances.

`[DERIVED]` The control limits are the same CI arithmetic as 5.3. With σ = 17.73, a period of `n`
real spins has actual-RTP standard error `17.73/√n`:

| Spins in period | SE (pp) | 3σ alert band |
|---|---|---|
| 100 000 | 5.607 | ±16.8 pp |
| 1 000 000 | 1.773 | ±5.32 pp |
| 10 000 000 | 0.5607 | ±1.68 pp |
| 100 000 000 | 0.1773 | ±0.53 pp |

`[DERIVED]` **Do not alert on RTP below 10 M spins for this game** — the band is wider than any
realistic defect. At high volatility the useful early-warning signals are not RTP but:
`hit rate` (σ = √(0.8×0.2/n) → at n = 10⁵, SE = 0.126 pp, a 3σ band of ±0.38 pp — **44× more
sensitive than RTP**), `feature trigger rate` (SE = √(p(1−p)/n), at n = 10⁵ → 0.0265 pp, band
±0.08 pp on a 0.708% rate = ±11% relative), and **per-symbol landing frequency** (the "independent
mapping" the clause asks for). Alert on those. RTP is the lagging indicator.

---

## 7. Provably fair

### 7.1 The protocol

The commit-reveal construction used by Stake and its descendants. `[OFFICIAL]` per Stake's published
implementation.

```
1. Server generates serverSeed  ← 256 bits from a CSPRNG
2. Server publishes  H = SHA256(serverSeed)      ← the COMMIT, before any bet
3. Player sets clientSeed (free text, player-controlled, changeable at will)
4. nonce starts at 0 and increments by 1 per bet
5. Each bet:  outcome = f( HMAC_SHA256(key=serverSeed, msg=`${clientSeed}:${nonce}:${cursor}`) )
6. On seed rotation the server REVEALS serverSeed
7. Anyone verifies SHA256(revealedServerSeed) == H, then recomputes every outcome
```

The ordering in steps 2–3 is load-bearing and is the part most re-implementations get wrong. See
7.5.

### 7.2 The byte stream

`[OFFICIAL]` HMAC-SHA256 produces exactly **32 bytes**. Those 32 bytes are split into **8 sections
of 4 bytes**, one section per game event, giving 2³² possible values per event. When a game needs
more than 8 events, the `cursor` advances past 32 and a new HMAC round is computed with
`currentRound = floor(cursor / 32)` folded into the message.

The canonical generator, as published (Stake, Shuffle and the whole descendant family use the same
code):

```js
function* byteGenerator({ serverSeed, clientSeed, nonce, cursor }) {
  let currentRound = Math.floor(cursor / 32);
  let currentRoundCursor = cursor;
  currentRoundCursor -= currentRound * 32;        // == cursor % 32

  while (true) {
    const hmac = crypto.createHmac('sha256', serverSeed);
    hmac.update(`${clientSeed}:${nonce}:${currentRound}`);
    const buffer = hmac.digest();                 // exactly 32 bytes

    while (currentRoundCursor < 32) {
      yield Number(buffer[currentRoundCursor]);
      currentRoundCursor += 1;
    }
    currentRoundCursor = 0;
    currentRound += 1;
  }
}

function generateFloats({ serverSeed, clientSeed, nonce, cursor, count }) {
  const rng = byteGenerator({ serverSeed, clientSeed, nonce, cursor });
  const bytes = [];
  while (bytes.length < count * 4) bytes.push(rng.next().value);

  return chunk(bytes, 4).map(bytesChunk =>
    bytesChunk.reduce((result, value, i) => result + value / 256 ** (i + 1), 0)
  );
}
```
`[OFFICIAL]`

**Three details that matter and are easy to get wrong:**

1. The HMAC **key** is the server seed and the **message** is `clientSeed:nonce:round`. Reversing
   key and message produces different output and breaks every third-party verifier.
2. `currentRound` is `floor(cursor/32)`, **not** the raw cursor. Feeding the raw cursor into the
   message is the single most common re-implementation bug.
3. `nonce` is per-bet; `cursor`/`round` is per-event-within-a-bet. Confusing them makes two
   different bets share bytes.

`[DERIVED]` Our base spin needs 25 draws × 4 bytes = **100 bytes**, i.e. cursor 0…99, rounds 0–3 —
four HMAC calls, 25 of the 32 available events consumed on round 3. A 400-spin feature needs
400 × 25 × 4 = 40 000 bytes = **1250 HMAC rounds**. At roughly 0.5 µs per HMAC-SHA256 on a 32-byte
message that is 0.6 ms per maximum-length feature `[ESTIMATE]` — acceptable, but it is 1250× the
cost of a DRBG and it is why PF slots usually resolve the feature lazily per free spin (each free
spin gets its own nonce) rather than in one bet.

### 7.3 Byte-to-float, exactly

`[OFFICIAL]` Stake's published conversion consumes **4 bytes per game event**:

```js
function bytesToFloat(bytes) {          // bytes: 4 values in [0,255]
  return bytes.reduce((acc, b, i) => acc + b / Math.pow(256, i + 1), 0);
}
// = b0/256 + b1/65536 + b2/16777216 + b3/4294967296
```

`[DERIVED]` Properties, all exact:
- Minimum: all bytes 0 → **0.0**
- Maximum: all bytes 255 → 255/256 + 255/256² + 255/256³ + 255/256⁴ = 1 − 256⁻⁴ =
  **0.99999999976716935634613037109375**
- Range: **[0, 1)** — closed at 0, open at 1. Correct for `floor(x·n)`.
- **Cardinality: exactly 2³² = 4 294 967 296 equally likely values**, uniformly spaced by
  2⁻³² = 2.3283064365386963×10⁻¹⁰.
- Every value is exactly representable in IEEE-754 double (it is `k/2³²` with k a 32-bit integer,
  and 2⁻³² × 2³² fits in a 53-bit mantissa) — so the conversion is **bit-exact on every platform**.
  That last property is why the construction is used: verification in a browser must agree with the
  server byte for byte.

Worked example. `[DERIVED]` HMAC bytes `[0x7A, 0x0C, 0xF3, 0x91]` = `[122, 12, 243, 145]`:
```
122 / 256          = 0.4765625
 12 / 65536        = 0.00018310546875
243 / 16777216     = 0.000014483928680419921875
145 / 4294967296   = 0.00000003376044332981109619140625
float              = 0.47676012315787374973297119140625
```
Identically, as an integer: `(122×2²⁴ + 12×2¹⁶ + 243×2⁸ + 145) / 2³²` =
`(2 046 820 352 + 786 432 + 62 208 + 145) / 2³²` = `2 047 669 137 / 4 294 967 296` =
**0.47676012315787374973297119140625** — the same 32 decimal digits, exactly, because both forms
are the same dyadic rational. That equality is the whole reason the construction survives being
recomputed in a browser, in Python and in Go.

Stake's dice mapping for reference: `roll = floor(float × 10001) / 100` → 10 001 equally likely
values 0.00–100.00. `[OFFICIAL]`

### 7.4 The residual bias, and the fix

`[DERIVED]` The float has exactly 2³² equally likely values. Therefore
`floor(float × n)` inherits **exactly the modulo bias of 2.1**: bucket sizes are
`floor(2³²/n)` or `ceil(2³²/n)`, and the relative excess on the over-represented buckets is
`1/floor(2³²/n)`.

For our reel, n = 126: 2³² mod 126 = 4, so outcomes {0,1,2,3} are over-represented by
**1 / 34 087 042 = 2.9337e-8**. Identical to the integer modulo case. Most provably-fair
implementations ship this and it is statistically invisible — **but it is not "entirely free of
bias", so it does not survive GLI-11 3.2.3(a) source review.**

The fix, keeping the PF property (verifiability) and adding exactness:

```js
/**
 * Provably-fair AND provably-unbiased integer in [0, n).
 * Consumes 4 bytes per attempt from the HMAC byte stream; rejection advances
 * the cursor, and the cursor is recorded so the player can reproduce the walk.
 */
function pfRandBelow(n, gen) {          // gen = byteGenerator(...)
  const TWO32 = 4294967296;
  const limit = TWO32 - (TWO32 % n);    // exact multiple of n
  for (;;) {
    const b = [gen.next().value, gen.next().value, gen.next().value, gen.next().value];
    const u32 = ((b[0] << 24) >>> 0) + (b[1] << 16) + (b[2] << 8) + b[3];  // uint32
    if (u32 < limit) return u32 % n;
    // rejected: loop, consuming the next 4 bytes. Deterministic and reproducible.
  }
}
```

`[DERIVED]` For n = 126 the rejection probability is `4 / 2³²` = **9.3132e-10**, so the expected
byte consumption is **4.000000004** bytes per symbol draw. A full base spin: 25 draws × 4 bytes =
**100 bytes = 4 HMAC rounds** (cursor 0–99, rounds 0–3). Reproducible exactly, unbiased exactly,
and the byte budget is deterministic to nine decimal places — which is what lets you publish
"100 bytes per base spin" as a protocol constant without lying.

**Why rejection is safe for verifiability.** The rejection is a deterministic function of the byte
stream, which the player can regenerate from `(serverSeed, clientSeed, nonce)`. Publish the draw
protocol (how many bytes per draw, in what order, which symbol table) and the whole spin is
reproducible. `[DERIVED]` What breaks verifiability is *undisclosed* consumption — so the protocol
document must state the byte budget per game event exactly.

### 7.5 What commit-reveal proves, and what it does not

`[DERIVED]` Proves:
- The outcome is a deterministic function of `(serverSeed, clientSeed, nonce)`.
- The server committed to `serverSeed` before the bet — so it could not choose the outcome *after*
  seeing the bet. This is the strongest form of GLI-19 4.5.2 compliance available: not merely
  "we don't change outcomes", but "we mathematically cannot".
- Outcomes across nonces are independent under the PRF assumption on HMAC-SHA256 — satisfies
  GLI-19 3.2.4.
- Nothing about the player's balance, session history or loss streak enters the computation —
  satisfies 4.5.2(d)(i)(ii) by construction, verifiably.

Does **not** prove:

1. **That `serverSeed` was randomly chosen.** The commit binds the server to *a* seed; it does not
   prove the seed came from a CSPRNG. **If the operator knows the client seed before committing, it
   can grind candidate server seeds offline and commit to the worst one.**

   `[DERIVED]` The arithmetic, using our σ = 17.73 and RTP 95.95%. Grind `k` candidate seeds,
   simulate `n` spins of each, keep the one whose sample RTP is lowest — expected result is the
   `1/(k+1)` quantile of a Normal with SD `17.73/√n`:

   | player horizon n | SD of sample RTP | k=2 | k=10 | k=100 | k=1000 |
   |---|---|---|---|---|---|
   | 10³ spins | 56.07 pp | 71.8% | 21.1% | — | — |
   | 10⁴ spins | 17.73 pp | 88.3% | 72.3% | 54.6% | **41.2%** |
   | 10⁵ spins | 5.61 pp | 93.5% | 88.5% | 82.9% | 78.6% |
   | 10⁶ spins | 1.77 pp | 95.2% | 93.6% | 91.8% | 90.5% |

   **Grinding 1000 seeds against a 10 000-spin session drives the realised RTP from 95.95% to
   41%.** The cost is `1000 × 10⁴ = 10⁷` simulated spins — **seconds of CPU.** Commit-reveal
   detects none of it: every outcome verifies perfectly, because every outcome *is* the honest
   function of a seed the operator honestly committed to. It just chose *which* seed.

   `[DERIVED]` **The only defence is that the client seed is not known at commit time.** Therefore:
   - Publish `H(serverSeed)` **before** the player's client seed is fixed;
   - the player must be able to set and change the client seed **after** seeing the commit, and the
     UI must make that the obvious path;
   - rotate the pair on a server-side policy as well as on player request, so a seed committed
     against a *known* client seed governs a bounded number of spins.

   An implementation that auto-generates the client seed server-side, or that lets the player set
   it only once at signup, is **provably fair in name only** — the whole security reduces to
   trusting the operator's seed generation, which is exactly what the scheme was supposed to remove.
2. **That the mapping from bytes to outcome is what you say.** The float is verifiable; the
   evaluation of a 5×5 ways board with a 126-weight table, wild substitution, ways counting,
   multiplier growth and retrigger logic is server code. Unless that code is published and
   deterministic, PF verifies the *randomness*, not the *game*. `[DERIVED]` This is the single
   biggest gap for a slot (vs dice/limbo, where the mapping is one line).
3. **That the RTP is what you advertise.** PF says nothing about the paytable.
4. **Freshness after a leak.** If `serverSeed` leaks, every future outcome on that seed pair is
   predictable until rotation. `[OFFICIAL]` GLI-19 3.3.2(c) requires periodic state modification via
   external entropy. Seed rotation is the analogue, but it is **player-triggered**, not periodic —
   a player who never rotates runs one key forever. Force server-side rotation on a policy
   (e.g. every 10⁵ nonces or 24 h) in addition to player-triggered rotation.

### 7.6 PF against the GLI clauses, item by item

| Clause | PF status | Note |
|---|---|---|
| 3.2.1 source review | **neutral** | still required; PF does not exempt you |
| 3.2.2 statistical battery on final output | **passes easily** | HMAC-SHA256 output is indistinguishable from random; the battery tests the *scaled* output, so 7.4's rejection matters |
| 3.2.3 unbiased scaling | **fails as commonly implemented** | `floor(float × n)` carries 2³² mod n bias — fix with 7.4 |
| 3.2.4 independence | **passes** | PRF property of HMAC |
| 3.2.5 available outcomes / period | **passes** | keyspace 2²⁵⁶; nonce space unbounded |
| GLI-11 3.2.6 state modified between games | **passes** | nonce increments every game; and it is a cryptographic RNG, so the clause is exempted anyway |
| 3.3.1 cryptographically strong | **passes** | HMAC-SHA256 is a recognised cryptographic algorithm, named in 3.3.2(a) |
| 3.3.2(a) direct cryptanalytic | **passes** | recovering the key from outputs is infeasible |
| 3.3.2(b) known input / seeding | **passes only if serverSeed comes from a CSPRNG** | the commit does not prove this; the source review does |
| 3.3.2(c) state compromise extension | **partial fail as usually built** | rotation is player-triggered; add a server-side rotation policy |
| 4.5.2 outcome not influenced after selection | **passes, and provably** | strongest clause for PF |
| 4.7.3 max win odds | **neutral** | pure math-model question |
| 4.14 game recall | **helps** | `(serverSeedHash, clientSeed, nonce)` is a compact, verifiable recall record |

`[DERIVED]` **Net: provably fair is a superset of what GLI asks for on claims 1 and 3, a wash on
claim 2 unless you add rejection sampling, and irrelevant to claims 4 and 5.** It is an
*additional* transparency layer, not a substitute for certification — no tier-1 regulator (UKGC,
MGA, DGE, AGCO, Spelinspektionen) accepts commit-reveal in place of an accredited lab report. Build
both.

---

## 8. Our game: is it certifiable as-is?

### 8.1 Verdict, clause by clause

| # | Item | Status | What it costs to fix |
|---|---|---|---|
| 1 | `rng() -> [0,1)` injected everywhere, `Math.random` never in the outcome path | **conditional pass** — the *discipline* is right, the *primitive* is wrong | swap the interface to `nextU32()`; ~1 day |
| 2 | The concrete RNG behind `rng()` | **unknown — likely fail** | must be a CSPRNG with ≥256-bit state; see 8.2 |
| 3 | Weighted symbol pick via float subtraction | **fail** (3.2.3) | replace with the integer `pickSymbol` of 2.3; ~1 hour |
| 4 | Seeding path | **unknown** | 256 bits from OS entropy, never time; ~1 hour |
| 5 | Reseed policy | **likely absent → fail** (3.3.2c) | add the policy of 2.5; ~half a day |
| 6 | Outcome resolved at bet time | **unknown** — needs the server split | see 8.3 |
| 7 | Outcome/presentation separation | **partial** — PixiJS client currently owns the spin | the real work; see 8.3 |
| 8 | `multiplier.max = 5000`; structural ceiling 1199 (p = 3.2e-15), practical ceiling 449 | **fail** (4.4.1(f) if advertised; 3.2.1 flag regardless) | one config line |
| 9 | 10 000× reachable | **passes at 1 in 51.8 M `[DERIVED]`, undemonstrated, and the verdict flips at α ≥ 4.5** | 9.17 M-bonus stratified run; hours of CPU |
| 10 | Theoretical RTP derivation | **absent** — we have simulation only. The pieces that already check out analytically: trigger 141.167 vs 141 measured, feature length 15.2653 vs 15.3 measured `[DERIVED]` | the closed form of 5.1 + the DP of 5.1b; ~2 days |
| 11 | RTP claim precision | **fail as stated** — 95.95% at 50 M spins is ±0.49 pp | stratified run of 5.4; ~1 day |
| 12 | Feature-RTP / mean-bonus / trigger reconciliation | **fail — 2.78 pp unexplained** | investigate; must be resolved |
| 13 | Win-distribution histogram | **present and consistent** `[MEASURED]` | — |
| 14 | Game recall + 50-event bonus recall | **unknown** | store all feature spins; ~1 day |
| 15 | Log schema (2.8.2) | **unknown** | the record of 6.2; ~2 days |
| 16 | Bonus buy as a separate wagering configuration | **partial** — 95.72% measured, needs its own report section | ~half a day |

### 8.2 Is our RNG approach certifiable?

**The discipline is right and it is the hard part.** Injecting `rng()` and banning `Math.random`
from the outcome path means there is exactly one place to swap the generator, and the outcome path
is already pure and testable. Most studios do not have that.

**Three things make it not certifiable as-is:**

1. **The interface leaks precision and hides draw counts.** `[0,1)` cannot express rejection
   sampling, so the scaler downstream is necessarily biased (2.6). Change the injected primitive:

   ```js
   // before
   function spin(rng) { ... rng() ... }

   // after — one interface, three implementations
   //   production:  HMAC_DRBG / crypto.getRandomValues
   //   provably-fair: pfRandBelow over the HMAC byte stream (7.4)
   //   simulation:  a fast seeded CSPRNG (ChaCha8) for reproducible tuning runs
   function spin(rng) { ... rng.below(126) ... rng.below(n) ... }
   ```
   `rng.below(n)` is the whole API the outcome path needs. Nothing else. If a call site wants a
   float, that call site is presentation.

2. **The generator is unspecified.** `[DERIVED]` If `rng()` is currently backed by `mulberry32`,
   `xorshift128`, `sfc32` or `Math.random` for the simulator and "something else" in production,
   that is two failures: the sim does not test the production generator, and the production
   generator is probably not a CSPRNG. Name it, version it, document it, and use the **same**
   generator family in the simulator (a seeded ChaCha8 is fast enough — hundreds of MB/s — and is
   cryptographically strong, so the sim tests the real thing).

3. **Nothing enforces the ban.** A convention is not a control. Add the ESLint rule of 4.3 and a CI
   grep, and put the grep output in the submission pack. `[DERIVED]` Reviewers run
   `grep -rn "Math\.random" src/` as a matter of course; hand them the result before they ask.

### 8.3 The change list, ordered by what a lab would fail you on first

```
P0 — blocks submission
  1. Replace the weighted-symbol pick with the exact integer version (2.3).
  2. Change the injected primitive from rng() -> [0,1) to rng.below(n) -> integer,
     implemented with rejection sampling (2.2).
  3. Back it with a named CSPRNG (HMAC_DRBG-SHA256 or ChaCha20), >= 256-bit state,
     seeded from OS entropy, with a documented reseed policy (2.5).
  4. Move outcome determination server-side, resolve the ENTIRE feature at bet time,
     and reduce the PixiJS client to a replayer (4.2).
  5. Fix multiplier.max: either 1199, or change the growth rule so 5000 is attainable (5.6).
  6. Resolve the 2.78 pp feature-RTP reconciliation gap (5.7).

P1 — blocks the math report
  7. Write the closed-form theoretical RTP derivation (5.1) and reconcile it to the sim.
  8. Re-run RTP with stratified sampling to +/-0.10 pp and quote the interval (5.4).
  9. Demonstrate a 10 000x hit: 9.2 M-bonus targeted run (5.5), and state the odds.
 10. Produce the full documentation pack (5.9).

P2 — blocks operation
 11. Implement the game record schema and game recall incl. 50-event bonus recall (6.1, 6.2).
 12. Add the nightly seed-replay assertion job (6.2).
 13. Add production monitoring on hit rate, trigger rate and symbol frequency, not RTP (6.4).
 14. Add the ESLint no-Math.random rule scoped to the outcome path + CI grep (4.3).
```

`[ESTIMATE]` P0 is roughly two engineer-weeks if the outcome path is already pure (which the `rng()`
injection suggests it is). P1 is one week plus CPU. P2 is two weeks.

### 8.4 If the target is Stake Engine rather than a licensed operator

`[OFFICIAL]` Stake Engine's architecture is three layers: `math-sdk` (Python — reels, paytables,
features, simulation, **lookup-table generation**), the web SDK (PixiJS/Svelte front end), and the
RGS (bet validation, state, wallet, logging).

The math SDK produces exactly two artefacts:

1. **Game-logic files** — "an ordered list of critical game details such as symbol names, board
   positions, payout amounts, winning symbol positions" for each simulation. `[OFFICIAL]`
2. **CSV lookup tables** — three columns per row: **simulation number, selection probability,
   payout amount**. `[OFFICIAL]`

On a bet, the RGS reads the CSV lookup table, **selects a simulation number by probability**,
retrieves the corresponding JSON from the game-logic file, tells the front end what to render, and
credits the pre-determined payout.

The governing constraint, stated outright: **"Stake Engine requires all game-outcomes to be known
at the time of publication."** `[OFFICIAL]` There is no real-time outcome computation at all.

`[DERIVED]` The consequences are large, and mostly good:

**1. You ship no RNG.** Claims 1, 2 and 3 move to the platform. `rng() -> [0,1)` becomes exactly
what it should be — a simulation-only primitive with zero certification exposure. Sections 1–3 and
6 stop being our problem.

**2. RTP becomes exact, and section 5.3 evaporates.** With integer weights `w_i` over `N`
simulations, `W = Σ w_i`:

```
RTP  =  Σ_i (w_i / W) · payout_i          ← a finite sum, computed at publication
```
`[DERIVED]` **Zero variance. No confidence interval. No 1.2-billion-spin run.** The 95.95% ± 0.49 pp
problem of 5.3 is an artefact of real-time generation, and the lookup-table architecture removes it
outright. This is the single strongest argument for the model.

**3. Max-win reachability becomes a `grep`.** The 10 000× outcome is a literal row with a literal
weight. `[DERIVED]` The constraint it imposes is on the *total weight*:

```
W  >=  1 / p_rarest_event
```
For our cap at 1.933e-8 per spin `[DERIVED]` (5.5), **W ≥ 51.7 million** just for the event to be
representable with weight 1. The probability granularity of every other row is then 1/W = 1.93e-8 —
ample. Choose W first, from the rarest event you intend to ship, not last.

**4. The books must cover the distribution, not just the mean.** The optimiser assigns weights to
pre-generated simulations, so a payout band with no generated book is a payout band that cannot
occur. `[DERIVED]` Our 1000×+ bucket is 0.005% of spins `[MEASURED]` — with 10⁶ generated base
books that is ~50 rows covering everything from 1000× to 10 000×. Fifty distinct big wins is
visibly few: a player who hits 10 lifetime 1000×+ wins has an expected duplicate count of
`10²/(2×50) = 1.0` `[DERIVED]` — they will see a repeat. **Generate the tail bands with dedicated,
oversampled runs and down-weight them**, rather than taking whatever the uniform generation run
happened to produce.

**5. Weighted selection still has to be exact.** `randBelow(W)` inside the RGS, and
`randBelow(totalWeight)` inside our own generator — the weights determine the shipped distribution,
so section 2's bias arithmetic still governs the parts we own.

**6. Recall and replay become trivial.** The simulation number *is* the replay record — one integer
reconstructs the entire game cycle. Section 6.2's whole design collapses to storing an int.

`[DERIVED]` **If the plan is Stake Engine, sections 1–3 and 6 are the platform's problem, section 5
gets easier, and section 7 is moot.** If the plan is a self-hosted RGS or a B2B aggregator, all of
it is ours. **Decide this before writing the P0 list** — item 4 (server-side outcome determination)
is either already solved by the platform or the largest single piece of work in the project.

---

## BUILD PARAMETERS

```json
{
  "rng": {
    "certifiablePrimitive": "nextU32() -> uint32  |  nextBytes(k) -> Uint8Array",
    "forbiddenPrimitiveInOutcomePath": "rng() -> [0,1) float",
    "algorithms": {
      "approved": ["HMAC_DRBG-SHA256", "CTR_DRBG-AES256", "Hash_DRBG-SHA256", "ChaCha20", "HMAC-SHA256 keyed stream"],
      "rejected": ["Math.random", "xorshift128+", "mulberry32", "sfc32", "MersenneTwister", "LCG", "PCG", "xoshiro"]
    },
    "minInternalStateBits": 256,
    "minSeedEntropyBits": 256,
    "seedSources": ["crypto.randomBytes", "crypto.getRandomValues", "getrandom(2)", "BCryptGenRandom"],
    "forbiddenSeedSources": ["Date.now", "performance.now", "playerId", "constant", "any time value alone"],
    "timestampEntropyBitsOneYear": 34.9,
    "reseedPolicy": { "requests": 1048576, "seconds": 3600, "entropy": "external, 256 bits" },
    "nistDrbgLimits": { "maxBitsPerRequest": 524288, "reseedIntervalRequests": 281474976710656 },
    "backgroundCycling": { "required": false, "reason": "cryptographic RNG exempt per GLI-11 3.2.6", "ifUsedDiscardCountMustComeFrom": "secondary independent asynchronous RNG" }
  },
  "scaling": {
    "method": "rejection sampling",
    "randBelowLimitFormula": "limit = 2^32 - (2^32 mod n); reject r >= limit; return r mod n",
    "reelWeightTotal": 126,
    "twoPow32ModReelTotal": 4,
    "moduloBiasRelativeExcessAtN126": 2.934e-8,
    "expectedU32DrawsPerCallAtN126": 1.00000000093,
    "worstCaseExpectedDraws": 2.0,
    "floatBiasBound53bit": 1.4e-14,
    "floatBiasBound32bit": 2.934e-8,
    "byteModuloBiasAtN126": {
      "mechanism": "256 mod 126 = 4; residues 0-3 get 3/256, residues 4-125 get 2/256",
      "kRelativeError": 0.0601,
      "allOthersRelativeError": -0.01562,
      "triggerFallsToOneIn": 147.40,
      "triggerRelativeFall": 0.0423,
      "rtpCostPp": 3.10,
      "chiSquareAt1e7Draws": 9390.0,
      "minDrawsToDetectAt99pct": 21395
    },
    "shuffle": "Fisher-Yates descending, randBelow(i+1)",
    "forbidden": ["r % n on raw output", "sort(() => rng()-0.5)", "randBelow(len) in Fisher-Yates", "silent fallthrough return in weighted pick"]
  },
  "ourReel": {
    "weights": { "K": 26, "Q": 24, "J": 22, "CUFFS": 16, "WHISKEY": 13, "BOSS1": 10, "BOSS2": 8, "WILD": 5, "SCATTER": 2 },
    "total": 126,
    "cellsPerReel": 5,
    "reels": 5,
    "drawsPerBaseSpin": 25,
    "avgDrawsPerPaidSpin": 27.7,
    "maxDrawsPerGameCycle": 10025,
    "distinctBoards": 3.2305e52,
    "log10DistinctBoards": 52.5093,
    "bytesPerBaseSpinProvablyFair": 100,
    "hmacRoundsPerBaseSpin": 4
  },
  "analyticProbabilities": {
    "scatterPerCell": 0.015873015873,
    "scatterBinomialN": 25,
    "pExactly0Scatters": 0.670314326,
    "pExactly1Scatters": 0.270288035,
    "pExactly2Scatters": 0.052313813,
    "pExactly3Scatters": 0.006468912,
    "pExactly4Scatters": 0.000573855,
    "pExactly5Scatters": 0.000038874,
    "pExactly6Scatters": 0.000002090,
    "pTriggerGE3": 0.007083823,
    "triggerOneInN_analytic": 141.167,
    "triggerOneInN_measured": 141,
    "agreementPct": 0.12,
    "waysCoefficients": {
      "_note": "coeff(s,k) = E[C_s]^k * P(C_s=0) for k=3,4 and E[C_s]^5 for k=5; multiply by pay(symbol,k) in total-bet units per way and sum for base RTP",
      "K":       { "k3": 0.453575, "k4": 0.557969, "k5": 2.817123 },
      "Q":       { "k3": 0.412096, "k4": 0.474237, "k5": 2.018307 },
      "J":       { "k3": 0.368309, "k4": 0.394617, "k5": 1.411940 },
      "CUFFS":   { "k3": 0.232568, "k4": 0.193807, "k5": 0.401878 },
      "WHISKEY": { "k3": 0.168609, "k4": 0.120435, "k5": 0.185934 },
      "BOSS1":   { "k3": 0.111901, "k4": 0.066608, "k5": 0.074723 },
      "BOSS2":   { "k3": 0.079647, "k4": 0.041088, "k5": 0.036535 }
    },
    "pSymbolOrWildPerCell": { "K": 0.2460317, "Q": 0.2301587, "J": 0.2142857, "CUFFS": 0.1666667, "WHISKEY": 0.1428571, "BOSS1": 0.1190476, "BOSS2": 0.1031746 },
    "pZeroOnReel": { "K": 0.2436494, "Q": 0.2703995, "J": 0.2994493, "CUFFS": 0.4018776, "WHISKEY": 0.4626644, "BOSS1": 0.5305938, "BOSS2": 0.5801489 },
    "hitRateIndependenceApprox": 0.874471,
    "hitRateMeasured": 0.8003,
    "independenceErrorPp": 7.42,
    "exactHitRateAlgorithm": "per-reel enumeration of C(13,8)=1287 compositions -> 128-entry alive-mask distribution -> AND-convolution via zeta/Mobius transform over 3 reels; P(dead) = A_3[emptyMask]"
  },
  "featureLength": {
    "eAwardGivenTrigger": 10.191,
    "retriggerRule": { "2scatters": 5, "3plusScatters": 10 },
    "rPerFreeSpin": 0.3324073,
    "eLengthClosedForm": 15.2653,
    "eLengthMeasured": 15.3,
    "agreementPct": 0.23,
    "formula": "E[L] = E[award] / (1 - r), valid while r < 1 (subcritical branching process)",
    "lengthPercentiles": { "p50": 12, "p90": 25, "p99": 45, "p99.9": 70, "p99.99": 95, "p99.999": 125, "p99.9999": 150, "p99.99999": 180 },
    "multiplierAtPercentile": { "p50": 35, "p90": 74, "p99": 134, "p99.9": 209, "p99.99": 284, "p99.999": 374, "p99.9999": 449, "p99.99999": 539 },
    "pLengthGE400": 3.166e-15,
    "maxSpinsConfigured": 400,
    "maxSpinsBinds": false
  },
  "rtpVerification": {
    "sdPerSpin": 17.73,
    "measuredRtpAt50M": 0.9595,
    "se50M_pp": 0.2507,
    "ci95At50M_pp": 0.4915,
    "ci95At50M": [0.9546, 0.9644],
    "spinsFor_pm0_10pp_95pct": 1207600000,
    "spinsFor_pm0_05pp_95pct": 4830500000,
    "varianceFormulaStratified": "Var = sigma_base^2/n_base + p_trigger^2 * sigma_bonus^2/n_bonus",
    "sigmaBonusDerivationFormula": "sigma_B^2 = Var(F)/p - mu^2 (1-p), with Var(F) = Var_spin - Var_base",
    "sigmaBonusDerived": 180,
    "sigmaBonusDerivedRange": [163, 184],
    "sigmaBaseAssumed": 3,
    "neymanRatioBaseToBonus": 2.3528,
    "stratifiedFor_pm0_10pp": { "nBase": 49270000, "nBonus": 20941000, "total": 70211000 },
    "stratifiedSavingFactor": 17.2,
    "equalVarianceSplitTotal": 81640000,
    "equalVarianceSavingFactor": 14.8,
    "ci95AtStratified1e7Each_pp": 0.2020,
    "ci95AtNaive1e7_pp": 1.0989,
    "narrowingFactor": 5.44,
    "pTriggerSquared": 5.018e-5,
    "histogramExpectedXSquaredLowerBound": 272.961,
    "histogramVarianceLowerBound": 272.040,
    "histogramSdLowerBound": 16.4936,
    "reportedVariance": 314.35,
    "consistent": true,
    "topBucketWithinVarianceUpperBound": 846200,
    "topBucketWithinSdUpperBound": 920,
    "topBucketConditionalMean": 1558.23,
    "topBucketMaxPlausibleCv": 1.5
  },
  "maxWin": {
    "advertisedCapX": 10000,
    "observedMaxIn50MSpins": 7702,
    "observedMaxIn500kBoughtFeatures": 9104,
    "capHitsIn50MSpins": 0,
    "paretoAlphaLastDecade": 3.6359,
    "paretoAlphaPrevDecade": 2.6365,
    "pCapPerBonus": 2.7263e-6,
    "oneInBonuses": 366791,
    "pCapPerSpin": 1.9313e-8,
    "oneInSpins": 51778662,
    "gliThresholdOneInSpins": 100000000,
    "marginFactor": 1.93,
    "passes": true,
    "expectedCapHitsIn50MSpins": 0.966,
    "pZeroHitsIn50M": 0.381,
    "alphaSensitivity": {
      "3.00": { "oneInSpins": 27577662, "verdict": "pass" },
      "3.6359": { "oneInSpins": 51780872, "verdict": "pass" },
      "4.20": { "oneInSpins": 90549803, "verdict": "pass marginally" },
      "4.60": { "oneInSpins": 134585271, "verdict": "FAIL" }
    },
    "demonstrationBonusesFor95pctObservation": 1098807,
    "demonstrationBonusesFor20pctPrecision": 9169772,
    "equivalentBaseSpins": 1294500000,
    "stratifiedSavingFactor": 141.167,
    "structuralMaxMultiplier": 1199,
    "practicalMaxMultiplierAtP99_9999": 449,
    "configuredMaxMultiplier": 5000,
    "configuredMaxIsUnreachable": true,
    "configuredMaxOverPracticalCeiling": 11.1,
    "jointPathToCap": "L ~ 150 spins (p99.9999) at multiplier ~449 requires a per-spin base win of 10000/449 = 22.3x",
    "p3125WayAllKOrWild": 5.9536e-16
  },
  "reconciliation": {
    "statedFeatureRtp": 0.7330,
    "statedMeanBonusX": 99.55,
    "statedTriggerOneIn": 141,
    "computedFeatureRtp": 0.70519,
    "gapPp": 2.78,
    "impliedMeanBonusAtStatedRtp": 103.48,
    "impliedTriggerOneInAtStatedMeanBonus": 135.81,
    "status": "UNRESOLVED - must be explained before submission"
  },
  "statisticalTests": {
    "gliBattery": ["TotalDistributionChiSquare", "Overlaps", "CouponCollector", "Runs", "InterplayCorrelation", "SerialCorrelation", "Duplicates"],
    "confidenceLevel": 0.99,
    "testedOn": "final outcome output (post-scaling symbols), not raw RNG bytes",
    "chiSquareDf": 8,
    "chiSquareCrit99": 20.090,
    "chiSquareCrit95": 15.507,
    "chiSquareCrit05": 2.733,
    "chiSquareCrit01": 1.646,
    "rejectBothTails": true,
    "drawsPerCellForChiSquare": 10000000,
    "detects0_5pctWeightErrorAtN": 10000000,
    "nist80022": { "sequences": 55, "bitsPerSequence": 1000000, "alpha": 0.01, "minPassingSequences": 51 },
    "otherSuites": ["Dieharder", "TestU01 Crush", "TestU01 BigCrush"]
  },
  "outcomeTiming": {
    "gameCycleStarts": "at wager commit (GLI-11 4.3.2a)",
    "entireFeatureResolvedAtBetTime": true,
    "maxDrawsResolvedInBetRequest": 10025,
    "estimatedResolveTimeUs": 250,
    "clientMayRandomize": ["anticipation duration", "which equivalent win animation", "idle animation phase", "particle seeds"],
    "clientMayNotRandomize": ["any symbol on the reels", "near-miss selection", "teaser outcomes", "any value affecting payout"],
    "lintRule": "no-restricted-properties Math.random in src/math.js, src/engine/**, src/server/**"
  },
  "provablyFair": {
    "commit": "SHA256(serverSeed) published before any bet",
    "hmacMessage": "${clientSeed}:${nonce}:${cursor/32}",
    "hmacKey": "serverSeed",
    "bytesPerHmacRound": 32,
    "bytesPerGameEvent": 4,
    "floatFormula": "b0/256 + b1/256^2 + b2/256^3 + b3/256^4",
    "floatMin": 0.0,
    "floatMax": 0.99999999976716935634613037109375,
    "floatDistinctValues": 4294967296,
    "floatStep": 2.3283064365386963e-10,
    "bitExactAcrossPlatforms": true,
    "residualBiasIfFloorScaled": "2^32 mod n = 4 for n=126, relative excess 2.9337e-8 on residues 0-3",
    "eventsPerHmacRound": 8,
    "bytesPerBaseSpin": 100,
    "hmacRoundsPerBaseSpin": 4,
    "hmacRoundsPer400SpinFeature": 1250,
    "fix": "pfRandBelow with rejection on the uint32, cursor advances deterministically",
    "rejectionProbabilityAtN126": 9.3132e-10,
    "expectedBytesPerDrawAtN126": 4.000000004,
    "clientSeedMustBeSetAfterCommit": true,
    "serverSideRotationPolicy": { "nonces": 100000, "hours": 24 },
    "seedGrindingAttack": {
      "method": "grind k candidate server seeds, simulate n spins each, commit to the worst",
      "requiresClientSeedKnownAtCommit": true,
      "realisedRtpAfterGrinding": {
        "n1e4_k10": 0.7228, "n1e4_k100": 0.5464, "n1e4_k1000": 0.4115,
        "n1e5_k100": 0.8289, "n1e5_k1000": 0.7862,
        "n1e6_k1000": 0.9047
      },
      "costSimulatedSpins_n1e4_k1000": 1e7,
      "detectableByCommitReveal": false,
      "defence": "commit before the client seed is fixed; player-changeable client seed; server-side rotation policy"
    },
    "satisfiesGli": { "3.2.2": "pass", "3.2.3": "fail unless rejection added", "3.2.4": "pass", "3.2.5": "pass", "3.3.1": "pass", "3.3.2a": "pass", "3.3.2b": "conditional on CSPRNG seed source", "3.3.2c": "partial - add server rotation", "4.5.2": "pass, provably" },
    "replacesCertification": false
  },
  "logging": {
    "gli19Clause": "2.8.2",
    "gameRecallClause": "4.14",
    "bonusRecallMinEvents": 50,
    "storeAllFeatureSpins": true,
    "bytesPerBaseSpinOutcomeRecord": 31,
    "bytesPerAverageFeature": 473,
    "bytesPer400SpinFeature": 12400,
    "avgRecordBytesPerPaidSpin": 285,
    "storageGbPerYearAt1MSpinsPerDay": 104,
    "seedOnlyRecordBytes": 32,
    "strategy": "store outcome (authoritative) AND seed record (cross-check); nightly re-derive assertion job",
    "neverStoreInPlayerVisibleRecord": ["seed value", "keys"],
    "requiredFields": ["gameCycleId", "playerId", "themeId", "paytableId", "engineVersion", "rng.seedId", "rng.drawIndexStart", "rng.drawCount", "bet", "status", "outcome", "balanceBefore", "balanceAfter", "startedAt", "completedAt"]
  },
  "monitoring": {
    "gli19Clause": "A.6.2",
    "doNotAlertOnRtpBelowSpins": 10000000,
    "rtp3SigmaBandPp": { "1e5": 16.8, "1e6": 5.32, "1e7": 1.68, "1e8": 0.53 },
    "preferredSignals": ["hit rate", "feature trigger rate", "per-symbol landing frequency"],
    "hitRateSeAt1e5Spins_pp": 0.126,
    "hitRate3SigmaBandAt1e5_pp": 0.38,
    "triggerRate3SigmaBandAt1e5_relPct": 11
  },
  "jurisdictions": {
    "gliBaselineRtpFloor": 0.75,
    "maltaRtpFloor": 0.85,
    "maltaRtpFloorBefore2021": 0.92,
    "italyRtpFloor": 0.90,
    "ukMinSpinSeconds": 2.5,
    "ukMinNonSlotSeconds": 5.0,
    "ukTurboBanned": true,
    "ukAutoplayBanned": true,
    "germanyMaxStakeEur": 1,
    "germanyMinSpinSeconds": 5,
    "germanyBonusBuyBanned": true,
    "germanyJackpotsBanned": true,
    "ourBase": 0.9595,
    "ourBuy": 0.9572,
    "buyCostX": 104,
    "rtpHeadroomOverStrictestFloorPp": 5.95,
    "note": "each disabled-feature build is a separate wagering configuration under GLI-19 4.7.1(a) and must be certified as one"
  },
  "stakeEngineRoute": {
    "outcomesKnownAtPublication": true,
    "artefacts": ["game-logic files (JSON per simulation)", "CSV lookup table: simulationNumber, probability, payout"],
    "rgsSelects": "simulation number by weight, then replays the stored JSON",
    "weShipNoRng": true,
    "rtpIsExact": true,
    "rtpFormula": "sum_i (w_i / W) * payout_i",
    "minTotalWeightW": 51700000,
    "minTotalWeightRule": "W >= 1 / p_rarest_shipped_event",
    "probabilityGranularityAtW": 1.93e-8,
    "tailBookCoverageRisk": "1000x+ is 0.005% of spins; 1e6 uniform books gives ~50 distinct tail outcomes -> visible repeats",
    "expectedDuplicatesIn10LifetimeTailHits": 1.0,
    "mitigation": "oversample tail bands in dedicated generation runs, then down-weight",
    "replayRecord": "simulation number (one integer)",
    "sectionsThatBecomePlatformProblem": [1, 2, 3, 6],
    "sectionsStillOurs": [5]
  },
  "submissionPack": [
    "game rules document",
    "paytable, all symbols and modifiers",
    "math model: reel weights, closed-form RTP derivation, closed-form trigger probability",
    "RTP per wagering configuration with confidence intervals",
    "win distribution histogram, frequency and RTP share per bucket",
    "max win probability + demonstrated observation",
    "odds of every explicitly advertised award",
    "RNG design document incl. bias proof and published algorithm reference",
    "simulation report with n, RNG, seed, CI",
    "outcome-path source code",
    "log schema and game recall design",
    "jurisdiction configuration matrix"
  ]
}
```

---

## GAPS

- **The generator behind `rng()` is not documented anywhere I can see.** Every conclusion in 8.2 is
  conditional on what it actually is. First action: find it, name it, and check its state size.
  If it is `Math.random` or a 32/64-bit PRNG in the simulator, the 50 M-spin numbers are still
  usable for tuning but not for a submission.
- **The paytable values are not in this document**, so 5.1's closed form is a derivation with the
  coefficients filled in but the pays left symbolic. Plugging in the real `pay(s,k)` and checking
  the sum against 22.65% base RTP is the single highest-value hour of work available.
- **The 2.78 pp feature-RTP reconciliation gap (5.7) is unexplained.** It may be a documentation
  artefact rather than a math defect, but it must be closed. Most likely candidates: scatter pays on
  the triggering spin, or a different scatter placement rule than the 25-cell binomial assumed here.
- **The Pareto α = 3.6359 is fitted to four percentile points, and the two decades disagree**
  (α = 2.64 then 3.64). The max-win probability of 1 in 51.8 M spins carries an uncertainty band
  that **crosses the 1-in-100-M threshold at α ≈ 4.5** (5.5). Only a direct 9.17 M-bonus run
  resolves it. Until then, item 9 in 8.3 is a genuine submission risk, not a formality.
- **σ_bonus is now *derived* at ≈180 (5.4), not measured.** The derivation assumes
  `Var_base ∈ [0, 50]` and uses the *implied* mean bonus of 103.475× rather than the reported
  99.55×, so it inherits the unresolved 5.7 gap. One line in the existing simulator settles it, and
  a measured value far from 180 would be independent evidence that one of the reported summary
  statistics is wrong.
- **σ_base ≈ 3 in 5.4 is a pure `[ESTIMATE]`.** It drives the Neyman allocation ratio (2.35). If
  the true value is 6 the ratio becomes 4.7 and the base run needs twice the spins. Measure it in
  the same run — features suppressed, 10⁶ spins, report the SD.
- **The 5.2b branching-process model assumes every free spin draws from the same board
  distribution as a base spin.** The 15.2653 closed form matching the measured 15.3 is strong
  evidence, but if free-spin reels use a different weight table the derivation must be redone with
  that table's `P(2)` and `P(≥3)`.
- **Whether scatters can land on all 25 cells is assumed.** The analytic trigger of 1 in 141.167
  matching the measured 1 in 141 is strong evidence, but it should be read off `src/math.js` rather
  than inferred — and it is one of the three candidate explanations for the 5.7 gap.
- **The Italy 90% floor is `[ESTIMATE]`.** GLI 75%, MGA 85% (post-2021), UK RTS 14D/14E and the
  German GlüStV numbers in 5.8 are `[OFFICIAL]`. Verify all of them per market at submission time —
  MGA moved 7 points in a single directive amendment in 2021.
- **No lab has been named.** GLI, BMM, eCOGRA, iTech Labs and Quinel differ in submission format,
  turnaround and which jurisdictions they are accredited for. The technical requirements above are
  common to all of them, but the *paperwork* is not; pick the lab before writing the pack.
- **The Stake Engine lookup-table format is described from public docs, not from having built
  against it.** If that is the target platform, 8.4 changes the whole P0 list and should be
  confirmed against the SDK directly before any RNG work starts.
- **GLI-19 v3.0 is dated 2020**; a v4 or jurisdiction-specific amendment may supersede specific
  clause numbers. The substance (cryptographic strength, unbiased scaling, outcome-at-bet-time,
  100-million odds rule) has been stable across GLI-11 v3.0 (2016) → GLI-19 v3.0 (2020) and is very
  unlikely to have moved, but re-check clause numbers before citing them in a submission.
- **The exact hit-rate DP of 5.1b is specified but not run.** It would take under an hour to
  implement and would give the analytic counterpart to the measured 80.03% — the one number in the
  math report that currently has no closed form. It is the highest-value unwritten code in this
  document.
- **No σ or histogram exists for the *feature alone*.** Every tail statement in 5.5 rests on five
  summary numbers (mean, p99, p99.9, p99.99, max). A full bonus-payout histogram from the 9.17 M
  run would replace three fits with three measurements.
- **The provably-fair section assumes we would build PF ourselves.** If the target is Stake Engine,
  section 7 is moot — the RGS owns randomness entirely (8.4). The two paths are mutually exclusive
  and nobody has chosen one yet; that decision gates roughly half the P0 list.
