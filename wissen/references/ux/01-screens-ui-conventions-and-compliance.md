# 01 — Screens, UI conventions, layout geometry and regulatory compliance

Scope: every screen a 2021+ online slot ships, with exact layout coordinates in design-canvas units,
exact transition timings, exact number-formatting rules, and the per-market compliance matrix that
decides which controls may exist at all. Every row is a value you paste into a layout config, a
formatter, or a jurisdiction gate.

Confidence tags:
`[MEASURED]` read from a spec, SDK source, official regulation or open-source repo fetched/opened in
this session · `[OBSERVED]` from a published production description or provider spec page ·
`[DERIVED]` computed by me from measured values, arithmetic shown · `[ESTIMATE]` informed guess —
never treat as fact.

Primary hard evidence: **StakeEngine `web-sdk`** cloned and read file-by-file (Svelte 5 + PixiJS 8,
`apps/lines` + `packages/components-ui-pixi` + `packages/components-ui-html`) [1]–[13];
**UKGC Remote Technical Standards** as amended 17 Jan 2025 [14]–[20]; **AGCO Registrar's Standards
for Internet Gaming** [21][22]; **GlüStV 2021** full text [23]; **MGA Player Protection Directive
2 of 2018 V3 (Jan 2023)** PDF text-extracted [26]; **GLI-19 v3.0 (2024)** PDF text-extracted [27].

---

# 1. Screen inventory and the transition graph

## 1.1 The eight surfaces, in mount order

`[MEASURED]` [1][7][8] — order is the literal component mount order in `apps/lines`.

| # | Surface | Owner layer | Mounted by | Exit trigger | Audio live? |
|---|---|---|---|---|---|
| 0 | Platform/aggregator loader (GIF) | DOM, `z-index 999` | `LoaderStakeEngine` | image `onload` + 2000 ms | no |
| 1 | Studio loader (GIF) | DOM, `z-index 999` | `LoaderExample` | image `onload` + 2000 ms | no |
| 2 | Pixi loading screen + progress bar | Canvas | `LoadingScreen`, `loadingType='start'` | `stateApp.loaded === true` | no |
| 3 | Press-to-continue (audio unlock) | Canvas, full-bleed hit rect | `PressToContinue` | pointerup anywhere OR `Space` | **unlocks here** |
| 4 | Loading→game transition (Spine) | Canvas | `TransitionAnimation`, `loadingType='transition'` | Spine `complete` event | yes |
| 5 | Main game HUD | Canvas (`components-ui-pixi`) | `UI` + `Layout{Desktop,Landscape,Portrait,Tablet}` | never (persistent) | yes |
| 6 | Modal stack (9 modals) | DOM over canvas, `z-index 50/100/150` | `Modals` | close button / scrim click / `Escape` | yes |
| 7 | Replay / round-verification mode | replaces auth path | `?replay=true` URL param | n/a — read-only session | yes |

**Critical ordering rule `[MEASURED]` [8]:** `<Sound />` is mounted *after* surface 3, never before.
The SDK carries an inline comment citing the Chrome autoplay policy — an `AudioContext` created
before a user gesture starts `suspended` and every subsequent `play()` promise rejects [30]. The
press-to-continue gesture is therefore not decoration; it is the only reliable unlock point.

## 1.2 Minimum time-to-playable budget

`[DERIVED]` from [6][7][12] — worst case with both loaders enabled.

| Segment | Duration | Tag |
|---|---:|---|
| Loader 0 image decode → hold | **2000 ms** fixed after `onload` | `[MEASURED]` [6] |
| Loader 0 fade-out (`transition:fade`, no `duration`) | **400 ms** | `[DERIVED]` [31] |
| Loader 1 hold | **2000 ms** fixed after `onload` | `[MEASURED]` [6] |
| Loader 1 fade-out | **400 ms** | `[DERIVED]` [31] |
| Asset load (Pixi `Assets.load`, non-preload set) | network-bound, per-asset progress | `[MEASURED]` [12] |
| Press-to-continue dwell | human, unbounded | — |
| Transition Spine to `complete` | asset-defined | `[MEASURED]` [8] |
| **Floor before the player may even tap** | **≥ 4800 ms** | `[DERIVED]` |

Ship one loader, not two: dropping surface 1 removes **2400 ms** of dead time.

---

# 2. Loading screen

## 2.1 DOM loader (`LoaderBase`)

`[MEASURED]` [6]

| Property | Value |
|---|---|
| Positioning | `position:absolute; top:0; left:0; width:100%; height:100%` |
| `z-index` | **999** |
| Background | `#041721` (Stake Engine brand); overridable per game |
| Logo max width | **400 px** |
| Hold after image `onload` | **2000 ms** (`FINISH_ONCE_TIMEOUT`) |
| Exit | Svelte `transition:fade`, duration omitted → **400 ms**, easing `linear` `[DERIVED]` [31] |
| Overflow | `hidden` |

The hold starts on the *loader image's* `onload`, not on asset-load completion. It is a brand-dwell
timer, decoupled from progress.

## 2.2 Canvas loading screen and progress bar

`[MEASURED]` [8][5][12]

| Element | Value |
|---|---|
| Logo rig | Spine key `loader`, animation `title_screen`, `loop`, `timeScale` **3.0**, draw width **300 units** |
| Progress bar source art | **1967 × 346 px**, drawn at scale **0.2** → **393.4 × 69.2 units** |
| Progress bar offset from logo centre | `y = +250 units` |
| Bar composition | 3 sprites: `progressBarBackground.png` → `progressBar.png` (masked) → `progressBarFrame.png` |
| Fill mask | `Rectangle width = barWidth × (loadingProgress / 100)`, full height |
| Progress granularity | **per asset, not per byte**: `progress = (loadedCount / assetNameList.length) × 100` |
| Preload set | assets flagged `preload:true` load first and are **excluded from the progress denominator** |
| Bar visibility | hidden once `stateApp.loaded === true`; logo Spine keeps looping |

**Consequence `[DERIVED]`:** with a 26-texture-page manifest the bar advances in **3.85 % steps** and
will visibly stall on the largest atlas. If you want a smooth bar, either sum `Assets.load` byte
progress yourself or fake it with a monotone easing clamped to the true value.

## 2.3 Press-to-continue / audio unlock

`[MEASURED]` [8][9]

| Property | Value |
|---|---|
| Prompt art | sprite `pressToContinueText_{lang}.png`, drawn **800 × 134 units**, anchor `{x:0.5, y:1}` |
| Prompt position | bottom-centre of the **game** canvas (`mainLayout`), not the UI canvas |
| Hit target | `OnPressFullScreen` → a `CanvasSizeRectangle` covering **100 % of the canvas**, `backgroundAlpha 0.001`, `eventMode:"static"`, `cursor:"pointer"` |
| Keyboard equivalent | `Space` (`OnHotkey`) |
| Event used | `onpointerup` (not `pointerdown`) — matches the iOS "touchend not part of a drag" rule [30] |
| Fade in | `FadeContainer` gated on `loadingType==='start' && stateApp.loaded` |
| Fade duration | **400 ms** (Svelte `Tween` default, `duration` omitted) `[DERIVED]` [2][31] |

`backgroundAlpha: 0.001` rather than `0` is deliberate — a fully transparent Pixi rectangle is still
hit-testable, but a non-zero alpha survives renderer culling in every backend.

---

# 3. Intro / splash screen

`[MEASURED]` [7]: the SDK's game-rule payload carries a **`splashScreen: []`** array alongside
`payTable[]` and `gameRules[]`. It uses the identical page schema (see §10.1) but ships empty in the
reference apps — the slot exists, the content is per-title.

| Aspect | Convention | Tag |
|---|---|---|
| Position in flow | after surface 3 (audio unlocked), before or overlapping surface 4 | `[MEASURED]` [7][8] |
| Content set | game logo, **max win as `x` bet**, volatility meter, 1-line feature promise, "PLAY" CTA | `[OBSERVED]` [32][33] |
| Max-win phrasing | `"{n} x bet MAX WIN"` — e.g. `11 916 x bet` | `[MEASURED]` [32] |
| Volatility rendering | 5-step asset ladder: `volatility_01..05.webp` + a white variant per step | `[MEASURED]` [7] |
| Skippable | yes — same full-canvas tap rect as §2.3 | `[OBSERVED]` |
| Auto-dismiss | none in the SDK; per-title if present | `[MEASURED]` [7] |
| Re-show policy | once per session (not per round) | `[ESTIMATE]` |

The bet-mode metadata already carries every string a splash screen needs — `title`, `dialog`,
`description`, `bannerText`, `tickerIdle`, `tickerSpin` — plus `dialogImage`, `icon`, `volatility`
and `dialogVolatility` art keys `[MEASURED]` [7].

---

# 4. Design canvases and the scaling contract

## 4.1 Two canvases, not one

`[MEASURED]` [2][5][10] — this is the single most important structural fact in the whole document.
The **game** (reels, background, wins) and the **UI** (control bar, meters) are laid out against
*different* design canvases and scaled independently, both with `min(widthScale, heightScale)`
contain-fit, both anchored at viewport centre.

| Layout type | Game canvas (`mainSizesMap`) | Ratio | UI canvas (`STANDARD_MAIN_SIZES_MAP`) | Ratio |
|---|---|---:|---|---:|
| `desktop` | **1422 × 800** | 1.7775 | **1920 × 1080** | 1.7778 |
| `landscape` | **1600 × 900** | 1.7778 | **1920 × 1080** | 1.7778 |
| `portrait` | **800 × 1422** | 0.5627 | **1080 × 1920** | 0.5625 |
| `tablet` (almost-square) | **1000 × 1000** | 1.0000 | **1920 × 1920** | 1.0000 |

`scale = Math.min(viewportW / canvasW, viewportH / canvasH)`; the container is placed at
`(viewportW×0.5, viewportH×0.5)` with `anchor 0.5` `[MEASURED]` [2].

**Derived unit ratio `[DERIVED]`:** on a 16:9 viewport the game canvas is height-bound
(`scale = vh/800`) and the UI canvas is also height-bound (`scale = vh/1080`). One UI unit is
therefore `800/1080 = 0.7407` game units. A 150-unit UI button and a 120-unit reel cell resolve to
`150 × vh/1080 = 0.1389·vh` and `120 × vh/800 = 0.1500·vh` respectively — the spin button is
**7.4 % smaller than a symbol cell** on desktop.

## 4.2 Layout-type selection

`[MEASURED]` [2]

```
canvasRatio  = innerWidth / innerHeight
deviceWidth  = min(innerWidth, innerHeight)

ratioType : ratio >= 1.30            -> 'longWidth'
            ratio <= 0.80            -> 'longHeight'
            otherwise                -> 'almostSquare'

sizeType  : deviceWidth <=  375      -> 'smallMobile'   (iPhone SE class)
            deviceWidth <=  480      -> 'mobile'        (iPhone XR class)
            deviceWidth <=  820      -> 'tablet'        (iPad Air class)
            deviceWidth <= 1024      -> 'largeTablet'   (iPad Pro class)
            otherwise                -> 'desktop'

layoutType: ratioType 'almostSquare'                         -> 'tablet'
            ratioType 'longHeight'                           -> 'portrait'
            sizeType in {mobile, smallMobile}                -> 'landscape'
            otherwise                                        -> 'desktop'

isStacked : layoutType in {portrait, almostSquare}
```

Note the asymmetry: `'landscape'` is the **phone-held-sideways** layout, `'desktop'` is the
wide-and-large layout. A 1366×768 laptop and a 900×400 phone are both `longWidth` but get different
control bars. Galaxy Fold unfolded (ratio 1.4004) falls in `longWidth` → tablet-class width →
`desktop` bar `[MEASURED]` [2].

## 4.3 Reel area as a fraction of the game canvas

Reference board: 5 × 3 at `SYMBOL_SIZE = 120` → **600 × 360 units**, centred at
`(canvasW × 0.5, canvasH × 0.5)` in every layout `[MEASURED]` [10][11].

| Layout | Board W ÷ canvas W | Board H ÷ canvas H | Board area ÷ canvas area | Cell px @ that layout's typical viewport |
|---|---:|---:|---:|---:|
| `desktop` 1422×800 | **0.4219** | **0.4500** | 0.1899 | 162 CSS px @1920×1080 |
| `landscape` 1600×900 | **0.3750** | **0.4000** | 0.1500 | 71 CSS px @844×390 |
| `portrait` 800×1422 | **0.7500** | **0.2532** | 0.1899 | 59 CSS px @393×852 |
| `tablet` 1000×1000 | **0.6000** | **0.3600** | 0.2160 | 101 CSS px @844×844 |

`[DERIVED]` cell px = `120 × min(vw/canvasW, vh/canvasH)`.

**The portrait re-proportioning rule `[DERIVED]`:** the board keeps its 600×360 aspect (1.667) — the
*canvas* changes shape around it, from 1.7775 to 0.5627. Width utilisation rises from 42 % to 75 %;
height utilisation collapses from 45 % to 25 %. Everything you gain in portrait is vertical slack,
and the SDK spends it on: win meter at 65 % height, control row at 79 %, balance at 86 %, bet ±
at 96 %. The board itself does **not** grow — a portrait symbol is **36 % smaller** than a desktop
symbol on comparable hardware.

---

# 5. Main HUD — exact geometry per layout

All coordinates below are in **UI-canvas units**; divide by the canvas dimension for the fraction.
Screen positions account for the `anchorToPivot` offset the SDK applies to the bar container.

## 5.1 Shared button metrics

`[MEASURED]` [3][4][13]

| Constant | Value | Notes |
|---|---:|---|
| `UI_BASE_SIZE` | **150** | every control button is 150×150 units |
| `UI_BASE_FONT_SIZE` | **45** (`150 × 0.3`) | meter label + value |
| Button label font size | **40.5** (`45 × 0.9`), weight 600, `proxima-nova` | |
| Spin button label | `BET` when idle, `STOP` when spinning; `wordWrapWidth 200` | |
| Active-state border | **10 px** stroke, inverted colour | turbo ON, autoplay running |
| Disabled tint | `0xAAAAAA`, cursor `not-allowed` | |
| Dark / light variants | fill `0x000000` / `0xFFFFFF` | |
| `REM` (canvas text unit) | **16** | |
| `MIN_CLICKABLE_SIZE` | **48** (`3 × REM`), source comment says 44×44 is the floor | `[MEASURED]` [13] |
| Press model | `pointerdown` → `pressed=true`; `pointerup` → fire `onpress` | fires on release, not press |
| `DOUBLE_PRESS_TIMEOUT` | **150 ms** | second press inside 150 ms = double-press |

## 5.2 Desktop bar — `LayoutDesktop`, UI canvas 1920 × 1080

`[MEASURED]` [3][4], screen positions `[DERIVED]`.

Bar geometry: `DESKTOP_BASE_SIZE = 150 × 0.9 = 135`.
`DESKTOP_BACKGROUND_WIDTH_LIST = [135×188/116, 800, 350, 135×340/116] = [218.79, 800, 350, 395.69]`,
sum **1764.48**. Container at `x = 960`, pivot `{0.5, 0}` → local origin at screen **x = 77.76**.
`y = 1080 − 135 − 10 = 935` (bar top); bar bottom **1070**, i.e. a **10-unit** gutter.

| Element | Local (x, y) | Screen (x, y) | Screen y ÷ 1080 | Draw scale |
|---|---|---|---:|---:|
| Balance meter | (400, −92.5) | (477.8, 842.5) | 0.780 | 0.8 |
| Win meter | (900, −92.5) | (977.8, 842.5) | 0.780 | 0.8 |
| Bet meter | (1400, −92.5) | (1477.8, 842.5) | 0.780 | 0.8 |
| Menu (burger) | (220, 67.5) | (297.8, 1002.5) | 0.928 | 0.8 |
| Buy bonus | (370, 67.5) | (447.8, 1002.5) | 0.928 | 0.8 |
| Autoplay | (760, 67.5) | (837.8, 1002.5) | 0.928 | 0.8 |
| **Spin / stop** | (910, 67.5) | (987.8, 1002.5) | 0.928 | 0.8 |
| Turbo | (1060, 67.5) | (1137.8, 1002.5) | 0.928 | 0.8 |
| Bet − | (1440, 67.5) | (1517.8, 1002.5) | 0.928 | 0.8 |
| Bet + | (1590, 67.5) | (1667.8, 1002.5) | 0.928 | 0.8 |

Derived spacing: **150-unit pitch** between the autoplay/spin/turbo triad and between bet ±, giving
`150 × 0.8 = 120` drawn units and a **30-unit gap**. Meter row sits **150 units above** the button
row. Spin centre lands **27.8 units right of canvas centre** — the bar is not symmetric about the
viewport, it is symmetric about its own 1764.48-unit width block.

Menu column (opens upward from the burger, `x = 298`): five buttons at
`y = 67.5 − 150 − 170·n` for `n = 3, 2, 1, 0`, plus close at `y = 67.5` — **170-unit pitch**, order
top→bottom **paytable, game rules, settings, sound, close** `[MEASURED]` [3].
Scrim while open: full-canvas black `alpha 0.5`, `onpointerup` closes.

## 5.3 Landscape bar (phone sideways) — `LayoutLandscape`, UI canvas 1920 × 1080

`[MEASURED]` [3][4], screen positions `[DERIVED]`.
`LANDSCAPE_BASE_SIZE = 150 × 1.1 = 165`. Width list `[267.41, 1000, 530.47]`, sum **1797.88**,
local origin at screen **x = 61.06**, bar `y = 1080 − 165 − 40 = 875`.

| Element | Local (x, y) | Screen (x, y) | Screen fraction (x, y) |
|---|---|---|---|
| Menu | (105, −7.5) | (166.1, 867.5) | 0.087, 0.803 |
| Buy bonus | (240, −7.5) | (301.1, 867.5) | 0.157, 0.803 |
| Balance meter | (420, 82.5) | (481.1, 957.5) | 0.251, 0.887 |
| Win meter | (910, 82.5) | (971.1, 957.5) | 0.506, 0.887 |
| Bet meter | (1400, 82.5) | (1461.1, 957.5) | 0.761, 0.887 |
| Bet − | (1580, −7.5) | (1641.1, 867.5) | 0.855, 0.803 |
| Bet + | (1715, −7.5) | (1776.1, 867.5) | 0.925, 0.803 |
| Autoplay | — | (1777.5, 400) | 0.926, 0.370 |
| **Spin / stop** | — | (1777.5, 540) | 0.926, **0.500** |
| Turbo | — | (1777.5, 680) | 0.926, 0.630 |

The landscape signature: **spin moves off the bar to a right-edge vertical stack**, dead-centre
vertically, with a **140-unit pitch**. That places it under the right thumb of a two-handed
landscape grip and clears the bottom bar for meters. Menu column when open sits at `x = 165`,
`y = 1080 − 165 − 130 = 785`, same 170-unit pitch.

## 5.4 Portrait bar — `LayoutPortrait`, UI canvas 1080 × 1920

`[MEASURED]` [3]. All positions are absolute against the 1080×1920 canvas (no pivot offset).

| Element | (x, y) | Fraction (x, y) | Notes |
|---|---|---|---|
| Win meter | (540, 1250) | 0.500, 0.651 | clamped: `y` offset = `min(drawerTween, 350)` |
| Menu | (100, 1520) | 0.093, 0.792 | in drawer |
| Autoplay | (360, 1520) | 0.333, 0.792 | in drawer |
| **Spin / stop** | (540, 1520) | **0.500**, 0.792 | in drawer |
| Turbo | (720, 1520) | 0.667, 0.792 | in drawer |
| Buy bonus | (980, 1520) | 0.907, 0.792 | in drawer |
| Balance meter | (540, 1650) | 0.500, 0.859 | in drawer |
| Bet meter **or** free-spin counter | (540, 1790) | 0.500, 0.932 | mutually exclusive |
| Bet − | (150, 1835) | 0.139, 0.956 | hidden during free spins |
| Bet + | (930, 1835) | 0.861, 0.956 | hidden during free spins |
| Drawer toggle | (980, 1815) | 0.907, 0.945 | fades in/out |

Portrait pitch: **180 units** spin↔autoplay and spin↔turbo, **260 units** autoplay↔menu.
Buttons are drawn at **scale 1.0** in portrait (no 0.8 wrapper) — full 150 units.

**Portrait drawer `[MEASURED]` [3]:**

| Property | Value |
|---|---|
| Fold translation | `y: 0 → 550` units (**28.6 %** of canvas height) |
| Drawer-button counter-translation | `y: 0 → 50` units |
| Win-meter clamp during fold | `min(drawerY, 350)` — win rides down only 350 of the 550 |
| Easing | `cubicInOut` |
| Duration | **400 ms** (Svelte `Tween` default) `[DERIVED]` [31] |
| Driven by | emitter events `drawerFold` / `drawerUnfold` / `drawerButtonShow` / `drawerButtonHide` |

The drawer is how portrait recovers reel real-estate during features: fold it and the bottom
28.6 % of the canvas frees up while spin/bet ± stay reachable.

## 5.5 Tablet (almost-square)

`[MEASURED]` [4]: `TABLET_BASE_SIZE = 150 × 1.2 = 180`; width list
`[180×188/116, 650, 350, 180×340/116] = [291.72, 650, 350, 527.59]`, sum **1819.31**, against a
1920×1920 UI canvas. Same element order as desktop; the 800-unit meter block shrinks to 650.

## 5.6 Canonical element set and z-order

`[MEASURED]` [3][5][7]

| Layer | `z-index` | Contents |
|---|---:|---|
| Background | game canvas, `-3 / -2 / -1` | backdrop, normal, feature |
| Board + frame + anticipations | canvas | reels |
| Win presentation | canvas | above reels |
| UI (pixi) | canvas | control bar, meters, game name (x=20 left), logo (x=canvasW−20 right) |
| Modal | **50** | bet menu, autoplay, paytable, rules, settings, buy-bonus, autoplay-message, error |
| Dialog | **100** | buy-bonus confirm (stacks over the buy menu) |
| Info | **150** | reserved |

Canonical control set, 11 items: `menu`, `payTable`, `gameRules`, `settings`, `soundSwitch`,
`buyBonus`, `autoSpin`, `bet(spin/stop)`, `turbo`, `decrease`, `increase` + 3 meters
(`balance`, `win`, `bet`) + `freeSpinCounter` (replaces the bet meter in portrait) + `gameName` +
`logo` + `gameVersion` (inside modals only) `[MEASURED]` [3][5].

---

# 6. Meters and number formatting

## 6.1 The three amount scales

`[MEASURED]` [11][10]

| Scale | Multiplier | Meaning |
|---|---:|---|
| API / RGS wire | **1 000 000** | `amount: 1000000` = 1.00 unit of account currency |
| Book event (math output) | **100** | `setTotalWin.amount: 100` = **1× the wagered bet**, not $1 |
| Display | 1 | `SMALLEST_FIAT_UNIT = 0.01` |

`bookEventAmountToNormalisedAmount(a) = wageredBetAmount × (a / 100)`. Wins arrive as **bet
multipliers ×100**, so a `600` book amount at a $0.50 bet renders `$3.00`. This is the mechanism
that makes the "x-bet vs absolute" toggle trivial: the x-bet value is `a / 100`, the absolute value
is `wageredBetAmount × a / 100`, from the same field `[MEASURED]` [11].

## 6.2 Formatting rules

`[MEASURED]` [11][5]

| Context | Rule | Example |
|---|---|---|
| Balance / bet / win meters | `Intl.NumberFormat` via lingui: `style:'currency'`, `minimumFractionDigits:2`, `maximumFractionDigits:2`, locale from `?lang` | `$1,234.56`, `1 234,56 €` |
| Social-casino currencies | bypass locale entirely: `XGC → "GC {v.toFixed(2)}"`, `XSC → "SC {v.toFixed(2)}"` | `GC 1500.00` |
| Bet-selector grid tiles | `abs > 999 999 → (v/1e6).toFixed(2)+"M"`; `abs > 999 → (v/1e3).toFixed(2)+"K"`; else `v.toFixed(2)` | `1.00`, `2.50K`, `1.00M` |
| Highest grid tile | replaced by the literal string **`MAX`** | |
| Win meter animation | `svelte/motion` `Tween`, **400 ms**, `linear` (no easing passed) | `[DERIVED]` [31] |
| Rounding direction | `toFixed` → half-away-from-zero at 2 dp; no floor/ceil anywhere | |
| Infinity glyph | **`∞`** (`INFINITY_MARK`), rendered at font-size 1.5 rem, line-height 1 rem, `margin-top .3rem` | |

**Two decimals always.** The SDK never truncates to whole units and never shows a "credits" meter —
`GLI-19 §4.3.5(b)` allows either credits or currency but demands the meter *state which it is*, and
that any credit↔currency toggle be "easily understood" `[MEASURED]` [27].

## 6.3 Meter layout primitive (`UiLabel`)

`[MEASURED]` [3]

| Mode | Layout |
|---|---|
| `stacked` (used by every layout) | label anchored `{0.5, 0}` at y=0; value anchored `{0.5, 0}` at `y = 45` (one `UI_BASE_FONT_SIZE`) |
| inline | label anchored `{0, 0.5}` at x=0; value anchored `{1, 0.5}` at `x = 450` (`45 × 10`) |
| `tiled` backing plate | `base_ticker` sprite, **135 × 602.5** units (`45×3` high × `326/73` aspect), `borderRadius 35`, offset `y −20` stacked / `x −90` inline |

Win meter is the only meter drawn `tiled` by default `[MEASURED]` [3].

---

# 7. Bet selector

## 7.1 Two mechanisms, one source of truth

`[MEASURED]` [10][11][5]

| Mechanism | Where | Behaviour |
|---|---|---|
| **Ladder** (`− / +`) | control bar, always visible | steps through `betAmountOptions[]` by index |
| **Grid** (`ModalBetMenu`) | modal | 15 or 18 tiles from `betMenuOptions[]`, tap to set |
| **Toggle** (`BetMenuAmountToggle`) | inside bet modal *and* buy-bonus modal | `−`/`+` at 2.5 rem, current value centred, font-size 2 rem for the glyphs |

There is **no coin-value × level matrix** in the modern Stake-Engine convention — a single flat
`betLevels[]` array from the RGS replaces the classic two-axis (coin value × bet level) selector.

## 7.2 The ladder as delivered by the RGS

`[MEASURED]` [10] — literal example values in `Authenticate.svelte`:

| Field | Wire value | Display value |
|---|---:|---:|
| `minBet` | 100 000 | **0.10** |
| `maxBet` | 1 000 000 000 | **1 000.00** |
| `stepBet` | 10 000 | **0.01** |
| `defaultBetLevel` | 1 000 000 | **1.00** |
| `betLevels[]` | array, wire units | full ladder, **≈39 rungs** |

`betAmountOptions = betLevels.map(v => v / 1e6)`. Fallback ladder when the RGS sends nothing:
`[1, 5, 25, 50, 75, 100, 200, 500, 800, 1000]` `[MEASURED]` [5].

**The grid subset `[MEASURED]` [10]:** `betMenuOptions` is `betAmountOptions` filtered by
`MOST_USED_BET_INDEXES = [0, 2, 5, 7, 10, 13, 15, 16, 20, 23, 25, 26, 28, 29, 30, 32, 36, 37, 38]`
— **19 indices**, hand-picked, non-uniform spacing that densifies at the low end (gaps 2,3,2,3,3,2,1,4,3,2,1,2,1,1,2,4,1,1). The grid then keeps
`slice(0, count-1) + slice(-1)` — always the top rung — where `count = 15` in `landscape`, **18**
everywhere else `[MEASURED]` [5].

## 7.3 Grid geometry

`[MEASURED]` [9][5]

| Property | Value |
|---|---|
| Columns | **3**; **4** when `max-height ≤ 480 px` |
| Gap | `0.75 rem` |
| Tile height | `2 rem` icon + label |
| Selected border | `2px white solid`; unselected `2px black solid` |
| Wrapper min-width | `20 rem`; `17 rem` at portrait 320–370 px; `23 rem` at landscape height 255–480 px |
| `miniSize` variant (limits) | `repeat(auto-fit, minmax(20px, 1fr))` below 500 px in either axis |
| Confirm button | full-width, `3 rem` tall, label 1 rem |

## 7.4 Clamping

`[MEASURED]` [10]: `correctBetAmount` clamps to `[0, balance / costMultiplier]`. With an active
bet mode of `type:'activate'` the cost multiplier applies, so raising the ante **lowers the maximum
selectable stake** — a UI trap worth surfacing explicitly.

---

# 8. Autoplay

## 8.1 Configuration dialog

`[MEASURED]` [5]

| Control | Options | Default |
|---|---|---|
| Number of rounds | `10, 25, 50, 75, 100, 250, 500, 1000, ∞` (9) | **`10`** |
| Rounds, `landscape` layout | `1000` removed → 8 options | `10` |
| Loss limit | `5×, 10×, 25×, 50×, 100×, ∞` of the bet amount | **`∞`** |
| Single-win limit | `5×, 10×, 25×, 50×, 100×, ∞` of the bet amount | **`∞`** |
| Advanced section | collapsed by default; `slide` transition **100 ms**; border `2px solid white`, radius `10 px` | closed |
| Advanced availability | **disabled** while the active bet mode is `type:'activate'` (ante/boost modes) | |
| Start button | full-width, 3 rem, disabled unless `betCost > 0 && betCost <= balance` | |

On start `[MEASURED]` [5]:
`autoSpinsCounter = map[roundsText]`;
`autoSpinsLossLimitAmount = betAmount × lossMultiplier`;
`autoSpinsSingleWinLimitAmount = betAmount × winMultiplier`;
if the active mode is `type:'buy'` it is **forced back to `BASE`** — you cannot autoplay a bonus buy.

Stop reasons surface through `ModalAutoSpinMessage` with three enum values:
`insufficientFunds`, `lossLimitReached`, `singleWinLimitReached` `[MEASURED]` [5].
The autoplay button doubles as the stop button: pressing it while
`autoSpinsCounter !== 0` sets the counter to 0 immediately `[MEASURED]` [3].

## 8.2 GLI-19 §4.9.2 — the functional contract

`[MEASURED]` [27]

| Clause | Requirement |
|---|---|
| a | Autoplay must be behind a switch the operator can flip per jurisdiction |
| b | May expose game wager, number of autoplay wagers, and/or total amount to wager |
| b.i | All player-defined thresholds persist for the whole autoplay run |
| b.ii | The game **shall display** the number of autoplay wagers remaining or used |
| b.iii | Autoplay **shall end automatically** and return to manual when a threshold is hit |
| c | Player must be able to terminate at the completion of the current game, always |
| d | Autoplay options **default to manual play** |

The SDK satisfies b.ii with `ButtonBetAutoSpinsCounter` drawn at the centre of the autoplay button
`[MEASURED]` [3].

## 8.3 Where autoplay is illegal

See §14. Short version: **UK, Ontario, Germany, Netherlands, Sweden** — a jurisdiction gate, not a
setting.

---

# 9. Turbo, quick spin, slam stop, space-hold

`[MEASURED]` [10][11]

| Feature | Implementation | Values |
|---|---|---|
| Turbo toggle | `stateBet.isTurbo`, persistent | `timeScale = isTurbo ? 2 : 1` — every animation runs at **2× rate = 50 % duration** |
| Turbo spin physics | `SPIN_OPTIONS_FAST` vs `SPIN_OPTIONS_DEFAULT` | preSpinSpeed **5 vs 2**, spinSpeed **5 vs 3**, bounceSizeMulti **0.05 vs 0.30** |
| Shared spin physics | both option sets | `reelSpinDelay` **145 ms**, `reelBounceBackSpeed` **0.15**, `reelSpinSpeedBeforeBounce` **4**, padding multiplier **1.2** normal / **10** anticipated |
| Slam stop | spin button becomes `STOP`; press broadcasts `stopButtonClick` | button self-disables (`stop_disabled`) until `stopButtonEnable` |
| Slam-stop side effect | forces turbo ON **non-persistently** for the remainder of the round, then restores | `updateIsTurbo(true, {persistent:false})` |
| Turbo lock | a non-persistent turbo request is ignored while `isTurboLocked` (set by the last persistent call) | |
| Space hold | `OnHotkey` `onhold` → `autoSpinsCounter = 0`, `isSpaceHold = true`, turbo ON persistent | release restores turbo to OFF |
| Space-hold side effects | autoplay button and turbo button both `disabled` while held | |
| Turbo while auto-betting | `isContinuousBet = autoSpinsCounter > 1 \|\| isSpaceHold` | |

**Regulatory note:** UKGC RTS 14E and AGCO S2.19 both ban turbo, quick spin **and** slam stop
outright — for slots since Oct 2021 in the UK, extended to all casino games 17 Jan 2025 [16][19][21].
The RGS jurisdiction payload carries three separate kill switches for exactly this:
`disabledTurbo`, `disabledSuperTurbo`, `disabledSlamstop` `[MEASURED]` [10].

---

# 10. Paytable, rules and info screens

## 10.1 Page schema

`[MEASURED]` [7] — the same structure serves `payTable[]`, `gameRules[]` and `splashScreen[]`.

```
Page   = { title: string, rows: int, columns: int, containers: Container[] }
Container = { title, text, image, imagePosition: 'left'|'top', row: int, column: int }
```

Reference `payTable` = 3 pages, `gameRules` = 3 pages:

| Array | Page | Grid | Contents |
|---|---|---|---|
| `payTable` | **PAYTABLE** | 3 × 1 | Wild behaviour; Free Spins trigger (3/4/5 scatters → 8/12/16 spins); Retrigger (3/4/5 → +4/+6/+8) |
| `payTable` | **SYMBOLS** | 5 × 3 | up to 15 tiles, each `"5 \| 10x / 4 \| 5x / 3 \| 2x"` tab-separated |
| `payTable` | **WIN WAYS** | 1 × 1 | left-to-right adjacency rule + diagram image, `imagePosition:'top'` |
| `gameRules` | **BET MODES** | 1 × 1 | RTP per mode + cost multipliers + max win, with an `rtp97.svg` badge |
| `gameRules` | **LEGAL NOTICE** | 1 × 1 | malfunction clause, connection clause, "theoretical expected return is calculated over many spins", "movement of reels are not representative of any physical device" |
| `gameRules` | **USER INTERFACE GUIDE** | 16 × 1 | one row per control: spin, stop, information, settings, pay table, auto spin, turbo, menu, close, sound, increase, decrease |

The reference **BET MODES** text is the canonical RTP disclosure shape `[MEASURED]` [7]:
base **97.0 %**; ante **1.25×** cost, 97.0 %, doubles free-spin chance; free-spins buy **100×**,
97.0 %; super spin **25×**, 97.0 %; **max win 5000× in every bet mode**.

## 10.2 What regulators require on these pages

`[MEASURED]` [27] GLI-19 §4.4.1 — the most complete published checklist:

| Clause | Requirement |
|---|---|
| a | Interface instructions, paytable and rules complete, unambiguous, not misleading |
| b | Help screens accessible **without deposited funds or a committed wager**; must describe unique bonuses, extended play, free spins, double-up, **autoplay**, countdown timers, symbol transformations, community bonuses, progressives |
| c | Min, max and other available wagers stated or derivable |
| d | **All** possible winning outcomes with payouts, for every modifier and wager option |
| e | Must state whether awards are in credits, currency or another unit |
| j | Rules for payment of awards, including treatment of coinciding outcomes (line+scatter on the same line, scatter+scatter) |
| k | Multiplier semantics — what exactly is multiplied |
| l | Symbol-availability restrictions (e.g. "only on reel 3", "only in the bonus") must be disclosed |
| m / n | Which symbols substitute (wild) and in which situations; which are scatter |
| o | Order in which pay evaluation occurs |
| q | **Any non-wager purchase option must be explained** — this is the bonus-buy disclosure clause |
| r | Any restrictive feature such as play-duration limits |

GLI-19 §4.7.2 — if RTP is displayed, the artwork must state **how it was determined** (min / max /
average), must account for skill strategy, must disclose progressive contribution, must assume the
extra wager for buy features, and if it is an *actual* RTP, must state the number of game plays and
the period `[MEASURED]` [27].

GLI-19 §4.7.3 — the top advertised award must be achievable at least once per **100 000 000** games
unless the true odds are displayed prominently `[MEASURED]` [27].

## 10.3 Modal chrome

`[MEASURED]` [9][5]

| Property | Value |
|---|---|
| Scrim | `rgba(0,0,0,0.5)` + `backdrop-filter: blur(30px)` (and `-webkit-` twin) |
| Enter transition | Svelte `blur`, **duration 300 ms**, `opacity: 0` |
| Input lock after mount | **300 ms** (`pointer-events:none` until then) — kills double-fire from the opening tap |
| Close affordances | `×` button top-right (**3 rem × 3 rem**, font-size 3 rem, weight 900), scrim click, `Escape` |
| `persistent` modals | no close button, scrim click ignored |
| Content max-width | `100%` (paytable, rules, autoplay, bet menu) or `500px` (confirm dialogs) |
| Content gap | `1 rem`, column flex, centred |
| Root font-size | **16 px**; **50 % (= 8 px)** below `500 px` viewport width |
| Scrollbar | `6 px`, thumb `#cccccc`, radius `10 px`, `scrollbar-width: thin` |
| Settings panel min-width | `360 px` ≥480 px viewport; `480 px` ≥800 px viewport |

**The 8 px root-font trick `[DERIVED]`:** every modal dimension expressed in `rem` halves below
500 px. A `3 rem` confirm button is 48 px on desktop and **24 px** on a small phone — below both the
44 px WCAG 2.5.5 floor and the SDK's own `MIN_CLICKABLE_SIZE = 48`. If you keep this rule, override
the button heights in `px` or raise the breakpoint clamp to `62.5 %` (10 px).

## 10.4 "Rules accessible at all times"

| Regime | Rule | Tag |
|---|---|---|
| MGA Dir. 2/2018 art. 8 | Game rules displayed in full **no more than one (1) click** from the page the game is played on; T&Cs likewise one click from homepage or game | `[MEASURED]` [26] |
| UKGC RTS 3A | "An explanation of the applicable rules must be easily available to the customer before they commit to gamble" | `[MEASURED]` [17] |
| UKGC RTS 3C | Must supply information sufficient for an informed decision on chances of winning: game mechanics, **house edge or margin, RTP percentage, or probability of winning events** | `[MEASURED]` [17] |
| GLI-19 §4.4.1(b) | Help accessible with **no funds and no wager** | `[MEASURED]` [27] |
| AGCO S2.15 | Game designs must be clear and truthful, not misleading on outcome determinants or speed-of-play effects | `[MEASURED]` [22] |

Practical consequence: the paytable button must be reachable from the **idle HUD in one tap**, and in
the SDK's portrait/landscape layouts it is **two** (burger → paytable). Ship a direct `i` button in
MGA-licensed builds.

---

# 11. Bonus buy menu

## 11.1 Data model

`[MEASURED]` [7] — bet modes are typed, and the type decides which pane they land in.

| Mode key | `costMultiplier` | `type` | Pane | Button label |
|---|---:|---|---|---|
| `BASE` | 1.0 | `default` | — | — |
| `ANTE` | **1.2** | `activate` | left ("boosts") | `ACTIVATE` |
| `SUPERANTE` | **5** | `activate` | left | `ACTIVATE` |
| `SUPERSPIN` | **25** | `activate` | left | `ACTIVATE` |
| `BONUS` | **100** | `buy` | right ("buys") | `BUY` |
| `SUPER` | **200** | `buy` | right | `BUY` |

`activate` modes persist until the player disables them; `buy` modes fire a single round and reset
`activeBetModeKey` to `BASE` afterwards `[MEASURED]` [3][5]. `BASE.maxWin = 8888` is carried in the
metadata for display.

Real-world spread for calibration `[OBSERVED]` [33][32]: typical buy cost **50–100×**, low tier
**25–40×**, high tier **200–500×**, extreme **2000–2500×** (Nolimit `God Mode` 2500×,
`God Mode Nightmare` 800×); intra-round "booster" purchases run **2.2× / 4× / 15× / 70×**.
Buy-mode RTP frequently differs from base — e.g. 96.03 % → 96.95 % on a 2000× buy `[OBSERVED]` [33].

## 11.2 Layout

`[MEASURED]` [5]

| Layout type | Wrapper component |
|---|---|
| `desktop`, `tablet` | `BonusContentWrapLarge` |
| `portrait` | `BonusContentWrapPortrait` |
| `landscape` | `BonusContentWrapLandscape` |

Card metrics: `min-width 155 px`, `max-width 180 px`, `padding .5 rem`, `border-radius 10 px`,
background `rgba(0,0,0,0.5)`, internal gap `.5 rem`; content order **title → description → price →
button** `[MEASURED]` [5].

Portrait auto-fit `[MEASURED]` [5]:
```
horizontalScale = canvasWidth  / (240 * maxListLength)      // 240 px per column benchmark
verticalScale   = (canvasHeight - 250) / contentHeight       // 250 px reserved for the bet toggle
scale           = min(horizontalScale, verticalScale)
if (scale < 1) { wrap translateY -4rem; bet toggle re-pinned to fixed bottom }
```

## 11.3 Confirm step

`[MEASURED]` [5]: selecting a card opens `ModalBuyBonusConfirm` at `zIndex.dialog = 100` over the
buy menu at `zIndex.modal = 50`, `maxWidth 500px`, showing `text.title` and `text.dialog` verbatim,
with a single `CONFIRM` button (3 rem). Closing the dialog returns to the buy menu, not to the game.
Confirming an `activate` mode also resets both autoplay limits to `∞`.

**A confirm step is mandatory in practice** — the buy is a single irreversible 100–2500× wager.

---

# 12. Settings and sound

`[MEASURED]` [5]

| Control | Binding |
|---|---|
| Master volume | `stateSound.volumeValueMaster` |
| Music volume | `stateSound.volumeValueMusic` |
| SFX volume | `stateSound.volumeValueSoundEffect` |
| Quick mute | separate `ButtonSoundSwitch` in the burger menu |

Three independent buses, no per-bus mute, no "reduce animation" or "hide intro" toggle in the
reference build. No language selector — language is a launch URL param (`?lang=`), with `br → pt`
aliasing `[MEASURED]` [10].

---

# 13. Game history and round verification

## 13.1 Replay mode in the SDK

`[MEASURED]` [10][11]

Launch URL contract:

| Param | Play mode | Replay mode |
|---|---|---|
| `sessionID` | required | — |
| `rgs_url` | required | required |
| `lang` | optional, default `en` | optional |
| `currency`, `device`, `social`, `demo` | optional | — |
| `replay` | — | `true` |
| `game`, `version`, `mode`, `event`, `amount` | — | all required |

Endpoint: `GET {rgs_url}/bet/replay/{game}/{version}/{mode}/{event}`.
`stateUi.config.mode` flips to `'replay'`, which the UI components read to suppress betting controls
(`UIReplay.svelte`) `[MEASURED]` [3][10].

Round identity fields available for a verification screen `[MEASURED]` [10]:
`betID`, `amount`, `payout`, `payoutMultiplier`, `active`, `mode`, `event`, `state[]`.

## 13.2 What the round-verification screen must show

GLI-19 §4.14 `[MEASURED]` [27]:

| Clause | Field |
|---|---|
| §4.14.1 | The facility must **clearly indicate it is a replay** of a previous game |
| a | Date and time played |
| b | Denomination (multi-denom games) |
| c | Final outcome display, graphical or clear text |
| d | Funds available at start and/or end of play |
| e | Total wagered, incl. incentive credits |
| f | Total won, incl. incentive credits, prizes, progressives |
| g | **Any non-wager purchase** between start and end of play (bonus buy) |
| h | Rake / commission / fees |
| i | Results of any player choices |
| j | Results of intermediate phases (double-up, bonus) |
| k | Progressive-award indication |
| §4.14.3 | Bonus/feature recall must reflect **at least the last 50 events**, each with its outcome, win or lose |

GLI-19 §4.3.4(e) — the *live* HUD must keep showing the last completed game's outcome, amount won
and wager options **until the next game starts, wagers change, or the player exits**; it may clear
early only if the same data is reachable under Game Recall `[MEASURED]` [27].

## 13.3 History retention

| Regime | Requirement | Tag |
|---|---|---|
| UKGC RTS 1B | ≥ **3 months** of account history without contacting the operator; **12 months** on request | `[MEASURED]` [15] |
| MGA Dir. 2/2018 art. 18A(4)(b) | Gambling history for the immediately preceding **six (6) months**, readily available; entire history on request | `[MEASURED]` [26] |
| Denmark | DGA online access to latest **12 months**; a further **48 months** on digitally readable media | `[OBSERVED]` [25] |
| GLI-19 A.4.7 | Chat and email logs **90 days** or as the regulator requires | `[MEASURED]` [27] |

---

# 14. Compliance matrix

## 14.1 By market — the controls that must not exist

| Market | Autoplay | Turbo / quick spin / slam stop | Min. round duration | Max stake / spin | Bonus buy | Multi-game | Celebrate ≤ stake |
|---|---|---|---:|---:|---|---|---|
| **UK** (UKGC) | **Banned**, all gaming incl. bingo — RTS 8A | **Banned**, all casino — RTS 14E | **2.5 s** slots (14D) / **5 s** other casino (14G) | **£5** (25+), **£2** (18–24) | **Not permitted** — removal via aggregator notices, no numbered RTS clause | Banned — RTS 14C | Banned — RTS 14F |
| **Ontario** (AGCO) | **Banned** for slots — S2.16 | **Banned** for slots — S2.19 | **2.5 s** — S2.18 | — | not addressed in the game-design standards | — | Banned — S2.20 |
| **Germany** (GlüStV 2021) | **Banned** (`Automatikspiel`) — §22a | — | **5 s** — §22a | **€1.00** — §22a | — | 1-minute cross-vertical cool-off | — |
| **Netherlands** (KSA) | **Banned** (2025 enforcement sweep; games re-inspected before relisting) | — | — | — | **Banned** (2024) | — | — |
| **Sweden** (Spelinspektionen) | **Banned** for slots | — | — | — | under consultation | — | — |
| **Denmark** (Spillemyndigheden) | not explicit | — | **3 s** — EO 682 §35(5) | — | — | — | SCP.07.03 bans obscured losses / misleading near-miss | 
| **Malta** (MGA) | permitted; art. 18A(1) lets autoplay time be excluded from the alert clock **only on player opt-in** | — | — | — | — | — | — |

Tags: UK rows `[MEASURED]` [14][16][17][18][19][20], except the bonus-buy row `[OBSERVED]` [34][35].
Ontario `[MEASURED]` [21][22]. Germany `[MEASURED]` [23]. Netherlands `[OBSERVED]` [24].
Sweden `[OBSERVED]`. Denmark `[OBSERVED]` [25]. Malta `[MEASURED]` [26].

## 14.2 By market — the elements that must be present

| Requirement | UK | Ontario | Malta | Denmark | Germany |
|---|---|---|---|---|---|
| RTP / house edge / win probability disclosed | RTS 3C — "RTP **or** house edge **or** probability" | — | min RTP **85 %** (art. 21/22) | publish theoretical RTP (SCP.07.03) | — |
| Game rules reachable | RTS 3A "easily available before commit" | S2.15 | **≤ 1 click** (art. 8) | — | — |
| Real-time clock on screen | RTS 13A (client must show time-of-day or elapsed time in full-screen apps) | S2.22 "means to track the passage of time" | art. 18A(5) — full-screen games **require a real-time clock at all times** + an exit facility | EO 682 §17 — clock on site, easily visible at all times | — |
| Elapsed session time | RTS 13C — displayed **for the duration** of the session, in "seconds, minutes and hours" | S2.22 | via 18A alert | — | — |
| Net position | RTS 2E — all casino except P2P poker, in account currency | S2.21 — slots, **in CAD** | — | — | — |
| Live balance counter | RTS 1A | — | art. 18A(4)(a) — auto-updating **real-time** balance visible at all times | — | — |
| Reality check / session alert | RTS 13B — must be **acknowledged** to clear; positioned at game end; no new game or autoplay until acknowledged | operator tools | art. 18A(1)-(3) — player-set interval, **suspends play**, shows time played + wagered + win/loss, requires confirm, offers "end session" | — | — |
| Panic / instant self-block | — | — | — | — | §6i(3) — clearly labelled, immediately accessible, **24 h** block, no confirmation prompt |
| Deposit limits | RTS 12A (24 h / 7 d / monthly), 12D (**24 h** cooling-off on increases, immediate on decreases), 12E (limit-setting is the default choice) | — | art. 16 time/session limits | — | §6c — **€1 000/month** cross-operator via LUGAS |
| RG / helpline links | LCCP 3.3.1 | — | art. 18A(4)(c)(d) + one-click RG page | ROFUS link on all player-facing surfaces | OASIS |

`[MEASURED]` [14]–[23][25][26].

## 14.3 Reality-check interval options in production

`[OBSERVED]` [34]: operators expose **15 / 30 / 45 / 60 / 90 / 120 min**; the common set is
**15, 30, 60, 90**; Lottoland ships **30 / 60 / 120** with a **30 min default**. There is no
regulator-mandated fixed interval in the UK — the mandate is that the check exists, that the player
sets it, and that it must be acknowledged (RTS 13B) `[MEASURED]` [15].

## 14.4 The jurisdiction flag contract

`[MEASURED]` [10] — `POST /wallet/authenticate` returns `config.jurisdiction`:

| Flag | Type | Gate |
|---|---|---|
| `socialCasino` | bool | GC/SC currency mode, no real-money strings |
| `disabledFullscreen` | bool | suppress fullscreen request |
| `disabledTurbo` | bool | hide the turbo button |
| `disabledSuperTurbo` | bool | hide the 2nd-stage turbo |
| `disabledAutoplay` | bool | hide the autoplay button and modal |
| `disabledSlamstop` | bool | spin button never becomes STOP |
| `disabledSpacebar` | bool | unbind `Space` hotkey and space-hold |
| `disabledBuyFeature` | bool | hide the buy-bonus button and modal |
| `displayNetPosition` | bool | render a net-position meter |
| `displayRTP` | bool | render an RTP readout in the HUD |
| `displaySessionTimer` | bool | render an elapsed-time readout |
| `minimumRoundDuration` | number | floor the round length (2500 / 3000 / 5000) |

**Findings that matter `[MEASURED]` [10]:**
1. The reference `stateConfig` defaults are all `false` / `0`, and `Authenticate.svelte` **overwrites
   the whole object** with the server value — a missing `jurisdiction` key sets it to `undefined`
   and every downstream read throws. Guard it.
2. `grep -rn "jurisdiction"` across the entire SDK returns **four** hits: the type, the schema, the
   default state, and the assignment. **Not one component reads a single flag.** The compliance
   layer is a contract you must wire yourself; nothing is enforced out of the box.
3. `minimumRoundDuration` is a plain number with no unit annotation and no consumer. Treat it as
   **milliseconds** and enforce it as a floor between `bet` broadcasts.

---

# 15. Mobile

## 15.1 Orientation strategy

`[MEASURED]` [2][3]: the Stake-Engine convention is **no rotate prompt**. Portrait is a first-class
layout with its own canvas (1080×1920), its own control arrangement and its own drawer. The
`layoutType` switch is continuous and re-renders on every resize via `svelte/reactivity/window`.

| Strategy | When it applies | Tag |
|---|---|---|
| Dual-layout (portrait + landscape both native) | modern default; what the SDK does | `[MEASURED]` [2][3] |
| Rotate-prompt overlay | legacy; needed only if you ship a single canvas | `[OBSERVED]` [29] |
| 90° canvas rotation ("couch mode") | rotates the whole stage in portrait; avoids the prompt but breaks DOM modals | `[OBSERVED]` [29] |

`Screen Orientation API `lock()` is unavailable on iPhone Safari and the PWA manifest
`"orientation"` key is ignored there — a lock-based strategy cannot work on iOS `[MEASURED]` [28].

## 15.2 Safe-area insets

`[MEASURED]` [28] — CSS points, `viewport-fit=cover` required.

| Device class | Portrait T / B / sides | Landscape T / B / sides |
|---|---|---|
| No notch (SE, 6S–8) | 20 / 0 / 0 | 0 / 0 / 0 |
| Notch gen 1 (X, XS, 11 Pro) | 44 / 34 / 0 | 0 / 21 / **44** |
| Notch gen 2 (12–14, 14 Plus) | 47 / 34 / 0 | 0 / 21 / **47** |
| Dynamic Island (14 Pro–16, 16 Plus) | 59 / 34 / 0 | 0 / 21 / **59** |
| Dynamic Island large (16 Pro, 16 Pro Max) | 62 / 34 / 0 | 0 / 21 / **62** |

Required meta: `<meta name="viewport" content="width=device-width, initial-scale=1.0,
maximum-scale=1.0, user-scalable=no, viewport-fit=cover">` `[MEASURED]` [28].

Three traps `[MEASURED]` [28]:
- `height: 100vh` works from cold start; `height: 100%` **breaks `viewport-fit=cover` entirely**;
  `100dvh` fails on PWA cold start until the device is rotated.
- There is a **touch dead zone along the top edge in landscape** that `env(safe-area-inset-top)`
  reports as `0px`. Keep a **≥ 20 px** buffer from the top edge in landscape regardless.
- `env()` values are not stable at first paint: probe at **100 ms, 500 ms, 1000 ms**, and re-probe
  **≥ 300 ms** after `orientationchange` on iOS 17+.

Applied to the SDK layouts `[DERIVED]`: landscape puts the spin stack at `x/1920 = 0.926`. On a
14 Pro Max in landscape the right inset is 59 pt of a 932 pt width = **6.3 %**, and the UI canvas
scales by `min(932/1920, 430/1080) = 0.3981`, so the spin button centre lands
`1777.5 × 0.3981 = 707.7` pt from the canvas left edge — and the canvas is letterboxed to
`1920 × 0.3981 = 764.4` pt wide, centred, so the button sits **56.7 pt from the canvas right edge**
with a 75 px button. It overlaps the Dynamic Island inset. **Inset the landscape right cluster by at
least 62 pt, or move it to `x = 1580`.**

## 15.3 Touch targets

| Standard | Minimum | Tag |
|---|---:|---|
| WCAG 2.5.5 Target Size (Enhanced), AAA | **44 × 44 CSS px** | `[MEASURED]` [29] |
| WCAG 2.5.8 Target Size (Minimum), AA | **24 × 24 CSS px** | `[MEASURED]` [29] |
| Apple HIG | **44 × 44 pt** | `[OBSERVED]` [29] |
| Material Design | **48 × 48 dp** | `[OBSERVED]` [29] |
| Stake Engine `MIN_CLICKABLE_SIZE` | **48 px** (comment cites 44) | `[MEASURED]` [13] |

**The 1080-unit portrait canvas is calibrated to WCAG AAA `[DERIVED]`:**
a 150-unit button at viewport width `W` renders `150 × W/1080 = W/7.2` CSS px.
`W = 320` → **44.44 px**. The narrowest viewport the SDK's own CSS acknowledges is 320 px
(`OptionsGrid` media query), so the portrait control row hits 44 px exactly at the floor and clears
it everywhere above.

| Viewport (portrait) | UI scale | 150-unit button | 180-unit pitch | Gap |
|---|---:|---:|---:|---:|
| 320 × 568 | 0.2963 | **44.4 px** | 53.3 px | 8.9 px |
| 375 × 667 (SE) | 0.3472 | **52.1 px** | 62.5 px | 10.4 px |
| 393 × 852 (14 Pro) | 0.3639 | **54.6 px** | 65.5 px | 10.9 px |
| 430 × 932 (14 Pro Max) | 0.3981 | **59.7 px** | 71.7 px | 11.9 px |

`[DERIVED]`, scale = `min(W/1080, H/1920)`.

## 15.4 Renderer settings

`[MEASURED]` [12]

```
PIXI.Application.init({
  autoDensity: true,          backgroundAlpha: 0,
  antialias: true,            multiView: false,
  clearBeforeRender: true,    hello: true,
  preference: 'webgpu',       powerPreference: 'high-performance',
  resolution: devicePixelRatio,   // NOT clamped
  resizeTo: window,
})
renderer.events.autoPreventDefault = false
renderer.canvas.style.touchAction = 'auto'
```

`resolution: devicePixelRatio` is **unclamped**. On a 16 Pro Max (DPR 3, 1320×2868 native) the
combined canvas budget of **256 MB** on iOS is at risk, and WebGL resize leaks accumulate toward a
~1.25 GB crash threshold `[MEASURED]` [28]. Clamp to **2**.

---

# 16. Transition timing summary

| Transition | Duration | Easing | Tag |
|---|---:|---|---|
| DOM loader fade-out | **400 ms** | linear | `[DERIVED]` [6][31] |
| DOM loader brand hold | **2000 ms** | — | `[MEASURED]` [6] |
| Canvas `FadeContainer` (loading ↔ press ↔ transition) | **400 ms** | linear | `[DERIVED]` [2][31] |
| Modal enter (`blur`) | **300 ms** | cubic-in-out | `[MEASURED]` [9] |
| Modal input lock after mount | **300 ms** | — | `[MEASURED]` [9] |
| Autoplay "Advanced" expand (`slide`) | **100 ms** | cubic-in-out | `[MEASURED]` [5] |
| Autoplay-advanced scroll-into-view | **100 ms** (matches the slide) | — | `[MEASURED]` [5] |
| Portrait drawer fold/unfold | **400 ms** | `cubicInOut` | `[MEASURED]` [3] + `[DERIVED]` [31] |
| Win-meter count-up | **400 ms** | linear | `[DERIVED]` [3][31] |
| Double-press window | **150 ms** | — | `[MEASURED]` [3] |
| Reel stop stagger | **145 ms** | — | `[MEASURED]` [11] |
| Turbo time compression | `timeScale 2` → **50 % of every duration** | — | `[MEASURED]` [10] |
| Loading-screen logo Spine | `timeScale 3` | — | `[MEASURED]` [8] |

---

# 17. Anti-patterns found in the reference build

`[MEASURED]` unless noted — these are real defects to fix, not style opinions.

| # | Issue | Evidence | Fix |
|---|---|---|---|
| 1 | Jurisdiction flags parsed and never read | grep returns 4 hits, zero consumers [10] | wire all 12 flags before any regulated launch |
| 2 | `stateConfig.jurisdiction = data?.config?.jurisdiction` with no fallback | [10] | `?? DEFAULT_JURISDICTION` |
| 3 | Root font-size halves to 8 px below 500 px, shrinking every `rem`-sized modal control below 44 px | [5] | clamp to `62.5 %` or size buttons in px |
| 4 | Loading progress is per-asset (3.85 % steps at 26 assets) | [12] | aggregate byte progress or ease the display value |
| 5 | Two chained brand loaders cost 4800 ms before first tap | [6][7] | ship one |
| 6 | `resolution: devicePixelRatio` unclamped | [12] | `Math.min(devicePixelRatio, 2)` |
| 7 | Landscape spin cluster at `x/1920 = 0.926` collides with 59–62 pt Dynamic Island insets | `[DERIVED]` [3][28] | inset ≥ 62 pt |
| 8 | Paytable is two taps away on mobile (burger → paytable) | [3] | MGA needs one click; add a direct `i` |
| 9 | Raising an `activate` bet mode silently lowers max selectable stake | [10] | surface the clamp |
| 10 | `minimumRoundDuration` has no unit and no consumer | [10] | define ms, enforce between `bet` broadcasts |

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "designCanvas": {
    "game": {
      "desktop":   { "w": 1422, "h": 800,  "ratio": 1.7775 },
      "landscape": { "w": 1600, "h": 900,  "ratio": 1.7778 },
      "portrait":  { "w": 800,  "h": 1422, "ratio": 0.5627 },
      "tablet":    { "w": 1000, "h": 1000, "ratio": 1.0000 }
    },
    "ui": {
      "desktop":   { "w": 1920, "h": 1080 },
      "landscape": { "w": 1920, "h": 1080 },
      "portrait":  { "w": 1080, "h": 1920 },
      "tablet":    { "w": 1920, "h": 1920 }
    },
    "fitMode": "contain-min",
    "anchor": 0.5
  },

  "layoutBreakpoints": {
    "ratioWideSquareMin": 1.3,
    "ratioNarrowSquareMax": 0.8,
    "sizeSmallMobileMaxPx": 375,
    "sizeMobileMaxPx": 480,
    "sizeTabletMaxPx": 820,
    "sizeLargeTabletMaxPx": 1024,
    "sizeMetric": "min(innerWidth, innerHeight)"
  },

  "board": {
    "symbolSizeUnits": 120,
    "cols": 5, "rows": 3,
    "boardWidthUnits": 600, "boardHeightUnits": 360,
    "centeredInGameCanvas": true,
    "widthFractionByLayout":  { "desktop": 0.4219, "landscape": 0.3750, "portrait": 0.7500, "tablet": 0.6000 },
    "heightFractionByLayout": { "desktop": 0.4500, "landscape": 0.4000, "portrait": 0.2532, "tablet": 0.3600 }
  },

  "uiButton": {
    "baseSizeUnits": 150,
    "baseFontSizeUnits": 45,
    "labelFontSizeUnits": 40.5,
    "labelFontWeight": 600,
    "activeBorderPx": 10,
    "disabledTintHex": "0xAAAAAA",
    "darkFillHex": "0x000000",
    "lightFillHex": "0xFFFFFF",
    "remUnits": 16,
    "minClickableSizePx": 48,
    "wcagAaaTargetPx": 44,
    "wcagAaTargetPx": 24,
    "appleHigPt": 44,
    "materialDp": 48,
    "firesOn": "pointerup",
    "doublePressWindowMs": 150
  },

  "layoutDesktop": {
    "baseSizeUnits": 135,
    "backgroundWidthUnits": [218.79, 800, 350, 395.69],
    "backgroundWidthSumUnits": 1764.48,
    "barTopY": 935, "barBottomGutterUnits": 10,
    "localOriginScreenX": 77.76,
    "buttonDrawScale": 0.8,
    "buttonPitchUnits": 150,
    "meterRowOffsetUnits": -160,
    "menuColumnPitchUnits": 170,
    "menuColumnX": 298,
    "screenX": { "balance": 477.8, "win": 977.8, "bet": 1477.8, "menu": 297.8, "buyBonus": 447.8, "autoSpin": 837.8, "spin": 987.8, "turbo": 1137.8, "betMinus": 1517.8, "betPlus": 1667.8 },
    "screenY": { "meters": 842.5, "buttons": 1002.5 }
  },

  "layoutLandscape": {
    "baseSizeUnits": 165,
    "backgroundWidthUnits": [267.41, 1000, 530.47],
    "backgroundWidthSumUnits": 1797.88,
    "barTopY": 875, "localOriginScreenX": 61.06,
    "buttonDrawScale": 0.8,
    "rightClusterX": 1777.5,
    "rightClusterPitchUnits": 140,
    "rightClusterY": { "autoSpin": 400, "spin": 540, "turbo": 680 },
    "screenX": { "menu": 166.1, "buyBonus": 301.1, "balance": 481.1, "win": 971.1, "bet": 1461.1, "betMinus": 1641.1, "betPlus": 1776.1 },
    "screenY": { "buttons": 867.5, "meters": 957.5 },
    "safeAreaRightInsetRecommendedPt": 62
  },

  "layoutPortrait": {
    "buttonDrawScale": 1.0,
    "rowY": 1520,
    "rowX": { "menu": 100, "autoSpin": 360, "spin": 540, "turbo": 720, "buyBonus": 980 },
    "pitchSpinToSideUnits": 180,
    "pitchSideToOuterUnits": 260,
    "balanceY": 1650, "winY": 1250, "betLabelY": 1790,
    "betStepY": 1835, "betStepX": [150, 930],
    "drawerButtonXY": [980, 1815],
    "drawerFoldYUnits": 550,
    "drawerButtonFoldYUnits": 50,
    "winClampYUnits": 350,
    "drawerEasing": "cubicInOut",
    "drawerDurationMs": 400
  },

  "layoutTablet": {
    "baseSizeUnits": 180,
    "backgroundWidthUnits": [291.72, 650, 350, 527.59],
    "backgroundWidthSumUnits": 1819.31
  },

  "loading": {
    "domLoaderZIndex": 999,
    "domLoaderMaxWidthPx": 400,
    "domLoaderBackgroundHex": "#041721",
    "domLoaderHoldMs": 2000,
    "domLoaderFadeOutMs": 400,
    "loaderCount": 1,
    "canvasLogoSpineTimeScale": 3.0,
    "canvasLogoWidthUnits": 300,
    "progressBarSourcePx": [1967, 346],
    "progressBarDrawScale": 0.2,
    "progressBarSizeUnits": [393.4, 69.2],
    "progressBarOffsetY": 250,
    "progressGranularity": "perAsset",
    "pressToContinueSpriteUnits": [800, 134],
    "pressToContinueHitArea": "fullCanvas",
    "pressToContinueHitAlpha": 0.001,
    "pressToContinueHotkey": "Space",
    "audioUnlockEvent": "pointerup",
    "minTimeToPlayableMs": 4800
  },

  "modal": {
    "zIndexModal": 50, "zIndexDialog": 100, "zIndexInfo": 150,
    "scrimRgba": "rgba(0,0,0,0.5)",
    "backdropBlurPx": 30,
    "enterTransition": "blur",
    "enterDurationMs": 300,
    "inputLockAfterMountMs": 300,
    "closeButtonRem": 3,
    "closeGlyph": "×",
    "contentMaxWidth": ["100%", "500px"],
    "contentGapRem": 1,
    "rootFontSizePx": 16,
    "rootFontSizeBelow500pxPercent": 50,
    "rootFontSizeRecommendedBelow500pxPercent": 62.5,
    "scrollbarPx": 6,
    "scrollbarThumbHex": "#cccccc",
    "settingsMinWidthPx": { "gte480": 360, "gte800": 480 }
  },

  "amounts": {
    "apiAmountMultiplier": 1000000,
    "bookAmountMultiplier": 100,
    "smallestFiatUnit": 0.01,
    "displayMinFractionDigits": 2,
    "displayMaxFractionDigits": 2,
    "displayStyle": "currency",
    "noLocalisationCurrencies": { "XGC": "GC", "XSC": "SC" },
    "gridFormatMillionThreshold": 999999,
    "gridFormatThousandThreshold": 999,
    "gridMaxTileLabel": "MAX",
    "infinityMark": "∞",
    "winCounterTweenMs": 400,
    "xBetFromBookAmount": "bookAmount / 100",
    "absoluteFromBookAmount": "wageredBetAmount * bookAmount / 100"
  },

  "bet": {
    "wireMinBet": 100000, "wireMaxBet": 1000000000,
    "wireStepBet": 10000, "wireDefaultBetLevel": 1000000,
    "displayMinBet": 0.10, "displayMaxBet": 1000.00,
    "displayStepBet": 0.01, "displayDefaultBet": 1.00,
    "fallbackLadder": [1, 5, 25, 50, 75, 100, 200, 500, 800, 1000],
    "mostUsedBetIndexes": [0,2,5,7,10,13,15,16,20,23,25,26,28,29,30,32,36,37,38],
    "gridTileCountDefault": 18,
    "gridTileCountLandscape": 15,
    "gridColumns": 3,
    "gridColumnsShortViewport": 4,
    "gridShortViewportMaxHeightPx": 480,
    "gridGapRem": 0.75,
    "gridWrapperMinWidthRem": 20,
    "gridWrapperMinWidthRemPortraitNarrow": 17,
    "gridWrapperMinWidthRemLandscapeShort": 23,
    "selectedBorder": "2px white solid",
    "unselectedBorder": "2px black solid",
    "clampFormula": "min(value, balance / costMultiplier)"
  },

  "autoplay": {
    "roundOptions": [10, 25, 50, 75, 100, 250, 500, 1000, "INF"],
    "roundOptionsLandscape": [10, 25, 50, 75, 100, 250, 500, "INF"],
    "roundDefault": 10,
    "lossLimitMultipliers": [5, 10, 25, 50, 100, "INF"],
    "singleWinLimitMultipliers": [5, 10, 25, 50, 100, "INF"],
    "lossLimitDefault": "INF",
    "singleWinLimitDefault": "INF",
    "advancedSlideMs": 100,
    "advancedDisabledWhenBetModeType": "activate",
    "buyModeForcedToBaseOnStart": true,
    "stopReasons": ["insufficientFunds", "lossLimitReached", "singleWinLimitReached"],
    "counterRenderedOnButton": true
  },

  "turbo": {
    "timeScaleNormal": 1,
    "timeScaleTurbo": 2,
    "spinOptionsDefault": { "reelPreSpinSpeed": 2, "reelSpinSpeed": 3, "reelBounceSizeMulti": 0.30 },
    "spinOptionsFast":    { "reelPreSpinSpeed": 5, "reelSpinSpeed": 5, "reelBounceSizeMulti": 0.05 },
    "spinOptionsShared":  { "reelBounceBackSpeed": 0.15, "reelSpinSpeedBeforeBounce": 4, "reelPaddingMultiplierNormal": 1.2, "reelPaddingMultiplierAnticipated": 10, "reelSpinDelayMs": 145 },
    "slamStopForcesTurboNonPersistent": true,
    "spaceHoldForcesTurboPersistent": true,
    "spaceHoldZeroesAutoplayCounter": true
  },

  "betModes": {
    "BASE":      { "costMultiplier": 1.0, "type": "default",  "maxWinX": 8888 },
    "ANTE":      { "costMultiplier": 1.2, "type": "activate" },
    "SUPERANTE": { "costMultiplier": 5,   "type": "activate" },
    "SUPERSPIN": { "costMultiplier": 25,  "type": "activate" },
    "BONUS":     { "costMultiplier": 100, "type": "buy" },
    "SUPER":     { "costMultiplier": 200, "type": "buy" },
    "marketBuyPriceRangeX": { "low": [25, 40], "typical": [50, 100], "high": [200, 500], "extreme": [2000, 2500] },
    "cardMinWidthPx": 155, "cardMaxWidthPx": 180,
    "cardRadiusPx": 10, "cardBackgroundRgba": "rgba(0,0,0,0.5)",
    "portraitColumnBenchmarkPx": 240,
    "portraitReservedBottomPx": 250,
    "confirmDialogMaxWidthPx": 500
  },

  "infoScreens": {
    "pageSchema": ["title", "rows", "columns", "containers[]"],
    "containerSchema": ["title", "text", "image", "imagePosition", "row", "column"],
    "payTablePages": ["PAYTABLE", "SYMBOLS", "WIN WAYS"],
    "gameRulesPages": ["BET MODES", "LEGAL NOTICE", "USER INTERFACE GUIDE"],
    "splashScreenArrayExists": true,
    "symbolGrid": { "rows": 5, "columns": 3 },
    "uiGuideRows": 16,
    "referenceRtpPercent": 97.0,
    "referenceMaxWinX": 5000,
    "gliTopAwardOddsFloor": 100000000
  },

  "history": {
    "replayEndpoint": "/bet/replay/{game}/{version}/{mode}/{event}",
    "replayUrlParams": ["replay", "amount", "game", "mode", "version", "event"],
    "playUrlParams": ["sessionID", "rgs_url", "lang", "currency", "device", "social", "demo"],
    "roundFields": ["betID", "amount", "payout", "payoutMultiplier", "active", "mode", "event", "state"],
    "gliBonusEventRecallMin": 50,
    "retentionMonths": { "ukgcSelfService": 3, "ukgcOnRequest": 12, "mgaSelfService": 6, "denmarkOnline": 12, "denmarkArchive": 48 },
    "gliChatLogDays": 90
  },

  "jurisdictionFlags": {
    "socialCasino": false, "disabledFullscreen": false, "disabledTurbo": false,
    "disabledSuperTurbo": false, "disabledAutoplay": false, "disabledSlamstop": false,
    "disabledSpacebar": false, "disabledBuyFeature": false, "displayNetPosition": false,
    "displayRTP": false, "displaySessionTimer": false, "minimumRoundDurationMs": 0
  },

  "marketRules": {
    "UK":          { "autoplay": false, "turbo": false, "slamStop": false, "minRoundMs": 2500, "maxStakeGbp": 5, "maxStakeGbp18to24": 2, "bonusBuy": false, "multiGame": false, "celebrateSubStake": false, "netPosition": true, "elapsedTime": true, "realityCheck": true },
    "Ontario":     { "autoplay": false, "turbo": false, "slamStop": false, "minRoundMs": 2500, "netPosition": true, "netPositionCurrency": "CAD", "timeTracking": true, "celebrateSubStake": false },
    "Germany":     { "autoplay": false, "minRoundMs": 5000, "maxStakeEur": 1, "monthlyDepositCapEur": 1000, "panicButtonBlockHours": 24, "progressiveJackpots": false, "crossVerticalCooldownSec": 60 },
    "Netherlands": { "autoplay": false, "bonusBuy": false, "affordabilityCheckEurPerMonth": 700, "affordabilityCheckEurPerMonthUnder24": 300 },
    "Sweden":      { "autoplay": false },
    "Denmark":     { "minRoundMs": 3000, "clockVisible": true, "publishTheoreticalRtp": true },
    "Malta":       { "gameRulesMaxClicks": 1, "minRtpPercent": 85, "realTimeClockFullScreen": true, "liveBalanceCounter": true, "sessionAlertPlayerSet": true, "historyMonths": 6 }
  },

  "realityCheck": {
    "commonIntervalMinutes": [15, 30, 45, 60, 90, 120],
    "typicalDefaultMinutes": 30,
    "mustSuspendPlay": true,
    "mustRequireAcknowledgement": true,
    "mustOfferEndSession": true,
    "mustShowTimePlayed": true,
    "mustShowWagered": true,
    "mustShowWinLoss": true
  },

  "mobile": {
    "viewportMeta": "width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover",
    "heightRule": "100vh",
    "safeAreaPortraitTopPt": { "none": 20, "notch1": 44, "notch2": 47, "island": 59, "islandLarge": 62 },
    "safeAreaPortraitBottomPt": 34,
    "safeAreaLandscapeSidePt": { "none": 0, "notch1": 44, "notch2": 47, "island": 59, "islandLarge": 62 },
    "safeAreaLandscapeBottomPt": 21,
    "landscapeTopDeadZoneBufferPx": 20,
    "envProbeDelaysMs": [100, 500, 1000],
    "orientationChangeReprobeMs": 300,
    "rotatePrompt": false,
    "orientationLockAvailableOnIphone": false,
    "canvasMemoryCapMb": 256,
    "devicePixelRatioClamp": 2
  },

  "renderer": {
    "autoDensity": true, "backgroundAlpha": 0, "antialias": true, "multiView": false,
    "clearBeforeRender": true, "preference": "webgpu", "powerPreference": "high-performance",
    "resizeTo": "window", "autoPreventDefault": false, "canvasTouchAction": "auto"
  },

  "transitionsMs": {
    "domLoaderFade": 400,
    "canvasFadeContainer": 400,
    "modalEnterBlur": 300,
    "modalInputLock": 300,
    "autoplayAdvancedSlide": 100,
    "portraitDrawer": 400,
    "winCounter": 400,
    "doublePressWindow": 150,
    "reelStopStagger": 145
  }
}
```

## GAPS

- **`minimumRoundDuration` unit.** The RGS schema types it as a bare `number` with no unit, no
  default other than `0`, and zero consumers in the SDK [10]. Milliseconds is the only value
  consistent with the 2500/3000/5000 regulatory floors, but this is inference. Settled by: an RGS
  integration doc, or a live `authenticate` response from a UK/Ontario-configured operator.
- **UK bonus-buy prohibition instrument and date.** Sources give three incompatible stories: a 2019
  UKGC action, aggregator take-down notices with "no specific time frame" [35], and a "June 2026
  ruling" from an affiliate page [34]. There is no numbered RTS clause banning feature buy — RTS 14A
  (chasing losses) and RTS 14C are the plausible hooks. Settled by: the UKGC's own consultation
  response or a licence-condition citation.
- **Sweden's autoplay ban status.** Reported as a rule change in trade press but I could not reach
  the Spelinspektionen regulation text or a SIFS reference. Settled by: the SIFS instrument number
  and its in-force date.
- **Swedish "real-time RTP display" claim.** One aggregator source claims Sweden mandates real-time
  RTP display and bans multiple RTP configurations. Unverified against Spelinspektionen text.
- **Ontario RTP-display requirement.** AGCO's game-design standards S2.15–S2.22 contain no RTP
  disclosure clause in the text I could read [21][22]; affiliate sources claim "RTP in a single
  click". Settled by: the full Registrar's Standards PDF, Theme 2 and Theme 3.
- **Reality-check default intervals as a regulatory floor.** UK mandates existence + acknowledgement
  (RTS 13B) but I found no mandated interval. The 15/30/60/90 set is operator practice [34], not law.
- **Splash-screen hold and skip timings.** The SDK reserves `splashScreen[]` but ships it empty [7].
  No provider publishes a hold duration. Every splash timing in §3 is convention, not measurement —
  settled by PTS-timed capture of real launches (see `references/_corpus/01-CAPTURE-PROTOCOL.md`).
- **Svelte `Tween` default duration.** The transition defaults (400 ms) are documented [31]; the
  `Tween` class defaults are not stated in the docs page I fetched. Every "400 ms" tagged `[DERIVED]`
  for `Tween` rests on Svelte's transition convention. Settled by: reading `svelte/src/motion` source.
- **Per-provider control-bar geometry.** All coordinates in §5 come from one open-source SDK. I have
  no measured bar geometry for Hacksaw, Nolimit, Pragmatic, Push or Relax. Settled by: pixel-measuring
  the corpus recordings at known viewport sizes.
- **`disabledSuperTurbo` semantics.** The flag exists; no "super turbo" control exists anywhere in
  the SDK [10]. Presumably a second, faster turbo stage. Unconfirmed.
- **Net-position meter design.** `displayNetPosition` is a flag with no component. No measured layout
  for where a net-position readout goes in any of the four layouts.
- **Belgium, Romania, Italy, Spain, Greece.** Not researched this session; the §14 matrix is
  incomplete for those markets.

---

## Sources

1. **StakeEngine `web-sdk`** — repository root, monorepo structure (`apps/` × 6, `packages/` × 29),
   TurboRepo, Svelte 5 + PixiJS 8 + XState + Howler — https://github.com/StakeEngine/web-sdk
2. **`packages/utils-layout/src/createLayout.svelte.ts`** — `CANVAS_RATIO_TYPE_BREAK_POINTS`
   (1.3 / 0.8), `CANVAS_SIZE_TYPE_BREAK_POINTS` (375 / 480 / 820 / 1024),
   `STANDARD_MAIN_SIZES_MAP` (1920×1080 / 1920×1920 / 1920×1080 / 1080×1920), `layoutType`,
   `isStacked`, contain-fit `createMainLayout`, `showLoadingScreen` —
   https://raw.githubusercontent.com/StakeEngine/web-sdk/main/packages/utils-layout/src/createLayout.svelte.ts
3. **`packages/components-ui-pixi/src/components/`** — `LayoutDesktop.svelte`,
   `LayoutLandscape.svelte`, `LayoutPortrait.svelte`, `LayoutTablet.svelte`, `ButtonBet.svelte`,
   `ButtonBetProvider.svelte`, `ButtonAutoSpin.svelte`, `ButtonTurbo.svelte`, `UiButton.svelte`,
   `UiLabel.svelte`, `LabelWin.svelte`, `UiDoublePress.svelte` (150 ms) —
   https://github.com/StakeEngine/web-sdk/tree/main/packages/components-ui-pixi/src/components
4. **`packages/components-ui-pixi/src/constants.ts`** — `UI_BASE_SIZE 150`, `UI_BASE_FONT_SIZE 45`,
   `DESKTOP_BASE_SIZE 135`, `PORTRAIT_BASE_SIZE 198`, `LANDSCAPE_BASE_SIZE 165`,
   `TABLET_BASE_SIZE 180`, background width lists —
   https://raw.githubusercontent.com/StakeEngine/web-sdk/main/packages/components-ui-pixi/src/constants.ts
5. **`packages/components-ui-html/src/components/`** — `ModalAutoSpin`, `AutoSpinsOptions`,
   `AutoSpinsAdvanced` (100 ms slide), `AutoSpinsLossLimit`, `AutoSpinsStartButton`, `ModalBetMenu`,
   `BetMenuAmountGrid` (15/18, K/M formatting), `BetMenuAmountToggle`, `ModalBuyBonus`, `BonusCard`,
   `BonusContentWrapPortrait`, `ModalPayTable`, `ModalGameRules`, `ModalSettings`, `Modals`,
   `global.scss` —
   https://github.com/StakeEngine/web-sdk/tree/main/packages/components-ui-html/src/components
6. **`packages/components-shared/src/components/LoaderBase.svelte` + `LoaderStakeEngine.svelte`** —
   `MAX_WIDTH 400`, `#041721`, `FINISH_ONCE_TIMEOUT 2000`, `z-index 999`, `transition:fade` —
   https://github.com/StakeEngine/web-sdk/tree/main/packages/components-shared/src/components
7. **`packages/state-shared/src/constants.ts`** — `DEFAULT_BET_MODE_META` (BASE/ANTE/SUPERANTE/
   SUPERSPIN/BONUS/SUPER at 1.0/1.2/5/25/100/200, `maxWin 8888`), `DEFAULT_GAME_RULE_META`
   (`payTable[]`, `gameRules[]`, `splashScreen[]`, page/container schema, RTP 97.0 %, max win 5000×,
   legal notice text, 16-row UI guide) —
   https://raw.githubusercontent.com/StakeEngine/web-sdk/main/packages/state-shared/src/constants.ts
8. **`apps/lines/src/components/`** — `Game.svelte` (mount order, `<Sound />` after loading screen
   with the Chrome-autoplay comment), `LoadingScreen.svelte` (Spine `title_screen` timeScale 3,
   width 300, progress bar 1967×346 ×0.2 at y+250), `PressToContinue.svelte` (800×134, Space,
   `OnPressFullScreen`), `TransitionAnimation.svelte` (Spine at 1.7× canvas height) —
   https://github.com/StakeEngine/web-sdk/tree/main/apps/lines/src/components
9. **`packages/components-shared/src/components/Popup.svelte` + `OptionsGrid.svelte`** —
   `blur` 300 ms, 300 ms input lock, `rgba(0,0,0,0.5)` + `backdrop-filter blur(30px)`, 3 rem close
   button, Escape close; grid 3/4 columns, 0.75 rem gap, 20/17/23 rem min-widths, `miniSize` —
   https://github.com/StakeEngine/web-sdk/tree/main/packages/components-shared/src/components
10. **`packages/state-shared/src/` + `packages/rgs-fetcher/src/schema.ts` +
    `packages/components-shared/src/components/Authenticate.svelte`** — `stateBet`, `stateUi`
    (autoplay 10–1000/∞, limits 5–100×/∞), `stateConfig.jurisdiction` (12 flags),
    `stateModal` (9 modal types), `stateUrl` (13 launch params), `ConfigObject`
    (`betLevels`, `minBet 100000`, `maxBet 1000000000`, `stepBet 10000`, `defaultBetLevel 1000000`),
    `RoundDetailObject`, `timeScale`, `correctBetAmount`, `isTurboLocked` —
    https://github.com/StakeEngine/web-sdk/tree/main/packages/state-shared/src
11. **`packages/utils-shared/amount.ts` + `packages/constants-shared/bet.ts` + `zIndex.ts` +
    `apps/lines/src/game/constants.ts` + `stateLayout.ts`** — `API_AMOUNT_MULTIPLIER 1000000`,
    `BOOK_AMOUNT_MULTIPLIER 100`, `SMALLEST_FIAT_UNIT 0.01`, `MOST_USED_BET_INDEXES` (19 entries),
    `numberToCurrencyString` (Intl, 2 dp, XGC/XSC bypass), zIndex 50/100/150,
    `SYMBOL_SIZE 120`, `BOARD_SIZES 600×360`, `SPIN_OPTIONS_DEFAULT/FAST`, `reelSpinDelay 145`,
    `mainSizesMap` 1422×800 / 1600×900 / 800×1422 / 1000×1000 —
    https://github.com/StakeEngine/web-sdk/tree/main/packages
12. **`packages/pixi-svelte/src/lib/components/InitialiseApplication.svelte` +
    `AssetsLoader.svelte`** — PIXI init options (`resolution: devicePixelRatio`, `preference webgpu`,
    `autoDensity`, `resizeTo window`, `autoPreventDefault false`, `touchAction auto`), per-asset
    progress `counter / assetNameList.length × 100`, preload/postload split —
    https://github.com/StakeEngine/web-sdk/tree/main/packages/pixi-svelte/src/lib/components
13. **`packages/pixi-svelte/src/lib/utils.svelte.ts`** — `REM = 16`,
    `MIN_CLICKABLE_SIZE = 3 * REM` with the comment "44 x 44 is minimum clickable size" —
    https://raw.githubusercontent.com/StakeEngine/web-sdk/main/packages/pixi-svelte/src/lib/utils.svelte.ts
14. **UKGC — RTS 14 Responsible product design** (14A chasing losses; 14B no withdrawal cancel;
    14C no simultaneous play; 14D **2.5 s** slots + release-and-depress; 14E turbo/quick-spin/
    slam-stop prohibited; 14F no celebration of a return ≤ total stake; 14G **5 s** other casino) —
    https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design
15. **UKGC RTS explorer (gamingcompliance.io)** — RTS 1A balance display, 1B **3 months** / **12
    months** history, 1C net deposits, 2A, 2E net position, 3A/3C/3D, 8A, 12A/12D/12E (**24 h**
    cooling-off), 13A/13B/13C — https://gamingcompliance.io/ukgc/remote-technical-standards/
16. **UKGC — RTS 8 Autoplay functionality** — "The gambling system must require a customer to commit
    to each game cycle individually"; applies to all gaming incl. bingo; P2P-poker blinds exception;
    last updated 21 Jan 2025 —
    https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-8-autoplay-functionality
17. **UKGC — RTS 3 Rules, game descriptions and the likelihood of winning** — 3A rules easily
    available before commitment; 3B in-play state; 3C house edge **or** RTP **or** probability;
    3D prizes/payouts —
    https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning
18. **Wiggin LLP — "Remote game design changes: taking effect 17 January 2025"** — per-requirement
    breakdown of RTS 8, 14C, 14E, 14F, 14G, 2E, 13C and their product scopes —
    https://www.wiggin.co.uk/insight/remote-game-design-changes-taking-effect-17-january-2025/
19. **Harris Hagan — "Reminder: Changes to remote games design requirements come into force on
    17 January 2025"** — verbatim wording of RTS 2E, 13C ("seconds, minutes and hours"), 14C, 14E,
    14F, 14G, 8A; ISO 27001:2022 audit change 31 Oct 2024 —
    https://www.harrishagan.com/reminder-changes-to-remote-games-design-requirements-come-into-force-on-17-january-2025/
20. **gov.uk / UKGC — online slot stake limits** — **£5** per spin from 9 April 2025 (25+),
    **£2** per spin from 21 May 2025 (18–24) —
    https://gov.uk/government/news/new-2-maximum-stake-for-under-25s-playing-online-slots
21. **AGCO — Game Design and Features** — S2.16 no autoplay for slots; S2.18 **2.5 s** minimum game
    cycle with release-and-depress; S2.19 no turbo/quick spin/slam stop; S2.20 no win-associated
    audio/visual for returns ≤ last total wagered; S2.21 net position in CAD; S2.22 time tracking —
    https://www.agco.ca/en/responsibilities-and-resources/game-design-and-features
22. **AGCO Standards Explorer (gamingcompliance.io)** — S2.15 clear, non-misleading game design
    including speed-of-play effects — https://gamingcompliance.io/agco/
23. **GlüStV 2021 (Staatsvertrag zur Neuregulierung des Glücksspielwesens), full text** — §6i(3)
    Panikknopf → **24 Stunden** block, no confirmation; §6i(1) automated early-detection system;
    §6i(2) Safe-Server; §22a virtuelle Automatenspiele: **1 Euro je Spielvorgang**, **fünf Sekunden**
    minimum, `Automatikspiel` prohibited, jackpots prohibited; §6c **1 000 Euro** monthly deposit
    cap — https://bravors.brandenburg.de/vertraege/gluestv_2021
24. **Gambling Insider / Yogonet — KSA autoplay crackdown (Netherlands)** — autoplay banned, letters
    to all providers, games re-inspected before relisting —
    https://www.gamblinginsider.com/news/28597/ksa-cracks-down-on-online-gambling-autoplay-in-the-netherlands
25. **Spillemyndigheden Standards Explorer (gamingcompliance.io)** — EO 682 §35(5) **3 seconds**
    minimum between executions; EO 682 §17 clock available and easily visible at all times;
    SCP.07.03 publish theoretical RTP, display stake/win in real currency, no misleading near-miss;
    ROFUS link on all player-facing surfaces — https://gamingcompliance.io/denmark/
26. **MGA — Directive 2 of 2018, Player Protection Directive, V3 January 2023** (PDF, 25 pp,
    text-extracted) — art. 6(2)/8 one-click T&Cs and game rules; art. 18A(1)-(3) pop-up alert at a
    player-set interval that suspends play, shows time played + wagered + wins/losses, requires
    confirmation and offers "end session", with the autoplay-time exclusion as strict opt-in;
    art. 18A(4)(a) real-time auto-updating balance visible at all times; 18A(4)(b) **6 months**
    history; 18A(5) full-screen games require a **real-time clock at all times** plus an exit
    facility; art. 21/22 minimum RTP **85 %** —
    https://www.mga.org.mt/app/uploads/Directive-2-of-2018-Player-Protection-Directive.pdf
27. **GLI-19 Standards for Interactive Gaming Systems, Version 3.0 (2024)** (PDF, 115 pp,
    text-extracted) — §4.3.4 information to be displayed incl. last-completed-game persistence;
    §4.3.5 credit meter and the credits↔currency toggle rule; §4.4.1(a)–(r) game information,
    artwork and help-screen checklist incl. (b) help without funds/wager and (q) non-wager purchase
    disclosure; §4.7.2 RTP display conditions; §4.7.3 top-award odds ≥ 1 in **100 000 000**;
    §4.9.2(a)–(d) autoplay contract; §4.14.1–4.14.3 game recall incl. **50** bonus events;
    A.4.7 **90-day** chat/email logs; A.5.1–A.5.2 gaming-rules content —
    https://gaminglabs.com/wp-content/uploads/2024/06/GLI-19-Interactive-Gaming-Systems-v3.0.pdf
28. **iPhone PWA / web-game field guide (safe areas, viewport, memory)** — per-model safe-area inset
    tables in pt (portrait 20/44/47/59/62 top, 34 bottom; landscape 0 top, 21 bottom, 44/47/59/62
    sides), `viewport-fit=cover` meta, `100vh` vs `100%` vs `100dvh`, undocumented landscape top
    touch dead zone with a 20 px buffer recommendation, env() probe delays 100/500/1000 ms and
    300 ms post-`orientationchange`, no Fullscreen API and no orientation lock on iPhone, 256 MB
    combined canvas cap, ~1.25 GB WebGL resize-leak crash threshold, DPR cap 2 —
    https://gist.github.com/fozzedout/5e77925381991a9570151550992baf14
29. **WCAG 2.5.5 Target Size (Enhanced, AAA) = 44 × 44 CSS px; WCAG 2.5.8 (Minimum, AA) = 24 × 24;
    Apple HIG 44 pt; Material 48 dp** —
    https://silktide.com/accessibility-guide/the-wcag-standard/2-5/input-modalities/2-5-5-target-size-enhanced/
30. **Chrome for Developers — "Web Audio, Autoplay Policy and Games"** — `AudioContext` starts
    `suspended` without a user gesture; `resume()` must be called from a gesture handler; iOS Safari
    requires a `touchend` that is not part of a drag —
    https://developer.chrome.com/blog/web-audio-autoplay
31. **Svelte 5 — `svelte/transition` docs** — `fade`, `blur`, `slide`, `fly`, `scale` default
    `duration: 400`, `delay: 0`; `fade` easing `linear`, the others `cubicInOut` —
    https://svelte.dev/docs/svelte/svelte-transition
32. **Nolimit City — Kill Em All game page** — RTP 96.06 %, max win **11 916 x bet**, max-win
    probability 1 in 350 000, hit frequency 16.74 %, min/max bet €0.20 / €100.00, reel layout 1-1-1,
    release 20-05-2025, buy prices: God Mode **2500×**, God Mode Nightmare **800×**, and in-round
    boosters at **2.2× / 4× / 15× / 70×** — https://nolimitcity.com/games/kill-em-all
33. **Bonus-buy pricing and RTP-variance survey** — typical **50–100×**, low **25–40×**, high
    **200–500×**, extreme to **2000×**; multi-tier menus at 100× / 200× / 400×; buy-mode RTP can
    differ from base (96.03 % → 96.95 % on a 2000× buy) —
    https://www.sportsline.com/casinos/bonus-buy-slots-what-they-cost-what-they-pay-whether-theyre-worth-it/
34. **Reality-check interval survey (operator practice)** — 15 / 30 / 45 / 60 / 90 / 120 min sets;
    Lottoland 30 / 60 / 120 with a 30 min default; BetMGM 15 / 30 / 60 / 90; pop-up shows session
    duration plus balance or net win/loss and pauses play —
    https://www.igaming.com/igamingcare/reality-checks/
35. **Bigwinboard — UKGC and the bonus-buy feature** — UKGC notifying game aggregators to remove all
    slots offering a direct bonus purchase; "no specific time frame … has been given" —
    https://www.bigwinboard.com/ukgc-set-to-ban-the-bonus-buy-feature/
36. **Stake Engine Web SDK docs — UI page** — `components-ui-pixi` vs `components-ui-html` split,
    stated feature set (auto gaming, turbo mode, bonus button, responsiveness), the explicit
    "treat as an example, build your own UI" guidance —
    https://stakeengine.github.io/math-sdk/fe_docs/ui/
