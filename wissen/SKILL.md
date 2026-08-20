---
name: slot-forge
description: Build, tune and reskin modern online slot games that feel hand-crafted, not AI-generated. Use when working on a slot machine game — spin timing, reel choreography, anticipation/teaser moments, win presentation tiers, multiplier feedback, symbol animation, slot sound design, RTP and volatility tuning, hit-rate and tail shaping, bonus buy pricing, free spins math, PixiJS slot rendering, Stake Engine math/web SDK, or when the user names a studio like Hacksaw, Nolimit City, Pragmatic Play, Push, Relax, Print Studios.
---

# Slot Forge

Ground truth for building modern (2021+) online slots at speed. Every number here is
measured or sourced — a build session **copies these values, it does not invent them**.
Inventing timings is what makes a slot feel AI-made.

> Status: **live, being fed.** Sections marked `[PENDING]` are being filled by the research
> pass. Check `references/00-GAPS-AND-NEXT-RESEARCH.md` for the current work queue.

## Use this when

- Building a new slot from scratch, or reskinning an existing engine with a new theme
- **Generating a complete asset package for a new game** — see *Batch starten* below
- Tuning feel: spin timing, reel stops, anticipation, win celebration, multiplier impact
- Tuning math: RTP, hit rate, volatility, tail shape, bonus buy price, free spins model
- Porting to / publishing on Stake Engine, or bridging a slot to on-chain settlement
- Diagnosing "this feels wrong but I can't say why"

---

## „Batch starten" — vom Referenzspiel zum fertigen Look

**Wenn der Kunde ein Referenzspiel und ein Thema nennt, ist das der Einstieg.**

Beispiele für den Auftrag:
- „Wanted Dead or a Wild mit allen 3 Bonus-Mechaniken, Thema Unterwasser"
- „Nur der Duel-Bonus aus Wanted, ohne die anderen zwei"
- „Fire in the Holes Ausbaupfad, aber als Bergbau in der Antarktis"

**Vollständiger Ablauf: [`references/_BATCH-PROZESS.md`](references/_BATCH-PROZESS.md)**

### Die vier Phasen — Reihenfolge nicht verhandelbar

| Phase | Inhalt | Kosten |
|---|---|---|
| **1 Gerüst** | Rasterform, unsere Kontrollleiste, Größenverhältnis Grid↔Background, Rahmenstärke per `tools/FrameSlice9.cs` | keine Credits |
| **2 Symbole** | Artstyle festlegen, Wertlesbarkeits-Verfahren wählen, kompletter Symbolsatz | Bild-Credits |
| **3 Welt** | Background, Rahmen, Logo, Buy-Button, Intro- und Kaufkarten, Übergangsbilder, Marquees, Total Win | Bild-Credits |
| **4 Bewegung** | alle Spritesheets als Video — Landing, Win, Wild, Scatter, Background-Loop, Bursts, Transitions | Video-Credits, **teuerste** |

**Jede Phase wird abgenommen, bevor die nächste startet.** Phase 4 kostet ein Vielfaches von
Phase 2 — wer dort einen Symbolstil korrigieren muss, zahlt doppelt.

### Vor jeder Generierung liefern

1. **Ideenskizze** — was wird gebaut, in welchem Stil, warum dieser Stil zum Thema passt
2. **Inspirations-Artstyles** — konkrete Referenzen, gern aus dem Korpus
3. **Credits-Kalkulation** aufgeschlüsselt nach Phase
4. **Was NICHT im Batch ist** und später nachkommt

Erst nach Freigabe generieren. Der Kunde hat das ausdrücklich verlangt.

### Erster Schritt ist immer

Dossier aus `references/games/<anbieter>/<spiel>-LIVE.md` lesen **und das Spiel im
Demo-Launcher nochmal live prüfen** — die Dossiers haben `OFFEN`-Punkte. Was für den Batch
gebraucht wird und offen ist, wird vorher nachgeholt.

---

## Der Slot-Korpus — 27 live analysierte Spiele

**Zentrale Tabelle: [`references/games/00-DATENBANK.md`](references/games/00-DATENBANK.md)**
Ein Dossier pro Spiel unter `references/games/hacksaw/` und `references/games/nolimit/`.
Anbietervergleich: `references/games/_ANBIETERVERGLEICH.md`

Alle Werte sind **selbst gespielt und am Bild abgelesen**, nicht recherchiert. Was nicht
gesehen wurde, steht im jeweiligen Dossier unter `OFFEN` — das ist bindend, nichts wird geraten.

### Die drei belastbarsten Befunde

**Die Gewinnleiter ist vermessen** — und die Schwellen sind **spielspezifisch, nicht
branchenweit**:

| Stufe | gemessener Auslöser |
|---|---|
| `WIN` | 12,7× |
| `BIG WIN` | 17,7× – 40× |
| `MEGA WIN` | 70× – 98× |
| `SUPER MEGA WIN` | 128× |
| `EPIC WIN` | darüber |

**BonusHunt-Preis = Garantie ÷ 2, aufgerundet** — `×3`→2×, `×5`→3×, `×10`→5×. Neun Belege.

**Gleich zahlende Symbole teilen mindestens ein Merkmal** — Farbe, Form, Zeichenklasse,
Graustufe oder Kachelmaterial. Sieben Belege, keine Ausnahme.

### Launcher-Zugänge

```
Hacksaw   static-live.hacksawgaming.com/launcher/static-launcher.html
          ?gameid=<ID>&channel=desktop&language=en&partner=bigwinboard&mode=demo&token=<beliebig>
          → Tageslimit nach rund 11 Titeln, kein Weg drumherum

Nolimit   nolimitcity.com/demo?game=<CamelCaseName>
          → kein Token, kein Altersgate. Katalog: references/games/_catalog/nolimit-SPIELE.md
```

Protokoll für neue Aufnahmen: `references/games/_LIVE-PROTOKOLL.md`

## Hard rules — non-negotiable

1. **No `Math.random()` in the outcome path.** All randomness comes from an injected
   `rng() -> [0,1)`. Cosmetic randomness (noise textures, particle jitter) is exempt and must
   be commented as such.
2. **Grid-relative sizing only.** Every position, radius and offset is a fraction of cell or
   grid size. Never raw pixels. A preset must survive a 5×3 → 6×5 grid change untouched.
3. **Every animation duration comes from the Golden Timing Table.** If a value is not in the
   table, it gets researched and added to the table — it does not get guessed inline.
4. **Every sound event in the manifest must be wired before a build is called done.**
   A silent moment is a bug, not a style choice.
5. **Math is simulation-verified before the build is called done.** Not "should be ~96%" —
   an actual run with the bucket histogram attached.
6. **Symbol animations are not optional.** A slot with static symbols and a fallback pulse
   cannot feel good regardless of timing quality. This is a build blocker.

---

## Golden Timing Table

> **Read the source tags before copying anything.**
>
> `[S1]` = **our current build** (`SLOT 1/src/config.js`). These are **not targets**. They are
> the baseline we are trying to beat. The owner's assessment of the existing game is that it
> does not feel good, so an `[S1]` value is evidence of *what we do today*, never a
> justification for doing it again. Every `[S1]` row is scheduled for replacement by an
> externally measured value.
>
> `[EXT]` = measured from a real modern commercial slot or an official SDK/spec. **These are
> the authority.** When `[EXT]` and `[S1]` disagree, `[EXT]` wins without discussion.
>
> `[BASE]` = working baseline, not yet externally verified. Treat as provisional.
>
> The research pass currently running fills the `[EXT]` column. Until a row has an `[EXT]`
> value, that timing is an open question, not settled knowledge.

> **`[EXT]` source.** Every `[EXT]` value below is measured from a commercial recording and
> indexed in `references/_corpus/measurements/00-CROSS-GAME-TIMING.md`, which shows the value
> per game so the spread stays visible. `n` = how many of the 11 measured games the figure rests
> on. Corpus: Mental · Tombstone R.I.P. · Punk Rocker · San Quentin · Blood & Shadow 2 · Bushido
> Ways · True Grit Redemption 2 (Nolimit City) · Hazakura Ways (Relax) · Motor Ways (Paperclip) ·
> Graffiti Ways (Colorful Play) · Gates of Olympus 1000 (Pragmatic).
> Measurement floor is **16.7 ms typical / 33–67 ms worst case** — every `[EXT]` figure is ±1 frame.
> **7 of 11 games are Nolimit City**; rows resting on the NLC bloc alone say so.

### Base spin cycle

| Moment | `[EXT]` measured — copy this | `[S1]` today — beat this | Src / n |
|---|---|---|---|
| Button press → first reel motion | **≤ 55 ms, target 33 ms** (2 frames @ 60). Observed 0/17/17/33/33/42/50/55 | ≤ 60 ms | `[EXT]` n=8 |
| Wind-up / back-swing before launch | **0.085–0.40 cell** over **100–217 ms**, direction **opposite to travel**, `easeOut`. BS2 holds **42 ms at the apex** then takes 133 ms back through origin | none | `[EXT]` n=4 present, 3 explicitly absent → choice |
| Spin-up to full scroll speed | **83–433 ms, median 317 ms** | n/a (drop model) | `[EXT]` n=9 |
| Reel start stagger | **0–133 ms** — HAZ/GRF 0 · BS2 12.5 · Mental 29 · TGR 52 · PNK 83 · Motor 133 | 70 ms column drop stagger | `[EXT]` n=8 |
| Cruise speed | **7.5–29.3 cells/s** (Motor 7.5 · HAZ 14.9 · PNK 20.4 · Bushido 29.3) | — | `[EXT]` n=4 |
| Motion blur | **yes — vertical directional, per reel.** Already-stopped reels stay pixel-crisp in the same frame | — | `[EXT]` 9 of 10 |
| Per-reel stop stagger | **95–467 ms, median 292 ms.** TGR 95 · BS2 179 · HAZ 210 · Mental 292 · Bushido 300 · Tombstone 341 · PNK 375 · Motor 467 | 70 ms | `[EXT]` n=8 |
| **Stop overshoot amplitude** | **0.05–0.22 cell, median 0.12 cell** — specified in *cells*, never as a % of travel | `outBack` s≈1.15 → **4.87 % of total travel**, so the kick scales with fall distance | `[EXT]` n=7 |
| Overshoot oscillation count | **exactly 1.** Never a damped train (PNK's counter-bounce is 0.007 cell) | — | `[EXT]` n=7 |
| Overshoot peak → rest | **33–250 ms, median 150 ms** | — | `[EXT]` n=7 |
| Bounce curve | `offset(s) = A * 4 * s * (1 - s)` — single parabolic arc, ends with non-zero velocity, `A = 0.12 × cellHeight`, 150 ms | `outBack` on the whole fall | `[EXT]` HAZ, fitted |
| Symbol landing effect | **brightness transient decaying in place, 33–300 ms, median ~220 ms.** No translation, no scale. Tombstone 33 · TGR 117 · BS2 167 · SNQ 220 · Motor 267 · Mental 300; Bushido and HAZ have **none at all** | 260 ms landing anim | `[EXT]` n=6 + 2 absent |
| **Squash / stretch on landing** | **NEVER.** Landing is a rigid translation (Bushido cross-correlation floor 0.9957) | — | `[EXT]` **8 of 8 tested** |
| Scale pop on landing | **no** (7 of 8). Sole exception: Graffiti Ways swells to **×1.155** *after* rest, 179 ms rise / 243 ms fall | — | `[EXT]` n=8 |
| Symbol fall duration | not a measured parameter — the games scroll strips, they do not drop columns | 430 ms `outBack` | `[S1]` |
| Intra-column row landing stagger | **50 / 50 / 65 ms (mean 55), bottom-up**; columns complete 1-3-2-4, not left→right | 30 ms normal / 70 ms anticipating | `[EXT]` n=1 (Graffiti Ways) |
| Press → board settled | **1350–3434 ms, median 2165 ms.** GRF 1350 · TGR 1563 · BS2 1567 · Tombstone 2036 · HAZ 2165 · Mental ~2400 · Bushido 3133 · PNK 3283 · Motor 3434 | 710 ms full drop | `[EXT]` n=9 |
| Board settled → controls re-armed | **150–2648 ms** (HAZ 150 · Bushido 267 · Motor 184–384 · BS2 483 + 183 fade · Tombstone 2648) | — | `[EXT]` n=6 |
| **Turbo cycle** | `[PENDING]` — see gap note below | runtime `LF.speed` | `[PENDING]` |

> **Turbo is a total blank across all 11 recordings.** Every game shows a ⚡/⏩ control; **not one
> recording ever presses it.** Do not scale tweens by a guessed factor. The only adjacent measured
> figure is Hazakura's **bought** spin, which runs the stop cadence at **120 ms/reel instead of
> 210 ms (×0.57)** with turbo *off* — evidence that these games **compress** rather than skip, but
> it is not a turbo number. What would settle it: one continuous capture of any corpus game —
> idle → turbo on → 3 spins → turbo off → 3 spins at the same bet — measuring press→first motion,
> stop stagger and press→settled in both modes.

### Anticipation ("sweat")

| Moment | `[EXT]` measured — copy this | `[S1]` today — beat this | Src / n |
|---|---|---|---|
| Trigger condition | **2 scatters on the board with reels still to stop** | ≥ 2 scatters landed, reels remaining can complete | `[EXT]` n=2 — **agrees with `[S1]`** |
| Arm delay after the previous reel rests | **50–133 ms** | — | `[EXT]` n=3 |
| **Family A — added hold on *every* remaining reel** | **+170 to +350 ms**, flat, no escalation (Mental, Blood & Shadow 2) | 200 ms per reel | `[EXT]` n=2 |
| **Family B — one reel held long** | **+2422 to +3760 ms**, a ratio of **7.1×–9.3×** over the normal stop gap (Tombstone, Bushido, Motor, Punk Rocker) | — | `[EXT]` n=4 |
| Slow factor on the held reel | **×1.61 to ×4.3** (Bushido drops the reel to **0.233× speed**; Tombstone *holds* rather than slows) | ×1.7 | `[EXT]` n=3 |
| Escalates reel over reel | **choice** — Punk Rocker yes (monotonic then plateau), Motor yes (×1.49); Mental no (flat 467/483/450), SNQ no, BS2 no | — | `[EXT]` 2 yes / 3 no |
| Reels that can chain | **0–4.** TGR/HAZ/GRF 0 · Tombstone/SNQ/Bushido 1 · BS2/Motor 2 · Mental/PNK 4 | — | `[EXT]` n=10 |
| Leading reels **speed up** when armed | Motor Ways compresses the leading stops to **×0.76** before holding the last reel | — | `[EXT]` n=1 |
| **Marquee / frame light chase** | **There is no metronomic marquee.** 6 games measured and found none (SNQ, BS2, TGR, HAZ, Motor, Graffiti). Tombstone's beam flickers **irregularly, no period**. Sole exception: Bushido's reel-edge flame strips at **700 ms ± 50, ±2.5 % Y ripple, #E8DC78 gold**, hard-cut on and off, flat envelope over 2.8 s | 600 ms scatter glow loop | `[EXT]` n=7 — **`[EXT]` overrules `[S1]`** |
| Scatter-land flash (what replaces the marquee) | delay after rest **≤ 100 ms or 1 frame** · attack **17 ms** · peak **+63 % to +114 % luminance** · decay **166–434 ms, median 250 ms** | — | `[EXT]` n=5 |
| Anticipation audio | **never a pitched riser.** Flat broadband bed (PNK, 7300 ms, +4.5 dB) · repeating 340–550 Hz drum with flat envelope (Bushido) · band-limited noise at **0 dB level change** (BS2) · ~1200 Hz tone over sub-bass with a **−10 dB hush then +11 dB build** (Motor) | — | `[EXT]` n=4 |
| Anticipation dim of already-stopped reels | **choice** — SNQ drops them 7–61 %, Motor holds a 7 % sustained dim, Graffiti *brightens* the screen +7 %; four games do nothing | — | `[EXT]` n=4 |
| Tension hold, 3+ scatter (trigger) | see **Feature trigger** below — the measured equivalent is the freeze beat, **600–2800 ms** | 1300 ms | `[EXT]` n=6 |
| Tension hold, exactly 2 scatter (no trigger) | `[PENDING]` — no corpus clip contains a 2-scatter armed spin that **fails** to trigger with the resolution frames on both sides. Would be settled by any capture with ≥5 natural 2-scatter-armed spins in one file | 350 ms | `[PENDING]` |

### Win presentation

| Moment | `[EXT]` measured — copy this | `[S1]` today — beat this | Src / n |
|---|---|---|---|
| **Reveal mode** | **All contributing cells light in the same frame.** 8 of 11 games. Only SNQ, Motor and Graffiti sequence | sequential connection chain | `[EXT]` 8 of 11 |
| Board settled → first highlight | **bimodal, 100–900 ms.** Fast group: Motor 100 · HAZ 233–317 · Tombstone 388. Slow group (a deliberate dead beat): BS2 833 · SNQ 880 · Bushido 900 | — | `[EXT]` n=6 |
| Deliberate frozen beat before the reveal | Bushido dims at 116 ms then **holds the board frozen for 733 ms** before anything lights | 120 ms hold on fully lit board | `[EXT]` n=1 |
| Highlight entrance | **17–150 ms** (Tombstone 17 with no scale-in · PNK 150 · SNQ 100 flash-in). Bushido instead **sweeps a single outline left→right over 420 ms** | 500 ms win highlight | `[EXT]` n=6 |
| Highlight geometry | **choice** — per-cell frame (PNK gold ornate, Tombstone, Motor green, Gates cyan rounded-rect) vs **one continuous path around the connected group** (Bushido, HAZ) | — | `[EXT]` n=6 |
| Non-winning cells dimmed | **yes**, ×0.79 to ×0.90 | — | `[EXT]` n=5 |
| Symbol pulse during highlight | **142 ms ± 17** (≈7 Hz) | — | `[EXT]` n=1 |
| Per-connection duration (sequencing games only) | **first 675 ms, subsequent 350 ms** (SNQ) · 570 ms (Motor) · 350–750 ms (Graffiti) | ~910 ms | `[EXT]` n=3 |
| Gap between connections | **0 ms with a cross-fade** (SNQ) · 50–100 ms (Motor) · 150–500 ms ±125 (Graffiti) | 150 ms (+70 ms sequential gap) | `[EXT]` n=3 |
| N-connection chain | `675 + (N−1)×350` ms with cross-fades | `N×910 + (N−1)×150` ms | `[EXT]` SNQ |
| Highlight persistence | **550–2100 ms** (Tombstone fades at 550 · Mental dwells 1050 · PNK holds 2100) | — | `[EXT]` n=3 |
| Tumble removal burst | **400 ms** (Graffiti). Gates does **removal + refill together in 240–310 ms** | 380 ms refill drop | `[EXT]` n=2 |
| Tumble removal visual | **particle burst — orange/gold fire (Gates), never a plain vanish** | — | `[EXT]` n=3 |
| Running total across a cascade chain | **Gates prints a persistent `TUMBLE-GEWINN` banner top-centre** that accumulates over the whole chain | absent — the chain total is invisible to the player | `[EXT]` n=1 |
| Ways / running total counter | **live diegetic number that animates during the spin**; SNQ counts it back down to base over **625 ms** `easeOut` | — | `[EXT]` n=4 |
| Pause between free spins | `[PENDING]` — the nearest measured value is SNQ's inter-spin card (fade-in 150 / hold 750 / fade-out 150, card exit → spin start 140 ms), which is an interstitial, not a bare pause. Would be settled by a free-spins run with no interstitial card between spins | 720 ms | `[PENDING]` |
| Win-clear budget per presentation | keep the invariant; `[EXT]` normal-win presentations run 668–1850 ms end to end | ≤ 1500 ms, chains must be cancellable | `[S1]` invariant, `[EXT]` consistent |

### Counter roll-up

*New section — the corpus measured this in every game and `[S1]` has no equivalent constant.*

| Moment | `[EXT]` measured — copy this | `[S1]` today | Src / n |
|---|---|---|---|
| **Duration model** | **Fixed duration per band; rate is derived** — `rate = (target − start) / bandDuration`. A roll-up whose duration grows with the amount is the tell of an unmeasured implementation | none | `[EXT]` 6 of 8 (SNQ and Graffiti state it explicitly) |
| Normal-win roll-up duration | **580–1850 ms, median ~900 ms.** Gates 580 · Bushido 668 · Motor 730 · Graffiti 925 · SNQ 1545 · HAZ 1850 | none | `[EXT]` n=6 |
| Big-win band duration | **≈ 4000 ± 800 ms per band.** Mental 3333–3670 · Tombstone 4100 · SNQ 4450 · TGR 4800 · PNK 5000 | none | `[EXT]` n=5 |
| Curve | **choice — Nolimit City is split against itself.** Linear (BS2, TGR, Motor, Gates) · ease-out power (Tombstone `k=3.4±0.2`, SNQ `easeOutQuad k=2.00±0.03`) · symmetric S (Mental, PNK, Bushido `u^2.7/(u^2.7+(1−u)^2.7)`, HAZ `3s²−2s³`, Graffiti) | none | `[EXT]` n=11 |
| Update rate | **per frame** (10 of 11). HAZ deliberately ticks at **20 Hz / 50 ms** for a mechanical-counter read | none | `[EXT]` n=11 |
| **Freeze on the exact tier threshold** | **470–700 ms, median ~580 ms.** The number stops dead on 15.00 / 50.00 / 100.00 — never 15.03 — and sits there while the tier card swaps | none | `[EXT]` n=2 |
| Ease out **onto** the threshold | **yes** — Mental's final deltas are 0.03 / 0.02 / 0.01 / 0.01 | none | `[EXT]` 7 of 11 |
| Hold after the final value | **700–1200 ms, median ~1090 ms** (Graffiti 697 · Motor 1033 · Mental 1150 · TGR 1200) | none | `[EXT]` n=4 |
| Roll-up audio | **tracks the count and decays with it** | none | `[EXT]` n=2 |
| Roll-up threshold (below which the field snaps) | **1.0× bet** (bracketed 0.93–1.07) | none | `[EXT]` n=1 |
| Entry-band behaviour | Mental time-boxes the **first** card at **1283 ms** and force-completes the counter to the tier threshold when the box expires (it reached 2.99 of a 15.00 target). Every band after tier 1 reaches its threshold honestly | none | `[EXT]` n=1 |

Ready-to-paste curves, all `[EXT]` fitted:

```js
const s = elapsed / bandDuration;                                  // 0..1
// Tombstone R.I.P.  — ease-out power, k = 3.4 ± 0.2
v = start + (target - start) * (1 - Math.pow(1 - s, 3.4));
// San Quentin       — easeOutQuad, k = 2.00 ± 0.03
v = start + (target - start) * (1 - Math.pow(1 - s, 2));
// Hazakura Ways     — smoothstep, fit error ≤ 0.033
v = start + (target - start) * (3*s*s - 2*s*s*s);
// Bushido Ways      — symmetric S, sharper than smoothstep
v = start + (target - start) * (Math.pow(s,2.7) / (Math.pow(s,2.7) + Math.pow(1-s,2.7)));
```

### Win tiers

| Moment | `[EXT]` measured — copy this | `[S1]` today — beat this | Src / n |
|---|---|---|---|
| First tier threshold | **10–25× bet.** TGR 10–15.6 · Mental **15 exact** · SNQ ~16 · Motor ~20 · PNK 25 | 15× bet | `[EXT]` n=5 |
| Ladder step | **roughly ×2 per tier.** Mental 15 → 25 → 50 → 100 · Tombstone 50 → 100 → 500 · PNK 25 → 50 | 15 → 75 → 120 (×5 then ×1.6) | `[EXT]` n=3 |
| Top tier threshold | **100–500× bet** (Mental 100 · Tombstone 500) | 120× bet on a 10 000× game | `[EXT]` n=2 |
| Tier count | **3–5** where a ladder exists | 3 | `[EXT]` n=6 |
| A ladder is not mandatory | **Blood & Shadow 2 pays 215.5× bet and shows no banner at all.** Bushido shows none to 42.85×, HAZ none to 14.8×. TGR uses captioned comic panels instead of word banners — 1 panel at 15.6×, 2 at 39.8×, **4 at 244.3×** | — | `[EXT]` n=4 |
| Banner entrance | **135–250 ms** with a **20–60 % overshoot**: Tombstone scales **in from 1.6** · Graffiti overshoots **+23 %** · Motor's letters fly in from left and right and assemble. Mental is the outlier — **hard cut, ≤ 34 ms, no entrance animation at all** | ~3–4 s total, undifferentiated | `[EXT]` n=6 |
| Banner exit | **100–250 ms, median 185 ms** (TGR 100 · SNQ 150 explodes into a white flash · Tombstone 185 · Motor 200 · Graffiti 250). Mental fades over 317 ms, PNK over 570 | — | `[EXT]` n=6 |
| Banner total on screen | **1600–5350 ms** (Motor 1600 · Graffiti 1967 · SNQ 4650 · Mental 5350 at top tier) | ~3–4 s | `[EXT]` n=4 |
| Tier upgrade **mid-count** | **yes, 4 of 5.** Two mechanisms: **counter-driven** (Mental, Tombstone, PNK — PNK advances to the *next threshold*, not to the final total) vs **scheduled from the final award** (Motor, SNQ — SNQ therefore never upgrades) | — | `[EXT]` n=5 |
| Tier word swap timing | **out 140 ms · gap 150 ms · in 150 ms**, counter resumes on the new-word frame | — | `[EXT]` n=1 (Tombstone) |
| Tier upgrade transition | Mental cuts to near-black for **67–83 ms**, fire bloom ignites +33 ms, peaks +117–200 ms, gone by +416 ms, count resumes +516–583 ms — **a hard cut, not a cross-fade**, measured twice with the same shape | — | `[EXT]` n=1, 2 events |
| Board dim behind the banner | **yes** — Motor 50 % (undims 170 ms after exit) · TGR pre-dims 400 ms · Mental full blackout | — | `[EXT]` n=5 |
| Tier colour ramp | Tombstone amber → blood-red → orange-red → orange-yellow · PNK blue → green → red | — | `[EXT]` n=2 |
| **Screenshake** | `[PENDING]` — **zero of 11 docs examine it.** It was never looked for, so "absent" is not established either. Would be settled by re-analysing two clips already on disk with a **global full-frame translation estimator** (the existing per-reel slit-scans would miss a whole-canvas shift): `tombstone part 2 @ 243–261 s` (four-band roll-up to 3009× bet) and `mental no limit part 4 @ 00:00.6–00:01.4` (100× tier upgrade with fire bloom) | — | `[PENDING]` |

### Multiplier feedback

*Was `[PENDING]` with no values at all. This is the owner's loudest complaint and the corpus
answers most of it.*

| Moment | `[EXT]` measured — copy this | `[S1]` today | Src / n |
|---|---|---|---|
| **Increment punch peak scale** | **×1.15–1.16** (TGR 1.15 ± 0.05 · Tombstone 1.16) | nothing exists | `[EXT]` n=2 |
| **First-appearance punch peak scale** | **×1.60 ± 0.15** — 4× the increment punch. A multiplier arriving is a bigger event than a multiplier growing | nothing exists | `[EXT]` n=1 (San Quentin) |
| Old value shrink-out | **66 ms** | nothing exists | `[EXT]` n=1 (Motor) |
| **Blank gap — both values absent** | **33–50 ms** (Motor 33 = 2 frames · TGR 50). **Never a cross-fade.** The hole is what makes the punch read | nothing exists | `[EXT]` n=2 |
| New value scale-in / attack to peak | **150–200 ms**, entering with an overshoot (TGR 150 · Motor 166 · SNQ 200) | nothing exists | `[EXT]` n=3 |
| Settle back to 1.0 | **200–317 ms**, and it does **not** undershoot below 1.0 | nothing exists | `[EXT]` n=3 |
| Total increment event | **270–533 ms** (Motor 270 · Tombstone 317 · TGR 500 · PNK 516 · SNQ 533) | nothing exists | `[EXT]` n=5 |
| Value is correct **on the punch frame** | **yes** — no count-up, no tween through intermediate numbers, no lag | nothing exists | `[EXT]` n=3 |
| Delay from board lock → increment fires | **67–1450 ms** (BS2 67 after land · TGR 420 after board lock · Motor 1450 after reveal start) | nothing exists | `[EXT]` n=3 |
| Punch visual | **choice** — TGR yellow starburst rays · PNK impact flash 17 ms → badge readable 117 ms → smoke clears 380 ms · BS2 rotate 167 → flash 333 → glyph grows ×3.5 to 1.25 cell widths over 100 ms | nothing exists | `[EXT]` n=3 |
| **Colour ramp by value** | **choice — 1 yes / 3 no.** TGR ramps **steel-blue-grey (low) → red-orange with an outer glow (high)**. Tombstone, PNK and Graffiti hold one colour at every value | nothing exists | `[EXT]` n=4 |
| Colour flip threshold | `[PENDING]` — bracketed only **between 6× and 25×**; no corpus frame shows a value inside that band. Would be settled by scanning `True Grit Redemption 2.mov` free spins for a frame where the global plaque reads 7–24 (its range runs 1–31, so those frames exist somewhere in the 164 s) | — | `[PENDING]` |
| **Collect / travel to a destination** | **NONE. 6 of 6 games that were tested have no travel animation** — Tombstone, PNK, SNQ, BS2 and TGR all state it explicitly (`collect_travel_ms: null`, `travelToTarget: false`, `collect_travel_animation: false, 0 ms`), and Gates' orbs are summed where they sit. **The multiplier applies in place, with a punch.** | nothing exists | `[EXT]` **6 of 6** |
| Impact at the destination | n/a — no travel exists to arrive anywhere | nothing exists | `[EXT]` |
| Sticky for the round | **yes, 5 of 5** | nothing exists | `[EXT]` n=5 |
| Badge / plaque placement | **global multiplier → dedicated plaque or rail *outside* the grid** (Tombstone plaque + next-wild preview · Mental right-edge rail with numbered rows). **Per-cell multiplier → small badge at a cell corner** (PNK red rounded rect, white text, **top-left of the symbol** · BS2 orange on black · Graffiti white) | nothing exists | `[EXT]` n=5 |
| Value set shape | **heavy-tailed, not linear.** Gates 16 steps `2,3,4,5,6,8,10,12,15,20,25,50,100,250,500,1000` (top = 500× bottom) · PNK `2,3,5,10,15,25` · Tombstone global 1–19 with symbol multipliers 11/12/44/45 · TGR global 1–31 | `+3` per spin, linear | `[EXT]` n=4 |

**The full increment, assembled from measurement:**

```
t = 0      old value shrinks out                       66 ms       [EXT Motor]
t = 66     BOTH ABSENT — a deliberate hole             33–50 ms    [EXT Motor 33 / TGR 50]
t = 100    new value scales in, overshooting           150–200 ms  [EXT TGR 150 / Motor 166 / SNQ 200]
           peak scale                                  ×1.15–1.16  [EXT TGR / Tombstone]
           the digits already read the NEW number      —           [EXT Tombstone]
t = 270    settle to 1.0, no undershoot                200–317 ms  [EXT SNQ 200 / Tombstone 317]
t ≈ 500    event complete                              270–533 ms total
```

A worked compound event — True Grit's xBomb `[EXT]`: detonation → multiplier updates at **+300 ms**
→ colour ignites at **+400 ms** → raw-to-multiplied value swap **200 ms** → all values shown by
**+900 ms** → total **2100 ms**.

> **This overrules a feel-checklist item below.** The checklist currently demands *"Multiplier
> collect/apply has a travel path with impact at the destination."* No measured game does this.
> That line is `[S1]`-era reasoning; `[EXT]` wins. Keep the punch, delete the travel.

### Feature trigger, intro and exit

*New section — `[S1]` has no constants for any of it.*

| Moment | `[EXT]` measured — copy this | `[S1]` today | Src / n |
|---|---|---|---|
| Last scatter at rest → first reaction | **≤ 350 ms, often 1 frame.** Tombstone 17 ms flash · Bushido 115 ms rail banner · HAZ 250 ms highlight · Graffiti 333 ms flash · Motor 50–100 ms flash · PNK 598 ms dim | none | `[EXT]` n=6 |
| **Freeze / hold beat before the transition** | **600–2800 ms, median ~1500 ms.** Graffiti 600 · Bushido 350 pixel-identical + 881 to flash · Tombstone 1467 · TGR 2140 · HAZ 2733 · Motor 2800 | none | `[EXT]` n=6 |
| Transition type | **choice** — hard cut to black **17 ms, luma −63 %** (Tombstone) · dim-to-black 133 ms (TGR) · 1-frame dim ×0.79 (PNK) · fade 250–367 ms (BS2, Motor) · full-screen train wipe 1030 ms (Graffiti) | none | `[EXT]` n=6 |
| **Silence / duck beat before the reveal** | **always present. 200–3100 ms at −3 to −20 dB.** Tombstone 3100 ms/−12 · Mental 2300/−20 · TGR 1000/−10 · PNK 690/−9 · Motor 625 to a **−82 dBFS floor** · SNQ 600/−8 (*decrescendo, not a gate*) · Bushido 310/−11.5 (*a duck, not silence*) | none | `[EXT]` **n=10 — the most universal finding in the corpus** |
| Reveal sting gain over the ducked floor | **+7 to +19 dB** (Tombstone +19 · TGR +15 · Motor +13.7 · Bushido +9…17 · Mental +7…9 · SNQ +7) | none | `[EXT]` n=6 |
| Feature intro card entrance | **270–780 ms, median ~400 ms.** HAZ 67 → 600 settle · Mental 184 · Motor 268 · BS2 330 crossfade · TGR 383 · Graffiti 400 → 600 with **+11 % overshoot** · PNK 650 · Tombstone 750 · Bushido 784 | none | `[EXT]` n=10 |
| Feature intro card hold | **player-gated, 9 of 10.** Observed holds **1880–4715 ms** — use ~3400 ms as the auto-dismiss fallback | none | `[EXT]` n=10 |
| Feature intro card exit | **150–600 ms, median ~300 ms.** Bushido 67 hard cut · SNQ 150 · PNK 183 · HAZ 217 · TGR 300 crossfade · Graffiti 383 · BS2 500 · Motor 602 · Tombstone 880 | none | `[EXT]` n=10 |
| Card exit → first reel motion | **choice, 140–2217 ms.** SNQ 140 · Graffiti 150 · Mental 350 · BS2 1100 (incl. a 1000 ms black gap) · TGR 1200 board reshow · HAZ 2217 | none | `[EXT]` n=6 |
| Board pre-built behind the card | PNK and TGR build the first feature board *behind* the intro card so the dismiss reveals a live board | none | `[EXT]` n=2 |
| Feature out — balance credit timing | **Mental credits the balance ~1050 ms *before* the summary card appears** (8 996 → 9 876 at 16.067 s, summary text at 16.900 s). The player sees the money before being told about it | none | `[EXT]` n=1 |
| Feature out — summary card | entrance **17–400 ms** · hold **player-gated, 1730–3500 ms** · exit **17–632 ms**. Whether the total rolls up is a **choice**: Tombstone yes (**1983 ms**, ease-out `k≈4.3`, continue button appears with the final value) · Bushido yes (starts immediately) · Motor rolls the *balance* up on return · SNQ and HAZ do not roll up at all | none | `[EXT]` n=6 |

### Symbol scale by kind

| Kind | Base scale (×cell) | Win pop factor | Src |
|---|---|---|---|
| royal | 0.82 | 1.18 | `[S1]` |
| mid | 1.00 | 1.24 | `[S1]` |
| high | 1.00 | 1.28 | `[S1]` |
| wild | 1.00 | 1.29 | `[S1]` |
| scatter | 1.34 | 1.32 | `[S1]` |

---

## The Volatility Recipe

The failure mode this skill exists to prevent: a game at 96% RTP that pays constantly in
small amounts and never produces a real tail, while a competitor at the same RTP delivers a
1000× every ~20 heavy sessions.

### Diagnosis rule — compute this first, always

```
avg win per hitting spin  =  base RTP  /  hit rate
```

Chain Games: `0.225 / 0.80 = 0.28× bet`. Four spins out of five return **less than the
stake**. That feels generous and consumes the entire tail budget.

| Volatility class | Hit rate | Avg win per hit | Character |
|---|---|---|---|
| Low | 35–45% | ~0.6–0.9× | grindy, frequent sub-stake |
| Medium | 25–35% | ~1.0–1.5× | balanced |
| High | 20–28% | ~1.5–2.5× | modern Hacksaw/Pragmatic zone |
| Extreme | 12–20% | ~2.5–5× | Nolimit zone |

`[BASE]` — being replaced with the measured benchmark table in
`references/math/02-benchmark-table-modern-slots.md`.

### Structural rule — additive multipliers cannot produce a heavy tail

Chain Games free spins: `start 2, +3 per spin`. Over a 10-spin feature the multiplier
sequence is 2, 5, 8, 11, 14, 17, 20, 23, 26, 29 — sum 155, mean 15.5×. Growth is **linear**.
The resulting feature-win distribution has a thin, fast-decaying tail, so `MAX_WIN_X: 10000`
is decorative rather than reachable.

A heavy (roughly lognormal) tail requires **compounding**:

- Multipliers that **multiply** each other rather than sum
- Retriggers that **carry** the accumulated multiplier forward
- Upgrade/level structures where each level scales the whole payout
- Multiplier value distributions that are themselves heavy-tailed, not uniform

Rule of thumb: if the largest realistic feature outcome is not within ~2–3× of the max-win
cap, the cap is decorative and the RTP allocated to it is being spent elsewhere.

### Verification targets

Before a build is called done, run the simulator and attach this table:

| Bucket | Frequency | Share of RTP |
|---|---|---|
| 0× (dead) | | |
| 0–1× | | |
| 1–5× | | |
| 5–20× | | |
| 20–50× | | |
| 50–100× | | |
| 100–500× | | |
| 500–1000× | | |
| 1000×+ | | |

Plus: total RTP, SD per spin, hit rate, bonus trigger 1-in-N, mean bonus payout in ×,
and P(win ≥ 1000×) per spin and per bonus.

`[PENDING]` target values per volatility class → `references/math/01-volatility-and-distribution-shaping.md`.

---

## Build order

1. **Math first, in a simulator, before any art.** Pay model → symbol weights → paytable →
   feature model. Iterate until the bucket histogram matches the target profile. A game
   whose math is retrofitted after the art is a game that gets re-tuned for days.
2. **Engine skeleton with placeholder symbols.** Coloured rectangles with labels. Verify the
   full spin lifecycle, the ways/cluster evaluation and the free-spins loop against the
   simulator's own results — the browser and the sim must use the identical math module.
3. **Timing pass with placeholders still in.** Apply the Golden Timing Table. The game must
   already feel right as coloured boxes. If it does not feel right with boxes, art will not
   save it.
4. **Anticipation and win presentation.** Still placeholders. This is where "slot feel"
   actually lives.
5. **Audio.** Wire every event in the manifest. Procedural Web Audio is acceptable and ships
   zero assets — see `references/feel/04-sound-design-and-audio-layering.md`.
6. **Art swap.** Symbols, background, frame, UI chrome — dropped into the theme manifest with
   no code changes. Symbol animations are part of this step, not a later "nice to have".
7. **Screens.** Intro, paytable, rules, buy menu, autoplay, history.
8. **Feel checklist + math re-verification.** Then done.

## Feel checklist — pass/fail, no subjective items

Run before declaring any build complete.

- [ ] Symbol landing animation exists and plays for every symbol kind (not a fallback pulse)
- [ ] Symbol win animation exists and plays for every paying symbol
- [ ] Reel stops are staggered, not simultaneous
- [ ] Reel stop overshoots **0.05–0.22 cell** (target 0.12 cell), exactly **one** bounce, peak→rest
      **150 ms** — measured in cells, not as a fraction of the fall distance `[EXT]`
- [ ] Symbols do **not** squash or stretch on landing — the landing is a **brightness transient**,
      117–300 ms `[EXT] 8 of 8`
- [ ] Anticipation fires on the correct condition and slows remaining reels measurably
- [ ] Anticipation has a distinct audio cue that resolves on the outcome
- [ ] Win tier ladder: first tier at **10–25× bet**, steps roughly **×2**, top tier **100–500× bet**
      `[EXT]` — *(was "≥ 5 tiers"; `[EXT]` measures 3–5 tiers, and Blood & Shadow 2 pays 215.5×
      with no ladder at all, so tier count is a choice and the thresholds are the convention)*
- [ ] Roll-up **duration is fixed per band** (`rate = amount / bandDuration`), **not** proportional
      to the amount, and its audio tracks and decays with the count `[EXT]` —
      *(the curve itself is a choice: 4 of 11 measured games are strictly linear)*
- [ ] A roll-up that crosses a tier threshold upgrades the banner mid-count, and the counter
      **freezes on the exact threshold value for 470–700 ms** during the swap `[EXT]`
- [ ] Multiplier increment has a scale punch of **×1.15–1.16** with a **33–50 ms blank gap**
      between the old and new value, and a sound. Colour-by-value tier is a **choice**, not a
      requirement — 1 of 4 measured games does it `[EXT]`
- [ ] Multiplier applies **in place** — **no travel path**. `[EXT]` 6 of 6 measured games have no
      collect/travel animation. *(This replaces the previous `[S1]`-era requirement for a travel
      path with impact at the destination.)*
- [ ] Feature trigger has a **600–2800 ms freeze**, a 1-frame flash, and a **200–3100 ms silence
      or duck at −3 to −20 dB** before the transition, with the sting returning **+7 to +19 dB** `[EXT]`
- [ ] Every reel stop, scatter land, tumble step and win tier has its own sound
- [ ] Music has ≥ 2 layers and ducks under wins
- [ ] Turbo mode compresses rather than skips, and slam-stop works on second press
- [ ] Nothing moves in perfect unison — every group animation has stagger
- [ ] Portrait and landscape both render correctly with safe-area insets respected
- [ ] Simulated RTP is within 0.2 pp of target over ≥ 10M spins
- [ ] Bucket histogram matches the target volatility profile
- [ ] Max win is reachable — P(max win) > 0 in simulation, not just in theory

---

## Routing table

| Question | Read |
|---|---|
| **Kunde sagt „Batch starten" für ein neues Game** | **`references/_BATCH-PROZESS.md`** — vier Phasen, was vor jeder Generierung geliefert wird |
| **Welches Referenzspiel nehmen wir, und was kann es?** | **`references/games/00-DATENBANK.md`** — 27 live analysierte Spiele, ein Dossier pro Spiel |
| Wie unterscheiden sich Hacksaw und Nolimit? | `references/games/_ANBIETERVERGLEICH.md` |
| Wie nehme ich ein neues Spiel auf? | `references/games/_LIVE-PROTOKOLL.md` |
| Welche Nolimit-Spiele gibt es, wie heißen sie im Launcher? | `references/games/_catalog/nolimit-SPIELE.md` |
| Welche Hacksaw-IDs gibt es? | `references/games/_catalog/hacksaw-IDS.md` |
| **Where does a Golden Timing Table number come from, and what is the spread?** | **`references/_corpus/measurements/00-CROSS-GAME-TIMING.md`** — parameters as rows, 11 measured games as columns, every row marked CONVENTION / CHOICE / GAP |
| Full evidence for one measured game | `references/_corpus/measurements/<game>.md` |
| How long should a spin/stop/drop take? | `references/feel/01-spin-timing-and-reel-choreography.md` |
| How do teasers, marquees, near-misses work? | `references/feel/02-anticipation-teasers-and-marquees.md` |
| Win tiers, roll-ups, celebrations | `references/feel/03-win-presentation-and-celebration-tiers.md` |
| Sound events, layering, mixing | `references/feel/04-sound-design-and-audio-layering.md` |
| Spritesheets, Spine, PixiJS, easings | `references/feel/05-animation-tech-spritesheets-spine-pixi.md` |
| Multiplier / symbol / feature impact | `references/feel/06-multiplier-symbol-and-feature-feedback.md` |
| Nolimit City mechanics + math DNA | `references/mechanics/01-nolimit-city.md` |
| Hacksaw mechanics + the "Hacksaw feel" | `references/mechanics/02-hacksaw-gaming.md` |
| Pragmatic tumble formula, ante bet | `references/mechanics/03-pragmatic-play.md` |
| Other studios, Stake Engine catalogue | `references/mechanics/04-other-modern-studios-and-stake-engine-catalogue.md` |
| Which mechanic does what to the math? | `references/mechanics/05-mechanic-taxonomy-and-math-implications.md` |
| **Tail shaping, volatility, hit rate** | `references/math/01-volatility-and-distribution-shaping.md` |
| Real measured stats to target | `references/math/02-benchmark-table-modern-slots.md` |
| Bonus buy pricing, ante design | `references/math/03-bonus-buy-and-ante-design.md` |
| Stake Engine math SDK | `references/platform/01-stake-engine-math-sdk.md` |
| Stake Engine web SDK / front-end | `references/platform/02-stake-engine-web-sdk-and-frontend-architecture.md` |
| RGS API, provably fair, on-chain | `references/platform/03-rgs-api-provably-fair-and-web3-bridge.md` |
| Screens, UI, compliance, mobile | `references/ux/01-screens-ui-conventions-and-compliance.md` |
| Asset pipeline, reskin boundary, QA | `references/ux/02-production-pipeline-and-asset-generation.md` |
| What does the existing build already do? | `references/_audit/` |
| What is still unknown? | `references/00-GAPS-AND-NEXT-RESEARCH.md` |

## Our existing build — baseline, not benchmark

`C:\Users\noski\Desktop\SLOT 1` — Chain Games, 5×5 ways, PixiJS v7, vanilla, with a Node
simulator sharing the identical math module (`src/math.js`) and an on-chain prototype
(`onchain/`, Solidity on BASE).

**This is the thing we are trying to surpass.** It is catalogued in `references/_audit/` so we
know exactly what we have and where it falls short — a starting position, not a standard. Its
`generator-export/` folder (7 build-sheets, 9 typed registries) is useful as an *engine
contract*: it tells us what knobs exist and how they are wired. It does not tell us what those
knobs should be set to. That answer comes from `references/feel/`, `references/mechanics/` and
`references/math/`, all of which are sourced externally.

Diagnosed weaknesses: `references/_audit/00-owner-diagnosis.md`.

### Sourcing priority

When two sources conflict, resolve in this order:

1. Official SDK source or platform spec (Stake Engine is open source — read the actual code)
2. Frame-counted measurement from a real modern game
3. Official game info screens, paytables, published RTP/max-win/hit-frequency data
4. Studio press kits, developer talks, technical write-ups
5. Reputable measured-stats aggregators
6. Our own build — **lowest priority, and only as a record of the current state**
