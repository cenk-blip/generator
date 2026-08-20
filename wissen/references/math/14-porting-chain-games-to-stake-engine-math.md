# Port spec — Chain Games onto the Stake Engine math SDK

## 1. Version stamp — exactly what was read

Everything quoted below is from a local clone of the public repo, at:

```
repo   https://github.com/StakeEngine/math-sdk
HEAD   e2f0db9cf04cb3b0202fa3747ce173a46ac0aa7f
date   2026-07-31T18:43:40Z
msg    Merge pull request #110 from StakeEngine/prob-scale - scale absolute prob
```

The SDK carries no semantic version number — there is no `__version__`, no tag on HEAD, no
version field in `pyproject`. **Pin the commit, not a version.** The API surface below is
accurate for `e2f0db9` and nothing else; this repo refactors without deprecation notices.

Files read verbatim (all paths relative to repo root):

```
src/calculations/ways.py          src/config/config.py
src/calculations/board.py         src/config/betmode.py
src/events/events.py              src/config/distributions.py
src/events/event_constants.py     src/executables/executables.py
src/state/state.py                src/wins/win_manager.py
src/write_data/write_configs.py   src/wins/multiplier_strategy.py
games/0_0_ways/game_config.py     games/0_0_ways/gamestate.py
games/0_0_ways/game_override.py   games/0_0_ways/game_executables.py
games/0_0_ways/game_optimization.py  games/0_0_ways/run.py
games/0_0_ways/reels/BR0.csv
```

Approval requirements (§9.5) come from a second repo, verified against live `main`:

```
repo   https://github.com/StakeEngine/docs
file   src/routes/docs/approval/math-requirements/+page.svx
last   7871d05e9679f91871acaa93b090cb37182180a2  2026-03-03T23:16:28Z  ("init")
```

Note `https://docs.stakeengine.com/` does not resolve (`getaddrinfo ENOTFOUND`), and
`https://stake-engine.com/docs/...` is a client-rendered SPA that returns no text to a fetcher.
Read the docs from the repo, not the site.

Our side: `C:\Users\noski\Desktop\SLOT 1\src\math.js`, `src\config.js`.

`games/0_0_ways` is the template to fork. It is a 5-reel ways game with wilds, scatter-triggered
free spins, a buy mode and a wincap — structurally the same shape as Chain Games. The port is a
fork of that directory, not a greenfield build.

---

## 2. The one-paragraph summary

The port is feasible and mostly mechanical, but it is **not** a translation. Three things in our
math have no home in their framework and one of them is load-bearing:

1. **Our reel model does not exist in the SDK.** `create_board_reelstrips` is the only board
   generator, and it is strictly physical strips. Independent weighted cells must be either
   emulated with a long shuffled strip (approximate, and the approximation is quantifiable) or
   implemented by overriding board generation (exact, but breaks the `force_freegame` machinery
   unless that is overridden too).
2. **`PAY_SCALE` cannot survive.** The SDK rounds every win to two decimals. Our paytable is
   `raw × 0.003134`, which rounds most low-symbol wins to `0.00`. The paytable must be re-expressed
   in real bet-multiplier units and RTP re-tuned through strip composition + the optimiser.
3. **Our progressive free-spins multiplier (`start 2, +3/spin`) needs ~10 lines of override.** The
   SDK's `update_global_mult` increments by exactly 1 and `reset_book` starts it at 1.

Everything else — ways evaluation, wilds, scatter triggers, retriggers, wincap, buy modes,
anticipation, the event stream — maps onto existing SDK surface.

---

## 3. How a Stake Engine math game is actually structured

Not a monolith. A game is a directory under `games/` with a fixed file set, and `run.py` drives
four phases. From `games/0_0_ways/run.py`:

```python
    run_conditions = {
        "run_sims": True,
        "run_optimization": True,
        "run_analysis": True,
        "run_format_checks": True,
    }
    target_modes = ["base", "bonus"]

    config = GameConfig()
    gamestate = GameState(config)
    ...
    if run_conditions["run_sims"]:
        create_books(gamestate, config, num_sim_args, batching_size, num_threads, compression, profiling)

    generate_configs(gamestate)

    if run_conditions["run_optimization"]:
        OptimizationExecution().run_all_modes(config, target_modes, rust_threads)
        generate_configs(gamestate)
```

The crucial structural fact, and the thing that differs most from how we work today:

> **The shipped game is a library of pre-simulated rounds plus a weight table.** `create_books`
> simulates N rounds and writes each as a "book" (an id, a payout multiplier, and the full event
> list). The Rust optimiser then assigns a **selection weight to every book** so that the weighted
> distribution hits the RTP, hit-rate and shape targets. At play time the RGS samples a book by
> weight and replays its events.

That is why the SDK has no global pay scalar. You do not tune RTP by scaling pays; you tune it by
re-weighting outcomes. Our `PAY_SCALE: 0.003134` is a workaround for not having that machinery.

The generated artefacts (from `src/write_data/write_configs.py`) are:

| Artefact | Produced by | Consumed by |
|---|---|---|
| `config_fe_<game_id>.json` | `make_fe_config` | frontend (web SDK) |
| `config.json` (`bookShelfConfig`) | `make_be_config` | RGS |
| `math_config.json` | `make_temp_math_config` | Rust optimiser |
| `manifest.json` | `make_index_config` | RGS file discovery / ACP upload |
| `books_<mode>.jsonl.zst`, `lookUpTable_<mode>_0.csv`, `force.json` | `create_books` / optimiser | RGS |

`make_be_config` computes and embeds a **SHA-256 of every file** it references, and derives the
published standard deviation from the optimised lookup table:

```python
        dist = make_win_distribution(lut_table)
        _, std_val, _, _ = get_distribution_moments(dist, bet.get_cost())
        std_val = round(std_val / bet.get_cost(), 2)
```

So our measured `SD 17.73x` is not something we declare — it is something their pipeline
recomputes from the final weighted distribution. Good: it is a cross-check on our own simulator.

---

## 4. Field-by-field mapping: our config → their `GameConfig`

Their config is a Python singleton subclassing `src/config/config.py`. Ours is a JS object
literal. Mapping, field by field.

### 4.1 Direct, no work

| `SLOT 1/src/config.js` | `GameConfig` attribute | Value for Chain Games | Note |
|---|---|---|---|
| `COLS = 5` | `self.num_reels` | `5` | |
| `ROWS = 5` | `self.num_rows` | `[5] * 5` | SDK allows per-reel row counts; we use uniform |
| `MAX_WIN_X = 10000` | `self.wincap` | `10000` | also per-mode `max_win` on each `BetMode` |
| `MIN_WAYS_REELS = 3` | *implicit* | — | expressed by omitting `(1,X)` / `(2,X)` paytable keys |
| — | `self.win_type` | `"ways"` | |
| — | `self.game_id` | e.g. `"chain_games"` | drives all output paths via `construct_paths()` |
| — | `self.rtp` | `0.9595` | our measured figure; becomes the optimiser target |

`self.rtp` is a hard constraint, not a label — `BetMode.set_rtp` raises on ≥ 1.0:

```python
    def set_rtp(self, rtp: float) -> None:
        """Set mode RTP."""
        if rtp >= 1.0:
            raise Warning(f"Return To Player is >=1.0!: {rtp}")
```

### 4.2 Symbols

Ours is a list of objects with `id`, `kind`, `weight`, `pays`. Theirs splits this into three
places, and **weight is not one of them**.

| Ours | Theirs | Where it goes |
|---|---|---|
| `SYMBOLS[].id` | bare string | used as the key in `paytable`, in `special_symbols`, and as the cell value in the reels CSV |
| `SYMBOLS[].pays` | `self.paytable[(kind, "ID")]` | `kind` = number of contiguous reels from the left |
| `SYMBOLS[].weight` | **nothing** | becomes symbol frequency on the reel strip — see §5 |
| `SYMBOLS[].kind: "wild"` | `self.special_symbols["wild"] = ["W"]` | |
| `SYMBOLS[].kind: "scatter"` | `self.special_symbols["scatter"] = ["SC"]` | |
| `SYMBOLS[].kind: royal/mid/high` | — | purely cosmetic in our code; drop it, or keep it in the frontend config |
| `SYMBOLS[].tex`, `.label`, `.color` | — | frontend concern, not math |
| `SYMBOL_SCALE`, `SYMBOL_ANIM` | — | frontend only |

Our threshold semantics (`waysPay` takes the **highest threshold ≤ reel count**) and their
`(kind, symbol)` tuple lookup happen to agree exactly, because every one of our thresholds is
also an achievable reel count:

```js
  M.waysPay = function (def, reels) {
    if (!def.pays) return 0;
    let best = 0;
    for (const th in def.pays) if (reels >= +th) best = Math.max(best, def.pays[th]);
    return best * (LF.CONFIG.PAY_SCALE || 1);
  };
```
`SLOT 1/src/math.js:54-59`

For `K` with `pays: {4: 1, 5: 4}` this yields 0 at 3 reels, 1 at 4, 4 at 5. In the SDK you simply
write `(4,"K"): 1` and `(5,"K"): 4` and omit `(3,"K")` — `Ways.get_ways_data` only pays when
`if (kind, symbol) in config.paytable`. **The mapping is 1:1 with no semantic loss.**

If we ever introduce a sparse threshold (e.g. `pays: {3: x}` meaning "3, 4 or 5 reels all pay x"),
the SDK has a helper for exactly that — `Config.convert_range_table`:

```python
    def convert_range_table(self, pay_group: dict) -> dict:
        """
        requires self.pay_group to be defined
        for each symbol, define a pay-range dict structure: self.pay_group = {(x-y, 's'): z}
        ...
        """
```
`src/config/config.py:153-169`

### 4.3 `PAY_SCALE` — the field with no equivalent, and why it breaks

There is no global pay scalar anywhere in the SDK. Worse than absent: it is actively incompatible
with the win rounding. From `src/calculations/ways.py:116`:

```python
                win = round(config.paytable[kind, symbol] * ways, 2)
```

and again in `src/wins/multiplier_strategy.py:27-29`:

```python
def apply_global_mult(win_amount: float, global_multiplier: int) -> tuple:
    """Enhance win global multiplier"""
    return (round(win_amount * global_multiplier, 2), global_multiplier)
```

Two-decimal rounding on every win. Our effective per-way pays, after `PAY_SCALE = 0.003134`:

| Symbol | `pays` | ×`PAY_SCALE` (3 / 4 / 5 reels) | rounds to (at `ways = 1`) |
|---|---|---|---|
| `K` | `{4:1, 5:4}` | — / 0.003134 / 0.012536 | — / **0.00** / 0.01 |
| `Q` | `{4:1.2, 5:5}` | — / 0.003761 / 0.015670 | — / **0.00** / 0.02 |
| `J` | `{4:1.5, 5:6}` | — / 0.004701 / 0.018804 | — / **0.00** / 0.02 |
| `CUFFS` | `{3:0.8, 4:4, 5:26}` | 0.002507 / 0.012536 / 0.081484 | **0.00** / 0.01 / 0.08 |
| `WHISKEY` | `{3:1, 4:5, 5:35}` | 0.003134 / 0.015670 / 0.109690 | **0.00** / 0.02 / 0.11 |
| `BOSS1` | `{3:2, 4:14, 5:140}` | 0.006268 / 0.043876 / 0.438760 | **0.01** / 0.04 / 0.44 |
| `BOSS2` | `{3:3, 4:25, 5:250}` | 0.009402 / 0.078350 / 0.783500 | **0.01** / 0.08 / 0.78 |

Rounding is applied to `pay × ways`, so higher way-counts recover some precision — but the
low-ways cases dominate our 80% hit rate, and those are exactly the ones that round to zero or
suffer 10–50% relative error. **Ported naively, the RTP would be materially wrong and the hit
rate would collapse** (a large share of our 75.19%-of-spins 0–1x bucket would become 0.00 wins).

The fix is not a workaround, it is the correct design under their model:

- Express the paytable directly in bet-multiplier units, sized so the smallest paying combination
  is ≥ ~0.05x. A defensible starting point is our raw table scaled by ~`0.03` rather than
  `0.003134` (i.e. `(5,"BOSS2"): 7.5`, `(4,"K"): 0.03`), then...
- ...pull the surplus RTP back out through **reel strip composition** and **the optimiser's
  weights**, which is what those mechanisms are for.

This is the single largest re-tuning task in the port. Budget for it (§11, task 5).

### 4.4 Free spins

| Ours | Theirs |
|---|---|
| `FREESPINS.trigger = {3:10, 4:12, 5:15}` | `self.freespin_triggers[self.basegame_type] = {3:10, 4:12, 5:15}` |
| `FREESPINS.retriggerByScatters = {2:5, 3:10}` | `self.freespin_triggers[self.freegame_type] = {2:5, 3:10, 4:10, 5:10}` |
| `FREESPINS.multiplier = {start:2, perSpin:3, max:5000}` | custom — see §7.3 |
| `FREESPINS.maxSpins = 400` | **no equivalent** — custom guard, see §8.4 |
| `MAX_SCATTERS = 5` | **no equivalent** — enforced in board generation, see §5.4 |

⚠ **The retrigger map must be densified.** Our `retriggerSpins` takes the highest threshold ≤ count:

```js
  M.retriggerSpins = function (scatters) {
    const rt = LF.CONFIG.FREESPINS.retriggerByScatters || {};
    let a = 0;
    for (const k in rt) if (scatters >= +k) a = rt[k];
    return a;
  };
```
`SLOT 1/src/math.js:128-133`

Theirs is a **direct dict index** and will `KeyError` on a missing count:

```python
    def update_fs_retrigger_amt(self, scatter_key: str = "scatter") -> None:
        """Update total freespin amount on retrigger."""
        self.tot_fs += self.config.freespin_triggers[self.gametype][self.count_special_symbols(scatter_key)]
```
`src/executables/executables.py:81-84`

So `{2:5, 3:10}` must be written out as `{2:5, 3:10, 4:10, 5:10}` to preserve our semantics. Same
applies to `update_freespin_amount` for the base trigger — ours is already dense at 3/4/5.

This is a silent-divergence class of bug: it does not fail loudly at config time, only when a
4-scatter retrigger first occurs deep in a simulation batch.

### 4.5 Everything that is not math

`BET_LEVELS`, `DEFAULT_BET_INDEX`, `START_BALANCE`, `TIMING`, `DESIGN_W/H`, `CELL`, `GAP`,
`GRID_*`, `ASSET_PATH`, `ANIM_PATH` have **no math-SDK equivalent and should not be ported there**.
Bet levels and balance are RGS/wallet concerns; the rest belongs to the web SDK frontend. The only
piece of our `TIMING` that leaks into math is anticipation, which the SDK computes itself (§6.2).

---

## 5. The reel model — our biggest structural problem

### 5.1 What we do

`fillReels` draws **every one of the 25 cells independently** from a weight table:

```js
  function fillReels(rng) {
    const C = LF.CONFIG, cap = C.MAX_SCATTERS || 5;
    const reels = new Array(C.COLS); let sc = 0;
    for (let c = 0; c < C.COLS; c++) {
      reels[c] = new Array(C.ROWS);
      for (let r = 0; r < C.ROWS; r++) {
        let s = M.pick(rng);
        if (s.kind === "scatter") { if (sc >= cap) s = M.pickNoSc(rng); else sc++; }
        reels[c][r] = s.id;
      }
    }
    return reels;
  }
```
`SLOT 1/src/math.js:100-112`

There are no strips. The 25 cells are i.i.d. apart from the global scatter cap.

### 5.2 What the SDK does

`Board.create_board_reelstrips` picks one random stop per reel and reads `num_rows` **contiguous**
symbols with wraparound:

```python
        reel_positions = [random.randrange(0, len(self.reelstrip[reel])) for reel in range(self.config.num_reels)]
        ...
            for row in range(self.config.num_rows[reel]):
                sym_id = self.reelstrip[reel][(reel_pos + row) % len(self.reelstrip[reel])]
                sym = self.create_symbol(sym_id)
                board[reel][row] = sym
```
`src/calculations/board.py:27, 41-44`

**Answer to the question asked: independent weighted cells are not supported natively.** I read
every generator in `src/calculations/` — `board.py` is the only one, and `draw_board` calls only
`create_board_reelstrips` or `force_special_board` (which itself calls
`force_board_from_reelstrips`). `cluster.py`, `lines.py`, `scatter.py`, `tumble.py`, `ways.py` are
all *evaluators*; none generate a board. The strip is the model.

### 5.3 Two ways to bridge it

**Option A — emulate with a long shuffled strip (recommended).**

A uniformly random stop on a strip of length `L` containing symbol `s` exactly `w_s · L / Σw`
times gives **exactly** our marginal per-cell probability. Our weights sum to 126
(`26+24+22+16+13+10+8+5+2`), so a length-126 strip with counts `K:26, Q:24, J:22, CUFFS:16,
WHISKEY:13, BOSS1:10, BOSS2:8, W:5, SC:2` reproduces every marginal exactly.

What differs is the **joint** distribution within a reel: our five rows are independent draws;
theirs are a contiguous window of a fixed strip. For a randomly shuffled strip, the window
behaves like sampling *without* replacement, so per-reel symbol counts are hypergeometric rather
than binomial — variance lower by a factor of roughly `(L-R)/(L-1)` = `121/125` ≈ `0.968` at
`L = 126, R = 5`. Since ways = product of per-reel counts, this shifts RTP slightly downward and
compresses the tail slightly.

Two knobs make the gap negligible:
- **Lengthen the strip.** Use `L = 1260` or `12600` with proportional counts. The
  hypergeometric→binomial gap goes as `R/L`; at `L = 12600` it is ~0.04%.
- **Shuffle, then measure.** A fixed strip has a fixed empirical window distribution with
  sampling noise ~`1/√L` around the target. Generate several candidate shuffles, simulate each,
  keep the one whose measured RTP/hit-rate is closest to target. The SDK re-measures everything
  anyway, so exactness up front is not required — only a strip we have measured.

Strips also unlock what we *should* want: our base game is 19.97% dead with 75.19% of spins in
0–1x carrying only 13.95% of RTP. That flatness is a direct consequence of i.i.d. cells. Strips
let us stack symbols and shape the distribution — the fix `../math/01-volatility-and-distribution-shaping.md`
calls for. Independent cells are an implementation accident, not a design requirement.

**Option B — override the board generator (exact, more surface).**

`GameStateOverride` exists precisely to replace universal behaviour, so overriding
`create_board_reelstrips` to draw i.i.d. cells is legitimate and would make the Python math
bit-identical to `math.js`. The cost is that four SDK facilities assume strips and must be
overridden or synthesised alongside it:

| Depends on strips | Where | What breaks |
|---|---|---|
| `force_special_board` / `_force_special_board` | `board.py:215-267` | `force_freegame` distributions — uses `get_syms_on_reel` to find scatter stop positions |
| `top_symbols` / `bottom_symbols` | `board.py:32-40` | `reveal_event` padding rows; must be synthesised |
| `reel_positions` | `board.py:27` | emitted as `paddingPositions` in `reveal_event`; frontend uses it |
| `anticipation` | `board.py:59-67` | must be recomputed, and the monotonicity assert at `board.py:65-67` must still hold |

Roughly 60–80 lines of override. Viable, but it forfeits the strip-shaping upside and adds
permanent maintenance drift against upstream. **Take Option A.**

### 5.4 The scatter cap has no home either

Our generator caps scatters at 5 per board by re-drawing from a scatter-free table
(`math.js:107`, `M.pickNoSc`). The SDK has no such concept; it counts what lands. With a strip
model the cap is achieved differently and more cleanly: put **at most one `SC` per reel** on each
strip and never stack it. The SDK's own docstring warns about exactly this:

```python
        Note: If it is possible for two target symbols to appear on one reel, this method
        will not be able to guarantee an exact number of target symbols or actually random
        reel positions. I.e. Ensure the reels do not have stacked scatter symbols.
```
`src/calculations/board.py:225-227`

With one `SC` per strip and no stacking within a 5-row window, max scatters = 5 = our
`MAX_SCATTERS`, and `freespin_triggers` never sees an out-of-range key.

⚠ Note this *changes the scatter distribution*. Ours is Binomial(25, 2/126) — mean 0.397,
P(≥3) drives our 1-in-141. Theirs becomes ~Binomial(5, 5/126)-ish per-reel-at-most-one. The
trigger frequency must be re-tuned via strip scatter density, not assumed to carry over.

---

## 6. The exact event stream our round emits

Event `type` strings come from `src/events/event_constants.py` — this is the complete set at
`e2f0db9`:

```python
class EventConstants(Enum):
    "Define all standard event 'type' keys."
    REVEAL = "reveal"
    WIN_DATA = "winInfo"
    FINAL_WIN = "finalWin"
    SET_WIN = "setWin"
    SET_TOTAL_WIN = "setTotalWin"
    WINCAP = "wincap"
    UPDATE_FS = "updateFreeSpin"
    FREESPINTRIGGER = "freeSpinTrigger"
    FREESPINRETRIGGER = "freeSpinRetrigger"
    FREE_SPIN_END = "freeSpinEnd"
    ENTER_BONUS = "enterBonus"
    TUMBLE_BOARD = "tumbleBoard"
    SET_TUMBLE_WIN = "setTumbleWin"
    UPDATE_TUMBLE_WIN = "updateTumbleWin"
    UPDATE_GLOBAL_MULT = "updateGlobalMult"
```

Every event carries `"index": len(gamestate.book.events)` — a monotonic ordinal within the book.

### 6.1 Base spin, no feature

| # | `type` | Payload | Emitted by |
|---|---|---|---|
| 0 | `reveal` | `board`, `paddingPositions`, `gameType: "basegame"`, `anticipation` | `draw_board(emit_event=True)` |
| 1 | `winInfo` | `totalWin`, `wins[]` — only if `spin_win > 0` | `Ways.emit_wayswin_events` |
| 2 | `setWin` | `amount`, `winLevel` — only if `spin_win > 0` and not capped | ” |
| 3 | `setTotalWin` | `amount` | ” (always) |
| 4 | `finalWin` | `amount` | `evaluate_finalwin` |

All monetary amounts are **integer cents of the bet multiplier**: `int(round(x * 100, 0))`.

### 6.2 The `reveal` payload, and where our sequential win reveal lives

```python
    event = {
        "index": len(gamestate.book.events),
        "type": EventConstants.REVEAL.value,
        "board": board_client,
        "paddingPositions": gamestate.reel_positions,
        "gameType": gamestate.gametype,
        "anticipation": gamestate.anticipation,
    }
```
`src/events/events.py:37-44`

With `include_padding = True` each reel in `board` is **7 entries, not 5** — a top and bottom
symbol are prepended/appended (`events.py:30-35`). Every winning-symbol `row` index in `winInfo`
is correspondingly shifted by +1 (`events.py:150`). Our `grid.js` indexes rows 0–4 with no
padding; the frontend adapter must account for the offset or we set `include_padding = False`.

**Our drop choreography and sequential win reveal are not events.** There is exactly one `reveal`
per spin carrying the whole board, and one `winInfo` carrying **all** wins at once. Our
`TIMING.dropStagger`, `connectGap`, `stepPause`, `winHold` and the per-line `ln.cells` ordering we
build in `M.evaluate` (`math.js:176-187`) are frontend presentation, driven off the single
`winInfo`. That is fine and is how their own games work — but note that `Ways.get_ways_data`
**does not order the wins**; it iterates `potential_wins`, a `defaultdict` keyed by whatever
appeared on reel 0. If we want a deterministic reveal order (ours is `C.SYMBOLS` order, low→high),
the frontend must sort `wins[]` itself, or we sort in a `game_executables` override.

Scatter tension is likewise derived, not emitted as its own event — from the `anticipation` array:

```python
        if first_scatter_reel > -1 and first_scatter_reel != self.config.num_reels:
            count = 1
            for reel in range(first_scatter_reel, self.config.num_reels):
                anticipation[reel] = count
                count += 1
```
`src/calculations/board.py:59-63`

Driven by `self.config.anticipation_triggers`, which in `0_0_ways` is
`{basegame: 2, freegame: 1}` — i.e. start anticipating after the 2nd scatter in base. That matches
our behaviour (`TIMING.sweatSlow`/`sweatPause` engage on the reel after the 2nd scatter). Set
`anticipation_triggers = {self.basegame_type: 2, self.freegame_type: 1}`.

Our `scatterTensionShort` (350 ms glow at exactly 2 scatters, no trigger) has no math
counterpart — it is inferable frontend-side from the scatter count in `board`.

### 6.3 Base spin that triggers free spins

From `games/0_0_ways/gamestate.py`, which we fork nearly verbatim:

```python
    def run_spin(self, sim: int, simulation_seed=None) -> None:
        self.reset_seed(sim)
        self.repeat = True
        while self.repeat:
            self.reset_book()
            self.draw_board(emit_event=True)

            # Evaluate base-game board
            self.evaluate_ways_board()

            self.win_manager.update_gametype_wins(self.gametype)
            # Check Scatter condition and trigger freegame
            if self.check_fs_condition() and self.check_freespin_entry():
                self.run_freespin_from_base()

            self.evaluate_finalwin()
            self.check_repeat()

        self.imprint_wins()
```

Resulting stream:

```
reveal            gameType=basegame, anticipation=[0,0,1,2,3]
winInfo           base-board ways wins            (if any)
setWin            (if any)
setTotalWin
freeSpinTrigger   totalFs=10|12|15, positions=[{reel,row},...]
  --- per free spin, from run_freespin() ---
  updateFreeSpin  amount=<fs BEFORE increment>, total=<tot_fs>
  reveal          gameType=freegame
  winInfo         (if any)  ← wins already multiplied by globalMult
  setWin          (if any)
  setTotalWin
  freeSpinRetrigger totalFs=<new total>, positions=[...]   (if scatters ≥ 2)
  updateGlobalMult  globalMult=<new value>                  (our custom call)
  --- end loop ---
freeSpinEnd       amount=<freegame_wins>, winLevel
finalWin          amount=<min(running_bet_win, wincap)>
```

⚠ `update_freespin_event` emits **before** incrementing, so the first free spin reports
`amount: 0`:

```python
    def update_freespin(self) -> None:
        """Called before a new reveal during freegame."""
        update_freespin_event(self)
        self.fs += 1
```
`src/executables/executables.py:86-89`

That is upstream behaviour, not a bug we introduce — but the frontend must not display it raw.

### 6.4 The wincap path

`evaluate_wincap` is called from inside `Ways.emit_wayswin_events`:

```python
    @staticmethod
    def emit_wayswin_events(gamestate) -> None:
        """Transmit win events asociated with ways wins."""
        if gamestate.win_manager.spin_win > 0:
            win_info_event(gamestate)
            gamestate.evaluate_wincap()
            set_win_event(gamestate)
        set_total_event(gamestate)
```
`src/calculations/ways.py:144-151`

```python
    def evaluate_wincap(self) -> None:
        """Indicate spin functions should stop once wincap is reached."""
        if self.win_manager.running_bet_win >= self.config.wincap and not (self.wincap_triggered):
            self.wincap_triggered = True
            wincap_event(self)
            return True
        return False
```
`src/executables/executables.py:35-41`

Note what it does *not* do: **nothing breaks the free-spin loop.** `run_freespin`'s
`while self.fs < self.tot_fs:` keeps going. The payout is still correct — `update_final_win` does
`min(self.win_manager.running_bet_win, self.config.wincap)` — and this matches our
`Math.min(total, C.MAX_WIN_X)` at `math.js:159`. But the event stream keeps emitting spins after
the cap, and `set_win_event` silently stops emitting (`if not gamestate.wincap_triggered`), so the
frontend sees `winInfo` with no `setWin`. Real games break the loop. **Port task: add
`if self.wincap_triggered: break` to `run_freespin`.**

Separately, our cap has never been reached: max observed **7702x in 50M spins**, cap 10 000x.
Under the Stake model the `wincap` criteria is a first-class distribution with its own quota
(`0_0_ways` uses `quota=0.001` with `"force_wincap": True`), and `check_game_repeat` rejects any
simulation whose `final_win` is not exactly the cap:

```python
    def check_game_repeat(self):
        """Verify final simulation outcomes satisfied all distribution/criteria conditions."""
        if self.repeat is False:
            win_criteria = self.get_current_betmode_distributions().get_win_criteria()
            if win_criteria is not None and self.final_win != win_criteria:
                self.repeat = True
```
`games/0_0_ways/game_override.py:24-29`

So the port **forces** us to fix the decorative-cap problem flagged in
`../_audit/04-simulator-drift.md` item 5: if the cap is unreachable the `wincap` distribution will
spin forever and the build will hang on repeat warnings. `0_0_ways` handles this with a dedicated
high-volatility strip `FRWCAP.csv` weighted 5:1 against `FR0` in the wincap distribution
(`game_config.py:92-95`). We need the same.

### 6.5 Events we will never emit

`tumbleBoard`, `setTumbleWin`, `updateTumbleWin` — Chain Games has no tumble
(`config.js:3`: "kein Tumble"). `M.pickNoSc` exists only for the scatter cap, not for refills.
Drop `Tumble` from the inheritance chain or simply never call it (`Executables` inherits
`Tumble`, so the methods exist harmlessly).

---

## 7. What needs custom code

### 7.1 The progressive multiplier — the main one

Ours: starts at 2, **+3 after every free spin**, applies to the whole feature, capped at 5000.

```js
    let m = mc.start || 1; // gilt fürs ganze Feature, steigt JEDEN Spin
    while (left > 0 && done < maxSpins) {
      left--; done++;
      const reels = fillReels(rng);
      const w = M.waysEval(reels).totalX;
      fsWin += w * m;                                       // Spin-Win × aktueller Multi
      m = Math.min(mc.max || 100, m + (mc.perSpin || 1));   // Multi wächst mit JEDEM Freispiel
      left += M.retriggerSpins(countScattersReels(reels));
    }
```
`SLOT 1/src/math.js:140-148`

The SDK has the right *shape* — a `global_multiplier` on the gamestate, an `updateGlobalMult`
event, and a `"global"` multiplier strategy in `Ways.get_ways_data`. But three defaults are wrong:

1. `reset_book` sets `self.global_multiplier = 1` (`src/state/state.py:78`), we need 2 at feature start.
2. `update_global_mult` increments by exactly 1 with no cap:
   ```python
       def update_global_mult(self) -> None:
           """Increment multiplier value and emit corresponding event."""
           self.global_multiplier += 1
           update_global_mult_event(self)
   ```
   `src/executables/executables.py:102-105`
3. `0_0_ways`'s `evaluate_ways_board` never passes the multiplier through — it uses the default
   `multiplier_strategy="symbol"`, `global_multiplier=1`:
   ```python
       def evaluate_ways_board(self):
           """Populate win-data, record wins, transmit events"""
           self.win_data = Ways.get_ways_data(self.config, self.board)
   ```
   `games/0_0_ways/game_executables.py:8-10`

Fix — in our `game_executables.py` and `game_override.py`:

```python
    # game_executables.py
    def evaluate_ways_board(self):
        self.win_data = Ways.get_ways_data(
            self.config,
            self.board,
            global_multiplier=self.global_multiplier,
            multiplier_strategy="global",
        )
        if self.win_data["totalWin"] > 0:
            Ways.record_ways_wins(self)
            self.win_manager.update_spinwin(self.win_data["totalWin"])
        Ways.emit_wayswin_events(self)

    # game_override.py
    def update_global_mult(self) -> None:
        self.global_multiplier = min(
            self.config.mult_max,                       # 5000
            self.global_multiplier + self.config.mult_step,   # +3
        )
        update_global_mult_event(self)
```

and set `self.global_multiplier = self.config.mult_start` (= 2) in an override of `reset_fs_spin`,
then call `self.update_global_mult()` at the end of each `run_freespin` iteration — *after*
`update_gametype_wins`, matching our order (win applied at the pre-increment multiplier).

`mult_start`, `mult_step`, `mult_max` are our own additions to `GameConfig`; the base `Config`
has no such fields. They will **not** appear in the generated frontend config
(`make_fe_config` emits a fixed field set) — the frontend must read the multiplier from the
`updateGlobalMult` events.

Verify the `"global"` strategy does what we need — `src/calculations/ways.py:100-124`:

```python
            match multiplier_strategy:
                case "global":
                    win_multiplier = global_multiplier
                ...
                win_amt, multiplier = apply_mult(
                    board=board, strategy="global",
                    win_amount=win, global_multiplier=win_multiplier,
                )
```

It multiplies each symbol's win by the global multiplier and reports both `globalMult` and
`winWithoutMult` in `meta` — better than our JS, which only tracks the product.

### 7.2 ⚠ A genuine ways-evaluation divergence: wild-only reel 1

This is the finding most likely to cost us silently. Our evaluator iterates **all** symbols and
counts wilds on every reel including reel 0:

```js
    for (const sym of C.SYMBOLS) {
      if (sym.kind === "wild" || sym.kind === "scatter" || !sym.pays) continue;
      let ways = 1, nr = 0;
      for (let c = 0; c < cols; c++) {
        const cnt = (cntR[c][sym.id] || 0) + wildR[c];
        if (cnt === 0) break;
        ways *= cnt; nr++;
      }
```
`SLOT 1/src/math.js:83-90`

So if reel 1 contains **only wilds** (no `BOSS2`) and reels 2–5 contain `BOSS2`, we pay a
5-of-a-kind. The SDK does not. It seeds its candidate set **exclusively from symbols physically
present on reel 0**:

```python
        for reel, _ in enumerate(board):
            for row, _ in enumerate(board[reel]):
                sym = board[reel][row]
                if reel == 0 and sym.name not in potential_wins:
                    potential_wins[sym.name] = [[] for _ in range(len(board))]
                    potential_wins[sym.name][0] = [{"reel": reel, "row": row}]
                elif sym.name in potential_wins:
                    potential_wins[sym.name][reel].append({"reel": reel, "row": row})
```
`src/calculations/ways.py:35-42`

`BOSS2` never becomes a key, so it never pays — even though `wilds[0]` is populated and would
have been counted had the key existed. With `W` at weight 5/126 and 5 rows, P(reel 1 is all-wild)
is tiny (`(5/126)^5 ≈ 1.6e-7`), so the RTP impact is negligible — but the *rule* differs, and a
player who sees five wilds on reel 1 and no win will file a complaint.

**Decide explicitly which rule ships**, and write it down. If we keep ours, override
`get_ways_data`. If we adopt theirs, `math.js` must change too — and the differential test in §9
will catch it, which is the point.

(Related, cosmetic: `Ways.record_ways_wins` records `"kind": len(win["positions"])` — the number
of winning cells, not the reel count. `src/calculations/ways.py:156-160`. That only affects the
statistics `record` keys, not payouts, but do not read that field as "kind".)

### 7.3 The `x3 boost` toggle

Ours is a runtime toggle that triples the bet and triples scatter weight:

```js
    boost: {
      active: false,
      betMultiplier: 3,
      scatterWeightMultiplier: 3,
    },
```
`SLOT 1/src/config.js:125-129`

The SDK has no runtime toggle — but it does not need one. It is a **separate `BetMode`** with
`cost=3.0`, `is_feature=True`, `is_buybonus=False`, and its own `reel_weights` pointing at a
scatter-enriched strip (`BR0_BOOST.csv` with 3× the `SC` density). This is the standard "ante bet"
pattern. See §8.

⚠ Our boost multiplies the *weight* by 3, which changes every other symbol's probability too
(scatter goes 2/126 → 6/130, and e.g. `K` goes 26/126 → 26/130). A separate strip lets us decide
that deliberately rather than inherit it from the arithmetic.

### 7.4 `maxSpins: 400`

No SDK equivalent. Our loop guard against runaway retriggers is a plain `done < maxSpins`. Port as
a counter in the overridden `run_freespin`. It matters more under the SDK because a `force_freegame`
distribution can retry a long time; combined with the wincap-break from §6.4, the loop should be:

```python
    while self.fs < self.tot_fs and self.fs < self.config.max_fs_spins:
        ...
        if self.wincap_triggered:
            break
```

---

## 8. Bet modes — mapping our buys

`BetMode` takes exactly these fields (`src/config/betmode.py:20-30`) — there are no others:

```python
    def __init__(
        self,
        name: str,
        cost: float,
        rtp: float,
        max_win: float,
        auto_close_disabled: bool,
        is_feature: bool,
        is_buybonus: bool,
        distributions: List[object],
    ):
```

Mapping from `LF.CONFIG.BUY`:

| Ours | `BetMode` | Notes |
|---|---|---|
| base spin | `name="base", cost=1.0, is_feature=True, is_buybonus=False` | `0_0_ways` sets `is_feature=True` on base; that flag surfaces in the frontend config as `"feature"` |
| `BUY.feature[3] = {cost:104, scatters:3}` | `name="bonus3", cost=104.0, is_buybonus=True` | distribution forces exactly 3 scatters |
| `BUY.feature[4] = {cost:144, scatters:4}` | `name="bonus4", cost=144.0, is_buybonus=True` | distribution forces exactly 4 scatters |
| `BUY.boost` (×3 bet, ×3 scatter) | `name="boost", cost=3.0, is_feature=True, is_buybonus=False` | separate scatter-enriched strip |

Forcing an exact scatter count is done through the distribution's `scatter_triggers` weights,
which `draw_board` consumes:

```python
        if (
            self.get_current_distribution_conditions()["force_freegame"]
            and self.gametype == self.config.basegame_type
        ):
            num_scatters = get_random_outcome(self.get_current_distribution_conditions()["scatter_triggers"])
            self.force_special_board(trigger_symbol, num_scatters)
```
`src/calculations/board.py:195-200`

So `bonus3` uses `"scatter_triggers": {3: 1}` and `bonus4` uses `{4: 1}` — a weight map, not a
count. `0_0_ways`'s buy mode uses `{3: 100, 4: 20, 5: 5}`, i.e. a *mixed* buy. We must decide:
our current buys are deterministic (`playBuyX(rng, scatters)` at `math.js:163-167` awards exactly
`trigger[scatters]`), so `{3: 1}` / `{4: 1}` preserves current behaviour.

⚠ **Our buy prices will move.** `104x` and `144x` were calibrated by `simfast.js` against the
i.i.d. board. Once the strip model and the re-scaled paytable land, buy RTP changes and the prices
must be re-derived. Note also the buy prices imply a buy RTP of ~96% on a 95.95% base — consistent,
but the SDK will report the real figure per mode from the optimised lookup table, so this becomes
measurable rather than asserted.

Also note `is_feature=True` on the base mode in `0_0_ways` while `is_buybonus=False`; and on the
`bonus` mode the reverse (`is_feature=False, is_buybonus=True`). Both flags flow through to the
frontend config unchanged via `pass_fe_betmode` (`write_configs.py:64-73`). Copy that convention.

---

## 9. The distribution / optimisation model — and what our numbers become

This is the part worth adopting regardless of whether we port.

### 9.1 Distributions are simulation *quotas*, not shipped probabilities

A `Distribution` (`src/config/distributions.py`) declares a criteria name, a quota, an optional
exact `win_criteria`, and a `conditions` dict. `reel_weights` is the only mandatory condition:

```python
        required_distribution_conditions: list = [
            "reel_weights",
        ],
        default_distribution_conditions: dict = {"force_wincap": False, "force_freegame": False},
```

The quota governs **how much of the simulated book library** is spent on that outcome class. It is
not the probability the player experiences — the optimiser sets that. Generating 40% zero-win
books (as `0_0_ways` does) does not mean 40% of spins pay zero; it means the library has enough
zero-win books to draw on.

### 9.2 The optimiser sets the shipped distribution

`OptimizationSetup` in `game_optimization.py` declares per-criteria targets:

```python
            "base": {
                "conditions": {
                    "wincap": ConstructConditions(rtp=0.001, av_win=wincaps["base"], search_conditions=wincaps["base"]).return_dict(),
                    "0": ConstructConditions(rtp=0, av_win=0, search_conditions=0).return_dict(),
                    "freegame": ConstructConditions(rtp=0.376, hr=200, search_conditions={"symbol": "scatter"}).return_dict(),
                    "basegame": ConstructConditions(hr=3.5, rtp=0.59).return_dict(),
                },
```

`rtp` = share of total RTP from that criteria; `hr` = hit rate as 1-in-N. Our measured profile
translates directly:

| Our measurement | `base` mode condition |
|---|---|
| base RTP 22.65% | `"basegame": ConstructConditions(rtp=0.2265, hr=1.25)` — 80.03% hit ⇒ hr ≈ 1/0.8003 ≈ 1.25 |
| feature RTP 73.30% | `"freegame": ConstructConditions(rtp=0.7330, hr=141, search_conditions={"symbol": "scatter"})` |
| dead spins 19.97% | `"0": ConstructConditions(rtp=0, av_win=0, search_conditions=0)` |
| cap 10 000x, never observed | `"wincap": ConstructConditions(rtp=<small>, av_win=10000, search_conditions=10000)` |

Sum of the `rtp` values must be the mode RTP (0.2265 + 0.7330 ≈ 0.9595, leaving a sliver for
wincap — which is itself the argument for deciding a real, non-zero wincap RTP contribution).

`ConstructScaling` then reshapes *within* a criteria by boosting or suppressing specific win
ranges — this is the direct lever on our defective 0–1x bucket:

```python
                        {
                            "criteria": "basegame",
                            "scale_factor": 1.2,
                            "win_range": (1, 2),
                            "probability": 1.0,
                        },
```

Our problem is 75.19% of spins in 0–1x carrying 13.95% of RTP. Under this model that is fixed by a
`scale_factor < 1` on `win_range: (0, 1)` and `> 1` on the 5–50x band, then letting the optimiser
rebalance. **We cannot do that today at all** — our only knob is a single global `PAY_SCALE`.

### 9.3 ⚠ The RTP components must sum exactly — this is an assert, not a guideline

`verify_optimization_input` runs at `OptimizationSetup.__init__` and will refuse to start:

```python
        # Verify optimization segmentation matches target RTP
        bm_rtp = bm.get_rtp()
        param_rtp = 0.0
        param_conditions = opt_dict[mode_name]["conditions"].values()
        for p in param_conditions:
            param_rtp += p["rtp"]

        assert round(bm_rtp, 5) == round(param_rtp, 5), "Optimization RTP does not match betmode RTP."
```
`optimization_program/optimization_config.py:171-178`

It also asserts that every distribution criteria has a matching `conditions` entry
(`optimization_config.py:169`). So our four base criteria must carry RTP shares summing to
**exactly** `0.9595` at 5 decimal places. Our measured split (base 22.65% / feature 73.30%) sums
to 0.9595 with nothing left for `wincap` — but `wincap` must carry a non-zero share (§9.5). The
correct decomposition is therefore a deliberate reallocation, e.g.
`basegame 0.2265 + freegame 0.7320 + wincap 0.0010 + "0" 0.0 = 0.9595`, not a copy of the current
numbers.

### 9.4 `ConstructConditions` semantics — confirmed from source

```python
        if rtp is None or rtp == "x":
            assert all(
                [av_win is not None, hr is not None]
            ), "if RTP is not specified, hit-rate (hr) and average win amount (av_win) must be given. "
            rtp = round(av_win / hr, 5)
```
`optimization_program/optimization_config.py:98-102`

- `hr` is a **1-in-N hit rate** (`rtp = av_win / hr`). Our 80.03% hit rate is `hr ≈ 1.25`; our
  1-in-141 feature is `hr = 141`.
- `"x"` is a sentinel meaning "solve for this" — `0_0_ways` uses `hr="x"` on the bonus mode's
  `freegame` condition, and it is passed through to the Rust optimiser as the string `"x"`
  (`write_configs.py:120-121`). Use it for the buy modes where the trigger is forced.
- `search_conditions` is overloaded by type (`optimization_config.py:106-120`): a number → exact
  payout match `(x, x)`; a tuple → payout range `(min, max)`; a dict → a `force_search` on
  recorded keys, e.g. `{"symbol": "scatter"}`, which matches what `gamestate.record(...)` wrote.
- At most one of `rtp` / `av_win` / `hr` may be `None`.

`ConstructParameters` maps onto internal optimiser names that reveal what the knobs actually do:

```python
        self.parameters = {
            "num_show_pigs": num_show,
            "num_pigs_per_fence": num_per_fence,
            "min_mean_to_median": min_m2m,
            "max_mean_to_median": max_m2m,
            "pmb_rtp": pmb_rtp,
            "simulation_trials": sim_trials,
            "test_spins": test_spins,
            "test_spins_weights": test_weights,
            "score_type": score_type,
            "max_trial_dist": max_trial_dist,
        }
```
`optimization_program/optimization_config.py:71-82`

`min_mean_to_median` / `max_mean_to_median` (4 and 8 in `0_0_ways`) constrain the **shape** of the
weighted payout distribution directly — a mean-to-median band is precisely the statistic that our
"75% of spins in 0–1x" defect blows out. `test_spins` / `test_spins_weights` score the result over
simulated sessions of 50/100/200 spins, i.e. the optimiser optimises *session experience*, not
just the long-run mean. That is the substantive idea worth taking from this platform.

### 9.5 ⚠ Approval requirements make two of our numbers blocking

From `StakeEngine/docs`, `src/routes/docs/approval/math-requirements/+page.svx`:

> "The maximum win must be realistically obtainable (typically more frequent than 1 in
> 10,000,000, depending on payout amount)."

Our 10 000x cap was **not reached once in 50 million spins**. As it stands the game fails this
requirement. `../_audit/04-simulator-drift.md` flagged the cap as "decorative"; the platform
treats it as a rejection criterion. This moves task 13 from nice-to-have to blocking.

> "For multiple modes, all must fall within a 0.5% variation (e.g., base game at 97% RTP requires
> other modes to be between 96.5% and 97.5%)."

With base at 95.95%, every buy mode and the boost mode must land in **95.45%–96.45%**. Our current
buy prices (104x / 144x, "Buy-RTP ~96% per Sim") are nominally inside that band, but they were set
by `simfast.js` and will move (§8). This is a hard constraint on task 11, not a target.

Two further requirements bear directly on our measured profile:

> "A reasonable portion of simulations should yield paying results (e.g., 90,000 non-paying
> results out of 100,000 may be grounds for rejection)."

Our 19.97% dead rate is comfortably fine — our problem is the opposite (too many tiny wins).

> "Inspect hit-rates for win-ranges to avoid gaps where expected win amounts are unobtainable
> (e.g., intermediate wins should exist between small payouts and the maximum payout amount)."

This is the bucket histogram from `04-simulator-drift.md`, as an approval criterion. Our 7702x max
observed against a 10 000x cap is exactly the "gap near the top" this warns about.

Overall RTP band is 90.0%–98.0%; 95.95% is fine.

### 9.6 Quotas are library shares — confirmed

```python
def get_sim_splits(gamestate: object, num_sims: int, betmode_name: str) -> Dict[str, int]:
    """Ensure assignment of criteria to all simulations numbers."""
    betmode_distributions = gamestate.get_betmode(betmode_name).get_distributions()
    num_sims_criteria = {d._criteria: max(int(num_sims * d._quota), 1) for d in betmode_distributions}
```
`src/state/run_sims.py:83-86`

Quota × `num_sims` = number of books generated for that criteria. Confirms §9.1. `Distribution`
also accepts `fixed_amt` instead of `quota` for an absolute book count
(`src/config/distributions.py:23-25` — exactly one of the two must be set).

Also note `create_books` **mutates the config wincap per bet mode** before simulating:

```python
                # mode-level wincap override
                gamestate.config.wincap = bm.get_wincap()
```
`src/state/run_sims.py:47-48`

So `BetMode.max_win` — not `Config.wincap` — is the operative cap during simulation. Set both.

---

## 10. The `simfast.js` divergence, and how the port collapses it

### 10.1 Current state

Per `../_audit/04-simulator-drift.md`: `sim.js` is dead (`M.newBoard is not a function`), and
`simfast.js` runs but is a **second, hand-maintained implementation** of the rules. Our shipped
`PAY_SCALE: 0.003134` — and therefore every number in this document's header — is calibrated by
`simfast.js` against rules that are *asserted*, not proven, to match `math.js`. There is no
equivalence test.

### 10.2 The port is the moment to collapse it — and it collapses it structurally

Under the Stake model there is exactly one implementation, in Python, and **the game does not
compute outcomes at all**. The RGS serves a pre-simulated book. The frontend replays events. So:

- `math.js` stops being the outcome authority. It becomes an event *renderer*.
- `simfast.js` has no reason to exist. Its job (measure the distribution) is done by
  `create_books` + `utils/game_analytics/run_analysis.create_stat_sheet`, which is the same code
  path that produces the shipped weights. **Measurement and production become the same artefact** —
  that is the property `04-simulator-drift.md` asked for, obtained for free rather than by adding
  a test.

That is the strongest single argument for porting.

### 10.3 But do not skip the differential test — run it *during* the port

The port itself is a third implementation, and it is the one that changes the rules (§7.2 wild
seeding, §4.3 rounding, §5 board model). Porting blind means we would never learn whether our
current 95.95% was real.

Concrete plan, in order:

1. **Before touching Python**, build the differential harness in JS: seeded RNG, N spins through
   `math.js` and through `simfast.js`, assert equal per-spin outcome. Half a day. This answers
   "was our shipped RTP ever right?" — a question we currently cannot answer, and one that stops
   being answerable the moment we delete `simfast.js`.
2. **Port with the board model held fixed.** Implement Option B (i.i.d. cell override, §5.3)
   *first*, purely as a bridge, and diff the Python against `math.js` on the same seeded stream.
   Python's `random` and our JS `rng()` differ, so compare **distributions, not spin-by-spin**:
   RTP, hit rate, the `04-simulator-drift.md` bucket histogram, and trigger frequency, over
   ≥50M spins each. Agreement to within Monte-Carlo error proves the port.
3. **Then swap in strips (Option A)** and re-tune. Now the numbers *should* move, and we know any
   movement is the model change and not a porting bug — because step 2 pinned it.
4. Delete `simfast.js` and `sim.js`. Keep `math.js` as the renderer only.

Step 2 is the part people skip. It is what converts "the port probably works" into "the port
demonstrably reproduces the game we measured".

---

## 11. Ordered task list with effort estimates

Effort in focused engineer-days. Assumes Python 3 + Rust/Cargo toolchain (the optimiser needs
Cargo; see the SDK's own setup docs).

| # | Task | Effort | Blocks |
|---|---|---|---|
| 1 | Differential harness `math.js` vs `simfast.js`, seeded, N=10M. Record the answer. | 0.5 d | — |
| 2 | Fix or delete `sim.js`; add the bucket histogram + SD + P(≥1000x) + cap-hit reporting from `04-simulator-drift.md` to whichever simulator survives | 0.5 d | 1 |
| 3 | Toolchain: clone at `e2f0db9`, Python venv, Rust/Cargo, run `games/0_0_ways/run.py` unmodified end-to-end and confirm it produces books + lookup tables | 0.5 d | — |
| 4 | Fork `0_0_ways` → `games/chain_games`. Port `GameConfig`: dims, symbols, `special_symbols`, dense `freespin_triggers`, `anticipation_triggers`, `wincap` | 1 d | 3 |
| 5 | **Re-express the paytable in real units** (kill `PAY_SCALE`), verify no win rounds to 0.00 at ways=1 | 1 d | 4 |
| 6 | Custom multiplier: `mult_start/step/max` on config, override `update_global_mult`, `reset_fs_spin`, `evaluate_ways_board` with `multiplier_strategy="global"` | 0.5 d | 4 |
| 7 | Override `run_freespin`: wincap break, `max_fs_spins` guard, retrigger, multiplier increment ordering | 0.5 d | 6 |
| 8 | **Bridge board model** — override `create_board_reelstrips` for i.i.d. cells (Option B), plus `force_special_board`, `top/bottom_symbols`, `reel_positions`, `anticipation` | 1.5 d | 4 |
| 9 | **Distributional diff**: Python (task 8) vs `math.js`, ≥50M spins, on RTP / hit rate / buckets / trigger rate. Reconcile every gap, including the §7.2 wild rule | 1.5 d | 5,6,7,8 |
| 10 | Build reel strips (Option A): generate candidate shuffles at L≈12600, measure, select. Swap out the Option B override | 1.5 d | 9 |
| 11 | Bet modes: `base`, `bonus3`, `bonus4`, `boost` + scatter-enriched strip. Re-derive buy prices from measured buy RTP | 1 d | 10 |
| 12 | `OptimizationSetup`: conditions from our measured splits (summing exactly to `rtp`, §9.3), `ConstructScaling` to fix the 0–1x bucket, `ConstructFenceBias`, mean-to-median band | 2–4 d | 11 |
| 13 | **BLOCKING** — make the wincap reachable at better than 1-in-10M (dedicated high-volatility FS strip à la `FRWCAP.csv`); confirm the `wincap` distribution converges instead of hanging | 1 d | 10 |
| 14 | Frontend adapter: PixiJS renderer consumes the book event stream (padding row offset, `winInfo` ordering, `updateGlobalMult`, `updateFreeSpin` off-by-one) | 3–5 d | 7 |
| 15 | `run_format_checks` / `utils/rgs_verification.execute_all_tests`, stat sheet, publish files | 0.5 d | 12 |

**Math-only total: ~13–17 days.** With the frontend adapter: **~16–22 days.**

Task 12 is the widest estimate and the one that decides the game's feel. Task 14 is a rewrite of
how `engine.js`/`grid.js` get their outcome — currently they call `M.evaluate` locally; under the
Stake model they must replay a server-supplied event list.

---

## 12. Recommendation

**Port — but stage it, and do not run both models in parallel beyond the port window.**

Reasoning:

1. **The distribution/optimisation model is the actual prize, and it is not portable back to our
   codebase.** The owner wants it "regardless". It cannot be had regardless — it is inseparable
   from the pre-simulated-book architecture. Weight-per-book optimisation only works if outcomes
   are enumerated ahead of time. Adopting the *model* means adopting the *architecture*.

2. **Our worst measured defects are exactly what their tooling fixes.** 75.19% of spins in 0–1x
   carrying 13.95% of RTP is unfixable with a single global `PAY_SCALE`; it is a
   `ConstructScaling` entry under their model. A 10 000x cap never reached in 50M spins is a
   `wincap` distribution that will refuse to converge until we make it reachable — the tooling
   forces the fix rather than letting it slide.

3. **It collapses the two-implementation problem structurally**, not by discipline (§10.2).

4. **Rebuild is not meaningfully cheaper than port.** `games/0_0_ways` already implements ways +
   wilds + scatter triggers + retriggers + buy mode + wincap. Our genuinely custom surface is the
   progressive multiplier (~10 lines) and the board model (§5). A "rebuild" would fork the same
   template and write the same overrides — it is the same work with the measured numbers thrown
   away. Keep the numbers; they are our regression target.

5. **Running both models side by side long-term is the worst option** and repeats the exact
   mistake `04-simulator-drift.md` documents — two implementations of one rule set, kept in sync
   by hand. Side-by-side is correct *only* as tasks 9–10, a bounded reconciliation window with an
   explicit end.

6. **Two of the required fixes are owed whether or not we port.** The unreachable 10 000x cap
   fails Stake's published math requirements outright (§9.5), and the cross-mode 0.5% RTP band
   constrains the buy prices. If the game is ever submitted, tasks 5, 11 and 13 must happen. Doing
   them inside a port is cheaper than doing them twice.

Caveat on 3: the port removes the JS-side divergence but does not, by itself, prove the ported
math equals the measured game. Task 9 is what proves that, and it is not optional.

Do not commit to publishing on Stake before task 3 (run `0_0_ways` end-to-end unmodified). If the
Rust optimiser toolchain does not build cleanly on the owner's machine, the whole plan changes
shape and it is better to learn that on day 1 than day 12.

---

## BUILD PARAMETERS

```json
{
  "source": {
    "repo": "https://github.com/StakeEngine/math-sdk",
    "commit": "e2f0db9cf04cb3b0202fa3747ce173a46ac0aa7f",
    "commitDate": "2026-07-31T18:43:40Z",
    "sdkVersion": "unversioned - pin the commit",
    "template": "games/0_0_ways"
  },
  "gameConfig": {
    "game_id": "chain_games",
    "win_type": "ways",
    "num_reels": 5,
    "num_rows": [5, 5, 5, 5, 5],
    "wincap": 10000,
    "rtp": 0.9595,
    "include_padding": true,
    "special_symbols": { "wild": ["W"], "scatter": ["SC"], "multiplier": [] },
    "freespin_triggers": {
      "basegame": { "3": 10, "4": 12, "5": 15 },
      "freegame": { "2": 5, "3": 10, "4": 10, "5": 10 }
    },
    "anticipation_triggers": { "basegame": 2, "freegame": 1 },
    "customFields": { "mult_start": 2, "mult_step": 3, "mult_max": 5000, "max_fs_spins": 400 }
  },
  "paytableSourceRaw": {
    "note": "our pays BEFORE PAY_SCALE; must be re-expressed in real bet-multiplier units, see section 4.3",
    "K":       { "4": 1,   "5": 4 },
    "Q":       { "4": 1.2, "5": 5 },
    "J":       { "4": 1.5, "5": 6 },
    "CUFFS":   { "3": 0.8, "4": 4,  "5": 26 },
    "WHISKEY": { "3": 1,   "4": 5,  "5": 35 },
    "BOSS1":   { "3": 2,   "4": 14, "5": 140 },
    "BOSS2":   { "3": 3,   "4": 25, "5": 250 }
  },
  "symbolWeights": {
    "note": "per-cell weights, sum 126; become reel-strip symbol counts",
    "K": 26, "Q": 24, "J": 22, "CUFFS": 16, "WHISKEY": 13,
    "BOSS1": 10, "BOSS2": 8, "W": 5, "SC": 2
  },
  "reelStrips": {
    "model": "physical strips only - independent weighted cells NOT natively supported",
    "recommendedStripLength": 12600,
    "scatterRule": "at most one SC per strip window of 5 rows, never stacked",
    "files": { "BR0": "base", "BR0_BOOST": "3x scatter density", "FR0": "freegame", "FRWCAP": "wincap-reachable freegame" }
  },
  "betModes": [
    { "name": "base",   "cost": 1.0,   "is_feature": true,  "is_buybonus": false, "max_win": 10000 },
    { "name": "boost",  "cost": 3.0,   "is_feature": true,  "is_buybonus": false, "max_win": 10000 },
    { "name": "bonus3", "cost": 104.0, "is_feature": false, "is_buybonus": true,  "max_win": 10000, "scatter_triggers": { "3": 1 } },
    { "name": "bonus4", "cost": 144.0, "is_feature": false, "is_buybonus": true,  "max_win": 10000, "scatter_triggers": { "4": 1 } }
  ],
  "optimizationTargets": {
    "_constraint": "sum of per-criteria rtp MUST equal betmode rtp to 5dp - hard assert in verify_optimization_input",
    "_hrSemantics": "hr is 1-in-N; rtp = av_win / hr; string 'x' means solve-for-this",
    "base": {
      "basegame": { "rtp": 0.2265, "hr": 1.25 },
      "freegame": { "rtp": 0.7320, "hr": 141, "search_conditions": { "symbol": "scatter" } },
      "0":        { "rtp": 0.0, "av_win": 0, "search_conditions": 0 },
      "wincap":   { "rtp": 0.0010, "av_win": 10000, "search_conditions": 10000 },
      "_sum": 0.9595
    }
  },
  "approvalConstraints": {
    "source": "StakeEngine/docs src/routes/docs/approval/math-requirements/+page.svx",
    "rtpBand": [0.90, 0.98],
    "crossModeRtpVariationMax": 0.005,
    "maxWinMustBeObtainableMoreOftenThan": 10000000,
    "ourMaxWinStatus": "FAILS - 10000x never hit in 50M spins, max observed 7702x",
    "nonZeroHitRateGuide": "better than 1 in 20",
    "requiresNoGapsInWinRangeHitRates": true
  },
  "eventTypes": [
    "reveal", "winInfo", "setWin", "setTotalWin", "finalWin", "wincap",
    "updateFreeSpin", "freeSpinTrigger", "freeSpinRetrigger", "freeSpinEnd",
    "enterBonus", "updateGlobalMult"
  ],
  "eventTypesUnused": ["tumbleBoard", "setTumbleWin", "updateTumbleWin"],
  "amountEncoding": "integer cents of bet multiplier: int(round(x * 100, 0))",
  "knownDivergences": [
    "SDK rounds every win to 2dp - PAY_SCALE 0.003134 rounds low wins to 0.00",
    "SDK seeds ways candidates only from symbols physically on reel 0 - a wild-only reel 1 pays in math.js but not in the SDK",
    "SDK freespin_triggers is an exact dict index, ours is highest-threshold-below - map must be densified",
    "SDK run_freespin does not break on wincap",
    "update_freespin_event emits fs BEFORE increment - first free spin reports amount 0",
    "include_padding=true makes reveal board 7 rows per reel and shifts winInfo row indices by +1"
  ],
  "effortDays": { "mathOnly": [13, 17], "withFrontendAdapter": [16, 22] },
  "recommendation": "port, staged; side-by-side only as a bounded reconciliation window (tasks 9-10)"
}
```

## GAPS

- **The Rust optimiser itself was not read.** I read its Python-side configuration
  (`optimization_program/optimization_config.py`, quoted in §9.3–9.4) and the JSON it is handed
  (`make_temp_math_config`, `write_configs.py:76-165`), so the *input contract* is verified. What
  the algorithm does with `num_show_pigs`, `num_pigs_per_fence`, `pmb_rtp`, `max_trial_dist` and
  `score_type` is not — those names are quoted, not explained. Expect task 12 to be partly
  empirical. `make_math_config` (`write_configs.py:168`) is **dead code** — commented out of
  `generate_configs` at line 33 and referencing a `gamestate.config.optimization_params` attribute
  that no longer exists (the live name is `opt_params`). Do not follow it as a schema.
- **Not read:** `utils/game_analytics/run_analysis.py`, `utils/rgs_verification.py`,
  `src/write_data/write_data.py`, `src/state/books.py`. So the exact on-disk book/lookup-table
  format, and what `execute_all_tests` checks, are unverified. That matters for task 15 only.
- **The web SDK side was not examined in this pass.** Task 14's 3–5 day estimate is the weakest
  number in the plan — it assumes the PixiJS renderer can be adapted to replay a book event
  stream rather than calling `M.evaluate` locally. `../platform/02-stake-engine-web-sdk-and-frontend-architecture.md`
  covers that side; reconcile the estimate against it before committing.
- **The approval page is thin and dated.** §9.5 is verified — the text matches `StakeEngine/docs`
  `main` byte for byte — but that file's only commit is `7871d05` from 2026-03-03, five months
  before the math-SDK HEAD I read. The figures ("1 in 10,000,000", "0.5% variation") are hedged in
  the source itself with "typically" and "depending on payout amount". Treat them as the published
  bar, not as a precise acceptance test, and confirm with Stake before pricing a submission.
- **Only `docs/approval/math-requirements` was read from the docs repo.** The neighbouring
  `checklist`, `quality` and `rgs-requirements` pages were not, and may add constraints.
- **`config.game_name` is never set by `0_0_ways`**, so `make_fe_config` emits the base-class
  default `"sample_lines"` (`src/config/config.py:19`). Set it explicitly in our `GameConfig` or
  the frontend config ships with the wrong name. Whether the ACP validates this field is unknown.
- **`padding_reels` is `{}` by default** and `0_0_ways` never populates it, so `paddingReels` in
  the frontend config comes out empty. Whether the web SDK requires it for the pre-reveal reel
  display was not determined.
- **The quantitative claim in §5.3** (hypergeometric vs binomial, variance factor `(L-R)/(L-1)`)
  is my own analysis of the two models, not something the SDK documents. It is the right order of
  magnitude for sizing the decision but is not a substitute for measuring the actual strip
  (task 10).
- **Buy prices 104x / 144x are certainly wrong post-port** and are carried into BUILD PARAMETERS
  only as the current values. They must be re-derived after task 11, inside the 95.45%–96.45%
  cross-mode band (§9.5).
- **The `0.2265 / 0.7320 / 0.0010` RTP decomposition in BUILD PARAMETERS is constructed, not
  measured.** It reallocates 0.0010 from the feature share to `wincap` so the sum assert passes.
  The real split must come from a post-task-10 simulation, because the board-model change moves
  both components.
- **`config.game_name` is never set by `0_0_ways`**, so `make_fe_config` emits the base-class
  default `"sample_lines"` (`src/config/config.py:19`). Set it explicitly in our `GameConfig` or
  the frontend config ships with the wrong name. Unclear whether the ACP validates this field.
- **`padding_reels` is `{}` by default** and `0_0_ways` never populates it, so `paddingReels` in
  the frontend config comes out empty. Whether the web SDK requires it for the pre-reveal reel
  display was not determined.
- **The quantitative claim in §5.3** (hypergeometric vs binomial, variance factor `(L-R)/(L-1)`)
  is my own analysis of the two models, not something the SDK documents. It is the right order of
  magnitude for sizing the decision but is not a substitute for measuring the actual strip
  (task 10).
- **Buy prices 104x / 144x are certainly wrong post-port** and are carried into BUILD PARAMETERS
  only as the current values. They must be re-derived after task 11.
