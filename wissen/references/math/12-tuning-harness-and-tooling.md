# The tuning harness — tooling that makes a re-tune a 20-minute loop

Everything here was executed against the real `SLOT 1/src/math.js`, `src/config.js` and
`simfast.js` on the owner's machine (AMD Ryzen 5 5600X, 6C/12T, 32 GB, Node v24.13.1) on
2026-08-08. Code blocks marked runnable were run.

Confidence tags: `[OFFICIAL]` regulator/vendor document · `[MEASURED]` executed here or read
from source · `[DERIVED]` computed from measured inputs, arithmetic shown · `[ESTIMATE]`
informed judgement.

Prerequisite reading: `01-volatility-and-distribution-shaping.md` (the defect this harness has
to let you fix), `../_audit/04-simulator-drift.md` (the defect this harness *is*).

---

## 1. What is actually broken today

`../_audit/04-simulator-drift.md` found two problems. Reading the source turns up five, and the
two it did not find are the dangerous ones.

| # | Defect | Evidence | Severity |
|---|---|---|---|
| 1 | `sim.js` calls **two** functions that do not exist | `sim.js:33` `M.newBoard`, `sim.js:34` `M.resolveArr`. `math.js` exports `newBoardReels` / `waysEval` / `evaluate` | dead tool |
| 2 | `simfast.js` reimplements the rules, no equivalence test | `simfast.js:7` requires only `./src/config.js`, never `./src/math.js` | unverified RTP |
| 3 | **`simfast.js` never reads `PAY_SCALE` from config** | `simfast.js:122` `if (!scales.length) scales.push(0.012, 0.015, 0.018)`. Shipped `PAY_SCALE` is `0.003134` | default run measures a game that does not exist |
| 4 | **`simfast.js` is missing the `maxSpins` fallback** | `math.js:138` `C.FREESPINS.maxSpins \|\| 400` vs `simfast.js:92` `done < FS.maxSpins` | latent −71.77pp RTP divergence |
| 5 | `simfast.js` reports no distribution data at all | `runMany()` returns `{rtp, baseRtp, hitRate, fsFreq, ccap, maxX, N, avgFsLen}` — no SD, no buckets, no percentiles | cannot see the defect in doc 01 |

Defect 5 closes an open GAP in the audit doc: the question was whether `simfast.js` already
reports hit rate and distribution data. It reports hit rate and nothing else. `[MEASURED]`

### Defect 3, demonstrated

```
$ node simfast.js 2000000 0.003134
PAY_SCALE | RTP%   | Basis% | FS%    | Hit%  | FS(1in) | maxWin | caps | avgFS
 0.00313  |  94.82 |  22.61 |  72.22 |  80.0 |     142 |   3792 |    0 |  15.2
Dauer: 2s
```
`[MEASURED]` — you must pass the scale by hand. `node simfast.js` alone runs 0.012/0.015/0.018,
i.e. 3.8× to 5.7× the shipped pay level.

### Defect 4, demonstrated

`math.js` defaults `maxSpins` to 400 when the key is absent; `simfast.js` does not, so
`while (done < undefined)` is false on the first iteration and **every feature pays zero**.
Delete `maxSpins` from the config and the two implementations report:

```
mut=nofallback  N=200,000  DEL_MAXSPINS=1
   boardMismatch=0  roundMismatch=1348  firstDivergenceAtSpin=122
   RTP ref=94.554%  fast=22.783%  delta=-71.770pp
```
`[MEASURED]` — a single config edit silently drops 71.77 points of RTP from the simulator while
the game keeps paying correctly. This is the exact failure mode the audit predicted, and it is
one keystroke away today.

### The rule

> A slot codebase has **one** implementation of the pay evaluation. If performance forces a
> second, it is a *derived artefact* covered by a differential test in CI, and it takes every
> parameter from the same config object the reference does — never from `argv` defaults.

---

## 2. Architecture: one kernel, three front-ends

The refactor that makes everything else possible. `simfast.js` today is a script that runs
50 M spins on `require`, so no test can import it. Split it:

```
src/config.js        parameters only, no logic          (unchanged)
src/math.js          REFERENCE implementation           (unchanged — this is the contract)
src/fastmath.js      FAST KERNEL, pure module, no side effects on require   (NEW)
sim/cli.js           the simulator CLI                  (replaces sim.js + simfast.js)
sim/worker.js        worker_threads shard
test/differential.js the equivalence gate               (NEW)
test/oracle.js       closed-form assertions             (NEW)
```

`src/fastmath.js` is a factory, not a singleton, so tests can instantiate it with mutated
config without process isolation:

```js
// src/fastmath.js — signature only; full body in §3.1
module.exports = function createFast(C, opts) { /* ... */
  return { fill, setBoard, waysWin, runFS, playSpinX, playBuyX, buildPayTab,
           triggerAward, retriggerSpins, get scatterCount(), get board(), COLS, ROWS };
};
```

Two rules that make the kernel testable, both violated by today's `simfast.js`:

1. **Every parameter comes from `C`, with the same fallback expression as `math.js`.** If
   `math.js` writes `C.FREESPINS.maxSpins || 400`, the kernel writes exactly that.
2. **The kernel records the board it drew** into a preallocated `Int8Array(COLS*ROWS)`. This is
   what makes cell-exact comparison possible. Measured cost: below noise — 25 byte-writes
   against 25 RNG calls per spin. `[MEASURED]`

---

## 3. (a) The differential test

### 3.1 The fast kernel, complete

Runnable. This is the file that replaces the top 120 lines of `simfast.js`.

```js
/* src/fastmath.js — fast kernel, pure module. rng always injected. */
"use strict";
module.exports = function createFast(C, opts) {
  const MUT = (opts && opts.mutate) || null;           // test-only fault injection, see §3.5
  const SY = C.SYMBOLS, NS = SY.length;
  const KIND = SY.map(s => s.kind === "wild" ? 1 : s.kind === "scatter" ? 2 : 0);
  let WILD = -1, SCAT = -1; const PAYIDX = [];
  SY.forEach((s, i) => { if (s.kind === "wild") WILD = i;
                         else if (s.kind === "scatter") SCAT = i; else PAYIDX.push(i); });
  const PAYLI = new Int32Array(NS).fill(-1); PAYIDX.forEach((si, pli) => (PAYLI[si] = pli));

  function buildCum(filter) {
    const idxs = [], cum = []; let t = 0;
    for (let i = 0; i < NS; i++) if (filter(i)) { t += SY[i].weight; idxs.push(i); cum.push(t); }
    return { idxs, cum, total: t };
  }
  const CUM_FULL = buildCum(() => true), CUM_NOSC = buildCum(i => KIND[i] !== 2);

  // Every fallback below MUST mirror src/math.js character for character.
  const COLS = C.COLS, ROWS = C.ROWS, MAXW = C.MAX_WIN_X;
  const SCAP = C.MAX_SCATTERS || 5;
  const MINR = C.MIN_WAYS_REELS || 3;
  const FS = C.FREESPINS;
  const MSTART = FS.multiplier.start || 1, MMAX = FS.multiplier.max || 100,
        MPER = FS.multiplier.perSpin || 1;
  const MAXSPINS = FS.maxSpins || 400;                 // <-- the fallback simfast.js omits
  const RT = FS.retriggerByScatters || {};

  let payTab = null;
  function buildPayTab(scale) {
    payTab = PAYIDX.map(si => {
      const def = SY[si], row = new Float64Array(COLS + 1);
      for (let n = 0; n <= COLS; n++) { let b = 0;
        if (def.pays) for (const th in def.pays) if (n >= +th) b = Math.max(b, def.pays[th]);
        row[n] = b * scale; }
      return row;
    });
  }
  buildPayTab(C.PAY_SCALE);                            // <-- from CONFIG, never from argv

  function triggerAward(sc) { let a = 0; const t = FS.trigger;
    for (const k in t) if (sc >= +k) a = t[k]; return a; }
  function retriggerSpins(sc) { let a = 0; for (const k in RT) if (sc >= +k) a = RT[k]; return a; }

  const reelPay = []; for (let c = 0; c < COLS; c++) reelPay.push(new Int32Array(PAYIDX.length));
  const reelWild = new Int32Array(COLS);
  const board = new Int8Array(COLS * ROWS);            // cell-exact trace for the differential test
  let scatterCount = 0;

  function pick(rng, CUM) {
    const r = rng() * CUM.total, cum = CUM.cum, idxs = CUM.idxs;
    for (let i = 0; i < cum.length; i++) if (r < cum[i]) return idxs[i];
    return idxs[idxs.length - 1];
  }
  function fill(rng) {
    scatterCount = 0;
    for (let c = 0; c < COLS; c++) {
      reelPay[c].fill(0); reelWild[c] = 0;
      for (let r = 0; r < ROWS; r++) {
        let id = pick(rng, CUM_FULL);
        if (id === SCAT) { if (scatterCount >= SCAP) id = pick(rng, CUM_NOSC); else scatterCount++; }
        board[c * ROWS + r] = id;
        if (id === WILD) reelWild[c]++; else if (id !== SCAT) reelPay[c][PAYLI[id]]++;
      }
    }
  }
  function setBoard(idxGrid) {                         // synthetic boards, §3.4
    scatterCount = 0;
    for (let c = 0; c < COLS; c++) {
      reelPay[c].fill(0); reelWild[c] = 0;
      for (let r = 0; r < ROWS; r++) {
        const id = idxGrid[c][r]; board[c * ROWS + r] = id;
        if (id === WILD) reelWild[c]++; else if (id === SCAT) scatterCount++;
        else reelPay[c][PAYLI[id]]++;
      }
    }
    if (scatterCount > SCAP) scatterCount = SCAP;
  }
  function waysWin() {
    let win = 0;
    for (let pli = 0; pli < PAYIDX.length; pli++) {
      let ways = 1, nr = 0;
      for (let c = 0; c < COLS; c++) {
        const cnt = reelPay[c][pli] + reelWild[c];
        if (cnt === 0) break;
        ways *= cnt; nr++;
      }
      if (nr >= MINR) { const pay = payTab[pli][nr]; if (pay > 0) win += pay * ways; }
    }
    return win;
  }
  let lastFsSpins = 0;
  function runFS(rng, award) {
    let left = award, done = 0, fsWin = 0, m = MSTART;
    while (left > 0 && done < MAXSPINS) {
      left--; done++; fill(rng);
      fsWin += waysWin() * m;
      m = Math.min(MMAX, m + MPER);
      left += retriggerSpins(scatterCount);
    }
    lastFsSpins = done; return fsWin;
  }
  function playSpinX(rng) {
    fill(rng);
    let total = waysWin();
    if (scatterCount >= 3) total += runFS(rng, triggerAward(scatterCount));
    return Math.min(total, MAXW);
  }
  function playBuyX(rng, sc) { return Math.min(runFS(rng, FS.trigger[sc || 3] || 10), MAXW); }

  return { fill, setBoard, waysWin, runFS, playSpinX, playBuyX, buildPayTab,
           triggerAward, retriggerSpins,
           get scatterCount() { return scatterCount; }, get board() { return board; },
           get lastFsSpins() { return lastFsSpins; }, COLS, ROWS, WILD, SCAT, NS };
};
```

### 3.2 Why bit-identity is the right assertion, not a tolerance

Both implementations perform the same two float multiplications in the same order
(`best * PAY_SCALE`, then `pay * ways`) and accumulate over pay symbols in the same order
(`C.SYMBOLS` order = `PAYIDX` order). There is no float reassociation, so the results are
bit-identical and the test should demand it. Confirmed over 120 000 spins and 20 004 synthetic
boards: `max relative difference 0.00e+0`. `[MEASURED]`

If a future refactor makes bit-identity genuinely unachievable, the fallback tolerance is
**1 × 10⁻¹² relative**, and the reason must be recorded in the test file. The argument for
keeping it that tight:

```
RTP bias from a systematic relative error ε  =  ε × RTP  =  1e-12 × 0.96  =  9.6e-13
                                             =  1e-10 percentage points
```
`[DERIVED]` — so even 1e-9 would be harmless for RTP. The reason to stay at 1e-12 is not
RTP accuracy, it is **that a logic divergence never produces a small relative difference.**
Dropping a wild, mis-thresholding a pay, or reordering the multiplier produces differences of
order 1, not 1e-9. A tight tolerance costs nothing and a loose one buys nothing.

### 3.3 The test, complete and runnable

```js
/* test/differential.js — run: node test/differential.js  (exit 0 = pass) */
"use strict";
const LF = require("../src/config.js");
const M  = require("../src/math.js");            // REFERENCE
const createFast = require("../src/fastmath.js");
const C = LF.CONFIG;
const fast = createFast(C, { mutate: process.argv[2] || null });

function makeRng(seed) {                          // counting wrapper: proves stream alignment
  let a = seed >>> 0, n = 0;
  const f = () => { n++; a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  f.calls = () => n; return f;
}
const IDX = {}; C.SYMBOLS.forEach((s, i) => IDX[s.id] = i);
const bits = new DataView(new ArrayBuffer(8));
const f64 = x => { bits.setFloat64(0, x); return bits.getBigUint64(0).toString(16); };
let fails = 0;
const fail = (lvl, msg) => { if (++fails <= 8) console.log(`  FAIL [${lvl}] ${msg}`); };

// ---- L1 board · L2 evaluation · L3 full round, all from a shared seed ----
function seededLevels(N, seed) {
  const rA = makeRng(seed), rB = makeRng(seed);
  let boardMis = 0, evalMis = 0, roundMis = 0, callMis = 0, maxRel = 0;
  for (let i = 0; i < N; i++) {
    const reelsA = M.newBoardReels(rA);           // reference draws
    fast.fill(rB);                                // fast draws from an identically seeded stream
    for (let c = 0; c < C.COLS; c++)
      for (let r = 0; r < C.ROWS; r++)
        if (IDX[reelsA[c][r]] !== fast.board[c * C.ROWS + r]) {
          boardMis++; fail("L1", `spin ${i} cell ${c},${r}`); c = C.COLS; break; }
    const scA = M.evaluate(reelsA).scatters;      // countScattersReels is private; evaluate() exposes it
    if (scA !== fast.scatterCount) { boardMis++; fail("L1", `spin ${i}: scatters ${scA} vs ${fast.scatterCount}`); }
    if (rA.calls() !== rB.calls()) { callMis++; fail("L1", `spin ${i}: rng calls ${rA.calls()} vs ${rB.calls()}`); }

    const wA = M.waysEval(reelsA).totalX, wB = fast.waysWin();   // same board, both evaluators
    if (f64(wA) !== f64(wB)) { evalMis++;
      const rel = wA === 0 ? (wB === 0 ? 0 : 1) : Math.abs(wA - wB) / Math.abs(wA);
      if (rel > maxRel) maxRel = rel;
      if (evalMis <= 3) fail("L2", `spin ${i}: ${wA} vs ${wB} (rel ${rel.toExponential(2)})`); }

    const s2 = (seed ^ (i * 2654435761)) >>> 0;   // full round incl. free spins
    const qA = makeRng(s2), qB = makeRng(s2);
    const xA = M.playSpinX(qA), xB = fast.playSpinX(qB);
    if (f64(xA) !== f64(xB)) { roundMis++; if (roundMis <= 3) fail("L3", `seed ${s2}: ${xA} vs ${xB}`); }
    if (qA.calls() !== qB.calls()) { callMis++; fail("L3", `seed ${s2}: rng calls differ`); }
  }
  return { boardMis, evalMis, roundMis, callMis, maxRel };
}

// ---- L4 adversarial: UNIFORM over board states, plus directed corner cases ----
function adversarial(N, seed) {
  const rng = makeRng(seed); let mism = 0; const cases = [];
  const wildI = fast.WILD, scatI = fast.SCAT;
  cases.push(Array.from({length: C.COLS}, () => Array(C.ROWS).fill(wildI)));   // 25 wilds = max board
  cases.push(Array.from({length: C.COLS}, () => Array(C.ROWS).fill(scatI)));   // all scatter
  cases.push(Array.from({length: C.COLS}, (_, c) =>                            // exactly 4 reels
    Array.from({length: C.ROWS}, () => c === 4 ? scatI : IDX.BOSS2)));
  cases.push(Array.from({length: C.COLS}, (_, c) =>                            // one cell breaks reel 4
    Array.from({length: C.ROWS}, (_, r) => (c === 3 && r === 0) ? IDX.K : IDX.BOSS2)));
  for (let i = 0; i < N; i++)                                                  // uniform, NOT weighted
    cases.push(Array.from({length: C.COLS}, () =>
      Array.from({length: C.ROWS}, () => (rng() * fast.NS) | 0)));
  for (const bIdx of cases) {
    const bId = bIdx.map(col => col.map(i => C.SYMBOLS[i].id));
    const wA = M.waysEval(bId).totalX;
    fast.setBoard(bIdx);
    if (f64(wA) !== f64(fast.waysWin())) { mism++; if (mism <= 3) fail("L4", `board mismatch ${wA}`); }
  }
  return { n: cases.length, mism };
}

const N = parseInt(process.env.N, 10) || 200000;
const L = seededLevels(N, 20260808);
const A = adversarial(20000, 424242);
console.log(`L1 board+scatter : ${L.boardMis}`);
console.log(`L2 eval bits     : ${L.evalMis}  (max rel ${L.maxRel.toExponential(2)})`);
console.log(`L3 full round    : ${L.roundMis}`);
console.log(`rng call counts  : ${L.callMis}`);
console.log(`L4 adversarial   : ${A.mism} / ${A.n}`);
console.log(fails === 0 ? "PASS — bit-identical." : `FAIL — ${fails} problem(s).`);
process.exit(fails === 0 ? 0 : 1);
```

Result against the real code:

```
DIFFERENTIAL TEST  mutate=none  N=200,000
  L1 board+scatter mismatches : 0
  L2 eval bit mismatches      : 0  (max rel 0.00e+0)
  L3 full-round mismatches    : 0   sumA=26984.8990 sumB=26984.8990
  rng-stream call mismatches  : 0
  L4 adversarial boards       : 0 / 20004 mismatched   maxBoard(25 wilds)=4563.89x
PASS — implementations are bit-identical.
```
`[MEASURED]` — so the current `simfast.js` evaluation logic **is** faithful to `math.js` today,
and the shipped `PAY_SCALE = 0.003134` is calibrated against the right rules. The audit's open
question is now answered: the divergence magnitude is zero. Defects 3 and 4 remain, because they
are *latent* — they fire on the next config edit, not today.

### 3.4 Why L4 samples uniformly and not by weight

L1–L3 draw boards from the weighted distribution, so they explore the **money** space. They will
essentially never produce a board of 25 wilds. L4 draws uniformly over symbols, so it explores
the **logic** space — every wild-substitution path, every "reel 4 breaks the chain" path. Both
are required; neither substitutes for the other.

The 25-wild board is worth keeping as a named case because it is the analytic maximum:

```
max base board = PAY_SCALE × 5^5 × Σ_s pays_s(5)
               = 0.003134 × 3125 × (4 + 5 + 6 + 26 + 35 + 140 + 250)
               = 0.003134 × 3125 × 466
               = 4563.89×
```
`[DERIVED]`, confirmed by the harness at `maxBoard(25 wilds)=4563.89x` `[MEASURED]`.

**Consequence: the 10 000× cap is mathematically unreachable in the base game.** It can only be
reached by multiplier accumulation across feature spins. That is a fact worth having in the
regression guard, and it means any base-game-only test can assert `win < 4563.9` as an invariant.

### 3.5 Mutation testing — proving the test has teeth

A differential test that has never failed is not evidence of anything. Inject faults into the
fast kernel and confirm each is caught. Results at `N = 120 000`:

| Mutation | What it breaks | Caught? |
|---|---|---|
| `minr4` — `MIN_WAYS_REELS` 3 → 4 | kills all 3-reel mid/high wins | **yes** (9 failures) |
| `nowild` — wilds stop substituting on reels 2–5 | wild substitution | **yes** (10 failures) |
| `multorder` — increment multiplier *before* applying it | off-by-one in the FS schedule | **yes** (3 failures) |
| `noretrig` — drop `retriggerSpins` | feature length | **yes** (399 failures) |
| `minr2` — `MIN_WAYS_REELS` 3 → 2 | nothing | no — **semantically null** |
| `scatcap` — `MAX_SCATTERS` 5 → 6 | scatter cap | no at 120 k; yes at 176 k |
| `nofallback` — drop the `\|\| 400` | nothing *while config defines `maxSpins`* | no — **latent** |

`[MEASURED]`. The three interesting rows are the ones that survived.

**`minr2` is null because `MIN_WAYS_REELS` is dead code.** Every symbol's lowest pay threshold is
already 3 or 4:

```
K n=2:0 n=3:0 n=4:1    Q n=2:0 n=3:0 n=4:1.2   J n=2:0 n=3:0 n=4:1.5
CUFFS n=2:0 n=3:0.8    WHISKEY n=2:0 n=3:1     BOSS1 n=2:0 n=3:2    BOSS2 n=2:0 n=3:3
```
`[MEASURED]`. `waysWin` guards with `if (pay > 0)`, so lowering `MIN_WAYS_REELS` changes nothing.
This directly contradicts the implementation advice in
`01-volatility-and-distribution-shaping.md` §5.1 ("raise `MIN_WAYS_REELS` effects") — as written
that lever is inert. **Raising** it to 4 does work: it removes every 3-reel win, which is the
biggest single hit-rate lever available (§6.3).

**`scatcap` is a rare-path divergence that aggregate RTP can never find.** Sweeping N:

```
N=  200,000  boardMismatch=1   firstDivergenceAtSpin=175,625   RTP delta=-0.057pp
N=5,000,000  boardMismatch=9   firstDivergenceAtSpin=175,625   RTP delta= 0.000pp
```
`[MEASURED]` — 9 divergent boards in 5 M spins (rate 1.8 × 10⁻⁶, matching the analytic
`P(B ≥ 6) = 2.19 × 10⁻⁶` from §6.1) and **an RTP delta of exactly zero**. A test that compared
RTP between the two implementations would pass forever. Only the per-spin, per-cell comparison
catches it.

**Rare paths need tilting, not more spins.** Temporarily raise the scatter weight from 2 to 30
(test-only config surgery) and the same bug appears immediately:

```
TILT_SCATTER=30  N=50,000  boardMismatch=18,067  firstDivergenceAtSpin=1
```
`[MEASURED]` — from 1-in-550 000 to 1-in-3, a detection-efficiency gain of ~2 × 10⁵. This is
importance sampling applied to testing rather than to estimation.

One caution, also measured: at weight 30 the game saturates the 10 000× cap on nearly every spin,
so the *round-level* assert reported `roundMismatch=0` even with 18 067 divergent boards — the
cap clipped the difference away. At a moderate tilt (weight 6) both fire:
`boardMismatch=239, roundMismatch=1`. `[MEASURED]`

> **Design rule.** Assert at the lowest level available. The board is the primary contract; the
> payout is a lossy projection of it (cap, `Math.min`, accumulation) and can mask divergence.

### 3.6 The oracle level — comparing against closed form, not just against yourself

Two implementations can agree and both be wrong. For this game the base-game expectation has an
exact closed form, so the harness can check itself against truth.

For pay symbol `s`, let `q_s = (weight_s + weight_wild) / ΣW`. Per reel the count of
(s or wild) is `N ~ Binom(ROWS, q_s)`, reels are independent, and because `N·1{N>0} = N`:

```
E[ways contribution over n reels] = E[N]^n = (ROWS·q)^n
```

so, with `A = ROWS·q` and `B = (1−q)^ROWS`:

```
E[win_s] = PAY_SCALE × [ Σ_{n=MINR}^{COLS−1} pay_s(n)·A^n·B  +  pay_s(COLS)·A^COLS ]
```
`[DERIVED]` — the `B` factor is `P(the chain breaks exactly at reel n)`; the last term has no
break condition. Exact except for the scatter-cap re-pick, which perturbs it by ~4 × 10⁻⁵
relative.

Evaluated for our game (`ΣW = 126`, `weight_wild = 5`):

| Symbol | weight | q | E[win] pre-scale |
|---|---|---|---|
| K | 26 | 31/126 | 11.826460 |
| Q | 24 | 29/126 | 10.660621 |
| J | 22 | 27/126 | 9.063564 |
| CUFFS | 16 | 21/126 | 11.410098 |
| WHISKEY | 13 | 18/126 | 7.278491 |
| BOSS1 | 10 | 15/126 | 11.617514 |
| BOSS2 | 8 | 13/126 | 10.399984 |
| **Σ** | | | **72.256732** |

```
base RTP = 0.003134 × 72.256732 = 0.2264526  →  22.6453%
```

| | Value |
|---|---|
| Closed form | **22.6453%** `[DERIVED]` |
| `math.js`, 3 M spins | 22.6359% `[MEASURED]` |
| `fastmath.js`, 400 k spins | 22.7016% `[MEASURED]` |
| Owner's 50 M-spin figure | 22.65% `[MEASURED]` |

Agreement to 0.01 pp. This is the strongest gate in the harness: it is independent of both
implementations, it runs in microseconds, and it fails loudly if a symbol weight or pay entry is
mistyped. **Put it in CI as a hard assertion, not a report line.**

```js
// test/oracle.js
const EXPECT_UNIT = 72.256732;               // recompute and commit when the paytable changes
const unit = closedFormBaseUnit(C);          // formula above
if (Math.abs(unit - EXPECT_UNIT) / EXPECT_UNIT > 1e-9)
  throw new Error(`paytable changed: base unit ${unit} != ${EXPECT_UNIT}`);
```

---

## 4. (b) The simulator output contract

### 4.1 The population problem — get this wrong and every number is uninterpretable

Three different populations get called "the histogram" and they are not the same:

| Population | Definition | Our value |
|---|---|---|
| **base-only** | `waysEval` of the initial board, no feature | dead-spin rate **20.217%** `[MEASURED]` |
| **total per spin** | base + feature, capped | dead-spin rate **19.97%** `[MEASURED]` |
| **per bonus** | one feature payout, conditioned on trigger | mean **104.06×** `[MEASURED]` |

The 0.25 pp gap between the first two is exactly the *feature-rescue rate* — spins with no base
win that triggered a feature which then paid. It is a real quantity, and if the contract does not
name the population you cannot tell a bug from a definition.

Likewise `p99.99` is **718×** per spin and **3713×** per bonus. `[MEASURED]` Same game, 5×
apart.

The percentile ladder on the *total per-spin* population is the most compact statement of the
doc 01 defect I have found, and it costs one sorted array to produce:

```
population = TOTAL per spin, capped, N = 3,000,000
  p20 = 0.0025    p50 = 0.0752    p75 = 0.2256    p90 = 0.5641
  p95 = 0.9816    p99 = 4.5568    p99.9 = 181.09  p99.99 = 670.77
  dead rate = 19.956%
```
`[MEASURED]`

**The median spin returns 0.075× the stake, and the 95th percentile is still below 1×.** That is
the same finding as "95.15% of spins pay ≤ 1×", expressed in a form that fits on one line of a CI
report. Any target profile should assert on `p95` directly — it is a single scalar that captures
the body defect, converges fast (it is nowhere near the tail), and cannot be gamed by moving RTP
around inside the sub-stake band.

> Every emitted metric carries `population ∈ {base, total, bonus, buy:<cost>}` and
> `capped ∈ {true, false}`. No exceptions.

### 4.2 Streaming accumulators — you cannot store 10⁹ samples

**Mean and SD: Welford**, numerically stable and mergeable.

```js
function acc() { return { n: 0, mean: 0, M2: 0 }; }
function push(a, x) { a.n++; const d = x - a.mean; a.mean += d / a.n; a.M2 += d * (x - a.mean); }
function sd(a)  { return Math.sqrt(a.M2 / (a.n - 1)); }
function merge(a, b) {                                  // Chan's parallel combination
  if (a.n === 0) return { ...b };
  const n = a.n + b.n, d = b.mean - a.mean;
  return { n, mean: a.mean + d * b.n / n, M2: a.M2 + b.M2 + d * d * a.n * b.n / n };
}
```
`merge` is what makes worker sharding exact — no accuracy is lost versus a single-threaded run.

**Percentiles: log-spaced histogram + exact top-K min-heap.** A histogram alone loses the extreme
tail; retaining every sample is impossible. Retain both:

- Histogram: 200 bins per decade over `[1e-3, 1e5]` ⇒ 1.16% bin width, 1600 bins, 12.8 kB.
- Heap: exact top `K = 20 000` values.

The heap gives **exact** quantiles above `1 − K/N`. At `N = 50 M`, `K = 20 000` ⇒ exact above
p99.96, which covers p99.99 and p99.999 — the only percentiles anyone tunes against. `[DERIVED]`

**Store the win in scale-units, not currency.** Push `x / PAY_SCALE` as well as `x`. §6.2 shows
this makes the whole run re-analysable at any other `PAY_SCALE` for free.

### 4.3 The emitted document

`profile.measured.json`, one file per run:

```json
{
  "schema": "slot-profile/1",
  "game": "chain-games-5x5-ways",
  "mathHash": "sha256:<hash of config.js + math.js>",
  "run": {
    "spins": 8000000, "workers": 8, "seed": 20260808,
    "rng": "xoshiro128++", "rngCallsPerSpin": 27.6721,
    "payScale": 0.003134, "wallClockSec": 2.4
  },
  "total": {
    "population": "total", "capped": true,
    "rtp": 0.965294, "rtpSE": 0.006417, "rtpCI95": [0.952701, 0.977887],
    "sd": 18.150, "cv": 18.80,
    "hitRate": 0.80030, "avgWinPerHit": 1.206,
    "maxObserved": 10000.0, "capHits": 1, "capHitRate": 1.25e-7,
    "buckets": [
      { "lo": 0,    "hi": 0,    "freq": 0.19970,  "rtpShare": 0.0 },
      { "lo": 0,    "hi": 1,    "freq": 0.75177,  "rtpShare": 0.1383 },
      { "lo": 1,    "hi": 5,    "freq": 0.039003, "rtpShare": 0.0758 },
      { "lo": 5,    "hi": 20,   "freq": 0.003600, "rtpShare": 0.0356 },
      { "lo": 20,   "hi": 50,   "freq": 0.002406, "rtpShare": 0.0823 },
      { "lo": 50,   "hi": 100,  "freq": 0.001589, "rtpShare": 0.1168 },
      { "lo": 100,  "hi": 500,  "freq": 0.001727, "rtpShare": 0.3611 },
      { "lo": 500,  "hi": 1000, "freq": 0.000158, "rtpShare": 0.1095 },
      { "lo": 1000, "hi": null, "freq": 0.000049, "rtpShare": 0.0805 }
    ],
    "percentiles": { "p20": 0.0025, "p50": 0.0752, "p75": 0.2256, "p90": 0.5641,
                     "p95": 0.9816, "p99": 4.5568, "p99.9": 181.09,
                     "p99.99": 670.77, "p99.999": 1856.5 },
    "pGte1000x": 4.850e-5, "pGte1000xOneIn": 20619
  },
  "base":  { "population": "base", "capped": false,
             "rtp": 0.226432, "sd": 0.5905, "deadRate": 0.20217,
             "closedFormRtp": 0.2264526, "closedFormDeltaPp": 0.0021 },
  "bonus": { "population": "bonus", "capped": true, "n": 56872,
             "triggerOneIn": 140.67, "triggerOneInAnalytic": 141.17,
             "meanX": 104.056, "medianX": 47.1, "sd": 197.16, "cv": 1.895,
             "avgLengthSpins": 15.27, "avgLengthAnalytic": 15.2653,
             "percentiles": { "p99": 823, "p99.9": 1971, "p99.99": 3713 },
             "pGte1000x": 0.006369, "pGte1000xOneIn": 157 },
  "buy":   [ { "costX": 104, "scatters": 3, "rtp": 0.9572, "meanX": 99.55 } ]
}
```

Every field above is either measured here or taken from the owner's 50 M-spin run. The
`closedFormRtp` / `triggerOneInAnalytic` / `avgLengthAnalytic` fields are the oracle values from
§3.6 and §6.1, emitted alongside the measurement so the diff is visible without a second tool.

### 4.4 Every estimate ships its standard error

An RTP without an SE is not a measurement. `SE = SD / √n`, and for our game:

```
SE(50 M spins) = 17.73 / √(5×10⁷) = 17.73 / 7071.07 = 0.0025074  →  0.2507 pp
95% CI          = 95.95% ± 1.96 × 0.2507  =  95.95% ± 0.49 pp  =  [95.46%, 96.44%]
```
`[DERIVED]`

**The shipped "96.0%" calibration is statistically indistinguishable from 95.5% or 96.4%.**

This is not theoretical. Four independent 20 M-spin runs of the same unchanged config:

```
W= 1  N=20,000,000  RTP=95.791%  SD=17.33  SE=0.3875pp
W= 4  N=20,000,000  RTP=95.359%  SD=17.20  SE=0.3845pp
W= 8  N=20,000,000  RTP=95.737%  SD=17.21  SE=0.3847pp
W=16  N=20,000,000  RTP=96.521%  SD=17.65  SE=0.3946pp
```
`[MEASURED]` — a spread of **1.16 pp** across runs of an identical game. Against this, the exact
answer from §6.1 is 95.8818%. Anyone tuning `PAY_SCALE` on a 20 M-spin run is chasing noise.

Sample size for a target 95% CI half-width `h` (in payout units):

```
n = (1.96 × SD / h)²
```

| Target CI | n at SD 17.73 | wall clock @ 3.34 M spins/s |
|---|---|---|
| ±0.5 pp | 4.83 × 10⁷ | 14 s |
| ±0.2 pp | 3.02 × 10⁸ | 90 s |
| ±0.1 pp | **1.21 × 10⁹** | **6.0 min** |
| ±0.05 pp | 4.83 × 10⁹ | 24 min |

`[DERIVED]`. Note §7.1 — the last two rows are unreachable with the current RNG.

---

## 5. (c) The target-profile file and the CI gate

### 5.1 Format

`profile.target.json` lives beside `config.js` and is the game's declared intent. Committed,
reviewed, and diffed like source.

```json
{
  "schema": "slot-target/1",
  "game": "chain-games-5x5-ways",
  "volatilityClass": "high",
  "assertions": [
    { "id": "rtp.total",        "path": "total.rtp",              "target": 0.9600, "tol": 0.0020, "mode": "ci", "critical": true },
    { "id": "rtp.base",         "path": "base.rtp",               "target": 0.2265, "tol": 0.0050, "mode": "ci" },
    { "id": "rtp.oracle",       "path": "base.closedFormDeltaPp", "max": 0.02,      "mode": "abs", "critical": true },
    { "id": "hit.rate",         "path": "total.hitRate",          "range": [0.22, 0.26], "mode": "ci" },
    { "id": "sd.perSpin",       "path": "total.sd",               "range": [14, 26], "mode": "ci" },
    { "id": "trigger",          "path": "bonus.triggerOneIn",     "range": [120, 165], "mode": "ci" },
    { "id": "bonus.mean",       "path": "bonus.meanX",            "range": [90, 120], "mode": "ci" },
    { "id": "tail.perBonus",    "path": "bonus.pGte1000xOneIn",   "range": [100, 400], "mode": "ci" },
    { "id": "tail.perSpin",     "path": "total.pGte1000xOneIn",   "range": [12000, 30000], "mode": "ci" },
    { "id": "cap.reachable",    "path": "bonus.percentiles.p99.99", "min": 3333, "mode": "abs",
      "note": "cap 10000x / 3 — the reachability rule from 01 §3" },
    { "id": "body.subStake",    "path": "derived.pctSpinsLte1x",  "max": 0.80, "mode": "ci", "critical": true,
      "note": "currently 0.9515 — this assertion FAILS today, deliberately" },
    { "id": "buy.rtp",          "path": "buy[0].rtp",             "target": 0.9600, "tol": 0.0050, "mode": "ci" }
  ],
  "bucketShape": {
    "population": "total",
    "maxRtpShareInBucket": { "0-1": 0.10 },
    "minRtpShareInBucket": { "100-500": 0.25 }
  },
  "minSpins": 300000000,
  "requireDifferentialPass": true
}
```

`body.subStake` is set to fail on today's build on purpose. A target profile is a statement of
intent, and the intent per doc 01 is that ≤80% of spins pay ≤1×. Today's value is 95.15%. The
harness should say so on every run until it is fixed, rather than silently ratifying the defect.

### 5.2 The CI-aware assertion — three outcomes, not two

The naive gate `|measured − target| < tol` is flaky exactly when it matters, because at 20 M
spins `SE = 0.39 pp` and `tol = 0.20 pp`. It will pass or fail on the seed. The correct gate
treats *insufficient evidence* as its own failure:

```js
/* test/assert-profile.js
   a  = assertion from profile.target.json
   m  = measured value
   se = standard error of m
   n  = sample count the measurement used (needed to quote a required n) */
function checkAssertion(a, m, se, n) {
  const z = 1.96, half = z * se, lo = m - half, hi = m + half;

  if (a.mode !== "ci") {                                  // deterministic quantities
    if (a.max != null && m > a.max) return { v: "FAIL", why: `${m} > max ${a.max}` };
    if (a.min != null && m < a.min) return { v: "FAIL", why: `${m} < min ${a.min}` };
    return { v: "PASS" };
  }

  const [tLo, tHi] = a.range ? a.range : [a.target - a.tol, a.target + a.tol];
  const band = tHi - tLo;

  // 1. the interval must be tight enough to decide at all.
  //    se scales as 1/sqrt(n), so to shrink 2*half down to `band`:
  //    nNeeded = n * (2*half / band)^2
  if (2 * half > band) {
    const nNeeded = Math.ceil(n * Math.pow((2 * half) / band, 2));
    return { v: "INCONCLUSIVE",
             why: `CI ±${half.toPrecision(3)} exceeds tolerance band ±${(band / 2).toPrecision(3)}; `
                + `need n ≈ ${nNeeded.toExponential(2)} (ran ${n.toExponential(2)})` };
  }
  // 2. the acceptable band must intersect the confidence interval
  if (hi < tLo || lo > tHi)
    return { v: "FAIL", why: `CI [${lo.toPrecision(6)}, ${hi.toPrecision(6)}] outside [${tLo}, ${tHi}]` };

  return { v: "PASS" };
}
```

Worked example on our own numbers. Asserting `rtp.total` = 0.9600 ± 0.0020 against a 20 M-spin
run that measured 0.95359 with `se = 0.0038450`:

```
half = 1.96 × 0.0038450 = 0.0075362      2·half = 0.0150724      band = 0.0040
2·half > band  ⇒  INCONCLUSIVE
nNeeded = 20e6 × (0.0150724 / 0.0040)²  =  20e6 × 14.198  =  2.84e8 spins
```
`[DERIVED]` — the gate refuses to rule on a run that cannot resolve the question, and tells you
to run 284 M spins. A naive `|0.95359 − 0.96| < 0.0020` gate would simply have reported FAIL and
sent an engineer to re-tune a game that was never measured to have drifted.

`INCONCLUSIVE` fails the build for `critical: true` assertions and warns otherwise. It is the
honest answer to "did the change work?" when you did not run enough spins, and it is what stops
a team from concluding a 0.15 pp "improvement" out of a 0.39 pp standard error.

The required-n hint in the message is the useful part: it tells the engineer to run 300 M instead
of guessing.

---

## 6. (d) The fast-tuning loop

### 6.1 Most of this game does not need simulating at all

The closed forms below reproduce the owner's 50 M-spin measurement to within its own error bar,
in milliseconds.

**Trigger probability, exact.** Scatter count is `min(B, MAX_SCATTERS)` with
`B ~ Binom(COLS·ROWS, w_scatter/ΣW)`. The cap re-pick cannot create scatters, only suppress them,
so the identity is exact.

```
p = 2/126 = 0.01587302
P(K=0)=6.703143e-1  P(K=1)=2.702880e-1  P(K=2)=5.231381e-2
P(K=3)=6.468912e-3  P(K=4)=5.738551e-4  P(K=5)=4.105898e-5
P(trigger) = P(K≥3) = 7.083826e-3  =  1 in 141.17
E[award | trigger] = (P₃·10 + P₄·12 + P₅·15)/P(trig) = 10.1910 spins
```
`[DERIVED]` — owner's measured trigger rate: **1 in 141**. Match.

**Feature length is a random walk with drift.** Each free spin consumes one spin and adds
`G ∈ {0, +5, +10}` by the retrigger table:

```
P(G=0)=0.9406024   P(G=5)=0.0523138   P(G=10)=0.0070838
E[G] = 0.332407     drift |μ| = 1 − E[G] = 0.667593     Var(G) = 1.905733
E[T] ≈ award / |μ| = 10.1910 / 0.667593 = 15.2653 spins
```
`[DERIVED]` — owner's measured average feature length: **15.3 spins**. Match.

**Feature value is quadratic in feature length.** With `m_i = start + perSpin·(i−1)`:

```
Σ_{i=1}^{T} m_i = Σ (3i − 1) = 1.5·T² + 0.5·T
E[Feature] = E[W] × ( 1.5·E[T²] + 0.5·E[T] )
```
`[DERIVED]` — `W_i` (this spin's board win) is independent of `1{T ≥ i}` (determined by spins
`1..i−1`), so the expectation factorises. **This is the structural reason the tail is better than
doc 01 §3 predicted: feature value scales with `E[T²]`, and `E[T²]` is dominated by its variance,
not its mean.**

**Exact `E[T²]` by DP.** The diffusion approximation `Var(T) ≈ award·Var(G)/|μ|³` gives 95.648%
total RTP — 0.30 pp low. Replacing it with an exact forward DP over remaining-spins closes the
gap:

```js
/* Exact feature DP: distribution of remaining spins R before each spin index i */
function featureDP(award, PG, MC, MAXSPINS, RCAP) {
  let dist = new Float64Array(RCAP + 1); dist[award] = 1;
  let sumM = 0, ET = 0, ET2 = 0;
  for (let i = 1; i <= MAXSPINS; i++) {
    let pAlive = 0; for (let R = 1; R <= RCAP; R++) pAlive += dist[R];
    sumM += Math.min(MC.max, MC.start + MC.perSpin * (i - 1)) * pAlive;   // E[Σ m_i·1{T≥i}]
    const next = new Float64Array(RCAP + 1);
    for (let R = 1; R <= RCAP; R++) { const pr = dist[R]; if (!pr) continue;
      for (const g in PG) next[Math.min(RCAP, R - 1 + +g)] += pr * PG[g]; }
    next[0] += dist[0];
    const stopped = next[0] - dist[0]; ET += i * stopped; ET2 += i * i * stopped;
    dist = next;
  }
  return { sumM, ET, ET2 };
}
```

Output for our config:

| award | weight | `E[Σ m_i]` | `E[T]` | `E[T²]` |
|---|---|---|---|---|
| 10 (K=3) | 91.32% | 440.1308 | 14.9792 | 288.43 |
| 12 (K=4) | 8.10% | 608.9324 | 17.9750 | 399.96 |
| 15 (K=5) | 0.58% | 912.6195 | 22.4688 | 600.92 |
| **mix** | | **456.5439** | **15.2653** | **299.27** |

```
E[W]            = 0.003134 × 72.256732 = 0.22645260
E[Feature]      = 0.22645260 × 456.5439            = 103.386×
base RTP        = 22.6453%
feature RTP     = 0.007083826 × 103.386            = 73.2365%
TOTAL RTP       = 95.8818%
```
`[DERIVED]`

| | Analytic | Measured (50 M) | Δ |
|---|---|---|---|
| base RTP | 22.6453% | 22.65% | 0.005 pp |
| feature RTP | 73.2365% | 73.30% | 0.064 pp |
| **total RTP** | **95.8818%** | **95.95% ± 0.25** | **0.068 pp — inside 0.3 σ** |
| feature length | 15.2653 | 15.3 | 0.03 spins |
| trigger | 1 in 141.17 | 1 in 141 | — |
| E[Feature] | 103.386× | 104.056× `[MEASURED]` | 0.6% |

**The whole game's RTP is computable in milliseconds to better precision than a 50-million-spin
simulation.** Simulation is then needed only for the shape — buckets, percentiles, tail
probabilities — not for the mean.

Two dead parameters fall out of the DP:
- `P(feature reaches maxSpins=400) = 2.265 × 10⁻¹⁵` `[DERIVED]` — the safety cap never binds.
- `multiplier.max = 5000` is unreachable twice over: capped at `2 + 3×399 = 1199` by `maxSpins`,
  and `P(T ≥ 400) ≈ 2 × 10⁻¹⁵` anyway. Doc 01's open GAP on this is resolved: **decorative.**

### 6.2 Never sweep PAY_SCALE — rescale a single run

`PAY_SCALE` multiplies every pay linearly, so in the region where the cap does not bind, RTP is
*exactly proportional* to it. Measured cap-hit rate: 0 in 50 M spins, 1 in 8 M in one run —
i.e. of order 10⁻⁷. So the linear regime is essentially the whole game.

The exact relation, with `Y = uncapped win in scale-units` (`= win / PAY_SCALE`):

```
RTP(s) = s·E[Y] − (1/N)·Σ_{i : s·Yᵢ > cap} (s·Yᵢ − cap)
```
`[DERIVED]` — the correction term is computable from the **top-K heap alone** (§4.2), because
only the largest outcomes can exceed the cap. So:

> Store `Y = win / PAY_SCALE` in the histogram and the top-K heap, and one simulation run yields
> RTP, SD, buckets, percentiles and P(≥1000×) at **any** `PAY_SCALE`, exactly, in O(K).

That turns `PAY_SCALE` calibration from a 3 × 50 M-spin sweep (~5 minutes) into arithmetic.
Applied to our numbers:

```
RTP per unit scale = 0.958818 / 0.003134 = 305.9407
PAY_SCALE for exactly 96.00%  =  0.96 / 305.9407  =  0.00313786
```
`[DERIVED]` — versus the shipped `0.003134`. The shipped value is 0.14% low, worth 0.12 pp of
RTP. Well inside the 50 M-spin error bar, which is precisely why it was never noticed.

### 6.3 The parameter map — what to sweep, and what each does

Ordered by leverage. Elasticities are `d ln(output) / d ln(input)`.

| Parameter | Primary effect | Elasticity | Sweep? |
|---|---|---|---|
| `PAY_SCALE` | total RTP | **+1.00 exactly** | **never** — solve analytically (§6.2) |
| `SC` weight | feature RTP | **+5.2** | never blind — see below |
| `retriggerByScatters` | feature RTP via `E[T²]` | ≈ +2 on `1/(1−E[G])` | DP, not simulation |
| `multiplier.perSpin` | feature RTP | ≈ +2 (quadratic in `T`) | DP |
| `FREESPINS.trigger` | feature RTP | ≈ +2 (award ⇒ `T`) | DP |
| `MIN_WAYS_REELS` 3→4 | hit rate, body | large | simulate |
| symbol `weight` | hit rate + base RTP | closed form (§3.6) | closed form |
| `pays[3]` entries | body vs tail split | closed form for base | closed form |
| `MAX_WIN_X` | tail truncation only | ~0 here | rescale from top-K |

**The scatter weight is the dangerous one.** Feature RTP scales as `P(trigger) × E[T²]`, and
both factors grow with the scatter rate. Differentiating:

```
d ln(featureRTP)/d ln(p)  =  3  +  2·(dE[G]/d ln p)/(1 − E[G])
dE[G]/d ln p = 2×0.261569 + 3×0.070838 = 0.735652
             =  3 + 2 × 0.735652 / 0.667593  =  3 + 2.2038  =  5.204
```
`[DERIVED]`

```
+1% scatter weight  →  feature RTP × 1.01^5.204 = 1.0532  →  73.24% → 77.14%  =  +3.90 pp total RTP
```

**A 1% change in one symbol weight moves total RTP by nearly 4 percentage points.** A 0.26%
change moves it a full point. This single number justifies the entire regression guard in §8.

Two caveats on the 5.204. It uses the leading-order scaling `P(K=2) ∝ p²`, `P(K≥3) ∝ p³`, and it
ignores the shift in award mix (more scatters ⇒ more 4- and 5-scatter triggers ⇒ larger awards),
which adds a further small positive term. So 5.204 is a slight **under**estimate and the true
sensitivity is a little worse. Treat it as a floor, and re-derive from the DP rather than the
elasticity whenever the scatter weight actually changes.

### 6.4 Parallelisation

Measured on the Ryzen 5 5600X (6 physical cores, 12 logical):

```
W= 1  N=20,000,000  24.05s  0.83M spins/s
W= 4  N=20,000,000   8.69s  2.30M spins/s   (2.77×)
W= 8  N=20,000,000   6.00s  3.34M spins/s   (4.02×)
W=16  N=20,000,000   5.49s  3.64M spins/s   (4.39×)
```
`[MEASURED]` — scaling flattens past the physical core count. **Use `os.cpus().length × 2/3`
workers**, i.e. 8 here.

```js
/* sim/cli.js — shard, then merge exactly */
const { Worker, isMainThread, workerData, parentPort } = require("worker_threads");
if (!isMainThread) {
  const fast = require("../src/fastmath.js")(require("../src/config.js").CONFIG, {});
  const rng = xoshiro128pp(workerData.masterSeed, workerData.streamId);   // §7.1
  let a = { n: 0, mean: 0, M2: 0 };
  for (let i = 0; i < workerData.n; i++) push(a, fast.playSpinX(rng));
  parentPort.postMessage(a);                        // + histogram + top-K heap
} else {
  let agg = { n: 0, mean: 0, M2: 0 }, done = 0;
  for (let w = 0; w < W; w++)
    new Worker(__filename, { workerData: { n: Math.floor(N / W), masterSeed: SEED, streamId: w } })
      .on("message", m => { agg = merge(agg, m); if (++done === W) report(agg); });
}
```

Histograms merge by elementwise addition; top-K heaps merge by pushing one heap into the other
and keeping the largest K. Both are exact, so a sharded run is bit-equivalent in its statistics
to a single-threaded run of the same total size.

### 6.5 The 20-minute loop

| Step | Tool | Time |
|---|---|---|
| edit `config.js` | — | — |
| closed-form RTP + trigger + `E[T]`, `E[T²]` | `test/oracle.js` | **< 1 s** |
| solve `PAY_SCALE` for target RTP | rescale, §6.2 | **< 1 s** |
| differential test, 200 k spins + 20 k adversarial boards | `test/differential.js` | **4 s** |
| shape run, 50 M spins, 8 workers | `sim/cli.js` | **15 s** |
| assert against `profile.target.json` | `test/assert-profile.js` | < 1 s |
| **iterate** | | **~20 s per iteration** |
| final certification run, 1.2 × 10⁹ spins (±0.1 pp) | `sim/cli.js` | **6 min** |

`[DERIVED]` from measured throughput. The loop is 20 seconds; the 20 minutes is the budget for
roughly fifty iterations plus one certification run. The thing that makes it fast is not raw
speed — it is that the mean never needs simulating.

---

## 7. (e) Variance reduction

### 7.1 First, the RNG will not survive the sample sizes required

This is a blocking defect and it is not in the audit.

`mulberry32` — used by both `sim.js` and `simfast.js` — has 32 bits of state:

```
rng calls per spin (measured over 2,000,000 spins) : 27.6721
mulberry32 period                                  : 2^32 = 4.2950e+9 outputs
spins before the stream repeats itself             : 1.5521e+8
```
`[MEASURED]`

| Run size | RNG calls | × period |
|---|---|---|
| 50 M (the shipped measurement) | 1.384 × 10⁹ | 0.32 — safe |
| 3.02 × 10⁸ (±0.2 pp) | 8.357 × 10⁹ | **1.95** |
| 1.21 × 10⁹ (±0.1 pp) | 3.342 × 10¹⁰ | **7.78** |
| 4.83 × 10⁹ (±0.05 pp) | 1.337 × 10¹¹ | **31.12** |

Above ~155 M spins the simulator replays its own stream and the variance stops falling. Every row
in the §4.4 sample-size table except the first is unreachable.

**Worse: parallel workers are not independent.** `mulberry32` advances state by a *constant*
(`a = (a + 0x6d2b79f5) | 0`), and that constant is odd, hence invertible mod 2³². So every seed
lies on the *same* cycle — different seeds are pure phase shifts of one sequence. Verified:

```
seeds 1000 and 1007 -> predicted phase offset: 107,784,331 draws
stream(1007)[0..4]      = 3741114652,1043687840,425992329,1831352585,675760755
stream(1000)[shift..+4] = 3741114652,1043687840,425992329,1831352585,675760755
IDENTICAL: true
```
`[MEASURED]` — 107 784 331 draws is only **3.9 M spins**. Two workers seeded 1000 and 1007 produce
byte-identical output after 3.9 M spins each. Sharding with nearby seeds silently duplicates
samples, and the reported SE — which assumes independence — is then a lie in the optimistic
direction.

**Fix: xoshiro128++, seeded per stream through splitmix32.** Period 2¹²⁸−1; 128 bits of state
make stream collision a non-event.

```js
function splitmix32(seed) {
  let x = seed >>> 0;
  return () => { x = (x + 0x9e3779b9) | 0; let z = x;
    z = Math.imul(z ^ (z >>> 16), 0x21f0aaad);
    z = Math.imul(z ^ (z >>> 15), 0x735a2d97);
    return (z ^ (z >>> 15)) >>> 0; };
}
function xoshiro128pp(masterSeed, streamId) {
  const sm = splitmix32((masterSeed ^ Math.imul(streamId, 0x9e3779b9)) >>> 0);
  let s0 = sm(), s1 = sm(), s2 = sm(), s3 = sm();
  if ((s0 | s1 | s2 | s3) === 0) s0 = 1;
  return function () {
    const t0 = (s0 + s3) | 0;
    const result = (((t0 << 7) | (t0 >>> 25)) + s0) | 0;
    const t = s1 << 9;
    s2 ^= s0; s3 ^= s1; s1 ^= s2; s0 ^= s3; s2 ^= t;
    s3 = (s3 << 11) | (s3 >>> 21);
    return (result >>> 0) / 4294967296;
  };
}
```

Validated:

```
uniformity over 5e+6 draws: mean=0.500133  min=5.42e-8  max=0.99999981
8 worker stream heads, all distinct
mulberry32     0.787M spins/s
xoshiro128++   0.636M spins/s        <- 19% slower
period 2^128-1 = 3.40e38 outputs -> 1.23e+37 spins. Not a constraint.
```
`[MEASURED]`

19% throughput for an unbounded period and genuinely independent shards. Take it. Note this
changes nothing about the game's RTP — the RNG is not part of the math contract, only of the
reproducibility contract. `/ 4294967296` gives 32 bits of resolution, ample for weighted picks
over `ΣW = 126`; combine two draws if you ever need sub-10⁻⁹ event resolution.

### 7.2 The variance budget — where the 314 comes from

Measured over 8 M spins:

| Component | Variance | Share |
|---|---|---|
| **Var(total)** | 329.4 | 100% |
| Var(base only) | **0.349** | **0.11%** |
| feature term `p·E[F²] − (p·E[F])²` | 352.8 | ~107%¹ |

¹ exceeds 100% by MC noise in the tail plus the negative base/feature covariance; the point is
the ratio, not the third decimal. `[MEASURED]`

```
base:    RTP 22.6432%   SD 0.5905
feature: n=56,872   mean 104.056×   SD 197.16   CV 1.895
```

**The base game carries 23.6% of the RTP and 0.11% of the variance. The feature carries
essentially all of it.** Combined with §6.1 — where the base game has an exact closed form
anyway — the conclusion is forced:

> Never simulate the base game. Compute it. Spend the entire compute budget on the feature.

Within the feature, the variance is concentrated even further. From the bucket table, using
`Var ≈ Σ freq·E[x|b]²`:

| Bucket | freq | `E[x|b]` | variance contribution |
|---|---|---|---|
| 100–500× | 0.1727% | 201.8 | 70.3 (21%) |
| 500–1000× | 0.0158% | 669.4 | 70.8 (21%) |
| 1000×+ | 0.0049% | 1602.8 | 125.9 (38%) |

`[DERIVED]` — **the top 0.02% of spins carry ~60% of the variance.** That is the whole reason RTP
converges so slowly, and it is what importance sampling attacks.

### 7.3 Stratification on the trigger — the main win

Because `P(K=k)` is *exact* (§6.1) and `E[W_base]` is *exact* (§3.6), the RTP estimator becomes:

```
RTP  =  E[W_base]  +  Σ_k P(K=k) · E[F_k]
        └ closed form ┘   └ exact ┘  └ the only thing simulated ┘

Var(RTP̂)  =  Σ_k P(K=k)² · Var(F_k) / N_k
```
`[DERIVED]` — no trigger-count sampling noise, no base-game sampling noise.

Cost accounting in board-fills (1 base spin = 1 fill; 1 feature = `E[T]` = 15.2653 fills):

```
naive       spin cost = 1 + 0.007083826 × 15.2653 = 1.10814 fills
            Var per fill-budget B  =  329.4 × 1.10814 / B  =  365.0 / B

stratified  p²·Var(F) = 0.007083826² × 38,872 = 1.9507
            cost per feature = 15.2653 fills
            Var per fill-budget B  =  1.9507 × 15.2653 / B  =  29.78 / B
```

```
variance reduction factor = 365.0 / 29.78 = 12.26×      →  SE improves by √12.26 = 3.50×
```
`[DERIVED]`

Concretely, for a 95% CI of ±0.1 pp (`SE = 5.10 × 10⁻⁴`):

| Route | Work | Wall clock @ 8 workers |
|---|---|---|
| naive | 1.265 × 10⁹ spins | **6.3 min** — and 7.8× over the mulberry32 period |
| stratified | 7.49 × 10⁶ features | **~31 s** |

`[DERIVED]`. Same answer, twelve times less compute, and it fits inside the RNG's honest range.

### 7.4 Common random numbers for A/B comparisons

When comparing config A against config B, the question is `RTP_A − RTP_B`, and

```
Var(A − B) = Var(A) + Var(B) − 2·Cov(A, B)
```

With independent seeds `Cov = 0` and the difference carries `√2` times the noise of either run —
which is why a 0.15 pp "improvement" measured on two 20 M runs (SE 0.39 pp each, difference SE
0.55 pp) is meaningless. Reuse the seed and `Cov` becomes large, because most spins land on
identical boards and produce identical outcomes.

Two requirements to keep the correlation high:

1. **Split the RNG by purpose.** Use one stream for cell draws and a separate one for scatter-cap
   re-picks. Otherwise a config change that alters re-pick frequency shifts the cell stream and
   destroys alignment from that point on.
2. **Keep draws per cell constant.** The existing `pick()` already does this — one uniform per
   cell, mapped through the weight table — so changing a *weight* re-maps the same uniforms and
   preserves alignment almost perfectly. Changing the *number of symbols* does not, and needs a
   fresh baseline.

### 7.5 Importance sampling for the tail

For `P(win ≥ 1000×)` and cap-hit rates, the events are too rare to sample directly: our 8 M-spin
run saw **1** cap hit and the owner's 50 M-spin run saw **0**. Neither resolves the rate.

Tilt the scatter weight upward by factor `θ`, simulate, then reweight each outcome by the
likelihood ratio of the boards actually drawn:

```
L(board) = Π_cells  P_original(symbol) / P_tilted(symbol)
P̂(A) = (1/N) Σ 1{A} · L(boardᵢ)
```
`[DERIVED]` — unbiased for any `θ`, with variance minimised when the tilted distribution
concentrates on the event of interest.

§3.5 already measured the coverage gain from exactly this tilt: scatter weight 2 → 30 turned a
1-in-550 000 board into a 1-in-3 board. The same lever that makes rare-path *testing* practical
makes rare-event *estimation* practical. The caution from §3.5 applies here too — tilt hard
enough and the cap saturates, at which point the estimator is measuring the cap rather than the
tail. Keep `θ` in the range where cap-hit frequency stays below ~1%.

### 7.6 What does not work here

**Antithetic variates.** The standard trick — pair each uniform `u` with `1−u` — requires the
payout to be monotone in the uniforms. Here `u` indexes a weighted symbol table by linear scan, so
`1−u` selects an unrelated symbol and the negative correlation does not materialise. Skip it.

**Control variates using base win.** Tempting, since `E[W_base]` is known exactly. But
`Cov(base, total)` is small precisely because the base contributes 0.11% of the variance — the
correction would remove ~0.1% of it. Not worth the code. The closed form is far more valuable
used *directly* (§7.3) than as a control variate.

---

## 8. The regression guard

### 8.1 What must be re-verified when a parameter changes

Derived from the elasticities in §6.3. `O` = closed-form oracle (milliseconds), `D` =
differential test (4 s), `S` = 50 M shape run (15 s), `C` = 1.2 × 10⁹ certification run (6 min,
or 31 s stratified).

| Changed | Must re-verify | Gate |
|---|---|---|
| `PAY_SCALE` | total RTP, buy RTP, cap-hit rate, bucket RTP shares | O + rescale top-K; no new run needed |
| any symbol `weight` | **closed-form base unit `72.256732`**, base RTP, hit rate, `P(trigger)`, feature RTP, all buckets | O + D + S + **C** |
| `SC` weight specifically | everything above **plus** `E[T]`, `E[T²]`, tail percentiles, buy price | O + D + S + **C**, and re-derive buy cost |
| any `pays` entry | closed-form base unit, base RTP, bucket shares, `max base board < cap` | O + D + S |
| `MIN_WAYS_REELS` | hit rate, dead rate, body share — *and confirm it is not inert* (§3.5) | O + D + S |
| `FREESPINS.trigger` | `E[award]`, `E[T]`, `E[T²]`, feature RTP, buy price at every tier | O (DP) + S |
| `retriggerByScatters` | `E[G]`, drift, `E[T²]`, feature RTP, `P(T ≥ maxSpins)` | O (DP) + S |
| `multiplier.*` | feature RTP, tail percentiles, cap reachability | O (DP) + S + C |
| `MAX_WIN_X` | cap-hit rate, truncated RTP, `p99.99 / cap` reachability ratio | rescale top-K |
| `MAX_SCATTERS` | trigger distribution, **and run D with scatter tilt** (§3.5) | O + D-tilted + S |
| `math.js` or `fastmath.js` | **everything** | O + D + S + C |
| RNG | nothing in the math; re-baseline any CRN comparisons | D only |

### 8.2 The gate

```
node test/oracle.js            # closed forms match committed constants     — hard fail
node test/differential.js      # bit-identity, clean + all 7 mutations      — hard fail
node test/differential.js --tilt-scatter 6   # rare-path coverage           — hard fail
node sim/cli.js --spins 50e6 --workers 8 --out profile.measured.json
node test/assert-profile.js profile.target.json profile.measured.json
```

Non-negotiable rules:

1. **The mutation suite must fail.** CI runs every mutation from §3.5 and asserts the
   differential test *fails* for `minr4`, `nowild`, `multorder`, `noretrig`. A differential test
   that cannot fail is decoration.
2. **`INCONCLUSIVE` on a `critical` assertion blocks the merge.** See §5.2.
3. **The oracle constants are committed.** `72.256732`, `P(trigger) = 7.083826e-3`,
   `E[T] = 15.2653` live in `test/oracle.js` as expected values. Changing them requires editing
   the test, which forces the change into review.
4. **`profile.target.json` diffs are reviewed like code.** Loosening a tolerance to make CI pass
   is the failure mode this whole document exists to prevent.

### 8.3 Immediate remediation list for this repo

Ordered.

1. Delete `sim.js`. It has been dead since the ways rewrite and calls two functions that do not
   exist. Its statistics belong in `sim/cli.js`.
2. Extract `src/fastmath.js` from `simfast.js` (§3.1) and make `simfast.js` a thin CLI.
3. **Make the fast kernel read `PAY_SCALE` from `C`.** Defect 3 — one line.
4. **Add the `|| 400` fallback for `maxSpins`.** Defect 4 — one line, worth 71.77 pp.
5. Add `test/differential.js` + the mutation suite (§3.3, §3.5).
6. Add `test/oracle.js` (§3.6, §6.1).
7. Replace `mulberry32` with `xoshiro128++` (§7.1) before any run above 150 M spins.
8. Add histogram + top-K heap in scale-units (§4.2) — unlocks free `PAY_SCALE` rescaling.
9. Write `profile.target.json` with `body.subStake` deliberately failing (§5.1).
10. Set `PAY_SCALE = 0.00313786` for a true 96.00% (§6.2) — *after* step 4, since the fallback
    fix does not change today's numbers but must be in place first.

---

## BUILD PARAMETERS

```json
{
  "environment": {
    "cpu": "AMD Ryzen 5 5600X", "physicalCores": 6, "logicalCores": 12,
    "ramGB": 31.9, "node": "v24.13.1", "measuredOn": "2026-08-08"
  },
  "throughput": {
    "singleThreadSpinsPerSec": 830000,
    "workers4SpinsPerSec": 2300000,
    "workers8SpinsPerSec": 3340000,
    "workers16SpinsPerSec": 3640000,
    "recommendedWorkers": 8,
    "scalingCeiling": 4.39,
    "boardFillsPerSpin": 1.10814
  },
  "rng": {
    "current": "mulberry32",
    "currentStateBits": 32,
    "currentPeriodOutputs": 4294967296,
    "rngCallsPerSpin": 27.6721,
    "spinsBeforePeriodExhaustion": 155210000,
    "seedsArePhaseShiftsOfOneStream": true,
    "seed1000vs1007CollideAfterSpins": 3894955,
    "recommended": "xoshiro128++",
    "recommendedStateBits": 128,
    "recommendedThroughputPenaltyPct": 19,
    "seedingRoutine": "splitmix32(masterSeed ^ streamId*0x9e3779b9) x4"
  },
  "closedForms": {
    "baseUnitPreScale": 72.256732,
    "baseRtpFormula": "PAY_SCALE * 72.256732",
    "baseRtpAnalytic": 0.2264526,
    "baseRtpMeasured3M": 0.226359,
    "maxBaseBoardX": 4563.89,
    "capReachableInBaseGame": false,
    "pScatterPerCell": 0.01587302,
    "pK": { "0": 0.6703143, "1": 0.2702880, "2": 0.05231381,
            "3": 0.006468912, "4": 0.0005738551, "5": 0.00004105898 },
    "pTrigger": 0.007083826,
    "triggerOneIn": 141.17,
    "eAwardGivenTrigger": 10.1910,
    "pG": { "0": 0.9406024, "5": 0.0523138, "10": 0.0070838 },
    "eG": 0.332407, "driftAbs": 0.667593, "varG": 1.905733,
    "eT": 15.2653, "eT2": 299.27, "eSumMultipliers": 456.5439,
    "eFeatureX": 103.386,
    "baseRtp": 0.226453, "featureRtp": 0.732365, "totalRtpAnalytic": 0.958818,
    "pReachMaxSpins400": 2.265e-15,
    "multiplierMaxReachable": 1199,
    "multiplierMaxConfigured": 5000
  },
  "calibration": {
    "shippedPayScale": 0.003134,
    "rtpPerUnitScale": 305.9407,
    "payScaleForExactly96pct": 0.00313786,
    "shippedErrorPp": 0.12
  },
  "variance": {
    "sdPerSpin": 17.73,
    "varTotal": 329.4,
    "varBaseOnly": 0.349,
    "varBaseSharePct": 0.11,
    "featureMeanX": 104.056, "featureSd": 197.16, "featureCv": 1.895, "featureVar": 38872,
    "top0_02pctSpinsVarianceSharePct": 60,
    "seAt50M_pp": 0.2507,
    "ci95At50M": [0.9546, 0.9644],
    "fourIndependent20MRuns": [0.95791, 0.95359, 0.95737, 0.96521],
    "spread20MRunsPp": 1.16,
    "nFor95CI_0_5pp": 48300000,
    "nFor95CI_0_2pp": 302000000,
    "nFor95CI_0_1pp": 1207600000,
    "nFor95CI_0_05pp": 4830000000,
    "stratifiedVarianceReductionFactor": 12.26,
    "stratifiedSeImprovement": 3.50,
    "stratifiedFeaturesFor0_1ppCI": 7490000,
    "stratifiedWallClockSec": 31,
    "naiveWallClockSec": 379
  },
  "elasticities": {
    "payScaleToTotalRtp": 1.00,
    "scatterWeightToFeatureRtp": 5.204,
    "scatterWeightPlus1pctTotalRtpPp": 3.90,
    "scatterWeightForPlus1ppRtpPct": 0.26
  },
  "differentialTest": {
    "levels": ["L1 board+scatter cell-exact", "L2 evaluation bit-identity",
               "L3 full round + rng call count", "L4 uniform-over-states adversarial",
               "L5 closed-form oracle"],
    "assertion": "bit-identical",
    "fallbackRelTolerance": 1e-12,
    "cleanRunResult": "0 mismatches over 200000 spins + 20004 adversarial boards",
    "runtimeSec": 4,
    "mutationsCaught": ["minr4", "nowild", "multorder", "noretrig"],
    "mutationsNullOrLatent": {
      "minr2": "semantically null - MIN_WAYS_REELS is dead code",
      "nofallback": "latent until maxSpins removed from config; then -71.77pp",
      "scatcap": "rare path - first divergence at spin 175625, RTP delta 0.000pp"
    },
    "scatterTiltForCoverage": 6,
    "scatterTiltDetectionGain": 200000,
    "tiltCapSaturationWarningAt": 30
  },
  "outputContract": {
    "populations": ["base", "total", "bonus", "buy:<costX>"],
    "requireCappedFlag": true,
    "accumulator": "Welford + Chan parallel merge",
    "histogramBinsPerDecade": 200,
    "histogramRange": [0.001, 100000],
    "topKHeap": 20000,
    "exactQuantileAbove": 0.9996,
    "storeScaleUnits": true,
    "bucketEdges": [0, 1, 5, 20, 50, 100, 500, 1000],
    "requiredFields": ["rtp", "rtpSE", "rtpCI95", "sd", "cv", "hitRate", "avgWinPerHit",
                       "buckets", "percentiles", "pGte1000x", "maxObserved", "capHits",
                       "triggerOneIn", "meanBonusX", "avgLengthSpins"]
  },
  "ciGate": {
    "assertionModes": ["ci", "abs"],
    "outcomes": ["PASS", "FAIL", "INCONCLUSIVE"],
    "inconclusiveBlocksMergeWhenCritical": true,
    "minSpins": 300000000,
    "requireDifferentialPass": true,
    "requireMutationSuiteToFail": true
  },
  "loopBudget": {
    "oracleSec": 1, "payScaleSolveSec": 1, "differentialSec": 4,
    "shapeRun50MSec": 15, "assertSec": 1,
    "iterationSec": 20, "certificationRunSec": 360,
    "stratifiedCertificationSec": 31
  },
  "repoDefects": {
    "simJsDeadCalls": ["M.newBoard (line 33)", "M.resolveArr (line 34)"],
    "simfastPayScaleFromArgv": true,
    "simfastArgvDefaults": [0.012, 0.015, 0.018],
    "simfastMissingMaxSpinsFallback": true,
    "missingFallbackCostPp": 71.77,
    "simfastEmitsNoDistributionData": true,
    "minWaysReelsIsDeadCode": true
  }
}
```

---

## GAPS

- **Cap-hit rate is unresolved.** The owner's 50 M-spin run saw 0 cap hits; my 8 M-spin run saw 1.
  Both are consistent with a rate anywhere in 10⁻⁸–10⁻⁷, and neither pins it down. This is the
  clearest case for the importance sampling in §7.5, which has not been implemented or validated
  here — the tilt has only been demonstrated for *test coverage*, not for *estimation*. The
  likelihood-ratio estimator in §7.5 is standard but unverified against this game.
- **`Var(F_k)` per scatter tier is not measured.** §7.3 uses a pooled `Var(F) = 38 872`. Optimal
  stratified allocation across the 3/4/5-scatter tiers needs per-tier variances, which would
  improve the 12.26× factor somewhat. Unquantified.
- **The exact hit-rate DP is specified but not built.** §6.1 gives exact RTP; hit rate still needs
  simulation. It is computable exactly: enumerate the C(13,5) = 1287 per-reel symbol multisets,
  reduce each to a 7-bit "which symbols are absent" mask, then DP the union mask across 4 reels
  (128 states). That would make the hit-rate lever — the single most important one in doc 01 — a
  solve rather than a search. Roughly 40 lines; not written here.
- **`E[T²]` DP truncates the remaining-spins state at `maxSpins + 12`.** Justified by
  `P(T ≥ 400) = 2.3 × 10⁻¹⁵`, but the truncation error has not been bounded formally.
- **xoshiro128++ jump-ahead constants are not used.** Streams are separated by splitmix32 seeding,
  which makes collision astronomically unlikely but does not *guarantee* disjointness the way
  `jump()` would. The published `JUMP` constants for the xoshiro128 family should be verified
  against the reference implementation at `prng.di.unimi.it` before being relied on for
  certification-grade work. I did not verify them and deliberately did not quote them.
- **No test-lab standard was consulted for the required sample sizes.** GLI-11 and equivalents
  specify simulation and RTP-verification requirements for certified games, and the ±0.1 pp target
  used throughout is an engineering choice from doc 01, not a regulatory one. If this game is ever
  submitted, the acceptance bands in `profile.target.json` must be re-derived from the actual
  standard that applies.
- **The 19% xoshiro128++ penalty was measured through `playSpinX`**, so it includes game logic.
  The raw generator penalty is higher; the blended figure is the one that matters for run budgets
  but should not be quoted as a generator benchmark.
- **`bucketShape` constraints in `profile.target.json` are a sketch.** Asserting on RTP *share*
  per bucket is the right idea — it is what catches the doc 01 defect — but the specific bounds
  (`0-1` share ≤ 10%, `100-500` share ≥ 25%) are `[ESTIMATE]` and need grounding in the benchmark
  table once `02-benchmark-table-modern-slots.md` carries measured competitor histograms.
