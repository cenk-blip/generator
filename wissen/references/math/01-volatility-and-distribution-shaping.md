# Volatility and distribution shaping — how to build a reachable tail

The question this document answers, in the owner's words:

> "Unsere Games sind viel zu klassisch volatilitätsmäßig. Bei uns kriegst du oft gute Sachen —
> aber alle anderen Anbieter haben gefühlt dieselbe RTP, und dort gewinne ich mal ein 1000x in
> 20 Sessions. Irgendwie fehlt uns eine Verteilung."

He is right, and the cause is measurable. What follows is the math, then the prescription.

Confidence tags: `[IDENTITY]` mathematically necessary · `[DERIVED]` computed here from stated
inputs · `[MEASURED]` read from our own config/simulator · `[BENCHMARK]` industry reference,
cross-check against `02-benchmark-table-modern-slots.md` · `[ESTIMATE]` informed judgement.

---

## 1. RTP is a budget, and it is already spent

```
RTP  =  Σ  P(outcome) × payout(outcome)
```
`[IDENTITY]`

Every percentage point handed to frequent small wins is a point that cannot fund the tail.
Two games can both return 96% and feel like completely different products, because RTP says
nothing about *where* the money sits.

The single most diagnostic number is not RTP. It is:

```
average win per hitting spin  =  RTP_segment  /  hit rate
```
`[IDENTITY]`

### Our game, measured

From `SLOT 1/src/config.js:174` — RTP 96.0%, hit rate 80%, base RTP ≈ 22.5%,
feature RTP ≈ 73.5%, feature trigger 1-in-141. `[MEASURED]`

```
base avg win per hit  =  0.225 / 0.80  =  0.28× bet
```
`[DERIVED]`

**Four spins out of five return less than the stake.** The base game is a slow bleed dressed
as generosity. It consumes 22.5 points of RTP producing outcomes the player does not even
register as wins, and it teaches the player that this game pays small — which is exactly the
"too classic" feel being complained about.

### What the reference games do instead

| Volatility class | Hit rate | Avg win per hit | Character |
|---|---|---|---|
| Low | 35–45% | 0.6–0.9× | grind, constant sub-stake returns |
| Medium | 25–35% | 1.0–1.5× | balanced |
| High | 20–28% | 1.5–2.5× | modern Hacksaw / Pragmatic zone |
| Extreme | 12–20% | 2.5–5× | Nolimit zone |
| **Ours** | **80%** | **0.28×** | **low-volatility hit pattern on a 10 000× game** |

`[BENCHMARK]` — replace with measured values from `02-benchmark-table-modern-slots.md` as that
table fills. The point does not depend on the exact boundaries: an 80% hit rate is a
*low-volatility* figure and it is structurally incompatible with a heavy tail.

---

## 2. The counterintuitive part: the tail is cheap

Most people assume a big tail is expensive in RTP. It is not. Rarity makes it nearly free.

Worked example. `[DERIVED]`

Suppose we want wins of 1000× or more to appear once per 1450 bonuses, and the average payout
*given* that bucket is 2500×:

```
RTP contribution  =  P × E[payout | bucket]
                  =  (1/1450) × 2500×
                  =  1.72× per bonus
```

If a bonus is bought at 100× stake with a 96% buy RTP, the expected bonus payout is 96×. So:

```
share of feature value spent on the entire ≥1000× tail  =  1.72 / 96  ≈  1.8%
```

**Under two percent of the feature budget buys the whole 1000×+ experience.** The tail is not
what is expensive.

What is expensive is the body. At an 80% hit rate the base game alone consumes 22.5 points of
RTP, and none of it can ever produce a memorable outcome. That is where the money went.

**Conclusion: we do not have a tail problem caused by insufficient budget. We have a tail
problem caused by structure — and a body problem caused by hit rate.** They are separate
defects and both must be fixed.

---

## 3. Structure: additive multipliers cannot produce a heavy tail

This is the load-bearing section.

### What we do now

`FREESPINS.multiplier = { start: 2, perSpin: 3, max: 5000 }` `[MEASURED]`

Over a 10-spin feature the multiplier takes values 2, 5, 8, 11, 14, 17, 20, 23, 26, 29.
Sum 155, mean 15.5×. Growth is **linear in spin count**. `[DERIVED]`

The feature payout is therefore roughly `Σ(base win per spin) × (linear multiplier)`. A sum of
many roughly-independent terms is governed by the central limit theorem: the distribution
concentrates around its mean and its tail decays fast — approximately exponentially. There is
no mechanism that produces a 100× outlier relative to the mean.

Also note a dead parameter: with `+3` per spin and `maxSpins: 400`, the multiplier can reach at
most `2 + 3×399 = 1199`. The stated ceiling of 5000 is unreachable. `[DERIVED]` Either the
ceiling is decorative or the growth rule differs from the config comment — worth resolving.

### What produces a heavy tail

A roughly lognormal tail requires **multiplication of random factors**, not addition. If

```
W  =  X₁ × X₂ × … × Xₙ
```

then `log W = Σ log Xᵢ`, so `log W` is approximately normal and `W` is approximately lognormal —
a distribution with a genuinely fat right tail. `[IDENTITY]`

Concretely, the structures that multiply:

| Structure | Why it compounds |
|---|---|
| Multipliers that **multiply** each other rather than sum | direct product of factors |
| Retriggers that **carry** the accumulated multiplier forward | spin count and multiplier both random, and they multiply |
| Upgrade / level systems scaling the entire payout | each level is another factor |
| Symbol-count-dependent multiplier grids | more symbols → more factors, not a bigger addend |
| Multiplier values drawn from a heavy-tailed distribution | the factors themselves have fat tails |

The difference is not cosmetic. Additive growth over 10 spins gives a mean multiplier of 15.5
and a maximum of 29. Multiplicative growth over 10 spins with factors averaging 1.5 gives a mean
of `1.5^10 ≈ 57`, and the top percentile runs into the thousands. Same average feature length,
completely different tail. `[DERIVED]`

### The reachability test

> If the largest *realistic* feature outcome is not within roughly 2–3× of the max-win cap, the
> cap is decorative and the RTP allocated to it is being spent somewhere else.

`[ESTIMATE]` — a rule of thumb, but a useful one. Apply it to any design before building it.

---

## 3b. What the measurement actually showed — and where section 3 was wrong

Everything above section 3b was written *before* the histogram existed. It has now been measured
against the real `src/math.js` (5 000 000 base spins + 500 000 bought features, plus a
50 000 000-spin `simfast.js` run). Two of the predictions were wrong and the record is corrected
here rather than quietly edited.

### Correction 1 — the bonus tail is much better than predicted `[MEASURED]`

| | Predicted in section 3 | Measured |
|---|---|---|
| Bonus p99.99 | "does not approach 1000×" | **3713×** |
| P(bonus ≥ 1000×) | target was 1 in 1443 | **1 in 157** |
| Reachability ratio (cap / p99.99) | expected to fail | **2.7× — passes** |
| Max bonus observed in 500 000 features | — | 9104× |

The claim that the additive multiplier "cannot produce a heavy tail" was **too strong**. The
retrigger rule (`{2: +5, 3: +10}` spins, with the multiplier continuing to climb `+3` per spin
through the retriggered spins) does compound: a long retriggered feature multiplies spin count
*and* multiplier together, and that product is where the tail comes from. Average feature length
is 15.3 spins against a 10-spin award `[MEASURED]`, so retriggers are firing often.

The general principle in section 3 stands — products beat sums for tail-building — but this game
already has a compounding mechanism, and it works better than the config comments suggest.

### Correction 2 — the cap is borderline, not decorative `[MEASURED]`

Zero cap hits in 50 000 000 spins (≈ 355 000 features) and zero in 500 000 bought features.
Highest ever observed: 9104×. So 10 000× is not *un*reachable — it sits just past the edge of
what half a million features produced. It needs roughly 1-in-10⁶ bonuses.

"Decorative" was the wrong word. "Effectively never" is the right one. A player will not see it,
but the distribution does not truncate hard against it either.

### What the measurement confirmed, emphatically — the base game

| Bucket | Freq | Share of RTP |
|---|---|---|
| 0× (dead) | 19.97% | 0.00% |
| **0–1×** | **75.19%** | **13.95%** |
| 1–5× | 3.89% | 7.64% |
| 5–20× | 0.36% | 3.64% |
| 20–50× | 0.24% | 8.15% |
| 50–100× | 0.16% | 11.82% |
| 100–500× | 0.17% | 35.97% |
| 500–1000× | 0.015% | 10.71% |
| 1000×+ | 0.005% | 8.12% |

`[MEASURED]` — 5 000 000 spins against `src/math.js`.

**95.16% of all spins pay 1× or less.** Three quarters of every session is spent watching wins
that are smaller than the stake, and that band carries only 14% of the RTP — it is not even
buying much. Meanwhile 0.17% of spins (the 100–500× bucket) carry 36% of the entire RTP.

That gap *is* the "too classic" feeling. Not the tail. The body.

### The revised diagnosis

The feature is not the defect. The base game is.

- Bonus route: P(≥1000×) = 1 in 157 bonuses. Over a 50-buy session that is a **27.3%** chance of
  a 1000×, i.e. one roughly every 3.7 sessions `[DERIVED]` — *better* than the "once in 20
  sessions" benchmark the owner set.
- Base route: P(≥1000×) = 1 in 20 080 spins. Over a 500-spin session that is **2.5%**, i.e. one
  every ~40 sessions `[DERIVED]`.

So the tail is already there **if you buy**. A player who grinds the base game sees a bonus once
per 141 spins and, between bonuses, a stream of sub-stake dribble. The product feels flat because
the 95% of spins that are not bonuses feel flat.

**Revised priority: fix the base-game hit distribution first. The multiplier structure is a
second-order improvement, not the emergency.** Section 5.1 was right; section 5.2 is real but
less urgent than it appeared.

---

## 4. Turning "1000× in 20 sessions" into a specification

The goal is vague until a session is defined. Define it, then the required probability follows.

Let `p` = P(a single bonus pays ≥ 1000×), `b` = bonuses per session, `s` = sessions.
For the experience "I typically hit a 1000× about once in 20 sessions", target:

```
P(at least one ≥1000× across s sessions)  =  0.5
⇒  (1 − p)^(s·b)  =  0.5
⇒  p  =  1 − 0.5^(1 / (s·b))
```
`[IDENTITY]`

### Worked cases `[DERIVED]`

| Session definition | b (bonuses/session) | s·b total | required p | i.e. one 1000× per |
|---|---|---|---|---|
| Buy-heavy session, 50 buys | 50 | 1000 | 6.93 × 10⁻⁴ | **1 in 1443 bonuses** |
| Buy session, 25 buys | 25 | 500 | 1.39 × 10⁻³ | 1 in 721 bonuses |
| Base-game session, 500 spins @ 1-in-150 | 3.3 | 66 | 1.05 × 10⁻² | 1 in 95 bonuses |

The owner described sessions with *many* buys and spins, so the first row is the operative
target: **roughly one 1000×+ outcome per 1000–1500 bonuses.**

Cross-check against the budget from section 2: that frequency costs about 1.8% of feature
value. Affordable. The specification is not the constraint — the structure is.

### Then check it is actually reachable

A target `p` is meaningless unless the feature's outcome distribution can *produce* 1000×.
Under the current additive model, the maximum achievable in a typical 10-spin feature is
`mean multiplier 15.5 × per-spin win`, which does not approach 1000× except through very long
retriggered features that are themselves far rarer than 1-in-1443. So the target is
unreachable by construction, not by budget. `[DERIVED]`

---

## 5. The prescription for our game

Four changes, in order of impact.

### 5.1 Cut the base hit rate from 80% to 22–26%

`[ESTIMATE]` target. This is the largest single change and it costs nothing in RTP — it
*redistributes* the same 22.5 points into fewer, larger, noticeable wins.

```
new base avg win per hit  =  0.225 / 0.24  ≈  0.94× bet
```
`[DERIVED]`

That is more than three times the current per-hit size, and it moves the base game from
"constant sub-stake dribble" into a pattern where a hit reads as a hit.

Implementation: raise `MIN_WAYS_REELS` effects, cut the low-symbol pay entries, and rebalance
symbol weights so short ways-connections stop paying. Verify by simulation, not by feel.

### 5.2 Convert the free-spins multiplier from additive to multiplicative

Replace `{ start: 2, perSpin: +3 }` with a compounding rule. Candidate shapes:

- multiplier **multiplies** by a drawn factor per winning spin rather than adding a constant
- retriggers carry the accumulated multiplier forward instead of resetting it
- a level system where each level multiplies the whole feature payout

Whichever is chosen, the test is the same: simulate, and check whether the 99.99th percentile
feature outcome lands within 2–3× of the intended cap.

### 5.3 Re-derive the max-win cap from the resulting distribution

Do not pick 10 000× and hope. Build the distribution, measure its natural tail, then set the
cap where it truncates a meaningful but small amount of RTP. A cap that is never approached is
decorative; a cap that truncates heavily distorts the game and wastes RTP.

### 5.4 Keep the 22.5 / 73.5 base-feature split

The split is directionally correct for a high-volatility design — the money *should* live in
the feature. The split was never the defect. The hit rate and the multiplier structure were.
`[ESTIMATE]`

---

## 6. Measuring volatility properly

RTP and hit rate do not capture volatility. Report these:

| Metric | Definition | Why |
|---|---|---|
| SD per spin | standard deviation of payout in units of stake | the standard volatility measure |
| Coefficient of variation | SD / mean payout | scale-free comparison |
| Bucket histogram | frequency and RTP share per win-multiple band | shows *where* the money is |
| P(win ≥ 1000×) | per spin and per bonus | the tail target from section 4 |
| Median session outcome | after N spins from a fixed bankroll | what a typical player actually experiences |
| P(double from 100× bankroll) | before going bust | the "can I win big" feeling, quantified |

The bucket histogram is the single most useful artefact. Every build must produce it:

| Bucket | Frequency | Share of RTP |
|---|---|---|
| 0× (dead) | | |
| 0–1× | | |
| 1–5× | | |
| 5–20× | | |
| 20–50× | | |
| 50–100× | | |
| 100–500× | | |
| 500–1000× | | |
| 1000×+ | | |

A design review that does not include this table is not a design review.

---

## 7. Simulation methodology

### How many spins for a stable RTP estimate

The standard error of a mean over `n` spins is `SD / √n`. `[IDENTITY]` For a high-volatility
slot with SD ≈ 20× stake, reaching ±0.1 percentage points of RTP (0.001 in payout units):

```
n  =  (SD / SE)²  =  (20 / 0.001)²  =  4 × 10⁸
```
`[DERIVED]`

400 million spins. That is why our `simfast.js` integer path exists and why 25 million spins
is *not* enough to certify a high-volatility game to 0.1pp. For coarse tuning 10–50 million is
fine; for a final number, budget for hundreds of millions or use variance reduction.

### Estimating rare tail probabilities without brute force

Simulating 1.4 billion bonuses to observe a 1-in-1443 event with precision is wasteful. Better:

1. **Decompose.** Simulate the feature separately, conditioned on trigger. You then need
   ~10⁶–10⁷ *bonuses* rather than ~10⁹ base spins to resolve a 1-in-10³ bonus event.
2. **Analytic convolution.** If the feature is a sum or product of independent components with
   known distributions, convolve or multiply them analytically rather than sampling.
3. **Importance sampling.** Sample from a tilted distribution that over-represents high
   multipliers, then reweight. Standard technique for rare-event estimation; worth the
   implementation cost when tuning the tail iteratively.

### What to run before calling a build done

- RTP within 0.2pp of target `[ESTIMATE]` acceptance band
- Hit rate within the target band for the volatility class
- Bucket histogram attached and matching the intended shape
- Bonus trigger frequency verified against the design
- Mean and 99.99th percentile bonus payout reported
- P(win ≥ 1000×) per bonus reported and compared to the section-4 target
- Max win demonstrably reachable — observed at least once in simulation, not merely permitted

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "diagnosis": {
    "currentHitRate": 0.80,
    "currentBaseRtp": 0.225,
    "currentFeatureRtp": 0.735,
    "currentAvgWinPerHitX": 0.28,
    "currentFeatureTriggerOneInN": 141,
    "currentMultiplierModel": "additive",
    "currentMultiplierStart": 2,
    "currentMultiplierPerSpin": 3,
    "currentMultiplierCeilingReachable": 1199,
    "currentMultiplierCeilingConfigured": 5000,
    "currentMaxWinX": 10000,
    "maxWinReachable": false
  },
  "targets": {
    "baseHitRate": [0.22, 0.26],
    "baseAvgWinPerHitX": 0.94,
    "multiplierModel": "multiplicative",
    "baseFeatureRtpSplit": [0.225, 0.735],
    "p1000xPerBonus": 0.000693,
    "oneIn1000xPerBonuses": 1443,
    "tailRtpShareOfFeature": 0.018,
    "capReachabilityRule": "p99.99 feature outcome within 2-3x of cap"
  },
  "hitRateByVolatilityClass": {
    "low":     { "hitRate": [0.35, 0.45], "avgWinPerHitX": [0.6, 0.9] },
    "medium":  { "hitRate": [0.25, 0.35], "avgWinPerHitX": [1.0, 1.5] },
    "high":    { "hitRate": [0.20, 0.28], "avgWinPerHitX": [1.5, 2.5] },
    "extreme": { "hitRate": [0.12, 0.20], "avgWinPerHitX": [2.5, 5.0] }
  },
  "simulation": {
    "spinsForRtpWithin0_1pp_atSd20": 400000000,
    "spinsForCoarseTuning": [10000000, 50000000],
    "bonusesForTailEstimation": [1000000, 10000000],
    "buckets": ["0", "0-1", "1-5", "5-20", "20-50", "50-100", "100-500", "500-1000", "1000+"],
    "rtpAcceptanceBandPp": 0.2
  }
}
```

---

## GAPS

- The hit-rate and avg-win-per-hit bands in section 1 are `[BENCHMARK]`/`[ESTIMATE]` and need
  replacing with measured values from real games. `02-benchmark-table-modern-slots.md` is the
  place; the frame-measured corpus and the provider dossiers should also supply them.
- `E[payout | ≥1000× bucket] = 2500×` in section 2 is an assumption chosen to make the
  arithmetic concrete. The real conditional mean depends on the tail shape and must be measured
  from a simulation of the redesigned feature, not assumed.
- No measured bucket histogram exists for our current build yet. `sim.js` / `simfast.js` can
  produce it and it is the highest-value missing measurement in this document — everything in
  section 5 is a prediction until that table exists.
- Whether `multiplier.max: 5000` is a dead parameter or the growth rule differs from the config
  comment is unresolved.
- Real max-win hit frequencies for reference games (Nolimit, Hacksaw) are not yet collected.
  Those would let us validate the section-4 target against what shipping games actually deliver
  rather than against a constructed goal.
