# 00 — CROSS-GAME TIMING TABLE

Parameters as rows, games as columns, so the **spread** is visible. Every cell is `[EXT]` —
measured off a commercial recording by the per-game doc in this folder — unless marked otherwise.
Read the per-game doc before copying anything; this file is the index, not the evidence.

Every row carries a verdict:

- **CONVENTION** — the measured games agree. Copy the value. Deviating is a bug until proven otherwise.
- **CHOICE** — the measured games diverge. The range is given with the studio positions named.
  We decide, and we write down which position we picked and why.
- **GAP** — the corpus cannot answer it. The exact clip and moment that would settle it is named
  in §5. No number is invented to fill a gap.

## Column key

| Code | Game | Studio | Grid | Model | Context captured |
|---|---|---|---|---|---|
| MEN | Mental | Nolimit City | 5×(3-2-3-2-3), 108 ways | ways | 4 base spins + bought Mental Freespins |
| TOM | Tombstone R.I.P. | Nolimit City | 5×(2-3-3-3-2), 108 ways | ways | base + Boothill free spins |
| PNK | Punk Rocker | Nolimit City | 6×3, 243→729 ways | ways | 4 base spins + bought Civil War |
| SNQ | San Quentin xWays | Nolimit City | 5×3→8, 243 ways | ways | **free spins only** — no base spin in clip |
| BS2 | Blood & Shadow 2 | Nolimit City | 5×4 base / 5×5 feature | ways + tumble | base + bought feature |
| BUS | Bushido Ways xNudge | Nolimit City | 5×4, 1024 ways | ways | base + natural 3-scatter trigger |
| TGR | True Grit Redemption 2 | Nolimit City | 6×4 + 4-cell top strip | ways/xWays | base + natural trigger + feature |
| HAZ | Hazakura Ways | Relax Gaming | 6×4, 4096 ways | ways | base + natural trigger + free spins |
| MTR | Motor Ways | Paperclip Gaming | 4×4, 256 ways | ways + position mults | base + natural trigger |
| GRF | Graffiti Ways | Colorful Play | 4×4 | ways + tumble | base + bonus |
| GAT | Gates of Olympus 1000 | Pragmatic Play | 6×5, scatter-pays | tumble + orbs | base game only |

**Sampling caveat, stated up front: 7 of the 11 columns are Nolimit City.** Where all seven NLC
games agree and the other four are silent, that is a *Nolimit house style*, not a market
convention, and it is labelled as such. A row only earns **CONVENTION** when at least one
non-NLC column agrees, or when the parameter is so universal (motion blur, no squash-and-stretch)
that the NLC bloc alone is decisive.

**Measurement floor.** Every recording is VFR — the container claims 60/1 and lies. Real
`avg_frame_rate` runs 32–58 fps, PTS lands on an exact 1/60 grid with dropped slots. Practical
resolution is **16.7 ms typical, 33–67 ms worst case**. Nothing below ~17 ms is measurable from
this corpus, and every value here carries ±1 frame.

---

## A — Press, wind-up and spin-up

| Parameter | MEN | TOM | PNK | SNQ | BS2 | BUS | TGR | HAZ | MTR | GRF | GAT | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Press → first reel motion (ms) | n/m | **42** [33–50] | **33** | n/m | **33** | **55** [40–72] | **50** | **0** [≤17] | **17** | **17** | n/m | **CONVENTION ≤ 55, target 33** |
| Press → 1 px of actual travel (ms) | — | — | — | — | — | — | — | — | 67 | — | — | context |
| Wind-up / back-swing present | — | — | **yes** | — | **yes** | **yes** | no | no | **yes** | no | — | **CHOICE** 4 yes / 3 explicit no |
| Wind-up amplitude (cells) | — | — | 0.085 | — | **0.401** | 0.374 | — | — | 0.16 | — | — | 0.085–0.40, median 0.27 |
| Wind-up duration (ms) | — | — | 100 | — | 200 | 150 | — | — | 217 | — | — | 100–217, median 175 |
| Wind-up direction | — | — | up | — | up | up | — | — | up | — | — | **CONVENTION: opposite to travel** |
| Spin-up to full speed (ms) | 320 | **150** | 267 | 429 [417–437] | **433** | 317 | 83 | 415 | 133 | — | — | **CHOICE** 83–433, median 317 |
| Spin-up curve | S-curve | — | — | — | — | — | — | **linear** 7880 px/s² | — | — | — | **GAP** (2 of 11 named) |
| Reel start stagger (ms) | 29 [17–50] | ~12.5 | **83.3** | — | **12.5** | — | 52 [33–84] | **0** | **133** | **0** | — | **CHOICE** 0–133 |
| All reels in motion within (ms) | 117 | 50 | ~417 | — | 50 | — | 261 | 0 | 399 | 0 | — | **CHOICE** 0–417 |
| Motion blur | yes | yes | yes | yes | yes | yes | yes | yes | yes | **no** | — | **CONVENTION: yes, vertical directional** |
| Cruise speed (cells/s) | ~1 cell/frame | — | 20.4 | — | — | **29.3** | — | 14.94 | **7.5** | — | — | **CHOICE** 7.5–29.3 |
| Symbol pass time at cruise (ms) | — | — | 49 | — | — | 34 | — | 66.9 | 133 | — | — | **CHOICE** 34–133 |

Notes that do not fit a cell:

- **MEN, SNQ press-to-motion is not measurable, not absent.** Both games auto-hide the control bar
  during play; there is no visible button-down state in the frames before a spin.
- **BS2's wind-up is the fullest specification in the corpus:** 0.401 cells up over 200 ms with an
  `ease_out`, a **42 ms hold at the apex**, then 133 ms back through the origin, reaching full
  speed at 433 ms from press. The apex hold is the part a naive implementation omits.
- **TGR does not spin reels at all on the way out.** Symbols exit *downward* out of frame over
  133 ms with a 52 ms per-reel stagger, the board sits **empty for 367 ms**, then symbols drop
  back in from above with an alpha fade. That is a different spin model, and its 83 ms "spin-up"
  is not comparable to the other columns.
- **GRF has no reel strips at all** — gravity drop, no motion blur, 450 ms drop-out, 150 ms empty,
  then bottom-up landing.

---

## B — Reel stop, overshoot and settle

| Parameter | MEN | TOM | PNK | SNQ | BS2 | BUS | TGR | HAZ | MTR | GRF | GAT | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Per-reel stop stagger, base (ms) | 292 [233–434] | **341** (last 242) | **375** | 956¹ | 179 [150–217] | **300** | **95** [50–133] | **210** | **467** [400–516] | ~94² | n/a | **CHOICE** 95–467 |
| Same, free spins (ms) | — | — | 357 | 956 | — | 654/446/400/417 | — | 210 | — | — | — | mostly unchanged |
| Same, bought spin (ms) | — | — | — | — | — | — | — | **120** | — | — | — | HAZ only: **1.75× faster** |
| Deceleration ramp before stop | — | 0.49 cell / 95 ms | brake 75 ms | — | **none, single frame** | — | ease-out tail 200 ms | **none** | — | — | — | **CHOICE** |
| Overshoot present | **yes** | **no** | yes | ~no | yes | **yes** | **no** | yes | yes | n/a³ | — | **CONVENTION: yes (7 of 10)** |
| Overshoot amplitude (cells) | **0.195** [0.13–0.21] | 0.0 | 0.121 | 0.06 | 0.053 | **0.215** | 0.0 (floor 0.005) | 0.173 | 0.11 [0.08–0.17] | — | — | **CONVENTION 0.05–0.22, median 0.12** |
| Overshoot direction | past target | — | past, with travel | — | past | with travel | — | along travel | past then back | — | — | **CONVENTION: with travel** |
| Oscillation count | **1** | 0 | 1 (+0.007 cell counter-bounce) | 0 | **1** | **1** | 0 | 1 | **1** | — | — | **CONVENTION: exactly 1** |
| Overshoot peak → rest (ms) | **50** [33–84] | 0 | 150 | 33 | 33–100 | **133** (arrival→rest 167) | 200 | **150** (land→apex 83.3) | 217 [200–250] | — | — | **CONVENTION 33–250, median 150** |
| Bounce curve | 2-step decay | — | damped, 6.0 Hz, ζ=0.6 | terminal ease | — | 1 bounce, 1 px undershoot | — | **parabolic `A·4s(1−s)`** | — | — | — | **CHOICE** |

¹ SNQ's 956 ms is a **Lockdown Spins free-spin cadence**, not a base spin — the clip contains no
base spin. Excluded from the range.
² GRF: no reel stop; 4 columns complete over a 283 ms span, ≈94 ms apart, in the order 1-3-2-4.
³ GRF lands with zero positional overshoot and does its overshoot in **scale** instead (§C).

**The one number to take from this block:** overshoot is specified in **cells**, not in a percentage
of the fall distance. `0.12 cell` is the same visual kick whether the reel travelled 3 cells or 30.
An `outBack`-style ease applied to the whole fall makes the overshoot proportional to travel
distance instead — a `backOut(1.15)` overshoots by **4.87 % of total travel**, which on a long
fall is several times the measured 0.12 cell and on a short one is invisible.

Formula that reproduces the measured behaviour (HAZ, fitted, `[EXT]`):

```
// s = 0..1 over the bounce window
offset(s) = A * 4 * s * (1 - s)      // parabolic, single arc, ends with non-zero velocity
A         = 0.12 * cellHeight        // 0.05–0.22 cell across the corpus
duration  = 150 ms                   // 33–250 ms across the corpus
```

---

## C — Symbol landing

| Parameter | MEN | TOM | PNK | SNQ | BS2 | BUS | TGR | HAZ | MTR | GRF | GAT | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Landing effect type | brightness glow | pop, no translate | — | dim | red flash | **none** | flash | **none** | glow | **scale swell** | — | **CONVENTION: brightness, not scale** |
| Landing duration (ms) | **300** [267–366] | 33 (delay 33) | — | 220 (delay 170) | 167 (attack 0) | 0 | **117** | 0 | 267 [217–317] | **430** | — | **CHOICE** 0–430, median ~220 |
| Squash / stretch | **no** | no | — | no | no | **no** | **no** | **no** | — | **no** | — | **CONVENTION: NEVER. 8 of 8.** |
| Scale pop on land | no | no | — | **1.0 = none** | — | no | **no** | no | — | **1.155** [1.139–1.167] | — | **CONVENTION: no (7 of 8)** |
| Scale-swell rise / fall (ms) | — | — | — | — | — | — | — | — | — | 179 / 243 | — | GRF only |

**This is the single most counter-intuitive block in the corpus.** Every game that was tested for
squash-and-stretch does not have it — the reel lands as a **rigid translation** (BUS measured the
cross-correlation floor at 0.9957, which is impossible if symbol height changes). The landing
"life" is a **brightness transient decaying in place**, 117–300 ms. Exactly one game of ten
(GRF, Colorful Play) does a scale swell, and it does it *after* the symbol is at rest, peaking at
**1.155×** and returning over 430 ms — a swell, not a squash.

---

## D — Total cycle

| Parameter | MEN | TOM | PNK | SNQ | BS2 | BUS | TGR | HAZ | MTR | GRF | GAT | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Press → board settled (ms) | ~2270–2500 | **2036** | **3283** | n/a | **1567** | **3133** | **1563** | **2165** | **3434** | 1350–1534 | n/a | **CHOICE 1350–3434, median 2165** |
| Press → controls re-armed (ms) | — | 4684 | — | — | 2117 | 3400 | — | 2315 | 3567–3818 | — | — | **CHOICE** |
| Board settled → controls back (ms) | ~300 | 2648 | — | — | 483 + 183 fade | 267 | — | 150 | 184–384 | — | — | **CHOICE** |
| Feature spin-to-spin period (ms) | — | — | — | 15910 | 2183 | — | 1583 [1567–1600] | — | — | — | — | **CHOICE** |
| Observed press-to-press (s) | — | — | — | — | — | — | — | — | 3.32–4.70 | — | — | context |
| **Turbo cycle** | **n/m** | **n/m** | **n/m** | **n/m** | **n/m** | **n/m** | **n/m** | **n/m** | **n/m** | **n/m** | **n/m** | **GAP — 0 of 11** |

**Turbo is a total blank across the entire corpus.** All eleven recordings show a turbo control
(⚡ or ⏩) in the control bar; **not one recording ever presses it.** There is no measured turbo
number anywhere in this library. See §5 for what would settle it.

The one adjacent data point: **HAZ's bought spin runs the stop cadence at 120 ms/reel instead of
210 ms — a 1.75× compression — with turbo off.** That is a game compressing a cycle rather than
skipping it, and it is the only measured evidence in the corpus for what a compression factor
looks like. It is **not** a turbo measurement and must not be relabelled as one.

---

## E — Anticipation

| Parameter | MEN | TOM | PNK | SNQ | BS2 | BUS | TGR | HAZ | MTR | GRF | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Reel anticipation exists | yes | yes | yes | yes (visual only) | yes | yes | **no** | **no** | yes | **no** | **CHOICE — 3 of 10 have none** |
| Arm condition | scatter into Fire Frame | 4 settled, 1 held | 4-scatter buy spin | reel 3 at rest | collect symbol lands | **2 scatters, 1 reel left** | — | — | **2 scatters** | — | **CONVENTION where present: 2 scatters** |
| Reels that can chain | **4** | 1 | **4** | 1 | 2 | 1 | 0 | 0 | 2 | 0 | **CHOICE** 1–4 |
| Escalates reel over reel | **no** (flat 467/483/450) | n/m | **yes** → plateau at reel 5 | no | **no** | n/m | — | — | **yes** ×1.49 | — | **CHOICE** 2 yes / 3 no |
| Slow factor on held reel | ×1.61 | hold, not slow | — | ×1.0 (no slow) | — | **×4.3** (speed 0.233) | — | — | ×2.1–2.4 | — | **CHOICE** ×1.0–4.3 |
| Added hold per reel (ms) | **+170** | **+2422** | +142 / +558 / **+3107** / +3045 | 0 | +350 / +217 | **+2784** | 0 | 0 | **+2530 / +3760** | 0 | **two families — see below** |
| Ratio vs normal stagger | 1.61 | **7.1** | 1.38 / 2.49 / **9.29** / 9.12 | 1.0 | 3.33 / 2.44 | — | 1.0 | 1.0 | 2.1 / 2.4 | — | **CHOICE** |
| Total cycle inflation | ×1.45 | — | — | — | — | — | ×1.0 | ×1.0 | — | ×5.1 (cascade) | **CHOICE** |
| Arm delay after previous reel rest (ms) | — | — | — | 57 [30–80] | — | **133** | — | — | 50–100 | — | **CONVENTION 50–133** |
| Leading reels **speed up** when armed | no | no | no | no | no | no | — | — | **yes, ×0.76** | — | MTR only |
| Cue: frame / marquee lighting | per-cell Fire Frame | full-height amber beam | full-column fire | **none** | **none** | flame strips both edges | **none** | **none** | **none** (event flash) | **none** | **CONVENTION: no marquee (§F)** |
| Cue: dim already-stopped reels | no | no | no | **yes**, 7–61 % drop | no | no | — | — | 7 % sustained | screen brighten +7 % | **CHOICE** |
| Anticipation audio | n/m | n/m | broadband bed 7300 ms, +4.5 dB | **none** | noise bed 500–8000 Hz, 860 ms | drum 340–550 Hz, flat, no riser | n/m | — | tone ~1200 Hz + sub, 4300 ms, hush −10 dB then +11 dB | hit then decay to silence, 1000 ms | **CHOICE — but never a pitched riser** |

### The two anticipation families

The corpus splits cleanly, and this is the most important finding in §E:

**Family A — "everything a bit slower."** MEN (+170 ms/reel, flat across 4 reels),
BS2 (+217 to +350 ms across 2 reels). Total inflation ×1.45 or less. The player feels a drag.

**Family B — "one reel is held, and held long."** TOM (+2422 ms), BUS (+2784 ms),
MTR (+2530 then +3760 ms), PNK (+3107 / +3045 ms). Added hold **2.4–3.8 s on a single reel**,
a ratio of **7.1× to 9.3×** over the normal stop gap. The player feels a stop.

Four of the six games with anticipation are in family B. Family B is what "real anticipation"
sounds like when players describe it. A +200 ms pause is family A at its weakest end and is
roughly **an order of magnitude short** of what the four family-B games do.

Second finding: **nobody uses a pitched riser.** PNK is a flat broadband bed, BUS is a repeating
drum with "no riser, no sweep" and a **flat** level envelope, BS2 is band-limited noise at
**0 dB level change**, MTR is a sustained ~1200 Hz tone over sub-bass. The tension is built by
duration and by a **hush before the build** (MTR drops −10 dB then rises +11 dB), not by pitch.

---

## F — Marquee, frame lighting and scatter flash

| Parameter | MEN | TOM | PNK | SNQ | BS2 | BUS | TGR | HAZ | MTR | GRF | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Metronomic marquee pulse | n/m (per-cell) | **measured, none** — irregular | **none** (text glitch) | **measured, absent** | **measured, absent** | **yes** | **measured, absent** | **measured, absent** | **measured, absent** | **measured, absent** | **CONVENTION: NO periodic marquee** |
| Marquee pulse period (ms) | n/m | **no period exists** | n/m | — | — | **700** [630–780] | — | — | — | — | **n = 1** |
| Marquee amplitude | — | ±12 % luma, irregular, fire-like | — | — | — | **±2.5 % Y** | — | — | — | — | **n = 1** |
| Marquee colour | orange/yellow | amber/gold beam | — | — | — | **#E8DC78** (peak 232,220,120 / trough 231,211,105) | — | — | — | — | **n = 1** |
| Marquee ignition / extinction | — | — | — | — | — | **hard cut, 1 frame** (81 → 203 luma) | — | — | — | — | **n = 1** |
| Marquee escalates over the hold | — | no | grows (scramble 10 → 22 chars) | — | — | **no** — flat within ±6 luma over 2.8 s | — | — | — | — | **CONVENTION: flat** |
| Marquee off vs reel rest | — | — | — | — | — | **152 ms before** rest, 15 ms after overshoot peak | — | — | — | — | **n = 1** |
| Scatter-land flash: delay after rest (ms) | — | **17** | — | — | — | 881 (after glow-in) | — | — | 50–100 | — | **CONVENTION: ≤100, or 1 frame** |
| Scatter flash attack (ms) | — | **17** | **17** | — | — | 100 | — | — | **17** | — | **CONVENTION: 17 = 1 frame** |
| Scatter flash peak gain | — | — | white blow-out, full cell | — | — | **×2.14 luma** | — | — | **+63 % luma** | — | +63 % to +114 % |
| Scatter flash decay (ms) | — | **250** | **166** | — | — | **434** | — | — | 250 to 50 %, **400** to baseline | 333 | **CONVENTION 166–434, median 250** |
| Flash colour | — | — | white | — | — | — | — | — | white core, cyan-blue wash | — | **CHOICE** |

**Six of ten games were specifically checked for a pulsing marquee and specifically found not to
have one.** SNQ, BS2, TGR, HAZ, MTR and GRF each state it as a measured absence, not an omission.
TOM has a light beam that flickers **irregularly, fire-like, with no period at all** — its own doc
says "a pulse period is not measurable because there isn't one." Exactly one game in eleven runs a
metronomic pulse, and it is a **reel-edge flame strip** at 700 ms with a **±2.5 % luminance ripple**
— a barely-visible shimmer, not a blinking frame.

What the games do instead is an **event-driven flash on the scatter landing**: 1 frame attack,
+63 % to +114 % luminance, 166–434 ms decay. That is the copyable behaviour.

---

## G — Win reveal

| Parameter | MEN | TOM | PNK | SNQ | BS2 | BUS | TGR | HAZ | MTR | GRF | GAT | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reveal mode | **all at once** | **all at once** | **all at once** | sequential | **all at once** | **all at once** | **all at once** | **all at once** | sequential | sequential | all at once | **CONVENTION: all at once (8 of 11)** |
| Board settled → first highlight (ms) | — | **388** | — | **880** | 0 (meter) / 833 (label) | **900** (dim 116 + freeze 733) | — | 233–317 | **100** | — | — | **CHOICE — bimodal: 100–390 vs 830–900** |
| Deliberate frozen beat before reveal (ms) | — | — | — | — | — | **733** | — | — | — | — | — | BUS only, explicit |
| Highlight entrance (ms) | — | **17** (no scale-in) | **150** | 100 flash-in | 0 | **420** sweep L→R | — | 130 dim | 100 | — | — | **CHOICE 17–420** |
| Highlight style | fire-frame border per cell | per-cell + 180 ms component stagger | **gold ornate frame per cell** | frame coloured **by symbol tier** | — | **single continuous outline path** | — | **single continuous polyline** | green cell frame | — | **cyan rounded rect per cell** | **CHOICE: per-cell vs one path** |
| Non-winners dimmed | — | — | yes (1 frame, ×0.79) | — | — | yes (×0.90) | — | **yes** | **yes** | **yes** | — | **CONVENTION: yes** |
| Symbol pulse during highlight (ms) | — | — | — | — | — | — | **142** [±17] | — | — | — | — | **n = 1** |
| Per-connection duration (ms) | n/a | n/a | n/a | **675** first, **350** after | n/a | n/a | n/a | n/a | **570** | 350–750 | n/a | **CONVENTION 350–675** |
| Gap between connections (ms) | n/a | n/a | n/a | **0** (crossfade) | n/a | n/a | n/a | n/a | 50–100 | 150–500 (±125) | n/a | **CONVENTION 0–150** |
| Highlight persistence (ms) | 1050 | 550 fade | **2100** | — | — | — | — | — | label fades from 1300 | — | until tumble | **CHOICE** |
| Win amount label position | central plaque | on grid | odometer | central | central | ways banner | on grid | `<ways>x <strip> = <amt>` | **on the winning cluster** | — | **in the cluster** | **CHOICE** |

The three sequential games run **350–675 ms per connection with a 0–150 ms gap**. Nobody in this
corpus spends 900 ms on one connection, and the majority do not sequence at all — they light every
contributing cell in the same frame and put the arithmetic on a plaque.

SNQ's sequencing is worth naming precisely because it is the cheapest to implement: first
connection holds **675 ms**, every subsequent connection steps at **350 ms**, gap **0**, and
consecutive connections **cross-fade** into each other rather than clearing to nothing.

---

## H — Counter roll-up

| Parameter | MEN | TOM | PNK | SNQ | BS2 | BUS | TGR | HAZ | MTR | GRF | GAT | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Curve family | S (accel→decel) | **ease-out power** | S (symmetric) | **ease-out power** | **linear** | S (symmetric) | **linear** | S (smoothstep) | **linear** | S (front-loaded) | **linear** | **CHOICE — 4 linear / 2 power / 5 S** |
| Fitted formula | peak rate at 55 % | `k = 3.4 ± 0.2` | ease-in-out per tier | `easeOutQuad`, `k = 2.00 ± 0.03` | per-frame constant | `u^2.7/(u^2.7+(1−u)^2.7)` | `segment / 4.80 s` | `3s²−2s³` | 36.7 ×/s | 50 % of value at t = 0.41 | flat + 1 decel step | see §3 |
| Duration scales with amount | no | no | no | **explicitly no** | yes (fixed rate) | — | **no** (fixed 4.80 s) | — | yes (fixed rate) | **explicitly no** | — | **CONVENTION: fixed per band (6 of 8)** |
| Normal-win roll-up (ms) | — | — | — | **1545** [1420–1680] | 5340 @ 18× | **668** | — | **1850** | 711–750 | 900–950 | **≈580** (0.25× win) | **CHOICE 580–1850, median ~900** |
| Big-win band duration (ms) | 3333–3670 | **4100** [3925–4300] | **5000** t1 / 7667 t2 | **4450** [4430–4530] | — | — | 4800 per segment | — | — | 1317 (total card) | — | **CONVENTION ≈ 4000 ± 800** |
| Update rate | per frame | per frame | per frame | per frame | **per frame** | per frame | **per frame** | **20 Hz (50 ms tick)** | per frame | per frame | per frame | **CONVENTION: per frame (10 of 11)** |
| Roll-up threshold (× bet) | — | 25 (on-grid) | — | — | — | — | — | **1.0** [0.93–1.07] | — | — | — | **n = 1** |
| Freeze on tier threshold (ms) | **583** @15× · **700** @100× | **470** | lands exactly on threshold | n/a | n/a | — | — | — | — | — | — | **CONVENTION 470–700, median ~580** |
| Ease out **onto** the threshold | **yes** (0.03/0.02/0.01/0.01) | yes (k=3.4) | yes | yes | no | yes | no (clamp) | yes | no (clamp) | yes | 1 decel step | **CONVENTION: yes (7 of 11)** |
| Entry band is time-boxed / decorative | **yes, 1283 ms** — counter reached 2.99 of a 15.00 target and was force-completed | no | no | no | — | — | — | — | — | — | — | MEN only |
| Roll-up audio tracks the count | n/m | **yes, decays with count** | — | — | — | — | — | — | — | **decays while counter accelerates** | — | **CONVENTION: yes** |
| Counter entrance (ms) | 33 after card | — | banner→counter 1554 | hidden 900 before banner | — | — | **100** | — | 400–429 after roll-up start | — | — | **CHOICE** |
| Hold after final value (ms) | **1150** | — | — | — | — | — | **1200** | 567 → counter removed | **1033** | **697** | — | **CONVENTION ≈ 700–1200, median 1030** |

### The curve question, answered honestly

**The corpus does not agree, and Nolimit City does not agree with itself.** Inside one studio:
BS2 and TGR are strictly linear with per-frame updates; TOM is an ease-out power at `k = 3.4`;
SNQ is `easeOutQuad` at `k = 2.00 ± 0.03`; BUS, PNK and MEN are symmetric S-curves. Pragmatic
(GAT) is linear with a single decelerating final step. Relax (HAZ) is `smoothstep`.

So "the roll-up curve" is a **CHOICE**. What is *not* a choice, and what six of eight games agree
on, is that **the duration is fixed per band and the rate is derived from it** —
`rate = (target − start) / bandDuration`. A roll-up whose duration grows with the amount is the
tell of an implementation that never measured a real game.

The three concrete curves, ready to paste:

```js
// A. TOM  — ease-out power, k = 3.4 ± 0.2      [EXT]
v = start + (target - start) * (1 - Math.pow(1 - s, 3.4));
// B. SNQ  — easeOutQuad, k = 2.00 ± 0.03       [EXT]
v = start + (target - start) * (1 - Math.pow(1 - s, 2));
// C. HAZ  — smoothstep, fit error ≤ 0.033      [EXT]
v = start + (target - start) * (3*s*s - 2*s*s*s);
// D. BUS  — symmetric S, sharper than smoothstep   [EXT]
v = start + (target - start) * (Math.pow(s,2.7) / (Math.pow(s,2.7) + Math.pow(1-s,2.7)));
```

---

## I — Win tiers, banners and screenshake

| Parameter | MEN | TOM | PNK | SNQ | BS2 | BUS | TGR | HAZ | MTR | GRF | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tier ladder exists | **yes, 5** | **yes, 4** | **yes, 3** | yes, 3 | **NO — none at 215.5×** | none to 42.85× | yes (comic panels) | none to 14.8× | yes, 1 seen | yes, 1 seen | **CHOICE** |
| First tier threshold (× bet) | **15** exact | **50** | **25** | ~16 [15.95–27] | — | — | **10–15.6** | — | **~20** [16.9–23.6] | ≤28 | **CONVENTION 10–25×** |
| Full ladder (× bet) | 0 / **15** / 25 / 50 / **100** | 0 / **50** / **100** / **500** | 0 / 25 / 50+ | 0 / ~2 / ~16 | — | — | 1 panel @15.6, 2 @39.8, 4 @244.3 | — | ~20 | — | **CONVENTION: ×2 per step** |
| Top tier (× bet) | **100** | **500** | 50+ | ~16 | — | — | 244+ | — | — | — | **CONVENTION 100–500** |
| Tier names | patient case files | PREPPING / TESTING / R.I.P. … | LONDON CALLING / … | SHOW ME THE MONEY | — | — | captioned comic panels | — | BIG WIN | NICE WIN | **CHOICE — 2 of 10 use "BIG WIN"** |
| Tier colour ramp | — | amber → blood-red → orange-red → orange-yellow | blue → green → red | — | — | — | — | — | — | green ribbon | **CHOICE** |
| Banner entrance (ms) | **≤34, hard cut** | **165** | 134 bg + 350 hero + 87 title | **150** | — | — | **135** | — | **150–200** | 250 → 433 settle | **CONVENTION 135–250** |
| Banner entrance overshoot | none | **scale from 1.6** | hero rise | — | — | — | — | — | letters fly in L+R and assemble | **+23 %** | **CONVENTION: overshoot 20–60 %** |
| Banner exit (ms) | **317** fade | **185** | 570 | **150** (explodes to white flash) | — | — | **100** | — | **200** | **250** | **CONVENTION 100–250, median 185** |
| Banner total on screen (ms) | 5350 (top tier) | — | — | **4650** | — | — | — | — | **1600** | **1967** | **CHOICE** |
| Upgrades mid-count | **yes**, count pinned to threshold during swap | **yes**, word out 140 / gap 150 / in 150 | **yes**, hard cut, advances to *next threshold* not final | **no** — scheduled from final total | — | — | panel swap on rate step | — | **yes**, scheduled from final award | not observed | **CONVENTION: yes (4 of 5)** |
| Board dim behind banner | full blackout | — | — | — | — | — | 400 ms pre-dim | — | **50 %**, undim 170 ms after exit | yes | **CONVENTION: yes** |
| **Screenshake** | **n/m** | **n/m** | **n/m** | **n/m** | **n/m** | **n/m** | **n/m** | **n/m** | **n/m** | **n/m** | **GAP — 0 of 11** |

**Screenshake appears nowhere in the corpus.** Not measured, not mentioned, not found absent —
simply never examined. Zero of eleven docs contain the word. See §5.

Two structural findings the ladder makes visible:

1. **BS2 pays 215.5× bet and shows no banner at all.** A tier ladder is not mandatory; a game can
   put its whole celebration budget into the grid and the meter. That is a legitimate design
   position, and it is a Nolimit City one.
2. **Where a ladder exists, the top tier is 100–500× bet and the steps roughly double.**
   MEN 15 → 25 → 50 → 100; TOM 50 → 100 → 500; PNK 25 → 50 → 50+.

---

## J — Multiplier feedback

This is the block the owner's complaint points at, and it is the block our own build has nothing in.

| Parameter | MEN | TOM | PNK | SNQ | BS2 | TGR | MTR | GRF | GAT | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| Multiplier present | ×15 rail | global rising 1–19 | Jumping Wild badge | ×2 sticky | ×2 sticky | global 1–31 + per cell | position mults, base 1 | per-cell ways badge | orb, 16 values | — |
| **Increment punch scale** | n/m | **1.16** | — | — | — | **1.15** [±0.05] | overshoot, factor n/m | — | — | **CONVENTION ×1.15–1.16** |
| **First-appearance punch scale** | n/m | — | — | **1.60** [±0.15] | glyph grows ×3.5 to 1.25 cell widths | — | — | — | — | **n = 1 at ×1.6** |
| Punch attack to peak (ms) | n/m | — | — | **200** | 100 (glyph grow) | **150** | **166** (scale-in) | — | — | **CONVENTION 150–200** |
| Punch settle (ms) | n/m | **317** | — | **200** | — | ~300 | — | — | — | **CONVENTION 200–317** |
| Total increment event (ms) | n/m | 317 | **516** | **533** | **733** (full transform) | **500** | **270** | — | — | **CONVENTION 270–533** |
| **Blank gap: old value gone, new not yet in (ms)** | — | — | — | — | — | **50** | **33** (2 frames) | — | — | **CONVENTION 33–50 — never cross-fade** |
| Old value exit (ms) | — | — | — | — | — | — | **66** shrink-out | — | — | **n = 1** |
| New value enters with overshoot | — | — | — | yes | — | yes | **yes** | — | — | **CONVENTION: yes** |
| Value is correct on the punch frame | — | **yes** | — | — | — | yes | yes | — | — | **CONVENTION: no lag** |
| Punch undershoots below 1.0 after | — | **no** | — | — | — | — | — | — | — | **CONVENTION: no** |
| Punch visual | — | — | flash + smoke | — | rotate → flash → glyph grow | **yellow starburst rays** | — | — | — | **CHOICE** |
| Delay from board lock → increment (ms) | — | — | — | — | **67** after land | **420** | **1450** after reveal start | — | — | **CHOICE 67–1450** |
| **Colour ramp by value** | n/t | **no** | **no** | n/t | n/t | **YES** | — | **no** | — | **CHOICE — 1 yes / 3 no** |
| Colour ramp: low / high | — | — | — | — | — | steel-blue-grey → **red-orange + outer glow** | — | — | — | **n = 1** |
| Colour flip threshold (× ) | — | — | — | — | — | **between 6 and 25** | — | — | — | **GAP — bracket only** |
| Badge style / placement | rail chips + cell chips | plaque + next-wild preview | **red rounded rect, white text, top-left of cell** | — | orange on black | plaque outside grid | badge in cell | white badge in cell | orb is a symbol | **CONVENTION: global = plaque outside; per-cell = corner badge** |
| **Collect / travel to destination** | n/m | **none** | **none** | **none** | **none** | **none, 0 ms** | none | none | none (orbs sum in place) | **CONVENTION: NO TRAVEL. 6 of 6.** |
| Impact at destination | — | — | — | — | — | — | — | — | — | **n/a — no travel exists** |
| Sticky across the round | — | **yes** | — | **yes** | **yes** | **yes** | **yes** | — | free-spins global | **CONVENTION: yes** |
| Value set | [15] | 1–19 global; 11/12/44/45 symbol | **2,3,5,10,15,25** | [2] | [2] | 1–31 global | base 1, increments | 2–10 ways | **2,3,4,5,6,8,10,12,15,20,25,50,100,250,500,1000** | **CONVENTION: heavy-tailed** |

### The finding that contradicts our own checklist

**Six of six games that were tested for a multiplier collect/travel animation do not have one.**
TOM, PNK, SNQ, BS2 and TGR all state it explicitly (`collect_travel_ms: null`,
`travelToTarget: false`, `collect_travel_exists: false`, `collect_travel_animation: false, 0 ms`),
and Gates' orbs are summed where they sit. The multiplier applies **in place**, with a punch.

Our feel checklist currently reads *"Multiplier collect/apply has a travel path with impact at the
destination."* **No measured game does this.** The checklist item is `[S1]`-era reasoning and
`[EXT]` overrules it. Keep the punch; delete the travel.

### The multiplier increment, fully specified from measurement

```
t = 0      old value shrinks out                    66 ms      [EXT MTR]
t = 66     BOTH ABSENT — deliberate hole            33–50 ms   [EXT MTR 33 / TGR 50]
t = 100    new value scales in, overshooting        150–200 ms [EXT TGR 150 / SNQ 200 / MTR 166]
           peak scale                               ×1.15–1.16 [EXT TGR 1.15 / TOM 1.16]
           value already reads the NEW number       —          [EXT TOM]
t = 270    settle back to 1.0, no undershoot        200–317 ms [EXT SNQ 200 / TOM 317]
t = 500    event complete                           270–533 ms total
```

First **appearance** of a multiplier (not an increment) is a bigger event: **×1.60 peak
[±0.15], 200 ms up, 200 ms settle, 533 ms total** `[EXT SNQ]`. One sample, but it is the only
measured first-appearance punch in the corpus and it is 4× the increment punch.

A worked compound event, for reference — TGR's xBomb `[EXT]`:
detonation → multiplier updates at **+300 ms** → colour ignites at **+400 ms** →
raw-to-multiplied value swap **200 ms** → all values shown by **+900 ms** → total **2100 ms**.

---

## K — Feature trigger, intro and exit

| Parameter | MEN | TOM | PNK | SNQ | BS2 | BUS | TGR | HAZ | MTR | GRF | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Last scatter at rest → first reaction (ms) | n/a (bought) | **17** flash | **598** dim | n/a | n/a (bought) | **115** rail banner | — | **250** highlight | 50–100 flash | **333** flash | **CONVENTION ≤ 350 (or 1 frame)** |
| **Freeze / hold beat (ms)** | n/a | **1467** | ~1550 | n/a | 820 (bought) | **350** pixel-identical + 881 to flash | **2140** | **2733** | **2800** | **600** | **CONVENTION: exists. 600–2800, median ~1500** |
| Board frozen pixel-identical | — | — | — | — | — | **yes, 350 ms** | — | — | — | — | BUS states it explicitly |
| Transition type | cut to black | **hard cut, 17 ms**, luma −63 % | dim ×0.79 in 1 frame | — | fade 250 ms | flash ×2.14 then dim ×0.41 | **dim to black 133 ms** | dim lift 283 | **fade 367 ms** | **train wipe 1030 ms** | **CHOICE: cut vs fade vs wipe** |
| Silence beat before reveal (ms) | **2300**, −20 dB | **3100**, −12 dB | 690, −9 dB | 600, −8 dB (decrescendo not gate) | 400 down + 460 floor, −14.5 dB | **310**, −11.5 dB (duck, not silence) | **1000**, −10 dB | dip 250, −3 dB | 625, floor −82 dBFS | 200 | **CONVENTION: always present, 200–3100 ms, −3 to −20 dB** |
| Reveal sting gain (dB) | +7…9 | **+19** | — | +7 | — | +9…17 above ducked floor | **+15** | — | **+13.7** | — | **CONVENTION +7 to +19** |
| Intro card entrance (ms) | 184 | 750 | **650** | 150 | 330 crossfade | **784** (build 650) | **383** | 66.7 → 600 settle | 268 | 400 → 600 settle, +11 % overshoot | **CONVENTION 270–780, median ~400** |
| Intro card hold | user | user, 3948 | 3117 | 750 | user, 3320 | user, 1880 | user, 3600 | user, 4715 | user, 1998 | user, 1083–4000 | **CONVENTION: player-gated (9 of 10)** |
| Intro card exit (ms) | 350 to board | 880 | **183** | 150 | 500 | **67 hard cut** | **300** crossfade | **217** | 602 | **383** | **CONVENTION 150–600, median ~300** |
| Card exit → first reel motion (ms) | 350 | — | — | 140 | **1100** (+1000 black gap) | — | **1200** board reshow | **2217** | — | 150 | **CHOICE 140–2217** |
| Board pre-built behind the card | — | — | **yes** | — | — | — | yes | — | — | — | **CHOICE** |
| Feature-out: balance credited before summary | **yes, 1050 ms early** | — | — | — | — | — | — | — | — | — | MEN only, and it reads well |
| Feature-out summary total rolls up | — | **yes, 1983 ms**, ease-out k≈4.3 | — | **no** | — | **yes**, starts immediately | — | **no** | balance rolls up on return | — | **CHOICE** |
| Feature-out card entrance / hold / exit (ms) | 184 / user / 200 | hard cut / 3500 user / hard cut | — | 400 / 1730 / 140 | — | **17 / 3500 / 17** | — | **290 / 3420 user / 237** | 367 / 2448 user / 632 | — | **CONVENTION: player-gated hold** |

---

## L — Tumble / cascade

| Parameter | BS2 | GRF | GAT | Verdict |
|---|---|---|---|---|
| Removal burst (ms) | ignite 1417 → burst 2383¹ | **400** | — | **CHOICE** |
| Removal + refill combined (ms) | — | — | **240–310** | **n = 1, and it is the tightest** |
| Refill drop (ms) | 1167 (3000 → 4167)¹ | 450 out + 150 empty | — | **CHOICE** |
| Intra-column row landing stagger (ms) | — | **50 / 50 / 65** (mean 55), **bottom-up** | — | **n = 1** |
| Column completion order | — | 1, 3, 2, 4 over 283 ms | — | **not left-to-right** |
| Running total banner | — | — | **yes — `TUMBLE-GEWINN`, top centre, persists across the chain** | **copy this** |
| Cascade connection display (ms) | — | 350–750 | — | see §G |
| Cascade gap (ms) | — | 150–500 (±125 sampling) | — | see §G |
| Removal visual | glyph convert → burst | burst | **orange/gold fire particles** | **CONVENTION: burst, never vanish** |

¹ BS2's 1417/2383/3000/4167 figures are one **sticky-wild transform** sequence, not an ordinary
tumble step; they are not comparable to GAT's 240–310 ms and must not be averaged with it.

---

## 2 — THE CONVENTION LIST

Rows where the measured games agree. These are copied, not decided.

| # | Convention | Value | n |
|---|---|---|---|
| C1 | Press → first reel motion | **≤ 55 ms, target 33 ms** (2 frames @ 60) | 8 |
| C2 | Motion blur on spinning reels | **yes, vertical directional**; already-stopped reels stay crisp in the same frame | 9 |
| C3 | Reel stop overshoots | **yes**, 0.05–0.22 cell, **median 0.12 cell** | 7 |
| C4 | Overshoot oscillation count | **exactly 1**. Never a damped train. | 7 |
| C5 | Overshoot peak → rest | **33–250 ms, median 150 ms** | 7 |
| C6 | Overshoot is measured **in cells**, not as a % of travel | — | all |
| C7 | Symbol squash-and-stretch on landing | **NEVER. 8 of 8 tested say no.** Landing is a rigid translation. | 8 |
| C8 | Landing "life" is a **brightness transient**, not a scale animation | **33–300 ms, median ~220 ms** (TOM 33 · TGR 117 · BS2 167 · SNQ 220 · MTR 267 · MEN 300) | 6 |
| C9 | Anticipation arms at **2 scatters** with reels still to stop | — | 2 |
| C10 | Anticipation arm delay after the previous reel rests | **50–133 ms** | 3 |
| C11 | No metronomic marquee pulse | **6 games measured and found none**; 1 has an irregular fire flicker with no period | 7 |
| C12 | Scatter-land flash attack | **17 ms = 1 frame** | 3 |
| C13 | Scatter-land flash decay | **166–434 ms, median 250 ms**, peak +63 % to +114 % luma | 5 |
| C14 | Anticipation audio is **never a pitched riser** | flat bed / drum / tone; tension from duration and a pre-build hush | 4 |
| C15 | Win reveal lights **all contributing cells at once** | 8 of 11 | 8 |
| C16 | Non-winning cells dim during the reveal | ×0.79 to ×0.90 | 5 |
| C17 | Where sequencing exists: per-connection **350–675 ms**, gap **0–150 ms** | — | 3 |
| C18 | Roll-up **duration is fixed per band**; rate = amount / duration | **not** proportional to the amount | 6 |
| C19 | Big-win band duration | **≈ 4000 ± 800 ms** | 5 |
| C20 | Counter updates **per frame** | 10 of 11 (HAZ ticks at 20 Hz deliberately) | 10 |
| C21 | Counter **eases out onto** the tier threshold | 7 of 11 | 7 |
| C22 | Counter **freezes on the exact threshold value** before the tier swaps | **470–700 ms, median ~580 ms** | 2 |
| C23 | Roll-up audio tracks and decays with the count | — | 2 |
| C24 | Hold after the final value before the banner leaves | **≈ 700–1200 ms, median ~1090 ms** (GRF 697 · MTR 1033 · MEN 1150 · TGR 1200) | 4 |
| C25 | First win-tier threshold | **10–25× bet** | 5 |
| C26 | Tier ladder steps | **roughly ×2 per tier**, top tier **100–500× bet** | 3 |
| C27 | Banner entrance | **135–250 ms** with a **20–60 % overshoot** or a scale-in from 1.6 | 6 |
| C28 | Banner exit | **100–250 ms, median 185 ms** | 6 |
| C29 | Banner upgrades **mid-count** | 4 of 5 | 4 |
| C30 | **Multiplier increment punch** | **×1.15–1.16 peak**, no undershoot below 1.0 | 2 |
| C31 | Multiplier punch attack / settle | **150–200 ms up, 200–317 ms settle, 270–533 ms total** | 5 |
| C32 | **Multiplier blank gap** — old value out, 33–50 ms of nothing, new value in | **never a cross-fade** | 2 |
| C33 | New multiplier value is **correct on the punch frame** — no count-up, no lag | — | 3 |
| C34 | **Multiplier has NO collect/travel animation.** It applies in place. | **6 of 6** | 6 |
| C35 | Multipliers are **sticky for the round** | 5 of 5 | 5 |
| C36 | Multiplier value set is **heavy-tailed**, not uniform or linear | GAT 2→1000 in 16 steps; PNK 2,3,5,10,15,25 | 2 |
| C37 | Feature trigger has a **freeze/hold beat** | **600–2800 ms, median ~1500 ms** | 6 |
| C38 | A **silence/duck beat** precedes every big reveal | **200–3100 ms at −3 to −20 dB** | 10 |
| C39 | Reveal sting gain over the ducked floor | **+7 to +19 dB** | 6 |
| C40 | Feature intro card entrance | **270–780 ms, median ~400 ms** | 10 |
| C41 | Feature intro card hold is **player-gated** | 9 of 10; observed holds 1880–4715 ms | 9 |
| C42 | Feature intro card exit | **150–600 ms, median ~300 ms** | 10 |
| C43 | Tumble removal is a **particle burst**, never a vanish | — | 3 |
| C44 | Ways / running total is a **live animating number**, not a static label | MEN, SNQ, PNK, GAT | 4 |

---

## 3 — THE CHOICE LIST

Rows where the measured games diverge. We pick a position and record it.

| # | Parameter | Range | Who sits where |
|---|---|---|---|
| D1 | Wind-up / back-swing | present in 4, explicitly absent in 3 | **Present:** PNK 0.085 cell/100 ms · MTR 0.16/217 · BUS 0.374/150 · BS2 0.401/200 (+42 ms apex hold). **Absent:** TGR, HAZ, GRF |
| D2 | Spin-up to full speed | **83–433 ms** | TGR 83 · MTR 133 · TOM 150 · PNK 267 · BUS 317 · MEN 320 · HAZ 415 · SNQ 429 · BS2 433 |
| D3 | Reel start stagger | **0–133 ms** | HAZ & GRF 0 · BS2 12.5 · MEN 29 · TGR 52 · PNK 83 · MTR 133 |
| D4 | Cruise speed | **7.5–29.3 cells/s** | MTR 7.5 · HAZ 14.9 · PNK 20.4 · BUS 29.3 |
| D5 | Per-reel stop stagger | **95–467 ms** | TGR 95 · BS2 179 · HAZ 210 · MEN 292 · BUS 300 · TOM 341 · PNK 375 · MTR 467 |
| D6 | Press → board settled | **1350–3434 ms** | GRF 1350 · TGR 1563 · BS2 1567 · TOM 2036 · HAZ 2165 · MEN ~2400 · BUS 3133 · PNK 3283 · MTR 3434 |
| D7 | Landing effect duration | **0–430 ms** | BUS & HAZ 0 (none) · TOM 33 · TGR 117 · BS2 167 · SNQ 220 · MTR 267 · MEN 300 · GRF 430 |
| D8 | Anticipation family | **A: +170–350 ms/reel · B: +2422–3760 ms on one reel** | **A:** MEN, BS2. **B:** TOM, BUS, MTR, PNK. **None:** TGR, HAZ, GRF |
| D9 | Anticipation escalation | 2 yes / 3 no | **Yes:** PNK (monotonic then plateau), MTR (×1.49). **No:** MEN (flat 467/483/450), SNQ, BS2 |
| D10 | Reels that can chain | **0–4** | TGR/HAZ/GRF 0 · TOM/SNQ/BUS 1 · BS2/MTR 2 · MEN/PNK 4 |
| D11 | Win reveal mode | 8 all-at-once / 3 sequential | **Sequential:** SNQ, MTR, GRF |
| D12 | Highlight geometry | per-cell frame vs one continuous path | **Per-cell:** PNK, TOM, MTR, GAT. **Single path:** BUS, HAZ |
| D13 | Board settled → first highlight | **100–900 ms** | MTR 100 · HAZ 233–317 · TOM 388 · SNQ 880 · BUS 900 (incl. a deliberate 733 ms freeze) |
| D14 | **Roll-up curve** | linear vs ease-out power vs S | **Linear:** BS2, TGR, MTR, GAT. **Power:** TOM k=3.4, SNQ k=2.0. **S:** MEN, PNK, BUS, HAZ, GRF. *Nolimit City is split across all three.* |
| D15 | Normal-win roll-up duration | **580–1850 ms** | GAT 580 · BUS 668 · MTR 730 · GRF 925 · SNQ 1545 · HAZ 1850 |
| D16 | Tier ladder exists at all | 6 yes / 4 no | **No ladder:** BS2 (**even at 215.5× bet**), BUS, HAZ, and TGR uses captioned comic panels instead of word banners |
| D17 | Tier upgrade mechanism | counter-driven vs award-scheduled | **Counter:** MEN, TOM, PNK. **Scheduled from the final award:** MTR, SNQ |
| D18 | Multiplier colour ramp | 1 yes / 3 no | **Yes:** TGR (steel-blue-grey → red-orange + glow). **No:** TOM, PNK, GRF |
| D19 | Delay board-lock → multiplier increment | **67–1450 ms** | BS2 67 · TGR 420 · MTR 1450 |
| D20 | Feature transition type | cut / fade / wipe | **Hard cut:** TOM 17 ms. **Dim-to-black:** TGR 133, PNK 1 frame. **Fade:** BS2 250, MTR 367. **Wipe:** GRF 1030 ms train |
| D21 | Card exit → first reel motion | **140–2217 ms** | SNQ 140 · GRF 150 · MEN 350 · BS2 1100 · TGR 1200 · HAZ 2217 |
| D22 | Feature-out total rolls up | 3 yes / 2 no | **Yes:** TOM 1983 ms k≈4.3, BUS, MTR (on return). **No:** SNQ, HAZ |

---

## 4 — WHAT SEPARATES THESE GAMES FROM A NAIVE BUILD

Twelve behaviours that appear across the corpus and that an implementation written from
intuition does not produce. Each is a direct consequence of a row above.

1. **The counter freezes on the exact round number.** 15.00, 100.00, 50.00 — never 15.03 —
   and it sits there for **470–700 ms** while the tier card swaps `[EXT MEN, TOM]`. The number
   stopping dead on a round figure *is* the beat.
2. **Roll-up duration is fixed per band, so a bigger win counts faster, not longer** `[EXT ×6]`.
3. **The multiplier blanks for 33–50 ms between the old and new value** `[EXT TGR, MTR]`. No
   cross-fade, no tween through intermediate numbers. The hole is what makes the punch read.
4. **Reel overshoot is exactly one bounce and it is measured in cells** `[EXT ×7]`.
5. **Symbols never squash or stretch** `[EXT 8 of 8]`. The landing is brightness.
6. **There is no blinking marquee** `[EXT 6 measured and absent]`. Frame lighting is
   event-driven: a 1-frame flash on the scatter landing, decaying over 250 ms.
7. **Real anticipation holds one reel for 2.4–3.8 seconds** `[EXT TOM, BUS, MTR, PNK]`, at 7–9×
   the normal stop gap — not a 200 ms pause on every remaining reel.
8. **Anticipation audio is never a pitched riser** `[EXT ×4]`. Flat bed, drum, or tone. The
   hush before the build does the work.
9. **MTR speeds the leading reels up to ×0.76 before holding the last one** `[EXT MTR]` — the
   compression makes the hold feel longer than it is.
10. **A silence or duck beat precedes every big reveal**, 200–3100 ms at −3 to −20 dB, and the
    sting comes back **+7 to +19 dB** `[EXT ×10]`. This is the most universal finding in the corpus.
11. **The multiplier does not travel anywhere** `[EXT 6 of 6]`. It punches in place at ×1.15–1.16.
12. **MEN credits the balance ~1050 ms before the summary card appears** `[EXT MEN]` — the
    player sees the money before being told about it.

---

## 5 — GAPS: what this corpus cannot answer

No number is invented for any of these. Each names the clip and the moment that would settle it.

| Gap | Why the corpus fails | What would settle it |
|---|---|---|
| **Turbo cycle timings — any game** | The ⚡/⏩ control is visible in all eleven recordings and is **never pressed once**. | A new capture of **any** corpus game: idle → press turbo → 3 spins → press turbo off → 3 spins, same bet, one continuous take. Measure press→first motion, stop stagger and press→settled in both modes; the ratio is the compression factor. HAZ's bought-spin 210 → 120 ms (×0.57) is the closest existing proxy and is **not** turbo. |
| **Screenshake — amplitude, duration, decay, trigger threshold** | Zero of eleven docs examine it. It was never looked for. | Re-analyse the existing **TOM part 2 @ 243–261 s** (four-band roll-up, 3009× bet) and **MEN part 4 @ 00:00.6–00:01.4** (100× tier upgrade with fire bloom) with a global-translation estimator on the full frame rather than per-reel crops. If the whole canvas translates, that is shake; the existing per-reel slit-scans would have missed it entirely. |
| **Spin button press → first motion for MEN and SNQ** | Both auto-hide the control bar during play; no button-down state exists in the pre-spin frames. | A capture where the pointer is parked on the spin button and the bar is pinned (settings usually offer this), or a capture on a device where a touch highlight persists. |
| **Multiplier colour-flip threshold** | TGR is the only game with a colour ramp, and the corpus brackets the flip only between **6× and 25×**. No frame shows a value inside that band. | `True Grit Redemption 2.mov` — scan the free-spins run for a frame where the global multiplier plaque reads 7–24 and note the plaque colour. The doc's own global-multiplier range is 1–31, so the frames exist somewhere in the 164 s. |
| **Multiplier first-appearance punch, n > 1** | Only SNQ measured it (×1.60 ± 0.15). MEN, BS2 and GAT could not: chips too small, or only one value ever observed. | A capture of **Gates of Olympus 1000 base game** at ≥1080p where a multiplier orb lands: measure orb arrival → peak scale → settle. GAT's orbs are large, high-contrast and frequent — the easiest first-appearance punch in the whole reference set. |
| **Multiplier colour by value at all, outside TGR** | MEN observed only ×15; BS2 and SNQ only ×2; PNK's badge is red at both 2 and 3. | GAT again — its 16-value orb set spans 2× to 1000× and the values are printed on the orb. One free-spins run would show whether Pragmatic ramps colour and where. |
| **Anticipation, n > 1 per game** | MEN has exactly one scatter spin; PNK's only anticipation is on a **bought** 4-scatter spin, so the hold may be scripted rather than reactive; BUS and TOM each show a single held reel and cannot answer chaining or escalation. | Any capture with ≥5 natural 2-scatter-armed spins in one file. Escalation (D9) and chain length (D10) are both stuck at n = 1–2 per game. |
| **Feature-trigger freeze for MEN and BS2** | Both features were **bought** from the Nolimit Bonus panel. The board→blackout figures are buy transitions, not trigger freezes. | A natural 3-scatter trigger in either game. MEN's ±190 ms figure also reflects an 8-frame sampling interval and should be re-measured per frame regardless. |
| **Base-game spin cycle for SNQ** | The clip is free-spins-only (last 4 of 9 Lockdown Spins) plus 3.5 s of base idle. Its 956 ms stop stagger is a **feature** cadence and is excluded from every base-game range in this file. | Any base-game capture of San Quentin xWays. |
| **Tumble removal/refill, n > 1** | Only GAT (240–310 ms combined) and GRF (400 ms removal) measured it. BS2's numbers are a sticky-wild transform, not a tumble step. | `gates-of-olympus-1000_aufnahme_basegame.mov` — sample 5 consecutive cascade steps at the 34.7 ms frame step and report removal-start → refill-complete for each, so the 240–310 ms figure gets a real distribution instead of one window. |
| **Roll-up threshold (below which the counter does not animate)** | HAZ is the only measured value: **1.0× bet**, bracketed 0.93–1.07. TOM's on-grid amount rolls up below 25× but that is a different field. | Any capture with several sub-1× wins in sequence; watch whether the win field snaps or counts. |
| **Marquee pulse, n > 1** | BUS is the only game with one (700 ms, ±2.5 % Y). Six games were measured and found to have none. | Nothing in the current corpus. A non-Nolimit game with visible frame lighting — a Hacksaw or Push title — would be needed to know whether BUS is an outlier or a house style. |
| **Win-tier thresholds above 500× bet** | The largest tier threshold measured anywhere is TOM's 500×. TOM's own top band ran to 3009× bet with no further tier. | A capture of any game reaching 1000×+ in one round, to see whether a ladder continues above 500× or the top tier simply absorbs everything. |
| **Non-Nolimit convention confirmation** | 7 of 11 columns are one studio. Rows marked CONVENTION on NLC agreement alone are flagged in §A–§L. | Frame measurements of one Hacksaw, one Push and one Print Studios title would convert several NLC-house-style rows into real market conventions or expose them as NLC-specific. |
