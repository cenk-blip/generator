# Stake Engine — The Distribution & Criteria Model

How the Stake Engine math SDK models game outcomes: books, events, distributions, criteria,
bet modes, lookup tables, and the optimiser that turns raw simulations into weighted
probability. Written for someone who wants to **express a target volatility profile** and have
a real platform's machinery hit it.

---

## 0. Version stamp — what was actually read

| | |
|---|---|
| Repo | `github.com/StakeEngine/math-sdk` (MIT) |
| Branch | `main` |
| **Tree/commit SHA** | **`e2f0db9cf04cb3b0202fa3747ce173a46ac0aa7f`** |
| Commit date | 2026-07-31 18:43:40 UTC |
| Commit message | "Merge pull request #110 from StakeEngine/prob-scale - scale absolute prob" |
| Read on | 2026-08-08 |

Every code block below is quoted from a `raw.githubusercontent.com/StakeEngine/math-sdk/main/<path>`
fetch on that date, with the path given. Where a transcription was made by an extraction pass
rather than a byte-for-byte copy, it is flagged `[TRANSCRIBED]` — treat identifier names as
reliable and whitespace as not.

**Files read for this document**

```
src/config/distributions.py          [VERBATIM]
src/config/betmode.py                [VERBATIM]
src/config/output_filenames.py       [VERBATIM]
src/config/optimization_paramaters.py [TRANSCRIBED]   (filename typo is upstream)
src/state/books.py                   [VERBATIM]
src/state/state.py                   [VERBATIM]
src/state/state_conditions.py        [TRANSCRIBED]
src/state/run_sims.py                [VERBATIM]
src/write_data/write_data.py         [VERBATIM]
src/events/event_constants.py        [VERBATIM]
src/events/events.py                 [TRANSCRIBED]
optimization_program/optimization_config.py [TRANSCRIBED]
optimization_program/run_script.py   [TRANSCRIBED]
games/0_0_lines/game_config.py       [VERBATIM]
games/0_0_lines/game_optimization.py [VERBATIM]
```

Companion documents in this reference set: `01-stake-engine-math-sdk.md` (whole-SDK reference),
`02-...web-sdk...`, `03-...rgs-api...`. This document supersedes §5, §7, §8 and §11.3 of doc 01
where they disagree — see §12 "Corrections to doc 01".

---

## 1. The model in one page

Stake Engine games are **fully pre-computed**. Nothing is randomised at play time except a
single weighted draw.

```
game_config.py                 you declare bet modes → distributions (criteria + quota + conditions)
        │
        ▼
run.py → create_books()        every sim id is pre-assigned a criteria label
        │                      the sim is re-rolled until it satisfies that criteria
        ▼
books_<mode>.jsonl.zst         one book per sim: id, payoutMultiplier, events[], criteria
lookUpTable_<mode>.csv         id, 1, payoutMultiplier      ← weight is literally 1 for every row
lookUpTableSegmented_<mode>.csv id, criteria, baseGameWins, freeGameWins
        │
        ▼
game_optimization.py           you declare per-criteria RTP / hit-rate / average-win targets
optimization_program (Rust)    solves for a weight vector over the sim ids
        │
        ▼
lookUpTable_<mode>_0.csv       id, weight, payoutMultiplier ← the shipped probability model
        │
        ▼
RGS at runtime                 draw U(0, Σweight) → binary search → sim id → serve that book
```

The two halves are cleanly separated and this is the single most important structural fact:

- **The simulator decides what outcomes are *possible*** and what they look like on screen.
- **The optimiser decides how *probable* each one is.**

You do not tune volatility by tuning reelstrips. You tune it by declaring an RTP/hit-rate
budget per criteria and letting the optimiser re-weight a fixed population of pre-simulated
rounds. Reelstrips only need to make the required outcomes *reachable*.

---

## 2. What a "book" is — the exact schema

### 2.1 The class

`src/state/books.py` — **entire file, verbatim**:

```python
"Handles independent simulation events and details."

from copy import deepcopy


class Book:
    "Stores simulation information."

    def __init__(self, book_id: int, criteria: str):
        "Initialize simulation book"
        self.id = book_id
        self.payout_multiplier = 0.0
        self.events = []
        self.criteria = criteria
        self.basegame_wins = 0.0
        self.freegame_wins = 0.0

    def add_event(self, event: dict):
        "Append event to book."
        self.events.append(deepcopy(event))

    def append_book_items(self, event_id: int, appended_info: dict):
        "Modify an existing book event at position 'event_id'"
        for k, v in appended_info.items():
            self.events[event_id][k] = v

    def to_json(self):
        "Return JSON-ready object."
        json_book = {
            "id": self.id,
            "payoutMultiplier": int(round(self.payout_multiplier * 100, 0)),
            "events": self.events,
            "criteria": self.criteria,
            "baseGameWins": self.basegame_wins,
            "freeGameWins": self.freegame_wins,
        }
        return json_book
```

### 2.2 Field by field

| Key | Type | Meaning | Units |
|---|---|---|---|
| `id` | int | simulation id; the join key to the lookup table | — |
| `payoutMultiplier` | int | round payout **×100**, i.e. hundredths of a bet | integer ×bet×100 |
| `events` | list[dict] | ordered event stream — the *entire* contract with the front end | — |
| `criteria` | str | the distribution label this sim was assigned | — |
| `baseGameWins` | float | base-game portion of the win, **not** ×100, rounded to 2dp on write | ×bet |
| `freeGameWins` | float | free-game portion, same units | ×bet |

Note the asymmetry: `payoutMultiplier` is an **integer scaled by 100**; `baseGameWins` /
`freeGameWins` are **floats in bet units**. That is not a typo in this document — it is how
`to_json()` is written. The ×100 integer form is what the RGS and lookup table use;
the float split fields exist for the optimiser's segmented LUT.

`payoutMultiplier` is the *only* number the RGS pays out on. Events are presentation.

### 2.3 How the payout is set and validated

`src/state/state.py::update_final_win` — verbatim:

```python
    def update_final_win(self) -> None:
        """Separate base and freegame wins, verify the sum of there are equal to the final simulation payout."""
        final = round(min(self.win_manager.running_bet_win, self.config.wincap), 2)
        basewin = round(min(self.win_manager.basegame_wins, self.config.wincap), 2)
        freewin = round(min(self.win_manager.freegame_wins, self.config.wincap), 2)

        self.final_win = final
        self.book.payout_multiplier = self.final_win
        self.book.basegame_wins = basewin
        self.book.freegame_wins = freewin

        assert min(
            round(self.win_manager.basegame_wins + self.win_manager.freegame_wins, 2),
            self.config.wincap,
        ) == round(
            min(self.win_manager.running_bet_win, self.config.wincap), 2
        ), "Base + Free game payout mismatch!"
        assert min(
            round(self.book.basegame_wins + self.book.freegame_wins, 2),
            self.config.wincap,
        ) == min(
            round(self.book.payout_multiplier, 2), round(self.config.wincap, 2)
        ), "Base + Free game payout mismatch!"
```

The wincap is applied as a hard `min()` at three places, and the base/free split is asserted to
reconcile to the total. **This is where the base/feature RTP split is physically measured.**

### 2.4 On disk

`src/write_data/write_data.py::write_json` — verbatim:

```python
def write_json(gamestate, filename: str, payout_ints=None):
    """Convert the list of dictionaries to a JSON-encoded string and compress it in chunks."""
    json_objects = [json.dumps(item) for item in gamestate.library.values()]
    combined_data = "\n".join(json_objects) + "\n"

    if filename.endswith(".zst"):
        compressor = zstd.ZstdCompressor()
        compressed_data = compressor.compress(combined_data.encode("UTF-8"))
        with open(filename, "wb") as f:
            f.write(compressed_data)
    else:
        with open(filename, "w", encoding="UTF-8") as f:
            if not (gamestate.config.output_regular_json):
                f.write(combined_data)
            else:
                j_regular = [item for item in gamestate.library.values()]
                f.write(json.dumps(j_regular))

    # Write payout sidecar if captured at imprint_wins
    if payout_ints is not None:
        sidecar_name = filename.rsplit(".", 2)[0] + ".payouts"
        with open(sidecar_name, "w", encoding="UTF-8") as f:
            for p in payout_ints:
                f.write(f"{p}\n")
```

So: **JSON Lines**, one book object per line, zstd-compressed as a single stream. The
`output_regular_json` flag switches to a single JSON array instead (development convenience —
do not ship it).

The `.payouts` sidecar is new (present at this commit) and feeds a verification file:

```python
        verification = {
            "payout_hash": payout_hash,
            "file_hash": file_hash,
            "num_entries": len(merged_payouts),
        }
        verification_path = os.path.join(gamestate.output_files.config_path, f"books_{betmode}.verification.json")
```
— `src/write_data/write_data.py::output_lookup_and_force_files`, verbatim. `payout_hash` is
`hashlib.md5(_pickle.dumps(merged_payouts)).hexdigest()`; `file_hash` is SHA-256 of the book file.

### 2.5 Where a book enters the library

`src/state/state.py::imprint_wins` — verbatim tail:

```python
        self.temp_wins = []
        self.library[self.sim + 1] = copy(self.book.to_json())
        self._payout_ints.append(self.library[self.sim + 1]["payoutMultiplier"])
        self.win_manager.update_end_round_wins()
```

The library is keyed `self.sim + 1`, while `book["id"]` is set from `self.book_id`. The lookup
table is written from `library[sim]["id"]`, i.e. from the book's own id field, not the dict key
— see §7.2. Confirm the exact `book_id` your game's `reset_book`/`game_override` assigns before
assuming ids are 1-based; the base class sets `self.book_id = self.sim` in `reset_book()`.

---

## 3. What an "event" is — the full vocabulary

### 3.1 The rule

An event is an immutable JSON object appended to `book["events"]`. It is the **only** channel
from math to front end. The SDK's own phrasing: anything not contained within or implied by the
events cannot be shown to the player.

Every event carries at minimum:

```python
"index": len(gamestate.book.events),   # position in the stream, 0-based
"type":  EventConstants.<NAME>.value,  # the discriminator
```

### 3.2 `EventConstants` — entire file, verbatim

`src/events/event_constants.py`:

```python
"""Single class containing all reuseable event `type` constants."""

from enum import Enum


class EventConstants(Enum):
    "Define all standard event 'type' keys."

    # Reveal events
    REVEAL = "reveal"

    # Win events
    WIN_DATA = "winInfo"
    FINAL_WIN = "finalWin"
    SET_WIN = "setWin"
    SET_TOTAL_WIN = "setTotalWin"
    WINCAP = "wincap"

    # Freespin events
    UPDATE_FS = "updateFreeSpin"
    FREESPINTRIGGER = "freeSpinTrigger"
    FREESPINRETRIGGER = "freeSpinRetrigger"
    FREE_SPIN_END = "freeSpinEnd"
    ENTER_BONUS = "enterBonus"

    # Tumble events
    TUMBLE_BOARD = "tumbleBoard"
    SET_TUMBLE_WIN = "setTumbleWin"
    UPDATE_TUMBLE_WIN = "updateTumbleWin"

    # Special symbol events
    UPDATE_GLOBAL_MULT = "updateGlobalMult"
```

**That is the complete built-in vocabulary: 15 event types.** Games add their own by writing
new emitter functions in `games/<id>/game_events.py`; nothing in the SDK restricts the `type`
string to this enum.

### 3.3 Every emitter and its payload

`src/events/events.py` [TRANSCRIBED — key names exact, formatting normalised].
Order is file order.

| # | Function | `type` | Payload keys beyond `index`/`type` |
|---|---|---|---|
| 1 | `json_ready_sym(...)` | — | helper, returns a symbol dict; emits nothing |
| 2 | `reveal_event(gamestate)` | `reveal` | `board`, `paddingPositions`, `gameType`, `anticipation` |
| 3 | `fs_trigger_event(gamestate, include_padding_index=True, basegame_trigger=None, freegame_trigger=None)` | `freeSpinTrigger` **or** `freeSpinRetrigger` | `totalFs`, `positions` |
| 4 | `set_win_event(gamestate, winlevel_key="standard")` | `setWin` | `amount`, `winLevel` |
| 5 | `set_total_event(gamestate)` | `setTotalWin` | `amount` |
| 6 | `set_tumble_event(gamestate)` | `setTumbleWin` | `amount` |
| 7 | `wincap_event(gamestate)` | `wincap` | `amount` |
| 8 | `win_info_event(gamestate, include_padding_index=True)` | `winInfo` | `totalWin`, `wins` |
| 9 | `update_tumble_win_event(gamestate)` | `updateTumbleWin` | `amount` |
| 10 | `update_freespin_event(gamestate)` | `updateFreeSpin` | `amount`, `total` |
| 11 | `freespin_end_event(gamestate, winlevel_key="endFeature")` | `freeSpinEnd` | `amount`, `winLevel` |
| 12 | `final_win_event(gamestate)` | `finalWin` | `amount` |
| 13 | `update_global_mult_event(gamestate)` | `updateGlobalMult` | `globalMult` |
| 14 | `tumble_board_event(gamestate)` | `tumbleBoard` | `newSymbols`, `explodingSymbols` |
| 15 | `enter_bonus_event(gamestate)` | `enterBonus` | `reason` |

Exact payload expressions [TRANSCRIBED]:

```python
# reveal_event
event = {
    "index": len(gamestate.book.events),
    "type": EventConstants.REVEAL.value,
    "board": board_client,
    "paddingPositions": gamestate.reel_positions,
    "gameType": gamestate.gametype,
    "anticipation": gamestate.anticipation,
}

# fs_trigger_event
event = {
    "index": len(gamestate.book.events),
    "type": EventConstants.FREESPINTRIGGER.value,   # or FREESPINRETRIGGER
    "totalFs": gamestate.tot_fs,
    "positions": scatter_positions,
}

# set_win_event
event = {
    "index": len(gamestate.book.events),
    "type": EventConstants.SET_WIN.value,
    "amount": int(min(round(gamestate.win_manager.spin_win * 100, 0), gamestate.config.wincap * 100)),
    "winLevel": gamestate.config.get_win_level(gamestate.win_manager.spin_win, winlevel_key),
}

# set_total_event
event = {
    "index": len(gamestate.book.events),
    "type": EventConstants.SET_TOTAL_WIN.value,
    "amount": int(round(min(gamestate.win_manager.running_bet_win, gamestate.config.wincap) * 100, 0)),
}

# set_tumble_event
event = {
    "index": len(gamestate.book.events),
    "type": EventConstants.SET_TUMBLE_WIN.value,
    "amount": int(round(min(gamestate.tumble_win, gamestate.config.wincap) * 100)),
}

# wincap_event
event = {
    "index": len(gamestate.book.events),
    "type": EventConstants.WINCAP.value,
    "amount": int(round(min(gamestate.win_manager.running_bet_win, gamestate.config.wincap) * 100, 0)),
}

# win_info_event
event = {
    "index": len(gamestate.book.events),
    "type": EventConstants.WIN_DATA.value,
    "totalWin": int(round(min(gamestate.win_data["totalWin"], gamestate.config.wincap) * 100, 0)),
    "wins": win_data_copy["wins"],
}

# update_tumble_win_event
event = {
    "index": len(gamestate.book.events),
    "type": EventConstants.UPDATE_TUMBLE_WIN.value,
    "amount": int(round(min(gamestate.win_manager.spin_win, gamestate.config.wincap) * 100, 0)),
}

# update_freespin_event
event = {
    "index": len(gamestate.book.events),
    "type": EventConstants.UPDATE_FS.value,
    "amount": int(gamestate.fs),
    "total": int(gamestate.tot_fs),
}

# freespin_end_event
event = {
    "index": len(gamestate.book.events),
    "type": EventConstants.FREE_SPIN_END.value,
    "amount": int(round(min(gamestate.win_manager.freegame_wins, gamestate.config.wincap) * 100, 0)),
    "winLevel": gamestate.config.get_win_level(gamestate.win_manager.freegame_wins, winlevel_key),
}

# final_win_event
event = {
    "index": len(gamestate.book.events),
    "type": EventConstants.FINAL_WIN.value,
    "amount": int(round(min(gamestate.final_win, gamestate.config.wincap) * 100, 0)),
}

# update_global_mult_event
event = {
    "index": len(gamestate.book.events),
    "type": EventConstants.UPDATE_GLOBAL_MULT.value,
    "globalMult": int(gamestate.global_multiplier),
}

# tumble_board_event
event = {
    "index": len(gamestate.book.events),
    "type": EventConstants.TUMBLE_BOARD.value,
    "newSymbols": new_symbols,
    "explodingSymbols": exploding,
}

# enter_bonus_event
event = {
    "index": len(gamestate.book.events),
    "type": EventConstants.ENTER_BONUS.value,
    "reason": gamestate.bonus_type,
}
```

**All money amounts in events are integers = ×bet ×100**, always clamped by `wincap`. Same
convention as `payoutMultiplier`. Consistent across every emitter.

### 3.4 The event-config sidecar

`src/write_data/write_data.py::write_library_events` — verbatim:

```python
def write_library_events(gamestate: object, library: list, gametype: str):
    """Write all unique events within a given mode - with one example application."""
    unique_event = []
    event_items = {}
    for event in library:
        for instance in event["events"]:
            lib_event = instance["type"]
            if lib_event not in unique_event:
                unique_event.append(lib_event)
                item_keys = instance.keys()
                dict_details = {key: instance[key] for key in item_keys if key != "index"}
                event_items[lib_event] = dict_details
    json_object = json.dumps(event_items, indent=4)
    with open(
        os.path.join(gamestate.output_files.config_path, f"event_config_{gametype}.json"),
        "w",
        encoding="UTF-8",
    ) as f:
        f.write(json_object)
```

This emits `library/configs/event_config_<mode>.json` — one worked example of every event type
the mode can produce. It is the de-facto interface document handed to the front-end developer.

---

## 4. What a "distribution" is

### 4.1 The class — entire file, verbatim

`src/config/distributions.py`:

```python
"""Set and verify simulation parameters."""

from typing import Union
import json


class Distribution:
    """Setup simulation conditions."""

    def __init__(
        self,
        criteria: str = None,
        quota: int = None,
        fixed_amt: int = None,
        win_criteria: Union[float, None] = None,
        conditions: dict = {},
        required_distribution_conditions: list = [
            "reel_weights",
        ],
        default_distribution_conditions: dict = {"force_wincap": False, "force_freegame": False},
    ):

        if fixed_amt is None:
            assert quota > 0, "non-zero quota value must be assigned"
        assert sum([quota is None, fixed_amt is None]) == 1, "must define either quota or fixed simulation amount"

        self._quota = quota
        self._criteria = criteria
        self._fixed_amt = fixed_amt
        self._required_distribution_conditions = required_distribution_conditions
        self._default_distribution_conditions = default_distribution_conditions
        self._win_criteria = win_criteria
        self.verify_and_set_conditions(conditions)

    def verify_and_set_conditions(self, conditions):
        """Enforce required conditions for distribution setup."""
        condition_keys = list(conditions.keys())
        for rk in self._required_distribution_conditions:
            assert rk in condition_keys, f"condition missing required key: {rk}\n condition_keys"

        for rk in list(self._default_distribution_conditions.keys()):
            if rk not in condition_keys:
                conditions[rk] = self._default_distribution_conditions[rk]

        self._conditions = conditions

    def get_criteria(self):
        """Return distribution criteria value."""
        return self._criteria

    def get_quota(self):
        """Return distribution simulation quota."""
        return self._quota

    def get_win_criteria(self):
        """Return criteria for simulation to pass."""
        return self._win_criteria

    def get_required_distribution_conditions(self):
        """Return what win conditions must be specified."""
        return self._required_distribution_conditions

    def get_fixed_amt(self):
        """Return fixed simulation amount for distribtuion"""
        return self._fixed_amt

    def __str__(self):
        return f"Criteria: {self._criteria}\nConditions: {json.dumps(self._conditions)}"
```

That is the whole class. It is a **declarative record**, not an algorithm: it carries a label,
a share of the simulation budget, an optional exact-payout gate, and a free-form condition bag.

### 4.2 What each field actually does

| Field | Consumed by | Effect |
|---|---|---|
| `criteria` | `run_sims.get_sim_splits`, `state.run_sims`, `Book.criteria`, optimiser `conditions` keys | the partition label. Must match an `opt_params[mode]["conditions"]` key exactly (asserted). |
| `quota` | `run_sims.get_sim_splits` | **fraction of the simulation budget** for this criteria — see §4.3. |
| `fixed_amt` | `run_sims.run_multi_process_sims` | absolute count of sims; switches the whole mode to a different allocation path. |
| `win_criteria` | `state.check_repeat` | if not `None`, the round's `final_win` must **equal it exactly**, else re-roll. |
| `conditions["reel_weights"]` | your `game_override` | **required key** (assert). `{gametype: {reelstrip_name: weight}}`. |
| `conditions["force_wincap"]` | your game logic | defaulted to `False`. The SDK does not itself act on it — you read it. |
| `conditions["force_freegame"]` | `state.check_repeat` | **the SDK does act on this one**: if `True` and the round did not trigger a free game, re-roll. |
| `conditions[<anything else>]` | your game logic via `get_current_distribution_conditions()` | free-form. |

The only *hard-wired* condition semantics in the base SDK are `force_freegame` (enforced in
`check_repeat`) and `reel_weights` (presence-asserted). Everything else — `scatter_triggers`,
`mult_values`, `force_wincap` — is a convention your game code must honour itself. This is the
single most common misreading of the framework.

Read at runtime with, from `src/state/state.py` verbatim:

```python
    def get_current_distribution_conditions(self) -> dict:
        """Return requirements for criteria setup/acceptance."""
        for d in self.get_betmode(self.betmode).get_distributions():
            if d._criteria == self.criteria:
                return d._conditions
        return RuntimeError("Could not locate betmode conditions")
```

### 4.3 `quota` is a fraction, not a weight

`src/state/run_sims.py::get_sim_splits` — verbatim:

```python
def get_sim_splits(gamestate: object, num_sims: int, betmode_name: str) -> Dict[str, int]:
    """Ensure assignment of criteria to all simulations numbers."""
    betmode_distributions = gamestate.get_betmode(betmode_name).get_distributions()
    num_sims_criteria = {d._criteria: max(int(num_sims * d._quota), 1) for d in betmode_distributions}
    total_sims = sum(num_sims_criteria.values())
    reduce_sims = total_sims > num_sims
    listedCriteria = [d._criteria for d in betmode_distributions]
    criteria_weights = [d._quota for d in betmode_distributions]
    random.seed(0)
    while sum(num_sims_criteria.values()) != num_sims:
        c = random.choices(listedCriteria, criteria_weights)[0]
        if reduce_sims and num_sims_criteria[c] > 1:
            num_sims_criteria[c] -= 1
        elif not reduce_sims:
            num_sims_criteria[c] += 1

    return num_sims_criteria
```

`int(num_sims * d._quota)` — the quota is multiplied directly by the total sim count. **Quotas
are intended to sum to 1.0.** In the shipped sample they sum to 1.001 (`0.001 + 0.1 + 0.4 +
0.5`) and the reconciliation loop trims the excess. If your quotas summed to, say, 4.0, the
loop would spend a long time decrementing back down to `num_sims` — it terminates, but the
proportions are then whatever the seeded weighted-random trimming produces, not what you wrote.
Write fractions that sum to ~1.0.

Minimum one sim per criteria (`max(..., 1)`), so a criteria can never be allocated zero.

`random.seed(0)` here makes the split deterministic across runs.

### 4.4 `fixed_amt` switches to a different allocator

If **any** distribution in a mode sets `fixed_amt`, `create_books` sets `set_sim_amount = True`
and the mode takes an entirely separate path. From `src/state/run_sims.py::create_books`,
verbatim:

```python
    for betmode_name in num_sim_args:
        sim_counter = 0
        for bm in config.bet_modes:
            if bm.get_name() == betmode_name:
                for d in bm.get_distributions():
                    if d.get_fixed_amt() is not None:
                        sim_counter += d.get_fixed_amt()
                # mode-level wincap override
                gamestate.config.wincap = bm.get_wincap()

        set_sim_amount = False
        if sim_counter > 0:
            set_sim_amount = True

        if num_sim_args[betmode_name] > 0:
            gamestate.betmode = betmode_name
            nsims = max(num_sim_args[betmode_name], sim_counter)
```

Note also: **`gamestate.config.wincap` is overwritten per bet mode** from `bm.get_wincap()`.
Per-mode max win is real and it changes the `min()` clamps in §2.3.

The `fixed_amt` allocator, verbatim from `run_multi_process_sims`:

```python
        for bm in gamestate.config.bet_modes:
            if bm.get_name() == betmode:
                dists = bm.get_distributions()
                criteria_assignment, simulation_seeds = [], []
                total_quota = 0.0
                # populate fixed amount first
                for d in dists:
                    dist_criteria = d.get_criteria()
                    if d.get_fixed_amt() is not None:
                        criteria_assignment.extend([str(dist_criteria) for _ in range(d.get_fixed_amt())])
                    else:
                        total_quota += d.get_quota()
                # populate remaining with quota
                if len(criteria_assignment) < num_sims:
                    quota_assignment = []
                    quota_probs = []
                    for d in dists:
                        dist_criteria = d.get_criteria()
                        if d.get_quota() is not None:
                            quota_assignment.append(dist_criteria)
                            quota_probs.append(d.get_quota())
                            ncriteria = math.floor(
                                max(1, (d.get_quota() / total_quota) * (num_sims - len(criteria_assignment)))
                            )
                            counter = 0
                            while (len(criteria_assignment) < num_sims) and (counter < ncriteria):
                                criteria_assignment.append(dist_criteria)
                                counter += 1
                    while len(criteria_assignment) < num_sims:
                        criteria_assignment.append(random.choices(quota_assignment, quota_probs, k=1)[0])

                    random.shuffle(criteria_assignment)
                break
```

In this path quotas *are* normalised (`d.get_quota() / total_quota`) over the remaining budget.
So the two paths genuinely differ: pure-quota mode treats quota as an absolute fraction of
`num_sims`; mixed fixed/quota mode treats it as a relative weight over the leftover. Know which
path you are on.

Seeds in the fixed path are criteria-offset, verbatim:

```python
def string_to_int(s: str) -> int:
    "Convert criteria name to large integer value"
    h = hashlib.sha256(s.encode()).hexdigest()
    return int(h[:12], 16)
```

```python
        unique_criteria = set(criteria_assignment)
        criteria_offset = {}
        criteria_counter = {}
        for c in unique_criteria:
            criteria_offset[c] = string_to_int(c)
            criteria_counter[c] = 0
        simulation_seeds = []
        for c in criteria_assignment:
            offset_val = criteria_offset[c] + criteria_counter[c]
            criteria_counter[c] += 1
            simulation_seeds.append(offset_val)
```

i.e. each criteria gets its own RNG stream, offset by `sha256(criteria)[:12]`. In the plain
quota path, seeds are simply `[i for i in range(len(sim_criteria))]`.

---

## 5. What "criteria" are and how they partition the outcome space

### 5.1 Criteria are assigned *before* the sim runs

`src/state/run_sims.py::assign_sim_criteria` — verbatim:

```python
def assign_sim_criteria(num_sims_criteria: Dict[str, int], sims: int) -> Dict[int, str]:
    """Assign criteria randomly to simulations based on quota defined in config."""
    sim_allocation = [criteria for criteria, count in num_sims_criteria.items() for _ in range(count)]
    random.shuffle(sim_allocation)
    return {i: sim_allocation[i] for i in range(min(sims, len(sim_allocation)))}
```

And in `run_multi_process_sims`, verbatim:

```python
    if not set_sim_amount:
        num_sims_criteria = get_sim_splits(gamestate, num_sims, betmode)
        sim_criteria = assign_sim_criteria(num_sims_criteria, num_sims)
        simulation_seeds = [i for i in range(len(sim_criteria))]
        criteria_assignment = list(sim_criteria.values())
```

Then in `src/state/state.py::run_sims`, verbatim:

```python
        for sim in range(
            thread_index * num_sims + (total_threads * num_sims) * repeat_count,
            (thread_index + 1) * num_sims + (total_threads * num_sims) * repeat_count,
        ):
            self.criteria = sim_to_criteria[sim]
            self.run_spin(sim, simulation_seeds[sim])
```

**Every simulation id is stamped with a criteria label before a single reel is spun.** This is
the inversion that makes the whole framework work: you do not simulate and then classify — you
declare the class, then force the simulation to produce a member of it.

### 5.2 The accept/reject loop

`src/state/state.py::check_repeat` — verbatim:

```python
    def check_repeat(self) -> None:
        """Checks if the spin failed a criteria constraint at any point."""
        if self.repeat is False:
            win_criteria = self.get_current_betmode_distributions().get_win_criteria()
            if win_criteria is not None and self.final_win != win_criteria:
                self.repeat = True

            if self.get_current_distribution_conditions()["force_freegame"] and not (self.triggered_freegame):
                self.repeat = True

        self.repeat_count += 1
        self.check_current_repeat_count()
```

Two built-in rejection rules:

1. `win_criteria is not None and final_win != win_criteria` → reject. Exact equality on a float.
   Used for the `"0"` criteria (`win_criteria=0.0`) and the `"wincap"` criteria
   (`win_criteria=mode_maxwins["base"]`).
2. `force_freegame and not triggered_freegame` → reject.

Your game code adds its own by setting `self.repeat = True` anywhere in the spin.

The loop is a **rejection sampler**, so cost scales as 1/P(criteria under the reelstrips). The
SDK warns you when it is going badly, verbatim:

```python
    def check_current_repeat_count(self, warn_after_count: int = 1000):
        """Alert user to high repeat count."""
        if self.repeat_count >= warn_after_count and (self.repeat_count % warn_after_count) == 0:
            warn(
                f"\nHigh repeat count:\n Current Count: {self.repeat_count} \n Criteria: {self.criteria} \n Simulation: {self.sim}"
            )
```

**Practical consequence:** this is why the sample game gives the `wincap` criteria its own
reelstrip. `wincap_condition` sets `"reel_weights": {..., freegame_type: {"FR0": 1, "WCAP": 5}}`
— a 5:1 bias toward a rigged reelstrip — plus a fat multiplier table. Without that, forcing a
5000× outcome by rejection sampling from the base strips would take astronomically many tries.

**The reelstrips exist to make each criteria cheap to hit, not to set its probability.** Its
probability comes from the optimiser.

### 5.3 The condition helpers your game logic uses

`src/state/state_conditions.py`, class `Conditions` [TRANSCRIBED]:

```python
def in_criteria(self, *args):
    """check is current criteria is within a given list"""
    for arg in args:
        if self.criteria == arg:
            return True
    return False

def in_mode(self, *args):
    """check if current bet-mode mates a given list"""
    for arg in args:
        if self.betmode == arg:
            return True
    return False

def is_wincap(self):
    """checks if current basegame + freegame wins are >= max-win"""
    if self.win_manager.running_bet_win >= self.config.wincap:
        return True
    return False

def is_in_gametype(self, *args):
    """check current gametype against possible list"""
    for arg in args:
        if self.gametype == arg:
            return True
    return False

def get_wincap_triggered(self) -> bool:
    """Break out of spin progress if max-win is triggered."""
    if self.wincap_triggered:
        return True
    return False
```

`self.in_criteria("wincap")` inside a spin is the idiom for "am I currently being asked to
manufacture a max win".

### 5.4 Criteria are persisted per sim id

`src/write_data/write_data.py::make_lookup_pay_split` — verbatim:

```python
def make_lookup_pay_split(gamestate: object, name: str):
    """Record win values from basegame and freegame types."""
    file = open(name, "w", encoding="UTF-8")
    sims = list(gamestate.library.keys())
    sims.sort()
    for sim in sims:
        file.write(
            str(gamestate.library[sim]["id"])
            + ","
            + str(gamestate.library[sim]["criteria"])
            + ","
            + str(round(gamestate.library[sim]["baseGameWins"], 2))
            + ","
            + str(round(gamestate.library[sim]["freeGameWins"], 2))
            + "\n"
        )
    file.close()
```

→ `lookUpTableSegmented_<mode>.csv`, schema **`id,criteria,baseGameWins,freeGameWins`**
(no header row). This is the file that lets the optimiser satisfy per-criteria RTP targets *and*
a base/feature split, because it knows for each sim which bucket it belongs to and how its win
divided between base and feature.

### 5.5 The force record — reverse index

`src/state/state.py::record` — verbatim docstring and body:

```python
    def record(self, description: dict) -> None:
        """
        Record functions must be used for distribution conditions.
        Freespin triggers are most commonly used, i.e {"kind": X, "symbol": "S", "gametype": "basegame"}
        It is recommended to otherwise record rare events with several keys in order to reduce the overall file-size containing many duplicate ids
        """
        dstr = {}
        for k, v in description.items():
            dstr[str(k)] = str(v)
        self.temp_wins.append(dstr)
        self.temp_wins.append(self.book_id)
```

Aggregated in `imprint_wins`, verbatim:

```python
    def imprint_wins(self) -> None:
        """Record all events to library if criteria conditions are satisfied."""
        for temp_win_index in range(int(len(self.temp_wins) / 2)):
            description = tuple(sorted(self.temp_wins[2 * temp_win_index].items()))
            book_id = self.temp_wins[2 * temp_win_index + 1]
            if description in self.recorded_events and (
                book_id not in self.recorded_events[description]["bookIds"]
            ):
                self.recorded_events[description]["timesTriggered"] += 1
                self.recorded_events[description]["bookIds"] += [book_id]
            elif description not in self.recorded_events:
                self.check_force_keys(description)
                self.recorded_events[description] = {
                    "timesTriggered": 1,
                    "bookIds": [book_id],
                }
```

Written as `force_record_<mode>.json`, each entry, verbatim from `write_data.py`:

```python
        force_dict = {
            "search": search_dict,
            "timesTriggered": force_results_dict[force_combination]["timesTriggered"],
            "bookIds": force_results_dict[force_combination]["bookIds"],
        }
```
where `search_dict` is a list of `{"name": str(key), "value": str(val)}`.

**This matters for §8**: the optimiser's `search_conditions` can be a *dict*, in which case it
becomes `force_search` and the Rust program looks up the matching sim ids in the force record.
That is how you say "the freegame RTP budget applies to the sims that contain a scatter
trigger" without having to encode it in the payout value.

---

## 6. Bet modes

### 6.1 The class — verbatim

`src/config/betmode.py`, head and constructor:

```python
class BetMode:
    """
    ##Sample BetMode Input Criteria##
    name="base",
    title="Base Game",
    description="Starting Game Mode",
    rtp=0.97,
    cost=1.0,
    auto_close_disabled=False,
    is_feature = False,
    is_enhanced_mode=False,
    is_buybonus=False,
    max_win=self.wincap,
    """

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
        self._name = name
        self._cost = cost
        self._wincap = max_win
        self._auto_close_disabled = auto_close_disabled
        self._is_feature = is_feature
        self._is_buybonus = is_buybonus
        self._distributions = distributions
        self.set_rtp(rtp)
        self.set_force_keys()
```

**Caution:** the docstring lists `title`, `description`, `is_enhanced_mode` — **those are not
constructor parameters at this commit.** The docstring is stale. The eight parameters in the
`__init__` signature are the whole API.

RTP guard, verbatim:

```python
    def set_rtp(self, rtp: float) -> None:
        """Set mode RTP."""
        if rtp >= 1.0:
            raise Warning(f"Return To Player is >=1.0!: {rtp}")
        self._rtp = rtp
```

(`raise Warning(...)` — it actually raises, it does not merely warn. RTP ≥ 1.0 is a hard stop.)

`auto_close_disabled` semantics, verbatim docstring:

```python
    def get_auto_close_disabled(self):
        """
        Auto close tells RGS if bet should be automatically closed (contacting the /endround API)
        if the payout multiplier is 0x. Calling /endround means the player will not be able to
        resume an interrupted bet.
        """
```

Distribution lookup, verbatim:

```python
    def get_distribution_conditions(self, targetCriteria: str) -> dict:
        """Returns conditions required fro distribution simulation to be accepted."""
        for d in self.get_distributions():
            if d._criteria == targetCriteria:
                return d._conditions
        return RuntimeError(f"target criteria: {targetCriteria} not found in betmode-distributions.")
```

### 6.2 Declaring base / bonus buy / ante

There is **no `is_ante` flag and no ante-specific machinery**. A bet mode is fully described by
`(name, cost, rtp, max_win, auto_close_disabled, is_feature, is_buybonus, distributions)`. The
three archetypes are just different values of `cost` / `is_buybonus` / distribution mix:

| Archetype | `cost` | `is_buybonus` | `is_feature` | distribution mix |
|---|---|---|---|---|
| **Base** | `1.0` | `False` | `True` in the sample | full set incl. `"0"` and `"basegame"` |
| **Ante / bet+** | e.g. `1.25`, `1.5`, `2.0` | `False` | `True` | same criteria, different `reel_weights` and a larger `freegame` quota |
| **Bonus buy** | e.g. `100.0` | `True` | `False` | **only** feature criteria — the sample's `bonus` mode has just `wincap` + `freegame` |

The sample game's `bonus` mode is the canonical bonus-buy shape: cost 100, no `"0"` criteria and
no `"basegame"` criteria at all, so every book in that mode necessarily contains a feature.

Cost is a **bet multiplier**: the player is debited `base_bet × cost`, and RTP is computed
against that. From `src/state/state.py::run_sims`, verbatim:

```python
        mode_cost = self.get_current_betmode().get_cost()

        print(
            "Thread " + str(thread_index),
            "finished with",
            round(self.win_manager.total_cumulative_wins / (num_sims * mode_cost), 3),
            "RTP.",
            f"[baseGame: {round(self.win_manager.cumulative_base_wins/(num_sims*mode_cost), 3)}, freeGame: {round(self.win_manager.cumulative_free_wins/(num_sims*mode_cost), 3)}]",
            flush=True,
        )
```

Note the printout already reports **base-game RTP and free-game RTP separately** — the split
you care about is a first-class measured quantity, not something you derive later.

`max_win` is per-mode and is pushed into `gamestate.config.wincap` at the start of that mode's
simulation run (see §4.4), and again in `run_sims`:

```python
        mode_max_win = None
        for bm in self.config.bet_modes:
            if bm._name.lower() == betmode.lower():
                mode_max_win = bm._wincap
        assert mode_max_win is not None

        self.win_manager = WinManager(self.config.basegame_type, self.config.freegame_type, mode_max_win)
```

---

## 7. Distributions → criteria → lookup table

### 7.1 What the simulator writes (weights are all 1)

`src/write_data/write_data.py::make_lookup_tables` — verbatim, and it is four lines that matter:

```python
def make_lookup_tables(gamestate: object, name: str):
    """Write lookup tables for all simulations."""
    file = open(name, "w", encoding="UTF-8")
    sims = list(gamestate.library.keys())
    sims.sort()
    for sim in sims:
        file.write("{},1,{}\n".format(gamestate.library[sim]["id"], gamestate.library[sim]["payoutMultiplier"]))
    file.close()
```

**The literal `1`.** The raw simulator output assigns every book weight 1 — i.e. uniform over
the *criteria-quota'd* population. That population is deliberately, wildly unrepresentative of
the intended game (40% zero-wins, 10% freegames, 0.1% max wins in the sample). The raw LUT is
not a playable model.

### 7.2 The three lookup files

From `src/config/output_filenames.py::assign_lookup_details`, verbatim:

```python
            self.lookups[mode.get_name()] = {
                "folder_dir": self.lookup_path,
                "names": {
                    "base_lookup": f"lookUpTable_{mode.get_name()}.csv",
                    "optimized_lookup": f"lookUpTable_{mode.get_name()}_0.csv",
                    "segmented_id": f"lookUpTableSegmented_{mode.get_name()}.csv",
                },
                "paths": {
                    "base_lookup": os.path.join(self.lookup_path, f"lookUpTable_{mode.get_name()}.csv"),
                    "optimized_lookup": os.path.join(self.publish_path, f"lookUpTable_{mode.get_name()}_0.csv"),
                    "segmented_id": os.path.join(self.lookup_path, f"lookUpTableSegmented_{mode.get_name()}.csv"),
                },
            }
```

| File | Location | Schema (no header) | Role |
|---|---|---|---|
| `lookUpTable_<mode>.csv` | `library/lookup_tables/` | `id,1,payoutMultiplier` | raw simulator output |
| `lookUpTableSegmented_<mode>.csv` | `library/lookup_tables/` | `id,criteria,baseGameWins,freeGameWins` | optimiser input: bucket + split per sim |
| `lookUpTable_<mode>_0.csv` | **`library/publish_files/`** | `id,weight,payoutMultiplier` | **the shipped probability model** |

Note the `_0` file lives in `publish_files/`, alongside `index.json` and the compressed books —
`publish_path` is aliased as `final_lookup_path`, `compressed_path` and `index_config_path` in
`setup_output_directories()`. Those are the RGS upload set.

The SDK seeds `_0` with a copy of the raw table so the pipeline runs end-to-end before you have
optimised anything. Verbatim:

```python
    # Write _0 file if it does not exist
    if not (os.path.exists(gamestate.output_files.get_optimized_lookup_name(betmode))):
        shutil.copy(
            gamestate.output_files.get_final_lookup_name(betmode),
            gamestate.output_files.get_optimized_lookup_name(betmode),
        )
```

**Trap:** it only copies *if the file does not exist*. A stale `_0` from a previous run survives
a re-simulation. Delete `publish_files/` between math changes.

### 7.3 The optimiser is a separate program

`optimization_program/run_script.py`, class `OptimizationExecution` [TRANSCRIBED]:

```python
@staticmethod
def run_opt_single_mode(game_config, mode, threads):
    """Create setup txt file for a single mode and run Rust executable binary."""
    os.chdir(PROJECT_PATH)
    filename = os.path.join(PATH_TO_GAMES, game_config.game_id, "library", "configs", "math_config.json")
    opt_config = OptimizationExecution.load_math_config(filename)

    opt_config = game_config.opt_params
    params = None
    for idx, obj in opt_config.items():
        if idx == mode:
            params = obj["parameters"]
    params["game_name"] = game_config.game_id
    params["path_to_games"] = "../games/"
    params["run_1000_batch"] = False
    params["bet_type"] = mode
    params["threads_for_fence_construction"] = threads
    params["threads_for_show_construction"] = threads

    assert params is not None, "Could not load optimization parameters."

    with open(SETUP_PATH, "w", encoding="UTF-8") as f:
        toml.dump(params, f)
    print(f"Running optimization for mode: {mode}")
    OptimizationExecution.run_rust_script()
```

```python
@staticmethod
def run_rust_script():
    """Run compiled binary and pip results to terminal."""
    cargo_bin_path = os.path.join(os.path.expanduser("~"), ".cargo", "bin")
    updated_path = cargo_bin_path + os.pathsep + os.environ.get("PATH", "")
    result = subprocess.run(
        ["cargo", "run", "--release"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        cwd=OPTIMIZATION_PATH,
        check=True,
        env={**os.environ, "PATH": updated_path},
    )
```

So the Python side writes `optimization_program/src/setup.toml` (the `parameters` block plus six
injected keys) and `library/configs/math_config.json` (the `conditions` + `scaling` +
`distribution_bias` blocks), then shells out to `cargo run --release`. The optimiser itself is
Rust: `optimization_program/src/{main.rs, setup.rs, exes.rs}`.

Note the dead line: `opt_config = OptimizationExecution.load_math_config(filename)` is
immediately overwritten by `opt_config = game_config.opt_params`. The in-memory config wins;
`math_config.json` is read by the Rust side, not by this function.

---

## 8. HOW TO EXPRESS A TARGET VOLATILITY PROFILE

### 8.1 The short answer

You express it in **`game_optimization.py`**, as an **RTP budget and a hit-rate budget over
named criteria**, plus a **shape modifier** per win-range. Concretely, four knobs:

| What you want to control | Where you say it | Mechanism |
|---|---|---|
| **RTP split across features** | `ConstructConditions(rtp=...)` per criteria | the per-criteria `rtp` values must sum exactly to the bet mode's RTP (hard assert) |
| **Hit rate** | `ConstructConditions(hr=...)` per criteria | `hr` is 1-in-N; `Σ 1/hr` over the specified fences **is** the hit rate. One fence leaves `hr` unset (or `"x"`) and absorbs the residual `1 - Σ 1/hr` |
| **Max win frequency** | `ConstructConditions(rtp=X, av_win=10000, search_conditions=10000)` | `hr = av_win / rtp / cost` → 1-in-N follows from the RTP you allocate to the wincap bucket |
| **Bucket shape / volatility** | `ConstructScaling`, `ConstructFenceBias`, `min_m2m`/`max_m2m` | reshapes the weight distribution *within* a fence, subject to the fence's fixed RTP and hit rate |

**Nothing in `game_config.py` sets the profile.** Distributions/quotas there decide only which
outcomes get *manufactured* and how many of each, i.e. how much resolution the optimiser has to
work with. Volatility is declared in the optimisation config and solved for in Rust.

### 8.2 The three identities the framework runs on

For a fence (criteria bucket) `f` in a bet mode of cost `c`:

```
P(f)      = 1 / hr_f                    probability of landing in that bucket, per round
rtp_f     = P(f) * av_win_f / c         that bucket's contribution to mode RTP
Σ rtp_f   = BetMode.rtp                 enforced by assert in verify_optimization_input
Σ P(f)    = 1                           enforced by the residual fence
```

Give any two of `rtp` / `av_win` / `hr` and the third is derived. From
`optimization_program/optimization_config.py::ConstructConditions.__init__` [TRANSCRIBED]:

```python
        if rtp is None or rtp == "x":
            assert all(
                [av_win is not None, hr is not None]
            ), "if RTP is not specified, hit-rate (hr) and average win amount (av_win) must be given. "
            rtp = round(av_win / hr, 5)
        none_count = sum([1 for x in [rtp, av_win, hr] if x is None])
        assert none_count <= 1, "Criteria RTP is ill defined."
```

and the Rust side completes the rest, `optimization_program/src/main.rs` [TRANSCRIBED]:

```rust
if hr_str != "x" && (hr > 0.0) & (rtp > 0.0) {
    avg_win = hr * rtp;
}
if hr_str != "x" && (hr > 0.0) & (avg_win > 0.0) {
    rtp = avg_win / hr;
}
if hr_str != "x" && hr < 0.0 && (rtp > 0.0) & (avg_win > 0.0) {
    hr = avg_win / rtp / bet_amount
}
if hr > 0.0 {
    *total_prob += 1.0 / hr;
}
```

### 8.3 Hit rate — the residual-fence mechanism

This is the part that is not obvious from the docs. After parsing every fence, a fix-up pass
runs, `optimization_program/src/main.rs` [TRANSCRIBED]:

```rust
for mut fence in &mut fences {
    if fence.hr == -1.0 {
        fence.hr = 1.0 / (1.0 - total_prob);
        fence.avg_win = fence.hr * fence.rtp;
    }
```

`hr == -1.0` is the sentinel for "no `hr` key was supplied" (`unwrap_or(String::from("-1"))`).
The explicit `hr="x"` takes the same branch.

So: **exactly one fence per bet mode must omit `hr`.** It receives probability `1 - Σ(1/hr)`
over all the others. In every shipped sample that fence is the zero-win bucket, which means:

```
hit rate = Σ over non-zero fences of (1 / hr_f)
```

You set the hit rate by *choosing the hit rates of the winning buckets* and letting the zero
bucket take what is left. There is no `hit_rate = 0.24` parameter.

**Worked from the shipped sample.** `games/0_0_lines/game_optimization.py`, `base` mode:

| Fence | declared | `hr` | `P = 1/hr` | `av_win` | `rtp` |
|---|---|---|---|---|---|
| `wincap` | `rtp=0.001, av_win=5000` | 5 000 000 | 0.0000002 | 5000 | 0.001 |
| `0` | `rtp=0, av_win=0` | **residual → 1.40987** | 0.709286 | 0 | 0 |
| `freegame` | `rtp=0.367, hr=200` | 200 | 0.005 | 73.40 | 0.367 |
| `basegame` | `rtp=0.599, hr=3.5` | 3.5 | 0.285714 | 2.0965 | 0.599 |
| | | | **Σ = 1.000000** | | **Σ = 0.967** |

`total_prob` from the three specified fences = 0.290714 → the `0` fence gets 0.709286.

**Therefore the sample game's hit rate is 29.07% (1 in 3.44)** — a number that appears nowhere
in the config. It is a consequence of `hr=3.5`, `hr=200`, and `hr=5e6`.

`bonus` mode uses the explicit form: `ConstructConditions(rtp=0.966, hr="x")` — the freegame
fence absorbs the residual, which for a bonus buy is ~100% (you always get the feature).

### 8.4 Max win at 1-in-N

Declare the wincap fence with the payout value as `search_conditions` and the RTP you are
willing to spend on it:

```python
"wincap": ConstructConditions(rtp=0.005, av_win=10000, search_conditions=10000).return_dict(),
```

`search_conditions` being a scalar becomes an exact payout match. From
`ConstructConditions.__init__` [TRANSCRIBED]:

```python
        search_range, force_search = (-1, -1), {}
        if isinstance(search_conditions, (float, int)):
            search_range = (search_conditions, search_conditions)
            force_search = {}
```

which `make_temp_math_config` turns into (verbatim from `src/write_data/write_configs.py`):

```python
                fence_info["identity_condition"]["win_range_start"] = fence_obj["search_range"][0]
                fence_info["identity_condition"]["win_range_end"] = fence_obj["search_range"][1]
                fence_info["identity_condition"]["opposite"] = False
```

The frequency is then **derived**: `hr = av_win / rtp / bet_amount = 10000 / 0.005 / 1 =
2 000 000`. To move to 1-in-500 000 you spend 4× the RTP: `rtp = 10000/500000 = 0.02`.

**The tradeoff is explicit and inescapable**: `rtp_wincap = max_win / N / cost`. There is no way
to make the max win more frequent without taking RTP from another bucket, because
`verify_optimization_input` asserts the total (verbatim, `optimization_program/optimization_config.py`
[TRANSCRIBED]):

```python
        bm_rtp = bm.get_rtp()
        param_rtp = 0.0
        param_conditions = opt_dict[mode_name]["conditions"].values()
        for p in param_conditions:
            param_rtp += p["rtp"]

        assert round(bm_rtp, 5) == round(param_rtp, 5), "Optimization RTP does not match betmode RTP."
```

Prerequisite: books with exactly that payout must exist in the simulated population, which is
what the `Distribution(criteria="wincap", win_criteria=10000, conditions=wincap_condition)`
in `game_config.py` is for (§5.2).

### 8.5 Base / feature RTP split — with a caveat

The split is expressed as the RTP allocation between the base-facing fence(s) and the
feature-facing fence(s):

```python
"basegame": ConstructConditions(rtp=0.22, hr=4.24713).return_dict(),
"freegame": ConstructConditions(rtp=0.735, hr=220, search_conditions={"symbol": "scatter"}).return_dict(),
"wincap":   ConstructConditions(rtp=0.005, av_win=10000, search_conditions=10000).return_dict(),
```

**Caveat, and it matters.** The optimiser partitions by *round*, not by *win component*. The
Rust program reads only `lookUpTable_{bet_type}.csv` (`id,1,payout`) and
`force_record_{bet_type}.json` — from `optimization_program/src/exes.rs` [TRANSCRIBED]:

```
load_force_options()  → {path_to_games}/{game_name}/library/forces/force_record_{bet_type}.json
load_config_data()    → {path_to_games}/{game_name}/library/configs/math_config.json
read_look_up_table()  → {path_to_games}/{game_name}/library/lookup_tables/lookUpTable_{bet_type}.csv
```

It does **not** read `lookUpTableSegmented_<mode>.csv`. So `rtp=0.735` on the `freegame` fence
means "73.5% of RTP comes from rounds that contained a scatter trigger", **not** "73.5% comes
from spins played inside the feature". A freegame round's base-game portion (the triggering
spin's own line win) is counted in the freegame fence.

The true base/feature split is measured separately, from `baseGameWins` / `freeGameWins` in the
segmented LUT and the per-thread printout in `src/state/state.py::run_sims` (§6.2). If you need
the split to be exact in the accounting sense, verify it post-hoc against the segmented LUT and
adjust the fence RTPs until the measured split lands where you want. Budget a couple of
iterations; there is no closed form.

### 8.6 Bucket shape and volatility

Three mechanisms, all operating *inside* a fence, i.e. without changing that fence's RTP or hit
rate:

**(a) `ConstructScaling` → `dresses`.** Multiplies the generated Gaussian weights over a win
range. From `optimization_config.py::ConstructScaling` [TRANSCRIBED], each entry must have
`criteria`, `scale_factor`, `win_range` (a `(min, max)` tuple), `probability`:

```python
        for scaling in all_scaling:
            for cond in ["criteria", "scale_factor", "win_range", "probability"]:
                assert cond in scaling.keys()
                if cond == "criteria":
                    assert isinstance(scaling[cond], str), "Enter string type for criteria condition"
                elif cond in ["scale_factor", "probability"]:
                    assert isinstance(scaling[cond], Union[float, int]), "Enter float/int type for value."
                    if cond == "probability" and scaling[cond] > 1:
                        warn("probabilities > 1 will have no effect on selection.")
                elif cond == "win_range":
                    assert isinstance(scaling[cond], tuple), "Enter tuple for range: (min, max)."
                    assert scaling[cond][0] <= scaling[cond][1]
```

Serialised as (verbatim, `write_configs.py`):

```python
                dress_info["fence"] = dress_obj["criteria"]
                dress_info["scale_factor"] = str(dress_obj["scale_factor"])
                dress_info["identity_condition_win_range"] = [dress_obj["win_range"][0], dress_obj["win_range"][1]]
                dress_info["prob"] = dress_obj["probability"]
```

`scale_factor > 1` fattens that win range, `< 1` thins it. `probability` is the chance the
dress is applied to any given candidate distribution. Sample `base` mode, verbatim:

```python
                "scaling": ConstructScaling(
                    [
                        {"criteria": "basegame", "scale_factor": 1.2, "win_range": (1, 2), "probability": 1.0},
                        {"criteria": "basegame", "scale_factor": 1.5, "win_range": (10, 20), "probability": 1.0},
                        {
                            "criteria": "freegame",
                            "scale_factor": 0.8,
                            "win_range": (1000, 2000),
                            "probability": 1.0,
                        },
                        {
                            "criteria": "freegame",
                            "scale_factor": 1.2,
                            "win_range": (3000, 4000),
                            "probability": 1.0,
                        },
                    ]
                ).return_dict(),
```

The SDK's own warning: significant biasing reduces the acceptance likelihood of candidate
distributions and should be applied cautiously.

**(b) `ConstructFenceBias` → `bias`.** [TRANSCRIBED]:

```python
    def __init__(
        self,
        applied_criteria: list[str],
        bias_ranges: list[tuple[float, float]],
        bias_weights: list[float],
    ):
        assert len(applied_criteria) == len(bias_ranges)
        assert len(bias_ranges) == len(bias_weights)
        assert all([len(x) == 2 for x in bias_ranges])
        assert all([x[0] <= x[1] for x in bias_ranges])

        bias_dict = []
        for idx, c in enumerate(applied_criteria):
            bias_dict.append({"criteria": c, "range": bias_ranges[idx], "prob": bias_weights[idx]})
```

Three parallel lists, one entry per criteria. Sample: `applied_criteria=["basegame"],
bias_ranges=[(2.0, 3.0)], bias_weights=[0.5]` — bias the base-game candidates toward the 2–3×
region with probability 0.5. `ConstructFenceBias` is optional; if absent, `write_configs`
substitutes `[{"criteria": "", "range": [0.0, 0.0], "prob": 0.0}]`.

**(c) `min_m2m` / `max_m2m` — the actual volatility dial.** From `ConstructParameters`
[TRANSCRIBED]:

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

`mean / median` of the win distribution is the volatility proxy. Candidate distributions whose
mean-to-median falls outside `[min_m2m, max_m2m]` are rejected. Sample uses `4`–`8` for both
modes. Low ratio ⇒ wins clustered near the mean (low volatility). High ratio ⇒ mean dragged up
by a thin tail (high volatility). **This is the single knob that says "make it spiky".**

### 8.7 What the optimiser is actually optimising

From `optimization_program/src/main.rs` [TRANSCRIBED]:

- A **fence** is a criteria bucket: books claimed by an `identity_condition`, held as
  `win_dist: HashMap<win_value, Vec<book_id>>`, with target `hr`, `rtp`, `avg_win`, plus its
  `dresses`, and a boolean `win_type` distinguishing fixed-payout fences from variable ones.
- A **pig** is a candidate weight distribution over the win axis — a Gaussian mixture with
  fields `amps`, `mus`, `stds`, `params`, `apply_parms`, `random_seeds`/`weights`.
- Weights are generated as
  `amps[norm_index] * (1.0 + 20000.0 * (1.0 / sqrt(stds * 2π)) * exp(-0.5 * ((wins - mus) / stds)²))`.
- `num_pigs_per_fence` candidates are generated per fence; complementary positive/negative-RTP
  pigs are "bred" to hit the fence's `avg_win`; `num_show_pigs` survivors are scored.

The objective function, [TRANSCRIBED]:

> Success rate calculated as proportion of trials where
> `(total_bank / (spin_count * bet_amount)) >= pmb_rtp`. Final score aggregates across test spin
> counts weighted by `test_spins_weights`.

**The score is the probability the player is at or above `pmb_rtp` after N spins**, averaged
over `test_spins` with `test_spins_weights`. With the sample's `pmb_rtp=1.0` and
`test_spins=[50, 100, 200] / weights=[0.3, 0.4, 0.3]`, the optimiser is maximising the chance a
base-game player breaks even over a 50–200 spin session. For the bonus mode the sample shortens
this to `[10, 20, 50]` weighted `[0.6, 0.2, 0.2]` — buy players are judged on much shorter runs.

This is a genuine design lever and it is easy to miss: **`test_spins` / `test_weights` /
`pmb_rtp` define what "good" means.** Lower `pmb_rtp` to 0.8 and you optimise for "player
doesn't get destroyed"; raise `test_spins` and you optimise for grinders.

Final weights, [TRANSCRIBED]:

```rust
value.weight = ((1.0 / fence.hr / (book_id_list.len() as f64))
    * (2_f64.powf(50.0) as f64)) as u64;
```

Total weight ≈ 2⁵⁰ = 1 125 899 906 842 624, and each fence's share is exactly `1/hr`. For
fixed-payout fences the mass is split evenly across the books; for variable-win fences the pig's
Gaussian mixture decides the split across distinct win values.

Outputs, [TRANSCRIBED] format strings:

```
{path_to_games}/{game_name}/library/optimization_files/{bet_type}_0_{pig_index + 1}.csv
{path_to_games}/{game_name}/library/publish_files/lookUpTable_{bet_type}_0.csv
```

with rows `entry.id, entry.weight, rounded_win` (win × 100, rounded).

### 8.8 Resolution: sim count limits shape fidelity

The optimiser can only place weight on payout values that **exist** in the simulated population.
A fence containing 500 distinct payout values gives the pig 500 atoms to shape; 20 distinct
values gives it 20. If your bucket shape looks blocky, the fix is more sims in that criteria
(raise its `quota`), not more scaling entries.

Corollary: `quota` in `game_config.py` is a **resolution budget per bucket**, not a probability.
The sample's `quota=0.001` for wincap with `1e4` sims yields ~10 max-win books — enough for a
fixed-payout fence (they are all identical anyway), nowhere near enough if you wanted shape in
the top range.

### 8.9 A concrete target spec, end to end

Target: **hit rate 24%, base/feature RTP split 22/74, 10 000× reachable at 1-in-2 000 000,
high-volatility bucket shape.**

Derivation:

```
BetMode.rtp                = 0.22 + 0.74            = 0.96
rtp_wincap                 = 10000 / 2_000_000 / 1  = 0.005   (taken from the feature budget)
rtp_freegame               = 0.74 - 0.005           = 0.735
rtp_basegame               = 0.22

P(wincap)                  = 1 / 2_000_000          = 0.0000005
P(freegame)  @ hr = 220    = 1 / 220                = 0.00454545
P(basegame)  = 0.24 - P(wincap) - P(freegame)       = 0.23545405
hr_basegame                = 1 / 0.23545405         = 4.24713
P(zero)      = 1 - 0.24                             = 0.76      (residual fence, hr → 1.31579)

av_win_basegame = 4.24713 * 0.22                    = 0.9344x
av_win_freegame = 220     * 0.735                   = 161.70x
```

Check: `0.0000005*10000 + 0.00454545*161.70 + 0.23545405*0.9344 = 0.005 + 0.735 + 0.22 = 0.96` ✓

Config:

```python
"conditions": {
    # ORDER MATTERS — exact-payout fences first, catch-all last.
    "wincap":   ConstructConditions(rtp=0.005, av_win=10000, search_conditions=10000).return_dict(),
    "0":        ConstructConditions(rtp=0.0,   av_win=0,     search_conditions=0).return_dict(),
    "freegame": ConstructConditions(rtp=0.735, hr=220, search_conditions={"symbol": "scatter"}).return_dict(),
    "basegame": ConstructConditions(rtp=0.22,  hr=4.24713).return_dict(),
},
"parameters": ConstructParameters(
    num_show=5000,
    num_per_fence=10000,
    min_m2m=8,            # raised from the sample's 4-8 → more volatile
    max_m2m=16,
    pmb_rtp=1.0,
    sim_trials=5000,
    test_spins=[50, 100, 200],
    test_weights=[0.3, 0.4, 0.3],
    score_type="rtp",
).return_dict(),
"scaling": ConstructScaling([
    {"criteria": "basegame", "scale_factor": 1.4, "win_range": (0.2, 1.0),   "probability": 1.0},
    {"criteria": "basegame", "scale_factor": 0.6, "win_range": (5, 20),      "probability": 1.0},
    {"criteria": "freegame", "scale_factor": 0.7, "win_range": (20, 100),    "probability": 1.0},
    {"criteria": "freegame", "scale_factor": 1.6, "win_range": (500, 2000),  "probability": 1.0},
]).return_dict(),
"distribution_bias": ConstructFenceBias(
    applied_criteria=["freegame"],
    bias_ranges=[(150.0, 400.0)],
    bias_weights=[0.4],
).return_dict(),
```

Reading that back in plain English: base game pays small and often (mean winning spin 0.93×,
weighted toward 0.2–1× and thinned in the 5–20× range); the feature is rare (1 in 220) and
enormous (mean 162×, fattened in the 500–2000× band); the 10 000× cap is a 1-in-2M lottery
costing 0.5% RTP; 76% of spins pay nothing.

**What you must also do in `game_config.py`** for any of this to be achievable: give each
criteria a `Distribution` with enough `quota` to produce that bucket's books, and reelstrip
weights that make each criteria cheap to hit by rejection sampling (§5.2). The optimiser cannot
create a 10 000× outcome that the simulator never produced.

---

## 9. Complete minimal worked example

The five files below are `games/0_0_lines/` from the SDK at commit `e2f0db9`. This is the
smallest complete game in the repo. Reels (`reels/BR0.csv`, `FR0.csv`, `FRWCAP.csv`) are data
files not reproduced here.

```
games/0_0_lines/
├── game_config.py        symbols, paytable, paylines, distributions, bet modes
├── gamestate.py          the spin loop
├── game_override.py      per-game hooks into the base state machine
├── game_optimization.py  the volatility declaration
├── run.py                the driver
└── reels/{BR0,FR0,FRWCAP}.csv
```

### 9.1 `game_config.py` — the distribution declaration

Verbatim tail of `games/0_0_lines/game_config.py` (the head — paytable and 20 paylines — is
reproduced in doc 01 §9.1):

```python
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
        # Reels
        reels = {"BR0": "BR0.csv", "FR0": "FR0.csv", "WCAP": "FRWCAP.csv"}
        self.reels = {}
        for r, f in reels.items():
            self.reels[r] = self.read_reels_csv(os.path.join(self.reels_path, f))

        self.padding_reels[self.basegame_type] = self.reels["BR0"]
        self.padding_reels[self.freegame_type] = self.reels["FR0"]
        self.padding_symbol_values = {"W": {"multiplier": {2: 100, 3: 50, 4: 50, 5: 30, 10: 30, 20: 20, 50: 5}}}

        freegame_condition = {
            "reel_weights": {
                self.basegame_type: {"BR0": 1},
                self.freegame_type: {"FR0": 1},
            },
            "scatter_triggers": {3: 50, 4: 20, 5: 5},
            "mult_values": {
                self.basegame_type: {1: 1},
                self.freegame_type: {
                    2: 60,
                    3: 80,
                    4: 50,
                    5: 20,
                    10: 15,
                    20: 10,
                    50: 5,
                },
            },
            "force_wincap": False,
            "force_freegame": True,
        }

        basegame_condition = {
            "reel_weights": {self.basegame_type: {"BR0": 1}},
            "mult_values": {self.basegame_type: {1: 1}},
            "force_wincap": False,
            "force_freegame": False,
        }

        wincap_condition = {
            "reel_weights": {
                self.basegame_type: {"BR0": 1},
                self.freegame_type: {"FR0": 1, "WCAP": 5},
            },
            "mult_values": {
                self.basegame_type: {1: 1},
                self.freegame_type: {2: 10, 3: 20, 4: 50, 5: 60, 10: 100, 20: 90, 50: 50},
            },
            "scatter_triggers": {4: 1, 5: 2},
            "force_wincap": True,
            "force_freegame": True,
        }

        zerowin_condition = {
            "reel_weights": {self.basegame_type: {"BR0": 1}},
            "mult_values": {
                self.basegame_type: {1: 1},
                self.freegame_type: {2: 100, 3: 80, 4: 50, 5: 20, 10: 10, 20: 5, 50: 1},
            },
            "force_wincap": False,
            "force_freegame": False,
        }

        mode_maxwins = {"base": 5000, "bonus": 5000}
        # Contains all game-logic simulation conditions
        self.bet_modes = [
            BetMode(
                name="base",
                cost=1.0,
                rtp=self.rtp,
                max_win=mode_maxwins["base"],
                auto_close_disabled=False,
                is_feature=True,
                is_buybonus=False,
                distributions=[
                    Distribution(
                        criteria="wincap",
                        quota=0.001,
                        win_criteria=mode_maxwins["base"],
                        conditions=wincap_condition,
                    ),
                    Distribution(criteria="freegame", quota=0.1, conditions=freegame_condition),
                    Distribution(criteria="0", quota=0.4, win_criteria=0.0, conditions=zerowin_condition),
                    Distribution(criteria="basegame", quota=0.5, conditions=basegame_condition),
                ],
            ),
            BetMode(
                name="bonus",
                cost=100.0,
                rtp=self.rtp,
                max_win=mode_maxwins["bonus"],
                auto_close_disabled=False,
                is_feature=False,
                is_buybonus=True,
                distributions=[
                    Distribution(
                        criteria="wincap",
                        quota=0.001,
                        win_criteria=mode_maxwins["bonus"],
                        conditions=wincap_condition,
                    ),
                    Distribution(criteria="freegame", quota=0.1, conditions=freegame_condition),
                ],
            ),
        ]
```

*(One transcription caveat: the `padding_symbol_values` line above reads
`{2: 100, 3: 50, 4: 50, 5: 50, ...}` in one fetch and `5: 30` in another. Check that one value
against source before copying — it is a cosmetic weight, not structural.)*

Note the head of the same file, verbatim, for the fields the optimiser cross-checks:

```python
        self.game_id = "0_0_lines"
        self.provider_number = 0
        self.working_name = "Sample Lines Game"
        self.wincap = 5000.0
        self.win_type = "lines"
        self.rtp = 0.9670
        self.construct_paths()

        # Game Dimensions
        self.num_reels = 5
        self.num_rows = [3] * self.num_reels
```

Observations worth internalising:

- The **`bonus` mode reuses the same condition dicts** as `base`. Only the distribution *list*
  differs — no `"0"`, no `"basegame"`. That is the entire bonus-buy implementation.
- `wincap_condition` is the only one that touches the `"WCAP"` reelstrip, at weight 5 vs
  `"FR0"` at 1, and it carries a top-heavy `mult_values` table. That exists purely to make
  rejection sampling for a 5000× round terminate (§5.2).
- `zerowin_condition` carries a `mult_values` entry for `freegame_type` even though
  `force_freegame` is `False` — harmless, but it shows these dicts are just free-form bags.
- Base-mode quotas: `0.001 + 0.1 + 0.4 + 0.5 = 1.001`. Bonus-mode quotas: `0.001 + 0.1 = 0.101`
  — **these do not sum to 1**, so the reconciliation loop in `get_sim_splits` (§4.3) does most
  of the allocation work for the bonus mode. Effective ratio ends up ≈ 1:100 wincap:freegame.

### 9.2 `gamestate.py` — the whole file

`games/0_0_lines/gamestate.py`:

```python
from game_override import GameStateOverride


class GameState(GameStateOverride):
    """Handles game logic and events for a single simulation number/game-round."""

    def run_spin(self, sim, simulation_seed=None):
        self.reset_seed(sim)
        self.repeat = True
        while self.repeat:
            self.reset_book()
            self.draw_board()

            # Evaluate wins, update wallet, transmit events
            self.evaluate_lines_board()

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

`while self.repeat: ... self.check_repeat()` — that is the rejection sampler. `imprint_wins()`
only runs once a round has satisfied its criteria.

### 9.3 `game_override.py` — the whole file

`games/0_0_lines/game_override.py`:

```python
from game_executables import GameExecutables
from src.calculations.statistics import get_random_outcome


class GameStateOverride(GameExecutables):
    """
    This class is is used to override or extend universal state.py functions.
    e.g: A specific game may have custom book properties to reset
    """

    def reset_book(self):
        super().reset_book()

    def assign_special_sym_function(self):
        self.special_symbol_functions = {
            "W": [self.assign_mult_property],
        }

    def assign_mult_property(self, symbol) -> dict:
        """Assign multiplier value to Wild symbol in freegame."""
        multiplier_value = 1
        if self.gametype == self.config.freegame_type:
            multiplier_value = get_random_outcome(
                self.get_current_distribution_conditions()["mult_values"][self.gametype]
            )
        symbol.assign_attribute({"multiplier": multiplier_value})

    def check_repeat(self):
        super().check_repeat()
        if self.repeat is False:
            win_criteria = self.get_current_betmode_distributions().get_win_criteria()
            if win_criteria is not None and self.final_win != win_criteria:
                self.repeat = True
                return
            if win_criteria is None and self.final_win == 0:
                self.repeat = True
                return
```

**This is the file that completes the partition.** The base class only rejects on
`win_criteria` mismatch and `force_freegame`. The override adds:

```python
            if win_criteria is None and self.final_win == 0:
                self.repeat = True
```

— *any criteria that did not explicitly ask for a zero win must produce a non-zero win*. So
`basegame` and `freegame` books are guaranteed winners, and the `"0"` criteria (with
`win_criteria=0.0`) owns every zero-payout book. That is what makes the `"0"` fence a clean
residual bucket in §8.3.

`assign_mult_property` shows the free-form condition read: `mult_values` is not an SDK concept,
it is a key this game puts into `conditions` and reads back via
`get_current_distribution_conditions()`.

### 9.4 `game_optimization.py` — the whole file, verbatim

```python
"""Set conditions/parameters for optimization program program"""

from optimization_program.optimization_config import (
    ConstructScaling,
    ConstructParameters,
    ConstructConditions,
    ConstructFenceBias,
    verify_optimization_input,
)


class OptimizationSetup:
    """"""

    def __init__(self, game_config):
        self.game_config = game_config
        wincaps = {}
        for bm in game_config.bet_modes:
            wincaps[bm.get_name()] = bm.get_wincap()

        self.game_config.opt_params = {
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
                        {
                            "criteria": "freegame",
                            "scale_factor": 0.8,
                            "win_range": (1000, 2000),
                            "probability": 1.0,
                        },
                        {
                            "criteria": "freegame",
                            "scale_factor": 1.2,
                            "win_range": (3000, 4000),
                            "probability": 1.0,
                        },
                    ]
                ).return_dict(),
                "parameters": ConstructParameters(
                    num_show=5000,
                    num_per_fence=10000,
                    min_m2m=4,
                    max_m2m=8,
                    pmb_rtp=1.0,
                    sim_trials=5000,
                    test_spins=[50, 100, 200],
                    test_weights=[0.3, 0.4, 0.3],
                    score_type="rtp",
                ).return_dict(),
                "distribution_bias": ConstructFenceBias(
                    applied_criteria=["basegame"],
                    bias_ranges=[(2.0, 3.0)],
                    bias_weights=[0.5],
                ).return_dict(),
            },
            "bonus": {
                "conditions": {
                    "wincap": ConstructConditions(
                        rtp=0.001, av_win=wincaps["bonus"], search_conditions=wincaps["bonus"]
                    ).return_dict(),
                    "freegame": ConstructConditions(rtp=0.966, hr="x").return_dict(),
                },
                "scaling": ConstructScaling(
                    [
                        {
                            "criteria": "freegame",
                            "scale_factor": 1.2,
                            "win_range": (1, 20),
                            "probability": 1.0,
                        },
                        {
                            "criteria": "freegame",
                            "scale_factor": 0.5,
                            "win_range": (20, 50),
                            "probability": 1.0,
                        },
                        {
                            "criteria": "freegame",
                            "scale_factor": 1.8,
                            "win_range": (50, 100),
                            "probability": 1.0,
                        },
                        {
                            "criteria": "freegame",
                            "scale_factor": 0.8,
                            "win_range": (1000, 2000),
                            "probability": 1.0,
                        },
                        {
                            "criteria": "freegame",
                            "scale_factor": 1.2,
                            "win_range": (3000, 4000),
                            "probability": 1.0,
                        },
                    ]
                ).return_dict(),
                "parameters": ConstructParameters(
                    num_show=5000,
                    num_per_fence=10000,
                    min_m2m=4,
                    max_m2m=8,
                    pmb_rtp=1.0,
                    sim_trials=5000,
                    test_spins=[10, 20, 50],
                    test_weights=[0.6, 0.2, 0.2],
                    score_type="rtp",
                ).return_dict(),
                "distribution_bias": ConstructFenceBias(
                    applied_criteria=["freegame"],
                    bias_ranges=[(200.0, 350.0)],
                    bias_weights=[0.3],
                ).return_dict(),
            },
        }

        verify_optimization_input(self.game_config, self.game_config.opt_params)
```

The sibling `games/0_0_scatter/game_optimization.py` is near-identical with `rtp=0.376` /
`rtp=0.59` for freegame/basegame, `bias_ranges=[(3.0, 5.0)]` in base, and
`bias_ranges=[(90.0, 150.0)], bias_weights=[0.1]` in bonus — useful as a second data point on
what a shipped configuration looks like.

### 9.5 `run.py` — the whole file

`games/0_0_lines/run.py`:

```python
"""Main file for generating results for sample lines-pay game."""

from gamestate import GameState
from game_config import GameConfig
from game_optimization import OptimizationSetup
from optimization_program.run_script import OptimizationExecution
from utils.game_analytics.run_analysis import create_stat_sheet
from utils.rgs_verification import execute_all_tests
from src.state.run_sims import create_books
from src.write_data.write_configs import generate_configs

if __name__ == "__main__":

    num_threads = 10
    rust_threads = 20
    batching_size = 5000
    compression = True
    profiling = False

    num_sim_args = {
        "base": int(1e4),
        "bonus": int(1e4),
    }

    run_conditions = {
        "run_sims": True,
        "run_optimization": True,
        "run_analysis": True,
        "run_format_checks": True,
    }
    target_modes = list(num_sim_args.keys())

    config = GameConfig()
    gamestate = GameState(config)
    if run_conditions["run_optimization"] or run_conditions["run_analysis"]:
        optimization_setup_class = OptimizationSetup(config)

    if run_conditions["run_sims"]:
        create_books(
            gamestate,
            config,
            num_sim_args,
            batching_size,
            num_threads,
            compression,
            profiling,
        )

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

Note `generate_configs(gamestate)` is called **twice** — once after simulation (to write
`math_config.json` for the Rust program) and again after optimisation (to pick up the new
weights into `index.json`). Also note `custom_keys = [{"symbol": "scatter"}]` — that must match
the `search_conditions` dict used for the freegame fence, or the analytics sheet reports on a
different population than the optimiser targeted.

`num_sim_args` at `1e4` is a smoke-test size. Production runs are 1e6–1e8; `create_books`
asserts `ns % (threads * batch_size) == 0` once `ns > batch_size²`.

### 9.6 The generated `math_config.json`

For completeness, the structure `write_configs.make_temp_math_config` produces — this is the
file the Rust optimiser reads (verbatim source in §7.3 discussion):

```json
{
    "game_id": "0_0_lines",
    "bet_modes": [
        {"bet_mode": "base", "cost": 1.0, "rtp": 0.967, "max_win": 5000}
    ],
    "fences": [
        {"bet_mode": "base", "fences": [
            {"name": "wincap",
             "avg_win": "5000", "rtp": "0.001",
             "identity_condition": {"search": [], "win_range_start": 5000, "win_range_end": 5000, "opposite": false}},
            {"name": "0",
             "avg_win": "0", "rtp": "0",
             "identity_condition": {"search": [], "win_range_start": 0, "win_range_end": 0, "opposite": false}},
            {"name": "freegame",
             "hr": "200", "rtp": "0.367",
             "identity_condition": {"search": [{"name": "symbol", "value": "scatter"}],
                                    "win_range_start": -1, "win_range_end": -1, "opposite": false}},
            {"name": "basegame",
             "hr": "3.5", "rtp": "0.599",
             "identity_condition": {"search": [], "win_range_start": -1, "win_range_end": -1, "opposite": false}}
        ]}
    ],
    "dresses": [
        {"bet_mode": "base", "dresses": [
            {"fence": "basegame", "scale_factor": "1.2", "identity_condition_win_range": [1, 2], "prob": 1.0}
        ]}
    ],
    "bias": [
        {"bet_mode": "base", "bias": [{"criteria": "basegame", "range": [2.0, 3.0], "prob": 0.5}]}
    ]
}
```

*(Structure and key names are from the verbatim `make_temp_math_config` source; the values are
filled in from the sample game. Treat the layout as reliable and the exact JSON formatting as
illustrative — `avg_win`, `hr`, `rtp` are written as **strings**, and each is omitted entirely
when `None`, which is exactly how the `-1` sentinel arises on the Rust side.)*

Note `basegame` has no `search` and `win_range (-1, -1)` — it is the catch-all, which is why it
must be **last** in the `conditions` dict.

---

## 10. Running it

```
make run GAME=0_0_lines          # or: python games/0_0_lines/run.py
cd optimization_program && cargo build --release   # first time / after editing main.rs
```

Pipeline order and the artefacts each stage produces:

| Stage | Produces |
|---|---|
| `create_books(...)` | `books_<mode>.jsonl.zst`, `lookUpTable_<mode>.csv`, `lookUpTableSegmented_<mode>.csv`, `force_record_<mode>.json`, `force.json`, `event_config_<mode>.json`, `books_<mode>.verification.json` |
| `generate_configs(gamestate)` | `math_config.json`, `config.json`, `config_fe_<game_id>.json`, `index.json` |
| `OptimizationExecution().run_all_modes(...)` | `src/setup.toml`, then `optimization_files/<mode>_0_<n>.csv` and **`publish_files/lookUpTable_<mode>_0.csv`** |
| `generate_configs(gamestate)` (2nd) | `index.json` refreshed with the optimised weights |
| `create_stat_sheet(...)` | PAR-sheet analytics |
| `execute_all_tests(config)` | pre-upload format checks |

Upload set is `library/publish_files/`: `index.json`, `books_<mode>.jsonl.zst`,
`lookUpTable_<mode>_0.csv`.

`index.json` structure, from `write_configs.make_index_config` [TRANSCRIBED] — top-level
`"modes"`, each entry carrying `"name"`, `"cost"`, `"events"`, `"weights"`.

---

## 11. Traps

1. **`lookUpTable_<mode>_0.csv` is only seeded if absent.** `shutil.copy` is guarded by
   `if not os.path.exists(...)`. A stale optimised table from a previous math version survives
   re-simulation silently. Delete `library/publish_files/` between math changes.
2. **Exactly one fence per mode may omit `hr`.** Two fences with `hr` unset both receive
   `1/(1 - total_prob)`, so probabilities will not sum to 1.
3. **Condition key order is significant.** Fences claim books sequentially and claimed ids are
   removed from the pool (`lookup_table.remove(&key)`). Exact-payout and force-search fences
   must precede the `(-1,-1)`/empty-search catch-all.
4. **`Distribution` quota semantics differ between the two allocation paths** (§4.3/§4.4).
   Pure-quota: fraction of `num_sims`. Mixed with any `fixed_amt`: relative weight over the
   remainder. Do not mix unless you mean to.
5. **`BetMode`'s docstring lies** — `title`, `description`, `is_enhanced_mode` are not
   parameters at this commit.
6. **`set_rtp` raises, it does not warn.** `rtp >= 1.0` is fatal.
7. **`raise Warning` on RTP and the `verify_optimization_input` assert both fire at import
   time**, before any simulation — cheap feedback, use it.
8. **`av_win` derived for a residual fence may omit the bet cost.** The fix-up line reads
   `fence.avg_win = fence.hr * fence.rtp` with no `bet_amount`, while the inverse derivation
   uses `hr = avg_win / rtp / bet_amount`. For `cost=1.0` modes this is identical; for a
   `cost=100` bonus-buy mode using `hr="x"` the derived `av_win` looks 100× too small. Specify
   `av_win` explicitly on high-cost modes rather than relying on the derivation. *(Flagged from
   a transcription — verify against source before relying on it.)*
9. **The optimiser cannot read the base/feature split.** It sees payouts and force records only
   (§8.5). Verify the split post-hoc against `lookUpTableSegmented_<mode>.csv`.
10. **`custom_keys` in `run.py` must match the freegame fence's `search_conditions`**, or the
    analytics sheet describes a different population than the one you optimised.
11. **`src/config/optimization_paramaters.py::OptimizationParameters` is a parallel, richer
    implementation of `ConstructConditions`** (it takes `bet_cost` and derives all three
    quantities). No shipped game imports it. Do not confuse the two — games use
    `optimization_program/optimization_config.py::ConstructConditions`.

---

## 12. Corrections to doc 01

| Doc 01 says | Correct at `e2f0db9` |
|---|---|
| §5 book is "id + ordered event list + payout multiplier" | Book also carries `criteria`, `baseGameWins`, `freeGameWins` |
| §8 `quota` is a "*relative* share of sims, normalised across all distributions" | Only true in the `fixed_amt` path. In the default path `quota` is multiplied directly by `num_sims` and is intended as an absolute fraction summing to 1.0 |
| §8 lists `conditions["force_wincap"]` alongside `force_freegame` | Only `force_freegame` is enforced by the SDK (`check_repeat`). `force_wincap` is a convention your game code must honour |
| §15.2 lookup table CSV | There are **three** lookup files, not one: raw, segmented (`id,criteria,baseGameWins,freeGameWins`), and optimised. The optimiser reads the raw one + force record, **not** the segmented one |
| — (not covered) | `books_<mode>.verification.json` and the `.payouts` sidecar exist at this commit |
| §16 optimisation | The objective is P(player bankroll ≥ `pmb_rtp` after N spins), aggregated over `test_spins` with `test_spins_weights`. Volatility is bounded by `min/max_mean_to_median`. Final weights are `(1/hr / n_books) * 2^50` |

---

## BUILD PARAMETERS

```json
{
  "source": {
    "repo": "https://github.com/StakeEngine/math-sdk",
    "commit": "e2f0db9cf04cb3b0202fa3747ce173a46ac0aa7f",
    "commit_date": "2026-07-31",
    "license": "MIT",
    "read_date": "2026-08-08"
  },
  "book_schema": {
    "id": "int",
    "payoutMultiplier": "int, = round(payout_x_bet * 100)",
    "events": "list[dict]",
    "criteria": "str",
    "baseGameWins": "float, x bet, 2dp",
    "freeGameWins": "float, x bet, 2dp"
  },
  "event_types": [
    "reveal", "winInfo", "finalWin", "setWin", "setTotalWin", "wincap",
    "updateFreeSpin", "freeSpinTrigger", "freeSpinRetrigger", "freeSpinEnd",
    "enterBonus", "tumbleBoard", "setTumbleWin", "updateTumbleWin",
    "updateGlobalMult"
  ],
  "event_common_keys": ["index", "type"],
  "event_money_units": "integer, x bet x 100, clamped to wincap",
  "distribution_api": {
    "class": "src/config/distributions.py::Distribution",
    "args": {
      "criteria": "str, partition label; must equal an opt_params conditions key",
      "quota": "float fraction of num_sims; quotas should sum to ~1.0",
      "fixed_amt": "int, mutually exclusive with quota",
      "win_criteria": "float or None; exact final_win required, else re-roll",
      "conditions": "dict; 'reel_weights' required",
      "required_distribution_conditions": ["reel_weights"],
      "default_distribution_conditions": {"force_wincap": false, "force_freegame": false}
    },
    "sdk_enforced_conditions": ["force_freegame"],
    "convention_only_conditions": ["force_wincap", "mult_values", "scatter_triggers"]
  },
  "betmode_api": {
    "class": "src/config/betmode.py::BetMode",
    "args": ["name", "cost", "rtp", "max_win", "auto_close_disabled", "is_feature", "is_buybonus", "distributions"],
    "no_ante_flag": true,
    "archetypes": {
      "base": {"cost": 1.0, "is_buybonus": false},
      "ante": {"cost": ">1.0", "is_buybonus": false},
      "bonus_buy": {"cost": "e.g. 100.0", "is_buybonus": true, "distributions": "feature criteria only"}
    },
    "rtp_ge_1_raises": true
  },
  "lookup_files": {
    "raw": {"path": "library/lookup_tables/lookUpTable_<mode>.csv", "schema": "id,1,payoutMultiplier"},
    "segmented": {"path": "library/lookup_tables/lookUpTableSegmented_<mode>.csv", "schema": "id,criteria,baseGameWins,freeGameWins"},
    "optimised": {"path": "library/publish_files/lookUpTable_<mode>_0.csv", "schema": "id,weight,payoutMultiplier"}
  },
  "optimiser": {
    "reads": [
      "library/lookup_tables/lookUpTable_<mode>.csv",
      "library/forces/force_record_<mode>.json",
      "library/configs/math_config.json",
      "optimization_program/src/setup.toml"
    ],
    "does_not_read": ["library/lookup_tables/lookUpTableSegmented_<mode>.csv"],
    "writes": [
      "library/optimization_files/<mode>_0_<n>.csv",
      "library/publish_files/lookUpTable_<mode>_0.csv"
    ],
    "weight_formula": "(1.0 / fence.hr / n_books_in_fence) * 2^50, cast u64",
    "total_weight": 1125899906842624,
    "objective": "mean over test_spins (weighted by test_spins_weights) of P(total_bank/(spins*bet) >= pmb_rtp)",
    "volatility_bound": "min_mean_to_median <= mean/median <= max_mean_to_median"
  },
  "identities": {
    "P_fence": "1 / hr",
    "rtp_fence": "P_fence * av_win / cost",
    "sum_rtp_must_equal_betmode_rtp": true,
    "sum_P_equals_1": true,
    "residual_fence": "the one fence with hr unset or 'x' gets hr = 1/(1 - sum_of_other_P)",
    "hit_rate": "sum of 1/hr over all non-zero fences"
  },
  "how_to_express_profile": {
    "hit_rate": "set hr on every winning fence; leave the zero fence hr unset; hit_rate = sum(1/hr)",
    "rtp_split": "per-fence rtp values, must sum to BetMode.rtp (asserted)",
    "max_win_frequency": "ConstructConditions(rtp=R, av_win=MAXWIN, search_conditions=MAXWIN); N = MAXWIN/R/cost",
    "bucket_shape": "ConstructScaling(win_range, scale_factor, probability) + ConstructFenceBias",
    "volatility": "ConstructParameters(min_m2m, max_m2m)",
    "player_experience_target": "ConstructParameters(pmb_rtp, test_spins, test_weights)",
    "conditions_key_order": "exact-payout and force-search fences first; catch-all last",
    "shape_resolution": "raise a criteria's Distribution quota to give the optimiser more distinct payout atoms"
  },
  "worked_target_example": {
    "goal": {"hit_rate": 0.24, "base_rtp": 0.22, "feature_rtp": 0.74, "max_win": 10000, "max_win_one_in": 2000000},
    "betmode_rtp": 0.96,
    "conditions": {
      "wincap":   {"rtp": 0.005, "av_win": 10000, "search_conditions": 10000, "derived_hr": 2000000},
      "0":        {"rtp": 0.0, "av_win": 0, "search_conditions": 0, "derived_hr": 1.31579, "derived_P": 0.76},
      "freegame": {"rtp": 0.735, "hr": 220, "search_conditions": {"symbol": "scatter"}, "derived_av_win": 161.7},
      "basegame": {"rtp": 0.22, "hr": 4.24713, "derived_av_win": 0.93437}
    },
    "verification": "0.0000005*10000 + 0.00454545*161.7 + 0.23545405*0.93437 = 0.96"
  },
  "sample_game_implied_profile": {
    "game": "0_0_lines",
    "mode": "base",
    "rtp": 0.967,
    "hit_rate": 0.290714,
    "hit_rate_one_in": 3.44,
    "P_zero": 0.709286,
    "rtp_split": {"basegame": 0.599, "freegame": 0.367, "wincap": 0.001},
    "freegame_one_in": 200,
    "freegame_av_win": 73.4,
    "basegame_one_in": 3.5,
    "basegame_av_win": 2.0965,
    "wincap_one_in": 5000000
  },
  "pipeline": [
    "create_books",
    "generate_configs",
    "OptimizationExecution.run_all_modes",
    "generate_configs",
    "create_stat_sheet",
    "execute_all_tests"
  ],
  "upload_set": [
    "library/publish_files/index.json",
    "library/publish_files/books_<mode>.jsonl.zst",
    "library/publish_files/lookUpTable_<mode>_0.csv"
  ]
}
```

## GAPS

Things I could not verify, stated plainly rather than filled in.

1. **`optimization_program/src/main.rs` and `exes.rs` were read via extraction, not verbatim.**
   The fetch tool refused full transcription of long files. Struct field names, the weight
   formula `(1/hr/n)*2^50`, the residual `hr = 1/(1 - total_prob)` fix-up and the objective
   function were each confirmed by a separate targeted query, but I did not see the files
   end-to-end. **Before building against the Rust internals, read `main.rs` directly.** The
   Python-side APIs (§4, §6, §8.2–8.6) are verbatim and reliable.
2. **`src/events/events.py` was transcribed, not quoted verbatim.** Event `type` strings come
   from `event_constants.py` (verbatim, reliable). The per-event payload *key names* in §3.3 are
   from extraction — high confidence, but confirm `paddingPositions`, `explodingSymbols`,
   `newSymbols` and `reason` against source before wiring a front end.
3. **Base/feature split accounting.** Confirmed the optimiser does not read the segmented LUT.
   Not confirmed: whether any other tool (the analytics/PAR sheet in `utils/game_analytics/`)
   feeds the split back into the optimisation loop. I did not read `utils/game_analytics/`.
4. **`av_win` derivation for residual fences on `cost != 1` modes** — see trap 8. The asymmetry
   between `avg_win = hr * rtp` and `hr = avg_win / rtp / bet_amount` is what the extraction
   reported; it may be a real bug, or `bet_amount` may be applied elsewhere. Unresolved.
5. **`distribution_optimization.pdf`** (`docs/math_docs/optimization_section/`) is the formal
   write-up of the algorithm. Not read — it is a binary PDF. It is the authoritative source on
   how "pigs" are bred and scored, and would close gap 1.
6. **`book_id` base.** `state.py::reset_book` sets `self.book_id = self.sim` while
   `imprint_wins` keys `library[self.sim + 1]`. The LUT writes `library[sim]["id"]`. Whether
   shipped ids are 0-based or 1-based in the published table was not confirmed empirically — run
   the sample and look. This matters for RGS round lookup.
7. **The "pig"/"fence"/"dress" metaphor mapping** (fence = criteria bucket, pig = candidate
   weight distribution, dress = scaling modifier) is my reading of the code structure, and is
   consistent with `ConstructScaling → dresses`, `ConstructConditions → fences`,
   `num_show → num_show_pigs`. It is not stated in the docs.
8. **Nothing here is verified against a running install.** No simulation was executed. Every
   number in §8.3 and §8.9 is arithmetic over the declared config, not a measured result.
9. **`padding_symbol_values` multiplier weight for key `5`** differed between two fetches of the
   same file (`50` vs `30`). Cosmetic, but check it.

## Sources

All at `github.com/StakeEngine/math-sdk`, branch `main`, commit
`e2f0db9cf04cb3b0202fa3747ce173a46ac0aa7f`, read 2026-08-08.

| # | Path | Fidelity |
|---|---|---|
| 1 | `src/config/distributions.py` | verbatim |
| 2 | `src/config/betmode.py` | verbatim |
| 3 | `src/config/output_filenames.py` | verbatim |
| 4 | `src/config/optimization_paramaters.py` | transcribed |
| 5 | `src/state/books.py` | verbatim |
| 6 | `src/state/state.py` | verbatim |
| 7 | `src/state/state_conditions.py` | transcribed |
| 8 | `src/state/run_sims.py` | verbatim |
| 9 | `src/write_data/write_data.py` | verbatim |
| 10 | `src/write_data/write_configs.py` | `make_temp_math_config` verbatim; `make_index_config` keys only |
| 11 | `src/events/event_constants.py` | verbatim |
| 12 | `src/events/events.py` | transcribed |
| 13 | `optimization_program/optimization_config.py` | transcribed |
| 14 | `optimization_program/run_script.py` | transcribed |
| 15 | `optimization_program/src/setup.toml` | verbatim |
| 16 | `optimization_program/src/setup.rs` | struct fields only |
| 17 | `optimization_program/src/main.rs` | targeted extraction |
| 18 | `optimization_program/src/exes.rs` | targeted extraction |
| 19 | `games/0_0_lines/game_config.py` | verbatim |
| 20 | `games/0_0_lines/game_optimization.py` | verbatim |
| 21 | `games/0_0_lines/run.py` | verbatim |
| 22 | `games/0_0_lines/gamestate.py` | verbatim (via doc 01) |
| 23 | `games/0_0_lines/game_override.py` | verbatim (via doc 01) |
| 24 | `games/0_0_scatter/game_optimization.py` | transcribed |
| 25 | `docs/math_docs/optimization_section/optimization_algorithm.md` | summarised by fetch |
| 26 | `https://api.github.com/repos/StakeEngine/math-sdk/commits/main` | version stamp |
