# Sugar Rush 1000 — Pragmatic Play — clone spec

Source: the in-game rules screens (`Seite 1/7` – `7/7`) and three screen recordings, all in
`SLOT REF CORPUS/pragmatic-08-08/sugar rush 1000/`, captured 2026-08-08. UI language German.
Tags: `[SCREEN]` read directly off a rules page · `[EXT]` measured from video ·
`[DERIVED]` computed here · `[GAP]` not present in any captured source.

**Why this game matters:** the tail does not come from multiplier *symbols* that drop onto the
reels. It comes from **multiplier spots baked into grid positions**, which are created by
explosions, **double** with every further explosion on the same cell, and — in free spins —
**persist for the entire round**. The multiplier lives in the *board*, not in the *symbols*.
That is a different mechanic family from the tumble+orb school and it needs a different math model.

---

## 1. Identity

| | |
|---|---|
| Studio | Pragmatic Play `[SCREEN]` (footer logo `[EXT]`) |
| Grid | **7×7 = 49 positions** — "Das Spiel wird mit einem Raster aus 7x7 Symbolen gespielt." `[SCREEN]` |
| Pay model | **Cluster pays.** "Alle Symbole gewinnen in Blöcken zu mindestens 5 Symbolen, die horizontal oder vertikal miteinander verbunden sind." `[SCREEN]` |
| Minimum cluster | **5 symbols**, connected **orthogonally only** (horizontal or vertical; diagonals do not connect) `[SCREEN]` |
| Cluster count band | Per-count table from 5 up to **15+** (11 discrete bands) `[SCREEN]` |
| Multi-cluster rule | "Beim Gewinn mit mehreren Blöcken, werden alle Gewinne dem Gesamtgewinn hinzugerechnet." `[SCREEN]` |
| Highest-win rule | "Es wird lediglich der höchste Gewinn je Gewinnkombination ausbezahlt." `[SCREEN]` |
| Reel mechanic | **Tumble**, continues until no further winning combination results from a tumble — no stated cascade cap `[SCREEN]` |
| Payment timing | "Alle Gewinne werden dem Guthaben des Spielers gutgeschrieben, nachdem alle Drehungen aus einer Hauptdrehung gespielt wurden." `[SCREEN]` |
| RTP base | **96.53%** — "Der theoretische RTP dieses Spiels beträgt 96.53%" `[SCREEN]` |
| RTP with Free Spins Buy | **96.52%** `[SCREEN]` |
| RTP with Super Free Spins Buy | **96.44%** `[SCREEN]` |
| RTP with Ante Bet | **absent in this game** — no ante control exists (see §5) |
| Volatility | **5/5** (five lightning bolts in the `VOLATILITÄT` badge) `[SCREEN]`; repeated on the intro screen `[EXT]` |
| Min bet | **$0.20** (`MINIMALEINSATZ`) `[SCREEN]` |
| Max bet | **$240.00** (`MAXIMALEINSATZ`) `[SCREEN]` |
| Max win | **25 000× total bet**, in base game *and* free spins `[SCREEN]`; the intro marquee prints `GEWINNEN SIE BIS ZUM 25.000 X EINSATZ` `[EXT]` |
| Cap behaviour | "Falls der Gesamtgewinn einer FREE-SPINS-RUNDE 25.000x des Einsatzes erreicht, wird die Runde sofort beendet, der Gewinn wird ausbezahlt und alle verbleibenden Free Spins werden verwirkt." `[SCREEN]` — page 6 repeats it for any round: round ends immediately, win paid up to the cap, all remaining features terminated `[SCREEN]` |
| Speed settings | Normale Geschwindigkeit / Schneller Spin / Turbo-Spin (3 tiers) `[SCREEN]` |
| Extra button | **HYPERPLAY** — named on page 5/7 ("startet das HYPERPLAY-Feature") but never defined on any captured page `[SCREEN]` / `[GAP]` |

**Cross-mode RTP spread: 96.53 − 96.44 = 0.09 pp** `[DERIVED]`. The cheap buy is held within
0.01 pp of base (96.53 vs 96.52); the Super buy is allowed to sit **0.09 pp** below base. Pragmatic
is willing to discount the premium card rather than distort it — a deliberate choice, not sloppiness.

## 2. Symbol set and paytable

**7 paying symbols + 1 scatter. No wild.** No low/high split in the usual sense — it is a single
7-step ladder of candy symbols.

| # | Symbol (as rendered) | Role |
|---|---|---|
| 1 | Pink round lollipop / candy sphere | top pay |
| 2 | Orange heart | pay 2 |
| 3 | Purple jelly bean | pay 3 |
| 4 | Green star | pay 4 |
| 5 | Red gummy bear | pay 5 |
| 6 | Purple gummy bear | pay 6 |
| 7 | Yellow/orange gummy bear | lowest pay |
| S | Gumball-machine rocket, labelled `SCATTER` | trigger only — **pays nothing**, appears on all reels `[SCREEN]` |

### Bet derivation (shown, per the rules)

The paytable screen prints cash, not multiples, and **this game has no scatter pay row** to anchor
against. Four independent anchors fix the capture bet at **$2.00 total bet**:

1. The base-game HUD reads `EINSATZ $2,00` and the bet menu reads `GESAMTEINSATZ $2,00`
   `[EXT: sugar-rush-1000_aufnahme_super-bonuskauf-… @ 00:03]`.
2. The left-rail buy button reads `FREE SPINS KAUFEN $200,00`; the rule states the price is
   **100× Gesamteinsatz** → 200 / 100 = **$2.00** `[SCREEN]` + `[EXT]`.
3. The second buy button reads `SUPER FREE SPINS KAUFEN $1.000,00`; the rule states **500×
   Gesamteinsatz** → 1000 / 500 = **$2.00** `[SCREEN]` + `[EXT]`.
4. Four in-play win readouts match the printed table exactly at that bet: purple bear ×5 → `$0,50`
   `[EXT: …basegame.mov @ 00:25]`, purple bear ×6 → `$0,60` and yellow bear ×6 → `$0,50`
   `[EXT: …super-bonuskauf… @ 00:21]`, yellow bear ×5 → `$0,40`
   `[EXT: …super-bonuskauf… @ 01:10]`.

**Every cash value below is divided by $2.00.** `[DERIVED]`

### Full paytable, ×total bet

| Count | Pink candy | Orange heart | Purple bean | Green star | Red bear | Purple bear | Yellow bear |
|---|---|---|---|---|---|---|---|
| 5  | 1.00 | 0.75 | 0.50 | 0.40 | 0.30 | 0.25 | **0.20** |
| 6  | 1.50 | 1.00 | 0.75 | 0.50 | 0.40 | 0.30 | 0.25 |
| 7  | 1.75 | 1.25 | 1.00 | 0.75 | 0.50 | 0.40 | 0.30 |
| 8  | 2.00 | 1.50 | 1.25 | 1.00 | 0.75 | 0.50 | 0.40 |
| 9  | 2.50 | 2.00 | 1.50 | 1.25 | 1.00 | 0.75 | 0.50 |
| 10 | 5.00 | 4.00 | 3.00 | 2.00 | 1.50 | 1.25 | 1.00 |
| 11 | 7.50 | 6.00 | 4.50 | 3.00 | 2.50 | 2.00 | 1.50 |
| 12 | 15.00 | 12.50 | 10.00 | 5.00 | 3.50 | 3.00 | 2.50 |
| 13 | 35.00 | 30.00 | 20.00 | 10.00 | 8.00 | 6.00 | 5.00 |
| 14 | 70.00 | 60.00 | 40.00 | 20.00 | 15.00 | 12.00 | 10.00 |
| **15+** | **150.00** | 100.00 | 60.00 | 40.00 | 30.00 | 25.00 | 20.00 |

Raw printed cash for the record (÷2 gives the table above) `[SCREEN]`:
pink `2.00 / 3.00 / 3.50 / 4.00 / 5.00 / 10.00 / 15.00 / 30.00 / 70.00 / 140.00 / 300.00` ·
heart `1.50 / 2.00 / 2.50 / 3.00 / 4.00 / 8.00 / 12.00 / 25.00 / 60.00 / 120.00 / 200.00` ·
bean `1.00 / 1.50 / 2.00 / 2.50 / 3.00 / 6.00 / 9.00 / 20.00 / 40.00 / 80.00 / 120.00` ·
star `0.80 / 1.00 / 1.50 / 2.00 / 2.50 / 4.00 / 6.00 / 10.00 / 20.00 / 40.00 / 80.00` ·
red bear `0.60 / 0.80 / 1.00 / 1.50 / 2.00 / 3.00 / 5.00 / 7.00 / 16.00 / 30.00 / 60.00` ·
purple bear `0.50 / 0.60 / 0.80 / 1.00 / 1.50 / 2.50 / 4.00 / 6.00 / 12.00 / 24.00 / 50.00` ·
yellow bear `0.40 / 0.50 / 0.60 / 0.80 / 1.00 / 2.00 / 3.00 / 5.00 / 10.00 / 20.00 / 40.00`.

Scatter: **no pay value printed** — the symbol block on page 1/7 carries only
"Dies ist ein SCATTER-Symbol. SCATTER-Symbol erscheint auf allen Walzen." `[SCREEN]`

**Pay spread, lowest to highest: 0.20× (yellow bear, 5) → 150× (pink, 15+) = 750 : 1.** `[DERIVED]`

Shape notes worth copying:
- The ladder is **flat and cheap at the bottom, then steps hard**. Pink goes
  1.00 → 1.50 → 1.75 → 2.00 → 2.50 across counts 5–9 (a 2.5× rise over 5 steps), then
  2.50 → 5.00 → 7.50 → 15 → 35 → 70 → 150 across 9→15+ (a **60×** rise over 6 steps).
  The knee is at **count 10** — every symbol roughly doubles there.
- Top-to-bottom symbol ratio at the same count is only **5:1** (pink 150 vs yellow 20 at 15+),
  and **5:1** at count 5 (1.00 vs 0.20). The symbol ladder is *narrow*; the **count** ladder is
  what is wide. This is the opposite emphasis from a scatter-pays game.
- Ratio of top pay to average low-band pay is small on purpose: the multiplier spots, not the
  paytable, are meant to produce the tail.

## 3. Mechanics

### 3.1 TUMBLE-FEATURE `[SCREEN]`

> "Das TUMBLE-FEATURE bedeutet, dass Gewinnkombinationen nach jedem Spin ausbezahlt werden und
> alle Gewinnsymbole verschwinden. Die verbleibenden Symbole fallen an den unteren Bildschirmrand
> und die leeren Positionen werden durch neue Symbole von oben aufgefüllt.
> Das Tumble-Feature wird fortgesetzt, bis keine weiteren Gewinnkombinationen infolge eines
> Tumbles mehr erscheinen."

Parameters: gravity is **downward only**, refill from the top, **no stated cascade limit**.
Wins are settled to balance only after the whole main-spin chain has finished.

### 3.2 MULTIPLIKATOR-SPOTS-FEATURE — the mechanic that carries the game `[SCREEN]`

Transcribed in full:

> "Wann immer ein Gewinnsymbol explodiert, markiert es seine Stelle im Raster. Wenn zum zweiten
> Mal ein Symbol auf der gleichen Stelle explodiert, wird der Stelle ein Multiplikator hinzugefügt,
> bei x2 beginnend und jedes Mal verdoppelt, wenn ein weiteres Symbol darauf explodiert, bis hin
> zu x1024. Der Multiplikator wird auf alle Gewinnkombinationen, die darauf gebildet werden,
> angewandt. Wenn mehrere Multiplikatoren Teil derselben Gewinnkombination sind, werden sie
> miteinander addiert.
> Im Basisspiel bleiben alle markierten Stellen mit Multiplikatoren bis zum Ende der
> Tumble-Sequenz und werden entfernt, wenn keine Tumbles mehr stattfinden."

Decomposed:

| Parameter | Value | Tag |
|---|---|---|
| Trigger to **mark** a position | 1st explosion of a winning symbol on that cell | `[SCREEN]` |
| Trigger to **create** a multiplier | 2nd explosion on the same cell → **x2** | `[SCREEN]` |
| Growth per further explosion | **×2** (doubling) | `[SCREEN]` |
| Value ladder | 2, 4, 8, 16, 32, 64, 128, 256, 512, **1024** — 10 steps, pure powers of two | `[DERIVED from SCREEN]` |
| Explosions needed to reach the ceiling | **11** on one cell (1 mark + 10 doublings) | `[DERIVED]` |
| Scope of application | only clusters that **sit on** the marked cell | `[SCREEN]` |
| Combination of several spots in one cluster | **ADDED together**, then that sum multiplies the cluster win | `[SCREEN]` |
| Persistence — **base game** | spots survive the whole tumble sequence, then are **wiped** when tumbling stops | `[SCREEN]` |
| Persistence — **free spins** | spots and their values **stay for the entire round** (see §4) | `[SCREEN]` |

Observed values in play: `x2` `x4` `x8` `x16` `x32` were all on the board simultaneously
`[EXT: …super-bonuskauf… @ 02:01]`. Label colour escalates with tier — gold for x2, orange for x4,
red-orange for x8, red for x16, magenta for x32 `[EXT]`.

**Direct arithmetic confirmation of the additive rule** `[EXT]`: a 6-cell purple-bear cluster and a
6-cell yellow-bear cluster resolved simultaneously, both reading `X12`, while every board cell was
seeded at x2 — 6 cells × x2 = **x12**, exactly additive over the cluster's own footprint
`[EXT: …super-bonuskauf… @ 00:21]`. A separate 5-cell yellow-bear cluster read
`5X 🧸 ZAHLT $0,40 x 22 = $8,80` — base $0.40 × sum-22 = $8.80
`[EXT: …super-bonuskauf… @ 01:10]`.

### 3.3 How the mechanics interact — where the math lives

1. **The multiplier is spatially coupled to the win.** Only the cells the cluster physically covers
   contribute. A 5-cluster can never collect more than 5 spots; a 15-cluster collects up to 15.
   So cluster size raises the pay **and** the multiplier sum simultaneously — the payout is
   **superlinear in cluster size**. This is the single biggest structural difference from
   pay-anywhere + orb designs, where the multiplier is independent of where the win landed.
2. **Spots are created by the same explosions that pay.** Long cascade chains build heat exactly
   where symbols keep clearing, so the board develops **hot zones** rather than uniform value.
   Volatility comes from whether a big cluster later lands on a hot zone.
3. **Doubling is multiplicative per cell but additive across cells.** A single cell can only be
   worth 2^k; the cluster's total is Σ2^k over its footprint. That keeps the distribution
   heavy-tailed without letting a single lucky cell run away.
4. **Base game resets every spin; free spins never reset.** Base-game spots only pay off inside one
   cascade chain, so base-game EV from the feature is bounded by chain length. Free-spins spots
   compound over 10–30 spins — this is where essentially all of the feature RTP sits.
5. **Theoretical ceiling is far above the cap.** 49 cells × x1024 = **x50 176** total multiplier if
   one cluster covered the whole board; combined with the 15+ pink pay of 150× that is ~7.5 M×.
   The **25 000× cap is the real ceiling**, not the mechanic. `[DERIVED]`

## 4. Free spins

| | |
|---|---|
| Trigger | **3, 4, 5, 6 or 7 SCATTER** anywhere on screen `[SCREEN]` |
| Spins awarded | **10 / 12 / 15 / 20 / 30** respectively `[SCREEN]` |
| Retrigger | **3, 4, 5, 6 or 7 SCATTER during the round** → **+10 / +12 / +15 / +20 / +30** additional free spins `[SCREEN]` — the retrigger award is identical to the trigger award, with no reduction |
| Reel set | **"Während des Features sind spezielle Walzen im Spiel."** — a separate free-spins reel set exists `[SCREEN]` |
| Scatter pay | none — scatters award spins only `[SCREEN]` |
| Round-end credit | "Der Gewinn aus Free Spins wird dem Spieler nach Abschluss der Runde gutgeschrieben." `[SCREEN]` |

### The multiplier question — answered explicitly

> "Während der FREE-SPINS-Runde markierte Stellen und deren Multiplikatoren bleiben bis zum Ende
> der Runde an Ort und Stelle und können mit darauffolgenden Tumbles während der restlichen
> Free-Spins-Runden erhöht werden." `[SCREEN]`

**The multiplier ACCUMULATES across the whole free-spins round. It does not reset per spin.**

And the compounding is two-layer, which is the part that is easy to get wrong:

- **Within one cell, growth is MULTIPLICATIVE** — every additional explosion on that cell
  **doubles** its value (x2 → x4 → x8 → … → x1024), and that value carries forward across spins.
- **Across the cells of one winning cluster, the values are ADDITIVE** — the spots the cluster
  covers are summed, and that sum multiplies the cluster's paytable value.

So: *multiplicative accumulation per position, additive aggregation per cluster, persistent for the
entire round.* Base game uses the same rule but wipes the board at the end of every tumble sequence.

There is **no single global round multiplier** anywhere in this game — the state is a 49-cell
integer grid. Any clone must model it that way.

## 5. Bonus buy cards

Two cards, both shown as permanent buttons on the left rail of the base game `[EXT]`, and both
described on page 3/7 `[SCREEN]`.

| Card | Price | Price ×bet | Grants | Stated RTP |
|---|---|---|---|---|
| **FREE SPINS KAUFEN** | `$200,00` `[EXT]` | **100× Gesamteinsatz** `[SCREEN]` | the FREE SPINS feature | **96.52%** `[SCREEN]` |
| **SUPER FREE SPINS KAUFEN** | `$1.000,00` `[EXT]` | **500× Gesamteinsatz** `[SCREEN]` | SUPER FREE SPINS — "In diesem Modus werden bereits **x2 Multiplikatoren zu Beginn auf allen Feldern im Raster** hinzugefügt." `[SCREEN]` | **96.44%** `[SCREEN]` |

Shared rule for both cards:

> "Beim Kauf der FREE SPINS-Runde können im auslösenden Spin zufällig 3, 4, 5, 6 oder 7
> SCATTER-Symbole erscheinen." `[SCREEN]`

So a bought round does **not** guarantee the minimum award — the scatter count is rolled, and the
spin award (10/12/15/20/30) follows from it. In the captured Super buy the roll came up **3
scatters → 10 free spins** `[EXT: …super-bonuskauf… @ 00:13]`, i.e. the worst outcome of the roll
at 500× — real variance is priced into the card itself, not just into the round.

**Super seeding confirmed visually:** at the start of the bought Super round every one of the 49
positions carried a candy-wrapper spot tile, and the two clusters that resolved on the second spin
both read `X12` for 6 cells — 6 × x2 `[EXT: …super-bonuskauf… @ 00:21]`. By the final free spin the
board held a spread of x2 / x4 / x8 / x16 / x32
`[EXT: …super-bonuskauf… @ 02:01]`.

Price ratio Super : standard = **5.0×**, for a card that costs **0.08 pp** of RTP more
(96.52 → 96.44) `[DERIVED]`. The Super card's real product is *starting with the board already
warm* — it removes the first, slowest phase of the mechanic.

**Ante bet: absent in this game.** No ante is mentioned on any of pages 1/7–7/7 `[SCREEN]`, and the
bet menu opened in the recording shows only `GESAMTEINSATZ` with `+` / `−` and no ante toggle
`[EXT: …super-bonuskauf… @ 00:03]`. Both buy buttons therefore remain live at all times — no
mutual exclusion exists because there is nothing to exclude.

## 6. Measured timings `[EXT]`

**Sources and their real frame rates** (containers all claim `r_frame_rate 60/1`; all three are VFR):

| File | Resolution | `avg_frame_rate` | Real fps | Duration |
|---|---|---|---|---|
| `sugar-rush-1000_aufnahme_basegame.mov` | 2194×1242 | 1777600/30963 | **57.410** | 154.81 s |
| `sugar-rush-1000_aufnahme_freispiele-lang.mov` | 2194×1242 | 6843600/118939 | **57.539** | 198.22 s |
| `sugar-rush-1000_aufnahme_super-bonuskauf-freispiele-multiplikator-spots.mov` | 2194×1242 | 4915200/85519 | **57.475** | 142.53 s |

All timings below come from `…basegame.mov` at **57.410 fps**. Sampling step used: **every 2nd
frame = 34.84 ms**. **Resolution limit ≈ 17.4 ms** — nothing finer than that is measurable from
this material, and no number below is reported to finer precision.

### Win counter roll-up — the one measurement that matters most

Window `[EXT: sugar-rush-1000_aufnahme_basegame.mov @ 00:23.5–00:26.0]`, a single 5-symbol
purple-bear cluster paying `$0,50` (0.25× total bet). Displayed `GEWINN` value sampled every
34.84 ms:

```
(marquee "VIEL GLÜCK!")  ×3 samples
0.06 → 0.08 → 0.11 → 0.14 → 0.16 → 0.19 → 0.22 → 0.25 → 0.28 → 0.30 → 0.50 (snap) → hold
```

| | |
|---|---|
| Per-step increment | 0.02, 0.03, 0.03, 0.02, 0.03, 0.03, 0.03, 0.03, 0.02 — **flat ≈ $0.025 / 34.84 ms** |
| Curve | **strictly linear**, no ease-in, no ease-out |
| Termination | **hard snap**, not a decelerating landing: `0.30 → 0.50` in a single ≤34.84 ms step, i.e. the final **40%** of the amount is jumped |
| Linear ramp span `$0.06 → $0.30` | 9 steps = **314 ms** |
| Onset → snap (`$0` → `$0.50`) | ≈ 10.5 steps ≈ **366 ms** (onset falls between two samples; ±17 ms) |
| Roll rate at $2.00 bet | **≈ 0.72 $/s ≈ 0.36× total bet per second** |
| Counter hold after snap | ≥ **1.25 s** to the end of the sampled window, tumbling had already stopped |

This contradicts the usual assumption that slot counters ease out. Pragmatic runs a **flat ramp and
then cuts**. The behaviour is also *rate-based, not duration-based*: at a fixed $/s the roll-up
would be absurdly long for a 100× win, so a larger win almost certainly switches to a different
profile or a tiered banner sequence — **unmeasured, see §10**.

### Marquee ↔ counter share one slot

The bottom-centre field alternates between marquee copy and the `GEWINN` counter — the same pixels
show `VIEL GLÜCK!` before the win resolves and `GEWINN $0,50` after
`[EXT: …basegame.mov @ 00:23.5 vs 00:23.6]`. The win-explainer line
(`5X 🐻 ZAHLT $0,50`) sits on a **second row directly beneath** it `[EXT: …basegame.mov @ 00:25]`.

### Win-tier banner

One tier banner captured: **`SUPERB!`** over a pink pill showing `$70,02`
`[EXT: …super-bonuskauf… @ 01:35]`. At $2.00 total bet that is **35.01× total bet**. Whether 35× is
the threshold or merely a value inside the band is not determinable from one sample, and the other
tier names were not captured — see §10.

### Feature award and feature end beats

| Moment | Screen | Cite |
|---|---|---|
| Free-spins award | `GRATULATION / IHR GEWINN / 10 / FREE SPINS`, footer `An beliebiger Stelle klicken, um fortzufahren` — **modal, waits for a click, no auto-dismiss timer observed** | `[EXT: …super-bonuskauf… @ 00:13]` |
| Free-spins end | `GRATULATION / IHR GEWINN / $15,50 / MIT 10 FREE SPINS`, footer `GEWINN $15,50` + `FREISPIELE ÜBRIG 0` | `[EXT: …freispiele-lang.mov @ 03:14]` |
| Return to base game | left rail flips back from the free-spins counter to the two buy buttons; footer reads `FREISPIELE GENUTZT` | `[EXT: …super-bonuskauf… @ 02:18]` |

`$15,50 / $2.00 = 7.75×` for a natural 10-spin round `[DERIVED]`; the bought Super round returned
`$187,80 / $2.00 = 93.9×` against a 500× price `[EXT: …super-bonuskauf… @ 02:18]` — a single
observation, not a distribution.

## 7. Presentation elements observed `[EXT]`

- **Win highlight**: winning cluster cells get a **white / pale-lavender rounded-rectangle outline**
  drawn per cell, with the cell borders between adjacent members removed so the outline traces the
  cluster silhouette rather than a box per symbol. The win value is printed **inside** the cluster
  as `$0,60 X12` — base cash and multiplier sum shown as two separate tokens, so the player can see
  exactly what the spots contributed `[EXT: …super-bonuskauf… @ 00:21]`.
- **Multiplier spot rendering**: a marked cell swaps its plain background for a **tan candy-wrapper
  tile**. A spot carrying a value prints `xN` in a chunky candy font, **colour-graded by tier**:
  gold x2 → orange x4 → red-orange x8 → red x16 → magenta x32 `[EXT: …super-bonuskauf… @ 02:01]`.
  The tile stays visible *under* the symbol that occupies the cell, so the board's heat map is
  legible at a glance even when full.
- **Tumble win log** (left edge, mid-height): a small stacked list, one row per resolved cluster,
  formatted `<count> <symbol icon> x<multiplier> <cash>` — e.g. `5 🐻 $0,50` in base game
  `[EXT: …basegame.mov @ 00:25]` and a four-row stack during a free-spins cascade
  `[EXT: …super-bonuskauf… @ 01:10]`. This is the running-total equivalent, and it itemises the
  chain instead of just summing it.
- **Win-explainer line** under the counter: `5X 🧸 ZAHLT $0,40 x 22 = $8,80` — the full arithmetic,
  printed `[EXT: …super-bonuskauf… @ 01:10]`.
- **Marquee ticker** in the bottom-centre field, cycling: `STARTEN UND GEWINNEN!` ·
  `MACHEN SIE IHREN EINSATZ!` · `VIEL GLÜCK!` `[EXT: …basegame.mov @ 00:60, 01:40, 01:00]`.
  Intro screen carries `GEWINNEN SIE BIS ZUM 25.000 X EINSATZ` `[EXT: …basegame.mov @ 00:08]`.
- **Left rail, base game**: two stacked buy buttons — `FREE SPINS KAUFEN $200,00` (magenta) and
  `FREE Super SPINS KAUFEN $1.000,00` (cyan) `[EXT: …basegame.mov @ 00:25]`.
- **Left rail, during a bought round**: replaced by two `BONUS AKTIV` badges in the same two button
  slots at hand-off `[EXT: …super-bonuskauf… @ 00:06]`, then by the free-spins counter panel
  `VERBLEIBENDE FREE SPINS` over a large numeral, with a `Super` banner cap in Super mode
  `[EXT: …super-bonuskauf… @ 00:18]`. In a natural (non-Super) round the same panel appears without
  the `Super` cap `[EXT: …freispiele-lang.mov @ 01:40]`.
- **Background swap by mode**: base game plays on a **blue sky** candyland; free spins swap to a
  **pink/magenta** sky with a matching pink cabinet frame `[EXT]`. Super free spins use the same
  pink treatment plus the `Super` badge — mode is readable from a thumbnail.
- **Big-win banner**: `SUPERB!` in candy lettering above a pink pill with the amount, over a
  radial burst with **falling gold coins** `[EXT: …super-bonuskauf… @ 01:35]`.
- **Intro screen**: title lockup `Sugar Rush 1000`, a populated 7×7 board with several `SCATTER`
  symbols, a gumball-rocket scatter render to the right, the `VOLATILITÄT` 5-bolt badge, the
  `25.000 X EINSATZ` line, and a `NICHT MEHR ANZEIGEN` checkbox `[EXT: …basegame.mov @ 00:08]`.
- **HUD layout**: bottom-left `☰` and `i` buttons, then `GUTHABEN` / `EINSATZ` stacked as
  label-value pairs; bottom-centre marquee/counter; bottom-right circular spin button with `−` /
  `+` bet steppers flanking it and an `AUTOPLAY` pill beneath. `PRAGMATIC PLAY` wordmark bottom-left
  corner `[EXT]`.
- **Buy confirmation dialog**: a candy-framed card reading `KAUFEN / SUPER / FREE SPINS` with the
  price `$1.000,00` between a red `X` and a green `✓` — two-button confirm, price restated
  `[EXT: …super-bonuskauf… @ 00:01]`.

## 8. What to copy

1. **Position-bound multipliers instead of symbol-bound multipliers.** The whole design follows from
   this. State is a 49-cell integer grid, not a scalar. It gives you a *visible, readable* tension
   map the player can track between spins — something an orb game structurally cannot do.
2. **Doubling per cell, summing per cluster, ceiling x1024.** Ten power-of-two steps. Cheap to
   certify, trivially explainable, and heavy-tailed without any bespoke distribution.
3. **The spatial coupling.** Multiplier applies only to the cells the cluster covers. This makes
   payout superlinear in cluster size and is the reason a 15+ cluster is worth chasing beyond its
   paytable value. Do not decouple it "for simplicity" — you delete the game.
4. **Two persistence regimes on the same mechanic.** Base game wipes at the end of the cascade
   chain; free spins never wipe. One rule, two RTP pools, no second mechanic to build or tune.
5. **The 11-band count table (5 … 15+) with a hard knee at count 10.** Every symbol roughly doubles
   at 10. Below 10 the game barely pays; above 10 it accelerates. Cheap tension, one parameter.
6. **A narrow symbol ladder (5:1 top-to-bottom) with a wide count ladder (150:1 within the top
   symbol).** Total spread **750:1**. Contrast with a scatter-pays game where the symbol ladder
   carries the spread.
7. **Two buy cards at 100× and 500× with a 5× price ratio and only 0.08 pp of RTP between them.**
   The premium card sells *board state*, not a better multiplier table. That is a reskinnable
   pattern: the expensive card should pre-load the persistent mechanic, not inflate a number.
8. **Bought rounds roll their scatter count (3–7 → 10/12/15/20/30).** Variance is inside the card.
   It keeps the buy honest and gives the buy screen its own moment of suspense.
9. **Retrigger equals trigger** (+10/12/15/20/30, no reduction). Simpler than a fixed +5 and much
   more generous-feeling.
10. **The itemised tumble win log on the left edge** — per-cluster rows of `count · symbol ·
    ×multiplier · cash`, plus a `ZAHLT $0,40 x 22 = $8,80` explainer under the counter. The player
    is shown the arithmetic. Almost nobody does this and it is the cheapest comprehension win here.
11. **Roll-up: flat linear ramp at ≈0.36× bet per second, then a hard snap covering the last ~40%.**
    No easing. Copy the snap — it is what makes a small win feel finished instead of trailing off.
12. **Mode readability**: blue sky = base, pink sky = free spins, pink + `Super` badge = super.
    Colour-graded multiplier labels by tier. Both are free and both do real work.

## 9. BUILD PARAMETERS

```json
{
  "game": "Sugar Rush 1000",
  "studio": "Pragmatic Play",
  "grid": { "reels": 7, "rows": 7, "positions": 49 },
  "payModel": "cluster-pays",
  "clusterAdjacency": "orthogonal",
  "minClusterSize": 5,
  "payCountBands": [5,6,7,8,9,10,11,12,13,14,"15+"],
  "tumble": { "enabled": true, "maxCascades": null, "refill": "top-down", "creditTiming": "after full main-spin chain" },
  "rtp": { "base": 0.9653, "buyFreeSpins": 0.9652, "buySuperFreeSpins": 0.9644, "spreadPp": 0.09 },
  "volatility": "5/5",
  "betLimits": { "minTotal": 0.20, "maxTotal": 240.00 },
  "captureBetTotal": 2.00,
  "paytableXBet": {
    "candyPink":   { "5": 1.00, "6": 1.50, "7": 1.75, "8": 2.00, "9": 2.50, "10": 5.00, "11": 7.50, "12": 15.00, "13": 35.00, "14": 70.00, "15+": 150.00 },
    "heartOrange": { "5": 0.75, "6": 1.00, "7": 1.25, "8": 1.50, "9": 2.00, "10": 4.00, "11": 6.00, "12": 12.50, "13": 30.00, "14": 60.00, "15+": 100.00 },
    "beanPurple":  { "5": 0.50, "6": 0.75, "7": 1.00, "8": 1.25, "9": 1.50, "10": 3.00, "11": 4.50, "12": 10.00, "13": 20.00, "14": 40.00, "15+": 60.00 },
    "starGreen":   { "5": 0.40, "6": 0.50, "7": 0.75, "8": 1.00, "9": 1.25, "10": 2.00, "11": 3.00, "12": 5.00,  "13": 10.00, "14": 20.00, "15+": 40.00 },
    "bearRed":     { "5": 0.30, "6": 0.40, "7": 0.50, "8": 0.75, "9": 1.00, "10": 1.50, "11": 2.50, "12": 3.50,  "13": 8.00,  "14": 15.00, "15+": 30.00 },
    "bearPurple":  { "5": 0.25, "6": 0.30, "7": 0.40, "8": 0.50, "9": 0.75, "10": 1.25, "11": 2.00, "12": 3.00,  "13": 6.00,  "14": 12.00, "15+": 25.00 },
    "bearYellow":  { "5": 0.20, "6": 0.25, "7": 0.30, "8": 0.40, "9": 0.50, "10": 1.00, "11": 1.50, "12": 2.50,  "13": 5.00,  "14": 10.00, "15+": 20.00 }
  },
  "paySpreadRatio": 750,
  "paySpreadSymbolLadderRatio": 5,
  "scatter": { "pays": false, "presentOn": "all reels", "role": "free-spins trigger only" },
  "wild": null,
  "multiplierSpots": {
    "boundTo": "grid position",
    "stateModel": "49-cell integer grid",
    "markOnExplosion": 1,
    "firstMultiplierOnExplosion": 2,
    "startValue": 2,
    "growth": "double",
    "valueLadder": [2,4,8,16,32,64,128,256,512,1024],
    "maxValue": 1024,
    "explosionsToMax": 11,
    "appliesTo": "only clusters covering the marked cell",
    "combinationWithinCluster": "additive sum of covered spots, multiplying the cluster pay",
    "growthWithinCell": "multiplicative (x2 per explosion)",
    "persistenceBase": "until the tumble sequence ends, then wiped",
    "persistenceFreeSpins": "entire round, values carry across spins and keep growing",
    "globalRoundMultiplier": false,
    "theoreticalMaxClusterMultiplier": 50176
  },
  "freeSpins": {
    "triggerScatters": [3,4,5,6,7],
    "spinsAwarded":    [10,12,15,20,30],
    "retriggerScatters": [3,4,5,6,7],
    "retriggerSpins":    [10,12,15,20,30],
    "specialReelSet": true,
    "multiplierAccumulates": true,
    "multiplierResetsPerSpin": false,
    "creditTiming": "end of round"
  },
  "anteBet": null,
  "buy": [
    { "name": "FREE SPINS KAUFEN",       "priceXBet": 100, "grants": "free spins feature",                                   "scatterRoll": [3,4,5,6,7], "statedRtp": 0.9652 },
    { "name": "SUPER FREE SPINS KAUFEN", "priceXBet": 500, "grants": "free spins with x2 pre-seeded on ALL 49 grid positions","scatterRoll": [3,4,5,6,7], "statedRtp": 0.9644 }
  ],
  "buyDisabledWithAnte": null,
  "maxWinX": 25000,
  "capBehaviour": "round ends immediately, win paid up to cap, all remaining free spins forfeited",
  "timingsMs": {
    "counterRollUpSmallWin": 366,
    "counterRollUpCurve": "strictly linear ramp, then a hard snap covering the final ~40% of the amount in one <=35 ms step",
    "counterRollUpMeasuredSpan": { "fromCash": 0.06, "toCash": 0.30, "ms": 314, "atTotalBet": 2.00 },
    "counterRollUpRateXBetPerSecond": 0.36,
    "counterHoldAfterSnapMin": 1250,
    "frameStepUsedMs": 34.84,
    "sourceAvgFps": 57.410,
    "resolutionLimitMs": 17.4
  },
  "winTiers": [ { "name": "SUPERB!", "observedAtXBet": 35.01 } ],
  "presentation": {
    "winHighlight": "white/pale-lavender rounded outline tracing the cluster silhouette, value printed inside as '<cash> X<multiplierSum>'",
    "multiplierSpotTile": "tan candy-wrapper cell background, xN label colour-graded by tier (gold x2, orange x4, red-orange x8, red x16, magenta x32)",
    "tumbleWinLog": "left edge, one row per resolved cluster: count / symbol icon / xMultiplier / cash",
    "winExplainerLine": "'5X <symbol> ZAHLT $0,40 x 22 = $8,80' under the counter",
    "marqueeTicker": ["STARTEN UND GEWINNEN!", "MACHEN SIE IHREN EINSATZ!", "VIEL GLUECK!"],
    "marqueeSharesSlotWithCounter": true,
    "modeBackground": { "base": "blue sky", "freeSpins": "pink sky", "superFreeSpins": "pink sky + Super badge" },
    "freeSpinsCounterPanel": "left rail, 'VERBLEIBENDE FREE SPINS' over a large numeral, 'Super' cap in super mode",
    "buyButtons": "two permanent left-rail buttons in base game, replaced by 'BONUS AKTIV' badges at hand-off",
    "buyConfirmDialog": "candy card, price restated, red X / green check",
    "featureAwardScreen": "GRATULATION / IHR GEWINN / <n> / FREE SPINS, click-to-continue modal",
    "featureEndScreen": "GRATULATION / IHR GEWINN / <cash> / MIT <n> FREE SPINS",
    "introScreen": "title lockup + populated 7x7 board with scatters + 5-bolt volatility badge + 25.000x line + NICHT MEHR ANZEIGEN checkbox",
    "speedSettings": ["normal", "schneller Spin", "Turbo-Spin"],
    "hyperplayButton": true
  }
}
```

## 10. GAPS

- **Win-tier ladder.** Only `SUPERB!` was captured, at 35.01× total bet. The other band names and
  all thresholds are unknown. *Settled by:* a recording containing several wins spanning roughly
  5×–500× total bet, reading the banner text at each — or the free-spins end screen of a large
  round, where the tiers play in sequence.
- **Roll-up profile for large wins.** The measured rate (0.36× bet/s) cannot be the profile for a
  100× win. *Settled by:* the same multi-magnitude recording, sampling the counter at full rate
  during a 3-figure-× win.
- **Tumble cycle duration** (explosion → clear → drop → re-evaluate). The one full-rate window in
  this pass was spent on the counter, and the captured sequence had a single cluster with no second
  tumble. *Settled by:* a 2–3 s full-rate window over a multi-tumble chain, cropped to the grid.
- **HYPERPLAY.** Named on page 5/7 as a button that "startet das HYPERPLAY-Feature" and never
  explained. Not present on pages 1–7 and never activated in any of the three recordings.
  *Settled by:* pressing it in the client, or a rules build that documents it.
- **Free-spins special reel set composition.** Only its existence is stated. *Settled by:* nothing
  in the shipped screens — this is a math-report item, not a rules-screen item.
- **Natural trigger frequency (1-in-N)** for 3/4/5/6/7 scatters. Not published.
- **Base-vs-feature RTP split**, and how much of base RTP the base-game (per-sequence) multiplier
  spots contribute. Not published.
- **Whether the Super seed of x2 counts as the "mark + first multiplier"** — i.e. whether the first
  explosion on a Super-seeded cell takes it to x4 or merely re-marks it. Observation is consistent
  with straight doubling (x2 → x4) but was not isolated to a single cell across two spins.
  *Settled by:* a full-rate window on one identified cell across consecutive Super free spins.
- **Spot behaviour on a retrigger** — whether the existing grid survives the retrigger award screen.
  The rules say spots persist "bis zum Ende der Runde", which implies yes, but no retrigger occurred
  in the captured footage. *Settled by:* a recording of a retrigger inside a free-spins round.
- **Whether multiplier spots can be created in the base game by the very first explosion of a
  spin** (they must be, per the rule) and how often a base-game chain runs long enough to reach a
  second explosion on the same cell. Frequency is unpublished.
