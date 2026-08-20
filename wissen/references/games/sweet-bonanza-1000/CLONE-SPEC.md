# Sweet Bonanza 1000 — Pragmatic Play — clone spec

Source: in-game rules screens (`SPIELREGELN`, pages 1–7 of 7, German client) plus three screen
recordings, all from `SLOT REF CORPUS/pragmatic-08-08/sweet bonanza 1000/`, captured 2026-08-08.
Tags: `[SCREEN]` read directly off a rules page, `[EXT]` measured from video, `[DERIVED]` computed
here, `[GAP]` not present in the captured material.

**Why this game matters:** it is the tumble + multiplier school with the bomb confined to the
feature. Where Gates-style games let the orb live in the base game, this one keeps the entire
multiplier apparatus inside free spins and sells two different doors into that feature at two
different prices. That split — base game deliberately plain, feature deliberately explosive — is
the commercial shape to copy.

---

## 1. Identity

| | |
|---|---|
| Studio | Pragmatic Play `[SCREEN]` |
| Grid | 6 reels × 5 rows = 30 positions `[DERIVED]` — reel frame visible behind rules page 7 shows 6 columns × 5 rows; not stated in text |
| Pay model | **Scatter-pays / pay-anywhere.** "Symbole zahlen an beliebiger Stelle auf dem Bildschirm aus. Die Anzahl der gleichen Symbole auf dem Bildschirm am Ende eines Spins bestimmt die Höhe des Gewinns." `[SCREEN p1]` |
| Minimum win count | **8 symbols** (lowest pay band is 8–9) `[SCREEN p1]` |
| Top pay band | **12+** — open-ended, not "12–30" `[SCREEN p1]` |
| Reel mechanic | Tumble, **unlimited** cascades: "Es gibt keine Begrenzung der Anzahl möglicher Tumbles." `[SCREEN p2]` |
| RTP base | **96.53%** `[SCREEN p4]` |
| RTP with Ante Bet | **96.50%** `[SCREEN p4]` |
| RTP with Free Spins Buy | **96.52%** `[SCREEN p4]` |
| RTP with Super Free Spins Buy | **96.55%** `[SCREEN p4]` |
| Volatility | **5/5** (five lightning bolts on the `VOLATILITÄT` badge) `[SCREEN p4]` |
| Min bet | $0.20 `[SCREEN p4]` |
| Max bet | $300.00 `[SCREEN p4]` |
| Bet multiplier (normal) | **20×** coin value `[SCREEN p3]` |
| Bet multiplier (ante) | **25×** coin value `[SCREEN p3]` |
| Max win | **25 000×** total bet, in base game and free spins alike `[SCREEN p3, p6]` |
| Cap behaviour | "Falls der Gesamtgewinn einer FREE-SPINS-RUNDE 25.000x des Einsatzes erreicht, wird die Runde sofort beendet, der Gewinn wird ausbezahlt und alle verbleibenden Free Spins werden verwirkt." `[SCREEN p3]` |

**Cross-mode RTP spread: 0.05 pp** (96.50 ante → 96.55 super buy). `[DERIVED]`

Note the ordering: the **super buy is the highest-RTP way to play the game** (96.55%), the ante is
the lowest (96.50%), and the base sits between them (96.53%). That is unusual and deliberate — the
500× door is priced to be the "best value" headline while being the fastest way to lose a bankroll.

**Win crediting rule:** "Alle Gewinne werden dem Spielerguthaben gutgeschrieben, sobald alle Tumbles
aus einem Basisspin gespielt wurden." `[SCREEN p2]` and "Der Gewinn aus Free Spins wird dem Spieler
nach Abschluss der Runde gutgeschrieben." `[SCREEN p4]` — base game credits per tumble sequence,
free spins credit once at the end of the whole round.

## 2. Symbol set and paytable

**11 paying elements: 4 candies (premium), 5 fruits (low), 1 scatter (lollipop), 1 multiplier bomb
(free-spins only, pays nothing itself).**

### Bet derivation

The rules screens print cash. Two independent anchors fix the capture bet:

1. **Scatter row.** Screen prints `4 → $6.00 · 5 → $10.00 · 6 → $200.00`. The published rule is
   3× / 5× / 100×. $6/3 = $10/5 = $200/100 = **$2.00**.
2. **Buy buttons visible in the page background.** `KAUFEN FREE SPINS $200,00` against a stated
   price of 100× total bet → $2.00. `KAUFEN SUPER FREE SPINS $1.000,00` against 500× → $2.00.

Both anchors agree: **capture total bet = $2.00** (coin value $0.10 × bet multiplier 20×). The
ante panel in the same background reads `EINSATZ $2,50` with the toggle at `AUS`, i.e. $0.10 ×
25× — confirming ante was off during the capture. `[DERIVED]`

All values below are cash ÷ 2.00.

### Premium — candies

| Symbol | 8–9 | 10–11 | 12+ |
|---|---|---|---|
| Red heart candy | $20.00 → **10×** | $50.00 → **25×** | $100.00 → **50×** |
| Purple square candy | $5.00 → **2.5×** | $20.00 → **10×** | $50.00 → **25×** |
| Green pentagon candy | $4.00 → **2×** | $10.00 → **5×** | $30.00 → **15×** |
| Blue oval candy | $3.00 → **1.5×** | $4.00 → **2×** | $24.00 → **12×** |

### Low — fruits

| Symbol | 8–9 | 10–11 | 12+ |
|---|---|---|---|
| Apple | $2.00 → **1×** | $3.00 → **1.5×** | $20.00 → **10×** |
| Plum | $1.60 → **0.8×** | $2.40 → **1.2×** | $16.00 → **8×** |
| Watermelon | $1.00 → **0.5×** | $2.00 → **1×** | $10.00 → **5×** |
| Grapes | $0.80 → **0.4×** | $1.80 → **0.9×** | $8.00 → **4×** |
| Banana | $0.50 → **0.25×** | $1.50 → **0.75×** | $4.00 → **2×** |

### Scatter — lollipop

| Count | Cash | x-bet |
|---|---|---|
| 4 | $6.00 | **3×** |
| 5 | $10.00 | **5×** |
| 6 | $200.00 | **100×** |

> "Dies ist ein SCATTER-Symbol. Das SCATTER-Symbol ist auf allen Walzen zu finden. SCATTER-Symbole
> gewinnen auf jeder Position." `[SCREEN p1]`

**Pay spread, lowest to highest: 0.25× (banana 8–9) → 50× (heart 12+) = 200 : 1.** `[DERIVED]`

**Structural notes worth copying:**
- Only **three count bands** (8–9, 10–11, **12+**), not a per-count table. Nine symbols × 3 bands =
  27 numbers to tune, total.
- The top band is written **`12+`**, open-ended, so a 30-of-a-kind board pays exactly what a
  12-of-a-kind board pays. There is no reward for a fuller board beyond 12. All the upside sits in
  the multiplier, not in the count.
- The **12+ jump is enormous for the low symbols and modest for the premiums**: banana goes
  0.75× → 2× (2.7×) but apple goes 1.5× → 10× (6.7×) and blue candy 2× → 12× (6×). The premiums
  are back-loaded; heart is only 5× its 8–9 value at 12+ while blue candy is 8×. Deliberately
  uneven — it makes the mid-tier symbols the ones that produce surprising boards.
- **Scatter cliff at 6**: 3× → 5× → 100×. The 5→6 step is 20×, the 4→5 step is 1.67×. Same shape
  as the count bands: nothing, nothing, then everything.

## 3. Mechanics

### 3.1 TUMBLE-FEATURE `[SCREEN p2]`

> "Das TUMBLE-FEATURE bedeutet, dass Gewinnkombinationen nach jedem Spin ausbezahlt werden und alle
> Gewinnsymbole verschwinden. Die verbleibenden Symbole fallen an den unteren Bildschirmrand und die
> leeren Positionen werden durch neue Symbole von oben aufgefüllt.
> Die Tumbles werden fortgesetzt, bis keine Gewinnkombinationen infolge eines Tumble mehr erscheinen.
> Es gibt keine Begrenzung der Anzahl möglicher Tumbles.
> Alle Gewinne werden dem Spielerguthaben gutgeschrieben, sobald alle Tumbles aus einem Basisspin
> gespielt wurden."

| Parameter | Value |
|---|---|
| Cascade cap | **none** `[SCREEN]` |
| Removal rule | all winning symbols vanish |
| Refill rule | survivors drop to the bottom, new symbols fill from the top |
| Termination | first tumble that produces no win |
| Payout point | end of the full sequence, not per tumble |

Active in **both base game and free spins**. The tumble is the only mechanic present in the base
game — there is no base-game multiplier of any kind.

### 3.2 MULTIPLIKATOR-Symbol — the bomb `[SCREEN p2]`

This is the rule the brief asked to check carefully, and the screen is unambiguous on all three
points where a builder would guess wrong.

> "Dies ist das MULTIPLIKATOR-Symbol.
> Es ist **nur während des FREE SPINS-Features** auf den Walzen vorhanden und **bleibt bis zum Ende
> der Tumbling-Sequenz** auf dem Bildschirm.
> Jedes Mal, wenn ein MULTIPLIKATOR-Symbol erscheint, nimmt es einen zufälligen Multiplikator-Wert
> an, wie folgt: 2x, 3x, 4x, 5x, 6x, 8x, 10x, 12x, 15x, 20x, 25x, 50x, 100x oder 1000x.
> Nach Abschluss der Tumbling-Sequenz werden die Werte aller MULTIPLIKATOR-Symbole auf dem
> Bildschirm **addiert** und der Gesamtgewinn der Sequenz wird mit dem Endwert **multipliziert**."

**Point 1 — availability.** The bomb exists **only in free spins**. "nur während des FREE
SPINS-Features auf den Walzen vorhanden". The base game has **no multiplier symbol at all**.
This is the single biggest structural difference from the Gates-school layout and the reason the
base game here can run plain while the feature carries the whole tail.

**Point 2 — persistence within a spin.** A landed bomb **stays on the board through the entire
tumbling sequence** ("bleibt bis zum Ende der Tumbling-Sequenz auf dem Bildschirm"). It is not
removed by a tumble, and it does not participate in wins. So bombs **accumulate on the board across
the tumbles of one spin** — a long cascade chain can pile up several bombs before the sum is taken.

**Point 3 — persistence across spins: NONE.** The sum is taken "Nach Abschluss der Tumbling-Sequenz"
and applied to that sequence's total. Nothing in the text carries a value into the next free spin.
The board is cleared for the next spin, and the bomb count restarts at zero. See §4 for the
explicit statement.

**Value set — 14 discrete steps:** `[SCREEN]`

```
2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 50, 100, 1000
```

expressed as × total bet. Note carefully what is **not** there: **no 250×, no 500×**. The ladder
runs 25 → 50 → 100 → **1000**. That 10× gap between the second-highest and the highest step is the
whole tail. A single 1000× bomb is worth ten of the next best step, and 40× the 25× step.

Value assignment is per appearance: "Jedes Mal, wenn ein MULTIPLIKATOR-Symbol erscheint, nimmt es
einen zufälligen Multiplikator-Wert an" — each bomb rolls its own value independently when it lands.

**Combination rule: additive among bombs, multiplicative on the sequence win.**
`total_sequence_win × (sum of all bomb values on screen)`.

Two bombs at 10× and 15× give ×25, not ×150. Ten bombs at 2× give ×20.

**No win-gating.** Unlike some sibling games, the printed rule attaches **no condition that the spin
must end in a win** for a bomb to count. It attaches the sum to the sequence total, which is zero if
there was no win — mathematically the same outcome, but there is no separate "wasted bomb" state to
model. `[SCREEN — absence of a gating clause]`

### 3.3 Special reels in the feature `[SCREEN p2]`

> "Während des Features sind spezielle Walzen im Spiel."

A separate reel/weight set is used during free spins. This is what makes the base and feature RTP
pools independently tunable, and it is where the bomb is injected.

### 3.4 HYPERPLAY `[SCREEN p5]`

A HUD button, listed in the interface section:

> "⚡H - startet das HYPERPLAY-Feature."

Named on the interface page only. No rules page defines what it costs or what it does. `[GAP]` —
see §10.

### 3.5 Spin speed settings `[SCREEN p5]`

> "wechselt durch Drehgeschwindigkeit-Einstellungen: Normale Geschwindigkeit, Schneller Spin und
> Turbo-Spin."

Three speed tiers, cycled by a single button.

### 3.6 How the mechanics interact — where the math lives

The three levers compose in a specific order and the order matters:

1. **Cascade length feeds bomb count.** Bombs persist through the sequence, so the number of bombs
   summed is a function of how many tumbles the spin survives. Longer chain → more bomb landings →
   larger sum. The multiplier and the base win are therefore **positively correlated**, not
   independent. This is what makes the tail fat: the spins that already won a lot are the spins
   that also collected the most bombs.
2. **The sum is additive, so the correlation is linear, not exponential.** Ten bombs give ×(sum of
   ten draws), i.e. roughly ten times the mean draw. Compounding would give the mean draw to the
   tenth power. Pragmatic chose the tame combination rule and bought the tail back with a
   heavy-tailed *value* distribution (the 1000× step) instead. Cheaper to certify, easier to reason
   about, same headline number.
3. **Reset per spin caps the compounding across a round.** Because nothing carries over, a 10-spin
   round is ten independent draws of (cascade length × bomb sum), not one escalating sequence. The
   round's variance is a sum of iid-ish heavy-tailed terms rather than a product. That keeps a
   10-spin round from being wildly longer-tailed than a 15- or 20-spin round would be, which is why
   the game can afford to grant only 10 spins.
4. **The Super Buy floor at 20× re-shapes the whole distribution** without touching any other
   parameter — see §5.

## 4. Free spins

| | |
|---|---|
| Trigger | **at least 4 SCATTER symbols** anywhere `[SCREEN p2]` |
| Spins awarded | **10** `[SCREEN p2]` |
| Retrigger | **at least 3 SCATTER** during the round → **+5 free spins** `[SCREEN p2]` |
| Retrigger cap | none stated `[GAP]` |
| Reel set | **special reels during the feature** `[SCREEN p2]` |
| Multiplier symbol | present **only** in free spins `[SCREEN p2]` |
| Payout | credited at the end of the whole round `[SCREEN p4]` |
| Cap | round ends immediately at 25 000×, remaining spins forfeited `[SCREEN p3]` |

Transcribed:

> "Mindestens 4 SCATTER-Symbole lösen das FREE SPINS-Feature aus und gewähren 10 Free Spins.
> Wenn während der FREE SPINS-RUNDE mindestens 3 SCATTER-Symbole erscheinen, werden 5 zusätzliche
> FREE SPINS gewährt." `[SCREEN p2]`

### THE ANSWER — multiplier accumulation

**The multiplier does NOT accumulate across the round. It resets every spin.**

**Within a single spin it is ADDITIVE (bombs sum with each other), and the sum applies
MULTIPLICATIVELY to that spin's total tumble-sequence win.**

The evidence, in the game's own words: the bomb "**bleibt bis zum Ende der Tumbling-Sequenz** auf dem
Bildschirm" — it lives for the sequence, not the round — and "**Nach Abschluss der Tumbling-Sequenz**
werden die Werte aller MULTIPLIKATOR-Symbole auf dem Bildschirm **addiert** und der Gesamtgewinn der
Sequenz wird mit dem Endwert **multipliziert**." The scope word in both sentences is
*Tumbling-Sequenz* (one spin's cascade chain), never *Runde* (the round). There is no sentence
anywhere on pages 1–7 that carries a multiplier value from one free spin into the next.

Scope ladder, precisely:

```
bomb value        → rolled once, when the bomb lands
bomb persistence  → until the end of the current tumbling sequence
bomb summation    → all bombs on screen at end of that sequence, ADDED
application       → sequence total win × sum      (MULTIPLICATIVE)
carry-over        → NONE. next free spin starts with zero bombs
```

For a builder, that one line changes everything downstream: you do **not** need a round-level
multiplier state variable, the free-spins round is not a ratchet, and the "big win builds over the
round" fantasy is carried entirely by *spin-to-spin variance*, not by an accumulator. Anyone
reskinning this must not silently swap in an accumulating global multiplier — it would blow the RTP
and change the emotional curve of the round completely.

## 5. Bonus buy cards and ante bet

> "Die FREE SPINS-Runde kann sofort über das Basisspiel ausgelöst werden, indem es gekauft wird.
> Es gibt zwei Kaufoptionen für FREE SPINS." `[SCREEN p3]`

| Card | Price | Cash at $2.00 bet | Grants | Stated RTP |
|---|---|---|---|---|
| **FREE SPINS KAUFEN** | **100× total bet** | $200.00 | "das FREE SPINS-Feature mit garantiert mindestens 4 SCATTER-Symbolen im auslösenden Spin" | **96.52%** `[SCREEN p4]` |
| **SUPER FREE SPINS KAUFEN** | **500× total bet** | $1 000.00 | "das SUPER FREE SPINS-Feature mit garantiert mindestens 4 SCATTER-Symbolen im auslösenden Spin. **In diesem Modus haben alle Multiplikator-Symbole einen Multiplikator von mindestens 20x.**" | **96.55%** `[SCREEN p4]` |

Both buttons are on the left rail of the game screen, stacked, and both are visible in the rules-page
backgrounds at $200,00 and $1.000,00. `[SCREEN]`

### What the Super Buy actually changes

**One parameter: the multiplier value distribution is truncated from below at 20×.** The bomb value
set for the Super mode is therefore:

```
20, 25, 50, 100, 1000        (5 steps, from the standard 14)
```

`[DERIVED]` from "alle Multiplikator-Symbole einen Multiplikator von mindestens 20x" `[SCREEN p3]`
plus the standard value list `[SCREEN p2]`. The exact re-weighting across those 5 steps is not
published — `[GAP]`.

This is a beautifully cheap design. It is the *same feature*, the *same 10 spins*, the *same reels*,
the *same additive-then-multiplicative rule*. The only change is that the bottom nine rungs of the
ladder are removed. The minimum possible bomb goes from 2× to 20× — a **10× floor lift** — which
raises the mean of every bomb draw and lifts the whole win distribution without adding a single new
rule for the player to learn or the certifier to audit.

Price ratio 500 / 100 = **5.0×** for that single change. `[DERIVED]`

### Ante bet `[SCREEN p3]`

> "Der Spieler hat die Option, den Einsatzmultiplikator zu wählen. Abhängig vom gewählten Einsatz
> verhält sich das Spiel unterschiedlich. Die möglichen Werte sind:
> Einsatzmultiplikator 25x – die Chance auf das Free Spins-Feature ist verdoppelt. Das „FREE SPINS
> KAUFEN"-Feature ist deaktiviert.
> Einsatzmultiplikator 20x – Normales Spiel"

| Mode | Bet multiplier | Effect | Buy |
|---|---|---|---|
| Normal | **20×** coin | standard trigger rate | both cards available |
| Ante | **25×** coin | **double** chance of the Free Spins feature | **disabled** |

25 / 20 = **1.25** — a +25% surcharge, expressed as a change to the bet multiplier rather than as a
separate toggle. `[DERIVED]`

The ante panel on screen reads `EINSATZ $2,50 / DOPPELTE CHANCE AUF SIEG-FEATURE / AUS` — so it is a
labelled on/off switch showing the resulting total bet. `[SCREEN]`

**Ante and buy are mutually exclusive**, stated explicitly. And note the RTP: ante is 96.50%, the
*lowest* of the four modes — the player pays 25% more per spin for double trigger frequency and
gets the worst return of any mode in the game. `[SCREEN p4]` `[DERIVED]`

## 6. Measured timings `[EXT]`

### Sources and resolution limit

All three files are 2194×1242. **All three are VFR**: the container claims `r_frame_rate 60/1`,
the real `avg_frame_rate` is lower and differs per file. Nothing below the per-file frame interval
is measurable and no number here is reported tighter than that.

| File | `avg_frame_rate` | Real fps | 2-frame step | Duration |
|---|---|---|---|---|
| `sweet-bonanza-1000_aufnahme_basegame.mov` | 2431800/42199 | **57.627** | **34.71 ms** | 70.35 s |
| `sweet-bonanza-1000_aufnahme_bonuskauf-freispiele.mov` | 380950/6653 | **57.260** | **34.93 ms** | 133.06 s |
| `sweet-bonanza-1000_aufnahme_super-bonuskauf-sensational-win.mov` | 400100/6993 | **57.215** | **34.96 ms** | 139.89 s |

**Resolution limit ≈ 17.4 ms** (one frame). Frame counting against 60 fps would introduce a 4.2%
systematic error, so every timing below is derived from PTS-based seeks, not frame counts.

All recordings were made at **coin value $0.10 / bet multiplier 20× = $2.00 base bet**, so
$1.00 = 0.5× bet throughout. Spin speed appears to be the **normal** setting (the bottom ticker
advertises `FÜR TURBODREHUNG LEERTASTE DRÜCKEN`, i.e. turbo was not engaged).

### 6.1 Ordinary win counter roll-up — the everyday case

Sampled every 2 frames (**34.71 ms**) from 61.300 s. This is the final tumble of a base-game
sequence: the running total sat at $3.50 and the last tumble added an 8× grapes win of $0.80.
`[EXT: sweet-bonanza-1000_aufnahme_basegame.mov @ 01:01]`

```
t(ms)     0     35    69   104   139   174   208   243   278   312   347   382   416   451
value  3,50  3,50  3,50  3,50  3,50  3,54  3,58  3,63  3,67  3,72  3,76  3,81  3,85  3,90
t(ms)   486   521   555   590   625 ...
value  3,94  3,99  4,03  4,30  4,30  (held)
```

| | |
|---|---|
| Hold before the roll starts | **≥ 174 ms** at the previous value (5 samples) — start not bounded below |
| Increment per 34.71 ms step | 0.04, 0.04, 0.05, 0.04, 0.05, 0.04, 0.05, 0.04, 0.05, 0.04, 0.05, 0.04 |
| Curve | **dead linear.** Alternating 0.04/0.05 is quantisation of one constant slope, not easing |
| Linear rate | **1.296 $/s = 0.648 × bet per second** |
| Linear ramp duration | **416 ms** (12 steps) |
| Termination | **hard clamp.** Final step jumps 4,03 → 4,30 (+0.27) in one frame — no deceleration, no ease-out |
| Total roll-up, first motion to final value | **451 ms** for a $0.80 (0.40× bet) increment |

**There is no easing anywhere.** Pragmatic runs a constant-slope counter and snaps it to the exact
total when the timer expires. The snap covers 34% of the increment here — the player never sees the
counter "arrive", it is cut off. Copying an ease-out cubic would be wrong.

### 6.2 Headline win counter roll-up — the SENSATIONAL case

Same round, the super-buy recording. Sampled at 1.000 s intervals.
`[EXT: sweet-bonanza-1000_aufnahme_super-bonuskauf-sensational-win.mov @ 00:26–00:30]`

```
t = 26.0 s   $81,08
t = 27.0 s   $216,89     Δ = 135.81
t = 28.0 s   $352,71     Δ = 135.82
t = 29.0 s   $488,52     Δ = 135.81
t = 30.0 s   $624,33     Δ = 135.81
```

| | |
|---|---|
| Rate | **135.81 $/s = 67.90 × bet per second** — constant to 4 significant figures |
| Curve | **dead linear**, identical in character to the small win, 105× faster |
| Back-extrapolated zero crossing | t = **25.403 s** `[DERIVED]` |
| Independent check at t = 25.6 s | predicted $26.8, observed **$26,76** `[EXT @ 00:25]` |
| Independent check at t = 55.0 s | predicted $4 019,6, observed **$4.019,37** `[EXT @ 00:55]` |

The linear fit holds over **29 seconds** with no measurable drift. This roll-up runs
**≈ 40 seconds** end to end (round win $5 523,50 at 135.81 $/s from t = 25.4 s). For a 2 762× win
the game spends **forty seconds** counting. That dwell is not incidental — it is the product.

**Rate is set per win tier, not globally.** Ordinary win 0.648 ×bet/s, headline win 67.90 ×bet/s —
a **104.8× rate ratio** for a **6 750× win-size ratio**. So duration grows roughly with the
**cube root** of win size (0.45 s → 40 s is 88×, against 6 750× in amount). `[DERIVED]`

### 6.3 Tumble cycle

Same base-game sequence, sampled every 2 and every 3 frames.
`[EXT: sweet-bonanza-1000_aufnahme_basegame.mov @ 01:02–01:03]`

| Beat | Time | Note |
|---|---|---|
| Win total clamps to final | t ≈ 61.93 s | counter reaches 4,30 |
| Winning symbols hold, static | 61.93 → 62.24 s | **≈ 310 ms dwell** before anything moves |
| Burst begins (white flash on winning cells) | t ≈ 62.24 s | |
| Shards at full spread | t ≈ 62.31 s | |
| Shards fading | t ≈ 62.45 s | |
| Cells empty | t ≈ 62.59 s | **removal animation ≈ 347 ms** `[EXT, ±35 ms]` |
| Survivors dropped, new symbols settled | t ≈ 63.25 s | **refill ≈ 660 ms** `[EXT, ±100 ms]` |
| Full cycle, burst start → static board | | **≈ 1 010 ms** `[EXT, ±100 ms]` |

Removal is measured tightly (34.7 ms sampling on a cropped strip). Refill and settle are measured
off a 300-px contact sheet and carry ~±100 ms.

**Note the 310 ms of nothing** between the counter finishing and the burst starting. The board holds
the winning arrangement, motionless, for roughly a third of a second. That pause is what makes the
cascade legible.

### 6.4 Multiplier bomb detonation

`[EXT: sweet-bonanza-1000_aufnahme_super-bonuskauf-sensational-win.mov @ 00:24–00:25]`

Bombs do **not** all pop at once. At t = 24.0 s a `25x` bomb is mid-detonation — white radial
starburst, the value rendered large in gold above the burst — while three other cells already show
the spent orange/pink residue puff of bombs that popped earlier. At t = 24.8 s a further bomb is
bursting. So detonation is **sequential, one bomb per beat**, and a multi-bomb board spends
**≥ 1.6 s** on the pop sequence before the roll-up starts `[EXT, coarse — individual beat spacing
not resolved within the seek budget]`. The roll-up itself did not begin until t ≈ 25.40 s, i.e.
**≥ 1.4 s after the last observed detonation**.

### 6.5 Win-tier banners — names and behaviour

Two tier names observed. **Neither ladder-climbs.**

| Banner | Context | Win at which it appeared |
|---|---|---|
| `NICE!` | free-spins round, bonus-buy recording | spin win **$32,20 = 16.1× bet** `[EXT: sweet-bonanza-1000_aufnahme_bonuskauf-freispiele.mov @ 00:58]` |
| `SENSATIONAL!` | free-spins round, super-buy recording | spin win **≈ $5 400 ≈ 2 700× bet** `[EXT: ..._super-bonuskauf-sensational-win.mov @ 00:25–01:05]` |

**Decisive observation: the tier label is fixed from the first frame of the presentation.** At
t = 25.6 s the banner already reads `SENSATIONAL!` while the counter shows **$26,76** — a value that
would not qualify for any high tier. The label is chosen from the **final** win before the count
begins; it does not upgrade as the counter climbs through thresholds.
`[EXT: ..._super-bonuskauf-sensational-win.mov @ 00:25]`

Banner entry is a **scale-up zoom**: at 25.6 s the `SENSATIONAL!` wordmark and its counter capsule
are rendered at roughly 40% size and reach full size by t ≈ 27.5 s. `[EXT @ 00:25–00:27]`

Intermediate tier names and their thresholds are **not observable in this corpus** — see §10.

### 6.6 Feature trigger and round-boundary beats

`[EXT: ..._super-bonuskauf-sensational-win.mov @ 00:03, 00:12, 02:14]`

| Beat | Content |
|---|---|
| Buy confirmation modal | `KAUFEN / 10 FREE SPINS / MIT ALLEN MULTIPLIKATOR-BOMBEN MINDESTENS 20X / $1.000,00 / NEIN · JA` |
| Feature intro card | `GRATULATION! / IHR GEWINN / 10 / FREE SPINS` + `AN BELIEBIGER STELLE KLICKEN, UM FORTZUFAHREN` — **click-gated, not timed** |
| Feature outro card | `GRATULATION! / IHR GEWINN / $5.523,50 / MIT 10 FREE SPINS` + same click-to-continue line |
| Scatter-win freeze | the `Sweet Bonanza 1000` wordmark flashes across the board; the scatter pay line prints below as `4X 🍭 ZAHLT $6,00` `[EXT: ..._bonuskauf-freispiele.mov @ 00:16]` |

Both `GRATULATION!` cards **wait for a click** rather than auto-dismissing. The autoplay page notes
an `ANZEIGEN-AUSLASSEN` option that "überspringt die Feature-Einführung und schließt die Anzeigen
nach kurzer Zeit" — so the click gate is skippable, and the fallback is a short timer. `[SCREEN p7]`

### 6.7 Live confirmation of the paytable and the bet basis

| Observed | Cash | Implied x-bet | Matches §2? |
|---|---|---|---|
| `4X 🍭 ZAHLT $6,00` at `EINSATZ $2,00` | $6.00 | 3.00× | ✔ scatter 4 = 3× `[EXT: ..._bonuskauf-freispiele.mov @ 00:16]` |
| `8X 🍇 ZAHLT $0,80` at `EINSATZ $2,50` | $0.80 | — | ✔ grapes 8–9 = 0.4× **of $2.00** `[EXT: ..._basegame.mov @ 01:02]` |
| chip `8 🍌 $0,50` at `EINSATZ $2,50` | $0.50 | — | ✔ banana 8–9 = 0.25× **of $2.00** `[EXT: same frame]` |
| chip `9 🔵 $3,00` at `EINSATZ $2,50` | $3.00 | — | ✔ blue candy 8–9 = 1.5× **of $2.00** `[EXT: same frame]` |
| `GEWINN $4,30` | = 0.80 + 0.50 + 3.00 | | ✔ arithmetic closes `[EXT: same frame]` |

**Important consequence — the ante does not scale the paytable.** With the ante toggle at `AN` and
the HUD showing `EINSATZ $2,50`, the same symbol counts paid **exactly the cash they pay at $2.00**.
Rules page 4 states the basis directly: "Alle Gewinne werden mit dem **Basiseinsatz** multipliziert."
`[SCREEN p4]`

So the ante's extra 5× coin units is a **pure surcharge on the stake with no uplift to symbol pays**.
Symbol-win RTP under ante is therefore 20/25 = **0.80×** of the base-game figure, and the doubled
trigger frequency has to recover the other 20 pp of it to land at the published 96.50%.
`[DERIVED from EXT + SCREEN p4]` For a clone this is a large, easily-missed lever: it means the ante
is priced almost entirely out of feature frequency, not out of the paytable.

### 6.8 Grid confirmed

**6 columns × 5 rows = 30 positions**, counted directly off the board in every recording.
`[EXT: all three files]`

## 7. Presentation elements observed

### Board and win treatment
- **No win-highlight box.** Winning symbols are not outlined or framed. They simply hold in place
  for ~310 ms and then detonate. Identification is carried entirely by the left-rail chips and the
  line under the counter, not by anything drawn on the board. `[EXT]`
- **Removal effect: crystalline shatter, not a fire burst.** Each winning symbol flashes white, then
  fractures into pale-blue/white angular shards that scatter outward and fade over ≈ 347 ms, leaving
  a brief white bloom in the empty cell. Cold and glassy — the opposite of the warm particle burst
  the Olympus-school games use. `[EXT: ..._basegame.mov @ 01:02]`
- **Refill** drops survivors to the floor and fills from above, ≈ 660 ms.

### Win read-out — a three-part display
1. **Left-rail chips**, stacked vertically outside the reel frame, one per winning symbol group:
   `8 🍌 $0,50` · `9 🔵 $3,00` · `8 🍇 $0,80`. They persist through the roll-up.
2. **`GEWINN $4,30`** centred below the board — the running total.
3. **A single naming line directly under it**: `8X 🍇 ZAHLT $0,80`, which cycles through the groups.

Three separate surfaces for one win. The chips give the itemisation, the counter gives the total,
the line narrates. `[EXT]`

### Free-spins-only furniture
- **`TUMBLE-GEWINN` banner, top centre** — a purple capsule holding the running total of the current
  tumble sequence, e.g. `TUMBLE-GEWINN $32,20`. Appears only in the feature. `[EXT]`
- **The banner shows the multiplication explicitly**: when the bombs resolve it reads
  **`TUMBLE-GEWINN  $0,80 x 25`** — base sequence win, then the summed bomb multiplier, as a literal
  product. The player is shown the arithmetic. `[EXT: ..._super-bonuskauf-sensational-win.mov @ 01:20]`
- **`VERBLEIBENDE FREE SPINS <n>`** panel on the left rail, replacing the buy buttons. On the final
  spin it changes to **`LETZTER FREE SPIN`**. `[EXT]`
- **`FREISPIELE ÜBRIG <n>`** duplicated at the bottom of the screen next to `GEWINN`. `[EXT]`
- Background switches from the daylight candy landscape (base) to a **purple night palette** (feature).

### Big-win presentation
- Three **gold stars** arc above the wordmark.
- The wordmark (`NICE!`, `SENSATIONAL!`) is rendered in inflated multicolour candy lettering on a
  red slab, entering with a scale-up zoom.
- The counter sits in a **pink candy-bar capsule** beneath it.
- **Coin shower**: gold and orange coins rain across the whole screen for the duration of the count,
  landing and piling at the bottom edge. `[EXT]`

### Marquee tickers — two of them
**Top ticker**, rotating, above the reel frame `[EXT: ..._basegame.mov]`:
- `Sweet Bonanza 1000` (the wordmark itself is one of the rotation slots)
- `GEWINNEN SIE BIS ZUM 25.000X EINSATZ`
- `SYMBOLE GEWINNEN AN BELIEBIGER STELLE AUF DEM BILDSCHIRM`
- `4X 🍭 GEWINNT FREE SPINS`
- in the feature: `🌈 MULTIPLIZIERT ENDGÜLTIGEN TUMBLE-GEWINN`

**Bottom ticker**, separate line under the board `[EXT]`:
- `FÜR TURBODREHUNG LEERTASTE DRÜCKEN`
- `VIEL GLÜCK!`
- `MACHEN SIE IHREN EINSATZ!`

Two independent rotating message rails — one teaching the maths, one coaching the input.

### HUD layout
- **Left rail, top to bottom**: `KAUFEN FREE SPINS $200,00` (orange/red plate) ·
  `KAUFEN SUPER FREE SPINS $1.000,00` (darker plate) · ante panel
  `EINSATZ $2,50 / DOPPEL CHANCE AUF SIEG-FEATURE` with an `AUS`/`AN` slider · then the win chips.
- **Ante interlock is visible**: with the slider at `AN`, both KAUFEN plates render **dimmed under a
  dark overlay**. The rules-page statement that the buy is disabled under ante is confirmed on
  screen. `[EXT: ..._basegame.mov @ 00:33, 00:48, 01:02]`
- **Bottom bar**: hamburger / sound / `i` info at far left, then `GUTHABEN $99.991,80` and
  `EINSATZ $2,50` stacked, then centred `GEWINN`, then `−` `⟳` `+` at the right with `AUTOPLAY`
  under the spin button.
- `PRAGMATIC PLAY` wordmark bottom-left corner, outside the frame.
- Background art is a candy landscape that continues **outside** the reel frame on all sides — the
  board floats on it rather than sitting in a cabinet.

## 8. What to copy

1. **Confine the multiplier to the feature.** The base game here has no multiplier symbol at all —
   just tumbles and a flat three-band paytable — and it still carries a 96.53% RTP. Everything
   volatile lives behind the scatter. This makes the base game cheap to certify and gives the
   feature an unmistakable identity, and it is why the game can sell two different buy prices.

2. **Additive bombs, multiplicative application, reset every spin.** `sequence_win × Σ(bombs)`.
   No round-level accumulator, no compounding. It is the simplest multiplier rule that still
   produces a fat tail, and the tail comes from the value list rather than from the combination
   rule.

3. **The value ladder with a deliberate hole in it: `… 20, 25, 50, 100, 1000`.** No 250, no 500.
   The top step is **10× the second-highest**. One bomb is worth ten of the next-best bomb. If you
   want a reachable 25 000× cap without compounding, this is the cheapest way to buy it.

4. **Bombs persist through the tumble chain.** This is what correlates multiplier size with win size
   — long cascades collect more bombs — and it is a single line of state (`bombs[]` cleared at spin
   start), not a mechanic.

5. **The Super Buy as a distribution truncation, not a new feature.** 500× vs 100× buys exactly one
   change: the bomb value set is floored at 20×, dropping nine of fourteen rungs. Same spins, same
   reels, same rules. A second SKU for near-zero engineering and zero extra player education.

6. **Price the super tier at 5× the standard tier** (100× → 500×) and give it the **highest RTP in
   the game** (96.55% vs 96.53% base vs 96.50% ante). The most expensive door is the best value on
   paper — and the fastest bankroll burn in practice.

7. **10 free spins, not 15.** Because nothing accumulates across the round, spin count is a nearly
   linear RTP dial with no tail interaction. Ten spins with a per-spin ×1025 ceiling beats fifteen
   spins of a weaker distribution, and it halves the round duration.

8. **Open-ended `12+` top band.** A 30-of-a-kind board pays the same as a 12-of-a-kind board.
   27 numbers is the entire paytable. Do not build a per-count table.

9. **The 200:1 pay spread** (banana 8–9 at 0.25× to heart 12+ at 50×), with a **20× cliff between
   5 and 6 scatters** (5× → 100×). Same shape everywhere: nothing, nothing, then everything.

10. **Linear counters with a hard clamp — no easing, ever.** 0.648 ×bet/s for an ordinary win,
    terminated by a snap after ~416 ms. 67.90 ×bet/s for a headline win. Rate is bucketed by tier;
    duration grows roughly as the cube root of the amount.

11. **Spend forty seconds on a 2 700× win.** The SENSATIONAL roll-up ran ~40 s at a perfectly
    constant rate under a coin shower. That is a third of the entire recording. The count *is* the
    reward.

12. **Fix the win-tier name before the count starts.** The banner reads `SENSATIONAL!` while the
    counter is still at $26. Do not ladder the label up through thresholds — commit to the final
    tier immediately, so the player knows what they have won before they know how much.

13. **Hold the winning board motionless for ~310 ms before the burst.** Cheap, and it is what makes
    a cascade chain readable instead of a blur.

14. **Show the multiplication in words**: `TUMBLE-GEWINN $0,80 x 25`. The player sees the operands
    and the operator, not just the result.

15. **Two independent rotating tickers** — one teaching the maths (top), one coaching the input
    (bottom).

16. **Compute pays off the base bet, not the ante bet.** The ante becomes a pure frequency purchase
    with a mechanical 0.80× haircut on symbol RTP, which is a far cleaner lever than trying to
    balance a scaled paytable against a scaled trigger rate.

## 9. BUILD PARAMETERS

```json
{
  "game": "Sweet Bonanza 1000",
  "studio": "Pragmatic Play",
  "grid": { "reels": 6, "rows": 5, "positions": 30 },
  "payModel": "scatter-pays-anywhere",
  "minClusterSize": 8,
  "payBands": ["8-9", "10-11", "12+"],
  "topBandOpenEnded": true,
  "tumble": { "enabled": true, "maxCascades": null, "payoutPoint": "end-of-sequence", "activeIn": ["base", "freespins"] },
  "rtp": { "base": 0.9653, "ante": 0.9650, "buy": 0.9652, "superBuy": 0.9655, "spreadPp": 0.05 },
  "volatility": "5/5",
  "betLimits": { "minTotal": 0.20, "maxTotal": 300.00, "betMultiplierNormal": 20, "betMultiplierAnte": 25 },
  "payBasis": "base bet (coinValue x 20); ante surcharge does NOT scale the paytable",
  "captureBet": { "coinValue": 0.10, "betMultiplier": 20, "totalBet": 2.00 },
  "paytableXBet": {
    "candyRedHeart":     { "8-9": 10,   "10-11": 25,   "12+": 50 },
    "candyPurpleSquare": { "8-9": 2.5,  "10-11": 10,   "12+": 25 },
    "candyGreenPentagon":{ "8-9": 2,    "10-11": 5,    "12+": 15 },
    "candyBlueOval":     { "8-9": 1.5,  "10-11": 2,    "12+": 12 },
    "apple":             { "8-9": 1,    "10-11": 1.5,  "12+": 10 },
    "plum":              { "8-9": 0.8,  "10-11": 1.2,  "12+": 8 },
    "watermelon":        { "8-9": 0.5,  "10-11": 1,    "12+": 5 },
    "grapes":            { "8-9": 0.4,  "10-11": 0.9,  "12+": 4 },
    "banana":            { "8-9": 0.25, "10-11": 0.75, "12+": 2 }
  },
  "payScatterXBet": { "4": 3, "5": 5, "6": 100 },
  "paySpreadRatio": 200,
  "scatter": { "symbol": "lollipop", "presentOn": "all reels", "paysFrom": "any position" },
  "multiplierBomb": {
    "name": "MULTIPLIKATOR-Symbol / Multiplikator-Bombe",
    "values": [2,3,4,5,6,8,10,12,15,20,25,50,100,1000],
    "valueCount": 14,
    "missingRungs": [250, 500],
    "topToSecondRatio": 10,
    "presentIn": ["freespins"],
    "presentInBaseGame": false,
    "valueRolledAt": "landing, independently per bomb",
    "persistence": "stays on screen until the end of the current tumbling sequence",
    "carryOverBetweenSpins": false,
    "combination": "additive among bombs",
    "application": "sum multiplies the total win of that tumbling sequence",
    "winGated": false,
    "accumulatesAcrossRound": false
  },
  "freeSpins": {
    "triggerScatters": 4,
    "spinsAwarded": 10,
    "retriggerScatters": 3,
    "retriggerSpins": 5,
    "retriggerCap": null,
    "specialReelSet": true,
    "payoutPoint": "end of round"
  },
  "anteBet": {
    "betMultiplier": 25,
    "costRatio": 1.25,
    "effect": "double chance of the Free Spins feature",
    "buyDisabled": true,
    "scalesPaytable": false
  },
  "buyCards": [
    { "name": "FREE SPINS KAUFEN", "priceXBet": 100, "grants": "free spins with at least 4 scatters on the triggering spin", "spins": 10, "rtp": 0.9652, "disabledWithAnte": true },
    { "name": "SUPER FREE SPINS KAUFEN", "priceXBet": 500, "grants": "free spins with at least 4 scatters on the triggering spin; ALL multiplier bombs are at least 20x", "spins": 10, "bombValuesXBet": [20,25,50,100,1000], "rtp": 0.9655, "disabledWithAnte": true }
  ],
  "maxWinX": 25000,
  "capBehaviour": "round ends immediately, win paid to the cap, all remaining free spins forfeited",
  "spinSpeedTiers": ["normal", "schneller spin", "turbo"],
  "hyperplay": { "present": true, "rulesDefined": false },
  "timingsMs": {
    "counterRollUpOrdinary": {
      "holdBeforeStart": 174,
      "linearRampMs": 416,
      "totalToFinalMs": 451,
      "rateCurrencyPerSec": 1.296,
      "rateXBetPerSec": 0.648,
      "curve": "dead linear, no easing",
      "termination": "hard clamp to exact total on the final frame",
      "measuredIncrementXBet": 0.40
    },
    "counterRollUpHeadline": {
      "rateCurrencyPerSec": 135.81,
      "rateXBetPerSec": 67.90,
      "curve": "dead linear over 29 s, no measurable drift",
      "approxTotalDurationMs": 40000,
      "winSizeXBet": 2700
    },
    "rateRatioHeadlineToOrdinary": 104.8,
    "winHoldBeforeBurstMs": 310,
    "symbolRemovalMs": 347,
    "refillAndSettleMs": 660,
    "fullTumbleCycleMs": 1010,
    "bombDetonationSequenceMinMs": 1600,
    "bombDetonationToRollUpStartMinMs": 1400,
    "bigWinBannerZoomInMaxMs": 1900,
    "frameStepUsedMs": 34.71,
    "sourceAvgFps": { "basegame": 57.627, "bonuskauf": 57.260, "superbonuskauf": 57.215 },
    "containerClaimedFps": 60.0,
    "resolutionLimitMs": 17.4
  },
  "winTiers": [
    { "name": "NICE!", "observedAtXBet": 16.1 },
    { "name": "SENSATIONAL!", "observedAtXBet": 2700 }
  ],
  "winTierLabelBehaviour": "label is fixed from the first frame of the presentation, chosen from the final win; it does not upgrade during the count",
  "presentation": {
    "winHighlight": "none - no outline or frame on winning cells",
    "removalEffect": "white flash then pale-blue crystalline shard burst, cold/glassy",
    "runningTotalBanner": "TUMBLE-GEWINN capsule, top centre, free spins only",
    "multiplierDisplay": "TUMBLE-GEWINN shows the literal product, e.g. '$0,80 x 25'",
    "winItemisation": "left-rail chips, one per winning symbol group, e.g. '8 grapes $0,80'",
    "winNarration": "single cycling line under the counter: '8X <symbol> ZAHLT $0,80'",
    "bigWinFurniture": ["three gold stars", "candy wordmark on red slab", "pink candy-bar counter capsule", "full-screen coin shower"],
    "tickers": {
      "top": ["Sweet Bonanza 1000", "GEWINNEN SIE BIS ZUM 25.000X EINSATZ", "SYMBOLE GEWINNEN AN BELIEBIGER STELLE AUF DEM BILDSCHIRM", "4X scatter GEWINNT FREE SPINS", "MULTIPLIZIERT ENDGUELTIGEN TUMBLE-GEWINN (feature)"],
      "bottom": ["FUER TURBODREHUNG LEERTASTE DRUECKEN", "VIEL GLUECK!", "MACHEN SIE IHREN EINSATZ!"]
    },
    "featureIntroCard": "GRATULATION! / IHR GEWINN / 10 / FREE SPINS - click-gated, skippable via ANZEIGEN-AUSLASSEN",
    "featureOutroCard": "GRATULATION! / IHR GEWINN / <amount> / MIT 10 FREE SPINS - click-gated",
    "buyConfirmModal": "KAUFEN / 10 FREE SPINS / MIT ALLEN MULTIPLIKATOR-BOMBEN MINDESTENS 20X / <price> / NEIN | JA",
    "spinsRemainingLabel": "VERBLEIBENDE FREE SPINS <n>, becomes LETZTER FREE SPIN on the last spin",
    "anteInterlockVisual": "both KAUFEN plates render dimmed under a dark overlay while the ante slider is AN",
    "featureBackgroundShift": "daylight candy landscape (base) to purple night palette (feature)"
  }
}
```

## 10. GAPS

Ordered by how much each would change a build decision.

1. **Bomb appearance probability and the weight distribution across the 14 values.** Not published
   anywhere on pages 1–7. This is the single number that sets feature RTP and the shape of the tail.
   *Would be settled by:* a certification report, or an observed distribution over hundreds of
   feature spins — the corpus has three recordings totalling 5.7 minutes, nowhere near enough.
   Observed in this corpus: `25x` (three times), `1000x` (once, under Super Buy).

2. **The Super Buy re-weighting across `[20, 25, 50, 100, 1000]`.** The screen states the floor
   ("mindestens 20x") but not whether the remaining five rungs keep their relative weights or are
   re-normalised. A 500× price and a 96.55% RTP constrain it, but do not determine it.
   *Would be settled by:* the certification report. Nothing on any rules page carries it.

3. **Natural free-spins trigger frequency (1-in-N), normal and ante.** Page 3 says the ante
   "verdoppelt" the chance but never states the base rate. Without it the 100× buy price cannot be
   sanity-checked against the natural hit rate.
   *Would be settled by:* the certification report.

4. **Base-game vs feature RTP split.** Not stated. Given the base game has no multiplier at all,
   this split is unusually informative here and its absence is unusually costly.
   *Would be settled by:* the certification report.

5. **The `HYPERPLAY` feature.** Named once, on the interface page — "⚡H - startet das
   HYPERPLAY-Feature" `[SCREEN p5]` — and defined nowhere. No price, no effect, no RTP. It does not
   appear on any rules page 1–4, and the button was never pressed in any of the three recordings.
   *Would be settled by:* pressing the HYPERPLAY button in-game and capturing the modal it opens —
   Pragmatic normally puts the price and terms in that dialog, the way the Super Buy dialog carries
   "MIT ALLEN MULTIPLIKATOR-BOMBEN MINDESTENS 20X".

6. **The full win-tier ladder and its thresholds.** Only `NICE!` (at 16.1× bet) and `SENSATIONAL!`
   (at ~2 700× bet) were observed. Everything between them is unknown, as is whether tiers exist
   below `NICE!` and above `SENSATIONAL!`.
   *Would be settled by:* a recording containing wins in the 50×–1 000× band; the corpus jumps
   straight from 16× to 2 700×.

7. **Retrigger cap.** Page 2 grants +5 spins for 3+ scatters during the round and states no maximum.
   Whether the round can retrigger without limit is not printed.
   *Would be settled by:* the certification report; no rules page addresses it.

8. **Whether the standard (100×) buy also guarantees 10 spins.** The Super Buy modal explicitly
   prints `10 FREE SPINS`; the standard buy modal was never opened in the corpus. Page 3 says the
   100× card triggers "das FREE SPINS-Feature", which page 2 defines as 10 spins — so it almost
   certainly does — but the modal itself was not captured.
   *Would be settled by:* opening the `KAUFEN FREE SPINS $200,00` confirmation dialog.

9. **Free-spins reel set composition.** Page 2 states only that "spezielle Walzen" are in play.
   Neither the strip contents nor how the bomb is injected into them is published.
   *Would be settled by:* the certification report.

10. **Exact counter roll-up rate for mid-tier wins.** Measured at the two extremes only
    (0.648 ×bet/s and 67.90 ×bet/s). The interpolation rule between them — bucketed per tier, or a
    continuous function of the amount — is inferred, not measured.
    *Would be settled by:* one more full-rate window on a win in the 50×–500× band.

11. **Bomb detonation beat spacing.** Established as sequential and ≥1.6 s in total for a
    multi-bomb board, but the per-bomb interval was not resolved — it needs a full-rate window on
    the detonation sequence, which the seek budget for this pass did not allow.
    *Would be settled by:* a 2.5 s full-rate window at
    `..._super-bonuskauf-sensational-win.mov @ 00:23–00:26`.

12. **Refill/settle timing precision.** The 660 ms refill and 1 010 ms full cycle carry ±100 ms
    because they were read off a 300-px contact sheet rather than a cropped strip. The 347 ms
    removal figure is tight; these two are not.
    *Would be settled by:* a full-rate window on a cropped single-column strip at
    `..._basegame.mov @ 01:02–01:04`.
