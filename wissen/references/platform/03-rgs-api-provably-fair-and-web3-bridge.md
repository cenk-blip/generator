# RGS Contract, Provably-Fair Randomness, and the On-Chain Settlement Bridge

Scope: Stake Engine RGS wire protocol (exact schemas), the commit-reveal RNG construction used by crypto casinos (byte-exact), and mapping a slot round onto the owner's existing `SlotSpin.sol` / `SlotVault.sol` deployment on BASE. All contract facts marked [MEASURED] come from reading the files at `C:\Users\noski\Desktop\SLOT 1\onchain\`. All RGS facts marked [MEASURED] come from the open-source `StakeEngine/web-sdk` and `StakeEngine/math-sdk` repos and the published RGS docs.

---

# PART 1 — THE STAKE ENGINE RGS CONTRACT

## 1.1 Endpoint matrix

Base URL is `https://{rgs_url}` where `rgs_url` arrives as a URL query param on the game iframe, **without protocol** [2][7].

| # | Path | Method | Auth | Purpose | Debits? | Credits? | Confidence |
|---|------|--------|------|---------|---------|----------|-----------|
| 1 | `/wallet/authenticate` | POST | `sessionID` in body | Validate session with operator; returns balance + config + active/last round | no | no | [MEASURED] [1][2] |
| 2 | `/wallet/balance` | POST | `sessionID` | Poll balance only | no | no | [MEASURED] [1][2] |
| 3 | `/wallet/play` | POST | `sessionID` | Place wager, resolve round, return full event book | **yes** | no | [MEASURED] [1][2] |
| 4 | `/wallet/end-round` | POST | `sessionID` | Close round, fire payout to operator | no | **yes** | [MEASURED] [1][2] |
| 5 | `/bet/event` | POST | `sessionID` | Persist "where in the round the player is" for resume | no | no | [MEASURED] [1][2] |
| 6 | `/bet/action` | POST | `sessionID` | Extra mid-round decision (`BET` = extra debit, `DECISION` = pass-through) | conditional | no | [MEASURED] [2] |
| 7 | `/bet/replay/{game}/{version}/{mode}/{event}` | **GET** | none | Fetch a canned simulation for replay/QA | no | no | [MEASURED] [3][8] |
| 8 | `/game/search` | POST | `sessionID` | Force-find a book matching search criteria (dev/QA) | — | — | [MEASURED] [2] |
| 9 | `/session/start` | POST | operator secret | Operator→RGS: mint a game URL. Hit the **mock-casino** host in dev | no | no | [MEASURED] [2] |

Only endpoints 1–5 are used in the normal play loop. `rgsFetcher` prefixes `https://` and POSTs JSON; any non-200 is logged but the body is still parsed [2].

## 1.2 Iframe URL query parameters

| Key | Required | Default | Type / values | Confidence |
|-----|----------|---------|---------------|-----------|
| `sessionID` | yes | — | UUID string | [MEASURED] [2][7] |
| `rgs_url` | yes | — | hostname, no scheme | [MEASURED] [7] |
| `lang` | no | `en` | ISO-639-1; `br` is remapped to `pt` | [MEASURED] [7] |
| `currency` | no | `USD` | ISO-4217 or `XGC`/`XSC` | [MEASURED] [1][7] |
| `device` | no | `desktop` | `desktop` \| `mobile` | [MEASURED] [39] |
| `social` | no | `false` | `true` → social-casino jurisdiction | [MEASURED] [7] |
| `replay` | no | `false` | `true` → replay mode, `/wallet/*` suppressed | [MEASURED] [5][7] |
| `game`, `version`, `mode`, `event` | replay only | — | replay tuple → GET path | [MEASURED] [7][8] |
| `amount` | replay only | `0` | integer bet units | [MEASURED] [7][8] |

## 1.3 Money representation — three different scales, get this wrong and you lose 4 orders of magnitude

| Layer | Constant | 1.00 unit equals | Decimal places | Source |
|-------|----------|------------------|----------------|--------|
| RGS wire (`amount`, `balance.amount`) | `API_AMOUNT_MULTIPLIER = 1000000` | `1000000` | 6 | [MEASURED] [4] |
| Book / event stream (`setWin.amount`, `payoutMultiplier`) | `BOOK_AMOUNT_MULTIPLIER = 100` | `100` | 2 | [MEASURED] [4][11] |
| Client display float | `SMALLEST_FIAT_UNIT = 0.01` | `1.0` | 2 | [MEASURED] [4] |
| On-chain (BASE native) | `1 ether = 1e18 wei` | `1000000000000000000` | 18 | [MEASURED] [34] |

Conversion constants you will need:

| From → To | Factor | Note |
|-----------|--------|------|
| book → API | `× 10 000` | `payoutMultiplier 1150` = 11.5x = API `11500000` per 1.0 unit stake | [DERIVED] |
| API → display | `÷ 1 000 000` | `stateBet.balanceAmount = api / 1e6` [MEASURED] [5] |
| book → on-chain wei | `payoutWei = betWei * payoutMultiplierE2 / 100` | integer floor, never float | [DERIVED] |
| max-win cap in book units | `10 000x → payoutMultiplier = 1 000 000` | fits `uint32` (max 4 294 967 295) | [DERIVED] |

## 1.4 Request / response schemas (verbatim field names from the generated OpenAPI types)

All schemas from `packages/rgs-fetcher/src/schema.ts` [2].

### `POST /wallet/authenticate`

```json
{
  "sessionID": "9f2c1e8a-4b7d-4f3a-9c21-6e5f0a1b2c3d",
  "language": "en"
}
```

Response `res_authenticate` — `status`, `balance`, `round`, `config`, `error`:

```json
{
  "status": { "statusCode": "SUCCESS", "statusMessage": "" },
  "balance": { "amount": 100000000, "currency": "USD" },
  "config": {
    "minBet": 100000,
    "maxBet": 1000000000,
    "stepBet": 100000,
    "defaultBetLevel": 1000000,
    "betLevels": [100000, 200000, 300000, 500000, 1000000, 2000000, 5000000],
    "betModes": {
      "BASE":  { "mode": "BASE",  "costMultiplier": 1,   "feature": false },
      "BONUS": { "mode": "BONUS", "costMultiplier": 100, "feature": true  }
    },
    "jurisdiction": {
      "socialCasino": false,
      "disabledFullscreen": false,
      "disabledTurbo": false,
      "disabledSuperTurbo": false,
      "disabledAutoplay": false,
      "disabledSlamstop": false,
      "disabledSpacebar": false,
      "disabledBuyFeature": false,
      "displayNetPosition": false,
      "displayRTP": false,
      "displaySessionTimer": false,
      "minimumRoundDuration": 0
    }
  },
  "round": {
    "roundID": 88213771,
    "amount": 1000000,
    "payout": 0.00,
    "payoutMultiplier": 0.0,
    "active": false,
    "mode": "BASE",
    "event": "0",
    "state": []
  }
}
```

Field types [MEASURED] [2]:

| Field | Type | Meaning |
|-------|------|---------|
| `balance.amount` | integer, 6 dp | `1 000 000 = $1.00` |
| `config.betLevels` | `number[]` | permitted stake integers; `enforceBetLevels` defaults `true` in the TS client [39] |
| `config.defaultBetLevel` | integer | custom bets must be an integer multiple of this |
| `config.betModes.<KEY>.costMultiplier` | number | stake multiplier for that mode |
| `config.betModes.<KEY>.feature` | boolean | feature-buy vs regular spin |
| `config.jurisdiction.minimumRoundDuration` | number (ms) | server-enforced floor on round length |
| `round.payout` | float, 2 dp | **only float in the whole API** |
| `round.payoutMultiplier` | float | `payout / amount` |
| `round.active` | boolean | `true` → round unfinished, must resume |
| `round.event` | string | opaque resume cursor written by `/bet/event` |
| `round.state` | `unknown[]` | the book event array — game-defined |

`config.jurisdiction` carries **12 flags** [MEASURED] [2]. The UK regime that these map onto sets `minimumRoundDuration = 2500` ms and forces `disabledAutoplay = true`, `disabledTurbo = true`, `disabledSlamstop = true` (UKGC, in force 31 Oct 2021) [OBSERVED] [32].

### `POST /wallet/play`

```json
{
  "sessionID": "9f2c1e8a-4b7d-4f3a-9c21-6e5f0a1b2c3d",
  "amount": 1000000,
  "currency": "USD",
  "mode": "BASE",
  "meta": {}
}
```

`meta` is pass-through, **not validated by the RGS** [MEASURED] [2] — this is the only slot in the protocol where you can smuggle an on-chain `betId` / `clientSeed` through without a protocol change.

Response `res_play`:

```json
{
  "status": { "statusCode": "SUCCESS", "statusMessage": "" },
  "balance": { "amount": 99000000, "currency": "USD" },
  "round": {
    "roundID": 88213772,
    "amount": 1000000,
    "payout": 0.10,
    "payoutMultiplier": 0.1,
    "active": false,
    "mode": "BASE",
    "event": "0",
    "state": [
      { "index": 0, "type": "reveal", "board": [[{"name":"L5"},{"name":"H2"},{"name":"W"}]],
        "paddingPositions": [12, 4, 33, 8, 21], "gameType": "basegame",
        "anticipation": [0,0,0,0,0] },
      { "index": 1, "type": "winInfo", "totalWin": 10,
        "wins": [ { "symbol": "L5", "kind": 3, "win": 10, "positions": [{"reel":0,"row":2},{"reel":1,"row":1},{"reel":2,"row":0}], "meta": {"lineIndex": 4} } ] },
      { "index": 2, "type": "setWin", "amount": 10, "winLevel": 2 },
      { "index": 3, "type": "setTotalWin", "amount": 10 },
      { "index": 4, "type": "finalWin", "amount": 10 }
    ]
  }
}
```

`state` is `round.state`; `amount: 10` is book scale, i.e. **0.10x** [MEASURED] [11][4].

The SDK **throws** if `round.state` is missing or zero-length, kills autospin (`autoSpinsCounter = 0`) and raises the `error` modal [MEASURED] [5]. Empty state is treated as a hard protocol failure, not an empty spin.

### `POST /wallet/end-round`

```json
{ "sessionID": "9f2c1e8a-4b7d-4f3a-9c21-6e5f0a1b2c3d" }
```
```json
{ "status": { "statusCode": "SUCCESS", "statusMessage": "" },
  "balance": { "amount": 99100000, "currency": "USD" } }
```

### `POST /bet/event`

```json
{ "sessionID": "9f2c1e8a-...", "event": "7" }
```
```json
{ "event": "7", "status": { "statusCode": "SUCCESS", "statusMessage": "" } }
```

The SDK sends `event: String(eventIndex)` — the **index into `round.state`** [MEASURED] [3]. That is the entire resume protocol: one integer.

### `GET /bet/replay/{game}/{version}/{mode}/{event}`

Returns `payoutMultiplier`, `costMultiplier`, `state`. `event` is the **simulation ID** (the `id` field of the book line), not the event index [MEASURED] [8]. Bet Replay is a **mandatory approval requirement**; the submitted game must be able to replay normal win / big win / win-cap / loss / bonus-trigger [MEASURED] [8].

## 1.5 Status codes

| Code | HTTP | Meaning | Rollback | Retry-safe |
|------|------|---------|----------|------------|
| `SUCCESS` | 200 | ok | false | — |
| `ERR_VAL` | 400 | invalid request | false | no (fix payload) |
| `ERR_SCR` | 400 | invalid secret | false | no |
| `ERR_OPT` | 400 | invalid operator ID | false | no |
| `ERR_IPB` | 400 | insufficient player balance | false | no |
| `ERR_IS` | 400 | invalid session token / timeout | false | no — re-auth |
| `ERR_ATE` | 400 | auth failed / token expired | false | no — re-auth |
| `ERR_GLE` | 400 | gambling limits exceeded | false | no |
| `ERR_LOC` | 400 | invalid player location | false | no |
| `ERR_BNF` | 400 | bet not found (result/end-round only) | false | no |
| `ERR_BE` | 400 | **player already has an active bet** | false | no — resume instead |
| `ERR_UE` | 500 | unknown server error | **true** | yes after rollback |
| `ERR_GE` | 500 | server error, no rollback | false | yes |
| `ERR_MAINTENANCE` | 500 | planned maintenance | — | backoff |

Sources: [1] (`ERR_VAL`, `ERR_LOC`, `ERR_MAINTENANCE`), [2] (the `StatusCode` enum with the rollback column). `ERR_BE` is the disconnect-collision code — it means "call `/wallet/authenticate` and resume the round you already have".

## 1.6 Round lifecycle and its states

The client is an XState machine. Top-level states are string constants [MEASURED] [5-const]:

`rendering` → `idle` → { `bet` | `autoBet` | `resumeBet` } → `idle`

### Normal bet machine (`createIntermediateMachineBet`) [MEASURED] [5b]

| Step | State | Actor | RGS call |
|------|-------|-------|----------|
| 1 | `fetching` | `newGame` | `POST /wallet/play` (+ conditional `/wallet/end-round`) |
| 2 | `play` | `playGame` | none — animates `round.state` |
| 3 | `ending` | `endGame` | conditional `POST /wallet/end-round` |
| 4 | `checkSpaceHold` | — | none; loops back to `fetching` if space held |
| 5 | `end` | final | — |

On `newGame` error the machine jumps straight to `end` (no retry loop) [MEASURED] [5b].

### Resume machine (`createIntermediateMachineResumeBet`) [MEASURED] [6]

| Step | State | Behaviour |
|------|-------|-----------|
| 1 | `resumeGame` | reads `stateBet.betToResume` (hydrated from `/wallet/authenticate` → `round`). If `round.active === true`, nulls the holder and continues. If inactive but `state.length > 0`, calls `onResumeGameInactive` then **throws** → `end` |
| 2 | `play` | replays `round.state` from the persisted `event` index |
| 3 | `ending` | end-round using `rawBet` (the untransformed server object) |
| 4 | `end` | final |

### When `/wallet/end-round` actually fires — the three-way table [MEASURED] [5]

`getBetType()` classifies the round, then a lookup table decides where the close happens:

| Bet type | Condition | `/end-round` called in | Rationale |
|----------|-----------|------------------------|-----------|
| `noWin` | `payoutMultiplier === 0` and not a bonus | **never** by the client | RGS auto-closes it (see `auto_close_disabled`) |
| `singleRoundWin` | `payoutMultiplier > 0`, not a bonus | **`newGame`** (i.e. *before* the win animation), balance applied in `endGame` | hides the network round-trip behind the reel animation |
| `bonusWin` | `checkIsBonusGame(bet) === true`, or `bet.active === true` and bonus | **`endGame`** (after the whole feature has played) | round must stay open so the player can resume mid-feature |

This is the single most important behavioural detail in the whole client: **for an ordinary line win the `/end-round` POST is issued at the *start* of the presentation, not the end**, and the balance is only written to `stateBet.balanceAmount` once `endGame` runs. Latency is therefore fully masked by the ~1 500–2 500 ms win presentation. [MEASURED] [5]

### Server-side auto-close switch

`BetMode.auto_close_disabled` (Python math SDK) [MEASURED] [12][13]:

| Value | Behaviour | Use for |
|-------|-----------|---------|
| `False` (default) | RGS calls `/endround` itself when the round resolves — cheaper, one fewer HTTP round trip | base spins, any mode where a 0x round has nothing to resume |
| `True` | round stays open even at 0x payout; player can resume after a disconnect | bonus / free-spin modes, any multi-step feature |

## 1.7 Disconnect and recovery — the actual recipe

| Failure point | What the server holds | What the client does on reload | Player money state |
|---------------|----------------------|-------------------------------|--------------------|
| Crash after `/play` returns, before any animation | round `active` if `auto_close_disabled=True`, else closed | `/authenticate` → `round.active === true` → `resumeBet` from `event = "0"` | stake debited, payout pending |
| Crash mid free-spins, `event` = "17" | round `active`, `event` = last posted index | resume, skip to `state[17]`, continue | stake debited, payout pending |
| Crash after `/end-round` | round closed, `active === false` | `/authenticate` returns last round with `active:false`; `onResumeGameInactive` shows the result then throws → back to idle | settled |
| `ERR_BE` on `/play` | an active bet already exists | must `/authenticate` and resume; **`/play` will keep failing** | stake debited |
| Client posts the same `event` twice | idempotent — it is a cursor write | no effect | unchanged |

`/bet/event` is the only durability primitive. Post it **after** each visually irreversible step (each free spin resolved, each tumble cascade committed) and never more often than that: at 1 POST per free spin and 10 free spins you add 10 HTTPS round-trips of ~40–120 ms each to the feature [ESTIMATE].

## 1.8 Bet mode config — the object that has to agree on both sides

`BetMode` constructor fields [MEASURED] [13]:

| Field | Type | Constraint | Example (`0_0_lines`) |
|-------|------|-----------|------------------------|
| `name` | str | becomes the `mode` string on the wire | `"base"`, `"bonus"` |
| `cost` | float | stake multiplier | `1.0`, `100.0` |
| `rtp` | float | **hard-raises if `>= 1.0`** | `0.9670` |
| `max_win` | float | per-mode win cap in x | `5000` |
| `auto_close_disabled` | bool | see 1.6 | `False` |
| `is_feature` | bool | sticky mode selection | `True` |
| `is_buybonus` | bool | direct purchase | `False` |
| `distributions` | list | criteria + quota + conditions | see below |

Distribution criteria and quotas from the shipped lines sample [MEASURED] [14]:

| criteria | quota | forces | notes |
|----------|-------|--------|-------|
| `wincap` | 0.001 | `force_wincap=True`, `force_freegame=True` | 0.1 % of sims are reserved to produce max-wins |
| `freegame` | 0.1 | `force_freegame=True` | 10 % of sims |
| `basegame` / `0` | remainder | — | |

Reference game numbers [MEASURED] [14]:

| Parameter | Value |
|-----------|-------|
| `rtp` | 0.9670 (96.70 %) |
| `wincap` | 5000.0x |
| grid | 5 reels × 3 rows |
| paylines | 20 |
| top symbol pay | `(5, "H1") = 50x`, `(5,"W") = 50x` |
| lowest pay | `(3, "L5") = 0.1x` |
| base-game FS trigger | 3→8, 4→12, 5→15 free spins |
| retrigger (in FS) | 2→3, 3→5, 4→8, 5→12 |
| anticipation trigger | `min(trigger keys) - 1` = 2 scatters (base), 1 (free) |
| free-game multiplier weights | `{2:60, 3:80, 4:50, 5:20, 10:15, 20:10, 50:5}` (sum 240) |
| wincap-condition mult weights | `{2:10, 3:20, 4:50, 5:60, 10:100, 20:90, 50:50}` (sum 380) |
| wincap reel weights (free) | `FR0:1, WCAP:5` — 83.3 % of wincap sims use the WCAP strip |

Default UI bet-mode metadata cost multipliers shipped in the web SDK [MEASURED] [state-shared/constants.ts]:

| Mode key | costMultiplier | type | maxWin |
|----------|---------------|------|--------|
| `BASE` | 1.0 | `default` | 8888 |
| `ANTE` | 1.2 | `activate` | — |
| `SUPERANTE` | 5 | `activate` | — |
| `SUPERSPIN` | 25 | `activate` | — |
| `BONUS` | 100 | `buy` | — |
| `SUPER` | 200 | `buy` | — |

`stateBetDerived.timeScale()` returns **2** when turbo is on, **1** otherwise — i.e. turbo is implemented as a flat 2.0x animation speed multiplier, halving every duration [MEASURED] [stateBet.svelte.ts].

## 1.9 Math file format — the part that matters for the bridge

Three files per bet mode go into `library/publish_files/` [MEASURED] [10][11]:

| File | Format | Contents |
|------|--------|----------|
| `index.json` | JSON | `{"modes":[{"name","cost","events","weights"}]}` |
| `books_<mode>.jsonl.zst` | zstd JSON-lines | one simulation per line: `{"id":int,"events":[...],"payoutMultiplier":int}` |
| `lookUpTable_<mode>_0.csv` | CSV, no header | `simulationId, weight, payoutMultiplier` |

Real lookup rows from the docs [MEASURED] [10]:

```
1,199895486317,0
2,25668581149,20
3,126752606,140
```

| Column | Type | Range | Note |
|--------|------|-------|------|
| simulation id | int | 1..N | matches `books` `id` |
| weight | **uint64** | 0..2^64-1 | "stored as unsigned 64-bit integers to avoid floating-point errors" |
| payoutMultiplier | int, scale 100 | 0..1 000 000 | `1150` = 11.5x, `20` = 0.20x, `1000000` = 10 000x |

The three sample weights sum to 225 690 820 072 ≈ 2.26 × 10^11, which is **52.5× larger than 2^32**. A 32-bit RNG word cannot index a Stake Engine lookup table — you need ≥ 64 bits of entropy per selection. [DERIVED]

**The RGS runtime model is a weighted index draw over a static table.** There is no live game logic on the server: "games consist entirely of static, pre-computed files… no runtime server logic" [MEASURED] [11]. That single fact is what makes the on-chain bridge tractable (Part 3.7).

Simulation-count guidance [MEASURED] [15][16]:

| Phase | sims/mode | threads | compression |
|-------|-----------|---------|-------------|
| debug | 100 | 1 | off (`.json`) |
| iterate | 1e4 | — | off |
| production | 1e5–1e6+ | 20 | on (`.jsonl.zst`) |

Max-win sample-count math from the docs [MEASURED] [16]: if the win-cap consumes 1 % of RTP on a 5000x game, `p = 0.01/5000 = 1 in 500 000`, so 1e6 unquota'd sims yield ~2 max-win books — which is why `quota` exists.

## 1.10 Approval constraints that bind the architecture [MEASURED] [9][8]

| Rule | Text | Consequence for a web3 build |
|------|------|------------------------------|
| Statelessness | "Each bet must be independent of previous outcomes" | no cross-round on-chain state may influence math |
| No jackpots | prohibited | no shared on-chain progressive pool |
| No gamble feature | prohibited | no double-or-nothing on-chain sub-game |
| No continuation / early cashout | prohibited | no "cash out the free spins" contract call |
| No post-release math change | "Changes to the underlying math model… will not be allowed" | matches an immutable merkle root — compatible |
| Bet Replay mandatory | must replay win-cap, big win, loss, bonus | replay path must not touch the chain |
| No Stake™ branding | — | — |

---

# PART 2 — PROVABLY-FAIR: THE COMMIT-REVEAL CONSTRUCTION, BYTE BY BYTE

## 2.1 The construction in one table

| Element | Value | Who chooses | When published | Confidence |
|---------|-------|-------------|----------------|-----------|
| `serverSeed` | 32-byte random (hex string of 64 chars in the Stake variant) | house | **after** rotation | [MEASURED] [17][20] |
| `serverSeedHash` | `SHA-256(serverSeed)` hex | derived | **before** first bet | [MEASURED] [17][18] |
| `clientSeed` | UTF-8 string, player-editable | player | immediately | [MEASURED] [17][20] |
| `nonce` | uint, starts 0, +1 per bet | system | with each bet | [MEASURED] [17] |
| `cursor` | uint, starts 0, +1 per 32 bytes consumed | system | derived | [MEASURED] [17] |
| PRF | `HMAC-SHA256(key = serverSeed, msg = "clientSeed:nonce:currentRound")` | — | — | [MEASURED] [17] |
| Output block | 32 bytes | — | — | [MEASURED] [17] |
| Bytes per float | **4** | — | — | [MEASURED] [17][21] |
| Floats per HMAC block | **8** | — | — | [DERIVED] |

## 2.2 The exact algorithm

Reference implementation, MIT-licensed, `@provableio/provable-core` — byte-identical to the Stake published scheme [MEASURED] [17]:

```js
// 1) BYTE STREAM
function* ByteGenerator({ serverSeed, clientSeed, nonce, cursor }) {
  let currentRound       = Math.floor(cursor / 32);   // which HMAC block
  let currentRoundCursor = cursor - currentRound * 32; // offset inside it
  while (true) {
    const hmac = crypto.createHmac("sha256", serverSeed);
    hmac.update(`${clientSeed}:${nonce}:${currentRound}`);
    const buffer = hmac.digest();                     // 32 bytes
    while (currentRoundCursor < 32) {
      yield Number(buffer[currentRoundCursor]);
      currentRoundCursor += 1;
    }
    currentRoundCursor = 0;
    currentRound += 1;
  }
}

// 2) BYTES -> FLOAT  (big-endian base-256 fraction)
function bytesToFloat(bytes) {
  return bytes.reduce((r, v, i) => r + v / 256 ** (i + 1), 0);
}

// 3) FLOAT -> INT   (scaling, NOT modulo)
function floatToInt(val, max, min = 0) { return Math.floor(min + val * max); }

// 4) FLOAT STREAM: 4 bytes per float, in order
function* FloatGenerator(rng, count) {
  for (let i = 0; i < count; i++) {
    const bytes = [];
    for (let j = 0; j < 4; j++) bytes.push(rng.next().value);
    yield bytesToFloat(bytes);
  }
}
```

Byte-level specification, unambiguous:

| Step | Operation | Exact spec |
|------|-----------|-----------|
| S1 | HMAC key | `serverSeed` as **raw string bytes** (the hex string itself, ASCII, 64 bytes — not the decoded 32 bytes) |
| S2 | HMAC message | ASCII `clientSeed`, `0x3A`, decimal `nonce`, `0x3A`, decimal `currentRound` — no padding, no leading zeros |
| S3 | Digest | 32 bytes, consumed **left to right**, index 0 first |
| S4 | Block advance | `currentRound += 1` after byte 31; message string changes, key does not |
| S5 | Float assembly | `b0/256 + b1/65536 + b2/16777216 + b3/4294967296`, i.e. big-endian |
| S6 | Float range | `[0, 1)`, max value `(2^32 - 1)/2^32 = 0.99999999976716935634` |
| S7 | Outcome map | `floor(min + f * max)` — **scaling, never `% max`** |

Worked example, taken from the Stake conversions page [MEASURED] [21]:

| byte index | value | divisor | contribution |
|-----------|-------|---------|--------------|
| 0 | 9 | 256 | 0.03515625 |
| 1 | 164 | 65 536 | 0.00250244140625 |
| 2 | 229 | 16 777 216 | 0.0000136494636535645 |
| 3 | 192 | 4 294 967 296 | 0.0000000447034835815 |
| | | **sum** | **0.0376723855734** → `0.03767239` (8 dp) |

## 2.3 Precision and bias budget

| Property | Value | Note | Confidence |
|----------|-------|------|-----------|
| Entropy per float | 32 bits | exactly `v/2^32` where `v = uint32be(b0..b3)` | [DERIVED] |
| IEEE-754 exactness of step S5 | **exact** | `v < 2^32`, divisor is a power of 2, mantissa 53 bits ≥ 32 → no rounding | [DERIVED] |
| Exactness of `f * max` | **NOT exact** in general | `f*max` rounds when `max` is not a power of 2 | [DERIVED] |
| Scaling bias for `floor(f*N)` | ≤ `N / 2^32` relative | N=40 → 9.3e-9; N=1e6 → 2.3e-4 | [DERIVED] |
| Modulo bias if you use `v % N` | `≤ N / 2^32` too, but distributed unevenly across the first `2^32 mod N` outcomes | avoid; use rejection sampling | [DERIVED] |
| Max safe integer in JS | `2^53 - 1 = 9 007 199 254 740 991` | 1 ETH = 1e18 wei ≫ this → **all wei math must be BigInt** | [MEASURED] [41] |
| Bits needed for a Stake Engine lookup draw | **64** (weights are uint64, sums ~2.3e11) | one 32-bit word is not enough | [DERIVED] [10] |

Recommended integer-only replacement for `f * max`, which is what you must use if the same draw has to be reproduced in Solidity (see 3.8):

```
// 32-bit domain, N < 2^21 keeps the product under 2^53 → exact in float64
int(N)  = floor(v * N / 2^32)                 // JS: (v * N) / 4294967296 | 0
// Solidity:  (uint256(v) * N) >> 32
// Python:    (v * N) >> 32
// 64-bit domain (lookup tables):
w       = (uint64(hi) << 32) | uint64(lo)
limit   = 2^64 - (2^64 % W)                   // rejection bound
if w >= limit: draw again
r       = w % W
```

Expected rejection rate for `W = 2.26e11` is `(2^64 mod W)/2^64 < 1.23e-8`, i.e. one redraw per ~81 million spins [DERIVED].

## 2.4 Variants in the wild

| Operator / lib | PRF | Digest bytes | Message format | Bytes→number | Int derivation | Confidence |
|----------------|-----|--------------|----------------|--------------|----------------|-----------|
| Stake / provable-core | HMAC-**SHA256** | 32 | `clientSeed:nonce:cursorRound` | 4 bytes ÷ 256^(i+1) | `floor(f*max)` scaling | [MEASURED] [17] |
| Thrill | HMAC-**SHA512** | 64 | `clientSeed:nonce:cursor` | 7 bytes → 56-bit, mask low 52, ÷ 2^52 | **rejection sampling** on uint32, `limit = MAX_U32 - (MAX_U32 % n)` | [MEASURED] [19] |
| Generic verifier (dice) | HMAC-SHA256 | 32 | `clientSeed:nonce` | first 8 hex chars → uint32 | `(v % 10001)/100` | [MEASURED] [18] |
| Generic verifier (limbo) | HMAC-SHA256 | 32 | `clientSeed:nonce` | first 8 hex → uint32 | `1.00` if `v%101==0`, else `floor((2^32/(v+1))*(1-edge))/100` | [MEASURED] [18] |
| Owner's `provableRng.ts` | **keccak-256 chain**, no HMAC | 32 | binary `serverSeed ‖ u32be(clientSeed) ‖ u64be(nonce)` | 4 bytes big-endian → uint32 | `v / 2^32` then engine-side | [MEASURED] [36] |

The owner's construction differs from the Stake standard on **four** axes: keccak instead of SHA-2, hash-chain instead of HMAC-with-counter, binary concatenation instead of ASCII `:` joining, and a single derived seed instead of per-bet re-keying. All four are fine cryptographically; none of them are interchangeable with a Stake verifier. Pick one and publish it.

## 2.5 The player's verification procedure (what you must make possible)

| # | Step | Data the player needs | Failure meaning |
|---|------|----------------------|-----------------|
| 1 | Record `serverSeedHash` **before** betting | published hash | if it changed mid-session, the house re-rolled |
| 2 | Set / record `clientSeed` | own string | — |
| 3 | Play; record `nonce` per bet | bet history | — |
| 4 | Rotate the seed pair | UI action; nonce resets to 0, new hash published | rotation is the **only** way to get the seed [MEASURED] [20] |
| 5 | Check `SHA-256(revealedServerSeed) == serverSeedHash` | — | mismatch → house substituted the seed |
| 6 | Recompute `HMAC-SHA256(serverSeed, "clientSeed:nonce:0")` | — | — |
| 7 | Re-derive floats → outcome, compare with recorded result | — | mismatch → house altered the mapping |

Constraints on rotation [MEASURED] [20]: the seed pair can only be rotated when there are **no unfinished games**; the old server seed is revealed at that moment; the nonce resets to 0 for the new pair.

## 2.6 Rotation policy — concrete numbers

| Policy knob | Recommended | Rationale | Confidence |
|-------------|-------------|-----------|-----------|
| Max bets per server seed | 100 000 | keeps a verification batch downloadable (~10 MB of bet rows) and bounds exposure | [ESTIMATE] |
| Max wall-clock per seed | 24 h | forces a daily reveal cadence | [ESTIMATE] |
| Nonce ceiling (hard) | `Number.MAX_SAFE_INTEGER` = 9 007 199 254 740 991 | `provable-core` asserts on this exact value: `"max nonce, rotate seed."` | [MEASURED] [17] |
| Server seeds pre-committed ahead | ≥ 2 | player must always be able to see the *next* hash before rotating | [MEASURED] [17] |
| Next-seed derivation | `serverSeed' = SHA-256(serverSeed ‖ ":" ‖ salt)`, `clientSeed' = MD5(clientSeed ‖ ":" ‖ salt)` | provable-core `next(salt, clientSeed)` | [MEASURED] [17] |
| Hash chain alternative | `chain[i] = SHA-256(chain[i+1])`, generated in reverse, `count = 1 000 000` default | one root commitment covers 1e6 bets; each reveal proves the next | [MEASURED] [17] |

The hash-chain variant is the one worth stealing for the on-chain bridge: **one 32-byte on-chain commitment covers 1 000 000 spins**, and each spin's reveal is self-verifying against the previously revealed value (`SHA256(reveal_n) == reveal_{n-1}`). That collapses the per-spin `commitServerSeed` transaction described in 3.3 to a single one-time write.

---

# PART 3 — THE ON-CHAIN BRIDGE

## 3.1 What is actually on disk (files read)

| File | Lines | Key content |
|------|-------|-------------|
| `onchain/contracts/SlotSpin.sol` | 184 | commit/reveal, `Bet`/`ServerSeed` structs, `placeBet`/`settle`/`refund`, 10 000x cap |
| `onchain/contracts/SlotVault.sol` | 62 | LP-share bankroll, `depositLP`/`withdrawLP`/`fund` |
| `onchain/contracts/ISlotVault.sol` | 7 | `fund(uint256)`, `deposit() payable` |
| `onchain/src/provableRng.ts` | 34 | `hashServerSeed`, `deriveSeed`, `rngStream` |
| `onchain/src/hash.ts` | 8 | `hashResult` — `keccak256(JSON.stringify(payload))` |
| `onchain/src/types.ts` | 44 | `SpinMode`, `SpinStatus`, `Bet`, `ServerSeed`, `MAX_WIN_MULTIPLIER = 10_000n` |
| `onchain/src/spinClient.ts` | 87 | EIP-1193 wrapper; `encodeCall` is a **throwing stub** |
| `onchain/scripts/deploy.ts` | 10 | comment-only stub, nothing deployed |
| `onchain/INTEGRATION.md` | 109 | mode mapping, RNG swap point, go-live checklist |

Constants [MEASURED] [34][35][36][38]:

| Constant | Value | Location |
|----------|-------|----------|
| `MAX_WIN_MULTIPLIER` | `10_000` | `SlotSpin.sol:13` |
| `revealTimeout` | `1 hours` = 3600 s | `SlotSpin.sol:49` |
| `nextServerSeedId` / `nextBetId` start | `1` | `SlotSpin.sol:47-48` |
| `Mode` enum | 0 BASE, 1 FEATURE_BET, 2 BUY_FENTANYL, 3 BUY_OVERDOSE | `SlotSpin.sol:15-20` |
| `Status` enum | 0 NONE, 1 COMMITTED, 2 PLACED, 3 SETTLED, 4 REFUNDED | `SlotSpin.sol:22` |
| Owner's mode remap | BASE→0, BOOST(stake ×3, scatter ×3)→1, BUY3(100x)→2, BUY4(200x)→3 | `INTEGRATION.md:35-40` |
| Chain IDs | BASE mainnet 8453, BASE Sepolia 84532 | `INTEGRATION.md:87` |
| Keccak vendor parity | verified against `@noble/hashes` on 480 inputs incl. >136 B multi-block | `INTEGRATION.md:103-104` |

Storage layout of `Bet` — Solidity packs sequentially, so it is **3 slots** [DERIVED]:

| Slot | Packed fields | Bytes used |
|------|---------------|-----------|
| 0 | `player` (address, 20) | 20 / 32 |
| 1 | `amount` (uint128, 16) + `payout` (uint128, 16) | 32 / 32 |
| 2 | `placedAt` (8) + `serverSeedId` (8) + `clientSeed` (4) + `mode` (1) + `status` (1) | 22 / 32 |

`ServerSeed` is also 3 slots: `commitment`, `revealed`, then `createdAt`+`revealedAt`+`used` packed.

## 3.2 Defects found in the current contracts (ranked)

| # | Severity | Finding | Evidence | Fix |
|---|----------|---------|----------|-----|
| 1 | **critical** | **Oracle tail-censorship.** `settle` is `onlyOracle`. The oracle sees the outcome before it settles. It can silently decline to settle any winning spin; the player waits `revealTimeout` and calls `refund` for their stake back. | `SlotSpin.sol:128-131,165-174` | make settlement permissionless via on-chain outcome verification (3.7), or bond the oracle |
| 2 | **critical** | **Censorship converts 96.5 % RTP → 77.2 %** by suppressing only the win-cap tail (1 in 51 813 spins). See 3.6. | [DERIVED] | as above |
| 3 | **high** | **One server seed per bet.** `placeBet` sets `s.used = true` and requires `!s.used`. Every spin needs its own `commitServerSeed` transaction → 3 txs/spin, +76 300 gas. Two players racing the same `serverSeedId` → second reverts `"seed already used"`. | `SlotSpin.sol:104,107` | hash chain (2.6): one commitment, `nonce = betId` |
| 4 | **high** | **Vault insolvency silently voids a jackpot.** `vault.fund` reverts `"insufficient"` → `settle` reverts → bet stays `PLACED` → player refunds *stake only* after 1 h and loses a 10 000x win. | `SlotSpin.sol:150-155`, `SlotVault.sol:52-56` | pre-check max exposure in `placeBet`: `require(betWei * MAX_WIN_MULTIPLIER <= vaultBalance * maxExposureBps / 10000)` |
| 5 | **high** | **`hashResult` is not canonical.** `JSON.stringify` key order = JS insertion order; a Python oracle re-serialising the same dict can produce different bytes, and Solidity cannot reproduce it at all. | `src/hash.ts:4-7` | `keccak256(abi.encode(...))` over a fixed-width tuple (3.8) |
| 6 | **medium** | **Cost multiplier is not encoded on-chain.** `placeBet` treats `msg.value` as the bet; in a 100x buy mode `msg.value` is 100× base, so the cap becomes `100 × 10 000 × base` — 100× looser than intended. | `SlotSpin.sol:110-119,144-145` | store `costMultiplierE2` per mode, cap against `msg.value / costMultiplier` |
| 7 | **medium** | **`refund` is unbounded in time and `revealTimeout` is owner-mutable with no floor/ceiling.** Owner can set it to 100 years. | `SlotSpin.sol:73` | bound: `require(t >= 10 minutes && t <= 24 hours)` |
| 8 | **medium** | **`clientSeed` is `uint32`** — 4.29e9 values. A player cannot supply a meaningful string seed, and the space is small enough to enumerate offline once the server seed is known (which is only after the fact, so not exploitable, but it weakens the "player entropy" claim). | `SlotSpin.sol:30` | widen to `bytes32` |
| 9 | **low** | `new DataView(buf.buffer)` ignores `byteOffset`; breaks if `serverSeed` is ever a subarray view. | `src/provableRng.ts:15-16` | `new DataView(buf.buffer, buf.byteOffset, buf.byteLength)` |
| 10 | **low** | `LF.onchain` `rngStream` yields **32-bit** words; a Stake Engine lookup draw needs **64**. | [10] vs `provableRng.ts:21-34` | consume two words, rejection-sample |

## 3.3 Randomness source options

| Source | Latency | Marginal gas / spin | Manipulable by | Player-verifiable offline | Verdict for a slot |
|--------|---------|--------------------|----------------|---------------------------|--------------------|
| Oracle commit-reveal (current design) | 2 blocks = **4 s** on BASE | ~76 300 (commit) + settle | oracle can **withhold**, cannot **alter** | yes (keccak preimage) | usable only with fix #1 |
| Hash-chain commit-reveal | 2 blocks = 4 s | **~0** amortised (1e6 spins per root) | same withholding risk | yes | **best off-chain-oracle option** |
| `block.prevrandao` | 0 extra | ~0 | proposer has **1 bit/slot**; with N consecutive slots they explore 2^N outcomes | no | unusable for money |
| `blockhash(n-1)` / `block.timestamp` | 0 | ~0 | trivially | no | unusable |
| Chainlink VRF v2.5 on BASE | min 0 conf, practical **1–3 blocks = 2–6 s** | callback gas + **60 % premium** (native) or **50 %** (LINK) | nobody | proof on-chain, not offline-replayable | correct but expensive |
| Pyth Entropy (2-party commit-reveal) | 1–2 blocks | provider fee + protocol fee, queried via `getFeeV2()` | requires provider+user collusion | partially | cheaper VRF substitute |

Chainlink VRF v2.5 BASE mainnet parameters [MEASURED] [23]:

| Parameter | Value |
|-----------|-------|
| Coordinator | `0xd5D517aBE5cF79B7e95eC98dB0f0277788aFF634` |
| Gas lane keyhashes | 2 gwei `0x00b81b5a…`, 30 gwei `0xdc2f8767…` |
| Premium, native ETH | **60 %** |
| Premium, LINK | **50 %** |
| Max callback gas | 2 500 000 |
| Min / max confirmations | 0 / 200 |
| Max words per request | 500 |
| Coordinator overhead (ETH mainnet reference) | 112 000 gas (LINK) / 90 000 gas (native), +435/word [22] |

Cost formula (subscription) [MEASURED] [22]:
`total = gasPrice × (verificationGas + callbackGas) × (100 + premium%) / 100`

VRF on BASE, one word, 100 000 gas callback, 90 000 coordinator overhead, 0.05 gwei, ETH $3 000: `190 000 × 5e-11 ETH × 1.60 = 1.52e-5 ETH = $0.0456` per spin [DERIVED]. That alone exceeds the GGR of every bet below **$1.30**.

RANDAO manipulability, for completeness [MEASURED] [27][28]: each proposer has exactly **1 bit** of influence per slot by choosing to skip; the influence is bounded in time and ends at the first honest reveal; with N consecutive controlled proposers the search space is 2^N.

## 3.4 Gas accounting for the current design

Opcode prices used (post-Berlin EIP-2929 / EIP-3529, unchanged on BASE) [MEASURED] [26]:

| Operation | Gas |
|-----------|-----|
| tx base | 21 000 |
| calldata zero / nonzero byte | 4 / 16 |
| SSTORE 0→nonzero, cold | 20 000 + 2 100 = **22 100** |
| SSTORE nonzero→nonzero, cold | 2 900 + 2 100 = **5 000** |
| SSTORE nonzero→nonzero, warm | **2 900** |
| SLOAD cold / warm | 2 100 / 100 |
| KECCAK256 | `30 + 6 × ceil(bytes/32)` |
| LOG_n | `375 + 375n + 8 × dataBytes` |
| CALL with value | +9 000 (+25 000 if account empty) |
| cold account access | 2 600 |
| ecrecover precompile | 3 000 [31] |

Per-function estimates [DERIVED]:

| Function | Breakdown | Total gas |
|----------|-----------|-----------|
| `commitServerSeed` | 21 000 base + 528 calldata + 5 000 (id++) + 22 100 (commitment) + 2 200 (revealed no-op) + 22 100 (times/used) + 1 381 LOG2 + ~2 000 overhead | **≈ 76 300** |
| `placeBet` | 21 000 + 724 calldata + 6 300 (3 cold SLOAD) + 2 900 (`used`) + 5 000 (`nextBetId`) + 3 × 22 100 (Bet) + 2 524 LOG3 + ~2 500 | **≈ 107 250** |
| `settle` (no vault top-up) | 21 000 + 1 128 + 12 600 (6 cold SLOAD) + 36 keccak + 22 100 (`revealed`) + 2 900 (`revealedAt`) + 1 381 LOG2 + 2 900 (`payout`) + 2 900 (`status`) + 11 600 (value CALL) + 1 637 LOG2 + ~2 500 | **≈ 82 700** |
| `settle` **with** `vault.fund` | + 2 600 cold acct + 9 000 value CALL back + 1 006 LOG1 + vault SLOAD/checks ~3 400 | **≈ 98 700** |
| `refund` | 21 000 + ~400 + 6 300 + 2 900 + 11 600 + 1 381 + 2 000 | **≈ 45 600** |

Per-round totals:

| Topology | Txs / spin | Gas / spin | Notes |
|----------|-----------|-----------|-------|
| As written (seed per bet) | 3 | **266 250** | 63 000 of it (23.7 %) is pure `21 000 × 3` tx overhead |
| Hash-chain seed (fix #3) | 2 | **189 950** | commit amortised to ~0.08 gas/spin over 1e6 |
| Permissionless merkle settle (3.7) | 2 | **203 500** | +13 600 for a depth-20 proof, −0 elsewhere |
| Batched settle, 50 spins/tx | 1.02 | **~131 000** | see 3.5 |
| EIP-712 receipt + channel close | 0.04 | **~12 000** | see 3.5 |

## 3.5 The gas cost reality — per-spin cost vs per-spin revenue

BASE parameters [MEASURED] [25][33]: min base fee **0.005 gwei** (5 000 000 wei); typical operating range **~0.1 gwei**; block time **2 s**; elasticity multiplier 6; base-fee change denominator 125 → max +4 %/block, doubling in 36 s.

Cost of a 189 950-gas 2-tx round (L2 execution only; L1 blob fee excluded):

| Gas price | ETH $2 000 | ETH $3 000 | ETH $5 000 |
|-----------|-----------|-----------|-----------|
| 0.005 gwei (floor) | $0.00190 | $0.00285 | $0.00475 |
| 0.05 gwei | $0.0190 | $0.0285 | $0.0475 |
| 0.10 gwei (typical) | $0.0380 | $0.0570 | $0.0950 |
| 0.50 gwei (mint rush) | $0.190 | $0.285 | $0.475 |
| Ethereum L1 @ 5 gwei | $1.900 | $2.849 | $4.749 |

Add the BASE L1 data fee: **$0.0002–$0.002 per transaction** post-Dencun [ESTIMATE].

Now against revenue. House edge 3.5 % (RTP 96.5 %), GGR per spin = `bet × 0.035`:

| Bet | GGR/spin | Gas as % of GGR @ 0.005 gwei ($0.00285) | @ 0.05 gwei ($0.0285) | @ 0.10 gwei ($0.0570) |
|-----|----------|------------------------------------------|------------------------|------------------------|
| $0.10 | $0.0035 | **81 %** | 814 % | 1 629 % |
| $0.20 | $0.0070 | **41 %** | 407 % | 814 % |
| $0.50 | $0.0175 | 16 % | 163 % | 326 % |
| $1.00 | $0.0350 | 8.1 % | 81 % | 163 % |
| $5.00 | $0.175 | 1.6 % | 16 % | 33 % |
| $10.00 | $0.350 | 0.8 % | 8.1 % | 16 % |
| $100.00 | $3.50 | 0.08 % | 0.8 % | 1.6 % |

**Minimum viable bet** so gas ≤ 10 % of GGR: `bet ≥ roundCost / (0.035 × 0.10) = roundCost × 285.7` [DERIVED]:

| Gas price | min bet |
|-----------|---------|
| 0.005 gwei | **$0.81** |
| 0.05 gwei | **$8.14** |
| 0.10 gwei | **$16.29** |
| 0.50 gwei | **$81.43** |

Compare with the Stake Engine reference config: `minBet = 100000` = **$0.10** [MEASURED] [1]. Per-spin on-chain settlement is between **8× and 800× too expensive** for the platform's own minimum stake.

Throughput and latency, independently fatal:

| Metric | Slot target | On-chain reality | Ratio |
|--------|-------------|------------------|-------|
| Spin cycle, normal | 1 600–2 400 ms | 2 blocks × 2 s = **4 000 ms** minimum, plus mempool | 1.7–2.5× slower |
| Spin cycle, turbo (`timeScale = 2`) | 800–1 200 ms | 4 000 ms | 3.3–5× slower |
| UKGC floor (`minimumRoundDuration`) | 2 500 ms | 4 000 ms | on-chain is *outside* the fast lane anyway |
| Spins/hour, one player on autospin | 1 500–2 250 | BASE = 1 800 blocks/h → one player at 2 tx/spin needs 2.5 tx/block sustained | saturates |

Amortisation options:

| Strategy | Txs per N spins | Gas/spin at N=50 | Trust added | Finality delay |
|----------|----------------|------------------|-------------|----------------|
| Naive (as written) | 3N | 266 250 | none beyond oracle | 4 s |
| Hash-chain seeds | 2N | 189 950 | none | 4 s |
| Batched `settleMany(bet[])` | N + 1 | ~131 000 (21 000/50 + ~128 400 per-bet body) | none | up to batch interval |
| Merkle-root batch settle (one root, players claim) | 1 + claims | **~2 600 + 13 600/claim** | none | batch interval + claim |
| EIP-712 signed receipt, channel-style close | 2 per session | **≈ 12 000** at N=50 | oracle signature must be non-repudiable; needs dispute window | session close |
| Deposit/withdraw only, off-chain ledger | 2 per session | **≈ 4 300** at N=50 | full custodial trust | withdrawal |

EIP-712 verification is `ecrecover` = **3 000 gas** per receipt [MEASURED] [31]. ERC-7920 composite signatures let one signature cover a merkle tree of typed messages, so the root commit cost is constant in batch size [MEASURED] [31].

Merkle proof cost, depth `d = ceil(log2 N)` [DERIVED]:

| Leaves N | depth | proof calldata (bytes) | calldata gas (~95 % nonzero) | hashing gas | total verify |
|---------|-------|------------------------|------------------------------|-------------|-------------|
| 65 536 | 16 | 512 | ~7 885 | 16 × 42 = 672 | **≈ 11 000** |
| 262 144 | 18 | 576 | ~8 870 | 756 | **≈ 12 200** |
| 1 048 576 | 20 | 640 | ~9 856 | 840 | **≈ 13 600** |

## 3.6 Vault / bankroll model and the solvency constraint

`SlotVault` is a plain share vault [MEASURED] [35]:

| Function | Formula | Note |
|----------|---------|------|
| `depositLP()` | `minted = (supply==0 \|\| bal==0) ? msg.value : msg.value * supply / bal` where `bal = balance - msg.value` | classic ERC-4626-style, **no** first-depositor inflation guard |
| `withdrawLP(s)` | `amount = s * address(this).balance / totalShares` | |
| `fund(a)` | `require(a <= balance)`, then `spin.call{value:a}("")` | `onlySpin` |

The only solvency rule the contracts enforce is the payout cap `payout ≤ amount × 10 000` [MEASURED] [34:144-145]. That implies the naive constraint `maxBet ≤ vaultBalance / 10 000` — under which a single max win **drains 100 % of the vault**.

Correct sizing. For a house with edge `e = 0.035` and per-unit payout variance `σ²`, the Kelly-optimal fraction of bankroll to expose per spin is `f* = e / σ²`. For a slot with cap `M` where a fraction `φ` of RTP is paid at the cap:

```
p_cap = φ × RTP / M
σ²    ≈ φ × RTP × M  +  σ²_body        (σ²_body ≈ 100 for a high-vol modern slot)
f*    = e / σ²        →  maxBet = bankroll × f*
```

[DERIVED], with RTP = 0.965, e = 0.035, σ²_body = 100:

| Cap M | φ (RTP at cap) | p_cap | 1 in N | σ² | full-Kelly maxBet | ¼-Kelly maxBet | contract's naive rule |
|-------|----------------|-------|--------|-----|-------------------|----------------|------------------------|
| 5 000x | 0.15 | 2.895e-5 | 34 542 | 824 | B / **23 543** | B / 94 171 | B / 5 000 |
| **10 000x** | **0.20** | **1.93e-5** | **51 813** | **2 030** | **B / 57 999** | **B / 231 997** | **B / 10 000** |
| 25 000x | 0.25 | 9.65e-6 | 103 627 | 6 131 | B / 175 175 | B / 700 700 | B / 25 000 |
| 50 000x | 0.30 | 5.79e-6 | 172 712 | 14 575 | B / 416 424 | B / 1 665 697 | B / 50 000 |

At 10 000x the contract's implied limit is **5.8× more aggressive than full Kelly** and **23× more aggressive than quarter Kelly** [DERIVED].

Worked vault sizing, ETH $3 000 [DERIVED]:

| Vault | ¼-Kelly max bet (ETH) | ¼-Kelly max bet (USD) | one max-win pays | % of vault |
|-------|----------------------|----------------------|------------------|-----------|
| 10 ETH ($30 k) | 0.0000431 | $0.129 | 0.431 ETH | 4.31 % |
| 100 ETH ($300 k) | 0.000431 | $1.29 | 4.31 ETH | 4.31 % |
| 1 000 ETH ($3 M) | 0.00431 | $12.93 | 43.1 ETH | 4.31 % |
| 10 000 ETH ($30 M) | 0.0431 | $129.3 | 431 ETH | 4.31 % |

Cross-check against 3.5: a $300 k vault supports a $1.29 max bet at quarter Kelly, and the minimum economically viable bet at 0.05 gwei is $8.14. **Those two constraints do not overlap.** You need a ≥$1.9 M vault before a bet large enough to pay for its own gas is also small enough to be solvency-safe [DERIVED].

The oracle-censorship arithmetic, since it lands here:

```
censor only win-cap outcomes (p = 1.93e-5, carrying 19.3 pp of RTP)
effective RTP = (0.965 − 0.193) / (1 − 1.93e-5) = 0.77202
```

**96.5 % → 77.2 %, a 19.3-point theft, by suppressing 1 spin in 51 813** [DERIVED]. The player never sees a failed transaction — they see a refund. This is why fix #1 is critical and not cosmetic.

Solvency guards to add:

| Guard | Rule | Where |
|-------|------|-------|
| Per-bet exposure | `require(msg.value * MAX_WIN_MULTIPLIER * 4 <= vaultBalance)` (¼-Kelly-ish, cheap approximation) | `placeBet` |
| Aggregate open exposure | track `openExposureWei`, `require(openExposureWei + betWei*M <= vaultBalance * 3000 / 10000)` | `placeBet` / `settle` |
| LP withdrawal lock | block `withdrawLP` while `openExposureWei > 0` beyond a threshold | `SlotVault` |
| First-depositor guard | mint `1e3` dead shares on first deposit | `depositLP` |
| Cost-multiplier-aware cap | cap against base bet, not `msg.value` | `settle` |

## 3.7 Recommended architecture

The key realisation: **Stake Engine's math is already a static weighted lookup table** [MEASURED] [10][11]. A lookup table merkleises perfectly. You therefore do **not** need to port the reel evaluation loop to Solidity — you only need to prove `simulationId → payoutMultiplier`, because `payoutMultiplier` is the only thing that moves money. The event book is presentation.

### Artifact flow

```
math-sdk (Python)
   │  run.py  →  1e6 sims per mode
   ├── books_base.jsonl.zst      →  Stake Engine  (presentation)  ─┐
   ├── lookUpTable_base_0.csv    →  Stake Engine  (weights)        ├─ ONE artifact set
   └── index.json                →  Stake Engine  (manifest)      ─┘
          │
          └── build_merkle.py  →  leaves = keccak256(abi.encode(
                                       uint32  simId,
                                       uint64  cumWeightLo,     // inclusive
                                       uint64  cumWeightHi,     // exclusive
                                       uint32  payoutMultE2))
                               →  bytes32 lookupRoot            →  SlotSpinV2.sol
                               →  bytes32 booksRoot (keccak of the .zst)  →  SlotSpinV2.sol
```

### Contract-side round

| Phase | Actor | Call | Gas | Latency |
|-------|-------|------|-----|---------|
| once per game version | owner | `setMode(modeId, lookupRoot, booksRoot, totalWeight, costMultE2, maxWinE2)` | ~110 000 | — |
| once per 1e6 spins | oracle | `commitChainRoot(bytes32 chainHead)` (hash chain, 2.6) | ~44 200 | — |
| per spin | player | `placeBet(modeId, clientSeed, {value})` | ~107 250 | 2 s |
| per spin | **anyone** | `settle(betId, serverSeedPreimage, simId, payoutMultE2, bytes32[] proof)` | ~96 300 | 2 s |
| fallback | player | `refund(betId)` after `revealTimeout` | ~45 600 | — |

`settle` verification chain, all of it on-chain and permissionless [DERIVED]:

```solidity
// 1. hash-chain reveal (replaces per-bet commit)
require(keccak256(abi.encodePacked(preimage)) == chainHead, "bad reveal");
chainHead = preimage;                                   //  36 gas + 2 900

// 2. derive the round seed  — byte-identical to provableRng.ts deriveSeed()
bytes32 seed = keccak256(abi.encodePacked(preimage, b.clientSeed, uint64(betId)));
//   32 B + 4 B + 8 B = 44 B = 2 words → 30 + 12 = 42 gas

// 3. 64-bit draw with rejection, matching the JS stream word order
bytes32 s0 = keccak256(abi.encodePacked(seed));         //  36 gas
uint64  w  = uint64(uint256(s0) >> 192);                //  first 8 bytes, big-endian
uint256 limit = type(uint64).max - (type(uint64).max % totalWeight);
require(w < limit, "redraw");                           //  p(fail) < 1.23e-8
uint64  r  = uint64(w % totalWeight);

// 4. the drawn value must fall in the claimed leaf's weight interval
require(cumLo <= r && r < cumHi, "wrong leaf");

// 5. merkle inclusion — depth 20 for 1e6 sims
bytes32 leaf = keccak256(abi.encode(simId, cumLo, cumHi, payoutMultE2));
require(MerkleProof.verify(proof, lookupRoot, leaf), "bad proof");  // ~13 600 gas

// 6. payout, integer only
uint256 payout = (uint256(b.amount) * payoutMultE2) / 100;   // floor
require(payoutMultE2 <= maxWinE2, "cap");
```

Properties this buys:

| Property | Before | After |
|----------|--------|-------|
| Who can settle | oracle only | anyone holding the preimage + proof |
| Oracle tail-censorship | 96.5 % → 77.2 % attack | **impossible** — player self-settles |
| Txs per spin | 3 | 2 |
| On-chain math port needed | full engine | none — table lookup |
| Presentation verifiability | none | `booksRoot` lets a player prove their event stream came from the published `.zst` |
| Stake Engine artifact reuse | none | 100 % — the same CSV feeds both |
| Extra gas vs current settle | — | +13 600 (proof) −22 100 (no per-bet seed slot) = **−8 500** |

### Two deployments, one codebase

| Layer | Stake Engine build | On-chain build |
|-------|-------------------|----------------|
| Math artifacts | `books_*.jsonl.zst`, `lookUpTable_*.csv`, `index.json` | **same files**, plus `lookupRoot` |
| RNG | RGS-internal, weighted table draw | keccak hash-chain + 64-bit draw over the same weights |
| Wallet | operator via `/wallet/*` | `SlotVault` |
| Round close | `/wallet/end-round` | `settle` / `refund` |
| Resume | `/bet/event` cursor | `Bet.status == PLACED` is itself the cursor |
| Replay | `GET /bet/replay/...` | `simId` + `booksRoot` |
| Frontend | one PixiJS app, RGS adapter | same app, chain adapter |

The adapter boundary is a single interface: `spin(mode, betAmount) → { simId, payoutMultE2, events[] }`. Everything above it (reels, timing, sound, win tiers) is shared.

### Latency mitigation

| Step | Time | What the player sees |
|------|------|----------------------|
| t=0 | player presses spin | reels start |
| t≈40–120 ms | oracle returns EIP-712-signed `{betId, simId, payoutMultE2, deadline}` | reels are still spinning |
| t≈600 ms | first reel stops | outcome already known to the client |
| t≈2 000 ms | presentation ends | |
| t≈2–6 s (async) | `placeBet`+`settle` land on-chain | balance updates; a "settled ✓ 0x…" chip appears |

The signed receipt is the UX contract; the chain is the audit trail. If the chain disagrees with the receipt, the receipt is on-chain-actionable evidence against the oracle (slash its bond). Dispute window: **300 s** [ESTIMATE], long enough for 150 BASE blocks.

## 3.8 Byte-exact cross-language encoding — the hard requirements

The owner's note that "the game rules must match the Solidity contract byte for byte" reduces to six concrete rules. Every one of them is a place where a naive JS/Python/Solidity port silently diverges.

### R1 — No floating point anywhere on the money path

| Quantity | Wrong | Right | Scale |
|----------|-------|-------|-------|
| payout multiplier | `11.5` | `1150` (`uint32`) | 1e2 — matches Stake Engine book format [10] |
| RTP | `0.9670` | `9670` (`uint16`) | 1e4 |
| bet / payout | `0.1 ETH` | `100000000000000000n` wei (`uint128`) | 1e18 |
| symbol weight | `0.0413` | `199895486317` (`uint64`) | raw integer, table-relative [10] |
| multiplier ladder | `[2,3,4,5,10,20,50]` | same — already integers | 1 |

JS: **BigInt for anything ≥ 2^53**. `1e18 > 9 007 199 254 740 991`, so `Number` loses wei precision at the 4th significant figure of an ETH amount [MEASURED] [41]. Python: native `int` is arbitrary-precision, safe. Solidity: `uint256`, safe.

Division rule: **always floor, never round-half-*anything***. `payoutWei = betWei * payoutMultE2 / 100` — Solidity `/` truncates toward zero, Python `//` floors, JS BigInt `/` truncates toward zero. For non-negative operands all three agree. Never use Python `/` (true division) or JS `Math.round`.

### R2 — Canonical serialisation for every hashed struct

| Encoding | Deterministic across languages? | Collision-safe? | Verdict |
|----------|--------------------------------|-----------------|---------|
| `JSON.stringify(obj)` (current `hash.ts`) | **no** — key order is insertion order, number formatting is locale/spec-dependent, no bigint support without a replacer | n/a | **remove** |
| `abi.encodePacked(dynamic, dynamic)` | yes | **no** — `("a","bc") == ("ab","c")` [29][30] | only for all-fixed-width tuples |
| `abi.encode(fixedTuple)` | yes — every field 32-byte left-padded | yes | **use this** |
| RLP | yes | yes | fine, but no native Solidity encoder |

Mandated result hash:

```solidity
bytes32 resultHash = keccak256(abi.encode(
    uint64  betId,
    uint64  serverSeedId,
    bytes32 clientSeed,
    uint8   mode,
    uint128 betWei,
    uint32  simId,
    uint32  payoutMultE2,
    bytes32 boardHash            // keccak256(abi.encodePacked(uint8[] symbols)) — fixed width, safe
));
// 8 fields × 32 B = 256 B  →  keccak gas = 30 + 6×8 = 78
```

JS equivalent must use `viem.encodeAbiParameters` / `ethers.AbiCoder.defaultAbiCoder().encode` with the identical type list. Python: `eth_abi.encode`. Do not hand-roll.

The existing `deriveSeed` is already byte-safe because every field is fixed-width [MEASURED] [36]:

| Language | Expression | Bytes |
|----------|-----------|-------|
| TS | `buf = serverSeed(32) ‖ setUint32(clientSeed) ‖ setBigUint64(nonce)`; `keccak_256(buf)` | 32+4+8 = 44 |
| Solidity | `keccak256(abi.encodePacked(bytes32 serverSeed, uint32 clientSeed, uint64 nonce))` | 44 |
| Python | `keccak(seed + clientSeed.to_bytes(4,'big') + nonce.to_bytes(8,'big'))` | 44 |

`DataView.setUint32/setBigUint64` default to **big-endian** (`littleEndian` defaults to `false`) — this is the one place the current code is accidentally correct and must be documented so nobody "fixes" it.

### R3 — Identical RNG-to-outcome mapping

The current bridge does `random() = v / 2^32` and hands a float to `LF.RNG.int()` / `weightedPick()` [MEASURED] [38]. `v/2^32` is exact in float64, but `Math.floor(random() * n)` is **not** reproducible in Solidity. Replace the whole surface with three integer primitives:

| Primitive | JS (BigInt) | Python | Solidity | Constraint |
|-----------|-------------|--------|----------|-----------|
| `nextWord32()` | `BigInt(u32be(state, off))` | `int.from_bytes(state[off:off+4],'big')` | `uint32(uint256(state) >> (224 - 32*i))` | consume 8 words per keccak, then `state = keccak(state)` |
| `int(n)` | `Number((v * BigInt(n)) >> 32n)` | `(v * n) >> 32` | `(uint256(v) * n) >> 32` | `n < 2^32` |
| `weightedPick(cum[], W)` | `r = (v64 % W)`, first `i` with `cum[i] > r` | same | same | `W < 2^64`, rejection bound as in 2.3; **`>` not `>=`** |

Tie-breaking, iteration direction and the `>` vs `>=` comparison must be written down once and asserted in a differential test.

### R4 — Deterministic iteration order

| Hazard | Fix |
|--------|-----|
| `for (const k in obj)` / `Object.keys()` order | never iterate objects; use arrays with fixed index meaning |
| Python `set` iteration | use `sorted(list)` or fixed tuples |
| Solidity has no maps to iterate | forces you into the array form anyway — let it |
| Symbol identity | integer symbol IDs (`0..N-1`), never strings, in anything hashed |
| Cluster / flood-fill visit order | fix scan order explicitly: row-major, `for r in 0..rows-1: for c in 0..cols-1` |

### R5 — No implicit numeric formatting

| Banned | Why |
|--------|-----|
| `toFixed()`, `toPrecision()` | rounding mode differs from Python's banker's rounding |
| `toLocaleString()` | separators |
| `String(1e21)` → `"1e+21"` | JS switches to exponential at ≥ 1e21 |
| Python `repr(float)` | shortest-round-trip, differs from JS in edge cases |
| Solidity string concat of numbers | no native path; do not try |

Integers only, as decimal strings if a string is unavoidable.

### R6 — Differential test harness (the only proof that R1–R5 hold)

| Test | Inputs | Assertion | Count |
|------|--------|-----------|-------|
| keccak parity | random byte strings 0–512 B | `vendor/keccak256.js == @noble == solidity keccak256` | 480 already done [38], extend to 5 000 |
| `deriveSeed` parity | random (seed, clientSeed, nonce) | JS == Python == Solidity `view` fn | 10 000 |
| word-stream parity | first 4 096 words from 1 000 seeds | JS == Python == Solidity | 4 096 000 words |
| `int(n)` parity | n ∈ {2,3,5,7,12,20,49,52,240,380,1e6} | all three floors identical | 1e6 per n |
| `weightedPick` parity | the real `lookUpTable_*.csv` | selected `simId` identical | 1e6 |
| RTP parity | `LF.Math.playSpinX` under `Math.random` vs the keccak stream | χ² over 200 payout buckets, p > 0.01 | 1e7 spins (χ² already passed at an unstated N [38] — re-run at 1e7 and record N) |
| end-to-end | full spin → `resultHash` | JS == Python == on-chain `settle` accepts | 100 000 |

## 3.9 Where the two models conflict — explicit

| # | Conflict | Stake Engine requires | Chain requires | Reconcilable? | How |
|---|----------|----------------------|----------------|---------------|-----|
| 1 | **Randomness authority** | RGS draws the book server-side; the API has **no** seed, hash, nonce or cursor field anywhere in the schema [2] | player-supplied `clientSeed` + pre-published `serverSeedHash` | **no** | ship two builds; the SE build is *audited-fair*, the chain build is *provably-fair*. Do not claim provable fairness on the SE version. |
| 2 | **Custody** | operator wallet is the source of truth; `/wallet/play` debits | `SlotVault` is the source of truth | **no** | separate deployments; never let one round touch both |
| 3 | **Latency** | HTTPS POST, ~40–200 ms; UKGC floor 2 500 ms | 2 blocks = 4 000 ms on BASE | yes | EIP-712 signed receipt at t≈100 ms, chain settles async |
| 4 | **Statelessness** | "each bet independent of previous outcomes"; no continuation/cashout [9] | commit→place→settle is inherently 2-phase, plus a refund path | yes | the *math* stays stateless; the *settlement* is stateful. Keep the two layers apart and the guideline is satisfied. |
| 5 | **Hash chain / seed rotation** | no seed concept at all | needs a chain head and rotation policy | yes | chain-only feature |
| 6 | **Post-release immutability** | math changes forbidden after approval [9] | merkle root is immutable by construction | **aligned** | one root per game version; a math change is a new `modeId` |
| 7 | **Money scale** | 1e6 = $1.00, `uint`; `payout` is a **float with 2 dp** — the only float in the API [2] | 1e18 wei, `uint128/256` | yes | never trust `round.payout`; recompute from `payoutMultiplier` integer |
| 8 | **Max win** | per-mode `max_win` (5 000x in the sample), enforced by the sim quota | `MAX_WIN_MULTIPLIER = 10 000` hard revert | yes but fragile | assert `maxWinE2 == mode.max_win × 100` in CI; a mismatch turns a jackpot into a forced refund |
| 9 | **Buy modes** | `costMultiplier` 100x / 200x, charged as `bet × cost` | contract caps against `msg.value`, which already includes the cost multiplier | **bug** | store `costMultE2` on-chain and cap against the base bet |
| 10 | **Bonus resume** | `auto_close_disabled = True`, `/bet/event` cursor, round stays open | one `settle` closes everything atomically; there is no mid-round state | yes | on-chain, the whole feature resolves in one `simId`; resume is a client-side replay of the already-settled event array |
| 11 | **Min bet** | `minBet = 100000` = $0.10 [1] | economically needs ≥ $0.81 (gas floor) or ≥ $8.14 (typical gas) | **no** | on-chain build must raise `minBet` by 8–80× or batch |
| 12 | **Bankroll** | operator's balance sheet, effectively unbounded | vault with a hard `B/10 000` naive cap, `B/231 997` at ¼-Kelly | **no** | on-chain max bet is bankroll-derived, not config-derived; publish it live |
| 13 | **Jackpots** | explicitly forbidden [9] | trivially implementable on-chain and a big draw | **no** | do not ship a jackpot on the SE build |
| 14 | **Replay** | mandatory `GET /bet/replay/...` [8] | `simId` + `booksRoot` gives the same thing | **aligned** | one replay implementation serves both |

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "rgs": {
    "endpointAuthenticate": "/wallet/authenticate",
    "endpointBalance": "/wallet/balance",
    "endpointPlay": "/wallet/play",
    "endpointEndRound": "/wallet/end-round",
    "endpointEvent": "/bet/event",
    "endpointAction": "/bet/action",
    "endpointReplay": "/bet/replay/{game}/{version}/{mode}/{event}",
    "endpointSearch": "/game/search",
    "endpointSessionStart": "/session/start",
    "transportProtocol": "https",
    "methodPlay": "POST",
    "methodReplay": "GET",
    "apiAmountMultiplier": 1000000,
    "bookAmountMultiplier": 100,
    "smallestFiatUnit": 0.01,
    "bookToApiFactor": 10000,
    "weiPerEther": 1000000000000000000,
    "refMinBetApi": 100000,
    "refMaxBetApi": 1000000000,
    "refStepBetApi": 100000,
    "refDefaultBetLevelApi": 1000000,
    "mostUsedBetIndexes": [0,2,5,7,10,13,15,16,20,23,25,26,28,29,30,32,36,37,38],
    "turboTimeScale": 2,
    "normalTimeScale": 1,
    "jurisdictionFlags": ["socialCasino","disabledFullscreen","disabledTurbo","disabledSuperTurbo","disabledAutoplay","disabledSlamstop","disabledSpacebar","disabledBuyFeature","displayNetPosition","displayRTP","displaySessionTimer","minimumRoundDuration"],
    "ukgcMinimumRoundDurationMs": 2500,
    "statusCodes": ["SUCCESS","ERR_VAL","ERR_SCR","ERR_OPT","ERR_IPB","ERR_IS","ERR_ATE","ERR_GLE","ERR_LOC","ERR_BNF","ERR_BE","ERR_UE","ERR_GE","ERR_MAINTENANCE"],
    "rollbackStatusCodes": ["ERR_UE"],
    "machineStates": ["rendering","idle","bet","autoBet","resumeBet"],
    "betMachineStates": ["fetching","play","ending","checkSpaceHold","end"],
    "resumeMachineStates": ["resumeGame","play","ending","end"],
    "endRoundTimingNoWin": "never-client",
    "endRoundTimingSingleWin": "newGame",
    "endRoundTimingBonusWin": "endGame",
    "eventCursorFormat": "stringified-state-index",
    "urlParamsPlay": ["sessionID","rgs_url","lang","currency","device","social"],
    "urlParamsReplay": ["replay","game","version","mode","event","amount","lang","device","social","rgs_url","currency"],
    "langFallback": "en",
    "langRemapBrToPt": true
  },
  "mathFiles": {
    "manifestName": "index.json",
    "booksName": "books_{mode}.jsonl.zst",
    "lookupName": "lookUpTable_{mode}_0.csv",
    "lookupColumns": ["simulationId","weightUint64","payoutMultiplierE2"],
    "payoutMultiplierScale": 100,
    "payoutMultiplierMaxFor10000x": 1000000,
    "weightType": "uint64",
    "publishDir": "library/publish_files",
    "simsDebug": 100,
    "simsIterate": 10000,
    "simsProduction": 1000000,
    "threadsDebug": 1,
    "threadsProduction": 20,
    "refRtp": 0.9670,
    "refWincapX": 5000,
    "refReels": 5,
    "refRows": 3,
    "refPaylines": 20,
    "quotaWincap": 0.001,
    "quotaFreegame": 0.1,
    "fsTriggerBase": { "3": 8, "4": 12, "5": 15 },
    "fsTriggerRetrigger": { "2": 3, "3": 5, "4": 8, "5": 12 },
    "freeGameMultWeights": { "2": 60, "3": 80, "4": 50, "5": 20, "10": 15, "20": 10, "50": 5 },
    "wincapMultWeights": { "2": 10, "3": 20, "4": 50, "5": 60, "10": 100, "20": 90, "50": 50 },
    "wincapReelWeights": { "FR0": 1, "WCAP": 5 },
    "betModeCostMultipliers": { "BASE": 1.0, "ANTE": 1.2, "SUPERANTE": 5, "SUPERSPIN": 25, "BONUS": 100, "SUPER": 200 }
  },
  "provablyFair": {
    "prf": "HMAC-SHA256",
    "hmacKey": "serverSeed",
    "hmacMessageTemplate": "{clientSeed}:{nonce}:{cursorRound}",
    "digestBytes": 32,
    "bytesPerFloat": 4,
    "floatsPerBlock": 8,
    "byteOrder": "big-endian",
    "floatFormula": "sum(byte[i] / 256^(i+1)) for i in 0..3",
    "floatMax": 0.9999999997671694,
    "intFormula": "floor(min + f * max)",
    "commitmentHash": "SHA-256",
    "nonceStart": 0,
    "cursorStart": 0,
    "nonceHardCeiling": 9007199254740991,
    "rotateOnNoUnfinishedGamesOnly": true,
    "nonceResetsOnRotation": true,
    "seedsPreCommittedAhead": 2,
    "maxBetsPerServerSeed": 100000,
    "maxSeedAgeHours": 24,
    "nextServerSeedFormula": "SHA256(serverSeed + ':' + salt)",
    "nextClientSeedFormula": "MD5(clientSeed + ':' + salt)",
    "hashChainDefaultCount": 1000000,
    "hashChainDirection": "reverse-generate-forward-reveal",
    "scalingBiasFor1e6Outcomes": 0.00023,
    "requiredBitsForStakeEngineLookup": 64,
    "rejectionBoundFormula": "2^64 - (2^64 % totalWeight)",
    "expectedRejectionRate": 1.23e-8
  },
  "ownerContracts": {
    "maxWinMultiplier": 10000,
    "revealTimeoutSeconds": 3600,
    "revealTimeoutMinSeconds": 600,
    "revealTimeoutMaxSeconds": 86400,
    "nextServerSeedIdStart": 1,
    "nextBetIdStart": 1,
    "modeEnum": { "BASE": 0, "BOOST": 1, "BUY3": 2, "BUY4": 3 },
    "modeCostMultiplier": { "BASE": 1, "BOOST": 3, "BUY3": 100, "BUY4": 200 },
    "statusEnum": { "NONE": 0, "COMMITTED": 1, "PLACED": 2, "SETTLED": 3, "REFUNDED": 4 },
    "chainIdBaseMainnet": 8453,
    "chainIdBaseSepolia": 84532,
    "betStructSlots": 3,
    "serverSeedStructSlots": 3,
    "clientSeedBits": 32,
    "recommendedClientSeedBits": 256,
    "rngStreamWordBits": 32,
    "rngStreamWordsPerKeccak": 8,
    "deriveSeedLayoutBytes": [32, 4, 8],
    "deriveSeedEndianness": "big"
  },
  "gasModel": {
    "txBase": 21000,
    "calldataZeroByte": 4,
    "calldataNonZeroByte": 16,
    "sstoreZeroToNonzeroCold": 22100,
    "sstoreNonzeroToNonzeroCold": 5000,
    "sstoreNonzeroToNonzeroWarm": 2900,
    "sloadCold": 2100,
    "sloadWarm": 100,
    "keccakBase": 30,
    "keccakPerWord": 6,
    "logBase": 375,
    "logPerTopic": 375,
    "logPerDataByte": 8,
    "callWithValue": 9000,
    "coldAccountAccess": 2600,
    "ecrecover": 3000,
    "gasCommitServerSeed": 76300,
    "gasPlaceBet": 107250,
    "gasSettleNoVault": 82700,
    "gasSettleWithVault": 98700,
    "gasRefund": 45600,
    "gasPerSpin3Tx": 266250,
    "gasPerSpin2Tx": 189950,
    "gasPerSpinMerkleSettle": 203500,
    "gasPerSpinBatched50": 131000,
    "gasPerSpinChannel": 12000,
    "gasMerkleProofDepth16": 11000,
    "gasMerkleProofDepth18": 12200,
    "gasMerkleProofDepth20": 13600,
    "gasRngPerUint32Word": 6.4,
    "gasDeriveSeed": 42
  },
  "baseChain": {
    "minBaseFeeGwei": 0.005,
    "typicalBaseFeeGwei": 0.1,
    "congestedBaseFeeGwei": 0.5,
    "blockTimeSeconds": 2,
    "blocksPerHour": 1800,
    "elasticityMultiplier": 6,
    "baseFeeChangeDenominator": 125,
    "maxBaseFeeIncreasePctPerBlock": 4,
    "baseFeeDoublingSeconds": 36,
    "l1DataFeeUsdPerTxLow": 0.0002,
    "l1DataFeeUsdPerTxHigh": 0.002,
    "roundCostUsd_005gwei_eth3000": 0.00285,
    "roundCostUsd_05gwei_eth3000": 0.0285,
    "roundCostUsd_10gwei_eth3000": 0.0570,
    "roundCostUsd_50gwei_eth3000": 0.285,
    "minViableBetUsd_005gwei": 0.81,
    "minViableBetUsd_05gwei": 8.14,
    "minViableBetUsd_10gwei": 16.29,
    "gasBudgetTargetPctOfGgr": 10,
    "onchainRoundLatencyMs": 4000,
    "signedReceiptLatencyMsLow": 40,
    "signedReceiptLatencyMsHigh": 120,
    "disputeWindowSeconds": 300
  },
  "vrf": {
    "chainlinkCoordinatorBase": "0xd5D517aBE5cF79B7e95eC98dB0f0277788aFF634",
    "chainlinkKeyHash2Gwei": "0x00b81b5a830cb0a4009fbd8904de511e28631e62ce5ad231373d3cdad373ccab",
    "chainlinkKeyHash30Gwei": "0xdc2f87677b01473c763cb0aee938ed3341512f6057324a584e5944e786144d70",
    "premiumPctNative": 60,
    "premiumPctLink": 50,
    "maxCallbackGas": 2500000,
    "minConfirmations": 0,
    "maxConfirmations": 200,
    "maxWordsPerRequest": 500,
    "coordinatorOverheadGasLink": 112000,
    "coordinatorOverheadGasNative": 90000,
    "coordinatorOverheadGasPerWord": 435,
    "wrapperOverheadGas": 13400,
    "estimatedCostUsdPerSpin_05gwei_eth3000": 0.0456
  },
  "bankroll": {
    "rtp": 0.965,
    "houseEdge": 0.035,
    "bodyVariance": 100,
    "capRtpFraction10000x": 0.20,
    "pCap10000x": 0.0000193,
    "oneInN10000x": 51813,
    "variance10000x": 2030,
    "fullKellyDivisor10000x": 57999,
    "quarterKellyDivisor10000x": 231997,
    "naiveContractDivisor10000x": 10000,
    "fullKellyDivisor5000x": 23543,
    "quarterKellyDivisor5000x": 94171,
    "fullKellyDivisor25000x": 175175,
    "fullKellyDivisor50000x": 416424,
    "maxWinAsPctOfVaultAtQuarterKelly": 4.31,
    "censoredRtpIfCapSuppressed": 0.77202,
    "rtpTheftPoints": 19.3,
    "maxOpenExposureBps": 3000,
    "deadSharesOnFirstDeposit": 1000
  },
  "encoding": {
    "moneyType": "uint128-wei",
    "payoutMultiplierType": "uint32-e2",
    "rtpType": "uint16-e4",
    "weightType": "uint64",
    "divisionMode": "floor",
    "jsNumericType": "BigInt",
    "jsMaxSafeInteger": 9007199254740991,
    "resultHashEncoder": "abi.encode",
    "resultHashFields": ["uint64 betId","uint64 serverSeedId","bytes32 clientSeed","uint8 mode","uint128 betWei","uint32 simId","uint32 payoutMultE2","bytes32 boardHash"],
    "resultHashKeccakGas": 78,
    "packedEncodeAllowedOnlyForFixedWidth": true,
    "intPrimitiveFormula": "(v * n) >> 32",
    "weightedPickComparison": "cum[i] > r",
    "gridScanOrder": "row-major",
    "symbolIdType": "uint8",
    "bannedFunctions": ["toFixed","toPrecision","toLocaleString","Math.round","JSON.stringify-for-hashing","Object.keys-iteration","python-true-division"],
    "diffTestKeccakVectors": 5000,
    "diffTestDeriveSeed": 10000,
    "diffTestStreamWords": 4096000,
    "diffTestWeightedPick": 1000000,
    "diffTestRtpSpins": 10000000,
    "diffTestEndToEnd": 100000,
    "chiSquareBuckets": 200,
    "chiSquarePThreshold": 0.01
  },
  "recommendedArchitecture": {
    "settlementModel": "merkle-committed-lookup-table",
    "leafEncoder": "keccak256(abi.encode(uint32 simId, uint64 cumLo, uint64 cumHi, uint32 payoutMultE2))",
    "merkleLeavesPerMode": 1000000,
    "merkleDepth": 20,
    "seedModel": "reverse-generated-hash-chain",
    "seedChainLength": 1000000,
    "settlePermission": "permissionless",
    "receiptStandard": "EIP-712",
    "receiptFields": ["betId","simId","payoutMultE2","deadline"],
    "txPerSpin": 2,
    "adapterInterface": "spin(mode, betAmount) -> { simId, payoutMultE2, events[] }",
    "sharedArtifacts": ["books_{mode}.jsonl.zst","lookUpTable_{mode}_0.csv","index.json"],
    "onchainExtraArtifacts": ["lookupRoot","booksRoot","totalWeight","costMultE2","maxWinE2"]
  }
}
```

---

## GAPS

- **`round.state` element schema is game-defined and undocumented.** The RGS OpenAPI types it as `unknown[]`. The `reveal`/`winInfo`/`setWin`/`setTotalWin`/`finalWin` names come from the mintlify mirror of the math-sdk concepts page, not from the RGS spec. Settled by: dumping a real `/wallet/play` response from a Stake Engine sandbox session, or reading `apps/lines/src/game/typesBookEvent.ts` in `StakeEngine/web-sdk` (I listed the path but did not fetch the file).
- **Total weight sum of a real lookup table is unknown.** Only 3 rows of one table are published (`199895486317`, `25668581149`, `126752606`). Whether the RGS normalises to a fixed denominator (2^64? 1e12?) or just sums the column decides whether a 64-bit draw is always sufficient. Settled by: generating `lookUpTable_base_0.csv` from `math-sdk` `run.py` at 1e6 sims and summing column 2.
- **Whether `/wallet/play` is idempotent under retry.** `ERR_BE` implies a duplicate `/play` while a bet is open fails, but the behaviour of an identical `/play` retried after a network timeout (where the first may have landed) is not documented. This is the classic double-debit hazard. Settled by: an operator sandbox test with a forced TCP reset mid-request.
- **Exact `minimumRoundDuration` values per jurisdiction.** The field exists in the config schema; the 2 500 ms UK figure comes from UKGC's 2021 speed-of-play rule, not from Stake Engine. Settled by: authenticating against the RGS with a UK-flagged test session and reading `config.jurisdiction`.
- **RGS-side RNG.** Nothing published describes how the RGS picks a row from the weights CSV — PRNG family, seeding, whether it is auditable. Consequence: a Stake Engine game cannot be described as provably fair. Settled by: a Stake Engine technical-integration document or a statement from their team.
- **`/bet/action` semantics.** The schema documents `BET` (extra debit to operator) vs `DECISION` (pass-through) but not what the RGS does to `round.state` afterwards, nor whether the action is recorded for replay. Settled by: a sample game that uses it (none of the six sample apps do).
- **Approval-side RTP and max-win limits.** The public approval-guidelines page carries only qualitative rules. Whether Stake Engine enforces an RTP band (e.g. 94–97 %) or a hard win-cap ceiling is unknown. Settled by: the Admin Control Panel's upload validator error messages, or a direct question to the Stake Engine team.
- **Publish-file size limits.** A 1e6-sim `books_base.jsonl.zst` is plausibly 10–50 MB [ESTIMATE] but no documented ceiling exists. Settled by: an ACP upload attempt.
- **BASE L1 data (blob) fee per transaction.** I have the L2 execution model exactly, but the L1 component is a live function of `baseFeeScalar()`/`blobBaseFeeScalar()` and the current blob base fee. The $0.0002–$0.002 range is an estimate. Settled by: calling the `GasPriceOracle` predeploy at `0x420...000F` on BASE and reading the scalars alongside a real `getL1Fee(bytes)` for an encoded `settle` calldata.
- **Pyth Entropy fee on BASE.** The docs route all numbers through the live `getFeeV2()` call; the chainlist table did not render. Settled by: an `eth_call` to the BASE Entropy contract.
- **φ (the fraction of RTP delivered at the win cap) for the owner's actual math.** I used 0.20 for a 10 000x game, which is a typical modern-slot figure but an estimate. Every Kelly number in 3.6 scales linearly with it. Settled by: summing `weight × payoutMultiplier` for rows where `payoutMultiplier == 1000000` in the real lookup table and dividing by the total.
- **σ²_body (non-cap payout variance).** Assumed 100. For a tumble/cluster game with a 64x global multiplier it could be 300+. Settled by: computing `Σ w_i (x_i - RTP)² / Σ w_i` over the real lookup table.
- **Whether the owner's engine already caps `totalX` before or after the multiplier ladder.** `INTEGRATION.md` says `engine._settleWin()` caps `totalX` at `MAX_WIN_X`, which guarantees the contract cap holds — but only if the cap is applied *after* all multipliers and *with* floor rounding. Settled by: reading `src/engine.js` `_settleWin` (not in scope of the files I was pointed at).
- **The χ² test already run on `ProvableRNG` vs `Math.random`.** `INTEGRATION.md` records "χ²-Test bestanden" without N, bucket count, or p-value. A pass at N=1e4 proves nothing about the tail. Settled by: re-running at 1e7 spins with 200 buckets and recording the statistic.
- **Gas figures are hand-derived, not measured.** Every number in 3.4 is opcode-level arithmetic, not a `forge test --gas-report`. Expect ±15 % from compiler-generated bounds checks, memory expansion and dispatch. Settled by: compiling `SlotSpin.sol` with `solc 0.8.24 --optimize --optimize-runs 200` and running Foundry gas snapshots against a BASE fork.

---

## Sources

1. https://stakeengine.github.io/math-sdk/rgs_docs/RGS/
2. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/packages/rgs-fetcher/src/schema.ts (and `rgsFetcher.ts`)
3. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/packages/rgs-requests/src/rgs-requests.ts
4. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/packages/constants-shared/bet.ts
5. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/packages/utils-xstate/src/createPrimaryMachines.ts (5b: `createIntermediateMachineBet.ts`, 5-const: `constants.ts`)
6. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/packages/utils-xstate/src/createIntermediateMachineResumeBet.ts
7. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/packages/state-shared/src/stateUrl.svelte.ts (and `stateBet.svelte.ts`, `constants.ts`)
8. https://stake-engine.com/docs/approval-guidelines/game-replay-requirements
9. https://stake-engine.com/docs/approval-guidelines
10. https://stakeengine.github.io/math-sdk/rgs_docs/data_format/
11. https://mintlify.wiki/StakeEngine/math-sdk/concepts/game-format
12. https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/configuration_section/betmode_overview/
13. https://raw.githubusercontent.com/StakeEngine/math-sdk/main/src/config/betmode.py
14. https://raw.githubusercontent.com/StakeEngine/math-sdk/main/games/0_0_lines/game_config.py
15. https://stakeengine.github.io/math-sdk/math_docs/quickstart/
16. https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/repeat_info/
17. https://github.com/provableio/provable-core — `utils.js`, `provable.js`, `hashChain.js`, `README.md` (MIT)
18. https://github.com/rakestake/provably-fair-verifier
19. https://intercom.help/thrill/en/articles/12117573-provably-fair-implementation
20. https://help.stake.us/en/articles/7918826-verifying-game-results
21. https://stake.us/provably-fair/conversions (byte→float worked example, retrieved via search index; direct fetch 403)
22. https://docs.chain.link/vrf/v2-5/billing
23. https://docs.chain.link/vrf/v2-5/supported-networks
24. https://docs.pyth.network/entropy/fees and https://docs.pyth.network/entropy/chainlist
25. https://docs.base.org/base-chain/network-information/network-fees
26. https://github.com/wolflo/evm-opcodes/blob/main/gas.md
27. https://eips.ethereum.org/EIPS/eip-4399
28. https://eprint.iacr.org/2025/037.pdf — Forking the RANDAO
29. https://docs.soliditylang.org/en/latest/abi-spec.html
30. https://www.nethermind.io/blog/understanding-hash-collisions-abi-encodepacked-in-solidity
31. https://eips.ethereum.org/EIPS/eip-7920
32. https://www.gamblingcommission.gov.uk/consultation-response/online-games-design-and-reverse-withdrawals/summary-of-responses-introducing-speed-of-play-limits
33. https://basescan.org/gastracker
34. `C:\Users\noski\Desktop\SLOT 1\onchain\contracts\SlotSpin.sol`
35. `C:\Users\noski\Desktop\SLOT 1\onchain\contracts\SlotVault.sol` and `ISlotVault.sol`
36. `C:\Users\noski\Desktop\SLOT 1\onchain\src\provableRng.ts`
37. `C:\Users\noski\Desktop\SLOT 1\onchain\src\hash.ts`, `types.ts`, `spinClient.ts`
38. `C:\Users\noski\Desktop\SLOT 1\onchain\INTEGRATION.md` and `README.md`
39. https://stakeengine-ts-client.mintlify.app/api/rgs-client
40. https://github.com/Raw-Fun-Gaming/stake-engine-client
41. https://rareskills.io/post/solidity-fixed-point
