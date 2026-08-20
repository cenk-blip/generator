# Sky Bounty — Pragmatic Play — clone spec

Source: in-game rules screens (7/7 pages) + two screen recordings,
`SLOT REF CORPUS/pragmatic-08-08/sky bounty/`, captured 2026-08-08, German client.
Tags: `[SCREEN]` read directly off a rules page, `[EXT]` measured from video,
`[DERIVED]` computed here, `[GAP]` not present on any captured screen.

**Why this game matters:** it is a **payline** game in a batch of tumble/ways games — 50 fixed
lines, no cascade, no orb. Its entire tail comes from one mechanic: a rectangular "field" that
expands wilds and multiplies by the wild count, and that field **grows in size** as the free-spins
round is retriggered. Everything volatile is carried by a geometry parameter, not by a value
distribution. That is a very cheap tail to build and a very cheap tail to reskin.

---

## 1. Identity

| | |
|---|---|
| Studio | Pragmatic Play `[SCREEN]` |
| Grid | **6 reels × 6 rows = 36 positions** `[SCREEN — payline diagrams, p.4]` |
| Pay model | **50 fixed paylines**, left→right from the leftmost reel, adjacent reels `[SCREEN]` |
| Win rule | "Nur der höchste Gewinn pro Linie wird ausgeschüttet." — highest win per line only `[SCREEN]` |
| Multi-line rule | "Wenn Sie auf mehreren Auszahlungslinien gewinnst, werden diese Gewinne zum Gesamtgewinn hinzugefügt." — line wins sum `[SCREEN]` |
| Combination length | **3, 4, 5 or 6** of a kind `[SCREEN]` |
| Reel mechanic | **No tumble / no cascade** — nothing on any of the 7 pages mentions one. Single evaluation per spin. `[SCREEN — absent]` |
| RTP base | **96.05%** `[SCREEN]` |
| RTP with Ante Bet | **96.06%** `[SCREEN]` |
| RTP with Free Spins Buy | **96.07%** `[SCREEN]` |
| Volatility | **5/5** (five lightning bolts) `[SCREEN]` |
| Min bet | **$0.25** `[SCREEN]` |
| Max bet | **$300.00** `[SCREEN]` |
| Bet multiplier (normal) | **25×** coin value `[SCREEN]` |
| Bet multiplier (ante) | **30×** coin value `[SCREEN]` |
| Max win | **5 000×** total bet, in base game **and** free spins `[SCREEN]` |
| Cap behaviour | "Falls der Gesamtgewinn einer FREE-SPINS-RUNDE 5.000x des Einsatzes erreicht, wird die Runde sofort beendet, der Gewinn wird ausbezahlt und alle verbleibenden Free Spins werden verwirkt." — round ends immediately, win paid to the cap, remaining free spins forfeited `[SCREEN]` |

**Cross-mode RTP spread: 0.02 pp** (96.05 / 96.06 / 96.07). `[DERIVED]`
Note the direction: **buy is the *highest* RTP variant here**, not the lowest. Base < ante < buy,
monotonically, by 0.01 pp each. That ordering is a deliberate choice — it makes the buy the
mathematically "correct" play by a hair, which is what a buy-heavy audience expects.

Min-bet arithmetic: $0.25 / 25 = **$0.01 min coin**; $300.00 / 25 = **$12.00 max coin**. `[DERIVED]`

## 2. Symbol set and paytable

**13 pay entries: 4 themed premiums, 7 gems, 1 wild, 1 bonus.**

### Bet derivation — how the cash values were converted

The rules screens print cash, and page 4 states *"Alle Wertangaben erfolgen in tatsächlichen
Münzgewinnen"* (all values are actual coin wins). Two independent anchors fix the capture bet:

1. Page 3: *"…indem sie für den 100x aktuellen Gesamteinsatz gekauft werden"* — the buy costs
   **100× total bet**. The side panel of every page prints **FREE SPINS KAUFEN $200,00**.
   → total bet = $200.00 / 100 = **$2.00**.
2. Page 3: bet multiplier **25× = normal**, **30× = ante**. The side panel prints the ante price
   **$2,40**. → coin value = $2.40 / 30 = **$0.08**, and 25 × $0.08 = **$2.00**. Same answer.

Cross-check on the BONUS row: $6.00 / $20.00 / $60.00 / $200.00 at a $2.00 bet becomes
**3× / 10× / 30× / 100×** — clean published-style round numbers. The anchor is right. `[DERIVED]`

**Capture total bet = $2.00. Every value below = printed cash ÷ 2.**

### Full paytable, converted to × total bet

| # | Symbol | Role | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| 1 | Crossed cutlasses | premium 1 | 1.20× | 4× | 8× | **20×** |
| 2 | Cannon | premium 2 | 1× | 2.40× | 4× | 12× |
| 3 | Ship's wheel | premium 3 | 0.72× | 1.80× | 3.20× | 8× |
| 4 | Rum bottle | premium 4 | 0.48× | 1.40× | 2.40× | 6× |
| 5 | Red gem (heart) | mid gem | 0.32× | 0.80× | 1.20× | 3× |
| 6 | Purple gem | mid gem | 0.32× | 0.80× | 1.20× | 3× |
| 7 | Yellow gem | mid gem | 0.32× | 0.80× | 1.20× | 3× |
| 8 | Orange gem (triangle) | low gem | **0.20×** | 0.48× | 0.80× | 2× |
| 9 | Green gem | low gem | 0.20× | 0.48× | 0.80× | 2× |
| 10 | Blue gem | low gem | 0.20× | 0.48× | 0.80× | 2× |
| 11 | Pink gem (drop) | low gem | 0.20× | 0.48× | 0.80× | 2× |
| 12 | **WILD** (pirate) | wild + pays | 1.20× | 4× | 8× | **20×** |
| 13 | **BONUS** (airship) | scatter/trigger | **3×** | **10×** | **30×** | **100×** |

Printed cash, for the record: cutlasses `3-$2,40 / 4-$8,00 / 5-$16,00 / 6-$40,00`; cannon
`$2,00 / $4,80 / $8,00 / $24,00`; wheel `$1,44 / $3,60 / $6,40 / $16,00`; rum
`$0,96 / $2,80 / $4,80 / $12,00`; red+purple+yellow `$0,64 / $1,60 / $2,40 / $6,00`;
orange+green+blue+pink `$0,40 / $0,96 / $1,60 / $4,00`; WILD `$2,40 / $8,00 / $16,00 / $40,00`;
BONUS `$6,00 / $20,00 / $60,00 / $200,00`. `[SCREEN]`

**Pay spread, lowest to highest paying symbol: 0.20× → 20× = 100 : 1** (regular symbols).
Including the bonus's 100×: **500 : 1**. `[DERIVED]`

### Structural notes worth copying

- **Only 4 distinct pay tiers across 11 regular symbols.** Three mid gems share one row and four
  low gems share another. That is 4 tiers to tune, not 11 — the line-game equivalent of Gates'
  three-band compression.
- **The wild pays, and it pays exactly the premium-1 row.** No separate wild pay tier to balance.
- **A 3-of-a-kind low pays 0.20× on a 50-line game** — i.e. 1/5 of the stake for the most common
  hit. Deliberate loss-disguised-as-win floor.
- **6-of-a-kind top symbol is only 20×.** On a 5 000× game the line pays are almost irrelevant to
  the tail; the tail is 100% the wild-field mechanic. Do not over-engineer the paytable when
  cloning this shape.

### Wild and bonus rules as printed

> "Dies ist das WILD-Symbol, welches alle Symbole ersetzt, mit Ausnahme des BONUS-Symbols.
> Das WILD-Symbol erscheint auf allen Walzen." `[SCREEN]`

> "Dies ist das BONUS-Symbol. Erscheint auf allen Walzen." `[SCREEN]`

> "Freispiel- und Bonusgewinne werden zur Gewinnlinie aufaddiert." — free-spin and bonus wins are
> added on top of the line win. `[SCREEN]`

## 3. Mechanics

### 3.1 ZUFÄLLIGES EXPANDIERENDES WILD-FEATURE (random expanding wild feature) — base game

Transcribed in full:

> "Im Basisspiel kann zufällig ein **2x2, 3x3, 4x4, 5x5 oder 6x6** großes, rechteckiges Feld über
> zufälligen Positionen erscheinen.
> Jedes WILD-Symbol, das in dem Feld erscheint, **expandiert auf die gleiche Größe des Feldes**.
> Wenn mehr als ein WILD-Symbol in dem Feld erscheinen, hat das neu expandierte WILD-Symbol einen
> **Multiplikator in Höhe der Anzahl von WILD-Symbolen, die in dem Feld waren**. Der Multiplikator
> wird auf alle Gewinne angewandt, dessen Teil er ist." `[SCREEN]`

Parameterised:

| Parameter | Value |
|---|---|
| Field shape | square, axis-aligned rectangle |
| Field sizes, base game | **2×2, 3×3, 4×4, 5×5, 6×6** `[SCREEN]` |
| Field position | random, per spin `[SCREEN]` |
| Field presence, base game | random — "kann zufällig … erscheinen" (may appear). Not every spin. `[SCREEN]` |
| Expansion trigger | any WILD landing **inside** the field |
| Expansion result | that wild **fills the whole field** (all cells of the N×N block become wild) |
| Multiplier value | **= number of wilds that landed in the field**, when ≥ 2 `[SCREEN]` |
| Multiplier scope | applies to **every win the expanded wild is part of** `[SCREEN]` |
| Multiplier stacking across lines | each line containing the wild is multiplied; lines not touching it are not |
| Field-appearance probability | `[GAP]` |
| Field-size weight distribution | `[GAP]` |
| Multiplier ceiling | not stated. Geometric bound: an N×N field can hold at most N² wilds, so the theoretical ceiling on a 6×6 field is **36×**. `[DERIVED]` — the practical distribution is `[GAP]` |

**Why this is the whole game.** The multiplier is not drawn from a value table (contrast: the
tumble-school games draw 2…1000× from a weighted list). Here it is a *count of a spatial event*.
Its distribution is entirely determined by (a) how big the field is and (b) the wild density on
the reels. You tune volatility by moving field-size weights, and you tune RTP by moving wild
weights — **two orthogonal levers with a clean geometric interaction**. That separation is the
single most reusable idea in this game.

**Interaction with a 6-reel line game — and the exact max-win route.** A 6×6 field on a 6×6 grid
covers the entire board: every position wild, so all 50 lines are 6-of-a-kind wild at 20× each.

```
50 lines × 20× (6 WILD)            = 1 000× total bet, unmultiplied
1 000× × 5 (five wilds in the field) = 5 000× total bet  ← exactly the stated cap
```

**The cap is reached by a full-board wild with a ×5 multiplier.** `[DERIVED]` That is a
remarkably clean design: the max win is not an abstract ceiling bolted on afterwards, it is the
literal top of the mechanic's own lattice. Anything above 5 wilds in a full 6×6 field is
truncated. Copy this — pick the paytable top pay so that `lines × topPay × plausibleMultiplier`
lands exactly on your advertised max win.

### 3.2 Interaction: wild does not substitute for BONUS

Standard, but load-bearing here: because a 5×5 or 6×6 field can blanket most of the board, wilds
substituting for bonus would make the retrigger loop self-sustaining. The exclusion is what keeps
the free-spins round finite. `[SCREEN + DERIVED]`

### 3.3 HYPERPLAY

Page 5 lists a dedicated HUD button: *"⏩H - startet das HYPERPLAY-Feature."* `[SCREEN]`
No further description on any page — cost, effect and whether it is a bet-modifier are `[GAP]`.
Spin-speed settings are a **separate** control: *"wechselt durch Drehgeschwindigkeit-Einstellungen:
Normale Geschwindigkeit, Schneller Spin und Turbo-Spin"* — 3 speeds. `[SCREEN]`

## 4. FREE SPINS

Transcribed in full:

> "Mindestens **3 BONUS-Symbole** lösen das FREE SPINS-Feature aus.
> Die Runde beginnt mit **6 FREE SPINS**.
> Während der Runde ist **immer** ein rechteckiges Feld auf dem Bildschirm vorhanden, das sich mit
> jedem Free Spin auf eine **zufällige Position** bewegt.
> Das Feld beginnt als **2x2** großes Rechteck. Jedes BONUS-Symbol, das in der Runde erscheint,
> wird **gesammelt**, und je **drei** Symbole lösen das Feature **erneut aus und gewähren 2
> zusätzliche Free Spins**. Das Feld vergrößert sich auf **3x3, 4x4, 5x5 oder 6x6**, um das Feature
> wiederholt erneut auszulösen.
> Nachdem es zum **4. Mal** erneut ausgelöst wurde, werden keine BONUS-Symbole gesammelt und kann
> das Feature nicht erneut ausgelöst werden.
> Falls das Feature mit **4** BONUS-Symbolen ausgelöst wurde, beginnt die Runde mit **1** bereits
> gesammelten BONUS-Symbol.
> Falls das Feature mit **5** BONUS-Symbolen ausgelöst wurde, beginnt die Runde mit **2** bereits
> gesammelten BONUS-Symbol.
> Falls das Feature mit **6** BONUS-Symbolen ausgelöst wurde, beginnt die Runde mit **3** bereits
> gesammelten BONUS-Symbol.
> **Während des Features sind spezielle Walzen im Spiel.**" `[SCREEN]`

| | |
|---|---|
| Trigger | **3+ BONUS** anywhere (bonus appears on all reels) `[SCREEN]` |
| Spins awarded | **6** `[SCREEN]` |
| Retrigger currency | **collected BONUS symbols**, 3 per retrigger `[SCREEN]` |
| Retrigger award | **+2 free spins** *and* **field grows one size step** `[SCREEN]` |
| Field ladder | 2×2 → 3×3 → 4×4 → 5×5 → 6×6 `[SCREEN]` |
| Retrigger cap | **4 retriggers**; after the 4th, collection stops permanently `[SCREEN]` |
| Head start | trigger with 4 / 5 / 6 bonus → **1 / 2 / 3** symbols pre-collected `[SCREEN]` |
| Field presence in FS | **guaranteed every spin** (vs random in base) `[SCREEN]` |
| Field position in FS | re-randomised **every** free spin `[SCREEN]` |
| Separate FS reel set | **YES — "spezielle Walzen"** explicitly stated `[SCREEN]` |

**Maximum round length, derived:** 6 + 4 × 2 = **14 free spins**, requiring 12 collected bonus
symbols (or 9 more after a 6-bonus trigger). Field reaches 6×6 only on the 4th retrigger, i.e.
only for the **final 2 spins** of a maximal round. `[DERIVED]` This is a very tight, very
back-loaded structure: the whole feature is a race to the last two spins.

### THE DECISION-RELEVANT LINE — multiplier accumulation

**The multiplier does NOT accumulate. It is recomputed from scratch every single spin, and it is
MULTIPLICATIVE on the line wins it touches.**

Evidence, exactly as printed: *"hat das neu expandierte WILD-Symbol einen Multiplikator in Höhe der
Anzahl von WILD-Symbolen, die in dem Feld waren. Der Multiplikator wird auf alle Gewinne angewandt,
dessen Teil er ist."* — the multiplier **is** the count of wilds *in that field on that spin*, and
it is applied to the wins it forms. No sentence anywhere on pages 1–7 carries the words
"hinzugefügt / addiert / gesammelt" in connection with the multiplier, and no persistent total is
described. The only thing that persists across the round is the **field size** and the **bonus
collection counter** — not a multiplier. `[SCREEN]`

So the persistence model is:

| Quantity | Persists across the round? |
|---|---|
| Field **size** | **YES** — ratchets up, never resets within the round `[SCREEN]` |
| Field **position** | NO — re-randomised each spin `[SCREEN]` |
| Collected **BONUS count** | **YES** — until the 4th retrigger `[SCREEN]` |
| Wild-count **multiplier** | **NO — per-spin, reset every spin** `[SCREEN]` |

**This is the architectural opposite of the Gates-school accumulating global multiplier.** There
the tail comes from a persistent additive sum of heavy-tailed draws; here the tail comes from a
persistent *growth of the sampling window* while the multiplier itself stays memoryless. Both
produce a fat right tail. This one is far easier to certify — every spin's win is bounded by
`50 lines × 20× × N²` for the current field size — and it gives the player a visible, monotone
progress object (the growing rectangle) instead of a number.

## 5. Bonus buy cards and ante bet

### Ante bet — ANTE-EINSATZ

> "Der Spieler hat die Option, den Einsatzmultiplikator zu wählen. Abhängig vom gewählten Einsatz
> verhält sich das Spiel unterschiedlich. Die möglichen Werte sind:
> **30x-Einsatzmultiplikator** – die Chance auf die FREE SPINS-Runde ist natürlich höher. Es sind
> mehr BONUS-Symbole auf den Walzen vorhanden. Das „FREE SPINS KAUFEN“-Feature ist **deaktiviert**.
> **Einsatzmultiplikator 25x** – Normales Spiel" `[SCREEN]`

| Mode | Bet multiplier | Cost vs normal | Effect | Buy available? |
|---|---|---|---|---|
| Normal | **25×** coin | 1.00× | baseline | **yes** |
| Ante | **30×** coin | **1.20×** `[DERIVED]` | more BONUS symbols on the reels → higher natural trigger rate (magnitude not stated) | **no — disabled** |

30 / 25 = **1.20**. A **+20% ante**, not the +25% that the tumble-school games use. `[DERIVED]`
At the capture coin value ($0.08) that is $2.00 → $2.40, which is exactly what the side panel
prints. `[SCREEN]`

The ante's stated mechanism is *reel-composition* ("mehr BONUS-Symbole auf den Walzen"), i.e. a
second reel strip, not a post-hoc probability multiplier. `[SCREEN]`
The uplift factor is `[GAP]` — this game does **not** print "double the chance".

### Bonus buy — FREE SPINS KAUFEN

> "Die FREE-SPINS-RUNDE kann umgehend über das Basisspiel ausgelöst werden, indem sie für den
> **100x** aktuellen Gesamteinsatz gekauft werden.
> Nach dem Kauf der FREE-SPINS-Runde können zufällig **3, 4, 5 oder 6 BONUS-Symbole** im
> auslösenden Spin erscheinen." `[SCREEN]`

**There is exactly ONE buy card.** No tiered menu.

| Card | Price | Grants | Stated RTP |
|---|---|---|---|
| FREE SPINS KAUFEN | **100× total bet** ($200.00 at the $2.00 capture bet) `[SCREEN]` | free-spins round; the triggering spin randomly shows **3, 4, 5 or 6** BONUS symbols — i.e. the buy also randomises the **head start** (0 / 1 / 2 / 3 pre-collected) `[SCREEN]` | **96.07%** `[SCREEN]` |

Disabled while the 30× ante is active. `[SCREEN]` Mutually exclusive, same as the rest of the
Pragmatic line — two trigger-frequency boosts must never stack.

**The buy is a lottery over head starts, not a flat grant.** That is a genuinely useful design:
one price, one button, but the purchased round's expected length varies from 6 to 6+ spins with
0–3 bonus already banked. It keeps buy variance high without needing a second card, and it is why
the buy RTP (96.07%) can sit *above* base RTP without breaking the band.

## 6. Measured timings `[EXT]`

Sources and their real frame rates — **both files are VFR; the container claims 60/1 and lies**:

| File | Resolution | Container | Real `avg_frame_rate` | 2-frame step | Duration |
|---|---|---|---|---|---|
| `sky-bounty_aufnahme_intro-basegame.mov` | 2194×1252 | 60/1 | **637600/11303 = 56.41 fps** | **35.5 ms** | 112.965 s |
| `sky-bounty_aufnahme_bonuskauf-freispiele-nice-mega-sensational.mov` | 2194×1252 | 60/1 | **2641800/45889 = 57.57 fps** | **34.7 ms** | 229.430 s |

**Resolution limit: ~17.7 ms (intro) / ~17.4 ms (bonus).** Nothing below that is measurable, and
because the streams are VFR the true instantaneous spacing varies — every figure below is
±1 sample and is quoted as such. Frames were never counted against 60 fps.

### 6.0 Title confirmed on screen

The in-game logo reads **KRAKEN'S SKY BOUNTY™** — "KRAKEN'S" in a small arc above "SKY BOUNTY".
`[EXT: sky-bounty_aufnahme_intro-basegame.mov @ 00:20]` The rules-page side art shows the same
logo cropped to "…KEN'S …OUNTY", which is why the paytable page alone is ambiguous.

### 6.1 Bet anchor independently reconfirmed from the HUD

| Moment | Buy plaque | Ante plaque | Bottom EINSATZ | Implied coin |
|---|---|---|---|---|
| `[EXT: intro-basegame.mov @ 00:01]` | $250,00 | $3,00 | $2,50 | $0.10 |
| `[EXT: intro-basegame.mov @ 00:20]` | $200,00 | $2,40 | $2,00 | $0.08 |
| `[EXT: intro-basegame.mov @ 01:15]` | $200,00 | $2,40 | $2,40 (ante ON) | $0.08 |

Both rows satisfy buy = 100 × (25 × coin) and ante = 30 × coin. The §2 conversion holds.

### 6.2 The ante's real number is on the HUD, not in the rules

The ante plaque prints, under the price:
**`CHANCE AUF GEWINN VOM FEATURE VERDOPPELN`** — *doubles the chance of a feature win*, with an
`AUS` / `EIN` toggle. `[EXT: intro-basegame.mov @ 00:20]`

The rules page (§5) only says "die Chance … ist natürlich höher" with no factor. **The HUD is the
stricter source here.** So: **+20% cost, ×2 trigger rate**, and 96.06% vs 96.05% RTP. Anyone
cloning the ante should use those three numbers together — they are self-consistent and they are
the whole reason ante bets are priced the way they are.

### 6.3 Win-tier banner names and the two counters

Two independent numbers run at once, and this is the most copyable piece of presentation in the
game: `[EXT: bonuskauf…mov @ 02:52–03:03]`

- **Ribbon counter** (centre of screen, on a ship's-wheel medallion) = **this spin's win**, rolling.
- **Bottom `GEWINN` field** = **the round running total**, rolling in exact lockstep.

Verified: throughout the NICE presentation, `bottom − ribbon = $11.60` on every single sample
($15.39−$3.79, $25.71−$14.11, $58.00−$46.40). `[DERIVED from EXT]` The player watches the spin
win climb *and* the round total climb from the same tick source.

| Tier banner | Sub-label under GEWINN | Ribbon colour | Observed win that produced it |
|---|---|---|---|
| **NICE!** | `NETTER GEWINN` | magenta/purple ribbon | **$46.40 = 23.2× bet** `[EXT: bonuskauf…mov @ 03:03]` |
| **MEGA** (named in the capture filename, not caught on a sampled frame) | `[GAP]` | `[GAP]` | `[GAP]` |
| **SENSATIONAL!** | `SENSATIONELL` | red ribbon | **$600.80 = 300.4× bet** `[EXT: bonuskauf…mov @ 01:57]` |

Both banners sit on the same wooden ship's-wheel medallion with a gold-coin shower behind.
Exact tier thresholds are `[GAP]` — the banner name is fixed **at the start** of the roll-up
(SENSATIONAL was already displayed while the ribbon read $9.54), so the tier is chosen from the
final value, not crossed during the count.

### 6.4 Counter roll-up — measured twice, and it is LINEAR both times

**Measurement A — NICE tier.** `[EXT: bonuskauf…mov @ 02:52–03:03]`
Sampled at 1.5 Hz (**667 ms**) from 172.000 s to 183.333 s:

```
3.79  6.36  8.95  11.53  14.11  16.68  19.26  21.84  24.41
26.99 29.57 32.15 34.72  37.31  39.88  42.46  45.04  46.40 (clamp)
```

| | |
|---|---|
| Step increment | 2.57, 2.59, 2.58, 2.58, 2.57, 2.58, 2.58, 2.57, 2.58, 2.58, 2.58, 2.57, 2.59, 2.57, 2.58, 2.58, **1.36** |
| Curve | **dead linear**, 16 identical steps, then **one short decelerating step** onto the final value |
| Rate | **$2.58 / 667 ms = $3.87 per second = 1.935× total bet per second** |
| Measured span | $3.79 → $46.40 over **11.33 s** |
| Extrapolated full roll from 0 | $3.79 / $3.87 ≈ 0.98 s of lead-in → **≈ 12.3 s total for a 23.2× win** |

**Measurement B — SENSATIONAL tier.** `[EXT: bonuskauf…mov @ 01:55.5–01:57.5]`
This is the one full-rate window: 2.0 s at 3-frame steps = **52.11 ms** per sample
(57.57 fps real, container lies at 60/1):

```
…1.77  2.51  3.30  4.04  4.78  5.53  6.28  7.03  7.78  8.77
 9.54 10.29 11.04 11.78 12.54 13.29 14.04 15.03 → 600.80
```

| | |
|---|---|
| Step increment | ≈ **$0.75–0.78 per 52.11 ms**, constant |
| Rate | **$15.0 per second = 7.5× total bet per second** — **3.9× faster than the NICE roll** |
| Curve | linear for the whole observed run, then a **single-sample jump from $15.03 to the final $600.80** |
| Jump caveat | at $15/s a $600.80 roll would take 40 s. The single-frame snap is **most consistent with the player tapping to skip** — the recording cannot prove it either way. **Do not model the snap as designed behaviour.** `[EXT + interpretation]` |

**What is safely reusable:** Pragmatic runs this counter at a **constant rate with a single soft
landing step**, not an ease-in/ease-out curve — the same shape seen in the tumble-school games —
and the **rate scales with the tier, not the value**: 1.94×/s for a 23× win, 7.5×/s for a 300× win
(≈ 3.9× rate for ≈ 13× the value). Two data points only, so treat the scaling law as an
observation, not a formula. `[EXT]`

### 6.5 Feature beat sheet — the last free spin of a bought round

All from `[EXT: bonuskauf…mov]`, 2 Hz scan 111.0–123.0 s plus the full-rate window.
Resolution ±500 ms except where the full-rate window applies (±52 ms).

| Beat | Time | Duration |
|---|---|---|
| Reels settle, wilds visible inside the 5×5 field | ~113.5 s | — |
| **Wild expansion animation** — wilds morph into one full-field kraken artwork | 113.5 → 114.0 s | **≤ 500 ms** |
| **Expanded-wild hold** before the payout counter starts | 114.0 → 116.02 s | **≈ 2.0 s** |
| Win counter fades in over the board (no banner yet) | 116.02 s | — |
| **Tier banner fly-in** (SENSATIONAL! + ribbon) | 116.44 → 116.54 s | **≈ 104 ms** (2 samples @ 52.11 ms) |
| Ribbon reaches final value | 116.96 s | — |
| **Banner hold** at final value | 116.96 → ~119.4 s | **≈ 2.4 s** |
| **`GRATULATION!` round-summary panel** | 119.5 → ~121.4 s | **≈ 1.5–2.0 s** |
| **Fire / cannon-blast wipe** back to base game | ~121.5 s | **≤ 500 ms** |
| Base game restored, message `FREISPIELE GENUTZT` | 122.0 s | — |

`GRATULATION!` panel contents: **`IHR GEWINN $948,96`** / **`MIT 12 FREE SPINS`**.
`[EXT: bonuskauf…mov @ 01:59.5]`

**This independently confirms the §4 retrigger math.** 12 free spins = 6 base + 3 × 2, i.e. three
retriggers, which puts the field at 2×2 → 3×3 → 4×4 → **5×5** — and 5×5 is exactly the field size
observed on that final spin. Round total $948.96 = **474.5× total bet**. `[EXT + DERIVED]`

### 6.6 Field sizes caught on camera

| Field | Where |
|---|---|
| 2×2 | `[EXT: bonuskauf…mov @ 00:30]`, `@ 03:25` |
| 3×3 | `[EXT: bonuskauf…mov @ 01:10]`, `@ 03:35` |
| 4×4 | `[EXT: bonuskauf…mov @ 01:35]` |
| 5×5 | `[EXT: bonuskauf…mov @ 01:50–01:58]` |
| 6×6 | **not observed** — `[GAP]` |
| 2×2 in **base game** with a single expanded WILD | `[EXT: intro-basegame.mov @ 00:45]` |

## 7. Presentation elements observed

**Top rail = the retrigger ladder, and it is the single best UI idea in this game.**
`[EXT: bonuskauf…mov @ 01:10]` A horizontal strip mounted on the wooden frame above the reels
reads, left to right:

```
WILD · BONUS BONUS BONUS · WILD · BONUS BONUS BONUS · WILD · BONUS BONUS BONUS · WILD · BONUS BONUS BONUS · WILD
```

Five WILD milestone icons and twelve BONUS slots between them. Collected bonus symbols light
their slot; filling a group of three lights the next WILD and steps the field up a size. The
entire §4 rule set — 12 collectible bonuses, 4 retriggers, 5 field sizes — is legible from one
glance at a strip of icons, with no numbers and no text. **We have nothing like this.** A
progress ladder that *is* the rules is worth more than any tooltip.

**The field itself** is drawn as a thick ornate gold rectangle outline laid over the reels, with
corner filigree. It is drawn even when it contains no wild, in both base game and free spins,
so the player always knows where the hot zone is *before* the reels stop.
`[EXT: bonuskauf…mov @ 00:30, 01:10, 01:35]`

**Expanded wild artwork**: not a tiled repeat of the wild symbol — the whole N×N block is
replaced by **one large kraken-pirate illustration with a `WILD` wordmark**, scaled to the block.
A 5×5 expansion is a single picture occupying most of the screen. `[EXT: bonuskauf…mov @ 01:55]`

**Left-hand plaque** — one oval "porthole" slot that swaps content by state:

| State | Plaque content |
|---|---|
| Base game | `FREE SPINS KAUFEN` / price, **plus** a second plaque `EINSATZ` / ante price / `CHANCE AUF GEWINN VOM FEATURE VERDOPPELN` / `AUS`–`EIN` toggle |
| Buy pending / feature armed | **`FEATURE AKTIV`** |
| Free spins | large numeral = **spins remaining** (`4`, `1`) |
| Final free spin | **`LETZTER FREE SPIN`** |

`[EXT: bonuskauf…mov @ 00:03, 00:30, 01:10, 03:25]`

**Bottom message strip** (single line, centre, under the reels) — the strings observed:
`MACHEN SIE IHREN EINSATZ!` · `VIEL GLÜCK!` · `FÜR TURBODREHUNG LEERTASTE DRÜCKEN` ·
`GEWINNER` · `FREISPIELE ÜBRIG <n>` · `AUSZAHLUNG $<x>` · `NETTER GEWINN` · `SENSATIONELL` ·
`FREISPIELE GENUTZT`. `[EXT: both files]`
It is a **status line, not a rotating marquee** — it reflects state rather than cycling adverts.

**Per-line win readout**: while a win is being shown the strip prints the winning line in full,
e.g. **`3X 🍾 LINIE 8 ZAHLT $0,96`** ("3× rum, line 8 pays $0.96"), cycling through the winning
lines. `[EXT: bonuskauf…mov @ 00:12]` On a 50-line game this is how the player learns which of
the 50 lines paid — a line game needs it, a ways/cluster game does not.

**Win highlight**: winning symbols are framed with a **thin gold rounded-rectangle border** per
cell (same treatment as the field outline, thinner). `[EXT: bonuskauf…mov @ 00:12, 00:30]`

**Transitions**: base ↔ feature is a **fire / cannon-blast wipe** — a full-screen orange explosion
that blooms from centre and clears. Used both on entering and on leaving the feature.
`[EXT: bonuskauf…mov @ 02:02, 03:46]`

**Background changes with mode**: base game is a daylight sky over an airship deck; free spins is
a **night sky with firing cannons and purple-lit clouds**. The kraken tentacle art at the bottom
edge is animated in both. `[EXT: both files]`

**Intro screen exists** — the settings page lists `INTRO-ANZEIGE – Schaltet den
Einführungsbildschirm ein und aus`, and autoplay has an `ANZEIGEN-AUSLASSEN` (skip screens)
option. `[SCREEN]` Its contents were not captured. `[GAP]`

**HUD layout**: logo top-left over the left plaque column; 6×6 reel frame centre in a carved
wooden surround; `GUTHABEN` (balance) and `EINSATZ` (total bet) bottom-left as a two-line stack;
message strip bottom-centre; spin button bottom-right flanked by `−` / `+` bet steppers, with
`AUTOPLAY`, speed-cycle and turbo buttons around it; `PRAGMATIC PLAY` wordmark bottom-left corner.

## 8. What to copy

1. **The multiplier as a *count of a spatial event*, not a draw from a value table.**
   `multiplier = number of wilds that landed inside the field`. It needs no weight list, no
   value ladder, no tail distribution to certify. `[SCREEN]`
2. **Two orthogonal volatility levers.** Field-size weights control the shape; wild density on
   the strips controls the frequency. They compose geometrically and can be tuned independently —
   which is precisely the separation a single shared reel table denies you.
3. **The field is drawn before the reels stop.** A visible hot zone converts every spin into a
   near-miss story for free. This costs one rectangle and it is the cheapest tension in the batch.
4. **The retrigger ladder as a top-rail strip** — `WILD · B B B · WILD · B B B · …`. The complete
   feature rule set rendered as 17 icons. Steal this wholesale. `[EXT]`
5. **Field size persists across the round; the multiplier does not.** A monotone, visible,
   ratcheting progress object beats an accumulating number for player comprehension, and it is
   trivially bounded for certification.
6. **The max win is the literal top of the lattice**: `50 lines × 20× × 5 = 5 000×`. Choose the
   top pay so the cap falls out of the mechanic instead of being clamped on. `[DERIVED]`
7. **Two counters in lockstep** — spin win on the ribbon, round total at the bottom, same tick
   source, constant difference. `[EXT]`
8. **Linear roll-up with one soft landing step, rate scaled by tier** — 1.94× bet/s for a 23× win,
   7.5× bet/s for a 300× win. Not an easing curve. `[EXT]`
9. **Buy as a lottery over head starts**, not a flat grant: one price, one button, and the
   purchased spin randomly shows 3/4/5/6 bonus (= 0/1/2/3 pre-collected). Keeps buy variance high
   with zero extra UI. `[SCREEN]`
10. **Ante priced at +20% for ×2 trigger rate**, buy disabled while active, and RTP *raised* by
    0.01 pp. `[SCREEN + EXT]`
11. **Four pay tiers across eleven symbols** (3 mids share a row, 4 lows share a row). Eleven
    symbols of art, four numbers to balance.
12. **Cross-mode RTP inside 0.02 pp with buy on top**, base 96.05 < ante 96.06 < buy 96.07.

## 9. BUILD PARAMETERS

```json
{
  "game": "Kraken's Sky Bounty",
  "folderKey": "sky-bounty",
  "studio": "Pragmatic Play",
  "grid": { "reels": 6, "rows": 6, "positions": 36 },
  "payModel": "fixed-paylines",
  "paylines": 50,
  "payDirection": "left-to-right from leftmost reel, adjacent reels",
  "combinationLengths": [3, 4, 5, 6],
  "highestWinPerLineOnly": true,
  "lineWinsSum": true,
  "tumble": { "enabled": false },
  "rtp": { "base": 0.9605, "ante": 0.9606, "buy": 0.9607, "spreadPp": 0.02 },
  "volatility": "5/5",
  "betLimits": {
    "minTotal": 0.25,
    "maxTotal": 300.00,
    "betMultiplierNormal": 25,
    "betMultiplierAnte": 30,
    "minCoin": 0.01,
    "maxCoin": 12.00
  },
  "captureTotalBet": 2.00,
  "captureCoinValue": 0.08,
  "paytableXBet": {
    "cutlasses":  { "3": 1.20, "4": 4.00, "5": 8.00, "6": 20.00 },
    "cannon":     { "3": 1.00, "4": 2.40, "5": 4.00, "6": 12.00 },
    "shipsWheel": { "3": 0.72, "4": 1.80, "5": 3.20, "6": 8.00 },
    "rumBottle":  { "3": 0.48, "4": 1.40, "5": 2.40, "6": 6.00 },
    "gemRed":     { "3": 0.32, "4": 0.80, "5": 1.20, "6": 3.00 },
    "gemPurple":  { "3": 0.32, "4": 0.80, "5": 1.20, "6": 3.00 },
    "gemYellow":  { "3": 0.32, "4": 0.80, "5": 1.20, "6": 3.00 },
    "gemOrange":  { "3": 0.20, "4": 0.48, "5": 0.80, "6": 2.00 },
    "gemGreen":   { "3": 0.20, "4": 0.48, "5": 0.80, "6": 2.00 },
    "gemBlue":    { "3": 0.20, "4": 0.48, "5": 0.80, "6": 2.00 },
    "gemPink":    { "3": 0.20, "4": 0.48, "5": 0.80, "6": 2.00 },
    "wild":       { "3": 1.20, "4": 4.00, "5": 8.00, "6": 20.00 },
    "bonus":      { "3": 3.00, "4": 10.00, "5": 30.00, "6": 100.00 }
  },
  "payTierCount": 4,
  "paySpreadRatio": 100,
  "paySpreadRatioInclBonus": 500,
  "wild": {
    "substitutesAll": true,
    "excludes": ["bonus"],
    "presentOn": "all reels",
    "paysAsOwnSymbol": true
  },
  "bonus": { "presentOn": "all reels", "paysAnywhereAddedToLineWin": true },
  "expandingWildField": {
    "name": "ZUFAELLIGES EXPANDIERENDES WILD-FEATURE",
    "sizesBase": ["2x2", "3x3", "4x4", "5x5", "6x6"],
    "positionRandomPerSpin": true,
    "presenceBase": "random, not every spin",
    "presenceFreeSpins": "guaranteed every spin",
    "expansionRule": "any WILD landing inside the field expands to fill the entire field",
    "multiplierRule": "multiplier = count of WILD symbols that landed in the field (applies when >= 2)",
    "multiplierApplication": "multiplicative, applied to every win the expanded wild is part of",
    "multiplierAccumulates": false,
    "multiplierResetsPerSpin": true,
    "multiplierAdditive": false,
    "theoreticalMultiplierCeiling6x6": 36,
    "appearanceProbability": null,
    "sizeWeights": null
  },
  "freeSpins": {
    "triggerBonusSymbols": 3,
    "spinsAwarded": 6,
    "retriggerCurrency": "collected BONUS symbols",
    "bonusPerRetrigger": 3,
    "retriggerSpins": 2,
    "maxRetriggers": 4,
    "maxSpinsPerRound": 14,
    "fieldLadder": ["2x2", "3x3", "4x4", "5x5", "6x6"],
    "fieldStartSize": "2x2",
    "fieldGrowsOnRetrigger": true,
    "fieldSizePersistsInRound": true,
    "fieldPositionPersists": false,
    "collectionStopsAfterRetrigger": 4,
    "headStartByTriggerCount": { "3": 0, "4": 1, "5": 2, "6": 3 },
    "specialReelSet": true
  },
  "anteBet": {
    "betMultiplier": 30,
    "costRatio": 1.20,
    "effect": "more BONUS symbols on the reels; HUD states the feature-win chance is DOUBLED",
    "triggerRateMultiplier": 2.0,
    "buyDisabled": true,
    "rtp": 0.9606
  },
  "buy": {
    "cards": [
      {
        "name": "FREE SPINS KAUFEN",
        "priceXBet": 100,
        "grants": "free spins round; triggering spin randomly shows 3, 4, 5 or 6 BONUS symbols",
        "headStartRandom": [0, 1, 2, 3],
        "rtp": 0.9607
      }
    ],
    "cardCount": 1,
    "disabledWithAnte": true
  },
  "maxWinX": 5000,
  "maxWinRoute": "6x6 field fully wild = 50 lines x 20x = 1000x, x5 wild-count multiplier = 5000x",
  "capBehaviour": "round ends immediately, win paid up to cap, remaining free spins forfeited",
  "winTiers": {
    "nice":         { "banner": "NICE!",        "subLabel": "NETTER GEWINN", "ribbon": "magenta", "observedAtXBet": 23.2 },
    "mega":         { "banner": "MEGA",         "subLabel": null,            "ribbon": null,      "observedAtXBet": null },
    "sensational":  { "banner": "SENSATIONAL!", "subLabel": "SENSATIONELL",  "ribbon": "red",     "observedAtXBet": 300.4 },
    "thresholdsXBet": null,
    "tierChosenFromFinalValueUpFront": true
  },
  "timingsMs": {
    "rollUpRateNice_xBetPerSecond": 1.935,
    "rollUpRateSensational_xBetPerSecond": 7.5,
    "rollUpCurve": "linear, constant step, single shortened decelerating final step",
    "rollUpMeasuredNice": { "fromCash": 3.79, "toCash": 46.40, "ms": 11333, "sampleMs": 667 },
    "rollUpExtrapolatedNiceFullRollMs": 12300,
    "rollUpMeasuredSensational": { "fromCash": 3.30, "toCash": 15.03, "ms": 782, "sampleMs": 52.11 },
    "wildExpansionAnimationMs": 500,
    "expandedWildHoldBeforeCounterMs": 2000,
    "tierBannerFlyInMs": 104,
    "tierBannerHoldAtFinalMs": 2400,
    "roundSummaryPanelMs": [1500, 2000],
    "featureToBaseWipeMs": 500,
    "frameStepFullRateWindowMs": 52.11,
    "sourceAvgFpsIntro": 56.41,
    "sourceAvgFpsBonus": 57.57,
    "resolutionLimitMs": 17.4,
    "coarseScanResolutionMs": 500
  },
  "presentation": {
    "retriggerLadder": "top rail strip: WILD | B B B | WILD | B B B | WILD | B B B | WILD | B B B | WILD",
    "fieldOutline": "ornate gold rectangle drawn over the reels before the reels stop, base and free spins",
    "expandedWildArt": "single large kraken illustration filling the NxN block, not a tiled symbol",
    "winHighlight": "thin gold rounded-rectangle border per winning cell",
    "perLineReadout": "3X <symbol> LINIE <n> ZAHLT $<x>, cycling through winning lines",
    "twoCounters": "centre ribbon = this spin's win; bottom GEWINN = round running total; identical tick source",
    "leftPlaqueStates": ["FREE SPINS KAUFEN + price", "EINSATZ + ante price + toggle", "FEATURE AKTIV", "<spins remaining>", "LETZTER FREE SPIN"],
    "messageStrip": ["MACHEN SIE IHREN EINSATZ!", "VIEL GLUECK!", "FUER TURBODREHUNG LEERTASTE DRUECKEN", "GEWINNER", "FREISPIELE UEBRIG <n>", "AUSZAHLUNG $<x>", "NETTER GEWINN", "SENSATIONELL", "FREISPIELE GENUTZT"],
    "marqueeTicker": false,
    "modeTransition": "full-screen fire / cannon-blast wipe",
    "backgroundSwapsInFeature": true,
    "roundSummaryPanel": "GRATULATION! / IHR GEWINN $<x> / MIT <n> FREE SPINS",
    "introScreen": "exists (INTRO-ANZEIGE toggle in settings), contents not captured"
  },
  "ui": {
    "spinSpeeds": ["Normale Geschwindigkeit", "Schneller Spin", "Turbo-Spin"],
    "hyperplayButton": true,
    "autoplay": true,
    "autoplaySkipScreens": true,
    "keyboardSpin": ["SPACE", "ENTER"]
  }
}
```

## 10. GAPS

| Missing | Where it would be settled |
|---|---|
| **Field appearance probability in the base game** — "kann zufällig … erscheinen" gives no rate | Not on any of the 7 rules pages. Only estimable by counting field-present spins over a long base-game recording; even then it is an observed rate, not the published one. |
| **Field-size weight distribution in the base game** (how often 2×2 vs 6×6) | Same — nowhere in the paytable pages. Would need a long base-game sample. |
| **Wild-count multiplier distribution** — how often 2×, 3×, 5× actually occur | Derived quantity of wild strip density; not published. The only hard fact is the geometric ceiling (N² for an N×N field). |
| **6×6 field never observed on video** | A 4-retrigger round (12 collected bonus symbols). Neither recording contains one. |
| **Win-tier thresholds in × bet** for NICE / MEGA / SENSATIONAL | The tier boundary would show as the banner name changing between two adjacent wins. Needs a recording containing wins that bracket each boundary. NICE confirmed at 23.2×, SENSATIONAL at 300.4× — everything between is open. |
| **MEGA banner artwork, ribbon colour and sub-label** | Named in the capture filename but not on any sampled frame. A seek into the un-sampled stretches of `bonuskauf…mov` (roughly 00:35–01:30 and 02:10–02:50) would find it. |
| **HYPERPLAY** — cost, effect, whether it changes the bet | Page 5 names the button and stops. Would be settled by pressing it on screen; no rules page describes it. |
| **Intro / feature-introduction screen contents** | The `INTRO-ANZEIGE` toggle proves it exists; neither recording starts before it was dismissed. |
| **Base-game spin cycle timing** (reel stop cadence, anticipation on bonus reels) | Not measured — the seek budget went to the roll-up and the feature beat sheet. One 3 s full-rate window over a base spin would settle it. |
| **Whether the SENSATIONAL counter snap was a skip-tap or designed** | A recording of a large win where the player does not touch the screen. |
| **Natural free-spins hit rate**, normal and ante | Not published. The ante's ×2 factor is on the HUD but the baseline is not. |
| **Base vs feature RTP split** | Not published. |
| **Free-spins special reel composition** | Only its existence is stated ("Während des Features sind spezielle Walzen im Spiel"). |
| **Whether BONUS pays scatter-style from anywhere or left-to-right like other symbols** | Page 1's header says all symbols pay left→right on adjacent reels; page 4 says bonus wins are *added* to the line win, which implies scatter behaviour. The two pages do not resolve each other. A recording of a 3-bonus spin with a visible payout readout would. |
