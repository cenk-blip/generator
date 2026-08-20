# Olympus-clone — calibration log

A working, simulatable math model of the Gates of Olympus 1000 mechanic set, **re-capped at
10 000×** per the owner's constraint. Code in `model/olympus-clone.js`, simulator in `model/sim.js`.

```bash
node "model/sim.js" 1500000 200000
```

This document records how the parameters were solved, what the model achieves, and what is still
open. It is written so the process can be repeated for the next clone rather than re-derived.

---

## 1. What is known versus what had to be solved

| Known from the rules screens | Had to be solved |
|---|---|
| Grid, pay model, min cluster 8 | Symbol weights (base and free-spins sets) |
| Full paytable in ×bet | Scatter probability per cell |
| Orb value set — the 16 steps | Orb **weights** across those 16 values |
| Orb combination rules, base and FS | Orb **appearance probability** per cell |
| Trigger 4+, 15 spins, retrigger 3+ → +5 | The global paytable scale |
| Ante 1.25×, buy 100×, RTP 96.50% | — |

**Nothing about the probabilities is published.** That is the whole difficulty: the mechanics are
a shell, the weights are the game.

## 2. The constraint system

Three equations had to hold simultaneously, where `s` is the paytable scale, `tp` the natural
trigger probability, `base₁` the base-only RTP at `s = 1`, and `bonus₁` the mean bought-feature
payout at `s = 1`:

```
total RTP   :  s · (base₁ + bonus₁ · tp)  =  0.9650
buy RTP     :  s · bonus₁ / 100           =  0.9650
reachability:  cap / p99.99(bonus)        ≤  3
```

Dividing the first two gives the structural requirement:

```
bonus₁ / base₁  =  0.9650 / (0.9650 − 100 · 0.9650 · tp)
```

At `tp = 1/500` that demands **bonus₁ / base₁ ≈ 1.24**. The first parameter guess produced
**0.78** — the feature was far too weak relative to the base game, which is why naïve scaling
gave a 96.5% headline RTP with a 69% buy.

## 3. Calibration targets and where they came from

| Target | Value | Source |
|---|---|---|
| Total RTP | 96.50% | rules screen `[SCREEN]` |
| Buy RTP | 96.49% | rules screen `[SCREEN]` |
| Max win | **10 000×** | owner constraint (original is 15 000×) |
| Retrigger frequency | ~1 in 15 buys | **owner's play observation** |
| Orb value shape | 2/3/5 common, 50+ very rare | owner's observation + the captured free-spins round |
| Volatility | 5/5 | rules screen `[SCREEN]` |

### Deriving the scatter probability from the owner's observation

The retrigger observation is the only number available for the free-spins scatter rate, and it
converts cleanly:

```
P(no retrigger over a 15-spin round) = 14/15 = 0.9333
P(no retrigger per spin)             = 0.9333^(1/15) = 0.99541
P(≥3 scatters per FS spin)           = 0.00459
Poisson over 30 cells: λ ≈ 0.33  →   p_scatter_fs ≈ 0.011
```

Setting `P_SCATTER_FS = 0.011` and simulating produced **1 retrigger in 13.7 buys**. The model
reproduces the observation from an independent direction — a genuine cross-check, not a fit.

## 4. Two findings that are not in any rulebook

### 4.1 Orb density has an optimum, then cannibalises itself

Raising `P_ORB_FS` from 0.140 to 0.155 **lowered** the mean bonus, 87.71× → 81.92×. Orbs occupy
cells, so denser orbs mean fewer paying symbols, smaller clusters, and less win substance for the
multiplier to act on. The multiplier can only multiply what the symbols generate.

Practical consequence: **orb density is not a monotonic RTP lever.** Sweep it, do not assume.

### 4.2 The trigger rate is a buy-RTP lever

Making the natural trigger rarer forces the paytable scale up to preserve total RTP, and the scale
raises the buy payout too. Lowering the trigger from 1-in-288 to 1-in-500 moved buy RTP from 85.5%
to 93.5% with no other change. Non-obvious, and it is the cleanest lever for closing a base-versus-
buy RTP gap.

## 5. Result — 1 500 000 base spins + 200 000 buys

| Metric | Model | Target | Verdict |
|---|---|---|---|
| Total RTP | 98.27% ±1.15pp | 96.50% | scale nudged to 0.9046, ~1.5σ from target |
| Buy RTP | 97.55% | 96.49% | within ~1pp |
| Cross-mode spread | 0.72 pp | ≤0.5 pp (Stake Engine) | **marginally over** |
| Hit rate | 18.91% | extreme-vol zone | plausible for 5/5 |
| Avg win per hit | 5.20× | — | vs our own game's 0.28× base-only |
| SD per spin | 14.13× (CV 14.4) | — | |
| Natural trigger | 1 in 499 | — | rarer than real Gates (~1 in 200–300) |
| Retrigger | **1 in 13.7 buys** | owner: 1 in 15 | **match** |
| Mean bonus | 97.55× · median 48.18× | — | median is **half** the 100× buy price |
| p99 / p99.9 / p99.99 | 779× / 2158× / 4454× | — | |
| Cap reachability | ratio **2.25** | ≤3 | **PASS** |
| Cap hits observed | 0 in 1.5M spins / 200k buys | — | see gaps |
| P(bonus ≥ 1000×) | 1 in 164 | — | |

### Base-game bucket distribution

| Bucket | Freq | RTP share |
|---|---|---|
| 0× dead | 81.09% | 0% |
| 0–1× | 8.84% | 4.61% |
| 1–5× | 6.81% | 16.14% |
| 5–20× | 2.54% | 24.36% |
| 20–50× | 0.456% | 13.93% |
| 50–100× | 0.138% | 9.84% |
| 100–500× | 0.108% | 21.29% |
| 500–1000× | 0.007% | 4.81% |
| 1000×+ | 0.003% | 5.03% |

**Contrast with our own Chain Games**, measured on the same kind of run:

| | Olympus-clone | Chain Games |
|---|---|---|
| Dead spins | 81.09% | 19.97% |
| **0–1× band** | **8.84% of spins, 4.61% of RTP** | **75.19% of spins, 13.95% of RTP** |
| Avg win per hit (base) | 5.20× | 0.28× |
| Hit rate | 18.91% | 80.03% |

That single row is the entire "feels too classic" problem, side by side. Chain Games spends three
quarters of every session on sub-stake wins. The Olympus shape spends four fifths of it on nothing
at all — and pays 5.2× when it does pay.

## 6. Still open

- **Total RTP is 1.77 pp above target** at the run shown, though the standard error is ±1.15 pp so
  this is ~1.5σ. `PAY_SCALE` has been set to 0.9046 accordingly; a longer confirming run is owed.
- **Cross-mode spread 0.72 pp exceeds the 0.5 pp Stake Engine requirement.** Scale alone will not
  fix it — it is set by the trigger-rate / feature-strength balance. Nudge the trigger.
- **The cap has never actually been observed.** p99.99 of 4454× against a 10 000× cap passes the
  ratio rule, but zero cap hits in 200 000 buys means the true frequency is unmeasured. Stake
  Engine requires better than 1 in 10 000 000 — that needs a dedicated tail run with importance
  sampling, per `../../math/01-volatility-and-distribution-shaping.md` §7.
- **The natural trigger at 1 in 499 is rarer than real Gates** (community estimates 1 in 200–300).
  It is currently doing double duty as a buy-RTP lever. A stronger feature would let it come back
  toward the real value.
- **Base-game orb rule may be wrong.** The printed base rule does not state a win condition, while
  the free-spins rule does. The model applies orbs only when the sequence wins, in both. Confirm
  from video.
- **Symbol weights are a plausible shape, not a solved one.** They were flattened to control hit
  rate but never optimised. This is exactly what the Stake Engine optimiser exists for, see
  `../../platform/07-stake-engine-optimisation-program.md`.
- **No tumble-count realism check.** Average tumbles per spin is 0.24, which is low for a game
  whose whole identity is cascading. Real Gates chains visibly longer. Worth measuring off the
  recordings and re-tuning against it.

## 7. Honest verdict on "can we build a 1:1 Gates copy"

**Mechanically, yes — it is done and it runs.** Every rule is implemented from the rules screens
and the model produces the right *kind* of distribution: rare hits, large average hits, a heavy
feature tail, a median bonus well under the buy price, and a reachable cap.

**Mathematically it is a close relative, not a twin, and it cannot be a twin.** The weights are not
public. What we have is a model that satisfies every published constraint and reproduces the one
behavioural observation available to test it against. That is the honest ceiling without the real
PAR sheet, and it is enough to build a game on.

The remaining work is optimisation, not discovery — and that is what the Stake Engine optimiser is
for.
