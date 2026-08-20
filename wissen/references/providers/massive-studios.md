# Massive Studios — Provider Dossier

STATUS: DRAFT IN PROGRESS (first pass written 2026-08-08). Sections marked `[researching]` are being filled.

Confidence tags: [OFFICIAL] studio/game info sheet · [AGGREGATOR] slotcatalog/casino DB · [DERIVED] computed from stated values · [ESTIMATE] judgement call.

---

## 1. Studio profile

| Field | Value | Conf |
|---|---|---|
| Studio name | Massive Studios | [AGGREGATOR] |
| Founded | 2022 | [AGGREGATOR] |
| HQ | Melbourne, Australia; team distributed UK / Portugal / Australia | [AGGREGATOR] |
| Product scope | Video slots only — no table, no live, no crash | [AGGREGATOR] |
| Catalogue size | ~45 entries listed by aggregator; 20+ substantive titles 2023-2026 | [AGGREGATOR] |
| Stated cadence | target 24 titles/year from 2025 | [AGGREGATOR] |
| Stake Engine relationship | **BOTH: Stake-exclusive distribution AND built on Stake Engine.** Games run on the Stake RGS (Stake Engine remote gaming server); distribution is exclusive to Stake.com / Stake.us. Not licensed out to third-party operators. | [AGGREGATOR] |
| Where playable | stake.com/casino/group/massive-studios and stake.us equivalent (sweeps). Demo mirrors on slotcatalog/slotspod only. | [OFFICIAL] |
| Licensing | No public MGA/UKGC/Curacao supplier licence found — operates as a Stake Engine studio under Stake's own licensing umbrella | [ESTIMATE] |

**Answer to the mandated question:** Massive Studios is **not independent**. It is a Stake Engine studio whose output is Stake-exclusive. Practical consequence for recording: every capture must be done on Stake.com (or Stake.us), demo mode where available — there is no third-party operator mirror, and aggregator demo pages are proxied Stake builds.

---

## 2. Catalogue table

| Title | Year | Grid | Pay model | Ways/Lines | Mechanics | RTP | Max win | Vol | Hit freq | Bonus 1-in-N | Buy |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rooster's Revenge | 2023 | 5x4 | lines | 20 | expanding wild multipliers, respins | 96.5% | 25,000x | High | | | |
| Drac's Stacks | 2023 | 5x6 | lines | 50 | | 96.74% | 50,000x | High | | | |
| Buffaloads | 2024 | | | | | 96.5% | 25,000x | High | | | |
| Zombie Rabbit | 2024 | 6x4→6x8 | ways | 262,144 | expanding grid | 96.5% | 10,000x | Med-High | | | |
| Super Mega Monsters | 2024 | | | | | 96.5% | | | | | |
| Bonsai Banzai | 2024 | | lines | 15 | | 96.5% | 25,000x | High | | | |
| Mac & Cheese | 2024 | | | | | 96.5% | 50,000x | High | | | |
| Hot Rocks | 2025 | | | | | 96.65% | 50,000x | High | | | |
| Hyde & Seek | 2025 | | | | | 96.59% | 2,000x | High | | | |
| The Ringmaster's Whopping Wins | 2025 | | | | | 96.38% | 10,000x | High | | | |
| Serpentina | | | | | | 96.53% | 30,000x | | | | |
| Broadsiders! | | | | | | 96.62% | 30,000x | | | | |
| Gold Mega Stepper | | | | | bonus buy | | 30,000x | | | | yes |
| Hex Appeal | | | | | | | | | | | |
| Maximus Multiplus | | | | | | | | | | | |

[researching] — remaining titles, grids, hit frequencies, buy prices.

---

## 3. Mechanic vocabulary

Studio's own branded names and spellings used throughout.

### 3.1 Double Max — the house-wide signature

The studio's one cross-catalogue brand mechanic. Every modern Massive title carries it.

| Parameter | Value | Conf |
|---|---|---|
| What it does | Doubles the game's **maximum win cap**, not the RTP and not any individual multiplier | [AGGREGATOR] |
| How it is armed | Any bonus feature carrying the **M symbol** — i.e. entering via Enhancer mode or Bonus Buy rather than a natural base-game trigger | [AGGREGATOR] |
| Ratio | Exactly **2.0x** in every observed title. Never 1.5x, never 3x. | [DERIVED] |
| Observed cap ladders | Magic Stacks 10,000x→20,000x · Broadsiders! 15,000x→30,000x · Serpentina 15,000x→30,000x · Chameleon Bonaparte 25,000x→50,000x · Maximus Multiplus 25,000x→50,000x | [AGGREGATOR] |
| Design consequence | The **cap is a purchasable parameter**. Base-game natural triggers are hard-capped at half the advertised headline number. The 50,000x on the marketing sheet is unreachable without paying. | [DERIVED] |

This is unusual and worth naming precisely: most studios sell *access* to a feature via buy. Massive sells *tail length*. A player on natural triggers is playing a mathematically different game from a buy player — same RTP band, half the ceiling.

### 3.2 Wild Multiplier Zones (Maximus Multiplus) — the multiplicative one

| Parameter | Value | Conf |
|---|---|---|
| Zone shape | **3x3** area projected around each landing Wild Multiplier symbol | [AGGREGATOR] |
| What it collects | **Cash Multiplier** symbols falling inside the zone | [AGGREGATOR] |
| Resolution | Cash Multiplier value × Wild's value. Example given by studio-adjacent sources: x10 Wild on a 5x Cash Multiplier → **50x bet** | [AGGREGATOR] |
| **Overlap behaviour** | **Zones that overlap MULTIPLY together.** Two Wilds x10 and x5 whose zones both cover a 5x Cash symbol → 5 × 10 × 5 = 250x, not 5 × (10+5) = 75x | [AGGREGATOR] |
| Free spins | 3+ Scatter → **8–16 free spins**; Wild Multipliers landing in free spins become **sticky** and hold their zones for the whole round | [AGGREGATOR] |
| Grid / ways | 1,024 ways | [AGGREGATOR] |
| Math effect | Sticky + overlapping + multiplicative is the classic exponential tail generator. Each additional sticky Wild whose zone intersects an existing zone multiplies rather than adds, so tail growth is geometric in overlap count | [DERIVED] |

### 3.3 Mirror Symbols (Drac's Stacks)

| Parameter | Value | Conf |
|---|---|---|
| Resolution | Mirror symbol resolves into either **Bats** or **Wilds** | [AGGREGATOR] |
| Bat payload | Bats uncover coin values, multipliers, collector chests, and garlic symbols | [AGGREGATOR] |
| Cross-reel unlock | Garlic/chest symbols unlock features on **other reels** — a chained unlock rather than an in-place reveal | [AGGREGATOR] |
| Bonus tiers | Two-tier: **Free Games** and **Super Free Games** | [AGGREGATOR] |
| RTP / cap | 96.74% (studio's highest) / 50,000x | [AGGREGATOR] |

### 3.4 Enhancer mode

| Parameter | Value | Conf |
|---|---|---|
| What it is | A **paid base-game mode** — not a bonus buy. Player keeps spinning the base game but at an elevated bet with improved trigger odds and the M symbol armed (so Double Max applies) | [DERIVED] |
| Menu shape | Massive ships a consistent **4-slot purchase menu**: Enhancer 1, Enhancer 2, Bonus Buy 1, Bonus Buy 2 | [ESTIMATE] |
| Typical cost band | Enhancers low single-digit to ~20x bet; Bonus Buys ~50x–500x bet | [ESTIMATE] |
| Design consequence | Two-axis monetisation: buy the *feature* (Bonus Buy) or buy *better base odds + the doubled cap* (Enhancer). The Enhancer tier is the cheaper route to Double Max. | [DERIVED] |

### 3.5 Expanding grid (Zombie Rabbit Invasion)

| Parameter | Value | Conf |
|---|---|---|
| Grid | 6x4 → 6x8 (rows added, reel count fixed at 6) | [AGGREGATOR] |
| Ways | 4,096 → **262,144** | [DERIVED] |
| Cap | 10,000x — studio's shallowest modern tail | [AGGREGATOR] |

### 3.6 Ghost Symbols + in-bonus wheel (Hex Appeal)

| Parameter | Value | Conf |
|---|---|---|
| Grid / pay | 5x6, 50 betways | [AGGREGATOR] |
| RTP | 96.59% | [AGGREGATOR] |
| Ghost Symbol | Cycles through prize values before locking to a final value | [AGGREGATOR] |
| Wheel | A **bonus wheel fires inside free spins** — a second-order choice/reward layer on top of the spin loop | [AGGREGATOR] |

---

## 4. Math profile

### 4.1 Headline bands

| Metric | Value | Conf |
|---|---|---|
| RTP band | **96.38% – 96.74%** | [AGGREGATOR] |
| Modal RTP | **96.50%** — the studio's default setting; most titles ship here | [DERIVED] |
| Highest RTP in catalogue | Drac's Stacks 96.74% | [AGGREGATOR] |
| Lowest RTP in catalogue | The Ringmaster's Whopping Wins 96.38% | [AGGREGATOR] |
| Max win band (post-Double-Max) | 2,000x – 50,000x | [AGGREGATOR] |
| Max win band (natural trigger, pre-Double-Max) | 1,000x – 25,000x | [DERIVED] |
| Modal cap | 25,000x base / 50,000x doubled | [DERIVED] |
| Volatility | High to Very High on essentially every title | [AGGREGATOR] |
| Hit frequency | Not published by studio or aggregators for any title | — |
| Bonus 1-in-N | Not published for any title | — |

RTP is notably **tight**. A 0.36 percentage-point spread across a whole catalogue means the studio is tuning one math template and reskinning it, not building bespoke math per title. For our purposes that makes any single title a decent proxy for the house style.

### 4.2 THE MULTIPLIER QUESTION — compound or additive

**Answer: Massive Studios is a MULTIPLICATIVE-COMPOUNDING studio, but only in one narrow, well-defined place — and it is deliberately fenced off from the rest of the catalogue.**

| Layer | Behaviour | Conf |
|---|---|---|
| **Wild Multiplier Zones, overlapping** (Maximus Multiplus) | **COMPOUND MULTIPLICATIVELY.** Overlapping zones multiply their values together against the collected Cash Multiplier. | [AGGREGATOR] |
| **Wild × Cash Multiplier, single zone** | Multiplicative by construction (Wild value × Cash value) | [AGGREGATOR] |
| **Sticky Wilds across free spins** (Maximus Multiplus) | Wilds persist; new overlaps compound on top of held ones. Geometric growth in overlap count across the round. | [DERIVED] |
| **Double Max** | **NEITHER — it is a cap multiplier, not a win multiplier.** It doubles the ceiling. It does not touch any win calculation, does not compound with anything, and cannot stack with itself. Exactly 2.0x, once. | [DERIVED] |
| **Everything else in the catalogue** | Conventional expanding-wild / stacked-symbol / cascade multipliers. No public evidence of cross-feature compounding. Treat as **additive or single-application** unless a capture proves otherwise. | [ESTIMATE] |

**Practical read for our build:** do not model Massive as a compounding studio the way Nolimit City is. Their tail comes from two different places at once — a *hard cap that the player buys their way past* (Double Max, deterministic, 2.0x) and *one genuinely exponential mechanic* (overlapping zones, stochastic). That separation is the interesting design lesson: the deterministic doubling gives the marketing number, the stochastic compounding gives the actual distribution shape. Most studios conflate the two.

**Verification status:** the overlap-multiplies claim comes from multiple aggregator writeups of Maximus Multiplus and is consistent across them, but has **not** been confirmed against a paytable screen or a live capture. This is the single highest-value thing to verify on tape — see section 8.

### 4.3 Base vs feature RTP split

Not published for any title. [ESTIMATE] — given High/Very High volatility, 50,000x caps and a 4-slot buy menu on every game, the split is almost certainly feature-heavy in the 60/40 to 75/25 (feature/base) range typical of this class. Do not rely on this number; derive it from capture if it matters.

---

## 5. Feel signature

[researching]

---

## 6. RECORDING SHORTLIST

**Capture constraint that applies to ALL ten:** Massive Studios is Stake-exclusive. Every capture must be made on Stake.com / Stake.us. There is no third-party operator build. Aggregator "demo" pages (slotcatalog, slotspod, bonustiime) are iframed Stake demo builds — usable, but they can lag the live version and some strip the buy menu. Prefer the Stake page directly.

**Buy availability:** Massive uses a consistent 4-slot purchase menu — *Enhancer 1*, *Enhancer 2*, *Bonus Buy 1*, *Bonus Buy 2*. Buys are available on effectively the whole modern catalogue, so the owner's buy-driven capture plan works here. Prices vary widely per title (2x–500x observed). No title on this shortlist is flagged buy-unavailable except where noted.

Ranked best-first, optimised for **mechanic diversity**, not popularity.

| # | Title | Mechanic that earns the slot | What must be visible in the clip |
|---|---|---|---|
| 1 | **Maximus Multiplus** | **Wild Multiplier Zones** — each Wild projects a 3x3 zone; overlapping zones make multipliers **multiply**, not add. This is the studio's only genuinely multiplicative mechanic and the single most transferable idea in the catalogue. | Two or more Wild zones physically overlapping on the grid; the zone outline render; a Collect (sun) symbol firing while ≥2 zones overlap; the on-screen arithmetic showing product vs sum. Also capture a non-overlapping win to show the additive baseline. Buy at **100x** (8+ Free Games) and **300x** (16 Free Games) so both trigger depths are on tape. |
| 2 | **Drac's Stacks** | **Mirror Symbols** resolving to Bats or Wilds + **two-tier free spins** (Free Games vs Super Free Games). Bats then uncover coins, multipliers, collector chests and garlic symbols that unlock features on *other* reels — a cross-reel unlock chain. | The mirror-symbol reveal animation frame-by-frame; a bat traversing to another reel and unlocking a feature there; the collector chest resolving; the Free Games → Super Free Games upgrade moment. Buy **Bonus Buy 2 at 500x** — it guarantees Super Free Games with mirrors resolving, which is the whole point. |
| 3 | **Zombie Rabbit Invasion** | **Expanding grid** 6x4 → 6x8, ways scaling 4,096 → 262,144. Grid-growth is a distinct presentation problem from multiplier-stacking. | The row-by-row grid expansion animation and how the UI reflows around it; the ways counter incrementing live; symbol scale/reposition handling as rows are added. Note this is the studio's lowest-cap title at 10,000x — good for seeing how they pace a modest tail. |
| 4 | **Hex Appeal** | **Ghost Symbols** + mystery reveal + a **bonus wheel inside free spins**. Wheel-in-bonus is a second-order choice layer nothing else in the corpus covers. | The ghost symbol spinning through prize values before locking; the mystery reveal cascade; the free-spins bonus wheel landing and how the result is announced. 5x6, 50 betways, 96.59%. |
| 5 | **Serpentina** | **Double Max in its clearest form** — 15,000x base cap doubling to 30,000x purely by paying for Enhancer/Buy. A max-win cap that is a *purchasable parameter* is unusual and worth documenting. | The buy menu screen showing both caps side by side; the in-game max-win indicator changing between modes; the same feature played once in base cap and once in doubled cap for direct comparison. |
| 6 | **Hot Rocks** | Top-of-range **50,000x** with 96.65% RTP — the studio's deep-tail build. Needed as the volatility ceiling reference. | Full bonus round end-to-end including the dead/low-return outcome, not just a big win. Capture the tail pacing: how long the studio lets a losing bonus run before resolving. |
| 7 | **Chameleon Bonaparte** | Double Max 25,000x → 50,000x on a character/transformation theme; symbol-morph presentation. | The chameleon transformation animation on symbol change; how a morph is distinguished from a mystery reveal visually. Buy menu with both Enhancers priced. |
| 8 | **Magic Stacks** | **Stacked-symbol** build with Double Max 10,000x → 20,000x — the lowest Double Max ratio, useful as the conservative end of the studio's cap ladder. | Full-reel stack landing and resolution; near-miss stack behaviour (stack landing one position off); the stack anticipation cue. |
| 9 | **Rooster's Revenge** | **Expanding wild multipliers + respins** on 5x4 / 20 lines. Oldest modern title (Oct 2023) — the studio's baseline before Double Max existed. Valuable as a before/after on their own house style. | The wild expansion animation; the respin lock-and-spin loop; multiplier application on an expanded wild. Compare directly against a 2025 title to see how the house style evolved. |
| 10 | **Bonsai Banzai** | Only **15 paylines** on a 25,000x cap — an extreme lines-to-cap ratio. Line games this tight with this deep a tail are rare and the win-line presentation problem is different from ways/cluster. | Line-win highlight rendering with only 15 lines; how a large multi-line win is sequenced when there are few lines to sequence; the free-spins entry. |

**Bench / substitutes if any of the above is unavailable on the owner's Stake account:**
Broadsiders! (30,000x, naval theme), Gold Mega Stepper (30,000x, step/ladder progression — verify mechanic before recording), Mac & Cheese (50,000x), Buffaloads (25,000x), The Ringmaster's Whopping Wins (96.38%, 10,000x).

**Deliberately excluded:** *Hyde & Seek* — 2,000x cap is a total outlier for this studio and teaches nothing about their tail shaping. *Rooster's Reloaded / Rooster Returns* — sequels to #9, duplicate mechanic. *Super Mega Monsters* — no public mechanic detail, cannot justify a slot on spec.

**No duplication check vs existing corpus:** none of the ten repeats Nolimit's xWays/xNudge enhancer family, Paperclip's Ways line, Colorful Play's cluster/collect titles, or Pragmatic's Dog House/Big Bass hold-and-spin. The closest overlap is #3's expanding grid vs Hazakura Ways — but Massive expands *rows* into a fixed 6-reel frame rather than nudging reels, so the presentation problem is genuinely different.

---

## 7. BUILD PARAMETERS

```json
{ "status": "researching" }
```

---

## 8. GAPS

[researching]
