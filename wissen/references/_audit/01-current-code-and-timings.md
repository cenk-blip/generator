# Audit 01 — Current code: every timing, easing, colour, z-order, and the gap list

Read-only audit of `C:\Users\noski\Desktop\SLOT 1` at the state on disk (src last modified
2026-06-26). Nothing in SLOT 1 was modified.

Confidence tags used throughout:
`[MEASURED]` read directly from the named file:line ·
`[DERIVED]` computed from measured values (arithmetic shown) ·
`[OBSERVED]` from frame-counted gameplay descriptions / published game-info data ·
`[ESTIMATE]` informed guess, never presented as fact.

**Source-of-truth warning.** `generator-export/reference/*.md` and
`generator-export/registries/*.ts` have **drifted from the code**. Six values in those
build-sheets are wrong against `src/` as it stands today (§9). Where they disagree, the
numbers in this document — taken from `src/` — win.

---

## 1. Every constant actually used, with file:line

### 1.1 `CONFIG.TIMING` — declared vs. actually consumed

| Key | Value | Declared | Consumed at | Live? |
|---|---:|---|---|---|
| `dropStagger` | 70 ms | `config.js:141` | `grid.js:653` | **yes** |
| `dropDuration` | 430 ms | `config.js:142` | `grid.js:654` | **yes** |
| `winHighlight` | 500 ms | `config.js:143` | `grid.js:275`, `grid.js:325` | **dead** — spritesheet path only, `SYMBOL_ANIM = {}` |
| `winHold` | 120 ms | `config.js:144` | `engine.js:211`, `grid.js:894` | **yes** (engine); `grid.js:894` is in the dead `highlightWins` fallback |
| `connectGap` | 70 ms | `config.js:147` | `engine.js:209` | **yes** |
| `landingDur` | 260 ms | `config.js:146` | `grid.js:214` | **dead** — sheet path only |
| `tumbleDrop` | 380 ms | `config.js:147` | `grid.js:928`, `grid.js:946` | **dead** — `applyTumble` unreachable post-ways |
| `stepPause` | 150 ms | `config.js:148` | *(nowhere)* | **DEAD** |
| `betweenSpinsFS` | 720 ms | `config.js:149` | `engine.js:270` | **yes** |
| `sweatSlow` | 1.7 | `config.js:150` | `grid.js:654` | **yes** |
| `sweatPause` | 200 ms | `config.js:151` | `grid.js:643` | **yes** |
| `scatterLoop` | 600 ms | `config.js:152` | *(nowhere)* | **DEAD** |
| `scatterTension` | 1300 ms | `config.js:153` | *(nowhere)* | **DEAD** — `grid.js:847` hardcodes `320` |
| `scatterTensionShort` | 350 ms | `config.js:154` | *(nowhere)* | **DEAD** — `grid.js:847` hardcodes `160` |

`[MEASURED]` — verified by `grep -rn` over `src/`. **5 of 14 declared timing constants are
never read.** The two that matter most (`scatterTension` 1300 / `scatterTensionShort` 350) are
silently replaced by hardcoded `320` / `160` in `grid.js:847` — a **4.06× shorter** tension
hold than the config advertises. `[DERIVED]` 1300 / 320 = 4.06.

### 1.2 Hardcoded durations not in `CONFIG` (the majority of the game's feel)

| # | What | ms | Easing | file:line |
|---|---|---:|---|---|
| 1 | Landing squash beat 1 (wide/flat) | 70 | `outQuad` | `grid.js:225-226` |
| 2 | Landing squash beat 2 (tall/thin) | 95 | `outQuad` | `grid.js:230-231` |
| 3 | Landing settle | 160 | `outBack` | `grid.js:235-236` |
| 4 | Win anticipation dip → 0.88× | 85 | `outQuad` | `grid.js:350` |
| 5 | Win pop → `pop`× (sprite) | 210 | `outBack` | `grid.js:358` |
| 6 | Win pop → `pop`× (flash) | 210 | `outBack` | `grid.js:359` |
| 7 | Win backdrop → α 0.57 | 130 | `outQuad` | `grid.js:360` |
| 8 | Win glow → α 0.50 | 150 | `outQuad` | `grid.js:361` |
| 9 | Win flash → α 0.49 | 90 | `outQuad` | `grid.js:362` |
| 10 | Shockwave ring scale → 1.95 | 330 | `outQuad` | `grid.js:363` |
| 11 | Shockwave ring α → 0 | 330 | `outQuad` | `grid.js:364` |
| 12 | Wobble +0.05 rad | 110 | `outQuad` | `grid.js:354` |
| 13 | Wobble −0.03 rad | 95 | `outQuad` | `grid.js:355` |
| 14 | Wobble → 0 rad | 80 | `outQuad` | `grid.js:356` |
| 15 | Win settle → 1.08× | 120 | `outQuad` | `grid.js:372` |
| 16 | Win settle flash → 0 | 150 | `outQuad` | `grid.js:373` |
| 17 | Win settle glow → 0.29 | 120 | `outQuad` | `grid.js:374` |
| 18 | Win settle backdrop → 0.43 | 120 | `outQuad` | `grid.js:375` |
| 19 | `resetWin` scale → base | **240** | **`inOutQuad`** | `grid.js:399` |
| 20 | `resetWin` glow → 0 | 240 | `inOutQuad` | `grid.js:400` |
| 21 | `resetWin` backdrop → 0 | 240 | `inOutQuad` | `grid.js:401` |
| 22 | `resetWin` flash → 0 | 160 | `outQuad` | `grid.js:402` |
| 23 | `scatterBurst` tail (scale/glow/backdrop) | 220 | `outQuad` | `grid.js:385-387` |
| 24 | Glow pulse up leg (1.12×, α 0.85/0.50) | 340 | `outQuad` | `grid.js:417-419` |
| 25 | Glow pulse down leg (1.00×, α 0.34/0.25) | 340 | `outQuad` | `grid.js:423-425` |
| 26 | Glow pulse stop | 200 | `outQuad` | `grid.js:434-436` |
| 27 | Orbit track fade-in → α 0.6 | 300 | `outQuad` | `grid.js:460` |
| 28 | Orbit rotation, one full 2π turn | **820** | **linear `(t)=>t`** | `grid.js:465` |
| 29 | Orbit fade-out | 220 | `outQuad` | `grid.js:472` |
| 30 | `fadeOut` pop → 1.32× (dead) | 90 | `outQuad` | `grid.js:483` |
| 31 | `fadeOut` implode → 0.14× / +0.6 rad (dead) | 165 | `inQuad` | `grid.js:486-488` |
| 32 | Police alternation interval | **230** | `setInterval` step | `grid.js:709` |
| 33 | Police fade-out | 260 | default `outQuad` | `grid.js:715-716` |
| 34 | Column highlight set/change | 200 | `outQuad` | `grid.js:755-757` |
| 35 | Active column glow pulse leg | 300 | `outQuad` | `grid.js:767-768` |
| 36 | Column frame fade-out | 220 | default `outQuad` | `grid.js:774` |
| 37 | Column dim/glow fade-out | 240 | default `outQuad` | `grid.js:775-776` |
| 38 | Sweat end "moment of truth" hold | 240 | `LF.delay` | `grid.js:649` |
| 39 | `scatterTension` hold, ≥3 scatters | **320** | `LF.delay` | `grid.js:847` |
| 40 | `scatterTension` hold, exactly 2 | **160** | `LF.delay` | `grid.js:847` |
| 41 | FS spin-out: rot → 2.5 turns / scale → 0.02 / α → 0 | 600 | `inQuad` | `grid.js:798-800` |
| 42 | FS spin-in rot → 0 (**never runs**) | 520 | `outCubic` | `grid.js:811` |
| 43 | FS spin-in scale → 1 (**never runs**) | 520 | `outBack` | `grid.js:812` |
| 44 | FS spin-in α → 1 (**never runs**) | 360 | `outQuad` | `grid.js:813` |
| 45 | Pre-FS-transition beat | 300 | `LF.delay` | `engine.js:109`, `engine.js:154` |
| 46 | FS loop warm-up before spin 1 | 800 | `LF.delay` | `engine.js:237` |
| 47 | Retrigger hold after burst | 700 | `LF.delay` | `engine.js:268` |
| 48 | Autoplay inter-spin gap | 250 | `LF.delay` | `engine.js:174` |
| 49 | Win celebration α → 1 | 200 | `outQuad` | `ui.js:1007` |
| 50 | Win celebration scale 0.7 → 1 | 280 | `outBack` | `ui.js:1008` |
| 51 | Win celebration count-up total | `1100 + level×350` | `outQuad` on progress | `ui.js:1011-1016` |
| 52 | Win celebration hold | 750 | `LF.delay` | `ui.js:1018` |
| 53 | Win celebration fade-out | 280 | `inQuad` | `ui.js:1019` |
| 54 | `flashMultiplier` α in (**never called**) | 130 | `outQuad` | `ui.js:1076` |
| 55 | `flashMultiplier` scale 0.4 → 1.18 (**never called**) | 180 | `outBack` | `ui.js:1077` |
| 56 | `flashMultiplier` hold / fly / bump (**never called**) | 150 / 240 / 170 | `inQuad` / `outBack` | `ui.js:1079-1090` |
| 57 | `multiplyWin` amount α in | 150 | `outQuad` | `ui.js:1107` |
| 58 | `multiplyWin` amount scale 0.8 → 1 | 200 | `outBack` | `ui.js:1108` |
| 59 | `multiplyWin` hold before token | 160 | `LF.delay` | `ui.js:1110` |
| 60 | `multiplyWin` token travel (pos + scale → 1.4) | 320 | `inQuad` | `ui.js:1114-1115` |
| 61 | `multiplyWin` impact pop 1.32 → 1 | 240 | `outBack` | `ui.js:1121` |
| 62 | `multiplyWin` count-up | 22 × 14 = 308 | **linear** | `ui.js:1122-1126` |
| 63 | `multiplyWin` hold | 420 | `LF.delay` | `ui.js:1128` |
| 64 | `multiplyWin` fade-out | 200 | `inQuad` | `ui.js:1129` |
| 65 | Toast pop 0.8 → 1 | 200 | `outBack` | `ui.js:1139` |
| 66 | Toast hold / fade | 900 / 400 | `LF.delay` / default | `ui.js:1140` |
| 67 | FS end screen auto-close | 3500 | `LF.delay` | `ui.js:1381` |
| 68 | Intro loading bar fill | 1600 | `outQuad` | `intro.js:74` |
| 69 | Intro click-hint pulse leg | 600 | `outQuad` | `intro.js:130-131` |
| 70 | Intro fade-out | 350 | `inQuad` | `intro.js:142` |

`[MEASURED]`. **70 hardcoded durations vs. 9 live config constants.** The game's feel is not
config-driven; it is scattered across two files as literals.

### 1.3 Easing catalogue — the complete set

| Name | Formula | file:line | Where used |
|---|---|---|---|
| `outQuad` | `1 − (1−t)²` | `core.js:16` | default for `tween.to`; 41 of 70 call sites |
| `outCubic` | `1 − (1−t)³` | `core.js:17` | 1 site (`grid.js:811`, dead) |
| `inQuad` | `t²` | `core.js:18` | 8 sites |
| `inOutQuad` | `t<0.5 ? 2t² : 1 − (−2t+2)²/2` | `core.js:20` | 3 sites (`resetWin` only) |
| `outBack` | `c1 = 1.70158, c3 = 2.70158; 1 + c3(t−1)³ + c1(t−1)²` | `core.js:22-25` | 9 sites |
| linear | `(t) => t` | inline | frame drivers (`grid.js:196`, `:262`), orbit rotation (`grid.js:465`) |

`[MEASURED]`. **There are exactly 5 named easings and 1 inline linear.** No cubic-bezier, no
elastic, no bounce, no spring, no `inBack` (anticipation), no `outElastic`, no per-call
overshoot parameter. `outBack` overshoot is locked to the CSS-spec `1.70158`.

**`outBack` overshoot, exactly:** `[DERIVED]`
- peak at `t = 1 − 2c1/(3c3) = 1 − 3.40316/8.10474 = 0.58011`
- peak value `f(0.58011) = 1.10000` → **+10.00 % overshoot**
- first crossing of the target at `t = 1 − c1/c3 = 0.37015`

### 1.4 Scale factors

| Thing | Factor | file:line |
|---|---:|---|
| Base scale, royal | 0.82 × cell | `config.js:171` |
| Base scale, mid / high / wild | 1.00 × cell | `config.js:171` |
| Base scale, scatter | **1.34 × cell** (hardcoded, not in `SYMBOL_SCALE`) | `grid.js:155` |
| Win pop, scatter | 1.32 × base | `grid.js:337` |
| Win pop, wild | 1.29 × base | `grid.js:337` |
| Win pop, high | 1.28 × base | `grid.js:337` |
| Win pop, mid | 1.24 × base | `grid.js:337` |
| Win pop, royal | 1.18 × base | `grid.js:337` |
| Win anticipation dip | 0.88 × base | `grid.js:350` |
| Win settle | 1.08 × base | `grid.js:372` |
| Landing squash X / Y | 1.18 / 0.82 | `grid.js:225` |
| Landing counter-stretch X / Y | 0.92 / 1.10 | `grid.js:230` |
| Landing y-dip / rebound | +0.05 / −0.015 × symbol size | `grid.js:226`, `:231` |
| Glow pulse peak | 1.12 × base | `grid.js:417` |
| Backdrop sprite | 1.55 × cell | `grid.js:94` |
| Glow sprite | 1.75 × cell | `grid.js:103` |
| Ring start → end | 0.85 × cell → ×1.95 scale | `grid.js:346`, `:363` |
| Orbit radius `R` | 0.48 × cell = 41.28 px | `grid.js:443` |
| Orbit comet 1 / 2 | 0.44 / 0.28 × cell = 37.84 / 24.08 px | `grid.js:449-450` |
| Orbit track | 1.10 × cell = 94.6 px | `grid.js:446` |
| Column glow strip | 1.60 × cell wide, 1.05 × gridH tall | `grid.js:734` |
| Police glow | 0.95 × gridW, 1.50 × gridH | `grid.js:697-698` |
| FS spin-out end scale | 0.02 | `grid.js:799` |
| FS spin-in start scale (dead) | 0.05 | `grid.js:809` |
| Win-celebration intro scale | 0.7 → 1.0 | `ui.js:1004`, `:1008` |
| Multiplier token impact scale | 1.0 → 1.4 | `ui.js:1115` |
| Button hover / press scale | 1.05 / 0.95 | `ui.js:37-40` |
| Turbo speed multipliers | 1.0 / 0.55 / 0.30 | `ui.js:1158` |

`[MEASURED]`

### 1.5 Colour inventory (complete)

**Procedural gradient textures — `grid.js:10-72`, `:676-689`** `[MEASURED]`

| Texture | Size px | Stops (offset → rgba) | Blend |
|---|---:|---|---|
| `glowTex` | 256 | 0 → `255,208,112,0.92` · 0.40 → `255,168,66,0.46` · 0.75 → `238,134,44,0.14` · 1 → `238,134,44,0` | ADD |
| `ringTex` | 256 | inner r `0.30s`, outer `0.50s`; 0 → `255,240,200,0` · 0.55 → `255,236,186,0.95` · 1 → `255,236,186,0` | ADD |
| `cometTex` | 128 | 0 → `255,255,255,1` · 0.22 → `255,236,170,0.95` · 0.50 → `255,190,90,0.45` · 1 → `255,170,60,0` | ADD |
| `trackTex` | 256 | inner r `0.40s`; 0 → `255,224,150,0` · 0.62 → `255,220,140,0.55` · 1 → `255,220,140,0` | ADD |
| `backdropTex` | 256 | 0 → `6,5,10,0.92` · 0.55 → `6,5,10,0.62` · 1 → `6,5,10,0` | normal |
| police red | 256 | 0 → `255,48,48,0.95` · 0.50 → `…,0.32` · 1 → `…,0` | ADD |
| police blue | 256 | 0 → `64,118,255,0.95` · 0.50 → `…,0.32` · 1 → `…,0` | ADD |

**Flat colours** `[MEASURED]`

| Token | Hex | file:line | Use |
|---|---|---|---|
| flash tint | `0xfff0cf` | `grid.js:341` | additive symbol flash on win |
| sweat column dim | `0x070710` | `grid.js:730` | strip under pending reel |
| sweat frame outer | `0xffd633` @ 4.5 px | `grid.js:738` | gold pending-reel frame |
| sweat frame inner | `0xffffff` @ 1.5 px α 0.7 | `grid.js:740` | inner hairline |
| `COL.wood` / `woodDark` | `0x6b3f1d` / `0x4a2a12` | `ui.js:12-13` | reel frame |
| `COL.panel` / `cellLine` | `0xd7dce1` / `0xb4bbc3` | `ui.js:15-16` | board + grid lines (2 px, α 0.8) |
| `HUD.panelTop/Bot` | `#111111` / `#1E1E1E`, r 24 | `ui.js:61` | HUD panel gradient |
| `HUD.green` / `greenLo` | `0x3ec46d` / `0x2ea35a` | `ui.js:64` | primary buttons |
| `DK.top/bot` | `#171719` / `#0b0b0c`, r 26 | `ui.js:198` | settings overlays |
| tier SUPERB | `0x9ccc4a` | `ui.js:991` | ≥ 15× |
| tier SENSATIONAL | `0xffd54f` | `ui.js:990` | ≥ 75× |
| tier EPIC WIN | `0xff5da2` | `ui.js:989` | ≥ 120× |
| win pill body / outline | `0xe5208c` / `0xffffff` α 0.9 @ 4 px | `ui.js:998-999` | celebration pill |
| win amount stroke | `0x14391a` @ 6 px | `ui.js:980` | |
| FS HUD bg | `0x0a0f14` α 0.62, r 14 | `ui.js:876` | FS counter box 136×92 @ (1040,152) |
| FS count text | `0xffe27a`, 30 px | `ui.js:889` | |
| Mult box bg / border | `0x0a0f14` α 0.78 / `0xffd54f` α 0.9 @ 2 px | `ui.js:901-902` | 124×54 @ (600,70) |
| Mult text | `0xffd54f`, 26 px | `ui.js:909` | |
| `multPopGlow` / `multPopText` | `0xff5da2` α 0.35 / `0xffd54f` stroke `0x3a1020` @ 9 px | `ui.js:919`, `:924` | dead path |
| `multToken` | `0xffd54f` stroke `0x2a0f1a` @ 7 px, 56 px | `ui.js:936-937` | |
| `spinWinText` | `0xffffff` stroke `0x14391a` @ 6 px, 52 px | `ui.js:930-931` | |
| `winBanner` (**dead**) | `0xffe27a` stroke `0x402a00` @ 5 px | `ui.js:944-945` | never made visible |
| toast | `0xffffff` stroke `0x000000` @ 5 px, 28 px | `ui.js:954-955` | |
| FS intro title / START | `0xffd54f` stroke `0x2a0f1a` @ 8 px / `0x2e9e4a` | `ui.js:1399`, `:1415` | |
| FS end title | `0xffe27a`, 30 px | `ui.js:1367` | |
| buy accents 3SC / 4SC / boost | `0xff7a2f` / `0xffc02e` / `0xe5208c` | `ui.js:1295-1297` | |
| BONUS BUY button / label | `0x2c2c2c` / `0xffaf68` | `ui.js:761`, `:766` | |
| boost badge | `0xe5208c`, 56×14 r 7 | `ui.js:736` | |
| overlay dim | `0x05070a` α **0.72** | `ui.js:1163` | menus |
| FS intro dim | `0x000000` α **0.80** | `ui.js:1393` | |
| FS end dim | `0x000000` α **0.65** | `ui.js:1362` | |
| confirm dim | `0x000000` α **0.55** | `ui.js:1341` | |
| intro bg / ellipse | `0x0a0d12` / `0x14304a` α 0.35 | `intro.js:24-25` | |
| intro bar track / fill | `0x1d2530` / `0xf4c430` | `intro.js:48`, `:65` | |
| intro card accents | `0x2bb3c0` / `0xff7a2f` / `0xf4c430` | `intro.js:97-99` | |
| page background | `#0a0d10` body, `#0d1016` `#bg` + `assets/background.jpg` cover | `styles.css:13`, `:41` | |

Four different dim alphas (0.55 / 0.65 / 0.72 / 0.80) across four overlays — no shared token.
`[MEASURED]`

### 1.6 Z-order, exhaustively

| Layer | Container | Index / zIndex | file:line |
|---|---|---:|---|
| root | `app.stage` → `ui.root` | 0 | `ui.js:302` |
| root | `app.stage` → `intro.layer` | 1 (destroyed after intro) | `intro.js:17` |
| ui.root | frame (scrim → wood → grid lines) | 0 | `ui.js:330` |
| ui.root | **grid** | **1** | `main.js:30` `addChildAt(grid,1)` |
| ui.root | bottomBar | 2 | `ui.js:681` |
| ui.root | overlay (all menus, FS intro, FS end) | 3 | `ui.js:867` |
| ui.root | fsLayer (FS counter + mult box) | 4 | `ui.js:871` |
| ui.root | multPop | 5 | `ui.js:917` |
| ui.root | spinWinText | 6 | `ui.js:934` |
| ui.root | multToken | 7 | `ui.js:940` |
| ui.root | winBanner (dead) | 8 | `ui.js:950` |
| ui.root | toast | 9 | `ui.js:960` |
| ui.root | winLayer (celebration) | 10 (topmost) | `ui.js:966` |
| grid | mask graphic | zIndex −10 | `grid.js:520` |
| grid | symbols | zIndex 0 | `grid.js:552` |
| grid | scatter symbols | zIndex 5 | `grid.js:552` |
| grid | sweat column highlight | zIndex 6 | `grid.js:727` |
| grid | police lights | zIndex 8 | `grid.js:695` |
| cell | shockwave ring | **`addChildAt(ring, 0)` = behind backdrop** | `grid.js:347` |
| cell | backdrop | 0 → 1 during win | `grid.js:96` |
| cell | glow (ADD) | 1 → 2 | `grid.js:105` |
| cell | sprite | 2 → 3 | `grid.js:114` |
| cell | flash (ADD) | 3 → 4 | `grid.js:122` |
| cell | anim overlay | 4 → 5 | `grid.js:131` |
| cell | fallback label | 5 → 6 | `grid.js:142` |
| cell | scatter orbit | appended last (top) | `grid.js:453` |

`[MEASURED]`. **Bug:** the shockwave ring is inserted at index **0**, i.e. *behind* the dark
`backdrop` sprite, while the code comment at `grid.js:343` says "vor das Glow legen" (in front
of the glow). The backdrop ramps to α 0.57 in 130 ms while the ring expands over 330 ms, so
for 200 ms of its life the ring is being darkened by a 57 %-opaque near-black radial. `[DERIVED]`

**Bug:** `overlay` (index 3) sits *below* `toast` (9) and `winLayer` (10). Anything visible in
those layers draws on top of the FS-intro / FS-end / buy-menu dim. `[DERIVED]`

---

## 2. Base spin lifecycle — ordered timeline, cumulative ms (speed = 1)

Reference path: no scatters, `N` winning connections. All numbers `[DERIVED]` from §1.

### 2.1 Reel drop, no anticipation

`engine.spin()` `engine.js:126` → `grid.spawnAll()` `grid.js:573` → `_animateDrop(true)` `grid.js:607`

With < 2 scatters in the leading reels, `antStart = COLS = 5` (`grid.js:612-613`) so all five
columns are dropped by the *fast* branch in one `Promise.all`.

| t (ms) | Event | Source |
|---:|---|---|
| 0 | `busy=true`, `setSpinning(true)`, `setWin(0)`, balance debit | `engine.js:134-141` |
| 0 | `sound.spin()` — noise 500→2600 Hz 280 ms + sine 180→420 Hz 220 ms | `sound.js:187` |
| 0 | col 0 begins (`staggerIdx = 0`) | `grid.js:653` |
| 0 / 30 / 60 / 90 / 120 | col 0 rows 4,3,2,1,0 start their 430 ms fall | `grid.js:661` |
| 70 / 140 / 210 / 280 | cols 1 / 2 / 3 / 4 begin | `grid.js:653` |
| **159** | col 0 row 4 first reaches its target (`outBack` zero-crossing `t=0.370`) | `[DERIVED]` |
| **249** | col 0 row 4 at **peak overshoot: 52.4 px = 0.61 cell below target** | `[DERIVED]` |
| 344 | `sound.drop(0)` fires at `dur × 0.8` — 165 Hz body | `grid.js:671` |
| 430 | col 0 row 4 settles; `playLanding()` → `_squashLand` 325 ms | `grid.js:666` |
| 550 | col 0 fully landed (row 0 = 120 + 430) | `[DERIVED]` |
| 624 | `sound.drop(4)` — 133 Hz | `[DERIVED]` |
| **830** | **all reels landed** (280 + 120 + 430) | `[DERIVED]` |
| 830 | `Promise.all(normals)` resolves; empty `rest` branch returns | `grid.js:618-626` |
| 830 | `scatterTension()` returns immediately (`sc < 2`) | `grid.js:845` |
| 1155 | last squash finishes (fire-and-forget, overlaps win presentation) | `[DERIVED]` |

**Full drop = 830 ms**, not the 710 ms quoted in the Golden Timing Table — the table omits the
4 × 30 ms intra-column row stagger. `[DERIVED]`

### 2.2 Win presentation chain (`_resolveBoard`, `engine.js:193`)

Per connection, `popWins` awaits `Promise.all` of `playWin()` across that symbol group; each
`playWin` falls through to `_juiceWin` because `SYMBOL_ANIM = {}` (`config.js:70`).

| Step | ms | Cumulative in one connection |
|---|---:|---:|
| dip → 0.88× (`outQuad`) | 85 | 85 |
| pop phase — awaited length = longest tween = **ring 330 ms** | 330 | 415 |
| settle → 1.08× | 120 | **535** |

Then, per `engine.js:200-212`:

| Phase | ms |
|---|---:|
| connection *i* pop | 535 |
| `connectGap` between connections (i < N) | 70 |
| `winHold` after the last connection | 120 |
| `clearWins` → `resetWin` (240 ms `inOutQuad`) | 240 |

**Chain formula:** `T(N) = 535N + 70(N−1) + 120 + 240 = 605N + 290` ms `[DERIVED]`

| N connections | Presentation ms | Whole spin (830 + T) |
|---:|---:|---:|
| 0 | 0 | **830** |
| 1 | 895 | 1 725 |
| 2 | 1 500 | 2 330 |
| 3 | 2 105 | 2 935 |
| 4 | 2 710 | 3 540 |
| 7 (all paying symbols) | 4 525 | 5 355 |

Per-connection audio: `sound.connect(step)` — `f = 1500 + min(step,12) × 110` Hz →
1610 / 1720 / 1830 / 1940 … 2820 Hz, 4 tones over 110 ms. `sound.js:204-212` `[MEASURED]`

Per-connection counter: `ui.setWin(_runningX × stake)` — an **instant text assignment**, no
tween, no tick audio. `engine.js:206` → `ui.js:1027-1032` `[MEASURED]`

### 2.3 Win celebration (`ui.showWinCelebration`, gated at `totalX ≥ 15`, `engine.js:187`)

| Tier | Threshold ×bet | level | count-up ms | Total on-screen ms |
|---|---:|---:|---:|---:|
| SUPERB | 15 | 2 | 1 800 | **3 110** |
| SENSATIONAL | 75 | 3 | 2 150 | **3 460** |
| EPIC WIN | 120 | 4 | 2 500 | **3 810** |

`Total = max(200 α, 280 scale) + (1100 + 350·level) + 750 hold + 280 fade` `[DERIVED]`

Count-up is `48` discrete `await LF.delay(dur/48)` steps with `p = outQuad(i/48)`
(`ui.js:1011-1016`). At `i = 1`, `p = 0.0413` → **the counter jumps to 4.1 % of the total on the
first tick and decelerates from there.** `[DERIVED]` Real-timer overhead: 48 × `setTimeout`
with a ≥ 4 ms clamp and ~1–4 ms scheduling jitter puts the measured count-up at roughly
1 850–1 990 ms for the 1 800 ms nominal. `[ESTIMATE]`

### 2.4 Turbo

`LF.speed` ∈ {1, 0.55, 0.30} (`ui.js:1158`) multiplies **both** `LF.delay` (`core.js:31`) and
every `tween.to` duration (`core.js:41`). Turbo therefore *compresses* rather than skips.

| Path | ×1.0 | ×0.55 | ×0.30 |
|---|---:|---:|---:|
| Full drop | 830 | 457 | 249 |
| 2-connection win | 2 330 | 1 282 | 699 |
| EPIC celebration | 3 810 | 2 096 | 1 143 |

`[DERIVED]`. Turbo is reachable **only** through the Autoplay overlay's three rocker switches
(`ui.js:1220-1225`) — there is no turbo control on the main control bar, and clicking the spin
button during a spin is a hard no-op (`ui.js:752`: `if (!this._spinning) this.onSpin()`).
**No slam-stop exists.** `[MEASURED]`

---

## 3. Win-presentation chain, per step

| # | Step | ms | Easing | Audio at this step |
|---|---|---:|---|---|
| 1 | `_runningX += ln.x` | 0 | — | — |
| 2 | `sound.connect(step)` | 110 (tail) | — | 4 tones @ `1500+110s` Hz, gains 0.08 / 0.075 / 0.04 + 35 ms noise 4200→2200 Hz |
| 3 | `setWin()` HUD text | 0 | — | **none** |
| 4 | dip → 0.88× | 85 | `outQuad` | none |
| 5 | pop → 1.18–1.32× | 210 | `outBack` | none |
| 5a | backdrop α → 0.57 | 130 | `outQuad` | none |
| 5b | glow α → 0.50 | 150 | `outQuad` | none |
| 5c | flash α → 0.49 | 90 | `outQuad` | none |
| 5d | ring 0.85 cell → ×1.95, α 0.66 → 0 | 330 | `outQuad` | none |
| 5e | wobble +0.05 / −0.03 / 0 rad | 110/95/80 | `outQuad` | none |
| 6 | settle → 1.08× / flash 0 / glow 0.29 / backdrop 0.43 | 120–150 | `outQuad` | none |
| 7 | `connectGap` (between steps only) | 70 | — | none |
| 8 | `winHold` (after last step) | 120 | — | none |
| 9 | `resetWin` scale/glow/backdrop | 240 | `inOutQuad` | **none** |
| 9a | `resetWin` flash | 160 | `outQuad` | none |

`[MEASURED]` from `engine.js:193-221` + `grid.js:333-405`. **Exactly one sound event exists in
the entire win chain** — `connect(step)`. Nothing plays on the pop, on the ring, on the hold,
or on the clear.

Order of connections = the order of `C.SYMBOLS` (`config.js:81-95`), which is authored
value-ascending, because `waysEval` iterates that array (`math.js:83`). There is **no explicit
sort** — reordering the symbol table silently reorders the reveal. `[MEASURED]`

---

## 4. Anticipation / sweat — exact trigger and timeline

### 4.1 Trigger condition (`grid.js:608-613`)

```
cum = 0; antStart = COLS
for c in 0..COLS-1:
    if cum >= 2: antStart = c; break
    cum += (number of scatters in column c)
```

`[MEASURED]`. This is **purely positional and purely retrospective**:

| Scatter positions (reels) | `antStart` | Reels sweated | Sweat fires? |
|---|---:|---:|---|
| 0, 1 | 2 | 2,3,4 | yes — 3 reels |
| 0, 0 (both in reel 0) | 1 | 1,2,3,4 | yes — 4 reels |
| 0, 2 | 3 | 3,4 | yes — 2 reels |
| 1, 3 | 4 | 4 | yes — 1 reel |
| 0, 4 | 5 | — | **no** |
| 2, 4 | 5 | — | **no** |
| 3, 4 | 5 | — | **no** |
| 1 scatter anywhere | 5 | — | **no** |

`[DERIVED]`. There is **no forward-looking check** — the code never asks "can a scatter still
land on a remaining reel?". The comment at `grid.js:722` claims the highlight marks reels where
"the next scatter could fall", but `_setSweatColumns(remaining.slice(i), c)` marks **every**
remaining reel unconditionally.

### 4.2 Sweat timeline, `antStart = 2` (the common 2-scatter case)

| t (ms) | Event | Source |
|---:|---|---|
| 0 | col 0 begins | `grid.js:617` |
| 70 | col 1 begins | |
| **620** | phase-1 `Promise.all` resolves (70 + 120 + 430) | `[DERIVED]` |
| 620 | `_orbitScatters()` → orbit on every landed scatter; track fades in over 300 ms; glow pulse starts (340 ms legs) | `grid.js:629`, `:460-461` |
| 620 | `startSweat()` → fetch `assets/audio/sweat_loop.ogg` (153 KB, present) at gain 0.5; procedural fallback = 220→300 Hz saw + 600→1400 Hz noise every **480 ms** | `sound.js:104-124` |
| 620 | `_startPolice()` → red/blue swap every **230 ms**, α 0.6 ↔ 0.12 | `grid.js:705-709` |
| 620 | reel 2 marked active (dim 0.2 / glow 0.85 / frame 1.0, 200 ms); reels 3,4 marked pending (0.42 / 0.4 / 0.6) | `grid.js:755-757` |
| 620 | `sound.tension(0)` → 280 Hz saw, 340 ms, slide → 350 Hz | `sound.js:236` |
| 620 | reel 2 slow drop begins: `dur = 430 × 1.7 = 731 ms`, `rowGap = 70 ms` | `grid.js:654-655` |
| 1 205 | `sound.drop(2)` at `731 × 0.8` — **the same 149 Hz thud as a normal reel** | `grid.js:671` |
| **1 631** | reel 2 fully landed (280 + 731) | `[DERIVED]` |
| 1 631 | `scatterReveal()` **only if a new scatter appeared** (1320 + 1980 Hz + 5000→2500 Hz noise) | `grid.js:642` |
| 1 631 | `sweatPause` 200 ms | `grid.js:643` |
| 1 831 | reel 3 cycle begins — `tension(1)` = 335 Hz | |
| 3 042 | reel 4 cycle begins — `tension(2)` = 390 Hz | |
| **4 253** | last reel landed + pause | `[DERIVED]` |
| 4 253 | `_clearSweatColumns()`, `_stopPolice()` (260 ms fade), `stopSweat()` | `grid.js:646-648` |
| 4 253 | `LF.delay(240)` "moment of truth" | `grid.js:649` |
| **4 493** | `_animateDrop` returns | `[DERIVED]` |
| 4 493 | `scatterTension()` → `delay(320)` if ≥ 3 scatters, `delay(160)` if exactly 2 | `grid.js:847` |
| **4 813** | board resolution begins (3-scatter trigger) | `[DERIVED]` |

**Per-sweat-reel cost = 280 (row stagger) + 731 (fall) + 200 (pause) = 1 211 ms** `[DERIVED]`

| `antStart` | Sweated reels | Sweat block ms | Wall clock to resolution (3 SC) |
|---:|---:|---:|---:|
| 1 | 4 | 4 844 + 240 | **5 954** |
| 2 | 3 | 3 633 + 240 | **4 813** |
| 3 | 2 | 2 422 + 240 | 3 402 |
| 4 | 1 | 1 211 + 240 | 2 261 |

`[DERIVED]`. Worst case is **~6.0 seconds** of anticipation.

### 4.3 Anticipation audio — what is and is not differentiated

| Event | Cue | Distinct from base game? |
|---|---|---|
| Sweat begins | `sweat_loop.ogg` @ gain 0.5, or 480 ms procedural pulse | yes |
| Per reel, before drop | `tension(i)`: 280 / 335 / 390 / 445 Hz saw, 340 ms | yes (rising) |
| Anticipated reel **lands** | `drop(col)` — **identical to a normal reel stop** | **no** |
| Scatter #1 / #2 landing | *(nothing — only the generic thud)* | **no** |
| Scatter #3+ landing | `scatterReveal()` 1320 + 1980 Hz | yes |
| Sweat ends without trigger | `stopSweat()` — hard stop, no resolve cue | **no** |
| Music | unchanged, no duck, no layer swap | **no** |

`[MEASURED]` `sound.js:104-259`, `grid.js:630-648`.

### 4.4 Anticipation on anything other than scatter

**None.** `grep` over `src/` finds one anticipation trigger: `cum >= 2` scatters
(`grid.js:613`). There is no tease for a 4-of-5 way, no wild tease, no multiplier tease, no
retrigger tease inside free spins, no near-miss weighting. Board fill is an independent
weighted pick per cell (`grid.js:579`, `math.js:100-112`) — every cell is i.i.d., so the game
cannot produce a designed near-miss even by accident beyond what chance provides. `[MEASURED]`

---

## 5. Free-spins loop timing

`engine._runFreeSpins`, `engine.js:228-277`.

### 5.1 Entry chain

| Step | ms | Source |
|---|---:|---|
| `scatterWinBurst()` → `stopAllOrbits` (220 fade) + `sound.scatterWin` (5 notes @ 85 ms, 660 ms span) + `Promise.all(scatterBurst)` = `_juiceWin` 535 + tail 220 | **755** | `grid.js:851-859` |
| `LF.delay(300)` | 300 | `engine.js:154` |
| `playFSTransition()` — `whoosh` + rot 2.5 turns / scale → 0.02 / α → 0 | **600** | `grid.js:797-801` |
| `showFreeSpinsIntro(award)` | **∞ — blocks on a START click** | `ui.js:1386-1425` |
| `restoreFromTransition()` — called with **no argument**, so `animate` is falsy | **0** (instant snap) | `engine.js:157`, `grid.js:805-819` |
| `showFreeSpins(total)` + `setFSMultiplier(2)` | 0 | `engine.js:235-236` |
| `LF.delay(800)` | 800 | `engine.js:237` |

Pre-intro total = **1 655 ms**, then an indefinite wait, then 800 ms. `[DERIVED]`

The 520 ms `outCubic` / `outBack` spin-in at `grid.js:810-814` is **unreachable** — both call
sites omit the `animate` argument. `[MEASURED]`

`showFreeSpins` writes `"x1"` (`ui.js:1054`), then `engine.js:236` immediately writes `"x2"` —
a single-frame `x1` flash. `[DERIVED]`

### 5.2 Per-free-spin cost

| Component | ms |
|---|---:|
| `spawnAll()` (no sweat) | 830 |
| `_resolveBoard()` with N connections | `605N + 290` (0 if N = 0) |
| `multiplyWin()` when `spinBaseX > 0 && m > 1` | **1 608** |
| `setFSMultiplier(m)` after the spin | **0** — instant text swap |
| retrigger branch: `flashMessage` + `scatterWinBurst` 755 + `delay(700)` | 1 455 |
| `betweenSpinsFS` | 720 |

`[DERIVED]` from `engine.js:239-271` and §1.2.

| Spin outcome | ms |
|---|---:|
| dead spin | **1 550** |
| 1 connection + multiply | **4 053** |
| 2 connections + multiply | **4 658** |
| 1 connection + multiply + retrigger | **5 508** |

At the stated 80 % hit rate `[MEASURED]` `config.js:174`, a 10-spin feature runs
`8 × 4 053 + 2 × 1 550 = 35 524 ms` ≈ **35.5 s**, plus 1 655 ms entry, 800 ms warm-up, and up
to 3 500 ms outro → **≈ 41.5 s for a 10-spin feature at speed 1.** `[DERIVED]`

### 5.3 `multiplyWin` breakdown (`ui.js:1095-1131`)

| Beat | ms | Easing |
|---|---:|---|
| amount α → 1 / scale 0.8 → 1 | 200 | `outQuad` / `outBack` |
| hold | 160 | — |
| `×m` token travels badge → centre, scale → 1.4 | 320 | `inQuad` |
| impact pop 1.32 → 1 (non-blocking) + count-up 22 × 14 ms | 308 | `outBack` / **linear** |
| hold | 420 | — |
| fade out | 200 | `inQuad` |
| **total** | **1 608** | |

`[DERIVED]`. The token travel uses `inQuad` — it *accelerates into* the target, which is
correct — but the impact has **no shake, no flash, no ring, no particle, and the only sound is
`win(2)`**, the same generic 5-note arpeggio used for a 15× base win. `[MEASURED]` `ui.js:1118`.

### 5.4 Multiplier model

`start 2, perSpin +3, max 5000` (`config.js:113`), incremented on **every** free spin whether
it won or not (`engine.js:258`). Over a 10-spin feature: 2, 5, 8, 11, 14, 17, 20, 23, 26, 29 —
sum 155, mean **15.5×**. Growth is strictly linear. `[DERIVED]`

### 5.5 Exit chain

| Step | ms |
|---|---:|
| `showFreeSpinsEnd(fsWin)` — dim 0.65, title, total; resolves on tap **or** `delay(3500)` | ≤ 3 500 |
| `hideFreeSpins()` — `fsLayer.visible = false` | 0, **no transition** |
| `_settleWin()` → `showWinCelebration` if `totalX ≥ 15` | 3 110 – 3 810 |

`[MEASURED]` `engine.js:274-276`, `ui.js:1355-1383`, `engine.js:180-188`. Because
`_settleWin` runs *after* `_runFreeSpins`, the player sees the feature total **twice**: once on
the FS end screen, then again counting up in the celebration banner. `[DERIVED]`

### 5.6 Bonus-buy pre-roll

`engine.buyFeature`, `engine.js:85-123`. `spawnGuaranteed(3)` places scatters on reels
**0, 1, 3** (`grid.js:595-596`: `cols = [0,1]`, `pool = [3,4,2]`), so `antStart = 2` and the
**full 3-reel sweat runs on a purchased feature.**

| Step | ms |
|---|---:|
| `spawnGuaranteed` + sweat | 4 493 |
| `scatterTension()` (≥ 3) | 320 |
| `scatterWinBurst()` | 755 |
| `LF.delay(300)` | 300 |
| `playFSTransition()` | 600 |
| **total before the START button appears** | **6 468** |

`[DERIVED]`. The player pays 104× or 144× the base bet (`config.js:120-121`) and then watches
6.5 seconds of tension for an outcome that is guaranteed by definition.

---

## 6. Intro, paytable, rules, buy — what they currently do

### 6.1 Intro (`intro.js`, 155 lines)

| Property | Value | Source |
|---|---|---|
| Provider text | `"CHAIN GAMES"`, Arial Black 40 px, letterSpacing 6, @ (600, 250) | `intro.js:10`, `:36-39` |
| Game title | `"DEIN SLOT-LOGO"` (placeholder), 20 px, `0x7fa8d0` | `intro.js:11`, `:41-44` |
| Loading bar | 520 × 16 @ (340, 420), track `0x1d2530`, fill `0xf4c430`, r 8 | `intro.js:46-56` |
| Bar fill | **fixed 1 600 ms `outQuad` tween — not tied to real asset progress** (`Promise.all` races it against `loadAssets()`) | `intro.js:74`, `main.js:93` |
| Loading label | `"LÄDT …"`, 14 px | `intro.js:57` |
| Splash volatility | `"VOLATILITÄT  ★ ★ ★ ★ ★"`, `0xff6a6a` | `intro.js:90` |
| Splash cards | 3 × 280 × 230, gap 26, top 190; accents `0x2bb3c0` / `0xff7a2f` / `0xf4c430`; icon = an empty rounded rect 68 × 68 | `intro.js:96-116` |
| Click hint | `"KLICKEN SIE, UM FORTZUFAHREN"`, α 1 ↔ 0.4 on a 600 ms/600 ms loop | `intro.js:118-131` |
| Dismiss | `pointertap` anywhere on splash; unlocks audio | `intro.js:134-138` |
| Exit | `layer.alpha → 0` over 350 ms `inQuad`, then destroyed | `intro.js:141-145` |
| Then | `grid.spawnAll(false)` — one drop with anticipation off, board is then **static forever** | `main.js:102` |

`[MEASURED]`. No logo art, no animated symbols, no video, no music start, no per-card entrance
stagger, no attract loop after dismissal.

### 6.2 Rules / paytable (`ui.js:537-633`)

5 pages in a 944 × 604 dark panel (`DK.top #171719` → `DK.bot #0b0b0c`, r 26) over a
`0x05070a` α 0.72 dim.

| Page | Title | Content |
|---:|---|---|
| 1 | GAME RULES | ways prose (13.5 px, wrap `pw−160`) + 4 pay columns (BOSS2, BOSS1, WHISKEY, CUFFS) at x-fractions 0.18/0.39/0.61/0.82, symbols 84 px, rows 28 px apart + scatter note with a 96 px SC sprite |
| 2 | PAYTABLE | K, Q, J, W, SC at 0.15/0.325/0.5/0.675/0.85 |
| 3 | MAIN GAME FEATURE | 2 text sections (17 px gradient title, 13.5 px body, lineHeight 20) |
| 4 | FREE SPINS | 2 text sections, values interpolated from config |
| 5 | GAME RULES | RTP ≈ 96 %, max win 10 000×, provably fair |

Navigation: `‹ ✕ ›` chevrons at `px+48 / +92 / +136`, `py+ph−44`; page counter bottom-right.
`[MEASURED]` `ui.js:615-633`.

**Paytable value bug.** `_paySym` prints `def.pays[k] × PAY_SCALE` (`ui.js:570`). With
`PAY_SCALE = 0.003134` `[MEASURED]` `config.js:175`:

| Symbol | reels | raw pay | printed |
|---|---:|---:|---|
| BOSS2 | 5 | 250 | `5 →  0.78×` |
| BOSS2 | 4 | 25 | `4 →  0.08×` |
| BOSS2 | 3 | 3 | `3 →  0.009×` |
| K | 5 | 4 | `5 →  0.013×` |

`[DERIVED]`. The top symbol on a 10 000× game displays as **0.78×**. Nothing on the screen
explains that these are per-way values that multiply by up to 3 125 ways, other than one line
of prose on page 1. Zero animation, zero transition between pages, no scrolling, no symbol
animation preview.

### 6.3 Buy menu (`ui.js:1266-1352`)

| Element | Geometry | Source |
|---|---|---|
| Dim | `0x05070a` α 0.72 full canvas | `ui.js:1163` |
| Title | "BONUS BUY" 24 px italic, ls 3, @ (600, 52) | `ui.js:1278` |
| Bet stepper | 232 × 62 @ (484, 86), `hPanel` r 12 | `ui.js:1283-1288` |
| Cards | 3 × 280 × 358, gap 28, top 174; 5 px accent bar | `ui.js:1291-1305` |
| Card symbol | 90 px @ `top+148`; badge circle r 15 @ `(+36, −34)` | `ui.js:1313-1316` |
| Price / button | 22 px @ `top+258`; green button `(w−36) × 48` at `top+h−76` | `ui.js:1324-1327` |
| 3-scatter | cost `104 × bet` → 10 FS | `config.js:120` |
| 4-scatter | cost `144 × bet` → 12 FS | `config.js:121` |
| Boost | bet ×3, scatter weight ×3 | `config.js:126-128` |
| Confirm dialog | 300 × 282 over a `0x000000` α 0.55 dim, BACK / OK | `ui.js:1338-1352` |

`[MEASURED]`. **Every one of these appears and disappears instantly** — `o.visible = true` /
`o.removeChildren()`. No fade, no card stagger, no hover lift, no price roll, no purchase
transition.

### 6.4 Other overlays

| Overlay | Backing | Live controls |
|---|---|---|
| System settings (`ovSystem`, 472 × 472) | PNG panel + 3 `hRockerC` toggles at y-fractions 0.335 / 0.596 / 0.858 | music, SFX, fullscreen — all functional |
| Autoplay (`ovAutoplay`, 662 × 470) | PNG + 3 rockers at x 0.115 / 0.43 / 0.74 + a slider | turbo ×0.30, turbo ×0.55, "skip screens" |
| Bet (`ovBet`, 360 × 552) | PNG + 3 rows of hit zones, values patched over baked numbers | bet ± , BET MAX |
| Provably fair | 3 PNG tabs (overview / seeds / verify) | client-seed regenerate; **verify tab is a non-functional form** (`ui.js:669-672`) |

`[MEASURED]` `ui.js:1199-1263`, `:645-673`.

**Two shipped controls do nothing:**
- `this._autospins` (5–100, step 5) is written at `ui.js:1234` and **never read**. Autoplay
  runs unbounded until the balance is short (`engine.js:129-133`).
- `this._skipScreens` is toggled at `ui.js:1222` and **never read**.

`[MEASURED]` — confirmed by `grep -rn "_autospins\|_skipScreens" src/`.

### 6.5 Dead UI

| Thing | file:line | Status |
|---|---|---|
| `_buildTopBar()` | `ui.js:392` | **never called** — no top bar, no `statusText`, no `winTopText`, no top icon row |
| `_buildLogo()` | `ui.js:368` | **never called** — no logo plate |
| `this.spinIcon` / `this.autoIcon` | `ui.js:755` | bare `PIXI.Graphics` never added to the display list; `update()` rotates an invisible object at `dt × 0.012` rad/ms |
| `this.winBanner` | `ui.js:943-950` | created, `visible=false`, never set true |
| `flashMultiplier()` | `ui.js:1063-1092` | fully implemented, **never called** |
| `Grid.applyTumble()` | `grid.js:901-956` | unreachable (ways conversion) |
| `SymbolSprite.fadeOut()` | `grid.js:476-490` | only reachable from `applyTumble` |
| `SymbolSprite.startAnimLoop()` / `playScatterWin()` | `grid.js:242`, `:272` | require sheets; `SYMBOL_ANIM = {}` |
| `Grid.highlightWins()` | `grid.js:891` | only the `res.totalX > 0 && !lines.length` fallback, which `waysEval` cannot produce |
| `sound.tumble()` / `sound.scatter()` / `sound.land()` | `sound.js:214`, `:230`, `:200` | never called |
| `restoreFromTransition(animate)` branch | `grid.js:808-815` | both call sites pass no argument |

`[MEASURED]`

The only spin-in-progress feedback is a texture swap `clusterIdle` → `clusterStop`
(`ui.js:1039`). `[MEASURED]`

### 6.6 Language

Mixed German and English inside the same session `[MEASURED]`:

| Surface | Language |
|---|---|
| Intro (`LÄDT …`, `KLICKEN SIE…`, `VOLATILITÄT`, `DEIN SLOT-LOGO`) | DE |
| Rules / paytable pages 1–5 | EN |
| Buy menu, confirm dialogs | EN |
| FS HUD (`FREISPIELE`, `MULTIPLIKATOR`) | DE |
| FS intro (`FREE SPINS` + `N FREISPIELE`) | mixed |
| FS end (`FREE SPINS VORBEI`, `GESAMTGEWINN`) | DE |
| Retrigger toast (`+N FREE SPINS`) | EN |
| Balance error (`Guthaben zu niedrig`) | DE |
| Control bar (`CREDIT`, `BET`, `START AND WIN`, `BONUS BUY`) | EN |
| Money format | `12,34$` — German decimal comma, trailing `$` (`core.js:8`) |

---

## 7. Audio inventory — every cue, with Hz and gain

Buses: `master.gain = 0.5` (= **−6.02 dBFS**), `musicGain = 0.42` (= **−7.54 dBFS**), routed
separately to `destination` (`sound.js:31-37`). `[MEASURED]` / `[DERIVED]` for dB.

| Cue | Frequencies (Hz) | Duration (s) | Gain (→ dBFS post-master) | file:line |
|---|---|---:|---|---|
| `click` | 680 tri | 0.05 | 0.12 → −24.4 | `sound.js:184` |
| `toggle` | 520 sq | 0.06 | 0.08 → −27.9 | `:185` |
| `spin` | noise 500→2600 bp; 180→420 sine | 0.28 / 0.22 | 0.07 / 0.06 | `:187-190` |
| `drop(col)` | body `165 − 8·col` → ×0.62; warm ×1.5 → base; click noise 2200→500 lp | 0.16 / 0.10 / 0.06 | 0.18 / 0.07 / 0.09 | `:193-199` |
| `connect(step)` | `1500 + 110·min(step,12)`; ×1.18 @ +60 ms; ×0.88 @ +60 ms; noise 4200→2200 | 0.045 / 0.05 / 0.04 / 0.035 | 0.08 / 0.075 / 0.04 / 0.05 | `:204-212` |
| `win(level)` | 523.25 / 659.25 / 783.99 / 1046.5 / 1318.5 / 1568, 75 ms apart, `n = min(6, 3+level)` | 0.2 each | 0.16 | `:221-228` |
| `scatterReveal` | 1320 sine; 1980 sine @ +40 ms; noise 5000→2500 | 0.16 / 0.18 / 0.12 | 0.16 / 0.10 / 0.06 | `:135-139` |
| `scatterWin` | 523 / 659 / 784 / 1046 / 1318 tri, 85 ms apart; noise 800→4000 | 0.32 each / 0.5 | 0.16 / 0.05 | `:141-147` |
| `tension(step)` | `280 + 55·step` saw → ×1.25 | 0.34 | 0.07 | `:236-239` |
| `whoosh` | noise 300→3000; 400→90 sine | 0.5 / 0.45 | 0.12 / 0.08 | `:149-152` |
| `siren(dur)` | 2 saws, detune 10 ¢, 660→1180 sweep every 0.30 s, bandpass 1250 Hz Q 5 | 1.4 default | 0.12 | `:242-259` |
| sweat loop (file) | `assets/audio/sweat_loop.ogg` | loop | 0.5 | `:107-113` |
| sweat proc fallback | 220→300 saw; noise 600→1400; retrigger every 480 ms | 0.5 / 0.4 | 0.05 / 0.03 | `:119-124` |
| music | `assets/audio/music_loop.ogg`, `loop = true` | ∞ | 0.42 | `:22-23`, `:64-72` |
| `tumble`, `scatter`, `land` | — | — | — | **never called** |

**`win(3)` and `win(4)` are audibly identical.** `n = min(6, 3 + level)` saturates at level 3
(`sound.js:224`), so SENSATIONAL and EPIC WIN play the same 6-note arpeggio spanning
`5 × 0.075 + 0.2 = 0.575 s`. `[DERIVED]`

**Reel-stop pitch ladder descends:** 165 / 157 / 149 / 141 / 133 Hz across reels 0→4, i.e.
`12·log₂(133/165) = −3.74` semitones total, **−0.93 semitone per reel.** `[DERIVED]`

**Audio timing offset on reel stops.** `sound.drop(c)` fires at `dur × 0.8`
(`grid.js:671`) = 344 ms into a 430 ms fall. The `outBack` curve puts the symbol at
`f(0.8) = 1.0465` at that instant — **24.4 px past its resting position and travelling back
upward.** The bottom row does not settle until 430 ms and the top row not until 550 ms, so the
thud leads the first landing by 86 ms and the last by 206 ms. `[DERIVED]`

**Music never changes.** One buffer, `loop = true`, no layer, no stem, no duck under wins, no
FS variant, no tempo change, no filter sweep on anticipation, no stop/start on the FS
transition. The sweat siren and the music play simultaneously at full level. `[MEASURED]`

---

## 8. Renderer facts

| Property | Value | file:line |
|---|---|---|
| Library | PixiJS **v7.4.2** (local `vendor/pixi.min.js`, CDN fallback) | `index.html:25-31` |
| Design space | 1200 × 675 (16:9) | `config.js:12-13` |
| Grid | 5 × 5, cell 86, gap 2 → 438 × 438 at (381, 90) | `config.js:16-27` |
| Renderer resolution | dynamic, `clamp((w × dpr) / 1200, 1, 4)` | `main.js:78` |
| Antialias | `true`; `autoDensity: false`; `powerPreference: "high-performance"` | `main.js:17-20` |
| Frame rate | uncapped, PIXI ticker at display refresh | — |
| Δt clamp | `min(deltaMS, 50)` → tweens *slow down* below 20 fps rather than skip | `main.js:48` |
| Grid z-sorting | `sortableChildren = true` → sorted every frame | `grid.js:514` |
| Mask | rounded rect, 8 px pad, r 14 | `grid.js:516-522` |
| Per-cell `PIXI.Text` | **one per cell, always constructed**, even when a texture exists | `grid.js:134-142` |
| Filters | **none anywhere** — no blur, displacement, colour-matrix, glow filter | `grep` over `src/` |
| Particles | **none** — no emitter, no pooled sprite system | `grep` over `src/` |
| Screenshake | **none** — nothing ever offsets `stage`, `root` or `grid.position` outside the FS transition | `grep` over `src/` |
| Symbol animation sheets | `SYMBOL_ANIM = {}` — disabled, 38 MB of sheets deleted | `config.js:70` |

`[MEASURED]`

**Drop overshoot, measured.** `_placeAbove` starts every symbol at `y − (GRID_H + CELL) = y − 524`
(`grid.js:567`). With `outBack` peaking at +10.00 %, each symbol overshoots its target by
`0.10 × 524 = 52.4 px = 0.61 × cell` at `t = 0.58` and does not cross its resting line until
`t = 0.37` (159 ms of the 430 ms tween). **63 % of the fall duration is spent on the overshoot
excursion**, and with a 2 px inter-cell gap a settling symbol overlaps the row below by up to
52 px. On the bottom row, ~44 px of the symbol is clipped by the grid mask during the
overshoot. `[DERIVED]`

**Landing impact is decoupled from visual impact.** `_squashLand()` is invoked only after the
drop tween resolves (`grid.js:666`), i.e. at `t = 430 ms`, when the symbol is already at rest
and moving at zero velocity. The squash reads as a delayed afterthought rather than an impact.
`[DERIVED]`

---

## 9. Build-sheet drift — `generator-export/` vs. `src/`

| Claim in `generator-export/` | Actual in `src/` | Delta |
|---|---|---|
| `winHold = 240 ms` (`win-presentation.reference.md:29`) | `120 ms` (`config.js:144`) | **2×** |
| `stepPause = 150 ms` between connections (`:19`) | `connectGap = 70 ms` (`engine.js:209`); `stepPause` unused | **2.14×** |
| `resetWin = 170 ms outQuad` (`:52-54`) | `240 ms inOutQuad` (`grid.js:399-401`) | **1.41×**, different easing |
| Chain formula `N×910 + (N−1)×150` | `605N + 290` | N=3: 2 880 vs **2 105** |
| `tension hold 1300 / 350 ms` (`spinMechanic.preset.ts:92`) | `320 / 160 ms` (`grid.js:847`) | **4.06× / 2.19×** |
| "Full drop 5 columns = 710 ms" (Golden Timing Table) | **830 ms** | omits 4 × 30 ms row stagger |
| `fs-transition-spin-in` 520 ms entry (`gridEffects.entries.ts:137`) | never runs — `animate` argument omitted | dead |

`[MEASURED]` / `[DERIVED]`. Anything copied out of `generator-export/` without re-checking
`src/` will be wrong on six counts.

---

# GAP — what a 2024-2026 Hacksaw/Nolimit-tier build has and this one does not

Every item below is a *structural absence in the code*, evidenced by file:line or by a `grep`
that returns nothing. Where a target number is quoted it is tagged; where no verified external
number exists yet, it is marked `[PENDING]` rather than invented.

### G1. No multiplier impact — the parameters do not exist

`grep -rn` across `src/` for shake, particle, emitter, filter: **zero hits**. The `TIMING`
block (`config.js:140-155`) contains no multiplier constant at all. What exists:

| Modern expectation | Present here |
|---|---|
| Scale punch on increment | **none** — `setFSMultiplier` is `multBoxText.text = "x"+m` (`ui.js:1049`) |
| Colour ramp by value tier | **none** — always `0xffd54f` |
| Dedicated increment sound | **none** |
| Collect travel with impact at destination | partial — `multiplyWin` travels 320 ms `inQuad` but the arrival is a 240 ms `outBack` scale with `win(2)` and nothing else (`ui.js:1114-1121`) |
| Screenshake on impact | **none** |
| Particle burst on impact | **none** |
| Distinct badge state at high values | **none** — x2 and x5000 render identically |

`flashMultiplier()` (`ui.js:1063-1092`) — the only pop animation that exists — is **never
called**. `[MEASURED]`

Target values `[PENDING]` → `references/feel/06-multiplier-symbol-and-feature-feedback.md`.

### G2. Reel-stop audio is not differentiated, and the ladder runs the wrong way

| Reel | Base Hz | Sound on stop |
|---:|---:|---|
| 0 | 165 | `drop(0)` |
| 1 | 157 | `drop(1)` |
| 2 | 149 | `drop(2)` |
| 3 | 141 | `drop(3)` |
| 4 | 133 | `drop(4)` |
| anticipated reel | same as its index | **`drop(col)` — identical** |

`[MEASURED]` `sound.js:193-199`, `grid.js:671`. Three separate defects:
1. The ladder **descends** −0.93 semitone/reel; convention is a rising ladder into reel 5.
   `[OBSERVED]` from the general convention in modern releases; exact per-studio interval
   `[PENDING]`.
2. There is **no anticipation-stop sound.** The single most important audio moment in the game
   — a slow reel landing during a sweat — plays the same 149 Hz thud as a routine stop.
3. Scatters #1 and #2 land **silently** (no `scatterReveal`, because
   `_orbitScatters()` returns `true` only for newly-orbiting scatters and the first pass runs
   before the loop, `grid.js:629` then `:642`). `[DERIVED]`

### G3. No screenshake anywhere

`grep -rn "shake" src/` → one hit, and it is a comment about texture shimmer
(`grid.js:130`). There is no camera object, no `stage.position` perturbation, no trauma/decay
model. `[MEASURED]`

Missing shake moments, all of which currently have zero physical feedback: symbol landing,
scatter landing, FS trigger, multiplier apply, tier upgrade, max-win. Amplitude/decay targets
`[PENDING]`.

### G4. Symbol landing has no weight

| Metric | This build | Comment |
|---|---:|---|
| Fall distance | 524 px (const, all rows) | `grid.js:567` `[MEASURED]` |
| Fall duration | 430 ms | `[MEASURED]` |
| Mean fall speed | 1 219 px/s | `[DERIVED]` |
| Overshoot | **52.4 px = 0.61 cell** | `[DERIVED]` |
| Time past target before settling | 271 ms = 63 % of the tween | `[DERIVED]` |
| Squash start | at `t = 430 ms`, i.e. at **zero velocity** | `grid.js:666` `[MEASURED]` |
| Squash amplitude | X 1.18 / Y 0.82, then 0.92 / 1.10, then `outBack` | `[MEASURED]` |
| Landing dust / impact ring / shadow flatten | **none** | `grep` |
| Per-kind landing differentiation | **none** — royals and premiums land identically | `grid.js:216` |

A 0.61-cell overshoot on a 430 ms fall with the squash fired after the motion has stopped is
the signature of floaty, weightless landings. `[ASSESSMENT]`, on `[DERIVED]` numbers.

### G5. Easing vocabulary is flat

5 easings, and `outQuad` covers 41 of 70 tween call sites (**59 %**) `[DERIVED]`. Consequences:

- Only one overshoot value exists in the whole game (`1.70158` → +10.00 %). Every "punchy"
  moment — landing settle, win pop, celebration entrance, multiplier bump, toast pop — uses the
  **identical** overshoot curve. `[MEASURED]`
- No `inBack` anywhere → nothing anticipates before it moves except the hand-rolled 85 ms dip
  in `_juiceWin`.
- No elastic, no bounce, no spring → nothing settles with a decaying oscillation.
- Two count-ups, two wrong curves: the celebration roll-up applies `outQuad` **to progress**
  (`ui.js:1013`), so it shows 4.1 % of the total on tick 1 and then decelerates; `multiplyWin`
  is strictly **linear** (`ui.js:1124`). A roll-up should accelerate into the number, not out
  of it. `[DERIVED]`
- Orbit rotation is linear over 820 ms (`grid.js:465`) — constant angular velocity, no ease
  variation, so it reads as a mechanical loop.

### G6. Anticipation fires on exactly one condition, retrospectively

`cum >= 2` scatters already landed (`grid.js:613`). `[MEASURED]`

| Missing anticipation | Status |
|---|---|
| 4-of-5 way pending on the last reel | none — ways are evaluated only after all reels land |
| Wild landing tease | none |
| Multiplier symbol tease | no multiplier symbol exists |
| Retrigger tease inside free spins | none — FS spins use the identical `spawnAll()` |
| Scatters landing on reels 3+4 only | **no sweat at all** (see §4.1 table) |
| Forward-looking "can it still hit?" gate | none — all remaining reels are marked unconditionally (`grid.js:637`) |

Because the fill model is an independent weighted pick per cell (`math.js:100-112`), the game
has no reel strips and therefore **no mechanism for designed near-misses**. Scatter weight is
2.0 out of 126 total (**1.587 % per cell**) `[DERIVED]` `config.js:95`; the expected scatters
per 25-cell board is `25 × 0.01587 = 0.397` `[DERIVED]`. Everything about the tease is left to
chance.

### G7. Win-tier ladder: 3 tiers, top at 120× on a 10 000× cap

| Tier | Threshold ×bet | Duration ms | Distinct sound? | Distinct visual? |
|---|---:|---:|---|---|
| SUPERB | 15 | 3 110 | `win(2)` = 5 notes | pill colour `0x9ccc4a` |
| SENSATIONAL | 75 | 3 460 | `win(3)` = 6 notes | `0xffd54f` |
| EPIC WIN | 120 | 3 810 | `win(4)` = **6 notes, identical to tier 3** | `0xff5da2` |
| *nothing above 120×* | — | — | — | — |

`[MEASURED]` `ui.js:988-991`, `sound.js:224`. Consequences `[DERIVED]`:
- The top tier sits at **1.2 % of the max-win cap** (120 / 10 000).
- A 10 000× win and a 121× win are presented with the same word, the same pill, the same 2 500
  ms count-up and the same arpeggio.
- Tiers 3 and 4 are audibly indistinguishable.
- There is **no mid-count tier upgrade** — the tier is chosen once at `ui.js:988` before the
  count-up starts and never changes.
- The count-up duration does not scale with the amount: 120× and 10 000× both count in 2 500 ms.
- Nothing is cancellable: the count-up is a `for` loop of `await LF.delay()`; a tap does
  nothing (`ui.js:1012-1016`).

Modern ladders run 5–6 tiers with the top within reach of the cap. Verified per-studio
thresholds `[PENDING]` → `references/feel/03-win-presentation-and-celebration-tiers.md`.

### G8. Music is a single unlayered loop

| Modern expectation | Present |
|---|---|
| ≥ 2 stems (bed + intensity) | 1 file, `loop = true` (`sound.js:64-72`) |
| Duck under win / celebration | **none** — `musicGain` is written once at unlock and never touched again |
| Separate free-spins track or layer swap | **none** — the same loop plays through the FS transition |
| Filter sweep / tempo lift on anticipation | **none** — the siren simply plays *on top* of the music at full level |
| Stinger on FS trigger separate from the loop | `scatterWin()` fanfare only |
| Silence beat before the feature transition | **none** — `whoosh` fires immediately (`grid.js:796`) |
| Roll-up tick audio tracking the counter | **none** |

`[MEASURED]`. Target layering/duck values `[PENDING]` →
`references/feel/04-sound-design-and-audio-layering.md`.

### G9. Transition polish is one 600 ms spin-out and nothing else

| Transition | Current |
|---|---|
| Base → FS | 600 ms `inQuad` rot 2.5 turns + scale → 0.02 + α → 0 (`grid.js:797-801`) |
| FS intro → FS board | **instant snap** — the 520 ms spin-in is dead (`engine.js:157`) |
| FS → base | **instant** — `fsLayer.visible = false` (`ui.js:1059`) |
| Buy menu open / close | **instant** (`ui.js:1274`, `:1146-1148`) |
| Paytable page → page | **instant re-render** (`ui.js:616`) |
| Settings / bet / autoplay open | **instant** |
| Confirm dialog | **instant** |
| Intro → game | 350 ms `inQuad` alpha (`intro.js:142`) |

`[MEASURED]`. Two animated transitions in the entire product, one of which is dead.

### G10. No idle or attract state

After `intro.finish()`, `main.js:102` calls `grid.spawnAll(false)` once. From that moment
until the player clicks, **nothing on screen moves.** `[MEASURED]`

Missing: idle symbol breathing, ambient frame light chase, periodic scatter shimmer, spin-button
pulse, attract-mode demo spin, back-to-idle reset after N seconds of inactivity. The only
looping animation outside gameplay is the intro click-hint alpha loop (600/600 ms,
`intro.js:130`), which is destroyed with the intro layer.

### G11. Autoplay is not a real autoplay

| Feature | Status |
|---|---|
| Spin count limit | slider exists, value never read (`ui.js:1234`) |
| Loss limit | absent |
| Single-win stop | absent |
| Stop on feature | absent — but the FS intro's blocking START button halts autoplay anyway (`ui.js:1409`) |
| Skip screens toggle | set, never read (`ui.js:1222`) |
| Visual indicator | a tint `0xc8e6a0` on the cluster PNG (`ui.js:1046`) |
| Inter-spin gap | 250 ms (`engine.js:174`) |

`[MEASURED]`. An autoplay that cannot be bounded is a regulatory blocker in most licensed
markets. `[ASSESSMENT]`

### G12. Free-spins pacing is roughly 2–3× modern

`[DERIVED]` from §5.2: a winning free spin costs **4 053 ms**, of which **1 608 ms (39.7 %)**
is the `multiplyWin` presentation and **720 ms (17.8 %)** is a fixed inter-spin pause. A
10-spin feature runs ≈ **41.5 s** end to end. The FS intro blocks on a manual click with no
timeout and no auto-advance.

Modern reference pacing `[PENDING]` → `references/feel/01-spin-timing-and-reel-choreography.md`.

### G13. Purchased features get the full tease

6 468 ms of scatter sweat, orbit, police lights and siren before the START button appears on a
feature the player **paid** 104× or 144× the bet to guarantee (§5.6). `[DERIVED]`

### G14. The feature total is presented twice

`showFreeSpinsEnd(fsWin)` (up to 3 500 ms) then, immediately after, `showWinCelebration` counts
the same figure up again over 3 110–3 810 ms. Worst case ≈ **7.3 s** of consecutive
end-of-feature screens showing the same number. `[DERIVED]` `engine.js:275`, `:187`.

### G15. Symbol animations are switched off — build blocker

`SYMBOL_ANIM = {}` (`config.js:70`) `[MEASURED]`. Every symbol is a static PNG. Both animation
paths in `SymbolSprite` (`_playFrames`, `startAnimLoop`, `playScatterWin`) are dead. Wins fall
back to `_juiceWin`, a single generic pop that differs between symbol kinds only by a scale
factor spanning **1.18 → 1.32 (a 12 % spread)** `[DERIVED]` — visually near-indistinguishable.

The scatter — the most important symbol in the game — has **no bespoke animation at all**; it
gets the same procedural juice as a K, at scale 1.32 instead of 1.18. `[MEASURED]` `grid.js:337`.

### G16. Structural / hygiene

| Item | Evidence |
|---|---|
| 5 of 14 `TIMING` constants dead; 70 durations hardcoded outside config | §1.1, §1.2 |
| 6 build-sheet values wrong against `src/` | §9 |
| Mixed DE/EN copy in one session | §6.6 |
| Paytable shows the top symbol as `0.78×` | §6.2 |
| Shockwave ring rendered behind the dark backdrop | §1.6 |
| `overlay` z-index below `toast` and `winLayer` | §1.6 |
| Loading bar is a fixed 1 600 ms tween, not real progress | `intro.js:74` |
| Provably-fair "verify" tab is a non-functional form | `ui.js:669-672` |
| One `PIXI.Text` allocated per cell per spin (25/spin) even with textures loaded | `grid.js:134` |
| `LF.tween.killOf` resolves killed promises → a `Promise.all` can complete early mid-animation | `core.js:69-76` |
| Placeholder strings still in the shipping intro (`DEIN SLOT-LOGO`, `CHAIN GAMES`) | `intro.js:10-11` |

`[MEASURED]`

---

## BUILD PARAMETERS (machine-readable)

Every number in this document as a flat, engine-shaped config. `*_CURRENT` values describe the
build as it exists; they are the **baseline to beat**, not targets.

```json
{
  "meta": {
    "source": "C:/Users/noski/Desktop/SLOT 1/src",
    "auditedAt": "2026-08-07",
    "engine": "PixiJS 7.4.2",
    "confidence": "MEASURED unless noted"
  },

  "geometry": {
    "designW": 1200, "designH": 675,
    "cols": 5, "rows": 5, "cellPx": 86, "gapPx": 2,
    "gridW": 438, "gridH": 438, "gridX": 381, "gridY": 90,
    "maskPadPx": 8, "maskRadiusPx": 14,
    "dropStartOffsetPx": 524,
    "rendererResolutionMin": 1, "rendererResolutionMax": 4,
    "tickerDeltaClampMs": 50
  },

  "spinTiming_CURRENT": {
    "reelStopStaggerMs": 70,
    "symbolFallDurationMs": 430,
    "symbolFallEase": "outBack",
    "rowStaggerNormalMs": 30,
    "rowStaggerAnticipateMs": 70,
    "fullDropAllReelsMs": 830,
    "dropSoundAtFractionOfFall": 0.8,
    "dropSoundLeadOnFirstRowMs": 86,
    "dropSoundLeadOnLastRowMs": 206,
    "turboSpeedFactors": [1.0, 0.55, 0.3],
    "slamStopSupported": false,
    "buttonPressToFirstMotionMs": 0
  },

  "easing_CURRENT": {
    "available": ["outQuad", "outCubic", "inQuad", "inOutQuad", "outBack", "linear"],
    "defaultEase": "outQuad",
    "outQuadShareOfCallSites": 0.59,
    "outBackC1": 1.70158,
    "outBackC3": 2.70158,
    "outBackPeakOvershoot": 0.10,
    "outBackPeakAtT": 0.58011,
    "outBackFirstTargetCrossAtT": 0.37015,
    "landingOvershootPx": 52.4,
    "landingOvershootCellFraction": 0.61
  },

  "landing_CURRENT": {
    "squashBeat1Ms": 70, "squashBeat1ScaleXY": [1.18, 0.82], "squashBeat1YDipCellFraction": 0.05,
    "squashBeat2Ms": 95, "squashBeat2ScaleXY": [0.92, 1.10], "squashBeat2YRiseCellFraction": -0.015,
    "squashBeat3Ms": 160, "squashBeat3Ease": "outBack",
    "squashTotalMs": 325,
    "squashStartsAtVelocityZero": true,
    "perKindDifferentiation": false,
    "landingDurConfigMs": 260,
    "landingDurConfigLive": false
  },

  "winPresentation_CURRENT": {
    "dipMs": 85, "dipScale": 0.88, "dipEase": "outQuad",
    "popMs": 210, "popEase": "outBack",
    "popFactorByKind": { "royal": 1.18, "mid": 1.24, "high": 1.28, "wild": 1.29, "scatter": 1.32 },
    "backdropAlphaMs": 130, "backdropAlpha": 0.57,
    "glowAlphaMs": 150, "glowAlpha": 0.5,
    "flashAlphaMs": 90, "flashAlpha": 0.49, "flashTintHex": "0xfff0cf",
    "ringMs": 330, "ringStartCellFraction": 0.85, "ringEndScale": 1.95, "ringStartAlpha": 0.66,
    "wobbleMs": [110, 95, 80], "wobbleRad": [0.05, -0.03, 0],
    "settleMs": 120, "settleScale": 1.08, "settleGlowAlpha": 0.29, "settleBackdropAlpha": 0.43,
    "perConnectionActiveMs": 535,
    "connectGapMs": 70,
    "winHoldMs": 120,
    "resetWinMs": 240, "resetWinEase": "inOutQuad", "resetFlashMs": 160,
    "chainFormulaMs": "605*N + 290",
    "chainMs": { "1": 895, "2": 1500, "3": 2105, "4": 2710, "7": 4525 },
    "revealOrder": "config.SYMBOLS array order (value ascending, implicit)",
    "counterTweened": false,
    "soundEventsInChain": 1,
    "winHighlightConfigMs": 500, "winHighlightConfigLive": false,
    "stepPauseConfigMs": 150, "stepPauseConfigLive": false
  },

  "winTiers_CURRENT": {
    "thresholdsX": [15, 75, 120],
    "labels": ["SUPERB", "SENSATIONAL", "EPIC WIN"],
    "colorsHex": ["0x9ccc4a", "0xffd54f", "0xff5da2"],
    "soundLevels": [2, 3, 4],
    "soundNoteCounts": [5, 6, 6],
    "introFadeMs": 200, "introScaleFromTo": [0.7, 1.0], "introScaleMs": 280, "introScaleEase": "outBack",
    "countUpMs": { "superb": 1800, "sensational": 2150, "epic": 2500 },
    "countUpFormulaMs": "1100 + 350*level",
    "countUpSteps": 48,
    "countUpProgressEase": "outQuad",
    "countUpFirstTickFraction": 0.0413,
    "holdMs": 750, "outroFadeMs": 280, "outroEase": "inQuad",
    "totalOnScreenMs": { "superb": 3110, "sensational": 3460, "epic": 3810 },
    "topTierAsFractionOfMaxWin": 0.012,
    "midCountTierUpgrade": false,
    "cancellable": false,
    "pillFillHex": "0xe5208c", "pillOutlineHex": "0xffffff", "pillOutlineWidthPx": 4,
    "pillBodyRect": [-182, -28, 364, 88], "pillBodyRadiusPx": 44
  },

  "anticipation_CURRENT": {
    "triggerRule": "cumulative scatters in reels 0..c-1 >= 2",
    "forwardLookingCheck": false,
    "antiSlowFactor": 1.7,
    "slowFallDurationMs": 731,
    "slowRowStaggerMs": 70,
    "perReelPauseMs": 200,
    "perReelWallClockMs": 1211,
    "endHoldMs": 240,
    "tensionHoldThreePlusMs": 320,
    "tensionHoldTwoOnlyMs": 160,
    "tensionHoldConfigThreePlusMs": 1300, "tensionHoldConfigLive": false,
    "tensionHoldConfigTwoOnlyMs": 350,
    "sweatBlockMsByAntStart": { "1": 5084, "2": 3873, "3": 2662, "4": 1451 },
    "wallClockToResolutionMs": { "antStart1": 5954, "antStart2": 4813, "antStart3": 3402, "antStart4": 2261 },
    "policeAlternateMs": 230, "policeAlphaHi": 0.6, "policeAlphaLo": 0.12,
    "policeFadeOutMs": 260,
    "policeRedRgb": [255, 48, 48], "policeBlueRgb": [64, 118, 255],
    "policeWidthGridFraction": 0.95, "policeHeightGridFraction": 1.5,
    "policeXGridFractions": [0.16, 0.84],
    "columnSetMs": 200,
    "columnActiveAlphas": { "dim": 0.2, "glow": 0.85, "frame": 1.0 },
    "columnPendingAlphas": { "dim": 0.42, "glow": 0.4, "frame": 0.6 },
    "columnPulseLegMs": 300, "columnPulseAlphas": [1.0, 0.6],
    "columnFadeOutMs": { "frame": 220, "dim": 240, "glow": 240 },
    "columnFrameHex": "0xffd633", "columnFrameWidthPx": 4.5,
    "columnInnerHex": "0xffffff", "columnInnerWidthPx": 1.5, "columnInnerAlpha": 0.7,
    "columnDimHex": "0x070710",
    "orbitRadiusCellFraction": 0.48,
    "orbitCometCellFractions": [0.44, 0.28],
    "orbitTrackCellFraction": 1.1,
    "orbitRotationPeriodMs": 820, "orbitRotationEase": "linear",
    "orbitTrackFadeInMs": 300, "orbitTrackAlpha": 0.6,
    "orbitFadeOutMs": 220,
    "glowPulseLegMs": 340, "glowPulsePeakScale": 1.12,
    "glowPulseGlowAlphas": [0.85, 0.34], "glowPulseBackdropAlphas": [0.5, 0.25],
    "glowPulseStopMs": 200,
    "anticipationStopSoundDistinct": false,
    "nonScatterAnticipationExists": false,
    "nearMissDesignExists": false
  },

  "freeSpins_CURRENT": {
    "triggerScatters": { "3": 10, "4": 12, "5": 15 },
    "retriggerByScatters": { "2": 5, "3": 10 },
    "multiplierStart": 2, "multiplierPerSpin": 3, "multiplierMax": 5000,
    "multiplierGrowsOnLosingSpins": true,
    "multiplierMeanOver10Spins": 15.5,
    "multiplierGrowth": "linear-additive",
    "maxSpins": 400,
    "betweenSpinsMs": 720,
    "warmUpBeforeFirstSpinMs": 800,
    "entryChainMs": { "scatterWinBurst": 755, "preTransitionDelay": 300, "spinOut": 600, "total": 1655 },
    "introBlocksOnClick": true, "introTimeoutMs": null,
    "spinInMs": 520, "spinInLive": false,
    "outroTimeoutMs": 3500,
    "perSpinMs": { "dead": 1550, "oneConnection": 4053, "twoConnections": 4658, "withRetrigger": 5508 },
    "tenSpinFeatureMs": 41479,
    "multiplyWin": {
      "amountInMs": 200, "amountInEase": "outBack",
      "holdBeforeTokenMs": 160,
      "tokenTravelMs": 320, "tokenTravelEase": "inQuad", "tokenEndScale": 1.4,
      "impactPopMs": 240, "impactPopFrom": 1.32,
      "countUpSteps": 22, "countUpStepMs": 14, "countUpTotalMs": 308, "countUpEase": "linear",
      "holdMs": 420, "fadeOutMs": 200, "totalMs": 1608,
      "impactShake": false, "impactParticles": false, "impactSoundId": "win(2)"
    }
  },

  "fsTransition_CURRENT": {
    "spinOutMs": 600, "spinOutEase": "inQuad",
    "spinOutRotationTurns": 2.5, "spinOutEndScale": 0.02,
    "spinInRotationMs": 520, "spinInRotationEase": "outCubic",
    "spinInScaleMs": 520, "spinInScaleEase": "outBack", "spinInStartScale": 0.05,
    "spinInAlphaMs": 360, "spinInLive": false,
    "silenceBeatBeforeTransitionMs": 0
  },

  "buy_CURRENT": {
    "tier3CostX": 104, "tier3Spins": 10,
    "tier4CostX": 144, "tier4Spins": 12,
    "boostBetMultiplier": 3, "boostScatterWeightMultiplier": 3,
    "guaranteedScatterReels": [0, 1, 3, 4, 2],
    "preRollBeforeStartButtonMs": 6468,
    "skipTeaseOnPurchase": false,
    "menuOpenAnimMs": 0, "menuCloseAnimMs": 0,
    "cardW": 280, "cardH": 358, "cardGap": 28, "cardTopY": 174,
    "confirmDialogWH": [300, 282]
  },

  "math_CURRENT": {
    "model": "ways", "waysMax": 3125, "minWaysReels": 3,
    "payScale": 0.003134, "maxWinX": 10000, "maxScattersPerBoard": 5,
    "symbolWeights": { "K": 26, "Q": 24, "J": 22, "CUFFS": 16, "WHISKEY": 13, "BOSS1": 10, "BOSS2": 8, "W": 5, "SC": 2.0 },
    "weightTotal": 126, "weightTotalNoScatter": 124,
    "scatterProbPerCell": 0.015873, "expectedScattersPerBoard": 0.3968,
    "paysPerWay": {
      "K": { "4": 1, "5": 4 }, "Q": { "4": 1.2, "5": 5 }, "J": { "4": 1.5, "5": 6 },
      "CUFFS": { "3": 0.8, "4": 4, "5": 26 }, "WHISKEY": { "3": 1, "4": 5, "5": 35 },
      "BOSS1": { "3": 2, "4": 14, "5": 140 }, "BOSS2": { "3": 3, "4": 25, "5": 250 }
    },
    "betLevels": [0.10, 0.20, 0.30, 0.40, 0.50, 0.80, 1, 1.5, 2, 2.5, 4, 5, 8, 10, 20, 40, 60, 80, 100],
    "defaultBetIndex": 1, "startBalance": 1000,
    "statedRtp": 0.96, "statedHitRate": 0.80, "statedFsFrequency": "1-in-141",
    "statedBaseRtpShare": 0.225, "statedFsRtpShare": 0.735,
    "avgWinPerHittingSpinX": 0.28,
    "reelModel": "independent-weighted-cells",
    "rngOutcomePathUsesMathRandom": false
  },

  "symbolScale_CURRENT": {
    "royal": 0.82, "mid": 1.0, "high": 1.0, "wild": 1.0, "scatter": 1.34,
    "backdropCellFraction": 1.55, "glowCellFraction": 1.75,
    "spritesheetAnimationsEnabled": false,
    "sheetSpec": { "cols": 6, "rows": 5, "frames": 30, "px": 256, "fps": 60, "durationMs": 500 }
  },

  "audio_CURRENT": {
    "masterGain": 0.5, "masterDbfs": -6.02,
    "musicGain": 0.42, "musicDbfs": -7.54,
    "musicLayers": 1, "musicDucks": false, "musicHasFsVariant": false,
    "reelStopBaseHzFormula": "165 - 8*col",
    "reelStopHz": [165, 157, 149, 141, 133],
    "reelStopLadderSemitonesTotal": -3.74,
    "reelStopLadderDirection": "descending",
    "anticipationStopSoundDistinct": false,
    "connectHzFormula": "1500 + 110*min(step,12)",
    "connectHz": [1610, 1720, 1830, 1940, 2050, 2160],
    "tensionHzFormula": "280 + 55*step",
    "tensionHz": [280, 335, 390, 445],
    "winNotesHz": [523.25, 659.25, 783.99, 1046.5, 1318.5, 1568],
    "winNoteCountFormula": "min(6, 3+level)",
    "winNoteSpacingMs": 75,
    "winTier3And4Identical": true,
    "scatterWinNotesHz": [523, 659, 784, 1046, 1318], "scatterWinSpacingMs": 85,
    "scatterRevealHz": [1320, 1980],
    "sirenLoHz": 660, "sirenHiHz": 1180, "sirenPeriodMs": 300,
    "sirenBandpassHz": 1250, "sirenQ": 5, "sirenDetuneCents": 10, "sirenDefaultMs": 1400,
    "sweatProcRetriggerMs": 480,
    "whooshNoiseHz": [300, 3000], "whooshToneHz": [400, 90],
    "rollUpTickAudio": false,
    "unwiredCues": ["tumble", "scatter", "land"],
    "fileAssets": ["assets/audio/music_loop.ogg", "assets/audio/sweat_loop.ogg"]
  },

  "missing_CURRENT": {
    "screenshake": false,
    "particles": false,
    "pixiFilters": false,
    "multiplierPopAnimation": false,
    "multiplierColorRampByValue": false,
    "idleState": false,
    "attractMode": false,
    "slamStop": false,
    "autoplaySpinCountEnforced": false,
    "autoplayLossLimit": false,
    "autoplaySingleWinLimit": false,
    "autoplayStopOnFeature": false,
    "skipScreensEnforced": false,
    "symbolLandingAnimation": false,
    "symbolWinAnimation": false,
    "bespokeScatterAnimation": false,
    "nearMissDesign": false,
    "topBar": false,
    "logo": false,
    "spinProgressIndicator": false,
    "winBannerEverShown": false,
    "menuOpenCloseTransitions": false,
    "paytablePageTransitions": false,
    "featureExitTransition": false
  },

  "deadConfigKeys": ["stepPause", "scatterLoop", "scatterTension", "scatterTensionShort", "landingDur", "tumbleDrop", "winHighlight"],
  "deadCodePaths": ["_buildTopBar", "_buildLogo", "flashMultiplier", "applyTumble", "fadeOut", "startAnimLoop", "playScatterWin", "highlightWins", "restoreFromTransition(animate)", "winBanner", "spinIcon", "sound.tumble", "sound.scatter", "sound.land"],

  "buildSheetDrift": {
    "winHoldMs": { "sheet": 240, "actual": 120 },
    "betweenConnectionsMs": { "sheet": 150, "actual": 70 },
    "resetWinMs": { "sheet": 170, "actual": 240 },
    "resetWinEase": { "sheet": "outQuad", "actual": "inOutQuad" },
    "tensionHoldMs": { "sheet": [1300, 350], "actual": [320, 160] },
    "fullDropMs": { "sheet": 710, "actual": 830 }
  }
}
```

---

## GAPS

Things this audit could **not** determine, and the evidence that would settle each.

1. **Every external target number.** This document establishes what the build *does*, not what
   it *should* do. No modern reference value for reel-stop stagger, anticipation slow factor,
   win-tier thresholds, shake amplitude/decay, music-duck depth, or FS pacing is asserted here.
   *Settled by:* the `[EXT]` research pass filling `references/feel/01`–`06` from frame-counted
   captures and the Stake Engine web-SDK source [1][2].

2. **Real measured frame rate under load.** Δt is clamped at 50 ms (`main.js:48`) and z-sorting
   runs every frame with `sortableChildren = true`, plus 25 `PIXI.Text` allocations per spin.
   Whether the game holds 60 fps during a 3-reel sweat with police lights, five orbit loops and
   a win chain is unknown — no profiling was run (read-only audit).
   *Settled by:* a Chrome performance trace of one buy-feature spin at resolution 2 on a mid
   laptop iGPU, reporting p50/p95 frame time.

3. **Actual vs. nominal `setTimeout` drift.** Every hold and both count-ups use
   `setTimeout` (`core.js:31`). The 48-step celebration roll-up (37.5 ms/step) and the 22-step
   multiply roll-up (14 ms/step) will both run long because of the ≥ 4 ms clamp and scheduler
   jitter. My 1 850–1 990 ms figure for the SUPERB roll-up is `[ESTIMATE]`.
   *Settled by:* instrumenting `performance.now()` around `showWinCelebration` over 50 runs.

4. **Whether the bottom-row overshoot clip is actually visible.** The 52.4 px overshoot exceeds
   the mask by ~44 px on row 4 by calculation. Whether it reads as a clip or is hidden by the
   frame art was not verified visually.
   *Settled by:* a 240 fps screen capture of one drop, or setting `grid.mask = null` temporarily
   in a scratch copy.

5. **Real RTP / hit rate / bucket histogram.** 96.0 % / 80 % / 1-in-141 are **comments** in
   `config.js:172-175`, not asserted by code. `simfast.js` exists but was not run.
   *Settled by:* `node simfast.js` at ≥ 10 M spins with the bucket table from `SKILL.md`
   attached, plus `P(win ≥ 1000×)` per spin and per bonus.

6. **Whether `MAX_WIN_X = 10000` is reachable.** With a linear additive multiplier (mean 15.5×
   over 10 spins) the tail shape is unknown without simulation.
   *Settled by:* the same `simfast.js` run, reporting max observed X and the 99.99th percentile.

7. **Actual audio loudness.** Gains are linear multipliers; I converted to dBFS arithmetically.
   True perceived loudness (LUFS), crest factor and whether the siren masks the music were not
   measured.
   *Settled by:* capturing the WebAudio output during a sweat and running an LUFS/true-peak
   analysis.

8. **Mobile / portrait behaviour.** `resize()` only fits a 16:9 letterbox (`main.js:68-85`).
   Portrait, safe-area insets, and touch-target sizes were not evaluated.
   *Settled by:* loading the build at 390 × 844 and 844 × 390 and measuring hit-target sizes
   against the 44 px minimum.

9. **Whether `killOf` resolving killed promises causes visible truncation.** `core.js:69-76`
   resolves a killed tween's promise, so a `Promise.all` inside `_juiceWin` can complete early
   if another code path kills a target mid-animation. No occurrence was traced.
   *Settled by:* a counter incremented in `killOf` when the target has an in-flight
   `_juiceWin` tween, logged over 500 spins.

10. **Whether `sweat_loop.ogg` and `music_loop.ogg` actually decode.** Both files exist
    (153 KB / 165 KB). Format support and loop-point seamlessness were not tested.
    *Settled by:* loading the page and checking `sound.musicBuffer.duration` and whether the
    loop boundary clicks.

---

## Sources

[1] StakeEngine `math-sdk` (open source) — https://github.com/StakeEngine/math-sdk
[2] StakeEngine `web-sdk` (PixiJS/Svelte front-end SDK) — https://github.com/StakeEngine/web-sdk
[3] Stake Development Kits — Frontend SDK overview — https://stakeengine.github.io/math-sdk/fe_home/
[4] Stake Development Kits — RGS technical details — https://stakeengine.github.io/math-sdk/rgs_docs/RGS/
[5] Hacksaw Gaming RTP list / published payout percentages — https://www.slotark.com/slots/hacksaw-gaming-rtp/
[6] Hacksaw Gaming live RTP & win-rate statistics — https://slotstat.net/en/providers/hacksaw-gaming
[7] Nolimit City registered mechanics (xWays / xNudge) — https://www.nolimitcity.com/nolimit-city-registered-mechanics-xways-and-xnudge/

Primary source for everything tagged `[MEASURED]`: the files under
`C:\Users\noski\Desktop\SLOT 1\src\` and `C:\Users\noski\Desktop\SLOT 1\generator-export\`,
read on 2026-08-07. No file in `SLOT 1` was modified.
