# 04 — Other Modern Studios + Verified Stake Engine Catalogue

Scope: 2021+ releases only. Pre-2021 titles (Jammin' Jars 2018, Razor Shark 2019, Fat Rabbit 2018, Wild Swarm 2018, Star Spell 2020, PopRocks 2020) are excluded from the tables except where a 2021+ sequel inherits their math.

Confidence tags: **[MEASURED]** = read from a real spec/SDK source file. **[OBSERVED]** = from a review/spec sheet with stated stats. **[DERIVED]** = computed by me from MEASURED inputs. **[ESTIMATE]** = informed guess, not fact.

---

## 0. VERIFICATION TASK 1 — "Paperclip Gaming"

**Verdict: the studio is real. The owner did not misremember the name.**

| Field | Value | Confidence |
|---|---|---|
| Legal/trading name | Paperclip Gaming | [OBSERVED] [30][31] |
| Founded | 2025 | [OBSERVED] [30] |
| Licence | Curaçao | [OBSERVED] [30] |
| RNG certification | iTechLabs | [OBSERVED] [30] |
| Distribution | Stake-exclusive, routed through Stake Engine RGS | [OBSERVED] [30] |
| Catalogue size | 58 slots, 32 of them released in 2026 | [OBSERVED] [30] |
| Own site game count | 25 games listed (20 slots + 5 crash) on the studio's own `/games` page | [MEASURED] [31] |
| Published RTP range | 93.0% – 97.5% across own site listings | [MEASURED] [31] |
| Typical max win | 5,000x – 50,000x | [OBSERVED] [30][31] |
| Notable launch | Deadspin Bonanza and Scroll Keeper; Scroll Keeper reported >1,000,000 bets in launch week | [OBSERVED] [27] |

Paperclip Gaming's own published numbers (their site, not a review aggregator):

| Title | Type | RTP | Max win | Confidence |
|---|---|---|---|---|
| Dragonspire | slot | 97.5% | — | [MEASURED] [31] |
| Manor Gray | slot | 97.0% | — | [MEASURED] [31] |
| Witchy Wilds | slot | 97.0% | — | [MEASURED] [31] |
| Xmas Link | slot | 96.5% | — | [MEASURED] [31] |
| Candy Rush | slot | 96.4% | — | [MEASURED] [31] |
| Solar Eclipse | slot | 96.0% | — | [MEASURED] [31] |
| Eggventure | slot | 96.0% | 10,000x | [MEASURED][OBSERVED] [31][30] |
| Pigeon Mail | slot | 96.0% | — | [MEASURED] [31] |
| Round Robin | slot | 96.0% | — | [MEASURED] [31] |
| Afternoon Nap | slot | 96.01% | 10,000x | [OBSERVED] [30] |
| Candy Party | slot | 95.96% | 5,000x | [MEASURED][OBSERVED] [31][30] |
| Minedrop | slot | 95.0% | 5,000x | [MEASURED] [31] |
| Minedrop 2 | slot | — | 50,000x | [OBSERVED] [30] |
| Knight Shift | slot | 94.0% | — | [MEASURED] [31] |
| Konbini | slot | 93.0% | — | [MEASURED] [31] |
| Pinball Street | crash | 96.0% | 5,000x | [MEASURED] [31] |
| Pinball Peak | crash | 94.0% | — | [MEASURED] [31] |

Build-relevant read: Paperclip ships at **93–97.5% RTP with a wide spread**, not a single house RTP. A 93% title (Konbini) sitting next to a 97.5% title (Dragonspire) means Stake Engine does **not** enforce a single RTP band on publishers — see §3.

---

## 1. VERIFICATION TASK 2 — What is actually published on Stake Engine

### 1.1 Studio census (verified live on Stake, via Stake Engine RGS)

| Studio | Founded | RGS | Catalogue | 2026 releases | Volatility lean | Signature | Confidence |
|---|---|---|---|---|---|---|---|
| Titan Gaming | 2024 | Stake Engine (+ Carrot Gaming distribution) | 66 | 31 | High | Bonus Buy Battle, scatter-pays, mega symbols | [OBSERVED] [33][55] |
| Paperclip Gaming | 2025 | Stake Engine | 58 | 32 | Med–High | Cluster pays, hold-and-win, symbol collection | [OBSERVED] [30] |
| 18 Gaming | recent | Stake Engine | 50 | 14 | Medium | Cluster pays, hold-and-win, cascades | [OBSERVED] [37] |
| Uppercut Gaming | 2025 | Stake Engine | 43 | 33 | High | Sticky/expanding wilds, bonus buy | [OBSERVED] [39] |
| Massive Studios | 2022 | Stake Engine | 42 | 13 | High–Very High | "Massive Reels", "Massive Multiplier" | [OBSERVED] [34] |
| Twist Gaming (Easygo Group) | 2023 | Stake Engine | 42 | 12 | Medium | Cascades + progressive multiplier, dual-grid bonus | [OBSERVED] [35] |
| MadLab Gaming | 2025 | Stake Engine | 22 | 14 | High | Symbol collection, turbo spin, bonus wheels | [OBSERVED] [36] |
| Mirror Image Gaming | recent | Stake Engine | 8 | — | Med–High | Burst / pachinko-style drop games | [OBSERVED] [38] |

Plus a long tail. The public provider index that tracks Stake content lists **857 distinct provider slugs** [MEASURED][56], of which a large majority are single-person or micro-studio Stake Engine names (`brainrot-sauce`, `honest-degenerates`, `probably-fair-gaming`, `rtp-exe`, `dads-of-gambling`, `rat-hole-reels`, `raw-fun-gaming`, `wincap-gaming`, …). That distribution is the single most important commercial fact in this document: **the acceptance bar is low and the shelf is crowded.**

**Not Stake Engine (common confusion):**

| Studio | Actual RGS | Confidence |
|---|---|---|
| Backseat Gaming | Hacksaw Gaming **OpenRGS**, founded 2023 Birkirkara MT, "Rookie of the Year 2025" (SBC Europe / SlotCatalog) | [OBSERVED] [40] |
| Bullshark Games | Own/aggregated multi-operator, founded 2023 Tallinn EE | [OBSERVED] [41] |
| Print Studios, Push, Relax, ELK, Thunderkick, Slotmill, Peter & Sons, AvatarUX, BGaming, Popiplay, Fantasma | Own RGS / aggregators; appear on Stake as third-party content, not Stake Engine | [OBSERVED] [30]-[52] |

### 1.2 Platform economics for an independent studio

| Parameter | Value | Confidence |
|---|---|---|
| Developer revenue share | **10% of GGR**, paid **monthly** | [OBSERVED] [27][28][29] |
| Upfront cost / minimum guarantee / marketing spend | **0** | [OBSERVED] [28] |
| Exclusivity requirement | none stated; games are de-facto Stake-exclusive because the RGS is Stake's | [OBSERVED] [28][33] |
| Review-to-live latency | "sometimes within 24 hours" | [OBSERVED] [28] |
| Registered developers, first 3 months post-launch | 6,000+ | [OBSERVED] [28] |
| Trailing-12-month turnover across all Stake Engine games | **$3.31bn** handle | [OBSERVED] [27][29] |
| Trailing-12-month GGR across all Stake Engine games | ">$3bn gross revenue" (figure conflicts with handle above — see GAPS) | [OBSERVED] [28] |
| Addressable audience | 20M–36M registered users (sources disagree) | [OBSERVED] [27][29] |
| Top-50 penetration (recent quarter) | Massive Studios *Jawsome* #17, *Serpentina* #23, Twist *Samurai Dogs Unleashed* #25 by total bets | [OBSERVED] [27] |

**Derived economics for a solo/indie build.** Assume a title achieves 0.1% of the Stake Engine turnover pool ($3.31bn/yr) = **$3.31M handle/yr**. At a 96.5% RTP the GGR is 3.5% of handle = **$115,850/yr**; the 10% share = **$11,585/yr** [DERIVED]. At 1% of the pool: **$115,850/yr** to the studio [DERIVED]. The variable that dominates is not RTP — it is placement/turnover share. A 3.5% house edge vs a 3.0% house edge only changes studio income by 17%; a 10x difference in turnover changes it by 10x.

**Derived break-even.** At the 10% share, a studio needs **$10 of GGR to earn $1**. With a 3.5% hold, that is **$286 of handle per $1 of studio revenue** [DERIVED]. A 12-week build costed at $60k of labour needs **$17.1M lifetime handle** to break even [DERIVED].

### 1.3 Technical acceptance bar — file formats

Three files per game mode, all static and pre-computed [MEASURED][3][8]:

| File | Format | Contents | Confidence |
|---|---|---|---|
| `index.json` | JSON | `{"modes":[{"name":str,"cost":float,"events":str,"weights":str}]}` | [MEASURED] [3] |
| `books_<mode>.jsonl.zst` | JSONL + **zStandard** | one round per line: `{"id":int, "events":[...], "payoutMultiplier":uint}` | [MEASURED] [3][11] |
| `lookUpTable_<mode>_0.csv` | CSV, 3 cols, uint64 | `simulationNumber,weight,payoutMultiplier` e.g. `1,199895486317,0` | [MEASURED] [3][11] |

Supporting files the SDK also emits: `lookUpTable_<mode>.csv` (pre-optimisation), `lookUpTableIdToCriteria_<mode>.csv`, `lookUpTableSegmented_<mode>.csv` [MEASURED][8].

**Hard format assertions in the verifier** (`utils/rgs_verification.py`) [MEASURED][11]:

| Rule | Value | Consequence |
|---|---|---|
| `payoutMultiplier` type | uint64, `>= 0` | non-integer payout = assertion failure |
| Minimum non-zero payout | **10** | with `BOOK_AMOUNT_MULTIPLIER = 100`, that is **0.1x bet** minimum win [DERIVED][19] |
| Payout granularity | `payout % 10 == 0` | **0.1x bet** win-size quantum [DERIVED] |
| Weight type | uint64, `>= 0` | — |
| Sum of all weights | `<= 2^64 - 1` | caps total lookup-table resolution |
| Book/LUT payout arrays | must match by **MD5 hash of the pickled int array** | any drift = rejected |
| Book file extension | `.jsonl.zst` or `.jsonl.zstd` only | uncompressed books not verifiable |
| Required book keys | `payoutMultiplier`, `id`, `events` | missing key = RuntimeError |

**Max-win encoding.** 5,000x is stored as `payoutMultiplier = 500000` [DERIVED][19].

### 1.4 Technical acceptance bar — math limits

The verifier's `verify_mode_volatility()` checks these **"3-star volatility limits"** per bet mode [MEASURED][11]:

| Key | Limit | Definition | Confidence |
|---|---|---|---|
| `rtp` | **≤ 0.967** | mode RTP | [MEASURED] [11] |
| `prob5k` | **≤ 1e-2** | P(win ≥ 5,000x) × probScale | [MEASURED] [11][12] |
| `prob10k` | **≤ 0.5e-2** | P(win ≥ 10,000x) × probScale | [MEASURED] [11][12] |
| `etl10k` | **≤ 0.8** | Σ win·P(win) over wins ≥ 10,000x (expected tail contribution) | [MEASURED] [11][12] |
| `etl40b` | **≤ 0.9** | Σ win·P(win) over wins ≥ 40 × betCost | [MEASURED] [11][12] |
| `cvar` | **≤ 800** | CVaR at cutoff 0.999, divided by betCost | [MEASURED] [11][12] |

`probScale` leniency ladder by bet-mode cost [MEASURED][12]:

| betCost | probScale | Effect |
|---|---|---|
| `>= 1000` | 0.2 | 5x more tail probability allowed |
| `>= 500` | 0.5 | 2x more allowed |
| `>= 200` | 0.8 | 1.25x more allowed |
| `< 200` | 1.0 | baseline |

**Critical nuance, do not misread this:** `verify_mode_volatility` raises a **`warnings.warn`**, not an exception [MEASURED][11]. These are the SDK's self-check thresholds, not a proven server-side rejection gate. Treat 96.7% RTP / etl40b 0.9 / cvar 800 as **the shape Stake's own reference math targets**, and expect the live ACP to apply its own (unpublished) gate. Paperclip ships a 97.5% and a 93.0% title, so the live gate is clearly wider than 0.967 [MEASURED][31].

**Max-win hit rate reality check** (stated in the docs): *"if the hit-rate for a max-win is 1% of the available RTP for a game with a 5000x payout [that] would be 1 in 500,000 outcomes"* [MEASURED][5]. The lines reference game is tuned tighter than that — see §2.3.

### 1.5 Simulation volume requirements

| Parameter | Dev value | Production value | Confidence |
|---|---|---|---|
| Simulations per mode | 100 | **100,000+** recommended; reference `run.py` ships `int(1e4)` | [MEASURED] [2][9] |
| `num_threads` (Python sim) | 1 | 10–20 | [MEASURED] [2][9] |
| `rust_threads` (optimiser) | — | 20 | [MEASURED] [9] |
| `batching_size` | — | 5,000 | [MEASURED] [9] |
| `compression` | False (`.json`) | True (`.json.zst`) | [MEASURED] [2][9] |
| Uncompressed file-size warning trigger | > 10,000 sims | — | [MEASURED] [8] |
| Python | ≥ 3.12 | ≥ 3.12 | [MEASURED] [1] |
| Rust/Cargo | required for optimiser | required | [MEASURED] [1] |

Reason for 100k+: it "significantly reduce[s] the chances of any single player receiving the same round result more than once" [MEASURED][2] — the books are a finite pre-computed outcome pool, so pool size *is* an anti-repeat parameter.

### 1.6 RGS API surface

| Endpoint | Method | Purpose | Confidence |
|---|---|---|---|
| `/wallet/authenticate` | POST | validate `sessionID`; returns balance, `minBet`, `maxBet`, `stepBet`, `defaultBetLevel`, `betLevels`, jurisdiction, active `round` | [MEASURED] [4] |
| `/wallet/balance` | POST | current balance | [MEASURED] [4] |
| `/wallet/play` | POST | debit bet, open round | [MEASURED] [4] |
| `/bet/event` | POST | in-round player action (stateful games only) | [MEASURED] [4] |
| `/wallet/end-round` | POST | settle and pay | [MEASURED] [4] |

| Rule | Value | Confidence |
|---|---|---|
| Money precision | integer with **6 decimal places**; `$1.00 == 1000000` | [MEASURED] [4][19] |
| Book amount precision | integer ×100; `100 == $1.00` | [MEASURED] [19] |
| Bet validation | `minBet <= bet <= maxBet` **and** `bet % stepBet == 0` | [MEASURED] [4] |
| URL query params | `sessionID`, `lang` (ISO 639-1), `device` ∈ {mobile, desktop}, `rgs_url` (never hardcode) | [MEASURED] [4] |
| Stateless game (slot) | one `/wallet/play` completes the round | [MEASURED] [4] |
| Stateful game (mines-like) | `/wallet/play` → n × `/bet/event` → `/wallet/end-round` | [MEASURED] [4] |
| `/wallet/end-round` timing | must be called manually whenever win > 0; call timing determines whether the round is resumable from `authenticate` | [MEASURED] [4] |

Error codes [MEASURED][4]:

| HTTP | Code | Meaning |
|---|---|---|
| 400 | `ERR_VAL` | invalid request |
| 400 | `ERR_IPB` | insufficient player balance |
| 400 | `ERR_IS` | invalid session / timeout |
| 400 | `ERR_ATE` | auth failure / token expired |
| 400 | `ERR_GLE` | gambling limits exceeded |
| 400 | `ERR_LOC` | invalid player location |
| 500 | `ERR_GEN` | general server error |
| 500 | `ERR_MAINTENANCE` | planned maintenance |

### 1.7 Upload path

Current documented method is an **S3 upload via `upload_to_aws()` with AWS keys in `.env`**, comparing local files against the game's `config.json` and verifying the RTP lookup table before upload (overridable). The docs explicitly call this *"a temporary/alternate method"* and state *"eventually games will be uploaded directly to the RGS via an ACP"* (Admin Control Panel) [MEASURED][ upload docs ]. **[GAP: the ACP submission flow, KYC/entity requirements, and any per-studio certification cost are not published.]**

---

## 2. Stake Engine reference frontend — measured timing constants

This is the part a build session copy-pastes. All values below come from the open-source `StakeEngine/web-sdk` monorepo (Svelte 5 + PixiJS 8 + TurboRepo + XState, Node 22.16.0, pnpm 10.5.0) [MEASURED][13][14][15][16][26].

### 2.1 Spin geometry and speed (lines app, 5×3)

| Constant | DEFAULT | FAST (turbo) | Unit | Confidence |
|---|---|---|---|---|
| `SYMBOL_SIZE` | 120 | 120 | px | [MEASURED] [13] |
| `REEL_PADDING` | 0.53 | 0.53 | symbol widths | [MEASURED] [13] |
| `reelSpinDelay` | **145** | skipped in turbo | ms × reelIndex (idle pre-spin only) | [MEASURED] [13][14] |
| `reelPreSpinSpeed` | 2 | 5 | px/ms | [MEASURED] [13] |
| `reelSpinSpeed` | **3** | 5 | px/ms | [MEASURED] [13] |
| `reelSpinSpeedBeforeBounce` | 4 | 4 | px/ms | [MEASURED] [13] |
| `reelBounceBackSpeed` | **0.15** | 0.15 | px/ms | [MEASURED] [13] |
| `reelBounceSizeMulti` | **0.3** | 0.05 | × symbolHeight | [MEASURED] [13] |
| `reelPaddingMultiplierNormal` | 1.2 | 1.2 | × reelLength | [MEASURED] [13] |
| `reelPaddingMultiplierAnticipated` | **10** | 10 | × reelLength | [MEASURED] [13] |
| `MOTION_BLUR_VELOCITY` | 31 | 31 | **unit unrecoverable — DEAD CONSTANT** | [MEASURED] [13] |

**`MOTION_BLUR_VELOCITY = 31` is declared in all six sample apps and referenced by none** — the intended blur filter was removed and the constant was left behind. Its unit (px/frame? px/ms?) is not recoverable from the repo [MEASURED][13]. Do not build a blur threshold on it; author your own and measure it.

Easing functions, exactly as imported from `svelte/easing` [MEASURED][14]:

| Phase | Easing | Note |
|---|---|---|
| Pre-spin first slide (start of idle loop) | `backIn` | wind-up pass: 600 px @2 px/ms = **300 ms** [DERIVED] |
| Pre-spin loop (steady state) | `linear` | 600 px @3 px/ms = **200 ms per cycle** = 3000 px/s = **25 symbols/s** [DERIVED] |
| Turbo pre-spin | `linear` from the first slide | no wind-up in turbo |
| Bounce-back / settle | `sineOut` | 36 px overshoot recovery = **240 ms** [DERIVED] |
| Cascade land bounce (cluster) | `backOut` | [MEASURED] [15] |

The idle pre-spin loop is one padded reel length (5 symbols × 120 px = 600 px) per cycle, so a reel held in idle repeats on a **200 ms** period [DERIVED][14]. That is the number to match if you author a looping blur texture.

The SDK's `slideY()` is `duration = distance / speed` with speed in **px/ms** [MEASURED][14] — i.e. constant-velocity segments, not eased duration curves, except where an easing is passed.

### 2.2 Derived reel-stop schedule (lines, 5×3, DEFAULT)

Inputs: `SYMBOL_SIZE=120`, padded `reelLength=5`, `defaultY=-120`, `basePaddingSize = 5 × 1.2 = 6` symbols, `paddingSize` **accumulates across reels** via `reduce` (`previousPaddingSize + basePaddingSize`) [MEASURED][14][ createEnhanceBoardSpin ].

| Reel | paddingSize | topY (px) | Phase A: → −720 @3px/ms | Phase B: → −84 @4px/ms | Phase C: bounce 36px @0.15px/ms | **Total stop time** |
|---|---|---|---|---|---|---|
| 0 | 6 | −1440 | 240 ms | 159 ms | 240 ms | **639 ms** |
| 1 | 12 | −2160 | 480 ms | 159 ms | 240 ms | **879 ms** |
| 2 | 18 | −2880 | 720 ms | 159 ms | 240 ms | **1119 ms** |
| 3 | 24 | −3600 | 960 ms | 159 ms | 240 ms | **1359 ms** |
| 4 | 30 | −4320 | 1200 ms | 159 ms | 240 ms | **1599 ms** |

All [DERIVED] from [13][14].

| Derived quantity | Value | Confidence |
|---|---|---|
| **Effective reel-stop stagger** | **240 ms** (= 6 symbols × 120px ÷ 3px/ms) | [DERIVED] |
| Full 5-reel base spin, first-move to last-settle | **1599 ms** | [DERIVED] |
| Bounce overshoot distance | 36 px = **0.30 symbol** | [DERIVED] |
| Bounce-back duration | **240 ms**, `sineOut` | [DERIVED] |
| Turbo: all reels padding | 0 (`fast: previousPaddingSize + 0`) | [MEASURED] [14] |
| Turbo single-phase slide | 606 px @5px/ms = **121 ms** | [DERIVED] |
| Turbo bounce | 6 px @0.15px/ms = **40 ms** | [DERIVED] |
| **Turbo total spin** | **≈161 ms, no inter-reel stagger** | [DERIVED] |
| Turbo when reels were already pre-spinning | slide skipped entirely → **≈40 ms** to settle (bounce only) | [DERIVED] [14] |
| Base→turbo speed ratio | 1599 / 161 = **9.9×** | [DERIVED] |

### 2.3 Anticipation

| Rule | Value | Confidence |
|---|---|---|
| Anticipation padding | `reelLength × 10 = 50` symbols **replaces** that reel's normal 6-symbol increment | [MEASURED] [13][14] |
| Gross dwell of the anticipated slide | 50 × 120px ÷ 3px/ms = **2000 ms** | [DERIVED] |
| **Net added dwell per anticipated reel** | (50 − 6) × 120px ÷ 3px/ms = **1760 ms** | [DERIVED] |
| Anticipated reel total stop time (only reel index 3) | 3119 ms vs 1359 ms normal = **+1760 ms** | [DERIVED] |
| Anticipation ratio vs normal | 10 ÷ 1.2 = **8.33× the long-slide segment** | [DERIVED] |
| `noStop` propagation | from the **first anticipated reel index onward**, the stop button cannot cut the spin short | [MEASURED] [ createEnhanceBoardSpin ] |
| Anticipation trigger (math side) | `min(freespin_triggers.keys()) - 1` scatters — i.e. **2 scatters for a 3-scatter trigger**, 1 scatter in free game for a 2-scatter retrigger | [MEASURED] [9] |
| Anticipation animation states | `anticipation_intro` → `anticipation_loop` (looped) → `anticipation_out` on `reelState.motion === 'stopped'` | [MEASURED] [ Anticipation.svelte ] |
| Anticipation Spine scale | 0.56 × board width, 1.6 × board height, y-offset 0.06 | [MEASURED] [ Anticipation.svelte ] |
| Anticipation SFX budget | `sfx_anticipation_start` 1000 ms one-shot, `sfx_anticipation` **7680.5 ms** loop | [MEASURED] [21] |

**Design read:** 7680.5 ms of anticipation loop ÷ 2000 ms per anticipated reel = **3.84 reels of anticipation cover** [DERIVED]. A 5-reel game with reels 3, 4, 5 anticipating consumes 6000 ms and stays inside one loop pass.

### 2.4 Cascade / cluster timing (cluster app, 7×7, 80px symbols)

| Constant | DEFAULT | FAST | Unit | Confidence |
|---|---|---|---|---|
| `SYMBOL_SIZE` | 80 | 80 | px | [MEASURED] [16] |
| `reelFallOutDelay` | **145** | 145 | ms × reelIndex | [MEASURED] [16] |
| `reelFallInDelay` | **80** | 80 | ms × (paddingSize/reelLength − 1) | [MEASURED] [16] |
| `symbolFallOutSpeed` | 3.5 | 7 | px/ms | [MEASURED] [16] |
| `symbolFallOutInterval` | **20** | 0 | ms × row index from bottom | [MEASURED] [16] |
| `symbolFallInSpeed` | 3.5 | 7 | px/ms | [MEASURED] [16] |
| `symbolFallInInterval` | **30** | 0 | ms × row index from bottom | [MEASURED] [16] |
| `symbolFallInBounceSpeed` | 0.15 | 0.3 | px/ms | [MEASURED] [16] |
| `symbolFallInBounceSizeMulti` | **0.5** | 0.25 | × symbolHeight | [MEASURED] [16] |
| `reelPaddingMultiplierNormal` | 1.25 | 1.25 | × reelLength | [MEASURED] [16] |
| `reelPaddingMultiplierAnticipated` | **18** | 18 | × reelLength | [MEASURED] [16] |

Derived (7 rows, 80px):

| Quantity | DEFAULT | FAST | Confidence |
|---|---|---|---|
| Fall-out travel (7 × 80 = 560px) | 160 ms | 80 ms | [DERIVED] |
| Fall-out column stagger | 145 ms × col → **870 ms** to reel 6 | 870 ms | [DERIVED] |
| Fall-out row stagger spread | 7 × 20 = **140 ms** | 0 ms | [DERIVED] |
| Bounce distance | 80 × 0.5 = **40 px** | 20 px | [DERIVED] |
| Bounce duration (`backOut`) | 40 ÷ 0.15 = **266.7 ms** | 20 ÷ 0.3 = **66.7 ms** | [DERIVED] |
| Land travel (560 − 40) | 148.6 ms | (560−20)/7 = 77.1 ms | [DERIVED] |
| Per-symbol fall-in total | **415.3 ms** | **143.8 ms** | [DERIVED] |
| Fall-in row stagger spread | 7 × 30 = **210 ms** | 0 ms | [DERIVED] |
| Anticipated hang added | 80 ms × (18 − 1) = **1360 ms** | 1360 ms | [DERIVED] |

### 2.5 Win-tier ladder (reference implementation)

`winLevelMap` — 10 levels, `presentDuration` in ms (`SECOND = 1000`) [MEASURED][17]:

| Level | alias | type | text | presentDuration (ms) | bgm key | Spine anim triple |
|---|---|---|---|---|---|---|
| 1 | zero | small | — | **0** | — | — |
| 2 | standard | small | — | **600** | — | — |
| 3 | small | small | — | **1000** | — | — |
| 4 | nice | medium | — | **1500** | — | — |
| 5 | substantial | medium | — | **2000** | — | — |
| 6 | big | big | `BIG WIN` | **6000** | `bgm_winlevel_big` | `big_win_intro/idle/exit` |
| 7 | superwin | big | `SUPER WIN` | **18000** | `bgm_winlevel_superwin` | `super_win_intro/idle/exit` |
| 8 | mega | big | `MEGA WIN` | **20000** | `bgm_winlevel_mega` | `mega_win_intro/idle/exit` |
| 9 | epic | big | `EPIC WIN!` | **26000** | `bgm_winlevel_epic` | `epic_win_intro/idle/exit` |
| 10 | max | big | `MAX WIN` | **32000** | `bgm_winlevel_max` | `max_win_intro/idle/exit` |

Tier gaps: 0 → 600 → 1000 → 1500 → 2000 → **6000** → 18000 → 20000 → 26000 → 32000 ms. The 2000→6000 jump (3.0×) is the "this is a real win" cliff [DERIVED].

**Thresholds are NOT in the map.** They are supplied per game as `winLevelToBetAmountMultiplierThresholdMaps[gameType][winLevel]`, resolved by `createGetWinLevelDataByBookEventAmount()`, which sorts thresholds descending and takes the first where `betAmountMultiplier >= threshold` [MEASURED][ utils-shared/winLevel.ts ]. The threshold table is a per-title tuning surface, not an SDK constant. **[GAP: reference threshold x-values are not in the public repo.]**

### 2.6 Coin-particle emitter ladder

`LEVEL_PARTICLE_COIN_MAP` (continuous, `emitterLifetime: -1`) and `..._BURST` (`emitterLifetime: 1`, `scale 0.35`) [MEASURED][18]:

| Level | Continuous speed px/s | frequency (s) | spawnRect w×h | Burst speed px/s | Burst frequency (s) |
|---|---|---|---|---|---|
| zero / standard / small / nice | null (no emitter) | — | — | null | — |
| substantial | 300 → 400 | 0.20 | 300 × 0 | 450 → 550 | 0.0625 |
| big | 650 → 700 | 0.18 | 300 × 0 | 700 → 750 | 0.045 |
| superwin | 750 → 800 | 0.15 | 400 × 0 | 800 → 850 | 0.0375 |
| mega | 850 → 900 | 0.12 | 400 × 0 | 900 → 950 | 0.030 |
| epic | 950 → 1050 | 0.11 | 500 × 0 | 1000 → 1100 | 0.0275 |
| max | 1100 → 1200 | 0.10 | 500 × 0 | 1150 → 1250 | 0.020 |

Derived emission rates: continuous `substantial` = 1/0.20 = **5 coins/s**; `max` = 1/0.10 = **10 coins/s** — only a 2× rate change across the whole ladder, while **launch speed rises 3.67×** (300→1100) and **spawn width rises 1.67×** (300→500) [DERIVED]. The escalation is carried by velocity and spread, not density.

### 2.7 Audio sprite — measured durations

Single sprite sheet shipped in 4 codecs (`.ogg`, `.m4a`, `.mp3`, `.ac3`), all cues `volume: 1` [MEASURED][21].

| Cue | Duration (ms) | Loop | Note |
|---|---|---|---|
| `bgm_main` | 132452.8 | yes | 2m12s base loop |
| `bgm_freespin` | 69120.0 | yes | 1m09s |
| `bgm_winlevel_big` | 8000.0 | yes | all 5 win-tier beds are exactly 8000 ms |
| `bgm_winlevel_superwin` | 8000.0 | yes | |
| `bgm_winlevel_mega` | 8000.0 | yes | |
| `bgm_winlevel_epic` | 8000.0 | yes | |
| `bgm_winlevel_max` | 8000.0 | yes | |
| `sfx_btn_general` | **58.66** | no | UI click — under one 60 fps frame |
| `sfx_btn_spin` | 1005.58 | no | |
| `sfx_reel_stop_1` | 243.63 | no | |
| `sfx_reel_stop_2` | 246.67 | no | |
| `sfx_reel_stop_3` | 240.99 | no | |
| `sfx_reel_stop_4` | 241.97 | no | |
| `sfx_reel_stop_5` | 239.89 | no | |
| `sfx_scatter_stop_1` | 994.85 | no | rising 5-step ladder |
| `sfx_scatter_stop_2` | 1344.78 | no | |
| `sfx_scatter_stop_3` | 1060.52 | no | |
| `sfx_scatter_stop_4` | 996.15 | no | |
| `sfx_scatter_stop_5` | 997.53 | no | |
| `sfx_scatter_reveal` | 1487.37 | no | |
| `sfx_scatter_win` | 1992.97 | no | |
| `sfx_scatter_win_v2` | 3670.34 | no | |
| `sfx_anticipation_start` | 1000.00 | no | |
| `sfx_anticipation` | **7680.54** | yes | |
| `sfx_bigwin_coinloop` | 17125.01 | yes | |
| `sfx_winlevel_standard` | 1250.00 | no | |
| `sfx_winlevel_small` | 1000.57 | no | |
| `sfx_winlevel_nice` | 1474.29 | no | |
| `sfx_winlevel_substantial` | 2490.32 | no | |
| `sfx_winlevel_end` | 1998.91 | no | |
| `sfx_youwon_panel` | 2996.69 | no | |
| `jng_intro_fs` | 2002.59 | no | free-spin intro jingle |
| `sfx_superfreespin` | 6000.00 | no | |
| `sfx_fs_respins` | 4062.49 | no | |
| `sfx_symbols_landing` | 1202.59 | no | |
| `sfx_royals_landing` | 1199.23 | no | |
| `sfx_wild_explode` | 1401.22 | no | |
| `sfx_multiplier_landing` | 999.48 | no | |
| `sfx_multiplier_up` | 1499.25 | no | |
| `sfx_multiplier_update` | 1607.82 | no | |
| `sfx_multiplier_reset` | 584.42 | no | |
| `sfx_multiplier_win` | 3791.68 | no | |
| `sfx_multiplier_combine_a` | 1208.84 | no | |
| `sfx_multiplier_combine_b` | 1045.85 | no | |
| `sfx_multiplier_explosion_a` | 769.27 | no | |
| `sfx_multiplier_explosion_b` | 2046.64 | no | |
| `sfx_multiplier_explosion_c` | 1202.27 | no | |
| `tumble_win_1` … `tumble_win_5` | 996.24 / 1134.67 / 1134.83 / 998.82 / 989.61 | no | 5-step cascade ladder |

**The most important alignment in the whole SDK:** `sfx_reel_stop_*` averages **242.6 ms** and the derived bounce-back settle is **240 ms** [DERIVED]. The reel-stop sound is cut to the exact length of the overshoot recovery. Copy this discipline — do not author a 400 ms thunk over a 240 ms motion.

Sprite layout also encodes a **2000 ms minimum slot pitch** between cues (offsets 325000, 327000, 329000…) [MEASURED][21], which is a mastering convention, not a playback constraint.

### 2.8 Bet-mode ladder (SDK default metadata)

`DEFAULT_BET_MODE_META` [MEASURED][20]:

| Mode | `costMultiplier` | type | Player-facing rule text | Confidence |
|---|---|---|---|---|
| `BASE` | **1.0** | default | `maxWin: 8888` in the default meta | [MEASURED] [20] |
| `ANTE` | **1.2** | activate | "Double the chance to trigger the FREE SPINS round" | [MEASURED] [20] |
| `SUPERANTE` | **5** | activate | "**1 in 20** chance to trigger the FREE SPINS round … Guarantees 1 or more Scatter symbols every spin" | [MEASURED] [20] |
| `SUPERSPIN` | **25** | activate | "All game features are boosted … stacked Wild Symbols are on Reel Strips" | [MEASURED] [20] |
| `BONUS` | **100** | buy | "Global Multiplier can reach up to **64x**" | [MEASURED] [20] |
| `SUPER` | **200** | buy | "Global Multiplier can reach up to **256x**" | [MEASURED] [20] |

The bundled reference game rules text (a real Twist Gaming title, asset URLs point at `twist-game.app`) states [MEASURED][20]:

| Field | Value |
|---|---|
| Base RTP | **97.0%** |
| Ante cost | **1.25x** (note: differs from the 1.2 costMultiplier constant) |
| Ante RTP | 97.0% |
| Free-spins buy cost | **100x**, RTP 97.0% |
| Super Spin buy cost | **25x**, RTP 97.0%, awards 1 spin |
| Max win, every bet mode | **5000x** |
| Free spins | 3 scatters → 8, 4 → 12, 5 → 16 |
| Retrigger | 3 → +4, 4 → +6, 5 → +8 |
| Ways paytable, 5/4/3 | H1 10x/5x/2x · H2,H3 5x/2x/1x · M1,M2 3x/1x/0.5x · L1,L2 2x/0.8x/0.4x · L3,L4 1.5x/0.5x/0.2x · L5,L6 1x/0.3x/0.1x |

**Cross-check: the RTP is flat at 97.0% across base, ante, and both buys.** That is the Stake Engine house style — do not price a buy at a different RTP.

### 2.9 Book event vocabulary

Event types in the reference lines game [MEASURED][24]:

| `type` | Payload |
|---|---|
| `reveal` | `board: RawSymbol[][]`, `paddingPositions: number[]`, **`anticipation: number[]`**, `gameType` |
| `winInfo` | `totalWin`, `wins[]` each with `symbol`, `kind`, `win`, `positions[]`, `meta{lineIndex, multiplier, winWithoutMult, globalMult, lineMultiplier}` |
| `setWin` | `amount`, **`winLevel: number`** |
| `setTotalWin` | `amount` |
| `finalWin` | `amount` |
| `freeSpinTrigger` | `totalFs`, `positions[]` |
| `updateFreeSpin` | `amount`, `total` |
| `freeSpinEnd` | `amount`, `winLevel` |
| `createBonusSnapshot` | `bookEvents[]` (frontend-synthesised for resume) |

Resume path: on reconnect the frontend filters prior events to `['updateGlobalMult','freeSpinTrigger','updateFreeSpin','setTotalWin']`, packs them into a `createBonusSnapshot`, and replays only from the resume index [MEASURED][ apps/lines/src/game/utils.ts ]. **Any state your presentation needs after a disconnect must be reconstructable from those four event types.**

Pipeline: `RGS → book → bookEvents → bookEventHandlerMap → emitterEvents → Svelte components`, processed **sequentially** by `playBookEvents()`; components subscribe with `eventEmitter.subscribeOnMount()` and may await animations before the sequence advances [MEASURED][25].

---

## 3. Stake Engine reference math — the numbers to copy

From `games/0_0_lines/game_config.py` and `game_optimization.py` [MEASURED][9][10].

### 3.1 Sample game configs

| Game | `win_type` | Grid | `rtp` | `wincap` | Base cost | Bonus cost | Extra mode | Confidence |
|---|---|---|---|---|---|---|---|---|
| `0_0_lines` | lines (20) | 5×3 | **0.9670** | **5000.0** | 1.0 | 100.0 | — | [MEASURED] [9] |
| `0_0_ways` | ways (243) | 5×3 | 0.967 | 5000 | 1.0 | 100.0 | superspin maxwin 2000 | [MEASURED] [9] |
| `0_0_scatter` | scatter | 6×5 | 0.967 | 5000.0 | 1.0 | 200 | — | [MEASURED] [9] |
| `0_0_cluster` | cluster | 7×7 | 0.9670 | 5000.0 | 1.0 | 200 | `maximum_board_mult = 512` | [MEASURED] [9] |
| `0_0_expwilds` | lines (15) | 5×5 | 0.967 | 5000 | 1.0 | 200.0 | superspin cost **50** | [MEASURED] [9] |
| Web SDK `lines` config | lines (20) | 5×3 | **0.97** | **5000** | 1.0 | 100.0 | reelstrips ~285 (base) / ~270 (free) positions | [MEASURED] [23] |

### 3.2 Free-spin trigger tables

| Game | Base game trigger → spins | Free game retrigger → spins | Anticipation from | Confidence |
|---|---|---|---|---|
| `0_0_lines` | 3→8, 4→12, 5→15 | 2→3, 3→5, 4→8, 5→12 | 2 scatters (base), 1 (free) | [MEASURED] [9] |
| `0_0_ways` | 3→10, 4→15, 5→20 | 2→4, 3→6, 4→8, 5→10 | 2 / 1 | [MEASURED] [9] |
| `0_0_cluster` | 4→10, 5→12, 6→15, 7→18, 8→20 | 3→5, 4→8, 5→10, 6→12, 7→15, 8→18 | 3 / 2 | [MEASURED] [9] |
| `0_0_scatter` (6×5) | 3→8, 4→12, 5→15, 6→17, … | 2→3, 3→5, 4→8, 5→12, … | 2 / 1 | [MEASURED] [9] |
| `0_0_expwilds` | 3→8, 4→12, 5→15 (no retrigger) | — | 2 | [MEASURED] [9] |
| Twist reference (web SDK meta) | 3→8, 4→12, 5→16 | 3→+4, 4→+6, 5→+8 | — | [MEASURED] [20] |

### 3.3 RTP budget split (lines base mode) — the single most copyable table

`ConstructConditions` in `game_optimization.py` [MEASURED][10]:

| Criteria | `rtp` share | `hr` (1 in N) | Derived average win | Derived share of 96.7% |
|---|---|---|---|---|
| `wincap` (5000x) | **0.001** | — (`av_win = 5000`) | 5000x | 0.10% |
| `freegame` | **0.367** | **200** | **73.4x** [DERIVED] | 37.95% |
| `basegame` | **0.599** | **3.5** (28.57% hit) | **2.097x** [DERIVED] | 61.94% |
| `0` (dead spin) | 0 | — | 0 | 0% |
| **Total** | **0.967** | | | 100% |

Bonus (buy) mode, cost 100x [MEASURED][10]:

| Criteria | `rtp` share | Note |
|---|---|---|
| `wincap` | 0.001 | `av_win = 5000` |
| `freegame` | **0.966** | `hr = "x"` (free by construction) |
| **Total** | **0.967** | |

**Derived max-win hit rate:** RTP contribution 0.001 at a 5000x payout ⇒ `p = 0.001 / 5000 = 2.0e-7` ⇒ **1 in 5,000,000 base spins** [DERIVED]. That is **10× rarer** than the 1-in-500,000 example quoted in the docs [5], i.e. the reference game spends only 0.1% of RTP on the max win, not 1%.

**Derived free-spin economics:** trigger 1 in 200 (0.5%), average feature win 73.4x, average trigger cost-to-EV ratio = 73.4 / 200 = 0.367 RTP [DERIVED]. Buy price 100x vs average feature win 73.4x is **not** the same feature — the buy mode reallocates 0.966 RTP into the feature so its average win is ~96.6x per 100x spent [DERIVED].

### 3.4 Simulation distribution quotas (lines base)

| `criteria` | `quota` | Meaning | Confidence |
|---|---|---|---|
| `wincap` | **0.001** | 0.1% of simulated books are forced max-win | [MEASURED] [9] |
| `freegame` | **0.1** | 10% forced free-game | [MEASURED] [9] |
| `0` | **0.4** | 40% forced zero-win | [MEASURED] [9] |
| `basegame` | **0.5** | 50% forced base-win | [MEASURED] [9] |

Quotas govern **simulation sampling**, not player-facing probability — the optimiser then assigns per-book weights in the lookup table to hit the RTP/hit-rate targets in §3.3 [MEASURED][5][8].

### 3.5 Multiplier weight tables (lines)

| Table | Weights `{value: weight}` | Total weight | **Derived E[mult]** |
|---|---|---|---|
| `freegame_condition.mult_values[freegame]` | 2:60, 3:80, 4:50, 5:20, 10:15, 20:10, 50:5 | 240 | **5.25×** |
| `wincap_condition.mult_values[freegame]` | 2:10, 3:20, 4:50, 5:60, 10:100, 20:90, 50:50 | 380 | **15.47×** |
| `zerowin_condition.mult_values[freegame]` | 2:100, 3:80, 4:50, 5:20, 10:10, 20:5, 50:1 | 266 | **3.72×** |
| `padding_symbol_values["W"]["multiplier"]` | 2:100, 3:50, 4:50, 5:50, 10:30, 20:20, 50:5 | 305 | **5.74×** |

All E[mult] values [DERIVED] from [9]. Note the wincap table is **2.95× hotter** than the ordinary free-game table — the max-win path is reached by biasing multiplier draws, not by a separate reel set alone.

| Table | Weights | Derived probability | Derived E[free spins] |
|---|---|---|---|
| `freegame_condition.scatter_triggers` | 3:50, 4:20, 5:5 (total 75) | 3sc 66.67%, 4sc 26.67%, 5sc 6.67% | 8(.6667)+12(.2667)+15(.0667) = **9.53 spins** [DERIVED] |
| `wincap_condition.scatter_triggers` | 4:1, 5:2 (total 3) | 4sc 33.3%, 5sc 66.7% | 12(.333)+15(.667) = **14.0 spins** [DERIVED] |

Reel-weight bias on the max-win path: `freegame` reels `{FR0: 1, WCAP: 5}` — the win-cap reelstrip is drawn **5/6 = 83.3% of the time** on forced max-win books [DERIVED][9].

### 3.6 Optimiser parameters

`ConstructParameters` (lines, base mode) [MEASURED][10]:

| Param | Value | Meaning |
|---|---|---|
| `num_show` | 5000 | books surfaced per fence |
| `num_per_fence` | 10000 | fence bucket size |
| `min_m2m` | **4** | minimum mean-to-median payout ratio |
| `max_m2m` | **8** | maximum mean-to-median payout ratio |
| `pmb_rtp` | 1.0 | |
| `sim_trials` | 5000 | |
| `test_spins` | `[50, 100, 200]` | session lengths scored |
| `test_weights` | `[0.3, 0.4, 0.3]` | weighting of those session lengths |
| `score_type` | `"rtp"` | |

`ConstructScaling` win-range scale factors (base mode) [MEASURED][10]:

| criteria | win_range (x) | scale_factor |
|---|---|---|
| basegame | 1 – 2 | **1.2** |
| basegame | 10 – 20 | **1.5** |
| freegame | 1000 – 2000 | **0.8** |
| freegame | 3000 – 4000 | **1.2** |

`ConstructFenceBias`: `applied_criteria=["basegame"]`, `bias_ranges=[(2.0, 3.0)]`, `bias_weights=[0.5]` [MEASURED][10].

**Read:** the reference math deliberately over-weights the **10–20x base hit** (×1.5) and the **3000–4000x tail** (×1.2) while suppressing the 1000–2000x band (×0.8). Mean-to-median is fenced to **4–8**. That m2m band is the most transferable volatility parameter in the entire SDK.

---

## 4. Stake Originals vs third-party slots — architectural difference

| Dimension | Stake Originals | Third-party slot on Stake Engine | Confidence |
|---|---|---|---|
| RTP | **99%** (1% house edge) on Dice, Crash, Plinko, Mines, Limbo, Keno, HiLo, Dragon Tower, Wheel, Slide, Chicken, Drill, Primedice, Tome of Life | 93% – 97.5% observed; SDK reference 96.7–97.0% | [OBSERVED][54] / [MEASURED][9][23][31] |
| Outcome source | **Computed live** from `HMAC-SHA256(serverSeed, clientSeed:nonce:cursor)` byte stream | **Drawn from a pre-computed book** (`.jsonl.zst`) by weighted lookup-table selection | [OBSERVED][54] / [MEASURED][3] |
| Outcome space | Continuous / combinatorial, unbounded book size | Finite; 100k+ simulated rounds per mode | [MEASURED] [2] |
| Player verification | Provably fair: player rotates client seed, server seed revealed on rotation, result reproducible offline | Not provably fair; RNG-cert model (e.g. Paperclip is iTechLabs-certified) | [OBSERVED] [54][30] |
| Round statefulness | Mixed: Dice/Limbo/Plinko stateless; Mines/Dragon Tower/Keno **stateful** (`/bet/event` loop) | Slots are stateless — one `/wallet/play` per round | [MEASURED] [4] |
| Presentation budget | Instant-resolve, no reel choreography, no win-tier ladder, no anticipation | 639–1599 ms base spin, +2000 ms per anticipated reel, 0–32000 ms win presentation | [DERIVED] §2 |
| Math artefacts | none shipped (formula is the game) | `index.json` + LUT CSV + compressed books, MD5-matched | [MEASURED] [3][11] |
| Max multiplier | Limbo 1,000,000x; Mines 5,148,297x; Plinko 10,000x (Expert/16-row, conflicting 1,000x reports) | SDK reference 5,000x; live titles 5,000x – 1,000,000x | [OBSERVED] [59] / [OBSERVED] [33] |

**Verified Originals RTP table** [OBSERVED][54]:

| Game | RTP | Game | RTP |
|---|---|---|---|
| Blackjack | 99.59% | Limbo | 99% |
| Video Poker | 99.54% | Mines | 99% |
| Baccarat | 98.94% | Plinko | 99% |
| Roulette | 97.30% | Primedice | 99% |
| Rock Paper Scissors | 96.80% | Slide | 99% |
| Chicken / Crash / Dice / Dragon Tower / Drill / HiLo / Keno / Tome of Life / Wheel | 99% each | | |

**Derived: the Mines multiplier formula, verified.** Stake Mines pays `M(m, k) = 0.99 × C(25, k) / C(25 − m, k)` for `m` mines and `k` gems revealed. At `m = 12`, `k = 13`: `0.99 × C(25,13) / C(13,13) = 0.99 × 5,200,300 = 5,148,297` — an exact match to the reported all-time max multiplier [DERIVED, cross-checked against [59]]. Use this to sanity-check any Originals-style build: the house edge is applied as a **flat 0.99 coefficient on a fair combinatorial multiplier**, never baked into the odds themselves.

**Derived: Limbo tail.** Target multiplier `t` wins with `p = 0.99 / t`. At `t = 1,000,000` ⇒ `p = 9.9e-7` ⇒ **1 in 1,010,101** [DERIVED].

**Architectural consequence for the owner's build:** a Stake Engine slot cannot use the Originals model. The RGS expects static books; there is no hook for a live per-spin RNG evaluation. Any "provably fair" claim on a Stake Engine slot would have to be about the seed used to *select a book index*, not about generating the reels.

---

## 5. Studio-by-studio — mechanic + math

### 5.1 Print Studios

| Field | Value | Confidence |
|---|---|---|
| Signature mechanic | SuperSpinners (charging reel-strip upgrades) + a **mini-game-inside-the-slot** habit: tower defence, elevator floors, Plinko boards, card decks | [OBSERVED] [47] |
| Feel | Longest-running "game-first" studio. Bonus rounds are literally different games with their own UI layer; base game is a delivery mechanism. Very high release cadence (~6/yr, 29 titles Oct 2021 → Aug 2026). | [OBSERVED] [47] |
| RTP band | **96.08 – 96.55%** on non-jackpot titles; Dream Drop jackpot titles drop to **92.86 – 93.48%** | [MEASURED-from-table] [47] |
| Max win band | **6,000x – 50,000x**; modal value **20,000x** (17 of 29 titles) | [DERIVED] [47] |
| Volatility | High / Very High on 25 of 29 titles | [OBSERVED] [47] |

| Flagship (2021+) | Released | RTP | Max win | Volatility | Mechanic |
|---|---|---|---|---|---|
| Uncle Profit | Jun 2025 | 96.08% | **50,000x** | High | gnome-fight coin collection |
| Royal Potato 2 | Sep 2023 | 96.26% | 40,000x | Very High | Spud Spins growing wild |
| Pond of Plinko | Dec 2024 | 96.10% | 30,000x | Very High | 9-stage Plinko |
| Cash Defense | May 2023 | 96.29% (96.64% w/ Scatter Boost) | 20,000x | High | tower-defence bonus |
| Crystal Golem | Oct 2021 | 96.36% | 20,758x | High | SuperSpinners |
| Phantom Pulse | Apr 2026 | 96.40% | 20,000x | Very High | grid multipliers + Pulse Bombs |
| Out of the Ice | May 2022 | 96.55% | 6,000x | Medium | freezing respins |

**Build note:** the 96.29% → 96.64% Scatter Boost delta on Cash Defense is **+0.35 RTP points for the ante** [MEASURED][47] — a real, small, transferable ante-pricing datapoint.

### 5.2 Push Gaming

| Field | Value | Confidence |
|---|---|---|
| Signature mechanic | **Mystery Stacks + Nudge & Reveal** (Razor line) and **hive/collector meters** (Bamboo, Swarm lines) | [OBSERVED] [48][53] |
| Feel | Slowest, heaviest reel weight of the modern studios. Long single-reel nudge sequences; the tension is vertical, not horizontal. | [OBSERVED] [53] |
| RTP band | 96.13 – 96.55% (2021+ releases) | [MEASURED-from-table] [48] |
| Max win band | 10,000x – **100,000x** | [OBSERVED] [48] |

| Flagship (2021+) | Released | RTP | Max win | Volatility | Mechanic |
|---|---|---|---|---|---|
| Razor Returns | 04/07/2023 | 96.55% | **100,000x** | High | Mystery symbols, Nudge & Reveal, Golden Sharks |
| Big Bamboo 2 | 25/03/2026 | 96.36% | 75,000x | Very High | Lucky Bamboo, refilling spins, frame upgrades |
| Big Bamboo | 03/03/2022 | 96.13% | 50,000x | High | Mystery Bamboo, Instant Prizes |
| Dinopolis | 22/04/2021 | 96.40% | 50,000x | High | Dino coins, collector symbols |
| Retroverse | 15/04/2026 | 96.24% | 10,000x | Very High | Cluster pays, Wild Mystery, magnets |
| **Wild Swarm Triple Hive** | **30/07/2025** | **96.48%** (alts 94.33% / 85.38%) | **23,902x** | Medium | 5×4, 20 lines; **bonus hit ≈1 in 66 spins**; 1 hive = 7 spins, 2 = 10, 3 = 12; reel multipliers ×2/×4/×8; jackpot tokens 2/3/4/5/6 → Mini/Minor/Maxi/Mega/Grand; base pays 0.1x–10x; bet 0.10–100 |

Wild Swarm Triple Hive is the single richest measured spec available for any studio in this document — **1 in 66 bonus frequency** with a **medium** volatility rating and 23,902x ceiling [OBSERVED][53]. That combination (frequent trigger, high ceiling, low variance rating) is only possible because the base game caps at 10x.

### 5.3 Relax Gaming

| Field | Value | Confidence |
|---|---|---|
| Signature mechanic | **Money Train scatter-pays persistent-symbol engine** (each symbol carries a value or an action verb: collector, payer, necromancer, sniper) | [OBSERVED] [49] |
| Feel | The template every scatter-pays slot copies. Grid is a board of instructions resolved in reading order; the reading pass *is* the animation. | [OBSERVED] [49] |
| RTP band | 96.1 – 96.47% standard; **Book of 99 = 99.00%** (the outlier) | [OBSERVED] [49] |
| Alt RTP builds | 94% option offered to operators | [OBSERVED] [49] |
| Catalogue | 100+ titles | [OBSERVED] [49] |

| Flagship (2021+) | Released | RTP | Max win | Volatility | Mechanic |
|---|---|---|---|---|---|
| Money Train 4 | Sep 2023 | 96.1% | **150,000x** | Very High | scatter pays, persistent symbol verbs |
| Money Train 3 | Sep 2022 | 96.1% | 100,000x | Very High | scatter pays |
| Sloth Tumble | Jul 2023 | 96.11% | 100,000x | High | cascades |
| Space Miners | — | 96.47% | 50,000x | High | — |
| Iron Bank 2 | — | 96.1% | 50,000x | Very High | — |
| Dead Riders Trail | — | 96.2% | 50,000x | High | — |
| Beast Mode | — | 96.32% | 25,000x | Very High | — |
| Cluster Tumble | — | 96.4% | 20,000x | High | cluster + cascade |
| **Book of 99** | May 2021 | **99.00%** | 12,075x | Med-High | expanding symbol |

Book of 99 is the benchmark for "how high can RTP go on a slot" — **99.00%**, matching Stake Originals, at a 12,075x ceiling [OBSERVED][49].

### 5.4 ELK Studios

| Field | Value | Confidence |
|---|---|---|
| Signature mechanic | **CollectR** (a symbol walks the grid absorbing values) and **Nitro/expanding-reel avalanche stacks** | [OBSERVED] [50] |
| Feel | Mechanical, machine-like. Motion is grid-traversal rather than reel-spin; wins resolve as a route, not a payline. | [OBSERVED] [50] |
| **RTP policy** | **"All slots (since November 2022) have a 94% RTP rate"** — a hard house policy | [OBSERVED] [50] |
| Pre-Nov-2022 high band | 96.4% (Wild Toro, Ho Ho Tower, Poltava, Taco Brothers Saving Christmas) | [OBSERVED] [50] |
| Max win ceiling | **50,000x** on 9 titles (Nitropolis 3/4/5, Cygnus 2/4/5/6, Nightmaker, Buffalo Toro) | [OBSERVED] [50] |

| Flagship (2021+) | Released | RTP | Max win | Volatility | Mechanic |
|---|---|---|---|---|---|
| Nitropolis 5 | 23/07/2024 | **94%** | 50,000x | High | Nitro Reels, big symbols, avalanches |
| Cygnus 5 | 07/01/2025 | 94% | 50,000x | High | expanding reels, multipliers |
| Wild Toro 3 | 25/05/2026 | 96% | 25,000x | Med-High | Toro walking wild, Midnight Bullfight |
| Pirots 4 | 24/07/2025 | 94% | 10,000x | High | CollectR, expanding grid |
| Rogue Rats of Nitropolis | 05/03/2024 | 94% | 25,000x | High | CollectR + progressive multiplier |
| Huff N' Puff CollectR | 23/04/2026 | 96% | 5,000x | Med-High | CollectR on 6×6 expanding grid |

### 5.5 Thunderkick

| Field | Value | Confidence |
|---|---|---|
| Signature mechanic | Character-driven single-hook designs; Explosivo wilds; peanut/level collection meters | [OBSERVED] [51] |
| Feel | Cleanest art direction of the group, deliberately restrained animation. Fewest simultaneous moving elements per spin. | [OBSERVED] [51] |
| **RTP regime shift** | 2021–early 2024: **96.05 – 96.46%**. From Mar 2024 (Xterminate) onward: **94.00 – 94.34%**. Nov 2025 Pink Elephants Trinity reverts to 96.18%. | [MEASURED-from-table] [51] |
| Max win band | 250x – 30,000x; modal 5,000–10,000x | [DERIVED] [51] |

| Flagship (2021+) | Released | RTP | Max win | Volatility | Mechanic |
|---|---|---|---|---|---|
| 12 Bolts of Thunder | 31/01/2024 | 96.15% | **30,000x** | High | thunder respins |
| Baron Bloodmore | 19/05/2021 | 96.07% | 25,000x | High | stacked symbols |
| Sword of Shoguns | 14/06/2023 | 96.15% | 25,200x | Very High | respins |
| Bones & Bounty | 18/10/2023 | 96.16% | 25,000x | Very High | Hold 'n Spin cash bonus |
| Xterminate | 27/03/2024 | **94.12%** | 25,000x | Very High | first of the 94% era |
| Ways of Athena | 11/12/2024 | 94.21% | 25,000x | Med-High | mystery symbols doubling |
| Pink Elephants Trinity | 12/11/2025 | 96.18% | 14,400x | High | peanut collection, 6 levels |
| Esqueleto Explosivo 3 | 23/10/2024 | 94.22% | 7,500x | Med-High | Explosivo Wild 3×3 blocks |

**Trap for the unwary:** two titles in the same catalogue can differ by **2.2 RTP points** purely by release date. Do not average a studio's RTP across eras.

### 5.6 Slotmill

| Field | Value | Confidence |
|---|---|---|
| Signature mechanic | **Fast Track** and **Burst Mode** — speed-of-play features rather than win features | [OBSERVED] [52] |
| Feel | Extremely tight RTP discipline: 44 of 52 titles land in **96.01 – 96.21%**. Volume studio, low variance in design language. | [MEASURED-from-table] [52] |
| RTP band | **95.20 – 96.48%**, mean ≈96.08% | [DERIVED] [52] |
| Max win band | 1,200x – **40,000x**; three titles at exactly 40,000x (Ragnarok 40K, Emberfall 40k, Tiki Thunder) | [OBSERVED] [52] |
| Min bet | £0.10 or £0.20 on every title | [MEASURED] [52] |

| Flagship (2021+) | Released | RTP | Max win | Volatility | Min bet |
|---|---|---|---|---|---|
| Ragnarok 40K | 20/05/2025 | 96.07% | **40,000x** | High | £0.20 |
| Dead Man's Drop | 19/08/2025 | 96.07% | 20,000x | Very High | £0.20 |
| Money Jar 2 | 08/08/2023 | 95.80% | 25,000x | Very High | £0.20 |
| Lucy Luck & the Quest for Coins | 10/02/2026 | 96.01% | 20,000x | High | £0.20 |
| Emberfall | 19/11/2024 | 96.10% | 15,000x | Very High | £0.20 |
| Coin Quest 2 | 14/12/2022 | 96.18% | 15,000x | High | £0.20 |
| Brew Brothers | 30/01/2024 | 96.09% | 12,000x | Very High | £0.20 |
| Super Fruit Smash | 27/09/2022 | 96.08% | 12,000x | High | £0.20 |

### 5.7 Peter & Sons

| Field | Value | Confidence |
|---|---|---|
| Founded / base | 2015 (FAQ says 2019), Malta, UKGC certified | [OBSERVED] [44] |
| Catalogue | 62 slots | [OBSERVED] [44] |
| Signature mechanic | Hand-illustrated grid slots with cascades + sticky/expanding/multiplier wilds; strong art identity over mechanical novelty | [OBSERVED] [44] |
| Feel | Illustration-led. The studio's differentiator is line art and character, not a proprietary engine. | [OBSERVED] [44] |
| RTP band | 95 – 97.38%; top titles Punch Club **97.38%**, Kaiser **97.00%**, Ore No Konbini 96.70% | [OBSERVED] [44] |
| Max win band | 10,000x – **121,500x** | [OBSERVED] [44] |

| Flagship | RTP | Max win | Volatility |
|---|---|---|---|
| Robin Nottingham Raiders | — | **121,500x** | — |
| Hammer of Gods | — | 51,000x | — |
| Barbarossa Dragon Empire | — | 40,000x | — |
| Mutagenes | — | 12,000x | High |
| Sands of Destiny | — | 10,000x | High |
| Evil Devil | — | 10,000x | High |
| Punch Club | **97.38%** | — | — |

### 5.8 AvatarUX

| Field | Value | Confidence |
|---|---|---|
| Founded / base | 2019, Malta, UKGC | [OBSERVED] [45] |
| Catalogue | 95 slots | [OBSERVED] [45] |
| Signature mechanic | **PopWins** — winning symbols "pop", each replaced by **2 symbols**, growing the reel by +2 positions per pop. Won CasinoBeats Game Mechanics of the Year 2023. | [OBSERVED] [57] |
| Ways expansion ceiling | **118,098 ways** (LolliPop, Gamdoom) — that is 2·3^10 (5 reels growing 3→? — see below) | [OBSERVED] [57] |
| Feel | Vertical growth. The grid physically gets taller mid-spin; every pop is a small re-layout, so the presentation is a sequence of grid reflows rather than reel stops. | [OBSERVED] [57] |
| RTP band | 94.00 – **97.97%**; house edge 3.5 – 4.5% | [OBSERVED] [45][57] |
| Max win band | 10,000x – **72,188x** | [OBSERVED] [45] |

| Flagship | RTP | Max win | Ways ceiling | Volatility |
|---|---|---|---|---|
| PopRocks | 96.40% | **72,188x** | — | Super-high |
| CherryPop | — | 56,386x | — | — |
| BountyPop | — | 55,000x | — | — |
| HipHopPop | 96.05% / 94.00% | 50,000x | — | Super-high |
| TikiPop Spooky Temples | — | 32,015x | — | Very High |
| Gamdoom (2025) | 96.32% | — | **118,098** | High |
| LolliPop PopWins | 95.82% | — | **118,098** | High |
| Kitty POPpins | up to 96.02% | 20,000x | **59,049** | High |
| POP Royale | **97.97%** | — | — | — |

Derived: 59,049 = 3^10 and 118,098 = 2 × 3^10 [DERIVED]. The ways ladder is built from a 3→9 row expansion across a fixed reel count, doubling once for the top tier.

### 5.9 BGaming

| Field | Value | Confidence |
|---|---|---|
| Founded | 2018, crypto-native positioning | [OBSERVED] [46] |
| Catalogue | **219 slots** — the largest in this document | [OBSERVED] [46] |
| Signature mechanic | Provably-fair layer on top of conventional slot math + bonus buy, Megaways licence, cascades, sticky wilds | [OBSERVED] [46] |
| Feel | Volume house. Competent production, no proprietary engine. Crypto-casino distribution is the moat, not design. | [OBSERVED] [46] |
| Rating | 7.6/10 studio, 6.8/10 average slot | [OBSERVED] [46] |

| Flagship | Max win | Volatility |
|---|---|---|
| Grand Patron | 10,000x | High |
| Wild West Trueways | 5,000x | Medium |
| Space Knight Merge Up | 5,000x | Medium |

**BGaming is the only studio in this list that ships a provably-fair verification layer on slot content** [OBSERVED][46] — relevant precedent if the owner wants that claim on a Stake Engine title (see §4 for why it can only apply to book selection).

### 5.10 Popiplay

| Field | Value | Confidence |
|---|---|---|
| Founded / licence | 2022, Curaçao, Swedish team | [OBSERVED] [42] |
| Catalogue | **83 slots**, 10 in 2026 | [OBSERVED] [42] |
| Signature mechanic | Bonus Buy + "Chance X" multiplier picks; licensed PopWins; cascades, hold-and-win, expanding wilds | [OBSERVED] [42] |
| Feel | Streamer-targeted. Mobile-first, loud, built around the buy button. | [OBSERVED] [42] |
| RTP band | ~96 – **98.21%** (Gamba Mamba and Xperiment Gold both 98.21%) | [OBSERVED] [42] |
| Distribution | Stake, BC.Game, Wild.io + regulated operators | [OBSERVED] [42] |

| Flagship | Max win | Volatility |
|---|---|---|
| RoxDogs | **30,000x** | Very High |
| Tik Tak Toad | 24,000x+ | High |
| Ruby Royal | 10,100x | High |
| Cultist | 10,000x | High |
| Maxzilla | 10,000x | High |

### 5.11 Fantasma Games

| Field | Value | Confidence |
|---|---|---|
| Founded / base | 2016, Stockholm; UKGC certified | [OBSERVED] [43] |
| Catalogue | 56 slots, 8 in 2026 | [OBSERVED] [43] |
| Signature mechanic | "Slots as Games" — RPG-flavoured progression layers over Megaways / Hold & Win frames | [OBSERVED] [43] |
| Feel | **Medium volatility lean** — the outlier in a field of Very-High studios | [OBSERVED] [43] |
| Max win band | **2,000x – 6,278x** — dramatically lower ceilings than every other studio here | [OBSERVED] [43] |

| Flagship | Max win | Volatility |
|---|---|---|
| Fortune Llama Hyper Heist | 6,278x | Medium |
| Coins of Thor Hold & Win | 2,000x | **Low** |
| Bounty Showdown | — | Medium |

**Contrast datapoint:** Fantasma's 2,000x low-volatility Hold & Win sits **75× below** Push's Razor Returns ceiling. If the owner wants a genuinely different feel from the Stake Engine crowd, the low-ceiling/high-frequency corner is empty on that platform.

### 5.12 Massive Studios (Stake Engine)

| Field | Value | Confidence |
|---|---|---|
| Founded | 2022, Melbourne AU; Stake Engine exclusive | [OBSERVED] [34] |
| Catalogue | 42 slots, 13 in 2026 | [OBSERVED] [34] |
| Signature mechanic | "Massive Reels" and "Massive Multiplier" reel modifiers; straightforward frames + bonus buy | [OBSERVED] [34] |
| Feel | The most commercially proven Stake Engine studio — *Jawsome* #17 and *Serpentina* #23 in Stake's top-50 by total bets | [OBSERVED] [27] |
| RTP band | up to **97.50%** (Zombie Rabbit Invasion) | [OBSERVED] [34] |
| Max win ceiling | **50,000x** on Jawsome, Joker Jam, Licence to Squirrel, Incredible, Mac and Cheese | [OBSERVED] [34] |

| Flagship | RTP | Max win | Volatility |
|---|---|---|---|
| Jawsome | **96.65%** | 50,000x | High |
| Drac's Stacks | **96.43%** | 25,000x base / **50,000x** with Game Enhancers or Bonus Buy | Very High |
| Serpentina | **96.53%** | 15,000x base / **30,000x** via Double Max | High |
| Hyde and Seek | — | 20,000x | High |
| Rooster Returns | — | 25,000x | High |
| Broadsiders! | — | 15,000x | High |
| Zombie Rabbit Invasion | **97.50%** | — | — |

**Key structural pattern — the "Double Max" / enhancer split.** Serpentina and Drac's Stacks both ship a **base ceiling and a doubled ceiling gated behind a paid mode** (15k→30k, 25k→50k) [OBSERVED][34]. That is the single most copyable Stake Engine commercial pattern: sell the ceiling, not just the trigger.

### 5.13 Twist Gaming (Stake Engine, Easygo Group)

| Field | Value | Confidence |
|---|---|---|
| Founded / owner | 2023, **Easygo Group** (Stake's parent) | [OBSERVED] [35] |
| Catalogue | 42 slots, 12 in 2026; **Medium volatility lean** | [OBSERVED] [35] |
| Signature mechanic | Cascades with a **progressive multiplier that doubles on every cascade and resets to 1x** when the chain ends; dual-grid bonus | [OBSERVED] [ Samurai Dogs Unleashed spec ] |
| Feel | The house style. The web-SDK's own default metadata is a Twist game (`twist-game.app` asset URLs) — Twist *is* the Stake Engine reference implementation. | [MEASURED] [20] |
| RTP | **97%** across the catalogue | [OBSERVED] [35] |

| Flagship | RTP | Max win | Grid | Volatility |
|---|---|---|---|---|
| Samurai Dogs: Unleashed | **97%** | **10,000x** | 5×3, 25 betways | High (some sources say Medium) |
| Clash of Fangs | 97% | 10,000x | — | Medium |
| Skyship Raiders | 97% | 5,000x | — | Medium |
| Fish | — | 20,000x | — | Medium |
| Pixel Farm, Biker Bucks, Wild Savannah, Wallaby Wilds, Realm of Rats, Win.exe | — | — | — | — |

Samurai Dogs Unleashed ranked **#25 in Stake's top 50 by total bets** in a recent quarter [OBSERVED][27].

### 5.14 Titan Gaming (Stake Engine)

| Field | Value | Confidence |
|---|---|---|
| Founded | 2024; Stake Engine + Carrot Gaming distribution; **#2 Stake Engine studio by turnover** | [OBSERVED] [33] |
| Catalogue | 66 slots, 31 in 2026 — the highest cadence measured | [OBSERVED] [33] |
| Signature mechanic | **Bonus Buy Battle** (multiple differently-priced buys with different risk shapes), scatter pays, mega symbols, cascading cluster grids | [OBSERVED] [55] |
| Feel | Picks one loud mechanic per title and commits. Very heavy on the buy menu. | [OBSERVED] [55] |
| RTP band | clusters tightly at **96.34%**; top 96.37% | [OBSERVED] [33] |

| Flagship | RTP | Max win | Volatility | Mechanic |
|---|---|---|---|---|
| Million X | — | **1,000,000x** | — | game-show Wheel Rush |
| Wizard 2000 | — | 200,000x | — | — |
| The Bandit | — | 100,000x | — | — |
| Switchcraft | **96.34%** | **50,000x** | High | Bonus Buy Battle |
| Hercules VS Hydra | ~96.34% | 15,000x | High | wild multipliers |
| Dragon Fiesta | **96.34%** | 10,000x | Medium | — |
| Puffer Stacks 2 | **96.37%** | — | — | 6×9 cascading cluster |
| Magic 1000 | **96.36%** | — | — | scatter pays |

**Million X at 1,000,000x is the highest slot ceiling in this document** — 6.7× above Relax's Money Train 4 [DERIVED]. It is only reachable on a Stake Engine title because the RGS max-win limit is a per-game `wincap` config value, not a platform constant.

### 5.15 Uppercut Gaming, MadLab Gaming, 18 Gaming, Mirror Image (Stake Engine long tail)

| Studio | Founded | Catalogue | Modal RTP | Modal max win | Volatility | Note |
|---|---|---|---|---|---|---|
| Uppercut Gaming | 2025 | 43 (33 in 2026) | **96.00%** (top 96.20% Rogues Wake) | **10,000x** | High | Phoenix 1000 / Olympus Doubles / Snow Temple all 96.00% + 10,000x + High |
| MadLab Gaming | 2025 | 22 (14 in 2026) | **96.01%** (top 96.50% Blast Blitz) | **10,000x** | High | Scarlet Tides, ZenFu Dojo, Aegis of Athena all identical 96.01%/10,000x/High |
| 18 Gaming | recent | 50 (14 in 2026) | — | 5,000 – 15,000x | Medium lean | Buffalo Blaze 2, Mystical Plum Grove, Golden Piggy all 15,000x |
| Mirror Image Gaming | recent | **8** | — | 5,000 – 10,000x | Med–High | **burst / pachinko drop** games, not reel slots |

All [OBSERVED][36][37][38][39].

**This is the honest picture of the Stake Engine acceptance bar:** three studios shipping 20–40 near-identical 96.00%/10,000x/High titles per year. Cloning is not filtered out. Differentiation has to come from feel, because it will not come from the math envelope.

### 5.16 Bullshark Games (not Stake Engine)

| Field | Value | Confidence |
|---|---|---|
| Founded / base | 2023, Tallinn EE | [OBSERVED] [41] |
| Catalogue | 42 slots, 17 in 2026; multi-operator distribution | [OBSERVED] [41] |
| Signature mechanic | Licensed/borrowed frames: Megaways, PopWins, InfiniReels, 4D Reels, Hold & Win, cascading reels, sticky/multiplier wilds. **No proprietary engine documented.** | [OBSERVED] [41] |
| RTP floor | "all slots >96%" | [OBSERVED] [41] |

| Flagship | RTP | Max win | Volatility |
|---|---|---|---|
| Astro Rumble | **96.39%** | 10,000x | High |
| Pickle Bandits | — | 12,000x | Medium |
| Jawsome Pirates | — | 12,000x | Medium |

### 5.17 Backseat Gaming (Hacksaw OpenRGS — the alternative to Stake Engine)

| Field | Value | Confidence |
|---|---|---|
| Founded / base | 2023, Birkirkara MT; founder Georgi Zagorchev | [OBSERVED] [40] |
| RGS | **Hacksaw Gaming OpenRGS** — the direct competitor channel to Stake Engine for an indie studio | [OBSERVED] [40] |
| Award | Rookie of the Year 2025 (SBC Europe, SlotCatalog) | [OBSERVED] [40] |
| Catalogue | 37 slots, 6 in 2026 | [OBSERVED] [40] |
| Signature mechanic | Grid mechanics + symbol upgrades, tuned for fast pacing; bonus buy standard | [OBSERVED] [40] |

| Flagship | Max win | Volatility |
|---|---|---|
| Hoot Shot The Sheriff | **25,000x** | High |
| Desert Temple | 15,000x | Medium |
| Infernus | 15,000x | High |
| Old Gun | 12,500x | High |
| Chocolate Rocket | 12,500x | High |

**Strategic note for the owner:** OpenRGS is the one documented alternative distribution route where an independent studio reached "Rookie of the Year" in two years while remaining independent [OBSERVED][40]. Worth a competitive read against the 10% Stake Engine share. **[GAP: OpenRGS revenue-share terms are not published.]**

### 5.18 Gamzix

| Field | Value | Confidence |
|---|---|---|
| Base / size | Tallinn EE, 51–200 staff | [OBSERVED] [ search ] |
| RTP band | ~95.9 – 96.5% typical; **Only Coins ships at 94.02%** | [OBSERVED] [ search ] |
| Signature mechanic | Coin hold-and-win variants; book variants | [OBSERVED] [ search ] |

| Flagship | Released | RTP | Max win | Volatility |
|---|---|---|---|---|
| Only Coins | 23/04/2025 | 94.02% | **50,000x** | Medium |
| Coin Win: Hold the Spin | — | 96% | 5,400x | Medium |
| Book of Zulu | — | ~96.3% | — | Med-High |

Coverage here is thinner than the other studios — see GAPS.

### 5.19 "Novibet-adjacent crypto studios" — corrected

**Novibet is an operator, not a studio.** Founded 2010, proprietary vertically-integrated platform hosted on Azure, 5,000+ third-party casino games licensed in, no in-house slot studio found [OBSERVED][ SEC/Artemis filings, search ]. The nearest thing to a "Novibet studio" is a **content partnership with DEGEN Studios** for its Greece platform [OBSERVED][ search ].

The genuinely crypto-native studios relevant to this brief are: **BGaming** (§5.9, provably-fair layer, 219 titles), **Popiplay** (§5.10, Stake/BC.Game/Wild.io distribution), **Gamzix** (§5.18), and the entire **Stake Engine long tail** (§1.1). Treat "Novibet-adjacent crypto studios" as a category that does not resolve to a real cluster.

---

## 6. Cross-studio comparison — the numbers that matter for positioning

| Studio | Modal RTP | Modal max win | Volatility lean | Cadence (titles/yr, recent) | RGS |
|---|---|---|---|---|---|
| Print Studios | 96.2% | 20,000x | High/Very High | ~6 | own |
| Push Gaming | 96.4% | 50,000x | High | ~3 | own |
| Relax Gaming | 96.1% | 50,000x | Very High | ~15 | own |
| ELK Studios | **94.0%** | 25,000–50,000x | High | ~6 | own |
| Thunderkick | 94.2% (post-2024) | 10,000x | Med-High | ~10 | own |
| Slotmill | 96.08% | 15,000x | High | ~10 | own |
| Peter & Sons | ~96.5% | 10,000–12,000x | High | ~8 | own |
| AvatarUX | ~96.1% | 20,000x | High/Very High | ~10 | own |
| BGaming | ~96% | 5,000–10,000x | Medium | ~30 | own |
| Popiplay | ~96.5% | 10,000x | High | ~10 | own |
| Fantasma | ~96% | **2,000–6,278x** | **Medium/Low** | ~8 | own |
| Bullshark | >96% | 12,000x | High | ~17 | multi-op |
| Backseat | — | 15,000x | High | ~6 | **Hacksaw OpenRGS** |
| Massive Studios | 96.5% | **50,000x** | High/Very High | ~13 | **Stake Engine** |
| Twist Gaming | **97.0%** | 10,000x | **Medium** | ~12 | **Stake Engine** |
| Titan Gaming | **96.34%** | 10,000x (outliers to 1M) | High | **~31** | **Stake Engine** |
| Paperclip Gaming | 96.0% | 10,000x | Med-High | **~32** | **Stake Engine** |
| Uppercut Gaming | **96.00%** | **10,000x** | High | **~33** | **Stake Engine** |
| MadLab Gaming | **96.01%** | **10,000x** | High | ~14 | **Stake Engine** |
| 18 Gaming | — | 15,000x | Medium | ~14 | **Stake Engine** |

**Derived positioning gaps on Stake Engine** (things nobody there is doing):
1. **Sub-5,000x ceiling with high hit frequency.** Fantasma's corner (2,000x / Low volatility) has zero Stake Engine occupants [DERIVED].
2. **RTP above 97.5%.** Only Massive's Zombie Rabbit Invasion (97.50%) and Paperclip's Dragonspire (97.5%) reach it; Relax's 99% Book of 99 has no Stake Engine analogue [DERIVED].
3. **Feel-first, low-cadence craft.** The median Stake Engine studio ships 14–33 titles a year. Push ships ~3. Nobody on Stake Engine is competing on per-title polish [DERIVED].

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "_meta": {
    "doc": "04-other-modern-studios-and-stake-engine-catalogue",
    "scope": "2021+ releases only",
    "sourcePrimary": "StakeEngine/web-sdk + StakeEngine/math-sdk (open source)",
    "confidenceLegend": ["MEASURED", "OBSERVED", "DERIVED", "ESTIMATE"]
  },

  "reelSpin": {
    "symbolSizePx": 120,
    "reelPaddingSymbolWidths": 0.53,
    "boardCols": 5,
    "boardRows": 3,
    "paddedReelLength": 5,
    "reelPreSpinSpeedPxPerMs": 2,
    "reelSpinSpeedPxPerMs": 3,
    "reelSpinSpeedBeforeBouncePxPerMs": 4,
    "reelBounceBackSpeedPxPerMs": 0.15,
    "reelBounceSizeMulti": 0.3,
    "reelBounceOvershootPx": 36,
    "reelPaddingMultiplierNormal": 1.2,
    "reelPaddingMultiplierAnticipated": 10,
    "reelSpinDelayMs": 145,
    "motionBlurVelocityPxPerFrame": 31,
    "easingPreSpinStart": "backIn",
    "easingSpinLoop": "linear",
    "easingBounceBack": "sineOut",
    "slideDurationFormula": "durationMs = distancePx / speedPxPerMs"
  },

  "reelSpinDerived": {
    "reelStopStaggerMs": 240,
    "reelStopTimesMs": [639, 879, 1119, 1359, 1599],
    "phaseALongSlideMs": [240, 480, 720, 960, 1200],
    "phaseBApproachMs": 159,
    "phaseCBounceBackMs": 240,
    "fullBaseSpinMs": 1599,
    "anticipationAddedMsPerReel": 2000,
    "anticipationLongSlideRatio": 8.33,
    "anticipatedReelTotalMsIndex3": 3119
  },

  "reelSpinTurbo": {
    "reelPreSpinSpeedPxPerMs": 5,
    "reelSpinSpeedPxPerMs": 5,
    "reelBounceSizeMulti": 0.05,
    "reelBounceOvershootPx": 6,
    "paddingIncrementSymbols": 0,
    "singleSlideMs": 121,
    "bounceBackMs": 40,
    "totalSpinMs": 161,
    "interReelStaggerMs": 0,
    "speedupVsBase": 9.9
  },

  "cascade": {
    "symbolSizePx": 80,
    "boardCols": 7,
    "boardRows": 7,
    "reelFallOutDelayMsPerCol": 145,
    "reelFallInDelayMsPerPaddingUnit": 80,
    "symbolFallOutSpeedPxPerMs": 3.5,
    "symbolFallOutIntervalMsPerRow": 20,
    "symbolFallInSpeedPxPerMs": 3.5,
    "symbolFallInIntervalMsPerRow": 30,
    "symbolFallInBounceSpeedPxPerMs": 0.15,
    "symbolFallInBounceSizeMulti": 0.5,
    "reelPaddingMultiplierNormal": 1.25,
    "reelPaddingMultiplierAnticipated": 18,
    "easingLandBounce": "backOut",
    "derivedFallOutTravelMs": 160,
    "derivedFallOutColSpreadMs": 870,
    "derivedFallOutRowSpreadMs": 140,
    "derivedBounceDistancePx": 40,
    "derivedBounceDurationMs": 266.7,
    "derivedLandTravelMs": 148.6,
    "derivedPerSymbolFallInMs": 415.3,
    "derivedFallInRowSpreadMs": 210,
    "derivedAnticipationHangMs": 1360
  },

  "cascadeTurbo": {
    "symbolFallOutSpeedPxPerMs": 7,
    "symbolFallOutIntervalMsPerRow": 0,
    "symbolFallInSpeedPxPerMs": 7,
    "symbolFallInIntervalMsPerRow": 0,
    "symbolFallInBounceSpeedPxPerMs": 0.3,
    "symbolFallInBounceSizeMulti": 0.25,
    "derivedBounceDurationMs": 66.7,
    "derivedPerSymbolFallInMs": 143.8
  },

  "winTiers": {
    "levels": [
      { "level": 1, "alias": "zero",        "type": "small",  "text": null,        "presentDurationMs": 0,     "bgm": null },
      { "level": 2, "alias": "standard",    "type": "small",  "text": null,        "presentDurationMs": 600,   "bgm": null },
      { "level": 3, "alias": "small",       "type": "small",  "text": null,        "presentDurationMs": 1000,  "bgm": null },
      { "level": 4, "alias": "nice",        "type": "medium", "text": null,        "presentDurationMs": 1500,  "bgm": null },
      { "level": 5, "alias": "substantial", "type": "medium", "text": null,        "presentDurationMs": 2000,  "bgm": null },
      { "level": 6, "alias": "big",         "type": "big",    "text": "BIG WIN",   "presentDurationMs": 6000,  "bgm": "bgm_winlevel_big" },
      { "level": 7, "alias": "superwin",    "type": "big",    "text": "SUPER WIN", "presentDurationMs": 18000, "bgm": "bgm_winlevel_superwin" },
      { "level": 8, "alias": "mega",        "type": "big",    "text": "MEGA WIN",  "presentDurationMs": 20000, "bgm": "bgm_winlevel_mega" },
      { "level": 9, "alias": "epic",        "type": "big",    "text": "EPIC WIN!", "presentDurationMs": 26000, "bgm": "bgm_winlevel_epic" },
      { "level": 10,"alias": "max",         "type": "big",    "text": "MAX WIN",   "presentDurationMs": 32000, "bgm": "bgm_winlevel_max" }
    ],
    "animationTriple": ["<alias>_intro", "<alias>_idle", "<alias>_exit"],
    "bigWinCliffRatio": 3.0,
    "winTierThresholdsX": "PER-TITLE — supplied as winLevelToBetAmountMultiplierThresholdMaps[gameType][level]; not in public SDK",
    "thresholdResolution": "sort thresholds desc, first where betAmountMultiplier >= threshold"
  },

  "coinParticles": {
    "continuous": {
      "substantial": { "speedPxPerSec": [300, 400],  "frequencySec": 0.20, "spawnRect": [300, 0], "emitterLifetime": -1 },
      "big":         { "speedPxPerSec": [650, 700],  "frequencySec": 0.18, "spawnRect": [300, 0], "emitterLifetime": -1 },
      "superwin":    { "speedPxPerSec": [750, 800],  "frequencySec": 0.15, "spawnRect": [400, 0], "emitterLifetime": -1 },
      "mega":        { "speedPxPerSec": [850, 900],  "frequencySec": 0.12, "spawnRect": [400, 0], "emitterLifetime": -1 },
      "epic":        { "speedPxPerSec": [950, 1050], "frequencySec": 0.11, "spawnRect": [500, 0], "emitterLifetime": -1 },
      "max":         { "speedPxPerSec": [1100, 1200],"frequencySec": 0.10, "spawnRect": [500, 0], "emitterLifetime": -1 }
    },
    "burst": {
      "substantial": { "speedPxPerSec": [450, 550],  "frequencySec": 0.0625, "scale": 0.35, "spawnRect": [300, 0], "emitterLifetime": 1 },
      "big":         { "speedPxPerSec": [700, 750],  "frequencySec": 0.045,  "scale": 0.35, "spawnRect": [300, 0], "emitterLifetime": 1 },
      "superwin":    { "speedPxPerSec": [800, 850],  "frequencySec": 0.0375, "scale": 0.35, "spawnRect": [300, 0], "emitterLifetime": 1 },
      "mega":        { "speedPxPerSec": [900, 950],  "frequencySec": 0.030,  "scale": 0.35, "spawnRect": [400, 0], "emitterLifetime": 1 },
      "epic":        { "speedPxPerSec": [1000, 1100],"frequencySec": 0.0275, "scale": 0.35, "spawnRect": [400, 0], "emitterLifetime": 1 },
      "max":         { "speedPxPerSec": [1150, 1250],"frequencySec": 0.020,  "scale": 0.35, "spawnRect": [450, 0], "emitterLifetime": 1 }
    },
    "derivedRateCoinsPerSecMin": 5,
    "derivedRateCoinsPerSecMax": 10,
    "derivedSpeedEscalation": 3.67,
    "derivedSpreadEscalation": 1.67
  },

  "audioSpriteMs": {
    "bgm_main": 132452.8,
    "bgm_freespin": 69120.0,
    "bgm_winlevel_big": 8000.0,
    "bgm_winlevel_superwin": 8000.0,
    "bgm_winlevel_mega": 8000.0,
    "bgm_winlevel_epic": 8000.0,
    "bgm_winlevel_max": 8000.0,
    "sfx_btn_general": 58.66,
    "sfx_btn_spin": 1005.58,
    "sfx_reel_stop_1": 243.63,
    "sfx_reel_stop_2": 246.67,
    "sfx_reel_stop_3": 240.99,
    "sfx_reel_stop_4": 241.97,
    "sfx_reel_stop_5": 239.89,
    "sfx_scatter_stop_1": 994.85,
    "sfx_scatter_stop_2": 1344.78,
    "sfx_scatter_stop_3": 1060.52,
    "sfx_scatter_stop_4": 996.15,
    "sfx_scatter_stop_5": 997.53,
    "sfx_scatter_reveal": 1487.37,
    "sfx_scatter_win": 1992.97,
    "sfx_scatter_win_v2": 3670.34,
    "sfx_anticipation_start": 1000.0,
    "sfx_anticipation": 7680.54,
    "sfx_bigwin_coinloop": 17125.01,
    "sfx_winlevel_standard": 1250.0,
    "sfx_winlevel_small": 1000.57,
    "sfx_winlevel_nice": 1474.29,
    "sfx_winlevel_substantial": 2490.32,
    "sfx_winlevel_end": 1998.91,
    "sfx_youwon_panel": 2996.69,
    "jng_intro_fs": 2002.59,
    "sfx_superfreespin": 6000.0,
    "sfx_fs_respins": 4062.49,
    "sfx_symbols_landing": 1202.59,
    "sfx_royals_landing": 1199.23,
    "sfx_wild_explode": 1401.22,
    "sfx_multiplier_landing": 999.48,
    "sfx_multiplier_up": 1499.25,
    "sfx_multiplier_update": 1607.82,
    "sfx_multiplier_reset": 584.42,
    "sfx_multiplier_win": 3791.68,
    "sfx_multiplier_combine_a": 1208.84,
    "sfx_multiplier_combine_b": 1045.85,
    "sfx_multiplier_explosion_a": 769.27,
    "sfx_multiplier_explosion_b": 2046.64,
    "sfx_multiplier_explosion_c": 1202.27,
    "tumble_win_1": 996.24,
    "tumble_win_2": 1134.67,
    "tumble_win_3": 1134.83,
    "tumble_win_4": 998.82,
    "tumble_win_5": 989.61
  },
  "audioMeta": {
    "codecs": ["ogg", "m4a", "mp3", "ac3"],
    "defaultCueVolume": 1.0,
    "spriteSlotPitchMs": 2000,
    "reelStopSfxMeanMs": 242.6,
    "reelStopSfxMatchesBounceBackMs": 240,
    "anticipationLoopCoversReels": 3.84
  },

  "betModes": {
    "BASE":      { "costMultiplier": 1.0,  "type": "default",  "defaultMaxWinX": 8888 },
    "ANTE":      { "costMultiplier": 1.2,  "type": "activate", "rule": "double free-spin trigger chance", "referenceGameCost": 1.25 },
    "SUPERANTE": { "costMultiplier": 5,    "type": "activate", "triggerOdds": "1 in 20", "guarantee": "1+ scatter every spin" },
    "SUPERSPIN": { "costMultiplier": 25,   "type": "activate", "rule": "stacked wilds on reel strips, 1 spin" },
    "BONUS":     { "costMultiplier": 100,  "type": "buy",      "globalMultiplierCapX": 64 },
    "SUPER":     { "costMultiplier": 200,  "type": "buy",      "globalMultiplierCapX": 256 }
  },

  "referenceGameMath": {
    "rtpAllModes": 0.97,
    "sdkSampleRtp": 0.967,
    "winCapX": 5000,
    "winCapEncodedPayoutMultiplier": 500000,
    "numReels": 5,
    "numRows": 3,
    "paylines": 20,
    "reelstripLengthBase": 285,
    "reelstripLengthFree": 270,
    "freeSpinTriggersBase": { "3": 8, "4": 12, "5": 15 },
    "freeSpinTriggersBaseTwistRef": { "3": 8, "4": 12, "5": 16 },
    "freeSpinRetrigger": { "2": 3, "3": 5, "4": 8, "5": 12 },
    "freeSpinRetriggerTwistRef": { "3": 4, "4": 6, "5": 8 },
    "anticipationTriggerScatters": 2,
    "anticipationTriggerScattersFreeGame": 1,
    "maximumBoardMultCluster": 512,
    "gridsByWinType": {
      "lines": [5, 3],
      "ways": [5, 3],
      "scatter": [6, 5],
      "cluster": [7, 7],
      "expandingWilds": [5, 5]
    },
    "bonusBuyCostByWinType": { "lines": 100.0, "ways": 100.0, "scatter": 200, "cluster": 200, "expandingWilds": 200.0 },
    "superSpinCost": { "webSdk": 25, "mathSdkExpWilds": 50 },
    "superSpinMaxWinX": 2000
  },

  "rtpBudgetLines": {
    "wincapRtpShare": 0.001,
    "wincapAvWinX": 5000,
    "derivedMaxWinHitRateOneInN": 5000000,
    "freegameRtpShare": 0.367,
    "freegameHitRateOneInN": 200,
    "derivedFreegameAvgWinX": 73.4,
    "basegameRtpShare": 0.599,
    "basegameHitRateOneInN": 3.5,
    "basegameHitFrequencyPct": 28.57,
    "derivedBasegameAvgWinX": 2.097,
    "totalRtp": 0.967,
    "bonusModeFreegameRtpShare": 0.966,
    "bonusModeCostX": 100,
    "derivedBonusModeAvgWinX": 96.6
  },

  "simulationQuotas": { "wincap": 0.001, "freegame": 0.1, "zero": 0.4, "basegame": 0.5 },

  "multiplierWeightTables": {
    "freegameNormal": { "2": 60, "3": 80, "4": 50, "5": 20, "10": 15, "20": 10, "50": 5, "totalWeight": 240, "derivedExpectedMult": 5.25 },
    "freegameWincap": { "2": 10, "3": 20, "4": 50, "5": 60, "10": 100, "20": 90, "50": 50, "totalWeight": 380, "derivedExpectedMult": 15.47 },
    "freegameZeroWin": { "2": 100, "3": 80, "4": 50, "5": 20, "10": 10, "20": 5, "50": 1, "totalWeight": 266, "derivedExpectedMult": 3.72 },
    "paddingWildMultiplier": { "2": 100, "3": 50, "4": 50, "5": 50, "10": 30, "20": 20, "50": 5, "totalWeight": 305, "derivedExpectedMult": 5.74 }
  },

  "scatterTriggerWeights": {
    "freegameNormal": { "3": 50, "4": 20, "5": 5, "totalWeight": 75, "derivedExpectedFreeSpins": 9.53 },
    "freegameWincap": { "4": 1, "5": 2, "totalWeight": 3, "derivedExpectedFreeSpins": 14.0 },
    "wincapReelWeights": { "FR0": 1, "WCAP": 5, "derivedWcapDrawProbability": 0.833 }
  },

  "optimiser": {
    "numShow": 5000,
    "numPerFence": 10000,
    "minMeanToMedian": 4,
    "maxMeanToMedian": 8,
    "pmbRtp": 1.0,
    "simTrials": 5000,
    "testSpins": [50, 100, 200],
    "testWeights": [0.3, 0.4, 0.3],
    "scoreType": "rtp",
    "scaling": [
      { "criteria": "basegame", "winRangeX": [1, 2],       "scaleFactor": 1.2, "probability": 1.0 },
      { "criteria": "basegame", "winRangeX": [10, 20],     "scaleFactor": 1.5, "probability": 1.0 },
      { "criteria": "freegame", "winRangeX": [1000, 2000], "scaleFactor": 0.8, "probability": 1.0 },
      { "criteria": "freegame", "winRangeX": [3000, 4000], "scaleFactor": 1.2, "probability": 1.0 }
    ],
    "fenceBias": { "appliedCriteria": ["basegame"], "biasRangesX": [[2.0, 3.0]], "biasWeights": [0.5] }
  },

  "rgsAcceptance": {
    "volatilityLimits": { "rtp": 0.967, "prob5k": 0.01, "prob10k": 0.005, "etl10k": 0.8, "etl40b": 0.9, "cvar": 800 },
    "limitEnforcement": "warnings.warn only in the public SDK — NOT a hard reject",
    "probScaleByBetCost": { "gte1000": 0.2, "gte500": 0.5, "gte200": 0.8, "default": 1.0 },
    "cvarCutoff": 0.999,
    "payoutMinNonZeroInt": 10,
    "payoutIncrementInt": 10,
    "derivedMinWinX": 0.1,
    "derivedWinGranularityX": 0.1,
    "payoutIntType": "uint64",
    "weightIntType": "uint64",
    "weightSumMax": 18446744073709551615,
    "bookExtensions": [".jsonl.zst", ".jsonl.zstd"],
    "bookRequiredKeys": ["id", "events", "payoutMultiplier"],
    "bookLutMatchMethod": "md5 of pickled int payout array",
    "requiredFilesPerMode": ["index.json", "lookUpTable_<mode>_0.csv", "books_<mode>.jsonl.zst"],
    "lutColumns": ["simulationNumber", "weight", "payoutMultiplier"],
    "simsPerModeRecommended": 100000,
    "simsPerModeReferenceRunPy": 10000,
    "uncompressedFileSizeWarningSims": 10000,
    "numThreads": 10,
    "rustThreads": 20,
    "batchingSize": 5000,
    "pythonMinVersion": "3.12",
    "requiresRustCargo": true
  },

  "rgsApi": {
    "endpoints": ["/wallet/authenticate", "/wallet/balance", "/wallet/play", "/bet/event", "/wallet/end-round"],
    "queryParams": ["sessionID", "lang", "device", "rgs_url"],
    "apiAmountMultiplier": 1000000,
    "bookAmountMultiplier": 100,
    "smallestFiatUnit": 0.01,
    "mostUsedBetIndexes": [0, 2, 5, 7, 10, 13, 15, 16, 20, 23, 25, 26, 28, 29, 30, 32, 36, 37, 38],
    "betValidation": "minBet <= bet <= maxBet AND bet % stepBet == 0",
    "errorCodes400": ["ERR_VAL", "ERR_IPB", "ERR_IS", "ERR_ATE", "ERR_GLE", "ERR_LOC"],
    "errorCodes500": ["ERR_GEN", "ERR_MAINTENANCE"],
    "bookEventTypes": ["reveal", "winInfo", "setWin", "setTotalWin", "finalWin", "freeSpinTrigger", "updateFreeSpin", "freeSpinEnd", "updateGlobalMult", "createBonusSnapshot"],
    "resumeSnapshotEventTypes": ["updateGlobalMult", "freeSpinTrigger", "updateFreeSpin", "setTotalWin"]
  },

  "webSdkStack": {
    "node": "22.16.0",
    "pnpm": "10.5.0",
    "svelte": 5,
    "pixijs": 8,
    "stateMachine": "xstate",
    "monorepo": "turborepo",
    "renderBridge": "pixi-svelte",
    "uiBaseSizePx": 150,
    "uiBaseFontSizePx": 45,
    "desktopBaseSizePx": 135,
    "portraitBaseSizePx": 198,
    "landscapeBaseSizePx": 165,
    "tabletBaseSizePx": 180,
    "desktopCanvas": [1422, 800],
    "landscapeCanvas": [1600, 900],
    "portraitCanvas": [800, 1422],
    "backgroundRatio": 2.039,
    "portraitBackgroundRatio": 0.5627
  },

  "stakeEngineEconomics": {
    "developerGgrSharePct": 10,
    "payoutCadence": "monthly",
    "upfrontCostUsd": 0,
    "minimumGuaranteeUsd": 0,
    "reviewToLiveHours": 24,
    "registeredDevelopersFirst3Months": 6000,
    "platformTurnoverTtmUsd": 3310000000,
    "audienceRegisteredUsersLow": 20000000,
    "audienceRegisteredUsersHigh": 36000000,
    "derivedHandlePerDollarStudioRevenueAt3_5PctHold": 286,
    "derivedStudioRevenueAt0_1PctPoolShareUsd": 11585,
    "derivedStudioRevenueAt1PctPoolShareUsd": 115850,
    "derivedLifetimeHandleToBreakEvenOn60kBuildUsd": 17100000
  },

  "stakeOriginals": {
    "houseEdgePct": 1.0,
    "rtpPct": 99.0,
    "rtpByGame": {
      "blackjack": 99.59, "videoPoker": 99.54, "baccarat": 98.94, "roulette": 97.30,
      "rockPaperScissors": 96.80, "chicken": 99, "crash": 99, "dice": 99,
      "dragonTower": 99, "drill": 99, "hilo": 99, "keno": 99, "limbo": 99,
      "mines": 99, "plinko": 99, "primedice": 99, "slide": 99, "tomeOfLife": 99, "wheel": 99
    },
    "minesMultiplierFormula": "0.99 * C(25,k) / C(25-m,k)",
    "minesMaxMultiplierX": 5148297,
    "minesMaxAtMinesM": 12,
    "minesMaxAtGemsK": 13,
    "limboMaxMultiplierX": 1000000,
    "limboWinProbabilityFormula": "p = 0.99 / targetMultiplier",
    "derivedLimboMaxOddsOneInN": 1010101,
    "plinkoMaxMultiplierX": 10000,
    "plinkoMaxMultiplierConflictingReportX": 1000,
    "outcomeSource": "HMAC-SHA256(serverSeed, clientSeed:nonce:cursor)",
    "provablyFair": true,
    "statefulGames": ["mines", "dragonTower", "keno"],
    "statelessGames": ["dice", "limbo", "plinko", "crash"]
  },

  "studioProfiles": {
    "printStudios":   { "rtpModal": 96.2,  "rtpMin": 92.86, "rtpMax": 96.55, "maxWinModalX": 20000, "maxWinMaxX": 50000, "volatility": "high", "titlesPerYear": 6,  "rgs": "own" },
    "pushGaming":     { "rtpModal": 96.4,  "rtpMin": 96.13, "rtpMax": 96.55, "maxWinModalX": 50000, "maxWinMaxX": 100000, "volatility": "high", "titlesPerYear": 3, "rgs": "own" },
    "relaxGaming":    { "rtpModal": 96.1,  "rtpMin": 96.1,  "rtpMax": 99.0,  "maxWinModalX": 50000, "maxWinMaxX": 150000, "volatility": "veryHigh", "titlesPerYear": 15, "rgs": "own" },
    "elkStudios":     { "rtpModal": 94.0,  "rtpMin": 94.0,  "rtpMax": 96.4,  "maxWinModalX": 25000, "maxWinMaxX": 50000, "volatility": "high", "titlesPerYear": 6, "rgs": "own", "policyRtpSinceNov2022": 94.0 },
    "thunderkick":    { "rtpModal": 94.2,  "rtpMin": 94.0,  "rtpMax": 96.46, "maxWinModalX": 10000, "maxWinMaxX": 30000, "volatility": "medHigh", "titlesPerYear": 10, "rgs": "own" },
    "slotmill":       { "rtpModal": 96.08, "rtpMin": 95.20, "rtpMax": 96.48, "maxWinModalX": 15000, "maxWinMaxX": 40000, "volatility": "high", "titlesPerYear": 10, "rgs": "own" },
    "peterAndSons":   { "rtpModal": 96.5,  "rtpMax": 97.38, "maxWinModalX": 11000, "maxWinMaxX": 121500, "volatility": "high", "titlesPerYear": 8, "rgs": "own", "catalogue": 62 },
    "avatarUX":       { "rtpModal": 96.1,  "rtpMin": 94.0,  "rtpMax": 97.97, "maxWinModalX": 20000, "maxWinMaxX": 72188, "volatility": "high", "titlesPerYear": 10, "rgs": "own", "catalogue": 95, "waysCeiling": 118098 },
    "bgaming":        { "rtpModal": 96.0,  "maxWinModalX": 7500,  "maxWinMaxX": 10000, "volatility": "medium", "titlesPerYear": 30, "rgs": "own", "catalogue": 219 },
    "popiplay":       { "rtpModal": 96.5,  "rtpMax": 98.21, "maxWinModalX": 10000, "maxWinMaxX": 30000, "volatility": "high", "titlesPerYear": 10, "rgs": "own", "catalogue": 83 },
    "fantasmaGames":  { "rtpModal": 96.0,  "maxWinModalX": 4000,  "maxWinMaxX": 6278, "volatility": "medium", "titlesPerYear": 8, "rgs": "own", "catalogue": 56 },
    "bullsharkGames": { "rtpModal": 96.39, "maxWinModalX": 12000, "maxWinMaxX": 12000, "volatility": "high", "titlesPerYear": 17, "rgs": "multiOperator", "catalogue": 42 },
    "backseatGaming": { "maxWinModalX": 15000, "maxWinMaxX": 25000, "volatility": "high", "titlesPerYear": 6, "rgs": "hacksawOpenRGS", "catalogue": 37 },
    "massiveStudios": { "rtpModal": 96.5,  "rtpMax": 97.50, "maxWinModalX": 25000, "maxWinMaxX": 50000, "volatility": "high", "titlesPerYear": 13, "rgs": "stakeEngine", "catalogue": 42 },
    "twistGaming":    { "rtpModal": 97.0,  "maxWinModalX": 10000, "maxWinMaxX": 20000, "volatility": "medium", "titlesPerYear": 12, "rgs": "stakeEngine", "catalogue": 42, "owner": "easygoGroup" },
    "titanGaming":    { "rtpModal": 96.34, "rtpMax": 96.37, "maxWinModalX": 10000, "maxWinMaxX": 1000000, "volatility": "high", "titlesPerYear": 31, "rgs": "stakeEngine", "catalogue": 66 },
    "paperclipGaming":{ "rtpModal": 96.0,  "rtpMin": 93.0,  "rtpMax": 97.5,  "maxWinModalX": 10000, "maxWinMaxX": 50000, "volatility": "medHigh", "titlesPerYear": 32, "rgs": "stakeEngine", "catalogue": 58 },
    "uppercutGaming": { "rtpModal": 96.00, "rtpMax": 96.20, "maxWinModalX": 10000, "volatility": "high", "titlesPerYear": 33, "rgs": "stakeEngine", "catalogue": 43 },
    "madlabGaming":   { "rtpModal": 96.01, "rtpMax": 96.50, "maxWinModalX": 10000, "volatility": "high", "titlesPerYear": 14, "rgs": "stakeEngine", "catalogue": 22 },
    "eighteenGaming": { "maxWinModalX": 15000, "volatility": "medium", "titlesPerYear": 14, "rgs": "stakeEngine", "catalogue": 50 },
    "mirrorImage":    { "maxWinModalX": 5000, "maxWinMaxX": 10000, "volatility": "medHigh", "rgs": "stakeEngine", "catalogue": 8, "genre": "burstPachinkoDrop" },
    "gamzix":         { "rtpModal": 96.2,  "rtpMin": 94.02, "rtpMax": 96.5, "maxWinModalX": 5400, "maxWinMaxX": 50000, "volatility": "medium", "rgs": "own" }
  },

  "namedFlagshipMath": {
    "wildSwarmTripleHive": {
      "studio": "pushGaming", "released": "2025-07-30",
      "rtp": 96.48, "rtpAlts": [94.33, 85.38], "maxWinX": 23902,
      "grid": [5, 4], "paylines": 20, "volatility": "medium",
      "bonusHitRateOneInN": 66,
      "freeSpinsByHives": { "1": 7, "2": 10, "3": 12 },
      "reelMultipliersX": [2, 4, 8],
      "jackpotTokens": { "mini": 2, "minor": 3, "maxi": 4, "mega": 5, "grand": 6 },
      "baseGamePayRangeX": [0.1, 10], "betRange": [0.10, 100]
    },
    "moneyTrain4":    { "studio": "relaxGaming", "released": "2023-09", "rtp": 96.1,  "maxWinX": 150000, "volatility": "veryHigh" },
    "razorReturns":   { "studio": "pushGaming",  "released": "2023-07-04", "rtp": 96.55, "maxWinX": 100000, "volatility": "high" },
    "bookOf99":       { "studio": "relaxGaming", "released": "2021-05", "rtp": 99.0,  "maxWinX": 12075, "volatility": "medHigh" },
    "uncleProfit":    { "studio": "printStudios","released": "2025-06", "rtp": 96.08, "maxWinX": 50000, "volatility": "high" },
    "cashDefense":    { "studio": "printStudios","released": "2023-05", "rtp": 96.29, "rtpWithScatterBoost": 96.64, "maxWinX": 20000, "volatility": "high" },
    "nitropolis5":    { "studio": "elkStudios",  "released": "2024-07-23", "rtp": 94.0, "maxWinX": 50000, "volatility": "high" },
    "twelveBoltsOfThunder": { "studio": "thunderkick", "released": "2024-01-31", "rtp": 96.15, "maxWinX": 30000, "volatility": "high" },
    "ragnarok40k":    { "studio": "slotmill",    "released": "2025-05-20", "rtp": 96.07, "maxWinX": 40000, "volatility": "high", "minBetGbp": 0.20 },
    "jawsome":        { "studio": "massiveStudios", "rtp": 96.65, "maxWinX": 50000, "stakeTop50Rank": 17 },
    "serpentina":     { "studio": "massiveStudios", "rtp": 96.53, "maxWinBaseX": 15000, "maxWinDoubleMaxX": 30000, "stakeTop50Rank": 23 },
    "dracsStacks":    { "studio": "massiveStudios", "rtp": 96.43, "maxWinBaseX": 25000, "maxWinEnhancedX": 50000, "volatility": "veryHigh" },
    "samuraiDogsUnleashed": { "studio": "twistGaming", "rtp": 97.0, "maxWinX": 10000, "grid": [5,3], "betways": 25, "stakeTop50Rank": 25, "multiplierRule": "doubles per cascade, resets to 1x on no-cascade" },
    "switchcraft":    { "studio": "titanGaming", "rtp": 96.34, "maxWinX": 50000, "volatility": "high" },
    "millionX":       { "studio": "titanGaming", "maxWinX": 1000000 },
    "poprocks":       { "studio": "avatarUX", "rtp": 96.40, "maxWinX": 72188, "volatility": "superHigh" },
    "gamdoom":        { "studio": "avatarUX", "released": "2025", "rtp": 96.32, "waysCeiling": 118098 },
    "kittyPoppins":   { "studio": "avatarUX", "rtp": 96.02, "maxWinX": 20000, "waysCeiling": 59049 }
  },

  "positioningGapsOnStakeEngine": [
    "sub-5000x ceiling with high hit frequency (Fantasma corner) — zero occupants",
    "RTP above 97.5% — only 2 titles across all Stake Engine studios",
    "low-cadence craft build — median Stake Engine studio ships 14-33 titles/yr"
  ]
}
```

---

## GAPS

- **Stake Engine hard acceptance thresholds are unpublished.** The 0.967 RTP / prob5k 1e-2 / cvar 800 set in `utils/rgs_verification.py` fires a `warnings.warn`, not an exception, and live Paperclip titles ship at 93.0% and 97.5%. **Evidence that would settle it:** the ACP submission response payload, or a rejected-submission error message from a real studio.
- **The ACP submission flow itself.** Docs say the S3 `upload_to_aws()` route is temporary and games will "eventually" go via an ACP; nothing describes account creation, entity/KYC requirements, whether a licence is needed, or the review checklist. **Evidence:** a screenshot/walkthrough of the stake-engine.com dashboard post-login, or the ACP API reference.
- **Certification cost and who pays.** Paperclip is iTechLabs-RNG-certified; unclear whether Stake requires this of every publisher, whether Stake covers it, or whether the platform-level licence suffices. **Evidence:** Stake Engine terms of service or a publisher agreement.
- **Turnover vs GGR contradiction.** One source reports $3.31bn *turnover*; another reports ">$3bn *gross revenue*" for the same 12 months. At a ~3.5% hold those differ by ~28×. **Evidence:** a Stake/Easygo financial disclosure or a primary Stake Engine press release with the exact wording.
- **Win-level threshold x-values.** `winLevelToBetAmountMultiplierThresholdMaps` is required by `createGetWinLevelDataByBookEventAmount()` but the reference values are not in the public repo. **Evidence:** any shipped Stake Engine game bundle's `stateGame`/threshold map, or a Storybook fixture.
- **Frame-rate target and tick source.** The SDK uses px/ms speeds and Svelte `Tween`, which is rAF-driven; no explicit fps cap, no fixed-timestep, no `timeScale` numeric values found for turbo beyond the boolean `stateBet.isTurbo`. **Evidence:** `stateBet.svelte.ts` `timeScale()` implementation (referenced by `Anticipation.svelte` but not read).
- **Live 5 Gaming.** No provider page found on either aggregator used here; no 2021+ RTP/max-win table obtained. Treated as uncovered rather than guessed. **Evidence:** Live 5's own game info screens or a provider index that carries them.
- **Gamzix** coverage is thin — one confirmed 2025 title (Only Coins, 94.02% / 50,000x) and two undated. **Evidence:** Gamzix's own game catalogue pages with paytable screenshots.
- **Peter & Sons per-title RTPs.** Studio-level RTP leaders are known (97.38 / 97.00 / 96.70) but the flagship titles' individual RTPs are not. **Evidence:** in-game paytable screens.
- **"Novibet-adjacent crypto studios" does not resolve.** Novibet is an operator with no in-house studio; its only studio-adjacent link found is a DEGEN Studios content deal for Greece. If the owner meant a specific studio, the brief needs rewording. **Evidence:** the owner clarifying which studio they had in mind.
- **Plinko max multiplier conflict.** Sources give both 10,000x (Expert, 16 rows) and 1,000x. **Evidence:** Stake's own Plinko payout table at 16 rows / high risk.
- **Bullshark Games and Backseat Gaming per-title RTPs** are mostly absent (aggregator shows rating in the RTP column for several rows). **Evidence:** game info screens.
- **Hit frequencies** are missing for almost every studio except Push's Wild Swarm Triple Hive (1 in 66 bonus) and the SDK reference (1 in 3.5 base, 1 in 200 free-game, 1 in 5,000,000 max-win). Review sites publish RTP and max win far more consistently than hit rate. **Evidence:** Slot Tracker / SlotCatalog measured-session datasets, or PAR sheets.
- **Anticipation SFX pitch ladder.** The five `sfx_reel_stop_*` and five `sfx_scatter_stop_*` cues are almost certainly a rising pitch ladder, but no Hz/semitone values are recoverable from the sprite JSON. **Evidence:** spectral analysis of the sprite audio (out of scope — would require downloading the asset).

---

## SOURCES

1. https://stakeengine.github.io/math-sdk/math_docs/general_overview/
2. https://stakeengine.github.io/math-sdk/math_docs/quickstart/
3. https://stakeengine.github.io/math-sdk/rgs_docs/data_format/
4. https://stakeengine.github.io/math-sdk/rgs_docs/RGS/
5. https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/repeat_info/
6. https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/configuration_section/betmode_overview/
7. https://mintlify.wiki/StakeEngine/math-sdk/guides/configuration
8. https://mintlify.wiki/StakeEngine/math-sdk/concepts/game-format
9. https://github.com/StakeEngine/math-sdk — `games/0_0_lines/game_config.py`, `games/0_0_ways/game_config.py`, `games/0_0_cluster/game_config.py`, `games/0_0_scatter/game_config.py`, `games/0_0_expwilds/game_config.py`, `games/0_0_lines/run.py`
10. https://github.com/StakeEngine/math-sdk — `games/0_0_lines/game_optimization.py`
11. https://github.com/StakeEngine/math-sdk — `utils/rgs_verification.py`
12. https://github.com/StakeEngine/math-sdk — `utils/analysis/distribution_functions.py`
13. https://github.com/StakeEngine/web-sdk — `apps/lines/src/game/constants.ts`
14. https://github.com/StakeEngine/web-sdk — `packages/utils-slots/src/createReelForSpinning.svelte.ts`, `packages/utils-slots/src/createEnhanceBoardSpin.ts`, `packages/utils-slots/src/createEnhanceBoardPreSpin.ts`
15. https://github.com/StakeEngine/web-sdk — `packages/utils-slots/src/createReelForCascading.svelte.ts`
16. https://github.com/StakeEngine/web-sdk — `apps/cluster/src/game/constants.ts`
17. https://github.com/StakeEngine/web-sdk — `apps/lines/src/game/winLevelMap.ts`, `packages/constants-shared/time.ts`, `packages/utils-shared/winLevel.ts`
18. https://github.com/StakeEngine/web-sdk — `packages/constants-shared/particleCoin.ts`
19. https://github.com/StakeEngine/web-sdk — `packages/constants-shared/bet.ts`
20. https://github.com/StakeEngine/web-sdk — `packages/state-shared/src/constants.ts`
21. https://github.com/StakeEngine/web-sdk — `apps/lines/static/assets/audio/sounds.json`
22. https://github.com/StakeEngine/web-sdk — `apps/lines/src/game/sound.ts`
23. https://github.com/StakeEngine/web-sdk — `apps/lines/src/game/config.ts`
24. https://github.com/StakeEngine/web-sdk — `apps/lines/src/game/typesBookEvent.ts`, `apps/lines/src/game/utils.ts`, `apps/lines/src/components/Anticipation.svelte`
25. https://mintlify.wiki/StakeEngine/web-sdk/introduction
26. https://github.com/StakeEngine/web-sdk — `README.md`
27. https://next.io/news/b2b-news/stake-unveils-new-stake-engine-build-launch-earn-the-engine-is-yours/
28. https://slotslaunch.com/blog/stake-engine
29. https://sharpr.substack.com/p/stake-wants-to-be-the-apple-of-casino
30. https://bonustiime.com/providers/paperclip-gaming/
31. https://paperclip-gaming.com/games
32. https://slotcatalog.com/en/soft/paperclip-gaming
33. https://bonustiime.com/providers/titan-gaming/
34. https://bonustiime.com/providers/massive-studios/
35. https://bonustiime.com/providers/twist-gaming/
36. https://bonustiime.com/providers/madlab-gaming/
37. https://bonustiime.com/providers/18-gaming/
38. https://bonustiime.com/providers/mirror-image-gaming/
39. https://bonustiime.com/providers/uppercut-gaming/
40. https://bonustiime.com/providers/backseat-gaming/
41. https://bonustiime.com/providers/bullshark-games/
42. https://bonustiime.com/providers/popiplay/
43. https://bonustiime.com/providers/fantasma-games/
44. https://bonustiime.com/providers/peter-and-sons/
45. https://bonustiime.com/providers/avatarux/
46. https://bonustiime.com/providers/bgaming/
47. https://www.olbg.com/slots/articles/print-studios-slots
48. https://www.olbg.com/slots/articles/push-gaming-slots
49. https://www.olbg.com/slots/articles/relax-gaming-slots
50. https://www.olbg.com/slots/articles/elk-studios-slots
51. https://www.olbg.com/slots/articles/thunderkick-slots
52. https://www.olbg.com/slots/articles/slotmill-slots
53. https://fruityslots.com/slots/reviews/wild-swarm-triple-hive/
54. https://stakebonushub.com/originals/
55. https://area51central.com/best-stake-engine-studios-ranked-for-distinctive-slot-mechanics/
56. https://bonustiime.com/providers/ (provider index — 857 slugs enumerated)
57. https://stake.com/blog/avatarux-popwins-slot-mechanic-explained
58. https://www.ltccasino.io/blog/avatarux-full-game-list/
59. https://ballislife.com/betting/reviews/stake-us/limbo/ and https://deadspin.com/sweepstakes-casinos/news/the-best-stake-original-game-to-play-right-now/
60. https://stakeengine.github.io/math-sdk/math_docs/uploads_section/upload_info/
