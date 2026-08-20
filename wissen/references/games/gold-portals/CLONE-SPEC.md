# Gold Portals — Pragmatic Play — clone spec

Source: in-game rules screens (German client, `SPIELREGELN`, pages 1/7, 2/7, 3/7, 4/7, 6/7, 7/7)
and two screen recordings in `SLOT REF CORPUS/pragmatic-08-08/gold portals/`, captured 2026-08-08.
Page 5/7 was not captured — see §10.

Tags: `[SCREEN]` read directly off a rules screen · `[EXT]` measured from video ·
`[DERIVED]` computed here from screen values · `[GAP]` not present in the captured material.

**Why this game matters:** it is a **cluster-pays tumble game whose entire tail lives in one
mechanic** — a wild that spawns inside the winning cluster, carries its own multiplier, walks one
cell per tumble, and *multiplies* with other wilds when they merge. And it ships at a **stated
98.00% RTP across all three modes**. That combination — very high RTP, 5/5 volatility, 10 000× cap
— is a different shape from the 96.5%/15 000× school and is the reason to document it.

---

## 1. Identity

| | |
|---|---|
| Studio | Pragmatic Play `[SCREEN]` |
| Grid | **7×7 = 49 positions** — "Das Spiel wird auf einem 7x7 großen Symbolraster gespielt." `[SCREEN]` |
| Pay model | **Cluster pays.** "Alle Symbole gewinnen in Blöcken zu mindestens 5 Symbolen, die horizontal oder vertikal miteinander verbunden sind." — blocks of ≥5 symbols connected horizontally or vertically (4-neighbour adjacency; diagonals do **not** connect). `[SCREEN]` |
| Minimum cluster | **5 symbols** `[SCREEN]` |
| Maximum paying cluster | **49** (top band is `15 – 49`) `[SCREEN]` |
| Reel mechanic | **Tumble**, unlimited, until no further winning combination results from a tumble `[SCREEN]` |
| Multi-cluster rule | "Beim Gewinn mit mehreren Blöcken, werden alle Gewinne dem Gesamtgewinn hinzugerechnet." — every block on the board pays, all summed `[SCREEN]` |
| Overlap rule | "Es wird lediglich der höchste Gewinn je Gewinnkombination ausbezahlt." — only the highest win per combination is paid `[SCREEN]` |
| RTP base | **98.00%** `[SCREEN]` |
| RTP with Ante Bet | **98.00%** `[SCREEN]` |
| RTP with Free Spins Buy | **98.00%** `[SCREEN]` |
| Volatility | **5/5** (five lightning bolts on the `VOLATILITÄT` badge) `[SCREEN]` |
| Min bet | **$0.20** `[SCREEN]` |
| Max bet | **$300.00** `[SCREEN]` |
| Max win | **10 000× total bet** `[SCREEN]` |
| Cap behaviour | "Falls der Gesamtgewinn in einer Runde den 10.000x Einsatz erreicht, endet die Runde umgehend, wird der Gewinn ausbezahlt und verfallen alle verbleibenden Features." — round ends immediately, win paid, all remaining features forfeited `[SCREEN]` |
| Win crediting | Base game: all wins credited once every tumble from a base spin has resolved. Free spins: credited after the round completes, and the free-spins total covers the whole cycle. `[SCREEN]` |

**Cross-mode RTP spread: 0.00 pp** (98.00 / 98.00 / 98.00). `[DERIVED]`
Three modes printed at exactly the same figure to two decimals — tighter than Gates of Olympus
1000's 0.01 pp, and the buy is *not* discounted at all relative to base.

The **98.00% level is confirmed on screen**, verbatim:

> "Der theoretische RTP dieses Spiels beträgt 98.00%
> Der RTP des Spiels beim Einsatz des "ANTE BET" beträgt 98.00%
> Die RTP des Spiels beim Einsatz von "FREE SPINS KAUFEN" beträgt 98.00 %" `[SCREEN]`

This is a real 98% game, not a filename artefact. Note the trade the math makes to afford it:
max win 10 000× (not 15 000×), and a buy priced at only 100× — see §5.

---

## 2. Symbol set and paytable

**7 paying symbols + 1 scatter + 1 wild = 9 symbol types.** There is no separate low/high split
printed; the seven pay symbols form one continuous ladder. `[SCREEN]`

| # | Symbol (as pictured) | Role |
|---|---|---|
| 1 | Hooded sorceress, gold square frame | top premium |
| 2 | Red/orange horned mask in a red octagon | premium |
| 3 | Purple-gem gold ring, purple octagon | premium |
| 4 | Gold octopus locket/pendant, green octagon | mid |
| 5 | Teal potion flask, green-teal circle | mid |
| 6 | Hourglass, blue circle | low |
| 7 | Jewelled chalice, brown circle | low |
| S | Open spell book (pink/purple glow) | **SCATTER** — "Es kann auf allen Walzen erscheinen" (appears on all reels). **No pay values printed for the scatter — it is a trigger-only symbol.** `[SCREEN]` |
| W | Gold sun-face portal medallion | **GOLDPORTAL-WILD** — substitutes all symbols except SCATTER. Never listed with pay values of its own. `[SCREEN]` |

### Bet derivation

The rules screens print cash. Two independent anchors fix the capture bet:

1. **Buy price.** Page 3/7 states the free-spins round costs **"den 100x aktuellen Gesamteinsatz"**.
   The buy button visible behind the modal on pages 3, 4, 6, 7 reads **`FREE SPINS KAUFEN $200,00`**.
   → total bet = 200 / 100 = **$2.00**. `[DERIVED]`
2. **Bet-multiplier structure.** Page 3/7 gives the two bet multipliers as **20×** (normal) and
   **25×** (ante). The ante row visible behind the modal reads **`EINSATZ $2,50 · WEITERE CHANCE AUF
   SCATTERS · AUS`**. $2.50 / 25 = **coin value $0.10**; 20 × $0.10 = **$2.00** at the normal
   multiplier, and the ante toggle is `AUS` (off), consistent with the buy being enabled and priced
   at $200. `[DERIVED]`

Both routes agree: **capture total bet = $2.00, coin value $0.10, bet multiplier 20×.**
Every cash value below is divided by 2.00.

### Full paytable, converted to × total bet `[DERIVED from SCREEN]`

Eleven count bands: one row per count from 5 to 14, then a single flat band **15–49**.

| Cluster size | Sorceress | Red mask | Ring | Locket | Flask | Hourglass | Chalice |
|---|---|---|---|---|---|---|---|
| **15–49** | **150×** | 100× | 90× | 80× | 60× | 40× | 20× |
| 14 | 70× | 60× | 50× | 40× | 30× | 20× | 10× |
| 13 | 35× | 30× | 25× | 20× | 15× | 10× | 5× |
| 12 | 15× | 12.5× | 10× | 5× | 3.5× | 3× | 2.5× |
| 11 | 7.5× | 6× | 4.5× | 3× | 2.5× | 1.5× | 1.25× |
| 10 | 5× | 4× | 3× | 2× | 1.5× | 0.75× | 0.60× |
| 9 | 2.5× | 2× | 1.5× | 1.25× | 0.75× | 0.60× | 0.50× |
| 8 | 2× | 1.5× | 1× | 0.75× | 0.60× | 0.50× | 0.35× |
| 7 | 1.5× | 1× | 0.75× | 0.60× | 0.50× | 0.35× | 0.30× |
| 6 | 1× | 0.75× | 0.60× | 0.50× | 0.35× | 0.30× | 0.25× |
| 5 | 0.75× | 0.60× | 0.50× | 0.35× | 0.30× | 0.25× | **0.20×** |

Cash as printed, for audit `[SCREEN]`:

| Cluster | Sorceress | Red mask | Ring | Locket | Flask | Hourglass | Chalice |
|---|---|---|---|---|---|---|---|
| 15–49 | $300.00 | $200.00 | $180.00 | $160.00 | $120.00 | $80.00 | $40.00 |
| 14 | $140.00 | $120.00 | $100.00 | $80.00 | $60.00 | $40.00 | $20.00 |
| 13 | $70.00 | $60.00 | $50.00 | $40.00 | $30.00 | $20.00 | $10.00 |
| 12 | $30.00 | $25.00 | $20.00 | $10.00 | $7.00 | $6.00 | $5.00 |
| 11 | $15.00 | $12.00 | $9.00 | $6.00 | $5.00 | $3.00 | $2.50 |
| 10 | $10.00 | $8.00 | $6.00 | $4.00 | $3.00 | $1.50 | $1.20 |
| 9 | $5.00 | $4.00 | $3.00 | $2.50 | $1.50 | $1.20 | $1.00 |
| 8 | $4.00 | $3.00 | $2.00 | $1.50 | $1.20 | $1.00 | $0.70 |
| 7 | $3.00 | $2.00 | $1.50 | $1.20 | $1.00 | $0.70 | $0.60 |
| 6 | $2.00 | $1.50 | $1.20 | $1.00 | $0.70 | $0.60 | $0.50 |
| 5 | $1.50 | $1.20 | $1.00 | $0.70 | $0.60 | $0.50 | $0.40 |

**Pay spread, lowest to highest: 0.20× → 150× = 750 : 1.** `[DERIVED]`

**Shape notes worth copying:**

- The ladder is **flat and cheap from 5 to 12** and then **explodes at 13/14/15**. Chalice goes
  0.20 → 2.5× across counts 5–12 (12.5×), then 5 → 10 → 20× across 13/14/15+ (another 8×).
  Sorceress goes 0.75 → 15× across 5–12 (20×), then 35 → 70 → 150× (10×). `[DERIVED]`
- The **jump between count 12 and count 13 is the single biggest step in the whole table**:
  sorceress 15× → 35× (2.33×), chalice 2.5× → 5× (2×), locket 5× → 20× (4×). Clusters of 13+ on a
  49-cell board are the payout event; everything below 13 is drip. `[DERIVED]`
- **Column ratio top:bottom is only 7.5:1 at the 15–49 band** (150 vs 20) but **3.75:1 at count 5**
  (0.75 vs 0.20). Symbols are deliberately close in value at small clusters — cluster *size* and the
  wild multiplier, not symbol identity, drive variance. `[DERIVED]`
- **Scatter pays nothing.** All scatter value is in the trigger. `[SCREEN]`

---

## 3. Mechanics

### 3.1 TUMBLE-FEATURE `[SCREEN]`

> "Das TUMBLE-FEATURE bedeutet, dass nach jedem Spin Gewinn-Kombinationen ausbezahlt werden und alle
> Gewinn-Symbole verschwinden, **mit Ausnahme des SCATTER-Symbols**. Die verbleibenden Symbole fallen
> an den unteren Bildschirmrand und die leeren Positionen werden mit neuen Symbolen von oben
> aufgefüllt.
> Das Tumble-Feature wird fortgesetzt, bis keine weiteren Gewinnkombinationen infolge eines Tumbles
> mehr erscheinen.
> Alle Gewinne werden dem Spielerguthaben gutgeschrieben, sobald alle Tumbles aus einem Basisspin
> gespielt wurden."

Parameters:

| | |
|---|---|
| Cascade limit | **none stated — unlimited** `[SCREEN]` |
| Scatters removed on tumble? | **No.** Scatters are explicitly exempt and stay on the board, so scatter count accumulates across the whole cascade chain — a cluster game's equivalent of "scatters stick". `[SCREEN]` |
| Wilds removed on tumble? | **No.** "Die GOLDPORTAL-WILD-Symbole bleiben bis zum Ende aller Tumbles, die aus dem gleichen Spin hervorgingen, auf dem Bildschirm." `[SCREEN]` |
| Refill direction | gravity down, new symbols from the top `[SCREEN]` |
| Payment timing | balance credited only when the entire cascade chain is over `[SCREEN]` |

### 3.2 GOLDPORTAL-WILD-FEATURE — the mechanic that carries the game `[SCREEN]`

The German client heads this section **`FEUERPORTAL-WILD-FEATURE`** (fire portal) while the body
text throughout says **`GOLDPORTAL-WILD-Symbol`**; the capture carries a hand-added note by the
corpus owner pointing at exactly that German/English naming split. Treated here as one mechanic;
use the body-text name.

Rules as printed:

> "Dies ist das GOLDPORTAL-WILD-Symbol und es ersetzt alle Symbole, mit Ausnahme des SCATTER-Symbols.
>
> Das erste GOLDPORTAL-WILD-Symbol erscheint infolge einer beliebigen Gewinnkombination, die nicht
> bereits vorhanden ist. Es erscheint an zufälliger Stelle im Bereich der Gewinnkombination, in der
> es nach Explosion der Gewinnsymbole erfolgte.
>
> Jedes Mal, wenn ein WILD-Symbol erscheint, beginnt es mit einem Multiplikator von x1, und jedes
> Mal, wenn es Teil einer Gewinnkombination ist, steigt der Multiplikator um x1. Nach einer
> Explosion bewegt es sich zufällig um eine Position nach oben, unten, links oder rechts innerhalb
> des Bereichs der Gewinnkombination. Der Multiplikator wird auf alle Gewinnkombinationen angewandt,
> die dieses WILD-Symbol enthalten. **Der mögliche Höchstwert des Multiplikators beträgt x2500.**
>
> Wenn mehr als 2 WILD-Symbole Teil der gleichen Gewinnkombination sind, verschmelzen sie nach
> Auszahlung der Kombination zu einem Symbol und **ihre Multiplikatoren werden miteinander
> multipliziert**.
>
> Wenn mehr als 2 WILD-Symbole Teil von mehreren Gewinnkombinationen sind, verschmelzen sie
> entsprechend einer gewissen Priorität. Priorität erhalten zuerst die Kombinationen mit der
> höchsten Anzahl von WILD-Symbolen, gefolgt von der Kombination mit dem hochwertigsten Symbol.
>
> Die GOLDPORTAL-WILD-Symbole bleiben bis zum Ende aller Tumbles, die aus dem gleichen Spin
> hervorgingen, auf dem Bildschirm."

Decomposed into build parameters:

| Parameter | Value | Source |
|---|---|---|
| Substitutes | all symbols **except** scatter | `[SCREEN]` |
| Spawn trigger | **every winning combination that does not already contain a wild** spawns one wild | `[SCREEN]` |
| Spawn position | random cell **inside the footprint of the cluster that just exploded** | `[SCREEN]` |
| Starting multiplier | **×1** | `[SCREEN]` |
| Increment | **+1** each time the wild is part of a winning combination | `[SCREEN]` |
| Increment type | **additive per participation** | `[SCREEN]` |
| Movement | after each explosion the wild steps **one cell** at random: up / down / left / right, constrained to the winning-combination footprint | `[SCREEN]` |
| Application | the wild's multiplier applies to **every winning combination that contains that wild** | `[SCREEN]` |
| Wild-to-wild combination | wilds in the same combination **merge into one and their multipliers MULTIPLY** | `[SCREEN]` |
| Merge threshold as printed | "mehr als 2" (more than 2). English builds of this rule usually read "2 or more"; the German literal is transcribed as-is. Build both and pick — see §10. | `[SCREEN]` |
| Merge priority | 1) combination with the most wilds, 2) combination with the highest-value symbol | `[SCREEN]` |
| Multiplier ceiling | **×2500** | `[SCREEN]` |
| Persistence — base game | until the end of all tumbles from **that spin** | `[SCREEN]` |
| Persistence — free spins | until the end of **the whole round** | `[SCREEN]` |

### 3.3 How the mechanics interact — where the math actually lives

This is the load-bearing paragraph of the whole spec.

1. **Wilds are manufactured by wins, not by the reel strip.** There is no wild in the drop
   distribution described anywhere on the rules screens — a wild exists because a cluster paid. So
   wild density is a *function of hit rate*, not an independent weight. Raising base hit rate
   directly raises wild density, which raises multiplier growth. In a Gates-style game the orb is
   an independent draw; here it is coupled. `[DERIVED from SCREEN]`
2. **A wild is sticky and substitutes, so it tends to re-participate.** A wild sitting inside a
   region that keeps cascading joins the next cluster, gains +1, and steps one cell. The mechanic is
   a **random walk with a counter attached**, and the counter grows linearly in the number of
   clusters it survives.
3. **Merging is the only multiplicative step, and it is where the 10 000× cap gets reached.**
   Two wilds at ×6 and ×8 merge to ×48, not ×14. Linear growth (+1 per participation) feeds a
   multiplicative combination step. That is the classic "additive accrual, multiplicative
   convergence" tail — cheaper to certify than compounding every spin, and it is why a ×2500 ceiling
   is even necessary.
4. **Scatters survive tumbles.** Trigger probability is therefore *per cascade chain*, not per drop.
   A long chain is simultaneously a big-win event and a trigger-frequency event.
5. **Free spins turn the whole round into one cascade chain for wild purposes.** Wilds persist
   across spins, so multipliers accumulated on spin 2 are still on the board on spin 10, still
   growing, still able to merge. Combined with 10–18 spins and retriggers this is the tail
   generator.
6. **Trigger spin wilds carry into the round.** "Wenn GOLDPORTAL-WILD-Symbole während des Spins,
   welches das Feature auslöste, erscheinen, beginnt die Runde mit den Symbolen an gleicher Position
   auf dem Bildschirm." — the feature **starts with a board already seeded** with the trigger spin's
   wilds at their positions. `[SCREEN]`

---

## 4. Free spins

| | |
|---|---|
| Trigger | **3, 4, 5, 6 or 7 SCATTER symbols** `[SCREEN]` |
| Spins awarded | **10 / 12 / 14 / 16 / 18** for 3 / 4 / 5 / 6 / 7 scatters `[SCREEN]` |
| Retrigger | **same table**: 3/4/5/6/7 scatters during the round award **+10 / +12 / +14 / +16 / +18** additional spins `[SCREEN]` |
| Retrigger cap | none stated `[SCREEN]` |
| Reel set | **"Während des Features sind spezielle Walzen im Spiel."** — a separate free-spins reel set `[SCREEN]` |
| Wild persistence | **all GOLDPORTAL-WILD symbols that appear stay on screen until the end of the round** `[SCREEN]` |
| Board seeding | wilds present on the triggering spin **carry into the round at the same positions** `[SCREEN]` |
| Win crediting | credited to the player after the round completes; the free-spins total covers the whole cycle `[SCREEN]` |

### The multiplier question, answered explicitly

**There is no single global round multiplier in this game.** Each GOLDPORTAL-WILD carries its
**own** multiplier. Therefore:

- **Does it accumulate across the round or reset per spin?**
  **It ACCUMULATES across the entire free-spins round.** Wilds persist to the end of the round, and
  a wild's multiplier only ever goes up (+1 per winning participation). In the **base game** the
  same accumulation happens but is scoped to **one spin's cascade chain** and resets when the chain
  ends. `[SCREEN]`
- **Additive or multiplicative?**
  **Both, at two different levels — and the distinction is the whole design.**
  **Growth of a single wild is ADDITIVE: +1 per winning combination it takes part in, starting at ×1.**
  **Combination between wilds is MULTIPLICATIVE: merged wilds' multipliers are multiplied together.**
  Application to a win is multiplicative (the wild's multiplier multiplies every combination
  containing it). Ceiling **×2500**. `[SCREEN]`

Contrast with the Gates-of-Olympus school, where orbs are *added* to each other and the sum
multiplies the win: here wilds are *multiplied* with each other. That single inversion is the reason
this game can afford a 98% RTP with a 10 000× cap — the tail is produced by rare merge events rather
than by a heavy-tailed value distribution, so the body of the distribution can be paid out richly.

---

## 5. Bonus buy and ante bet

### FREE SPINS KAUFEN `[SCREEN]`

> "Die FREE-SPINS-RUNDE kann umgehend über das Basisspiel ausgelöst werden, indem sie für den 100x
> aktuellen Gesamteinsatz gekauft werden. Beim Kauf der FREE SPINS-Runde können zufällig 3, 4, 5, 6
> oder 7 SCATTER-Symbole erscheinen."

| | |
|---|---|
| Cards | **exactly one** — there is no tiered buy menu in this game `[SCREEN]` |
| Name | `FREE SPINS KAUFEN` (Buy Free Spins) `[SCREEN]` |
| Price | **100× total bet** — observed as `$200.00` at total bet $2.00 `[SCREEN]` |
| Grants | a free-spins round entered with a **random** 3 / 4 / 5 / 6 / 7 scatters — i.e. a random 10 / 12 / 14 / 16 / 18 spins. The buy does **not** guarantee the minimum; the scatter count is rolled. `[SCREEN]` |
| Stated RTP | **98.00%** `[SCREEN]` |
| Disabled by ante | **yes** `[SCREEN]` |

The buy is priced at **100× for an expected award somewhere in 10–18 spins**, at the *same* RTP as
base. No buy premium at all. Compare Gates of Olympus 1000, where the 100× buy guarantees the
*minimum* 4 scatters; here the buy rolls the full scatter distribution, which is strictly better for
the player and is part of how the buy lands on the same 98.00%.

### ANTE-EINSATZ `[SCREEN]`

> "Der Spieler hat die Option, den Einsatzmultiplikator zu wählen. Abhängig vom gewählten Einsatz
> verhält sich das Spiel unterschiedlich. Die möglichen Werte sind:
> 25x Einsatzmultiplikator – Die Chance auf Free Spins ist natürlich höher. Auf den Walzen sind
> weitere BONUS-Symbole vorhanden. Das FREE SPINS-KAUF-FEATURE ist deaktiviert.
> Einsatzmultiplikator 20x – Normales Spiel"

| Mode | Bet multiplier | Cash at coin $0.10 | Effect |
|---|---|---|---|
| Normal | **20×** | $2.00 | buy available |
| Ante | **25×** | $2.50 | higher natural free-spins chance, **more BONUS (scatter) symbols on the reels**, **buy disabled** |

25 / 20 = **×1.25** cost — the standard +25% ante, expressed as a bet-multiplier change rather than
a surcharge. `[DERIVED]`
In-game the ante toggle is labelled **`WEITERE CHANCE AUF SCATTERS`** with an `EIN`/`AUS` switch,
sitting directly under the `EINSATZ` value in the bet panel. `[SCREEN]`

Ante and buy are **mutually exclusive**, same as Gates — two trigger-frequency boosts must not stack.

---

## 6. Measured timings `[EXT]`

Sources, both 2194×1252, **VFR — container claims `r_frame_rate 60/1`, real rates measured**:

| File | Duration | Frames | Real `avg_frame_rate` | 2-frame step |
|---|---|---|---|---|
| `gold-portals_aufnahme_basegame.mov` | 98.335 s | 5660 | **1132000/19659 = 57.582 fps** | **34.73 ms** |
| `gold-portals_aufnahme_bonuskauf-freispiele.mov` | 254.186 s | 14582 | **8749200/152497 = 57.372 fps** | **34.86 ms** |

**Resolution limit ≈ 17.4 ms.** Nothing below that is measurable from these files, and because the
recordings are VFR, no timing here was derived by counting frames against 60 fps — all times are
ffmpeg `-ss` seek positions in seconds.

Method: `ffmpeg -ss` fast seek, 31 single-frame seeks plus one 1.8 s full-rate window, all run at
`BelowNormal` priority. Sample-spacing is stated with every number; nothing is reported finer than
the spacing that produced it.

### 6.1 Win-credit roll-up — the headline measurement

Window **41.2 – 43.0 s**, every 2nd frame = **34.73 ms per sample**, 52 samples, cropped to the
`GUTHABEN` / `GEWINN` strip. `[EXT: gold-portals_aufnahme_basegame.mov @ 00:41]`

Trailing cents of the balance, sample by sample:

```
,33  ,54  ,76  ,98  ,20  ,55  ,76  ,98  ,20  ,43  ,60  ,60  ,60 …
```

| | |
|---|---|
| Increment per 34.73 ms sample | +0.21, +0.22, +0.22, +0.22, **+0.35\***, +0.21, +0.22, +0.22, +0.23, **+0.17** (clamp) |
| \* the +0.35 sample | VFR artefact — that inter-sample gap is ~1.6× nominal. The underlying step is a stable **+$0.22**. |
| Curve | **linear**, constant rate, **one short decelerating step into the clamp**. No ease-in, no ease-out. |
| Rate in cash | **+$0.22 / 34.73 ms = $6.33 per second** at total bet $2.00 |
| Rate in x-bet | **0.11× bet per 34.73 ms = 3.17× total bet per second** `[DERIVED]` |
| Measured span | $2.27 credited over 10 samples ≈ **347 ms** |
| Full roll for this $2.50 win (1.25× bet) | **≈ 394 ms** `[DERIVED]` |
| Clamp value | $99,991.60 — independently confirmed on a separate still at 42.6 s `[EXT: basegame @ 00:42]` |

**Structural finding: the win counter and the balance are two separate animations.**
Throughout the entire 1.8 s window the `GEWINN` field held a constant **$2,50** while the balance
rolled. The cascade total is resolved and displayed first; the balance credit then animates
underneath it. This matches the printed rule that wins are credited only once all tumbles from a
base spin have played. `[EXT + SCREEN]`

Same-rate check on a larger win: the free-spins round total banner was up at 231.5 s with
`GUTHABEN $99,758.37` mid-roll and `$99,759.80` at 235.0 s — the balance is still rolling while the
`GRATULATION!` banner is displayed, i.e. the banner does not block the credit.
`[EXT: gold-portals_aufnahme_bonuskauf-freispiele.mov @ 03:51 / @ 03:55]`

### 6.2 Spin drop / board fill

Six seeks at **150 ms spacing**, 55.00 → 55.75 s, cropped to the 7×7 board.
`[EXT: gold-portals_aufnahme_basegame.mov @ 00:55]` — resolution limit here is the 150 ms spacing.

| Sample | Board state |
|---|---|
| 55.00 | cols 1–3 partly filled, col 4 has ~3 symbols, cols 5–7 **empty** |
| 55.15 | col 4 filling, col 5 first symbol at top |
| 55.30 | col 5 ~3 symbols, col 6 first symbol |
| 55.45 | cols 1–5 essentially full, col 6 ~4 symbols, col 7 empty |
| 55.60 | col 6 full, col 7 has 2–3 symbols |
| 55.75 | **all 7 columns full** |

| | |
|---|---|
| Fill direction | **column by column, left → right**, symbols dropping in from the top of each column |
| Inter-column stagger | **≈ 150 ms** (col 5 starts ≈ 55.15, col 6 ≈ 55.30, col 7 ≈ 55.45) `[EXT, ±150 ms]` |
| Per-column fill (7 cells) | **≈ 300–450 ms** `[EXT, ±150 ms]` |
| Observed span, col 4 start → col 7 full | **≥ 750 ms**; the full drop from col 1 is longer and was not bracketed | 

This is a genuinely slow, staggered drop — the whole board takes on the order of a second to
populate, which is what gives a 49-cell grid its weight.

### 6.3 Multiplier pop and wild lifecycle

`[EXT: basegame @ 00:42]` — a still at 42.6 s shows the board settled with a single gold portal wild
reading **`3X`**, while the win-detail panel for the *just-paid* cascade step reads `6 ▣ ×2 $1,00`.
The wild displays **×3 after having paid at ×2**: the increment is applied immediately on
resolution of the combination it took part in, so the number on the medallion is always the value
the **next** combination will use. `[EXT]`

Observed multiplier values printed on wild medallions across the two recordings:
**1X, 2X, 3X, 6X, 20X** `[EXT: basegame @ 00:32, 00:42; bonuskauf-freispiele @ 01:25, 01:50, 02:49, 03:20]`.
Ceiling is ×2500 per the rules screen; nothing above 20X was captured.

### 6.4 Win-detail panel arithmetic — paytable conversion verified

Two independent cross-checks that the $2.00 bet derivation and the converted paytable are correct.
`[EXT + DERIVED]`

**Base game, 42.6 s**, panel rows and total `GEWINN $2,50`:

| Panel row | Reading | Paytable check at bet $2.00 |
|---|---|---|
| `6 ▣ ×2 $1,00` | 6-cluster, ×2 wild | 6-count base $0.50 → chalice ✓, ×2 = $1.00 |
| `5 ▣ $0,50` | 5-cluster, no multiplier | 5-count $0.50 → hourglass ✓ |
| `6 ▣ $1,00` | 6-cluster, no multiplier | 6-count $1.00 → locket ✓ |
| | **sum $2.50** | matches `GEWINN $2,50` exactly ✓ |

**Free spins, 169.0 s**, panel rows and total `GEWINN $25,20`:

| Panel row | Paytable check at bet $2.00 |
|---|---|
| `7 ▣ ×2 $4,00` | 7-count $2.00 → red mask ✓, ×2 = $4.00 |
| `13 ▣ $20,00` | 13-count $20.00 → hourglass ✓ |
| `6 ▣ $1,20` | 6-count $1.20 → ring ✓ |
| | **sum $25.20** — matches exactly ✓ |

The printed paytable, the $2.00 bet anchor and the multiplicative application of the wild
multiplier are all confirmed against live play.

### 6.5 Free-spins round, observed end to end

`[EXT: gold-portals_aufnahme_bonuskauf-freispiele.mov]`

| Moment | Time | Reading |
|---|---|---|
| Buy confirm dialog | 02:20 | `FREE SPINS KAUFEN / $200,00 / ✗ ✓` with `GESAMTEINSATZ − $2,00 +` |
| Trigger banner up | 00:17 → 00:18.4+ | `GRATULATION! / IHR GEWINN / 10 / FREE SPINS / AN BELIEBIGER STELLE KLICKEN, UM FORTZUFAHREN` — still up 1.4 s later, so it is **click-to-dismiss, not timed** |
| Spins remaining, mid-round | 00:40 / 01:00 / 01:25 | left-rail plaque `8 FREE SPINS` / `5 FREE SPINS` / `3 FREE SPINS`; bottom ticker mirrors it as `FREISPIELE ÜBRIG n` |
| Final spin | 01:50 | plaque reads **`LETZTER FREE SPIN`** instead of a number |
| Round total banner | 03:51 | `GRATULATION! / IHR GEWINN / $39,20 / MIT 10 FREE SPINS` |

Round result: **$39.20 on a $200.00 buy at total bet $2.00 = 19.6× bet returned on a 100× purchase.**
`[EXT + DERIVED]`

**Wild persistence across free spins, directly observed.** At 03:20 the board is mid-drop and almost
empty of regular symbols, yet two gold portal wilds reading **`2X`** and **`6X`** are still sitting in
place with `GEWINN $33,10` and `FREISPIELE ÜBRIG 3`. This is the printed round-persistence rule
caught on screen. `[EXT: bonuskauf-freispiele @ 03:20]`

Both bought rounds in the recording awarded **3 scatters → 10 free spins** (the minimum).
n = 2; this is an observation, **not** a distribution claim.

### 6.6 Not measurable from this material

No win-tier banner (`GROSSER GEWINN` / `MEGA GEWINN` or equivalent) fired in either recording — the
largest event captured is a 19.6× round total, which produced only the standard `GRATULATION!` frame.
Tier names and thresholds are therefore **[GAP]**, see §10.

---

## 7. Presentation elements observed `[EXT]`

**Board and art**

- 7×7 board on a slim gold-lined column grid; columns are visually separated by thin vertical rules
  that stay visible when a column is empty.
- Base game: **purple night sky**, distant mountains, ruined stone portal structures, gold rune
  arch fragments left and right. Free spins: **red/orange lava** field, molten ground, and a large
  glowing gold rune-covered portal arch on the left. Two clearly distinct environments.
- Logo `GOLD PORTALS` sits **top right**, in front of a glowing gold portal gate that pulses.

**Win presentation**

- Winning cells get a **bright gold/white frame** around the symbol tile.
- Removal is a **vertical column of orange-gold fire particles** rising through the exploded cells —
  a portal/flame burst rather than a shatter. It reads as fire even in the purple base game.
- **Win-detail panel, right side**, roughly at board mid-height: a rounded rectangle listing each
  paying cluster on its own row as `count · symbol icon · ×multiplier · cash`. The `×n` chip is
  printed **only when a wild multiplier applied**. Panel skin is **navy blue in the base game** and
  **dark red in free spins**. Up to 3 rows observed.
  *This is the single presentation element most worth stealing* — it makes a multi-cluster cascade
  legible instead of a blur of numbers.
- `GEWINN $x,xx` renders **bottom centre** in gold, in the same strip the marquee ticker uses.
- The **balance rolls separately and afterwards** (see §6.1).

**The wild**

- A **gold sun-face medallion inside a heavy gold ring**, with its multiplier printed across the
  face as `1X`, `2X`, `3X`, `6X`, `20X`. It sits above the symbol layer and glows.
- It visibly **moves one cell between cascades** — the printed random walk is animated, not
  teleported.

**Free-spins furniture**

- Spins-remaining plaque on the **left rail**: a dark stone/parchment tablet reading `n FREE SPINS`,
  and `LETZTER FREE SPIN` on the last one.
- Trigger and round-end banners share one frame: a **blue-lit stone portal arch with rune pillars**,
  `GRATULATION!` in gold across the top, `IHR GEWINN` beneath, the value in a recessed dark-red
  plaque, and `AN BELIEBIGER STELLE KLICKEN, UM FORTZUFAHREN` as the dismiss hint.

**HUD layout**

- **Left rail (base game):** gold-framed `FREE SPINS KAUFEN` button showing the live price
  `$200,00`; directly beneath it the ante panel — `EINSATZ`, the ante price `$2,50`, the label
  `WEITERE CHANCE AUF SCATTERS`, and an `EIN`/`AUS` slide switch. Note the ante panel shows the
  **ante price**, while the real current bet is in the bottom bar; that is why the screens show
  $2.50 and $2.00 at the same time.
- **Left rail (feature active):** both are replaced by a single `FEATURE AKTIV` plate.
- **Bottom left:** `GUTHABEN` over `EINSATZ`, plus menu (≡) and info (i) buttons.
- **Bottom centre:** rotating marquee ticker — observed strings `VIEL GLÜCK!`,
  `MACHEN SIE IHREN EINSATZ!`, `GEWINN $x,xx`, `FREISPIELE ÜBRIG n`.
- **Bottom right:** large round spin button with `−` / `+` bet steppers flanking it and `AUTOPLAY`
  underneath.
- **Buy dialog:** centred blue stone panel, `FREE SPINS KAUFEN` / price / red ✗ and green ✓, with a
  `GESAMTEINSATZ  − $2,00 +` stepper below so the player sets the bet inside the dialog, and a
  small paytable strip down the right edge.

---

## 8. What to copy

1. **The 98.00% / 98.00% / 98.00% positioning.** Base, ante and buy printed identically to two
   decimals — **0.00 pp spread**. If we want a high-RTP SKU this is the reference: the buy carries
   *no* house-edge premium at all. The math pays for it with a **10 000×** cap rather than 15 000×.
2. **Wilds are created by wins, not drawn from the reel strip.** Every winning cluster that does not
   already contain a wild spawns one, at ×1, inside its own footprint. This couples multiplier
   density to hit rate, so a single hit-rate lever moves both the body and the tail together. It is
   also far cheaper to certify than an independent orb-drop weight table.
3. **Additive growth, multiplicative merge.** +1 per participation; merged wilds **multiply**.
   Two ×6 wilds meeting become ×36. That is the entire tail generator, and it needs no heavy-tailed
   value distribution — copy this instead of a 16-step orb table if you want a simpler model.
   Ceiling **×2500**.
4. **The random walk.** A wild steps one cell up/down/left/right within the winning footprint after
   each explosion. Almost free to implement, and it is what makes merges happen at all.
5. **Scatters are exempt from tumble removal.** Trigger probability accrues across a whole cascade
   chain, so a big-win chain is also a trigger event. Cheap correlation between the two things a
   player cares about.
6. **The scatter → spins ladder: 3/4/5/6/7 → 10/12/14/16/18, +2 per extra scatter, identical table
   for retrigger.** Clean, linear, trivially tunable, and it gives five distinct trigger outcomes
   instead of one.
7. **Wilds carry from the trigger spin into the round, at the same positions.** The feature starts
   pre-seeded; the first free spin already has state on the board.
8. **The buy rolls the full scatter distribution (3–7) instead of guaranteeing the minimum.** Same
   round shape as a natural trigger, which is part of how the buy lands on the same RTP as base.
9. **Paytable shape: flat 5→12, cliff at 13.** For the flask, 12→13 pays **4.29×** more; the whole
   table is drip below 13 and payout above it. On a 49-cell board this concentrates volatility in
   cluster *size*, not symbol identity — the symbol columns are only **3.75 : 1** apart at count 5.
10. **Overall pay spread 750 : 1** (0.20× to 150×) across 11 count bands.
11. **The win-detail panel.** Per-cluster rows with count, symbol, ×multiplier and cash. Turns a
    multi-cluster cascade from noise into something a player can read.
12. **Two-stage win animation:** settle the cascade total in `GEWINN` first, then roll the balance
    at a constant **≈3.2× total bet per second**, linear with a single soft clamp step. No easing.
13. **Column-staggered board fill at ≈150 ms per column.** A 7×7 grid needs ~1 s to populate and the
    stagger is what stops it feeling instant.
14. **Ante and buy mutually exclusive**, ante expressed as a bet-multiplier change 20× → 25× (×1.25)
    rather than a surcharge.

---

## 9. BUILD PARAMETERS

```json
{
  "game": "Gold Portals",
  "studio": "Pragmatic Play",
  "grid": { "reels": 7, "rows": 7, "positions": 49 },
  "payModel": "cluster-pays",
  "clusterAdjacency": "orthogonal-4-neighbour",
  "minClusterSize": 5,
  "maxClusterSize": 49,
  "multiClusterRule": "every block on the board pays; all block wins summed into the round total",
  "overlapRule": "only the highest win per combination is paid",
  "tumble": { "enabled": true, "maxCascades": null, "scattersExemptFromRemoval": true, "wildsExemptFromRemoval": true, "refill": "gravity-down, new symbols from top" },
  "rtp": { "base": 0.9800, "ante": 0.9800, "buy": 0.9800, "spreadPp": 0.00 },
  "volatility": "5/5",
  "betLimits": { "minTotal": 0.20, "maxTotal": 300.00, "betMultiplierNormal": 20, "betMultiplierAnte": 25 },
  "captureBet": { "totalBet": 2.00, "coinValue": 0.10, "betMultiplier": 20, "derivedFrom": ["buy button $200.00 at a stated 100x", "ante row $2.50 at a stated 25x"] },
  "symbols": ["sorceress", "redMask", "ring", "locket", "flask", "hourglass", "chalice", "scatter", "goldPortalWild"],
  "paytableXBet": {
    "sorceress": { "5": 0.75, "6": 1,    "7": 1.5,  "8": 2,    "9": 2.5,  "10": 5,    "11": 7.5,  "12": 15,   "13": 35, "14": 70, "15-49": 150 },
    "redMask":   { "5": 0.60, "6": 0.75, "7": 1,    "8": 1.5,  "9": 2,    "10": 4,    "11": 6,    "12": 12.5, "13": 30, "14": 60, "15-49": 100 },
    "ring":      { "5": 0.50, "6": 0.60, "7": 0.75, "8": 1,    "9": 1.5,  "10": 3,    "11": 4.5,  "12": 10,   "13": 25, "14": 50, "15-49": 90 },
    "locket":    { "5": 0.35, "6": 0.50, "7": 0.60, "8": 0.75, "9": 1.25, "10": 2,    "11": 3,    "12": 5,    "13": 20, "14": 40, "15-49": 80 },
    "flask":     { "5": 0.30, "6": 0.35, "7": 0.50, "8": 0.60, "9": 0.75, "10": 1.5,  "11": 2.5,  "12": 3.5,  "13": 15, "14": 30, "15-49": 60 },
    "hourglass": { "5": 0.25, "6": 0.30, "7": 0.35, "8": 0.50, "9": 0.60, "10": 0.75, "11": 1.5,  "12": 3,    "13": 10, "14": 20, "15-49": 40 },
    "chalice":   { "5": 0.20, "6": 0.25, "7": 0.30, "8": 0.35, "9": 0.50, "10": 0.60, "11": 1.25, "12": 2.5,  "13": 5,  "14": 10, "15-49": 20 }
  },
  "payScatterXBet": null,
  "scatterPays": false,
  "paySpreadRatio": 750,
  "biggestCountStep": { "from": 12, "to": 13, "maxRatio": 4.29, "symbol": "flask" },
  "wild": {
    "name": "GOLDPORTAL-WILD (German client header: FEUERPORTAL-WILD)",
    "substitutes": "all symbols except scatter",
    "presentInDropDistribution": false,
    "spawnTrigger": "every winning combination that does not already contain a wild",
    "spawnPosition": "random cell inside the footprint of the cluster that just exploded",
    "startMultiplier": 1,
    "growth": { "type": "additive", "increment": 1, "condition": "each time the wild is part of a winning combination" },
    "movement": { "type": "random-walk", "step": 1, "directions": ["up","down","left","right"], "constrainedTo": "winning-combination footprint", "timing": "after each explosion" },
    "application": "multiplies every winning combination that contains that wild",
    "mergeRule": "wilds in the same combination merge into one; their multipliers are MULTIPLIED together",
    "mergeThresholdAsPrinted": "mehr als 2 (more than 2)",
    "mergePriority": ["combination with the most wild symbols", "combination with the highest-value symbol"],
    "maxMultiplier": 2500,
    "persistenceBase": "until the end of all tumbles from the same spin",
    "persistenceFreeSpins": "until the end of the whole round"
  },
  "freeSpins": {
    "triggerScatters": [3, 4, 5, 6, 7],
    "spinsAwarded":    [10, 12, 14, 16, 18],
    "retriggerScatters": [3, 4, 5, 6, 7],
    "retriggerSpins":    [10, 12, 14, 16, 18],
    "retriggerCap": null,
    "specialReelSet": true,
    "wildsPersistWholeRound": true,
    "triggerSpinWildsCarryOver": true,
    "multiplierAccumulates": true,
    "multiplierScope": "per-wild, accumulating across the entire round",
    "multiplierGrowthType": "additive (+1 per winning participation)",
    "multiplierCombinationType": "multiplicative (merged wilds multiply)",
    "multiplierAppliedType": "multiplicative",
    "winCrediting": "after the round completes; total covers the whole cycle"
  },
  "anteBet": { "multiplier": 1.25, "betMultiplierFrom": 20, "betMultiplierTo": 25, "effect": "higher natural free-spins chance, more BONUS/scatter symbols on the reels", "buyDisabled": true, "uiLabel": "WEITERE CHANCE AUF SCATTERS" },
  "buyCards": [
    { "name": "FREE SPINS KAUFEN", "priceXBet": 100, "grants": "free-spins round entered with a randomly rolled 3/4/5/6/7 scatters, i.e. 10/12/14/16/18 spins", "guaranteesMinimum": false, "statedRtp": 0.9800, "disabledWithAnte": true }
  ],
  "maxWinX": 10000,
  "capBehaviour": "round ends immediately, win paid, all remaining features forfeited",
  "timingsMs": {
    "balanceRollUpRateXBetPerSecond": 3.17,
    "balanceRollUpStepCash": 0.22,
    "balanceRollUpStepMs": 34.73,
    "balanceRollUpCurve": "linear, constant rate, single short decelerating step into the clamp",
    "balanceRollUpMeasuredSpan": { "cash": 2.27, "ms": 347, "betAtCapture": 2.00 },
    "balanceRollUpFor1_25xBet": 394,
    "winCounterSettlesBeforeBalanceRoll": true,
    "boardFillInterColumnStaggerMs": 150,
    "boardFillPerColumnMs": [300, 450],
    "boardFillObservedSpanMs": 750,
    "boardFillDirection": "column by column, left to right",
    "triggerBannerDismissal": "click-to-continue, not timed (observed still up after 1400 ms)",
    "sampleSpacingMs": { "rollUp": 34.73, "boardFill": 150 },
    "sourceAvgFps": { "basegame": 57.582, "bonuskauf": 57.372 },
    "resolutionLimitMs": 17.4
  },
  "presentation": {
    "baseBackground": "purple night sky, mountains, ruined stone portal arches",
    "freeSpinsBackground": "red/orange lava field with a glowing gold rune portal arch",
    "winHighlight": "bright gold/white frame around each winning symbol tile",
    "removalEffect": "vertical column of orange-gold fire particles rising through the exploded cells",
    "winDetailPanel": { "position": "right of the board, mid height", "rowFormat": "count · symbol · ×multiplier (only when a wild applied) · cash", "skinBase": "navy blue", "skinFreeSpins": "dark red" },
    "winCounterPosition": "bottom centre, gold, shared strip with the marquee ticker",
    "marqueeTicker": true,
    "marqueeStrings": ["VIEL GLÜCK!", "MACHEN SIE IHREN EINSATZ!", "GEWINN $x,xx", "FREISPIELE ÜBRIG n"],
    "spinsRemainingPlaque": { "position": "left rail", "format": "n FREE SPINS", "lastSpinString": "LETZTER FREE SPIN" },
    "triggerBanner": "blue-lit stone portal arch, GRATULATION! / IHR GEWINN / value / FREE SPINS / AN BELIEBIGER STELLE KLICKEN, UM FORTZUFAHREN",
    "roundEndBanner": "same frame, GRATULATION! / IHR GEWINN / $total / MIT n FREE SPINS",
    "wildArt": "gold sun-face medallion in a heavy gold ring, multiplier printed across the face as nX",
    "leftRailBase": ["FREE SPINS KAUFEN button with live price", "ante panel: EINSATZ / ante price / WEITERE CHANCE AUF SCATTERS / EIN-AUS switch"],
    "leftRailFeature": "FEATURE AKTIV plate",
    "buyDialog": "centred blue stone panel with price, ✗ / ✓, a GESAMTEINSATZ − value + stepper, and a paytable strip down the right edge",
    "introScreen": "INTRO-ANZEIGE toggle exists in the settings menu; the screen itself was not captured"
  },
  "observedOutcomes": {
    "boughtRounds": 2,
    "boughtRoundScattersRolled": [3, 3],
    "boughtRoundSpins": [10, 10],
    "boughtRoundReturnXBet": [19.6, null],
    "note": "n=2, observation only, not a distribution claim"
  }
}
```

---

## 10. GAPS

| Missing | Where it would be settled |
|---|---|
| **Rules page 5/7 was not captured.** Pages 1,2,3,4,6,7 are present; the folder has no `_05_` file. Whatever page 5 carries — most likely the remaining game-rule boilerplate or a continuation of the wild rules — is unread. | Re-capture `SPIELREGELN` page 5/7 by clicking ▶ once more from page 4. |
| **Merge threshold wording.** German prints "Wenn **mehr als 2** WILD-Symbole Teil der gleichen Gewinnkombination sind…" (more than 2). Pragmatic's English builds of this rule normally read "2 or more". A 2-wild merge vs a 3-wild merge is a large difference in tail frequency. | The English-language rules screen for the same page (2/7), or observing a cascade with exactly 2 wilds in one cluster and checking whether they merge. |
| **Win-tier banner names and thresholds** (`GROSSER GEWINN` / `MEGA GEWINN` / equivalent). No tier banner fired in either recording; the largest event captured is a 19.6× round total. | A recording containing a win above roughly 20–25× total bet. |
| **Wild spawn probability.** The rules say a wild appears from "any winning combination that does not already contain one" — it reads as deterministic (1 wild per fresh winning cluster), but the wording could hide a probability. | Frame-stepping several consecutive cascades and counting clusters vs wilds spawned; or the English rules page. |
| **Scatter-count distribution on a buy.** Both bought rounds landed 3 scatters / 10 spins. Whether the buy is heavily weighted to the minimum is unknown. | Not published. Would need a large sample of bought rounds. |
| **Natural free-spins trigger frequency**, normal and with the 25× ante. Not printed anywhere. | Not published on any rules screen. |
| **Free-spins special reel set composition.** Only its existence is stated ("Während des Features sind spezielle Walzen im Spiel"). | Not published. |
| **Base-vs-feature RTP split** inside the 98.00%. | Not published. |
| **Whether the ×2500 ceiling is per wild or per merged entity.** The sentence sits inside the per-wild growth paragraph, which suggests per wild, but the merge rule can obviously exceed it. | English rules page 2/7, or a captured merge that clamps. |
| **Retrigger cap.** No maximum total spins is stated. | Rules page 3/7 as captured says nothing; possibly on the uncaptured page 5/7. |
| **Intro screen artwork and content.** The settings page confirms an `INTRO-ANZEIGE` toggle exists, but the intro screen itself was never on camera. | Launch the game with `INTRO-ANZEIGE` enabled and capture the first frame. |
| **Win-counter (`GEWINN`) roll-up curve.** Measured here is the *balance* credit roll; the `GEWINN` field was already settled throughout the captured window. Whether the win counter itself animates, and at what rate, is unmeasured. | A full-rate window starting at the instant a cascade chain terminates, before the credit begins. |
