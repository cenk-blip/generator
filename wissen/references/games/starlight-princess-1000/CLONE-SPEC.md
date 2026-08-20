# Starlight Princess 1000 — Pragmatic Play — clone spec

Source: the in-game rules screens (`SPIELREGELN`, German client, Seite 1/7 … 7/7) and the two
recordings in `C:\Users\noski\Desktop\SLOT REF CORPUS\pragmatic-08-08\starlight princess 1000\`,
captured 2026-08-08.

Tags: `[SCREEN]` read directly off a rules page · `[EXT]` measured from video ·
`[DERIVED]` computed here from tagged values · `[GAP]` not present in any captured source.

Sources read in full:

| File | Content |
|---|---|
| `…_spielregeln_01_symbole-auszahlungen-scatter.png` | pay model sentence, 9-symbol paytable, scatter |
| `…_spielregeln_02_tumble-feature-multiplikator-herzen.png` | TUMBLE-FEATURE, multiplier hearts, value set, base combination rule |
| `…_spielregeln_03_freispiele-antebet-bonuskauf.png` | FREISPIELREGELN, ANTE BET, FREE SPINS KAUFEN |
| `…_spielregeln_04_volatilitaet-rtp-einsatzlimits.png` | volatility, three RTPs, bet limits |
| `…_spielregeln_05_so-wird-gespielt-ui-elemente.png` | HUD element legend, HYPERPLAY |
| `…_spielregeln_06_einstellungen-einsatzmenue-maxwin-cap.png` | settings, bet menu, max-win cap behaviour |
| `…_spielregeln_07_autoplay.png` | autoplay, skip-screens option; grid visible in background art |
| `…_aufnahme_basegame.mov` | 2174×1254, 80.05 s, VFR — container `60/1`, real `avg_frame_rate` **57.656** |
| `…_aufnahme_bonuskauf-freispiele.mov` | 2174×1254, 139.29 s, VFR — container `60/1`, real `avg_frame_rate` **57.611** |

---

## 1. Identity

| | |
|---|---|
| Studio | Pragmatic Play `[SCREEN]` (`PRAGMATIC PLAY` wordmark bottom-left of the client `[EXT]`) |
| Grid | **6 reels × 5 rows = 30 positions** `[SCREEN]` — the top pay band is `12 - 30`, so 30 is the whole board; the 6×5 lattice is visible in the Seite 7/7 background art and in every video frame `[EXT]` |
| Pay model | **Scatter-pays / pay-anywhere.** "Symbole gewinnen an beliebiger Stelle auf dem Bildschirm. Die Gesamtanzahl des gleichen Symbols auf dem Bildschirm am Ende eines Spins bestimmt die Höhe des Gewinns." `[SCREEN]` |
| Minimum win count | **8 symbols** `[SCREEN]` (lowest pay band is `8 - 9`) |
| Pay bands | **three only: 8–9 / 10–11 / 12–30** `[SCREEN]` |
| Reel mechanic | **TUMBLE-FEATURE**, unlimited cascades — "Es gibt keine Begrenzung der Anzahl möglicher Tumbles." `[SCREEN]` |
| Ways / lines | none — no paylines and no ways; count-anywhere only `[SCREEN]` |
| RTP, base | **96.50 %** — "Der theoretische RTP dieses Spiels beträgt 96.50%" `[SCREEN]` |
| RTP, Ante Bet | **96.50 %** — "Der RTP des Spiels beim Einsatz des ANTE BET beträgt 96.50%" `[SCREEN]` |
| RTP, Free Spins Buy | **96.49 %** — "Die RTP des Spiels beim Einsatz von FREE SPINS KAUFEN beträgt 96.49 %" `[SCREEN]` |
| **Cross-mode RTP spread** | **0.01 pp** (96.50 / 96.50 / 96.49) `[DERIVED]` |
| Volatility | **5 / 5** — `VOLATILITÄT` badge shows five lightning bolts `[SCREEN]` |
| Min bet | **$0.20** (`MINIMALEINSATZ: $0,20`) `[SCREEN]` |
| Max bet | **$300.00** (`MAXIMALEINSATZ: $300,00`) `[SCREEN]` |
| Max win | **15 000 × total bet** `[SCREEN]` — also printed in the in-game marquee as `GEWINNEN SIE BIS ZUM 15,000 X EINSATZ` `[EXT]` |
| Cap behaviour | "Der maximale Gewinnbetrag ist auf das 15000x-fache des Einsatzes begrenzt. Falls der Gesamtgewinn einer Runde das 15000x-fache des Einsatzes erreicht, wird die Runde umgehend beendet, der Gewinn bis zur Deckelung ausbezahlt und alle verbleibenden Features beendet." `[SCREEN]` |
| Bet structure | bet is a **bet multiplier × coin value**; the ante changes the multiplier, not a surcharge line `[SCREEN]` — `20×` normal, `25×` ante |
| Win crediting | free-spins winnings credited **after the round completes**, not per spin: "Der Gewinn aus Free Spins wird dem Spieler nach Abschluss der Runde gutgeschrieben." `[SCREEN]` |

## 2. Symbol set and paytable

**11 symbol roles:** 4 crowned medallions (premiums), 5 cut gems (lows), 1 scatter, 1 multiplier
symbol (rendered in 5 art variants). `[SCREEN]`

### Bet derivation — three independent anchors, all giving total bet **$2.00**

1. **Direct HUD reading.** The bottom bar prints `EINSATZ $2,00` while the ante toggle reads `AUS`
   `[EXT: starlight-princess-1000_aufnahme_basegame.mov @ 00:04]`. This alone fixes the capture bet.
2. **Buy-price cross-check.** The left rail reads `FREE SPINS KAUFEN $200` in the same frames, and
   Seite 3/7 states the buy costs **100× the current total bet**. $200 / 100 = **$2.00** `[DERIVED]`.
3. **Ante cross-check.** With the toggle set to `AN` the same client shows `EINSATZ $2,50`
   `[EXT: basegame @ 00:54]`. 2.50 / 2.00 = 1.25 = 25× / 20×, exactly the two bet multipliers
   printed on Seite 3/7 `[DERIVED]`.

Every cash value on Seite 1/7 is therefore divided by **$2.00** to reach x-bet.

### Paytable, converted to × total bet

| # | Symbol (as drawn) | Role | 8–9 | 10–11 | 12–30 | printed cash (8–9 / 10–11 / 12–30) |
|---|---|---|---|---|---|---|
| 1 | Gold sun on red disc, crowned | premium H1 | **10×** | **25×** | **50×** | $20.00 / $50.00 / $100.00 |
| 2 | Gold heart on pink disc, winged | premium H2 | 2.5× | 10× | 25× | $5.00 / $20.00 / $50.00 |
| 3 | Crescent moon on purple disc, candles | premium H3 | 2× | 5× | 15× | $4.00 / $10.00 / $30.00 |
| 4 | Gold star on blue spiked disc | premium H4 | 1.5× | 2× | 12× | $3.00 / $4.00 / $24.00 |
| 5 | Red heart gem | low L1 | 1× | 1.5× | 10× | $2.00 / $3.00 / $20.00 |
| 6 | Blue kite-cut gem | low L2 | 0.8× | 1.2× | 8× | $1.60 / $2.40 / $16.00 |
| 7 | Green diamond-cut gem | low L3 | 0.5× | 1× | 5× | $1.00 / $2.00 / $10.00 |
| 8 | Teal round-cut gem | low L4 | 0.4× | 0.9× | 4× | $0.80 / $1.80 / $8.00 |
| 9 | Yellow hexagon gem | low L5 | **0.25×** | 0.75× | 2× | $0.50 / $1.50 / $4.00 |

`[SCREEN]` for the cash values, `[DERIVED]` for the x-bet column.

**Scatter — the Princess** (red-haired girl with a star wand, labelled `SCATTER`):

| count | x-bet | printed cash |
|---|---|---|
| 4 | **3×** | $6.00 |
| 5 | **5×** | $10.00 |
| 6 | **100×** | $200.00 |

"Dies ist ein SCATTER-Symbol. Das Symbol SCATTER befindet sich auf allen Walzen. SCATTER zahlt
sich an jeder Position aus." `[SCREEN]`
Confirmed live: the bought trigger spin landed 4 scatters and paid `GEWINN $6,00`
`[EXT: starlight-princess-1000_aufnahme_bonuskauf-freispiele.mov @ 00:12]`.

### Structure of the table

- **Pay spread, lowest to highest: 0.25× → 50× = 200 : 1.** `[DERIVED]`
- Per-band top-to-bottom ratio: 8–9 → **40 : 1**; 10–11 → **33.3 : 1**; 12–30 → **25 : 1**.
  The table *compresses* as counts grow. `[DERIVED]`
- The band-to-band jump is **inverted against symbol rank** `[DERIVED]`:

  | Symbol | 8–9 → 10–11 | 10–11 → 12–30 |
  |---|---|---|
  | Sun (H1) | ×2.5 | **×2.0** |
  | Heart medallion (H2) | ×4.0 | ×2.5 |
  | Moon (H3) | ×2.5 | ×3.0 |
  | Star (H4) | ×1.33 | **×6.0** |
  | Red heart gem (L1) | ×1.5 | **×6.67** |
  | Blue gem (L2) | ×1.5 | **×6.67** |
  | Green gem (L3) | ×2.0 | ×5.0 |
  | Teal gem (L4) | ×2.25 | ×4.44 |
  | Yellow gem (L5) | ×3.0 | ×2.67 |

  The top symbol only doubles into the 12–30 band while the mid symbols multiply by 6–6.7×.
  Big *low-symbol* counts — the thing tumbling actually produces — are where the value sits.
  This is a deliberate coupling of paytable shape to the cascade mechanic, and it is copyable
  on its own.
- Only **three bands over 23 possible counts (8…30)**. The 12–30 band is one flat number covering
  19 distinct counts. Far less surface to tune than a per-count table.

## 3. Mechanics

### 3.1 TUMBLE-FEATURE `[SCREEN]`

> "Das TUMBLE-FEATURE bedeutet, dass Gewinnkombinationen nach jedem Spin ausbezahlt werden und
> alle Gewinnsymbole verschwinden. Die verbleibenden Symbole fallen zum unteren Bildschirmrand und
> die leeren Felder werden mit Symbolen aufgefüllt, die von oben herabfallen."
>
> "Die Tumbles werden fortgesetzt, bis keine Gewinnkombinationen infolge eines Tumble mehr
> erscheinen. **Es gibt keine Begrenzung der Anzahl möglicher Tumbles.**"
>
> "Alle Gewinne werden dem Guthaben des Spielers gutgeschrieben, nachdem alle Drehungen aus einer
> Hauptdrehung gespielt wurden."

| Parameter | Value |
|---|---|
| Cascade cap | **none** `[SCREEN]` |
| Refill direction | remaining symbols fall down, empties refilled from above `[SCREEN]` |
| Credit point | end of the whole main-spin sequence, not per cascade `[SCREEN]` |
| Running display | `TUMBLE-GEWINN` pill banner, top centre, accumulates the **raw** (unmultiplied) sequence total `[EXT]` |

### 3.2 MULTIPLIKATOR symbols (the hearts) `[SCREEN]`

> "Es gibt Multiplikator-Symbole. Diese sind **auf allen Walzen vorhanden** und können **zufällig
> während Spins und Tumbles sowohl im Basisspiel als auch bei FREE SPINS erscheinen**.
> Wann immer ein MULTIPLIKATOR-Symbol erscheint, übernimmt es einen zufälligen Multiplikatorwert
> **zwischen 2x und 1000x**."

**Value set — 16 discrete steps, expressed as × total bet** `[SCREEN]`:

```
2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 50, 100, 250, 500, 1000
```

Top step is **500× the bottom step** — a heavy-tailed value ladder, not a linear one. `[DERIVED]`

**Art variants** shown on Seite 2/7: crowned winged hearts in **green, blue, pink, orange**, plus a
**purple star-orb** variant `[SCREEN]`. The rules do not state a value→colour mapping — see GAPS.
Observed live: a **green** winged heart carrying `2x`
`[EXT: bonuskauf-freispiele.mov @ 02:03]`.

### 3.3 Combination rule — base game `[SCREEN]`

> "Wenn die Tumbling-Sequenz endet, werden die Werte aller MULTIPLIKATOR-Symbole auf dem Bildschirm
> **addiert** und der Gesamtgewinn der Sequenz wird mit dem Endwert **multipliziert**."

So in the base game: multipliers are **additive among themselves**, and their **sum multiplies the
whole cascade chain once, at the end**. There is no compounding and no carry between spins.
The printed base-game rule contains **no "must end in a win" condition** — that condition appears
only in the free-spins rule (§4). Whether an orb on a dead base spin is simply irrelevant (no win
to multiply) or is explicitly discarded is not distinguishable from the text.

### 3.4 How the mechanics interact — the money path, verified numerically `[EXT]` `[DERIVED]`

Observed on one free-spins sequence:

| Moment | Display | Source |
|---|---|---|
| Sequence running | `TUMBLE-GEWINN $7,10`, `GEWINN $77,70`, badge `2x` | `[EXT: bonuskauf-freispiele.mov @ 02:03]` |
| Sequence ends | `TUMBLE-GEWINN $7,10 x 4` | `[EXT: bonuskauf-freispiele.mov @ 02:06]` |
| After roll-up | `GEWINN $99,00`, badge `4x` | `[EXT: bonuskauf-freispiele.mov @ 02:08]` |

$99.00 − $77.70 = **$21.30 = $7.10 × 3**, i.e. the sequence's raw $7.10 was already inside the
running total and the multiplier added the remaining ×3, for a total contribution of
$7.10 × 4 = $28.40. **The applied multiplier was exactly 4.** `[DERIVED]`

Two things fall out of that, and both are implementation-load-bearing:

1. **The running win counter accumulates raw, unmultiplied cascade wins.** The multiplier is
   applied once at sequence end, and the counter then rolls up by (M − 1) × sequence total.
   Build the counter that way or the numbers will not reconcile on screen.
2. **The total multiplier went 2 → 4 by adding a 2× heart.** Additive, not multiplicative.
   (Multiplicative would have given 2 × 2 = 4 here as well, but the base-game rule printed on
   Seite 2/7 says "addiert" explicitly, and the free-spins rule says "hinzugefügt" — added.)

### 3.5 HYPERPLAY `[SCREEN]` `[GAP]`

Seite 5/7 lists a HUD button: "⏩H – startet das HYPERPLAY-Feature." No rules page in this capture
describes what HYPERPLAY does, what it costs, or whether it interacts with the ante or the buy.
Recorded here as a named element only. See GAPS.

## 4. Free spins

### 4.1 Rules as printed `[SCREEN]`

> **FREISPIELREGELN.** "Das FREE SPINS-FEATURE wird gewährt, wenn **4 oder mehr SCATTER-Symbole**
> an beliebiger Stelle auf dem Bildschirm erscheinen. Die Runde beginnt mit **15 Free Spins**."
>
> "Wann immer während der FREE SPINS-Runde ein MULTIPLIKATOR-Symbol erscheint **und der Spin in
> einem Gewinn endet**, wird der MULTIPLIKATOR-Wert dem **Gesamtmultiplikator hinzugefügt**. Wann
> immer in der gesamten Dauer der Runde ein neues MULTIPLIKATOR-Symbol erscheint und zu einem
> Gewinn führt, wird auch der Gesamtmultiplikator genutzt, um den Gewinn zu multiplizieren."
>
> "Sobald **mindestens 3 SCATTER-Symbole** während der FREE-SPINS-RUNDE auftauchen, werden
> **5 zusätzliche Free Spins** gewährt."
>
> "In Freispielrunden kommen **spezielle Walzen** ins Spiel."

| Parameter | Value | Tag |
|---|---|---|
| Trigger | **4+ scatters anywhere** | `[SCREEN]` |
| Spins per trigger | **15** — flat, no scaling by scatter count | `[SCREEN]` |
| Retrigger | **3+ scatters during the round → +5 spins** | `[SCREEN]` |
| Retrigger cap | none stated | `[SCREEN]` / `[GAP]` |
| Separate free-spins reel set | **yes, explicitly stated** ("spezielle Walzen") | `[SCREEN]` |
| Trigger pay | scatter pay is awarded on top: 4→3×, 5→5×, 6→100× | `[SCREEN]` |
| Round crediting | whole round credited to balance at the end | `[SCREEN]` |

### 4.2 THE DECISION LINE — accumulation model

> **The free-spins multiplier ACCUMULATES across the whole round. It does NOT reset per spin.
> It is ADDITIVE — each new multiplier symbol's value is ADDED to a persistent round total, and
> that running total then MULTIPLIES each subsequent winning spin.**

Evidence, in order of strength:

- Rule text: "wird der MULTIPLIKATOR-Wert dem **Gesamtmultiplikator hinzugefügt**" — *added to the
  total multiplier* `[SCREEN]`.
- The client renders that total as a persistent gold star badge on the left rail labelled
  **`GESAMTMULTIPLIKATOR`**, which read `2x` at 02:03 and `4x` at 02:09 of the same round
  `[EXT: bonuskauf-freispiele.mov @ 02:03, @ 02:09]`.
- The cash reconciles at exactly ×4 (§3.4) `[DERIVED]`.

**Gating condition:** the multiplier value is only added **if the spin ends in a win**
("und der Spin in einem Gewinn endet") `[SCREEN]`. A multiplier heart landing on a dead free spin
contributes nothing. This is a real, cheap RTP lever and it is easy to miss when cloning.

**Contrast the two modes** — this is the whole shape of the game:

| | Base game | Free spins |
|---|---|---|
| Scope | one tumble sequence | the entire round |
| Accumulation | on-screen multipliers summed at sequence end | persistent running total across all spins |
| Persistence | resets every spin | persists until the round ends |
| Operator | additive among themselves, sum multiplies the sequence | additive into a round total, total multiplies each winning spin |
| Win gating | not stated on the rules page | **explicit: only if the spin ends in a win** |

The tail lives in free spins: a random sum of heavy-tailed draws (2…1000) accumulated over a random
number of spins, applied multiplicatively to every subsequent win. That is the structure that
reaches 15 000×.

## 5. Bonus buy cards and ante bet

### 5.1 Buy cards

**One card only.** `[SCREEN]` — no multi-tier buy menu appears on any rules page, and the client
shows a single left-rail button `FREE SPINS KAUFEN $200` at total bet $2.00 `[EXT: basegame @ 00:04]`.

| Card | Price | Grants | Stated RTP |
|---|---|---|---|
| **FREE SPINS KAUFEN** | **100 × total bet** `[SCREEN]` | free-spins round triggered immediately; **guaranteed 4 SCATTER symbols on the triggering spin** `[SCREEN]` → 15 free spins + the 4-scatter pay of 3× | **96.49 %** `[SCREEN]` |

> "Die FREE SPINS-RUNDE kann sofort im Basisspiel ausgelöst werden, indem sie für den 100x
> aktuellen Gesamteinsatz gekauft wird. Wenn das 25x-Ante-Feature aktiviert ist, wird das
> FREE SPINS KAUFEN-Feature deaktiviert. Beim Kauf des FREE SPINS-Features erscheinen garantiert
> 4 SCATTER-Symbole im auslösenden Spin." `[SCREEN]`

Buy economics: pay 100×, expect 96.49× back; the cap is 15 000×, so **buy-price-to-cap = 150 : 1**
`[DERIVED]`. Live confirmation of the card working exactly as printed: at 00:02 the base game shows
the buy button, at 00:06 the left rail reads **`BONUS AKTIV`**, and at 00:12 the award panel reads
`GRATULATION / SIE GEWINNEN / 15 / FREE SPINS` with `GEWINN $6,00` (= the 4-scatter pay, 3×) on the
bottom bar `[EXT: bonuskauf-freispiele.mov @ 00:02, 00:06, 00:12]`.

### 5.2 Ante bet

> **ANTE BET.** "Der Spieler hat die Option, den Einsatzmultiplikator zu wählen. Abhängig vom
> gewählten Einsatz verhält sich das Spiel unterschiedlich. Die möglichen Werte sind:
> **Einsatzmultiplikator 25x** – Doppelte Chance, Free Spins auf natürliche Weise zu gewinnen. Es
> tauchen mehr SCATTER-Symbole auf den Walzen auf. Das FREE-SPINS-KAUF-FEATURE ist deaktiviert.
> **Einsatzmultiplikator 20x** – Es besteht die Möglichkeit, eine FREE-SPINS-RUNDE zu kaufen, indem
> der 100x Wert des Einsatzes bezahlt wird." `[SCREEN]`

| Mode | Bet multiplier | Cost vs normal | Effect | Buy |
|---|---|---|---|---|
| Normal | **20×** | 1.00 | — | **available**, 100× |
| Ante | **25×** | **1.25** `[DERIVED]` | **double** natural free-spins chance; **more scatters on the reels** | **disabled** `[SCREEN]` |

The ante is expressed as a *change to the bet multiplier*, not as a surcharge toggle. In the client
it is a purple left-rail panel showing the resulting total bet and a switch reading `AUS` / `AN`
with the caption **"DOPPEL… CHANCE AUF SIEG FEATURE"** — at 520 px downscale the middle word is not
crisply resolvable, so the exact wording is not certified `[EXT: basegame @ 00:04, 00:54]`. Bet
observed switching **$2.00 ↔ $2.50** in the bottom bar as the switch flips, confirming 20× ↔ 25×
over a $0.10 coin `[EXT: basegame @ 00:04 vs 00:54]`.

**Ante and buy are mutually exclusive** `[SCREEN]`. Stacking two trigger-frequency boosts would
break the RTP band; both directions of the exclusion are stated on the page.

### 5.3 What the flat ante RTP implies `[DERIVED]` — estimate, not a reading

Ante RTP equals base RTP exactly (96.50 % / 96.50 %) while the stake rises 25 % and the natural
trigger rate doubles. Writing R_base and R_fs for the expected returns per normal spin:

```
normal:  (R_base  + R_fs)      / 20 = 0.9650
ante:    (R_base' + 2·R_fs)    / 25 = 0.9650
⇒ R_base' = 1.25·R_base − 0.75·R_fs
```

If the ante leaves the base-game return essentially unchanged (R_base' ≈ R_base), then
**R_base = 3·R_fs**, i.e. the free-spins feature carries **≈ 25 % of total RTP** — roughly
**24.1 pp** of the 96.50 %, with the base game carrying **≈ 72.4 pp**.

Chaining that to the buy: the bought round returns 96.49× for a 100× spend, so if the natural
round is worth about the same, the natural trigger rate is ≈ 0.2413 / 96.49 ≈ **1 in 400 spins**
normal and ≈ **1 in 200** with the ante. Assumptions: exactly 2× frequency, unchanged base-game
return, natural round value ≈ bought round value. Treat as an order-of-magnitude target for tuning,
not as a published number.

## 6. Measured timings `[EXT]`

**Method and limits.** Both recordings are **variable frame rate**: the container advertises
`r_frame_rate = 60/1`, but real `avg_frame_rate` is **57.611 fps** (bonus buy file) and
**57.656 fps** (base game file). Frames were therefore never counted against 60. Sampling was done
every 2nd frame → **34.72 ms** per step (bonus file) and **34.69 ms** (base file). The hard
resolution limit is one frame ≈ **17.4 ms**; nothing below that is measurable from these files, and
nothing below the stated sampling interval is claimed. Where a value was bracketed by discrete
seeks rather than a continuous window, the bracket is given instead of a point value.

### 6.1 Win-counter roll-up — the primary measurement

One continuous full-rate window, `GEWINN` field cropped, 71 samples at 34.72 ms
`[EXT: starlight-princess-1000_aufnahme_bonuskauf-freispiele.mov @ 02:06.6 – 02:09.1]`.

Displayed value, one sample per 34.72 ms:

```
77,70 ×17 (hold) → 78,31 → 79,53 → 80,71 → 81,89 → 83,11 → 84,29 → 86,08 → 87,26
→ 88,48 → 89,66 → 90,87 → 92,06 → 93,24 → 94,45 → 95,89 → 96,82 → 98,61 → 99,00 (clamp)
```

| | |
|---|---|
| Amount rolled | $77.70 → $99.00 = **$21.30 = 10.65 × total bet** |
| Duration, first changed frame → clamp | 17 steps = **590 ms** |
| Duration including the step off the hold | 18 steps = **625 ms** |
| Per-step increments | 0.61 · 1.22 · 1.18 · 1.18 · 1.22 · 1.18 · *1.79* · 1.18 · 1.22 · 1.18 · 1.21 · 1.19 · 1.18 · 1.21 · *1.44* · *0.93* · *1.79* · 0.39 |
| **Curve** | **linear** — modal step 1.18–1.22, dead flat. One half-size ease-in step (0.61) at the start and one short clamp step (0.39) at the end. Italicised steps are VFR sampling artefacts (a sampled pair spanning 3 rendered frames instead of 2), not easing. |
| Roll rate | ≈ **1.20 cash per 34.7 ms** = **34.6 cash/s** = **≈ 17.3 × bet per second** at $2.00 |

This is the same finding worth repeating in bold for a build team: **the counter does not ease in
and out. It ramps at a constant rate and clamps.** Only two frames of the whole 625 ms deviate by
design.

Whether the rate is fixed (so bigger wins roll longer) or the duration is fixed (so bigger wins
roll faster) cannot be settled from one sample — see GAPS.

### 6.2 Multiplier-application beat

Before the roll-up starts, the client holds `GEWINN $77,70` while `TUMBLE-GEWINN` displays
`$7,10 x 4` — the multiplication is *shown* before it is *paid*. The hold ran for at least the
**17 sampled steps = ≥ 590 ms** captured inside the window and had already begun when the window
opened, so 590 ms is a **lower bound**
`[EXT: bonuskauf-freispiele.mov @ 02:06.6 – 02:07.19]`.

### 6.3 Round-end overlay and balance roll-up

| Event | Offset from win-counter clamp | Duration |
|---|---|---|
| Board dims for the `GRATULATION` overlay | +9 steps = **312 ms** | — |
| `GUTHABEN` (balance) begins rolling | +14 steps = **486 ms** | — |
| Balance roll $99 766.80 → $99 865.80 | — | 17 steps = **590 ms** |

`[EXT: bonuskauf-freispiele.mov @ 02:07.82 → 02:08.89]`. Note the balance roll-up runs **the same
590 ms** as the win roll-up over a different amount — weak evidence for a fixed-duration roll on the
balance field, in contrast to the fixed-rate win field. One sample each; not conclusive.

The `GRATULATION` total-win panel does **not** re-roll the amount — it appears already showing
`$99,00` `[EXT: bonuskauf-freispiele.mov @ 02:09.5, 02:12.5]`.

### 6.4 Win highlight dwell and tumble cycle — bracketed

Discrete seeks at 100–150 ms spacing, base game file. Resolution ±150 ms.

| Moment | Time | State |
|---|---|---|
| Win highlight held | 14.00 – 14.50 s | cyan glow frames lit, `GEWINN $2,50`, callout `9X ♥ ZAHLT $2,00` cycling |
| Highlight cleared | between 14.50 and **14.65 s** | frames gone, winning symbols still on the board, callout line gone |
| Removal burst at full intensity | **14.80 s** | white/cyan electric plasma bolts at each removed cell |
| Refill symbols visible | **14.95 s** | bursts fading to blue swirl, new symbols entering |
| Board settling | **15.10 s** | soft blue sparkle remnants, refill essentially complete |

`[EXT: starlight-princess-1000_aufnahme_basegame.mov @ 00:14.0 – 00:15.1]`

| | |
|---|---|
| Win-highlight dwell | **≥ 500 ms**, ends 14.50–14.65 s (start not bracketed — highlight already lit at 14.00 s) |
| Removal + refill, highlight-clear → settled | **≈ 300–450 ms**, bracketed at ±150 ms |

### 6.5 Feature trigger freeze

The award panel `GRATULATION / SIE GEWINNEN / 15 / FREE SPINS` is up at **00:12** with the trigger
pay `GEWINN $6,00` on the bottom bar, and carries the caption
`ZUM FORTFAHREN AUF BELIEBIGE STELLE DRÜCKEN` — it **waits for player input**, it does not
auto-dismiss on a timer (Seite 7/7 offers an `ANZEIGEN-AUSLASSEN` option that "closes the displays
after a short time" instead) `[EXT: bonuskauf-freispiele.mov @ 00:12]` `[SCREEN]`. Buy press →
award panel spanned roughly **6–10 s** including the triggering spin and its tumbles; the press
itself was not captured, so no tighter number is claimed.

### 6.6 Win-tier banners

**No named win-tier banner was observed at any point in either recording**, including on a round
total of $99.00 = **49.5 × total bet**, which was presented in the plain `GRATULATION` frame with no
tier wording `[EXT: bonuskauf-freispiele.mov @ 02:09.5]`. Tier names and thresholds are therefore
**not established** — see GAPS. Do not assume this game has none; assume it was not reached.

## 7. Presentation elements observed `[EXT]`

**Backgrounds and cast**
- Base game: bright blue sky with clouds; the Princess stands on the right of the reel frame in a
  gold/white winged costume, idling and reacting to wins.
- Free spins: the whole scene swaps to a **purple/magenta starfield nebula**, the Princess changes
  outfit, and a small **winged white cat mascot** appears at the top of the left rail. A full palette
  swap on feature entry, not just a tint.
- Reel frame is a heavy ornate gold picture frame in both modes.

**Reel-area feedback**
- **Win highlight**: winning cells are wrapped in a bright **cyan/white rounded-rectangle glow
  frame** drawn around the whole cluster footprint; non-winning symbols are simultaneously **dimmed**.
- **Removal effect**: **white-blue electric plasma bolts** — winning symbols are struck and shatter
  in lightning, then leave blue sparkle remnants while the refill drops. Electricity, not fire.
- Empty columns during a drop render as flat blue (base) / flat purple (free spins) panels.

**Banners and readouts**
- **`TUMBLE-GEWINN`** — persistent gold-framed pill, **top centre**, carrying the running raw total
  of the current cascade chain. At sequence end it re-renders as **`$7,10 x 4`**, showing the
  multiplication as a beat before the counter moves. Our own builds have no equivalent: the running
  total of a chain is invisible to the player.
- **`GESAMTMULTIPLIKATOR`** — gold star badge on the left rail in free spins, reading `2x`, `4x`, …
  Persistent, always on screen, labelled.
- **`VERBLEIBENDE FREE SPINS`** — pink orb counter on the left rail; the same number is repeated as
  `FREISPIELE ÜBRIG n` in the bottom message line.
- **Left-rail win list** — a stacked list of the current sequence's contributions, one row per
  winning symbol, e.g. `9 ♥ $2,00` / `8 ⬡ $0,50`, up to 5 rows. It is a live receipt for the
  cascade.
- **Bottom callout line** cycles per winning symbol: `9X ♥ ZAHLT $2,00`.
- **`FREE SPINS KAUFEN $200`** button, top of the left rail; swaps to **`BONUS AKTIV`** for the
  duration of a bought round.
- **Ante panel**: purple, shows the resulting total bet ($2.50) plus an `AUS`/`AN` switch.
- Bottom bar: `GUTHABEN` (balance) and `EINSATZ` (total bet), `+` / `−` around the spin button,
  `AUTOPLAY` at bottom right, `i` and hamburger at bottom left.

**Marquee ticker** — a rotating instructional strip along the very top edge, above the frame.
Strings captured verbatim:
`GEWINNEN SIE BIS ZUM 15,000 X EINSATZ` ·
`SYMBOLE GEWINNEN AN BELIEBIGER STELLE AUF DEM BILDSCHIRM` ·
`4X ⭐ ERHALTEN SIE GRATISDREHUNGEN` ·
`MULTIPLIZIERT DEN TUMBLE-GEWINN` ·
`STARTEN UND GEWINNEN!` · `VIEL GLÜCK!` · `FÜR TURBODREHUNG LEERTASTE DRÜCKEN`
It teaches the mechanic, advertises the cap, and fills dead time between spins.

**Modal panels** — one shared gold-framed magenta panel serves both feature moments:
- Award: `GRATULATION` / `SIE GEWINNEN` / `15` / `FREE SPINS`, caption
  `ZUM FORTFAHREN AUF BELIEBIGE STELLE DRÜCKEN`.
- Round end: `GRATULATION` / `SIE GEWINNEN` / `$99,00` / `IN 15 FREE SPINS`, with a golden star
  wand sweeping diagonally across the panel during the balance roll-up.

**HUD / settings** `[SCREEN]`
- Spin-speed button cycles **Normale Geschwindigkeit → Schneller Spin → Turbo-Spin**.
- **HYPERPLAY** button (undocumented, §3.5).
- `CREDIT`/`EINSATZ` fields toggle between coin view and cash view on click.
- Settings menu: `INTRO-ANZEIGE` (intro screen on/off), `UMGEBUNG` (ambience+music), `TONEFFEKTE`,
  `SPIELVERLAUF` (game history).
- Bet menu shows the bet multiplier and total bet in **both coins and cash**, with separate
  `EINSATZ` and `MÜNZWERT` fields.
- Keyboard: **space and enter** start and stop rounds; space is also advertised as the turbo trigger.
- Autoplay panel with an `ANZEIGEN-AUSLASSEN` option that skips the feature intro and auto-closes
  panels.

## 8. What to copy

1. **The paytable's inverted band jump.** Top symbol only ×2.0 from the 10–11 band into 12–30,
   while the mid symbols jump ×6.0–6.67. The cascade produces high counts of *cheap* symbols, and
   the table is shaped so that is where the money is. This costs nothing to implement and directly
   couples the paytable to the mechanic.
2. **Three pay bands over 23 counts** (8–9 / 10–11 / 12–30). One flat value covering 19 distinct
   counts. Enormous reduction in tuning surface versus a per-count table.
3. **The 200 : 1 pay spread** (0.25× → 50×), with per-band spread *compressing* from 40:1 at 8–9 to
   25:1 at 12–30.
4. **The 16-step heavy-tailed multiplier ladder** `2,3,4,5,6,8,10,12,15,20,25,50,100,250,500,1000`
   — top step 500× the bottom. The cheapest tail available: it is a value distribution, not a
   mechanic.
5. **Two different multiplier regimes in one game.** Base = sum-at-sequence-end, resets every spin.
   Free spins = persistent additive round total that multiplies every subsequent win. Same symbol,
   same art, completely different math, and the feature therefore feels categorically different
   rather than just longer.
6. **The win-gated contribution in free spins.** A multiplier that lands on a losing spin
   contributes nothing. Free RTP control with no extra UI.
7. **Show the multiplication as its own beat.** `TUMBLE-GEWINN $7,10` → `$7,10 x 4` → counter rolls.
   The player sees *why* the number moved. ≥ 590 ms of hold before the roll-up.
8. **Linear counter roll-up, not eased.** ≈ 17.3 × bet per second, one half-step ease-in, one short
   clamp step. 625 ms for a 10.65× win.
9. **The `TUMBLE-GEWINN` running-total banner** and the **left-rail win receipt list**. Between them
   the player can always see what the current chain is worth and which symbols built it.
10. **Persistent labelled `GESAMTMULTIPLIKATOR` badge** — the accumulating multiplier is never
    off-screen during the feature.
11. **Cross-mode RTP within 0.01 pp** (96.50 / 96.50 / 96.49). Base, ante and buy are effectively
    the same product mathematically.
12. **Mutually exclusive ante and buy**, stated in both directions on the rules page.
13. **The marquee ticker.** Rotating strings that teach the mechanic and advertise the 15 000× cap
    during dead time.
14. **Full palette swap on feature entry** — background, character costume, and an extra mascot.
    Cheap, and it makes the feature read as a different place.

## 9. BUILD PARAMETERS

```json
{
  "game": "Starlight Princess 1000",
  "studio": "Pragmatic Play",
  "grid": { "reels": 6, "rows": 5, "positions": 30 },
  "payModel": "scatter-pays-anywhere",
  "minClusterSize": 8,
  "payBands": ["8-9", "10-11", "12-30"],
  "tumble": { "enabled": true, "maxCascades": null, "refill": "fall-down-refill-from-above", "creditPoint": "end-of-main-spin-sequence" },
  "rtp": { "base": 0.9650, "ante": 0.9650, "buy": 0.9649, "spreadPp": 0.01 },
  "volatility": "5/5",
  "betLimits": { "minTotal": 0.20, "maxTotal": 300.00, "betMultiplierNormal": 20, "betMultiplierAnte": 25, "captureCoinValue": 0.10, "captureTotalBet": 2.00 },
  "paytableXBet": {
    "sunMedallion":   { "8-9": 10,   "10-11": 25,   "12-30": 50 },
    "heartMedallion": { "8-9": 2.5,  "10-11": 10,   "12-30": 25 },
    "moonMedallion":  { "8-9": 2,    "10-11": 5,    "12-30": 15 },
    "starMedallion":  { "8-9": 1.5,  "10-11": 2,    "12-30": 12 },
    "gemRedHeart":    { "8-9": 1,    "10-11": 1.5,  "12-30": 10 },
    "gemBlue":        { "8-9": 0.8,  "10-11": 1.2,  "12-30": 8 },
    "gemGreen":       { "8-9": 0.5,  "10-11": 1,    "12-30": 5 },
    "gemTeal":        { "8-9": 0.4,  "10-11": 0.9,  "12-30": 4 },
    "gemYellow":      { "8-9": 0.25, "10-11": 0.75, "12-30": 2 }
  },
  "payScatterXBet": { "4": 3, "5": 5, "6": 100 },
  "paySpreadRatio": 200,
  "paySpreadPerBand": { "8-9": 40, "10-11": 33.3, "12-30": 25 },
  "scatter": { "name": "Princess", "presentOn": "all reels", "paysFrom": "any position" },
  "multiplierSymbol": {
    "name": "MULTIPLIKATOR (winged hearts)",
    "artVariants": ["green heart", "blue heart", "pink heart", "orange heart", "purple star orb"],
    "values": [2,3,4,5,6,8,10,12,15,20,25,50,100,250,500,1000],
    "valueRangeStated": "2x to 1000x total bet",
    "presentOn": "all reels",
    "appearsIn": ["base", "freespins"],
    "appearsDuring": ["spin", "tumble"],
    "baseRule": "at end of tumbling sequence, values of all multiplier symbols on screen are ADDED and the sequence total win is MULTIPLIED by that sum; no carry between spins",
    "freeSpinsRule": "value is ADDED to a persistent round-long GESAMTMULTIPLIKATOR, but only if the spin ends in a win; that running total then MULTIPLIES every subsequent winning spin for the rest of the round",
    "accumulates": true,
    "resetsPerSpin": false,
    "operator": "additive",
    "winGatedInFreeSpins": true,
    "valueToColourMapping": null
  },
  "freeSpins": {
    "triggerScatters": 4,
    "spinsAwarded": 15,
    "spinsScaleWithScatterCount": false,
    "retriggerScatters": 3,
    "retriggerSpins": 5,
    "retriggerCap": null,
    "specialReelSet": true,
    "creditedAtRoundEnd": true
  },
  "anteBet": {
    "betMultiplier": 25,
    "costRatio": 1.25,
    "effect": "double natural free-spins trigger chance; more scatter symbols on the reels",
    "buyDisabled": true,
    "rtp": 0.9650
  },
  "buy": [
    {
      "name": "FREE SPINS KAUFEN",
      "priceXBet": 100,
      "grants": "immediate free-spins round with 4 guaranteed scatters on the triggering spin (15 free spins + 3x scatter pay)",
      "rtp": 0.9649,
      "disabledWithAnte": true
    }
  ],
  "maxWinX": 15000,
  "capBehaviour": "round ends immediately, win paid up to the cap, all remaining features terminated",
  "derivedEstimates": {
    "featureShareOfRtpPct": 25,
    "featureRtpPp": 24.1,
    "baseGameRtpPp": 72.4,
    "naturalTriggerRateNormal": "~1 in 400 spins",
    "naturalTriggerRateAnte": "~1 in 200 spins",
    "buyPriceToCapRatio": 150,
    "assumptions": "ante doubles trigger frequency exactly; ante leaves base-game return unchanged; natural round value equals bought round value"
  },
  "timingsMs": {
    "winCounterRollUp": 590,
    "winCounterRollUpIncludingStepOffHold": 625,
    "winCounterRollUpCurve": "linear at constant rate; one half-size ease-in step, one short clamp step",
    "winCounterRollRateXBetPerSecond": 17.3,
    "winCounterMeasuredSpan": { "fromX": 38.85, "toX": 49.5, "deltaX": 10.65, "ms": 590 },
    "multiplierApplicationHoldBeforeRollUp": 590,
    "multiplierApplicationHoldIsLowerBound": true,
    "clampToRoundEndOverlayDim": 312,
    "clampToBalanceRollUpStart": 486,
    "balanceRollUpDuration": 590,
    "winHighlightDwell": 500,
    "winHighlightDwellIsLowerBound": true,
    "tumbleRemovalPlusRefill": [300, 450],
    "tumbleBracketResolutionMs": 150,
    "frameStepUsedMs": 34.72,
    "sourceAvgFpsBaseGame": 57.656,
    "sourceAvgFpsBonusBuy": 57.611,
    "containerClaimedFps": 60.0,
    "resolutionLimitMs": 17.4
  },
  "presentation": {
    "winHighlight": "cyan/white rounded-rectangle glow frame around the winning cluster; non-winning symbols dimmed",
    "removalEffect": "white-blue electric plasma bolts shattering the symbol, then blue sparkle remnants during refill",
    "runningTotalBanner": "TUMBLE-GEWINN gold pill, top centre, raw unmultiplied chain total; re-renders as '<amount> x <M>' at sequence end",
    "multiplierBadge": "GESAMTMULTIPLIKATOR gold star badge, left rail, free spins only, persistent",
    "freeSpinsCounter": "VERBLEIBENDE FREE SPINS pink orb on left rail + FREISPIELE ÜBRIG n in bottom message line",
    "winReceiptList": "left-rail stacked list, one row per winning symbol: '<count> <symbol> <cash>', up to 5 rows",
    "calloutLine": "'<count>X <symbol> ZAHLT <cash>' cycling in the bottom message line",
    "marqueeTicker": true,
    "marqueeStrings": [
      "GEWINNEN SIE BIS ZUM 15,000 X EINSATZ",
      "SYMBOLE GEWINNEN AN BELIEBIGER STELLE AUF DEM BILDSCHIRM",
      "4X (scatter) ERHALTEN SIE GRATISDREHUNGEN",
      "MULTIPLIZIERT DEN TUMBLE-GEWINN",
      "STARTEN UND GEWINNEN!",
      "VIEL GLÜCK!",
      "FÜR TURBODREHUNG LEERTASTE DRÜCKEN"
    ],
    "featurePaletteSwap": "blue sky base game -> purple/magenta nebula free spins; character costume change; extra winged-cat mascot in free spins",
    "awardPanel": "GRATULATION / SIE GEWINNEN / 15 / FREE SPINS, waits for click ('ZUM FORTFAHREN AUF BELIEBIGE STELLE DRÜCKEN')",
    "roundEndPanel": "GRATULATION / SIE GEWINNEN / <total> / IN 15 FREE SPINS, amount does not re-roll, golden wand sweep during balance roll-up",
    "buyButtonState": "FREE SPINS KAUFEN <price> -> BONUS AKTIV while a bought round runs",
    "introScreen": "toggleable via INTRO-ANZEIGE in the settings menu",
    "winTierBanners": null
  },
  "hud": {
    "spinSpeedModes": ["Normale Geschwindigkeit", "Schneller Spin", "Turbo-Spin"],
    "hyperplayButton": true,
    "hyperplayRulesDocumented": false,
    "coinCashToggle": true,
    "settingsItems": ["INTRO-ANZEIGE", "UMGEBUNG", "TONEFFEKTE", "SPIELVERLAUF"],
    "betMenuFields": ["EINSATZ", "MÜNZWERT"],
    "keyboard": { "space": "start/stop round, turbo", "enter": "start/stop round" },
    "autoplaySkipScreens": "ANZEIGEN-AUSLASSEN"
  }
}
```

## 10. GAPS

Ordered by how much each would change a build decision.

1. **HYPERPLAY is named but never explained.** Seite 5/7 lists the button ("startet das
   HYPERPLAY-Feature") and no page in this 7-page set says what it does, what it costs, or how it
   interacts with the ante and the buy. *Settled by:* opening the HYPERPLAY panel in the client and
   capturing it, or a rules page beyond 7/7 in another jurisdiction's build. This could be a second
   buy card, and if so the "one buy card" statement in §5.1 is incomplete.
2. **Multiplier appearance probability, and the weights across the 16 values.** Not published on any
   page. The value *set* is stated; the distribution over it is the entire tail shape.
   *Settled by:* long-run observation only — no screen carries it.
3. **Value→colour mapping for the multiplier hearts.** Seite 2/7 shows green / blue / pink / orange
   hearts plus a purple star orb but assigns no values. One instance observed: a **green** heart
   carrying `2x` `[EXT: bonuskauf @ 02:03]`. Whether colour encodes a value band or is decorative is
   unresolved. *Settled by:* a handful of frames each showing a differently-coloured heart with its
   printed value.
4. **Win-tier banner names and thresholds.** None appeared in either recording, including at a round
   total of 49.5× bet. *Settled by:* a recording containing a win large enough to raise a tier
   banner — the moment immediately after a big cascade clamps, before the balance roll-up.
5. **Whether the roll-up is fixed-rate or fixed-duration.** One measurement only (10.65× in 590 ms
   at ≈17.3× bet/s). If fixed-rate, a 1 000× win would roll for a minute — so there is almost
   certainly a cap or a rate ladder. *Settled by:* the counter roll on a second, much larger win.
6. **Free-spins special reel set composition.** Only its existence is stated ("In Freispielrunden
   kommen spezielle Walzen ins Spiel"). Scatter density, multiplier density and symbol weights are
   all unpublished.
7. **Base-game multiplier win-gating.** The free-spins rule explicitly requires the spin to end in a
   win; the base-game rule on Seite 2/7 does not mention any such condition. Whether that is a real
   asymmetry or just terser wording is unresolved. *Settled by:* a base-game frame showing a
   multiplier heart on screen at the end of a losing sequence.
8. **Retrigger cap.** "+5 free spins on 3+ scatters" with no stated maximum. *Settled by:* an
   operator-facing rules sheet; the player-facing page does not carry it.
9. **Natural free-spins trigger frequency**, normal and ante. Not published. §5.3 gives a derived
   estimate (~1 in 400 / ~1 in 200) resting on three stated assumptions — it is not a reading.
10. **Base-vs-feature RTP split.** Not published. §5.3 derives ≈72.4 pp / ≈24.1 pp from the fact
    that ante RTP equals base RTP; that inference assumes the ante leaves the base-game return
    unchanged and doubles the trigger rate exactly.
11. **Exact ante panel caption.** Rendered as "DOPPEL… CHANCE AUF SIEG FEATURE" at the capture
    scale; the middle word is not resolvable. *Settled by:* a full-resolution crop of the left rail
    with the ante panel visible.
12. **Tumble cycle to frame precision.** Bracketed at ±150 ms by discrete seeks (removal + refill
    ≈ 300–450 ms) rather than measured continuously. *Settled by:* one 2 s full-rate window over a
    base-game cascade — the CPU budget for this pass was spent on the counter roll-up instead.
13. **Buy-press to award-panel latency.** Bracketed at 6–10 s; the button press itself falls before
    the first sampled frame of the bonus recording.
