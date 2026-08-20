# Audit — SLOT 1 audio implementation, complete inventory + gap analysis

Sources of truth read in full: `C:\Users\noski\Desktop\SLOT 1\src\sound.js` (263 lines),
`generator-export\registries\soundEvents.entries.ts` (291 lines),
`generator-export\reference\sound-events.reference.md` (89 lines),
plus every call site in `engine.js`, `grid.js`, `ui.js`, `main.js`, `intro.js`, and
`config.js:140-155` for the timing constants the cues are scheduled against.
Asset directory `assets\audio\` contains exactly 2 files, both Ogg Vorbis, headers parsed below.

Confidence key: `[MEASURED]` read from source / spec / file header · `[OBSERVED]` from a described
or frame-counted playthrough · `[DERIVED]` computed by me from measured values · `[ESTIMATE]`
informed guess, never presented as fact.

---

## 1. Audio graph as built

| Node | Created at | Gain (linear) | Gain (dBFS) | Routes to | Notes |
|---|---|---|---|---|---|
| `ctx` (`AudioContext`) | `sound.js:30` | — | — | — | Lazy, on first gesture. `resume()` if suspended (`:39`) `[MEASURED]` |
| `master` (GainNode) | `sound.js:31-33` | 0.500 | **−6.02** | `ctx.destination` | ALL procedural SFX + file SFX `[MEASURED]` / dB `[DERIVED]` |
| `musicGain` (GainNode) | `sound.js:35-37` | 0.420 | **−7.54** | `ctx.destination` | **Bypasses `master` entirely** `[MEASURED]` |
| `siren` local out (GainNode) | `sound.js:245` | 0.120 peak | −18.42 | `master` | Only cue with its own sub-bus `[MEASURED]` |
| sweat file GainNode | `sound.js:111` | 0.500 | −6.02 | `master` | `[MEASURED]` |
| `_playSfx` GainNode | `sound.js:98` | 0.600 default | −4.44 | `master` | Generic file player, currently unused by any cue `[MEASURED]` |

**Node types that do not exist anywhere in `sound.js`** (grep count = 0 for each) `[MEASURED]`:
`createDynamicsCompressor`, `createStereoPanner`, `createPanner`, `createConvolver`,
`createDelay`, `createWaveShaper`, `playbackRate`, `setTargetAtTime`, `setValueCurveAtTime`,
`visibilitychange`. Only one `detune` use exists (siren, static +10 cents).

Structural consequences `[DERIVED]`:

| Consequence | Why |
|---|---|
| Music is the loudest path in the game | `musicGain` 0.42 goes straight to destination; the loudest SFX peak (`scatterWin`) lands at 0.345 post-master. Music sits **1.7 dB above** the biggest celebration cue. |
| Ducking is structurally impossible without a rewrite | `musicGain.gain` is written once (`:36`) and never automated again. There is no send, no sidechain, no `setTargetAtTime`. |
| A single "master volume" cannot exist | Two independent paths to `destination`; changing `master` leaves music untouched. |
| No clip protection | No compressor/limiter between the summing point and `destination`. |
| Non-spatial, mono-imaged | No panner of any kind; every cue is dead centre. `sweat_loop.ogg` is itself mono. |

---

## 2. Synthesis primitives — exact envelope math

Two primitives only. Every cue is a stack of these.

### `_tone({freq, dur, type, gain, attack, slideTo, when})` — `sound.js:154-167` `[MEASURED]`

| Stage | Implementation | Value |
|---|---|---|
| schedule | `t = ctx.currentTime + when` | `when` default 0 |
| pitch | `osc.frequency.setValueAtTime(freq, t)` | — |
| glide | `exponentialRampToValueAtTime(slideTo, t+dur)` if `slideTo` | full-duration glide only |
| gain floor | `setValueAtTime(0.0001, t)` | −80 dBFS ref 1.0 |
| attack | `linearRampToValueAtTime(gain, t+attack)` | **5 ms, default never overridden by any cue** |
| decay | `exponentialRampToValueAtTime(0.0001, t+dur)` | fixed shape, no per-cue control |
| lifetime | `osc.start(t); osc.stop(t+dur+0.02)` | 20 ms tail past ramp end |

Because the decay is a fixed exponential from `gain` to 0.0001, the **audible** length is a
fixed fraction of `dur` that depends only on `gain`. Decay fraction to −20 dB relative to the
cue's own peak = `ln(10) / ln(gain/0.0001)` `[DERIVED]`:

| `gain` | ratio `0.0001/gain` | fraction of `dur` at −20 dB | fraction at −40 dB |
|---|---|---|---|
| 0.18 | 5.556e−4 | 0.307 | 0.614 |
| 0.16 | 6.250e−4 | 0.312 | 0.624 |
| 0.12 | 8.333e−4 | 0.325 | 0.650 |
| 0.08 | 1.250e−3 | 0.344 | 0.689 |
| 0.07 | 1.429e−3 | 0.351 | 0.703 |
| 0.05 | 2.000e−3 | 0.370 | 0.741 |

**Every tone in the game is 20 dB down by 31–37 % of its nominal duration.** `[DERIVED]`
Effective (−20 dB) audible lengths:

| Cue element | `dur` | −20 dB at | Reads as |
|---|---|---|---|
| `click` 680 Hz | 50 ms | **16.3 ms** | a tick, no body |
| `toggle` 520 Hz | 60 ms | 20.6 ms | (dead cue) |
| `drop` body 165 Hz | 160 ms | **49.1 ms** | dry thud, zero tail |
| `drop` warmth 247.5 Hz | 100 ms | 34.4 ms | — |
| `connect` 1610 Hz sq | 45 ms | **15.5 ms** | hard click |
| `win` note | 200 ms | 62.4 ms | plucky, not sustained |
| `scatterWin` note | 320 ms | 99.8 ms | — |
| `tension` saw | 340 ms | 119.5 ms | short riser |
| `whoosh` tone | 450 ms | 154.8 ms | — |

### `_noise({dur, gain, freq, sweepTo, type})` — `sound.js:169-181` `[MEASURED]`

| Stage | Implementation | Value |
|---|---|---|
| source | `ctx.createBuffer(1, sampleRate*dur, sampleRate)`, filled `Math.random()*2-1` | **new buffer allocated + filled per call** |
| filter | `BiquadFilter(type)`, `setValueAtTime(freq)` then `expRamp(sweepTo, t+dur)` | Q left at default 1 |
| gain | `setValueAtTime(gain, t)` → `expRamp(0.0001, t+dur)` | **attack = 0 ms** |
| lifetime | `src.start(t); src.stop(t+dur)` | — |
| **missing param** | no `when` | noise cannot be offset inside a cue `[MEASURED]` |

Per-spin `Math.random()` cost `[DERIVED]` (44 100 Hz, the actual context rate of the shipped
assets — see §5):

| Cue | samples/call | worst calls/spin | samples |
|---|---|---|---|
| `spin` 0.28 s | 12 348 | 1 | 12 348 |
| `drop` 0.06 s | 2 646 | 5 | 13 230 |
| `connect` 0.035 s | 1 544 | 7 | 10 806 |
| `scatterReveal` 0.12 s | 5 292 | 3 | 15 876 |
| `scatterWin` 0.50 s | 22 050 | 1 | 22 050 |
| `whoosh` 0.50 s | 22 050 | 1 | 22 050 |
| `_sweatProc` 0.40 s | 17 640 | 3 (fallback path) | 52 920 |
| **total worst-case spin** | | **21 buffer allocations** | **≈ 149 280** |

At ~10–20 ns per `Math.random()` + Float32 store `[ESTIMATE]` that is **1.5–3.0 ms of
main-thread work per spin, in bursts**, plus 21 short-lived `AudioBuffer` allocations feeding
GC. The `_sweatProc` fallback alone re-fills a 17 640-sample buffer **every 480 ms** during
anticipation — the exact window that must not hitch. `[DERIVED]`

---

## 3. Complete sound-event inventory

Peak gain = naive sum of concurrent element gains. Post-master = `× 0.5`.
"Real peak" applies the exponential-decay overlap correction (§3b).

| # | Cue (`sound.js` line) | Trigger — game moment | Call site | Method | Frequencies (Hz) | Envelope / duration | Peak gain | Post-master dBFS | Loop |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `click()` :184 | Any UI button `pointertap` | `ui.js` ×15 (`:36,130,145,160,177,192,221,242,258,275,425,545,553,711,1194`) | 1 tone | 680 triangle | a5 ms / d50 ms | 0.120 | −24.44 | no |
| 2 | `toggle()` :185 | on/off switches | **none — dead** | 1 tone | 520 square | a5 / d60 ms | 0.080 | −27.96 | no |
| 3 | `spin()` :187-190 | Base spin start; Buy spin start | `engine.js:137`, `engine.js:105` | 1 noise + 1 tone | noise BP 500→2600; tone 180→420 sine | noise 280 ms; tone 220 ms | 0.130 | −23.74 | no |
| 4 | `drop(col)` :193-199 | Each reel column lands | `grid.js:671` | 2 tones + 1 noise | body `165−8c` → `×0.62`; warmth `×1.5` → base; noise LP 2200→500 | 160 / 100 / 60 ms | 0.340 | −15.39 | no |
| 5 | `land(col)` :200 | alias of `drop` | **none — dead** | — | — | — | — | — | no |
| 6 | `connect(step)` :204-212 | Each winning ways-connection resolves | `engine.js:205`, `:216` | 3 tones + 1 noise | `f=1500+min(step,12)·110`; `f`, `f·1.18` @60 ms, `f·0.88` @60 ms; noise BP 4200→2200 | 45 / 50 / 40 / 35 ms | 0.130 | −23.74 | no |
| 7 | `tumble(step)` :214-218 | cascade refill | **none — mechanic does not exist** | 2 tones | `f=480+min(step,10)·55`; `f`, `f·1.5` | 90 / 70 ms | 0.180 | −20.92 | no |
| 8 | `win(level)` :221-228 | Win celebration ≥15×; FS multiply moment; FS-intro START | `ui.js:1005` (lvl 2/3/4), `ui.js:1118` (lvl 2), `ui.js:1410` (lvl 2) | `n=min(6,3+level)` tones | 523.25 / 659.25 / 783.99 / 1046.5 / 1318.5 / 1568 sine | 200 ms each, 75 ms stagger | 0.480 naive | −12.40 naive | no |
| 9 | `scatter()` :230-233 | "scatter symbol resolved" | **none — dead** | 2 tones | 1318.5 + 1760 @20 ms | 220 ms | 0.280 | −17.08 | no |
| 10 | `scatterReveal()` :135-139 | Additional scatter revealed **during** anticipation only | `grid.js:642` | 2 tones + 1 noise | 1320 + 1980 @40 ms; noise BP 5000→2500 | 160 / 180 / 120 ms | 0.320 | −15.92 | no |
| 11 | `tension(step)` :236-239 | Each anticipation reel begins to fall | `grid.js:638` | 1 tone | `f=280+55·step` → `f·1.25` saw | 340 ms | 0.070 | −29.12 | no |
| 12 | `scatterWin()` :141-147 | FS trigger burst; FS retrigger burst | `grid.js:855` (from `engine.js:153,108,267`) | 5 tones + 1 noise, calls `stopSweat()` first | 523 / 659 / 784 / 1046 / 1318 triangle; noise BP 800→4000 | 320 ms each, 85 ms stagger; noise 500 ms | 0.690 naive | −9.24 naive | no |
| 13 | `whoosh()` :149-152 | Grid spirals into Free Spins | `grid.js:796` | 1 noise + 1 tone | noise BP 300→3000; tone 400→90 sine | 500 / 450 ms | 0.200 | −20.00 | no |
| 14 | `siren(dur)` :242-259 | fallback only if `startSweat` absent | `grid.js:630` else-branch — **unreachable** | 2 saw → BP(1250, Q5) → own gain | sweep 660→1180 every 300 ms; osc2 detune +10 c | 1400 ms default; a50 ms, hold, r140 ms | 0.120 | −24.44 | self-terminating |
| 15 | `startSweat()` :104-118 | Anticipation begins (2nd scatter has landed) | `grid.js:630` | file `assets/audio/sweat_loop.ogg`, gain 0.5 | — | file length 16.000 s | 0.500 | −12.04 | **yes** |
| 15f | `_sweatProc()` :119-124 | fallback when file 404s | internal | tone + noise re-triggered by `setTimeout(480 ms)` | 220→300 saw; noise BP 600→1400 | 500 / 400 ms | 0.080 | −27.96 | **yes** |
| 16 | `music.loop` :22,54-72 | First user gesture (`unlock()`) | `main.js:57`, `intro.js:137`, every `ui.js` tap | file `assets/audio/music_loop.ogg` | — | 12.000 s | 0.420 | **−7.54** | **yes** |

### 3b. Decay-corrected real peaks

Naive summing overstates the multi-note cues because the fixed exponential decay is fast.
Correcting for it `[DERIVED]`:

| Cue | Naive sum | Real instantaneous peak | Post-master dBFS (real) | Δ vs naive |
|---|---|---|---|---|
| `win(2)` 5 notes | 0.480 | 0.1707 | **−21.36** | −8.96 dB |
| `win(3)`/`win(4)` 6 notes | 0.480 | 0.1707 | **−21.36** | identical to `win(2)` |
| `scatterWin` 5 notes + noise | 0.690 | 0.2385 | **−18.45** | −9.21 dB |
| `drop` (single) | 0.340 | 0.340 | −15.39 | 0 |
| 5 × `drop` at turbo L2 (21 ms apart) | 1.700 | 0.4772 | −12.43 | −11.0 dB |

Worked example, `win()`: notes 75 ms apart, `dur` 200 ms, `gain` 0.16. At the onset of note *i*,
note *i−1* is 37.5 % through its decay → `0.16·e^(−7.378·0.375)` = 0.01006; note *i−2* is 75 %
through → 0.00063. Sum = 0.16 + 0.01006 + 0.00063 = **0.1707**.

**Headline number** `[DERIVED]`: with `music_loop.ogg` assumed mastered to a 0.9 linear peak
`[ESTIMATE]`, the music bed peaks at `0.42 × 0.9 = 0.378` = **−8.45 dBFS**. The win-celebration
cue peaks at **−21.36 dBFS**. The biggest win moment in the game is **12.9 dB quieter than the
background music**, and there is no ducking.

### 3c. Pitch ladders decoded

All four ladders are **linear in Hz**, which makes the musical interval shrink at every step.

**`drop(col)` — reel-stop ladder, `base = 165 − col·8`** `[MEASURED]` / semitones `[DERIVED]`

| Reel | Hz | Δ from previous (semitones) | Cumulative (st) |
|---|---|---|---|
| 0 | 165.0 | — | 0.000 |
| 1 | 157.0 | −0.861 | −0.861 |
| 2 | 149.0 | −0.906 | −1.766 |
| 3 | 141.0 | −0.955 | −2.721 |
| 4 | 133.0 | −1.001 | **−3.734** |

The ladder **descends a minor third across the spin.** Rising pitch is the near-universal
anticipation grammar; this one de-escalates on every reel. `[MEASURED value, ASSESSMENT on grammar]`

**`connect(step)` — win-connection ladder, `f = 1500 + min(step,12)·110`** (step is 1-based,
`engine.js:203-205`) `[MEASURED]` / semitones `[DERIVED]`

| step | Hz | Δ (st) | Cumulative (st) |
|---|---|---|---|
| 1 | 1610 | — | 0.000 |
| 2 | 1720 | +1.144 | 1.144 |
| 3 | 1830 | +1.073 | 2.217 |
| 4 | 1940 | +1.011 | 3.228 |
| 5 | 2050 | +0.955 | 4.183 |
| 6 | 2160 | +0.905 | 5.088 |
| 7 | 2270 | +0.860 | 5.945 |
| 12 (cap) | 2820 | — | 10.079 |

Direction is right; the step size **compresses 25 % from step 1 to step 7**, so the escalation
audibly flattens exactly as the win gets bigger. `[DERIVED]`

**`tension(step)` — anticipation riser, `f = 280 + 55·step`** (`step` = index within the
anticipated columns, `grid.js:638`) `[MEASURED]` / `[DERIVED]`

| step | Hz | slideTo (`×1.25`) | Δ (st) |
|---|---|---|---|
| 0 | 280 | 350 | — |
| 1 | 335 | 418.75 | +3.104 |
| 2 | 390 | 487.50 | +2.631 |
| 3 | 445 | 556.25 | +2.279 |
| 4 | 500 | 625.00 | +2.017 |

Typical case is `antStart = 2` → 3 anticipated reels → 280 / 335 / 390 Hz, **5.735 st total**.
Per-cue glide is a constant `×1.25` = **+3.863 st** in 340 ms. `[DERIVED]`

**`tumble(step)`** (dead code): `f = 480 + min(step,10)·55` → 480 … 1030 Hz, +1.877 st on step 1
falling to +0.951 st on step 10, span 7.891 st. `[DERIVED]`

**`win()` / `scatterWin()` note sets** `[DERIVED]`

| Cue | Notes (Hz) | Pitch names | Intervals (st) |
|---|---|---|---|
| `win` | 523.25, 659.25, 783.99, 1046.5, 1318.5, 1568 | C5 E5 G5 C6 E6 G6 | 4, 3, 5, 4, 3 — C-major triad, span 19 st |
| `scatterWin` | 523, 659, 784, 1046, 1318 | same triad, span 16 st | detuned −0.83 / −0.66 / +0.02 / −0.83 / −0.67 cents vs equal temperament |

Two cues in the same game use two different tunings of the same chord. Inaudible in isolation
(<1 cent) but it means there is no single pitch table. `[MEASURED]`

**`siren()`** `[DERIVED]`: sweep 660→1180 Hz = **10.06 st** per 300 ms period = **3.33 Hz yelp
rate**. Over the default 1.4 s the loop schedules segments at tt = 0, 0.3, 0.6, 0.9, 1.2 — the
final segment is truncated to 200 ms, so the last sweep runs **33 % faster** than the other four.
Detune +10 c produces a beat rate sweeping 3.82 Hz (at 660) → 6.84 Hz (at 1180).

### 3d. Where `win(level)` actually goes — the identical-tier bug

`ui.js:987-991` assigns the tier; `sound.js:224` computes `n = min(6, 3 + level)`. `[MEASURED]`

| Win (× stake) | Tier text | `level` | `n` notes | Highest note | Cue span | Audibly distinct? |
|---|---|---|---|---|---|---|
| < 15× | *(no celebration at all)* | — | 0 | — | — | **silent** |
| 15× – 74.9× | SUPERB | 2 | 5 | E6 (1318.5) | 500 ms | yes |
| 75× – 119.9× | SENSATIONAL | 3 | 6 | G6 (1568) | 575 ms | yes |
| ≥ 120× (up to the 10 000× cap) | EPIC WIN | 4 | **6** | G6 (1568) | **575 ms** | **NO — byte-identical to SENSATIONAL** |

`min(6, 3+3) = 6` and `min(6, 3+4) = 6`. A 120× win and a 10 000× max-win play **the same
five-note-plus-one arpeggio at the same gain**. `[DERIVED]` The game has a 10 000× cap and
**two** distinct win stingers, covering an 83:1 payout range with one of them.

`level` 0 and 1 are never passed by any call site. `[MEASURED]`

---

## 4. Call-site map — every `LF.sound.*` invocation

| File:line | Call | Game moment | Correct? |
|---|---|---|---|
| `intro.js:137` | `unlock()` | splash tap | no cue plays on the very first touch `[MEASURED]` |
| `main.js:57` | `unlock()` | any window pointer/key | — |
| `ui.js:36,130,145,160,177,192,221,242,258,275` | `unlock(); click()` | generic buttons, +/− bet, toggles | one cue for ten different actions |
| `ui.js:411` | `setMusic(!musicEnabled)` | music icon | no cue confirming state |
| `ui.js:412` | `setEnabled(!enabled)` | SFX icon | no cue |
| `ui.js:413` | mute-all | mute icon | no cue |
| `ui.js:425,545,553,711,1194` | `unlock(); click()` | top icons, misc, confirm dialog OK/BACK | **buy confirmation uses the generic click** |
| `ui.js:1005` | `win(level)` | win celebration opens | tiers 3 and 4 collide |
| `ui.js:1118` | `win(2)` | ×multiplier token lands on the amount | a win arpeggio used as an impact |
| `ui.js:1410` | `unlock(); win(2)` | FS-intro **START** button | a win arpeggio used as a start button |
| `engine.js:105` | `spin()` | bonus-buy spin start | same cue as a base spin |
| `engine.js:137` | `spin()` | base spin start | ok |
| `engine.js:205` | `connect(step)` | each ways connection | ok, ladder flattens |
| `engine.js:216` | `connect(1)` | fallback no-line win | ok |
| `grid.js:630` | `startSweat()` else `siren(1.2)` | anticipation start | else-branch unreachable |
| `grid.js:638` | `tension(i)` | each anticipated reel starts falling | ok |
| `grid.js:642` | `scatterReveal()` | new scatter orbits after an anticipated reel | fires **per column, not per scatter** |
| `grid.js:648` | `stopSweat()` | anticipation ends | hard cut, no fade |
| `grid.js:671` | `LF.delay(dur*0.8).then(drop(c))` | reel column impact | **86 ms early** (§6) |
| `grid.js:796` | `whoosh()` | FS transition spin-in | ok |
| `grid.js:855` | `scatterWin()` | FS trigger + FS retrigger | same cue for both |

**Total: 34 call sites, 11 distinct cues reachable.** `[MEASURED]`

---

## 5. Asset inventory — `assets\audio\`

Ogg page/identification headers parsed directly `[MEASURED]`:

| File | Bytes | Ch | Rate | Nominal bitrate | Granule pos | **Exact duration** | Actual avg bitrate | Decoded PCM in RAM |
|---|---|---|---|---|---|---|---|---|
| `music_loop.ogg` | 165 635 | 2 | 44 100 | 128 000 bps | 529 200 | **12.000 s** | 110.4 kbps `[DERIVED]` | 4.04 MB `[DERIVED]` |
| `sweat_loop.ogg` | 153 164 | **1 (mono)** | 44 100 | 80 000 bps | 705 600 | **16.000 s** | 76.6 kbps `[DERIVED]` | 2.69 MB `[DERIVED]` |
| **total** | **318 799 (311 KB)** | | | | | | | **6.73 MB resident** |

| Finding | Number | Confidence |
|---|---|---|
| Base music loop length | **12.000 s** | `[MEASURED]` |
| Losing base spin, no anticipation, LF.speed 1 | 830 ms to last symbol landing; ~1.08 s to next spin with autoplay's 250 ms gap | `[DERIVED]` from `config.js:141-142`, `grid.js:653-672`, `engine.js:174` |
| Average base spin incl. win presentation (hit 80 %, ~1.5 lines, `winHighlight` 500, `connectGap` 70, `winHold` 120) | ≈ 1.8–2.0 s | `[DERIVED]` |
| **Music loop repeats every** | **≈ 6–11 spins** | `[DERIVED]` |
| Anticipation window actually played (3 anticipated reels: 3 × [4·70 + 430·1.7] + 3 × 200 + 240) | **3 873 ms** | `[DERIVED]` |
| Fraction of `sweat_loop.ogg` ever heard | **24.2 %** — 12.13 s / 124 KB never plays | `[DERIVED]` |
| Total audio payload vs. a normal 2–8 MB slot budget | 311 KB — roughly **7 MB of unused budget** | `[MEASURED]` + `[ESTIMATE]` on the budget |

---

## 6. Audio-to-visual sync — the reel-stop cue fires early

`grid.js:671`: `LF.delay(dur * 0.8).then(() => LF.sound.drop(c))` while the tween that actually
moves the symbol runs for the full `dur` with `LF.ease.outBack` (`c1 = 1.70158`, `c3 = 2.70158`,
`core.js:22-25`). Both `LF.delay` and `LF.tween.to` scale by `LF.speed` (`core.js:31, 41`), so
the ratio is speed-invariant. `[MEASURED]`

Per-column timeline, normal speed, no anticipation (`dropStagger` 70, `dropDuration` 430,
`rowGap` 30) `[DERIVED]`:

| Reel | column starts | **`drop()` fires** | bottom row (r4) lands | top row (r0) lands | audio lead vs first impact | vs last impact |
|---|---|---|---|---|---|---|
| 0 | 0 ms | 344 ms | 430 ms | 550 ms | **−86 ms** | −206 ms |
| 1 | 70 | 414 | 500 | 620 | −86 | −206 |
| 2 | 140 | 484 | 570 | 690 | −86 | −206 |
| 3 | 210 | 554 | 640 | 760 | −86 | −206 |
| 4 | 280 | 624 | 710 | 830 | −86 | −206 |

Anticipation columns (`dur = 430 × 1.7 = 731 ms`, `rowGap` 70) `[DERIVED]`:

| | value |
|---|---|
| `drop()` fires | 585 ms after column start |
| bottom row lands | 731 ms |
| top row lands | 1 011 ms |
| **audio lead** | **−146 ms** first impact, **−426 ms** last impact |

Against ITU-R BT.1359-1 subjective thresholds — detectability **+45 ms** audio-ahead /
−125 ms audio-behind; acceptability **+90 ms** ahead / −185 ms behind [4] `[MEASURED]`:

| Case | Lead | vs +45 ms detectability | vs +90 ms acceptability |
|---|---|---|---|
| Normal reel stop | 86 ms early | **1.9× over** | marginal (0.96×) |
| Anticipation reel stop | 146 ms early | **3.2× over** | **1.6× over — outside acceptability** |

The anticipation reel stop — the single most scrutinised moment in the game — is the one where
the sound is furthest ahead of the picture.

### 6b. Reel-stop cadence vs. cue length

`drop()` body tone is 160 ms of `dur`, ~49 ms to −20 dB. The stagger between reel-stop cues is
`dropStagger × LF.speed` `[DERIVED]`:

| Speed setting | `LF.speed` (`ui.js:1158`) | cue-to-cue stagger | cues overlapping within their −20 dB window | real peak (post-master) |
|---|---|---|---|---|
| Normal | 1.00 | **70 ms** | 1–2 | −15.39 dBFS |
| Quick (L1) | 0.55 | **38.5 ms** | 2 | ≈ −13.8 dBFS `[DERIVED]` |
| Turbo (L2) | 0.30 | **21 ms** | **3–4** | **−12.43 dBFS** `[DERIVED]` |

At turbo the five reel-stop cues fire at 103 / 124 / 145 / 166 / 187 ms — the entire reel-stop
sequence is compressed into **84 ms**, shorter than one `drop` cue's own −20 dB tail. It does
**not** clip (real sum 0.477 < 1.0) but it reads as a **single smeared thud instead of five reel
stops**. `[DERIVED]` The remedy is not gain, it is shortening the cue and pitching it up per
reel so the ear separates the hits.

---

## 7. Coverage matrix — every game moment

`✓` correct cue · `≈` a cue plays but it is the wrong one · `✗` silent

| # | Game moment | Where in code | Cue | State |
|---|---|---|---|---|
| 1 | First touch on the splash | `intro.js:137` | none (`unlock()` only) | ✗ |
| 2 | Music starts after unlock | `sound.js:70` `src.start(0)` | hard start at gain 0.42, no fade-in | ≈ |
| 3 | Button **hover** | 11 × `pointerover` in `ui.js`, all alpha-only | none | ✗ |
| 4 | Button press (any) | `click()` ×15 | 680 Hz triangle, identical every time | ≈ |
| 5 | Bet **+** vs bet **−** | `ui.js:145/160` | same `click()` both directions | ≈ |
| 6 | Bet max | `ui.js` | `click()` | ≈ |
| 7 | Turbo / speed rocker | `ui.js:1157-1158` | `click()` | ≈ |
| 8 | Autoplay start / stop | `ui.js:1220` | `click()` | ≈ |
| 9 | SFX / music / mute toggles | `ui.js:411-413` | `click()` — no state-confirming cue, `toggle()` exists but is never called | ≈ |
| 10 | **Insufficient balance** | `engine.js:90`, `engine.js:130` — `flashMessage("Guthaben zu niedrig")` | **none** | ✗ |
| 11 | Buy menu open | `engine.js:81` | `click()` | ≈ |
| 12 | **Buy confirm (money committed)** | `ui.js:1332` → `_confirmDialog` OK → `ui.js:1194` handler | generic `click()` | ✗ (no commitment cue) |
| 13 | Boost toggle on / off | `ui.js:1336` | `click()` | ≈ |
| 14 | Base spin start | `engine.js:137` | `spin()` | ✓ |
| 15 | Buy spin start | `engine.js:105` | `spin()` — identical to a base spin | ≈ |
| 16 | **Free-spin spin start** | `engine.js:244` `spawnAll()` — **no `spin()` call** | **none** | ✗ |
| 17 | Reel column lands (normal) | `grid.js:671` | `drop(col)`, descending ladder, 86 ms early | ≈ |
| 18 | **Anticipation reel lands** | `grid.js:639` → same `_dropColumn` → same `drop(c)` | **identical cue to a normal stop** | ✗ |
| 19 | 1st scatter lands | Phase-1 normal drop, `grid.js:617` | **none** — `scatter()` exists, never called | ✗ |
| 20 | 2nd scatter lands | Phase-1 normal drop | **none** | ✗ |
| 21 | Anticipation begins | `grid.js:630` | `startSweat()` file loop, gain 0.5 | ✓ |
| 22 | Anticipation loop start | `sound.js:112` `src.start(0)` | no fade-in | ≈ |
| 23 | Each anticipated reel begins | `grid.js:638` | `tension(i)` riser | ✓ |
| 24 | Scatter revealed during anticipation | `grid.js:642` | `scatterReveal()` — once per **column**, not per scatter | ≈ |
| 25 | Anticipation resolves **without** a trigger | `grid.js:648` `stopSweat()` | hard `src.stop()`, no fade, **no release/deflate cue** | ✗ |
| 26 | Anticipation resolves **with** a trigger | `scatterWin()` calls `stopSweat()` first | hard cut into the fanfare | ≈ |
| 27 | `scatterTension()` hold | `grid.js:847` — 320 ms (3+ SC) / 160 ms (2 SC) | **none** | ✗ |
| 28 | Win connection resolves | `engine.js:205` | `connect(step)` rising ladder | ✓ |
| 29 | Win counter ticks up per connection | `engine.js:206` `setWin()` | **none** | ✗ |
| 30 | All connections lit, board held | `engine.js:211` `winHold` 120 ms | **none** | ✗ |
| 31 | Winning symbols fade out together | `engine.js:212` `clearWins` | **none** | ✗ |
| 32 | Win < 15× (the vast majority of the 80 % hit rate) | `engine.js:187` gate | **no stinger at all** — only `connect()` clicks | ✗ |
| 33 | Win 15–74.9× SUPERB | `ui.js:1005` | `win(2)` | ✓ |
| 34 | Win 75–119.9× SENSATIONAL | `ui.js:1005` | `win(3)` | ✓ |
| 35 | Win ≥ 120× EPIC (up to 10 000×) | `ui.js:1005` | `win(4)` = **identical to `win(3)`** | ✗ |
| 36 | **Win counter roll-up**, 48 steps over 1 800–2 500 ms | `ui.js:1011-1016` | **none — no tick, no riser, no terminator** | ✗ |
| 37 | Roll-up crosses a higher tier mid-count | not implemented | **none** | ✗ |
| 38 | Win banner dismiss / fade | `ui.js:1019` | **none** | ✗ |
| 39 | FS trigger burst | `grid.js:855` | `scatterWin()` fanfare | ✓ |
| 40 | FS transition (grid spirals in, 600 ms) | `grid.js:796` | `whoosh()` — 500 ms noise, ends 100 ms before the visual | ≈ |
| 41 | FS transition **arrival** / impact | end of `playFSTransition` | **none** | ✗ |
| 42 | FS intro screen appears | `ui.js:1386` | **none** | ✗ |
| 43 | FS **START** pressed | `ui.js:1410` | `click()` + `win(2)` — a win arpeggio | ✗ |
| 44 | **Free-spins music** | `sound.js:22` — one `musicUrl`, one buffer | **same 12 s base loop throughout the feature** | ✗ |
| 45 | FS counter update (`n / total`) | `ui.js:1057` | **none** | ✗ |
| 46 | **FS multiplier increments** (`start 2`, `perSpin 3`, `max 5000`) | `engine.js:258-259` → `setFSMultiplier` sets text only | **none** | ✗ |
| 47 | `flashMultiplier()` full 700 ms pop animation | `ui.js:1063-1092` | **none — and never called by the engine** | ✗ |
| 48 | ×multiplier token flies onto the amount | `ui.js:1113-1118` | `win(2)` on impact | ≈ |
| 49 | Multiplied amount rolls up, 22 steps × 14 ms | `ui.js:1122-1126` | **none** | ✗ |
| 50 | Retrigger `+N FREE SPINS` | `engine.js:265-267` | `scatterWin()` — same cue as the original trigger | ≈ |
| 51 | FS end screen (3 500 ms) | `ui.js:1355-1382` | **none** | ✗ |
| 52 | Balance debited / credited | `engine.js:141`, `:183` | **none** | ✗ |
| 53 | Max-win cap reached (10 000×) | `engine.js:181` | **none** | ✗ |
| 54 | Tab backgrounded | no `visibilitychange` handler | **music keeps playing** | ✗ |
| 55 | SFX muted while the sweat loop is running | `startSweat()` `sound.js:104-118` — **no `this.enabled` check** | **loop keeps playing at −12 dBFS** | ✗ bug |
| 56 | Music toggled off then on | `stopMusic`/`startMusic` create a new `BufferSource` at `start(0)` | **loop restarts from 0:00, hard cut both ways** | ✗ |
| 57 | Tumble / cascade escalating pitch | `tumble()` exists; game is WAYS with **no tumble** (`config.js:3`) | N/A — orphan code | n/a |

**Tally** `[DERIVED]`: 56 applicable moments — **7 ✓ correct, 16 ≈ wrong/degraded, 33 ✗ silent.**
**59 % of the game's moments make no sound at all.**

### 7b. The 13 specifically requested checks

| # | Requested feature | Present? | Evidence | Numbers as built |
|---|---|---|---|---|
| 1 | Per-reel-stop **pitch ladder** | **inverted** | `sound.js:195` `base = 165 − col·8` | descends 3.734 st across 5 reels |
| 2 | **Anticipation** reel stop distinct from normal | **NO** | `grid.js:639` calls the same `_dropColumn` → same `drop(c)` | only difference is timing: 585 ms vs 344 ms |
| 3 | **Scatter land** cue | **NO** | `scatter()` `sound.js:230` has 0 call sites | 1318.5 + 1760 Hz cue exists, is unreachable |
| 4 | Tumble / cascade **escalating pitch** | code exists, mechanic does not | `tumble()` 0 call sites; `config.js:3` "kein Tumble" | `f = 480 + min(step,10)·55` |
| 5 | **Multiplier increment pop** | **NO** | `engine.js:258-259`; `ui.js:1049` text-only | multiplier goes 2 → 5 → 8 … → 5000 silently |
| 6 | **Win-tier stingers** | 3 tiers declared, **2 audible** | `ui.js:989-991` + `sound.js:224` | 15× / 75× / 120×; `n = min(6,3+level)` collapses 3 and 4 |
| 7 | Counter **roll-up tick** tracking the count | **NO** | `ui.js:1011-1016`, `ui.js:1122-1126` | 48 steps / 1 800–2 500 ms (26.7→19.2 Hz); FS: 22 steps / 308 ms (71.4 Hz) |
| 8 | **Big-win music layer swap** | **NO** | one `musicBuffer`, one `musicUrl` | 12.000 s loop, unchanged from first spin to max win |
| 9 | **Free-spins music** | **NO** | `sound.js:22` | same base loop for the whole feature |
| 10 | Button **click** | yes, undifferentiated | `click()` ×15 | 680 Hz tri, 50 ms, gain 0.12, **zero variation** |
| 11 | Button **hover** | **NO** | 11 `pointerover` handlers, all alpha-only | — |
| 12 | **Balance-insufficient** cue | **NO** | `engine.js:90`, `:130` | toast text only |
| 13 | **Buy-confirm** cue | **NO** | `ui.js:1332` → generic OK button | a 104× or 144× stake commitment sounds like a menu tap |
| 14 | **Music ducking during wins** | **NO** | `musicGain.gain` written once at `sound.js:36`, never automated | music sits 12.9 dB **above** the win cue |

---

## 8. Defect list, ranked by audible damage

| ID | Defect | File:line | Measured | Consequence |
|---|---|---|---|---|
| D1 | Music bus bypasses master and is louder than every SFX | `sound.js:37` vs `:33` | music −7.54 dBFS bus gain vs win cue −21.36 dBFS real peak | **12.9 dB** — the celebration is buried under the loop `[DERIVED]` |
| D2 | Zero ducking anywhere | `sound.js:36` | 1 write, 0 automations | nothing ever makes room for a win |
| D3 | EPIC and SENSATIONAL are the same sound | `sound.js:224` | `min(6,3+3) = min(6,3+4) = 6` | 120× and 10 000× are indistinguishable |
| D4 | 80 % of hits get no stinger | `engine.js:187` | gate at `totalX >= 15`; stated hit rate 80 %, FS 1-in-141 (`config.js:174`) | the most common win in the game is 4 handcuff clicks |
| D5 | No roll-up audio | `ui.js:1011-1016` | 1 800 / 2 150 / 2 500 ms of silent counting | the longest single moment in the game has no sound |
| D6 | Reel-stop ladder descends | `sound.js:195` | −3.734 st over 5 reels | anticipation grammar runs backwards |
| D7 | Anticipation reel stop is not distinct | `grid.js:639,671` | same cue, +241 ms later | the payoff reel sounds like a nothing reel |
| D8 | Reel-stop cue is 86 / 146 ms early | `grid.js:671` (`dur × 0.8`) | vs ITU +45 ms detect / +90 ms accept [4] | audible desync on every single spin |
| D9 | Scatters 1 and 2 land silently | `grid.js:617`; `scatter()` unreachable | 0 call sites | the two symbols that decide the session make no sound |
| D10 | Multiplier increments silently | `engine.js:258` | +3 per FS spin, cap 5 000 | the feature's core escalation is mute |
| D11 | Free spins share base-game music | `sound.js:22` | 1 URL, 1 buffer | no state change signal at the biggest state change |
| D12 | 12.000 s music loop | `music_loop.ogg` header | repeats every ≈6–11 spins | loop fatigue inside one minute `[DERIVED]` |
| D13 | Sweat loop keeps playing when SFX are muted | `sound.js:104-118` | no `this.enabled` check on that path | mute button does not mute |
| D14 | All loops start/stop hard, no fades | `sound.js:70, 77, 112, 130` | `start(0)` / `stop()` with no ramp | click on every music toggle and anticipation end |
| D15 | Music toggle restarts the loop from 0:00 | `sound.js:64-72` | new `BufferSource` each time | toggling is a musical reset, not a mute |
| D16 | Uniform 5 ms attack on every tone | `sound.js:154` — `attack` never overridden | 1 value, 11 cues | impacts are soft, risers are abrupt |
| D17 | Zero variation / round-robin | all cues | `click()` identical 15×/session ×N spins | machine-gunning; the 1 610 Hz square `connect()` fires ~1.5×/spin at 80 % hit |
| D18 | Linear-Hz ladders | `sound.js:195,207,215,237` | `connect` step size shrinks 1.144 → 0.860 st | escalation flattens as the win grows |
| D19 | No compressor / limiter | grep `createDynamicsCompressor` = 0 | — | no clip safety when cues stack |
| D20 | Noise buffer re-allocated per call | `sound.js:172-174` | ≈149 280 samples + 21 allocations / worst-case spin | 1.5–3.0 ms bursty main-thread cost `[DERIVED]`/`[ESTIMATE]` |
| D21 | No `visibilitychange` handling | grep = 0 | — | music plays into a backgrounded tab; Stake Engine mutes on exactly this condition [1] |
| D22 | `_noise` has no `when` | `sound.js:169` | — | no layer can be placed late inside a cue |
| D23 | Turbo smears the reel-stop sequence | `ui.js:1158`, `grid.js:653` | 5 cues inside 84 ms at `LF.speed 0.3` | five reel stops read as one thud `[DERIVED]` |
| D24 | Dead cues shipped | `toggle`, `land`, `tumble`, `scatter`, `siren` | 5 of 16 registry entries unreachable | ~31 % of the declared sound design does not exist at runtime |
| D25 | 75.8 % of `sweat_loop.ogg` never plays | 16.000 s file, 3.873 s window | 124 KB dead payload | `[DERIVED]` |
| D26 | Config values `scatterTension: 1300` / `scatterTensionShort: 350` are unused | `config.js:153-154` vs `grid.js:847` (hardcoded 320 / 160) | 4.06× shorter than configured | the anticipation hold the config describes is not the one that ships |

---

## 9. What modern (2021+) web-slot audio does that this does not

Only sourced items are listed. Values I could not source are in **GAPS**, not invented here.

| Capability | Modern reference | Number | Confidence | SLOT 1 |
|---|---|---|---|---|
| Channel/bus separation | Stake Engine `utils-sound` exposes **three independent player channels**: `music` (looping bed), `loop` (looping SFX), `once` (one-shots), all over one Howler instance with separate playback state [1] | 3 channels | `[MEASURED]` | 2 unlinked gain nodes, no channel concept |
| Per-cue pitch variation | Stake Engine exposes `rate(rateOptions)` as a first-class sound API (playback-rate = pitch on sample playback) [1] | API present | `[MEASURED]` | `playbackRate` grep = 0 |
| Volume transitions | Stake Engine exposes `fade(fadeOptions)` as an async volume transition; Howler `fade()` takes (from, to, duration ms) [1][9] | ms-parameterised | `[MEASURED]` | no ramps on any bus |
| Suspend on background | Stake Engine mutes when `AudioContext.state !== "running"` **or** `document.visibilityState !== "visible"`, calling `Howler.mute(true)` + volume 0, reversing on return [1] | 2 conditions | `[MEASURED]` | neither handled |
| Event-bus integration | The RGS/frontend contract is a **bookEvent stream** the presentation layer subscribes to: `reveal`, `winInfo`, `setWin`, `updateFreeSpin`, `freeSpinCounterShow`, `freeSpinCounterUpdate` [2] | 6+ named events | `[MEASURED]` | 34 hard-coded method calls scattered over 5 files |
| Music state model | Stake Engine's `createPlayMusic` calls `pauseAllMusic()` before starting a new track — i.e. **music is a state machine with at least one track per game state** [1] | ≥2 tracks assumed by the API shape | `[MEASURED]` (API) / `[DERIVED]` (implication) | 1 track total |
| Loudness target | G.A.N.G. / platform guidance: **−24 LUFS console, −16 LUFS portable/mobile**; Sony **−23 LUFS** with a −25…−20 window; true peak **≤ −1 dBTP** [5] | −16 LUFS mobile | `[MEASURED]` | never measured; no integrated-loudness stage exists |
| A/V sync budget | ITU-R BT.1359-1: detectability **+45 ms** audio-ahead / **−125 ms** behind; acceptability **+90 / −185 ms** [4] | +45 / +90 ms | `[MEASURED]` | 86 ms and 146 ms early |
| Scheduling accuracy | Lookahead scheduler: **25 ms `setTimeout` tick, 100 ms `scheduleAheadTime`**, every event's start time computed against `ctx.currentTime` so hardware, not the JS timer, fires it [3] | 25 ms / 100 ms | `[MEASURED]` | cues fired directly from `setTimeout`/promise chains on the UI thread |
| Web Audio clock granularity | Render quantum = **128 frames** = 2.90 ms @44.1 kHz, 2.67 ms @48 kHz [7] | 128 frames | `[MEASURED]` / `[DERIVED]` | irrelevant today — nothing is sample-scheduled |
| Compressor defaults to deviate from | `DynamicsCompressorNode` spec defaults: threshold −24 dB, knee 30 dB, ratio 12, attack 0.003 s, release 0.25 s [7] | 5 params | `[MEASURED]` | node absent |
| Layered/stem music | Beds run as 4–5 stems (drums, pads, lead motif, ambience) faded in/out on win streaks, bonus triggers and idle time [8] | 4–5 stems | `[OBSERVED]` (trade description, not a measured spec) | 1 stereo file |
| Reel-stop pitch as a ladder | Reel-stop clicks are tuned to a deliberate frequency band and win fanfares are **scaled in length and pitch to the payout size** rather than fired as one fixed sample [8] | qualitative | `[OBSERVED]` | fixed sample per tier, and two tiers collide |

---

## 10. Target parameter set for the rebuild

Every value below is a proposal, tagged. Nothing here is claimed to be measured from a shipped
commercial title unless marked `[MEASURED]`.

### 10a. Bus topology

| Bus | Gain | dBFS | Parent | Confidence |
|---|---|---|---|---|
| `sfxBus` | 0.70 | −3.10 | `masterBus` | `[ESTIMATE]` |
| `uiBus` | 0.50 | −6.02 | `masterBus` | `[ESTIMATE]` |
| `musicBus` | 0.45 | −6.94 | `masterBus` | `[ESTIMATE]` |
| `masterBus` | 1.00 | 0.00 | `compressor` | — |
| `compressor` | threshold −10 dB, knee 6 dB, ratio 4:1, attack 3 ms, release 150 ms | — | `destination` | `[ESTIMATE]`, deviating from spec defaults −24/30/12/0.003/0.25 `[MEASURED]` [7] |
| integrated target | **−16 LUFS**, true peak **≤ −1 dBTP** | — | — | `[MEASURED]` guidance [5] |

Mute must ramp `sfxBus`/`uiBus` to 0 over **80 ms** rather than gating each call — this alone
fixes D13. `[DERIVED]`

### 10b. Ducking (fixes D1/D2)

`musicBus.gain.setTargetAtTime(target, now, timeConstant)`. For a 95 % settle in *T*, use
`τ = T/3` `[DERIVED]`.

| Event | Duck to | dB | Attack (95 %) | τ attack | Release (95 %) | τ release |
|---|---|---|---|---|---|---|
| Win stinger, tier 1–2 | 0.71 × | −3.0 | 90 ms | 0.030 | 350 ms | 0.117 |
| Win stinger, tier 3+ | 0.50 × | −6.0 | 120 ms | 0.040 | 400 ms | 0.133 |
| Anticipation bed active | 0.35 × | −9.1 | 250 ms | 0.083 | 500 ms | 0.167 |
| FS trigger fanfare | 0.25 × | −12.0 | 60 ms | 0.020 | 700 ms | 0.233 |
| Roll-up in progress | 0.60 × | −4.4 | 150 ms | 0.050 | 400 ms | 0.133 |

### 10c. Geometric pitch ladders (fixes D6/D18)

Equal temperament ratio `2^(1/12) = 1.0594631` `[DERIVED]`.

**Reel stop, ascending +1.5 st/reel from 140 Hz** (`r = 2^(1.5/12) = 1.0905077`):

| Reel | Hz | cumulative st |
|---|---|---|
| 0 | 140.0 | 0.0 |
| 1 | 152.7 | 1.5 |
| 2 | 166.5 | 3.0 |
| 3 | 181.5 | 4.5 |
| 4 | 197.9 | 6.0 |

**Anticipation reel stop** = the same index **+5 st** (`×1.33484`) plus a 40 Hz sub layer,
120 ms, gain 0.22, and a 400 ms reverse-swell placed 400 ms *before* impact. `[ESTIMATE]`

**Win connection, constant +1.00 st/step from 1 400 Hz**: step *n* = `1400 × 1.0594631^(n−1)`
→ 1400, 1483, 1571, 1665, 1764, 1869, 1980 … cap at step 12 = 2 643 Hz. `[DERIVED]`

**Anticipation riser, +3 st/reel from 260 Hz** (`r = 1.1892071`): 260, 309.2, 367.6, 437.2,
519.9 Hz. `[DERIVED]`

**Scatter land, +4 st per scatter from 880 Hz** (`r = 1.2599210`): 880, 1108.7, 1396.9, 1760.0,
2217.5 Hz — one cue per scatter, not per column (fixes D9 and moment #24). `[DERIVED]`

### 10d. Win tiers (fixes D3/D4)

7 tiers on a 10 000× cap, replacing 3-with-a-collision. Thresholds `[ESTIMATE]`; roll-up
durations `[ESTIMATE]`; tick rates `[DERIVED]` from the 8–16 Hz discrete-tick readability band.

| Tier | Threshold (× stake) | Stinger notes | Roll-up ms | Tick Hz | Tick pitch sweep | Music layer |
|---|---|---|---|---|---|---|
| micro | 0.1× – 4.9× | 2 | 0 (instant) | — | — | unchanged |
| nice | 5× – 14.9× | 3 | 900 | 12 | +5 st | unchanged |
| big | 15× – 39.9× | 4 | 1 600 | 12 | +7 st | duck −3 dB |
| super | 40× – 99.9× | 5 | 2 600 | 14 | +9 st | duck −6 dB |
| mega | 100× – 299.9× | 6 | 4 000 | 14 | +12 st | swap to `bigwin_a` |
| epic | 300× – 999.9× | 7 | 5 500 | 16 | +14 st | swap to `bigwin_b` |
| max | ≥ 1 000× (to 10 000×) | 8 | 8 000 | 16 | +17 st | swap to `bigwin_max` |

Roll-up tick must be driven by the **displayed value**, not the loop index, because
`ui.js:1013` eases the value with `outQuad` — the delta per step is large early and small late.
Pitch maps to `p = displayed / target`, not to `i / steps`. `[DERIVED]`

Current roll-up rates for reference `[DERIVED]`: celebration 48 steps over 1 800 / 2 150 /
2 500 ms = **26.7 / 22.3 / 19.2 Hz**; FS multiply 22 steps × 14 ms = **71.4 Hz**. Both are above
the ~20 Hz discrete-event flutter limit, so a 1:1 tick is not usable — decimate the celebration
to every 2nd step (13.3 / 11.2 / 9.6 Hz) and replace the FS multiply tick with a **continuous
308 ms riser**. `[DERIVED]`

### 10e. Envelopes per cue class (fixes D16)

| Class | Attack | Decay shape | Notes |
|---|---|---|---|
| Impact (reel stop, multiplier pop) | **1 ms** | exp to −40 dB over 60 % of `dur` + 180 ms tail | current uniform 5 ms is 5× too slow |
| UI click | 2 ms | exp, 40 ms | plus ±4 % rate randomisation |
| Riser / tension | **60 ms** | linear hold, 40 ms release | current 5 ms makes risers start abruptly |
| Melodic (stinger notes) | 8 ms | exp over full `dur` | keep |
| Loop bed | 400 ms fade-in / 350 ms fade-out | — | fixes D14 |

### 10f. Variation (fixes D17)

| Parameter | Value | Confidence |
|---|---|---|
| Rate randomisation, UI cues | ±4 % (±0.68 st) | `[ESTIMATE]` |
| Rate randomisation, impact cues | ±7 % (±1.17 st) | `[ESTIMATE]` |
| Round-robin variants per repeated one-shot | 4 | `[ESTIMATE]` |
| Retrigger guard (same cue) | 35 ms | `[ESTIMATE]` |
| Polyphony cap, oldest-steal | 12 voices | `[ESTIMATE]` |
| Shared noise buffer, generated once | 2.000 s mono @44 100 = 88 200 samples = 352.8 KB Float32, played from a random offset | `[DERIVED]` — removes ~149 k `Math.random()` per spin |

### 10g. Music (fixes D11/D12/D15)

| Track | Min length | Loop points | Confidence |
|---|---|---|---|
| `base_loop` | **90 s** (vs 12.000 s today) | sample-accurate | `[ESTIMATE]` |
| `freespins_loop` | 75 s | sample-accurate | `[ESTIMATE]` |
| `bigwin_a` / `bigwin_b` / `bigwin_max` | 8 / 12 / 20 s | one-shot, tempo-matched to the bed | `[ESTIMATE]` |
| Crossfade between states | 600 ms equal-power | `[ESTIMATE]` |
| Toggle behaviour | fade `musicBus` to 0 over 300 ms and **keep the source running**; never recreate the BufferSource | `[DERIVED]` — fixes the 0:00 restart |
| Backgrounded tab | mute on `visibilitychange`, restore on return | `[MEASURED]` pattern [1] |

### 10h. Timing corrections

| Fix | From | To | Confidence |
|---|---|---|---|
| Reel-stop cue offset | `dur × 0.8` (86 ms early) | `dur × 1.0` **+ 12 ms** (audio 12 ms *late*, inside the −125 ms comfort side of [4]) | `[DERIVED]` |
| Anticipation reel-stop offset | `dur × 0.8` (146 ms early) | `dur × 1.0` + 12 ms | `[DERIVED]` |
| Reel-stop stagger at turbo | 21 ms (`dropStagger 70 × 0.3`) | floor at **45 ms** regardless of `LF.speed`, and shorten the cue to a 55 ms `dur` at turbo | `[DERIVED]` from the 84 ms smear window |
| Scheduling | UI-thread `setTimeout` | 25 ms scheduler tick, 100 ms `scheduleAheadTime`, all starts as `ctx.currentTime + Δ` | `[MEASURED]` [3] |

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "_meta": {
    "doc": "references/_audit/02-current-audio.md",
    "subject": "SLOT 1 audio audit",
    "measuredBlockDescribes": "the CURRENT build",
    "targetBlockDescribes": "the REPLACEMENT spec",
    "confidenceLegend": ["MEASURED", "OBSERVED", "DERIVED", "ESTIMATE"]
  },

  "measured": {
    "graph": {
      "masterGainLinear": 0.5,
      "masterGainDb": -6.02,
      "musicGainLinear": 0.42,
      "musicGainDb": -7.54,
      "musicBypassesMaster": true,
      "busCount": 2,
      "compressorPresent": false,
      "pannerPresent": false,
      "convolverPresent": false,
      "playbackRateUsed": false,
      "visibilityHandlerPresent": false
    },
    "primitives": {
      "toneAttackSecDefault": 0.005,
      "toneAttackOverriddenByAnyCue": false,
      "toneDecayFloor": 0.0001,
      "toneStopTailSec": 0.02,
      "noiseAttackSec": 0.0,
      "noiseSupportsWhenOffset": false,
      "decayFractionToMinus20dbByGain": {
        "0.18": 0.307, "0.16": 0.312, "0.12": 0.325,
        "0.08": 0.344, "0.07": 0.351, "0.05": 0.370
      }
    },
    "cueGains": {
      "click": 0.12, "toggle": 0.08, "spinPeak": 0.13, "dropPeak": 0.34,
      "connectPeak": 0.13, "tumblePeak": 0.18, "winPeakNaive": 0.48,
      "winPeakReal": 0.1707, "scatterPeak": 0.28, "scatterRevealPeak": 0.32,
      "tensionPeak": 0.07, "scatterWinPeakNaive": 0.69, "scatterWinPeakReal": 0.2385,
      "whooshPeak": 0.20, "sirenPeak": 0.12, "sweatFileGain": 0.50,
      "sweatProcPeak": 0.08, "playSfxDefaultGain": 0.6
    },
    "postMasterDbfs": {
      "click": -24.44, "spin": -23.74, "drop": -15.39, "connect": -23.74,
      "winReal": -21.36, "scatterReveal": -15.92, "tension": -29.12,
      "scatterWinReal": -18.45, "whoosh": -20.00, "sweatFile": -12.04,
      "sweatProc": -27.96, "musicBus": -7.54
    },
    "ladders": {
      "reelStopHz": [165, 157, 149, 141, 133],
      "reelStopFormula": "165 - col*8",
      "reelStopSemitonesTotal": -3.734,
      "reelStopDirection": "descending",
      "connectFormula": "1500 + min(step,12)*110",
      "connectHzStep1to7": [1610, 1720, 1830, 1940, 2050, 2160, 2270],
      "connectSemitonesStep1to7": 5.945,
      "connectStepSizeStFirst": 1.144,
      "connectStepSizeStSeventh": 0.860,
      "tensionFormula": "280 + step*55",
      "tensionHz": [280, 335, 390, 445, 500],
      "tensionGlideRatio": 1.25,
      "tensionGlideSemitones": 3.863,
      "tumbleFormula": "480 + min(step,10)*55",
      "winNotesHz": [523.25, 659.25, 783.99, 1046.5, 1318.5, 1568],
      "winNoteCountFormula": "min(6, 3 + level)",
      "winNoteDurSec": 0.2,
      "winNoteStaggerSec": 0.075,
      "scatterWinNotesHz": [523, 659, 784, 1046, 1318],
      "scatterWinNoteDurSec": 0.32,
      "scatterWinNoteStaggerSec": 0.085,
      "scatterWinSpanSec": 0.66,
      "sirenLoHz": 660, "sirenHiHz": 1180, "sirenPeriodSec": 0.30,
      "sirenSweepSemitones": 10.06, "sirenYelpRateHz": 3.33,
      "sirenBandpassHz": 1250, "sirenBandpassQ": 5, "sirenDetuneCents": 10,
      "sirenDefaultDurSec": 1.4
    },
    "winTiers": {
      "thresholdsX": [15, 75, 120],
      "tierNames": ["SUPERB", "SENSATIONAL", "EPIC WIN"],
      "soundLevels": [2, 3, 4],
      "noteCounts": [5, 6, 6],
      "tier3And4Identical": true,
      "distinctAudibleTiers": 2,
      "maxWinX": 10000,
      "celebrationGateX": 15
    },
    "rollUp": {
      "celebrationSteps": 48,
      "celebrationDurMsByLevel": { "2": 1800, "3": 2150, "4": 2500 },
      "celebrationStepMs": { "2": 37.5, "3": 44.79, "4": 52.08 },
      "celebrationRateHz": { "2": 26.7, "3": 22.3, "4": 19.2 },
      "celebrationValueEasing": "outQuad",
      "celebrationHoldMs": 750,
      "celebrationFadeOutMs": 280,
      "fsMultiplySteps": 22,
      "fsMultiplyStepMs": 14,
      "fsMultiplyDurMs": 308,
      "fsMultiplyRateHz": 71.4,
      "tickSoundPresent": false
    },
    "timing": {
      "dropStaggerMs": 70,
      "dropDurationMs": 430,
      "rowGapNormalMs": 30,
      "rowGapAnticipationMs": 70,
      "antiSlowFactor": 1.7,
      "dropDurationAnticipationMs": 731,
      "dropSoundOffsetFraction": 0.8,
      "dropSoundAtMs": 344,
      "dropSoundAtAnticipationMs": 585,
      "firstImpactMs": 430,
      "lastImpactMs": 550,
      "audioLeadNormalMs": 86,
      "audioLeadAnticipationMs": 146,
      "sweatPauseMs": 200,
      "anticipationTotalMs": 3873,
      "scatterTensionActualMs": { "3plusScatters": 320, "2scatters": 160 },
      "scatterTensionConfigMs": { "3plusScatters": 1300, "2scatters": 350 },
      "configValuesUnused": true,
      "connectGapMs": 70,
      "winHoldMs": 120,
      "winHighlightMs": 500,
      "betweenSpinsFsMs": 720,
      "autoplayGapMs": 250,
      "speedFactors": { "normal": 1.0, "quick": 0.55, "turbo": 0.3 },
      "reelStopStaggerMsBySpeed": { "normal": 70, "quick": 38.5, "turbo": 21 },
      "turboReelStopWindowMs": 84
    },
    "assets": {
      "fileCount": 2,
      "totalBytes": 318799,
      "musicLoop": {
        "file": "assets/audio/music_loop.ogg", "bytes": 165635, "channels": 2,
        "sampleRate": 44100, "nominalBitrateBps": 128000, "granulePos": 529200,
        "durationSec": 12.0, "actualBitrateKbps": 110.4, "decodedPcmMb": 4.04
      },
      "sweatLoop": {
        "file": "assets/audio/sweat_loop.ogg", "bytes": 153164, "channels": 1,
        "sampleRate": 44100, "nominalBitrateBps": 80000, "granulePos": 705600,
        "durationSec": 16.0, "actualBitrateKbps": 76.6, "decodedPcmMb": 2.69,
        "fractionEverPlayed": 0.242
      },
      "decodedPcmTotalMb": 6.73
    },
    "coverage": {
      "registryEntries": 16,
      "reachableCues": 11,
      "deadCues": ["toggle", "land", "tumble", "scatter", "siren"],
      "callSites": 34,
      "gameMomentsApplicable": 56,
      "momentsCorrect": 7,
      "momentsWrongCue": 16,
      "momentsSilent": 33,
      "silentFraction": 0.589
    },
    "perf": {
      "noiseSamplesPerWorstSpin": 149280,
      "audioBufferAllocsPerWorstSpin": 21,
      "mainThreadCostMsPerSpinLow": 1.5,
      "mainThreadCostMsPerSpinHigh": 3.0,
      "sweatProcRetriggerMs": 480,
      "sweatProcSamplesPerRetrigger": 17640
    }
  },

  "external": {
    "ituBt1359DetectAudioAheadMs": 45,
    "ituBt1359DetectAudioBehindMs": -125,
    "ituBt1359AcceptAudioAheadMs": 90,
    "ituBt1359AcceptAudioBehindMs": -185,
    "loudnessTargetConsoleLufs": -24,
    "loudnessTargetMobileLufs": -16,
    "loudnessTargetSonyLufs": -23,
    "loudnessSonyWindowLufs": [-25, -20],
    "truePeakCeilingDbtp": -1,
    "schedulerTickMs": 25,
    "scheduleAheadTimeMs": 100,
    "renderQuantumFrames": 128,
    "renderQuantumMsAt44100": 2.90,
    "renderQuantumMsAt48000": 2.67,
    "compressorSpecDefaults": {
      "thresholdDb": -24, "kneeDb": 30, "ratio": 12,
      "attackSec": 0.003, "releaseSec": 0.25
    },
    "stakeEngineChannels": ["music", "loop", "once"],
    "stakeEngineMuteConditions": ["audioContextNotRunning", "documentNotVisible"],
    "stakeEngineBookEvents": ["reveal", "winInfo", "setWin", "updateFreeSpin", "freeSpinCounterShow", "freeSpinCounterUpdate"],
    "modernMusicStemCount": [4, 5]
  },

  "target": {
    "buses": {
      "sfxBusGain": 0.70, "uiBusGain": 0.50, "musicBusGain": 0.45, "masterBusGain": 1.0,
      "muteRampMs": 80,
      "compressor": { "thresholdDb": -10, "kneeDb": 6, "ratio": 4, "attackSec": 0.003, "releaseSec": 0.15 },
      "integratedLoudnessLufs": -16, "truePeakCeilingDbtp": -1
    },
    "ducking": {
      "winTier1_2":     { "gainMul": 0.71, "db": -3.0,  "attackMs": 90,  "tauAttack": 0.030, "releaseMs": 350, "tauRelease": 0.117 },
      "winTier3plus":   { "gainMul": 0.50, "db": -6.0,  "attackMs": 120, "tauAttack": 0.040, "releaseMs": 400, "tauRelease": 0.133 },
      "anticipation":   { "gainMul": 0.35, "db": -9.1,  "attackMs": 250, "tauAttack": 0.083, "releaseMs": 500, "tauRelease": 0.167 },
      "fsTriggerFanfare":{ "gainMul": 0.25, "db": -12.0, "attackMs": 60,  "tauAttack": 0.020, "releaseMs": 700, "tauRelease": 0.233 },
      "rollUp":         { "gainMul": 0.60, "db": -4.4,  "attackMs": 150, "tauAttack": 0.050, "releaseMs": 400, "tauRelease": 0.133 }
    },
    "ladders": {
      "semitoneRatio": 1.0594631,
      "reelStopBaseHz": 140,
      "reelStopSemitonesPerReel": 1.5,
      "reelStopRatio": 1.0905077,
      "reelStopHz": [140.0, 152.7, 166.5, 181.5, 197.9],
      "reelStopDirection": "ascending",
      "anticipationReelStopOffsetSemitones": 5,
      "anticipationSubHz": 40,
      "anticipationSubDurMs": 120,
      "anticipationSubGain": 0.22,
      "anticipationPreSwellMs": 400,
      "connectBaseHz": 1400,
      "connectSemitonesPerStep": 1.0,
      "connectCapStep": 12,
      "connectHzCap": 2643,
      "tensionBaseHz": 260,
      "tensionSemitonesPerReel": 3.0,
      "tensionRatio": 1.1892071,
      "tensionHz": [260.0, 309.2, 367.6, 437.2, 519.9],
      "scatterLandBaseHz": 880,
      "scatterLandSemitonesPerScatter": 4.0,
      "scatterLandRatio": 1.2599210,
      "scatterLandHz": [880.0, 1108.7, 1396.9, 1760.0, 2217.5],
      "scatterLandPerScatterNotPerColumn": true
    },
    "winTierThresholdsX": [0.1, 5, 15, 40, 100, 300, 1000],
    "winTierNames": ["micro", "nice", "big", "super", "mega", "epic", "max"],
    "winTierStingerNotes": [2, 3, 4, 5, 6, 7, 8],
    "winTierRollUpMs": [0, 900, 1600, 2600, 4000, 5500, 8000],
    "winTierTickHz": [0, 12, 12, 14, 14, 16, 16],
    "winTierTickPitchSweepSemitones": [0, 5, 7, 9, 12, 14, 17],
    "winTierMusicLayer": [null, null, "duck3", "duck6", "bigwin_a", "bigwin_b", "bigwin_max"],
    "rollUpTickDrivenBy": "displayedValue",
    "rollUpPitchMapsTo": "displayed/target",
    "rollUpCancellableOnTap": true,
    "discreteTickReadableHzRange": [8, 16],
    "envelopes": {
      "impactAttackMs": 1, "impactDecayFraction": 0.6, "impactTailMs": 180,
      "uiClickAttackMs": 2, "uiClickDurMs": 40,
      "riserAttackMs": 60, "riserReleaseMs": 40,
      "melodicAttackMs": 8,
      "loopFadeInMs": 400, "loopFadeOutMs": 350
    },
    "variation": {
      "uiRatePercent": 4, "uiRateSemitones": 0.68,
      "impactRatePercent": 7, "impactRateSemitones": 1.17,
      "roundRobinVariants": 4,
      "retriggerGuardMs": 35,
      "polyphonyCap": 12, "voiceStealPolicy": "oldest",
      "sharedNoiseBufferSec": 2.0,
      "sharedNoiseBufferSamples": 88200,
      "sharedNoiseBufferKb": 352.8
    },
    "music": {
      "baseLoopMinSec": 90,
      "freeSpinsLoopMinSec": 75,
      "bigWinLayerSec": { "bigwin_a": 8, "bigwin_b": 12, "bigwin_max": 20 },
      "crossfadeMs": 600,
      "crossfadeCurve": "equalPower",
      "toggleBehaviour": "fadeBusKeepSourceRunning",
      "toggleFadeMs": 300,
      "muteOnVisibilityChange": true
    },
    "timingFixes": {
      "reelStopCueOffsetFraction": 1.0,
      "reelStopCueOffsetExtraMs": 12,
      "reelStopStaggerFloorMs": 45,
      "turboReelStopCueDurMs": 55,
      "schedulerTickMs": 25,
      "scheduleAheadTimeMs": 100,
      "scheduleAgainstCtxCurrentTime": true
    },
    "newCuesRequired": [
      "ui.hover", "ui.betUp", "ui.betDown", "ui.toggleOn", "ui.toggleOff",
      "ui.balanceInsufficient", "ui.buyConfirm", "ui.autoplayStart", "ui.autoplayStop",
      "spin.startFreeSpin", "reel.stopAnticipation", "scatter.land",
      "anticipation.releaseNoTrigger", "win.rollUpTick", "win.rollUpTerminator",
      "win.tierCrossMidRollUp", "multiplier.increment", "multiplier.collect",
      "fs.introOpen", "fs.startPressed", "fs.counterTick", "fs.transitionArrival",
      "fs.endScreen", "balance.credit", "maxwin.cap"
    ],
    "newCueCount": 25
  }
}
```

---

## GAPS

- **Frame-counted timing from real 2021+ titles.** Nothing in §9 gives me a measured reel-stop
  stagger, anticipation length, roll-up duration or duck depth from a specific shipped game.
  Every value in §10 tagged `[ESTIMATE]` stays an estimate until someone frame-counts screen
  recordings at 60 fps. **Evidence that would settle it:** 60 fps captures of 3–5 named 2021+
  releases, with the audio track exported and the cue onsets marked in a DAW — that yields
  reel-stop stagger, audio-lead, duck depth and roll-up tick rate directly.
- **Actual loudness of `music_loop.ogg` and `sweat_loop.ogg`.** I read the container headers
  (channels, rate, exact duration, bitrate) but did not decode the PCM, so the true peak and
  integrated LUFS of the two files are unknown. The 12.9 dB music-over-win figure assumes a
  0.9 linear file peak `[ESTIMATE]`. **Evidence:** run both files through an EBU R128 meter;
  the real number could be anywhere from 6 to 18 dB.
- **Whether `assets/audio/` is the shipped set or a placeholder set.** 311 KB of audio in a
  game with 20 MB of PNGs suggests placeholders, but nothing in the repo says so.
- **Per-cue `Math.random()` cost.** The 1.5–3.0 ms/spin figure uses a 10–20 ns/sample
  `[ESTIMATE]`. **Evidence:** a `performance.now()` bracket around `_noise` on the target
  device class.
- **The real distribution of `step` in `connect(step)`.** I bounded it at 7 (the count of
  distinct paying symbols in `config.js:83-91`) but did not simulate. The `min(step,12)` cap
  implies the author expected up to 12. **Evidence:** instrument `engine.js:202` over a
  100 k-spin `simfast.js` run and histogram `lines.length`.
- **How often anticipation actually fires.** `antStart` depends on where the first two scatters
  land; with scatter weight 2.0 out of a total symbol weight of 126 the 2-scatter-by-reel-2 rate
  is computable but I did not run it. **Evidence:** count `antStart < COLS` events in a
  `simfast.js` run. This decides whether `sweat_loop.ogg` is worth 153 KB.
- **Whether `flashMultiplier()` is genuinely dead or wired elsewhere.** I found zero call sites
  in `engine.js`/`ui.js`, but it is a 700 ms fully-authored animation, which is odd for dead
  code. **Evidence:** a repo-wide grep including `onchain.js` and any build output.
- **Provider-specific duck depths.** −3/−6/−9/−12 dB in §10b is a standard game-audio ladder,
  not a measured slot value. **Evidence:** a DAW analysis of a captured big-win sequence,
  measuring the music bed level before and during the stinger.
- **Whether the target platform is mobile-first.** The −16 LUFS target assumes portable [5];
  if this ships desktop-only in a browser tab the number moves toward −20 to −23 LUFS.
- **Stake Engine's actual numeric defaults.** `types.ts` declares `volume`, `rate` and fade
  duration as bare `number` with no defaults in the file I read [1]. The channel model and the
  mute conditions are measured; the numbers are not. **Evidence:** the app-level game configs in
  `apps/*/src` of the same repo.

---

## Sources

1. StakeEngine `web-sdk`, `packages/utils-sound/src` — `createSound.svelte.ts`,
   `createPlayMusic.svelte.ts`, `types.ts` — https://github.com/StakeEngine/web-sdk
2. Stake Engine Math SDK — game format / bookEvent structure —
   https://stakeengine.github.io/math-sdk/math_docs/overview_section/game_struct/ ·
   https://mintlify.wiki/StakeEngine/math-sdk/concepts/game-format
3. Chris Wilson, "A tale of two clocks — scheduling Web Audio with precision" —
   https://web.dev/articles/audio-scheduling
4. Rec. ITU-R BT.1359-1, *Relative timing of sound and vision for broadcasting* —
   https://www.semanticscholar.org/paper/0ee98071da172de6e1d6d1fcd560bad9e0a87d5e ·
   corroborated at https://www.tvtechnology.com/opinions/av-synchronization-how-bad-is-bad
5. *A new approach and guideline for loudness in video games* (G.A.N.G. −24/−16 LUFS, Sony
   −23 LUFS, −1 dBTP ceiling) — https://his.diva-portal.org/smash/get/diva2:1790653/FULLTEXT01.pdf
6. W3C Web Audio API specification — `DynamicsCompressorNode` defaults, render quantum —
   https://www.w3.org/TR/webaudio/
7. "Behind the Speakers: How Slot Developers Design Audio for Emotional Impact" — stem layering,
   reel-stop frequency tuning, payout-scaled fanfares —
   https://gamedesigning.org/beyond/behind-the-speakers-how-slot-developers-design-audio-for-emotional-impact/
8. howler.js `fade(from, to, duration)` API — https://github.com/goldfire/howler.js
9. Local source (read-only, unmodified): `C:\Users\noski\Desktop\SLOT 1\src\sound.js`,
   `engine.js`, `grid.js`, `ui.js`, `core.js`, `config.js`, `intro.js`, `main.js`;
   `generator-export\registries\soundEvents.entries.ts`;
   `generator-export\reference\sound-events.reference.md`;
   `assets\audio\music_loop.ogg`, `assets\audio\sweat_loop.ogg` (Ogg headers parsed, not decoded).
