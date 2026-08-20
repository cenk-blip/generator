# Prompt for the Fruit Stacks math session

Start the chat with the working directory set to `C:\Users\noski\Downloads\GENERATOR PREVIEW`.
The `slot-forge` skill loads automatically — nothing to install.

Copy everything below the line.

---

## TASK

Re-derive the math for **Fruit Stacks** so its win distribution matches a modern Pragmatic-class
scatter-pays tumbler, and verify it properly. The presentation is a separate job; this session is
math only.

## WHAT FRUIT STACKS IS

6×5 scatter-pays tumbler. Symbols pay by total count anywhere on the board, minimum 8, three count
bands (8–9 / 10–11 / 12+). Unlimited tumbles. A multiplier symbol whose values sum within a spin;
in free spins the values accumulate into a persistent **pool** that only applies when a new
multiplier symbol drops that spin. 4+ scatters → 15 free spins, 3+ scatters during the round →
+5 spins, unlimited. Ante toggle +25% for double free-spins chance. Three buy tiers at 100× / 300×
/ 500× granting starting pool 0 / ×50 / ×100.

Full construct reference, already written and measured from footage:
`research/slot-feel/18-fruit-stacks-tumble-ground-truth.md`

## THE THREE DIRECT REFERENCES — read these first

Fruit Stacks is the same structural family as three commercial games that are now fully specified
from their own rules screens. Do not design from scratch; design against these.

| Reference | Path | Why it matters |
|---|---|---|
| **Gates of Olympus 1000** | `~/.claude/skills/slot-forge/references/games/gates-of-olympus-1000/CLONE-SPEC.md` | Nearly identical rules. Also has a runnable calibrated math model in `model/` plus a calibration log recording what worked and what did not |
| **Starlight Princess 1000** | `.../references/games/starlight-princess-1000/CLONE-SPEC.md` | Same family, accumulating win-gated multiplier — closest match to our pool |
| **Sweet Bonanza 1000** | `.../references/games/sweet-bonanza-1000/CLONE-SPEC.md` | Same family but the multiplier **resets per spin**. The contrast shows what the pool is worth |

Also read, in this order:

1. `.../references/math/00-MATH-PLAYBOOK.md` — the procedure, and its target-profile table
2. `.../references/math/01-volatility-and-distribution-shaping.md` — bucket histogram, tail rules
3. `.../references/math/04-reel-construction-and-weight-tuning.md` — hit-rate levers
4. `.../references/math/08-feature-math-design.md` — feature payout distribution shaping
5. `.../references/games/gates-of-olympus-1000/CALIBRATION.md` — a worked calibration of this exact
   game family, including two findings that will save you a day: orb density has an optimum and
   then cannibalises itself, and the natural trigger rate is a buy-RTP lever

## WHAT IS ALREADY THERE

| Path | What |
|---|---|
| `src/data/math_fruit_stacks.json` | the current model — 1.4 KB, strips + paytable + multiplier weights |
| `custom-math/sim_fruit_stacks.mjs` | simulator |
| `custom-math/buckets_fruit.mjs` | bucket analysis — already exists, use it |
| `custom-math/strat_fruit.mjs` | strategy/tuning |
| `custom-math/.fsReelStrips.original.json` | original reel strips |
| `src/game/fruitStacksMath.ts` | the runtime math |
| `src/game/fruitStacksSpin.ts` | spin choreography |
| `src/config/fruitStacksLockedSettings.ts` | locked settings |

`custom-math/` also holds the Vice Heat and Sushi calibration and certification scripts in both
Python and mjs. Reuse those patterns rather than writing new ones.

## FOUR THINGS ALREADY DIAGNOSED — start here

### 1. The RTP is 0.89 pp over target and the measurement is not trustworthy

`rtpTargetBps: 9600` (96.00%) vs `simRtpPct: 96.89`, measured over `simRounds: 200000`.

200 000 rounds is nowhere near enough for a 5/5-volatility tumbler. Per
`math/01` §7, a high-volatility slot with SD ≈ 20× needs on the order of 4×10⁸ spins for ±0.1 pp.
At 200 k the standard error is measured in whole percentage points — **we do not currently know
whether the game is over target at all.**

First action: re-run at a defensible sample size and report the standard error alongside the mean.
Then decide whether there is anything to fix.

### 2. The scatter pay may be wrong by a factor of 4

`scatterPay: [30000, 50000, 250000]`. The unit appears to be 1/10 000 of bet, since the first two
entries resolve to 3× and 5×, matching the reference exactly. The third resolves to **25×**, while
`18-fruit-stacks-tumble-ground-truth.md` §2 records the reference paying **100×** for 6 scatters.

Confirm the unit, then decide: deliberate deviation or typo. Either is fine, but it must be a
decision on the record.

### 3. The multiplier value set is missing two steps

Ours: `2, 3, 4, 5, 6, 8, 10, 15, 20, 25, 50, 100, 250, 500` — 14 steps.
Gates: `2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 50, 100, 250, 500, 1000` — 16 steps.

We are missing **12×** and **1000×**. Sweet Bonanza also runs 14 steps but drops 250 and 500 and
tops at 1000, which creates a deliberate 10× gap at the head and gives the top value a jackpot
character.

The top step matters most: ours is 500× at weight 0.1 of 1122.6, so **P = 0.0089 %** per multiplier
symbol. Check whether that, combined with `multiPoolCap: 500`, leaves the 5 000× max win reachable.
The reachability rule from `math/01`: p99.99 of the feature payout should be within 2–3× of the cap.

### 4. The paytable shape is already good — do not "fix" it

In bet multiples: lowest symbol 0.38× / 1.13× / 3.03×, highest 15.12× / 37.86× / 75.71×.
**Spread 199 : 1.** Gates of Olympus runs 200 : 1. This is well shaped and is not the problem.

## WHAT TO DELIVER

1. A defensible RTP measurement with its standard error, at a sample size justified in the doc.
2. The full bucket histogram — `0 · 0–1 · 1–5 · 5–20 · 20–50 · 50–100 · 100–500 · 500–1000 · 1000+`
   with frequency and RTP share per bucket, for base game and for each buy tier.
3. Hit rate and average win per hit, base game only, against the target band for the volatility class.
4. Natural free-spins trigger rate, and the ante's real effect on it.
5. Mean, median and p99/p99.9/p99.99 of each buy tier, plus its implied RTP against its price.
6. Cap reachability: p99.99 versus the 5 000× cap, and the observed frequency of hitting it.
7. A decision on each of the four items above, written down.
8. If anything changes: the diff, with the expected effect on every number in this list, and a
   confirming run.

## HARD RULES

- No `Math.random()` in the outcome path.
- One implementation of the pay evaluation, shared by game and simulator. If the simulator
  reimplements the rules for speed, it needs a differential test proving spin-for-spin equality
  from a shared seed. See `.../references/_audit/04-simulator-drift.md` — a mode returning
  thousands of percent RTP shipped unnoticed for exactly this reason, because it lived outside
  the math module.
- Every rule lives inside the math module. A rule in the render layer is invisible to simulation.
- Do not touch presentation, timing or animation in this session.
- The owner games on this machine. Long simulation runs are fine but say so before starting one,
  and run them at below-normal priority.
