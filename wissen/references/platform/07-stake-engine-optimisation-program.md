# Stake Engine — The Optimisation Program

**Source of record:** `github.com/StakeEngine/math-sdk` @ commit `e2f0db9cf04cb3b0202fa3747ce173a46ac0aa7f`
("Merge pull request #110 from StakeEngine/prob-scale", 2026-08-01). Cloned and read 2026-08-08.
Docs: <https://stakeengine.github.io/math-sdk/> — note `docs.stakeengine.com` does **not** resolve
(DNS NXDOMAIN); the documentation is GitHub Pages built from `docs/` in the same repo.

The optimiser is a self-contained Rust crate at `optimization_program/`, crate name **`PigFarmRust`**
v0.1.0, edition 2021. Total: 1,635 lines `main.rs`, 178 lines `exes.rs`, 21 lines `setup.rs`.
Python wrappers: `optimization_program/run_script.py` (68 lines), `optimization_program/optimization_config.py` (180 lines).

Everything below is quoted from that tree. Where the docs and the code disagree, I say so and the
code wins. I could **not** execute a run — no Rust toolchain on this machine — so §11's console
transcript is reconstructed line-by-line from the `println!` statements in the source and is
labelled as such, not passed off as a captured run.

---

## 1. What it is

A standalone Rust binary that takes a **finished, unweighted set of simulated game rounds** and
assigns each round an integer weight, so that the weighted distribution hits a target RTP, a target
hit rate for each named class of outcome, and a target volatility — while maximising a session-level
player-experience score.

It does **not** touch the paytable, reels, or game logic. The outcome space is frozen before the
optimiser runs. Its entire job is the reweighting step:

> "When results are initially simulated, all possible outcomes are assigned a weight of '1' such
> that any unique simulation is equally likely to be chosen. The purpose of this algorithm is to
> reassign weights for each unique payout such that the discrete set of solutions result in a
> weighted distribution with the correct RTP"
> — `docs/math_docs/optimization_section/distribution_optimization.pdf`, §2

That PDF is the algorithm paper: *"Brute-Forcing Evolution: Optimizing Win Distributions with
Iterative Weighted Sampling"*, **Carrot Gaming, Declan Armstrong**. Stake Engine's math SDK is
derived from Carrot Gaming's engine — which is also why every identifier in the Rust is named after
pigs.

### 1.1 Terminology map (essential — the code and the config use different words)

| Rust / paper | Python config | What it actually is |
|---|---|---|
| **fence** | `conditions` entry / *criteria* | A mutually exclusive bucket of book IDs (e.g. `wincap`, `0`, `freegame`, `basegame`) with its own RTP/hit-rate target |
| **pig** | trial distribution | One candidate weight function for one fence: a sum of 5–15 Gaussians over that fence's payout axis |
| **pig pen** | — | The pool of accepted pigs for one fence (`num_pigs_per_fence` of them) |
| **show pig** | — | One full-game candidate: one pig picked per fence, combined |
| **dress** | `scaling` entry | A (payout range, multiplier, probability) triple that biases weights inside a payout band |
| **bias** | `distribution_bias` | A (payout range, probability) pair biasing where Gaussian *means* are drawn from |
| **PigHeaven** | — | Per-fence generation context (payout axis, target avg win, bet cost) |

---

## 2. The formal problem

### 2.1 Setting

The RGS draws a round by weighted sampling from a lookup table. From the paper, §1:

> "a random integer value is selected using Golang's `crypto/rand` … on the closed interval
> `[0, sum(LUT weights) − 1]`"

so RTP is exactly computable:

```
RTP = (1/W) · Σᵢ wᵢ pᵢ ,   W = Σᵢ wᵢ            (paper Eq. 1)
```

where `pᵢ` is round *i*'s payout multiplier and `wᵢ` its weight.

### 2.2 Decision variables

`w ∈ ℕ^N` — one unsigned 64-bit weight per book ID. `N` is the number of simulated rounds
(the paper says "typically between 500,000 and 1,000,000"; the sample games use 10,000).

### 2.3 Constraints (hard, enforced)

Let the fences be `f = 1…F`, each a disjoint set of book IDs `B_f`, with targets
`rtp_f` (RTP contribution), `hr_f` (hit rate, i.e. 1 in `hr_f` rounds land in this fence), and
`avgwin_f` (mean payout given the fence). The identity is stated in the paper §2.4:

```
M(x) = R(x) · 1/p(x)      i.e.   avgwin_f = rtp_f · hr_f
```

Enforced:

1. **Probability closure.** `Σ_f 1/hr_f = 1`. One fence may set `hr="x"`, and the code solves for it:
   ```rust
   // optimization_program/src/main.rs:110-114
   for mut fence in &mut fences {
       if fence.hr == -1.0 {
           fence.hr = 1.0 / (1.0 - total_prob);
           fence.avg_win = fence.hr * fence.rtp;
       }
   ```
2. **RTP budget closure.** `Σ_f rtp_f = RTP_mode`, asserted Python-side to 5 decimal places:
   ```python
   # optimization_program/optimization_config.py:172-176
   for p in param_conditions:
       param_rtp += p["rtp"]
   assert round(bm_rtp, 5) == round(param_rtp, 5), "Optimization RTP does not match betmode RTP."
   ```
3. **Per-fence mean.** Each fence's weighted mean payout must equal `avgwin_f · bet_cost` exactly.
   This is met **by construction**, not by search — see §3.3.
4. **Fence non-emptiness.** A fence matching zero books is a hard exit (§7).
5. **Volatility band.** `min_m2m < mean/median < max_m2m` per fence. *See §5 — the values you
   configure do not reach this check in this commit.*

### 2.4 Objective (soft, what is actually maximised)

Not RTP error. RTP is a constraint satisfied exactly. The **objective** is a Monte-Carlo estimate of
the probability that a simulated player is at or above `pmb_rtp` after a session, averaged over
several session lengths:

```rust
// optimization_program/src/main.rs:1515-1532
for trial in 0..trials {
    for (spin_index, &test_spin) in test_spins.iter().enumerate() {
        let bank_slice = &banks.slice(s![
            (trial as usize) * (spins as usize)..(trial * spins + test_spin) as usize
        ]);
        let total_bank: f64 = bank_slice.iter().sum();
        if (total_bank / (test_spin as f64 * bet)) >= pmb_rtp {
            success[spin_index] += 1.0;
        }
    }
}

let mut final_score = 0.0;
for i in 0..success.len() {
    final_score += success[i] / (trials as f64) * test_spins_weights[i];
}
```

So:

```
score(w) = Σ_k  test_spins_weights[k] · P( Σ_{j=1}^{S_k} payout_j  ≥  pmb_rtp · S_k · bet )
```

with `S_k = test_spins[k]`, the probability estimated over `simulation_trials` independent players.
Maximising this pushes toward distributions where players *feel* like they break even often — which
is precisely a volatility/tail-shape preference, expressed as a player-experience statistic rather
than a moment.

### 2.5 Output

An integer-weighted lookup table plus 10 ranked candidate distributions. §8.

---

## 3. The algorithm — what the code actually does

The docs and README call it "an experimental genetic algorithm". **It is not a genetic algorithm in
any standard sense.** There is no population that persists across generations, no fitness-proportional
selection, no mutation operator, and no iteration loop. Reading `main.rs`, it is:

> **randomised generation of parametric candidates → exact two-point linear blend to hit the mean →
> rejection sampling on a volatility statistic → random recombination across fences → Monte-Carlo
> ranking → keep the running record-holders.**

The "breeding" is a single deterministic convex combination of one over-paying and one under-paying
candidate. Here is the pipeline in order.

### 3.1 Stage 0 — partition books into fences

`sort_wins_by_parameter` (main.rs:658) walks the fences **in config order** and destructively removes
matching book IDs from the shared lookup table. Three matching modes:

**(a) Exact-payout fence** (`win_type == true`, set when `win_range_start == win_range_end > -1.0`):

```rust
// main.rs:663-677
if fence.win_type {
    let identity_win = fence.identity_condition.win_range_start;
    let keys_to_remove: Vec<u32> = if fence.identity_condition.opposite {
        lookup_table.iter().filter(|(_, result)| result.win != identity_win).map(|(&k, _)| k).collect()
    } else {
        lookup_table.iter().filter(|(_, result)| result.win == identity_win).map(|(&k, _)| k).collect()
    };
```

This is how `wincap` and `0`-win fences work. Such a fence is *degenerate*: one payout value, so no
distribution shaping is needed and its weight is uniform across its books.

**(b) Catch-all fence** (no search keys, `win_range_start == -1.0`): takes every remaining book.

```rust
// main.rs:692-700
if i_c.search.is_empty() && i_c.win_range_start == -1.0 && i_c.opposite == false {
    for (book_id, entry) in lookup_table {
        fence.win_dist.entry(F64Wrapper(entry.win)).or_insert(Vec::new()).push(entry.id);
        // lookup_table.remove(book_id);
    }
}
```

Note the commented-out `remove` — the catch-all does **not** consume its books, so it must be the
last fence in the config or a later fence will double-count.

**(c) Force-search fence** (search keys present, e.g. `{"symbol": "scatter"}`): scans
`force_record_<mode>.json` for entries whose `search` array contains every requested `name=value`
pair, and claims their `bookIds`.

```rust
// main.rs:702-735
for option in force_options {
    let mut condition_satisfied = true;
    for (_i, i_c_key) in i_c.search.iter().enumerate() {
        if i_c_key.value != "None" {
            let search_key_exists = option.search.iter().any(|search_key| {
                search_key.name == i_c_key.name && search_key.value == i_c_key.value
            });
            if !search_key_exists { condition_satisfied = false; break; }
        }
    }
    if i_c.opposite { condition_satisfied = !condition_satisfied; }
    if condition_satisfied {
        for book_id in &option.bookIds { /* claim + remove from lookup_table */ }
    }
}
```

> **Gotcha, verified in source.** A fence whose `search_conditions` is a *range tuple* `(min, max)`
> with `min != max` produces `search == []` **and** `win_range_start != -1.0`. It therefore falls
> into branch (c) with an empty search list, where `condition_satisfied` is initialised `true` and
> never falsified — so it claims **every book in the force record**, ignoring the payout range
> entirely. The range form only works as a payout filter in the degenerate `min == max` case. The
> `ConstructConditions` docstring implies otherwise. Do not use non-degenerate range tuples.

Because this is order-dependent and destructive, the docs' warning is load-bearing:

> "The order of the *conditions* keys matters … a *wincap* simulation will mostly likely also
> correspond to a *freegame* simulation, therefore *wincap* must be called first."
> — `docs/math_docs/optimization_section/optimization_algorithm.md:29`

### 3.2 Stage 1 — generate ancestors per fence

`create_ancestors` (main.rs:936) runs on `threads_for_fence_construction` rayon threads per fence.
Each thread loops, generating a random sum-of-Gaussians weight function over that fence's payout
axis, until it has collected `⌈√(num_pigs_per_fence / threads)⌉` candidates **above** the target mean
and the same number **below**:

```rust
// main.rs:960-962
while (pos_pigs.len() as f64) < (pig_heaven.num_pigs as f64).sqrt()
    || (neg_pigs.len() as f64) < (pig_heaven.num_pigs as f64).sqrt()
```

The trial-distribution form (paper Eq. 5, `G(x) = 1 + Σ Aᵢ …`) appears in code as:

```rust
// main.rs:1262-1268 (get_weights_no_weight_array); identical body at 1317-1323 (get_weights)
let mut weight = amps[norm_index]
    * (1.0
        + 20000.0
            * (1.0 / ((stds[norm_index] * (2.0 * 3.14)).sqrt()))
            * ((2.71_f64).powf(
                -0.5 * ((wins[index] - mus[norm_index]) / stds[norm_index]).powf(2.0),
            )));
```

Three things worth knowing about this line:
- `2.0 * 3.14` and `2.71` are **hardcoded low-precision constants**, not `TAU`/`E`. The curves are
  therefore not exactly Gaussian. It does not matter for correctness — the shape is a free parameter
  and the mean is corrected exactly downstream — but do not expect textbook Gaussian statistics.
- The normalisation is `1/√(σ·2π)`, not `1/(σ√(2π))`. Again: a shape choice, not a bug that
  propagates.
- `20000.0` is an arbitrary amplitude scale relative to the `1.0` floor, which is what gives every
  payout a non-zero minimum weight.

Parameter draws (main.rs:994-1032), alternating between two schemes on even/odd loop counts:

| Parameter | Range |
|---|---|
| number of Gaussians `N` | `rng.gen_range(5..=max_trial_dist)` — floor of 5 is hardcoded |
| `amps` | even loops: integer 1–14; odd loops: `U(0,1)` |
| `mus` | centred on `avg_win` with multiplicative jitter, or drawn from the **bias range** with probability `bias.prob` |
| `stds` | `U(0,1)·30·U(0,1)·std_weight` (even) or `U(0,1)·std_weight` (odd) |

`std_weight` is a self-tuning oscillator that walks between 20 and 400 to keep the pos/neg counts
balanced (main.rs:976-993) — the paper's §2.6.2 describes exactly this.

**Dress (scaling) application** happens here, before the pos/neg split, matching paper §2.5
(`w*_p = C·w_p if p_lower ≤ p ≤ p_upper`):

```rust
// main.rs:1270-1281
for param_index in 0..(params.len() / 3) {
    if let Some(apply_norm_indexes) = apply_parms.get(param_index) {
        if apply_norm_indexes.binary_search(&(norm_index as u16)).is_ok()
            && wins[index] >= params[3 * param_index]
            && wins[index] <= params[3 * param_index + 1]
        {
            weight *= params[3 * param_index + 2];
        }
    }
}
```

`params` is a flat `[lo, hi, factor, lo, hi, factor, …]` array. A dress is applied to a given trial
distribution with probability `dress.prob` (main.rs:1039). A `scale_factor` string ending in `r`
(e.g. `"1.5r"`) means *randomised*: `factor * rng.gen::<f64>()` (main.rs:1042, `parse_scale_factor`
at 1471).

There is also a **hardcoded self-correction**: once one side of the pos/neg pool fills first, the
code injects two synthetic dresses to push subsequent draws toward the other side:

```rust
// main.rs:1112-1129 — pos filled first, so bias toward lower payouts
scale_factor: ScaleFactor::Factor(150.0),
identity_condition_win_range: [pig_heaven.min_win, pig_heaven.avg_win / 2.0],
…
scale_factor: ScaleFactor::Factor(0.0001),
identity_condition_win_range: [pig_heaven.avg_win / 2.0, pig_heaven.max_win],
```

### 3.3 Stage 2 — the "breeding" (the actual optimisation)

This is the whole trick, and it is closed-form. Given a positive candidate with mean `P` and a
negative one with mean `N`, target `T`:

```
T = x·P + (1−x)·N   ⟹   x = (T − N)/(P − N)          (paper Eqs. 2–3)
```

```rust
// main.rs:1426-1442 (combine_distributions)
let weight = (pig_heaven.avg_win - neg_pig.rtp) / (pos_pig.rtp - neg_pig.rtp);
…
new_amps.extend(pos_pig.amps.iter().map(|amp| amp * weight / pos_pig.sum_dist));
new_amps.extend(neg_pig.amps.iter().map(|amp| amp * (1.0 - weight) / neg_pig.sum_dist));

new_stds.extend(&pos_pig.stds);  new_stds.extend(&neg_pig.stds);
new_mus.extend(&pos_pig.mus);    new_mus.extend(&neg_pig.mus);
```

Because Gaussians superpose, concatenating the two parameter sets with amplitudes scaled by `x` and
`1−x` (each divided by its own normalisation `sum_dist`) yields a single distribution whose mean is
*exactly* `T`. **The target mean is never searched for. It is solved.** Everything stochastic in the
algorithm is about *shape*, not about hitting RTP.

Every `(pos, neg)` pair is bred, giving `⌈√n⌉² ≈ n` pigs per fence per thread:

```rust
// main.rs:1169
while pig_count < pos_pigs.len() * neg_pigs.len() {
```

### 3.4 Stage 3 — volatility rejection

Each bred pig is tested on mean-to-median ratio and re-bred until it passes:

```rust
// main.rs:1200-1214
let mut sum_dist: f64 = 0.0;
let mut median = 0.0;
for win_index in 0..pig_heaven.wins.len() {
    sum_dist += weights[win_index];
    if sum_dist >= 0.5 { median = pig_heaven.wins[win_index]; break; }
}
if !(median > 0.0
    && (pig_heaven.avg_win / median <= min_mean_to_median
        || pig_heaven.avg_win / median >= max_mean_to_median))
{
    pig_volatility_satisfied = true;
}
```

Median = the payout at which cumulative probability first reaches 0.5. Higher mean/median = more
right-skewed = more volatile (paper §2.2). Note `median == 0.0` short-circuits to *accepted*.
**This `while` loop has no iteration cap** — an unsatisfiable band hangs the process forever,
printing `Mean to Median {ratio} {min} {max}` every 500 attempts.

### 3.5 Stage 4 — cross-fence recombination and scoring

`create_show_pigs` (main.rs:520) draws one pig uniformly at random from each fence's pen, sums their
weights scaled by that fence's probability `1/hr_f`, and scores the combination:

```rust
// main.rs:583-629 (abridged)
for fence in fences {
    if fence.win_type {
        if let Some(index) = win_dist_index_map.get(&F64Wrapper(fence.avg_win)) {
            weights[*index] += 1.0 / fence.hr;
        }
    } else {
        let pig_index = rng.gen_range(0..=pig_pens[non_win_type_count].len() - 1) as usize;
        pig_indexes.push(pig_index);
        …
        weights[*index] += weights_from_pigs[non_win_type_count][n] / fence.hr;
    }
}
score = run_simulation(&sorted_wins, &weights, test_spins[test_spins.len() - 1], trials, …);
```

Selection is a **record-holder filter**, not a population:

```rust
// main.rs:647-653
if score != 0.0 && score >= best_score {
    best_score = score;
    show_pigs.push(ShowPig { pig_indexes, success_score: score })
}
```

Only candidates that match or beat the running best are retained. `num_show_pigs` is the number of
*draws*, not the number kept. In practice a handful per thread survive. There is no crossover or
mutation between show pigs — each is an independent uniform draw.

Finally the survivors are sorted descending and the top 10 are re-evaluated with a higher-resolution
per-spin success curve and written out (main.rs:223, 261-263).

### 3.6 Stage 5 — weights to integers

```rust
// main.rs:304-308 (degenerate fences) and 324-328 (shaped fences)
value.weight = ((1.0 / fence.hr / (book_id_list.len() as f64)) * (2_f64.powf(50.0) as f64)) as u64;
…
value.weight = (weight * (2_f64.powf(50.0) as f64)) as u64;
```

Probabilities are scaled by **2⁵⁰ = 1,125,899,906,842,624** and truncated. Since Σ probabilities ≈ 1,
Σ weights ≈ 2⁵⁰ ≈ 1.13 × 10¹⁵, comfortably inside `u64::MAX` (1.8 × 10¹⁹) — which
`utils/rgs_verification.py:127` then asserts. **Any book whose probability is below 2⁻⁵⁰ ≈ 8.9 × 10⁻¹⁶
truncates to weight 0 and becomes unreachable.**

Books claimed by no fence keep their *input* weight (typically 1) and are still written to the output
LUT — negligible against 2⁵⁰, but non-zero.

---

## 4. Input artefacts

All paths are relative to `<path_to_games>/<game_name>/library/`.

### 4.1 `lookup_tables/lookUpTable_<mode>.csv` — required

Headerless CSV, three columns, **integer** payout in hundredths:

```
id,weight,win_in_cents
1,1,0
2,1,150
3,1,500000
```

```rust
// optimization_program/src/exes.rs:92-104, 141-160
#[derive(Debug, Deserialize)]
pub(crate) struct LookUpTableInput { pub id: u32, pub weight: u64, pub win: u64 }
…
let record_float = LookUpTableEntry{ id: record.id, weight: record.weight, win: record.win as f64 / 100.0 };
```

The **input `weight` column is read but never used** by the algorithm — it is overwritten for every
book that belongs to a fence. Feeding all-1s is correct and is what the SDK does.

RGS format rules the optimiser's output must satisfy (`utils/rgs_verification.py:113-116`):
payout must be a non-negative integer, non-zero payouts must be `>= 10`, and **all payouts must be
multiples of 10** — i.e. payout multipliers are quantised to 0.1×.

### 4.2 `forces/force_record_<mode>.json` — required (loaded unconditionally)

```rust
// exes.rs:22-27
pub struct SearchResult {
    pub search: Vec<SearchKey>,   // SearchKey { name: String, value: String }
    pub timesTriggered: u32,
    pub bookIds: Vec<u32>,
}
```

An array of these. This is the searchable index that lets a fence say "all rounds where
`symbol == scatter`". `load_force_options` calls `.expect("Unable to open force file")` — the file
must exist even if no fence uses search keys.

### 4.3 `configs/math_config.json` — required

Generated by `make_temp_math_config` in `src/write_data/write_configs.py:74`, whose own docstring
says:

> "This is a temporary function who's only purpose is to generate a math_config.json file which is
> directly compatible with with existing optimization script. Will be reformatted when the new
> algorithm is implemented."

Schema, from `exes.rs:36-95`:

```jsonc
{
  "game_id": "0_0_lines",
  "bet_modes": [ { "bet_mode": "base", "cost": 1.0, "rtp": 0.967, "max_win": 5000.0 } ],
  "fences":  [ { "bet_mode": "base", "fences": [ {
      "name": "wincap",
      "avg_win": "5000.0",              // string-encoded numbers throughout
      "hr": "3.5",                      // or the literal "x" for the free variable; optional
      "rtp": "0.001",                   // optional
      "identity_condition": {
        "search": [ { "name": "symbol", "value": "scatter" } ],
        "opposite": false,
        "win_range_start": 5000.0,
        "win_range_end": 5000.0
      },
      "min_mean_to_median": null,       // Option<String> — NEVER written by the SDK
      "max_mean_to_median": null        // Option<String> — NEVER written by the SDK
  } ] } ],
  "dresses": [ { "bet_mode": "base", "dresses": [ {
      "fence": "basegame",
      "scale_factor": "1.2",            // trailing "r" ⇒ multiply by U(0,1)
      "identity_condition_force": null,
      "identity_condition_win_range": [1.0, 2.0],
      "prob": 1.0
  } ] } ],
  "bias":    [ { "bet_mode": "base", "bias": [ { "criteria": "basegame", "range": [2.0, 3.0], "prob": 0.5 } ] } ]
}
```

Every numeric field inside `fences` is a **string**; `dresses.scale_factor` is a string; the ranges
are float arrays. Getting this wrong produces a serde parse failure, not a helpful message.

### 4.4 `optimization_program/src/setup.toml` — the run config

Written fresh by `run_script.py` before each mode. Checked-in example
(`optimization_program/src/setup.toml`, verbatim):

```toml
num_show_pigs = 5000
num_pigs_per_fence = 10000
min_mean_to_median = 4
max_mean_to_median = 8
pmb_rtp = 1.0
simulation_trials = 5000
test_spins = [ 10, 20, 50,]
test_spins_weights = [ 0.6, 0.2, 0.2,]
score_type = "rtp"
max_trial_dist = 15
game_name = "0_0_scatter"
path_to_games = "../games/"
run_1000_batch = false
bet_type = "bonus"
threads_for_fence_construction = 20
threads_for_show_construction = 20
```

### 4.5 Directories that must exist

`library/optimization_files/` and `library/publish_files/` — the Rust calls `File::create(...).unwrap()`
and panics if the parent directory is missing. `OutputFiles.setup_output_directories`
(`src/config/output_filenames.py:24-52`) creates them Python-side.

---

## 5. Configuration parameters — complete reference

Every field in `SetupConfig` (`optimization_program/src/setup.rs`), with what it actually controls.
**"Effective" = whether it reaches a decision in this commit.**

| Field | Type | Sample | Effective | What it controls |
|---|---|---|---|---|
| `game_name` | String | `"0_0_lines"` | yes | Directory under `path_to_games`. Injected by `run_script.py` from `game_config.game_id`. |
| `bet_type` | String | `"base"` | yes | Which bet mode to optimise. Selects the `fences`/`dresses`/`bias` block and the LUT/force filenames. |
| `path_to_games` | String | `"../games/"` | yes | Relative to `optimization_program/` (the Rust's cwd). Hardcoded by `run_script.py`. |
| `num_show_pigs` | u32 | 5000 | yes | Number of full-game candidate combinations *drawn and scored*. Not the number retained (§3.5). Divided by `threads_for_show_construction` per thread. |
| `num_pigs_per_fence` | u32 | 10000 | yes | Trial distributions generated per fence. Per thread the code targets `√(num_pigs_per_fence / threads)` positives and the same negatives, then breeds all pairs. |
| `min_mean_to_median` | f64 | 4 | **NO** | Intended volatility floor. Passed into `create_show_pigs` (main.rs:216) where it is **never referenced**. See note below. |
| `max_mean_to_median` | f64 | 8 | **NO** | Same — dead in this commit. |
| `pmb_rtp` | f64 | 1.0 | yes | The bank-to-stake ratio a simulated session must reach to count as a success. `1.0` = break even. Higher values prefer more volatile distributions (paper §2.3). |
| `simulation_trials` | u32 | 5000 | yes | Simulated players per candidate. Directly multiplies runtime. |
| `test_spins` | Vec\<u32\> | `[50,100,200]` | yes | Session lengths at which success is measured. **Must be ascending** — the `banks` buffer is sized from the last element (main.rs:552-553) and slicing past it panics. |
| `test_spins_weights` | Vec\<f64\> | `[0.3,0.4,0.3]` | yes | Blend weights for the per-length success rates. **Must be the same length as `test_spins`** — indexed by `success.len()` at main.rs:1529, no bounds check. Should sum to 1 for the score to read as a probability; not enforced. |
| `score_type` | String | `"rtp"` | **NO** | Declared in `setup.rs:11`. `grep` over `main.rs`, `exes.rs` finds **zero** other occurrences. Purely vestigial. |
| `max_trial_dist` | u32 | 15 | yes | Upper bound on Gaussians per trial distribution: `rng.gen_range(5..=max_trial_dist)`. The lower bound 5 is hardcoded. More curves = more shape freedom, more cost per evaluation. |
| `run_1000_batch` | bool | false | **NO** | Threaded from `main` → `run_farm` (main.rs:44, 64) and never used in the body. Vestigial. |
| `threads_for_fence_construction` | u32 | 20 | yes | Rayon pool for Stage 1–3. Integer-divides `num_pigs_per_fence`. |
| `threads_for_show_construction` | u32 | 20 | yes | Rayon pool for Stage 4. Integer-divides `num_show_pigs`. **If `num_show_pigs / threads < 2` you get a divide-by-zero panic** at main.rs:575 (`(p + 1) % (num_pigs / 2)`). |

> **The mean-to-median band is not configurable in this commit.** The check at main.rs:1209-1212 uses
> `fence.min_mean_to_median` / `fence.max_mean_to_median`, which `parse_fence_info` (main.rs:859-871)
> reads from the *per-fence* JSON fields with defaults:
> ```rust
> let min_mean_to_median = fence.min_mean_to_median.clone().unwrap_or(String::from("0")).parse::<f64>().unwrap();
> let max_mean_to_median = fence.max_mean_to_median.clone().unwrap_or(String::from("10")).parse::<f64>().unwrap();
> ```
> and `make_temp_math_config` in `src/write_data/write_configs.py:112-138` **never emits those two
> fields**. So every fence gets the band `(0, 10)` regardless of the `min_m2m=4, max_m2m=8` you pass
> to `ConstructParameters`. If you want the band to bite, you must inject `min_mean_to_median` /
> `max_mean_to_median` as strings into each fence object in `math_config.json` yourself. I verified
> this by grep on both files; I have not confirmed whether it is intentional.

### 5.1 Parameters set outside `setup.toml`

- **Number of output candidates: hardcoded 10.** `let num_pigs = 10;` (main.rs:261). If fewer than 10
  show pigs survive the record-holder filter, `show_pigs[pig_index]` panics with an index-out-of-bounds.
- **Win-range report buckets: hardcoded 15 bands** (main.rs:392-408), fixed at
  `0–0.1, 0.1–1, 1–2, 2–3, 3–5, 5–10, 10–20, 20–50, 50–100, 100–200, 200–500, 500–1000, 1000–2000,
  2000–3000, 3000–5001`. Payouts above 5001× fall into no bucket and are silently omitted from the
  report (they are still in the LUT).
- **Weight scale: 2⁵⁰**, hardcoded.
- **Gaussian count floor: 5**, hardcoded.

---

## 6. How targets are specified

All target specification goes through `ConstructConditions`
(`optimization_program/optimization_config.py:88`):

```python
class ConstructConditions:
    def __init__(self, rtp: float = None, av_win: float = None, hr: float = None, search_conditions=None):
        if rtp is None or rtp == "x":
            assert all([av_win is not None, hr is not None]), \
                "if RTP is not specified, hit-rate (hr) and average win amount (av_win) must be given. "
            rtp = round(av_win / hr, 5)
        none_count = sum([1 for x in [rtp, av_win, hr] if x is None])
        assert none_count <= 1, "Criteria RTP is ill defined."
```

### 6.1 RTP

Per fence, as `rtp=`. The sum across fences must equal the bet mode's `rtp` exactly (5 dp).
Whole-game RTP is therefore *allocated*, not searched: you decide the split and the optimiser makes
each piece land.

Sample from `games/0_0_lines/game_optimization.py`, base mode: `0.001 + 0 + 0.367 + 0.599 = 0.967`,
matching `GameConfig.rtp = 0.9670`.

### 6.2 Hit rate

Per fence, as `hr=` (1-in-N). Exactly one fence per mode may use `hr="x"`, which is resolved from the
closure constraint (§2.3). The docs:

> "You will notice that for the *0 win* conditions in the sample game the hit-rate is undefined (*x*),
> this is allowed because it is a free-variable. Since all hit-rates of all win-types must sum to be
> exactly 1, we are able to deduce the hit-rate using 1 - (sum of all other win-type allocations)."
> — `docs/math_docs/optimization_section/optimization_algorithm.md:27`

If you supply `rtp` and `av_win` but not `hr`, the Rust derives it (main.rs:815-823):

```rust
if hr_str != "x" && (hr > 0.0) & (rtp > 0.0) { avg_win = hr * rtp; }
if hr_str != "x" && (hr > 0.0) & (avg_win > 0.0) { rtp = avg_win / hr; }
if hr_str != "x" && hr < 0.0 && (rtp > 0.0) & (avg_win > 0.0) { hr = avg_win / rtp / bet_amount }
```

Note the third line divides by `bet_amount` and the first two do not — units are inconsistent between
the derivation paths. For a `cost = 1.0` base mode this is invisible; for a bonus buy at `cost = 100`
it matters. Supply two of the three explicitly rather than relying on derivation.

> **`hr="x"` is not the only way to become the free variable.** Any fence that falls through all three
> derivation branches leaves `hr == -1.0` and is picked up by the fix-up at main.rs:110. The sample
> `0_0_lines` base mode relies on this: its `"0"` fence is `ConstructConditions(rtp=0, av_win=0,
> search_conditions=0)` with **no `hr` at all**. Every branch requires `rtp > 0.0`, so none fires,
> `hr` stays `-1.0`, and the fence is silently made the free variable. Traced through: the other
> three fences contribute `1/5,000,000 + 1/200 + 1/3.5 = 0.290715` to `total_prob`, so the `"0"` fence
> receives `hr = 1/(1 − 0.290715) = 1.4099` — a 70.9% no-win rate — and `avg_win = hr × 0 = 0`. This
> is clearly the intent, but it is implicit. **Consequence: a fence you forgot to give an `hr` becomes
> a second free variable, and with two of them the probability closure breaks with no error.** Always
> give every fence either an explicit `hr` or an explicit `hr="x"`, and never more than one `"x"`.

### 6.3 Max win

There is no `max_win` target parameter. `BetMode.max_win` *is* deserialised (`exes.rs:43`) and then
**never read** — the max win used internally is derived per fence from the actual payout array
(main.rs:143). Max win is instead controlled as a fence:

```python
"wincap": ConstructConditions(rtp=0.001, av_win=wincaps["base"], search_conditions=wincaps["base"]).return_dict()
```

`search_conditions = 5000.0` (a scalar) makes it a degenerate exact-payout fence. `hr` is omitted, so
the Rust derives `hr = av_win / rtp / bet_amount = 5000 / 0.001 / 1.0 = 5,000,000`. **Max-win
frequency is set by choosing its RTP allocation:** `hr_maxwin = maxwin / rtp_maxwin / cost`.
Want 1-in-2,000,000 at 5000×? Allocate `rtp = 5000/2e6 = 0.0025`.

### 6.4 Volatility

Two levers, one of which is currently inert:

1. **Mean-to-median band** — the paper's headline volatility control (§2.2). See the §5 warning: not
   reachable from `ConstructParameters` in this commit.
2. **`pmb_rtp` + `test_spins`** — reachable and effective. Raising `pmb_rtp` above 1.0 rewards
   distributions where sessions occasionally end far ahead; shortening `test_spins` rewards
   frequent small wins.

Plus the shaping levers, which move volatility indirectly:

3. **`scaling` / dresses** — multiply weights inside a payout band:
   ```python
   {"criteria": "freegame", "scale_factor": 0.5, "win_range": (20, 50), "probability": 1.0}
   ```
   The docs' caution is real:
   > "biasing particular ranges by a significant amount can be lead to a lower likelihood of a
   > randomly assigned distribution being accepted, so its effect should be used carefully."
4. **`distribution_bias` / `ConstructFenceBias`** — biases where Gaussian *means* are drawn:
   ```python
   ConstructFenceBias(applied_criteria=["freegame"], bias_ranges=[(200.0, 350.0)], bias_weights=[0.3])
   ```
   With probability 0.3, a curve's `μ` is drawn uniformly from 200–350× instead of near the fence
   mean (main.rs:1003-1005, 1021-1023). **`verify_optimization_input` does not validate bias criteria
   names** — the function ends on a bare comment `# Verify bias criteria is valid` with no code. A
   typo silently yields `BiasJson { criteria: "", range: [0.0, 0.0], prob: 0.0 }` (main.rs:170-174)
   and no bias at all.

### 6.5 Hit rate for specific *features*

`search_conditions` as a dict routes through the force record:

```python
"freegame": ConstructConditions(rtp=0.367, hr=200, search_conditions={"symbol": "scatter"}).return_dict()
```

= "rounds where the force record recorded `symbol=scatter` should occur 1-in-200 and carry 0.367 of
total RTP". This is the mechanism the paper calls sub-game-type optimisation (§2.4) and it is the
optimiser's single most useful capability.

---

## 7. Conflicting and infeasible targets

There is **no soft-constraint machinery and no relaxation**. Every conflict is either a hard assert,
a hard exit, or a hang. Ranked by where you hit them:

| Condition | Where | Behaviour |
|---|---|---|
| `Σ rtp_f ≠ rtp_mode` | Python, `optimization_config.py:176` | `AssertionError: Optimization RTP does not match betmode RTP.` Before any simulation. |
| Optimisation mode name ≠ any bet mode name | Python, `:164` | `AssertionError: bet_mode name and optimization mode names do not match.` |
| A `Distribution` criteria has no matching `conditions` key | Python, `:169` | `AssertionError: Distribution criteria must match 'conditions' keys` |
| Missing `conditions`/`scaling`/`parameters` key | Python, `:154-156` | `AssertionError` |
| Fewer than two of {rtp, av_win, hr} | Python, `:98-102` | `AssertionError: Criteria RTP is ill defined.` |
| Two fences resolve to the free variable | — | **Not detected.** `total_prob` omits both; both receive the same derived `hr`; the probability closure silently breaks. Note this happens not only with two `hr="x"` entries but with any fence that falls through all three derivation branches (see §6.2). |
| A fence matches zero books | Rust, `main.rs:740-779` | Diagnostic to stderr then `std::process::exit(1)`: <br>`optimizer fence '<name>' matched 0 books after prior fences were assigned. Search: [...], payout range: ..., opposite: ... Fence identity conditions must be populated and mutually exclusive, or an earlier overlapping fence may consume all matching book IDs.` |
| Degenerate fence's `avg_win` not present in the LUT | Rust, `main.rs:183-188` | `panic!("fence.avg_win {} not found in lookup table")`. This is what you get when the sim never produced a max win. |
| Target RTP unreachable from the simulated payout set | Rust, `main.rs:964-975` | After `num_pigs_per_fence/threads × 100` failed draws: `ERROR: create_ancestors failed to converge after {n} iterations. pos_pigs={a}/{b}, neg_pigs={c}/{d}. Target avg_win={x}, fence RTP may be unreachable from sim distribution.` then `exit(1)`. Preceded by a `RTP too low...` / `RTP too high...` hint after `5 × num_pigs` loops (main.rs:1151-1163). |
| Volatility band unsatisfiable | Rust, `main.rs:1172` | **Infinite loop, no cap.** Prints `Mean to Median {ratio} {min} {max}` every 500 attempts. Kill the process. (Currently masked by the band being effectively `(0,10)` — see §5.) |
| `num_show_pigs / threads_for_show_construction < 2` | Rust, `main.rs:575` | Divide-by-zero panic. |
| Fewer than 10 surviving show pigs | Rust, `main.rs:273` | Index-out-of-bounds panic in `print_information`. |
| `test_spins_weights` shorter than `test_spins` | Rust, `main.rs:1529` | Index panic. |
| Bias criteria name typo | — | **Silently ignored.** No bias applied. |

**The key structural point.** Because the mean is hit by exact algebraic blending, "infeasible RTP"
does not mean "the optimiser converged to something close". It means the code could not find any
random distribution above (or below) the target on the fence's payout axis — i.e. the target average
win lies outside `[min payout, max payout]` for that fence, or so near an edge that random shapes
never straddle it. **The optimiser never returns a best-effort near-miss for a fence target. It
either hits it exactly or dies.** The only place "best effort" exists is the `score` ranking, which
is about session feel, not about targets.

Corollary: an infeasible target is almost always a *simulation* problem, not an optimiser problem.
The fix is to change the game math or increase the sim count until the fence's payout axis brackets
the target — not to loosen an optimiser tolerance, because there isn't one.

---

## 8. Output artefacts

### 8.1 `library/publish_files/lookUpTable_<mode>_0.csv` — the deliverable

Written **only for the top-ranked candidate** (`if pig_index == 0`, main.rs:344):

```rust
// main.rs:353-358
for index in &sorted_indexes {
    let entry = lookup_table.get(index).unwrap();
    let rounded_win = (entry.win * 100.0).round();
    write!(file, "{},{},{}\n", entry.id, entry.weight, rounded_win as u64)
        .expect("Failed to write to file");
}
```

Headerless, sorted by book ID, `id,weight,payout_in_cents`. This is the file the RGS consumes; its
SHA-256 goes into `config.json` (`bookShelfConfig[].tables[].sha256`).

### 8.2 `library/optimization_files/<mode>_0_<n>.csv` for n = 1…10 — the reports

```
Name,Pig1
Score,0.41732
LockedUpRTP,
Rtp,0.96700012
Win Ranges
0,0.1,1 in 1.639
0.1,1,1 in 12.401
1,2,1 in 27.883
...
3000,5001,1 in never
Distribution
1,1125899906842624,0.00
2,842197004112,1.50
...
```

- `Score` — the objective from §2.4. A probability in [0,1]. **Comparable only within one run**;
  it depends on `pmb_rtp`, `test_spins` and `test_spins_weights`.
- `LockedUpRTP` — always written empty (`write!(file, "LockedUpRTP,\n")`, main.rs:371). Dead field.
- `Rtp` — the realised RTP recomputed from the final integer weights (main.rs:338-343):
  `rtp = Σ wᵢpᵢ / Σ wᵢ`. **This is the number you check.**
- `Win Ranges` — the 15 fixed bands, formatted `1 in {1/probability:.3}` or `1 in never` for empty bands.
- `Distribution` — `id,weight,payout` with payout as a 2-dp decimal multiplier (not cents, unlike the
  publish file).

> **Note:** each report file is opened with `File::create` **twice** (main.rs:290 and 367). The first
> write dumps the per-spin success curve from `run_enhanced_simulation`; the second truncates the file
> and writes the report over it. **The success curve is computed and then discarded.** If you want it
> (it is the paper's Figure 4 data), you must patch `print_information`.

`utils/swap_lookups.py` promotes any of the 10 to be the published LUT:

```bash
python utils/swap_lookups.py -g 0_0_lines -m base -n 4
# or several modes at once:
python utils/swap_lookups.py -g 0_0_lines -d '{"base":4,"bonus":2}'
```

It reads everything after the `Distribution` line and re-multiplies payouts by 100.

### 8.3 Downstream, regenerated after optimisation

`run.py` calls `generate_configs(gamestate)` a second time after the optimiser, which rewrites
`configs/config.json` with the new LUT hash and the recomputed standard deviation
(`src/write_data/write_configs.py:355-364`), and `publish_files/index.json` (the RGS manifest).

### 8.4 Plotting

`utils/analysis/plot_distribution.py` reads
`games/<id>/library/optimization_files/<mode>_0_<n>.csv` for visual inspection of a candidate.

---

## 9. Runtime and scaling

No published benchmarks; the following is derived from the code. The binary times itself with a
mislabelled unit:

```rust
// main.rs:51
println!("time taken {}ms", now.elapsed().as_secs());   // as_secs(), printed as "ms"
```

**The outcome-space dimension that matters is `U` = the number of *unique payout values*, not `N` =
the number of book IDs.** Book IDs only cost you the O(N) CSV read, the O(N) fence partition, and the
O(N) output write. Everything expensive is over `U`.

| Stage | Cost | Defaults (0_0_lines base) |
|---|---|---|
| LUT read + fence partition | O(N + \|force records\|) | N = 10,000 |
| Ancestor generation, per fence | O(trials_until_balanced × U_f × G), G ∈ [5, `max_trial_dist`], cap `100 × num_pigs_per_fence/threads` | — |
| Breeding + volatility check, per fence | O(`num_pigs_per_fence` × U_f × G) | 10,000 × U_f × ~10 |
| **Candidate scoring** | **O(`num_show_pigs` × (F·U·G + max(`test_spins`) × `simulation_trials` × log U))** | **5,000 × (… + 200 × 5,000)** |
| Top-10 re-evaluation | O(10 × max(`test_spins`)² × `simulation_trials` × U) | see below |
| Output write | O(10 × N) | 100,000 lines |

**Stage 4 dominates.** With the 0_0_lines base defaults that is
`5,000 candidates × 200 spins × 5,000 players = 5 × 10⁹` weighted draws, spread over
`threads_for_show_construction`. On 20 threads that is 2.5 × 10⁸ binary-search samples per thread.
Expect tens of minutes to hours per mode on a desktop CPU; hence the SDK's default of 20 Rust threads.

**Scaling rules of thumb:**
- Runtime is **linear** in `num_show_pigs`, `simulation_trials`, and `max(test_spins)`.
- Runtime is **linear** in `num_pigs_per_fence` (Stage 2–3 only).
- Runtime is roughly **linear** in `U` for the shaping stages, **logarithmic** in `U` for sampling.
- Runtime is nearly **independent of `N`** once `N ≫ U`. A 1,000,000-book LUT with the same 3,000
  unique payouts costs barely more than a 10,000-book one. This is the crucial scaling property.
- **Superlinear trap in the top-10 stage.** `run_enhanced_simulation` (main.rs:1547-1571)
  parallelises over spin index and, for *each* `(spin_index, trial)` pair, rebuilds a `WeightedIndex`
  over all `U` payouts *and* simulates a full `spins`-length session:
  ```rust
  for _ in 0..trials {
      let mut rng = thread_rng();
      let mut banks: Array1<f64> = Array1::zeros(spins);
      let weighted_index = WeightedIndex::new(weights).expect("Invalid weights");
      for i in 0..spins { banks_slice[i] = wins[weighted_index.sample(&mut rng)]; }
      let bank_slice = &banks.slice(s![..(spin_index + 1) as usize]);
  ```
  That is `O(max_spins² × trials × U)` for construction alone — with the defaults,
  `200 × 200 × 5,000 = 2 × 10⁸` `WeightedIndex` constructions each `O(U)`. **This final "printing"
  step can easily cost more than the entire search**, and its result is then thrown away (§8.2). If
  you fork the code, fix this first.

**Practical dial-down for iteration:** `num_show_pigs = 200`, `num_pigs_per_fence = 500`,
`simulation_trials = 500`, `test_spins = [50]`, `test_spins_weights = [1.0]` cuts Stage 4 by ~10⁴
and still produces a valid LUT. Keep `num_show_pigs / threads ≥ 2` (§5).

---

## 10. Exact invocation

### 10.1 Prerequisites

Python ≥ 3.12, and Rust/Cargo for the optimiser. From `README.md`:

> "This repository requires Python3 (version >= 3.12), along with the PIP package installer.
> If the included optimization algorithm is being used, Rust/Cargo will also need to be installed."

```bash
git clone https://github.com/StakeEngine/math-sdk.git
cd math-sdk
make setup                      # venv + pip install -r requirements.txt + pip install -e .
source env/bin/activate         # Windows: env\Scripts\activate.bat
```

### 10.2 Build the binary

```bash
cd optimization_program
cargo build --release
```

> "If the program is being run for the first time, or if there are modifications made to the *main.rs*
> file, the binary should be rebuilt" — `docs/math_docs/optimization_section/optimization_algorithm.md:5-8`

### 10.3 Direct CLI (no Python)

Edit `optimization_program/src/setup.toml`, then **from `optimization_program/`**:

```bash
cargo run --release
```

The cwd matters twice: `fs::read_to_string("src/setup.toml")` (main.rs:31) and
`path_to_games = "../games/"`.

### 10.4 Python API

```python
from optimization_program.run_script import OptimizationExecution

# all modes
OptimizationExecution().run_all_modes(config, ["base", "bonus"], rust_threads=20)

# one mode
OptimizationExecution.run_opt_single_mode(config, "base", threads=20)
```

`run_opt_single_mode` (`run_script.py:22-45`) writes `setup.toml` from
`game_config.opt_params[mode]["parameters"]` plus five injected fields, then shells out:

```python
params["game_name"] = game_config.game_id
params["path_to_games"] = "../games/"
params["run_1000_batch"] = False
params["bet_type"] = mode
params["threads_for_fence_construction"] = threads
params["threads_for_show_construction"] = threads
…
with open(SETUP_PATH, "w", encoding="UTF-8") as f:
    toml.dump(params, f)
```

```python
# run_script.py:51-65
result = subprocess.run(
    ["cargo", "run", "--release"],
    stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
    cwd=OPTIMIZATION_PATH, check=True,
    env={**os.environ, "PATH": updated_path},
)
```

Two quirks worth knowing: `run_opt_single_mode` loads `math_config.json` into `opt_config` and then
immediately overwrites it with `game_config.opt_params` (lines 27-29) — the load is dead code. And
`check=True` raises `CalledProcessError` on non-zero exit, so the `else: print("Error in optimization
program.")` branch at line 66 is unreachable; **the Rust's stderr diagnostics are swallowed into the
exception**, not printed. When debugging a failing optimisation, run `cargo run --release` directly.

### 10.5 Full pipeline

```bash
make run GAME=0_0_lines
# equivalently:
python games/0_0_lines/run.py
```

Driven by the flags at the top of `games/0_0_lines/run.py`:

```python
run_conditions = {
    "run_sims": True,
    "run_optimization": True,
    "run_analysis": True,
    "run_format_checks": True,
}
```

Set `run_sims: False` to re-optimise without re-simulating — the books and force record persist.

---

## 11. Complete worked invocation

Target: `games/0_0_lines`, base mode. 96.70% RTP split as 0.1% to max win, 0% to the no-win bucket,
36.7% to free games (1-in-200 trigger), 59.9% to base-game wins with a 1-in-3.5 hit rate.

### 11.1 Config in — `games/0_0_lines/game_optimization.py` (verbatim, base mode)

```python
"base": {
    "conditions": {
        "wincap": ConstructConditions(
            rtp=0.001, av_win=wincaps["base"], search_conditions=wincaps["base"]
        ).return_dict(),
        "0": ConstructConditions(rtp=0, av_win=0, search_conditions=0).return_dict(),
        "freegame": ConstructConditions(
            rtp=0.367, hr=200, search_conditions={"symbol": "scatter"}
        ).return_dict(),
        "basegame": ConstructConditions(hr=3.5, rtp=0.599).return_dict(),
    },
    "scaling": ConstructScaling(
        [
            {"criteria": "basegame", "scale_factor": 1.2, "win_range": (1, 2), "probability": 1.0},
            {"criteria": "basegame", "scale_factor": 1.5, "win_range": (10, 20), "probability": 1.0},
            {"criteria": "freegame", "scale_factor": 0.8, "win_range": (1000, 2000), "probability": 1.0},
            {"criteria": "freegame", "scale_factor": 1.2, "win_range": (3000, 4000), "probability": 1.0},
        ]
    ).return_dict(),
    "parameters": ConstructParameters(
        num_show=5000, num_per_fence=10000, min_m2m=4, max_m2m=8, pmb_rtp=1.0,
        sim_trials=5000, test_spins=[50, 100, 200], test_weights=[0.3, 0.4, 0.3],
        score_type="rtp",
    ).return_dict(),
    "distribution_bias": ConstructFenceBias(
        applied_criteria=["basegame"], bias_ranges=[(2.0, 3.0)], bias_weights=[0.5],
    ).return_dict(),
},
```

Reading the fence order, which is load-bearing: `wincap` first (a max-win round is also a freegame
round, so it must claim its books first), then `0`, then `freegame`, then `basegame` as the catch-all.

RTP budget check: `0.001 + 0 + 0.367 + 0.599 = 0.967` = `GameConfig.rtp`. Passes.
Probability closure: `wincap` derives `hr = 5000/0.001/1.0 = 5e6`; `0` gets `hr = 0/0/1` (a zero-RTP
zero-avg-win fence); `freegame` is 1-in-200; `basegame` is 1-in-3.5.

### 11.2 The `setup.toml` this produces

`run_script.py` emits exactly:

```toml
num_show_pigs = 5000
num_pigs_per_fence = 10000
min_mean_to_median = 4
max_mean_to_median = 8
pmb_rtp = 1.0
simulation_trials = 5000
test_spins = [ 50, 100, 200,]
test_spins_weights = [ 0.3, 0.4, 0.3,]
score_type = "rtp"
max_trial_dist = 15
game_name = "0_0_lines"
path_to_games = "../games/"
run_1000_batch = false
bet_type = "base"
threads_for_fence_construction = 20
threads_for_show_construction = 20
```

### 11.3 Command

```bash
cd math-sdk
source env/bin/activate
(cd optimization_program && cargo build --release)
python games/0_0_lines/run.py
```

### 11.4 Console output

**Reconstructed from the `println!` statements in `main.rs`/`exes.rs`, not a captured run** — no Rust
toolchain was available on this machine. Every line below is traceable to a source line; the numeric
values are illustrative. Interleaving across rayon threads is non-deterministic.

```
Running optimization for mode: base                        # run_script.py:43
Running Simulations: 0_0_lines - Mode: base                # main.rs:71
../games/0_0_lines/library/forces/force_record_base.json   # exes.rs:118
json force path: ../games/0_0_lines/library/forces/force_record_base.json   # exes.rs:121

Creating wincap Fence                                      # main.rs:115

Creating 0 Fence

Creating freegame Fence

Creating Initial Random Distributions...                   # main.rs:946  (×20 threads)
Creating Initial Random Distributions...
...
Combining Criteria Distributions....                       # main.rs:1166 (×20 threads)
...

Creating basegame Fence

Creating Initial Random Distributions...
RTP too low...                                             # main.rs:1154 (only if struggling)
Combining Criteria Distributions....
...
Creating Initial Distributions                             # main.rs:535  (×20 threads)
Thread 0: 50% done                                         # main.rs:576
Thread 3: 50% done
...
Thread 0: 100% done
...
Printing info for Distribution 1                           # main.rs:264
Printing info for Distribution 7
Printing info for Distribution 2
...
time taken 2874ms                                          # main.rs:51 — value is SECONDS
```

`Creating <name> Fence` appears once per fence, in config order. `Creating Initial Random
Distributions...` and `Combining Criteria Distributions....` appear once per thread **per
non-degenerate fence** — the `wincap` and `0` fences are degenerate (single payout) and skip Stage 1–3
entirely, so you see them only for `freegame` and `basegame`. `Printing info for Distribution n` comes
out unordered because `print_information` uses `into_par_iter()`.

### 11.5 Output shown

`games/0_0_lines/library/optimization_files/base_0_1.csv` — structure exact, values illustrative:

```
Name,Pig1
Score,0.38104
LockedUpRTP,
Rtp,0.9669998421
Win Ranges
0,0.1,1 in 1.548
0.1,1,1 in 8.902
1,2,1 in 24.117
2,3,1 in 61.550
3,5,1 in 88.204
5,10,1 in 133.719
10,20,1 in 402.663
20,50,1 in 1197.005
50,100,1 in 5602.318
100,200,1 in 21044.900
200,500,1 in 88113.442
500,1000,1 in 402551.109
1000,2000,1 in 1355820.775
2000,3000,1 in 3011290.328
3000,5001,1 in 4102776.019
Distribution
0,4507811,0.00
1,725899906842624,0.00
2,18021988431,1.50
...
```

`games/0_0_lines/library/publish_files/lookUpTable_base_0.csv` — the RGS deliverable:

```
0,4507811,0
1,725899906842624,0
2,18021988431,150
3,9014992215,250
...
```

Same book IDs, same weights, payout re-expressed as an integer number of hundredths.

### 11.6 How to read whether it succeeded

In order of what to check:

1. **Process exited 0.** No `CalledProcessError` from `run_script.py`, no `panic`, and no line
   beginning `ERROR: create_ancestors failed to converge` or `optimizer fence '...' matched 0 books`.
   If Python swallowed the error, rerun `cargo run --release` directly to see stderr (§10.4).

2. **`Rtp` in `<mode>_0_1.csv` matches the target.** This is the realised RTP recomputed from the
   final integer weights. It should agree with `GameConfig.rtp` to ~6 decimal places. A visible
   mismatch means truncation to `u64` bit a fence with an extreme hit rate, or books fell outside
   every fence.

3. **`Win Ranges` reproduces your fence targets.** The `3000,5001` band should show roughly your
   max-win hit rate (here `1 in ~4.1M` against a design target of 1-in-5M — the band also catches
   3000–5000× non-cap wins). The `0,0.1` band is your no-win rate. If a band you care about reads
   `1 in never`, the simulation never produced payouts there.

4. **`Score`.** No absolute pass mark exists. It is a within-run ranking number only. Compare
   `base_0_1.csv` through `base_0_10.csv` and use `swap_lookups.py` if a lower-ranked candidate has a
   `Win Ranges` profile you prefer — that is the intended workflow, since `Score` optimises one
   specific session statistic and you may want a different shape.

5. **`run_format_checks` passes.** `utils/rgs_verification.py::execute_all_tests` reruns the RGS's own
   upload gate on the optimised LUT:
   - integer payouts, non-zero payouts `>= 10`, all payouts `% 10 == 0` (lines 113-116);
   - integer weights, `Σ weights <= u64::MAX` (lines 124-127);
   - book payouts match LUT payouts by MD5 (line 169);
   - cross-mode RTP spread `<= 0.05`, else a warning: *"Mode RTP difference exceedes allowed
     difference for approvals"* (lines 296-298).

6. **The 3-star volatility gate.** This is Stake's stated acceptance envelope, hardcoded at
   `utils/rgs_verification.py:179`:
   ```python
   mode_limits = {"prob5k": 1e-2, "prob10k": 0.5e-2, "etl40b": 0.9, "etl10k": 0.8, "cvar": 800, "rtp": 0.967}
   ```
   Exceeding any emits `Mode [<name>] fails 3-star volatility limits:` and prints each violated
   attribute against its limit. Definitions traced to
   `utils/analysis/distribution_functions.py:93-153` — all against the *optimised* LUT's payout
   distribution, `P(w) = weight / Σweights`:

   | Metric | Formula | Limit | Meaning |
   |---|---|---|---|
   | `prob5k` | `Σ_{p≥5000} P(p) × prob_scale` | ≤ 0.01 | probability of a ≥5000× payout |
   | `prob10k` | `Σ_{p≥10000} P(p) × prob_scale` | ≤ 0.005 | probability of a ≥10000× payout |
   | `etl10k` | `Σ_{p≥10000} p·P(p)` | ≤ 0.8 | RTP carried by payouts ≥10000× |
   | `etl40b` | `Σ_{p≥40·cost} p·P(p)` | ≤ 0.9 | RTP carried by payouts ≥40× the bet cost |
   | `cvar` | `CVaR₀.₉₉₉ / cost` | ≤ 800 | mean payout in the top 0.1% tail, in bet units |
   | `rtp` | `Σ p·P(p) / cost` | ≤ 0.967 | realised RTP |

   `prob_scale` is a leniency factor for expensive modes (`distribution_functions.py:125-133`):
   `1.0` below 200× cost, `0.8` at ≥200, `0.5` at ≥500, `0.2` at ≥1000. `CVaR₀.₉₉₉` walks the
   payout-ordered distribution to the first payout whose cumulative probability reaches 0.999, then
   returns the probability-weighted mean of everything at or above it (`:93-124`).

   Read together these say: **no more than ~0.9 of your RTP may sit in payouts above 40× the bet, and
   no more than 0.8 above 10000×.** That is a direct, quotable constraint on tail shape. Treat this
   as the real pass/fail — it is described in-repo as a duplicate of the RGS's own upload check,
   though it only raises a `warnings.warn`, never an exception.

7. Full stats land in `games/<id>/library/stats_summary.json`.

---

## 12. Adoption assessment for Chain Games

Our current tuning is a manual `PAY_SCALE` sweep: change a global multiplier, re-simulate, look at
mean RTP, repeat. Here is an honest read on what of this is worth taking.

### 12.1 Can the Rust optimiser run standalone against our math? Yes — with one hard precondition.

The binary has **no dependency on the Python SDK at runtime**. `run_script.py` is a 68-line file
whose only job is writing a TOML and calling `cargo run`. The binary's complete input surface is four
files, all trivially producible from any engine:

```
<path_to_games>/<game_name>/library/
  lookup_tables/lookUpTable_<mode>.csv     # id,weight,win_cents   — weight ignored, use 1
  forces/force_record_<mode>.json          # [{search:[{name,value}],timesTriggered,bookIds:[...]}]
  configs/math_config.json                 # §4.3 schema
  optimization_files/                      # must exist, empty
  publish_files/                           # must exist, empty
optimization_program/src/setup.toml
```

That is a few hundred lines of exporter. No `gamestate`, no `BetMode`, no `Config` subclass.

**The hard precondition is that Chain Games must draw rounds from a weighted lookup table.** The
optimiser's entire output is a per-book-ID weight vector. If our engine samples outcomes procedurally
from a paytable and RNG at play time, there is nowhere to put the weights and the tool is useless to
us as-is. If we can move to — or already use — a pregenerate-then-weighted-draw model, it drops
straight in.

For an on-chain game that model is arguably *better* than procedural: you commit to a single LUT hash,
publish it, and the fairness proof reduces to "the draw index was derived from the committed seed and
the LUT hash matches". That is a stronger provable-fairness story than reconstructing paytable logic
on-chain. That argument stands on its own merits regardless of Stake Engine.

Secondary preconditions:
- **Payouts must be discrete and quantised to 0.1×** (integer cents, `% 10 == 0`).
- **The outcome set must be frozen before optimising.** This is the real conflict with a `PAY_SCALE`
  sweep: `PAY_SCALE` changes *which payouts exist*, the optimiser changes *how often each occurs*.
  They are different levers on the same target and they interact. Adopting this means committing to a
  fixed paytable and doing all RTP work in the weights.
- **A force record.** We need to emit, for each searchable property (`feature_triggered`,
  `multiplier_tier`, whatever), the list of round IDs having it. That is a dict-of-lists dump.

### 12.2 What I would take even if we never touch the binary

Ranked by value per hour of work.

**1. Fence decomposition — the RTP budget discipline.** This is the single biggest idea and it costs
nothing to adopt. Instead of "tune `PAY_SCALE` until total RTP = 96%", state:

```
rtp_nowin  = 0.000,  hr = free
rtp_small  = 0.42 ,  hr = 3.2
rtp_feature= 0.53 ,  hr = 180
rtp_maxwin = 0.01 ,  hr = maxwin/rtp_maxwin
Σ rtp = 0.96,  Σ 1/hr = 1
```

Two closure equations that catch design mistakes before any simulation runs. Our sweep has no
equivalent and cannot express "the feature should carry 53% of RTP" at all.

**2. The exact blend, `x = (T − N)/(P − N)`.** This is the reason we should stop sweeping. A sweep is
a 1-D line search on a scalar with monotone-ish but noisy response. The blend is a closed-form
solution: bracket the target with one over-paying and one under-paying weight vector, then combine
them convexly. It hits the target exactly, first try, every time. It applies to a `PAY_SCALE` sweep
directly — bracket with two scales, then blend the resulting *weight vectors* rather than
interpolating the scale. Roughly 20 lines.

**3. The objective function.** `P(player bank ≥ pmb_rtp × stake after N spins)` — §2.4. This is a
genuinely better way to say "how should the game feel" than any moment-based volatility number,
because it is directly interpretable ("38% of 100-spin sessions end at or above break-even"). It is
~30 lines of numpy against our own math, needs none of their code, and gives us a target we can
actually argue about with a designer.

**4. Mean-to-median as the volatility scalar.** Median = payout where cumulative probability first
reaches 0.5. Higher ratio = more right-skewed = more volatile. Cheap, robust, and more legible than
standard deviation on a heavy-tailed distribution.

**5. The 15-band win-range report.** A fixed reporting format
(`0–0.1, 0.1–1, 1–2, 2–3, 3–5, 5–10, 10–20, 20–50, 50–100, 100–200, 200–500, 500–1000, 1000–2000,
2000–3000, 3000–5001`, each as "1 in X") makes two tunings comparable at a glance. Adopt the buckets
verbatim so our numbers are comparable to Stake-published games.

**6. The 3-star acceptance limits** (§11.6 item 6). Free calibration data on what a real platform
considers publishable. Worth checking our current build against even if we never publish there.

**7. The 2⁵⁰ integer-weight scale.** If we go to a committed LUT, integer weights are required for
determinism and hashing. 2⁵⁰ is the right choice: fine enough for 1-in-a-billion events, far enough
under `u64::MAX` to sum a million entries safely.

### 12.3 What integration would actually require

**Path A — run their binary (est. 1–2 days).**
1. Rust toolchain in the build environment. Currently absent on this machine.
2. Exporter: dump rounds to `lookUpTable_<mode>.csv` (weight 1), dump the searchable index to
   `force_record_<mode>.json`, emit `math_config.json` per §4.3 — remembering the string-typed
   numeric fields.
3. Fence design: order matters and is destructive; put max-win first and the catch-all last.
4. Write `setup.toml`, `cd optimization_program && cargo run --release`.
5. Importer: read `publish_files/lookUpTable_<mode>_0.csv` back into our draw table; parse
   `optimization_files/<mode>_0_*.csv` for the report.
6. **Patch these before trusting it:**
   - inject `min_mean_to_median`/`max_mean_to_median` into each fence in `math_config.json`, or the
     band is `(0,10)` and does nothing (§5);
   - add an iteration cap to the volatility loop at main.rs:1172 or a bad band hangs CI forever;
   - guard `num_pigs = 10` at main.rs:261 against fewer surviving candidates;
   - either delete the first `File::create` at main.rs:290 or keep the success curve — right now it is
     computed at enormous cost and overwritten;
   - fix `run_enhanced_simulation`'s per-trial `WeightedIndex::new` (§9) — this alone may be most of
     the runtime.

**Path B — reimplement the core in Python/numpy (est. 2–3 days, and my recommendation).**

The algorithm is not large. Sum-of-Gaussians weight generation, the closed-form blend, mean/median
rejection, weighted-draw scoring: ~300 lines with numpy, and `WeightedIndex` sampling becomes
`np.random.choice(p=...)` or an alias table. We would get:
- our own data structures, no CSV/JSON round-trip and no string-typed floats;
- no Rust toolchain in the build;
- the parameters that matter actually wired up;
- freedom to swap the objective, which is the part we most want to iterate on.

What we lose is Rayon-level throughput. Given that Stage 4's cost is dominated by naive sampling that
vectorises trivially in numpy (`np.random.choice(payouts, size=(trials, spins), p=w)` is one call), I
suspect a numpy port is *faster* than the Rust for realistic parameters, not slower.

**Honest bottom line.** The optimiser is genuinely valuable, and the value is about 80% in the ideas
and 20% in the implementation. The ideas — fence decomposition with closure constraints, the exact
two-point blend, the session-probability objective, mean-to-median — are worth adopting immediately
and are independent of Stake Engine entirely. The implementation is a research artefact: pig-themed
identifiers, `2.71` for *e*, three dead config parameters, a documented volatility control that is
disconnected, an uncapped loop, and an output stage that computes a result and then truncates the file
over it. It works — the SDK ships games with it — but I would not put it in a build pipeline without
the patches above.

If we adopt exactly one thing this week: replace the `PAY_SCALE` sweep with a fence-budgeted
bracket-and-blend. It removes the search entirely.

---

## BUILD PARAMETERS

```json
{
  "source": {
    "repo": "https://github.com/StakeEngine/math-sdk",
    "commit": "e2f0db9cf04cb3b0202fa3747ce173a46ac0aa7f",
    "commit_date": "2026-08-01",
    "read_date": "2026-08-08",
    "crate_name": "PigFarmRust",
    "crate_version": "0.1.0",
    "rust_edition": "2021",
    "python_min": "3.12",
    "docs_url": "https://stakeengine.github.io/math-sdk/",
    "algorithm_paper": "docs/math_docs/optimization_section/distribution_optimization.pdf"
  },
  "cargo_dependencies": {
    "serde": "1.0",
    "serde_json": "1.0",
    "csv": "1.1",
    "rust_decimal": "1.11.0",
    "rayon": "1.5",
    "rand": "0.8.4",
    "ndarray": "0.15.3",
    "rand_distr": "0.4.2",
    "rand_pcg": "0.2",
    "toml": "0.9.7"
  },
  "setup_toml_schema": {
    "game_name": {"type": "string", "effective": true, "note": "directory under path_to_games"},
    "bet_type": {"type": "string", "effective": true, "note": "bet mode name; selects fences/dresses/bias block"},
    "path_to_games": {"type": "string", "default": "../games/", "effective": true, "note": "relative to optimization_program/ cwd"},
    "num_show_pigs": {"type": "u32", "default": 5000, "effective": true, "note": "candidate combinations drawn; NOT number kept"},
    "num_pigs_per_fence": {"type": "u32", "default": 10000, "effective": true},
    "min_mean_to_median": {"type": "f64", "default": 4, "effective": false, "note": "DEAD: passed to create_show_pigs, never referenced; real value comes from per-fence JSON default 0"},
    "max_mean_to_median": {"type": "f64", "default": 8, "effective": false, "note": "DEAD: per-fence JSON default 10 is used instead"},
    "pmb_rtp": {"type": "f64", "default": 1.0, "effective": true, "note": "bank/stake threshold counted as a session success"},
    "simulation_trials": {"type": "u32", "default": 5000, "effective": true, "note": "simulated players per candidate"},
    "test_spins": {"type": "array[u32]", "default": [50, 100, 200], "effective": true, "note": "MUST be ascending; last element sizes the banks buffer"},
    "test_spins_weights": {"type": "array[f64]", "default": [0.3, 0.4, 0.3], "effective": true, "note": "MUST match test_spins length; should sum to 1 (not enforced)"},
    "score_type": {"type": "string", "default": "rtp", "effective": false, "note": "DEAD: declared in setup.rs, zero other occurrences"},
    "max_trial_dist": {"type": "u32", "default": 15, "effective": true, "note": "max Gaussians per trial distribution; min 5 hardcoded"},
    "run_1000_batch": {"type": "bool", "default": false, "effective": false, "note": "DEAD: threaded to run_farm, never used"},
    "threads_for_fence_construction": {"type": "u32", "default": 20, "effective": true},
    "threads_for_show_construction": {"type": "u32", "default": 20, "effective": true, "note": "num_show_pigs/threads must be >= 2 or divide-by-zero panic"}
  },
  "hardcoded_constants": {
    "weight_scale": 1125899906842624,
    "weight_scale_expr": "2^50",
    "min_gaussians_per_trial": 5,
    "output_candidates": 10,
    "gaussian_two_pi_literal": 6.28,
    "gaussian_e_literal": 2.71,
    "gaussian_amplitude_scale": 20000.0,
    "std_weight_min": 20.0,
    "std_weight_max": 400.0,
    "ancestor_max_loop_multiplier": 100,
    "win_range_report_bands": [[0,0.1],[0.1,1],[1,2],[2,3],[3,5],[5,10],[10,20],[20,50],[50,100],[100,200],[200,500],[500,1000],[1000,2000],[2000,3000],[3000,5001]],
    "float_equality_epsilon": 1e-11
  },
  "input_files": {
    "lookup_table": "games/<game>/library/lookup_tables/lookUpTable_<mode>.csv",
    "lookup_table_format": "headerless CSV: id:u32,weight:u64,win:u64 (payout multiplier x100); input weight is READ BUT UNUSED",
    "force_record": "games/<game>/library/forces/force_record_<mode>.json",
    "force_record_format": "[{\"search\":[{\"name\":str,\"value\":str}],\"timesTriggered\":u32,\"bookIds\":[u32]}]",
    "math_config": "games/<game>/library/configs/math_config.json",
    "setup": "optimization_program/src/setup.toml"
  },
  "output_files": {
    "optimized_lookup": "games/<game>/library/publish_files/lookUpTable_<mode>_0.csv",
    "optimized_lookup_format": "headerless CSV: id,weight_u64,payout_x100_u64 — best candidate only",
    "candidate_reports": "games/<game>/library/optimization_files/<mode>_0_<1..10>.csv",
    "candidate_report_sections": ["Name", "Score", "LockedUpRTP (always empty)", "Rtp", "Win Ranges", "Distribution"],
    "swap_utility": "python utils/swap_lookups.py -g <game> -m <mode> -n <1..10>"
  },
  "commands": {
    "build": "cd optimization_program && cargo build --release",
    "run_direct": "cd optimization_program && cargo run --release",
    "run_python_all": "OptimizationExecution().run_all_modes(config, ['base','bonus'], rust_threads)",
    "run_python_single": "OptimizationExecution.run_opt_single_mode(game_config, 'base', threads)",
    "run_pipeline": "make run GAME=0_0_lines",
    "verify": "utils/rgs_verification.py::execute_all_tests(config)"
  },
  "rgs_acceptance_limits": {
    "source": "utils/rgs_verification.py:179 (verify_mode_volatility); formulas at utils/analysis/distribution_functions.py:93-153",
    "enforcement": "warnings.warn only in this repo; described as a duplicate of the RGS upload check",
    "limits": {
      "prob5k": {"max": 0.01, "formula": "sum_{p>=5000} P(p) * prob_scale"},
      "prob10k": {"max": 0.005, "formula": "sum_{p>=10000} P(p) * prob_scale"},
      "etl10k": {"max": 0.8, "formula": "sum_{p>=10000} p*P(p)"},
      "etl40b": {"max": 0.9, "formula": "sum_{p>=40*cost} p*P(p)"},
      "cvar": {"max": 800, "formula": "CVaR_0.999(payouts) / cost"},
      "rtp": {"max": 0.967, "formula": "sum p*P(p) / cost"}
    },
    "prob_scale": {"cost_lt_200": 1.0, "cost_gte_200": 0.8, "cost_gte_500": 0.5, "cost_gte_1000": 0.2},
    "cross_mode_rtp_max_spread": 0.05,
    "payout_rules": "integer; non-zero >= 10; all payouts % 10 == 0; sum(weights) <= u64::MAX"
  },
  "objective": {
    "formula": "score(w) = sum_k test_spins_weights[k] * P(sum_{j=1..S_k} payout_j >= pmb_rtp * S_k * bet)",
    "estimator": "Monte Carlo over simulation_trials independent sessions",
    "source": "optimization_program/src/main.rs:1488-1533 (run_simulation)",
    "note": "RTP is a hard constraint solved algebraically, not part of the objective"
  },
  "core_identity": {
    "rtp": "RTP = (1/W) * sum_i w_i p_i,  W = sum_i w_i",
    "fence_identity": "avg_win_f = rtp_f * hr_f",
    "closure_probability": "sum_f (1/hr_f) = 1",
    "closure_rtp": "sum_f rtp_f = rtp_mode",
    "blend": "x = (T - N) / (P - N);  combined = x*P_dist + (1-x)*N_dist",
    "blend_source": "optimization_program/src/main.rs:1426"
  },
  "known_defects_at_this_commit": [
    "min_m2m/max_m2m from ConstructParameters never reach the volatility check (write_configs.py omits the per-fence fields; main.rs:216 arg unused)",
    "score_type and run_1000_batch are parsed and never used",
    "BetMode.max_win is deserialised (exes.rs:43) and never used",
    "non-degenerate (min,max) search_conditions tuples do not filter by payout range; they claim every book in the force record (main.rs:702-735)",
    "volatility rejection loop at main.rs:1172 has no iteration cap — infinite hang on an unsatisfiable band",
    "print_information hardcodes 10 output candidates; panics if fewer show pigs survive (main.rs:261,273)",
    "candidate report file is created twice; the run_enhanced_simulation success curve is written then truncated (main.rs:290 vs 367)",
    "run_enhanced_simulation rebuilds WeightedIndex per (spin,trial): O(max_spins^2 * trials * U) (main.rs:1547-1571)",
    "run_script.py loads math_config.json then discards it (dead code, lines 27-29)",
    "run_script.py uses check=True, so the Rust stderr branch at line 66 is unreachable",
    "any fence falling through all three hr-derivation branches silently becomes the free variable; two such fences break probability closure with no error (main.rs:110, 815-823)",
    "verify_optimization_input ends on a bare comment; bias criteria names are never validated",
    "hit-rate derivation divides by bet_amount on one branch only (main.rs:815-823) — inconsistent units for cost != 1",
    "DressJson.identity_condition_force (exes.rs:67) is deserialised, never written by the SDK, and read nowhere — dead field",
    "catch-all fence does not remove its books from the pool (main.rs:699 commented out); it must be last",
    "timing printout labels seconds as ms (main.rs:51)"
  ]
}
```

## GAPS

Things I could not establish, stated plainly rather than filled in.

1. **No executed run.** No Rust toolchain on this machine (`cargo: command not found`). §11.4 and
   §11.5 are reconstructed from `println!`/`write!` statements with every line attributed to a source
   line; the **format is source-accurate, the numbers are illustrative**. Score magnitudes, the
   realised RTP's exact precision, and wall-clock time are unverified.

2. **No runtime benchmarks anywhere.** Neither the repo, the docs, nor the paper publishes timings.
   §9's estimates are derived from loop structure only. The claim "tens of minutes to hours per mode"
   is inference, not measurement.

3. **The `min_m2m`/`max_m2m` disconnection is verified by grep but its intent is not.** I confirmed
   `main.rs:216` passes them into `create_show_pigs` where they are never referenced, and that
   `make_temp_math_config` never emits the per-fence fields. Whether this is a regression or a
   deliberate move is unknown. Re-verify against whatever commit you build on.

4. **Whether a replacement optimiser exists or is imminent.** `make_temp_math_config`'s docstring says
   "Will be reformatted when the new algorithm is implemented" and the dead `make_math_config` function
   sitting beside it suggests a second format was drafted. Nothing in the tree implements it. I found
   no roadmap, issue, or branch confirming timing.

5. **No hosted/managed optimiser API.** The optimiser is a local binary. I found no evidence of a
   cloud endpoint or ACP-hosted optimisation service. The ACP (Admin Control Panel) handles upload,
   not optimisation, as far as I could see from this repo. Not proven absent, just not present here.

6. **Whether Stake's server-side approval uses the same thresholds.** `verify_mode_volatility` is
   described in-repo as a duplicate of the RGS's pre-upload verification and only emits a
   `warnings.warn`, never a failure. The formulas and limits in §11.6 are quoted exactly from source;
   whether the platform enforces identical numbers on submission is not determinable from this repo.

7. **Interaction between `dresses` and the pos/neg balance is not characterised.** The docs warn that
   aggressive scaling lowers acceptance rates and the code injects hardcoded counter-dresses
   (main.rs:1112-1149), but there is no published guidance on safe `scale_factor` magnitudes. I have
   no empirical basis to recommend limits.

8. **The choice of `pmb_rtp` and `test_spins` is undocumented as design guidance.** The paper offers
   the reasoning ("say we determine the average number of spins a player performs is 150") but no
   published defaults per game style. The sample games use `[50,100,200]` for base and `[10,20,50]`
   for bonus with no stated rationale.

9. **Forks not assessed.** `Raw-Fun-Gaming/stake-engine-math` and `mathewmahoney/stake-math-sdk`
   appear in search results as derivatives. I did not read either; they may carry fixes for the
   defects listed above.

**Resolved during this pass** (recorded so they are not re-investigated): the `"0"` fence's `hr`
derivation is fully traced in §6.2 — no `NaN`, it silently becomes the free variable;
`identity_condition_force` is confirmed dead (the struct field at `exes.rs:67` is its only occurrence
in the entire repo); the `prob5k`/`prob10k`/`etl40b`/`etl10k`/`cvar` formulas are now quoted in §11.6.
