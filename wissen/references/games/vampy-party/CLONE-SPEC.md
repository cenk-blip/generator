# Vampy Party — Pragmatic Play — clone spec

Source: in-game rules screens, `SLOT REF CORPUS/pragmatic-08-08/vampy party/`, **pages 3, 4, 5 and
8 of 8 only**. Pages 1, 2, 6 and 7 were not captured, so the **symbol paytable and the base-game
mechanics page are missing** — the pay values in this document are absent, not estimated. Plus
three screen recordings (3-scatter buy, 4-scatter buy, 5-scatter buy). Captured 2026-08-08.

Tags: `[SCREEN]` read directly off a rules screen · `[EXT]` measured from video ·
`[DERIVED]` computed here from tagged values · `[GAP]` not captured.

**Why this game matters:** it is the *starting-multiplier + pre-round gamble* school. Every trigger
awards the **same 12 free spins**; the only thing the scatter count buys is the **entry
multiplier** (x8 / x16 / x32 / x64). The player is then handed a double-or-nothing ladder with
**published odds printed on the rules screen** before the round begins. Four buy tiers, all
certified at the same RTP. The math shape lives entirely in the free-spins entry state, not in the
base game.

---

## 1. Identity

| | |
|---|---|
| Studio | Pragmatic Play `[SCREEN]` (footer logo `[EXT]`) |
| Grid | **6 reels × 5 rows = 30 positions** `[EXT: board crop, vampy-party_aufnahme_bonuskauf-5scatter-… @ 02:01.5]` — six symbol columns at ~145 px pitch, five rows at ~165 px pitch inside an 860×810 px reel frame at source 2188×1242 |
| Pay model | **`[GAP]`** — page 1 (symbols/payouts) and page 2 not captured. Page 5 boilerplate uses payline language: *"Nur der höchste Gewinn aller Gewinnkombinationen auf der gleichen Gewinnlinie wird ausgezahlt. Wenn Sie auf mehreren Gewinnlinien gewinnen, werden alle Gewinne zum Gesamtgewinn addiert."* `[SCREEN]` — and a **WILD symbol is present on the reels** `[EXT]`, which rules out a pure scatter-pays model. Lines-or-ways count not captured. |
| Tumble | **Present.** Page 3 refers to *"für jeden Tumble"* and *"Tumbles, die aus demselben Free Spin hervorgingen"* `[SCREEN]`. Cascade limit not stated `[GAP]`. |
| RTP base | **96.00 %** `[SCREEN]` |
| RTP with Ante Bet | **96.00 %** `[SCREEN]` |
| RTP, buy 3 scatters | **96.00 %** `[SCREEN]` |
| RTP, buy 4 scatters | **96.00 %** `[SCREEN]` |
| RTP, buy 5 scatters | **96.00 %** `[SCREEN]` |
| RTP, buy random 3–6 scatters | **96.00 %** `[SCREEN]` |
| Volatility | **5/5** — five lightning bolts on the `VOLATILITÄT` badge `[SCREEN]` |
| Min bet | **$0.20** `[SCREEN]` |
| Max bet | **$336.00** `[SCREEN]` |
| Max win | **5 000× total bet** `[SCREEN]` |
| Cap behaviour | *"Falls der Gesamtgewinn in einer Runde den 5.000x Einsatz erreicht, endet die Runde umgehend, wird der Gewinn ausbezahlt und verfallen alle verbleibenden Features."* `[SCREEN]` |
| Free-spin win crediting | *"Der Gewinn aus Free Spins wird dem Spieler nach Abschluss der Runde gutgeschrieben."* `[SCREEN]` |

**Cross-mode RTP spread: 0.00 pp.** Six published modes, all 96.00 %. `[DERIVED]`

**Bet-limit consistency check** `[DERIVED]`: min $0.20 = coin $0.01 × bet multiplier **20** (normal
mode); max $336.00 = coin $12.00 × bet multiplier **28** (ante mode). The published limits are
taken from opposite ends of the two bet multipliers, which confirms both multipliers.

## 2. Symbol set and paytable

### Bet derivation

The buy menu shows `GESAMTEINSATZ $2,00` with the four buy prices **$156.00 / $300.00 / $576.00 /
$256.00** `[EXT: vampy-party_aufnahme_bonuskauf-3scatter-gamble-freispiele.mov @ 00:04]`. Page 4
prints those same four cards as **78× / 150× / 288× / 128× Gesamteinsatz** `[SCREEN]`.

```
156 / 78  = 2.00      300 / 150 = 2.00      576 / 288 = 2.00      256 / 128 = 2.00
```

Four independent divisions agree: **the capture is at total bet $2.00**, coin $0.10 at bet
multiplier 20×. `[DERIVED]` Confirmed again by the balance step across the buy:
`GUTHABEN $99 961,70 → $99 805,70 = −$156.00` exactly
`[EXT: …3scatter… @ 00:04 → 00:15]`. Confirmed a third time by the ante panel reading
`EINSATZ $2,80` = $0.10 × 28 `[EXT: …3scatter… @ 01:50]`.

### Symbols observed on the reels `[EXT]`

| Symbol | Role | Art |
|---|---|---|
| J | low | blue ice-carved letter |
| Q | low | green letter |
| K | low | red letter |
| A | low | pink/magenta letter |
| Vinyl record | mid | purple LP with a gold spindle |
| Cocktail | mid | tall red drink, umbrella and cherry |
| Bat-girl DJ | premium | white-suited bat in gold aviators, drawn inside a gold picture frame |
| Dracula | premium | red-glasses vampire, gold picture frame |
| **WILD** | wild | flaming `WILD` word-mark, seen on reels 2–3 in free spins `[EXT: …4scatter… @ 01:30]` |
| **VIP SCATTER** | scatter | gold cinema ticket reading `VIP` over `SCATTER` |

### Paytable

**`[GAP]` — page 1 (`symbole-auszahlungen`) was not captured.** No pay value for any symbol is
recoverable from the four screens or from the recordings. Nothing is stated here that was not read.
Also missing for the same reason: the low-to-high pay spread ratio, the scatter's own pay (if any),
whether the wild pays, and which reels the wild appears on.

## 3. Mechanics

### 3.1 Tumble multiplier — cyclic doubling ladder

The HUD carries a **three-slot multiplier ladder** centred above the reels: previous step (blue
badge, left) · **current step (red circular badge, centre)** · next step (blue badge, right).
`[EXT]`

Observed states:

| Context | Ladder shown | Source |
|---|---|---|
| Base game, idle / spin start | `x1024 · **x1** · x2` | `[EXT: …3scatter… @ 01:50, 02:40, 03:30]` |
| Free spins, x8 start | `x4 · **x8** · x16` | `[EXT: …3scatter… @ 00:28, 00:40]` |
| Free spins, x32 start | `x16 · **x32** · x64` | `[EXT: …4scatter… @ 01:30]` |
| Free spins, x64 start, spin start | `x32 · **x64** · x128` | `[EXT: …5scatter… @ 01:52, 02:16, 02:24]` |
| Free spins, x64 start, one tumble deep | `x64 · **x128** · x256` | `[EXT: …5scatter… @ 02:04]` |

The ladder is the **powers-of-two sequence 1, 2, 4 … 1024, displayed cyclically** — in base game the
"previous" slot wraps to x1024. The current value is the working win multiplier, it **starts each
spin at its entry value and doubles once per tumble**, and it **resets at the start of the next
spin**. Page 3 states this for free spins in so many words:

> *"Während der FREE SPINS-Runde werden alle Gewinne mit dem Anfangsmultiplikator multipliziert,
> und für jeden Tumble verdoppelt der Multiplikator bis zu maximal x1024 bei Tumbles, die aus
> demselben Free Spin hervorgingen."* `[SCREEN]`

The base-game ladder sitting at **x1 with x2 as the next step and x1024 as the wrap** is direct
evidence that **the same doubling-per-tumble mechanic runs in the base game from a x1 start**
`[EXT]`. The rules page that would state this in words is page 2, which was not captured — so the
base-game version is an observation, not a transcription. `[GAP]`

### 3.2 Wild

A `WILD` symbol exists and was seen twice adjacent on the same row during free spins
`[EXT: …4scatter… @ 01:30]`. Substitution rule, reel restriction and whether it pays on its own:
**`[GAP]`**, page 1 or 2.

### 3.3 Scatter

`VIP SCATTER` gold ticket. Lands on multiple reels and in stacks of up to four visible in one base
spin `[EXT: …4scatter… @ 00:12]`. It is the free-spins trigger and, during the round, the
retrigger + multiplier-upgrade token (§4). Reel restriction: **`[GAP]`**.

### 3.4 How the mechanics interact — where the math is

Three multiplier sources compose in one round:

1. **Entry multiplier** from the trigger scatter count: x8 / x16 / x32 / x64. `[SCREEN]`
2. **Gamble ladder**, applied *before* the first spin: each successful spin of the wheel **doubles**
   the entry multiplier, up to a hard ceiling of **x256**. `[SCREEN]`
3. **In-spin tumble doubling**: within a single free spin, each tumble doubles the working
   multiplier, ceiling **x1024**. `[SCREEN]`

Plus a fourth, mid-round: **retrigger multiplies the entry multiplier by x2/x4/x8/x16** (§4), also
capped at x1024. `[SCREEN]`

The composition is **multiplicative throughout**, and the x1024 ceiling is shared between the
retrigger upgrade path and the tumble path. A round entered at x64 that retriggers on 6 scatters
(×16 → x1024) has **no tumble headroom left at all** — the first tumble cannot double. That
interaction is the game's real RTP brake and it is easy to miss when cloning.

## 4. Free spins

| | |
|---|---|
| Trigger | **3, 4, 5 or 6 SCATTER** `[SCREEN]` |
| Spins awarded | **12 — the same for every trigger count** `[SCREEN]` |
| Entry ("Anfangs") multiplier by trigger count | 3 → **x8** · 4 → **x16** · 5 → **x32** · 6 → **x64** `[SCREEN]` |
| Retrigger | 3/4/5/6 scatters during the round **resets remaining spins to 12** `[SCREEN]` |
| Retrigger multiplier upgrade | entry multiplier is **multiplied by x2 / x4 / x8 / x16** for 3/4/5/6 scatters, **max x1024** `[SCREEN]` |
| Reel set | *"Während des Features sind spezielle Walzen im Spiel."* — **separate free-spins reel set** `[SCREEN]` |

Transcribed trigger line:

> *"3, 4, 5 oder 6 SCATTER-Symbole lösen das FREE SPINS-Feature aus und gewähren 12 Free Spins mit
> einem Anfangsmultiplikator von x8, x16, x32 bzw. x64 aus."* `[SCREEN]`

Transcribed retrigger line:

> *"3, 4, 5 oder 6 SCATTER-Symbole während der Runde setzen die verbleibende Anzahl von Free Spins
> auf 12 zurück und verbessert den Anfangsmultiplikator, indem sie ihn mit x2, x4, x8 bzw. x16, bis
> zu maximal x1024 multipliziert."* `[SCREEN]`

### Does the multiplier accumulate or reset? — the decision line

**Both, on two separate axes, and both are MULTIPLICATIVE. Nothing here is additive.**

- The **entry multiplier ACCUMULATES across the whole round and never decreases**: it is set by the
  trigger count, then **multiplied** ×2 per winning gamble step before the round, then **multiplied**
  ×2/×4/×8/×16 by every retrigger inside the round. Ceiling x1024. `[SCREEN]`
- The **working multiplier RESETS to the entry multiplier at the start of every free spin**, then
  **doubles per tumble within that spin only** — *"bei Tumbles, die aus demselben Free Spin
  hervorgingen"*. Ceiling x1024. `[SCREEN]`

Confirmed on video: entry x64, ladder reads **x64** at the start of one spin
`[EXT: …5scatter… @ 01:52]`, **x128** one tumble later `[EXT: …5scatter… @ 02:04]`, and back to
**x64** at the start of a later spin `[EXT: …5scatter… @ 02:16]`.

### The gamble wheel

Transcribed:

> *"Vor Rundenbeginn können Sie sich für das Glücksspiel entscheiden, um den Anfangsmultiplikator zu
> verdoppeln oder den aktuellen Multiplikator jederzeit zu sammeln und die Runde zu starten.*
> *Wenn Sie sich für das Glücksspiel entscheiden, wird ein Rad gedreht, das entweder auf einem
> Gewinn oder einer Niete landet. Wenn es auf einem Gewinn landet, wird der aktuelle
> Anfangsmultiplikator verdoppelt. Wenn es auf einer Niete landet, gehen alle Free Spins verloren
> und die Runde endet. Das Glücksspiel ist nur bis zu einem Anfangsmultiplikator von x256 möglich.*
> *Die FREE SPINS-Runde startet, wenn Sie den aktuellen Anfangsmultiplikator sammeln oder das
> maximum erreicht wurde."* `[SCREEN]`

**Losing the gamble forfeits the entire free-spins round, not just the step.**

Published step odds `[SCREEN]` — these are printed on the rules page and repeated on the wheel
screen itself:

| Step | Printed win chance | Verified on wheel screen |
|---|---|---|
| x8 → x16 | **52.00** | `52 % GEWINNCHANCE` `[EXT: …3scatter… @ 00:15]` |
| x16 → x32 | **52.08** | — |
| x32 → x64 | **50.74** | `50.74 % GEWINNCHANCE` `[EXT: …5scatter… @ 00:12]` |
| x64 → x128 | **54.93** | — |
| x128 → x256 | **59.49** | — |

**Every step is better than a coin flip.** `[DERIVED]`:

```
step EV on the multiplier = 2 × p
  x8→x16   2 × 0.5200 = 1.040
  x16→x32  2 × 0.5208 = 1.0416
  x32→x64  2 × 0.5074 = 1.0148
  x64→x128 2 × 0.5493 = 1.0986
  x128→x256 2 × 0.5949 = 1.1898
full ladder x8 → x256:
  0.5200 × 0.5208 × 0.5074 × 0.5493 × 0.5949 = 0.044896   (reach probability, 1 in 22.3)
  0.044896 × 32 = 1.4367× the entry multiplier in expectation
```

A ladder with every rung above 50 % is only certifiable at a flat 96.00 % because **round payout is
not linear in the entry multiplier** — the **5 000× cap** truncates the top, and the shared **x1024
ceiling** removes tumble headroom as the entry multiplier climbs. The favourable-looking odds are
paid for by the cap. This is the single cleverest thing in the game: the player is shown a
positive-EV-looking gamble that the cap quietly makes fair. `[DERIVED]`

Observed odds also **rise** as the ladder climbs (50.74 → 54.93 → 59.49), which is the same
compensation running in the other direction — the higher rungs are worth proportionally less, so
they are made easier to reach.

## 5. Bonus buy cards and ante

### Buy cards `[SCREEN]` — prices verified on the in-game menu `[EXT]`

| Card | Price x-bet | Cash at $2.00 bet | Grants | Entry multiplier | Stated RTP |
|---|---|---|---|---|---|
| `3X SCATTER` | **78×** | $156.00 | free spins with guaranteed **3 scatters** on the triggering spin | x8 | **96.00 %** |
| `4X SCATTER` | **150×** | $300.00 | guaranteed **4 scatters** | x16 | **96.00 %** |
| `5X SCATTER` | **288×** | $576.00 | guaranteed **5 scatters** | x32 | **96.00 %** |
| `? SCATTER` | **128×** | $256.00 | **3, 4, 5 or 6 random scatters** on the triggering spin | x8 / x16 / x32 / **x64** | **96.00 %** |

Transcribed: *"Zahlen Sie den 78x Gesamteinsatz, um das FREE SPINS-Feature mit garantiert 3
SCATTER-Symbolen während des auslösenden Spins auszulösen."* — and the same sentence for 150x/4,
288x/5, and *"Zahlen Sie den 128x Gesamteinsatz, um das FREE SPINS-Feature mit 3, 4, 5 oder 6
zufälligen SCATTER-Symbolen im auslösenden Spin auszulösen."* `[SCREEN]`

**Price geometry** `[DERIVED]`:

```
150 / 78  = 1.923      288 / 150 = 1.920
```

The price multiplies by **≈1.92 each time the entry multiplier doubles** — a consistent ~4 %
discount off a straight doubling, again the cap paying for itself. The three fixed cards form a
clean geometric ladder.

**The random card is the only route to a x64 entry.** No fixed card sells 6 scatters. At 128× it is
priced *below* the guaranteed-4 card (150×) while carrying upside the 288× card does not have —
a deliberately mispriced-looking middle option that is the most attractive card on the menu and
almost certainly the most bought. Copy this.

### Ante bet `[SCREEN]`

The ante is expressed as a **change of bet multiplier**, not a surcharge toggle:

| Mode | Bet multiplier | Effect |
|---|---|---|
| Normal | **20×** | buy available |
| Ante | **28×** | *"die Chance auf die FREE SPINS-Runde ist verdoppelt. Es sind mehr SCATTER-Symbole auf den Walzen vorhanden. Das „FREE SPINS KAUFEN"-Feature ist deaktiviert."* |

```
28 / 20 = 1.40   →  +40 % stake for 2× natural trigger frequency   [DERIVED]
```

**Ante and buy are mutually exclusive** `[SCREEN]`. The in-game control is a slider panel to the
left of the reels reading `EINSATZ $2,80 / DOPPELTE CHANCE AUF SCATTER` with an `AUS` state
`[EXT: …3scatter… @ 01:50]`.

## 6. Measured timings `[EXT]`

**Source files** — all three are **VFR**; the container claims `r_frame_rate 60/1` but real
`avg_frame_rate` differs on every file:

| File | Resolution | `avg_frame_rate` | Duration |
|---|---|---|---|
| `vampy-party_aufnahme_bonuskauf-3scatter-gamble-freispiele.mov` | 2188×1242 | **334608/5825 = 57.443** | 242.695 s |
| `vampy-party_aufnahme_bonuskauf-4scatter-gamble-freispiele-mega.mov` | 2188×1242 | **905800/15733 = 57.573** | 157.313 s |
| `vampy-party_aufnahme_bonuskauf-5scatter-freispiele-sensational-mega.mov` | 2188×1242 | **232775/4042 = 57.588** | 161.689 s |

All timings below come from the **5-scatter** file. **Resolution limit = 1 frame = 17.4 ms.**
Sampling step used = **6 frames = 104.2 ms**. Nothing finer than 17.4 ms is claimed, and because
the source is VFR these are PTS-based windows, never frame counts against 60.

### Win-tier counter roll-up — `MEGA!` banner

Displayed value sampled every 104.2 ms across a 2.6 s window
`[EXT: …5scatter… @ 02:28.4 → 02:31.0]`:

```
11.63 → 12.00 → 12.31 → 12.63 → 12.95 → 13.32 → 13.64 → 13.96 → 14.28 → 14.60 → 14.92
      → 64.00 (snap)  → 64.00 × 9 samples → fade
```

| | |
|---|---|
| Increment per 104.2 ms step | 0.37, 0.31, 0.32, 0.32, 0.37, 0.32, 0.32, 0.32, 0.32, 0.32 |
| Curve | **flat linear — no ease-in, no ease-out, no acceleration over 4.8 s** |
| Rate | **$3.07 / s at total bet $2.00 = 1.54× bet per second** `[DERIVED]` |
| Independent second point | $5.54 at 02:26.5 → $11.63 at 02:28.4 = **$3.21/s** over 1.9 s `[EXT: …5scatter… @ 02:26.5]` |
| Extrapolated roll start | value 0 at **≈ 02:24.75** `[DERIVED]` |
| Skip behaviour | player click snaps to the final value **within one 104.2 ms step, i.e. ≤ 104 ms** |
| Hold at final value after snap | **≈ 938 ms** (9 samples) |
| Fade-out | **≈ 210–310 ms** (2–3 samples) |

At a constant 1.54× bet/s a 32× win would need **≈ 20.8 s** to roll out in full. The roll is built
to be skipped: it is slow, perfectly linear, and snaps instantly on click. That is a deliberate
choice — the celebration length is the player's, not the game's.

### Win tier observed

| Tier word | Win that produced it | x-bet |
|---|---|---|
| **`MEGA!`** | $64.00 single free spin | **32×** `[EXT: …5scatter… @ 02:24.75 → 02:31.0]` |

`MEGA!` is rendered as ice-blue 3-D block capitals with a single exclamation mark. The recording
filename also references a `sensational` tier, and a **$396.80 = 198× bet** single-spin step was
observed between `GEWINN $128,00` @ 01:52 and `GEWINN $524,80` @ 02:04, which is the most likely
place that higher tier fired — **the tier word and its threshold were not captured** `[GAP]`.

### Round-level values measured (all at total bet $2.00)

| File | Buy | Entry mult | Round total | x-bet |
|---|---|---|---|---|
| 3-scatter | 78× ($156) | x8 | $32.80 | **16.4×** `[EXT: …3scatter… @ 01:15]` |
| 4-scatter | 150× ($300) | x32 after gamble | $118.40 | **59.2×** `[EXT: …4scatter… @ 02:28]` |
| 5-scatter | 288× ($576) | x64 after gamble | $1 100.80 | **550.4×** `[EXT: …5scatter… @ 02:32]` |

Running totals inside the 5-scatter round: $128.00 (5 spins left) → $524.80 (3 left) → $1 036.80
(1 left) → $1 100.80 (0 left) `[EXT: …5scatter… @ 01:52 / 02:04 / 02:16 / 02:24]`. The last free
spin alone contributed $64.00 = 32× and triggered the `MEGA!` banner.

### Not measured

Spin duration, reel-stop cadence, tumble removal/refill cycle, multiplier-badge pop duration,
scatter anticipation freeze, gamble wheel spin duration, and the `GRATULATION` screen dwell time
were **not measured** — the seek budget went to the paytable-substitute work and the roll-up
window. `[GAP]`

## 7. Presentation elements observed `[EXT]`

- **Multiplier ladder HUD.** Three badges centred directly above the reel frame: previous step in a
  small blue outlined disc, **current step in a large red disc**, next step in a small blue disc.
  Cycles through the powers of two. Present in base game *and* free spins — it is the single most
  important read on the screen and it never moves.
- **Logo as furniture.** The `VAMPY PARTY` word-mark hangs on a pink mirrorball at the top-left
  corner of the reel frame, overlapping it. Not a static header — part of the scene.
- **Free-spins counter.** A vertical stone plaque on the **right edge of the reel frame** reading
  `VERBLEIBENDE FREE SPINS` over a large number, plus a text line under the reels
  `Freispiele übrig N`. The last spin swaps the text to **`LETZTER FREE SPIN`**, and after the round
  the base-game line reads `Freispiele genutzt`.
- **Ante control.** A small slab left of the reels: `EINSATZ $2,80` in cyan over
  `DOPPELTE CHANCE AUF SCATTER`, with a green slider showing `AUS`. The ante price is shown live
  next to the toggle so the player sees the cost before flipping it.
- **Buy button.** A stone plaque `FREE SPINS KAUFEN` on the right of the reels, with an animated
  arrow pointing at it.
- **Buy menu.** Four purple coffins on a red-velvet backdrop under the header `FREE SPINS KAUFEN`.
  Each coffin fronted by a **gold cinema ticket** reading `3X` / `4X` / `5X` / `?` over `SCATTER`,
  with the price on a cyan-on-stone plate beneath. Cost is expressed in cash only, never in x-bet.
- **Gamble screen.** Crypt interior, a **vampire NPC standing to the right holding a glass**,
  centre-stage a two-colour wheel (large green *win* arc, red *lose* arc) with a top pointer and
  `DRÜCKEN FÜR GLÜCKSSPIEL` in the hub. Headline `UM HÖHEREN MULTIPLIKATOR SPIELEN`, subhead
  `<p> % GEWINNCHANCE` printed live. The three-slot multiplier ladder sits above the wheel showing
  where a win would land you. Yellow collect button `SAMMELN x<N> MULTIPLIKATOR`. Footer warning in
  small caps: **`GLÜCKSSPIEL KANN ZU KEINEN FREE SPINS FÜHREN`** — the downside is printed on the
  screen, not buried in the rules.
- **Win-tier banner.** Ice-blue 3-D `MEGA!` over a cracked stone slab holding the value in gold
  digits, coins spilling over the slab lip, graveyard backdrop with bats. The board dims behind it
  but the round total stays visible at the bottom.
- **Round-end screen.** `GRATULATION!` in gold-to-red gradient caps, `IHR GEWINN`, the total on a
  stone slab, then `MIT 12 FREE SPINS`, then
  `AN BELIEBIGER STELLE KLICKEN, UM FORTZUFAHREN`. Graveyard with an open red-lined coffin.
- **Ticker line.** Base game shows a rotating instructional line under the reels, e.g.
  `MACHEN SIE IHREN EINSATZ!`.
- **HUD.** Bottom-left `GUTHABEN` / `EINSATZ` stacked in gold labels with white values;
  bottom-right a large circular spin button with `AUTOPLAY` beneath; `PRAGMATIC PLAY` bottom-left
  corner watermark. During free spins the spin button becomes a red stop square.
- **Newly-landed symbols** carry a **light-blue celtic-knot frame**; the premium characters are
  drawn permanently inside gold picture frames as part of their artwork, so the frame treatment has
  to be distinguishable from the symbol art.

## 8. What to copy

1. **Fixed spin count, variable entry multiplier.** 12 free spins for 3, 4, 5 *and* 6 scatters — the
   trigger count buys **x8 / x16 / x32 / x64** instead of buying spins. One number to tune, one
   number the player watches, and it makes every trigger feel differently valuable without changing
   round length. This is the cheapest way to give a feature four distinct flavours.
2. **The pre-round gamble on the entry multiplier, with the odds printed.** Double or forfeit the
   whole round, ceiling x256, five rungs, each rung's win chance shown to two decimals on both the
   rules page and the wheel itself. Published odds is a trust move almost nobody makes.
3. **Rungs priced above 50 %** — 52.00 / 52.08 / 50.74 / 54.93 / 59.49 — made safe by the 5 000× cap
   and the shared x1024 ceiling. The gamble reads as generous and certifies as flat.
4. **Odds that rise as the ladder climbs** (50.74 → 54.93 → 59.49), compensating for the cap eating
   the top rungs' value.
5. **Doubling per tumble, resetting per spin, on top of a persistent entry multiplier.** Two
   multiplier axes with different persistence, sharing one x1024 ceiling. The ceiling collision is
   the RTP brake.
6. **The x1 base-game ladder.** The same doubling HUD runs in the base game from x1, so the feature
   mechanic is taught for free during ordinary play.
7. **Four buy cards with the random one deliberately underpriced.** 78× / 150× / 288× guaranteed,
   **128× random 3–6** — cheaper than the guaranteed-4 card and the *only* way to buy a x64 entry.
8. **Price geometry ×1.92 per multiplier doubling**, not ×2.
9. **Six published RTP modes all at exactly 96.00 %** — 0.00 pp spread across base, ante and four
   buys.
10. **A win counter that rolls dead-linear at ~1.5× bet per second and snaps on click within
    100 ms.** No easing at all. The celebration is long by default and instantly skippable.
11. **`GLÜCKSSPIEL KANN ZU KEINEN FREE SPINS FÜHREN` printed under the wheel.** State the downside
    on the screen where the decision is made.
12. **Ante as a bet-multiplier change (20× → 28×, +40 %), not a surcharge toggle**, with the ante
    price shown live next to the switch, and the buy disabled while it is on.

## 9. BUILD PARAMETERS

```json
{
  "game": "Vampy Party",
  "studio": "Pragmatic Play",
  "grid": { "reels": 6, "rows": 5, "positions": 30, "source": "EXT" },
  "payModel": null,
  "payModelNote": "GAP - rules page 1/2 not captured. Page 5 boilerplate uses payline language; a WILD symbol is present on the reels, so it is not scatter-pays.",
  "tumble": { "enabled": true, "maxCascades": null },
  "rtp": {
    "base": 0.9600,
    "ante": 0.9600,
    "buy3": 0.9600,
    "buy4": 0.9600,
    "buy5": 0.9600,
    "buyRandom": 0.9600,
    "spreadPp": 0.00
  },
  "volatility": "5/5",
  "betLimits": {
    "minTotal": 0.20,
    "maxTotal": 336.00,
    "betMultiplierNormal": 20,
    "betMultiplierAnte": 28,
    "captureTotalBet": 2.00,
    "captureCoin": 0.10
  },
  "paytableXBet": null,
  "paySpreadRatio": null,
  "symbols": ["J", "Q", "K", "A", "vinylRecord", "cocktail", "batGirlDJ", "dracula", "wild", "vipScatter"],
  "multiplierLadder": {
    "values": [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024],
    "display": "3 slots, prev / current / next, cyclic",
    "baseGameStart": 1,
    "ceiling": 1024,
    "stepRule": "doubles once per tumble",
    "persistence": "resets to the entry multiplier at the start of every spin"
  },
  "freeSpins": {
    "triggerScatters": [3, 4, 5, 6],
    "spinsAwarded": 12,
    "spinsAwardedIsFlatAcrossTriggerCount": true,
    "entryMultiplierByScatterCount": { "3": 8, "4": 16, "5": 32, "6": 64 },
    "retriggerScatters": [3, 4, 5, 6],
    "retriggerResetsSpinsTo": 12,
    "retriggerEntryMultiplierFactor": { "3": 2, "4": 4, "5": 8, "6": 16 },
    "retriggerMultiplierCeiling": 1024,
    "entryMultiplierPersistence": "accumulates across the whole round, multiplicative, never decreases",
    "inSpinMultiplierPersistence": "resets to entry multiplier every spin, doubles per tumble, multiplicative",
    "additiveAnywhere": false,
    "specialReelSet": true
  },
  "gamble": {
    "when": "before the first free spin, optional, repeatable",
    "effectOnWin": "entry multiplier x2",
    "effectOnLose": "entire free spins round forfeited",
    "ceilingEntryMultiplier": 256,
    "collectAllowedAtAnyTime": true,
    "autoStartAtCeiling": true,
    "winChancePct": { "8to16": 52.00, "16to32": 52.08, "32to64": 50.74, "64to128": 54.93, "128to256": 59.49 },
    "fullLadderReachProbability": 0.044896,
    "fullLadderEvFactor": 1.4367
  },
  "buy": [
    { "name": "3X SCATTER", "priceXBet": 78,  "grants": "guaranteed 3 scatters on the triggering spin", "entryMultiplier": 8,  "rtp": 0.9600 },
    { "name": "4X SCATTER", "priceXBet": 150, "grants": "guaranteed 4 scatters on the triggering spin", "entryMultiplier": 16, "rtp": 0.9600 },
    { "name": "5X SCATTER", "priceXBet": 288, "grants": "guaranteed 5 scatters on the triggering spin", "entryMultiplier": 32, "rtp": 0.9600 },
    { "name": "? SCATTER",  "priceXBet": 128, "grants": "random 3, 4, 5 or 6 scatters on the triggering spin", "entryMultiplier": null, "rtp": 0.9600 }
  ],
  "buyPriceGeometricStep": 1.923,
  "anteBet": { "betMultiplier": 28, "costRatio": 1.40, "effect": "double natural free-spins chance, more scatters on the reels", "buyDisabled": true },
  "maxWinX": 5000,
  "capBehaviour": "round ends immediately, win paid to cap, all remaining features forfeited",
  "timingsMs": {
    "counterRollUpRateXBetPerSecond": 1.535,
    "counterRollUpRateCashPerSecondAt2usd": 3.07,
    "counterRollUpCurve": "linear, no easing, measured constant over 4800 ms",
    "counterRollUpMeasuredSpan": { "fromX": 2.77, "toX": 7.46, "ms": 3050 },
    "counterSkipSnapMaxMs": 104,
    "counterHoldAfterSnapMs": 938,
    "counterFadeOutMs": [210, 310],
    "megaBannerFullRollIfUnskippedMs": 20800,
    "frameStepUsedMs": 104.2,
    "sourceAvgFps": { "3scatter": 57.443, "4scatter": 57.573, "5scatter": 57.588 },
    "resolutionLimitMs": 17.4
  },
  "winTiers": [
    { "word": "MEGA!", "observedAtXBet": 32, "style": "ice-blue 3D capitals over a cracked stone slab, gold digits, spilling coins" }
  ],
  "presentation": {
    "multiplierHud": "3-slot cyclic powers-of-two ladder above the reels; current step in a red disc, neighbours in blue discs",
    "freeSpinsCounter": "vertical stone plaque VERBLEIBENDE FREE SPINS on the right edge, plus Freispiele ubrig N under the reels, LETZTER FREE SPIN on the last spin",
    "anteControl": "slider slab left of the reels showing the ante price live: EINSATZ $2,80 / DOPPELTE CHANCE AUF SCATTER",
    "buyMenu": "four coffins, gold VIP tickets reading 3X/4X/5X/?, price plates in cash only",
    "gambleScreen": "crypt with vampire NPC, two-colour wheel, live win chance printed, SAMMELN x<N> MULTIPLIKATOR collect button, footer warning GLUCKSSPIEL KANN ZU KEINEN FREE SPINS FUHREN",
    "roundEndScreen": "GRATULATION! / IHR GEWINN / total / MIT 12 FREE SPINS / AN BELIEBIGER STELLE KLICKEN",
    "newSymbolHighlight": "light-blue celtic-knot frame on newly landed symbols",
    "tickerLine": true
  }
}
```

## 10. GAPS

| Missing | The screen or moment that would settle it |
|---|---|
| **The entire paytable** — every symbol's pay value, the number of pay bands, the low-to-high spread ratio | rules page **1**, `spielregeln_01_symbole-auszahlungen-*` — not captured |
| **Pay model**: lines vs ways vs cluster, and the line/way count | rules page **1** (paytable header usually states it) or page **2** |
| **Wild rules**: which reels it appears on, what it substitutes for, whether it pays | rules page **1** or **2** |
| **Scatter rules**: reel restriction, whether the scatter pays on its own | rules page **1** |
| **Base-game tumble rules in words** — the x1024·**x1**·x2 ladder is video evidence that the base game doubles per tumble, but no screen states it | rules page **2** |
| **Cascade limit** — whether tumbles are unlimited | rules page **2** |
| **Win-tier ladder** — only `MEGA!` at 32× was captured; the recording filename implies a higher `sensational` tier, and the thresholds for every tier are unknown | the 5-scatter file around **02:00–02:06**, where a 198× single-spin step occurred |
| **Natural free-spins trigger frequency** (1-in-N), normal and ante | not published on any Pragmatic rules page |
| **Random buy card weights** — the 3/4/5/6 distribution behind the 128× `? SCATTER` card | not published; would need a long sample of buys |
| **Which gamble strategy the 96.00 % RTP assumes** — with every rung above 50 % the mode's RTP must depend on player behaviour, and the screen does not say whether 96.00 % is the no-gamble, always-gamble or optimal line | rules page **3** states the odds but not the assumption |
| **Spin duration, reel-stop cadence, tumble removal/refill cycle, multiplier-pop duration, scatter anticipation, gamble-wheel spin duration, GRATULATION dwell** | any of the three recordings; not measured within the seek budget |
| **Whether the roll-up accelerates after ~5 s** — the measured window was linear throughout but the roll was skipped at 4.8 s | a big-win roll-up that is allowed to run to completion; none of the three recordings has one |
| **Autoplay limits** (loss limit, single-win limit options) | rules pages **6** and **7**, not captured; page 8 covers only the basic autoplay copy |
