# Mechanic taxonomy → math implications (2021+ modern online slots)

Pick a mechanic from the master table, read its row, then read its detail section. Every row states
what the mechanic does to hit rate, where it puts RTP (body vs tail), what it does to variance, what it
contributes to the max-win event, and what it costs in animation.

**Confidence tags on every value.**
`[MEASURED]` read from a spec, SDK source page, official paytable/game-info, or a published stat table ·
`[OBSERVED]` from frame-counted gameplay or a review quoting a figure ·
`[DERIVED]` computed here from measured inputs, derivation shown ·
`[ESTIMATE]` informed guess — never treat as fact.

**Scope.** 2021-08 → 2026-08 releases. Three exceptions are used *only* as the source of a mechanic
constant that is still live in 2021+ titles, and are flagged in place: Megaways reel-height range
(Bonanza, 2016 [24]), InfiniReels ways growth (Gods of Gold, 2020 [25]), Infinity Reels multiplier ladder
(El Dorado, 2019 [26]), xWays/expanding-reel ways range (Punk Rocker, 2020 [27]). Nothing else pre-2021
is used and no classic/AWP/3-reel material appears anywhere in this document.

**Reference engine.** Where a mechanic's timing is `[MEASURED]`, the source is the **Stake Engine
open-source SDK** (math-sdk docs [1]–[12]; web-sdk Spine/Pixi constants recorded in
`references/feel/06-multiplier-symbol-and-feature-feedback.md` [32]) — a production modern slot engine of
this generation. Frame measurements are from `references/_corpus/measurements/tombstone.md` [33]
(Nolimit City *Tombstone R.I.P.*, PTS-accurate, ±8–17 ms).

---

## 1. MASTER TABLE

Cost column: **A** = math only, reuses existing symbol states · **B** = one new 3-state Spine symbol
(intro/idle/out) + 1–2 SFX · **C** = new presentation layer, 6–12 anims + own SFX family ·
**D** = bespoke full-screen sequence, own music bed. Hours are [ESTIMATE] for one competent
animator + one engineer.

| # | Mechanic | Evaluation | Controlling parameters | Hit-rate effect | RTP concentration | Variance contribution | Max-win contribution | Animation signature (ms) | Cost | Hrs |
|---|---|---|---|---|---|---|---|---|---|---|
| **PAY MODELS** |
| P1 | Fixed paylines | best combo per line, left→right, summed over L lines | L, minKind, paytable | ≈ `L·p^k` — low, tunable per line | body-only unless a modifier is layered | lowest of all pay models | none on its own | reel stop stagger 145 ms start / 240 ms stop [M] | A | 4 |
| P2 | Ways (all-ways) | ∏ of per-reel match counts over leading consecutive reels | rows R, cols C, minKind, per-reel symbol density | `[1−(1−p)^R]^k` — 3.0× a 20-line game at p=0.12,R=5 [D] | body-heavy; ways count is a *linear* amplifier | low–medium; per-hit pay must drop ~6.2× vs 20-line [D] | none on its own | identical to P1; ways badge must recount live [O] | A | 6 |
| P3 | Megaways | ways with per-reel height randomised each spin | 6 reels, heights 2–7, optional horizontal reel of 4 [M][24] | unchanged vs P2 at equal density; the *pay size* is what varies | strongly right-skewed **within** the body | medium — ways count is itself a heavy-ish random variable | small; 117,649 needs all six reels at 7 = 1 in 46,656 [D] | height reveal must resolve before symbol land; +150–250 ms to stop [E] | B | 20 |
| P4 | Cluster pays | BFS flood fill, orthogonal only, no diagonals; min 5 [M][3] | grid W×H, minCluster, symbol count, wild rules | 26–42 % measured across 2021+ 6×6/6×5/7×7 titles [M][13][18][31] | body-heavy, extremely so without a multiplier layer | low on its own — **cluster pays is a hit-rate mechanic, not a tail mechanic** | none on its own | fall-out 145 ms/col, 20 ms/symbol; fall-in 80 ms/col, 30 ms/symbol [M] | A | 8 |
| P5 | Scatter-pays / pay-anywhere | count like-symbols anywhere, min 8 typical [M][5] | grid cells N, minCount, symbol count | high with tumbles (Gates/Sweet class, 8-of-30) | body, then whatever the multiplier layer adds | low alone; **it is the standard carrier for orb multipliers** | none alone | no reel semantics needed — free to use grid-drop timing | A | 5 |
| P6 | Grid / all-pays | P5 with every symbol paying simultaneously | as P5 | highest of any model | body | low | none | as P5 | A | 5 |
| P7 | InfiniReels / Infinity Reels | reels appended while wins continue; ways ×rows per reel [M][25] | start reels, rows, continue-prob q, reel cap | one win per spin is guaranteed in some FS modes [M][25] | **power-law body→tail**, α = ln(1/q)/ln(rows) [D] | high; unbounded without a cap | direct — this is a tail mechanic by construction | horizontal camera pull-out per reel; must reflow the whole board | C | 40 |
| P8 | Hybrid | any of P1–P7 + a reel/multiplier layer | — | set by the base model | set by the layer | set by the layer | set by the layer | — | — | — |
| **REEL MECHANICS** |
| R1 | Physical strips + stop position | uniform stop on `[0, len(strip)−1]`, padding above/below [M][7] | strip contents, strip length, per-reel strip, reelset weights | authorable to any value | authorable per reel | authorable | authorable | enables stacks, near-miss, anticipation | A | 6 |
| R2 | Independent weighted cells | one weighted draw per cell | one weight vector | analytic, closed-form | uniform across reels — no shaping lever | fixed by Binomial | **structurally capped** — no stacks, no full-reel events | none | A | 1 |
| R3 | Weighted strip selection | reelset drawn from `reel_weights[gametype]` per spin [M][7] | N reelsets + weights per bet mode | steps discretely per reelset | lets you move RTP between modes without touching the paytable | mixture distribution → fatter than any single component | large — the "wincap reelset" trick [M][9] | invisible | A | 3 |
| R4 | Tumble / cascade | winners flagged `explode`, columns refilled from the strip above [M][6] | continue-prob q per drop, refill source, reset rules | multiplies effective hit rate by `1/(1−q)` [D] | body unless a per-chain multiplier rides on it | low alone; **massive when paired with M3** | none alone | out 145 ms/col + 20 ms/sym; in 80 ms/col + 30 ms/sym; explosion VFX 533.3 ms [M] | B | 12 |
| R5 | Respin (generic) | re-drop a subset of reels, board otherwise held | which reels, trigger, count | small | body | low | none | reuse spin timing on a subset | A | 4 |
| R6 | Hold-and-win / lock-and-respin | lives L reset to L on any new symbol; ends after L consecutive misses | L (3 is the industry constant [M][22][31]), landing prob p, cell count | n/a — it is a sub-game | **concentrates hard into the feature** | high; length is super-linear in p [D] | large; Money Cart family 15,000×–150,000× [M][17][22] | sticky lock-in 2000 ms, idle pulse 1000 ms @1.04X/0.92Y, reactivation flash 667 ms [M] | C | 35 |
| R7 | Expanding reels | rows and/or reels unlocked mid-feature | max rows, max reels, unlock trigger | rises with cells | body then tail | medium–high | medium — 243 → 46,656 ways is 192× [M][27][D] | board reflow + camera; every symbol must re-layout | C | 30 |
| R8 | Nudge / xNudge | partially-visible wild nudges fully into view, **+1× per nudge step** [O][31] | wild height, max nudge steps, multiplier per step | negligible | tail | **very high — multiple xNudge wilds multiply** [O][31] | primary driver of 300,000× [M][19] | 160–200 ms per step, `backOut`, digit tick on settle frame; cap sequence 1200 ms [E] | B | 16 |
| R9 | Split symbols / xSplit / xWays | one cell reveals 2–4 (up to 13) instances; reel height grows | split count range, which symbols split | small | body | medium — ways count jumps discretely | medium; 108 → 216 ways observed = exact ×2 [M][33] | reveal 300–400 ms, 60 ms stagger per instance, `quartInOut` reflow [E] | B | 18 |
| R10 | Symbol upgrade / transform | symbol converts to a higher symbol or wild | conversion table, trigger, count converted | small | body→tail depending on target | medium | medium (1–9 cells → wild is a real event [M][31]) | 360 ms squash-through, attachment swap at min scale, 200–260 ms crossfade [E] | B | 10 |
| R11 | Mystery symbols | k mystery cells all resolve to the **same** symbol | k distribution, resolution weights | roughly neutral | body, but with a fat shoulder | **multiplies count-variance by k** [D] | medium | reveal-all-at-once; 300 ms hold then flip, 66.7 ms stagger [E] | B | 12 |
| R12 | Sticky / persistent | winning or special symbols locked for N spins or the whole feature | what sticks, for how long, resets | raises FS hit rate spin-over-spin | **moves RTP from base to feature** | high — creates within-feature autocorrelation | large when sticky + multiplier | lock-in 2000 ms (rays 0.32→1.72 @333 ms), idle 1000 ms loop, trigger 2000 ms [M] | B | 14 |
| **MULTIPLIER MECHANICS** |
| M1 | Global multiplier (resetting) | one value × total win, reset each spin | start, step, cap | none | body | low | low | digit roll 433.3 ms; applied pulse 433.3 ms; reset 1000 ms [M] | A | 6 |
| M2 | Global multiplier (persistent) | as M1 but **never resets inside the feature** | start, step, cap, reset scope | none | **hard shift into the feature** | medium — Σm is quadratic in feature length [D] | medium | same as M1 + a permanent HUD plaque; punch 1.16× / 317 ms [M][33] | A | 8 |
| M3 | Progressive / incrementing per-tumble | +1 or ×r per cascade step | step law, reset scope, cap | none | additive → body; multiplicative → tail | **additive O(n²) vs multiplicative O(r^n)** [D] | this is the single biggest lever [M][34] | tick on every drop; 433.3 ms roll must fit inside the 80 ms/col refill → compress to 200 ms [D] | A | 6 |
| M4 | Per-symbol multiplier | value printed on the symbol, applies to wins it joins | value ladder, weights, add-vs-multiply | none | tail | high when multiplicative, medium when additive | very high (x44 × x45 × global x19 = 37,620× on one win) [D][33] | land 1000 ms, peak 1.16× @433 ms, radial flash ×5.0 @266.7 ms, 8 sparkles @66.7 ms stagger [M] | C | 24 |
| M5 | Per-cell / position multiplier | grid position holds a multiplier that upgrades on repeat wins | start value, growth law, cap, reset scope | none | **tail — this is the 25,000× engine** | very high; α ≈ 1.5 → infinite variance [D] | primary | in-place upgrade 800 ms (600 grow / swap / 200 return); compress to 300/100 after 4 upgrades on one cell [M][E] | C | 26 |
| M6 | Collect-and-apply orbs | collector symbol sweeps values on the board | orb value ladder, collector rate, add-vs-multiply | none | tail | high | very high (Gates-class 2×–1,000× orbs) [M][14] | source pop 2000 ms (shockwave →3.676 @633 ms), travel **500 ms `quartInOut`**, impact 1800 ms | C | 30 |
| M7 | Multiplier trail / ladder | a meter climbs through fixed tiers, each tier changing both count and magnitude | tier values, advance rule | none | tail | high | high (Le Viking 3@×2 → 6@×10 = 20× budget across 4 tiers) [M][31] | one tier-advance beat, 400–800 ms, plus a persistent meter | B | 14 |
| M8 | Multiplicative stacking | multipliers multiply rather than add | which classes multiply, cap | none | **tail only** | extreme — power-law | the only clean route to 10,000×+ | combine pulse 1.0→0.1→1.0 over 400 ms + 1000 ms pre-delay [M] | A | 4 |
| **FEATURE MECHANICS** |
| F1 | Free spins, no persistence | N spins on a second reelset | N, trigger rate, reelset | trigger 1 in 141–1 in 323 typical [M][13][34] | 44–51 % of total RTP at Hacksaw's buy convention [D][31] | high — 99.89 % of variance in one measured build [M][34] | medium | trigger flash 17 ms → 1467 ms burn → 1-frame blackout; intro card 666.7 ms in / 2800 ms hold / 400 ms out [M][33] | B | 20 |
| F2 | Free spins, with persistence | F1 + M2/M5/R12 carried across spins | what persists | as F1 | **strongly feature-weighted** | very high | high | as F1 + persistent HUD | B | 24 |
| F3 | Retrigger | +k spins on m scatters inside the feature | branching factor r = Σ P(m)·k(m) | n/a | lengthens the feature | E[len] = award/(1−r); r must stay < 1 [D] | high — r 0.332→0.525 gave **3.33× more 1000× hits** [M][34] | reuse the trigger beat at ~40 % duration [E] | A | 3 |
| F4 | Feature levels / upgrades | scatter count selects one of k feature variants | k variants, scatter distribution | n/a | splits F between variants | raises variance if the top variant is much richer | high | one extra intro card per level | B | 12 |
| F5 | Wheel | categorical draw over K weighted slices | slice values, weights | n/a | wherever you put the top slice | fully controlled by the top slice: `w·v²` [D] | direct | 2–4 s spin + 1–2 s settle; must be a separate scene | C | 28 |
| F6 | Pick bonus | pick until b-th blank; hypergeometric | tiles N, blanks b, value ladder | n/a | body if flat, tail if one huge tile | medium | medium | 300–600 ms per reveal, player-gated | C | 26 |
| F7 | Fixed jackpot | fixed × bet award on a defined event | value, trigger prob | n/a | one spike | medium | direct (888× at 12 extra reels [M][26]) | reuse the win-tier banner | A | 4 |
| F8 | Progressive jackpot | pooled contribution across all players | contribution rate, seed, tiers | n/a | **removes RTP from the base game** | high but mostly invisible to a single player | direct | dedicated meter + a win scene | D | 60 |
| F9 | Must-drop jackpot | progressive with a forced drop condition | tiers, seeds, drop windows | n/a | Dream Drop: **82 % base + 12 % jackpots = 94 % total** [M][23] | high | direct (€500,000 seed → €10 M cap) [M][23] | jackpot-spin pre-roll before the normal spin [M][23] | D | 70 |
| F10 | Dual / nested feature | a feature inside a feature | nesting depth, entry rate | n/a | compounds | multiplies | large | needs its own transition set | C | 30 |

---

## 2. PAY MODELS — detail

### 2.1 Fixed paylines

| Item | Value | Tag | Src |
|---|---|---|---|
| Evaluation | best combination per line, left→right from reel 1, one win per line, summed | [MEASURED] | [2] |
| SDK sample config | 5 reels × 3 rows, 9 paying symbols (H1–H5, L1–L4), wild, scatter | [MEASURED] | [2] |
| Trigger convention in the same sample | ≥3 scatters in base; **2 scatters retrigger in FS, appearing only on reels 2,3,4** | [MEASURED] | [2] |
| Modern line counts, 2021+ sample (n=34 Hacksaw titles) | 19 lines on 5×5 is the single most common skeleton (26 % of sample); 14–15 lines on 5×4 second | [MEASURED]→[DERIVED] | [31] |
| Hit rate model | `P(line pays) ≈ p^k` per line; expected paying lines ≈ `L·p^k` | [DERIVED] | — |
| Worked value | L=20, p=0.12, k=3 → 20 × 0.001728 = **0.0346 expected line hits/spin** | [DERIVED] | — |
| Multiplier rule | line multipliers **add** across consecutive reels in the SDK | [MEASURED] | [4] |

Lines is the only model where you can price a single symbol's contribution exactly, per line, without a
combinatorial term. That is why it is still the default skeleton for a high-variance 2021+ title with
heavy modifiers: the modifiers supply the variance and the lines supply an auditable base.

### 2.2 Ways — how the count is computed

```
max_ways = rows ^ columns                                    [MEASURED, SDK] [4]
ways(symbol s) = Π over leading consecutive reels c of ( count_s(c) + wilds(c) )
                 stop at the first reel with count 0
pay = paytable[(k, s)] × ways                                [MEASURED, SDK] [4]
```

Two SDK facts most re-implementations get wrong:

1. **"The ways calculation does not account for Wild symbols appearing on the first reel."** [MEASURED] [4]
2. **"Unlike lines calculations where multiplier values are added together for symbols on consecutive
   reels, the total number of ways is instead multiplied by the multiplier value."** [MEASURED] [4]

Derived hit-rate and pay-scale comparison, symbol density `p` per cell, R rows, C reels, k=3 minimum:

| Model | P(k=3 hit) at p=0.12 | E[ways \| 3 reels] | RTP per unit of paytable | Tag |
|---|---|---|---|---|
| 20 fixed lines, 5×3 | 0.0346 | 1 (by definition) | 0.0346 | [DERIVED] |
| Ways, 5 reels × 3 rows | `[1−0.88³]³` = 0.0323 | `(3·0.12/0.3185)³` = 1.203 | 0.0389 | [DERIVED] |
| Ways, 5 reels × 5 rows | `[1−0.88⁵]³` = **0.1053** | `(5·0.12/0.4723)³` = **2.051** | **0.216** | [DERIVED] |

> **Build rule [DERIVED]: moving from 20 lines on 5×3 to all-ways on 5×5 at the same symbol density
> multiplies RTP-per-paytable-entry by 6.2×.** Your paytable must come down by that factor or you will
> ship a 600 % game. And the hit rate triples (3.46 % → 10.5 % for the 3-of-a-kind event alone), which is
> the mechanical reason ways games feel "busy" — the fix is symbol-density shaping per reel (R1/R3), which
> is structurally impossible if you use independent weighted cells (R2).

Real 2021+ ways counts, all [MEASURED]:

| Game | Layout | Ways | Source |
|---|---|---|---|
| Tombstone R.I.P. | 2-3-3-3-2 visible | **108** (2×3×3×3×2, plaque reads `108 WAYS`) | [33] |
| Tombstone R.I.P., after one xSplit | one reel doubled | **216** = exactly 2 × 108 | [33] |
| Mental | 3-2-3-2-3 | 108 betways (180 "default win ways" quoted by the operator) | [15] |
| Punk Rocker, base → fully expanded | 5×3 → 6×6 | **243 → 46,656** (= 6⁶), a **192×** range | [27][D] |
| Le Viking (Hacksaw, 2025) | 6×5 | 15,625 (= 5⁶) | [31] |
| Mayan Stackways (Hacksaw, 2025) | 5×4 + stacks 2–10 high | 1,024 → 100,000 | [31] |

### 2.3 Megaways — reel-height randomisation and the ways range

| Item | Value | Tag | Src |
|---|---|---|---|
| Reels | 6 | [MEASURED] | [24] |
| Symbols per reel | **"Each row can display between 2 and 7 symbols"** | [MEASURED] | [24] |
| Horizontal reel | carries **4 symbols**, adds an extra row to reels **2, 3, 4 and 5** every spin | [MEASURED] | [24] |
| Max ways | 7⁶ = **117,649** | [MEASURED] | [24] |
| Min ways (BTG convention) | 2⁶ = **64** | [DERIVED] | — |
| Min ways (Pragmatic implementation) | **2** — implies heights can reach 1 in that implementation | [MEASURED] | [16] |
| Ways range quoted for a 2023 licensee title | Power of Merlin Megaways: **2 to 117,649** | [MEASURED] | [16] |
| Arithmetic-mean ways, heights uniform on {2..7} | E[∏h] = 4.5⁶ = **8,303.8** | [DERIVED] | — |
| Geometric-mean ways | exp(6·E[ln h]) = 7! = **5,040** exactly | [DERIVED] | — |
| P(all six reels at 7) | (1/6)⁶ = 1 in **46,656** | [DERIVED] | — |
| P(ways ≥ 100,000) | 7 favourable height-vectors out of 6⁶ → 1 in **6,665** | [DERIVED] | — |

> **The headline is 14.2× the mean and 23.3× the geometric mean.** [DERIVED] A Megaways player sees
> ~5,000 ways on a typical spin and 117,649 once in 46,656 spins. Budget your presentation accordingly:
> the ways badge is a *live counter*, and its dynamic range is what sells the mechanic, not its ceiling.

Height randomisation is normally implemented as R3 (a per-reel strip whose stop position also determines
how many cells are exposed), not as an independent draw — that lets you correlate tall reels with rich
symbols, which is the actual volatility knob. [ESTIMATE]

| Megaways title (2021+) | RTP | Max win | P(max win) | Tag | Src |
|---|---|---|---|---|---|
| Power of Merlin Megaways (2023-06-22, Pragmatic) | 96.08 / 95.07 / 94.08 % | 40,000× | **1 in 21,276,596** | [MEASURED] | [16] |

Max-win RTP cost = 40,000 / 21,276,596 = **0.188 pp** = 0.196 % of a 96.08 % RTP. [DERIVED]

### 2.4 Cluster pays — flood fill and minimum size

```
adjacency:  "Neighbours must share the same reel or row, where diagonal
             connections do not count towards the cluster size."           [MEASURED] [3]
algorithm:  "Clusters are found using a Breath First Search (BFS) algorithm." [MEASURED] [3]
minimum:    "A minimum of 5 like-symbols is typical, though this can be
             defined in GameConfig."                                       [MEASURED] [3]
wilds:      "Wild symbols can contribute to multiple clusters, including
             those formed by different symbols."                           [MEASURED] [3]
paytable:   range form ((min,max), symbol) : payout, ranges inclusive       [MEASURED] [3][5]
```

Empirical hit-rate curve across 2021+ cluster titles:

| Game | Grid | Cells | Min cluster | Hit rate | Tag | Src |
|---|---|---|---|---|---|---|
| Fear the Dark (2023, Hacksaw) | 6×6 | 36 | 5 | **42 %** | [MEASURED] | [31] |
| Hand of Anubis (2022, Hacksaw) | 5×6 | 30 | 5 | 36.92 % | [MEASURED] | [31] |
| Sugar Rush 1000 (2024, Pragmatic) | 7×7 | 49 | 5 | **1 in 2.9 = 34.5 %** | [MEASURED] | [13] |
| Le Bandit (2023, Hacksaw) | 6×5 | 30 | 5 | 32.47 % | [MEASURED] | [18] |
| Cash Compass (2022, Hacksaw) | 6×6 | 36 | **6** | **26.02 %** | [MEASURED] | [31] |

> **Build rule [DERIVED]: on a 6×6 grid, raising the minimum cluster from 5 to 6 costs 15.98 pp of hit
> rate — a factor of 0.62.** That single integer is the strongest hit-rate lever in the whole cluster
> family, stronger than grid size (30 → 36 cells at min 5 bought only +9.5 pp, ≈1.6 pp per cell).
> Sugar Rush's 7×7 sitting *below* a 6×6 at the same minimum is symbol-count driven, not geometry driven.

Structural note: cluster geometry sits far below the square-lattice site-percolation threshold
`p_c = 0.5927` at any sane symbol count (8 symbols → per-symbol density 0.125), so cluster sizes decay
exponentially and **the tail of a pure cluster game is thin**. Every 2021+ cluster title that reaches
10,000×+ does it with a multiplier layer (M5/M6), not with the cluster rule. [DERIVED]

### 2.5 Scatter-pays / pay-anywhere / grid all-pays

| Item | Value | Tag | Src |
|---|---|---|---|
| Rule | "award wins based on the total number of like-symbols appearing on the game board. Symbols do not have to be arranged in any order." | [MEASURED] | [5] |
| Typical minimum | **8** like-symbols (or wilds) | [MEASURED] | [5] |
| SDK sample grid | 6-reel, 5-row pay-anywhere tumbling game, 8 paying symbols (4 high, 4 low) | [MEASURED] | [2] |
| Gates of Olympus 1000 (2023-12-04) | 6×5 = 30 cells, **8+ to pay**, RTP 96.50 / 95.51 / 94.50 %, max win 15,000× | [MEASURED] | [14] |
| Sweet Bonanza 1000 (2024) | 6×5, **"eight or more of the same fruit or candy symbol"**, RTP 96.53 %, max 25,000× | [MEASURED] | [28] |
| Money Train 4 (2023-09-20) | 6×6, **"8 to 36 matching symbols anywhere in view"**, RTP 96.1 %, hit 20.14 %, max 150,000× | [MEASURED] | [17] |
| Illustrative count model | 30 cells, per-symbol density 0.11 → E[count] = 3.3, SD = 1.71, 8 is **2.7σ** → P ≈ 0.8 % per symbol per drop, ≈6 % per drop across 8 symbols | [DERIVED] | — |

Scatter-pays exists because it removes reel semantics entirely: no left-to-right rule, no adjacency,
no ways product. That makes it the cheapest model to *evaluate* and the easiest to layer orbs onto —
which is exactly what every 2023+ Pragmatic tumbling title does. The pay model contributes essentially
nothing to the tail; the orbs contribute all of it. [DERIVED]

### 2.6 InfiniReels / Infinity Reels

| Item | Value | Tag | Src |
|---|---|---|---|
| NetEnt InfiniReels start | 3 reels × 3 rows = **27 ways** | [MEASURED] | [25] |
| Reel addition rule | one extra reel "for every winning combo you land" | [MEASURED] | [25] |
| Ways growth | "multiplied by 3 for each new reel that's added" → ways = 3^(3+k) | [MEASURED] | [25] |
| ReelPlay Infinity Reels start | 3 reels × 4 rows; a reel is added when a win lands on the **rightmost** reel | [MEASURED] | [26] |
| Multiplier ladder by FS level | +1× / +2× / +3× / +4× per added reel (levels 1–4) | [MEASURED] | [26] |
| Fixed jackpot | **12 additional reels → 888× stake** | [MEASURED] | [26] |
| Realistic vs theoretical cap (NetEnt title) | 5,000× realistic, 25,000× theoretical | [MEASURED] | [25] |

**The math.** Let `q` = probability the chain continues one more reel. Payout scales geometrically with
reel count (ways ×rows, plus a multiplier ladder). Then

```
P(chain length ≥ k) = q^k
payout(k)          ≈ A · r^k          (r = rows, or rows × multiplier step)
⇒ P(X > x) ∝ x^(−α)   with   α = ln(1/q) / ln(r)                       [DERIVED]
```

For a 3-row NetEnt-style chain (r = 3) with q = 0.40: α = 0.9163 / 1.0986 = **0.834**. α < 1 means the
*mean is infinite* without a cap — which is precisely why these titles ship a hard theoretical cap and a
much lower realistic one. [DERIVED] InfiniReels is not a "long game"; it is a Pareto generator wearing a
reel skin.

**Note on scope:** the two source titles are 2019/2020. The mechanic is still licensed and shipping in
2021+ titles; the constants above are the mechanic definition, not a period design study. [flagged]

### 2.7 Hybrids seen in 2021+ production

| Combination | Example (year) | What the hybrid buys you | Tag |
|---|---|---|---|
| Cluster + tumble + per-cell doubling multiplier | Sugar Rush 1000 (2024) | 34.5 % hit rate **and** 25,000× cap in one model | [MEASURED] [13] |
| Scatter-pays + tumble + collect orbs | Gates of Olympus 1000 (2023), Sweet Bonanza 1000 (2024) | body from tumbles, tail entirely from 2×–1,000× orbs | [MEASURED] [14][28] |
| Megaways + tumble + progressive +1 multiplier | Power of Merlin Megaways (2023) | 40,000× on a purely additive law — at 1 in 21.3 M | [MEASURED] [16] |
| Scatter-pays + hold-and-win | Money Train 4 (2023), Money Cart 4 (2024) | base game is a lobby; all RTP and variance in the respin sub-game | [MEASURED] [17][22] |
| Fixed lines + money-symbol collect | Big Bass Splash (2022) | 10 fixed ways, tail from fish values 2×–5,000× | [MEASURED] [21] |
| Ways + xNudge + xSplit + persistent global multiplier | Tombstone R.I.P. (2022) | 108 ways, 300,000× cap | [MEASURED] [19][33] |
| Cluster + coin/collect + adjacency multipliers | Le Bandit (2023) | 32.47 % hit rate, 10,000× at 1 in 14 M | [MEASURED] [18] |
| Any base model + Dream Drop jackpot layer | Snake Arena Dream Drop | 82 % base + 12 % jackpot = 94 % total | [MEASURED] [23] |

---

## 3. REEL MECHANICS — detail

### 3.1 Physical strips vs independent weighted cells vs weighted-strip-with-stops

| Property | Physical strips (R1) | Independent weighted cells (R2) | Weighted strip selection (R3) |
|---|---|---|---|
| SDK support | `create_board_reelstrips()`; stop position uniform on `[0, len(strip)−1]`; padding above/below the active board [M][7] | not the SDK default | `reelstrip_id = get_random_outcome(conditions["reel_weights"][gametype])` [M][7] |
| Per-reel shaping | full | **none — every reel has identical composition** | full, per reelset |
| Stacks / full-reel symbols | yes | **structurally impossible** | yes |
| Near-miss authoring | yes | **impossible** — only scatter *count* can be teased | yes |
| Forced outcomes | `force_board_from_reelstrips()`; unspecified reels get a random position [M][7] | requires rejection sampling | native |
| Analytic tractability | needs strip enumeration | fully closed-form | mixture of closed forms |
| Full-screen event probability | authorable | vanishing — a 25-cell all-wild board at 5/126 weight is **9.2 × 10⁻³⁶** [M][34] | authorable |
| RNG draws per board | 1 per reel | 1 per cell (25 for 5×5) [M][34] | 1 for the reelset + 1 per reel |

> **Build rule [MEASURED/DERIVED]: if you want stacks, nudges, splits, near-miss anticipation or
> full-reel wilds, you cannot use independent weighted cells.** A production audit of one such build
> found a hard practical base ceiling of **105.97× in 100,000,000 spins** and a theoretical all-wild
> board worth only 4,563.9× against a 10,000× advertised cap. [34]

**Anticipation is a strip/board-level output, not a client inference.** The SDK carries an
`anticipation` field "used for adding a delay to reel reveals", initialised to 0 and incrementing by +1
once the remaining reels could still complete a trigger. [MEASURED] [7] Client consequence in the
reference engine: the first non-zero index flips the reel to `spinType = 'anticipated'` (spin padding
×10 for lines apps, ×18 for ways/cluster apps) and **every reel at or after that index gets
`noStop = true`** — the stop button is disabled, the teaser cannot be skipped. [MEASURED] [32]

Measured anticipation stretch:

| Source | Normal inter-reel gap | Anticipated hold | Ratio | Tag |
|---|---|---|---|---|
| Stake Engine, lines app | 240 ms stop stagger | +1,760 ms | **3.44×** | [MEASURED]→[DERIVED] [32] |
| Stake Engine, ways/cluster apps | 240 ms | padding ×18 vs ×1.25 | **14.4×** | [DERIVED] [32] |
| Tombstone R.I.P., free spins, reel 4 | 341 ms | **2,422 ms** | **7.1×** | [MEASURED] [33] |

Tombstone's anticipation is a **hold at unchanged speed**, not a slow-down: per-frame difference energy
stays in the same 20–55 band for the whole 2.4 s, and the anticipated reel was **reel 4, with reel 5
already at rest**. [MEASURED] [33]

### 3.2 Tumble / cascade

```
1. winning symbols get  explode = True                                   [MEASURED] [6]
2. per reel, count symbols satisfying check_attribute("explode")
3. append that many symbols, counting BACKWARDS from reel_positions      [MEASURED] [6]
4. if padding is used, top_symbols fills the first vacated position      [MEASURED] [6]
```

Refill comes from **the strip directly above the winning positions**, not from a fresh random draw.
That single choice preserves strip-level shaping through the whole cascade chain and is the difference
between an authorable cascade and a slot machine that resets to average on every drop. [MEASURED] [6]

Chain math, with per-drop continue probability `q`:

| q | E[total drops per paid spin] = 1/(1−q) | E[extra drops] | Effective hit-rate multiplier | Tag |
|---|---|---|---|---|
| 0.20 | 1.250 | 0.250 | 1.25× | [DERIVED] |
| 0.345 (Sugar Rush 1000 measured base hit) | **1.527** | 0.527 | **1.53×** | [DERIVED] from [13] |
| 0.45 | 1.818 | 0.818 | 1.82× | [DERIVED] |
| 0.60 | 2.500 | 1.500 | 2.50× | [DERIVED] |
| 0.80 | 5.000 | 4.000 | 5.00× | [DERIVED] |

Cascade variants shipping in 2021+ [MEASURED] [31]:

| Variant | Rule | Volatility effect |
|---|---|---|
| Standard tumble | winners removed, gaps refill | neutral |
| **Super Cascades** | winners **and all non-winning symbols of the same type** removed | thins the strip faster → each subsequent drop is more likely to produce a large cluster → deliberate variance amplifier |
| Row cascade | only the bottom row clears, grid drops one row | slower, longer chains |
| Upward cascade | symbols cascade up | presentation only |
| Sticky redrop | winners **stay**, only gaps refill, until no new win | raises chain length, lowers per-drop value |

Timing signature, from the reference engine's cascade apps (`SYMBOL_SIZE` 80–100 px) [MEASURED] [32]:

| Constant | Normal | Turbo | Unit |
|---|---|---|---|
| `symbolFallOutSpeed` | 3.5 | 7 | px/ms |
| `symbolFallOutInterval` | **20** | 0 | ms between symbols in a column |
| `reelFallOutDelay` | **145** | 145 | ms × reel index |
| `symbolFallInSpeed` | 3.5 | 7 | px/ms |
| `symbolFallInInterval` | **30** | 0 | ms between symbols in a column |
| `reelFallInDelay` | **80** | 80 | ms × reel index |
| `symbolFallInBounceSizeMulti` | 0.50 | 0.25 | × symbol height |
| Fall-in bounce duration @80 px | **267 ms** | **67 ms** | [DERIVED] |
| Full 5-column fall-out ripple | **580 ms** | 580 ms | [DERIVED] |
| Full 5-column fall-in ripple | **320 ms** | 320 ms | [DERIVED] |
| Symbol explosion VFX | **533.3 ms / 16 f** | — | [MEASURED] |

> **Fall-out is staggered 1.81× slower than fall-in (145 vs 80 ms per column).** Symbols leave lazily
> and arrive fast. [DERIVED] Same asymmetry as reel start (145 ms ripple) vs reel stop (240 ms ripple)
> in the lines app — fast in, slow out. [MEASURED] [32]
>
> **Timing collision to plan for:** the multiplier digit roll is 433.3 ms [M] but the fall-in ripple is
> only 320 ms. If your progressive multiplier ticks on every drop, the roll must be compressed to
> ≈200 ms or chains will visibly queue. [DERIVED]

### 3.3 Hold-and-win / lock-and-respin — the length law

Model: L lives, reset to L whenever a new symbol lands; each respin lands ≥1 new symbol with
probability p; the feature ends after L consecutive misses.

```
E[respins]        = ( (1/(1−p))^L − 1 ) / p
E[symbols landed] = p × E[respins]                                        [DERIVED]
```

| p | L=1 respins | L=2 | **L=3** | L=4 | E[symbols] at L=3 | Tag |
|---|---|---|---|---|---|---|
| 0.25 | 1.33 | 3.11 | **5.48** | 8.51 | **1.37** | [DERIVED] |
| 0.35 | 1.54 | 3.91 | **7.55** | 13.1 | **2.64** | [DERIVED] |
| 0.50 | 2.00 | 6.00 | **14.0** | 30.0 | **7.00** | [DERIVED] |
| 0.60 | 2.50 | 8.75 | **24.4** | 62.5 | **14.6** | [DERIVED] |

> **Two build rules [DERIVED].**
> 1. **Feature length is super-linear in p.** Moving p from 0.25 to 0.60 — a 2.4× change — moves
>    expected symbols landed from 1.37 to 14.6, a **10.7×** swing. p is the single most sensitive
>    parameter in the entire hold-and-win family; treat it to 3 decimal places.
> 2. **At p = 0.5, each extra life roughly doubles feature length and therefore feature EV**
>    (2 → 6 → 14 → 30 respins). Adding a 4th life is not a small generosity gesture.
>
> The natural brake is that real p declines as the board fills (fewer free cells). If your
> implementation holds p constant you have built a divergent process. [DERIVED]

Industry constants:

| Studio / family | Lives | Reset condition | Tag | Src |
|---|---|---|---|---|
| Hacksaw (11 of 11 hold-and-win features sampled) | **3** | any new special symbol; Crusher blocks reset to 3 | [MEASURED] | [31] |
| Relax, Money Cart 4 (2024-02-06) | **3** | "3 respins in the tally" resetting to 3 on new cash scatters or special symbols | [MEASURED] | [22] |
| Money Cart 4 grid growth | 6×4 base, **up to 4 additional rows unlock**, then no further expansion | [MEASURED] | [22] |
| Money Cart 4 symbol values | bonus symbols reveal **1× to 10× stake** | [MEASURED] | [22] |
| Money Train 4 special symbol count | **20 modifier types** (Collector, Payer, Sniper, persistent variants, Arms Dealer, Necromancer, Unlocker, Upgrader) | [MEASURED] | [17] |
| Money Train 4 / Money Cart 4 caps | 150,000× / 15,000× | [MEASURED] | [17][22] |
| Money Train 4 buys | 100× (regular Money Cart), **500× (with 1 persistent symbol)** — a 5.0× price for one persistence flag | [MEASURED] | [17] |

**Why hold-and-win concentrates RTP so hard:** the base game becomes a trigger lottery. Money Train 4's
whole 150,000× cap lives inside a sub-game the player enters on 3+ scatters. That is the same structure
as a 50/50 base/feature RTP split, pushed further. [DERIVED]

### 3.4 Expanding reels, nudge, split, upgrade, mystery, sticky

| Mechanic | Rule with numbers | Math effect | Tag | Src |
|---|---|---|---|---|
| **Expanding reels** | Punk Rocker: 5 reels × 3 rows → 6 reels × 6 rows; **243 → 46,656 ways** = 6⁶, a 192× range | ways is multiplicative in unlocked reels; every unlock is a ×row event, so the ways distribution is log-uniform-ish → fat shoulder, not a tail | [MEASURED]/[DERIVED] | [27] |
| **Nudge / xNudge** | wild nudges fully into view; **+1× to that wild's multiplier per nudge step**; observed printed values x11, x12, **x44, x45** | multiple xNudge wilds **multiply**: x44 × x45 = 1,980×; × a global x19 = **37,620×** on a single win | [MEASURED] values / [OBSERVED] multiply rule | [33][31] |
| **Split / xSplit** | one cell reveals 2–4 stacked instances; Mental's Fire Frames split **1–13 positions per spin** | doubles the affected reel's height → ways ×2 per split (108 → 216 observed exactly) | [MEASURED] | [15][33] |
| **xWays (mystery-split hybrid)** | mystery symbol reveals **2–4 matching symbols** and grows the reel | combines R9 and R11: correlated fill **and** ways growth | [MEASURED] | [27] |
| **Symbol upgrade / transform** | Dark Summoning: an Order symbol replaces **itself and 1–9 other symbols** with wilds; Dead by Noon: consecutive multiplier chambers **concatenate digits** (4 then 7 → ×47) | digit concatenation gives a discrete 1→9→99→999 ladder rather than a continuous one — a 10× jump per chamber | [MEASURED] | [31] |
| **Mystery symbols** | k mystery cells all resolve to the **same** symbol | count-variance goes from `k·p(1−p)` (independent) to `k²·p(1−p)` (perfectly correlated) → **variance × k** | [DERIVED] | — |
| **Sticky / persistent** | Le Pharaoh: winning symbols stick, redrop until no new win; Aztec Twist: a full row of one symbol sticks, respins until no expansion | converts independent spins into a positively autocorrelated sequence; raises within-feature variance without touching per-spin RTP | [MEASURED] rules | [31] |
| **Persistent-symbol pricing** | Money Train 4: buying the feature **with one persistent symbol costs 5.0× the plain buy** (500× vs 100×) | one persistence flag is worth 5× the EV of the whole feature | [MEASURED]→[DERIVED] | [17] |

Sticky presentation state machine, all durations [MEASURED] from the reference engine [32]:

| State | Duration | Motion |
|---|---|---|
| Lock-in / open | **2000 ms** | rays 0.32 → **1.72** over 333 ms, then down to 0.20 by 1000 ms |
| Idle pulse (the "this is locked" read) | **1000 ms period**, 2000 ms loop | 1.00 → **1.04 X / 0.92 Y** → 1.00, anti-phase springs at 0.96 X, background radial 1.0 → 1.3 over 2000 ms |
| Reactivation flash | **667 ms / 20 f** | radial 0.10 → **1.00** in 133.3 ms; shine wipe 66.7 → 600 ms |
| Trigger / payout | **2000 ms** | ±20 % wobble, ~5 oscillations; halo 0.60 → 1.60 @1000 ms → 0.60 @1833 ms |

Expanding-wild reference shape [MEASURED] [32]: **1000 ms total**; body deformation only **±4–6 %**; the
drama is the `frame_bottom` curtain travelling **−2288.28 skeleton units = 2.91× skeleton height**
between **333 ms and 833 ms**. Wild renders at **120 % cell width / 130 % cell height**. First third is
wind-up, last sixth is settle.

---

## 4. MULTIPLIER MECHANICS — the tail math, explicitly

### 4.1 The two growth laws

| | Additive | Multiplicative |
|---|---|---|
| Law | `m_k = m₀ + a·k` | `m_k = m₀ · r^k` |
| Sum over an n-step feature | `Σm = n·m₀ + a·n(n−1)/2` → **O(n²)** | `Σm = m₀(rⁿ−1)/(r−1)` → **O(rⁿ)** |
| Tail of the payout, n geometric with continue-prob q | **exponential** — `P(X>x) ≈ e^(−x/θ)` | **power law** — `P(X>x) ∝ x^(−α)` |
| Tail index | n/a | **α = ln(1/q) / ln(r)** |
| Moments | all finite, tail negligible above ~10θ | variance infinite if α ≤ 2; **mean infinite if α ≤ 1** |

**Derivation of α.** Continue each step with probability q, so `P(n ≥ k) = q^k`. Payout after k steps is
`X ≈ A·r^k`, so `k = log_r(X/A)` and

```
P(X > x) = q^(log_r(x/A)) = (x/A)^(ln q / ln r) = (x/A)^(−α),   α = ln(1/q)/ln(r)
```

α as a function of the two knobs you actually set:

| q ↓ / r → | r = 1.2 | r = 1.4 | r = 2.0 | r = 3.0 | Tag |
|---|---|---|---|---|---|
| 0.25 | 7.60 | 4.12 | **2.00** | 1.26 | [DERIVED] |
| 0.35 | 5.76 | 3.12 | **1.51** | 0.96 | [DERIVED] |
| 0.45 | 4.38 | 2.37 | **1.15** | 0.73 | [DERIVED] |
| 0.55 | 3.28 | 1.78 | **0.86** | 0.54 | [DERIVED] |

Reading the table:
- **α > 2** — finite variance. Safe, but you will not reach a 10,000× cap at a sane frequency.
- **1 < α ≤ 2** — finite mean, **infinite variance**. This is where every 2021+ 10,000×–25,000× tumbling
  title lives.
- **α ≤ 1** — infinite mean. **Only shippable with a hard win cap.** The cap is not decoration here; it is
  what makes the integral converge.

Sugar Rush 1000 is the worked case: per-cell multipliers **double** on every subsequent removal (r = 2)
and the base hit rate is 1 in 2.9 = 0.345 → **α = 1.51**, i.e. finite mean, infinite variance,
25,000× cap. [MEASURED] r and q from [13], α [DERIVED].

### 4.2 Where the RTP sits, as a function of α

For a Pareto tail, the RTP mass above a threshold scales as `x^(1−α)`. Ratio of RTP living above 1000×
to RTP living above 10×:

| α | RTP above 1000× ÷ RTP above 10× = 100^(1−α) | Reads as | Tag |
|---|---|---|---|
| 1.0 | **1.000** | log-divergent — every decade holds the same money | [DERIVED] |
| 1.2 | 0.398 | 40 % of the "big win" budget is above 1000× | [DERIVED] |
| 1.5 | **0.100** | 10 % | [DERIVED] |
| 2.0 | 0.010 | 1 % | [DERIVED] |
| 2.5 | 0.001 | 0.1 % | [DERIVED] |
| 3.0 | 0.0001 | 0.01 % — the cap is decorative | [DERIVED] |

Empirical confirmation from a controlled 25,000,000-spin sweep on one production build, all variants
re-calibrated to 96 % RTP [MEASURED] [34]:

| Variant | Multiplier law | Hit rate | P(≥1000×) | P(≥5000×) | P(cap 10,000×) | **RTP above 1000×** |
|---|---|---|---|---|---|---|
| A baseline | +3 per spin, additive | 80.01 % | 1 in 20,956 | 1 in 2.8 M | never | **7.77 %** |
| B | royals pay 5 reels only | **72.25 %** | 1 in 20,627 | 1 in 2.5 M | never | 7.90 % |
| C | minKind 3 → 4 | 73.75 % | 1 in 20,678 | 1 in 2.5 M | never | 7.87 % |
| D | +5 per spin, additive | 80.01 % | 1 in 16,098 | 1 in 1.7 M | never | 10.29 % |
| **E** | **×1.4 per spin, multiplicative** | 80.01 % | **1 in 3,514** | **1 in 102,881** | **1 in 2.27 M** | **60.73 %** |
| **I** | retrigger 2→+8, 3→+15 (branching r 0.332→0.525) | 80.01 % | **1 in 6,296** | 1 in 120,773 | 1 in 735,294 | **35.07 %** |

> **Three results that should govern every build decision [MEASURED] [34]:**
> 1. **Hit-rate levers do nothing to the tail.** B and C each drop hit rate 6–8 pp and leave P(≥1000×)
>    inside noise of baseline.
> 2. **Linear multiplier increases are weak.** +3 → +5 buys only **1.30×** more 1000× hits.
> 3. **Switching additive → multiplicative at identical RTP buys 5.96× more 1000× hits, makes 5000×
>    27× more likely, and makes a previously-unreachable cap reachable.** Retrigger branching is the
>    second-strongest lever at 3.33×.
>
> **Cost of both:** in variant E base-game RTP collapses to 1.64 % and only 0.64 % of spins pay over 1×.
> **Any build that goes multiplicative must split the pay scale (base vs feature) or use separate
> paytables**, or the tail fix guts the base game. [MEASURED] [34]

### 4.3 Multiplier mechanics catalogue with real values

| Type | Game (year) | Values / law | Stacking | Reset scope | Tag | Src |
|---|---|---|---|---|---|---|
| Global, resetting | SDK lines sample | wild multipliers 1×–5× in the free game | additive across a line | per spin | [MEASURED] | [2] |
| Global, persistent | Tombstone R.I.P. FS (2022) | plaque x1 → **x19** across 10 spins, only ever rises | multiplies the xNudge product | per feature | [MEASURED] | [33] |
| Global, persistent | Toshi Video Club (2021) | Daruma +1/+2/+5, +10/+15/+20, +25/+50/+100; Green Daruma ×2–×5 | additive class + multiplicative class | **does not reset between free spins**, only between paid spins | [MEASURED] | [31] |
| Progressive per tumble, additive | Power of Merlin Megaways (2023) | "starts at x1, increases by +1 for each tumble win. The multiplier never resets" in FS | additive | per feature | [MEASURED] | [16] |
| Progressive per cell, multiplicative | Sugar Rush 1000 (2024) | position multiplier starts **x2 after the second tumble**, then **doubles for every subsequent removal**, cap **x1,024 per position** | multiplicative in place, additive across positions in a cluster | resets between base rounds; **never resets in free spins** | [MEASURED] | [13] |
| Progressive, super-buy preload | Sugar Rush 1000 Super Bonus (500×) | preloaded x16 centre / x8 surrounding / x4 next ring / x2 outer ring | as above | — | [MEASURED] | [13] |
| Collect-and-apply orbs | Gates of Olympus 1000 (2023) | multiplier symbols **2× to 1,000×**, "collected and added to the total multiplier value" in FS | **additive** between orbs, multiplicative onto the win | per tumble sequence | [MEASURED] | [14] |
| Collect-and-apply orbs | Sweet Bonanza 1000 (2024) | candy bomb multipliers "random values of up to 1,000×" | additive | per tumble sequence | [MEASURED] | [28] |
| Per-symbol, additive | Wanted Dead or a Wild (2021) | VS wild multiplier **x2–x100**, "multiple VS wilds in one combo have their multipliers added together" | additive | per spin | [MEASURED] | [20] |
| Per-symbol, multiplicative | Tombstone R.I.P. (2022) | xNudge wild **+1× per nudge step**; observed x11/x12/x44/x45 | **multiplicative between wilds** | per spin | [MEASURED]/[OBSERVED] | [33][31] |
| Adjacency multiplier | Le Bandit (2023) | Four-Leaf Clover **×2/×3/×4/×5/×10, adjacent positions only**; Gold Clover multiplies **all** coins | multiplicative onto coins | per cascade | [MEASURED] | [18][31] |
| Reel-multiplier accumulator | Hand of Anubis Underworld (2022) | 5 columns; Green Soul Orbs unlock +3 spins each; Anubis Skulls ×2–×10; cap **x9,999 per column** | additive class + multiplicative class | per feature | [MEASURED] | [31] |
| Reel-multiplier accumulator | Eternal Duel Hades Havoc (2026) | per-reel above grid, start ×1, Relics add, Cyclops multiply, cap **x999** | mixed | per feature | [MEASURED] | [31] |
| Multiplier trail / ladder | Le Viking FS tiers (2025) | Berserk 3 grid multipliers @×2 → Valkyrie 4 @×3 → Ragnarök 5 @×5 → Journey to Valhalla 6 @×10 | ladder scales **count and magnitude together**: 3×2=6 → 6×10=60, a **10× budget swing across 4 tiers** | per tier | [MEASURED]/[DERIVED] | [31] |
| Money-symbol collect | Big Bass Splash (2022) | fish values **2× to 5,000×**; fisherman collects all visible values; **each 4 wilds collected → +10 spins**; multiplier progression **2× → 3× → 10×** | additive collection × stage multiplier | per feature | [MEASURED] | [21] |

> **Universal pattern across accumulator features [DERIVED] [31]: two symbol classes per accumulator —
> one additive, one multiplicative — with the multiplicative class rarer and capped much lower
> (×2–×25) than the additive class (up to ×1,000).** The additive class carries frequency and hit
> feel; the multiplicative class carries the entire tail. If you ship only one class you get either a
> flat game or an unshippable one.

### 4.4 Multiplier timing signature (all [MEASURED] from the reference engine [32] unless noted)

| Event | Scale envelope | Duration | Easing | FX | Sound |
|---|---|---|---|---|---|
| **Multiplier symbol land** | 1.00 → 0.90 → **1.16** → 0.90 → 1.00 | **1000 ms** | 4 segments: `(.61,0,.70,1)` / `(.19,0,.54,1.10)` / `(.25,.05,.75,1)` / `(.33,0,.75,.63)` | radial flash **×5.0** over 200→433 ms, peak 266.7 ms; 8 sparkles at **66.7 ms** stagger; vertical hop ±12–13.6 % of height | `sfx_multiplier_landing` |
| Hold at peak | — | **0 ms** | — | the flash carries the hold, not a scale hold | — |
| **Value increment (digit roll)** | — | **433.3 ms** (out 200 / in 333.3, 200 overlap) | `(.52,.28,.70,.55)` out, `(.30,.07,.62,1)` in | 8 sparkles | `sfx_multiplier_update` |
| **Value upgrade in place** | 1.0 → **2.0** → 1.0 | **800 ms** (600 grow + 200 return) | linear / linear | digits swapped at peak | `sfx_multiplier_up` |
| **Applied to a win** | panel 1.00→0.90→**1.20**→1.00; number 1.00→**1.40**→1.00 | **433.3 ms** | `(.32,−.43,.66,1)` / `(.33,0,.46,1)` / `(.63,0,.81,1.56)` | number peaks **33.3 ms after** the panel and is 0.20 larger | `sfx_multiplier_win` |
| **Reset** | 5-hop decaying bounce | **1000 ms** | Spine-authored | new value slides in over the final 100 ms | `sfx_multiplier_reset` fires at **+300 ms**, not at 0 |
| **Collect — source pop** | 1.00 → 1.01 → 0.90 → **1.16** → 0.90 → 1.00 | **2000 ms** | Spine | shockwave 1.0 → **3.676** over 633 ms | `tumble_win_4` |
| **Collect — travel** | — | **500 ms** | **`quartInOut`** | no trail in the reference SDK | — |
| Collect — inter-item stagger | 0 ms in the SDK; **60–120 ms recommended, total ≤1200 ms, value-ascending** | — | — | — | one tick per arrival [E] |
| **Collect — destination impact** | glyph 0.55 → 1.00 → 0.50 → 0.55 | **1800 ms** | Spine | board scrim `#1b1e28` to **α 0.655** @733 ms; 2 purple flashes; glyph cut-out in 66.7 ms | `sfx_multiplier_explosion_a` |
| Per-win combine pulse | 1.0 → **0.1** → 1.0 | 400 ms (200+200) + **1000 ms pre-delay** | linear | label floats −1 cell over 2000 ms | `sfx_multiplier_combine_a` |
| Global plaque punch (Nolimit, measured in-game) | **1.16×** on the first frame after the value change, monotone decay, **no undershoot** | **317 ms** | — | value is already correct on the punch frame — no digit morph | — [OBSERVED] [33] |

**Ten distinct multiplier sounds exist in the reference engine's sound enum**: `landing`, `up`,
`update`, `combine_a`, `combine_b`, `explosion_a/b/c`, `reset`, `win`. [MEASURED] [32] If your
multiplier has one sound, that is the defect.

---

## 5. FEATURE MECHANICS — detail

### 5.1 Free spins: trigger rate, award size, RTP share

| Game (year) | Trigger | Award | FS frequency | Tag | Src |
|---|---|---|---|---|---|
| Sugar Rush 1000 (2024) | 3/4/5/6/7 scatters | 10/12/15/20/30 spins | **1 in 323** | [MEASURED] | [13] |
| Gates of Olympus 1000 (2023) | **4+** scatters | 15 spins | — | [MEASURED] | [14] |
| Sweet Bonanza 1000 (2024) | **4+** lollipops | 10 spins | — | [MEASURED] | [28] |
| Power of Merlin Megaways (2023) | 4–9 scatters | 10–30 spins | — | [MEASURED] | [16] |
| Mental (2021) | 3 Scorpion scatters on reels 1, 3, 5 | 8 Autopsy spins | **1 in 216** | [MEASURED] | [15] |
| Tombstone R.I.P. (2022) | 3 Hang 'Em High scatters | 8 spins; Boothill scatter on reel 5 upgrades to 10 | **1 in 194** | [MEASURED] | [19] |
| Big Bass Splash (2022) | 3/4/5 scatters | 10/15/20 spins | — | [MEASURED] | [21] |
| Audited production build | 3/4/5 scatters | 10/12/15 spins | **1 in 141.2** | [MEASURED] | [34] |

**RTP share.** Hacksaw's BonusHunt convention (pay 3× the bet, each spin is 5× more likely to trigger)
forces the split algebraically. With cost `c` and trigger multiplier `m`, RTP-neutrality requires:

```
B + m·F = c·(B + F)     ⇒     F/B = (c − 1)/(m − c)                        [DERIVED] [31]
```

| Convention | c | m | F/B | Bonus share of RTP |
|---|---|---|---|---|
| Standard | 3 | 5 | 1.000 | **50.0 %** |
| Chaos Crew 2/3, 2 Wild 2 Die | 5 | 10 | 0.800 | **44.4 %** |

Cross-checked against published RTPs: Le Bandit 49.95 %, Chaos Crew 2 44.4 %, RIP City 50.8 %,
Cursed Seas 49.99 %. [DERIVED] [31] And with `F ≈ R/2`, the trigger rate falls straight out of the buy
price: **bonus trigger ≈ 1 in (2 × standardBuyPrice)**. [DERIVED] [31]

An audited build measured **99.89 % of total per-spin variance living inside a 1-in-141 feature**
[MEASURED] [34]. That is the structural fact behind "high volatility index, feels low volatility":
95.14 % of spins returned less than the stake while the volatility index was 17.544×.

### 5.2 Retrigger — the branching factor

```
r = Σ_m P(m scatters) × k(m)        extra spins per free spin
E[feature length] = award / (1 − r)                                        [DERIVED]
```

| Convention | Rule | Tag | Src |
|---|---|---|---|
| Hacksaw standard | **+2 spins for 2 scatters, +4 for 3** — seen in 9 titles | [MEASURED] | [31] |
| Stormforged outlier | +2/+4/+6/+8 for 3/4/5/6 symbols | [MEASURED] | [31] |
| Sugar Rush 1000 | additional scatters grant **+10/+12/+15/+20/+30** | [MEASURED] | [13] |
| Gates of Olympus 1000 | 3+ additional scatters grant **+5** | [MEASURED] | [14] |
| Big Bass Splash | **each 4 wilds collected → +10 spins** (a collect-driven retrigger, not scatter-driven) | [MEASURED] | [21] |
| Audited build | r = 0.33241 → E[len] = 10.191/0.66759 = **15.27 spins**; measured 15.25 | [MEASURED]+[DERIVED] | [34] |

r must stay strictly below 1.0. A shipped build was measured at **r = 2.140 under a scatter-boost mode**
— super-critical, so every feature ran to the 400-spin hard cap and RTP hit **101,994 %**. [MEASURED]
[34] Always simulate the boosted branching factor, not just the base one.

Feature-length tail at r = 0.332 [MEASURED] [34]: SD 8.17 spins; ≥20 spins 24.2 %; ≥30 spins 7.39 %;
≥50 spins 0.88 %; ≥100 spins 0.0059 %; longest in 3,000,000 features = 185 spins.

### 5.3 Feature levels, wheels, picks

| Mechanic | Math object | Controlling numbers | Variance rule | Tag |
|---|---|---|---|---|
| Feature levels | scatter-count → variant selector | trigger distribution × per-variant EV | raises variance only if the top variant's EV is far above the mix | [DERIVED] |
| Real ladder | Mental: 80× (8–11 Autopsy) / 200× (9–13 Lobotomy) / **1,000× (10–15 Mental Spins)** — a 12.5× price ladder for a 1.3× spin-count ladder | the money is in the *content*, not the spin count | [MEASURED] | [15] |
| Real ladder | Tombstone: 70× Hang 'em High (96.47 % RTP) vs **3,000× Boothill (97.03 % RTP)** — a 42.9× price ladder | | [MEASURED] | [19] |
| Wheel | categorical over K weighted slices | `RTP = Σwᵢvᵢ`, `Var = Σwᵢvᵢ² − (Σwᵢvᵢ)²` | **the top slice owns the variance**: `w·v²` | [DERIVED] |
| Wheel worked example | 1-in-1,000 slice worth 5,000× → var 25,000, SD **158×**. Same 5× of RTP as a 1-in-10 slice worth 50× → var 250, SD **15.8×** | **identical RTP, 10.0× the SD** | [DERIVED] |
| Pick bonus | negative hypergeometric: pick until the b-th blank | E[prize picks before first blank] = **(N−b)/(b+1)** | flat ladders are body, one huge tile is tail | [DERIVED] |
| Pick worked example | N=12 tiles, b=3 blanks → **2.25 prize picks** expected | | [DERIVED] |
| Hacksaw respin-life constant | **3** in 11 of 11 sampled features | — | [MEASURED] | [31] |
| Wheel-based respin | Power of Ten "Whopping Wheels": **3 lives**, reset on wheel hit | — | [MEASURED] | [31] |

### 5.4 Jackpots

| Type | Definition | Numbers | Tag | Src |
|---|---|---|---|---|
| **Fixed** | fixed × bet on a defined event | El Dorado Infinity Reels: **12 additional reels → 888× stake** | [MEASURED] | [26] |
| **Progressive** | pooled contribution across players | contribution is removed from base RTP | — | — |
| **Must-drop (Dream Drop)** | progressive with forced-drop windows, 5 tiers, jackpot pre-roll spin | Mega **seed €500,000 → cap €10 M**; Major seed €25,000 → €50,000; Maxi seed €100; Midi seed €5; Rapid seed €1 | [MEASURED] | [23] |
| Trigger | "At random times you will trigger a Jackpot Spin when you hit the spin button, and this jackpot spin plays out **before** the regular spin. If you land 5 DD symbols on the jackpot spin, you enter the Dream Drop Jackpot Bonus Game" — then guaranteed 1 of 5 from a wheel | [MEASURED] | [23] |
| **RTP split** | **"The base game contributes 82 % RTP, while a full 12 % goes to feed the 5 jackpots, giving you a total RTP of 94 %"** | [MEASURED] | [23] |
| Base-game consequence | the same title's non-jackpot max win is only **2,758×** on a 5×5, 30-line skeleton | [MEASURED] | [23] |

> **Build rule [MEASURED]: a jackpot layer is a 12-percentage-point tax on your base game.** Snake
> Arena's base game runs at 82 % RTP — 14 pp below a standalone modern slot — and its max win drops to
> 2,758×. If you add a jackpot, you are building a *different, much tighter* base game. Do not bolt one
> onto a 96 % base and expect the numbers to work.

### 5.5 Bonus-buy pricing identity (governs every feature you price)

```
buyPrice = E[feature payout in × bet] / RTP_buy                            [DERIVED] [31]
```

| Game / tier | Price | Implied EV | EV ÷ price | Tag |
|---|---|---|---|---|
| Wanted — Great Train Robbery | 80× | ~77× | 0.9625 | [DERIVED] [31] |
| Wanted — Dead Man's Hand | 400× | ~385× | 0.9625 | [DERIVED] [31] |
| Dead by Noon — High-Roller | 1000× | 10,000× ÷ 10.39 = 962.5× | 0.9625 | [DERIVED] [31] |
| Max Win Machine — Super Core | 2100× | 10,000× ÷ 5 = 2000× | 0.9524 + consolation pays | [DERIVED] [31] |
| Sugar Rush 1000 standard | 100× | — | RTP 96.52 % | [MEASURED] [13] |
| Sugar Rush 1000 Super | 500× | — | RTP 96.55 % | [MEASURED] [13] |
| Gates of Olympus 1000 | 100× | — | fixed cost | [MEASURED] [14] |
| Power of Merlin Megaways | 150× | — | — | [MEASURED] [16] |
| Money Train 4 | 100× / **500× (1 persistent symbol)** | — | — | [MEASURED] [17] |
| Le Bandit ladder | 3× (96.28) / 50× (96.36) / 100× (96.30) / 250× (96.40) | — | RTP held ±0.06 pp | [MEASURED] [18] |
| Tombstone R.I.P. | 70× (96.47) / **3,000× (97.03)** | — | | [MEASURED] [19] |
| Mental | 80× / 200× / 1,000× | — | | [MEASURED] [15] |

Two further conventions worth copying [MEASURED]/[DERIVED] [31]:
- **standard bonus price ≈ 10× bet per free spin awarded** (σ ≈ 1.5) — proved by Fear the Dark's
  100×/10-spin and 150×/15-spin tiers, exactly linear with matching RTPs (96.23 / 96.25).
- **"Best of N" wrapper = exactly 2.00× the single price** in 6 of 6 sampled cases, which forces
  `E[max(X₁,X₂,X₃)] = 2.00 × E[X]` — only possible with a tail heavy enough that tripling the draw
  merely doubles the mean. A lighter-tailed feature prices at 1.6–1.8×.

---

## 6. MAX-WIN BUDGET — what the cap actually costs

Reference allocation from the Stake Engine documentation: a properly funded max win consumes about
**1 % of RTP**, i.e. `P(max win) = 0.01 × RTP / maxWinX`. For a 96 % game that is **0.96 pp**. [OBSERVED]
[11] via [34]

| Game (year) | Cap | P(cap) | Cap × P = RTP cost | % of a 96 % RTP | Multiplier law | Tag | Src |
|---|---|---|---|---|---|---|---|
| Chaos Crew 2 (2023) | 20,000× | 1 in 1,700,000 | **1.18 pp** | 1.22 % | additive reel mults | [MEASURED]→[DERIVED] | [31] |
| Mayan Stackways (2025) | 10,000× | 1 in 3,000,000 | 0.33 pp | 0.35 % | additive | [MEASURED]→[DERIVED] | [31] |
| 2 Wild 2 Die (2024) | 15,000× | 1 in 6,000,000 | 0.25 pp | 0.26 % | additive sticky wilds | [MEASURED]→[DERIVED] | [31] |
| Fear the Dark (2023) | 5,000× | 1 in 2,000,000 | 0.25 pp | 0.26 % | cluster | [MEASURED]→[DERIVED] | [31] |
| **Tombstone R.I.P. (2022), base** | **300,000×** | **1 in 130,000,000** | **0.23 pp** | 0.24 % | **multiplicative xNudge × persistent global** | [MEASURED]→[DERIVED] | [19] |
| RIP City (2023) | 12,500× | 1 in 6,000,000 | 0.21 pp | 0.22 % | additive | [MEASURED]→[DERIVED] | [31] |
| Power of Merlin Megaways (2023) | 40,000× | 1 in 21,276,596 | 0.19 pp | 0.20 % | +1/tumble additive | [MEASURED]→[DERIVED] | [16] |
| Dark Summoning (2024) | 10,666× | 1 in 7,000,000 | 0.15 pp | 0.16 % | additive | [MEASURED]→[DERIVED] | [31] |
| Le Bandit (2023) | 10,000× | 1 in 14,000,000 | **0.07 pp** | 0.07 % | adjacency ×2–×10 | [MEASURED]→[DERIVED] | [18] |
| **Tombstone Boothill buy (3,000×, 97.03 % RTP)** | 300,000× | **1 in 16,000 per feature** | 18.75× of a 2,910× EV | **0.64 % of the buy's EV** | multiplicative | [MEASURED]→[DERIVED] | [19] |
| Audited failing build | 10,000× | 1 in 423,600,000 | 0.0024 pp | **0.0025 %** — 407× under-funded | additive, quadratic Σm | [MEASURED] | [34] |

> **Build rules [DERIVED]:**
> - Median observed cap budget = **0.23 pp of RTP**, range 0.07–1.18 pp. The Stake reference (0.96 pp) is
>   at the generous end of real practice, not the middle.
> - A cap funded below ~0.05 pp is decorative. The audited build spent 0.0024 pp and its cap sat at
>   **≈201 player-years** of continuous play at 4 spins/minute.
> - **Cap magnitude and cap cost are almost independent.** Tombstone's 300,000× costs 0.23 pp — the same
>   as RIP City's 12,500×. The cap size is set by the *multiplier law*; the cap cost is set by *how much
>   RTP you choose to allocate*. Those are two different decisions and most builds conflate them.

---

## 7. PRODUCTION COST — what to build first when optimising for speed

| Rank | Mechanic | New Spine anims | New SFX | Engine work | Hrs [E] | Tail value per hour |
|---|---|---|---|---|---|---|
| 1 | **Multiplicative stacking rule (M8)** | 0 (reuse combine pulse) | 1 | a single line in the win evaluator | **4** | **highest — 5.96× more 1000× hits at fixed RTP** [34] |
| 2 | Retrigger tuning (F3) | 0 | 0 | branching-factor constant | **3** | 3.33× more 1000× hits [34] |
| 3 | Global persistent multiplier (M2) | 3 (roll / applied / reset) | 3 | one counter + HUD plaque | **8** | high |
| 4 | Weighted reelset selection (R3) | 0 | 0 | weights table per bet mode | **3** | high — enables a wincap reelset |
| 5 | Progressive per-tumble multiplier (M3) | reuse M2 | 1 | one counter | **6** | high with r > 1 |
| 6 | Cluster pays (P4) | 0 | reuse tumble family (4) | BFS + range paytable | **8** | body only |
| 7 | Ways (P2) | 0 | 0 | product evaluator | **6** | body only |
| 8 | Tumble (R4) | 1 explosion (533.3 ms) | 4 (`tumble_win_1..4`) | refill from strip above | **12** | multiplier carrier |
| 9 | Symbol upgrade / transform (R10) | 1 morph | 1 | conversion table | **10** | medium |
| 10 | Mystery symbols (R11) | 1 reveal | 1 | correlated fill | **12** | medium; ×k variance for free |
| 11 | Sticky / persistent (R12) | 4 (open / idle / reactivate / trigger) | 2 | per-cell state | **14** | high |
| 12 | Multiplier trail (M7) | 2 per tier | 2 | meter | **14** | high |
| 13 | Nudge (R8) | 1 step anim, reused | 1 pitch-rising click | nudge solver + multiplier | **16** | **very high** |
| 14 | Split / xWays (R9) | 1 reveal | 1 | reel-height reflow | **18** | medium |
| 15 | Free spins shell (F1) | 3 (intro / hold / exit) | 3 + a music bed | bet-mode switch | **20** | structural |
| 16 | Megaways (P3) | 1 height reveal | 1 | per-reel height + live ways badge | **20** | medium |
| 17 | Per-symbol multiplier (M4) | 4+ | 3 | value ladder on the symbol | **24** | very high |
| 18 | Per-cell multiplier (M5) | 3 (land / upgrade / apply) | 3 | per-cell grid state | **26** | **very high** |
| 19 | Pick bonus (F6) | 1 per tile type | 3 | separate scene | **26** | medium |
| 20 | Wheel (F5) | 1 spin + 1 settle | 3 | separate scene | **28** | medium |
| 21 | Expanding reels (R7) | reflow only | 1 | full board relayout + camera | **30** | medium |
| 22 | Collect orbs (M6) | 3 (source / travel / impact) | 4 | pathing + ordering | **30** | very high |
| 23 | Hold-and-win (R6) | 5+ | 5 | sub-game state machine | **35** | very high |
| 24 | InfiniReels (P7) | reflow + camera | 2 | unbounded board | **40** | very high |
| 25 | Progressive jackpot (F8) | meter + win scene | 4 | server-side pool | **60** | structural |
| 26 | Must-drop jackpot (F9) | meter + wheel + win scene | 5 | pool + drop scheduler + pre-roll spin | **70** | structural |

> **The cheapest three interventions in the whole taxonomy — multiplicative stacking (4 h), retrigger
> branching (3 h), weighted reelsets (3 h) — are also the three that move the tail most.** Everything
> above rank 10 is presentation. Ship the math levers first, then buy animation with the time you saved.
> [DERIVED] from [34]'s counterfactual sweep + the cost estimates above.

**Sound floor for any mechanic that touches money** (from the reference engine's actual sound enum,
[MEASURED] [32]): 5 reel-stop samples (one per reel index, not one pitched), 5 scatter-stop samples on a
running counter, 4 tumble escalation steps, 10 multiplier events, a separate `sfx_royals_landing` that
is duller than `sfx_symbols_landing`, and 5 dedicated win-tier music beds that **replace** the base loop
rather than layering over it.

---

## 8. CROSS-CUTTING TIMING CONSTANTS

All [MEASURED] from the reference engine [32] unless noted. Turbo divides presentation waits by
`timeScale = 2`.

| Constant | Normal | Turbo | Note |
|---|---|---|---|
| `reelSpinDelay` (start ripple) | **145 ms × reelIndex** | 0 | reel 4 starts 580 ms after reel 0 |
| Inter-reel **stop** stagger, lines app | **240 ms** | 0 (all land together) | fast in, slow out |
| Inter-reel stop stagger, measured in-game (Tombstone) | **341 ms** nominal, **242 ms** on the last reel | n/a | [OBSERVED] [33] |
| Full 5-reel stop sequence | ~1,600 ms | ~160 ms | |
| Press → first reel motion, measured | **42 ms** (bounded 33–50) | n/a | [OBSERVED] [33] |
| Press → all reels at rest, measured | **2,036 ms** | n/a | [OBSERVED] [33] |
| Stop overshoot, measured | **0.00 cells** — post-stop frames pixel-identical | n/a | [OBSERVED] [33] |
| SDK bounce overshoot | 0.30 × symbol height = **36 px**, settle **240 ms** | 0.05 → 6 px, 40 ms | |
| Board at rest → win animation | **388 ms** dead hold | n/a | [OBSERVED] [33] |
| Board at rest → win amount on screen | **1,723 ms** | n/a | [OBSERVED] [33] |
| Motion-blur threshold | **31 px/frame ≈ 1,860 px/s** | same | blur only clears during the settle |
| Universal micro-hold before anything animates | **300 ms** | 150 ms | |
| Win presentation ladder | 0 / 600 / 1,000 / 1,500 / 2,000 / **6,000** / 18,000 / 20,000 / 26,000 / **32,000 ms** | ÷2 | the 2,000 → 6,000 jump *is* the "big win" feeling |
| UI hidden at max-win tier | yes, for the full 32,000 ms | | |
| Roll-up curve, measured | **banded ease-out**, `v = target × (1 − (1−p)^k)`, **k = 3.4 ± 0.2**, band ≈ **4,100 ms** each, **470 ms freeze** on each round threshold (50× / 100× / 500×) | n/a | [OBSERVED] [33] |
| Tier word swap | out **140 ms** → **150 ms with no word and a frozen number** → in **150 ms** oversized-to-normal | n/a | [OBSERVED] [33] |
| Feature trigger, measured | last scatter at rest → **17 ms** → full-screen flash → **1,467 ms** burn → **one-frame blackout** (−63 % luminance) | n/a | [OBSERVED] [33] |
| FS intro card | entrance **666.7 ms** (scale 0.03 → 1.10 → 0.96 → 1.00), hold **2,800 ms** loop, exit **400 ms** | ÷2 | |
| Audio/visual sync | ≤12 ms ideal, 15 ms hard max; measured game fires SFX on the same frame and confirmation sounds ~48 ms **ahead** on button press | | [MEASURED]/[OBSERVED] [32][33] |
| UK regulatory floor | **≥2.5 s per spin cycle**; turbo/quick-spin and autoplay prohibited since **2021-10-31** | | [MEASURED] [32] |
| Flash safety | ≤3 flashes per 1 s window, or flashing area ≤25 % of a 10° field | | [MEASURED] [32] |
| Feedback density ceiling | 3–5 discrete feedback events per second | | [MEASURED] [32] |

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "meta": {
    "scope": "2021-08..2026-08 online slot mechanics",
    "referenceEngine": "Stake Engine open-source math-sdk + web-sdk",
    "confidenceLegend": ["MEASURED", "OBSERVED", "DERIVED", "ESTIMATE"]
  },

  "payModels": {
    "linesExpectedHitsFormula": "L * p^k",
    "linesWorkedExample": { "lines": 20, "cellDensity": 0.12, "minKind": 3, "expectedLineHits": 0.0346 },
    "waysMaxWaysFormula": "rows ^ columns",
    "waysHitFormula": "pow(1 - pow(1-p, rows), minKind)",
    "waysExpectedWaysFormula": "pow(rows*p / (1 - pow(1-p, rows)), minKind)",
    "waysWildsIgnoredOnReel1": true,
    "waysMultiplierIsMultiplicativeNotAdditive": true,
    "waysVsLinesRtpPerPaytableEntryRatio_5x5_vs_20line_p012": 6.24,
    "waysHitRate_5x3_p012": 0.0323,
    "waysHitRate_5x5_p012": 0.1053,
    "waysExpectedWays_5x5_p012": 2.051,
    "realWaysCounts": { "tombstoneBase": 108, "tombstoneAfterOneSplit": 216, "mental": 108, "punkRockerBase": 243, "punkRockerExpanded": 46656, "leViking": 15625, "mayanStackwaysMin": 1024, "mayanStackwaysMax": 100000 },

    "megaways": {
      "reels": 6,
      "symbolsPerReelMin": 2,
      "symbolsPerReelMax": 7,
      "horizontalReelSymbols": 4,
      "horizontalReelAffectsReels": [2, 3, 4, 5],
      "waysMax": 117649,
      "waysMinBtgConvention": 64,
      "waysMinPragmaticImplementation": 2,
      "waysArithmeticMeanUniformHeights": 8303.8,
      "waysGeometricMeanUniformHeights": 5040,
      "pAllReelsAtSeven": 2.1433e-5,
      "oneInAllReelsAtSeven": 46656,
      "oneInWaysAtLeast100k": 6665,
      "headlineToMeanRatio": 14.17,
      "headlineToGeometricMeanRatio": 23.34,
      "reelHeightRevealExtraStopMs": 200
    },

    "cluster": {
      "adjacency": "orthogonal",
      "diagonalsCount": false,
      "algorithm": "BFS",
      "minClusterDefault": 5,
      "wildsJoinMultipleClusters": true,
      "paytableForm": "((minCount,maxCount),symbol):payout, inclusive",
      "hitRateByGrid": {
        "6x6_min5": 0.42,
        "5x6_min5": 0.3692,
        "7x7_min5": 0.345,
        "6x5_min5": 0.3247,
        "6x6_min6": 0.2602
      },
      "min5ToMin6HitRateFactor_6x6": 0.62,
      "hitRatePerExtraCell_min5_pp": 1.6,
      "squareLatticeSitePercolationThreshold": 0.5927
    },

    "scatterPays": {
      "minCountDefault": 8,
      "positionMatters": false,
      "wildsContributeToAnyCount": true,
      "gridExamples": { "gatesOfOlympus1000": [6,5], "sweetBonanza1000": [6,5], "moneyTrain4": [6,6] },
      "moneyTrain4CountRange": [8, 36],
      "illustrativeCountModel": { "cells": 30, "density": 0.11, "expectedCount": 3.3, "sd": 1.71, "sigmaTo8": 2.7, "pPerSymbolPerDrop": 0.008, "pAnySymbolPerDrop": 0.06 }
    },

    "infiniReels": {
      "netentStartReels": 3,
      "netentStartRows": 3,
      "netentStartWays": 27,
      "waysGrowthFactorPerReel": 3,
      "reelplayStartReels": 3,
      "reelplayStartRows": 4,
      "reelplayAddOnRightmostWin": true,
      "multiplierStepByLevel": [1, 2, 3, 4],
      "fixedJackpotAtExtraReels": { "extraReels": 12, "awardXBet": 888 },
      "tailIndexFormula": "alpha = ln(1/q) / ln(rowsOrGrowthFactor)",
      "workedAlpha_q040_r3": 0.834
    }
  },

  "reelMechanics": {
    "boardCreation": {
      "method": "create_board_reelstrips",
      "stopPositionDistribution": "uniform on [0, len(strip)-1]",
      "reelsetSelection": "get_random_outcome(conditions.reel_weights[gametype])",
      "paddingAboveAndBelow": true,
      "forceFunction": "force_board_from_reelstrips",
      "anticipationFieldInitial": 0,
      "anticipationIncrement": 1
    },
    "independentWeightedCellsPenalties": {
      "perReelShapingParameters": 0,
      "anticipationTriggerConditions": 1,
      "stacksPossible": false,
      "fullScreenWildProbability_5x5_w5of126": 9.2e-36,
      "measuredBaseCeilingXIn100MSpins": 105.97
    },

    "tumble": {
      "removalFlag": "explode",
      "refillSource": "strip directly above winning positions",
      "refillDirection": "backwards from reel_positions",
      "paddingFillSymbol": "top_symbols",
      "chainLengthFormula": "1/(1-q)",
      "chainTable": { "0.20": 1.25, "0.345": 1.527, "0.45": 1.818, "0.60": 2.5, "0.80": 5.0 },
      "variants": ["standard", "superCascadeRemovesAllSameType", "rowCascade", "upwardCascade", "stickyRedrop"],
      "symbolFallOutSpeedPxPerMs": 3.5,
      "symbolFallOutSpeedTurboPxPerMs": 7,
      "symbolFallOutIntervalMs": 20,
      "reelFallOutDelayMs": 145,
      "symbolFallInSpeedPxPerMs": 3.5,
      "symbolFallInIntervalMs": 30,
      "reelFallInDelayMs": 80,
      "symbolFallInBounceSizeMulti": 0.5,
      "symbolFallInBounceSizeMultiTurbo": 0.25,
      "fallInBounceDurationMs_80px": 267,
      "fallOutRippleMs_5col": 580,
      "fallInRippleMs_5col": 320,
      "fallOutVsFallInStaggerRatio": 1.8125,
      "symbolExplosionVfxMs": 533.3,
      "multiplierRollMustCompressToMs": 200
    },

    "holdAndWin": {
      "livesIndustryConstant": 3,
      "livesSampleAgreement": "11 of 11 Hacksaw features; Relax Money Cart 4",
      "resetCondition": "any new special/cash symbol lands",
      "expectedRespinsFormula": "(pow(1/(1-p), L) - 1) / p",
      "expectedSymbolsFormula": "p * expectedRespins",
      "respinTable_L3": { "0.25": 5.48, "0.35": 7.55, "0.50": 14.0, "0.60": 24.4 },
      "symbolsTable_L3": { "0.25": 1.37, "0.35": 2.64, "0.50": 7.0, "0.60": 14.6 },
      "respinTable_p050_byLives": { "1": 2.0, "2": 6.0, "3": 14.0, "4": 30.0 },
      "lifeDoublesLengthAtP050": true,
      "moneyCart4BaseRows": 4,
      "moneyCart4MaxExtraRows": 4,
      "moneyCart4SymbolValueRangeXBet": [1, 10],
      "moneyTrain4ModifierTypeCount": 20,
      "persistentSymbolBuyPriceMultiplier": 5.0
    },

    "nudge": { "multiplierPerStep": 1, "observedPrintedValues": [11, 12, 44, 45], "stackingRule": "multiplicative between wilds", "workedProduct_x44_x45_xGlobal19": 37620, "stepDurationMs": [160, 200], "stepEasing": "backOut", "sequenceCapMs": 1200, "compressBeyondStep": 6, "compressedStepMs": 90 },
    "split": { "instancesPerCell": [2, 4], "mentalSplitPositionsPerSpin": [1, 13], "waysEffect": "reel height multiplies, ways multiply by same factor", "observedWaysJump": [108, 216], "revealMs": [300, 400], "instanceStaggerMs": 60, "reflowEasing": "quartInOut" },
    "expandingReels": { "punkRockerBase": [5, 3], "punkRockerMax": [6, 6], "waysRange": [243, 46656], "waysRangeFactor": 192 },
    "symbolUpgrade": { "darkSummoningWildConversionRange": [1, 9], "deadByNoonDigitConcatenationLadder": [9, 99, 999], "morphTotalMs": 360, "morphCrossfadeMs": [200, 260], "morphScaleEnvelope": [1.0, 0.88, 1.12, 1.0] },
    "mysterySymbols": { "allResolveToSameSymbol": true, "countVarianceMultiplier": "k", "revealHoldMs": 300, "instanceStaggerMs": 66.7 },
    "sticky": { "lockInMs": 2000, "lockInRayScale": [0.32, 1.72, 0.20], "lockInRayPeakMs": 333, "idlePulsePeriodMs": 1000, "idleLoopMs": 2000, "idleScaleXY": [1.04, 0.92], "idleAntiPhaseSpringX": 0.96, "reactivationFlashMs": 667, "reactivationRadial": [0.10, 1.00], "reactivationRadialRiseMs": 133.3, "shineWipeMs": [66.7, 600], "triggerPayMs": 2000, "triggerWobblePct": 20, "triggerOscillations": 5 },
    "expandingWild": { "totalMs": 1000, "bodyDeformationPct": [4, 6], "curtainTravelSkeletonHeights": 2.91, "curtainWindowMs": [333, 833], "renderWidthPctOfCell": 120, "renderHeightPctOfCell": 130 },
    "anticipation": {
      "dataDriven": true,
      "paddingMultiplierNormalLines": 1.2,
      "paddingMultiplierNormalWaysCluster": 1.25,
      "paddingMultiplierAnticipatedLines": 10,
      "paddingMultiplierAnticipatedWaysCluster": 18,
      "stretchRatioLines": 3.44,
      "stretchRatioWaysCluster": 14.4,
      "measuredHoldMs": 2422,
      "measuredStretchRatio": 7.1,
      "measuredIsHoldNotSlowdown": true,
      "measuredAnticipatedReelIndex": 4,
      "noStopOnAndAfterAnticipatedReel": true,
      "introMs": 1333.3,
      "loopMs": 1333.3,
      "outMs": 666.7
    }
  },

  "multipliers": {
    "additiveSumFormula": "n*m0 + a*n*(n-1)/2",
    "additiveOrder": "O(n^2)",
    "multiplicativeSumFormula": "m0*(pow(r,n)-1)/(r-1)",
    "multiplicativeOrder": "O(r^n)",
    "paretoTailIndexFormula": "alpha = ln(1/q)/ln(r)",
    "alphaTable": {
      "q0.25": { "r1.2": 7.60, "r1.4": 4.12, "r2.0": 2.00, "r3.0": 1.26 },
      "q0.35": { "r1.2": 5.76, "r1.4": 3.12, "r2.0": 1.51, "r3.0": 0.96 },
      "q0.45": { "r1.2": 4.38, "r1.4": 2.37, "r2.0": 1.15, "r3.0": 0.73 },
      "q0.55": { "r1.2": 3.28, "r1.4": 1.78, "r2.0": 0.86, "r3.0": 0.54 }
    },
    "alphaRegimes": { "finiteVariance": "alpha > 2", "infiniteVarianceFiniteMean": "1 < alpha <= 2", "infiniteMeanRequiresCap": "alpha <= 1" },
    "rtpAbove1000xOverRtpAbove10x": { "1.0": 1.0, "1.2": 0.398, "1.5": 0.100, "2.0": 0.010, "2.5": 0.001, "3.0": 0.0001 },
    "sugarRush1000": { "startValue": 2, "startsAfterTumble": 2, "growth": "double per subsequent removal", "capPerPosition": 1024, "resetsInBaseGame": true, "resetsInFreeSpins": false, "derivedAlpha": 1.51 },
    "sugarRush1000SuperBuyPreload": { "centre": 16, "surrounding": 8, "nextRing": 4, "outerRing": 2 },
    "gatesOfOlympus1000Orbs": { "min": 2, "max": 1000, "stacking": "additive between orbs" },
    "merlinProgressive": { "start": 1, "stepPerTumble": 1, "resetsInFeature": false },
    "wantedVsWild": { "min": 2, "max": 100, "stacking": "additive" },
    "leBanditClover": { "values": [2, 3, 4, 5, 10], "scope": "adjacent positions only" },
    "handOfAnubisColumnCap": 9999,
    "eternalDuelReelCap": 999,
    "leVikingTierLadder": [{ "count": 3, "mult": 2 }, { "count": 4, "mult": 3 }, { "count": 5, "mult": 5 }, { "count": 6, "mult": 10 }],
    "leVikingTierBudgetSwing": 10,
    "bigBassSplashFishValueRange": [2, 5000],
    "bigBassSplashStageMultipliers": [2, 3, 10],
    "bigBassSplashWildsPerRetrigger": 4,
    "bigBassSplashRetriggerSpins": 10,
    "twoClassAccumulatorRule": { "additiveClassMax": 1000, "multiplicativeClassMax": 25 },

    "timing": {
      "landTotalMs": 1000,
      "landScaleEnvelope": [1.0, 0.90, 1.16, 0.90, 1.0],
      "landEasingSegments": ["cubic-bezier(.61,0,.70,1)", "cubic-bezier(.19,0,.54,1.10)", "cubic-bezier(.25,.05,.75,1)", "cubic-bezier(.33,0,.75,.63)"],
      "landRadialFlashScale": 5.0,
      "landRadialFlashWindowMs": [200, 433],
      "landRadialFlashPeakMs": 266.7,
      "landSparkleCount": 8,
      "landSparkleStaggerMs": 66.7,
      "landHopPctOfHeight": [12, 13.6],
      "landPeakHoldMs": 0,
      "incrementDigitRollMs": 433.3,
      "incrementOutMs": 200,
      "incrementInMs": 333.3,
      "incrementOverlapMs": 200,
      "upgradeInPlaceMs": 800,
      "upgradeGrowMs": 600,
      "upgradeReturnMs": 200,
      "upgradeScaleEnvelope": [1.0, 2.0, 1.0],
      "appliedPulseMs": 433.3,
      "appliedPanelEnvelope": [1.0, 0.90, 1.20, 1.0],
      "appliedNumberEnvelope": [1.0, 1.40, 1.0],
      "appliedNumberLagMs": 33.3,
      "resetMs": 1000,
      "resetHops": 5,
      "resetSfxDelayMs": 300,
      "collectSourcePopMs": 2000,
      "collectShockwaveScale": 3.676,
      "collectShockwaveMs": 633,
      "collectTravelMs": 500,
      "collectTravelEasing": "quartInOut",
      "collectStaggerSdkMs": 0,
      "collectStaggerRecommendedMs": [60, 120],
      "collectStaggerTotalCapMs": 1200,
      "collectStaggerOrder": "valueAscending",
      "collectImpactMs": 1800,
      "collectScrimColour": "#1b1e28",
      "collectScrimAlpha": 0.655,
      "collectScrimPeakMs": 733,
      "collectGlyphCutoutMs": 66.7,
      "combinePulseMs": 400,
      "combinePreDelayMs": 1000,
      "combineScaleEnvelope": [1.0, 0.1, 1.0],
      "measuredPlaquePunchScale": 1.16,
      "measuredPlaquePunchSettleMs": 317,
      "measuredPlaquePunchUndershoot": false,
      "distinctMultiplierSfxCount": 10
    }
  },

  "features": {
    "freeSpinTriggerRates": { "sugarRush1000": 323, "mental": 216, "tombstoneRip": 194, "auditedBuild": 141.2 },
    "freeSpinAwards": { "sugarRush1000": [10, 12, 15, 20, 30], "gatesOfOlympus1000": 15, "sweetBonanza1000": 10, "merlin": [10, 30], "mental": 8, "tombstoneRip": [8, 10], "bigBassSplash": [10, 15, 20] },
    "bonusHuntIdentity": "F/B = (c-1)/(m-c)",
    "bonusShareStandard_c3_m5": 0.50,
    "bonusShare_c5_m10": 0.444,
    "triggerFromBuyPrice": "1 in (2 * standardBuyPrice)",
    "featureVarianceShareMeasured": 0.9989,
    "spinsUnderStakeMeasured": 0.9514,
    "volatilityIndexMeasured": 17.544,

    "retrigger": {
      "branchingFormula": "r = sum_m P(m)*k(m)",
      "featureLengthFormula": "award / (1 - r)",
      "hacksawConvention": { "2scatters": 2, "3scatters": 4 },
      "stormforgedConvention": [2, 4, 6, 8],
      "sugarRush1000": [10, 12, 15, 20, 30],
      "gatesOfOlympus1000": 5,
      "bigBassSplashWildDriven": { "wilds": 4, "spins": 10 },
      "measuredR": 0.33241,
      "measuredExpectedLength": 15.27,
      "measuredSdLength": 8.17,
      "lengthTail": { "ge20": 0.2422, "ge30": 0.0739, "ge50": 0.0088, "ge100": 0.000059, "maxIn3MFeatures": 185 },
      "criticalR": 1.0,
      "measuredSuperCriticalFailure": { "r": 2.140, "resultingRtp": 1019.94 }
    },

    "wheel": {
      "rtpFormula": "sum(w_i * v_i)",
      "varianceFormula": "sum(w_i * v_i^2) - rtp^2",
      "topSliceVarianceApprox": "w * v^2",
      "workedA": { "weight": 0.001, "value": 5000, "variance": 25000, "sd": 158.1 },
      "workedB": { "weight": 0.1, "value": 50, "variance": 250, "sd": 15.8 },
      "sdRatioSameRtp": 10.0,
      "spinMs": [2000, 4000],
      "settleMs": [1000, 2000]
    },

    "pickBonus": {
      "distribution": "negative hypergeometric",
      "expectedPrizePicksFormula": "(N - b) / (b + 1)",
      "worked": { "tiles": 12, "blanks": 3, "expectedPrizePicks": 2.25 },
      "revealMsPerTile": [300, 600]
    },

    "jackpots": {
      "fixedExample": { "trigger": "12 extra reels", "awardXBet": 888 },
      "dreamDropTiers": ["Rapid", "Midi", "Maxi", "Major", "Mega"],
      "dreamDropSeedsEur": { "Rapid": 1, "Midi": 5, "Maxi": 100, "Major": 25000, "Mega": 500000 },
      "dreamDropCapsEur": { "Major": 50000, "Mega": 10000000 },
      "dreamDropTriggerSymbolsNeeded": 5,
      "dreamDropPreRollSpin": true,
      "dreamDropGuaranteedTierOnEntry": true,
      "rtpSplitBasePct": 82,
      "rtpSplitJackpotPct": 12,
      "rtpTotalPct": 94,
      "carrierBaseMaxWinX": 2758,
      "jackpotTaxOnBaseGamePp": 12
    },

    "buyPricing": {
      "identity": "buyPrice = E[feature payout] / RTP_buy",
      "observedEvOverPrice": [0.9524, 0.9625, 0.9650],
      "standardBonusPricePerFreeSpinXBet": 10,
      "standardBonusPricePerFreeSpinSigma": 1.5,
      "bestOfWrapperRatio": 2.00,
      "bestOfImpliesTailCondition": "E[max(X1,X2,X3)] = 2.00 * E[X]",
      "lighterTailBestOfRatio": [1.6, 1.8],
      "superToStandardRatioMedian": 2.00,
      "superToStandardRatioRange": [1.50, 3.75],
      "observedPrices": { "sugarRush1000": [100, 500], "gatesOfOlympus1000": [100], "merlin": [150], "moneyTrain4": [100, 500], "leBandit": [3, 50, 100, 250], "tombstoneRip": [70, 3000], "mental": [80, 200, 1000], "wanted": [80, 200, 400], "bigBassSplash": [100] }
    }
  },

  "maxWinBudget": {
    "referenceAllocationPctOfRtp": 1.0,
    "referenceFormula": "P(maxWin) = 0.01 * RTP / maxWinX",
    "observedCapRtpCostPp": { "chaosCrew2": 1.18, "mayanStackways": 0.33, "twoWildTwoDie": 0.25, "fearTheDark": 0.25, "tombstoneRipBase": 0.23, "ripCity": 0.21, "merlin": 0.19, "darkSummoning": 0.15, "leBandit": 0.07, "auditedFailingBuild": 0.0024 },
    "observedCapRtpCostMedianPp": 0.23,
    "observedCapRtpCostRangePp": [0.07, 1.18],
    "decorativeThresholdPp": 0.05,
    "capsAndOdds": {
      "chaosCrew2": { "capX": 20000, "oneIn": 1700000 },
      "mayanStackways": { "capX": 10000, "oneIn": 3000000 },
      "fearTheDark": { "capX": 5000, "oneIn": 2000000 },
      "ripCity": { "capX": 12500, "oneIn": 6000000 },
      "twoWildTwoDie": { "capX": 15000, "oneIn": 6000000 },
      "darkSummoning": { "capX": 10666, "oneIn": 7000000 },
      "leBandit": { "capX": 10000, "oneIn": 14000000 },
      "merlin": { "capX": 40000, "oneIn": 21276596 },
      "tombstoneRipBase": { "capX": 300000, "oneIn": 130000000 },
      "tombstoneRipBoothillFeature": { "capX": 300000, "oneIn": 16000, "buyPriceX": 3000, "buyRtpPct": 97.03, "capShareOfBuyEvPct": 0.64 },
      "mental": { "capX": 66666 },
      "moneyTrain4": { "capX": 150000 },
      "moneyCart4": { "capX": 15000 },
      "sugarRush1000": { "capX": 25000 },
      "sweetBonanza1000": { "capX": 25000 },
      "gatesOfOlympus1000": { "capX": 15000 },
      "bigBassSplash": { "capX": 5000 },
      "wanted": { "capX": 12500 }
    }
  },

  "counterfactualSweep": {
    "simulationSpinsPerVariant": 25000000,
    "calibratedRtpPct": 96,
    "variants": {
      "A_additivePlus3": { "hitPct": 80.01, "oneIn1000x": 20956, "oneIn5000x": 2800000, "rtpAbove1000xPct": 7.77 },
      "B_royalsFiveReelsOnly": { "hitPct": 72.25, "oneIn1000x": 20627, "rtpAbove1000xPct": 7.90 },
      "C_minKind4": { "hitPct": 73.75, "oneIn1000x": 20678, "rtpAbove1000xPct": 7.87 },
      "D_additivePlus5": { "hitPct": 80.01, "oneIn1000x": 16098, "rtpAbove1000xPct": 10.29 },
      "E_multiplicative1p4": { "hitPct": 80.01, "oneIn1000x": 3514, "oneIn5000x": 102881, "oneInCap": 2270000, "rtpAbove1000xPct": 60.73, "baseRtpPct": 1.64 },
      "I_retriggerBoost": { "hitPct": 80.01, "oneIn1000x": 6296, "oneIn5000x": 120773, "oneInCap": 735294, "rtpAbove1000xPct": 35.07 }
    },
    "multiplicativeVsAdditiveTailGain": 5.96,
    "retriggerTailGain": 3.33,
    "hitRateLeverTailGain": 1.02,
    "requiresSplitPayScale": true
  },

  "globalTiming": {
    "reelSpinDelayMs": 145,
    "reelStopStaggerLinesMs": 240,
    "reelStopStaggerMeasuredMs": 341,
    "reelStopStaggerMeasuredLastReelMs": 242,
    "fullFiveReelStopMs": 1600,
    "fullFiveReelStopTurboMs": 160,
    "pressToFirstMotionMs": 42,
    "pressToFirstMotionRangeMs": [33, 50],
    "pressToAllReelsAtRestMs": 2036,
    "measuredStopOvershootCells": 0.0,
    "sdkBounceOvershootPx": 36,
    "sdkBounceSettleMs": 240,
    "sdkBounceOvershootTurboPx": 6,
    "sdkBounceSettleTurboMs": 40,
    "boardAtRestToWinAnimMs": 388,
    "boardAtRestToWinAmountMs": 1723,
    "motionBlurVelocityPxPerFrame": 31,
    "motionBlurVelocityPxPerSec": 1860,
    "universalMicroHoldMs": 300,
    "winTierPresentMs": [0, 600, 1000, 1500, 2000, 6000, 18000, 20000, 26000, 32000],
    "winTierBigJumpFactor": 3.0,
    "uiHiddenAtMaxWin": true,
    "rollupCurve": "target * (1 - pow(1-p, k))",
    "rollupExponentK": 3.4,
    "rollupExponentTolerance": 0.2,
    "rollupBandMs": 4100,
    "rollupThresholdFreezeMs": 470,
    "rollupTierThresholdsXBet": [50, 100, 500],
    "tierWordExitMs": 140,
    "tierWordGapMs": 150,
    "tierWordEntranceMs": 150,
    "triggerLastScatterToFlashMs": 17,
    "triggerBurnHoldMs": 1467,
    "triggerBlackoutFrames": 1,
    "triggerBlackoutLuminanceDropPct": 63,
    "fsIntroEntranceMs": 666.7,
    "fsIntroScaleEnvelope": [0.03, 1.10, 0.96, 1.00],
    "fsIntroHoldLoopMs": 2800,
    "fsIntroExitMs": 400,
    "avSyncIdealMs": 12,
    "avSyncMaxMs": 15,
    "measuredConfirmSoundLeadMs": 48,
    "turboTimeScale": 2,
    "ukMinSpinCycleMs": 2500,
    "ukTurboAndAutoplayBannedSince": "2021-10-31",
    "flashesPerSecondMax": 3,
    "flashAreaMaxPctOf10DegField": 25,
    "feedbackEventsPerSecondMax": 5
  },

  "productionCostHours": {
    "multiplicativeStackingRule": 4,
    "retriggerTuning": 3,
    "weightedReelsetSelection": 3,
    "globalPersistentMultiplier": 8,
    "progressivePerTumbleMultiplier": 6,
    "waysEvaluator": 6,
    "clusterEvaluator": 8,
    "scatterPaysEvaluator": 5,
    "linesEvaluator": 4,
    "symbolUpgradeTransform": 10,
    "tumble": 12,
    "mysterySymbols": 12,
    "stickyPersistent": 14,
    "multiplierTrail": 14,
    "nudge": 16,
    "splitXWays": 18,
    "freeSpinShell": 20,
    "megaways": 20,
    "perSymbolMultiplier": 24,
    "perCellMultiplier": 26,
    "pickBonus": 26,
    "wheel": 28,
    "expandingReels": 30,
    "collectOrbs": 30,
    "holdAndWin": 35,
    "infiniReels": 40,
    "progressiveJackpot": 60,
    "mustDropJackpot": 70
  },

  "soundFloor": {
    "reelStopSamples": 5,
    "scatterStopSamples": 5,
    "tumbleEscalationSteps": 4,
    "multiplierEvents": 10,
    "royalsLandingIsSeparateFromSymbolsLanding": true,
    "winTierMusicBeds": 5,
    "winTierBedsReplaceBaseLoop": true,
    "uiSounds": 2
  }
}
```

---

## GAPS

- **Megaways minimum-ways convention is not settled.** Bonanza states 2–7 symbols per reel [24], which
  gives a 64-ways floor, but Power of Merlin Megaways is published as "2 to 117,649" [16], implying
  1-symbol reels in Pragmatic's licensed implementation. Settle it by reading a licensed 2021+ title's
  in-game ways badge across ~200 spins and recording the minimum observed.
- **Megaways reel-height weighting is unknown.** Every derived Megaways statistic above assumes heights
  are uniform on {2..7} and independent across reels. Real implementations almost certainly weight the
  height distribution and may correlate it with symbol richness. A frame-by-frame log of the ways badge
  over 1,000+ spins of one title would give the empirical height distribution directly.
- **Cluster minimum-size vs hit-rate curve rests on 5 data points from 4 grid shapes.** The
  min5 → min6 factor of 0.62 is a single-grid observation (Fear the Dark vs Cash Compass, both 6×6) and
  the two games differ in symbol count. A controlled simulation sweep (same reels, minCluster 4/5/6/7)
  would replace it with a real curve.
- **No tumble continue-probability `q` is published by any provider.** Every `q` in §3.2 and §4.1 is
  either derived from a published first-drop hit rate (which is not the same thing — refills are not
  fresh boards) or assumed. Measure `q` directly by counting cascade chain lengths in a recording:
  the distribution of chain length is geometric and `q` falls straight out.
- **Hold-and-win landing probability `p` is unpublished for every title.** The length law in §3.3 is
  exact but its input is not. `p` can be recovered from a recording by counting respins and new-symbol
  events across ≥30 features.
- **Fixed-jackpot tier values (mini/minor/major/grand) for the 2024–2026 hold-and-win wave** — the
  Dragon Train / Big Bass Hold & Spinner class — could not be retrieved; both provider pages and the
  catalogue slugs 404'd. A game-info screen capture would settle it in one screenshot.
- **Must-drop timing windows are undocumented.** Dream Drop's tier seeds and RTP split are published
  [23], but the actual must-drop conditions ("drops before X", the scheduler) are not. Only the operator
  integration doc or the regulator submission would have it.
- **Wheel and pick-bonus slice weights are unpublished across the board.** The formulas in §5.3 are
  exact; every worked example is a constructed illustration, not a real wheel. A paytable screenshot
  listing slice values plus a large simulated or recorded sample would give real weights.
- **xNudge multiplicative-stacking rule is [OBSERVED], not [MEASURED].** The printed values x11/x12/
  x44/x45 are frame-measured [33], and the 300,000× cap with 1-in-130,000,000 odds [19] is consistent
  with multiplication, but no provider document states the rule. Confirm from an in-game paytable screen.
- **Mystery-symbol resolution weights are unpublished.** The `variance × k` result in §3.4 assumes all
  mystery cells resolve to one symbol drawn from a single distribution. Some implementations resolve in
  independent groups, which changes the multiplier. Needs a paytable rule statement.
- **Animation timings for Megaways height reveal, InfiniReels reel-append camera, wheel spin/settle and
  pick reveal are all [ESTIMATE].** No recording in the local corpus covers a Megaways, cluster,
  hold-and-win or InfiniReels title (see `references/_corpus/00-reference-recordings-index.md`). Four
  recordings — one per family — would convert roughly 15 estimates in this document into measurements.
- **Production-hour figures are entirely [ESTIMATE]** and are calibrated to a two-person team reusing an
  existing engine. They are useful as *relative* ordering; the absolute numbers should be replaced with
  your own first-project actuals.
- **Stake Engine optimisation-algorithm numerics are not published.** The docs describe the structure
  (2 of 3 among RTP / average win / hit rate per win-type; hit rates must sum to exactly 1) but give no
  example allocations [11]. The repository's example game config files would supply real quotas.

---

## Sources

[1] https://stakeengine.github.io/math-sdk/math_docs/general_overview/
[2] https://stakeengine.github.io/math-sdk/math_docs/sample_section/sample_games/
[3] https://stakeengine.github.io/math-sdk/math_docs/source_section/cluster_info/
[4] https://stakeengine.github.io/math-sdk/math_docs/source_section/ways_info/
[5] https://stakeengine.github.io/math-sdk/math_docs/source_section/scatter_info/
[6] https://stakeengine.github.io/math-sdk/math_docs/source_section/tumble_info/
[7] https://stakeengine.github.io/math-sdk/math_docs/source_section/board_info/
[8] https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/configuration_section/betmode_overview/
[9] https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/configuration_section/betmode_dist/
[10] https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/win_info/
[11] https://stakeengine.github.io/math-sdk/math_docs/optimization_section/optimization_algorithm/
[12] https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/events_info/
[13] https://slotcatalog.com/en/slots/Sugar-Rush-1000
[14] https://slotcatalog.com/en/slots/Gates-of-Olympus-1000
[15] https://slotcatalog.com/en/slots/Mental
[16] https://slotcatalog.com/en/slots/Power-of-Merlin-Megaways
[17] https://slotcatalog.com/en/slots/Money-Train-4
[18] https://slotcatalog.com/en/slots/Le-Bandit
[19] https://slotcatalog.com/en/slots/Tombstone-RIP
[20] https://slotcatalog.com/en/slots/Wanted-Dead-or-a-Wild
[21] https://slotcatalog.com/en/slots/Big-Bass-Splash
[22] https://slotcatalog.com/en/slots/Money-Cart-4
[23] https://slotcatalog.com/en/slots/Snake-Arena-Dream-Drop
[24] https://slotcatalog.com/en/slots/Bonanza-Megaways *(2016 title, used only for the Megaways reel-height constant still in force in 2021+ licensed titles)*
[25] https://slotcatalog.com/en/slots/Gods-of-Gold-Infinireels *(2020, used only for the InfiniReels ways-growth constant)*
[26] https://slotcatalog.com/en/slots/El-Dorado-Infinity-Reels *(2019, used only for the Infinity Reels multiplier ladder and fixed-jackpot constant)*
[27] https://slotcatalog.com/en/slots/Punk-Rocker *(2020, used only for the xWays/expanding-reel ways range)*
[28] https://www.pragmaticplay.com/en/games/sweet-bonanza-1000/
[29] https://www.pragmaticplay.com/en/games/power-of-merlin-megaways/
[30] https://www.bigtimegaming.com/
[31] local — `C:\Users\noski\Desktop\SLOT SKILL\references\mechanics\02-hacksaw-gaming.md`
[32] local — `C:\Users\noski\Desktop\SLOT SKILL\references\feel\06-multiplier-symbol-and-feature-feedback.md`
[33] local — `C:\Users\noski\Desktop\SLOT SKILL\references\_corpus\measurements\tombstone.md`
[34] local — `C:\Users\noski\Desktop\SLOT SKILL\references\_audit\03-current-math.md`
[35] https://stakeengine.github.io/math-sdk/sitemap.xml
