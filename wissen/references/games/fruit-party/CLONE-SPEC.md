# Fruit Party — Pragmatic Play — clone spec

Source: in-game rules screens (German client), `SLOT REF CORPUS/pragmatic-08-08/fruit party/`,
**pages 2–7 of 7** captured 2026-08-08 — **page 1/7 (symbols & paytable) was not captured** — plus
two screen recordings. Tags: `[SCREEN]` read directly off a rules page, `[EXT]` measured from
video, `[DERIVED]` computed here, `[GAP]` not present in any captured asset.

**Bet anchor.** The buy plaque visible behind every rules overlay reads `KAUFEN FREE SPINS $200`,
and page 3/7 states the buy costs **100× the current total bet**. 200 / 100 = **total bet $2.00**
for the whole capture. The HUD confirms it independently: `EINSATZ $2,00` on every gameplay frame
`[EXT]`. Every cash value below converts at that rate. `[DERIVED]`

**Why this game matters:** it is the *opposite* multiplier architecture to the Gates school. The
multiplier here is **per-block, multiplicative, and does not persist** — a 2^n product capped at
256×. All of the tail comes from stacking small multipliers inside one tumble block, not from a
global counter that survives the round.

---

## 1. Identity

| | |
|---|---|
| Studio | Pragmatic Play `[SCREEN]` (`PRAGMATIC PLAY` wordmark bottom-left of the HUD `[EXT]`) |
| Grid | **7×7 = 49 positions** `[EXT: fruit-party_aufnahme_intro-basegame.mp4 @ 00:13]` — page 1/7 would state it `[GAP]` |
| Pay model | **Cluster / "Gewinnblock"** — same-symbol blocks of adjacent cells. Rules call a win a *Block* throughout `[SCREEN]`; the client highlights each winning block as a connected group of cells `[EXT: intro-basegame @ 01:21]` |
| Minimum block size | **5** — smallest block seen paying is `5x` `[EXT: bonuskauf-freispiele-sensational-win.mp4 @ 00:02]`. Printed minimum would be on page 1/7 `[GAP]` |
| Adjacency rule (orthogonal only vs incl. diagonal) | `[GAP]` |
| Reel mechanic | **TUMBLE-FEATURE**, unlimited: "Das Tumble-Feature wird fortgesetzt, bis keine weiteren Gewinnkombinationen infolge eines Tumbles mehr erscheinen." `[SCREEN]` |
| Win crediting | "Alle Gewinne werden dem Spielerguthaben gutgeschrieben, sobald alle Tumbles aus einem Basisspin gespielt wurden." `[SCREEN]` |
| RTP | **96.47%** — "Die theoretische RTP dieses Spiels liegt bei 96,47 %" `[SCREEN]` |
| RTP with buy | not printed separately `[GAP]` |
| RTP with ante | no ante bet exists on any captured screen `[SCREEN — absent in this game]` |
| **Cross-mode RTP spread** | **not stateable — only one RTP is published** `[GAP]`. Contrast with games that print base/ante/buy separately; Fruit Party's rules pages carry a single figure. |
| Volatility | **5/5** — `VOLATILITÄT ⚡⚡⚡⚡⚡` badge, plus "Spiele mit hoher Volatilität zahlen durchschnittlich nicht so häufig aus, die Chance auf große Gewinne in einer kurzen Zeitspanne ist jedoch größer" `[SCREEN]` |
| Min bet | **$0.20** (`MINIMALEINSATZ: $0,20`) `[SCREEN]` |
| Max bet | **$240.00** (`MAXIMALEINSATZ: $240,00`) `[SCREEN]` |
| Bet multiplier value | a bet multiplier exists ("Das Wettmenü zeigt den im Spiel verfügbaren Einsatzmultiplikator" `[SCREEN]`) but its value is never printed `[GAP]` |
| Max win | **5,000× total bet** `[SCREEN]` |
| Cap behaviour | "Der maximale Gewinnbetrag ist sowohl im Basisspiel als auch in den Free Spins auf 5.000x des Einsatzes begrenzt. Falls der Gesamtgewinn einer FREE-SPINS-RUNDE 5.000x des Einsatzes erreicht, wird die Runde sofort beendet, der Gewinn wird ausbezahlt und alle verbleibenden Free Spins werden verwirkt." `[SCREEN]` Page 6/7 restates it for any round: "…wird die Runde umgehend beendet, der Gewinn bis zur Deckelung ausbezahlt und alle verbleibenden Features beendet." `[SCREEN]` |

Additional printed win rules, page 4/7 `[SCREEN]`:
- "Es wird lediglich der höchste Gewinn je Gewinnkombination ausbezahlt."
- "Beim Gewinn mit mehreren Blöcken, werden alle Gewinne dem Gesamtgewinn hinzugerechnet."
- "Freispiel- und Bonusgewinne werden zur Gewinnlinie aufaddiert."
- "Alle Gewinne werden mit dem Basiseinsatz multipliziert."
- "Alle Wertangaben erfolgen in tatsächlichen Münzgewinnen."
- "Der Gewinn aus Free Spins wird dem Spieler nach Abschluss der Runde gutgeschrieben."
- "Der Gesamtgewinn aus Free Spins im Verlauf umfasst den ganzen Gewinn des Zyklus."
- "Bei Fehlfunktionen verfallen etwaige Auszahlungen und Spiele."
- Keyboard: "LEERZEICHEN und ENTER auf der Tastatur können zum Beginn und Anhalten der Runden genutzt werden." Turbo prompt in-game: `FÜR TURBODREHUNG LEERTASTE DRÜCKEN` `[EXT]`

---

## 2. Symbol set and paytable

**Page 1/7 (`symbole-auszahlungen`) was not captured, so there is no printed paytable.** What
follows is reconstructed from the client's on-screen win list — the left-hand stack of purple
pills that reads `<count>x <symbol> $<cash>`, with an optional `x<mult>` tag when the block carried
multipliers. Every reading below is at total bet **$2.00**, so `x-bet = cash / 2`.

### Symbol roster `[EXT]`

8 symbols on the reels, all identified from board frames:

| # | Symbol | Role |
|---|---|---|
| 1 | Red strawberry | high (highest observed pay) |
| 2 | Orange | high |
| 3 | Green apple | mid — **no pay observed** `[GAP]` |
| 4 | Blue grape cluster | mid |
| 5 | Magenta plum | low-mid |
| 6 | Red heart | low |
| 7 | Yellow/gold star | low |
| 8 | **Gold candy — SCATTER** | trigger only; renders oversized (spills past its cell) on landing `[EXT: bonuskauf @ 00:06]` |

The scatter does **not** appear in any win-list entry and no scatter pay is printed on pages 2–7,
so scatter is very likely trigger-only with **no cash pay** — but that is not confirmed `[GAP]`.

### Observed paytable, converted to × total bet

| Symbol | 5 | 6 | 7 | 9 |
|---|---|---|---|---|
| Strawberry | **1.00×** ($2.00) | **1.50×** ($3.00) | — | — |
| Orange | **0.75×** ($1.50) | **1.00×** ($2.00) | — | — |
| Grapes | **0.40×** ($0.80) | — | **0.75×** ($1.50) | — |
| Plum | **0.30×** ($0.60) | **0.40×** ($0.80) | **0.50×** ($1.00) | **1.00×** ($2.00) |
| Heart | — | **0.25×** ($0.50) | — | — |
| Star | **0.25×** ($0.50) | — | — | — |
| Apple | `[GAP]` | `[GAP]` | `[GAP]` | `[GAP]` |

Raw readings, so the conversion is auditable `[EXT]`:

```
5x grapes      $0,80            [bonuskauf @ 00:02]
9x plum        $2,00            [bonuskauf @ 00:02]
7x grapes      $1,50            [bonuskauf @ 00:02] and [intro-basegame @ 01:22]
5x orange x16  $24,00 → base $1,50   [bonuskauf @ 00:02] and [intro-basegame @ 01:22]
6x heart       $0,50            [bonuskauf @ 00:02] and [intro-basegame @ 01:22]
5x strawberry x4 $8,00 → base $2,00  [intro-basegame @ 01:22]
7x plum        $1,00            [intro-basegame @ 01:22]
5x star        $0,50            [intro-basegame @ 00:43]
6x strawberry  $3,00            [intro-basegame @ 00:43]
6x plum        $0,80            [intro-basegame @ 00:43]
6x orange      $2,00            [bonuskauf @ 00:20]
5x plum        $0,60            [intro-basegame @ 01:08]
```

Two independent frames agree on every repeated entry, and the `x16` / `x4` tags divide out to
clean base values — the conversion is self-consistent.

**Structural facts that fall out of this `[DERIVED]`:**

- The table is **per-count, not banded**. Plum pays 0.30× / 0.40× / 0.50× at 5 / 6 / 7 — three
  different values for three consecutive counts. This is the opposite design choice to the
  three-band tables Pragmatic uses in its scatter-pays games, and it is much more expensive to
  tune. Top band is presumably a `15+`-style catch-all `[GAP]`.
- **Observed pay spread is only 6 : 1** (0.25× star@5 → 1.50× strawberry@6). Even allowing for
  unobserved high counts this is a *flat* paytable by modern standards.
- The reason it can be flat: the tail is bought with the **×256 multiplier cap**, not with the
  paytable. `5000× max win ÷ 256× max block multiplier ≈ 19.5×`, which is the ceiling any single
  block can need — so the top paytable entry is plausibly around **20× bet** and never higher.
  This is an inference from the two published caps, **not a reading** `[DERIVED]`.
- 5 counts observed span 0.25×–1.00× = a 4:1 spread at minimum block size. A 7×7 grid with a
  minimum of 5 means small wins are constant, which is exactly what the recordings show:
  base-game spins land $0.50–$3.00 wins repeatedly.

---

## 3. Mechanics

### 3.1 TUMBLE-FEATURE `[SCREEN, page 2/7]`

> "Das TUMBLE-FEATURE bedeutet, dass Gewinnkombinationen nach jedem Spin ausbezahlt werden und
> alle Gewinnsymbole verschwinden. Die verbleibenden Symbole fallen an den unteren Bildschirmrand
> und die leeren Positionen werden durch neue Symbole von oben aufgefüllt.
>
> Das Tumble-Feature wird fortgesetzt, bis keine weiteren Gewinnkombinationen infolge eines
> Tumbles mehr erscheinen.
> Alle Gewinne werden dem Spielerguthaben gutgeschrieben, sobald alle Tumbles aus einem Basisspin
> gespielt wurden."

Parameters: unlimited cascades, gravity-fall refill from the top, credit at end of the whole
chain. No cascade counter, no per-cascade escalation. `[SCREEN]`

### 3.2 ZUFÄLLIGER-MULTIPLIKATOR-FEATURE — base game `[SCREEN, page 2/7]`

> "Im Basisspiel hat jedes Symbol, welches Bestandteil eines Gewinnblocks ist, eine zufällige
> Chance, einen **2x-Multiplikator** zu haben. Der Gesamtgewinn dieses Blocks wird mit dem
> **Produkt aller Multiplikatoren** multipliziert, die Bestandteil der Kombination sind, bis zu
> **max. 256x**."

This is the whole game in one paragraph. Read it carefully:

- The multiplier is attached to **individual symbols**, and only to symbols that are **part of a
  winning block**. A 2x on a non-winning symbol does nothing.
- Base game value set: **{2}** only — one value, one step.
- Combination: **product**, not sum. n multiplier symbols in one block ⇒ **2^n**.
- Cap **256× = 2^8**, so **at most 8 multiplier symbols count per block**. `[DERIVED]`
- Scope: **per block, per tumble step**. Nothing carries to the next tumble or the next spin.

Observed in play: a block resolved at `$1,50` then `$1,50 X16` = `$24,00`, i.e. four 2x symbols
in one block `[EXT: intro-basegame @ 01:21]`. Another at `$0,60 X2` `[EXT: bonuskauf @ 00:28]`,
and `$2,00 X4` `[EXT: intro-basegame @ 01:20]`.

### 3.3 How the two mechanics interact — this is where the math lives

The multiplier is **re-rolled from scratch on every tumble step**, and the tumble chain is
unbounded. So the round's distribution is a random-length chain of i.i.d. draws of
`blockPay × 2^n`, summed. Consequences a clone build has to respect:

1. **The tail is `2^n`, and `n` is the only thing that matters.** Doubling the per-symbol
   multiplier chance moves RTP far more than any paytable edit, because the payoff in `n` is
   exponential while the cost is linear.
2. **Big blocks are doubly rewarded.** A block of 12 has both a bigger base pay *and* more
   symbols eligible to carry a 2x — so cluster-size distribution and multiplier chance multiply
   each other. This is the single most sensitive pair of levers in the model.
3. **Nothing persists.** No round-level counter, no ratchet, no memory between spins. Every spin
   is independent given the reel set. That makes the game far easier to certify than an
   accumulating-multiplier design, and far easier to simulate.
4. **The 256× cap is a hard truncation on the exponential**, at `n = 8`. It is the mechanism that
   keeps a 7×7 board with unbounded cascades inside a 5,000× max win.

### 3.4 HYPERPLAY

Page 5/7 lists a HUD button: "⏩ - startet das HYPERPLAY-Feature." `[SCREEN]` **No captured page
explains what HYPERPLAY does, what it costs, or whether it changes RTP.** `[GAP]` It is not the
buy — the buy has its own plaque and its own page-3 paragraph.

---

## 4. Free spins

| | |
|---|---|
| Trigger | **3 or more SCATTER** — "3 oder mehr SCATTER-Symbole lösen das FREE-SPINS-FEATURE aus." `[SCREEN]` |
| Spins awarded | **10, flat** — "Die Runde beginnt mit 10 Free Spins." Not scaled by trigger count. `[SCREEN]` |
| Retrigger | **3+ scatters during the round**, scaled by count `[SCREEN]` |
| Reel set | **"Während des Features sind spezielle Walzen im Spiel."** — separate free-spins reel set, explicitly stated `[SCREEN]` |
| Round cap | 5,000× ends the round immediately, remaining spins forfeited `[SCREEN]` |

Retrigger table, transcribed verbatim `[SCREEN, page 3/7]`:

```
7 SCATTER – +14 Free Spins
6 SCATTER – +13 Free Spins
5 SCATTER – +12 Free Spins
4 SCATTER – +11 Free Spins
3 SCATTER – +10 Free Spins
```

Note the shape: the **initial** award is flat 10 no matter how many scatters triggered it, but
**retriggers** pay 10–14 by count. A retrigger is therefore worth *more* than the original
trigger. That is unusual and worth copying — it makes the mid-round scatter land feel like an
upgrade rather than a repeat.

### The multiplier in free spins — the decision-relevant line

> "Bei Free Spins hat jedes Symbol, welches Bestandteil eines Gewinnblocks ist, eine zufällige
> Chance, einen **2x- oder 4x-Multiplikator** zu haben. Der Gesamtgewinn dieses Blocks wird mit
> dem **Produkt aller Multiplikatoren** multipliziert, die Bestandteil der Kombination sind, bis
> zu **max. 256x**. Die Chance auf Symbol-Multiplikatoren ist **höher während der
> FREE-SPINS-RUNDE**." `[SCREEN]`

**ANSWER — explicitly: the multiplier RESETS every block. It does NOT accumulate across the
round, does not accumulate across spins, and does not even carry between tumble steps of the same
spin. Multipliers combine MULTIPLICATIVELY (product) with each other, and the product multiplies
that one block's win. Cap 256×.** `[SCREEN]`

Three things change in free spins and nothing else:
1. Value set widens from **{2}** to **{2, 4}**.
2. The **chance** of a symbol carrying a multiplier goes **up** (amount unquantified `[GAP]`).
3. A **special reel set** is in play.

The 256× cap binds differently in the two modes: base needs 8 symbols (2^8), free spins needs
only 4 all-4x symbols (4^4). So free spins is not just "more often" — it reaches the cap with
half as many multiplier hits.

Observed round `[EXT: bonuskauf-freispiele-sensational-win.mp4]`: bought round, 3 scatters
delivered, 10 free spins, cumulative `GEWINN` $0.80 → $2.80 → $5.20 → $7.20 → $407.20 → $667.40 →
$674.60 at `FREISPIELE ÜBRIG 0`. Round total **$674.60 = 337.3× total bet** on a 100× buy.

---

## 5. Bonus buy cards and ante

### Buy — a single card

| | |
|---|---|
| Name | `FREE SPINS KAUFEN` / plaque reads `KAUFEN FREE SPINS` `[SCREEN]` `[EXT]` |
| Price | **100× total bet** `[SCREEN]` — shown as `$200` at $2.00 bet `[EXT]` |
| Grants | the free-spins round **with 10 free spins at the start**, triggered immediately from the base game `[SCREEN]` |
| Stated RTP for the buy | **not printed** `[GAP]` |
| Cards | **exactly one.** No tiered buy menu exists — the confirm dialog is a single price with ✓ / ✗ `[EXT: bonuskauf @ 00:02]` |

Verbatim `[SCREEN, page 3/7]`:
> "Die FREE-SPINS-RUNDE mit 10 Free Spins zu Beginn kann umgehend über das Basisspiel ausgelöst
> werden, indem sie für den 100x aktuellen Gesamteinsatz gekauft werden."

Observed: the bought round delivered **3 scatters** on the triggering board — the minimum trigger
`[EXT: bonuskauf @ 00:06]`. So the buy is a plain "force minimum trigger" buy, with no scatter-count
upgrade.

### Ante bet

**Absent in this game.** No ante, no bet-multiplier toggle, and no "double the chance" language on
any of pages 2–7 `[SCREEN — absent]`. The buy is therefore never disabled.

The only unexplained mode switch is **HYPERPLAY** (§3.4) `[GAP]`.

---

## 6. Measured timings `[EXT]`

**Both files are 1280×714, CFR.** `r_frame_rate = avg_frame_rate = 20/1`; `nb_frames / duration`
= 2148 / 107.476 = **19.99 fps** and 2123 / 106.291 = **19.97 fps**. These recordings are **not**
the 57.6-fps VFR class — they are honest 20 fps.

**Resolution limit = 50 ms.** One frame is 50.0 ms. Nothing below 50 ms is measurable from these
files, and every number below is ±50 ms. Frame step used in the full-rate windows: 1 frame = 50 ms
(tumble/trigger) and 2 frames = 100 ms (roll-up).

| File | Duration | Content |
|---|---|---|
| `fruit-party_aufnahme_intro-basegame.mp4` | 107.476 s | intro splash → base game with tumbles and a `NICE!` |
| `fruit-party_aufnahme_bonuskauf-freispiele-sensational-win.mp4` | 106.291 s | buy dialog → trigger → 10 free spins → `SENSATIONAL!` |

### 6.1 Big-win banner counter — the headline measurement

Window `45.000–47.350 s`, sampled every 2 frames (100 ms), reading the pink pill inside the
`SENSATIONAL!` banner `[EXT: bonuskauf-freispiele-sensational-win.mp4 @ 00:45]`:

```
36.48  37.47  38.49  39.48  40.49  41.50  42.49  43.31
44.48  45.49  46.32  47.47  48.49  49.47  50.49  51.47
52.49  53.49  54.49  55.49  56.48  57.50  58.47  59.48
```

Second window `52.000–54.350 s` `[EXT: bonuskauf @ 00:52]`:

```
106.49 107.50 108.49 109.49 110.48 111.49 112.48 113.49
114.32 115.49 116.48 117.49 118.50 119.48 120.47 121.47
122.48 123.49 124.49 125.49 126.49 127.47 128.48 129.48
```

| | |
|---|---|
| Increment | **exactly $1.00 per 100 ms** |
| Rate | **$10.00 / s** = **5.00 × total bet per second** at $2.00 bet |
| Curve | **dead linear.** No ease-in, no ease-out, no acceleration. $36.48 @ 45.0 s → $106.49 @ 52.0 s is $70.01 over 7.000 s = $10.001/s. |
| Sustained | at least **9.3 s** of continuous linear roll |
| Termination | the roll did **not** finish naturally — the board is back in play at 58 s with the round total already posted, and the mouse cursor moves during the window. The counter is **skippable by click**. `[EXT: bonuskauf @ 00:58]` |

This is a **rate-based** roll-up, not a duration-based one. A 5,000× win would take 1,000 s at
this rate; the design assumes the player clicks through. Copy the *rate*, not a duration.

### 6.2 Main `GEWINN` field counter — a different, much faster roll

Window `81.600–81.950 s`, every frame (50 ms) `[EXT: intro-basegame @ 01:21]`:

```
11.50 (held) → 13.04 → 15.14 → 16.56 → 19.43 → 21.57 → 23.67 → 25.90 → 27.96  → (30.10 final)
```

| | |
|---|---|
| Increment per 50 ms | 1.54, 2.10, 1.42, 2.87, 2.14, 2.10, 2.23, 2.06 |
| Rate | **≈ $42 / s ≈ 21 × total bet per second** |
| Span | $11.50 → $30.10 in **≈ 450 ms** |
| Curve | linear-ish with visible jitter; no easing detected at 50 ms resolution |

**Two different roll speeds coexist in one game:** the in-HUD running total runs ~4× faster than
the celebration banner. That split is worth copying directly — the HUD keeps up with play, the
banner is deliberately slow theatre.

### 6.3 Tumble cycle

Window `80.000–80.500 s`, every frame `[EXT: intro-basegame @ 01:20]`:

| t (s) | state |
|---|---|
| 80.000 | winning strawberry block mid-burst, red particle spray, block label `$2,00 X4` on screen |
| 80.100 | those cells fully cleared (empty white cells) |
| 80.200 | gap columns visible, symbols falling from above |
| 80.400 | top rows still filling |
| 80.450–80.500 | **board full again** |

**Removal + refill = 450–500 ms per tumble step** (±50 ms). The block value label persists through
the whole cycle and beyond.

### 6.4 Free-spins trigger beat

Window `5.600–7.550 s`, every frame `[EXT: bonuskauf-freispiele-sensational-win.mp4 @ 00:05]`:

| t (s) | state |
|---|---|
| ≤ 6.900 | board holds with the 3 gold scatters on screen; `FREISPIELE ÜBRIG 10` appears bottom-centre at 6.900 |
| 6.950 | purple radial wipe starts over the board |
| 7.000 | radial burst, board obscured |
| 7.100 | framed panel established, `GLÜCKWUNSCH` legible |
| 7.200–7.350 | `SIE HABEN GEWONNEN:` then the value pill fade in |
| **7.450** | **`10 FREE SPINS` fully composed** |

**Trigger-overlay build = 550 ms** from last board-only frame to fully composed panel; the purple
wipe eats the first ~200 ms. The panel then **waits for player input** —
`AN BELIEBIGER STELLE DRÜCKEN, UM FORTZUFAHREN ...` — no auto-advance observed. `[EXT]`

### 6.5 Win-tier banners

| Tier word | Instance | Final total | × bet |
|---|---|---|---|
| `NICE!` | base game `[EXT: intro-basegame @ 01:36]` | $39.80 | **19.9×** |
| `SENSATIONAL!` | free spins `[EXT: bonuskauf @ 00:45 and @ 01:10]` | $407.20 cumulative at that point | **203.6×** |

Both banners: pink lozenge with the rolling counter, tier word in outlined gold caps above it,
three gold stars above the word, gold-coin shower particles, board dimmed to ~40%. Exact tier
thresholds and the full ladder of tier names `[GAP]` — only these two words were captured.

### 6.6 Not measured

Multiplier-badge pop duration, spin-to-stop duration, turbo-spin timings, and the free-spins
spin-to-spin cadence `[GAP]`.

---

## 7. Presentation elements observed `[EXT]`

- **Winning block highlight**: the cells of a winning block get a **green/lime wash** behind the
  symbols (base game cells are cream, free-spins cells are cyan). No outline box.
  `[EXT: intro-basegame @ 01:21]`
- **Removal effect**: symbols **burst into coloured particles matching the symbol** — the
  strawberry block sprays red, the orange block sprays orange. Not a generic white flash.
  `[EXT: intro-basegame @ 01:20]`
- **Block value label, two-stage**: the block's base value prints beside it (`$1,50`), and when
  multipliers are in the block a second label prints the multiplied value (`$1,50 X16`). The
  player sees the raw pay and the product separately. `[EXT: intro-basegame @ 01:21]`
- **Multiplier presentation**: small round badge overlaid **on the individual fruit**, not a
  separate reel symbol and not an orb. `[EXT: intro-basegame @ 01:20]`
- **Win list panel, left edge**: a vertical stack of up to **5** purple pills, each
  `<count>x <symbol icon> $<value>` with an optional `x<mult>` tag between icon and value. It is a
  per-block breakdown of the current sequence and it is the reason the paytable was recoverable at
  all. `[EXT]`
- **Running total**: `GEWINN $x,xx` in gold, bottom-centre, persists across the whole tumble chain
  and, in free spins, across the whole round. `[EXT]`
- **Free-spins counter**: `FREISPIELE ÜBRIG <n>` bottom-centre, replaces the marquee. `[EXT]`
- **Buy plaque**: dark wooden-framed panel on the left rail reading `KAUFEN / FREE SPINS / $200`;
  during the feature the same plaque switches to **`BONUS AKTIV`**. `[EXT: bonuskauf @ 00:05]`
- **Buy confirm dialog**: centred panel, `KAUFEN FREE SPINS`, price pill `$200`, red ✗ and green ✓
  buttons. One price only. `[EXT: bonuskauf @ 00:02]`
- **Distinct free-spins art**: base game is a daylight candy-hills scene with cream cells; free
  spins switches to a **purple/violet night scene with glowing mushrooms and cyan cells**. A full
  environment swap, not a tint. `[EXT]`
- **Intro splash** (toggleable via `INTRO-ANZEIGE` in the settings menu `[SCREEN]`): sample 7×7
  board with `x2` badges shown live, `VOLATILITÄT ⚡⚡⚡⚡⚡` badge, a `NICHT MEHR ANZEIGEN`
  checkbox, and a rotating tagline line. Taglines captured verbatim:
  - `BLOCK GEWINNT MIT ZUFÄLLIGEM MULTIPLIKATOR VON BIS ZU 256X`
  - `MEHR MULTIPLIKATOREN BEI FREE SPINS`
- **Marquee / status line** under the board during play: `MACHEN SIE IHREN EINSATZ!` ·
  `VIEL GLÜCK!` · `GEWINNER` · `FÜR TURBODREHUNG LEERTASTE DRÜCKEN`. `[EXT]`
- **HUD layout**: `GUTHABEN` / `EINSATZ` bottom-left, `GEWINN` bottom-centre, circular spin button
  bottom-right flanked by − / + steppers, `AUTOPLAY` pill beneath, info `i` bottom-left, sound and
  fullscreen at the corners. Spin-speed cycle button offers **Normale Geschwindigkeit / Schneller
  Spin / Turbo-Spin** `[SCREEN]`.

---

## 8. What to copy

1. **The per-block multiplicative multiplier with a 2^n cap.** `product of 2x badges on winning
   symbols, capped at 256×`. It is the cheapest tail in this document: one value (`2`), one rule,
   no persistence, no state to serialise, and it is trivially certifiable. Compare an accumulating
   global multiplier, which needs round state and a much longer simulation to bound.
2. **Cap the exponential explicitly at 256× (= 2^8).** Without the cap a 7×7 board with unlimited
   cascades has no bounded top. The cap is what makes a **flat 6:1 paytable** and a **5,000× max
   win** coexist.
3. **Widen the value set, not the rule, for free spins.** `{2}` → `{2, 4}` plus a higher hit
   chance. Same code path, materially different distribution: the cap is reachable with 4 hits
   instead of 8.
4. **Retriggers worth more than the trigger.** Initial award flat 10; retriggers 10/11/12/13/14 by
   scatter count (3–7). A mid-round scatter land is an upgrade, not a repeat.
5. **Two counter speeds.** HUD running total ≈ **21× bet/s**; celebration banner **5× bet/s**,
   dead linear, click-skippable. Do not use one speed for both.
6. **The per-block win list on the left rail.** Up to 5 pills, `count × symbol = value (× mult)`.
   It makes a cluster game legible, and it is the single most information-dense HUD element in the
   capture.
7. **Two-stage block labels** — print the base pay and the multiplied pay as separate labels so the
   multiplier reads as an event rather than as a number that was always there.
8. **Full environment swap for free spins** (day → purple night, cream cells → cyan cells), not a
   colour tint.
9. **A trigger overlay that waits for a click** rather than auto-advancing: 550 ms build, then hold.
10. **Symbol-coloured burst particles** on removal.

Do **not** copy: the per-count paytable (7 symbols × ~11 counts is a large tuning surface for very
little player-visible benefit), and do not copy the single-published-RTP posture if your
jurisdiction expects a per-mode figure.

---

## 9. BUILD PARAMETERS

```json
{
  "game": "Fruit Party",
  "studio": "Pragmatic Play",
  "grid": { "reels": 7, "rows": 7, "positions": 49, "source": "EXT" },
  "payModel": "cluster-blocks",
  "minClusterSize": 5,
  "minClusterSizeSource": "EXT-observed-minimum",
  "clusterAdjacencyRule": null,
  "tumble": { "enabled": true, "maxCascades": null, "creditAtEndOfChain": true },
  "rtp": { "base": 0.9647, "buy": null, "ante": null, "spreadPp": null },
  "volatility": "5/5",
  "betLimits": { "minTotal": 0.20, "maxTotal": 240.00, "betMultiplier": null },
  "captureBetTotal": 2.00,
  "paytableXBet": {
    "_note": "page 1/7 not captured; values reconstructed from in-client win list at total bet $2.00",
    "strawberry": { "5": 1.00, "6": 1.50 },
    "orange":     { "5": 0.75, "6": 1.00 },
    "grapes":     { "5": 0.40, "7": 0.75 },
    "plum":       { "5": 0.30, "6": 0.40, "7": 0.50, "9": 1.00 },
    "heart":      { "6": 0.25 },
    "star":       { "5": 0.25 },
    "apple":      {}
  },
  "paySpreadRatioObserved": 6,
  "payScatterXBet": null,
  "impliedTopBlockPayXBet": 19.5,
  "impliedTopBlockPayBasis": "maxWin 5000x / maxBlockMultiplier 256x — inference, not a reading",
  "symbolMultiplier": {
    "attachesTo": "individual symbols that are part of a winning block",
    "baseValues": [2],
    "freeSpinsValues": [2, 4],
    "combination": "multiplicative product of all multipliers inside the block",
    "cap": 256,
    "capImpliesMaxCountedBase": 8,
    "capImpliesMaxCountedFreeSpins": 4,
    "persistsAcrossTumbles": false,
    "persistsAcrossSpins": false,
    "accumulatesAcrossRound": false,
    "freeSpinsChanceHigher": true,
    "freeSpinsChanceValue": null
  },
  "freeSpins": {
    "triggerScatters": 3,
    "spinsAwarded": 10,
    "spinsAwardedScalesWithTriggerCount": false,
    "retriggerScatters": 3,
    "retriggerTable": { "3": 10, "4": 11, "5": 12, "6": 13, "7": 14 },
    "specialReelSet": true
  },
  "anteBet": null,
  "hyperplay": { "exists": true, "effect": null, "price": null },
  "buy": [
    {
      "name": "FREE SPINS KAUFEN",
      "priceXBet": 100,
      "grants": "free spins round starting with 10 spins",
      "observedScattersDelivered": 3,
      "statedRtp": null
    }
  ],
  "maxWinX": 5000,
  "maxWinAppliesTo": ["base", "freespins"],
  "capBehaviour": "round ends immediately, win paid to cap, remaining free spins forfeited",
  "timingsMs": {
    "sourceFps": 20.0,
    "resolutionLimitMs": 50,
    "frameStepUsedMs": 50,
    "tumbleRemovalPlusRefill": [450, 500],
    "hudWinCounterRateXBetPerSecond": 21,
    "hudWinCounterSpanExample": { "fromCash": 11.50, "toCash": 30.10, "ms": 450 },
    "bigWinBannerRateXBetPerSecond": 5.0,
    "bigWinBannerRateCashPerSecondAtBet2": 10.00,
    "bigWinBannerCurve": "linear, no easing, sustained >=9300ms, click-skippable",
    "freeSpinsTriggerOverlayBuildMs": 550,
    "freeSpinsTriggerOverlayWipeMs": 200,
    "freeSpinsTriggerOverlayWaitsForInput": true
  },
  "winTiers": {
    "observed": [
      { "word": "NICE!", "totalXBet": 19.9 },
      { "word": "SENSATIONAL!", "totalXBet": 203.6 }
    ],
    "thresholds": null,
    "fullLadder": null
  },
  "presentation": {
    "blockHighlight": "green/lime cell wash behind winning symbols",
    "removalEffect": "symbol-coloured particle burst",
    "blockLabel": "two labels: base value, then value x multiplier product",
    "multiplierRender": "small round badge overlaid on the individual fruit",
    "winListPanel": "left rail, up to 5 pills, '<count>x <symbol> [xMult] $value'",
    "runningTotalBanner": "GEWINN, bottom centre, persists across chain and round",
    "freeSpinsCounter": "FREISPIELE ÜBRIG n, bottom centre",
    "buyPlaque": "left rail, KAUFEN FREE SPINS $price; becomes BONUS AKTIV during feature",
    "environmentSwap": "base = daylight candy hills + cream cells; freespins = purple night + cyan cells",
    "introScreen": "live sample board with x2 badges, 5/5 volatility badge, NICHT MEHR ANZEIGEN checkbox, rotating taglines",
    "marqueeTicker": true,
    "spinSpeedModes": ["normal", "fast", "turbo"]
  }
}
```

---

## 10. GAPS

| Missing | The exact screen or moment that would settle it |
|---|---|
| **The entire printed paytable** — all counts for all 7 symbols, the count bands, the scatter pay | **`spielregeln_01_symbole-auszahlungen`** — page 1/7. It was not captured. This is the single largest hole in the dossier and it is one screenshot away. |
| Printed grid size and printed minimum block size | Same page 1/7. Currently 7×7 and min-5 are `[EXT]` readings off the board, not printed rules. |
| Cluster adjacency definition (orthogonal only, or orthogonal + diagonal) | Page 1/7, or a frozen frame of a diagonal-looking block with its highlight visible. |
| Green apple pay at any count | Any win-list frame containing an apple block. None of the 6 win-list frames captured one. |
| **Buy RTP and any per-mode RTP split** | Page 4/7 prints one figure (96.47%) and nothing else — the split is simply not published. Would need the operator's RTP disclosure, not a rules screen. |
| **HYPERPLAY** — what it is, what it costs, whether it changes RTP or disables the buy | Page 5/7 names the button and never explains it. The HYPERPLAY panel itself, opened in-client from the ⏩ button. |
| Bet multiplier value and the coin-value ladder | The `EINSATZMENÜ` opened in-client (page 6/7 describes the menu but does not show its values). |
| Per-symbol multiplier hit probability, base vs free spins, and the 2x:4x split in free spins | Not published anywhere. Would need a long recording and an observed frequency, which is an estimate, not a reading. |
| Free-spins special reel-set composition | Only its existence is stated ("spezielle Walzen"). |
| Natural free-spins trigger frequency (1-in-N) | Not published. |
| Win-tier ladder — the full list of tier words and their × thresholds | Only `NICE!` (19.9×) and `SENSATIONAL!` (203.6×) were captured, and those are single instances, not thresholds. A recording spanning several win sizes would fill it. |
| Spin-to-stop duration, turbo timings, free-spin cadence, multiplier-badge pop duration | Measurable, but not inside this seek budget. All are in the two existing recordings. |
