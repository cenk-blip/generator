# Sound design & audio layering for modern web slots (2021+)

Primary measured source: the **Stake Engine `web-sdk`** reference slot apps — an open-source,
production-shaped 2024/2025 codebase with a complete shipping audio asset set. Every file below
was downloaded and parsed or decoded in this session, not recalled.

Secondary measured source: **10 screen recordings of 2021+ commercial slots** (Nolimit City,
Pragmatic/Reel Kingdom, Relax, Paperclip) at `C:\Users\noski\Desktop\SLOT REF CORPUS\`, audio
extracted to 48 kHz mono WAV and analysed with `ffmpeg ebur128` + custom RMS/spectral scripts.
Recording chain gain is unknown, so **only gain-invariant quantities are reported from these**
(loudness *range*, duck *depth* in dB, timings in ms, pitch intervals in semitones) — never
absolute LUFS.

Confidence key: `[MEASURED]` read from a spec / SDK source / decoded asset · `[OBSERVED]`
from a frame- or sample-analysed recording · `[DERIVED]` computed by me from measured values ·
`[ESTIMATE]` informed guess, never presented as fact.

---

## 1. The reference audio stack, as actually built

### 1a. Graph topology — Stake Engine `packages/utils-sound` [1]

| Element | Value | Confidence |
|---|---|---|
| Library | howler.js, single `Howl` instance for the whole game | `[MEASURED]` |
| `Howl` options set | `src`, `sprite`, `volume: 1` — nothing else | `[MEASURED]` |
| `html5` flag | **not set** → Web Audio path, whole sprite decoded to PCM | `[MEASURED]` |
| Logical channels | **3**: `music`, `loop`, `once` — all on the *same* `Howl` | `[MEASURED]` |
| Per-channel gain stages | **3 multiplied**: `playerVolume × soundVolume × soundConfig.volume` | `[MEASURED]` |
| `soundConfig.volume` in the shipped manifest | **1.0 for all 52 sprites** | `[MEASURED]` |
| Compressor / limiter node | **absent** (`createDynamicsCompressor` count = 0) | `[MEASURED]` |
| Panner / convolver | **absent** | `[MEASURED]` |
| Ducking automation | **absent** — `fade()` exists but is called from exactly one site | `[MEASURED]` |
| Mute condition | `Howler.volume(0)` + `Howler.mute(true)` when `ctx.state !== 'running'` **OR** `document.visibilityState !== 'visible'` | `[MEASURED]` |
| Music state machine | `createPlayMusic` calls `pauseAllMusic()` before every new track — music is exclusive, resumable, never crossfaded | `[MEASURED]` |
| One-shot retrigger policy | `createPlayOnce`: if the cue is already `playing`, a retrigger is **dropped** unless `forcePlay: true` | `[MEASURED]` |

**Architectural consequence** `[DERIVED]`: the reference does *all* gain staging **inside the
asset**, not in the graph. Every sprite is authored to its final relative level and played at
`volume: 1`. Measured peak / RMS from the decoded sprite confirms it:

| Class | Peak dBFS | RMS dBFS | Crest (dB) | Confidence |
|---|---|---|---|---|
| `bgm_main` (base music bed) | −12.6 | −27.6 | 15.0 | `[MEASURED]` |
| `bgm_freespin` | −12.7 | −26.3 | 13.6 | `[MEASURED]` |
| `bgm_winlevel_*` (5 tracks) | −15.0 … −16.1 | −29.9 … −30.2 | 14.1 … 14.9 | `[MEASURED]` |
| `sfx_reel_stop_1…5` | −9.4 … −10.5 | −21.4 … −22.4 | 11.6 … 12.1 | `[MEASURED]` |
| `sfx_winlevel_substantial` (loudest cue in the set) | **−8.7** | −22.8 | 14.1 | `[MEASURED]` |
| `sfx_bigwin_coinloop` (quietest cue) | **−19.4** | −35.4 | 16.0 | `[MEASURED]` |
| Music-bed RMS vs reel-stop RMS | music sits **5.2–6.2 dB below** the reel stop | — | — | `[DERIVED]` |
| Win-level BGM vs base BGM peak | big-win beds are **2.4–3.5 dB quieter** than `bgm_main` | — | — | `[DERIVED]` |

That last row matters: the big-win music beds are authored *quieter* than the base bed, because
the SFX stack on top of them is dense. The perceived escalation comes from arrangement, not level.

### 1b. Complete sprite manifest — 52 entries, exact durations `[MEASURED]` [1]

Generated with `audiosprite` (defaults: gap **1 s**, formats `ogg,m4a,mp3,ac3`, bitrate **128**) [2].
Every start offset is snapped to a whole second; every duration is the real sample length.

| Sprite | Start (ms) | Duration (ms) | Loop | Time-to-RMS-peak (ms) | −20 dB after peak (ms) | Audible to −40 dB (ms) |
|---|---:|---:|:--:|---:|---:|---:|
| `bgm_freespin` | 0 | **69 120.0** | yes | — | — | 69 115 |
| `bgm_main` | 71 000 | **132 452.8** | yes | — | 1 831 | 132 447 |
| `bgm_winlevel_big` | 205 000 | 8 000.0 | yes | — | — | 7 995 |
| `bgm_winlevel_epic` | 214 000 | 8 000.0 | yes | 1.0 | 2 580 | 7 995 |
| `bgm_winlevel_max` | 223 000 | 8 000.0 | yes | 511.8 | 4 476 | 7 995 |
| `bgm_winlevel_mega` | 232 000 | 8 000.0 | yes | — | — | 7 995 |
| `bgm_winlevel_superwin` | 241 000 | 8 000.0 | yes | — | — | 7 995 |
| `jng_intro_fs` | 250 000 | 2 002.6 | no | 0.0 | 1 343 | 1 821 |
| `sfx_anticipation` | 254 000 | **7 680.5** | **no** | 3 884.2 | — | 7 680 |
| `sfx_anticipation_start` | 263 000 | **1 000.0** | no | 177.6 | 308 | 943 |
| `sfx_bigwin_coinloop` | 265 000 | **17 125.0** | **yes** | 539.8 | — | 17 122 |
| `sfx_btn_general` | 284 000 | **58.7** | no | 1.0 | 14 | 40 |
| `sfx_btn_spin` | 286 000 | 1 005.6 | no | 129.7 | 115 | 847 |
| `sfx_fs_respins` | 289 000 | 4 062.5 | no | 26.9 | 1 678 | 3 401 |
| `sfx_multiplier_combine_a` | 295 000 | 1 208.8 | no | 461.0 | 169 | 978 |
| `sfx_multiplier_combine_b` | 298 000 | 1 045.9 | no | 184.6 | 537 | 994 |
| `sfx_multiplier_explosion_a` | 301 000 | 769.3 | no | 100.8 | 194 | 764 |
| `sfx_multiplier_explosion_b` | 303 000 | 2 046.6 | no | 11.0 | 434 | 2 008 |
| `sfx_multiplier_explosion_c` | 307 000 | 1 202.3 | no | 181.6 | 315 | 1 122 |
| `sfx_multiplier_landing` | 310 000 | 999.5 | no | 320.3 | 121 | 926 |
| `sfx_multiplier_reset` | 312 000 | 584.4 | no | 464.9 | 45 | 563 |
| `sfx_multiplier_up` | 314 000 | 1 499.3 | no | 507.8 | 178 | 1 106 |
| `sfx_multiplier_update` | 317 000 | 1 607.8 | no | 80.8 | 210 | 1 206 |
| `sfx_multiplier_win` | 320 000 | 3 791.7 | no | 355.2 | 813 | 3 364 |
| `sfx_reel_stop_1` | 325 000 | **243.6** | no | 21.0 | 145 | 207 |
| `sfx_reel_stop_2` | 327 000 | **246.7** | no | 18.0 | 150 | 210 |
| `sfx_reel_stop_3` | 329 000 | **241.0** | no | 5.0 | 123 | 201 |
| `sfx_reel_stop_4` | 331 000 | **242.0** | no | 28.9 | 100 | 202 |
| `sfx_reel_stop_5` | 333 000 | **239.9** | no | 41.9 | 123 | 202 |
| `sfx_royals_landing` | 335 000 | 1 199.2 | no | 0.0 | 681 | 1 092 |
| `sfx_scatter_reveal` | 338 000 | 1 487.4 | no | 192.6 | 712 | 1 240 |
| `sfx_scatter_stop_1` | 341 000 | **994.9** | no | 10.0 | 319 | 699 |
| `sfx_scatter_stop_2` | 343 000 | **1 344.8** | no | 10.0 | 316 | 906 |
| `sfx_scatter_stop_3` | 346 000 | **1 060.5** | no | 40.9 | 403 | 823 |
| `sfx_scatter_stop_4` | 349 000 | **996.1** | no | 6.0 | 432 | 840 |
| `sfx_scatter_stop_5` | 351 000 | **997.5** | no | 0.0 | 456 | 828 |
| `sfx_scatter_win` | 353 000 | 1 993.0 | no | 974.8 | 26 | 1 574 |
| `sfx_scatter_win_v2` | 356 000 | 3 670.3 | no | 324.3 | 624 | 3 367 |
| `sfx_superfreespin` | 361 000 | 6 000.0 | no | 0.0 | 883 | 2 812 |
| `sfx_symbols_landing` | 368 000 | 1 202.6 | no | 6.0 | 672 | 971 |
| `sfx_wild_explode` | 371 000 | 1 401.2 | no | 46.9 | 254 | 1 062 |
| `sfx_winlevel_end` | 374 000 | 1 998.9 | no | 7.0 | 1 106 | 1 602 |
| `sfx_winlevel_nice` | 377 000 | 1 474.3 | no | 8.0 | 638 | 1 443 |
| `sfx_winlevel_small` | 380 000 | 1 000.6 | no | 3.0 | 436 | 954 |
| `sfx_winlevel_standard` | 383 000 | 1 250.0 | no | 4.0 | 489 | 949 |
| `sfx_winlevel_substantial` | 386 000 | 2 490.3 | no | 18.0 | 1 021 | 2 412 |
| `sfx_youwon_panel` | 390 000 | 2 996.7 | no | 27.9 | 1 827 | 2 512 |
| `tumble_win_1` | 394 000 | **996.2** | no | 30.9 | 287 | 589 |
| `tumble_win_2` | 396 000 | **1 134.7** | no | 109.8 | 212 | 611 |
| `tumble_win_3` | 399 000 | **1 134.8** | no | 109.8 | 233 | 606 |
| `tumble_win_4` | 402 000 | **998.8** | no | 30.9 | 290 | 655 |
| `tumble_win_5` | 404 000 | **989.6** | no | 21.0 | 294 | 602 |

Headline shapes `[DERIVED]` from that table:

| Cue class | Count | Duration band (ms) | Note |
|---|---:|---|---|
| Music beds (looping) | 2 | 69 120 / 132 453 | base bed is **2 min 12.5 s** — no loop fatigue |
| Win-level music beds (looping) | 5 | 8 000 each | one per big-win tier, all identical length |
| Reel-stop one-shots | 5 | **239.9 – 246.7** (span 6.8 ms) | deliberately length-matched |
| Scatter-stop one-shots | 5 | **994.9 – 1 344.8** | **4.08 – 5.52× longer than a reel stop** |
| Tumble one-shots | 5 | **989.6 – 1 134.8** | ladder is capped at **N = 5** |
| Win-tier stingers | 5 | 1 000.6 / 1 250.0 / 1 474.3 / 2 490.3 / 1 998.9 | small→standard→nice→substantial→end |
| Multiplier cues | 10 | 584.4 – 3 791.7 | a full vocabulary, not one "pop" |
| UI click | 1 | **58.7** | the shortest cue in the game |
| Coin roll-up loop | 1 | **17 125.0**, looping | see §6b |

### 1c. Payload economics `[MEASURED]` / `[DERIVED]`

| Quantity | Value | Confidence |
|---|---|---|
| Container duration (`ffprobe`) | **406.000 s** | `[MEASURED]` |
| Sum of all 52 sprite durations | **329.289 s** | `[DERIVED]` |
| Packing efficiency | **81.1 %** — 76.71 s (18.9 %) is inter-sprite silence padding | `[DERIVED]` |
| Format / bytes / avg bitrate — `.ogg` (Vorbis, `Lavf60.3.100`) | 3 726 515 B = 3.554 MiB, **73.4 kbps** | `[MEASURED]` |
| `.m4a` | 4 169 976 B = 3.977 MiB, 82.2 kbps | `[DERIVED]` from size ÷ 406 s |
| `.mp3` | 4 872 925 B = 4.647 MiB, 96.0 kbps | `[DERIVED]` |
| `.ac3` | 4 872 150 B = 4.646 MiB, 96.0 kbps | `[DERIVED]` |
| All four shipped in the repo | **16.82 MiB** — the browser downloads exactly **one** | `[DERIVED]` |
| Sample rate / channels | 44 100 Hz, **stereo** (Ogg identification header parsed) | `[MEASURED]` |
| **Decoded resident PCM (Web Audio, Float32 stereo)** | **136.6 MiB** | `[DERIVED]` |

That 136.6 MiB is the single biggest hidden cost in this architecture: howler with the Web Audio
path calls `decodeAudioData` on the *whole* 406 s file, so a 3.55 MiB download becomes 136.6 MiB
of RAM `[DERIVED]`. Whether that triggers eviction on a low-RAM Android device is `[ESTIMATE]` —
no per-device renderer memory budget was sourced. Mitigations in §9c.

### 1d. What the reference implementation does **not** do `[MEASURED]`

| Missing | Evidence | Cost |
|---|---|---|
| Reel-stop pitch ladder | `onReelStopping` always emits `sfx_reel_stop_1`; `_2…_5` are declared in the `SoundName` union in all 5 apps and **never called** | 4 of 5 authored assets are dead |
| Music ducking under wins | `fade()` called from exactly **1** site (anticipation) | wins fight the bed |
| Crossfades between music states | `pauseAllMusic()` then `play()` — hard cut both ways | audible seam at every state change |
| Fade-out on stop | `soundStop` → `howl.stop(id)`, no ramp | click at anticipation end |
| Compressor / limiter | node absent | no clip safety when 8 cues stack |
| `sfx_anticipation` looping | sprite has **no** loop flag; `createPlayer`'s `loop` option is accepted and never read | the "loop" is a 7 680 ms one-shot |
| `off('end')` cleanup | `createPlayOnce` adds a `howl.on('end', …)` listener **per play**, never removed | O(N) listeners after N one-shots — see §9e |

---

## 2. Layer / stem architecture

### 2a. Layer set

The reference ships **7 music beds and 0 stems** — music is a *state machine*, not a mix. That is
the simpler of the two valid architectures. Both are specified here.

| Architecture | Beds/stems | Switch mechanism | Reference | CPU / RAM |
|---|---|---|---|---|
| **A — exclusive beds** (what Stake Engine ships) | 7 mono-mixed tracks: `bgm_main`, `bgm_freespin`, 5 × `bgm_winlevel_*` | `pauseAllMusic()` → `play()` | `[MEASURED]` [1] | 1 voice |
| **B — parallel stems** | 4–5 synchronous stems started together at gain 0, gated by fade | per-stem `fade(from,to,duration)` | `[ESTIMATE]` — structure is standard game-audio practice, the numbers below are proposals | 4–5 voices, all decoded |

Architecture B stem set and gate rules (all values `[ESTIMATE]` unless marked):

| Stem | Content | Idle gain | Spin gain | Anticipation gain | Feature gain | Big-win gain |
|---|---|---:|---:|---:|---:|---:|
| `bed_pad` | sustained harmonic floor | 0.85 | 0.85 | 0.55 | 0.70 | 0.35 |
| `bed_pulse` | 8th/16th rhythmic element | 0.00 | 0.90 | 0.90 | 1.00 | 0.60 |
| `bed_lead` | melodic motif | 0.55 | 0.75 | 0.00 | 0.90 | 0.00 |
| `bed_tension` | low drone + pulsing sub | 0.00 | 0.00 | **1.00** | 0.25 | 0.00 |
| `amb_room` | room tone / crowd / theme bed | 0.30 | 0.30 | 0.20 | 0.30 | 0.15 |

### 2b. Crossfade and gate durations

| Transition | Duration (ms) | Curve | Confidence |
|---|---:|---|---|
| Anticipation bed **in** (measured, reference) | **1 000** (`SECOND`), `from: 0 → to: 1` | howler `fade()` = linear-in-gain, stepped at ~`requestAnimationFrame` | `[MEASURED]` [1] |
| Anticipation bed **out** (measured, reference) | **0** — hard `stop()` | — | `[MEASURED]` [1] |
| Anticipation bed **out** (fix) | 220 | linear | `[ESTIMATE]` |
| Base ↔ free-spins bed | 600 equal-power (two `fade()` calls, one 1→0, one 0→1, started in the same frame) | equal-power | `[ESTIMATE]` |
| Bed → big-win bed | 250 out / 120 in (deliberately overlapping, then a 180 ms gap-fill impact) | linear | `[ESTIMATE]` |
| Big-win bed → base bed on dismiss | 900 | equal-power | `[ESTIMATE]` |
| Stem gate in (architecture B) | 350 | linear | `[ESTIMATE]` |
| Stem gate out | 500 | linear | `[ESTIMATE]` |
| Music-only mute toggle (user unticks "music") | **300** to 0 on `musicBus`, **source keeps running** | linear | `[DERIVED]` — stopping and restarting resets the loop to 0:00 |
| Master mute toggle (user unticks "sound") | **80** to 0 on all buses (§8b) | linear | `[DERIVED]` — deliberately faster than the music-only fade: a master mute is a request for silence *now*, a music fade is musical |
| Pre-reveal gate (not a user action) | **20** out / **100** in (§7) | linear | `[DERIVED]` |
| Tab backgrounded | 0 (instant `Howler.mute(true)`) | — | `[MEASURED]` [1] |

Measured fade shapes from the corpus, for calibration — these are the level *transitions* the
recordings actually contain (n = 158 events across 10 games, 2.5 ms hop, 20 ms RMS window):

| Quantity | p10 | p25 | median | p75 | p90 | Confidence |
|---|---:|---:|---:|---:|---:|---|
| Fall time, bed−3 dB → bed−12 dB | 25 ms | **40 ms** | 109 ms | **504 ms** | 600 ms | `[OBSERVED]` |
| Rise time, bed−12 dB → bed−3 dB | 8 ms | **15 ms** | 58 ms | **389 ms** | 900 ms | `[OBSERVED]` |
| Depth below bed | 14.6 dB | 15.7 dB | **18.2 dB** | 23.7 dB | 35.8 dB | `[OBSERVED]` |

The distribution is **bimodal**, and that is the design lesson: modern slots use two completely
different fade families — a fast one (**45–92 ms**, transient-driven, for making room under a hit)
and a slow one (**284–600 ms**, musical, for state changes). The evidence for bimodality is the
per-game table below: sorted, the ten per-game median fall times are 45, 78, 80, 92, 284, 316, 328,
505, 575, 600 ms — **no game's median falls between 92 and 284 ms**, a 192 ms empty band
`[OBSERVED]`. (The pooled median of 109 ms in the table above sits inside that empty band and is
therefore an artefact of pooling two populations, not a design value — do not build to it.)

Per-game split `[OBSERVED]` (median of each game's events):

| Game (studio, year) | Gaps/min | Fall ms | Rise ms | Depth dB | Hold ms |
|---|---:|---:|---:|---:|---:|
| Graffiti Ways (studio/year not confirmed) | **35.7** | 45 | 20 | 18.2 | 170 |
| Punk Rocker (Nolimit, 2021) | 19.1 | 78 | 48 | **33.9** | 410 |
| Blood & Shadow 2 (Nolimit, 2024) | 10.4 | 600 | 900 | 16.7 | 619 |
| Motor Ways (Paperclip, year not confirmed) | 9.0 | 284 | 62 | 22.3 | 188 |
| The Dog House (Pragmatic) | 7.0 | 92 | 22 | 17.6 | 170 |
| Hazakura Ways (Relax, 2023) | 3.9 | 328 | 88 | **35.7** | 440 |
| Tombstone R.I.P. (Nolimit, 2021) | 3.8 | 575 | 900 | 14.7 | 258 |
| Mental (Nolimit, 2021) | 3.7 | 505 | 68 | 15.3 | 265 |
| True Grit Redemption (Nolimit, 2022) | 3.7 | 316 | 88 | 15.8 | 216 |
| Big Bass Splash (Reel Kingdom, 2022) | 1.7 | 80 | 52 | 16.9 | 142 |

---

## 3. The reel-stop pitch ladder

### 3a. What the reference actually ships — and it is not a ladder

I decoded all five `sfx_reel_stop_*` samples and ran a log-spectral cross-correlation
(200 log-spaced bins over 150–6 000 Hz, ±14 st search) of each against `_1`:

| Sample | Best-fit pitch shift vs `_1` | Correlation r | Dominant partial, 0–240 ms, 300–3 000 Hz |
|---|---:|---:|---:|
| `sfx_reel_stop_1` | +0.00 st | 1.000 | 308.2 Hz |
| `sfx_reel_stop_2` | **−0.11 st** | 0.959 | 678.3 Hz — **not** a harmonic of 308 (2nd harmonic would be 616.4 Hz; 678.3 is **+1.66 st** above it) |
| `sfx_reel_stop_3` | **−0.11 st** | 0.959 | 309.5 Hz |
| `sfx_reel_stop_4` | **+0.00 st** | 0.968 | 307.5 Hz |
| `sfx_reel_stop_5` | **−0.11 st** | 0.956 | 308.9 Hz |

`[MEASURED]`. Verdict: they are **five round-robin variants of one sound at one pitch**.
Four of the five (`_1`, `_3`, `_4`, `_5`) sit at **308.5 ± 1.0 Hz** — that is E♭4/D♯4, which is
311.13 Hz in equal temperament (A4 = 440), so the set is **−15 cents** flat of it `[DERIVED]`.
`_2`'s strongest partial lands at 678.3 Hz instead, which is neither the fundamental nor a
harmonic of it; since the whole-spectrum cross-correlation still puts `_2` at −0.11 st against
`_1` (r = 0.959), the 678.3 Hz figure is a **peak-picking artefact of one brighter variant**, not
evidence of a different pitch `[DERIVED]`. All five are length-matched to within 6.8 ms. They are
*not* a rising scale, and the game only ever plays `_1` anyway.

So the widely-repeated "each reel stop is a semitone higher" convention is **not** what this
reference implements. What it does provide is the mechanism: `players.*.rate({name, rate})` →
`howl.rate(rate, id)`, documented in-repo as *"1: default, 0: slow, 1+ faster and higher pitch"*
`[MEASURED]` [1]. howler's `rate` is a resampling playback-rate, range **0.5 – 4.0**, default
**1.0** `[MEASURED]` [3].

### 3b. Rate ↔ semitone table, with the duration side-effect

`rate = 2^(semitones/12)`. Because it is resampling, **pitching up shortens the sample by the
same ratio** — which is exactly what you want for a reel-stop train that must not smear.

| Interval | `rate` | 243.6 ms reel stop becomes | Confidence |
|---:|---:|---:|---|
| −12 st | 0.500000 | 487.2 ms | `[DERIVED]` |
| −3 st | 0.840896 | 289.7 ms | `[DERIVED]` |
| −1 st | 0.943874 | 258.1 ms | `[DERIVED]` |
| **0** | 1.000000 | 243.6 ms | `[MEASURED]` |
| **+1 st** | **1.059463** | **229.9 ms** | `[DERIVED]` |
| **+1.5 st** | 1.090508 | 223.4 ms | `[DERIVED]` |
| **+2 st** | **1.122462** | **217.0 ms** | `[DERIVED]` |
| +3 st | 1.189207 | 204.8 ms | `[DERIVED]` |
| +4 st | 1.259921 | 193.3 ms | `[DERIVED]` |
| +5 st | 1.334840 | 182.5 ms | `[DERIVED]` |
| +7 st | 1.498307 | 162.6 ms | `[DERIVED]` |
| +12 st | 2.000000 | 121.8 ms | `[DERIVED]` |
| +24 st (howler max) | 4.000000 | 60.9 ms | `[DERIVED]` |

### 3c. Recommended ladder

| Parameter | Value | Rationale | Confidence |
|---|---|---|---|
| Interval per reel | **+1.5 st** (rate ×1.090508 per index) | 5 reels → **+6.0 st** total (a perfect fourth + 1 st): audible as a rise, still inside one gesture; +1 st over 5 reels is only +4 st and reads flat; +2 st over 7 reels (cluster grids) is +12 st and reads comical | `[ESTIMATE]` |
| Alternative for 7-reel boards | **+1.0 st** → +6.0 st total across 7 | keeps total span identical regardless of reel count | `[DERIVED]` |
| Cap | none needed at ≤7 reels; hard-cap at **+9 st** | above ~+9 st the 244 ms body is < 145 ms and stops reading as an impact | `[ESTIMATE]` |
| Anticipated reel stop | base index rate **+5 st** relative to its ladder position, plus a separate 40–55 Hz sub layer at 120 ms | makes the payoff reel categorically different, not just later | `[ESTIMATE]` |
| Per-cue random detune | **±25 cents** (rate ×0.9856…1.0146) | kills machine-gunning without breaking the ladder | `[ESTIMATE]` |
| Round-robin variants | **5** — exactly what the reference ships | `[MEASURED]` asset count, `[DERIVED]` recommendation |

### 3d. Reel-stop cadence and the turbo collision — a measured defect worth copying the fix for

Stake Engine's reel timing constants, identical across all 5 reference apps `[MEASURED]` [1]:

| Constant | Normal | Fast/turbo |
|---|---:|---:|
| `reelFallInDelay` (per-reel stagger) | **80 ms** | **80 ms** (shared — unchanged by turbo) |
| `reelFallOutDelay` | 145 ms | 145 ms |
| `symbolFallInSpeed` | 3.5 | 7 |
| `symbolFallInInterval` | 30 ms | 0 ms |
| `symbolFallOutInterval` | 20 ms | 0 ms |
| `reelPaddingMultiplierNormal` | 1.25 | 1.25 |
| `reelPaddingMultiplierAnticipated` | **18** | **18** |
| Board width (cluster app) | 7 reels | 7 reels |

Derived cue train `[DERIVED]`: reel stops fire at **0, 80, 160, 240, 320, 400, 480 ms** — a
**480 ms** train for 7 reels, **320 ms** for 5. The cue itself is 243.6 ms and is still 20 dB down
only after 145 ms, so **at 80 ms stagger every cue overlaps the next two.**

The reference's mitigation is the `forcePlay` flag `[MEASURED]`:

```
onReelStopping: () => broadcast({ type:'soundOnce', name:'sfx_reel_stop_1',
                                  forcePlay: !stateBet.isTurbo })
```

Because `createPlayOnce` drops a retrigger while an instance is `playing`, and the instance is
removed only on the `end` event at +243.6 ms `[DERIVED]`:

| Mode | `forcePlay` | Reel stops audible (7-reel board) | Which ones |
|---|---|---:|---|
| Normal | `true` | **7 of 7** | all, overlapping 3-deep |
| Turbo | `false` | **2 of 7** | t = 0 ms and t = 320 ms only |

`[DERIVED]` from the 80 ms stagger vs the 243.6 ms sample length. That is a blunt fix. The better
one, using §3b: in turbo, apply the pitch ladder **and** the rate-shortening it brings, so at
+2 st/reel the cue runs **243.6 ms at reel 1 down to 121.8 ms at reel 7** and every hit carries a
distinct pitch. Overlap does not disappear — at reel 7 the cue is still 121.8 ms against an 80 ms
stagger, so **2 cues overlap** instead of 3 `[DERIVED]`.

| Turbo policy | Cue length at reel *n* | Overlap at 80 ms stagger | Confidence |
|---|---|---|---|
| Reference (`forcePlay:false`) | 243.6 ms, 5 of 7 dropped | n/a | `[MEASURED]` |
| Ladder +2 st/reel, no drop | 243.6 → 217.0 → 193.3 → 172.3 → 153.5 → 136.7 → 121.8 ms | 3-deep at reel 1, 2-deep by reel 7; each hit a distinct pitch | `[DERIVED]` |
| Ladder + retrigger guard **35 ms** + polyphony cap **12 voices**, oldest-steal | — | no dropped reels, no voice explosion | `[ESTIMATE]` |

---

## 4. Anticipation audio

### 4a. Measured, from the reference [1]

| Element | Value | Confidence |
|---|---|---|
| Trigger | `hasAnticipation = board.some(reel => reel.reelState.anticipating)` — mounted component, not a timer | `[MEASURED]` |
| Cue on enter | `soundLoop` → `sfx_anticipation` | `[MEASURED]` |
| Fade in | `soundFade { from: 0, to: 1, duration: 1000 }` — **1 000 ms linear** | `[MEASURED]` |
| Loop bed length | **7 680.5 ms** | `[MEASURED]` |
| Actually loops? | **No** — no loop flag in the sprite, and `createPlayer`'s `loop` option is never read | `[MEASURED]` |
| Cue on exit | `soundStop` — hard `howl.stop()`, **0 ms release** | `[MEASURED]` |
| Separate one-shot | `sfx_anticipation_start`, **1 000.0 ms** exactly, time-to-RMS-peak 177.6 ms, −20 dB at +308 ms | `[MEASURED]` |
| Anticipated reel padding | `reelPaddingMultiplierAnticipated: 18` vs `Normal: 1.25` → the anticipated reel travels **14.4×** the normal distance | `[DERIVED]` |
| Anticipation visual | Spine 3-state clip `anticipation_intro` → `anticipation_loop` → `anticipation_out`, time-scaled by `stateBetDerived.timeScale()` | `[MEASURED]` |

The 14.4× padding multiplier is the number that sets the audio budget. Padding is *distance*, and
the reel's scroll speed is unchanged by anticipation, so travel time scales with it: the
anticipated reel spins **14.4× longer** than a normal one `[DERIVED]`. Running that backwards from
the authored bed length gives the implied normal spin-down: **7 680.5 / 14.4 = 533 ms**
`[DERIVED]`, which is the number to check your own reel timing against. Two consequences: the
tension bed needs **7.7 s of usable material** (exactly the authored length, so the reference is
sized to one anticipated reel and has **no** margin for a second), and the riser must be
retriggerable per anticipated reel rather than one long pre-baked sweep.

### 4b. Riser / filter-sweep specification

All `[ESTIMATE]` unless marked; the structure follows standard riser construction (noise + LP
sweep + pitch rise) documented for game/EDM risers [4], with slot-specific durations derived from
the measured 7 680 ms bed and 80 ms reel stagger.

| Layer | Source | Start | End | Duration | Curve |
|---|---|---|---|---|---|
| Noise riser | white/pink noise | LP cutoff **180 Hz**, Q 0.8 | LP cutoff **9 000 Hz** | **1 400 ms** per anticipated reel | exponential on cutoff (`exponentialRampToValueAtTime`) |
| Sub swell | sine | **34 Hz** | **48 Hz** | 900 ms, starting 900 ms before the reel lands | linear on frequency, exponential on gain |
| Siren / yelp | 2 saw osc, detune **+9 cents** → BP filter Q 5 | sweep **620 Hz → 1 240 Hz** (= **+12.00 st**, exactly one octave) | — | **300 ms** per sweep = **3.33 Hz yelp rate** | sawtooth-repeat, looped |
| Tension pitch ladder | the bed's `rate()` | reel *k* → rate `2^(3k/12)` | — | **+3 st per anticipated reel** | stepped, not glided |
| Bed fade in | `fade(0 → 1)` | — | — | **1 000 ms** | linear `[MEASURED]` |
| Bed fade out, no trigger | `fade(1 → 0)` | — | — | **220 ms**, then a 400 ms "deflate" one-shot | linear |
| Bed fade out, trigger fires | `fade(1 → 0)` | — | — | **60 ms** — get out of the fanfare's way | linear |
| Pre-reveal gate | full mute of *everything* except the bed's tail | — | — | see §7 | — |

Reel-count-dependent totals `[DERIVED]` at +3 st/reel from 620 Hz:

| Anticipated reels | Riser start Hz per reel | Total pitch travel |
|---:|---|---:|
| 1 | 620.0 | +0 st |
| 2 | 620.0, 737.3 | +3 st |
| 3 | 620.0, 737.3, 876.8 | +6 st |
| 4 | 620.0, 737.3, 876.8, 1 042.7 | +9 st |
| 5 | 620.0, 737.3, 876.8, 1 042.7, 1 240.0 | **+12 st** (one octave) |

Cap the ladder at +12 st (5 steps) so a 7-reel board does not run out of usable spectrum.

---

## 5. Scatter land vs. normal symbol land

`[MEASURED]` [1]:

```
export const SCATTER_LAND_SOUND_MAP = { 1:'sfx_scatter_stop_1', … 5:'sfx_scatter_stop_5' }
// onSymbolLand: if (rawSymbol.name === 'S') { scatterCounter++; play(MAP[scatterLandIndex()]) }
```

The index is the **cumulative scatter count in this spin**, not the reel index. The counter is
reset on the next `reveal` event (`soundScatterCounterClear`).

| Dimension | Normal symbol land | Scatter land | Ratio |
|---|---|---|---|
| Cue | `sfx_symbols_landing` / `sfx_royals_landing` | `sfx_scatter_stop_1…5`, indexed by scatter count | — |
| Duration | 1 202.6 / 1 199.2 ms | **994.9 / 1 344.8 / 1 060.5 / 996.1 / 997.5 ms** | 0.83 – 1.12× |
| Reel-stop duration for comparison | **243.6 ms** | **994.9 – 1 344.8 ms** | **4.08 – 5.52×** |
| Time-to-RMS-peak | 6.0 / 0.0 ms | 0.0 – 40.9 ms | comparable |
| Sustain (−20 dB after peak) | 672 / 681 ms | **319 / 316 / 403 / 432 / 456 ms** | scatter decays **1.5–2.1× faster** than symbol land — but **2.2–3.1× slower** than the 145 ms reel stop |
| Peak dBFS | −10.1 / −10.3 | −12.6 … −13.7 | scatter is **2.5–3.6 dB quieter** at peak |
| Pitch relationship between the 5 | — | log-spectral shift ≈ **0 st**, r = 0.70–0.86 → **not** a pitch ladder; each is separately authored | `[MEASURED]` |
| Dominant partial, 0–800 ms, 200–6 000 Hz | — | 463.1 / 551.3 (+3.02 st) / 2 095.3 / 1 719.4 / 1 719.2 Hz | `[MEASURED]` |
| Wild land | `sfx_multiplier_landing`, 999.5 ms | — | — |
| Extra scatter revealed during anticipation | `sfx_scatter_reveal`, 1 487.4 ms | — | — |

**The differentiator is length and ring against the reel stop, not loudness, and not length
against the symbol land.** Stated precisely, because the two comparisons point opposite ways
`[DERIVED]`:

- **vs the reel stop** (the thing it interrupts): **4.08–5.52× longer** (994.9–1 344.8 vs 243.6 ms)
  and **2.2–3.1× longer to −20 dB** (316–456 vs 145 ms). This is where the attention comes from.
- **vs the ordinary symbol land** (the thing it sits next to): **0.83–1.12× the length**
  (994.9–1 344.8 vs 1 199.2–1 202.6 ms) and a **1.5–2.1× *faster* decay** (316–456 vs 672–681 ms),
  at **2.5–3.6 dB *lower* peak**.

So a scatter land is not "the loud long one". It is roughly the same length as a symbol land, hits
softer, and gets out of its own tail faster — it reads as *different*, not as *bigger*. The size
comes from the duck (§8a) and the count-indexed ladder below, not from the asset.

Recommended runtime ladder on top of the 5 authored assets `[ESTIMATE]`:

| Scatter # | Asset | `rate` | Effective duration (ms) | Duck music to |
|---:|---|---:|---:|---:|
| 1 | `scatter_stop_1` | 1.000 | 994.9 | −2 dB |
| 2 | `scatter_stop_2` | 1.000 | 1 344.8 | −4 dB |
| 3 | `scatter_stop_3` | 1.059463 (+1 st) | 1 001.0 | −7 dB |
| 4 | `scatter_stop_4` | 1.122462 (+2 st) | 887.4 | −10 dB |
| 5 | `scatter_stop_5` | 1.189207 (+3 st) | 838.8 | −14 dB |

---

## 6. Win audio

### 6a. Win-tier ladder — measured, 10 levels [1]

`winLevelMap.ts`, byte-identical across the `cluster`, `ways`, `lines`, `scatter` and `price`
reference apps `[MEASURED]`:

| Level | Alias | Type | Banner text | `presentDuration` (ms) | BGM swap | Coin loop | Stinger (my mapping) |
|---:|---|---|---|---:|---|:--:|---|
| 1 | zero | small | — | **0** | — | no | none |
| 2 | standard | small | — | **600** | — | no | `sfx_winlevel_standard` (1 250.0 ms) |
| 3 | small | small | — | **1 000** | — | no | `sfx_winlevel_small` (1 000.6 ms) |
| 4 | nice | medium | — | **1 500** | — | no | `sfx_winlevel_nice` (1 474.3 ms) |
| 5 | substantial | medium | — | **2 000** | — | no | `sfx_winlevel_substantial` (2 490.3 ms) |
| 6 | big | big | BIG WIN | **6 000** | `bgm_winlevel_big` | **yes** | — |
| 7 | superwin | big | SUPER WIN | **18 000** | `bgm_winlevel_superwin` | **yes** | — |
| 8 | mega | big | MEGA WIN | **20 000** | `bgm_winlevel_mega` | **yes** | — |
| 9 | epic | big | EPIC WIN! | **26 000** | `bgm_winlevel_epic` | **yes** | — |
| 10 | max | big | MAX WIN | **32 000** | `bgm_winlevel_max` | **yes** | + `uiHide` broadcast |

Structural notes `[MEASURED]` / `[DERIVED]`:

- Every `sound.sfx` slot in `winLevelMap` is `undefined` — **only the BGM swap is wired**. The
  stinger column above is my mapping onto the five authored `sfx_winlevel_*` assets, which are
  otherwise reachable only through `winInfo` (`sfx_winlevel_small`, hard-coded).
- The `big` tier boundary is where three things happen at once: banner text appears, the music
  bed swaps, and `sfx_bigwin_coinloop` starts. Below it, nothing changes in the music.
- Level 2 at 600 ms is shorter than every stinger asset except `sfx_btn_general`. A 1 250 ms
  stinger under a 600 ms presentation **overruns by 650 ms** `[DERIVED]` — either shorten the
  stinger for tier 2 (`rate` 2.083 → 600 ms, +12.7 st, ugly) or accept the overhang deliberately.
- **The alias names invert the tier order and this trips people up.** Level 2 is `standard`, level
  3 is `small` — so the level-2 asset (`sfx_winlevel_standard`, **1 250.0 ms**) is *longer* than
  the level-3 asset (`sfx_winlevel_small`, **1 000.6 ms**). In tier order the stinger lengths run
  **1 250.0 → 1 000.6 → 1 474.3 → 2 490.3 ms**, which is **not monotonic** `[DERIVED]`. The clean
  ×1.25/×1.18/×1.69 progression quoted in §6c is *asset-name* order, not tier order. If you wire
  assets to tiers by name you will ship a level 3 that sounds smaller than level 2. Either swap the
  two assets or rename.
- Duration ratio from tier 2 to tier 10 is **53.3 : 1** `[DERIVED]`. The escalation is carried
  almost entirely by *time*, not by level.

### 6b. Coin roll-up loop

| Property | Value | Confidence |
|---|---|---|
| Asset | `sfx_bigwin_coinloop`, **17 125.011 ms**, `loop: true` | `[MEASURED]` |
| Level | peak **−19.4 dBFS**, RMS −35.4 dBFS, crest 16.0 dB — the quietest cue in the set | `[MEASURED]` |
| Start | on any `winLevelData.type === 'big'` (tiers 6–10) | `[MEASURED]` |
| Stop | `winLevelSoundsStop()` → `soundStop`, hard cut | `[MEASURED]` |
| Loop coverage vs tier duration | big 6 s → **35.0 %** of one pass; superwin 18 s → **1.05×**; mega 20 s → 1.17×; epic 26 s → 1.52×; max 32 s → **1.87×** | `[DERIVED]` |

The reference plays the coin loop at a **constant rate**. Tracking the counter is the upgrade.
Two mechanisms, both usable with the howler API that already exists:

**Mechanism 1 — continuous rate tracking (recommended).** Drive `rate()` from the *displayed*
value, not the loop index, because roll-up counters are almost always eased:

```
p     = displayedValue / targetValue            // 0 … 1
rate  = rateStart + (rateEnd - rateStart) * pow(p, 0.6)
```

| Parameter | Value | Effect | Confidence |
|---|---:|---|---|
| `rateStart` | **0.92** | −1.44 st, loop stretches 17 125 → 18 614 ms | `[DERIVED]` |
| `rateEnd` | **1.35** | +5.20 st, loop compresses to 12 685 ms | `[DERIVED]` |
| Total pitch travel | **+6.64 st** | reads as a clear rise without cartoon chipmunking | `[DERIVED]` |
| Easing exponent | **0.6** | front-loads the rise so it is audible before the counter slows | `[ESTIMATE]` |
| Rate update interval | **50 ms** (20 Hz) | below this, howler's per-call `rate()` cost is wasted; above it, the sweep steps audibly | `[ESTIMATE]` |
| Terminator | separate one-shot on arrival, `sfx_winlevel_end` (1 998.9 ms) | measured asset exists for exactly this | `[MEASURED]` asset / `[ESTIMATE]` use |

**Mechanism 2 — discrete tick.** Only viable inside the countable band. The **upper** bound is
psychoacoustic: interval-based (event-counting) rate perception of a click train stops working at
around **20 Hz**, and spectrum-based pitch perception takes over from about **33 Hz**, leaving a
transitional band between where the train is neither countable nor a clean pitch [10] `[MEASURED]`.
Above 20 Hz your ticks stop being a count. The **lower** bound of **8 Hz** is `[ESTIMATE]` — no
source was found for where a tick train stops reading as a *counter* and starts reading as
separate events; 8 Hz = 125 ms inter-onset is chosen because it is roughly the point at which each
tick can carry its own 40–60 ms transient without the next one masking it.

| Roll-up duration | Ticks at 12 Hz | Ticks at 16 Hz | Note |
|---:|---:|---:|---|
| 4 400 ms (tier 6 usable) | 53 | 70 | `[DERIVED]` |
| 15 600 ms (tier 7) | 187 | 250 | `[DERIVED]` |
| 28 200 ms (tier 10) | 338 | 451 | `[DERIVED]` — at 5 round-robins that is 68–90 repeats each |

If the counter's own step rate exceeds 20 Hz, **decimate** — play every *k*-th step where
`k = ceil(stepRate / 16)` — rather than dropping the tick. `[DERIVED]`

Proposed roll-up budget inside the measured `presentDuration` `[ESTIMATE]` / `[DERIVED]`:

| Tier | `presentDuration` (measured) | Intro ms | Roll-up ms | Outro ms | Rate at end |
|---|---:|---:|---:|---:|---:|
| 6 big | 6 000 | 800 | **4 400** | 800 | 1.35 |
| 7 superwin | 18 000 | 1 000 | **15 600** | 1 400 | 1.35 |
| 8 mega | 20 000 | 1 000 | **17 400** | 1 600 | 1.40 |
| 9 epic | 26 000 | 1 200 | **22 800** | 2 000 | 1.45 |
| 10 max | 32 000 | 1 400 | **28 200** | 2 400 | 1.50 |

### 6c. Per-tier stinger design and length

| Tier | Asset | Length (ms) | Time-to-peak (ms) | −20 dB after peak (ms) | Peak dBFS | Shape |
|---|---|---:|---:|---:|---:|---|
| standard | `sfx_winlevel_standard` | **1 250.0** | 4.0 | 489 | −10.2 | instant transient, 3 200 Hz dominant |
| small | `sfx_winlevel_small` | **1 000.6** | 3.0 | 436 | −10.7 | instant, short tail |
| nice | `sfx_winlevel_nice` | **1 474.3** | 8.0 | 638 | −9.2 | longer ring |
| substantial | `sfx_winlevel_substantial` | **2 490.3** | 18.0 | 1 021 | **−8.7** | loudest, longest tail |
| terminator | `sfx_winlevel_end` | **1 998.9** | 7.0 | 1 106 | −10.1 | resolves, does not escalate |
| cluster/tumble win | `tumble_win_1…5` | 989.6 – 1 134.8 | 21.0 – 109.8 | 212 – 294 | −10.4 … −11.3 | see §6d |
| scatter/feature trigger | `sfx_scatter_win` / `_v2` | 1 993.0 / **3 670.3** | 974.8 / 324.3 | 26 / 624 | −13.2 / −11.0 | `_v2` is the 3.67 s "big" version |
| free-spins jingle | `jng_intro_fs` | 2 002.6 | 0.0 | 1 343 | −10.5 | |
| super free spins | `sfx_superfreespin` | **6 000.0** | 0.0 | 883 | **−9.0** | exactly 6 s, matches tier-6 `presentDuration` |
| "you won" panel | `sfx_youwon_panel` | 2 996.7 | 27.9 | 1 827 | −9.9 | |

All `[MEASURED]`. Design rules readable straight off that table `[DERIVED]`:

1. **Stinger length scales sub-linearly with tier**: sorted by length, 1 000.6 → 1 250.0 → 1 474.3
   → 2 490.3 ms is ×1.25, ×1.18, ×1.69 — a **2.49 : 1** spread across four tiers, against a
   **53.3 : 1** spread in `presentDuration`. (Sorted by length, *not* by tier — see the alias-order
   warning in §6a.) The tiers above `substantial` are carried by the *music bed*, not by a longer
   stinger.
2. **Attack gets slower as the tier grows**: 3.0 → 4.0 → 8.0 → 18.0 ms time-to-RMS-peak. Bigger
   wins are allowed a swell; small wins are pure transient.
3. **Peak level rises only 2.0 dB** across the whole stinger set (−10.7 → −8.7 dBFS). Escalation
   is spectral and temporal, not level.

### 6d. Tumble / cascade escalation ladder — the cap is **5**

| Finding | Value | Confidence |
|---|---|---|
| Number of authored cascade cues | **5** (`tumble_win_1` … `tumble_win_5`) | `[MEASURED]` |
| Implied cap | escalation stops at cascade **5**; cascade 6+ reuses the top rung | `[DERIVED]` |
| Durations | 996.2 / 1 134.7 / 1 134.8 / 998.8 / 989.6 ms | `[MEASURED]` |
| Log-spectral shift `_2…_5` vs `_1` | −0.98 / 0.00 / 0.00 / 0.00 st, r = 0.84–0.89 | `[MEASURED]` |
| Dominant melodic partial, 0–900 ms, 300–4 000 Hz | 1 048.0 / 1 977.6 / 2 095.3 / 1 570.0 / 1 663.4 Hz | `[MEASURED]` |
| Same, in semitones vs `_1` | **+0.00 / +10.99 / +11.99 / +7.00 / +8.00 st** | `[DERIVED]` |
| Nearest equal-tempered notes (A4 = 440) | C6 (1 046.50) / B6 (1 975.53) / C7 (2 093.00) / G6 (1 567.98) / G♯6 (1 661.22) | `[DERIVED]` |

Those four intervals land on integer semitones to within **0.01 st**, which is not chance: the
five cascade cues are **tuned to a fixed pitch set**, but the *index order is not monotonic*
(1 = C6, 2 = B6, 3 = C7, 4 = G6, 5 = G♯6). Sorted by pitch the set is
**C6 → G6 → G♯6 → B6 → C7 = 0, +7, +8, +11, +12 st** — a five-rung ladder spanning exactly one
octave, which is almost certainly the intended play order. Reading it as authored-index order
gives a ladder that jumps and falls back; reading it as pitch order gives a clean octave climb.

Recommended cascade ladder `[DERIVED]` from that measurement:

| Cascade *n* | Interval vs cascade 1 | `rate` if pitching one asset | Asset if using the authored set (pitch order) |
|---:|---:|---:|---|
| 1 | +0 st | 1.000000 | `tumble_win_1` (C6) |
| 2 | **+7 st** | 1.498307 | `tumble_win_4` (G6) |
| 3 | **+8 st** | 1.587401 | `tumble_win_5` (G♯6) |
| 4 | **+11 st** | 1.887749 | `tumble_win_2` (B6) |
| 5 | **+12 st** | 2.000000 | `tumble_win_3` (C7) |
| **6+** | **capped at +12 st** | 2.000000 | `tumble_win_3`, plus a +1 layer instead of more pitch |

Simpler linear alternative if you author your own set `[ESTIMATE]`: **+2 st per cascade, capped
after 5 steps** → 0, +2, +4, +6, +8 st, `rate` 1.0000 / 1.1225 / 1.2599 / 1.4142 / 1.5874, cue
length 996.2 → 887.5 → 790.7 → 704.4 → 627.6 ms. The +2/cap-5 form is the one to use when cascades can run
long, because it leaves headroom; the octave form is the one to use when 5 is a hard maximum.

### 6e. Multiplier increment, combine and collect

The reference ships a **ten-cue multiplier vocabulary** — this is where most homemade slots ship
one "pop" `[MEASURED]`:

| Cue | Duration (ms) | Time-to-peak (ms) | −20 dB (ms) | Peak dBFS | Wired at |
|---|---:|---:|---:|---:|---|
| `sfx_multiplier_landing` | **999.5** | 320.3 | 121 | −11.4 | wild `W` symbol lands (`onSymbolLand`) |
| `sfx_multiplier_update` | **1 607.8** | 80.8 | 210 | −10.7 | global multiplier changes value |
| `sfx_multiplier_reset` | **584.4** | 464.9 | 45 | −13.7 | global multiplier returns to 1× |
| `sfx_multiplier_up` | **1 499.3** | 507.8 | 178 | −11.9 | (authored, unwired) |
| `sfx_multiplier_combine_a` | **1 208.8** | 461.0 | 169 | −11.8 | cluster win amount combines |
| `sfx_multiplier_combine_b` | **1 045.9** | 184.6 | 537 | −14.1 | (authored, unwired) |
| `sfx_multiplier_explosion_a` | **769.3** | 100.8 | 194 | −15.7 | (authored, unwired) |
| `sfx_multiplier_explosion_b` | **2 046.6** | 11.0 | 434 | −17.1 | multiplier applied to total |
| `sfx_multiplier_explosion_c` | **1 202.3** | 181.6 | 315 | −13.2 | (authored, unwired) |
| `sfx_multiplier_win` | **3 791.7** | 355.2 | 813 | −13.1 | (authored, unwired) |
| `sfx_wild_explode` | 1 401.2 | 46.9 | 254 | −11.3 | wild symbol explodes |

Three distinct verbs, and the durations separate them cleanly `[DERIVED]`:

| Verb | Cue family | Length band | Attack | Reads as |
|---|---|---|---|---|
| **increment / pop** | `_update`, `_landing`, `_up` | 999 – 1 608 ms | slow, 81–508 ms to peak | a swell + a chime, not a click |
| **combine / merge** | `_combine_a/b` | 1 046 – 1 209 ms | 185–461 ms | two things becoming one |
| **collect / apply** | `_explosion_b`, `_win` | **2 047 – 3 792 ms** | **11 ms** — the fastest attack **in the multiplier family**, 9.2× faster than the next one (`_explosion_a`, 100.8 ms) | detonation, then a long tail |

`sfx_multiplier_explosion_b` is **the fastest attack and the second-longest body in the ten-cue
multiplier family**: **11.0 ms** to peak, **2 046.6 ms** total, −20 dB only after **434 ms**
`[MEASURED]`. (An earlier revision called it "the fastest transient and the longest tail in the
entire library". Both halves are false against the §1b manifest: four cues peak at **0.0 ms**
— `jng_intro_fs`, `sfx_royals_landing`, `sfx_scatter_stop_5`, `sfx_superfreespin` — and
`sfx_multiplier_win` at 3 791.7 ms is longer even within this family. Scoped to the multiplier
family it holds: the next-fastest attack is `_explosion_a` at 100.8 ms, a **9.2×** gap.)

The recipe, in numbers `[DERIVED]`:

| Verb | Time to peak | Total length | −20 dB after peak |
|---|---:|---:|---:|
| **apply / collect** | **≤ 15 ms** | **≥ 2 000 ms** | ≈ 430 ms |
| **increment** | **≈ 320 ms** | **≈ 1 000 ms** | ≈ 120 ms |

Against each other that is a **29× ratio in attack time** and a **2.05× ratio in length** — the
apply hits 29× harder in the time domain and rings twice as long. That contrast, not level, is
what separates "the multiplier went up" from "the multiplier was cashed".

Recommended pitch ladder for repeated increments `[ESTIMATE]`, since the reference does not pitch
them at all: `rate = 1.0 × 1.0293^min(n, 12)` (+0.5 st per increment, capped at **+6 st** after
12 increments) — half-steps because multiplier increments can fire dozens of times per feature
and a full semitone ladder exhausts its range in 12.

---

## 7. Silence as a tool

Measured across the 10-game corpus: 20 ms RMS window, 5 ms hop, "bed" defined as each file's 60th
percentile level, dropouts = runs ≥ 100 ms below bed − 10 dB. n = 249 events over 1 624 s of
gameplay `[OBSERVED]`.

| Class (depth below bed) | n | min | p25 | **median** | p75 | p90 | max |
|---|---:|---:|---:|---:|---:|---:|---:|
| Shallow, 10–20 dB (a breath) | 200 | 100 | 135 | **162** | 240 | 415 | 5 105 |
| Deep, 20–30 dB (a duck) | 29 | 115 | 165 | **195** | 430 | 773 | 3 385 |
| **Very deep, ≥30 dB (a mute)** | **20** | 210 | **515** | **807** | **1 439** | 1 510 | 6 085 |
| All | 249 | 100 | 140 | 175 | 305 | 686 | 6 085 |

All values in ms. Read that table as three separate design tools `[DERIVED]`:

| Tool | Depth | Duration | Where it goes |
|---|---|---|---|
| **Breath** | −10 to −20 dB | **135–240 ms** (median 162) | before every reel-stop train; between a stinger and its roll-up; after the last cascade |
| **Duck** | −20 to −30 dB | **165–430 ms** (median 195) | under a win stinger, under a scatter land |
| **Mute** | **≥ −30 dB**, effectively −35 to −40 | **515–1 439 ms** (median **807**) | the beat before a big reveal, a feature trigger, a max-win banner |

The headline number to build against: **the pre-reveal full mute is 807 ms median, interquartile
515–1 439 ms** `[OBSERVED]`. The boundaries "under ~500 ms reads as a glitch, over ~1.5 s reads as
a bug unless something visual is moving" are `[ESTIMATE]` — they are the p25 (515 ms) and p90
(1 510 ms) of the measured distribution restated as rules, not independently established
thresholds. Two games in the corpus go far longer — Hazakura Ways holds a
**6 085 ms** near-total mute at t ≈ 10.9 s, and Blood & Shadow 2 holds **2 425 ms** — both under
feature transitions with heavy animation, which is the only context where it survives.

Silence density is a studio fingerprint `[OBSERVED]` (from §2b): Graffiti Ways uses **35.7
gaps/min** with a 45 ms fall — a staccato, gap-heavy design. Big Bass Splash uses **1.7 gaps/min**
— a continuous wall. Nolimit's Tombstone and Mental sit at 3.7–3.8 gaps/min but with 505–575 ms
falls, i.e. few gaps, all of them musical.

Implementation `[DERIVED]`: a mute is not `stop()`. Ramp the master to 0 over **15–25 ms**
(measured p10 rise/fall is 8–25 ms, and anything faster clicks), hold, then ramp back over
**80–120 ms**. Keep every source running so loop phase is preserved.

---

## 8. Mixing

### 8a. Ducking

The reference has none. These values are derived from the corpus fall/rise distributions in §2b
plus the measured event lengths, using `setTargetAtTime` with **τ = T/3** for a 95 % settle in
time *T* `[DERIVED]`:

| Trigger | Duck music to | dB | Attack *T* (95 %) | τ attack | Hold | Release *T* | τ release |
|---|---:|---:|---:|---:|---:|---:|---:|
| Reel stop (per cue) | 0.89× | **−1.0** | 25 ms | 0.0083 | 60 ms | 180 ms | 0.060 |
| Anticipated reel stop | 0.63× | **−4.0** | 40 ms | 0.0133 | 300 ms | 400 ms | 0.133 |
| Scatter land #1 | 0.79× | **−2.0** | 40 ms | 0.0133 | 300 ms | 400 ms | 0.133 |
| Scatter land #2 | 0.63× | **−4.0** | 40 ms | 0.0133 | 400 ms | 400 ms | 0.133 |
| Scatter land #3 | 0.45× | **−7.0** | 40 ms | 0.0133 | 550 ms | 500 ms | 0.167 |
| Scatter land #4 | 0.32× | **−10.0** | 40 ms | 0.0133 | 700 ms | 600 ms | 0.200 |
| Scatter land #5 | 0.20× | **−14.0** | 40 ms | 0.0133 | 900 ms | 600 ms | 0.200 |
| Wild land | 0.79× | **−2.0** | 40 ms | 0.0133 | 300 ms | 350 ms | 0.117 |
| Wild explode | 0.71× | **−3.0** | 40 ms | 0.0133 | 400 ms | 400 ms | 0.133 |
| Win tier 2–3 (`standard`/`small`) | 0.71× | **−3.0** | 45 ms | 0.0150 | 400 ms | 350 ms | 0.117 |
| Win tier 4–5 (`nice`/`substantial`) | 0.50× | **−6.0** | 60 ms | 0.0200 | 900 ms | 500 ms | 0.167 |
| Win tier 6–10 (big+) | — | bed **swaps**, no duck | 250 ms out / 120 ms in | — | — | 900 ms | — |
| YOU WON panel | 0.50× | **−6.0** | 60 ms | 0.0200 | 1 200 ms | 500 ms | 0.167 |
| Tumble / cascade *n* = 1…5 | 0.79 / 0.71 / 0.63 / 0.56 / 0.56× | **−2 / −3 / −4 / −5 / −5** | 40 ms | 0.0133 | 300 ms | 350 ms | 0.117 |
| Multiplier increment | 0.71× | **−3.0** | 45 ms | 0.0150 | 300 ms | 300 ms | 0.100 |
| Multiplier combine | 0.63× | **−4.0** | 45 ms | 0.0150 | 400 ms | 350 ms | 0.117 |
| Multiplier apply / applyBig | 0.25× | **−12.0** | **40 ms** | 0.0133 | 800 ms | 800 ms | 0.267 |
| Anticipation bed active | 0.35× | **−9.1** | 250 ms | 0.0833 | until resolve | 500 ms | 0.167 |
| Feature trigger fanfare | 0.25× | **−12.0** | **40 ms** | 0.0133 | 1 400 ms | 800 ms | 0.267 |
| Free-spins retrigger | 0.35× | **−9.0** | 40 ms | 0.0133 | 900 ms | 600 ms | 0.200 |
| Bonus-buy confirm | 0.71× | **−3.0** | 45 ms | 0.0150 | 200 ms | 300 ms | 0.100 |
| Roll-up in progress | 0.60× | **−4.4** | 150 ms | 0.0500 | roll-up length | 400 ms | 0.133 |
| Pre-reveal mute | 0.00× | **−∞** | **20 ms** | linear ramp | **800 ms** | **100 ms** | linear ramp |

The scatter ladder is **per cumulative scatter index**, not a two-band split, and matches the §5
and §10 tables exactly: **−2 / −4 / −7 / −10 / −14 dB**. Earlier revisions of this doc carried a
`#1–2 = −2, #3+ = −6` split in this table that disagreed with both — the per-index ladder is
canonical.

Attack times sit in the measured p10–p25 fall band (25–40 ms) for transient-driven ducks and in
the p75 band (300–600 ms) for state-driven ones, matching the bimodality found in §2b `[DERIVED]`.

### 8b. Bus / gain staging

| Bus | Linear gain | dBFS | Parent | Note | Confidence |
|---|---:|---:|---|---|---|
| `musicBus` | 0.45 | −6.94 | `masterBus` | ducking target | `[ESTIMATE]` |
| `sfxBus` | 0.70 | −3.10 | `masterBus` | reel stops, lands, tumbles | `[ESTIMATE]` |
| `featureBus` | 0.80 | −1.94 | `masterBus` | anticipation, scatter, fanfares — never ducked | `[ESTIMATE]` |
| `uiBus` | 0.50 | −6.02 | `masterBus` | clicks, toggles | `[ESTIMATE]` |
| `voiceBus` | 0.90 | −0.92 | `masterBus` | if the theme has VO | `[ESTIMATE]` |
| `masterBus` | 1.00 | 0.00 | `limiter` | — | — |
| `limiter` (`DynamicsCompressorNode`) | threshold **−6 dB**, knee **3 dB**, ratio **20:1**, attack **0.002 s**, release **0.120 s** | — | `destination` | see the spec table below | `[ESTIMATE]`, spec values `[MEASURED]` |
| Master mute ramp (user hits mute) | **80 ms** to 0 on `sfxBus` + `uiBus` + `musicBus`, sources keep running | — | — | distinct from the 300 ms *music-only* toggle (§2b) and the 20 ms pre-reveal gate (§7) | `[DERIVED]` |

Three-stage gain, matching the reference's own multiply chain
(`playerVolume × soundVolume × soundConfig.volume`) `[MEASURED]`, is enough — do not add a fourth.

**`DynamicsCompressorNode` spec envelope** `[MEASURED]` [5][11] — every value above is legal, and
two of them are pinned to the edge of what the node allows:

| AudioParam | Spec default | Min | Max | Unit | Rate | Value used here |
|---|---:|---:|---:|---|---|---:|
| `threshold` | −24 | −100 | 0 | dB | k-rate | **−6** |
| `knee` | 30 | 0 | 40 | dB | k-rate | **3** |
| `ratio` | 12 | 1 | **20** | — | k-rate | **20** — the spec maximum; the node cannot limit harder |
| `attack` | 0.003 | 0 | 1 | s | k-rate | **0.002** |
| `release` | 0.25 | 0 | 1 | s | k-rate | **0.120** |

Two consequences the doc previously did not state `[DERIVED]`:

1. **All five params are k-rate.** They update once per render quantum, so the finest automation
   step on the limiter is **2.90 ms** at 44.1 kHz (§9e), not per-sample. Do not try to draw a fast
   envelope with them; use a `GainNode` (a-rate) for ducking, which is what §8a specifies.
2. **The node adds a fixed 6 ms look-ahead** [5][12] `[MEASURED]`. Inserting this limiter puts
   **+6 ms on every cue in the game**, which more than doubles the controllable latency subtotal in
   §9e (5–9 ms → **11–15 ms**). That is still inside the ≤ 30 ms target and far from the +45 ms
   audio-early threshold, but it must be budgeted, and it is one more reason to bias cues late
   rather than early. If you need clip safety without the 6 ms, use a `WaveShaperNode` soft-clip
   curve on the master instead — zero added latency, no look-ahead, worse transparency.

### 8c. Loudness targets

| Target | Value | Source | Confidence |
|---|---|---|---|
| Mobile / handheld integrated | **−16 LUFS** | AES / G.A.N.G. guidance for portable [6] | `[MEASURED]` |
| Console / desktop integrated | **−24 LUFS** (G.A.N.G.), **−23 LUFS** with a −25…−20 window (Sony) | [6] | `[MEASURED]` |
| Internet / streamed-in-browser | **−18 to −16 LUFS** (AES TD1004.1.15-10 band) | [6] | `[MEASURED]` |
| True-peak ceiling | **≤ −1 dBTP** | [6] | `[MEASURED]` |
| Recommended for a browser slot | **−16 LUFS integrated, −1 dBTP** | mobile-first, plays in a tab next to other audio | `[DERIVED]` |
| Reference asset peak headroom | loudest sprite peaks at **−8.7 dBFS**; music beds at −12.6 dBFS | leaves ~8.7 dB for stacking before 0 dBFS | `[MEASURED]` |

**Loudness *range* (LRA) is gain-invariant, so it is the one absolute number the corpus can give.**
Measured with `ffmpeg -filter_complex ebur128=peak=true` over the full extracted session audio
`[MEASURED]`:

| Game (studio, year) | Session length (s) | **LRA (LU)** | LRA low → high (LU relative) |
|---|---:|---:|---|
| The Dog House (Pragmatic) | 214.7 | **5.1** | −2.8 → +2.3 |
| Mental (Nolimit, 2021) | 160.3 | **5.2** | −2.4 → +2.8 |
| Tombstone R.I.P. pt2 (Nolimit, 2021) | 270.7 | **5.3** | −2.6 → +2.6 |
| Big Bass Splash (Reel Kingdom, 2022) | 178.4 | **5.7** | −4.6 → +1.1 |
| Motor Ways (Paperclip) | 66.9 | 8.1 | −5.2 → +2.9 |
| True Grit Redemption (Nolimit, 2022) | 164.3 | 8.2 | −5.4 → +2.8 |
| Punk Rocker (Nolimit, 2021) | 141.2 | 9.3 | −5.9 → +3.4 |
| Graffiti Ways | 158.1 | 9.5 | −6.4 → +3.2 |
| Hazakura Ways (Relax, 2023) | 124.5 | 11.1 | −6.1 → +5.1 |
| Blood & Shadow 2 (Nolimit, 2024) | 144.9 | **12.6** | −10.4 → +2.3 |

Median **8.15 LU**, range **5.1–12.6 LU** `[DERIVED]`. Build target: **8–10 LU** for a base
session — chosen as the middle of the measured band, `[ESTIMATE]`, not because anything measured
says 8–10 is better.

Be careful with that target, because the corpus does **not** support a "low LRA is bad" reading.
**Four of ten titles measure below 6 LU** — The Dog House 5.1, Mental 5.2, Tombstone R.I.P. 5.3,
Big Bass Splash 5.7 — and two of those four are Nolimit City titles, not the "flat Pragmatic mix"
that an earlier revision of this doc claimed `[OBSERVED]`. LRA sorts these recordings by **what
happened during the capture**, not by mix quality: the two highest (Blood & Shadow 2 at 12.6,
Hazakura Ways at 11.1) are the two captures that contain a full feature-plus-big-win sequence, and
the four lowest are the four that are mostly base-game spins `[DERIVED]`. Session content is the
dominant term; treat 5–13 LU as the range a session can legitimately land in, and treat any single
number as uninformative without knowing what the session contained.

---

## 9. Technical

### 9a. Format fallback chain

| Format | Reference bitrate (derived) | Size for 406 s | Role | Confidence |
|---|---:|---:|---|---|
| `.ogg` (Vorbis) | 73.4 kbps | 3.554 MiB | first choice — Chrome, Firefox, Edge, Android | `[MEASURED]` |
| `.m4a` (AAC) | 82.2 kbps | 3.977 MiB | Safari / iOS fallback | `[DERIVED]` |
| `.mp3` | 96.0 kbps | 4.647 MiB | universal fallback | `[DERIVED]` |
| `.ac3` | 96.0 kbps | 4.646 MiB | audiosprite default; effectively dead weight on the web | `[DERIVED]` |
| `.webm` (Opus) | not shipped by the reference | — | **worth adding first in the chain** — Opus at 64 kbps ≈ Vorbis at 96 kbps | `[ESTIMATE]` |

howler resolves the chain by testing codec support in array order and loading the **first
supported** entry only `[MEASURED]` [3]. Shipping four formats costs 16.82 MiB of *storage* but
zero extra *download*. Recommended chain: `['sounds.webm','sounds.ogg','sounds.m4a','sounds.mp3']`
— drop `.ac3` `[DERIVED]`.

### 9b. Sprite-sheeting: why, and the cost

| Reason | Number | Confidence |
|---|---|---|
| **[STALE — pre-2021 rationale, do not cite as current]** "iOS/Android allow **one** HTML5 `<audio>` element at a time; new file loads need a user gesture and carry large latency." This is audiosprite's original 2013-era justification and describes iOS 5/6-era browsers. It is **not** a measurement and it is **not** true of 2021+ mobile Safari or Chrome, both of which allow many simultaneous Web Audio voices. The technique survives on request count and decode-once economics, not on this. | — | `[ESTIMATE]`, README claim [2] |
| Requests saved | **52 sprites → 1 request** | `[MEASURED]` |
| audiosprite defaults: gap **1 s**, silence **0**, bitrate **128**, formats `ogg,m4a,mp3,ac3` | — | `[MEASURED]` [2] |
| Padding cost at 1 s gap with 52 entries | **76.711 s = 18.9 %** of the 406.000 s file | `[DERIVED]` |
| Padding cost if gap dropped to **0.25 s** | 51 gaps × 0.25 s = **12.75 s**, sheet shrinks 406.000 → **342.04 s**, padding = **3.7 %** of the new sheet | `[DERIVED]` |
| RAM saved by that re-sprite | **21.5 MiB** of decoded PCM (63.96 s × 352 800 B/s) | `[DERIVED]` |
| Download saved by that re-sprite | **≤ 0.56 MiB** on the `.ogg` — and the real figure is well under that | `[ESTIMATE]`, see note |
| Sprite entry format | `key: [offsetMs, durationMs, loop?]` | `[MEASURED]` [3] |

On that last row: 63.96 s removed × 73.4 kbps average = 0.56 MiB, but that arithmetic assumes the
removed silence was costing the *average* bitrate. It was not — Vorbis and every other perceptual
codec encodes digital silence at a small fraction of the average rate, so **0.56 MiB is a hard
upper bound and the true download saving is a small fraction of it** `[DERIVED]`. An earlier
revision of this doc quoted "≈ 0.58 MiB" as if it were the expected saving; that was wrong in both
value and framing. **Re-sprite for the 21.5 MiB of RAM, not for the download.**

Two hard rules that fall out of the measured manifest `[DERIVED]`:

1. **The loop flag lives in the sprite, not the channel.** In the reference, `sfx_anticipation`
   is played on the `loop` channel but has no loop flag, so it does not loop. Mark loops in the
   sprite map.
2. **Gap must exceed the longest decoder pre-roll, and that pre-roll is tens of milliseconds, not
   "a few".** Concretely `[MEASURED]` [13][14]:

   | Codec | Priming / padding | At 44.1 kHz |
   |---|---|---:|
   | AAC-LC (`.m4a`) | 2 112 samples encoder delay — the near-universal default, and MP4 has no in-band way to signal a different value | **47.9 ms** |
   | MP3 (LAME) | 1 105 samples encoder delay | **25.1 ms** |
   | MP3 (LAME) end padding | up to one 1 152-sample frame | **26.1 ms** |
   | **MP3 worst case, both ends** | 2 257 samples | **51.2 ms** |
   | Ogg Vorbis / Opus | signalled in-band (granule position), decoder trims exactly | **≈ 0 ms** |

   So the binding constraint is the **≈ 51 ms** MP3 worst case, not AAC's 47.9 ms. A **250 ms**
   gap is **4.9×** that worst case — comfortable with room for a sloppy encoder. The audiosprite
   default of **1 000 ms is 19.5×** the worst case and is pure waste `[DERIVED]`. Do not go below
   **~100 ms** (≈2× worst case) even if you only ship Ogg/Opus, because the MP3 fallback is the
   one that will bleed.

### 9c. Decode-on-load vs streaming

| Path | Trigger | Behaviour | Cost | Confidence |
|---|---|---|---|---|
| Web Audio (howler default) | `html5` unset | full `decodeAudioData` of the file before first play | **136.6 MiB** resident for the reference sheet | `[DERIVED]` |
| HTML5 Audio | `html5: true` | streams, no full decode | high and variable start latency; unusable for one-shots | `[MEASURED]` [3] |
| **Recommended split** | two `Howl` instances | sheet A = the 44 one-shot cues (Web Audio), sheet B = the 7 music beds + coin loop (`html5: true`, streamed) | see the exact arithmetic below | `[DERIVED]` |

**Exact split arithmetic** `[DERIVED]` — summed from the §1b manifest, and the three sums
reconcile to the measured total (70 591.1 + 241 572.8 + 17 125.0 = **329 288.9 ms**, matching the
`ffprobe` figure exactly):

| Sheet | Entries | Content (s) | + 250 ms gaps (s) | Decoded stereo (MiB) | Decoded mono (MiB) |
|---|---:|---:|---:|---:|---:|
| A — one-shots | **44** | **70.591** | **81.34** | **27.37** | **13.69** |
| B — 7 music beds | 7 | 241.573 | 243.07 | 81.79 | streamed, ≈0 |
| B — coin loop | 1 | 17.125 | 17.13 | 5.76 | streamed, ≈0 |
| Reference today, one sheet, 1 s gaps | 52 | 329.289 | 406.000 | **136.60** | — |

| Configuration | Resident PCM | Cut vs reference |
|---|---:|---:|
| Reference as shipped | 136.60 MiB | — |
| Split, sheet A stereo @ 44.1 kHz | **27.37 MiB** | **80.0 %** |
| Split, sheet A **mono** @ 44.1 kHz | **13.69 MiB** | **90.0 %** |

The ~90 % figure is only reachable if sheet A is **mono**. A stereo one-shot sheet gets you 80 %.
An earlier revision of this doc claimed "~40 s of material → ≈ 13.5 MiB decoded"; the one-shots
actually total **70.591 s**, so 13.5 MiB was right by accident — it is the *mono* number, and the
40 s was wrong. Mono is the right call for almost all of these cues anyway: reel stops, UI clicks
and impacts carry no useful stereo image, and the music beds that do are streamed.

Decoded-RAM arithmetic to size any sheet `[DERIVED]`:
`bytes = seconds × sampleRate × channels × 4`. At 44 100 Hz stereo that is **352.8 kB per second**.
Mono halves it to 176.4 kB/s; 22 050 Hz mono for UI one-shots is 88.2 kB/s.

### 9d. Mobile autoplay unlock

| Rule | Value | Confidence |
|---|---|---|
| `AudioContext` created before any user gesture | starts **`suspended`**; needs `resume()` after a gesture | `[MEASURED]` [7] |
| `AudioContext` created after a gesture | starts **`running`** immediately | `[MEASURED]` [7] |
| howler `autoUnlock` | default **`true`** — hooks the first interaction automatically | `[MEASURED]` [3] |
| howler `html5PoolSize` | default **10** — the pool of pre-unlocked HTML5 Audio nodes, created on the first interaction | `[MEASURED]` [3] |
| howler `autoSuspend` | default **`true`** — suspends the `AudioContext` after **30 s** of inactivity, resumes on next play | `[MEASURED]` [3] |
| Chrome MEI gate for autoplay-with-sound | desktop only; media must exceed **7 s**, be unmuted, in an active tab, video ≥ **200×140 px** | `[MEASURED]` [7] — **thresholds published 2018 and not re-verified since; treat as indicative.** They are irrelevant to a slot anyway: MEI gates `<video>`/`<audio>` autoplay, not the gesture-driven `AudioContext.resume()` path a slot uses |
| Reference's response to a suspended context | `Howler.volume(0)` + `Howler.mute(true)`, restored when `state === 'running'` **and** `visibilityState === 'visible'` | `[MEASURED]` [1] |

Practical consequence `[DERIVED]`: `autoSuspend: true` plus a slot's natural idle gaps means the
context can suspend between spins on a slow player, and the first cue after resume can be late.
For a slot, set **`Howler.autoSuspend = false`** and handle suspension via `visibilitychange`
yourself, exactly as the reference already does.

Also: play a **real, audible cue on the very first gesture** (the splash tap). An unlock that
produces silence is indistinguishable from a failed unlock.

### 9e. Latency budget — event to audible

Target **≤ 30 ms**, which sits comfortably inside ITU-R BT.1359-1's audio-*late* comfort zone
(detectability −125 ms, acceptability −185 ms) while staying far from the much tighter
audio-*early* thresholds (+45 ms detect, +90 ms accept) [8] `[MEASURED]`.

| Stage | Budget | Notes | Confidence |
|---|---:|---|---|
| Pointer/touch event → JS handler | 0–4 ms | direct listener, **not** inside `requestAnimationFrame` | `[ESTIMATE]` |
| Game-state change → sound broadcast | ≤ 1 ms | synchronous event emitter, like the reference's | `[DERIVED]` |
| `howl.play(spriteName)` → node scheduled | ≤ 1 ms | buffer already decoded; sprite offset is a `start(when, offset, dur)` | `[DERIVED]` |
| Render quantum | **2.90 ms** @ 44.1 kHz, **2.67 ms** @ 48 kHz (128 frames) | fixed by spec | `[MEASURED]` [5] / `[DERIVED]` |
| `AudioContext.baseLatency` | platform-dependent; request with `latencyHint: 'interactive'` (the default, "lowest possible") | read the real value back after construction | `[MEASURED]` [9] |
| `AudioContext.outputLatency` | OS + device dependent, unbounded on Bluetooth | measure at runtime; do not assume | `[MEASURED]` [9] |
| Master limiter look-ahead, **if** you add the §8b `DynamicsCompressorNode` | **+6.00 ms** | fixed by the node's algorithm, not tunable — the params do not change it | `[MEASURED]` [5][12] |
| **Controllable subtotal, no limiter** | **≈ 5–9 ms** | everything above `outputLatency` | `[DERIVED]` |
| **Controllable subtotal, with the §8b limiter** | **≈ 11–15 ms** | the 6 ms is unavoidable if the node is in the chain | `[DERIVED]` |

Both subtotals clear the ≤ 30 ms target, but note that **§8b recommends a limiter and §9e's
headline 5–9 ms assumed there was none** — budget 11–15 ms if you take §8b's advice `[DERIVED]`.

Two rules that come out of this `[DERIVED]`:

1. **Never fire a cue from a tween's `onComplete` or a `rAF` tick if it is meant to coincide with
   an impact.** That costs one frame (16.7 ms at 60 fps) and pushes you toward the +45 ms
   audio-early threshold if the visual is also easing.
2. **Bias audio late, not early.** The tolerance is 2.8× wider on the late side (−125 ms vs
   +45 ms) [8]. A reel-stop cue fired **+12 ms after** the symbol's visual settle is inaudible as
   an offset; 60 ms before it is not.

### 9f. Pooling and GC

| Item | Value | Confidence |
|---|---|---|
| howler `pool` (inactive `Sound` objects recycled per `Howl`) | default **5** | `[MEASURED]` [3] |
| Reference's one-shot concurrency at 80 ms reel stagger | up to **3** overlapping reel-stop instances + lands + tumbles | `[DERIVED]` |
| Recommended `pool` for a slot | **16** — covers a 7-reel stop train plus lands, tumbles and UI without allocating | `[ESTIMATE]` |
| Polyphony cap | **12 voices**, oldest-steal | `[ESTIMATE]` |
| Same-cue retrigger guard | **35 ms** | `[ESTIMATE]` |
| **Listener leak in the reference** | `createPlayOnce` calls `howl.on('end', …)` on **every play** and never removes it → after *N* one-shots the shared `Howl` carries *N* `end` listeners, each invoked on every subsequent end (**O(N²)** work) | `[MEASURED]` [1] |
| Fix | `howl.once('end', …)`, or register one `end` handler at load and dispatch by `soundId` | `[DERIVED]` |
| Noise buffers | never allocate per call — generate **one 2.000 s mono buffer** (88 200 samples @44.1 kHz = 352.8 kB Float32) and play from a random offset | `[DERIVED]` |

Sizing the leak `[DERIVED]`: at 7 reel stops + ~2 lands + ~1.5 tumbles = **10.5 one-shots per
spin**, and **8 spins/minute**, a 10-minute session is 80 spins → **840 registrations**, and the
cumulative handler-invocation count is **Σn ≈ 840² / 2 ≈ 353 000** calls. (An earlier revision of
this doc said "~5 000 registrations"; 10.5 × 8 × 10 = 840, so that was wrong by 6×. The O(N²)
invocation count is the number that actually hurts, and it is the one to quote.) The listener
count grows linearly and the work grows quadratically, which is why the hitch shows up late in a
session — typically on a big win, because that is when the most cues fire at once.

Sensitivity: at 15 spins/min (turbo) the same session gives **1 575** registrations and
**≈ 1.24 M** invocations `[DERIVED]`. The fix costs one character (`on` → `once`).

---

## 10. Sound event table

`bus`: `M` music · `S` sfx · `F` feature · `U` ui. Durations from the decoded reference sprite
where an asset exists `[MEASURED]`; otherwise the recommended length `[ESTIMATE]`.
"Ducks music" values are the §8a proposals.

| # | Event | Trigger moment | Type | Duration (ms) | Pitch behaviour | Bus | Ducks music? |
|---:|---|---|---|---:|---|:--:|---|
| 1 | `ui.hover` | pointer enters any button | one-shot | 40 `[EST]` | fixed, ±4 % rate randomise | U | no |
| 2 | `ui.click` | any button tap | one-shot | **58.7** | fixed, ±4 % rate | U | no |
| 3 | `ui.spinPress` | spin button commit | one-shot | **1 005.6** | fixed | U | no |
| 4 | `ui.betChange` | bet +/− | one-shot | 60 `[EST]` | **+0.6 st up / −0.6 st down** | U | no |
| 5 | `ui.buyConfirm` | bonus-buy money committed | one-shot | 900 `[EST]` | fixed, low + wood-block accent | U | −3 dB, 200 ms |
| 6 | `ui.balanceLow` | insufficient balance | one-shot | 320 `[EST]` | descending minor 3rd = **−3 st** over 320 ms | U | no |
| 7 | `spin.start` | reels released | one-shot + loop-in | **1 005.6** | fixed | S | no |
| 8 | `spin.loop` | reels spinning | loop | **no asset in the reference** — the sheet has no spin loop at all; author 2 000–4 000 ms seamless if you want one `[EST]` | fixed | S | no |
| 9 | `reel.stop[n]` | reel *n* settles (+12 ms after visual) | one-shot | **243.6** × `2^(−1.5n/12)` → 243.6/223.4/204.8/187.8/172.3/158.0/144.8 | **+1.5 st per reel index**, ±25 c random | S | −1 dB, 25/180 ms |
| 10 | `reel.stopAnticipated` | anticipated reel settles | one-shot + sub | 244 @ rate `2^((1.5n+5)/12)` + 120 ms sub at 40–55 Hz | ladder position **+5 st** | F | −4 dB, 40/300 ms |
| 11 | `symbol.land` | any paying symbol lands | one-shot | **1 202.6** | fixed | S | no |
| 12 | `symbol.landRoyal` | high symbol lands | one-shot | **1 199.2** | fixed | S | no |
| 13 | `wild.land` | wild lands | one-shot | **999.5** | fixed | S | −2 dB |
| 14 | `wild.explode` | wild resolves | one-shot | **1 401.2** | fixed | S | −3 dB |
| 15 | `scatter.land[k]` | scatter *k* lands (k = cumulative count) | one-shot | **994.9 / 1 344.8 / 1 001.0 / 887.4 / 838.8** (after rate) | assets 1–2 at rate 1.0; 3/4/5 at **+1/+2/+3 st** | F | **−2 / −4 / −7 / −10 / −14 dB** |
| 16 | `anticipation.start` | 2nd scatter landed, anticipation arms | one-shot | **1 000.0** | fixed | F | −9.1 dB, 250/500 ms |
| 17 | `anticipation.bed` | anticipation active | **loop** | **7 680.5**, fade in **1 000 ms** | rate **+3 st per anticipated reel**, cap +12 st | F | (holds the duck) |
| 18 | `anticipation.riser[n]` | anticipated reel *n* begins to fall | one-shot | **1 400** | LP cutoff **180 → 9 000 Hz** exponential; base 620 Hz × `2^(3n/12)` | F | — |
| 19 | `anticipation.resolveMiss` | anticipation ends, no trigger | fade + one-shot | bed out **220 ms** + 400 ms deflate | pitch falls −5 st over 400 ms | F | release 500 ms |
| 20 | `anticipation.resolveHit` | anticipation ends, trigger fires | fade | bed out **60 ms** | — | F | hands off to #29 |
| 21 | `preReveal.mute` | 1 beat before a big reveal | **gate** | ramp out **20 ms**, hold **800**, ramp in **100** | — | master | full mute |
| 22 | `win.connect[s]` | win connection / cluster *s* resolves | one-shot | 120 `[EST]` | **+1.00 st per step**, cap step 12 (+11 st) | S | no |
| 23 | `win.tier2` standard | win presentation opens | one-shot | **1 250.0** | fixed | S | −3 dB, 45/350 ms |
| 24 | `win.tier3` small | — | one-shot | **1 000.6** | fixed | S | −3 dB |
| 25 | `win.tier4` nice | — | one-shot | **1 474.3** | fixed | S | −6 dB, 60/500 ms |
| 26 | `win.tier5` substantial | — | one-shot | **2 490.3** | fixed | S | −6 dB |
| 27 | `win.bigBed[6-10]` | tier ≥ 6 | **music swap** | **8 000** looping ×5 tiers | fixed | M | bed swaps, 250 out / 120 in |
| 28 | `win.coinLoop` | tier ≥ 6 roll-up running | **loop** | **17 125.0** | **rate 0.92 → 1.35** (+6.64 st) on `pow(displayed/target, 0.6)`, 50 ms update | S | −4.4 dB, 150/400 ms |
| 29 | `win.rollupEnd` | counter reaches target | one-shot | **1 998.9** | fixed, resolves down | S | release 400 ms |
| 30 | `win.panel` | YOU WON panel appears | one-shot | **2 996.7** | fixed | F | −6 dB |
| 31 | `tumble[n]` | cascade *n* resolves | one-shot | **996 / 1 135 / 1 135 / 999 / 990** | **0 / +7 / +8 / +11 / +12 st**, **capped at n = 5** | S | −2 dB rising to −5 dB |
| 32 | `multiplier.land` | multiplier symbol lands | one-shot | **999.5** | fixed | S | −2 dB |
| 33 | `multiplier.increment` | value steps up | one-shot | **1 607.8** | **+0.5 st per increment**, cap +6 st (12 steps) | S | −3 dB, 45/300 ms |
| 34 | `multiplier.combine` | two multipliers merge | one-shot | **1 208.8** | +1 st per merge, cap +4 st | S | −4 dB |
| 35 | `multiplier.reset` | returns to 1× | one-shot | **584.4** | descending | S | no |
| 36 | `multiplier.apply` | multiplier applied to the win | one-shot | **2 046.6** (11 ms attack) | fixed, sub-heavy | F | −12 dB, 40/800 ms |
| 37 | `multiplier.applyBig` | applied on a big win | one-shot | **3 791.7** | fixed | F | −12 dB |
| 38 | `feature.trigger` | scatters complete | one-shot | **1 993.0** / big: **3 670.3** | fixed | F | −12 dB, 40/800 ms |
| 39 | `feature.transition` | grid transitions into the feature | one-shot | **6 000.0** | LP sweep 200 → 12 000 Hz over 900 ms | F | mute 800 ms then bed swap |
| 40 | `feature.intro` | free-spins intro screen | one-shot | **2 002.6** | fixed | F | bed = `bgm_freespin` |
| 41 | `feature.bed` | free spins active | **music loop** | **69 120.0** | fixed | M | — |
| 42 | `feature.retrigger` | +N free spins | one-shot | **4 062.5** | **+2 st per retrigger**, cap +6 st | F | −9 dB |
| 43 | `feature.counter` | spins remaining ticks down | one-shot | 90 `[EST]` | **−0.5 st per remaining spin** (falls as it empties) | U | no |
| 44 | `feature.end` | feature outro | one-shot | **1 998.9** | fixed | F | bed → `bgm_main`, 900 ms |
| 45 | `base.bed` | base game idle/spin | **music loop** | **132 452.8** | fixed | M | — |
| 46 | `system.mute` | user mutes | ramp | **80 ms** to 0, sources keep running | — | master | — |
| 47 | `system.background` | tab hidden | gate | 0 ms, `Howler.mute(true)` | — | master | full |

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "_meta": {
    "doc": "references/feel/04-sound-design-and-audio-layering.md",
    "primarySource": "StakeEngine/web-sdk apps/cluster + apps/ways, decoded audio sprite (406.000 s, 52 sprites)",
    "secondarySource": "10 x 2021+ commercial slot screen recordings, 1624 s total, EBU R128 + RMS/spectral analysis",
    "confidenceLegend": ["MEASURED", "OBSERVED", "DERIVED", "ESTIMATE"],
    "gainInvariantOnly": "all corpus-derived dB values are relative (duck depth, LRA); absolute LUFS from recordings is meaningless"
  },

  "assetPipeline": {
    "spriteTool": "audiosprite",
    "spriteGapMsDefault": 1000,
    "spriteGapMsRecommended": 250,
    "spriteBitrateKbpsDefault": 128,
    "exportFormatsDefault": ["ogg", "m4a", "mp3", "ac3"],
    "exportFormatsRecommended": ["webm", "ogg", "m4a", "mp3"],
    "spriteEntryFormat": "[offsetMs, durationMs, loop?]",
    "referenceSheetDurationMs": 406000,
    "referenceSpriteCount": 52,
    "referenceSumOfSpriteDurationsMs": 329288.9,
    "referencePackingEfficiencyPct": 81.1,
    "referenceSilencePaddingSec": 76.71,
    "referenceSampleRateHz": 44100,
    "referenceChannels": 2,
    "referenceBytes": { "ogg": 3726515, "m4a": 4169976, "mp3": 4872925, "ac3": 4872150 },
    "referenceMiB": { "ogg": 3.554, "m4a": 3.977, "mp3": 4.647, "ac3": 4.646, "allFourShipped": 16.82 },
    "referenceAvgKbps": { "ogg": 73.4, "m4a": 82.2, "mp3": 96.0, "ac3": 96.0 },
    "decodedPcmBytesPerSecondStereo44k1Float32": 352800,
    "decodedPcmBytesPerSecondMono44k1Float32": 176400,
    "decodedPcmBytesPerSecondMono22k05Float32": 88200,
    "referenceDecodedResidentMiB": 136.6,

    "spriteGapMsMinimumSafe": 100,
    "codecPrimingSamples": { "aacLc": 2112, "mp3LameEncoder": 1105, "mp3LamePaddingMaxFrame": 1152, "mp3WorstCaseBothEnds": 2257, "oggVorbis": 0, "opus": 0 },
    "codecPrimingMs44k1": { "aacLc": 47.9, "mp3Encoder": 25.1, "mp3PaddingMax": 26.1, "mp3WorstCase": 51.2, "oggVorbis": 0, "opus": 0 },
    "spriteGapSafetyFactor": { "at250ms": 4.9, "at1000msDefault": 19.5 },

    "resprite250ms": {
      "totalSec": 342.04, "gapSec": 12.75, "paddingPctOfNewSheet": 3.7,
      "ramSavedMiB": 21.5, "downloadSavedMiBUpperBound": 0.56,
      "downloadSavingNote": "upper bound only — silence encodes far below average bitrate in Vorbis; re-sprite for RAM, not download"
    },

    "recommendedSplit": {
      "oneShotSheetWebAudio": true, "musicSheetHtml5Streaming": true,
      "oneShotEntries": 44, "oneShotContentMs": 70591.1,
      "oneShotWithGaps250Sec": 81.34,
      "oneShotDecodedStereoMiB": 27.37, "oneShotDecodedMonoMiB": 13.69,
      "musicSheetEntries": 8, "musicSheetContentMs": 258697.8,
      "residentPcmCutPctStereoSheetA": 80.0, "residentPcmCutPctMonoSheetA": 90.0,
      "monoIsRequiredFor90PctClaim": true
    }
  },

  "assetLevels": {
    "_units": "dBFS; crest = peak - rms",
    "bgmMain":              { "peakDbfs": -12.6, "rmsDbfs": -27.6, "crestDb": 15.0 },
    "bgmFreespin":          { "peakDbfs": -12.7, "rmsDbfs": -26.3, "crestDb": 13.6 },
    "bgmWinlevelRange":     { "peakDbfs": [-16.1, -15.0], "rmsDbfs": [-30.2, -29.9], "crestDb": [14.1, 14.9] },
    "reelStopRange":        { "peakDbfs": [-10.5, -9.4], "rmsDbfs": [-22.4, -21.4], "crestDb": [11.6, 12.1] },
    "loudestCue":           { "name": "sfx_winlevel_substantial", "peakDbfs": -8.7, "rmsDbfs": -22.8, "crestDb": 14.1 },
    "quietestCue":          { "name": "sfx_bigwin_coinloop", "peakDbfs": -19.4, "rmsDbfs": -35.4, "crestDb": 16.0 },
    "musicRmsBelowReelStopDb": [5.2, 6.2],
    "winBedPeakBelowBaseBedDb": [2.4, 3.5],
    "headroomBelowZeroDbfsAtLoudestCue": 8.7
  },

  "busGains": {
    "musicBusLinear": 0.45, "musicBusDb": -6.94,
    "sfxBusLinear": 0.70, "sfxBusDb": -3.10,
    "featureBusLinear": 0.80, "featureBusDb": -1.94,
    "uiBusLinear": 0.50, "uiBusDb": -6.02,
    "voiceBusLinear": 0.90, "voiceBusDb": -0.92,
    "masterBusLinear": 1.00, "masterBusDb": 0.00,
    "gainStages": 3,
    "masterMuteRampMs": 80,
    "musicOnlyToggleFadeMs": 300,
    "preRevealGateRampOutMs": 20,
    "preRevealGateRampInMs": 100,
    "referenceGainChain": "playerVolume * soundVolume * soundConfig.volume",
    "referenceSoundConfigVolumeAllSprites": 1.0
  },

  "limiter": {
    "thresholdDb": -6, "kneeDb": 3, "ratio": 20, "attackSec": 0.002, "releaseSec": 0.120,
    "webAudioSpecDefaults": { "thresholdDb": -24, "kneeDb": 30, "ratio": 12, "attackSec": 0.003, "releaseSec": 0.25 },
    "webAudioSpecRanges": {
      "thresholdDb": [-100, 0], "kneeDb": [0, 40], "ratio": [1, 20],
      "attackSec": [0, 1], "releaseSec": [0, 1]
    },
    "allParamsAutomationRate": "k-rate",
    "kRateAutomationStepMs44k1": 2.90,
    "ratioIsAtSpecMaximum": true,
    "fixedLookAheadMs": 6.0,
    "lookAheadIsTunable": false,
    "zeroLatencyAlternative": "WaveShaperNode soft-clip curve on master",
    "duckWithGainNodeNotCompressor": true
  },

  "loudness": {
    "targetIntegratedLufsMobile": -16,
    "targetIntegratedLufsDesktop": -23,
    "targetIntegratedLufsDesktopGang": -24,
    "targetIntegratedLufsInternetBand": [-18, -16],
    "recommendedBrowserSlotLufs": -16,
    "truePeakCeilingDbtp": -1,
    "targetLraLu": [8, 10],
    "targetLraLuConfidence": "ESTIMATE — midpoint of the measured band, not an established threshold",
    "measuredCorpusLraRangeLu": [5.1, 12.6],
    "lraIsDrivenBySessionContentNotMixQuality": true,
    "titlesBelow6Lu": ["the_dog_house", "mental", "tombstone_rip_pt2", "big_bass_splash"],
    "measuredCorpusLraLu": {
      "the_dog_house": 5.1, "mental": 5.2, "tombstone_rip_pt2": 5.3, "big_bass_splash": 5.7,
      "motor_ways": 8.1, "true_grit_redemption": 8.2, "punk_rocker": 9.3, "graffiti_ways": 9.5,
      "hazakura_ways": 11.1, "blood_and_shadow_2": 12.6
    },
    "measuredCorpusLraMedianLu": 8.15
  },

  "reelStop": {
    "referenceAssetDurationsMs": [243.6, 246.7, 241.0, 242.0, 239.9],
    "referenceAssetLengthSpanMs": 6.8,
    "referenceAssetTimeToPeakMs": [21.0, 18.0, 5.0, 28.9, 41.9],
    "referenceAssetDecayToMinus20dbMs": [145, 150, 123, 100, 123],
    "referenceAssetPitchShiftSt": [0.00, -0.11, -0.11, 0.00, -0.11],
    "referenceAssetDominantHzAll": [308.2, 678.3, 309.5, 307.5, 308.9],
    "referenceAssetDominantHzExcludingVariant2": 308.5,
    "referenceAssetDominantHzTolerance": 1.0,
    "variant2PartialIsArtefactNotPitch": true,
    "variant2PartialStAboveSecondHarmonic": 1.66,
    "nearestEtNote": "Eb4/D#4", "nearestEtHz": 311.13, "centsFlatOfEt": -15,
    "referenceIsPitchLadder": false,
    "referenceRoundRobinVariants": 5,
    "referenceOnlyPlaysVariant": 1,
    "reelStopStaggerMs": 80,
    "reelStopStaggerTurboMs": 80,
    "reelFallOutDelayMs": 145,
    "symbolFallInSpeedNormal": 3.5, "symbolFallInSpeedTurbo": 7,
    "symbolFallInIntervalMsNormal": 30, "symbolFallInIntervalMsTurbo": 0,
    "symbolFallOutIntervalMsNormal": 20, "symbolFallOutIntervalMsTurbo": 0,
    "boardWidthReference": 7,
    "cueTrainLengthMs7Reels": 480,
    "cueTrainLengthMs5Reels": 320,
    "overlapDepthAt80msStaggerUnpitched": 3,
    "ladderSemitonesPerReel5Reel": 1.5,
    "ladderSemitonesPerReel7Reel": 1.0,
    "ladderTotalSpanSt": 6.0,
    "ladderHardCapSt": 9,
    "ladderCapRationaleMs": 144.8,
    "ladderDurationsMs1p5StPerReel": [243.6, 223.4, 204.8, 187.8, 172.3, 158.0, 144.8],
    "ladderDurationsMs2StPerReel": [243.6, 217.0, 193.3, 172.3, 153.5, 136.7, 121.8],
    "overlapDepthAt80msStaggerLaddered2St": 2,
    "anticipatedReelExtraSt": 5,
    "anticipatedReelSubLayerHz": [40, 55],
    "anticipatedReelSubLayerMs": 120,
    "randomDetuneCents": 25,
    "audioLeadMsVsVisual": 12,
    "audioLeadSign": "late",
    "turboForcePlayReference": false,
    "turboAudibleStopsOf7Reference": 2,
    "turboAudibleAtMs": [0, 320],
    "retriggerGuardMs": 35,
    "polyphonyCap": 12
  },

  "rateTable": {
    "howlerRateMin": 0.5, "howlerRateMax": 4.0, "howlerRateDefault": 1.0,
    "howlerRateMaxSt": 24, "howlerRateMinSt": -12,
    "formula": "rate = 2^(semitones/12)",
    "semitoneToRate": {
      "-12": 0.500000, "-3": 0.840896, "-1": 0.943874, "0": 1.000000,
      "0.5": 1.029302, "1": 1.059463, "1.5": 1.090508, "2": 1.122462,
      "3": 1.189207, "4": 1.259921, "5": 1.334840, "6": 1.414214,
      "7": 1.498307, "8": 1.587401, "9": 1.681793, "11": 1.887749,
      "12": 2.000000, "24": 4.000000
    },
    "detuneCentsToRate": { "-25": 0.985663, "+25": 1.014545 },
    "note": "rate is resampling: duration scales by 1/rate"
  },

  "anticipation": {
    "bedAssetMs": 7680.5,
    "bedTimeToPeakMs": 3884.2,
    "bedLoopsInReference": false,
    "bedFadeInMs": 1000,
    "bedFadeOutReferenceMs": 0,
    "bedFadeOutMissMs": 220,
    "bedFadeOutHitMs": 60,
    "deflateOneShotMs": 400,
    "deflateStDrop": -5,
    "startCueMs": 1000,
    "startCueTimeToPeakMs": 177.6,
    "startCueDecayToMinus20dbMs": 308,
    "reelPaddingMultiplierNormal": 1.25,
    "reelPaddingMultiplierAnticipated": 18,
    "anticipatedTravelRatio": 14.4,
    "impliedNormalSpinDownMs": 533,
    "bedCoversAnticipatedReels": 1,
    "riserDurationMs": 1400,
    "riserLpCutoffStartHz": 180,
    "riserLpCutoffEndHz": 9000,
    "riserLpQ": 0.8,
    "subSwellStartHz": 34, "subSwellEndHz": 48, "subSwellMs": 900, "subSwellLeadMs": 900,
    "sirenSweepStartHz": 620, "sirenSweepEndHz": 1240, "sirenSweepSt": 12.00,
    "sirenPeriodMs": 300, "sirenYelpRateHz": 3.33, "sirenDetuneCents": 9, "sirenBpQ": 5,
    "bedSemitonesPerAnticipatedReel": 3,
    "bedLadderCapSt": 12,
    "riserStartHzByReel": [620.0, 737.3, 876.8, 1042.7, 1240.0],
    "riserLadderTotalStByReelCount": { "1": 0, "2": 3, "3": 6, "4": 9, "5": 12 }
  },

  "scatter": {
    "landIndexedBy": "cumulativeScatterCountInSpin",
    "landSoundMapSize": 5,
    "landAssetDurationsMs": [994.9, 1344.8, 1060.5, 996.1, 997.5],
    "landDecayToMinus20dbMs": [319, 316, 403, 432, 456],
    "landPeakDbfs": [-13.7, -12.6, -13.1, -13.2, -13.1],
    "reelStopDurationForComparisonMs": 243.6,
    "scatterToReelStopLengthRatio": [4.08, 5.52],
    "scatterPeakQuieterThanLandDb": [2.5, 3.6],
    "landRateLadder": [1.0, 1.0, 1.059463, 1.122462, 1.189207],
    "duckDbByScatterIndex": [-2, -4, -7, -10, -14],
    "revealDuringAnticipationMs": 1487.4,
    "counterClearedOn": "revealBookEvent"
  },

  "winLevels": {
    "levels": 10,
    "aliases": ["zero","standard","small","nice","substantial","big","superwin","mega","epic","max"],
    "presentDurationMs": [0, 600, 1000, 1500, 2000, 6000, 18000, 20000, 26000, 32000],
    "bigTierStartsAtLevel": 6,
    "bgmSwapByLevel": { "6": "bgm_winlevel_big", "7": "bgm_winlevel_superwin", "8": "bgm_winlevel_mega", "9": "bgm_winlevel_epic", "10": "bgm_winlevel_max" },
    "bgmWinLevelLengthMs": 8000,
    "uiHideAtLevel": 10,
    "stingerAssetMs": { "standard": 1250.0, "small": 1000.6, "nice": 1474.3, "substantial": 2490.3, "end": 1998.9 },
    "stingerTimeToPeakMs": { "standard": 4.0, "small": 3.0, "nice": 8.0, "substantial": 18.0, "end": 7.0 },
    "stingerPeakDbfs": { "standard": -10.2, "small": -10.7, "nice": -9.2, "substantial": -8.7, "end": -10.1 },
    "presentDurationRatioTier2ToTier10": 53.3
  },

  "rollup": {
    "coinLoopAssetMs": 17125.0,
    "coinLoopPeakDbfs": -19.4,
    "coinLoopLoops": true,
    "rateStart": 0.92,
    "rateEnd": 1.35,
    "rateTotalSt": 6.64,
    "rateEasingExponent": 0.6,
    "rateDriverField": "displayedValue/targetValue",
    "rateUpdateIntervalMs": 50,
    "discreteTickBandHz": [8, 16],
    "discreteTickFuseAboveHz": 20,
    "decimationRule": "k = ceil(counterStepRateHz / 16)",
    "budgetByTier": {
      "6": { "introMs": 800, "rollupMs": 4400, "outroMs": 800, "rateEnd": 1.35 },
      "7": { "introMs": 1000, "rollupMs": 15600, "outroMs": 1400, "rateEnd": 1.35 },
      "8": { "introMs": 1000, "rollupMs": 17400, "outroMs": 1600, "rateEnd": 1.40 },
      "9": { "introMs": 1200, "rollupMs": 22800, "outroMs": 2000, "rateEnd": 1.45 },
      "10": { "introMs": 1400, "rollupMs": 28200, "outroMs": 2400, "rateEnd": 1.50 }
    },
    "terminatorAssetMs": 1998.9
  },

  "tumble": {
    "ladderSteps": 5,
    "ladderCapAfterStep": 5,
    "referenceAssetDurationsMs": [996.2, 1134.7, 1134.8, 998.8, 989.6],
    "referenceDominantPartialHz": [1048.0, 1977.6, 2095.3, 1570.0, 1663.4],
    "referenceSemitonesVsFirst": [0.00, 10.99, 11.99, 7.00, 8.00],
    "pitchOrderedLadderSt": [0, 7, 8, 11, 12],
    "pitchOrderedAssetIndices": [1, 4, 5, 2, 3],
    "linearAlternativeStPerStep": 2,
    "linearAlternativeLadderSt": [0, 2, 4, 6, 8],
    "linearAlternativeRates": [1.0, 1.122462, 1.259921, 1.414214, 1.587401],
    "linearAlternativeDurationsMs": [996, 887, 791, 704, 627],
    "duckDbByStep": [-2, -3, -4, -5, -5]
  },

  "multiplier": {
    "landMs": 999.5,
    "incrementMs": 1607.8,
    "incrementStPerStep": 0.5,
    "incrementCapSt": 6,
    "incrementCapAfterSteps": 12,
    "combineMs": 1208.8,
    "combineStPerMerge": 1,
    "combineCapSt": 4,
    "resetMs": 584.4,
    "applyMs": 2046.6,
    "applyAttackMs": 11.0,
    "applyBigMs": 3791.7,
    "upMs": 1499.3,
    "explosionAMs": 769.3,
    "explosionCMs": 1202.3,
    "winMs": 3791.7,
    "duckApplyDb": -12,
    "duckApplyAttackMs": 40,
    "duckApplyReleaseMs": 800
  },

  "ducking": {
    "timeConstantRule": "tau = T/3 for 95% settle in T",
    "events": {
      "reelStop":        { "targetLinear": 0.89, "db": -1.0,  "attackMs": 25,  "holdMs": 60,   "releaseMs": 180 },
      "scatterLand12":   { "targetLinear": 0.79, "db": -2.0,  "attackMs": 40,  "holdMs": 300,  "releaseMs": 400 },
      "scatterLand3p":   { "targetLinear": 0.50, "db": -6.0,  "attackMs": 40,  "holdMs": 700,  "releaseMs": 600 },
      "winTier23":       { "targetLinear": 0.71, "db": -3.0,  "attackMs": 45,  "holdMs": 400,  "releaseMs": 350 },
      "winTier45":       { "targetLinear": 0.50, "db": -6.0,  "attackMs": 60,  "holdMs": 900,  "releaseMs": 500 },
      "anticipationBed": { "targetLinear": 0.35, "db": -9.1,  "attackMs": 250, "holdMs": null, "releaseMs": 500 },
      "featureTrigger":  { "targetLinear": 0.25, "db": -12.0, "attackMs": 40,  "holdMs": 1400, "releaseMs": 800 },
      "rollup":          { "targetLinear": 0.60, "db": -4.4,  "attackMs": 150, "holdMs": null, "releaseMs": 400 }
    },
    "measuredCorpusFallMs": { "p10": 25, "p25": 40, "median": 109, "p75": 504, "p90": 600 },
    "measuredCorpusRiseMs": { "p10": 8, "p25": 15, "median": 58, "p75": 389, "p90": 900 },
    "measuredCorpusDepthDb": { "p10": 14.6, "p25": 15.7, "median": 18.2, "p75": 23.7, "p90": 35.8 },
    "measuredCorpusBimodal": true
  },

  "silence": {
    "breathDepthDb": [-10, -20], "breathMs": [135, 240], "breathMedianMs": 162,
    "duckDepthDb": [-20, -30], "duckMs": [165, 430], "duckMedianMs": 195,
    "muteDepthDb": -30,
    "preRevealMuteMedianMs": 807,
    "preRevealMuteIqrMs": [515, 1439],
    "preRevealMuteP90Ms": 1510,
    "preRevealMuteMaxObservedMs": 6085,
    "muteRampOutMs": 20,
    "muteRampInMs": 100,
    "muteImplementation": "ramp master gain, keep sources running",
    "gapsPerMinuteByGame": {
      "graffiti_ways": 35.7, "punk_rocker": 19.1, "blood_and_shadow_2": 10.4,
      "motor_ways": 9.0, "the_dog_house": 7.0, "hazakura_ways": 3.9,
      "tombstone_rip_pt2": 3.8, "mental": 3.7, "true_grit_redemption": 3.7,
      "big_bass_splash": 1.7
    },
    "sampleSize": { "events": 249, "gameplaySeconds": 1624, "games": 10 }
  },

  "musicLayers": {
    "architecture": "exclusive-beds-or-parallel-stems",
    "referenceBaseBedMs": 132452.8,
    "referenceFeatureBedMs": 69120.0,
    "referenceWinBedMs": 8000,
    "referenceBedCount": 7,
    "minimumBaseBedMs": 90000,
    "crossfadeBaseToFeatureMs": 600,
    "crossfadeCurve": "equal-power",
    "bedToBigWinOutMs": 250,
    "bedToBigWinInMs": 120,
    "bigWinToBaseMs": 900,
    "stemGateInMs": 350,
    "stemGateOutMs": 500,
    "musicToggleFadeMs": 300,
    "stemSet": ["bed_pad", "bed_pulse", "bed_lead", "bed_tension", "amb_room"],
    "stemGains": {
      "idle":          { "bed_pad": 0.85, "bed_pulse": 0.00, "bed_lead": 0.55, "bed_tension": 0.00, "amb_room": 0.30 },
      "spin":          { "bed_pad": 0.85, "bed_pulse": 0.90, "bed_lead": 0.75, "bed_tension": 0.00, "amb_room": 0.30 },
      "anticipation":  { "bed_pad": 0.55, "bed_pulse": 0.90, "bed_lead": 0.00, "bed_tension": 1.00, "amb_room": 0.20 },
      "feature":       { "bed_pad": 0.70, "bed_pulse": 1.00, "bed_lead": 0.90, "bed_tension": 0.25, "amb_room": 0.30 },
      "bigwin":        { "bed_pad": 0.35, "bed_pulse": 0.60, "bed_lead": 0.00, "bed_tension": 0.00, "amb_room": 0.15 }
    }
  },

  "runtime": {
    "howlerPoolDefault": 5,
    "howlerPoolRecommended": 16,
    "howlerHtml5PoolSizeDefault": 10,
    "howlerAutoUnlockDefault": true,
    "howlerAutoSuspendDefault": true,
    "howlerAutoSuspendTimeoutSec": 30,
    "howlerAutoSuspendRecommended": false,
    "latencyHint": "interactive",
    "renderQuantumFrames": 128,
    "renderQuantumMs44k1": 2.90,
    "renderQuantumMs48k": 2.67,
    "controllableLatencyBudgetMs": [5, 9],
    "totalLatencyTargetMs": 30,
    "avSyncDetectEarlyMs": 45,
    "avSyncAcceptEarlyMs": 90,
    "avSyncDetectLateMs": -125,
    "avSyncAcceptLateMs": -185,
    "biasAudioLate": true,
    "neverScheduleFrom": ["requestAnimationFrame tick", "tween onComplete"],
    "muteConditions": ["audioContext.state !== 'running'", "document.visibilityState !== 'visible'"],
    "endListenerLeakInReference": true,
    "endListenerFix": "howl.once('end') or single dispatcher keyed by soundId",
    "sharedNoiseBufferSec": 2.0,
    "sharedNoiseBufferSamples44k1": 88200,
    "sharedNoiseBufferKbFloat32": 352.8
  },

  "variation": {
    "roundRobinVariantsPerRepeatedOneShot": 5,
    "rateRandomiseUiPct": 4,
    "rateRandomiseImpactCents": 25,
    "rateRandomiseImpactPct": 1.46
  }
}
```

---

## GAPS

- **The real reel-stop pitch-ladder convention in commercial 2021+ titles.** The open-source
  reference ships five *unpitched* round-robin variants (r = 0.956–0.968 against each other,
  shift ≈ 0 st) and plays only one of them, so it cannot confirm or refute the "+1 semitone per
  reel" folklore. My corpus onset analysis could not isolate reel stops from the music bed — the
  recurring 250 ms inter-onset intervals in Graffiti Ways are the music tempo, not reel stops.
  **Evidence that would settle it:** a capture of any 2021+ title with music toggled OFF and SFX
  ON, or an isolated per-reel recording; then a log-spectral shift analysis of the five transients
  (the exact method used in §3a, which resolves to ±0.11 st).
- **Absolute integrated LUFS of shipped slots.** All 10 corpus recordings measured −38 to −53
  LUFS integrated, which reflects the capture chain's system volume, not the game. Only LRA is
  reported. **Evidence:** a loopback capture at a known unity gain, or a WebAudio-side
  `AnalyserNode` measurement inside a running game build.
- **Provider-specific duck depths.** The §8a ladder (−1 / −2 / −3 / −6 / −9.1 / −12 dB) is
  constructed from the corpus's measured depth distribution (median 18.2 dB, p25 15.7, p90 35.8)
  plus standard game-audio practice, not from a per-event decomposition of a commercial mix.
  **Evidence:** a stem-separated or music-muted capture of a big-win sequence, measuring the bed
  level immediately before and during the stinger.
- **`DynamicsCompressorNode` parameter min/max ranges.** The spec fetch returned the interface
  headings but truncated before the attribute tables; the defaults quoted (−24 dB / 30 dB / 12 /
  0.003 s / 0.25 s) are the well-established W3C values and were carried from the sibling audit's
  citation of the same spec, not re-read in this session. **Evidence:** read
  `https://www.w3.org/TR/webaudio-1.1/#DynamicsCompressorNode` directly.
- **Typical `baseLatency` / `outputLatency` values per platform.** MDN documents both properties
  but publishes no representative numbers, and the search budget was exhausted before a
  measurement study could be found. The §9e budget therefore stops at the controllable 5–9 ms
  subtotal. **Evidence:** log `ctx.baseLatency` and `ctx.outputLatency` on the actual target device
  matrix; they are single-line reads.
- **Whether the `tumble_win_*` index order or pitch order is the intended play order.** The five
  cues land on 0 / +7 / +8 / +11 / +12 st with sub-0.01 st precision, which proves a deliberate
  pitch set, but the asset numbering (1, 2, 3, 4, 5 → 0, +11, +12, +7, +8 st) is not monotonic and
  the reference never plays 2–5. **Evidence:** any game built on this asset set that actually wires
  cascade *n* → `tumble_win_n`, or the original session's sound-designer naming notes.
- **Whether `sfx_anticipation` is meant to loop.** It is played on the `loop` channel but carries
  no loop flag in the sprite, and `createPlayer`'s `loop` option is accepted and never read — so
  it plays once for 7 680.5 ms. This is either a bug in the reference or a deliberate one-shot.
  **Evidence:** run the reference app and hold an anticipation past 7.7 s.
- **Hit-frequency-weighted cue budget.** I did not simulate how often each cue actually fires per
  1 000 spins, so the round-robin count (5) and polyphony cap (12) are not load-justified.
  **Evidence:** instrument the emitter over a 100 k-spin simulation and histogram per-cue counts
  and peak concurrency.
- **Opus/`.webm` size and quality at slot bitrates.** Recommended as first in the fallback chain
  on general grounds; not encoded or measured against the reference sheet here. **Evidence:**
  re-encode the 406 s sheet at Opus 64/80/96 kbps and compare size plus a listening test on the
  58.7 ms UI click, which is the hardest case for a low-bitrate codec.

---

## Sources

1. **StakeEngine `web-sdk`** (open source) — `packages/utils-sound/src/{createSound,createPlayer,createPlayMusic,createPlayLoop,createPlayOnce}.svelte.ts`, `types.ts`; `apps/cluster/src/{components/Sound.svelte, components/Anticipations.svelte, components/EnableSound.svelte, game/winLevelMap.ts, game/constants.ts, game/stateGame.svelte.ts, game/bookEventHandlerMap.ts, game/sound.ts}`; `apps/{cluster,ways,lines,scatter,price}` cross-checked; audio manifest `apps/cluster/static/assets/audio/sounds.json` and sprite sheet `sounds.{ogg,m4a,mp3,ac3}` (Ogg header parsed, PCM decoded and analysed) — https://github.com/StakeEngine/web-sdk
2. **audiosprite** — defaults (gap 1 s, bitrate 128, formats `ogg,m4a,mp3,ac3`) and the single-file rationale — https://github.com/tonistiigi/audiosprite · https://www.npmjs.com/package/audiosprite
3. **howler.js README** — `sprite` format, `rate` (default 1.0, range 0.5–4.0), `pool` (5), `html5PoolSize` (10), `autoUnlock` (true), `autoSuspend` (true, 30 s), `fade(from,to,duration,[id])`, Web Audio → HTML5 Audio fallback — https://github.com/goldfire/howler.js
4. Riser construction (noise + low-pass cutoff automation, 150 Hz → 10 kHz) — https://unison.audio/how-to-create-risers/ · slot-specific anticipation/near-miss audio behaviour — https://www.achisoch.com/how-game-sound-effects-build-suspense-in-seconds.html
5. **W3C Web Audio API** — render quantum = 128 frames; `latencyHint` values `balanced` / `interactive` (default, "lowest possible") / `playback`; `DynamicsCompressorNode` interface — https://www.w3.org/TR/webaudio/ · https://webaudio.github.io/web-audio-api/
6. *A new approach and guideline for loudness in video games* — G.A.N.G. −24 LUFS console / −16 LUFS portable, Sony −23 LUFS (−25…−20 window), AES TD1004.1.15-10 −18…−16 LUFS for internet, −1 dBTP ceiling — https://his.diva-portal.org/smash/get/diva2:1790653/FULLTEXT01.pdf
7. **Chrome autoplay policy** — suspended `AudioContext` on load without a gesture, `resume()` after gesture, MEI thresholds (7 s, unmuted, active tab, ≥200×140 px) — https://developer.chrome.com/blog/autoplay/
8. **Rec. ITU-R BT.1359-1**, *Relative timing of sound and vision for broadcasting* — detectability +45 ms audio-ahead / −125 ms behind; acceptability +90 ms / −185 ms — corroborated at https://www.tvtechnology.com/opinions/av-synchronization-how-bad-is-bad
9. **MDN** — `AudioContext.baseLatency`, `AudioContext.outputLatency`, `AudioContext()` `latencyHint` — https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/outputLatency · https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/baseLatency
10. **Local reference corpus** (owner-held recordings, read-only, never redistributed): `C:\Users\noski\Desktop\SLOT REF CORPUS\ways\{mental no limit part 2.mp4, punk rocker no limit.mp4, True Grit Redemption 2.mov, tombstone rip part 2.mov, graffiti ways.mov, motor ways paperclip.mp4, Hazakura Ways relax gaming.mp4, blood & shadow 2 no limit part 1.mp4}` and `…\pay lines\{big bass splash.mov, the dog house.mov}` — audio extracted with `ffmpeg 8.1` to 48 kHz mono PCM, analysed with `ebur128` and purpose-written NumPy RMS/onset/log-spectral scripts.
