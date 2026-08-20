# The Dog House Megaways 1000 — Pragmatic Play — clone spec

Source: in-game rules screens (all 8 pages, `Seite 1/8` … `Seite 8/8`) and three screen
recordings, `SLOT REF CORPUS/pragmatic-08-08/the dog house megaways 1000/`, captured 2026-08-08.
Tags: `[SCREEN]` read directly off a rules page · `[EXT]` measured from video ·
`[DERIVED]` computed here from tagged values · `[GAP]` not present in the captured material.

**Why this game matters:** it is the *other* Pragmatic tail architecture. Gates-school games build
the tail from an accumulating additive multiplier. This one builds it from **per-wild multipliers
that multiply each other**, with persistence supplied by sticky wilds rather than by a counter — and
it wraps that in a Megaways reel-height engine with **three buy tiers and three special bets**, seven
priced entry points into the same 96.50% RTP.

---

## 1. Identity

| | |
|---|---|
| Studio | Pragmatic Play `[SCREEN]` |
| Grid | **6 reels, variable height, up to 7 symbols per reel** — "Die Walzen 1 bis 6 können bis zu 7 Symbole haben." `[SCREEN]` |
| Ways | **117 649 ways** — "Es gibt insgesamt 117649 Gewinnwege." `[SCREEN]` · 7⁶ = 117 649 `[DERIVED]` |
| Pay model | **Left-to-right adjacent-reel ways.** "Alle Symbole werden von links nach rechts auf benachbarten Rollen ausgezahlt, beginnend mit der Rolle ganz links." `[SCREEN]` |
| Minimum combination | **3 symbols** (paytable starts at 3-of-a-kind) `[SCREEN]` |
| Win aggregation | "Wenn Sie auf mehreren Gewinnlinien gewinnen, werden alle Gewinne zum Gesamtgewinn addiert. Es wird lediglich der höchste Gewinn je Gewinnweg ausbezahlt." `[SCREEN]` |
| Cascades / tumble | **Absent in this game.** No tumble, cascade or respin rule is printed on any of the 8 pages, and none was observed in ~520 s of video. `[SCREEN]` / `[EXT]` |
| Reel-height randomisation | Present (Megaways). Minimum reel height **not printed** `[GAP]`. Observed ways counts: **18 · 72 · 288 · 400 · 432 · 540 · 720 · 729 · 800 · 2700 · 117 649** `[EXT]` |
| RTP — base | **96.50%** `[SCREEN]` |
| RTP — ANTE-EINSATZ | **96.50%** `[SCREEN]` |
| RTP — SUPER SPIN 1 | **96.50%** `[SCREEN]` |
| RTP — SUPER SPIN 2 | **96.50%** `[SCREEN]` |
| RTP — FREE SPINS KAUFEN | **96.50%** `[SCREEN]` |
| RTP — SUPER FREE SPINS 1 KAUFEN | **96.50%** `[SCREEN]` |
| RTP — SUPER FREE SPINS 2 KAUFEN | **96.50%** `[SCREEN]` |
| Volatility | **3 of 5** — badge on page 5 and on the intro screen shows 3 gold bolts and 2 grey; caption "Spiele mit mittlerer Volatilität zahlen regelmäßig aus und die Auszahlungen variieren von niedrig bis sehr hoch" `[SCREEN]` |
| Min bet | **$0.20** ("MINIMALEINSATZ: $0,20") `[SCREEN]` |
| Max bet | **$120 000.00** ("MAXIMALEINSATZ: $120.000,00") `[SCREEN]` |
| Max win | **25 000× total bet** `[SCREEN]` |
| Cap behaviour | "Falls der Gesamtgewinn in einem Feature den 25.000x-fachen Einsatz erreicht, endet die Runde umgehend, wird der Gewinn ausbezahlt und verfallen alle verbleibenden Respins." (p.3) · p.7 repeats it for a round: "…wird die Runde umgehend beendet, der Gewinn bis zur Deckelung ausbezahlt und alle verbleibenden Features beendet." `[SCREEN]` |

**Cross-mode RTP spread: 0.00 pp across all seven stated modes.** Seven priced doors — base, three
special bets, three buy cards — and every one is certified at exactly 96.50%. That is the headline
number of this dossier.

### Bet architecture — bet multiplier over a coin value

The bet is a **coin value × a mode-specific bet multiplier**, not a base bet plus a surcharge.

| Mode | Bet multiplier `[SCREEN]` | Cash at coin $0.10 `[EXT]` |
|---|---|---|
| Normal | **20×** | $2.00 |
| ANTE-EINSATZ | **60×** | $6.00 |
| SUPER SPIN 1 | **400×** | $40.00 |
| SUPER SPIN 2 | **10 000×** | $1 000.00 |

Coin-value range `[DERIVED]`: min total $0.20 = 20 × **$0.01**; max total $120 000 = 10 000 × **$12.00**
(the max is the SUPER SPIN 2 multiplier at the top coin, not the normal-mode ceiling — normal mode
tops out at 20 × $12.00 = $240.00).

## 2. Symbol set and paytable

13 symbols: 4 dog premiums, 2 object mid-pays, 5 card royals, **BONUS**, **SUPER BONUS**, plus WILD
and STICKY WILD (both non-paying).

### Bet derivation — how the cash values were converted

The paytable page prints cash, not multiples. Three independent anchors fix the capture bet:

1. **Special-bets dialog** `[EXT: …spezialwette-bonus-freispiele-cutscene.mov @ 00:03]` —
   "SPEZIALWETTE WÄHLEN / BASISEINSATZ **$2,00**" with the three cards priced
   **ANTE-EINSATZ $6,00 · SUPER-SPIN 1 $40,00 · SUPER-SPIN 2 $1.000,00**.
   Against the printed multipliers 60× / 400× / 10 000× this gives coin value **$0.10** three times over.
2. **Buy dialog** `[EXT: …freispiele-lang.mov @ 03:10]` — "FEATURE KAUFEN / BASISEINSATZ **$2,00**"
   with **FREE SPINS $200,00 · SUPER FREE SPINS 1 $1.000,00 · SUPER FREE SPINS 2 $5.000,00**,
   against the printed 100× / 500× / 2500×. Same answer: total bet $2.00.
3. **HUD** — `EINSATZ $2,00` throughout base play `[EXT: …intro-freispielwahl-basegame.mov @ 00:30]`.

So **total bet = $2.00 = 20 coins × $0.10**, and every cash value below is divided by $2.00. `[DERIVED]`

### Cross-check: the pays are coin-denominated, not bet-scaled

Two in-game win-breakdown lines let this be verified against play at *other* bet multipliers:

- `[EXT: …spezialwette…mov @ 01:45]` — SUPER SPIN 1 active, `EINSATZ $40,00`, bottom line reads
  **"ZAHLT $2,40 x 150 = $360,00 AUF 3 WEGEN"** with a bone symbol.
  $2.40 ÷ 3 ways = **$0.80 per way** = the printed bone 4-of-a-kind value, unchanged at 20× the bet.
- `[EXT: …spezialwette…mov @ 02:02]` — SUPER SPIN 2 active, `EINSATZ $1.000,00`,
  **"ZAHLT $27,00 x 18 = $486,00 AUF 9 WEGEN"** with the pink-bow terrier.
  $27.00 ÷ 9 ways = **$3.00 per way** = the printed terrier 5-of-a-kind value, unchanged at 500× the bet.

**Conclusion `[DERIVED]`: the paytable is denominated in coins and does not scale with the bet
multiplier.** Buying ANTE at 60× triples your stake and pays you *the same cash per way*; the 10×
trigger frequency is the entire consideration. This is a materially different ante design from the
Gates-school "+25% for double trigger chance" and it is the single most transferable structural
idea in this game.

### Full paytable, converted to × total bet (20-coin normal mode, $2.00)

| Symbol | 3 | 4 | 5 | 6 | cash as printed (3/4/5/6) |
|---|---|---|---|---|---|
| Rottweiler (black dog) | 0.75× | 2× | 3× | **7.5×** | $1.50 / $4.00 / $6.00 / $15.00 |
| Terrier, pink bow (in pink kennel) | 0.5× | 1× | 1.5× | 3× | $1.00 / $2.00 / $3.00 / $6.00 |
| Pug (in tan kennel) | 0.35× | 0.75× | 1× | 2× | $0.70 / $1.50 / $2.00 / $4.00 |
| Dachshund/hound (in teal kennel) | 0.2× | 0.5× | 0.75× | 1.5× | $0.40 / $1.00 / $1.50 / $3.00 |
| Green collar | 0.15× | 0.4× | 0.5× | 1.5× | $0.30 / $0.80 / $1.00 / $3.00 |
| Bone | 0.15× | 0.4× | 0.5× | 1.5× | $0.30 / $0.80 / $1.00 / $3.00 |
| A | 0.1× | 0.2× | 0.3× | 1× | $0.20 / $0.40 / $0.60 / $2.00 |
| K | 0.1× | 0.2× | 0.3× | 1× | $0.20 / $0.40 / $0.60 / $2.00 |
| Q | 0.1× | 0.2× | 0.3× | 1× | $0.20 / $0.40 / $0.60 / $2.00 |
| J | **0.05×** | 0.1× | 0.2× | 0.5× | $0.10 / $0.20 / $0.40 / $1.00 |
| 10 | **0.05×** | 0.1× | 0.2× | 0.5× | $0.10 / $0.20 / $0.40 / $1.00 |

All eleven values are **per way**; a hit on *n* ways pays *n* × the table value, then × the wild
multiplier product. `[DERIVED from the two breakdown lines above]`

**Pay spread, lowest to highest: 0.05× → 7.5× = 150 : 1.** `[DERIVED]`

Note the deliberate flat tiers: A/K/Q share one row, J/10 share one row, collar/bone share one row —
**11 printed symbols but only 8 distinct pay vectors.** Half the table to tune.

Also note the 6-of-a-kind step-ups: A/K/Q jump 0.3× → 1× (3.33×) and collar/bone jump 0.5× → 1.5×
(3×), while the Rottweiler only steps 3× → 7.5× (2.5×). The low symbols have the *steepest* 5→6
cliff. That is what makes a full-height 117 649-way board feel like an event even on junk symbols.

### Non-paying symbols `[SCREEN]`

- **WILD** (doghouse): "Dieses Symbol ist WILD und ersetzt alle Symbole außer BONUS-, SUPER BONUS-
  und STICKY WILD-Symbole. Das WILD-Symbol erscheint auf den Walzen 2, 3, 4 und 5."
- **STICKY WILD** (red/gold doghouse): appears on reels 2, 3, 4, 5 during
  FREE SPINS MIT STICKY WILD and SUPER FREE SPINS.
- **BONUS** (pink paw medallion): "Erscheint auf allen Walzen." No pay value printed. `[SCREEN]`
- **SUPER BONUS** (blue-gem paw medallion): "Es erscheint auf allen Walzen." No pay value printed. `[SCREEN]`

## 3. Mechanics

### 3.1 Megaways reel-height randomisation

- 6 reels, each up to 7 symbols tall, **117 649 ways** at full height. `[SCREEN]`
- Minimum reel height is not printed. `[GAP]`
- Observed ways counter values `[EXT]`: **18, 72, 288, 400, 432, 540, 720, 729, 800, 2700, 117 649**.
  18 cannot be factored into six integers ≥2 (18 = 3·3·2·1·1·1 at best), so **at least three reels
  can be 1 symbol tall** in the observed configuration. `[DERIVED]`
- The ways count is displayed live in a purple `MEGAWAYS™` plaque top-right of the reel frame. `[EXT]`

### 3.2 Wild multipliers — the tail engine

> "Wenn ein WILD-Symbol erscheint, kann es einen zufälligen Multiplikator von **1x, 2x, 3x, 5x, 10x,
> 25x, 100x oder 1000x** haben. Wenn mehr als ein Wild Teil einer Gewinnkombination ist,
> **multiplizieren Multiplikatoren einander**." `[SCREEN, p.1]`

**Value set — 8 discrete steps:** `1, 2, 3, 5, 10, 25, 100, 1000` (× the win, not × the bet).
Top step is **1000× the bottom step**. `[SCREEN]`

Note that **1x is a real outcome** — a wild can land with a multiplier that does nothing. That is a
free RTP throttle: it lets the art always show a multiplier badge while a share of them are inert.

The multipliers **multiply each other**, so with wilds on reels 2–5 the theoretical ceiling of a
single way is 1000⁴ = 10¹². The 25 000× cap is what actually bounds it. Verified in play:

- `[EXT: …spezialwette…mov @ 01:45]` — grid carries 3X, 10X, 5X, 2X, 2X wilds; the breakdown line
  reads **"ZAHLT $2,40 x 150 = $360,00 AUF 3 WEGEN"** and 3 × 10 × 5 = **150**. Multiplicative,
  confirmed on screen, not inferred.
- `[EXT: …spezialwette…mov @ 02:02]` — **"x 18"**, consistent with 3 × 3 × 2 or 2 × 9. `[EXT]`

Wild multipliers observed in play: **2X, 3X, 5X, 10X, 25X, 100X** `[EXT]`. 1000X not observed.

### 3.3 Sticky wilds and the reel-height guarantee — how the two mechanics couple

> "Wenn während der Runde ein STICKY WILD-Symbol einer beliebigen Größe erscheint, bekommt es einen
> zufälligen Multiplikator in Höhe von 1x, 2x, 3x, 5x, 10x, 25x, 100x oder 1000x, **bleibt bis zum
> Ende der Runde auf allen Walzen** und verändert die Größe bei den nachfolgenden Spins entsprechend
> der Walzengröße.
> **Bis zum Ende der Runde ist jede Walze garantiert mindestens so groß wie die Anzahl der darauf
> verbleibenden WILD-Symbole.**" `[SCREEN, p.2]`

This is the interaction that carries the whole feature and it is easy to miss:

1. Sticky wilds persist for the round on reels 2–5.
2. Each sticky wild **forces a minimum height** on the reel it occupies.
3. More sticky wilds ⇒ taller reels ⇒ **more ways**, *and* more multipliers in the product.

So the two Megaways levers — ways count and multiplier — are driven by the *same* accumulating state.
A round that stacks sticky wilds gets simultaneously wider and richer. There is no global multiplier
counter anywhere in this game; **persistence lives in the symbols**, and the compounding is a
by-product of the reel-height rule. That is the reskinnable idea.

Wilds also change size spin to spin ("verändert die Größe … entsprechend der Walzengröße"), so a
sticky wild is a variable-height blob, not a fixed cell.

### 3.4 HYPERPLAY `[SCREEN, p.6]`

A HUD button: "⏻H – startet das HYPERPLAY-Feature." No rules text anywhere in the 8 pages explains
what it does. `[GAP]`

### 3.5 Spin speed `[SCREEN, p.6]`

Three settings cycled from one button: **Normale Geschwindigkeit · Schneller Spin · Turbo-Spin.**

## 4. Feature / free spins

There are **four distinct free-spins features**, plus a player choice at the start of the plain one.

### 4.1 FREE SPINS — trigger and spin counts `[SCREEN, p.2]`

> "Wenn 3, 4, 5 oder 6 BONUS-Symbole irgendwo auf dem Bildschirm erscheinen, wird das FREE
> SPINS-Feature ausgelöst und es werden entsprechend **7, 12, 15 oder 20** Free Spins gewonnen."

| BONUS symbols | 3 | 4 | 5 | 6 |
|---|---|---|---|---|
| Free spins | **7** | **12** | **15** | **20** |

**Retrigger: none.** "Das Feature kann nicht erneut ausgelöst werden." — printed on **every one** of
the four feature descriptions. `[SCREEN]`

**Separate reel set: yes.** "Während des Features sind spezielle Walzen im Spiel." — also printed on
all four. `[SCREEN]`

### 4.2 The choice — sticky vs random wilds `[SCREEN, p.2]`

> "Wählen Sie zu Beginn des FREE SPINS-Feature eine aus diesen 2 Optionen:"

**STICKY WILDS FREE SPINS** — sticky wild on reels 2/3/4/5, random multiplier from
`1x 2x 3x 5x 10x 25x 100x 1000x`, stays to the end of the round, resizes with the reel, and forces
the reel-height guarantee (§3.3). No retrigger. Special reels.

**ZUFÄLLIGE WILDS FREE SPINS** —
> "Während der Runde können dem Bildschirm bei jedem Spin **bis zu 6 WILD-Symbole** in zufälligen
> Positionen einer beliebigen Größe hinzugefügt werden, die einen Multiplikator von 1x, 2x, 3x, 5x,
> 10x, 25x, 100x oder 1000x haben."
No retrigger. Special reels. These wilds do **not** persist.

The trade is clean and worth stealing verbatim: **sticky = fewer wilds that compound; random = up to
6 fresh wilds per spin that do not.** Same RTP, two volatility shapes, one player decision, zero
extra math surface.

### 4.3 SUPER BONUS FREE SPINS `[SCREEN, p.3]`

> "Wenn eine Kombination aus 3, 4, 5 oder 6 BONUS- oder SUPER BONUS-Symbolen erscheint, mit
> mindestens 1 SUPER BONUS-Symbol und 1 BONUS-Symbol, wird das SUPER BONUS FREE SPINS-Feature
> ausgelöst."
>
> "Im SUPER BONUS FREE SPINS-Feature kann bei jedem Spin eine zufällige Anzahl von WILD- oder STICKY
> WILD-Symbolen auf den Walzen 2, 3, 4 oder 5 an zufälligen Positionen und in zufälliger Größe
> erscheinen. STICKY WILD-Symbole bleiben bis zum Ende der Runde auf dem Bildschirm, während
> WILD-Symbole nach jedem Spin vom Bildschirm verschwinden."

Reel-height guarantee applies. No retrigger. Special reels.
**Spin count for this feature is not printed.** `[GAP]`

This is the *mixed* mode: both wild types coexist on the same spin.

### 4.4 ALL SUPER BONUS FREE SPINS `[SCREEN, p.3]`

> "Wenn 3, 4, 5 oder 6 SUPER BONUS-Symbole erscheinen, wird das ALL SUPER FREE SPINS-Feature
> ausgelöst und es werden entsprechend **7, 12, 15 oder 20** Free Spins gewonnen."
>
> "**Jedes WILD-Symbol, das während der Runde erscheint, bleibt bis zum Ende der Runde auf dem
> Bildschirm.**"

Same 7/12/15/20 ladder. Reel-height guarantee. No retrigger. Special reels.
The top mode's whole edge is one sentence: **every wild becomes sticky.**

### 4.5 THE MULTIPLIER QUESTION — answered explicitly

> **The multiplier does NOT accumulate as a round-level counter. It is assigned PER WILD SYMBOL, it
> is resolved PER WINNING WAY, and multiple wilds in one combination combine MULTIPLICATIVELY
> (1x/2x/3x/5x/10x/25x/100x/1000x, product of all wilds in the way).**

There is no "total multiplier", no additive step, and no round-persistent multiplier value anywhere
in the 8 rules pages. What persists is the **sticky wild symbol itself**, which carries its
multiplier with it for the rest of the round — so the *effective* multiplier grows across a sticky
round purely because the symbols pile up, and it resets to nothing the moment the round ends.

Contrast with the Gates-school design in one line: that school **adds** heavy-tailed draws into a
persistent counter; this one **multiplies** light-tailed draws that persist as objects. Both reach a
tail; this one reaches it faster and is far harder to bound — hence the 25 000× cap and the 1x
"dud" step in the value set.

### 4.6 Free-spins win crediting `[SCREEN, p.5]`

> "Der Gewinn aus Free Spins wird dem Spieler nach Abschluss der Runde gutgeschrieben."
> (printed twice, verbatim duplicate on the page)

## 5. Bonus buy cards and special bets

### 5.1 FREE SPINS KAUFEN — three tiers `[SCREEN, p.4]`

| Card (in-game label) | Price | Cash at $2.00 base `[EXT]` | What it grants `[SCREEN]` |
|---|---|---|---|
| **FREE SPINS** ("STANDARD FREE SPINS") | **100× total bet** | $200.00 | Triggers the FREE SPINS feature (i.e. the 7/12/15/20 ladder with the sticky-vs-random choice) |
| **SUPER FREE SPINS 1** | **500× total bet** | $1 000.00 | "in dem das SUPER BONUS FREE SPINS- oder das ALL SUPER BONUS FREE SPINS-Feature zufällig ausgelöst werden können" — one of the two super modes, **randomly** |
| **SUPER FREE SPINS 2** | **2500× total bet** | $5 000.00 | Player chooses STICKY WILD FS or RANDOM WILD FS *before* the round. Sticky → **first free spin guarantees a sticky wild with a multiplier of at least 25×** at a random position. Random → **every free spin guarantees 1 wild with a multiplier of at least 25×** |

Stated RTP of every card: **96.50%** `[SCREEN, p.5]`.

Price ladder **100 : 500 : 2500 = 1 : 5 : 25** — a clean geometric ×5 per tier. `[DERIVED]`

The tier-3 card's in-dialog blurb `[EXT: …freispiele-lang.mov @ 03:10]`:
"1X STICKY ODER ZUFÄLLIGES WILD MIT MINIMUM 25X MULTIPLIKATOR GARANTIERT".

Note what tier 2 sells: **randomness between two modes**, not a mode. That is a cheap way to price a
step between 100× and 2500× without inventing a fourth feature.

### 5.2 SPEZIAL-EINSÄTZE — three special bets `[SCREEN, p.4]`

> "Der Spieler hat die Option, den Einsatzmultiplikator zu wählen. Abhängig vom gewählten Einsatz
> verhält sich das Spiel unterschiedlich."

| Special bet | Bet multiplier | ×normal | Cash at coin $0.10 `[EXT]` | Effect `[SCREEN]` |
|---|---|---|---|---|
| Normal | 20× | 1.0 | $2.00 | "Normales Spiel" |
| **ANTE-EINSATZ** | **60×** | **3.0** | $6.00 | "Die Wahrscheinlichkeit, die FREE SPINS-, SUPER FREE SPINS 1- oder SUPER FREE SPINS 2-Features zufällig auszulösen, ist **10-mal höher**." |
| **SUPER-SPIN 1** | **400×** | **20** | $40.00 | "erscheinen bei jedem Spin garantiert **mindestens 2 WILD-Symbole** an zufälligen Positionen. Die FREE SPINS-Features **können nicht ausgelöst werden**." |
| **SUPER-SPIN 2** | **10 000×** | **500** | $1 000.00 | "erscheinen bei jedem Spin garantiert **mindestens 3 WILD-Symbole** an zufälligen Positionen, und eins davon hat garantiert **1 Multiplikator von mindestens 25x**. Die FREE SPINS-Features **können nicht ausgelöst werden**." |

In-dialog blurbs `[EXT: …spezialwette…mov @ 00:03]`:
ANTE — "10X HÖHERE CHANCE, FREE SPINS ZU GEWINNEN" ·
SUPER-SPIN 1 — "WÄHREND JEDES SPINS ERSCHEINEN 2 ZUFÄLLIGE WILDS" ·
SUPER-SPIN 2 — "WÄHREND JEDES SPINS ERSCHEINEN 3 ZUFÄLLIGE WILDS. EIN ZUFÄLLIGES WILD IST GARANTIERT
25X ODER HÖHER".

**Three observations that matter for a clone:**

1. **The ante is 3× the bet for 10× the trigger rate**, and (per §2) it does **not** scale the
   paytable. A 60× ante is only survivable because the pays stay flat in coins — the extra 40 coins
   buy frequency and nothing else.
2. **SUPER SPIN 1 and 2 are base-game-only modes**: they hard-disable the free-spins features and
   replace them with guaranteed wilds every spin. That is a whole second game living inside the same
   RTP, addressed by a bet multiplier. SUPER SPIN 2 at 10 000× is effectively "buy a permanent
   feature state" rather than "buy a round".
3. **Whether the ante disables the buy is not stated.** `[GAP]` — but the `FEATURE KAUFEN` rail
   button remained visible and un-greyed with `ANTE-EINSATZ AKTIV` and with `SUPER-SPIN 1 AKTIV`
   `[EXT: …spezialwette…mov @ 00:16, 01:20]`. Un-verified as clickable.

## 6. Measured timings `[EXT]`

All three files are **2194 × 1226**, container claims `r_frame_rate 60/1`, but real
`avg_frame_rate` is:

| File | avg fps | duration | resolution limit |
|---|---|---|---|
| `the-dog-house-megaways-1000_aufnahme_freispiele-lang.mov` | **57.285** (187150/3267) | 261.38 s | ~17.5 ms |
| `the-dog-house-megaways-1000_aufnahme_intro-freispielwahl-basegame.mov` | **57.152** (273075/4778) | 127.41 s | ~17.5 ms |
| `the-dog-house-megaways-1000_aufnahme_spezialwette-bonus-freispiele-cutscene.mov` | **57.331** (658800/11491) | 134.09 s | ~17.5 ms |

**Nothing below ~17.5 ms is measurable from this material, and no timing here is stated tighter than
±35 ms.** VFR: frames are not evenly spaced, so all figures are PTS-derived, never frame-counted
against 60.

### 6.1 HUD win-counter roll-up — window 89.00 s – 91.50 s, sampled every 2nd frame = **34.91 ms**

`[EXT: the-dog-house-megaways-1000_aufnahme_freispiele-lang.mov @ 01:29.0–01:31.5]`

Free spin with `AUSZAHLUNG $5,60` (2.8× bet) added to a round total of `$0.60`:

```
0.60 (held 24 samples) → 1.18 → 1.63 → 1.96 → 2.30 → 2.63 → 2.97 → 3.30 → 3.63
→ 3.96 → 4.30 → 4.63 → 4.97 → 5.46 → 5.80 → 6.13 → 6.20 (clamp) → held
```

| | |
|---|---|
| Per-step increment | **+0.33 / +0.34 cash**, dead constant for 14 of 16 steps |
| Curve | **linear**, single clamped final step (+0.07). No ease-in, no ease-out. |
| Roll duration (start → clamp) | **≈ 524 ms** (15 steps × 34.91 ms) `[EXT]` |
| Roll rate | **≈ 9.6 cash/s = 4.8× bet per second** at this win size `[DERIVED]` |
| Payout sub-line hold after clamp | **≈ 908 ms** (26 steps) `[EXT]` |
| Total win presentation, roll start → sub-line clears | **≈ 1431 ms** `[EXT]` |

The bottom sub-line **swaps content** for the presentation: it reads `FREISPIELE ÜBRIG 9` before the
win, switches to `AUSZAHLUNG $5.60` for the whole 1431 ms, then reverts. Two facts in one line of
UI, time-multiplexed. `[EXT]`

### 6.2 Big-win plaque roll-up — decelerating, unlike the HUD counter

`[EXT: …freispiele-lang.mov @ 02:18.6 / 02:19.3 / 02:19.9]` — MEGA! plaque, final $84.00 (42× bet):

| Sample | Plaque value | HUD round total | Δ | Δt | rate |
|---|---|---|---|---|---|
| 02:18.6 | $79.72 | $409.02 | — | — | — |
| 02:19.3 | $82.66 | $411.96 | +2.94 | 700 ms | 4.20 cash/s |
| 02:19.9 | $84.00 | $413.30 | +1.34 | 600 ms | 2.23 cash/s |

**The big-win plaque decelerates into its final value (rate drops ~1.9× over the last 1.3 s), while
the small-win HUD counter is flat-linear.** Two different roll profiles in the same game, selected by
win tier. The plaque and the HUD round-total counter tick in exact lockstep (identical deltas).

### 6.3 Win tiers observed `[EXT]`

| Banner word | Win | × total bet at that moment | × 20-coin base bet |
|---|---|---|---|
| **MEGA!** | $84.00 at `EINSATZ $2,00` | 42× | 42× |
| **SENSATIONAL!** | $900.21 at `EINSATZ $1.000,00` (SUPER SPIN 2) | 0.9× | **450×** |

The SENSATIONAL! banner fired on a spin that returned **less than the stake** at the SUPER SPIN 2 bet
multiplier. That is only coherent if **win-tier thresholds are keyed to the 20-coin base bet, not to
the active total bet** `[DERIVED]` — a deliberate choice, since otherwise a 10 000× bet mode would
almost never show a banner. Worth copying if you ship high bet multipliers.

Full tier ladder and exact thresholds: `[GAP]` — only two rungs captured.

### 6.4 Win-breakdown readout format `[EXT]`

The bottom line prints a full arithmetic trace of the win:

```
<count>X <symbol icon>  ZAHLT  <base cash for all ways>  x <wild multiplier product>  =  <total>  AUF <n> WEGEN
```

Observed: `ZAHLT $2,40 x 150 = $360,00 AUF 3 WEGEN` and `ZAHLT $27,00 x 18 = $486,00 AUF 9 WEGEN`.
The player is shown *why* the number is the number, every win, in one line. `[EXT]`

### 6.5 Budget note

25 fast seeks plus one 2.5 s full-rate window were spent. Not measured, and each would need its own
window: reel-stop cadence per reel, anticipation on the 3rd BONUS, feature-trigger freeze duration,
sticky-wild landing pop, cutscene length. `[GAP]`

## 7. Presentation elements observed `[EXT]`

- **Intro screen**: title lockup, the volatility badge (`VOLATILITÄT` + 3 gold / 2 grey bolts), a
  3-dot pagination, and a `NICHT MEHR ANZEIGEN` checkbox. The `MEGAWAYS™` plaque reads **117649** on
  the intro — the game leads with its biggest number.
- **Free-spins choice screen**: headline `FREE SPINS WÄHLEN`, two wooden signboards —
  `STICKY WILDS FREE SPINS` and `ZUFÄLLIGE WILDS FREE SPINS` — caption
  `FREE SPINS MIT STICKY ODER ZUFÄLLIGEN WILDS`, with a spin/reroll button to the right.
- **Trigger screen**: `GRATULATION!` / `IHR GEWINN` / `7` / `FREE SPINS` on a red wooden panel,
  footer `AN BELIEBIGER STELLE KLICKEN, UM FORTZUFAHREN` — click-to-dismiss, not timed.
- **Big-win plaque**: a **bone-shaped** white/gold plaque carrying the value in red, tier word in
  yellow cartoon caps above it (`MEGA!`, `SENSATIONAL!`), with gold coins raining across the whole
  screen and the reels dimmed behind a coloured wash (blue for MEGA, red for SENSATIONAL).
- **Full-screen cutscene**: the four dog characters bounding through a field of gold coins, no UI —
  used as a celebration interstitial `[EXT: …freispiele-lang.mov @ 04:16]`.
- **Ways plaque**: purple `MEGAWAYS™` sign fixed to the top-right of the doghouse frame, updating
  every spin.
- **Left rail**, stacked vertically: `FEATURE KAUFEN ▾ OPTIONEN` (red), `SPEZIAL-EINSÄTZE ▾ OPTIONEN`
  (blue). When a special bet is on, the second becomes a state chip: `ANTE-EINSATZ / AKTIV`,
  `SUPER-SPIN 1 / AKTIV`, `SUPER-SPIN 2 / AKTIV` with a tick. During free spins the rail instead
  shows a red badge `<n> VERBLEIBENDE FREE SPINS`, and `LETZTER FREE SPIN` on the final spin.
- **Bottom HUD**: `GUTHABEN $x` / `EINSATZ $y` bottom-left, `PRAGMATIC PLAY` wordmark under it,
  centre field for `GEWINN $x` with the swap sub-line (`FREISPIELE ÜBRIG n` ↔ `AUSZAHLUNG $y` ↔
  win-breakdown trace), spin button bottom-right flanked by `−` / `+` bet steppers and `AUTOPLAY`.
- **Marquee / centre messages** cycling in the win field when idle: `STARTEN UND GEWINNEN!` ·
  `VIEL GLÜCK!`
- **Frame dressing** changes with mode: daytime blue sky in base, dusk/night purple during free
  spins, red wash in super modes. Same reel geometry, repainted background — the cheapest possible
  mode signalling.
- **Wild rendering**: doghouse art with the multiplier printed on it (`2X`, `3X`, `5X`, `10X`,
  `25X`, `100X`), and the wild is a **variable-height blob** spanning as many cells as the reel gives it.

## 8. What to copy

1. **The coin-denominated paytable with a bet-multiplier ante.** Pays are fixed in coins; the ante
   costs 3× and buys 10× trigger frequency without touching a single pay value. It is far easier to
   certify than a percentage surcharge, and it makes seven bet modes share one RTP.
2. **Seven priced doors, one RTP: 96.50% everywhere, 0.00 pp spread.** Base, 3 special bets, 3 buy
   cards. Whatever we ship, every door must land on the same number.
3. **Multiplicative per-wild multipliers with a 1x dud step** (`1/2/3/5/10/25/100/1000`). The 1x step
   is a free RTP throttle that costs no art and no rule.
4. **The sticky-wild ↔ reel-height coupling.** One state variable (wilds on the board) drives both
   ways count and multiplier product. Maximum felt escalation for one rule sentence.
5. **The sticky-vs-random player choice at feature start.** Two volatility shapes, same RTP, one tap.
   No extra math surface — the same reel set, different persistence flag.
6. **"Das Feature kann nicht erneut ausgelöst werden."** No retrigger anywhere. Round length is
   fixed at award time (7/12/15/20), which makes the feature RTP pool trivially bounded.
7. **The 1:5:25 buy ladder**, with the middle tier selling *randomness between two modes* rather than
   a mode of its own.
8. **The win-breakdown line**: `ZAHLT $2,40 x 150 = $360,00 AUF 3 WEGEN`. Show the arithmetic on every
   win. It teaches the multiplier mechanic without a tutorial and it makes big wins legible.
9. **Two roll-up profiles**: flat-linear + clamp for ordinary wins (~524 ms, ~4.8× bet/s), decelerating
   for big-win plaques. Do not use one curve for both.
10. **The sub-line swap** (`FREISPIELE ÜBRIG` ↔ `AUSZAHLUNG` ↔ breakdown) — one row of UI carrying
    three jobs, time-multiplexed by game state.
11. **Win-tier banners keyed to the base bet**, not the active total bet, so high bet multipliers
    still produce celebrations.
12. **8 distinct pay vectors behind 11 symbols** (A=K=Q, J=10, collar=bone). Half the tuning surface.
13. **The steep 5→6 cliff on low symbols** (A/K/Q 0.3× → 1×, a 3.33× step vs the Rottweiler's 2.5×).
    Full-height boards feel like events even on junk.

## 9. BUILD PARAMETERS

```json
{
  "game": "The Dog House Megaways 1000",
  "studio": "Pragmatic Play",
  "grid": { "reels": 6, "rowsMin": null, "rowsMax": 7, "waysMax": 117649 },
  "payModel": "ways-left-to-right-adjacent",
  "minCombination": 3,
  "highestWinPerWayOnly": true,
  "tumble": { "enabled": false },
  "rtp": {
    "base": 0.9650,
    "ante": 0.9650,
    "superSpin1": 0.9650,
    "superSpin2": 0.9650,
    "buyFreeSpins": 0.9650,
    "buySuperFreeSpins1": 0.9650,
    "buySuperFreeSpins2": 0.9650,
    "spreadPp": 0.00
  },
  "volatility": "3/5",
  "maxWinX": 25000,
  "capBehaviour": "round ends immediately, win paid up to cap, all remaining respins/features forfeited",
  "betLimits": {
    "minTotal": 0.20,
    "maxTotal": 120000.00,
    "coinValueMin": 0.01,
    "coinValueMax": 12.00,
    "betMultiplierNormal": 20,
    "betMultiplierAnte": 60,
    "betMultiplierSuperSpin1": 400,
    "betMultiplierSuperSpin2": 10000
  },
  "paytableDenomination": "coins — invariant to bet multiplier; x-bet figures below are vs the 20-coin normal bet",
  "paytableXBet": {
    "rottweiler":  { "3": 0.75, "4": 2,    "5": 3,    "6": 7.5 },
    "terrierPink": { "3": 0.5,  "4": 1,    "5": 1.5,  "6": 3   },
    "pug":         { "3": 0.35, "4": 0.75, "5": 1,    "6": 2   },
    "dachshund":   { "3": 0.2,  "4": 0.5,  "5": 0.75, "6": 1.5 },
    "collar":      { "3": 0.15, "4": 0.4,  "5": 0.5,  "6": 1.5 },
    "bone":        { "3": 0.15, "4": 0.4,  "5": 0.5,  "6": 1.5 },
    "A":           { "3": 0.1,  "4": 0.2,  "5": 0.3,  "6": 1   },
    "K":           { "3": 0.1,  "4": 0.2,  "5": 0.3,  "6": 1   },
    "Q":           { "3": 0.1,  "4": 0.2,  "5": 0.3,  "6": 1   },
    "J":           { "3": 0.05, "4": 0.1,  "5": 0.2,  "6": 0.5 },
    "10":          { "3": 0.05, "4": 0.1,  "5": 0.2,  "6": 0.5 }
  },
  "paySpreadRatio": 150,
  "distinctPayVectors": 8,
  "wild": {
    "symbol": "doghouse",
    "reels": [2, 3, 4, 5],
    "substitutesAllExcept": ["BONUS", "SUPER BONUS", "STICKY WILD"],
    "multiplierValues": [1, 2, 3, 5, 10, 25, 100, 1000],
    "combinationRule": "multiplicative — multipliers of all wilds in a winning way are multiplied together",
    "accumulatesAcrossRound": false,
    "additive": false,
    "verifiedOnScreen": "3x * 10x * 5x = 150"
  },
  "stickyWild": {
    "reels": [2, 3, 4, 5],
    "multiplierValues": [1, 2, 3, 5, 10, 25, 100, 1000],
    "persistsUntilEndOfRound": true,
    "resizesWithReelHeight": true,
    "reelHeightGuarantee": "each reel is at least as tall as the number of wilds remaining on it"
  },
  "scatters": {
    "BONUS": { "reels": "all", "pays": false },
    "SUPER BONUS": { "reels": "all", "pays": false }
  },
  "freeSpins": {
    "triggerBonus": { "3": 7, "4": 12, "5": 15, "6": 20 },
    "retrigger": false,
    "specialReelSet": true,
    "playerChoice": ["STICKY WILDS FREE SPINS", "ZUFAELLIGE WILDS FREE SPINS"],
    "randomWildsPerSpinMax": 6,
    "superBonus": {
      "trigger": "3-6 BONUS or SUPER BONUS with at least 1 of each",
      "spins": null,
      "wilds": "random count of WILD or STICKY WILD on reels 2-5; sticky persist, plain vanish each spin",
      "retrigger": false,
      "specialReelSet": true
    },
    "allSuperBonus": {
      "triggerSuperBonus": { "3": 7, "4": 12, "5": 15, "6": 20 },
      "wilds": "every wild that appears stays until end of round",
      "retrigger": false,
      "specialReelSet": true
    }
  },
  "specialBets": {
    "ante":       { "betMultiplier": 60,    "vsNormal": 3,   "effect": "10x higher chance to randomly trigger FREE SPINS / SUPER FREE SPINS 1 / SUPER FREE SPINS 2", "scalesPaytable": false },
    "superSpin1": { "betMultiplier": 400,   "vsNormal": 20,  "effect": "min 2 random WILDs every spin", "freeSpinsDisabled": true },
    "superSpin2": { "betMultiplier": 10000, "vsNormal": 500, "effect": "min 3 random WILDs every spin, one guaranteed multiplier >= 25x", "freeSpinsDisabled": true }
  },
  "buyCards": [
    { "name": "FREE SPINS",           "priceXBet": 100,  "grants": "standard FREE SPINS feature (7/12/15/20 ladder, sticky-vs-random choice)", "rtp": 0.9650 },
    { "name": "SUPER FREE SPINS 1",   "priceXBet": 500,  "grants": "SUPER BONUS FREE SPINS or ALL SUPER BONUS FREE SPINS, chosen at random", "rtp": 0.9650 },
    { "name": "SUPER FREE SPINS 2",   "priceXBet": 2500, "grants": "player picks sticky or random wilds; sticky = first spin guarantees a sticky wild with multiplier >= 25x, random = every spin guarantees 1 wild with multiplier >= 25x", "rtp": 0.9650 }
  ],
  "buyLadderRatio": [1, 5, 25],
  "buyDisabledWithAnte": null,
  "timingsMs": {
    "counterRollUpSmallWin": 524,
    "counterRollUpCurve": "linear, constant +0.33/+0.34 cash per 34.91 ms step, single clamped final step",
    "counterRollUpMeasured": { "fromCash": 0.60, "toCash": 6.20, "deltaXBet": 2.8, "ms": 524 },
    "counterRollUpRateXBetPerSec": 4.8,
    "payoutSubLineHoldAfterClamp": 908,
    "winPresentationTotal": 1431,
    "bigWinPlaqueRollCurve": "decelerating — 4.20 cash/s then 2.23 cash/s over the final 1.3 s",
    "frameStepUsedMs": 34.91,
    "sourceAvgFps": { "freispieleLang": 57.285, "introFreispielwahl": 57.152, "spezialwette": 57.331 },
    "resolutionLimitMs": 17.5
  },
  "winTiers": {
    "keyedTo": "base 20-coin bet, not the active total bet",
    "observed": { "MEGA!": 42, "SENSATIONAL!": 450 }
  },
  "waysCountObserved": [18, 72, 288, 400, 432, 540, 720, 729, 800, 2700, 117649],
  "presentation": {
    "bigWinPlaque": "bone-shaped plaque, red value, yellow tier word above, gold-coin rain, dimmed reels under a coloured wash",
    "waysDisplay": "purple MEGAWAYS plaque top-right, updates every spin",
    "winBreakdownLine": "<count>X <symbol> ZAHLT <base> x <multiplier> = <total> AUF <n> WEGEN",
    "subLineSwap": ["FREISPIELE UEBRIG n", "AUSZAHLUNG $y", "win breakdown"],
    "featureTriggerScreen": "GRATULATION! / IHR GEWINN / n / FREE SPINS, click anywhere to continue",
    "choiceScreen": "FREE SPINS WAEHLEN, two wooden signboards",
    "cutscene": "full-screen dogs running through gold coins",
    "introScreen": "volatility badge 3/5 + 3-dot pagination + NICHT MEHR ANZEIGEN checkbox",
    "modeSignalling": "background repaint only — day / dusk / red wash, same reel geometry",
    "spinSpeeds": ["Normal", "Schneller Spin", "Turbo-Spin"],
    "hyperplayButton": true
  }
}
```

## 10. GAPS

| Missing | Where it would be settled |
|---|---|
| **Minimum reel height.** Only "bis zu 7 Symbole" is printed. Observed ways of 18 forces at least three 1-tall reels, but the floor is not stated. | Rules page 1 (`…_spielregeln_01_symbole-auszahlungen-wild-gewinnwege.png`) — the sentence would sit beside the 117649 statement. It does not. Needs a long ways-counter sample to bound empirically. |
| **Spin count for SUPER BONUS FREE SPINS.** Every other feature prints its 7/12/15/20 ladder; this one does not. | Rules page 3 (`…_spielregeln_03_super-bonus-freispiele-maxwin.png`), first paragraph. Genuinely absent from the printed text. |
| **Whether ANTE / SUPER SPIN disables the bonus buy.** | Rules page 4 (`…_spielregeln_04_spezialeinsaetze-bonuskauf-drei-stufen.png`). Not stated. The `FEATURE KAUFEN` rail button stayed visible with `ANTE-EINSATZ AKTIV` and `SUPER-SPIN 1 AKTIV` `[EXT: spezialwette @ 00:16, 01:20]`, but clickability was never tested on camera. |
| **What HYPERPLAY does.** Named as a HUD button on page 6 with no rules text anywhere. | Rules page 6 (`…_spielregeln_06_so-wird-gespielt-ui-elemente.png`) names it; no page defines it. Would need the in-game HYPERPLAY panel opened. |
| **Full win-tier ladder and thresholds.** Only `MEGA!` (42× base bet) and `SENSATIONAL!` (450× base bet) were captured. | A long recording with several win sizes; each tier banner is a single frame to catch. |
| **Wild-multiplier probability weights** across `1/2/3/5/10/25/100/1000`, and the appearance rate of wilds per spin per mode. | Not published on any screen. Only obtainable as an observed distribution from a very long recording. |
| **Natural trigger frequency** (1-in-N) for BONUS and SUPER BONUS, base and ante. | Not published. |
| **Base-vs-feature RTP split**, and the split across the four feature types. | Not published. |
| **Composition of the "spezielle Walzen"** used in every feature — only their existence is stated, four times. | Rules pages 2 and 3 assert them; no page describes them. |
| **Reel-stop cadence, anticipation behaviour on the 3rd BONUS, feature-trigger freeze duration, sticky-wild landing pop, cutscene length.** | Each needs its own full-rate window; the single 2.5 s window in this pass was spent on the counter roll-up. |
| **Whether the paytable page itself was captured in normal mode.** The conversion is anchored on three independent $2.00 readings and on two in-play breakdown lines that reproduce the printed per-way values at 400× and 10 000× bet multipliers, so the risk is low — but the page was not observed with the HUD visible. | A capture of the rules page with the `EINSATZ` field un-occluded. |
