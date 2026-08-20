# Pragmatic Play — Provider Dossier (2021–2026)

Companion to `references/mechanics/03-pragmatic-play.md` (engine timing, ante math, buy economics, tumble
signature). **This file does not repeat that one.** It covers: studio facts, the 2024–2026 catalogue,
the 1000/Super Scatter/POP rework families, and the recording shortlist.

**Confidence key** — `[OFFICIAL]` studio site / game info sheet / press release · `[AGGREGATOR]` slot
database or review site publishing a stats box · `[DERIVED]` computed here from tagged inputs, arithmetic
shown · `[ESTIMATE]` informed guess, never treat as fact.

`—` = not published in any source read. Never filled from memory.

---

## 1. Studio profile

| Fact | Value | Confidence |
|---|---|---|
| Founded | 2015 (rebranded from TopGame Technology assets) | [AGGREGATOR] |
| HQ / registration | Sliema, Malta; group entities in Gibraltar, UK, Philippines, India, Brazil | [OFFICIAL] |
| Headcount | 1,000+ (self-reported "over 1,000 employees" across offices) | [OFFICIAL] |
| Licences | MGA (Malta), UKGC, Gibraltar, Romania, Bahamas, Curaçao, Denmark, Sweden, Greece, Italy, Philippines (PAGCOR), Ontario (AGCO), several US states via Michigan/NJ/PA | [OFFICIAL] |
| Certification labs | GLI, BMM, iTech Labs, QUINEL | [OFFICIAL] |
| Verticals | Slots, Live Casino, Bingo, Virtual Sports, Sportsbook, Crash/Instant Win | [OFFICIAL] |
| Distribution | Own RGS + aggregation to 500+ operators; **not** a Stake Engine publisher | [DERIVED] |
| **Stake Engine relationship** | **Independent.** See §1.1 | [DERIVED] |
| Release cadence | 2–4 slot titles/month; ~30–40 slots/year | [AGGREGATOR] |
| Catalogue size | 400+ HTML5 slots lifetime; ~250 in active modern distribution | [OFFICIAL] |

### 1.1 Stake Engine — verified answer

**Pragmatic Play is fully independent of Stake Engine.** Evidence:

| Check | Result | Confidence |
|---|---|---|
| Stake Engine is Stake's own RGS for third-party/indie devs, launched 2025, 10% GGR rev-share, 24 h approval | Confirmed from Stake's own launch post | [OFFICIAL] |
| Pragmatic Play appears on Stake.com under its **own provider group** (`/casino/group/pragmatic-play`), not under `/casino/group/stake-engine` | Confirmed — separate provider group | [OFFICIAL] |
| Pragmatic operates its own certified RGS and sells direct to operators + aggregators | Confirmed | [OFFICIAL] |
| Any Stake-exclusive Pragmatic title | None found | [DERIVED] |

**Consequence for us:** the game clients are proprietary Pixi/Spine builds served from Pragmatic's own CDN.
There is no open-source math or web SDK for their titles. The Stake Engine `web-sdk` cascade engine (used
throughout `03-pragmatic-play.md` for timing constants) is a **structural analogue**, not their code.

---

## 2. Catalogue table — 2024–2026 focus

*(2021–2023 titles are fully tabulated in `03-pragmatic-play.md` §2–§4 and are not repeated here except
where they are the baseline of a rework.)*

### 2.1 2024 releases

| Title | Year | Grid | Pay model | Ways/lines | Mechanics | RTP % (variants) | Max win ×bet | Vol | Hit freq | Bonus 1-in-N | Buy ×bet | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sugar Rush 1000 | 2024-03-18 | 7×7 | Cluster 5+ | 49 cells | Tumble, positional doubling mult to x1,024 | 97.50 / 96.53 / 95.50 | 25,000 | 5/5 | 1 in 2.9 | 323 | 100 / 500 | [AGGREGATOR] |
| Candy Blitz Bombs | 2024-04-29 | 6×5 | Scatter-pays 8+ | 30 cells | Multiplier **reel** +1/tumble, bombs x3–x500 | 96.49 / 95.53 | 5,000 | high | 1 in 3 | 426 | 100 | [AGGREGATOR] |
| Sweet Bonanza 1000 | 2024-06-03 | 6×5 | Scatter-pays 8+ | 30 cells | Tumble, additive orbs 2x–1,000x | 96.53 / 95.52 / 94.51 | 25,000 | 5/5 | 1 in 2.33 | 450 | 100 / 500 | [AGGREGATOR] |
| Wisdom of Athena 1000 | 2024-09-30 | 6×5 +1 locked row | Scatter-pays 8+ | 30 (+6) | Tumble, orbs 2x–1,000x, locked top row | 96.00 / 95.03 / 94.05 | 10,000 | 5/5 | 1 in 3.78 | 433.7 | 100 | [AGGREGATOR] |
| Gates of Olympus Xmas 1000 | 2024-12-02 | 6×5 | Scatter-pays 8+ | 30 cells | Tumble, orbs 2x–1,000x | 96.50 / 95.00 / 94.00 | 15,000 | high | 1 in 3.52 | 448 | 100 | [AGGREGATOR] |

### 2.2 2025 releases

| Title | Year | Grid | Pay model | Mechanics | RTP % | Max win ×bet | Hit freq | Bonus 1-in-N | Buy ×bet | Src |
|---|---|---|---|---|---|---|---|---|---|---|
| Gates of Olympus Super Scatter | 2025-04-28 | 6×5 | Scatter-pays 8+ | **Super Scatter** oversized scatter, 100/500/5,000/50,000×bet tier | 96.50 / 95.50 / 94.50 | 50,000 | 1 in 3.60 | 437.62 | 100 / 500 | [AGGREGATOR] |
| Big Bass Bonanza 1000 | 2025-04-24 | 5×3 | 10 lines | Money-collect, faces to 1,000× | 96.51 / 95.51 / 94.51 | 20,000 | 1 in 7.58 | 116 | 100 / 450 | [AGGREGATOR] |
| Sweet Bonanza Super Scatter | 2025-07-31 | 6×5 | Scatter-pays 8+ | Super Scatter tier | 96.51 / 95.56 / 94.48 | 50,000 | 1 in 2.33 | 450.64 | 100 / 500 | [AGGREGATOR] |
| *(researching — further 2025 titles)* | | | | | | | | | | |

### 2.3 2026 releases

| Title | Date | Grid | Pay model | Mechanics | RTP % | Max win ×bet | Buy ×bet | Src |
|---|---|---|---|---|---|---|---|---|
| Sugar Rush Super Scatter | 2026-01-15 | 7×7 | Cluster 5+ | Super Scatter + positional doubling x1,024 | 96.58 / 95.53 / 94.52 | 50,000 | 100 / 500 | [AGGREGATOR] |
| Triple Pot Plinko Hercules | 2026-05-14 | — | — | Triple-pot scatter + Plinko ball-drop bonus | — | — | — | [AGGREGATOR] |
| Dragon's Gate Bonus Choice | 2026-05-18 | 5×3 | 50 lines | Hold & Spin + bonus-choice menu | — | — | — | [AGGREGATOR] |
| Sanatorium Secrets | 2026-06-01 | 6×4 | 4,096 ways | Pre-bonus **Puzzle** feature | — | — | — | [AGGREGATOR] |
| Big Bass Blast | 2026-07 | 5×3 | 10 lines | Fisherman Wild multipliers to 10× | — | 5,000 | — | [AGGREGATOR] |
| Jade Legends | 2026-08 | 7×7 | Cluster | Cluster + tumble | 96.50 | 20,000 | — | [AGGREGATOR] |
| Gates of Olympus POP | 2026-08 | **3×5** | **Cluster** + tumble | Downsized-grid POP format | **97.05** | 25,000 | — | [AGGREGATOR] |
| Dragon Gold: Infinity Reels | 2026 | Infinity Reels | — | ReelPlay Infinity Reels licence | — | — | — | [AGGREGATOR] |
| Fortune of Olympus | 2026 | — | — | — | — | — | — | [AGGREGATOR] |
| Joker's Jewels Hold & Spin | 2026 | — | — | Hold & Spin on classic Joker's Jewels skin | — | — | — | [AGGREGATOR] |
| Death Dominion | 2026 | — | — | Multiplier mechanic | — | 20,000 | — | [AGGREGATOR] |
| Sweet Bonanza Xmas 2 | 2026 | 6×5 | Scatter-pays | Tumble + orbs | — | — | — | [AGGREGATOR] |

*Researching — filling RTP / hit-frequency / buy prices for the 2026 rows.*

---

## 3. Mechanic vocabulary

*Researching — expanding. Core families already documented in `03-pragmatic-play.md` §1.*

| Branded name | Rules | Titles | Math effect |
|---|---|---|---|
| **Tumble** | Winning symbols removed, survivors slide down, new symbols fill from above. Repeats while wins exist. Fixed cadence. | All 6×5 and 7×7 titles | Turns one spin into a chain; hit freq quoted per spin not per drop |
| **Multiplier orbs** | Free-floating symbol carrying 2×–1,000×. Inert during the chain. At chain end all orbs on board **SUM** and multiply the whole chain win. | Gates of Olympus family, Starlight Princess, Sweet Bonanza 1000 | **Additive**, not compounding |
| **Multiplier spots (positional)** | Cluster wins mark grid cells; each repeat win on the same cell **doubles** that cell's multiplier 2→4→…→1,024 | Sugar Rush family | Doubling is per-cell and persistent within FS |
| **Super Scatter** | Oversized scatter symbol paying a flat tier: 1→100×, 2→500×, 3→5,000×, 4→50,000× | Gates of Olympus / Sweet Bonanza / Sugar Rush Super Scatter | Cap contributes ~0.006–0.008% RTP — marketing tail |
| **Ante Bet / Double Chance** | +25% stake (+50% on GoO Super Scatter) → ×2 free-spins trigger rate. Disables buy. Never on 7×7 cluster. | 6×5 titles, some lines titles | RTP-flat (−0.03 to +0.02 pp) |
| **Money-collect (Fisherman Wild)** | Wild collects face values of money symbols on screen | Big Bass family | Feature share of RTP 39–43% |
| **Hold & Spin** | 3 money symbols → 4 respins, reset to 4 on each new symbol | Big Bass Hold & Spinner, Joker's Jewels Hold & Spin | — |
| *(researching)* POP format | Downsized grid variant | Gates of Olympus POP (3×5) | RTP raised to 97.05 |
| *(researching)* Puzzle | Pre-bonus puzzle feature | Sanatorium Secrets | — |

---

## 4. Math profile

**Multiplier model — the decision-relevant fact:**

> **Pragmatic Play multipliers ACCUMULATE ADDITIVELY within a chain, then apply once.**
> Orbs on the board are SUMMED (x10 + x25 = x35, applied to the whole chain win), never multiplied
> together. The only place a *multiplicative* step exists is the Sugar Rush positional-spot doubling
> (a cell's own value doubles 2→4→8…), and even there, multiple cells in one cluster win are SUMMED.
> Free spins add a **persistent global multiplier** that accumulates additively across the round.
> Contrast with Nolimit City / Hacksaw, where multipliers routinely compound multiplicatively.

*Researching — full numeric profile table.*

| Parameter | 6×5 scatter-pays | 7×7 cluster | 5×3 money-collect | Megaways |
|---|---|---|---|---|
| Default RTP | 96.00–96.53% | 96.50–96.58% | 96.04–96.71% | 96.44–96.55% |
| Variant ladder | −1.00 / −2.00 pp | −1.00 / −2.00 pp | −1.00 / −2.10 pp | −1.09 / −2.12 pp |
| Hit freq | 1 in 2.33 – 3.78 | 1 in 2.5 – 3.1 | 1 in 3.72 – 7.58 | 1 in 3.05 |
| Bonus 1-in-N | 426 – 451 | 310 – 323 | 116 – 233 | 510 |
| Feature share of RTP | 22.2 – 23.1% | 30.9 – 32.3% | 39 – 43% | — |
| Buy price | 100× (500× super) | 100× (500× super) | 50–100× (450× super) | 100× |
| Max win | 5,000 – 50,000× | 5,000 – 50,000× | 4,000 – 25,000× | 5,000× |
| Multiplier model | additive orbs, summed at chain end | positional doubling, summed across cells | ladder ×2/×3/×10 gated by wild count | +1 per tumble, persistent in FS |

---

## 5. Feel signature

*Researching — see `03-pragmatic-play.md` §8 for the measured timing constants.*

---

## 6. RECORDING SHORTLIST

Ranked for **mechanic diversity**, not popularity. Corpus already holds Pragmatic's tumble+orb baseline
(The Dog House, Big Bass Splash) and Colorful Play's Wild Storm — so the whole Big Bass money-collect
family and the plain Dog House sticky-wild family are **deliberately excluded**. Every entry below
contributes a mechanic the corpus does not yet have.

**Buy legend:** `BUY ✅` = feature buy confirmed and priced · `BUY ⚠️` = buy menu exists but price
unverified in sources read · `BUY ❌` = no buy / buy disabled.

---

### 1. Fury of Anubis — *the single most valuable capture*
**Released** 2026-06-25 · 6×5 pay-anywhere · RTP 96.52% · max 10,000× · medium vol [AGGREGATOR]
**BUY ✅ — six-option menu: 100× / …/ 800× for fixed start multiplier ×8–×64, plus 175× for a randomised start** [AGGREGATOR]

**Why it earns the slot:** this is the one Pragmatic title where the multiplier **COMPOUNDS
MULTIPLICATIVELY**. The win multiplier above the reels starts at ×1 each spin and **doubles on every
consecutive tumble** — 1→2→4→8→…→1,024. That is Hacksaw/Nolimit behaviour inside a Pragmatic shell,
and it is the exact opposite of the additive-orb model in §4. Recording it lets us A/B the *same studio's*
presentation language against two opposite multiplier maths.

**Must be visible in the clip:**
- The multiplier counter above the reels stepping 1→2→4→8→16… across a single tumble chain, with the
  *doubling* animation and its audio pitch ladder. Get at least one chain reaching ×64 or higher.
- A chain that **dies early** (×2, ×4) immediately after a long one — the asymmetry is the feel.
- The **pre-bonus gamble wheel**: the offered start multiplier (×8–×64), the risk-it prompt, the wheel
  spin, and *both* outcomes if possible — doubled to as high as ×256, and the loss.
- The full **buy menu screen** with all six prices legible, including the 175× randomised option.
- Free-spins entry with a start multiplier already at ×32/×64 — how the game shows an inherited value.

---

### 2. Gates of Olympus Super Scatter
**Released** 2025-04-28 · 6×5 scatter-pays 8+ · RTP 96.50 / 95.50 / 94.50 · max 50,000× · hit 1 in 3.60 ·
bonus 1 in 437.6 [AGGREGATOR] · **BUY ✅ 100× and 500×** [AGGREGATOR]

**Why:** the **Super Scatter** — an oversized scatter that pays a flat instant tier
(1→100×, 2→500×, 3→5,000×, 4→50,000×) *layered on top of* an existing tumble game. It is a pure
"instant cash symbol on a cascade board" pattern we have no example of. Also the only PP title with a
**+50% ante** rather than the usual +25%.

**Must be visible:** the oversized symbol landing and its scale-in/land animation (it occupies multiple
cells); the instant-pay tier readout; a 2-Super-Scatter land (500×) if obtainable; the ante-bet toggle
showing +50% and the buy button greying out when ante is on; the 500× buy purchase flow.

---

### 3. Sugar Rush 1000
**Released** 2024-03-18 · 7×7 cluster 5+ · RTP 97.50 / 96.53 / 95.50 · max 25,000× · hit 1 in 2.9 ·
bonus 1 in 323 [AGGREGATOR] · **BUY ✅ 100× and 500×** [AGGREGATOR]

**Why:** **positional multiplier spots**. Each grid *cell* that participates in a win gets a marker;
every subsequent win on that same cell **doubles that cell's value** 2→4→8→…→**1,024**, and the markers
**persist for the whole free-spins round**. It is a spatial-memory multiplier — the board accumulates
state — and nothing in the corpus does that. Note the 97.50% headline variant: unusually high for PP.

**Must be visible:** a cell's marker doubling on repeat hits with its stamp/impact animation; the board
mid-free-spins with many cells lit at different values (the "heat map" read); the moment a big cluster
overlaps several high spots and the values are **SUMMED** (critical — proves additive-across-cells even
though each cell doubles); the persistence carry-over between free spins.

---

### 4. Triple Pot Plinko Hercules
**Released** 2026-05-14 · 5×3 · 243 ways · RTP 96.55 / 95.57 / 94.56 · max 10,000× · **low vol** ·
hit 1 in 3.90 · bonus **1 in 119.94** (cheapest organic bonus in the shortlist) [AGGREGATOR]
**BUY ✅ CONFIRMED — three-tier menu: 10× Special Bet (single ball drop) / 100× Feature Buy (min. 2
modifiers) / 300× Premium Buy (all 3 modifiers active)** [AGGREGATOR]

**Why:** a **Plinko ball-drop bonus welded onto a reel slot**. Triple-pot scatters feed a physics
peg-board round. This is a genuine cross-format hybrid and the only physics-driven bonus in the whole
Pragmatic catalogue. The 10× Special Bet is the cheapest feature entry Pragmatic sells anywhere — one ball
drop for 10× bet — which makes this the highest-yield-per-bankroll capture on the list.

**Bonus parameters** [AGGREGATOR]: three modifiers can be active — **Extra Balls** (+5 to +20 balls),
**Multiplier Balls** (×2 to ×100 applied to buckets), **Prize Boost** (bucket values upgraded ×2 to ×100).
Buckets pay from blank to **30× bet**.

**Must be visible:** the three pot meters filling in the base game (one per scatter type); the transition
wipe from reels to the Plinko board; the **ball drop itself at full frame rate** (peg collisions, the
bounce, the settle) — this is the single hardest thing for us to fake and the reason the title is here;
**buy all three tiers** — 10× first for the bare single-ball drop, then 300× for all-modifiers-on, so we
can see how the studio dresses the same physics round at 30× the price; multi-ball drops and how balls are
staggered vs simultaneous; the pot payout resolution back to the reels.

---

### 5. Sanatorium Secrets
**Released** 2026-06-01 · 6×4 · 4,096 ways · RTP 96.47 / 95.47 / 94.49 · max 10,000× · **medium vol** ·
hit 1 in 3.32 · free spins **1 in 214** · max win **1 in 1,225,490** [AGGREGATOR]
**BUY ✅ CONFIRMED — 75× random free spins *or* super free spins / 150× guaranteed SUPER free spins**
**ANTE ✅ — doubles the wager (+100%) for 4× the free-spins trigger rate** [AGGREGATOR]

**Why:** a **pre-bonus Puzzle feature** — an interactive gate the player resolves *before* free spins
start, which determines the round's shape. Plus **oversized multiplier wilds**. Three things the corpus
lacks: an interactive pre-bonus mini-game, reel-height wild multipliers on a *ways* game (not a cascade),
and a **wild-multiplier doubling-on-overlap** rule. Horror art direction also gives PP's non-candy register.

**Exact mechanics** [AGGREGATOR]:
- **Wilds:** 1×1 wilds on reels 2–5. **1×4 wild** carries ×4 / ×8. **2×4 wild** carries ×8–×64, reels 3–4 only.
- **Hook symbol** lands on the outer reels and sweeps across, transforming high-pay symbols into wilds — and
  when the sweep passes over an existing wild it **DOUBLES that wild's multiplier**. This is a *multiplicative*
  step inside an otherwise additive studio — capture it precisely.
- **Puzzle:** a hold-&-win-style round *before* free spins. Pieces lock in place and each adds free spins.
  If a **reel fills completely with sticky puzzle pieces, the high-pay symbol above it turns wild** for the
  whole bonus round. So the puzzle is really a reel-wild lottery, not decoration.
- **Free spins:** 3 scatters → standard; 3 scatters + super scatter → **super free spins**. Starts at
  **6 spins, +2 per scatter beyond the third**.

**Must be visible:** the complete puzzle screen — its layout, how pieces lock, the spin-count accrual, and a
**full reel filling** so we see the reel-wild conversion; the Hook sweeping over an existing wild and the
**doubling animation** (the key frame); a 2×4 wild landing at ×32/×64; how two multiplier wilds on one
payline combine (**capture add vs multiply** — §4 open question); the 4,096-ways evaluation sweep.
**Buy both tiers** — 75× and 150× — so we can see how PP signals "guaranteed super" versus a gamble.

---

### 6. Gates of Olympus POP
**Released** 2026-08 · **3×5 micro-grid** · cluster 5+ · **RTP 97.05%** · max 25,000× [AGGREGATOR] ·
**BUY ❌ — CONFIRMED NO BUY. Feature buy *and* ante/special bets are both absent from the POP format.**
Reviewers state feature buys are "conspicuously absent" — the POP build ships with no special-bet UI at all
[AGGREGATOR]. **The owner must reach free spins organically here, or skip the title.**
*RTP caveat:* two aggregators disagree — 97.05% (Bigwinboard) vs 96.56% (CasinosInCanada). Read the in-client
info sheet on capture to settle it.

**Why:** the **POP format** — Pragmatic shrinking a flagship onto a 15-cell board and raising RTP to
**97.05%**, their highest current headline. A downsized grid changes cascade physics completely: fewer
cells means shorter chains, higher per-cell weight, and a much faster spin cycle. For our tuning work this
is a free natural experiment in how the *same* studio re-times a cascade when the board shrinks.

**Must be visible:** a full spin cycle timed end to end (this is a **PTS measurement** target — the
corpus is VFR, so timestamp it, never count frames); the tumble cadence versus the 6×5 original;
how the multiplier orbs are presented with so little room; the vertical/mobile-first layout and UI chrome.

---

### 7. Dragon's Gate Bonus Choice
**Released** 2026-05-18 · 5×3 · 50 lines · RTP 96.50% · max 10,000× · hit ~24.03% (1 in 4.16) [AGGREGATOR] ·
**BUY ⚠️ unverified**

**Why:** an explicit **bonus-route choice menu** — the player picks which bonus they enter, with stacking
modifiers, over a **Hold & Spin** core. The corpus has no Hold & Spin respin-lock example at all, and no
player-agency bonus selector. The choice UI is a design pattern we will want to copy directly.

**Must be visible:** the bonus-choice screen with every route and its stated trade-off legible (spins vs
multiplier vs symbol count); the Hold & Spin round — the **respin counter resetting to 3** on each new
money symbol landing, and the lock-in animation; a full-grid-fill resolution if it happens.

---

### 8. Candy Blitz Bombs
**Released** 2024-04-29 · 6×5 scatter-pays 8+ · RTP 96.49 / 95.53 · max 5,000× · hit 1 in 3 ·
bonus 1 in 426 [AGGREGATOR] · **BUY ✅ 100×** [AGGREGATOR]

**Why:** two mechanics not in the corpus. (a) A **multiplier reel** — a dedicated side meter that
increments **+1 per tumble** and persists, i.e. linear accumulation rather than orb-summing.
(b) **Bomb symbols ×3–×500** that detonate and clear an area. Blast-radius board clearing is a distinct
cascade-shaping tool.

**Must be visible:** the side multiplier reel ticking +1 per tumble with its own audio; a bomb detonating —
the blast radius, which cells it clears, and whether the clear **re-triggers** the cascade; a high-value
bomb (×100+) landing and how the celebration differs from a normal win.

---

### 9. Mr Null's Wicked Wares
**Released** 2026-05-04 · 5 reels, staggered **3-4-4-4-3** · 576 ways · RTP 96.49% · max 5,000× ·
**very high vol** · hit ~22.27% (1 in 4.49) [AGGREGATOR] · **BUY ⚠️ unverified**

**Why:** an **irregular/staggered reel geometry** (3-4-4-4-3) — Pragmatic almost never leaves the
rectangle, and asymmetric boards need different anticipation choreography. Plus **mystery symbols ×2–×10
that stack**. Rated *very high* volatility, which is rare for PP and gives us their tail-shaping at the
extreme end of their own range.

**Must be visible:** the board shape and how reel edges are masked; mystery symbols landing then
**revealing in sequence** (the reveal cadence is the whole tension beat); multiple mystery multipliers
resolving on one spin — **capture whether they add or multiply**; a dead spin for the very-high-vol
base-game rhythm.

---

### 10. Heartbreakers
**Released** 2026-05-11 · 5×4 · 20 lines · RTP 96.53% · max 10,000× · **high vol** ·
hit ~17.82% (1 in 5.61) [AGGREGATOR] · **BUY ⚠️ unverified**

**Why:** the **Prize Grow collect-and-respin** with a **three-colour bottle system** — values on screen
*grow* before being collected, and colour class gates which collector takes them. A growing-prize
mechanic (as opposed to fixed money-collect, which the corpus already has via Big Bass Splash) is the gap
this fills. Lowest hit frequency in the shortlist at 1 in 5.6 — useful as our dead-spin-rhythm reference.

**Must be visible:** a prize value **incrementing in place** with its count-up animation; the three bottle
colours and which collector fires for each; a full collect sweep resolving several grown values at once;
the dry stretch between hits at 1 in 5.6 — record 100+ base spins uninterrupted for pacing data.

---

### Reserves (record only if a primary is unavailable in your region)

| Title | Mechanic it would add | Buy |
|---|---|---|
| Launch to Riches (2026-05-07, 1,024 ways, 96.52%, 5,000×) | Rocket-collect + **asteroid grid destruction** (cells destroyed permanently) | ⚠️ |
| Dulzura Tricolor (2026-04-29, 7×7 cluster, 96.50%, 5,000×) | Spot multipliers capped ×128 — a *shorter* doubling ladder than Sugar Rush; good contrast pair | ⚠️ |
| Wisdom of Athena 1000 (2024-09-30, 96.00%, 10,000×, bonus 1 in 433.7) | **Locked top row** feeding the 6×5 grid | ✅ 100× |
| Sweet Bonanza Super Scatter (2025-07-31, 96.51%, 50,000×, hit 1 in 2.33) | Highest hit frequency in the catalogue — 1 in 2.33 — pure cadence reference | ✅ 100× / 500× |

### Session notes for the owner
- **Book Fury of Anubis first and give it the longest session.** Its buy menu has six price points; buy at
  the cheapest (100×) and the dearest (800×) so we can see how PP scales presentation to stake.
- **Titles 4–7 and 9–10 have unverified buy availability.** Open each client and screenshot the buy button
  state *before* committing bankroll; if a buy is absent, deprioritise and fall back to the reserve list.
- On every capture: record the **paytable/info screens** too. PP info sheets carry the RTP variant actually
  served by that operator, which is the only reliable way to know whether you are on the 96.5% or 94.5% build.

---

## 7. BUILD PARAMETERS

```json
{ "_status": "researching" }
```

---

## 8. GAPS

*Researching.*

---

## Sources

*Researching.*
