# Stake Engine Math SDK — Complete Reference

Scope: `StakeEngine/math-sdk` (Python, MIT, Python ≥3.12) and its consumption contract with `StakeEngine/web-sdk` (Svelte 5 + PixiJS 8) and the Carrot RGS. All code quoted from the public repos / docs, attributed inline.

Confidence tags: **[MEASURED]** = read directly from SDK source or official docs. **[DERIVED]** = computed by me from measured values. **[ESTIMATE]** = informed guess, not verified. **[OBSERVED]** = from secondary/community reporting.

---

## 1. Hard platform constants

| Constant | Value | Where enforced | Tag |
|---|---|---|---|
| Money precision on the wire | integers, **6 decimal places**; `1000000` = 1.00 unit | RGS API [45] | [MEASURED] |
| `payoutMultiplier` encoding in books | integer = multiplier × **100** (`1150` = 11.5x) | `Book.to_json()` [20], data_format [6] | [MEASURED] |
| Minimum non-zero payout in lookup table | **10** (= 0.10x) | `assert payout >= 10` [27] | [MEASURED] |
| Payout granularity | multiples of **10** (0.10x steps) | `assert payout % 10 == 0` [27] | [MEASURED] |
| Payout type | uint64, `payout.is_integer() and payout >= 0` | [27] | [MEASURED] |
| Weight type | uint64, `weight.is_integer() and weight >= 0` | [27] | [MEASURED] |
| Sum of all weights per lookup table | ≤ `2^64 − 1` = **18446744073709551615** | `np.iinfo(np.uint64).max` [27] | [MEASURED] |
| Books upload format | `.jsonl.zst` (zStandard). `.jsonl.zstd` also accepted | [27][6] | [MEASURED] |
| Server-side logic at play time | **none** — all outcomes are pre-computed static files | [55] | [MEASURED] |
| Default `minBet` / `maxBet` / `stepBet` | 100000 / 1000000000 / 100000 → **0.10 / 1000.00 / 0.10** | authenticate response [45] | [MEASURED] |
| Default bet level | 1000000 = **1.00** | [45] | [MEASURED] |
| SDK default RTP | **0.97** (`Config.rtp`) | `src/config/config.py` [12] | [MEASURED] |
| Sample game RTP | **0.9670** | `games/0_0_lines/game_config.py` [30] | [MEASURED] |
| Sample game wincap | **5000.0x** | [30] | [MEASURED] |
| SDK default `min_denomination` | **0.1** | [12] | [MEASURED] |
| Publishable RTP band | **90.0% – 96.70%** for new games | community report of Stake Discord [66] | [OBSERVED] |
| RTP ceiling used by the SDK's own volatility gate | **0.967** | `verify_mode_volatility` [27] | [MEASURED] |

### 1.1 The "3-star" volatility limits the SDK checks before upload [27]

`utils/rgs_verification.py :: verify_mode_volatility` — a mode that exceeds any of these raises a warning "fails 3-star volatility limits":

```python
mode_limits = {"prob5k": 1e-2, "prob10k": 0.5e-2, "etl40b": 0.9, "etl10k": 0.8, "cvar": 800, "rtp": 0.967}
```

| Key | Limit | Meaning (inferred from name) | Tag |
|---|---|---|---|
| `prob5k` | **0.01** | P(player busts / hits some ruin condition) over a 5,000-spin horizon | [MEASURED] value, [ESTIMATE] meaning |
| `prob10k` | **0.005** | same over 10,000 spins | [MEASURED] value, [ESTIMATE] meaning |
| `etl40b` | **0.9** | expected-tail-loss metric, 40b horizon | [MEASURED] value, [ESTIMATE] meaning |
| `etl10k` | **0.8** | expected-tail-loss, 10k spins | [MEASURED] value, [ESTIMATE] meaning |
| `cvar` | **800** | conditional value at risk (in x-bet) | [MEASURED] value, [ESTIMATE] meaning |
| `rtp` | **0.967** | mode RTP ceiling | [MEASURED] |
| `max_rtp_diff` | **0.05** | tolerated RTP drift between lookup table and target | [MEASURED] |

---

## 2. Install, toolchain, every CLI command

### 2.1 Dependencies [3][11][58]

| Component | Version | Tag |
|---|---|---|
| Python | ≥ **3.12** (CI runs **3.13**) | [MEASURED] |
| Rust / Cargo | any; only needed for the optimizer | [MEASURED] |
| `numpy` | 2.2.5 | [MEASURED] |
| `zstandard` | 0.23.0 | [MEASURED] |
| `pytest` | 8.3.5 | [MEASURED] |
| `boto3` / `botocore` | 1.35.97 | [MEASURED] |
| `s3transfer` | 0.10.4 | [MEASURED] |
| `xlsxwriter` | 3.2.0 | [MEASURED] |
| `python-dotenv` | 1.1.0 | [MEASURED] |
| `setuptools` | 80.8.0 | [MEASURED] |
| `urllib3` | 2.4.0 | [MEASURED] |
| `matplotlib`, `toml` | unpinned | [MEASURED] |
| Node (web-sdk) | **22.16.0** (older fe_docs page says 18.18.0 — stale) | [MEASURED] |
| pnpm (web-sdk) | **10.5.0** | [MEASURED] |
| nvm installer | v0.40.1 | [MEASURED] |

### 2.2 Every command [10][3][4][33][49][53]

| Command | Effect | Tag |
|---|---|---|
| `make setup` | venv at `env/` → pip upgrade → `pip install -r requirements.txt` → `pip install -e .` | [MEASURED] |
| `make makeVirtual` | `python3 -m venv env` only | [MEASURED] |
| `make pipInstall` | venv + `pip install --upgrade pip` | [MEASURED] |
| `make pipPackages` | + `pip install -r requirements.txt` | [MEASURED] |
| `make packInstall` | + `pip install -e .` (editable `stakeengine` module) | [MEASURED] |
| `make run GAME=<game_id>` | runs `games/<id>/run.py`; if `run.py` contains `compression = False`, then also runs `utils/format_books_json.py games/<id>` | [MEASURED] |
| `make test` | `pytest tests/` | [MEASURED] |
| `make test_run` | runs `run.py` for `0_0_cluster 0_0_scatter 0_0_lines 0_0_expwilds 0_0_ways 0_0_lines_feature_match` | [MEASURED] |
| `make clean` | `rm -rf env __pycache__ *.pyc` | [MEASURED] |
| `python3 games/<id>/run.py` | direct run, no formatting pass | [MEASURED] |
| `source env/bin/activate` / `env\Scripts\activate.bat` | activate venv (macOS/Linux / Windows) | [MEASURED] |
| `deactivate` | leave venv | [MEASURED] |
| `curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs \| sh` | install Rust for optimizer | [MEASURED] |
| `cargo build --release` (in `optimization_program/`) | rebuild optimizer binary after editing `main.rs` | [MEASURED] |
| `cargo run --release` | what `OptimizationExecution.run_rust_script()` shells out to, `cwd=optimization_program/` | [MEASURED] |
| `pytest tests/ -v` | CI test invocation | [MEASURED] |
| `python3 utils/decompress_zstd.py` | inflate `.jsonl.zst` books for inspection | [MEASURED] |
| `python3 utils/format_books_json.py <game_dir>` | pretty-print uncompressed books | [MEASURED] |
| `python3 utils/get_file_hash.py` | print SHA256 of file/dir, compare against `config.json` | [MEASURED] |
| `python3 utils/swap_lookups.py` | swap weights into `lookUpTable_<mode>_0.csv` | [MEASURED] |
| `python3 utils/merge_luts/merge_lookups.py` | align bonus-mode LUT probabilities to base-mode freegame subset | [MEASURED] |
| `python3 utils/search_tool/forcetool_example.py` | query force records for book IDs | [MEASURED] |
| **web-sdk** `pnpm install` | install monorepo workspace | [MEASURED] |
| `pnpm run storybook --filter=<module>` | Storybook for one app/package | [MEASURED] |
| `pnpm run dev --filter=lines` | Vite dev server | [MEASURED] |
| `pnpm run build --filter=lines` | SvelteKit build → `.svelte-kit/output/` | [MEASURED] |
| `pnpm run build --filter=pixi-svelte` | rebuild a shared package after editing it | [MEASURED] |

Path constants [60]:
```python
PROJECT_PATH      = <repo root>
PATH_TO_GAMES     = <root>/games
OPTIMIZATION_PATH = <root>/optimization_program
SETUP_PATH        = <root>/optimization_program/src/setup.toml
```

---

## 3. Directory layout

### 3.1 Repository [5][2]

```
math-sdk/
├── .devcontainer/devcontainer.json
├── .github/workflows/tests.yml
├── .vscode/{launch.json,settings.json}
├── docs/                       # mkdocs source (math_docs, fe_docs, rgs_docs)
├── games/
│   ├── __init__.py
│   ├── template/               # skeleton game
│   ├── fifty_fifty/            # minimal non-slot RGS example
│   ├── 0_0_lines/              # 5x3, 20 lines
│   ├── 0_0_lines_feature_match/
│   ├── 0_0_ways/               # 5x3 ways
│   ├── 0_0_cluster/            # cascading cluster
│   ├── 0_0_scatter/            # 6x5 pay-anywhere tumbling
│   └── 0_0_expwilds/           # expanding wilds + superspin mode
├── optimization_program/
│   ├── Cargo.toml, Cargo.lock
│   ├── optimization_config.py  # ConstructConditions / Scaling / Parameters / FenceBias
│   ├── run_script.py           # OptimizationExecution
│   └── src/{main.rs,setup.rs,exes.rs,setup.toml}
├── src/
│   ├── calculations/{board,cluster,lines,scatter,statistics,symbol,tumble,ways}.py
│   ├── config/{betmode,config,constants,distributions,
│   │           optimization_paramaters,output_filenames,paths}.py
│   ├── events/{event_constants,events}.py
│   ├── executables/executables.py
│   ├── state/{books,run_sims,state,state_conditions}.py
│   ├── wins/{multiplier_strategy,win_manager}.py
│   └── write_data/{force,write_configs,write_data}.py
├── tests/win_calculations/{test_linespay,test_wayspay,test_clusterpay,test_scatterpay}.py
├── uploads/{.env,aws_classes.py,aws_constants.py,aws_upload.py}
├── utils/
│   ├── analysis/{challenge_sheets,distribution_functions,plot_distribution}.py
│   ├── game_analytics/{get_pay_splits,get_symbol_hits,print_all_results,
│   │                   retrieve_game_information,run_analysis}.py
│   ├── merge_luts/{helper_funcs,lookup_properties,merge_lookups}.py
│   ├── search_tool/{forcetool_example,forcetool_ids}.py
│   └── {decompress_zstd,format_books_json,get_file_hash,rgs_verification,swap_lookups}.py
├── Makefile, setup.py, mkdocs.yml, requirements.txt
```

### 3.2 A game directory [8]

```
games/<game_id>/
├── run.py                 # entry point: threads, sim counts, run_conditions
├── game_config.py         # GameConfig(Config): paytable, reels, bet_modes
├── gamestate.py           # GameState: run_spin() + run_freespin()
├── game_override.py       # GameStateOverride: overrides src/state/state.py
├── game_executables.py    # GameExecutables: reusable per-game actions
├── game_calculations.py   # GameCalculations(Executables)
├── game_events.py         # (optional) custom event emitters
├── game_optimization.py   # OptimizationSetup: opt_params
├── readme.txt
├── reels/                 # BR0.csv, FR0.csv, FRWCAP.csv, WCAP.csv, SSR.csv, ...
└── library/               # auto-created on first run
    ├── books/                  # books_<mode>.json / .jsonl (uncompressed, dev only)
    ├── books_compressed/       # books_<mode>.jsonl.zst (production)
    ├── configs/                # config.json, config_fe.json, math_config.json,
    │                           # books_<mode>.verification.json
    ├── forces/                 # force_record_<mode>.json, force.json
    ├── lookup_tables/          # lookUpTable_<mode>.csv, _0.csv, Segmented, IdToCriteria
    ├── optimization_files/     # optimizer working dir
    ├── temp_multi_thread/      # per-thread shards, merged then discarded
    └── publish_files/          # everything the ACP needs
```

`library/` subdirectories are created automatically if absent [8][43].

---

## 4. Conceptual model

| Term | Definition | Source |
|---|---|---|
| **Book** | One complete simulated game round. Fields: `id`, `payoutMultiplier`, `events[]`, `criteria`, `baseGameWins`, `freeGameWins`. Immutable once written. | `src/state/books.py` [20] |
| **Bet / round** | A player's wager against one **bet mode**. RGS picks one book by weight from that mode's lookup table. | [45][55] |
| **Bet mode** | Named, priced entry point (`base`, `bonus`, `ante`, `superspin`…). Has its own cost multiplier, RTP, max win, books file and lookup table. | `src/config/betmode.py` [13] |
| **Event** | A `{index, type, ...fields}` dict appended to `book.events`. The **only** channel by which the front end learns anything. | [39][18] |
| **Distribution** | A quota-weighted outcome bucket inside a bet mode (`wincap`, `freegame`, `0`, `basegame`). Carries `conditions` that bias reel/multiplier draws. | `src/config/distributions.py` [14] |
| **Criteria** | The distribution's name. Pre-assigned to each simulation id **before** simulating, so sim #10 is deterministically "a freegame sim". | [36][21] |
| **Lookup table** | CSV `id,weight,payoutMultiplier`. Weights start at `1`; the optimizer rewrites them. | [23][6] |
| **Force record** | `{search, timesTriggered, bookIds[]}` index built from `gamestate.record()` calls, used for QA and by the optimizer to find max-win/freegame books. | [35][23] |

### 4.1 Pipeline

```
GameConfig  ──►  GameState.run_spin()  ──►  Book (events + payoutMultiplier)
                        │                        │
                        │                        ├──► books_<mode>.jsonl(.zst)
                        │                        ├──► lookUpTable_<mode>.csv      (weight = 1)
                        │                        ├──► lookUpTableSegmented_<mode>.csv
                        │                        └──► force_record_<mode>.json
                        ▼
              OptimizationSetup.opt_params
                        │
                        ▼
   math_config.json + setup.toml ──► cargo run --release ──► lookUpTable_<mode>_0.csv
                                                                     │
                                                                     ▼
                            index.json + books_<mode>.jsonl.zst + lookUpTable_<mode>_0.csv
                                                                     │
                                                                     ▼
                                                       ACP upload → RGS → /wallet/play
```

---

## 5. Output file formats — exact schemas

### 5.1 `index.json` (strictly enforced by the platform) [6]

```json
{
    "modes": [
        {
            "name": <string>,
            "cost": <float>,
            "events": "<logic_file>.jsonl.zst",
            "weights": "<lookup_table>.csv"
        }
    ]
}
```

Two-mode real example [6]:

```json
{
    "modes": [
        { "name": "base",  "cost": 1.0,   "events": "books_base.jsonl.zst",  "weights": "lookUpTable_base_0.csv" },
        { "name": "bonus", "cost": 100.0, "events": "books_bonus.jsonl.zst", "weights": "lookUpTable_bonus_0.csv" }
    ]
}
```

Minimum viable upload for a **one-mode** game = **3 files**: `index.json`, one `.csv`, one `.jsonl.zst` [6].

### 5.2 Book file — `books_<mode>.jsonl.zst`

One JSON object per line, zstd-compressed. Mandatory keys checked at upload: `id`, `events`, `payoutMultiplier` [27].

Full object as written by `Book.to_json()` [20]:

```python
json_book = {
    "id": self.id,
    "payoutMultiplier": int(round(self.payout_multiplier * 100, 0)),
    "events": self.events,
    "criteria": self.criteria,
    "baseGameWins": self.basegame_wins,
    "freeGameWins": self.freegame_wins,
}
```

Concrete zero-win book [47]:

```json
{
  "id": 1,
  "payoutMultiplier": 0.0,
  "events": [
    { "index": 0, "type": "reveal",
      "board": [
        [{"name":"L2"},{"name":"L1"},{"name":"L4"},{"name":"H2"},{"name":"L1"}],
        [{"name":"H1"},{"name":"L5"},{"name":"L2"},{"name":"H3"},{"name":"L4"}],
        [{"name":"L3"},{"name":"L5"},{"name":"L3"},{"name":"H4"},{"name":"L4"}],
        [{"name":"H4"},{"name":"H3"},{"name":"L4"},{"name":"L5"},{"name":"L1"}],
        [{"name":"H3"},{"name":"L3"},{"name":"L3"},{"name":"H1"},{"name":"H1"}]
      ],
      "paddingPositions": [216, 205, 195, 16, 65],
      "gameType": "basegame",
      "anticipation": [0, 0, 0, 0, 0] },
    { "index": 1, "type": "setTotalWin", "amount": 0 },
    { "index": 2, "type": "finalWin",    "amount": 0 }
  ],
  "criteria": "0",
  "baseGameWins": 0.0,
  "freeGameWins": 0.0
}
```

Note the outer array is **reel-major**: `board[reel][row]` [41].

### 5.3 Lookup tables

| File | Row format | Purpose | Uploaded? |
|---|---|---|---|
| `lookUpTable_<mode>.csv` | `{id},1,{payoutMultiplier}` [23] | raw, all weights = 1 | no |
| `lookUpTable_<mode>_0.csv` | `{id},{weight},{payoutMultiplier}` | **optimizer output — this is the published one** | **yes** |
| `lookUpTableSegmented_<mode>.csv` | `{id},{criteria},{baseGameWins},{freeGameWins}` [23] | RTP attribution by gametype | no |
| `lookUpTableIdToCriteria_<mode>.csv` | `{id},{criteria}` | criteria map for analysis | no |

Real published rows [6]:
```
1,199895486317,0
2,25668581149,20
3,126752606,140
```
Row 3 → weight 126,752,606; payout 140 = **1.4x** [DERIVED].

If `lookUpTable_<mode>_0.csv` does not exist after simulation, `shutil.copy()` duplicates the unoptimised table into it [23], so a game is publishable without ever running the optimizer (at un-tuned RTP).

### 5.4 Config files [24][43]

**`config.json`** (backend / RGS integrity file):
```json
{
  "workingName": "", "gameID": "", "rtp": 0,
  "betDenomination": 0, "minDenomination": 0, "providerNumber": 0,
  "frontendConfig":    {"file": "", "sha256": ""},
  "standardForceFile": {"file": "", "sha256": ""},
  "bookShelfConfig": [{
      "name": "", "cost": 0, "rtp": 0, "std": 0, "bookLength": 0,
      "feature": "", "autoEndRoundDisabled": false, "buyBonus": false, "maxWin": 0,
      "tables":    [{"file": "", "sha256": ""}],
      "booksFile":  {"file": "", "sha256": ""},
      "forceFile":  {"file": "", "sha256": ""}
  }]
}
```

**`config_fe.json`** (shipped to the front end):
```json
{
  "providerName": "", "gameName": "", "gameID": "", "rtp": 0,
  "numReels": 0, "numRows": 0,
  "betModes": {"<modeName>": {"cost": 0, "feature": "", "buyBonus": false, "rtp": 0, "max_win": 0}},
  "paylines": [],
  "symbols": [{"<name>": {"paytable": {}, "special_properties": []}}],
  "paddingReels": {}
}
```

**`math_config.json`** (optimizer input):
```json
{
  "game_id": "",
  "bet_modes": [{"bet_mode": "", "cost": 0, "rtp": 0, "max_win": 0}],
  "fences":  [{"bet_mode": "", "fences": [{"name": "", "avg_win": 0, "hr": 0, "rtp": 0,
      "identity_condition": {"search": [], "win_range_start": 0, "win_range_end": 0, "opposite": false}}]}],
  "dresses": [{"bet_mode": "", "dresses": [{"fence": "", "scale_factor": 0,
      "identity_condition_win_range": [], "prob": 0}]}],
  "bias":    [{"bet_mode": "", "bias": [{"criteria": "", "range": [], "prob": 0}]}]
}
```

**`books_<mode>.verification.json`** [23]:
```json
{ "payout_hash": "<md5 of pickled payout int list>",
  "file_hash":   "<sha256 of books file, 65536-byte chunks>",
  "num_entries": <int> }
```

### 5.5 Filename templates [16]

| Method | Template |
|---|---|
| `get_temp_multi_thread_name` | `books_{betmode}_{thread}_{repeat}.jsonl.zst` / `.json` / `.jsonl` |
| `get_temp_lookup_name` | `lookUpTable_{betmode}_{thread}_{repeat}` |
| `get_temp_segmented_name` | `lookUpTableSegmented_{betmode}_{thread}_{repeat}` |
| `get_temp_force_name` | `force_{betmode}_{thread}_{repeat}.json` |
| `get_final_book_name` | `books_{betmode}.jsonl.zst` / `.json` / `.jsonl` |
| `get_final_lookup_name` | `lookUpTable_{betmode}.csv` |
| `get_optimized_lookup_name` | `lookUpTable_{betmode}_0.csv` |
| `get_final_segmented_name` | `lookUpTableSegmented_{betmode}.csv` |
| force record | `force_record_{betmode}.json` |
| configs | `index.json`, `config.json`, `fe_config.json`, `math_config.json` |

Note the naming inconsistency: `output_filenames.py` builds `fe_config.json`, while `file_info.md` calls it `config_fe.json` [16][43]. Check the generated folder rather than trusting either.

---

## 6. `Config` — the base class API [12]

```python
class Config:
    def __init__(self):
        self.rtp = 0.97
        self.game_id = "0_0_sample"
        self.provider_name = "sample_provider"
        self.provider_number = 1
        self.game_name = "sample_lines"
        self.output_regular_json = True   # True → .json when compression=False; False → .jsonl
        self.min_denomination = 0.1
        self.wincap = 5000
        self.reels = 5
        self.row = 3
        self.paytable = {}                # {(kind:int, name:str): value:float}
        self.special_symbols = {None: []}
        self.basegame_type = "basegame"
        self.freegame_type = "freegame"
        self.include_padding = True
        self.freespin_triggers = {}       # {gametype: {num_scatters: num_spins}}
        self.reels = {}                   # {"BR0": [[sym,...], ...]}
        self.padding_reels = {}
        self.write_event_list = True
        self.bet_modes = []
        self.opt_params = {None: None}
```

Helper methods: `get_win_level()`, `get_special_symbol_names()`, `get_paying_symbols()`, `validate_reel_symbols()`, `read_reels_csv()`, `construct_paths()`, `check_folder_exists()`, `convert_range_table()`.

### 6.1 Win levels (drive the front end's win-presentation tier) [12]

`get_win_level(win_amount, winlevel_key)` returns 1–10. Ranges are in **x total bet**, half-open `[lo, hi)`.

| Level | `"standard"` | `"endFeature"` |
|---|---|---|
| 1 | 0 – 0.1x | 0 – 1x |
| 2 | 0.1 – 1x | 1 – 5x |
| 3 | 1 – 2x | 5 – 10x |
| 4 | 2 – 5x | 10 – 20x |
| 5 | 5 – 15x | 20 – 50x |
| 6 | 15 – 30x | 50 – 100x |
| 7 | 30 – 50x | 100 – 500x |
| 8 | 50 – 100x | 500 – 2000x |
| 9 | 100x – wincap | 2000x – wincap |
| 10 | ≥ wincap | ≥ wincap |

`"standard"` is emitted on `setWin`; `"endFeature"` on `freeSpinEnd` [18]. These are the **only** numeric win-tier thresholds the math layer hands the front end — everything else (anim length, sound tier) is the front end's choice.

### 6.2 Reelstrip loading [38]

```python
reels = {"BR0": "BR0.csv", "FR0": "FR0.csv", "WCAP": "FRWCAP.csv"}
self.reels = {}
for r, f in reels.items():
    self.reels[r] = self.read_reels_csv(os.path.join(self.reels_path, f))
```

CSV is **column-per-reel**; `read_reels_csv` transposes it into `reelstrips[reel][index]`. Any symbol not present in `paytable` or `special_symbols` raises `RuntimeError` at load [12].

### 6.3 Range paytables (cluster / scatter-pays) [38]

```python
self.pay_group = { ((min_kind, max_kind), name): value, ... }
self.paytable = self.convert_range_table(self.pay_group)
```

### 6.4 Padding / top-bottom symbols [41]

With `include_padding = True`, active board rows start at `row = 1`; `row 0` is `top_symbols`, `row len+1` is `bottom_symbols`. Both are included in the `reveal` event. For tumbling games the top symbol is preserved across a tumble.

---

## 7. `BetMode` — full API [13]

```python
BetMode(
    name: str,                    # published mode name; must match index.json
    cost: float,                  # bet multiplier: 1.0 base, 100.0 buy, 200.0, 50, 25 ...
    rtp: float,                   # RAISES Warning if >= 1.0
    max_win: float,               # per-mode wincap (x)
    auto_close_disabled: bool,    # False → RGS auto-calls /end-round on 0x payout
    is_feature: bool,             # FE keeps this mode selected without re-confirm
    is_buybonus: bool,            # FE may swap assets / show buy UI
    distributions: List[Distribution],
)
```

| Accessor | Returns |
|---|---|
| `get_name()` / `get_cost()` / `get_rtp()` / `get_wincap()` | scalars |
| `get_feature()` / `get_buybonus()` / `get_auto_close_disabled()` | bools |
| `get_distributions()` | `List[Distribution]` |
| `get_distribution_conditions(targetCriteria)` | that criteria's `conditions` dict |
| `add_force_key()` / `lock_force_keys()` / `get_force_keys()` | force-key bookkeeping |

`set_rtp` guard [13]:
```python
if rtp >= 1.0:
    raise Warning(f"Return To Player is >=1.0!: {rtp}")
```

`auto_close_disabled` semantics [13]: *"Auto close tells RGS if bet should be automatically closed (contacting the /endround API) if the payout multiplier is 0x. Calling /endround means the player will not be able to resume an interrupted bet."* Set `True` on bonus/feature modes so an interrupted round can resume.

### 7.1 Mode-declaration patterns observed in the sample games

| Game | Mode | `cost` | `max_win` | `is_feature` | `is_buybonus` | Tag |
|---|---|---|---|---|---|---|
| `0_0_lines` | `base` | 1.0 | 5000 | True | False | [MEASURED] |
| `0_0_lines` | `bonus` | **100.0** | 5000 | False | True | [MEASURED] |
| `0_0_expwilds` | `base` | 1.0 | 5000 | True | False | [MEASURED] |
| `0_0_expwilds` | `bonus` | **200.0** | 5000 | False | True | [MEASURED] |
| `0_0_expwilds` | `superspin` | **50** | **2000** | True | False | [MEASURED] |
| `0_0_expwilds` (docs) | superspin described in text | 25x | — | — | — | [MEASURED] doc/[code mismatch] |

**Ante bet**: there is no `is_ante` constructor flag. Ante is declared purely by **mode name**, looked up in `src/config/constants.py` [15]:

```python
ANTEMAPPING = {"base": False, "ante": True, "bonus": False, "super": False,
               "superSpin": False, "bonusBattle": False, "bonusBattleOpposing": False,
               "featureSpin": False, "superFeatureSoin": False}
ISBUYBONUSMAPPING = {"base": False, "ante": False, "superAnte": False,
                     "bonus": True, "super": True, "superSpin": False}
ISFEATUREMAPPING  = {"base": True, "ante": True, "superAnte": True,
                     "bonus": False, "super": False}
```

Recognised mode names: `base`, `ante`, `superAnte`, `bonus`, `super`, `superSpin`, `bonusBattle`, `bonusBattleOpposing`, `featureSpin`, `superFeatureSoin` (sic — typo present in source). To ship an ante mode, name it `"ante"` and give it `cost = 1.25` or whatever ante price you want; the mapping does the rest [MEASURED]. Typical ante pricing of **1.20x–1.25x** is industry convention, not enforced anywhere in this SDK [ESTIMATE].

---

## 8. `Distribution` — full API [14]

```python
Distribution(
    criteria: str = None,
    quota: int = None,                       # ratio of mode sims; normalised across distributions
    fixed_amt: int = None,                   # exclusive-or with quota
    win_criteria: Union[float, None] = None, # exact final payout the sim must equal
    conditions: dict = {},
    required_distribution_conditions: list = ["reel_weights"],
    default_distribution_conditions: dict = {"force_wincap": False, "force_freegame": False},
)
```

Asserts [14]:
```python
if fixed_amt is None:
    assert quota > 0, "non-zero quota value must be assigned"
assert sum([quota is None, fixed_amt is None]) == 1, "must define either quota or fixed simulation amount"
```

`conditions` keys used by the sample games:

| Key | Type | Required | Meaning |
|---|---|---|---|
| `reel_weights` | `{gametype: {reelname: weight}}` | **yes** | weighted reelstrip draw |
| `force_wincap` | bool | defaulted `False` | bias draws toward max win |
| `force_freegame` | bool | defaulted `False` | `check_repeat()` rejects sim if freegame not triggered |
| `mult_values` | `{gametype: {mult: weight}}` | no | weighted multiplier draw |
| `scatter_triggers` | `{num_scatters: weight}` | no | forced scatter count on reveal |
| `landing_wilds` | `{count: weight}` | no | (expwilds) wilds landed per spin |
| `prize_values` | `{prize_x: weight}` | no | (superspin) prize pool |

Consumed as [37]:
```python
multiplier = get_random_outcome(betmode.get_distribution_conditions()['mult_values'])
if get_distribution_conditions()['force_freegame']:
    ...
```

### 8.1 Quotas → simulation counts [21]

```python
num_sims_criteria = {d._criteria: max(int(num_sims * d._quota), 1) for d in betmode_distributions}
```
Then a `random.seed(0)` weighted loop adds/removes one sim at a time until the total equals `num_sims` exactly. Criteria are then shuffled and mapped `{sim_index: criteria}` [21]. **Minimum 1 simulation per criteria** [37].

`0_0_lines` base mode quotas [30]:

| Criteria | quota | `win_criteria` | sims @ 1e4 | sims @ 1e6 | Tag |
|---|---|---|---|---|---|
| `wincap` | 0.001 | 5000 | 10 | 1,000 | [DERIVED] |
| `freegame` | 0.1 | — | 1,000 | 100,000 | [DERIVED] |
| `0` | 0.4 | 0.0 | 4,000 | 400,000 | [DERIVED] |
| `basegame` | 0.5 | — | 5,000 | 500,000 | [DERIVED] |
| **sum** | **1.001** | | | | [DERIVED] |

Quotas need not sum to 1 — they are normalised [37].

`0_0_lines` bonus mode: only `wincap` (0.001) and `freegame` (0.1) [30] → 1% of bonus books are max-win [DERIVED].

### 8.2 Acceptance / repeat loop [36][19][30]

Base implementation [19]:
```python
def check_repeat(self) -> None:
    if self.repeat is False:
        win_criteria = self.get_current_betmode_distributions().get_win_criteria()
        if win_criteria is not None and self.final_win != win_criteria:
            self.repeat = True
        if self.get_current_distribution_conditions()["force_freegame"] and not (self.triggered_freegame):
            self.repeat = True
    self.repeat_count += 1
    self.check_current_repeat_count()
```

Per-game override adds "reject natural 0x when no explicit `win_criteria`" [30]:
```python
def check_repeat(self):
    super().check_repeat()
    if self.repeat is False:
        win_criteria = self.get_current_betmode_distributions().get_win_criteria()
        if win_criteria is not None and self.final_win != win_criteria:
            self.repeat = True; return
        if win_criteria is None and self.final_win == 0:
            self.repeat = True; return
```

A warning is raised every **1000** rejected attempts for the same sim (`warn_after_count: int = 1000`) [19].

Why criteria are pre-assigned rather than post-classified [36]: with multi-threading, max-win sims take far longer to succeed, so all other criteria fill first and one thread is left grinding every max-win. Pre-assignment spreads them.

---

## 9. GameState — state machine

### 9.1 MRO [7]

```
GameState (games/<id>/gamestate.py)
  └─ GameStateOverride   (game_override.py)     # override state.py
      └─ GameExecutables (game_executables.py)  # per-game reusable actions
          └─ GameCalculations (game_calculations.py)
              └─ Executables (src/executables/executables.py)
                  └─ Conditions (src/state/state_conditions.py)
                      └─ GeneralGameState (src/state/state.py, ABC)
```

### 9.2 Per-spin lifecycle [30]

```python
class GameState(GameStateOverride):
    def run_spin(self, sim, simulation_seed=None):
        self.reset_seed(sim)                     # random.seed(sim + 1)
        self.repeat = True
        while self.repeat:
            self.reset_book()
            self.draw_board()
            self.evaluate_lines_board()          # win_data + record + emit events
            self.win_manager.update_gametype_wins(self.gametype)
            if self.check_fs_condition():
                self.run_freespin_from_base()
            self.evaluate_finalwin()
            self.check_repeat()
        self.imprint_wins()

    def run_freespin(self):
        self.reset_fs_spin()
        while self.fs < self.tot_fs:
            self.update_freespin()
            self.draw_board()
            self.evaluate_lines_board()
            if self.check_fs_condition():
                self.update_fs_retrigger_amt()
            self.win_manager.update_gametype_wins(self.gametype)
        self.end_freespin()
```

**Seeding is `random.seed(sim + 1)`** [19] — so book *n* is reproducible from its index alone. Rejected attempts advance the same seed stream, so the accepted result is a function of `(sim, config)` only [DERIVED].

### 9.3 `reset_book()` — everything cleared per attempt [19]

```python
self.temp_wins = []
self.board = [[[] for _ in range(config.num_rows[x])] for x in range(config.num_reels)]
self.top_symbols = None; self.bottom_symbols = None
self.book_id = self.sim
self.book = Book(self.book_id, self.criteria)
self.win_data = {"totalWin": 0, "wins": []}
self.win_manager.reset_end_round_wins()
self.global_multiplier = 1
self.final_win = 0
self.tot_fs = 0; self.fs = 0
self.wincap_triggered = False
self.triggered_freegame = False
self.gametype = config.basegame_type
self.repeat = False
self.anticipation = [0] * config.num_reels
```

### 9.4 `Executables` method catalogue [57]

| Method | Signature | Effect |
|---|---|---|
| `draw_board` | `(emit_event=True)` | draws reelstrips, honours `scatter_triggers` forcing |
| `force_special_board` | `(force_criteria, num_force_syms)` | forces N of a symbol by moving reel stops |
| `get_syms_on_reel` | `(reel_id, target_symbol) -> List[List]` | stop positions of a symbol |
| `emit_linewin_events` / `emit_wayswin_events` / `emit_tumble_win_events` | `()` | win event emission |
| `tumble_game_board` | `()` | remove winners, refill, emit `tumbleBoard` |
| `evaluate_wincap` | `()` | halts spin once `running_bet_win >= wincap` |
| `count_special_symbols` | `(criteria) -> int` | e.g. scatter count |
| `check_fs_condition` | `(scatter_key="scatter") -> bool` | enough scatters? |
| `check_freespin_entry` | `(scatter_key="scatter") -> bool` | does the criteria expect a trigger? |
| `run_freespin_from_base` | `(scatter_key="scatter")` | records, sets `tot_fs`, calls `run_freespin()` |
| `update_freespin_amount` / `update_fs_retrigger_amt` | `(scatter_key="scatter")` | set/extend `tot_fs`, emit event |
| `update_freespin` | `()` | pre-reveal reset inside FS |
| `end_freespin` | `()` | emit `freeSpinEnd` |
| `evaluate_finalwin` | `()` | set `payout_multiplier` |
| `update_global_mult` | `()` | increment + emit `updateGlobalMult` |

### 9.5 `Conditions` query helpers [22]

`in_criteria(*args)`, `in_mode(*args)`, `is_wincap()`, `is_in_gametype(*args)`, `get_wincap_triggered()`.

### 9.6 `WinManager` [25]

| Attribute | Scope |
|---|---|
| `spin_win` | one spin |
| `tumble_win` | one tumble sequence |
| `running_bet_win` | whole round |
| `basegame_wins` / `freegame_wins` | per gametype, this round |
| `total_cumulative_wins` / `cumulative_base_wins` / `cumulative_free_wins` | whole batch (RTP) |
| `max_allowed_win` | mode's `max_win` |

`update_end_round_wins()` clamps each gametype total to `max_allowed_win` before accumulating [25].

Two hard asserts in `update_final_win()` [19]:
```python
assert min(round(basegame_wins + freegame_wins, 2), wincap) == round(min(running_bet_win, wincap), 2)
assert min(round(book.basegame_wins + book.freegame_wins, 2), wincap) == min(round(book.payout_multiplier,2), round(wincap,2))
```

---

## 10. Events — the complete wire catalogue

Every event is `{"index": <int>, "type": <str>, ...}` where `index == len(book.events)` at emit time [39]. Amounts are **integers = x-bet × 100**, clamped to `wincap * 100` [18].

### 10.1 `EventConstants` [17]

```python
class EventConstants(Enum):
    REVEAL             = "reveal"
    WIN_DATA           = "winInfo"
    FINAL_WIN          = "finalWin"
    SET_WIN            = "setWin"
    SET_TOTAL_WIN      = "setTotalWin"
    WINCAP             = "wincap"
    UPDATE_FS          = "updateFreeSpin"
    FREESPINTRIGGER    = "freeSpinTrigger"
    FREESPINRETRIGGER  = "freeSpinRetrigger"
    FREE_SPIN_END      = "freeSpinEnd"
    ENTER_BONUS        = "enterBonus"
    TUMBLE_BOARD       = "tumbleBoard"
    SET_TUMBLE_WIN     = "setTumbleWin"
    UPDATE_TUMBLE_WIN  = "updateTumbleWin"
    UPDATE_GLOBAL_MULT = "updateGlobalMult"
```

### 10.2 Payload table [18]

| `type` | Extra keys | Value expression | When |
|---|---|---|---|
| `reveal` | `board`, `paddingPositions`, `gameType`, `anticipation` | `board_client`, `gamestate.reel_positions`, `gamestate.gametype`, `gamestate.anticipation` | every board draw |
| `winInfo` | `totalWin`, `wins` | `int(round(min(win_data["totalWin"], wincap) * 100, 0))`, `win_data_copy["wins"]` | after evaluation, if `spin_win > 0` |
| `setWin` | `amount`, `winLevel` | `int(min(round(spin_win*100,0), wincap*100))`, `get_win_level(spin_win, winlevel_key)` | per spin |
| `setTotalWin` | `amount` | `int(round(min(running_bet_win, wincap) * 100, 0))` | after every spin |
| `finalWin` | `amount` | `int(round(min(final_win, wincap) * 100, 0))` | end of round |
| `wincap` | `amount` | `int(round(min(running_bet_win, wincap) * 100, 0))` | max win reached |
| `freeSpinTrigger` | `totalFs`, `positions` | `gamestate.tot_fs`, `scatter_positions` | trigger from base |
| `freeSpinRetrigger` | `totalFs`, `positions` | same | retrigger inside FS |
| `updateFreeSpin` | `amount`, `total` | `int(gamestate.fs)`, `int(gamestate.tot_fs)` | before each FS reveal |
| `freeSpinEnd` | `amount`, `winLevel` | `int(round(min(freegame_wins, wincap)*100,0))`, `get_win_level(freegame_wins, "endFeature")` | FS finished |
| `enterBonus` | `reason` | `gamestate.bonus_type` | explicit bonus entry |
| `tumbleBoard` | `newSymbols`, `explodingSymbols` | `new_symbols`, `exploding` | cascade step |
| `setTumbleWin` | `amount` | `int(round(min(tumble_win, wincap) * 100))` | cascade total |
| `updateTumbleWin` | `amount` | `int(round(min(spin_win, wincap)*100, 0))` | successive cascades |
| `updateGlobalMult` | `globalMult` | `int(gamestate.global_multiplier)` | multiplier tick |

Symbols on the wire: `json_ready_sym()` emits `{"name": <str>}` plus any assigned attributes (e.g. `{"name":"W","multiplier":10}`) [18].

Emission discipline [39]: *"Once the math-engine has made the appropriate board transformation or action, the event should be emitted immediately, as it will provide a snapshot of the current state of the game."* Anything not in the events **cannot be shown to the player**.

### 10.3 `win_data` / `wins[]` schema [40][26]

```python
win_data = { 'totalWin': float, 'wins': [ ... ] }

wins[i] = {
    'symbol':    'H1',
    'kind':      5,
    'win':       300,
    'positions': [{'reel': 1, 'row': 1}, ...],
    'meta': {
        'lineIndex':      12,
        'multiplier':     10,     # total applied multiplier
        'winWithoutMult': 30,
        'globalMult':     1,
        'lineMultiplier': 10      # = int(applied_mult / global_multiplier)
    }
}
```
For cluster/scatter wins `meta` also carries `'overlay': {'reel': int, 'row': int}` — the centre point for a floating win label [40].

Emission order for line wins [26]:
```python
@staticmethod
def emit_linewin_events(gamestate) -> None:
    if gamestate.win_manager.spin_win > 0:
        win_info_event(gamestate)
        gamestate.evaluate_wincap()
        set_win_event(gamestate)
    set_total_event(gamestate)
```
So: `winInfo` → (maybe `wincap`) → `setWin` → `setTotalWin`. `setTotalWin` fires **even on zero** [MEASURED].

---

## 11. Force files / force records

### 11.1 Recording [19][35]

```python
def record(self, description: dict) -> None:
    dstr = {str(k): str(v) for k, v in description.items()}   # all values stringified
    self.temp_wins.append(dstr)
    self.temp_wins.append(self.book_id)
```

Records are staged in `temp_wins` and only committed in `imprint_wins()` **after** the sim is accepted, so rejected attempts never pollute the index [35].

Line-win auto-record [26]:
```python
def record_line(kind: int, symbol: str, mult: int, gametype: str) -> None:
    gamestate.record({"kind": kind, "symbol": symbol, "mult": mult, "gametype": gametype})
```

Freespin-trigger record [35]:
```python
def run_freespin_from_base(self, scatter_key: str = "scatter") -> None:
    self.record({"kind": self.count_special_symbols(scatter_key),
                 "symbol": scatter_key,
                 "gametype": self.gametype})
    self.update_freespin_amount()
    self.run_freespin()
```

### 11.2 `force_record_<mode>.json` [35][23]

```json
[
  { "search": {"gametype": "basegame", "kind": 5, "symbol": "scatter"},
    "timesTriggered": 22134, "bookIds": [7, 12, ...] },
  { "search": {"gametype": "basegame", "kind": 6, "symbol": "scatter"},
    "timesTriggered": 1196,  "bookIds": [9, 10, ...] }
]
```
Internally `search` is written as `[{"name": k, "value": v}, ...]` pairs by `output_lookup_and_force_files()` [23]. Keys are unique; a book id appears at most once per key but may appear under many keys [35].

### 11.3 `force.json` (summary) [23][35]

Union of all distinct search field→value options per mode. Intended to back a QA drop-down of every reachable outcome.

### 11.4 Querying it [28]

```python
from forcetool_ids import ForceTool
ForceObject = ForceTool(game, mode)

# exact key/value match
match_ids = ForceObject.find_partial_key_match(
    {"gametype": "freegame", "symbol": "H1", "kind": "5"}, mode)

# intersection of several criteria (one book satisfying all)
intersection_ids = ForceObject.find_union_key_match([
    {"gametype": "basegame", "kind": "5", "symbol": "scatter"},
    {"gametype": "freegame", "symbol": "H1", "kind": "5"},
], mode)

# payout window: 1000x–2000x, first 100 hits
payout_ids = ForceObject.find_payout_range_ids(
    method="RANGE", min_payout=int(1000*100), max_payout=int(2000*100), count_limit=100)
```
Note `min_payout`/`max_payout` are in the ×100 integer space [28].

---

## 12. Optimization program

Rust binary in `optimization_program/`, driven from Python. Rebuild with `cargo build --release` after touching `main.rs` [34].

### 12.1 `ConstructConditions` — the RTP allocator [33]

`ConstructConditions(rtp=None, av_win=None, hr=None, search_conditions=None)`. Any **two** of `rtp`, `av_win`, `hr` determine the third; the missing one is solved for. `hr="x"` marks a free variable, resolved as `1 − Σ(other hit-rate allocations)` [34].

**Order matters** [34]: *"The optimization tool reads these conditions entries in order and assigns the corresponding simulation-ids to each key before removing them from the available pool of simulations. So for example, a wincap simulation will most likely also correspond to a freegame simulation, therefore wincap must be called first."*

`games/0_0_lines/game_optimization.py` verbatim [30]:

```python
"base": {
    "conditions": {
        "wincap":   ConstructConditions(rtp=0.001, av_win=wincaps["base"], search_conditions=wincaps["base"]).return_dict(),
        "0":        ConstructConditions(rtp=0, av_win=0, search_conditions=0).return_dict(),
        "freegame": ConstructConditions(rtp=0.367, hr=200, search_conditions={"symbol": "scatter"}).return_dict(),
        "basegame": ConstructConditions(hr=3.5, rtp=0.599).return_dict(),
    },
```

| Mode | Bucket | `rtp` | `av_win` | `hr` | search | Tag |
|---|---|---|---|---|---|---|
| base | `wincap` | 0.001 | 5000 | — | `5000` | [MEASURED] |
| base | `0` | 0 | 0 | — | `0` | [MEASURED] |
| base | `freegame` | 0.367 | — | 200 | `{"symbol":"scatter"}` | [MEASURED] |
| base | `basegame` | 0.599 | — | 3.5 | — | [MEASURED] |
| **base total** | | **0.967** | | | | [DERIVED] |
| bonus | `wincap` | 0.001 | 5000 | — | `5000` | [MEASURED] |
| bonus | `freegame` | 0.966 | — | `"x"` | — | [MEASURED] |
| **bonus total** | | **0.967** | | | | [DERIVED] |

Derived figures for `0_0_lines` base mode:

| Quantity | Value | Derivation | Tag |
|---|---|---|---|
| Base-game share of RTP | **61.9%** | 0.599 / 0.967 | [DERIVED] |
| Free-game share of RTP | **37.9%** | 0.367 / 0.967 | [DERIVED] |
| Max-win share of RTP | **0.103%** | 0.001 / 0.967 | [DERIVED] |
| Base-game hit rate | **1 in 3.5** = 28.6% of spins | `hr=3.5` | [DERIVED] |
| Free-game hit rate | **1 in 200** = 0.5% of spins | `hr=200` | [DERIVED] |
| Avg freegame win | **73.4x** | rtp 0.367 × hr 200 | [DERIVED] |
| Avg basegame win when hit | **2.10x** | rtp 0.599 × hr 3.5 | [DERIVED] |
| Max-win hit rate (base) | **1 in 5,000,000** | 5000x ÷ 0.001 RTP | [DERIVED] |
| Max-win hit rate (bonus, cost 100) | **1 in 50,000** | (5000 ÷ 0.001) ÷ 100 cost | [DERIVED] |
| Bonus mode avg return | **96.7x per 100x bet** | rtp 0.967 × cost 100 | [DERIVED] |

### 12.2 `ConstructScaling` — win-range biasing [33][30]

Each entry: `{"criteria": str, "scale_factor": float, "win_range": (lo, hi), "probability": float}`. Warns if `probability > 1`.

| Mode | criteria | scale | win_range (x) | prob | Tag |
|---|---|---|---|---|---|
| base | basegame | **1.2** | 1 – 2 | 1.0 | [MEASURED] |
| base | basegame | **1.5** | 10 – 20 | 1.0 | [MEASURED] |
| base | freegame | **0.8** | 1000 – 2000 | 1.0 | [MEASURED] |
| base | freegame | **1.2** | 3000 – 4000 | 1.0 | [MEASURED] |
| bonus | freegame | **1.2** | 1 – 20 | 1.0 | [MEASURED] |
| bonus | freegame | **0.5** | 20 – 50 | 1.0 | [MEASURED] |
| bonus | freegame | **1.8** | 50 – 100 | 1.0 | [MEASURED] |
| bonus | freegame | **0.8** | 1000 – 2000 | 1.0 | [MEASURED] |
| bonus | freegame | **1.2** | 3000 – 4000 | 1.0 | [MEASURED] |

Observed scale-factor envelope in shipped samples: **0.5 – 1.8** [MEASURED]. Docs warn heavy biasing lowers acceptance rate of random trial distributions [34].

### 12.3 `ConstructFenceBias` [33][30]

`ConstructFenceBias(applied_criteria: List[str], bias_ranges: List[tuple], bias_weights: List[float])` — all three lists must be equal length; each range must satisfy min ≤ max.

| Mode | applied_criteria | bias_ranges | bias_weights | Tag |
|---|---|---|---|---|
| base | `["basegame"]` | `[(2.0, 3.0)]` | `[0.5]` | [MEASURED] |
| bonus | `["freegame"]` | `[(200.0, 350.0)]` | `[0.3]` | [MEASURED] |

### 12.4 `ConstructParameters` [33][30]

Defaults: `score_type="rtp"`, `max_trial_dist=15`. Required: `num_show`, `num_per_fence`, `min_m2m`, `max_m2m`, `pmb_rtp`, `sim_trials`, `test_spins`, `test_weights`.

| Parameter | base | bonus | `setup.toml` name | Meaning | Tag |
|---|---|---|---|---|---|
| `num_show` | 5000 | 5000 | `num_show_pigs` | candidate distributions kept | [MEASURED] |
| `num_per_fence` | 10000 | 10000 | `num_pigs_per_fence` | trials generated per bucket | [MEASURED] |
| `min_m2m` | 4 | 4 | `min_mean_to_median` | volatility floor | [MEASURED] |
| `max_m2m` | 8 | 8 | `max_mean_to_median` | volatility ceiling | [MEASURED] |
| `pmb_rtp` | 1.0 | 1.0 | `pmb_rtp` | — | [MEASURED] |
| `sim_trials` | 5000 | 5000 | `simulation_trials` | test spins per ranking pass | [MEASURED] |
| `test_spins` | `[50,100,200]` | `[10,20,50]` | `test_spins` | session lengths scored | [MEASURED] |
| `test_weights` | `[0.3,0.4,0.3]` | `[0.6,0.2,0.2]` | `test_spins_weights` | weight per session length | [MEASURED] |
| `score_type` | `"rtp"` | `"rtp"` | `score_type` | ranking metric | [MEASURED] |
| `max_trial_dist` | 15 (default) | 15 | `max_trial_dist` | distributions combined | [MEASURED] |

**Mean-to-median 4–8** is the volatility control knob [MEASURED]. Higher m2m = more top-heavy tail.

Full generated `optimization_program/src/setup.toml` [33]:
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

`threads_for_fence_construction` and `threads_for_show_construction` are both set from `rust_threads` [33].

### 12.5 Invocation [34][33]

```python
optimization_modes_to_run = ["base", "bonus"]
OptimizationExecution().run_all_modes(config, optimization_modes_to_run, rust_threads)
```
Per mode: read `library/configs/math_config.json` → `toml.dump(params, SETUP_PATH)` → `subprocess.run(["cargo","run","--release"], cwd=OPTIMIZATION_PATH, check=True)` with `~/.cargo/bin` prepended to `PATH` [33]. Output is `lookUpTable_<mode>_0.csv`.

Terminology map: the Rust program calls buckets **fences**, candidate distributions **pigs**, and scaling entries **dresses** [33][24].

---

## 13. Verification before publish [27]

`execute_all_tests(config, excluded_modes=[])` runs, per mode:

1. **`verify_lookup_format(lookup_csv)`**
```python
assert payout.is_integer() and payout >= 0,  "Payout mult be uint64 format:"
if payout > 0:
    assert payout >= 10,  "Minimum non-zero payout is 10 (RGS accepts 'cents' increments)."
assert payout % 10 == 0,  "Payout values must be in increments of 10."
assert weight.is_integer() and weight >= 0, "Weight must be uint64 format."
assert running_weight_total <= np.iinfo(np.uint64).max, "Sum of weights must be <= MAX(uint64)"
```

2. **`verify_books_and_payout_mults(books.jsonl.zst)`** — streams the zstd file, requires each line to parse as JSON and contain `payoutMultiplier`, `id`, `events`; raises `RuntimeError(f"Missing required key: {key}")` otherwise. Only `.jsonl.zst` / `.jsonl.zstd` accepted.

3. **`compare_payout_values`** — `assert hashlib.md5(book_ints).hexdigest() == hashlib.md5(lut_ints).hexdigest()`. The payout column in the CSV must match the books **exactly, in order**.

4. **verification sidecar** — `assert actual_hash == verification["file_hash"]`, `assert lut_payout_hash == verification["payout_hash"]`, `assert verification["num_entries"] == len(lut_payouts)`.

5. **`verify_mode_volatility`** — the 3-star table in §1.1.

6. **`assert max_rtp_diff <= 0.05`**.

7. `write_all_stats(...)` → `.xlsx` PAR sheet.

Upload-time checks in `uploads/aws_upload.py` [59]: env vars `ACCESS_KEY`, `SECRET_KEY`, `BUCKET_NAME` from `uploads/.env`; bucket folder is `<game_id>/`; `check_rtp()` failure prompts `"Game Failed RTP Checker. Upload anyway? (y/n)"`, and anything other than `Y/YES/1` raises `RuntimeError("Failed RTP Check...aborting upload")`.

Hashing: SHA256 over 65536-byte chunks for file integrity; MD5 over the pickled payout-int list for payout identity [23].

---

## 14. Publishing flow

| Step | Action | Tag |
|---|---|---|
| 1 | Run sims + optimizer + analysis (`run.py`) | [MEASURED] |
| 2 | Collect `games/<id>/library/publish_files/` — must contain `index.json`, `books_<mode>.jsonl.zst`, `lookUpTable_<mode>_0.csv` per mode | [MEASURED] |
| 3 | Build front end: `pnpm run build --filter=<game>` | [MEASURED] |
| 4 | Assemble `build/`: `index.html` from `.svelte-kit/output/prerendered/pages/`; `_app/`, `assets/`, `favicon.svg`, `loader.gif`, `stake-engine-loader.gif` from `.svelte-kit/output/client/` | [MEASURED] |
| 5 | Go to **https://engine.stake.com/** → game → Files → Import → select the folder | [MEASURED] |
| 6 | Publish Game → Front End (and separately, Math) | [MEASURED] |
| 7 | RGS re-computes RTP and win-distribution stats from the uploaded CSV + books at publication time | [MEASURED] |
| 8 | Test with a developer session; the hosted URL is `https://{TeamName}.cdn.stake-engine.com/{GameID}/{GameVersion}/index.html?sessionID=…&lang=…&device=…&rgs_url=…` | [MEASURED] |

Local dev against the live RGS: run `pnpm run dev --filter=lines` and append the published game's query string to `localhost` [49].

---

## 15. RGS API contract [45][51]

Money: integers, 6dp. `1000000` = 1.00.

| Method | Path | Request | Response |
|---|---|---|---|
| POST | `/wallet/authenticate` | `{sessionID, language?}` | `{balance, config, round}` |
| POST | `/wallet/balance` | `{sessionID}` | `{balance:{amount,currency}}` |
| POST | `/wallet/play` | `{sessionID, amount, currency, mode, meta?}` | `{balance, round}` |
| POST | `/wallet/end-round` | `{sessionID}` | `{balance}` |
| POST | `/bet/event` | `{sessionID, event}` | `{event}` |
| POST | `/bet/action` | `{sessionID, action, meta?}` | in-round action |
| POST | `/session/start` | — | session + iframe URL |
| POST | `/game/search` | — | search game books |

`authenticate` response shape [45]:
```json
{ "balance": {"amount": 100000, "currency": "USD"},
  "config": { "minBet": 100000, "maxBet": 1000000000, "stepBet": 100000,
              "defaultBetLevel": 1000000, "betLevels": [],
              "jurisdiction": {"socialCasino": false, "disabledFullscreen": false, "disabledTurbo": false} },
  "round": { } }
```

`play` request `mode` is the **bet mode name uppercased** (`"BASE"` in the docs example) [45].

| Code | HTTP | Meaning |
|---|---|---|
| `ERR_VAL` | 400 | Invalid request |
| `ERR_IPB` | 400 | Insufficient player balance |
| `ERR_IS` | 400 | Invalid session token / timeout |
| `ERR_ATE` | 400 | Failed authentication / token expired |
| `ERR_GLE` | 400 | Gambling limits exceeded |
| `ERR_LOC` | 400 | Invalid player location |
| `ERR_GEN` | 500 | General server error |
| `ERR_MAINTENANCE` | 500 | Planned maintenance |

Extra statuses exposed by `rgs-fetcher` [51]: `SUCCESS`, `ERR_SCR`, `ERR_OPT`, `ERR_BNF`, `ERR_BE`, `ERR_UE`, `ERR_GE`.

Languages (ISO 639-1, **16**): `ar de en es fi fr hi id ja ko pl pt ru tr vi zh` [45].
Currencies (**19 fiat**): USD CAD JPY EUR RUB CNY PHP INR IDR KRW BRL MXN DKK PLN VND TRY CLP ARS PEN; plus **XGC** (Gold Coin) and **XSC** (Stake Cash) [45].

---

## 16. Front-end consumption contract

### 16.1 Replay model [62][48]

The RGS returns a book. `playBookEvents()` walks `book.events` **in array order**, awaiting each handler before the next. Order *is* the game [62]: *"the sequence of bookEvents matters eminently and it determines the behaviors of the game."*

```ts
const playBookEvents = async (bookEvents, bookEventContext) => {
  const finalBookEventContext = bookEventContext || {};
  await sequence(bookEvents, async (bookEvent) => {
    await playBookEvent(bookEvent, { ...finalBookEventContext, bookEvents });
  });
};

const playBookEvent = async (bookEvent, bookEventContext) => {
  const bookEventHandler = bookEventHandlerMap?.[bookEvent.type];
  if (bookEventHandler) {
    if (debug) console.log(bookEvent);
    await bookEventHandler(bookEvent, bookEventContext);
  } else {
    console.error('Missing bookEventHandler in "bookEventHandlerMap" for: ', bookEvent);
  }
};
```
`sequence()` resolves one-after-another, **not** `Promise.all` — this is what makes replay deterministic [48].

Types [48]:
```ts
export type BaseBookEvent = { index: number; type: string };
export type BookEventHandler<TBookEvent, THandlerContext> =
  (bookEvent: TBookEvent, context: THandlerContext) => Promise<void>;
export type BookEventHandlerMap<TBookEvent, THandlerContext> =
  Record<string, BookEventHandler<TBookEvent, THandlerContext>>;
```

Wiring [48]:
```ts
export const { playBookEvent, playBookEvents } = createPlayBookUtils({
  bookEventHandlerMap,
  debug: import.meta.env.DEV,
});
```

### 16.2 Typed events on the front end [47]

```ts
type BookEventReveal = {
  index: number; type: 'reveal';
  board: RawSymbol[][]; paddingPositions: number[];
  anticipation: number[]; gameType: GameType;
};
type BookEventWinInfo = {
  index: number; type: 'winInfo'; totalWin: number;
  wins: { symbol: SymbolName; kind: number; win: number; positions: Position[];
          meta: { lineIndex: number; multiplier: number; winWithoutMult: number;
                  globalMult: number; lineMultiplier: number } }[];
};
type BookEventFreeSpinTrigger = { index: number; type: 'freeSpinTrigger'; totalFs: number; positions: Position[] };
export type BookEvent = BookEventReveal | BookEventWinInfo | BookEventSetTotalWin
  | BookEventFreeSpinTrigger | BookEventUpdateFreeSpin | BookEventCreateBonusSnapshot
  | BookEventFinalWin | BookEventSetWin | BookEventFreeSpinEnd;
export type BookEventOfType<T> = Extract<BookEvent, { type: T }>;
export type BookEventContext = { bookEvents: BookEvent[] };
```

Handler example showing the three-layer split (bookEvent → handler → emitterEvent → Svelte component) [47]:
```ts
reveal: async (bookEvent: BookEventOfType<'reveal'>, { bookEvents }: BookEventContext) => {
  const isBonusGame = checkIsMultipleRevealEvents({ bookEvents });
  if (isBonusGame) {
    eventEmitter.broadcast({ type: 'stopButtonEnable' });
    recordBookEvent({ bookEvent });
  }
  stateGame.gameType = bookEvent.gameType;
  await stateGameDerived.enhancedBoard.spin({
    revealEvent: bookEvent,
    paddingBoard: config.paddingReels[bookEvent.gameType],
  });
  eventEmitter.broadcast({ type: 'soundScatterCounterClear' });
},
```
Note `paddingPositions` + `config.paddingReels[gameType]` is how the front end reconstructs the **pre-reveal strip** so the spin animation lands on the right symbols — the math side supplies the stop indices, the FE supplies the motion [MEASURED].

### 16.3 Bet-flow state machine (XState) [50]

```ts
export const STATE_RENDERING  = 'rendering'  as const;
export const STATE_IDLE       = 'idle'       as const;
export const STATE_BET        = 'bet'        as const;
export const STATE_AUTOBET    = 'autoBet'    as const;
export const STATE_RESUME_BET = 'resumeBet'  as const;
```
```
rendering ──RENDERED──> idle ──> bet ──> autoBet ──> idle
                             ├──> autoBet ──> idle
                             └──> resumeBet ──> idle
```
`BET_TYPE_METHODS_MAP` controls when `/wallet/end-round` fires [50]:

| Bet type | `end-round` timing |
|---|---|
| `noWin` | never |
| `singleRoundWin` | immediately after the bet request, **before** animations |
| `bonusWin` | after **all** animations complete |

### 16.4 web-sdk package map [52]

| Group | Packages |
|---|---|
| config | `config-lingui`, `config-storybook`, `config-svelte`, `config-ts`, `config-vite` |
| pixi | `pixi-svelte`, `pixi-svelte-storybook` |
| constants | `constants-shared` (bet multipliers, z-index, time helpers, colors, particle configs) |
| state | `state-shared` (`stateBet`, `stateSound`, `stateUrl`, `stateModal`, `stateMeta`, `stateConfig`, `stateUi`, `stateI18n`) |
| utils | `utils-book`, `utils-event-emitter`, `utils-xstate`, `utils-layout`, `utils-slots`, `utils-sound` (Howler), `utils-fetcher`, `utils-shared`, `utils-resize-observer`, `utils-bet` |
| components | `components-layout`, `components-pixi`, `components-shared`, `components-storybook`, `components-ui-pixi`, `components-ui-html` |
| rgs | `rgs-fetcher`, `rgs-requests` |

Apps: `cluster`, `lines`, `number-picker`, `price`, `scatter`, `ways` [46].

Game app layout [63]:
```
apps/<game>/
├── package.json, tsconfig.json, vite.config.ts, svelte.config.js
├── .storybook/main.ts
└── src/
    ├── routes/+page.svelte            # setContext() + <Game />
    ├── components/Game.svelte
    ├── game/context.ts
    └── stories/
        ├── ComponentsGame.stories.svelte
        ├── Mode<GAME_MODE>Book.stories.svelte
        └── Mode<GAME_MODE>BookEvent.stories.svelte
```

Adding a new event end-to-end [61]: add sample data to `<mode>_books.ts` + `<mode>_events.ts` → add the type to `typesBookEvent.ts` (a union) → add a handler to `bookEventHandlerMap.ts` → build the Svelte component → register emitter events in `typesEmitterEvent.ts` + `eventEmitter.ts` → subscribe via `eventEmitter.subscribeOnMount()` → test the component story, then the book story.

---

## 17. Minimal complete game definition

### 17.1 `run.py` [30]

```python
from gamestate import GameState
from game_config import GameConfig
from game_optimization import OptimizationSetup
from optimization_program.run_script import OptimizationExecution
from utils.game_analytics.run_analysis import create_stat_sheet
from utils.rgs_verification import execute_all_tests
from src.state.run_sims import create_books
from src.write_data.write_configs import generate_configs

if __name__ == "__main__":
    num_threads   = 10
    rust_threads  = 20
    batching_size = 5000
    compression   = True
    profiling     = False

    num_sim_args = {"base": int(1e4), "bonus": int(1e4)}

    run_conditions = {"run_sims": True, "run_optimization": True,
                      "run_analysis": True, "run_format_checks": True}
    target_modes = list(num_sim_args.keys())

    config = GameConfig()
    gamestate = GameState(config)
    if run_conditions["run_optimization"] or run_conditions["run_analysis"]:
        optimization_setup_class = OptimizationSetup(config)

    if run_conditions["run_sims"]:
        create_books(gamestate, config, num_sim_args, batching_size,
                     num_threads, compression, profiling)

    generate_configs(gamestate)

    if run_conditions["run_optimization"]:
        OptimizationExecution().run_all_modes(config, target_modes, rust_threads)
        generate_configs(gamestate)

    if run_conditions["run_analysis"]:
        custom_keys = [{"symbol": "scatter"}]
        create_stat_sheet(gamestate, custom_keys=custom_keys)

    if run_conditions["run_format_checks"]:
        execute_all_tests(config)
```

Debug preset from the quickstart [4] — 100 uncompressed, single-threaded sims, no optimizer:
```python
num_threads = 1
compression = False
num_sim_args = {"base": 100, "bonus": 100}
run_conditions = {"run_sims": True, "run_optimization": False, "run_analysis": False}
```

Production guidance: **100,000+ simulations per mode** [4]. `make run GAME=0_0_lines` default is 10,000 base + 10,000 bonus over 10 threads [54].

Threading math [21]:
```python
num_repeats     = max(int(round(num_sims / threads / batching_size, 0)), 1)
sims_per_thread = int(num_sims / threads / num_repeats)
```
At `num_sims=1e6, threads=10, batching_size=5000`: `num_repeats = 20`, `sims_per_thread = 5000` [DERIVED].

### 17.2 `game_config.py` — 5×3, 20 lines, wincap 5000x [30]

```python
class GameConfig(Config):
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        super().__init__()
        self.game_id = "0_0_lines"
        self.provider_number = 0
        self.working_name = "Sample Lines Game"
        self.wincap = 5000.0
        self.win_type = "lines"
        self.rtp = 0.9670
        self.construct_paths()

        self.num_reels = 5
        self.num_rows = [3] * self.num_reels
        self.paytable = {
            (5, "W"): 50,  (4, "W"): 20,  (3, "W"): 10,
            (5, "H1"): 50, (4, "H1"): 20, (3, "H1"): 10,
            (5, "H2"): 15, (4, "H2"): 5,  (3, "H2"): 3,
            (5, "H3"): 10, (4, "H3"): 3,  (3, "H3"): 2,
            (5, "H4"): 8,  (4, "H4"): 2,  (3, "H4"): 1,
            (5, "L1"): 5,  (4, "L1"): 1,  (3, "L1"): 0.5,
            (5, "L2"): 3,  (4, "L2"): 0.7,(3, "L2"): 0.3,
            (5, "L3"): 3,  (4, "L3"): 0.7,(3, "L3"): 0.3,
            (5, "L4"): 2,  (4, "L4"): 0.5,(3, "L4"): 0.2,
            (5, "L5"): 1,  (4, "L5"): 0.3,(3, "L5"): 0.1,
        }
        self.paylines = {1:[0,0,0,0,0], 2:[1,1,1,1,1], 3:[2,2,2,2,2], 4:[0,1,2,1,0],
                         5:[2,1,0,1,2], 6:[0,0,1,2,2], 7:[2,2,1,0,0], 8:[1,0,1,2,1],
                         9:[1,2,1,0,1], 10:[0,1,1,1,2], 11:[2,1,1,1,0], 12:[0,1,0,1,2],
                         13:[2,1,2,1,0], 14:[1,1,0,1,1], 15:[1,1,2,1,1], 16:[0,2,1,0,2],
                         17:[2,0,1,2,0], 18:[0,0,2,0,0], 19:[2,2,0,2,2], 20:[1,0,0,0,1]}

        self.include_padding = True
        self.special_symbols = {"wild": ["W"], "scatter": ["S"], "multiplier": ["W"]}

        self.freespin_triggers = {
            self.basegame_type: {3: 8, 4: 12, 5: 15},
            self.freegame_type: {2: 3, 3: 5, 4: 8, 5: 12},
        }
        self.anticipation_triggers = {
            self.basegame_type: min(self.freespin_triggers[self.basegame_type].keys()) - 1,
            self.freegame_type: min(self.freespin_triggers[self.freegame_type].keys()) - 1,
        }

        reels = {"BR0": "BR0.csv", "FR0": "FR0.csv", "WCAP": "FRWCAP.csv"}
        self.reels = {r: self.read_reels_csv(os.path.join(self.reels_path, f)) for r, f in reels.items()}
        self.padding_reels[self.basegame_type] = self.reels["BR0"]
        self.padding_reels[self.freegame_type] = self.reels["FR0"]
        self.padding_symbol_values = {"W": {"multiplier": {2:100, 3:50, 4:50, 5:50, 10:30, 20:20, 50:5}}}
```

Derived from the above:

| Quantity | Value | Tag |
|---|---|---|
| Paylines | **20** | [MEASURED] |
| Board | 5 reels × 3 rows = **15 cells** | [MEASURED] |
| Free spins awarded, base | 3S→**8**, 4S→**12**, 5S→**15** | [MEASURED] |
| Free spins added, retrigger | 2S→**3**, 3S→**5**, 4S→**8**, 5S→**12** | [MEASURED] |
| **Anticipation starts at** | **2 scatters** (base), **1 scatter** (freegame) | [DERIVED from `min(keys)-1`] |
| Top symbol pay (5×H1 or 5×W) | **50x line bet** = 2.5x total bet at 20 lines | [DERIVED] |
| Lowest pay | 3×L5 = **0.1x** line bet | [MEASURED] |
| Wildstack multiplier pool, freegame | 2,3,4,5,10,20,50 | [MEASURED] |

Multiplier weight tables by criteria [30]:

| Criteria | gametype | multiplier: weight | Σ weights | P(50x) | Tag |
|---|---|---|---|---|---|
| `freegame` | freegame | 2:60, 3:80, 4:50, 5:20, 10:15, 20:10, 50:5 | 240 | **2.08%** | [DERIVED] |
| `wincap` | freegame | 2:10, 3:20, 4:50, 5:60, 10:100, 20:90, 50:50 | 380 | **13.2%** | [DERIVED] |
| `zerowin` | freegame | 2:100, 3:80, 4:50, 5:20, 10:10, 20:5, 50:1 | 266 | **0.38%** | [DERIVED] |
| padding display | — | 2:100, 3:50, 4:50, 5:50, 10:30, 20:20, 50:5 | 305 | **1.64%** | [DERIVED] |

Scatter-trigger forcing [30]:

| Criteria | `scatter_triggers` | Σ | P(3S) | P(4S) | P(5S) | Tag |
|---|---|---|---|---|---|---|
| `freegame` | 3:50, 4:20, 5:5 | 75 | 66.7% | 26.7% | 6.7% | [DERIVED] |
| `wincap` | 4:1, 5:2 | 3 | — | 33.3% | 66.7% | [DERIVED] |

Reelset weighting: `wincap` freegame uses `{"FR0": 1, "WCAP": 5}` → **83.3%** of max-win freespins draw the dedicated high-volatility strip [DERIVED].

### 17.3 The four override files [30]

```python
# game_calculations.py
from src.executables.executables import Executables
class GameCalculations(Executables):
    pass
```
```python
# game_executables.py
from game_calculations import GameCalculations
from src.calculations.lines import Lines

class GameExecutables(GameCalculations):
    def evaluate_lines_board(self):
        self.win_data = Lines.get_lines(self.board, self.config, global_multiplier=self.global_multiplier)
        Lines.record_lines_wins(self)
        self.win_manager.update_spinwin(self.win_data["totalWin"])
        Lines.emit_linewin_events(self)
```
```python
# game_override.py
from game_executables import GameExecutables
from src.calculations.statistics import get_random_outcome

class GameStateOverride(GameExecutables):
    def reset_book(self):
        super().reset_book()

    def assign_special_sym_function(self):
        self.special_symbol_functions = {"W": [self.assign_mult_property]}

    def assign_mult_property(self, symbol) -> dict:
        multiplier_value = 1
        if self.gametype == self.config.freegame_type:
            multiplier_value = get_random_outcome(
                self.get_current_distribution_conditions()["mult_values"][self.gametype])
        symbol.assign_attribute({"multiplier": multiplier_value})
```
`gamestate.py` is §9.2.

### 17.4 Template skeleton (`games/template/game_config.py`) [32]

The minimum a new game must fill: `game_id`, `provider_numer` (sic), `working_name`, `wincap`, `win_type`, `rtp`, `num_reels`, `num_rows`, `paytable`, `special_symbols`, `freespin_triggers`, `anticipation_triggers`, reels dict, `bet_modes` with 4 distributions (`wincap` 0.001 / `freegame` 0.1 / `0` 0.4 / `basegame` 0.5).

---

## 18. Sample-game mechanic matrix [64]

| Game | Grid | Win type | Paying syms | Wild multiplier | Multiplier combine | Notes | Tag |
|---|---|---|---|---|---|---|---|
| `0_0_lines` | 5×3, 20 lines | lines | 9 + W + S | 2–50x in freegame | **additive** when >1x | 3S trigger base; **2S** retrigger, wilds on reels 2–4 only in bonus; separate FS reelset, min 2x wild | [MEASURED] |
| `0_0_ways` | 5×3 | ways (243) | 9 + W + S | **1x–5x** freegame | **multiplicative** | Wild cannot land reel 1 | [MEASURED] |
| `0_0_cluster` | grid | cluster ≥5 | — | position mult **doubles per winning cluster, cap 512x** | — | global mult **+1 per spin**, persistent; retrigger ≥3S | [MEASURED] |
| `0_0_scatter` | **6×5** | pay-anywhere, tumbling | 8 + 2 special | — | global mult **+1 per tumble**, persistent across freegame, applied to cumulative win | 13+ symbols share a pay tier via `pay_group` | [MEASURED] |
| `0_0_expwilds` | 5×3 | lines | — | wild expands to fill all rows, sticky for the bonus | — | 1 wild max per reel initially; extra `superspin` mode | [MEASURED] |
| `fifty_fifty` | n/a | coin flip | — | — | — | **2x** or **0x**, 50/50 — the minimal RGS integration example | [MEASURED] |

`0_0_expwilds` superspin prize tables [31]:

| Criteria | prize:weight | Σ | Tag |
|---|---|---|---|
| `basegame` (quota 0.9) | 1:700, 2:200, 3:50, 5:30, 10:20, 25:10, 50:5, 100:5, 500:2, 1000:1 | 1023 | [MEASURED] |
| `wincap` (quota 0.001) | 1:10, 2:20, 3:50, 5:50, 10:50, 25:80, 50:30, 100:20, 500:5, 10000:4 | 319 | [MEASURED] |
| `0` (quota 0.1) | 1:500 | 500 | [MEASURED] |

`landing_wilds` weights (expwilds base) — `wincap`: `{0:100, 1:20, 2:5, 3:2}` (Σ127 → P(3 wilds)=**1.57%**); `freegame`: `{0:200, 1:15, 2:5, 3:1}` (Σ221 → P(3)=**0.45%**) [DERIVED].

---

## 19. Known inconsistencies in the SDK (things that will bite)

| Issue | Detail | Tag |
|---|---|---|
| FE config filename | `output_filenames.py` writes `fe_config.json`; docs say `config_fe.json` | [MEASURED] |
| `Config.reels` typed twice | set to `5` (int) then reassigned to `{}` (dict) in the same `__init__` | [MEASURED] |
| Typo in template | `self.provider_numer` (missing 'b') | [MEASURED] |
| Typo in `ANTEMAPPING` | `"superFeatureSoin"` | [MEASURED] |
| Typo in `Config` | `self.special_sybol_names` | [MEASURED] |
| Node version drift | fe_docs says 18.18.0, README/quickstart say 22.16.0 | [MEASURED] |
| Superspin cost | docs text says 25x bet; `game_config.py` sets `cost=50` | [MEASURED] |
| `requirements.txt` pins the SDK to itself | `stakeengine @ git+…@0842bb24…` — a pinned commit, can conflict with `pip install -e .` | [MEASURED] |
| Internal variable name | `force_results_dict_just_for_rob` shipped in `write_data.py` | [MEASURED] |

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "platform": {
    "moneyDecimalPlaces": 6,
    "moneyUnitInteger": 1000000,
    "payoutMultiplierScale": 100,
    "payoutMinNonZeroInt": 10,
    "payoutIncrementInt": 10,
    "payoutMinNonZeroX": 0.1,
    "weightMaxSumUint64": 18446744073709551615,
    "defaultMinBetInt": 100000,
    "defaultMaxBetInt": 1000000000,
    "defaultStepBetInt": 100000,
    "defaultBetLevelInt": 1000000,
    "booksUploadExtension": ".jsonl.zst",
    "lookupUploadSuffix": "_0.csv",
    "minFilesPerModeToPublish": 3,
    "serverSideLogicAtPlayTime": false,
    "hostUrlTemplate": "https://{TeamName}.cdn.stake-engine.com/{GameID}/{GameVersion}/index.html?sessionID={SessionID}&lang={Lang}&device={Device}&rgs_url={RgsUrl}",
    "acpUrl": "https://engine.stake.com/",
    "languageCodes": ["ar","de","en","es","fi","fr","hi","id","ja","ko","pl","pt","ru","tr","vi","zh"],
    "fiatCurrencies": ["USD","CAD","JPY","EUR","RUB","CNY","PHP","INR","IDR","KRW","BRL","MXN","DKK","PLN","VND","TRY","CLP","ARS","PEN"],
    "socialCurrencies": ["XGC","XSC"],
    "errorCodes400": ["ERR_VAL","ERR_IPB","ERR_IS","ERR_ATE","ERR_GLE","ERR_LOC"],
    "errorCodes500": ["ERR_GEN","ERR_MAINTENANCE"],
    "rtpPublishableBandLowPct": 90.0,
    "rtpPublishableBandHighPct": 96.70
  },

  "toolchain": {
    "pythonMinVersion": "3.12",
    "pythonCiVersion": "3.13",
    "nodeVersion": "22.16.0",
    "pnpmVersion": "10.5.0",
    "nvmInstallerVersion": "0.40.1",
    "numpy": "2.2.5",
    "zstandard": "0.23.0",
    "pytest": "8.3.5",
    "boto3": "1.35.97",
    "xlsxwriter": "3.2.0",
    "urllib3": "2.4.0",
    "pythonDotenv": "1.1.0",
    "setuptools": "80.8.0"
  },

  "verificationLimits": {
    "prob5k": 0.01,
    "prob10k": 0.005,
    "etl40b": 0.9,
    "etl10k": 0.8,
    "cvar": 800,
    "rtpCeiling": 0.967,
    "maxRtpDiff": 0.05,
    "sha256ChunkBytes": 65536
  },

  "simulationRun": {
    "numThreads": 10,
    "rustThreads": 20,
    "batchingSize": 5000,
    "compression": true,
    "profiling": false,
    "simsPerModeDefault": 10000,
    "simsPerModeProductionMin": 100000,
    "debugPresetSims": 100,
    "debugPresetThreads": 1,
    "rngSeedFormula": "random.seed(sim + 1)",
    "repeatWarnAfterCount": 1000
  },

  "betModes": [
    { "name": "base",      "cost": 1.0,   "maxWin": 5000, "rtp": 0.967, "isFeature": true,  "isBuyBonus": false, "autoCloseDisabled": false },
    { "name": "bonus",     "cost": 100.0, "maxWin": 5000, "rtp": 0.967, "isFeature": false, "isBuyBonus": true,  "autoCloseDisabled": false },
    { "name": "bonusHigh", "cost": 200.0, "maxWin": 5000, "rtp": 0.967, "isFeature": false, "isBuyBonus": true,  "autoCloseDisabled": false },
    { "name": "superspin", "cost": 50.0,  "maxWin": 2000, "rtp": 0.967, "isFeature": true,  "isBuyBonus": false, "autoCloseDisabled": false }
  ],
  "recognisedModeNames": ["base","ante","superAnte","bonus","super","superSpin","bonusBattle","bonusBattleOpposing","featureSpin","superFeatureSoin"],
  "anteModeNames": ["ante"],
  "buyBonusModeNames": ["bonus","super"],
  "featureModeNames": ["base","ante","superAnte"],

  "distributionQuotas": { "wincap": 0.001, "freegame": 0.1, "zeroWin": 0.4, "basegame": 0.5 },
  "distributionRequiredKeys": ["reel_weights"],
  "distributionDefaultKeys": { "force_wincap": false, "force_freegame": false },

  "rtpAllocationBase": {
    "wincapRtp": 0.001, "wincapAvWin": 5000,
    "zeroRtp": 0.0, "zeroAvWin": 0,
    "freegameRtp": 0.367, "freegameHitRate": 200,
    "basegameRtp": 0.599, "basegameHitRate": 3.5,
    "totalRtp": 0.967,
    "basegameShareOfRtpPct": 61.9,
    "freegameShareOfRtpPct": 37.9,
    "wincapShareOfRtpPct": 0.103,
    "maxWinHitRateBase": 5000000
  },
  "rtpAllocationBonus": {
    "wincapRtp": 0.001, "wincapAvWin": 5000,
    "freegameRtp": 0.966, "freegameHitRate": "x",
    "totalRtp": 0.967,
    "maxWinHitRateBonus": 50000
  },

  "optimizerParameters": {
    "numShowPigs": 5000,
    "numPigsPerFence": 10000,
    "minMeanToMedian": 4,
    "maxMeanToMedian": 8,
    "pmbRtp": 1.0,
    "simulationTrials": 5000,
    "maxTrialDist": 15,
    "scoreType": "rtp",
    "testSpinsBase": [50, 100, 200],
    "testWeightsBase": [0.3, 0.4, 0.3],
    "testSpinsBonus": [10, 20, 50],
    "testWeightsBonus": [0.6, 0.2, 0.2],
    "threadsForFenceConstruction": 20,
    "threadsForShowConstruction": 20,
    "run1000Batch": false,
    "conditionOrderRule": "wincap first, then zero, then freegame, then basegame"
  },
  "optimizerScalingBase": [
    { "criteria": "basegame", "scaleFactor": 1.2, "winRangeX": [1, 2],       "probability": 1.0 },
    { "criteria": "basegame", "scaleFactor": 1.5, "winRangeX": [10, 20],     "probability": 1.0 },
    { "criteria": "freegame", "scaleFactor": 0.8, "winRangeX": [1000, 2000], "probability": 1.0 },
    { "criteria": "freegame", "scaleFactor": 1.2, "winRangeX": [3000, 4000], "probability": 1.0 }
  ],
  "optimizerScalingBonus": [
    { "criteria": "freegame", "scaleFactor": 1.2, "winRangeX": [1, 20],      "probability": 1.0 },
    { "criteria": "freegame", "scaleFactor": 0.5, "winRangeX": [20, 50],     "probability": 1.0 },
    { "criteria": "freegame", "scaleFactor": 1.8, "winRangeX": [50, 100],    "probability": 1.0 },
    { "criteria": "freegame", "scaleFactor": 0.8, "winRangeX": [1000, 2000], "probability": 1.0 },
    { "criteria": "freegame", "scaleFactor": 1.2, "winRangeX": [3000, 4000], "probability": 1.0 }
  ],
  "optimizerFenceBias": {
    "base":  { "appliedCriteria": ["basegame"], "biasRangesX": [[2.0, 3.0]],     "biasWeights": [0.5] },
    "bonus": { "appliedCriteria": ["freegame"], "biasRangesX": [[200.0, 350.0]], "biasWeights": [0.3] }
  },
  "scaleFactorObservedRange": [0.5, 1.8],

  "gameGeometry": {
    "numReels": 5,
    "numRows": [3, 3, 3, 3, 3],
    "numPaylines": 20,
    "includePadding": true,
    "boardArrayOrder": "board[reel][row]",
    "paddingRowIndexTop": 0,
    "activeRowStartIndexWithPadding": 1
  },

  "freeSpinTriggers": {
    "basegame": { "3": 8, "4": 12, "5": 15 },
    "freegame": { "2": 3, "3": 5, "4": 8, "5": 12 }
  },
  "anticipationTriggerScatterCount": { "basegame": 2, "freegame": 1 },

  "multiplierWeightsFreegame": {
    "freegameCriteria": { "2": 60, "3": 80, "4": 50, "5": 20, "10": 15, "20": 10, "50": 5 },
    "wincapCriteria":   { "2": 10, "3": 20, "4": 50, "5": 60, "10": 100, "20": 90, "50": 50 },
    "zeroWinCriteria":  { "2": 100, "3": 80, "4": 50, "5": 20, "10": 10, "20": 5, "50": 1 },
    "paddingDisplay":   { "2": 100, "3": 50, "4": 50, "5": 50, "10": 30, "20": 20, "50": 5 }
  },
  "scatterTriggerWeights": {
    "freegameCriteria": { "3": 50, "4": 20, "5": 5 },
    "wincapCriteria":   { "4": 1, "5": 2 }
  },
  "reelWeightsWincapFreegame": { "FR0": 1, "WCAP": 5 },

  "paytableLineBetX": {
    "W":  { "5": 50, "4": 20, "3": 10 },
    "H1": { "5": 50, "4": 20, "3": 10 },
    "H2": { "5": 15, "4": 5,  "3": 3 },
    "H3": { "5": 10, "4": 3,  "3": 2 },
    "H4": { "5": 8,  "4": 2,  "3": 1 },
    "L1": { "5": 5,  "4": 1,  "3": 0.5 },
    "L2": { "5": 3,  "4": 0.7,"3": 0.3 },
    "L3": { "5": 3,  "4": 0.7,"3": 0.3 },
    "L4": { "5": 2,  "4": 0.5,"3": 0.2 },
    "L5": { "5": 1,  "4": 0.3,"3": 0.1 }
  },
  "paylines": {
    "1":[0,0,0,0,0],"2":[1,1,1,1,1],"3":[2,2,2,2,2],"4":[0,1,2,1,0],"5":[2,1,0,1,2],
    "6":[0,0,1,2,2],"7":[2,2,1,0,0],"8":[1,0,1,2,1],"9":[1,2,1,0,1],"10":[0,1,1,1,2],
    "11":[2,1,1,1,0],"12":[0,1,0,1,2],"13":[2,1,2,1,0],"14":[1,1,0,1,1],"15":[1,1,2,1,1],
    "16":[0,2,1,0,2],"17":[2,0,1,2,0],"18":[0,0,2,0,0],"19":[2,2,0,2,2],"20":[1,0,0,0,1]
  },

  "winLevelThresholdsX": {
    "standard":   { "1":[0,0.1], "2":[0.1,1.0], "3":[1.0,2.0], "4":[2.0,5.0], "5":[5.0,15.0],
                    "6":[15.0,30.0], "7":[30.0,50.0], "8":[50.0,100.0], "9":[100.0,5000], "10":[5000,null] },
    "endFeature": { "1":[0,1.0], "2":[1.0,5.0], "3":[5.0,10.0], "4":[10.0,20.0], "5":[20.0,50.0],
                    "6":[50.0,100.0], "7":[100.0,500.0], "8":[500.0,2000.0], "9":[2000.0,5000], "10":[5000,null] }
  },

  "eventTypes": ["reveal","winInfo","finalWin","setWin","setTotalWin","wincap","updateFreeSpin",
                 "freeSpinTrigger","freeSpinRetrigger","freeSpinEnd","enterBonus","tumbleBoard",
                 "setTumbleWin","updateTumbleWin","updateGlobalMult"],
  "eventEmissionOrderLineWin": ["winInfo","wincap?","setWin","setTotalWin"],
  "eventAmountEncoding": "int(round(min(win, wincap) * 100, 0))",

  "fileNameTemplates": {
    "index": "index.json",
    "books": "books_{mode}.jsonl.zst",
    "booksUncompressed": "books_{mode}.json",
    "lookupRaw": "lookUpTable_{mode}.csv",
    "lookupOptimized": "lookUpTable_{mode}_0.csv",
    "lookupSegmented": "lookUpTableSegmented_{mode}.csv",
    "lookupIdToCriteria": "lookUpTableIdToCriteria_{mode}.csv",
    "forceRecord": "force_record_{mode}.json",
    "forceSummary": "force.json",
    "configBackend": "config.json",
    "configFrontend": "fe_config.json",
    "configMath": "math_config.json",
    "verification": "books_{mode}.verification.json",
    "tempBook": "books_{mode}_{thread}_{repeat}.jsonl.zst",
    "tempLookup": "lookUpTable_{mode}_{thread}_{repeat}",
    "tempForce": "force_{mode}_{thread}_{repeat}.json",
    "lookupRowFormat": "{id},{weight},{payoutMultiplier}",
    "segmentedRowFormat": "{id},{criteria},{baseGameWins},{freeGameWins}"
  },

  "frontend": {
    "stateMachineStates": ["rendering","idle","bet","autoBet","resumeBet"],
    "endRoundTiming": { "noWin": "never", "singleRoundWin": "afterBetRequestBeforeAnimations", "bonusWin": "afterAllAnimations" },
    "replayRule": "sequence() awaits each bookEventHandler in array order; never Promise.all",
    "buildCommand": "pnpm run build --filter=<game>",
    "buildOutputPrerendered": ".svelte-kit/output/prerendered/pages/index.html",
    "buildOutputClient": ".svelte-kit/output/client/",
    "buildFolderContents": ["index.html","_app/","assets/","favicon.svg","loader.gif","stake-engine-loader.gif"],
    "apps": ["cluster","lines","number-picker","price","scatter","ways"]
  },

  "rgsEndpoints": ["/wallet/authenticate","/wallet/balance","/wallet/play","/wallet/end-round",
                   "/bet/event","/bet/action","/session/start","/game/search"],

  "cliCommands": {
    "setup": "make setup",
    "run": "make run GAME=<game_id>",
    "runDirect": "python3 games/<game_id>/run.py",
    "test": "make test",
    "testAll": "make test_run",
    "clean": "make clean",
    "buildOptimizer": "cargo build --release",
    "runOptimizer": "cargo run --release",
    "decompress": "python3 utils/decompress_zstd.py",
    "formatBooks": "python3 utils/format_books_json.py <game_dir>",
    "hash": "python3 utils/get_file_hash.py",
    "swapLookups": "python3 utils/swap_lookups.py",
    "mergeLuts": "python3 utils/merge_luts/merge_lookups.py",
    "forceSearch": "python3 utils/search_tool/forcetool_example.py"
  },

  "awsUpload": { "envVars": ["ACCESS_KEY","SECRET_KEY","BUCKET_NAME"], "envFile": "uploads/.env", "bucketFolder": "<game_id>/" }
}
```

---

## GAPS

- **`round` object schema on `/wallet/play` and `/wallet/authenticate`.** The RGS docs page renders it as `{ ... }` and the linked `api-reference/openapi.json` on the Mintlify mirror serves the default Plant Store sample, not the real spec. I could not obtain field names for `betID`, `state`, `active`, `payout`, `payoutMultiplier`, or how `events` are nested inside `round`. Settled by: an authenticated pull of the real OpenAPI document from `engine.stake.com`, or a captured `/wallet/play` response from a live dev session.
- **Exact meaning and computation of `prob5k`, `prob10k`, `etl40b`, `etl10k`, `cvar`.** The numeric limits are certain; the definitions are my inference from the names. Settled by reading `utils/game_analytics/` and `get_lut_statistics()` line by line, or the `distribution_optimization.pdf` in `docs/math_docs/optimization_section/`.
- **Whether the 3-star volatility gate is advisory or blocking at ACP publish.** In the SDK it only calls `warnings.warn`. Whether the server-side publish step hard-rejects is unknown. Settled by attempting a publish with a mode that violates one limit.
- **The 90.0–96.70% RTP band.** Sourced from a secondary article paraphrasing the Stake Discord, not from official docs. The SDK only enforces `rtp < 1.0` (BetMode) and warns above 0.967. Settled by an official ACP requirements page or a rejection message.
- **Max-win ceiling enforced by the platform.** Samples use 5000x and 2000x; nothing in the SDK caps it. Whether the ACP imposes a hard ceiling (and at what x) is undetermined. Settled by publishing a mode with, say, 50,000x.
- **Ante-mode pricing convention.** `ANTEMAPPING` recognises `"ante"` and `"superAnte"` but no sample game ships one, so there is no reference `cost` value in the repo. My 1.20–1.25x figure is industry convention, not SDK-derived. Settled by an official ante example game or an ACP requirement doc.
- **`bet/action` request/response shape** and which games use it (stateful/multi-step games). Only the path is documented.
- **`booksToRounds` / `createMultiBookUtils` semantics for multi-way games** — the split-by-type mechanism is documented but no shipped app demonstrates it.
- **zstd compression level.** `zstd.ZstdCompressor()` is called with no arguments, so it is the python-zstandard default (level 3), but I did not verify the library default in 0.23.0 nor whether the RGS re-compresses.
- **Whether `fe_config.json` or `config_fe.json` is the name the ACP expects.** The source and docs disagree.
- **Per-file and total upload size limits** for both math and front-end bundles. Not stated anywhere I could reach. `aws_upload.py` has a `check_file_size(file)` function whose threshold I could not read.
- **`optimization_paramaters.py`** (sic) in `src/config/` — I did not read this file; it may contain additional defaults that override `ConstructParameters`.
- **`multiplier_strategy.py` `apply_mult()` methods** beyond `"symbol"` — the ways game uses multiplicative combination, implying at least one other strategy name I did not enumerate.
- **Timing/animation numbers.** The math SDK carries **zero** timing data — no ms, fps, easing, or stagger values exist anywhere in it. All spin choreography lives in the web-sdk's `constants-shared` (z-index, "time helpers", particle configs) and per-app Svelte components, which I did not read at source level. Settled by reading `packages/constants-shared/src/` and `apps/lines/src/components/` in the web-sdk repo.

---

## Sources

[1] https://stakeengine.github.io/math-sdk/
[2] https://github.com/StakeEngine/math-sdk
[3] https://stakeengine.github.io/math-sdk/math_docs/general_overview/
[4] https://stakeengine.github.io/math-sdk/math_docs/quickstart/
[5] https://stakeengine.github.io/math-sdk/math_docs/directory/
[6] https://stakeengine.github.io/math-sdk/rgs_docs/data_format/
[7] https://stakeengine.github.io/math-sdk/math_docs/overview_section/state_overview/
[8] https://stakeengine.github.io/math-sdk/math_docs/overview_section/game_struct/
[9] https://stakeengine.github.io/math-sdk/math_docs/overview_section/game_format/
[10] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/Makefile
[11] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/requirements.txt
[12] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/src/config/config.py
[13] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/src/config/betmode.py
[14] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/src/config/distributions.py
[15] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/src/config/constants.py
[16] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/src/config/output_filenames.py
[17] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/src/events/event_constants.py
[18] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/src/events/events.py
[19] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/src/state/state.py
[20] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/src/state/books.py
[21] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/src/state/run_sims.py
[22] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/src/state/state_conditions.py
[23] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/src/write_data/write_data.py
[24] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/src/write_data/write_configs.py
[25] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/src/wins/win_manager.py
[26] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/src/calculations/lines.py
[27] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/utils/rgs_verification.py
[28] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/utils/search_tool/forcetool_example.py
[29] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/utils/merge_luts/notes.md
[30] https://github.com/StakeEngine/math-sdk/tree/main/games/0_0_lines
[31] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/games/0_0_expwilds/game_config.py
[32] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/games/template/game_config.py
[33] https://github.com/StakeEngine/math-sdk/tree/main/optimization_program
[34] https://stakeengine.github.io/math-sdk/math_docs/optimization_section/optimization_algorithm/
[35] https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/force_info/
[36] https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/repeat_info/
[37] https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/configuration_section/betmode_dist/
[38] https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/configuration_section/config_overview/
[39] https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/events_info/
[40] https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/win_info/
[41] https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/syms_board_section/board_info/
[42] https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/syms_board_section/symbol_info/
[43] https://stakeengine.github.io/math-sdk/math_docs/source_section/file_info/
[44] https://stakeengine.github.io/math-sdk/math_docs/uploads_section/upload_info/
[45] https://stakeengine.github.io/math-sdk/rgs_docs/RGS/
[46] https://github.com/StakeEngine/web-sdk
[47] https://mintlify.wiki/StakeEngine/web-sdk/concepts/book-and-events
[48] https://mintlify.wiki/StakeEngine/web-sdk/packages/utils-book
[49] https://mintlify.wiki/StakeEngine/web-sdk/building-and-launching
[50] https://mintlify.wiki/StakeEngine/web-sdk/concepts/state-machine
[51] https://mintlify.wiki/StakeEngine/web-sdk/api/rgs-fetcher
[52] https://mintlify.wiki/StakeEngine/web-sdk/packages/overview
[53] https://mintlify.wiki/StakeEngine/web-sdk/quickstart
[54] https://mintlify.wiki/StakeEngine/math-sdk/quickstart
[55] https://mintlify.wiki/StakeEngine/math-sdk/concepts/game-format
[56] https://stakeengine.github.io/math-sdk/simple_example/simple_example/
[57] https://stakeengine.github.io/math-sdk/math_docs/source_section/executables_info/
[58] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/.github/workflows/tests.yml
[59] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/uploads/aws_upload.py
[60] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/src/config/paths.py
[61] https://stakeengine.github.io/math-sdk/fe_docs/steps/
[62] https://stakeengine.github.io/math-sdk/fe_docs/flowchart/
[63] https://stakeengine.github.io/math-sdk/fe_docs/file_struct/
[64] https://stakeengine.github.io/math-sdk/math_docs/sample_section/sample_games/
[65] https://stakeengine.github.io/math-sdk/math_docs/utils_section/utilities/
[66] https://usamediapulse.com/how-to-create-your-own-game-using-stake-engine/
