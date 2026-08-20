# 02 — Production pipeline: asset manifest, reskin boundary, AI generation, QA gates, time budget

Process spec for taking a theme brief to a shippable themed slot with a 2–3 person team, without art or
audio becoming the critical path. Every row is a number that goes into a build sheet, a validator, or a
schedule.

Confidence tags:
`[MEASURED]` read this session from a spec, SDK source file, official doc, or open-source repo ·
`[OBSERVED]` from published production descriptions or frame/sample analysis ·
`[DERIVED]` computed by me, arithmetic shown ·
`[ESTIMATE]` informed guess — never treat as fact.

Primary hard evidence fetched this session: **StakeEngine `web-sdk`** (open source; PixiJS 8 + Svelte 5 +
XState + Howler; 5 reference slot apps) — `constants.ts` [1], `assets.ts` [2], `sound.ts` [3],
`winLevelMap.ts` [4], `config.ts` [5], **11 real `.atlas` / spritesheet page headers** [6], and the decoded
**`sounds.json` audiosprite map** [7]. Plus: PixiJS AssetPack TexturePacker defaults [8], `msdf-bmfont-xml`
defaults [9], `rembg` `bg.py` signature defaults [10], `audiosprite` defaults [11], Spine pricing/licence
tiers [12], UKGC RTS 14 [13], ElevenLabs SFX API [14], BiRefNet-vs-rembg benchmarks [15], Real-ESRGAN /
Topaz [16], LoRA training parameter surveys [17], Sprite Sheet Diffusion (arXiv 2412.03685) [18], Game-Ace
slot art production spec & timeline [19][20], Web Audio procedural SFX recipes [21], game loudness
targets [22], Stake Engine RGS math file format [23], Nano Banana Pro / reference-image consistency [24],
industry slot build cost/timeline surveys [25].

Sibling docs in this skill that this one depends on: `references/feel/04-sound-design-and-audio-layering.md`
[26] and `references/feel/05-animation-tech-spritesheets-spine-pixi.md` [27].

---

# 1. The complete asset manifest

## 1.1 Measured inventory — what a real 5×3 modern slot actually ships

Every row below is a header line read out of the reference game's own atlas files this session
`[MEASURED]` [6]. **None of these pages is power-of-two.** All are WebP except the reel frame.

| Page file | Dimensions | Pixels | Regions | Contents |
|---|---:|---:|---:|---|
| `symbols.webp` | **1032 × 1032** | 1 065 024 | **81** | h1–h5, l1–l4 skeleton parts |
| `symbols2.webp` | **1969 × 1222** | 2 406 118 | **247** | M (multiplier) + S (scatter) parts, sparkles, rays, gems |
| `symbols3.webp` | **1606 × 1564** | 2 511 784 | **31** | W (wild) + `explosion` (13-part `symbexpl_01…13`) |
| `big_wins.webp` | **680 × 1017** | 691 560 | **17** | 5 tier wordmarks + glows, 3 particles, radial, 2 rays, win_count |
| `fs_screen.webp` | **1744 × 1243** | 2 167 792 | **8** | FS intro/outro frame, counter frame, radials |
| `mm_bg.webp` | **2028 × 1439** | 2 918 292 | **18** | animated background: base, cart, shine, 4 dust, 2 fireflies, 9 lanterns + glow |
| `anticipation.webp` | **1140 × 1036** | 1 181 040 | **19** | dust, frames, glows, rocks, sparks |
| `reelhouse_glow.webp` | **1913 × 977** | 1 869 001 | **3** | REEL_GLOW, particle, alpha mask |
| `transition.webp` | **1219 × 1042** | 1 270 198 | **15** | 4 dust, 8 rocks, sparks |
| `reels_frame.png` | **1791 × 1909** | 3 419 019 | **8** | frame_bg 937×806, frame_edge 981×854, frame_fade 876×752, FS counter 444×335, multiplier 464×298, tumble 1153×296, tumble-win 400×108, pressanywhere_fade 1024×103 |
| `symbolsStatic.webp` | **386 × 1645** | 634 970 | **17** | flat fallbacks, see §1.3 |
| **11 pages measured** | | **20 134 798** | **469** | |

| Derived total | Value | Working |
|---|---:|---|
| Mean page area | **1 830 436 px** ≈ a 1353² page | 20 134 798 / 11 `[DERIVED]` |
| RGBA8888 resident, these 11 pages | **76.81 MiB** | 20 134 798 × 4 B `[DERIVED]` |
| ASTC 6×6 (3.556 bit/px) resident, these 11 | **8.53 MiB** | × 0.4444 B/px `[DERIVED]` |
| ETC2 RGBA (8 bit/px), these 11 | **19.20 MiB** | × 1 B/px `[DERIVED]` |
| Full manifest is **26** pages [2]; extrapolate at the mean | **47 591 336 px → 181.6 MiB RGBA / 20.2 MiB ASTC 6×6 / 45.4 MiB ETC2** | 26 × 1 830 436 `[DERIVED]` |

**The single most important number in this doc:** the reference game's texture set is **181.6 MiB
uncompressed** and **20.2 MiB at ASTC 6×6**. Shipping raw RGBA is a **1.8× overrun** against a ~100 MB
budget-Android texture ceiling; shipping GPU-compressed is a **5× margin**. Compressed textures are not
an optimisation, they are the ship/no-ship line `[DERIVED]` [27].

| Class | Count | Source |
|---|---:|---|
| Spine atlases (texture pages backing skeletons) | **14** | `[MEASURED]` [2] |
| Spine skeletons inside those atlases | **20** | `[MEASURED]` [2] |
| Plain sprite sheets / single textures | **8** | `[MEASURED]` [2] |
| BMFont sets | **4** (`mm_gold`, `miningfont_gold_blur`, `mm_silver`, `mm_purple`) | `[MEASURED]` [2] |
| **Total texture pages** | **26** | `[MEASURED]` [2] |
| Audio sprites in one sheet | **52** | `[MEASURED]` [7] |
| Audio names declared in the type union | **51** | `[MEASURED]` [3] |
| **Orphan cue (in the sheet, not wired)** | **1** — `tumble_win_5` | `[DERIVED]` [3][7] |
| Symbols on the strip | **12** (h1–h5, l1–l4, W, S, M) | `[MEASURED]` [1][5] |
| Win-presentation tiers | **10** | `[MEASURED]` [4] |
| Spine export scale, every atlas entry | **2** (`@2x`) | `[MEASURED]` [2] |

Industry cross-check `[OBSERVED]` [19][20]: a commercial slot is quoted at **100+ individual assets**,
symbol sets of **9–12 items** at **256²–512² per state**, backgrounds at **1920×1080 base with
1080×1920 portrait adaptations**, **3 background parallax layers**, **3 UI states per control**, idle
loops of **2–5 s**, transitions of **a few hundred ms to ~2 s**. Every one of those matches the measured
reference within tolerance — the reference is a representative target, not an outlier.

## 1.2 The geometry contract every asset dimension derives from

`[MEASURED]` [1] unless noted. These fix every pixel size below.

| Constant | `lines` app | `cluster` app | Notes |
|---|---:|---:|---|
| `SYMBOL_SIZE` (logical cell, CSS px) | **120** | **80** | DPR-independent |
| `BOARD_DIMENSIONS` | **5 × 3** | 7 × 7 | |
| `BOARD_SIZES` | **600 × 360** | 560 × 560 | `SYMBOL_SIZE × dims` |
| `REEL_PADDING` | **0.53** | **0.53** | fraction of a cell |
| `BACKGROUND_RATIO` | **2039 / 1000 = 2.039** | same | |
| `PORTRAIT_BACKGROUND_RATIO` | **1242 / 2208 = 0.5625** | same | exactly 9:16 |
| `DESKTOP_MAIN_SIZES` | **1422 × 800** (ratio 1.7775) | 1422 × 800 | |
| `LANDSCAPE_MAIN_SIZES` | **1600 × 900** (1.7778) | 1600 × 900 | |
| `PORTRAIT_MAIN_SIZES` | **800 × 1422** (0.5627) | 800 × 1422 | |
| `MOTION_BLUR_VELOCITY` | **31** | — | |
| `zIndexes.background` | backdrop **−3**, normal **−2**, feature **−1** | — | |
| `HIGH_SYMBOLS` | `['H1','H2','H3','H4','H5']` | — | |
| `SCATTER_LAND_SOUND_MAP` | 1→5 → `sfx_scatter_stop_1…5` | — | |

Spin physics, both apps `[MEASURED]` [1]:

| Key | Normal | Fast/turbo |
|---|---:|---:|
| `reelSpinDelay` (stop stagger, ms) | **145** | **145** |
| `reelPreSpinSpeed` | 2 | **5** |
| `reelSpinSpeed` | 3 | **5** |
| `reelSpinSpeedBeforeBounce` | 4 | 4 |
| `reelBounceSizeMulti` (overshoot, × cell) | **0.30** | **0.05** |
| `reelBounceBackSpeed` | 0.15 | 0.15 |
| `reelPaddingMultiplierNormal` | 1.2 | 1.2 |
| `reelPaddingMultiplierAnticipated` | **10** | 10 |
| `symbolFallInSpeed` / `Interval` (cluster) | 3.5 / **30 ms** | 7 / **0 ms** |
| `symbolFallOutSpeed` / `Interval` (cluster) | 3.5 / **20 ms** | 7 / 0 |

**Derived authoring rule `[DERIVED]`:** turbo raises travel speed (3→5) and collapses overshoot
(0.30→0.05) but **leaves `reelBounceBackSpeed` and the 145 ms stagger untouched**. Turbo removes the
settle; it does not accelerate the choreography. Copy this exactly.

## 1.3 Symbol set — count, sizes, animated/static split

Measured source-image sizes from `symbolsStatic.json` (`meta.scale = 1`, page 386 × 1645) `[MEASURED]` [6]:

| Frame | Source px | Frame | Source px |
|---|---:|---|---:|
| `h1.webp` | 200 × 200 | `l1.webp` | 200 × 175 |
| `h2.webp` | 200 × 199 | `l2.webp` | 172 × 159 |
| `h3.webp` | 200 × 188 | `l3.webp` | 166 × 171 |
| `h4.webp` | 190 × 194 | `l4.webp` | 155 × 173 |
| `h5.webp` | 189 × 192 | `w.png` | 195 × 195 |
| `s.png` | 189 × 190 | `explodedW.png` | 188 × 159 |
| `m1_2x.png` / `m1_4x.png` | 182 × 190 | `m2_5x.png` / `m2_7x.png` | 200 × 193 |
| `m3_10x.png` | 200 × 192 | | |

**The authoring ratio, measured `[DERIVED]`:** the largest symbol source edge is **200 px** against a
**120 px** logical cell → **1.667 × cell**. At `SYMBOL_SIZE 120` and a 0.9 draw scale (108 CSS px) on a
DPR-2 phone the screen demand is 216 device px; the shipped texture is 200 px, i.e. **0.93× of peak
demand** — the reference deliberately under-provisions by 7 % rather than pay for @2x everywhere.

> **Rule: symbol texture edge = `round(1.667 × cellPx)`.** 120-cell → 200 px. 80-cell (cluster) → 133 px.
> 160-cell (portrait-first 5×3) → 267 px. Generate at 4× that and Lanczos down (§3.3).

| Slot | ID | Class | Ship px | Generate px | Draw × cell | Rig | Clips | Tag |
|---|---|---|---:|---:|---:|---|---|---|
| 1–5 | `h1…h5` | high pay | **200²** | 800² | 0.90 | Spine skeleton, 12–24 bones | `idle` `land` `win` `destroy` | `[MEASURED]` [2][6] |
| 6–9 | `l1…l4` | low pay / royals | **~170²** | 680² | 0.90 | Spine skeleton, 6–12 bones | same 4 | `[MEASURED]` [2][6] |
| 10 | `W` | wild | **195²** (+ `explodedW` 188×159) | 780² | 1.00 | Spine, 18–30 bones | `idle` `land` `expand` `explode` | `[MEASURED]` [2][6] |
| 11 | `S` | scatter | **190²**, drawn oversize | 760² | 1.00 | Spine, 18–30 bones | `idle` `land` `win` `anticipate` | `[MEASURED]` [2][6] |
| 12 | `M` | multiplier badge | **3 art tiers** (`m1` 2×/4×, `m2` 5×/7×, `m3` 10×) at 182–200² | 800² | 0.30 badge | Spine, 8–14 bones | `land` `update` `reset` `apply` | `[MEASURED]` [6] |
| — | `explosion` | shared destroy FX | 13 parts on `symbols3` | — | — | Spine, 6 bones | `explode` | `[MEASURED]` [2][6] |
| — | `symbolsStatic` | flat fallback ×17 | one **386 × 1645** page | — | — | plain sheet | none | `[MEASURED]` [6] |

**Multiplier art tiering is a copyable trick `[MEASURED]` [6]:** five multiplier values (2×, 4×, 5×, 7×,
10×) share **three** art bodies. Value text is a separate region. A theme therefore authors 3 badge
bodies, not 5 — and adding a 15× or 25× value costs **0 new art**.

**Animated vs static — the decision table `[DERIVED]` [27]:**

| Policy | Symbols animated | Atlas cost | Verdict |
|---|---:|---|---|
| All 12 as **30-frame sheets** @200² | 12 | `12 × 30 × 40 000 = 14.4 Mpx` for *win only*; ×4 clips ≈ **57.6 Mpx ≈ 14 pages** at the measured 1.83 Mpx mean | **reject** |
| All 12 as **Spine skeletons** | 12 | **3 pages** (`symbols`, `symbols2`, `symbols3`) = 5.98 Mpx | **ship this** `[MEASURED]` [6] |
| Statics + generic pulse | 0 | 1 page | **build blocker** — never ship |

The reference ships **12 of 12 as Spine** *and* a static sheet. The static sheet is the spin-blur /
placeholder layer, not the presentation layer. The correct split is **12 rigged + 12 flat duplicates**,
not "some animated, some static."

Frame counts if a clip must be a sheet, authored at **30 fps** (`AnimatedSprite.animationSpeed = 0.5`)
`[DERIVED]` [27]:

| Clip | Duration | Frames @30 | Pack as |
|---|---:|---:|---|
| `land` | 180–260 ms | **6–8** | sheet OK |
| `land`, turbo | 40–100 ms | 2–3 | sheet OK |
| `win` one-shot | 800–1200 ms | 24–36 | **Spine** |
| `idle` loop, low pay | 2000–3000 ms | 60–90 | **Spine** |
| `idle` loop, character | 3000–5000 ms | 90–150 | **Spine** |
| `destroy` (tumble) | 250–400 ms | 8–12 | sheet OK |

Hard cutover: **> 40 frames @30 fps (> 1.33 s of one-shot) ⇒ Spine, not a sheet.** Industry idle-loop
convention is **2–5 s** `[OBSERVED]` [19], which is 60–150 frames — always Spine.

## 1.4 Backgrounds and their layers

| Layer | ID | Dimensions | Format | Parallax | Motion | Tag |
|---|---|---|---|---:|---|---|
| 0 — sky / far | `bg_far` | **2048 × 1024** landscape · **1152 × 2048** portrait | KTX2, no alpha | 0.00 | static or 20 s hue drift | `[ESTIMATE]`, industry base 1920×1080 / 1080×1920 [19] |
| 1 — mid scenery | `bg_mid` | 1024 × 1024 | KTX2 + alpha | 0.15 | 8–16 s loop | `[ESTIMATE]` |
| 2 — near props | `bg_near` | 1024 × 1024 | KTX2 + alpha | 0.35 | 4–8 s loop | `[ESTIMATE]` |
| 3 — animated foreground | `mm_bg` | **2028 × 1439** Spine page, **18 regions** | Spine + atlas | 0.50 | continuous | `[MEASURED]` [6] |
| 4 — feature variant | `mm_bg_feature` | 1 Spine page | Spine | 0.50 | continuous | `[MEASURED]` [2] |
| 5 — vignette / grade | engine-generic | 8 × 8 gradient stretched | tint + alpha, **no per-theme art** | — | — | `[DERIVED]` |

The measured `mm_bg` region list — `bg_base`, `bg_cart_add`, `bg_cart_shine`, `bg_particles1`,
`bg_shovel_add`, `dust1–4`, `firefly_1–2`, `lantern_1–9`, `lantern_glow` — is the template: **1 base
plate + 4 additive accents + 4 dust sprites + 2 creatures + 9 repeated light instances + 1 glow**
`[MEASURED]` [6]. Nine lanterns is **one** texture region instanced nine times with different
phase — the cheapest way to make a background look hand-built.

**Aspect maths `[DERIVED]`:** required landscape background aspect is **2.039**, canvas is **1.7775**.
`2.039 / 1.7775 = 1.147` → **14.7 % horizontal overscan**, i.e. **7.35 % bleed per side** containing
nothing load-bearing. A 2048 × 1024 POT page (aspect 2.000) loses **1.9 %** of that bleed — acceptable.
Portrait `1152 × 2048` is exactly 0.5625 and is multiple-of-four but not POT, which is fine: **no page
in the measured reference is POT** and all use `filter: Linear,Linear` with `ClampToEdge`, i.e. no
mipmaps and no repeat wrap `[MEASURED]` [6].

Safe-area rule `[DERIVED]`: **no background detail inside the outer 7 % of any edge**, and nothing the
player must read behind the 600 × 360 board rect.

## 1.5 Frame, reel housing and marquee art

| Piece | ID | Measured size | Type | Tag |
|---|---|---|---|---|
| Reel housing plate | `frame_bg` | **937 × 806** | region on `reels_frame.png` (1791 × 1909) | `[MEASURED]` [6] |
| Housing edge / bevel | `frame_edge` | **981 × 854** | region | `[MEASURED]` [6] |
| Housing inner fade | `frame_fade` | **876 × 752** | region | `[MEASURED]` [6] |
| FS counter frame | `Frame_FSCounter` | **444 × 335** | region (also on `fs_screen`) | `[MEASURED]` [6] |
| Multiplier frame | `Frame_Multiplier` | **464 × 298** | region | `[MEASURED]` [6] |
| Tumble banner | `Frame_Tumble` | **1153 × 296** | region | `[MEASURED]` [6] |
| Tumble win chip | `Frame_TumbleWin` | **400 × 108** | region | `[MEASURED]` [6] |
| Press-anywhere strip | `pressanywhere_fade` | **1024 × 103** | region | `[MEASURED]` [6] |
| Housing glow | `reelhouse_glow` | **1913 × 977** page, **3 regions** | Spine (`in`/`loop`/`out`) | `[MEASURED]` [6] |
| Anticipation dressing | `anticipation` | **1140 × 1036** page, **19 regions** | Spine | `[MEASURED]` [6] |
| Screen transition | `transition` | **1219 × 1042** page, **15 regions** | Spine | `[MEASURED]` [6] |
| FS intro/outro | `fs_screen` | **1744 × 1243** page, **8 regions**, 3 skeletons | Spine | `[MEASURED]` [2][6] |
| Big-win banner | `big_wins` | **680 × 1017** page, **17 regions**, 5 tiers × (word + glow) | Spine, intro/idle/outro | `[MEASURED]` [6] |
| Pay / info frame | `payFrame.png` | single texture | sprite | `[MEASURED]` [2] |
| Progress bar | `progressBar` | region set, preload bundle | sprite sheet | `[MEASURED]` [2] |

**The banner page is 680 × 1017 for all five win tiers.** Five wordmarks + five glows + shared particles
and rays fit in **0.69 Mpx** — 38 % of one mean page `[MEASURED]` [6]. Do not give each tier its own page.

**Marquee light-chase spec** `[ESTIMATE]`, anchored to the measured 145 ms stagger [1]: `N` bulbs, chase
period **1200 ms**, per-bulb phase offset `1200/N` ms, duty **35 %**, brightness ramp `power2.inOut`
**90 ms** on / **180 ms** off. During anticipation, period → **420 ms**, duty → **60 %**. Nine instanced
lanterns in `mm_bg` is the same technique applied to the background.

## 1.6 UI chrome — the full state count

Industry convention is **3 states per control** (idle, hover/pressed, disabled) across **16:9, 18:9 and
21:9** device ratios `[OBSERVED]` [19].

| Control | States | Region px (@2x of a 120 cell) | Tag |
|---|---:|---|---|
| Spin | idle · hover · pressed · disabled · **stop/slam** | 256² | `[ESTIMATE]` |
| Turbo toggle | off · on · pressed | 128² | `[ESTIMATE]` |
| Autoplay | idle · active · pressed | 128² | `[ESTIMATE]` |
| Bet − / + | idle · pressed · disabled ×2 | 96² | `[ESTIMATE]` |
| Buy bonus | idle · hover · pressed · disabled | 320 × 128 | `[ESTIMATE]` |
| Buy confirm / cancel | idle · pressed ×2 | 256 × 96 | `[ESTIMATE]` |
| Menu, Info, Sound, Close | idle · pressed ×4 | 96² | `[ESTIMATE]` |
| Panel background | 9-slice: 4 corners + 4 edges + centre | 64 corner, 64 × 8 edge | `[ESTIMATE]` |
| Toggle switch | off · on · knob | 128 × 64 | `[ESTIMATE]` |
| Slider | track · fill · knob | 256 × 24, 48² | `[ESTIMATE]` |
| Scroll arrow | up · down · disabled | 64² | `[ESTIMATE]` |
| **Total distinct UI regions** | **≈ 42** | fits one 1024² page at ~48 % fill | `[DERIVED]` |

Touch-target floor: **44 × 44 CSS px** minimum, **56 × 56** for spin `[ESTIMATE]`. ~60 % of these regions
should be **engine-generic greyscale + runtime tint**, not per-theme art (§2.3).

## 1.7 Particle textures — 7 files, 6 of them engine-generic

| # | ID | px | Content | Runtime tint | Used by |
|---:|---|---:|---|---|---|
| 1 | `p_dot_soft` | 64² | radial gaussian, white, α-only | yes | win sparkle, motes |
| 2 | `p_spark_streak` | 128 × 32 | horizontal streak | yes | reel-stop dust, impact |
| 3 | `p_star4` | 128² | 4-point star | yes | big-win burst |
| 4 | `p_smoke` | 256² | soft puff | yes | destroy / tumble |
| 5 | `p_shard` | 64² | triangular shard | yes | symbol destroy |
| 6 | `p_ring` | 256² | shockwave ring, 6 px stroke | yes | multiplier apply |
| 7 | `p_coin` | 128² | **theme-specific token** | no | coin shower |
| — | Page | **512²**, 176 128 / 262 144 px = **67 % fill** | | | `[DERIVED]` |

The measured reference confirms the pattern: `anticipation` (19 regions), `transition` (15 regions) and
`mm_bg` (18 regions) are all mostly **dust / rock / spark / glow** primitives reused at many scales and
tints `[MEASURED]` [6]. Only #7 is per-theme.

**Mobile particle budgets** `[ESTIMATE]` [27]:

| Event | Desktop | Mid mobile | Budget mobile |
|---|---:|---:|---:|
| Symbol win sparkle (per symbol) | 40 | 16 | 8 |
| Coin shower, big win | 400 | 140 | 70 |
| Coin shower, max win | 1200 | 400 | 180 |
| Reel-stop dust | 24 | 10 | 0 |
| Ambient motes | 120 | 40 | 0 |
| **Hard ceiling, all containers** | 4000 | **900** | **400** |

## 1.8 Fonts

`msdf-bmfont-xml` defaults, read this session `[MEASURED]` [9]: `--font-size 42`, `--texture-size
[2048,2048]`, `--texture-padding 2`, `--distance-range 3`, `--field-type msdf`, `--smart-size false`,
`--pot false`, `--square false`, `--rot false`, `--border 0`, `--reuse false`.

| Set | Glyphs | Field | Font size | Distance range | Page | Tag |
|---|---:|---|---:|---:|---|---|
| Display (win counter, banner) | ~50 (`0-9 , . × A-Z $ € £`) | MSDF | **42** | **3** (raise to 4 if the counter is scaled > 2×) | 512² | `[MEASURED]` defaults [9], `[ESTIMATE]` page |
| UI (labels, paytable, rules) | ~220 Latin-1 | MSDF | 42 | 3 | 1024² | same |

`[MEASURED]` [2]: the reference ships **4 BMFont sets — one face in four colourways** (`mm_gold`,
`miningfont_gold_blur`, `mm_silver`, `mm_purple`), i.e. 4 texture pages to express 4 colours.
`[DERIVED]` recommendation: ship **2 MSDF pages and tint at runtime**. MSDF holds its edge under tint
and colour ramp; four baked colourways cost ~2 extra pages (≈ 5 MiB RGBA) for zero capability.

**Non-negotiable:** the win counter uses `BitmapText`, never `Text`. `Text` re-rasterises a canvas and
re-uploads a texture on *every digit change*; at the 20–25 digit-changes/s cap that is 20–25 texture
uploads per second `[MEASURED]` [27].

Never AI-generate a typeface. Licence a display face, bake MSDF, and keep `themes/<id>/font/LICENCE.txt`.

## 1.9 Audio event list — 52 sprites, one sheet, four container formats

`[MEASURED]` [7] from the decoded `sounds.json`. The sheet is built with **`audiosprite`**, whose
defaults explain its shape: **bitrate 128 kbps, samplerate 44 100 Hz, channels 1 (mono), every sprite
start rounded to a whole second with ≥ 1 s of silence between parts**, exported to
**mp3 + ogg + ac3 + m4a** `[MEASURED]` [11]; the reference ships exactly `sounds.{mp3,ogg,ac3,m4a}` +
`sounds.json` `[MEASURED]` [2].

| Group | Count | Duration band (ms) | Loop | Notes |
|---|---:|---|:--:|---|
| Base music bed `bgm_main` | 1 | **132 452.83** | yes | 2 min 12.5 s |
| Feature bed `bgm_freespin` | 1 | **69 120.00** | yes | 1 min 9.1 s |
| Win-level beds (tiers 6–10) | **5** | **8 000.00** each | yes | identical length by design |
| Reel-stop one-shots | **5** | 239.89 / 240.98 / 241.97 / 243.63 / 246.67 | no | **span 6.78 ms** |
| Scatter-stop one-shots | **5** | 994.85 / 996.15 / 997.53 / 1 060.52 / 1 344.78 | no | **4.1–5.5× a reel stop** |
| Tumble/cascade | **5** | 989.61 – 1 134.83 | no | ladder capped at N = 5 |
| Win-tier stingers | **5** | 1 000.57 / 1 250.00 / 1 474.29 / 2 490.32 / 1 998.91 | no | small→standard→nice→substantial→end |
| Multiplier vocabulary | **10** | 584.42 – 3 791.68 | no | landing/update/reset/up/combine ×2/explosion ×3/win |
| Anticipation | 2 | 1 000.00 start + **7 680.54** bed | bed should loop | |
| Scatter / feature triggers | 4 | 1 487.37 / 1 992.97 / 3 670.34 / 6 000.00 | no | |
| FS jingle + retrigger | 2 | 2 002.59 / 4 062.49 | no | |
| Symbol / royal / wild lands | 4 | 999.48 / 1 199.23 / 1 202.59 / 1 401.22 | no | |
| Coin roll-up loop | 1 | **17 125.01** | **yes** | |
| "You won" panel | 1 | 2 996.69 | no | |
| UI | 2 | **58.66** click / 1 005.58 spin | no | click is the shortest cue in the set |
| **Total** | **52** | **Σ = 329 288.86 ms** | | |

| Sheet metric | Value | Working |
|---|---:|---|
| Container length | **404 989.61 ms ≈ 405.0 s** | last start 404 000 + 989.61 `[DERIVED]` |
| Content | 329 288.86 ms | Σ above `[DERIVED]` |
| **Packing efficiency** | **81.3 %** | 329 289 / 404 990 `[DERIVED]` |
| Silence overhead | **75.70 s** | audiosprite whole-second rounding + 1 s gaps [11] |
| Decoded resident PCM if fully decoded, 44.1 kHz stereo f32 | **136.6 MiB** | `[DERIVED]` [26] |
| Decoded resident PCM, **mono int16** (audiosprite default channels = 1) | **34.1 MiB** | 405.0 s × 44 100 × 2 B `[DERIVED]` |

Level targets, authored into the file (the reference does all gain staging in the asset and plays at
`volume: 1`) `[MEASURED]` [26]:

| Class | Peak dBFS | RMS dBFS | Crest dB |
|---|---:|---:|---:|
| Base music bed | −12.6 | −27.6 | 15.0 |
| Win-level beds | −15.0 … −16.1 | −29.9 … −30.2 | 14.1 … 14.9 |
| Reel stops | −9.4 … −10.5 | −21.4 … −22.4 | 11.6 … 12.1 |
| Loudest cue (`winlevel_substantial`) | **−8.7** | −22.8 | 14.1 |
| Quietest cue (`bigwin_coinloop`) | **−19.4** | −35.4 | 16.0 |
| Session target | **−16 LUFS integrated, −1 dBTP, LRA 8–10 LU** | | |

Loudness reference points `[MEASURED]` [22]: Sony console target **−23 LUFS** (range −25 to −20);
handheld/mobile reference **−16 LUFS**; peak ceiling **−1 dBFS**. A browser slot played on a phone is a
mobile title: **−16 LUFS** is the correct target, not −23.

**Minimum shippable audio manifest** `[DERIVED]` — smallest set that passes the §5.3 coverage gate:

| Must exist | Count |
|---|---:|
| Music beds (base + feature) | 2 |
| Win-level beds | 5 |
| Reel stop (round-robin) | 5 |
| Scatter stop (indexed by cumulative scatter count) | 5 |
| Win-tier stingers | 5 |
| Cascade/tumble | 5 (cap) |
| Multiplier verbs (increment / combine / apply / reset) | 4 |
| Symbol land + royal land + wild land + wild explode | 4 |
| Anticipation start + bed + riser + resolve-miss + resolve-hit | 5 |
| Feature trigger + transition + intro + retrigger + end | 5 |
| Coin loop + rollup terminator | 2 |
| UI click + spin + bet-change + buy-confirm + low-balance | 5 |
| **Total** | **52** |

## 1.10 Build-pipeline defaults (PixiJS AssetPack)

`[MEASURED]` [8] — these are the actual defaults you are overriding, so write them down.

| `texturePacker` option | Default | Ship value | Why |
|---|---:|---:|---|
| `textureFormat` | `png` | **`webp`** then KTX2 | the reference's own pages are `.webp` [6] |
| `padding` | **2** | 2 | |
| `fixedSize` | `false` | false | |
| `width` / `height` | **1024 / 1024** | **2048 / 2048** | measured pages reach 2028 × 1439 [6] |
| `powerOfTwo` | **`false`** | **false** | no measured page is POT [6] |
| `allowTrim` | `true` | true for statics, **false / `CropKeepPos` for animation frames** | anchor-walk bug, §3.4 |
| `allowRotation` | `true` | true | measured atlases use `rotate:90` [6] |
| `alphaThreshold` | **0.1** | 0.1 | |
| `resolution` | 1 | 1 | |
| `nameStyle` | `relative` | relative | |
| `autodetectAnimations` | `true` | true | |
| `resolutionOptions.resolutions` | **`{ default: 1, low: 0.5 }`** | `{ default: 1, low: 0.5 }` | ships a half-res set for budget devices free |
| `resolutionOptions.maximumTextureSize` | **4096** | **2048** | budget-Android `MAX_TEXTURE_SIZE` is commonly 2048 |
| `compress.png` | `{ quality: 90 }` | — | |
| `compress.webp` | **`{ quality: 80, alphaQuality: 80 }`** | `{ quality: 85, alphaQuality: 90 }` | alpha quality 80 visibly chews soft symbol edges |
| `compress.avif` / `bc7` / `astc` / `basis` / `etc` | **all `false`** | **`astc: true`, `basis: true`** | this is the 181.6 → 20.2 MiB step |

Mipmaps: pass the *same* options to the mipmap pipe as to the packer, or the two disagree and you ship
mismatched pages `[MEASURED]` [8]. The measured reference does **not** use mipmaps (`filter:
Linear,Linear`) `[MEASURED]` [6] — correct for a 2D slot whose art is never minified below ~0.6×.

## 1.11 Total budget — pages, bytes, RAM

| Budget line | Value | Tag |
|---|---:|---|
| Texture pages, reference | **26** | `[MEASURED]` [2] |
| Texture pages, prescriptive target | **20** | `[DERIVED]` |
| Measured 11-page area | 20 134 798 px | `[MEASURED]` [6] |
| Extrapolated 26-page area | 47 591 336 px | `[DERIVED]` |
| RGBA8888 resident, 26 pages | **181.6 MiB** | `[DERIVED]` |
| ASTC 6×6 resident, 26 pages | **20.2 MiB** | `[DERIVED]` |
| ETC2 RGBA resident, 26 pages | **45.4 MiB** | `[DERIVED]` |
| Texture ceiling, budget Android (2–3 GB RAM) | ~**100 MB** | `[ESTIMATE]` [27] |
| Uncompressed verdict | 181.6 / 100 = **1.82× — fails** | `[DERIVED]` |
| ASTC 6×6 verdict | **4.95× margin — passes** | `[DERIVED]` |
| Disk, KTX2/Basis ETC1S @ ~1.2 bit/px | **≈ 7.1 MB** | `[ESTIMATE]` |
| Disk, WebP q85 | 9–15 MB | `[ESTIMATE]` |
| Spine `.skel` binary, 20 skeletons @ 8–30 KB | 160–600 KB | `[ESTIMATE]` [27] |
| Audio, 52-sprite sheet, Ogg Vorbis ~73 kbps | **3.554 MiB** | `[MEASURED]` [26] |
| Audio, procedural + 2 streamed beds @ Opus 64 kbps mono | **≈ 1.53 MB** | `[DERIVED]` §4.3 |
| **Total download target** | **≤ 12 MB** | `[ESTIMATE]` |
| **Preload to first interactive** | **≤ 1.5 MB / ≤ 3 s on throttled 4G** | `[ESTIMATE]` |

Bundle split, from the reference's `preload: true` flags (`loader`, `pressToContinueText`,
`foregroundAnimation`, `foregroundFeatureAnimation`, `progressBar`, `sound`) `[MEASURED]` [2]:

| Bundle | Contents | Target |
|---|---|---:|
| **0 — boot** | `loader`, `progressBar`, `pressToContinue`, logo | ≤ **250 KB** |
| **1 — base game** | symbols ×3, bg, frame, ui, fonts, one-shot audio | ≤ **8 MB** |
| **2 — feature** | `fs_screen`, `big_wins`, `mm_bg_feature`, `transition`, feature music | ≤ **5 MB**, lazy |

Note the reference preloads the **animated background** and the **audio sheet** — not the symbols. The
first thing the player sees moving is the world, not the reels `[MEASURED]` [2].

---

# 2. The reskin boundary

## 2.1 Classification — per-theme vs engine-generic

| Item | Per theme | Engine-generic | Why |
|---|:--:|:--:|---|
| Symbol textures + Spine skeletons | ✅ | | the theme *is* the symbols |
| Symbol scale / tier / paytable mapping | ✅ data | | `theme.json` + `math.json`, no code |
| Symbol animation state names | | ✅ | contract: `idle` `land` `win` `destroy` |
| Backgrounds + parallax layers | ✅ | | |
| Parallax factors (0.00 / 0.15 / 0.35 / 0.50) | | ✅ | tokens with engine defaults |
| Reel housing / frame art | ✅ | | |
| Frame 9-slice insets | ✅ 4 numbers | | token |
| Marquee chase logic | | ✅ | period/duty are tokens |
| UI button art | ✅ ~40 % | ✅ ~60 % greyscale + tint | §1.6 |
| UI layout, hit areas, safe-area insets | | ✅ | |
| Particle textures 1–6 | | ✅ | greyscale, runtime-tinted |
| Particle texture 7 (`p_coin`) | ✅ | | |
| Particle counts, lifetimes, gravity | | ✅ | device-tier scaled |
| Fonts (face + MSDF pages) | ✅ | | |
| Font tint ramp per win tier | ✅ data | | |
| Music beds ×2 | ✅ | | |
| One-shot SFX | ⚠ optional | ✅ if procedural (§4.3) | synth params are tokens |
| Audio event map, duck table, pitch ladders | | ✅ | |
| Win-tier thresholds (× bet) | ✅ data | | `math.json` |
| Win-tier `presentDuration` ladder | | ✅ | 0/600/1000/1500/2000/6000/18000/20000/26000/32000 ms |
| Spin physics constants | | ✅ | §1.2 |
| Easings | | ✅ | |
| RNG, evaluation, state machine, RGS transport | | ✅ | |
| Localised strings, paytable content | ✅ data | | |
| Paytable/rules layout | | ✅ | |

**Target: ≥ 85 % of shipped bytes are per-theme; exactly 0 lines of per-theme code** `[ESTIMATE]`.

## 2.2 Directory layout that makes the boundary enforceable

```
engine/                      # zero diffs per theme — CI-enforced
  core/       rng.ts  evaluate.ts  stateMachine.ts  book.ts
  render/     Reels  Symbol  Mask  Particles  Banner  Frame  Background
  audio/      synthGraph.ts  eventMap.ts  mixer.ts  duckTable.ts
  ui/         Buttons  Counter  Menus  SafeArea          # layout only, no art
  loader/     bundleManifest.ts  atlasValidator.ts
  timing/     goldenTiming.ts                            # every millisecond lives here
  compliance/ jurisdictionProfiles.ts                    # §5.5
themes/
  <theme-id>/
    theme.json                     # the ONLY hand-authored per-theme file
    atlas/    symbols_1..3.{ktx2,atlas}  ui.{ktx2,atlas}  fx.{ktx2,atlas}
    spine/    h1..h5 l1..l4 W S M explosion big_wins fs_screen ... (*.skel)
    bg/       bg_landscape.ktx2  bg_portrait.ktx2  layers/{far,mid,near}.ktx2
    font/     display.fnt+png  ui.fnt+png  LICENCE.txt
    audio/    music_base.webm  music_feature.webm        # 2 files on the procedural path
    strings/  en.json  de.json  pt.json ...
    GENSPEC.md                     # model hash, seeds, prompts, palette (§3.2)
games/
  <game-id>/
    math.json                      # weights, paytable, feature config, RTP target
    features.ts                    # ONLY if the mechanic is not a stock mechanic
    theme -> ../../themes/<theme-id>
```

**CI gate — the entire boundary in one line** `[DERIVED]`:

```
git diff --name-only origin/main...HEAD | grep -E '^engine/' && exit 1
```

A reskin PR that touches `engine/` is not a reskin. If the theme genuinely needs a new capability, that
is an engine feature PR, merged separately and made available to every theme.

## 2.3 `theme.json` — the token file

| Block | Keys | Count | Notes |
|---|---|---:|---|
| `identity` | `id`, `displayName`, `version`, `engineMin` | 4 | `engineMin` fails the build on drift |
| `palette` | primary, secondary, accent, warn, bgDeep, bgMid, bgNear, ink, inkDim, gold, silver, neon | **12** | everything tintable reads from here |
| `winTierColor` | tier → palette key | **10** | banner + counter tint |
| `symbols` | per symbol: `id`, `atlas`, `skeleton`, `class`, `scaleXCell`, `shipPx` | **12 × 6 = 72** | |
| `particleTint` | per emitter: colorStart/End, alphaStart/End | **7 × 4 = 28** | tints the 6 generic textures |
| `background` | `layers[]`: src, parallax, loopMs, blend | **5 × 4 = 20** | |
| `frame` | src, `slice{l,t,r,b}`, glowSkeleton, marqueePeriodMs, marqueeDuty | 8 | |
| `ui` | `themedRegions[]`, `tintedRegions[]` | ~42 | |
| `font` | displayFnt, uiFnt, counterTintRamp[] | 3 + 10 | |
| `audio` | musicBase, musicFeature, `synth{}` overrides | 2 + ~30 | §4.3 |
| `strings` | locale file list | n | |
| **Total** | | **≈ 260 tokens**, ~400 lines JSON | |

**Rule: no token may be a duration in milliseconds.** All timing lives in `engine/timing/goldenTiming.ts`.
A theme that "needs" different spin timing is a theme that will feel different from the rest of the
catalogue — the opposite of the goal.

## 2.4 The atlas-swap contract

The engine ships a **required-region manifest**: an ordered list of every atlas region and Spine
skeleton/animation name it will ask for at runtime. Sized from the measured reference `[MEASURED]` [6]:

| Contract item | Count | Failure if missing |
|---|---:|---|
| Atlas regions across all pages | **469 measured**; require ≥ **110 named slots** | `undefined` texture → invisible sprite |
| Spine skeletons | **20** | throw at load |
| Animations per symbol skeleton | **4** (`idle`, `land`, `win`, `destroy`) | silent no-op |
| Banner clips | **3 × 5 tiers = 15** | banner freezes |
| BMFont glyph coverage | display ≥ 50, ui ≥ 220 | tofu boxes |
| Audio cue keys | **52** | silent event |

`engine/loader/atlasValidator.ts` runs at **build time**:

```
requiredRegions   ⊄ themeRegions    → fail build, print missing names
requiredSkeletons ⊄ themeSkeletons  → fail build
requiredAnimations per skeleton     → fail build
requiredCueKeys   ⊄ soundsJsonKeys  → fail build     # catches the tumble_win_5 class of bug
any theme region unused by engine   → warn (dead art = wasted bytes)
```

The reference's own **`tumble_win_5` orphan** — a sprite present in `sounds.json` but absent from the
`SoundName` union `[DERIVED]` [3][7] — is exactly what this validator catches. It shipped in an open
reference SDK; it will ship in your reskin too unless a machine checks.

## 2.5 Anti-patterns that break the boundary

| Anti-pattern | Symptom | Fix |
|---|---|---|
| Absolute pixel positions in components | portrait and landscape both wrong | grid-relative fractions of cell/board |
| `if (theme === 'egypt')` anywhere | boundary gone | move the difference into a token |
| Per-theme durations | catalogue feels inconsistent | all ms in `goldenTiming.ts` |
| Colour hex inline in a component | reskin misses a UI element | every colour via `palette.*` |
| Symbol art with baked frame/glow | can't re-tier a symbol | subject only; frame and glow are separate layers |
| Content-named regions (`egypt_scarab`) | validator can't check anything | names are **slots** (`h1`), never content |
| Per-theme clip names | engine calls a name that doesn't exist | 4 fixed names, always |
| Baked-colour fonts (the reference's 4 colourways) | 2 extra pages/theme, no per-tier tinting | 1 MSDF page + runtime tint |
| One page per win tier | 5× the banner cost | measured reference: **all 5 tiers on one 680 × 1017 page** [6] |

## 2.6 Reskin diff budget

| Metric | Target | Tag |
|---|---:|---|
| Files changed under `engine/` | **0** | `[DERIVED]` |
| Hand-authored code files per theme | **0** | `[DERIVED]` |
| Hand-authored config files per theme | **2** (`theme.json`, `math.json`) | `[DERIVED]` |
| JSON lines authored | ~400 + ~150 | `[ESTIMATE]` |
| Texture pages replaced | **20–26** | `[MEASURED]` [2] |
| Spine skeletons authored | **20** | `[MEASURED]` [2] |
| Audio files replaced, procedural path | **2** | `[DERIVED]` |
| Audio files replaced, sample path | **1 sheet × 4 container formats** | `[MEASURED]` [2][11] |
| String keys translated | ~120 | `[ESTIMATE]` |

---

# 3. AI-assisted asset generation for slot art

## 3.1 What works and what does not, per asset class

| Asset class | Verdict | Usable-output rate | Why | Tag |
|---|---|---:|---|---|
| High-pay symbol (single centred subject) | **works** | **1 in 4–8** | single subject, plain field, no text, no exact geometry | `[ESTIMATE]` |
| Low-pay / royal (A K Q J 10 stylised) | works with caveat | 1 in 8–15 | letterforms drift; generate the ornament, composite real type | `[ESTIMATE]` |
| Wild / scatter (usually a lettered badge) | partial | 1 in 10–20 | "WILD"/"SCATTER" must be composited, never generated | `[ESTIMATE]` |
| Background far/mid layers | **works well** | 1 in 2–4 | painterly, no hard constraints, 14.7 % overscan hides edges | `[ESTIMATE]` |
| Background near layer with alpha | works | 1 in 4–8 | needs a clean cut-out (§3.4) | `[ESTIMATE]` |
| Reel frame / ornamental border | partial | 1 in 10+ | bilateral symmetry fails; generate a quadrant, mirror it | `[ESTIMATE]` |
| Particle primitives (dust, spark, ring, smoke) | **do not — draw procedurally** | — | a 64² gaussian is 8 lines of canvas code | `[DERIVED]` |
| Marquee / logo | **do not** | — | typography; licensed face + hand layout | `[DERIVED]` |
| UI buttons, panels, 9-slice | **do not** | — | needs exact slice insets, pixel-crisp edges, state parity | `[DERIVED]` |
| Fonts | **never** | — | licensing, hinting, glyph coverage | `[DERIVED]` |
| Animation frames for looping symbol clips | **fails — §3.6** | ~0 | independent sampling cannot close a loop | `[MEASURED]` [18][28] |
| Spine rig from one generated image | **works** | ~1 in 1 | this is the answer | `[DERIVED]` |

## 3.2 The consistency problem, and the six levers that solve it

The failure everyone hits: 12 symbols generated one at a time look like 12 different games. It takes all
six levers, not one. The research literature states the requirement plainly — an illustrator "must
meticulously ensure consistency in design, proportions, and style across multiple motion frames"
`[MEASURED]` [18]; that requirement does not relax just because a model is drawing.

| # | Lever | Concrete setting | Effect | Tag |
|---:|---|---|---|---|
| 1 | **Pin the model** | record checkpoint name + file **SHA-256** + scheduler + step count in `themes/<id>/GENSPEC.md` | a mid-project model update re-rolls everything | `[DERIVED]` [28] |
| 2 | **Style LoRA** | dataset **20–30 images** (style) or **10–30** (character); rank **32** for SDXL-class (`lora_alpha = rank`), `init_lora_weights="gaussian"`, lr **1e-4**, `cosine`, warmup 0, resolution **1024**, batch 1, grad-accum 4, **1500–3000 steps**, checkpoint every 500, fp16, **seed 1337** | one style vector across the set | `[MEASURED]` ranges [17], `[ESTIMATE]` slot-specific |
| 3 | **One image, many subjects** | generate the full set as a **3 × 4 grid in a single 2048 × 2730 image**, 1 sample, then slice | all 12 subjects share one latent → lighting, palette, line weight and material match by construction | `[DERIVED]` |
| 4 | **Fixed seed schedule** | base seed `S`; symbol `i` uses `S + 1000·i`; variant `v` uses `S + 1000·i + v`. Use a **CPU generator**, re-created per call | reproducible re-rolls | `[MEASURED]` [28] |
| 5 | **Locked palette** | extract **12** hex tokens from one hero render (k-means, k = 12, in CIELAB); snap every pixel to the nearest token where **ΔE00 ≤ 4.0**, leave it above that | kills the drift the LoRA doesn't catch | `[ESTIMATE]` |
| 6 | **Reference-image conditioning / ControlNet silhouette** | modern reference-image models accept **14+ reference images** with seed control and angle prompting; feed **3–6 angles at ≥ 1024²**. With ControlNet instead: per-class silhouette mask (high = 82 % fill, low = 78 % fill), `controlnet_conditioning_scale` **0.55–0.75** | every symbol lands in the same box at the same optical weight | `[MEASURED]` ref-image counts [24], `[ESTIMATE]` scales |

**Determinism caveats you must design around** `[MEASURED]` [28]:

- A `Generator` maintains state that is **consumed and modified on use** — reusing one across a loop
  produces different images. Re-seed per call.
- GPU and CPU use different RNGs; `diffusers` routes around it with `randn_tensor()`, but reproducibility
  is "not guaranteed even with an identical seed."
- `enable_full_determinism()` sets `CUBLAS_WORKSPACE_CONFIG=:16:8`, `cudnn.benchmark=False`, disables
  TF32, and costs speed. Use it for the final locked pass only.

**Optical-weight rule `[DERIVED]` from the measured set:** the reference's 12 symbol sources span
**155–200 px** on a 200 px grid — i.e. every symbol occupies **77.5–100 %** of the largest, and the
high-pay group is tightly clustered at **189–200 px (94.5–100 %)** [6]. Enforce: **high pay 94–100 % of
the symbol box, low pay 77–90 %**, measured on the alpha bounding box, not by eye. Out of range gets
rescaled, not re-generated.

**Sampling budget `[DERIVED]`:** at 1-in-6 usable, a 12-symbol set needs ≈ **72 samples**. Generated as
grids of 12 (lever 3) that is **6 grid renders**, not 72 — a 12× reduction in both cost and review time.

## 3.3 Generation resolution and the 4:1 downsample rule

| Ship size (from §1.3) | Generate at | Ratio | Tag |
|---:|---:|---:|---|
| 170² (low pay) | **680²** | 4:1 | `[DERIVED]` |
| 200² (high pay, M) | **800²** | 4:1 | `[DERIVED]` |
| 195² (W) | **780²** | 4:1 | `[DERIVED]` |
| 190² (S) | **760²** | 4:1 | `[DERIVED]` |
| 3 × 4 symbol grid | **2048 × 2730** | — | one latent, 12 subjects |
| 2048 × 1024 background | native, then ×2 upscale → downsample | 2:1 | backgrounds tolerate softness `[ESTIMATE]` |

**Downsample with Lanczos-3, never bilinear.** A 4:1 Lanczos downsample averages 16 source pixels per
destination pixel; that averaging is what removes diffusion's high-frequency noise, mismatched
micro-detail and ringing. It is the cheapest denoiser in the pipeline and it is free `[DERIVED]`.

## 3.4 Background removal and edge cleanup — the exact chain

| Step | Operation | Parameters | Tag |
|---:|---|---|---|
| 1 | Generate **on a flat chroma field**, not in a scene | "on a plain flat #00FF00 background, isolated, no shadow" | `[ESTIMATE]` |
| 2 | Matte | **BiRefNet** primary (`birefnet-general`); `isnet-general-use` fallback; `isnet-anime` for flat/cel | `[MEASURED]` [10][15] |
| 3 | Alpha matting | `alpha_matting=True`, **`alpha_matting_foreground_threshold = 240`**, **`alpha_matting_background_threshold = 10`**, **`alpha_matting_erode_size = 10`** (these are the library defaults, read from `bg.py`) | `[MEASURED]` [10] |
| 4 | **Choke** | erode alpha by **1 px** to kill the chroma fringe | `[ESTIMATE]` |
| 5 | **Despill** | where `alpha < 1.0`, clamp the key channel to `max(other two channels)` | `[DERIVED]` |
| 6 | **Colour bleed / edge extend** | dilate RGB into transparency by **4 px** (`bleed`, `bleedIterations 2`) | `[MEASURED]` [27] |
| 7 | **Feather** | 1 px gaussian on alpha only | `[ESTIMATE]` |
| 8 | **Premultiply** | `premultiplyAlpha: true` — PixiJS expects PMA | `[MEASURED]` [27] |
| 9 | **Alpha-box check** | reject outside the §3.2 fill bands | `[DERIVED]` |
| 10 | **Trim policy** | statics + UI → `Trim`. **Animation sequences → `CropKeepPos` or `updateAnchor = true`** | `[MEASURED]` [27] |

Matte-model selection, measured `[MEASURED]` [15]: BiRefNet runs at **native input size, tested to
2048 × 2048**, without tiling artefacts; `rembg`'s older backbones downsample internally then upsample,
which mushes edges and loses **~40 % of fine strands**. Throughput: **17 FPS at 1024² in FP16 on an
RTX 4090, ~3.5 GB VRAM**; several seconds per image on CPU. For a 12-symbol set that is **< 1 s of GPU
time** — matting is never the bottleneck, so always pick the better model.

**The halo bug, quantified `[DERIVED]` [27]:** skip step 6 and the packer trims with `padding = 2`;
bilinear sampling at the region edge pulls in transparent black, producing a ~1 px dark rim at 1:1 and
2–3 px when the reel scales. On a 200 px symbol that is **0.5–1.5 % of the width** — small, and instantly
readable as "cheap".

**The anchor-walk bug, quantified `[DERIVED]` [27]:** `AnimatedSprite.updateAnchor` defaults to **false**.
With per-frame trimming, a symbol squashing ±18 % on a 200 px cell wanders up to
`0.18 × 200 / 2 = 18 px` ≈ **15 % of a 120 px cell**. Fix with `updateAnchor = true` (needs per-frame
anchors in the packer JSON) or `CropKeepPos`.

## 3.5 Upscaling

| Rule | Detail | Tag |
|---|---|---|
| **Never upscale to reach final resolution** | generate at ≥ 2× (ideally 4×) and downsample | `[DERIVED]` |
| When unavoidable | `RealESRGAN_x4plus` for painterly; **`RealESRGAN_x4plus_anime_6B`** for flat/cel slot art; `realesr-general-x4v3 -dn` when the source is noisy | `[MEASURED]` [16] |
| Model behaviour | ESRGAN-family sharpens line art and cel shading; Topaz "sometimes adds unwanted realism" to stylised art — wrong direction for slot symbols | `[OBSERVED]` [16] |
| Cost | Real-ESRGAN **free/OSS**; Topaz Gigapixel moved subscription-only Oct 2025 at **~$29/mo or $149/yr** | `[MEASURED]` [16] |
| Arbitrary scale | `--outscale` resizes with **LANCZOS4** after the ×4 pass | `[MEASURED]` [16] |
| Memory | `--tile` default **0**; set **512** for large backgrounds on ≤ 8 GB VRAM | `[MEASURED]` [16] |
| Post-upscale | **always** downsample by ≥ 2 before packing | `[DERIVED]` |
| Never upscale | alpha channels, text, 9-slice UI, fonts | `[DERIVED]` |

## 3.6 Why frame-by-frame generation fails for looping symbol animations

| Requirement of a symbol clip | Value | Can independent sampling meet it? | Tag |
|---|---|---|---|
| Loop closure: frame N ≡ frame 1 | **pixel-exact** | **No** — diffusion "generates a different output every time" | `[MEASURED]` [28] |
| Positional stability of the subject | **< 15 % of a cell** (18 px on a 200 px symbol) | **No** — inter-sample drift is far larger | `[DERIVED]` §3.4 |
| Palette stability across frames | ΔE00 ≤ 4.0 | only with per-frame snapping, which flattens shading | `[ESTIMATE]` |
| Silhouette stability | edges must not boil | **No** — the classic "AI boil"; purpose-built research exists precisely because general generators flicker | `[MEASURED]` [18] |
| Volume required | 12 symbols × 4 clips × ~30 frames = **1 440 frames**; at 1-in-6 accept = **8 640 samples** | economically absurd, and still fails | `[DERIVED]` |
| Atlas cost even if it worked | 30-frame win clip at 200² = **1.2 Mpx** per symbol → **14.4 Mpx** for 12 symbols ≈ **8 mean pages** for one clip | over budget by ~3× | `[DERIVED]` |

**Conclusion: do not generate animation frames. Generate one image and rig it.**

## 3.7 The rig route — one generated image → a Spine skeleton

| Step | Detail | Time | Tag |
|---:|---|---:|---|
| 1 | Cut the generated symbol into **6–14 parts** (the measured `explosion` skeleton uses 13 parts, `wild` uses 9) | 8–15 min | `[MEASURED]` part counts [6] |
| 2 | Inpaint occluded areas behind each part | 4–8 min | `[ESTIMATE]` |
| 3 | Build the skeleton: **12–24 bones** high pay, **6–12** low pay, **≤ 40 bones/symbol hard cap** | 8–15 min | `[DERIVED]` [27] |
| 4 | Meshes only where deformation is needed: **≤ 20 verts, ≤ 2 bones/vert** | 5–10 min | `[ESTIMATE]` [27] |
| 5 | Author 4 clips: `idle` 2–5 s loop, `land` 180–260 ms, `win` 800–1200 ms, `destroy` 250–400 ms | 15–25 min | `[DERIVED]` [27] |
| 6 | Export **`.skel` binary** (never `.json`), atlas `scale: 2` as the reference does | 2 min | `[MEASURED]` [2][27] |
| **Total per symbol** | | **42–75 min** | `[ESTIMATE]` |
| **12 symbols** | | **8.4–15 h** | `[DERIVED]` |

Why it wins, in one row `[DERIVED]` [27]: a 30-frame 200² sheet consumes **1 200 000 atlas pixels /
4.58 MiB RGBA** for **one** animation. The equivalent Spine skeleton's parts live on a shared page
(measured: **9 symbols + parts on a single 1032² page = 1.07 Mpx total** [6]) and the **second, third and
fourth clips add 0 bytes of texture** — only 4–12 KB of timeline data. That is the whole argument.

**Budget guards `[DERIVED]` [27]:** Spine's own reference figure is ~2 000 bone transforms before
dropping below 60 fps on a Nexus-4-class device. Reserving 70 % headroom for reels, UI and particles
gives **≤ 600 live bones across the grid**, i.e. **≤ 40 bones/symbol** with all 15 cells animating.
Mesh vertices: **≤ 100 per skeleton** on spine-pixi v7 (`Mesh.BATCHABLE_SIZE = 100`), **≤ 250** on v8.

**Licence cost, so it goes in the budget** `[MEASURED]` [12]: Spine **Essential $69** (no meshes —
insufficient), **Professional $379** (meshes, weights, IK, skins, runtime rights), **Enterprise
$2 499/yr + $379 per extra seat, mandatory at ≥ $500 000 annual revenue**. Budget **$379 once** for the
first game and **$2 499/yr** from the moment the catalogue earns.

**PixiJS mesh-deformer alternative** (no Spine licence): a `MeshPlane` with an **8 × 8** grid = **81
vertices**, under the 100-vertex batching cutoff, driven by 3–5 sine deformers. ~15 min/symbol, less
expressive, adequate for low-pay symbols and background props `[DERIVED]`.

**Mix durations for the 4-clip contract `[ESTIMATE]` [27]:**

| Transition | `mixDuration` |
|---|---:|
| `idle` → `land` | **0.00 s** (hard cut — impact must be instant) |
| `land` → `idle` | 0.12 s |
| `idle` → `win` | 0.05 s |
| `win` → `idle` | 0.20 s |
| any → `destroy` | 0.00 s |

---

# 4. Audio: generation, sourcing, and the zero-asset procedural path

## 4.1 Sourcing routes

| Route | Commercial use | Cost | Turnaround for 52 cues | Ceiling | Tag |
|---|---|---|---:|---|---|
| Freesound **CC0** | yes, no attribution | free | 6–12 h searching | mixed, heavy editing | `[MEASURED]` [29] |
| Freesound **CC-BY** | yes, **attribution required** (ship a credits screen) | free | 6–12 h | mixed | `[MEASURED]` [29] |
| Freesound **CC-BY-NC** | **no** | — | — | — | `[MEASURED]` [29] |
| Commercial SFX library | per licence | $200–900/yr | 3–6 h | high | `[ESTIMATE]` |
| **Text-to-SFX generation** | per vendor ToS — archive a dated copy | **40 credits/s** of generated audio | **1.5–3 h** | good for impacts/whooshes/risers | `[MEASURED]` pricing [14] |
| Bespoke sound designer | yes | $2–6k/game | **2–4 weeks** — industry norm, and it is the *last* production step | highest | `[OBSERVED]` [20] |
| **Procedural Web Audio** (§4.3) | you authored it | free | **4–8 h once**, then ~1 h/theme | good one-shots, poor music | `[DERIVED]` |

Text-to-SFX API envelope, measured `[MEASURED]` [14]: **`duration_seconds` 0.1 – 30.0** (default: inferred
from prompt), **40 credits per second when duration is specified**, `prompt_influence` high→literal /
low→creative, **loop** flag for seamless loops, output **MP3, or WAV at 48 kHz for non-looping effects**.
That envelope covers **50 of the 52 measured cues** (all are ≤ 17.2 s) but **excludes the two music
beds** (132.5 s and 69.1 s) — see §4.2.

## 4.2 Where generation works and where it does not

| Cue class | Generate? | Reason | Tag |
|---|---|---|---|
| Impacts, thuds, reel stops | **yes** | short, transient-dominated | `[ESTIMATE]` |
| Whooshes, risers, sweeps | **yes** | noise-based, no tonal constraint | `[ESTIMATE]` |
| Coin / token / metal | **yes** | | `[ESTIMATE]` |
| UI click (**58.66 ms** measured) | **marginal** | at the very bottom of the 0.1 s API floor; synthesise instead | `[DERIVED]` [7][14] |
| Win stingers | partial | need a defined key to sit under the bed | `[ESTIMATE]` |
| **Pitch ladders** (reel stop ×5, tumble ×5, scatter ×5) | **no — do not generate 5 variants** | generate **one**, apply `rate = 2^(st/12)` at runtime | `[MEASURED]` [26] |
| Seamless beds (132.5 s / 69.1 s) | **no** | over the 30 s ceiling **and** no sample-exact loop point; an audible seam every 132 s is worse than no bed | `[MEASURED]` [7][14] |
| 8 s win-level beds ×5 | **no** | must be tempo- and key-matched to the base bed | `[DERIVED]` |

**Post-process every generated cue, without exception** `[DERIVED]` from §1.9's measured levels:

| Step | Parameter |
|---|---|
| Trim | to zero crossings, both ends |
| High-pass | **40 Hz**, 12 dB/oct (except deliberate sub layers, 34–55 Hz) |
| Normalise peak by class | reel stop **−10.0 dBFS** · symbol land **−10.2** · stinger **−10.7…−9.0** · music bed **−12.6** · coin loop **−19.4** |
| Fade | ≥ **2 ms** in / **8 ms** out |
| Length-match round-robins | within **± 7 ms** (measured reel stops span **6.78 ms**) |
| Format | **44 100 Hz**, **mono** one-shots (audiosprite default; halves decoded RAM) |
| Sheet | `audiosprite` → mp3 + ogg + ac3 + m4a, 128 kbps, whole-second starts, ≥ 1 s gaps |

## 4.3 The procedural Web Audio path — ships zero audio assets

Replaces **50 of 52** assets with synthesis. Only the two long beds remain as files.

| Cue | Graph | Parameters | Tag |
|---|---|---|---|
| `ui.click` | `Osc(square, 1200 Hz)` → `Gain` | attack 1 ms, exp decay τ **12 ms**, total **58.7 ms** | `[DERIVED]` from measured length [7] |
| `ui.betChange` | `Osc(triangle)` | **± 0.6 st** up/down, 60 ms | `[DERIVED]` |
| `reel.stop[n]` | `Noise` → `BiquadBP(f0 = 308 Hz × 2^(1.5n/12), Q 3)` + `Osc(sine, f0)` → `Gain` | attack 2 ms, −20 dB at **145 ms**, total **244 ms**; ladder **+1.5 st/reel** (5 reels → +6.0 st); detune **± 25 cents** | `[MEASURED]` f0 and lengths [7][26] |
| `symbol.land` | BP noise burst + 2-partial body | **1 202 ms**, −20 dB at 672 ms | `[MEASURED]` [7] |
| `scatter.land[k]` | body + long ring, `k` = cumulative scatter count | **995 / 996 / 998 / 1 061 / 1 345 ms**, rate ladder `[0, 0, +1, +2, +3 st]` | `[MEASURED]` [7] |
| `anticipation.riser` | `Noise` → `BiquadLP` with `exponentialRampToValueAtTime` | cutoff **180 → 9 000 Hz** over **1 400 ms**, Q 0.8 | `[ESTIMATE]` |
| `anticipation.sub` | `Osc(sine)` | **34 → 48 Hz** over 900 ms, starting 900 ms before the reel lands | `[ESTIMATE]` |
| `anticipation.siren` | 2 × `Osc(saw)` detuned **+9 cents** → `BiquadBP(Q 5)` | **620 → 1 240 Hz** (+12.0 st) per **300 ms** = **3.33 Hz** yelp | `[ESTIMATE]` |
| `anticipation.bed` | 3-osc drone + noise, **+3 st per anticipated reel**, cap **+12 st** | fade in **1 000 ms**; out **220 ms** (miss) / **60 ms** (hit); measured bed length **7 680.5 ms** | `[MEASURED]` [7] |
| `win.tier[2-5]` stinger | 3-note arpeggio **0 / +4 / +7 st**, FM bell (mod ratio 3.5, index 4 → 0.5) | **1 000.6 / 1 250.0 / 1 474.3 / 2 490.3 ms**; time-to-peak 3 / 4 / 8 / 18 ms | `[MEASURED]` lengths [7] |
| `win.coinLoop` | 6-voice granular click bank from the shared noise buffer | rate **0.92 → 1.35** on `pow(displayed/target, 0.6)`, updated every **50 ms**; measured loop **17 125 ms** | `[MEASURED]` [7][26] |
| `multiplier.apply` | sub sine 45 Hz + noise crack + reverse tail | **11 ms** attack, **2 047 ms** total — fastest attack, longest tail in the set | `[MEASURED]` [7] |
| `tumble[n]` | pitched bell | ladder **0 / +7 / +8 / +11 / +12 st**, **capped at n = 5** | `[MEASURED]` [7] |
| **Music beds** | **files** — `music_base.webm` **132.5 s**, `music_feature.webm` **69.1 s**, Opus **64 kbps mono**, streamed | 2 files, **≈ 1.53 MB** | `[DERIVED]` |

Generic Web Audio recipes that transfer directly `[MEASURED]` [21]: coin = two ascending tones **660 Hz
then 880 Hz, 50 ms each**; impact = sawtooth **200 → 50 Hz over 80 ms** with fast gain drop; explosion =
white noise through a low-pass **sweeping down over 500 ms**; anti-repetition = randomise playback rate
**0.95–1.05**; four waveforms only (sine, square, sawtooth, triangle); "a few dozen concurrent sources is
fine, thousands will lag."

**Shared resources `[DERIVED]`:** one **2.000 s mono noise buffer** (88 200 samples @ 44.1 kHz =
**352.8 kB** Float32), played from a random offset. Never allocate a noise buffer per call.

**Mixer graph** (identical on both paths, so you can swap either way):

| Bus | Linear | dBFS | Tag |
|---|---:|---:|---|
| `musicBus` | 0.45 | −6.94 | `[ESTIMATE]` |
| `sfxBus` | 0.70 | −3.10 | `[ESTIMATE]` |
| `featureBus` | 0.80 | −1.94 | `[ESTIMATE]` |
| `uiBus` | 0.50 | −6.02 | `[ESTIMATE]` |
| `masterBus` → `DynamicsCompressorNode` | threshold **−6 dB**, knee **3**, ratio **20:1**, attack **0.002 s**, release **0.120 s** | | `[ESTIMATE]`; W3C defaults are −24 / 30 / 12 / 0.003 / 0.25 `[MEASURED]` |

**What the procedural path buys** `[DERIVED]`:

| Metric | Sample sheet | Procedural + 2 beds | Δ |
|---|---:|---:|---:|
| Audio download | **3.554 MiB** Ogg | **≈ 1.46 MiB** | **−59 %** |
| Decoded resident PCM | **34.1 MiB** mono int16 (136.6 MiB f32 stereo) | **≈ 0.4 MiB** + streamed beds | **−99 %** |
| Files authored per theme | 52 sprites + 4 containers | **2** | −96 % |
| Per-theme audio time | 12–25 h (industry: **2–4 weeks** for full bespoke [20]) | **~1 h** (retune ~30 synth tokens) | −95 % |
| Pitch ladders | pre-baked or runtime `rate()` | free and exact | — |
| Ceiling | high | **capped** — a synthesised bell will not beat a recorded one | — |

**Hybrid is the right default `[DERIVED]`:** procedural for all 50 one-shots (impacts, clicks, risers,
bells — synthesis' home ground), files for the 2 long beds (synthesis' weakness). Ship the full sample
sheet only for a flagship title.

**Runtime rules for both paths** `[MEASURED]` [26]:

| Rule | Value |
|---|---|
| Latency, event → audible | **≤ 30 ms** |
| Render quantum | **128 frames** = 2.90 ms @44.1 kHz, 2.67 ms @48 kHz |
| Bias | **audio late, never early** (tolerance −125 ms late vs +45 ms early) |
| Never schedule a cue from | a `requestAnimationFrame` tick or a tween `onComplete` |
| Autoplay | `AudioContext` starts suspended; play a **real audible cue** on the first gesture |
| `autoSuspend` | **false**; handle `visibilitychange` yourself |
| Polyphony cap | **12** voices, oldest-steal; same-cue retrigger guard **35 ms** |
| Voice pool | **16** |

---

# 5. QA checklist — the build is not done until every box is ticked

Every item is pass/fail with a numeric gate. No subjective entries.

## 5.1 Math verification

| # | Gate | Threshold |
|---:|---|---|
| M1 | Simulated RTP over **≥ 10 000 000** spins | within **± 0.20 pp** of target (reference declares `rtp: 0.97` [5]) |
| M2 | Browser build and simulator share the **byte-identical** math module | hash-compared in CI |
| M3 | Zero `Math.random()` in the outcome path | grep gate; cosmetic uses commented `// cosmetic` |
| M4 | Hit rate inside the declared volatility band | low 35–45 % · med 25–35 % · high 20–28 % · extreme 12–20 % |
| M5 | Avg win per hitting spin = `baseRTP / hitRate` in band | low 0.6–0.9× · med 1.0–1.5× · high 1.5–2.5× · extreme 2.5–5× |
| M6 | Bucket histogram attached | 0× · 0–1× · 1–5× · 5–20× · 20–50× · 50–100× · 100–500× · 500–1000× · 1000×+ |
| M7 | Max win **reachable** | `P(maxWin) > 0` observed in simulation, not asserted (reference caps `max_win: 5000×` [5]) |
| M8 | Largest realistic feature outcome within **2–3×** of the cap | else the cap is decorative |
| M9 | SD per spin reported | — |
| M10 | Bonus trigger frequency as **1 in N** | ± 5 % of target |
| M11 | Bonus-buy price vs simulated buy EV | buy RTP within **± 0.5 pp** of base (reference: base cost 1.0, buy cost **100.0**, both `rtp: 0.97` [5]) |
| M12 | Every paytable line on the info screen matches `math.json` | automated diff |
| M13 | Feature RTP contribution % per feature | sums to total ± 0.1 pp |
| M14 | RGS payload format valid | `index.json` + lookup CSV (`simulation, probability, payoutMultiplier` as **uint64**) + `.jsonl.zst` game-logic file, **3 files per bet mode**, third CSV column **exactly** matching the logic file `[MEASURED]` [23] |

## 5.2 Timing verification

| # | Gate | Value |
|---:|---|---|
| T1 | Button press → first reel motion | **≤ 60 ms** |
| T2 | Per-reel stop stagger | **145 ms**, non-zero, **identical in turbo** `[MEASURED]` [1] |
| T3 | Reel-0 → reel-4 stop spread | **580 ms** (4 × 145) |
| T4 | Landing overshoot | **0.30 × cell = 36 px** normal, **0.05 × cell = 6 px** turbo `[MEASURED]` [1] |
| T5 | Bounce-back speed | **0.15**, unchanged between normal and turbo `[MEASURED]` [1] |
| T6 | Turbo raises travel speed only | `reelSpinSpeed` 3 → 5, `reelPreSpinSpeed` 2 → 5 `[MEASURED]` [1] |
| T7 | Symbol landing settle | 180–220 ms, `back.out(1.70158)` = **+10.00 %** overshoot peaking at **58 %** of duration |
| T8 | Anticipated reel padding multiplier | **10** vs normal **1.2** = **8.33× travel** `[MEASURED]` [1] |
| T9 | Cascade fall intervals (tumble games) | in **30 ms**, out **20 ms**; turbo **0 / 0** `[MEASURED]` [1] |
| T10 | Win-tier `presentDuration` ladder, all 10 | **0 / 600 / 1000 / 1500 / 2000 / 6000 / 18000 / 20000 / 26000 / 32000 ms** `[MEASURED]` [4] |
| T11 | Every big tier is an explicit **intro → idle → outro** triple | 5 tiers × 3 clips `[MEASURED]` [4] |
| T12 | Counter roll-up fits inside `presentDuration − intro − outro` | BIG WIN usable ≈ **4 500 ms** |
| T13 | Visible digit-change rate | **≤ 20–25 /s** (40–50 ms per increment) |
| T14 | Roll-up crossing a threshold upgrades the banner mid-count | observed |
| T15 | Nothing animates in unison | every group staggered ≥ **20 ms** |
| T16 | `ticker.maxFPS` | **59.99** (exactly 60 silently disables the cap) |
| T17 | `ticker.minFPS` | 30 → `deltaMS` capped at 33.3 ms |
| T18 | No frame-count logic (`if (++frames > 30)`) | grep gate; all motion `deltaMS`-driven |
| T19 | Verified at **60 / 90 / 120 / 144 Hz** | reel travel identical px/s at all four |
| T20 | Sheet fps | **30**, `animationSpeed = 0.5`. **25 fps banned** (clean on 0 of 6 common refresh rates) |

## 5.3 Audio coverage

| # | Gate |
|---:|---|
| A1 | **All 52 manifest cues fire ≥ once** in an instrumented 10 000-spin run. A cue that never fires is dead weight or a missing wire |
| A2 | **Cue keys in the sheet == cue keys in the type union.** The reference fails this: 52 sprites vs 51 declared names, `tumble_win_5` orphaned `[MEASURED]` [3][7] |
| A3 | Reel stop, scatter land, tumble step, multiplier verb and each win tier each have their own cue |
| A4 | Reel-stop pitch ladder: **+1.5 st/reel** (5 reels) or **+1.0 st/reel** (7 reels), span **+6.0 st**, hard cap **+9 st** |
| A5 | Round-robin variants ≥ **5** for any cue that can fire ≥ 3× per spin |
| A6 | Random detune **± 25 cents** on impacts, **± 4 %** rate on UI |
| A7 | Round-robin members length-matched within **± 7 ms** (measured reference: 6.78 ms) |
| A8 | Music has ≥ 2 states and ducks per the duck table (−1 / −2 / −3 / −6 / −9.1 / −12 dB) |
| A9 | Pre-reveal mute: ramp out **20 ms**, hold ~**800 ms** (IQR 515–1 439), ramp in **100 ms**, sources keep running |
| A10 | No hard `stop()` on a looping bed — minimum **220 ms** release |
| A11 | First user gesture produces an **audible** cue |
| A12 | Tab hidden → muted; tab visible + context running → restored |
| A13 | No per-play `on('end')` listener registration (use `once()` or one dispatcher) |
| A14 | Integrated loudness **−16 LUFS**, true peak **≤ −1 dBTP**, LRA **8–10 LU** on a 3-minute capture `[MEASURED]` targets [22][26] |
| A15 | Turbo does not drop reel-stop cues — fix by shortening the cue, not by `forcePlay: false` |
| A16 | Decoded resident PCM measured and **≤ 20 MiB** after the one-shot/music split |

## 5.4 Responsive and device checks

| # | Gate | Value |
|---:|---|---|
| R1 | Renders correctly at | **1422 × 800**, **1600 × 900**, **800 × 1422** `[MEASURED]` canvases [1] |
| R2 | Extreme aspects | 4:3 (1024 × 768) and 21:9 (2560 × 1080) — no clipped board, no letterboxed frame |
| R3 | Safe-area insets | `env(safe-area-inset-*)` honoured in both orientations |
| R4 | No load-bearing art inside the outer **7 %** of the background | against the measured 14.7 % overscan |
| R5 | DPR clamp | **≤ 2**; DPR 3 at `resolution: 3` renders **2.25×** the pixels for no visible gain |
| R6 | Draw calls per frame | **< 100**; target **21–37** |
| R7 | Frame budget | **16.67 ms**; mid-mobile split JS ≤ 6.0 / Pixi ≤ 3.5 / GPU ≤ 5.5 / slack ≥ 1.7 ms |
| R8 | Texture memory | **≤ 100 MB**; target **≤ 20.2 MiB** at ASTC 6×6 |
| R9 | `maximumTextureSize` in the packer | **2048**, not the AssetPack default of 4096 `[MEASURED]` [8] |
| R10 | Live filters | ≤ **1** mid mobile, **0** budget mobile |
| R11 | Masks | exactly **1** axis-aligned rect scissor mask for the reel viewport |
| R12 | Particles alive | ≤ **900** mid mobile, ≤ **400** budget mobile |
| R13 | Simultaneous Spine skeletons / bones | ≤ **18** / ≤ **600** |
| R14 | Dynamic `Text` re-rasterised per frame | **0** — BitmapText/MSDF only |
| R15 | Half-resolution asset set exists | AssetPack `resolutions: { default: 1, low: 0.5 }` `[MEASURED]` [8] |
| R16 | Cold load on throttled 4G | first interactive ≤ **3 s**, preload ≤ **1.5 MB** |
| R17 | 30-minute soak | no monotonic heap growth, no GC hitch > **50 ms** |
| R18 | Backgrounded then resumed | reels do not teleport (`minFPS` clamp working) |

## 5.5 Compliance gates (jurisdiction profile, not a nice-to-have)

UKGC RTS 14 as amended, **in force 17 January 2025** `[MEASURED]` [13]. These are hard build switches;
put them in `engine/compliance/jurisdictionProfiles.ts` and fail the build if a profile is unset.

| # | Clause | Requirement | Build switch |
|---:|---|---|---|
| C1 | **14D** | Minimum **2.5 s** between game cycles for slots; the player must **release and re-press** start each cycle | `minCycleMs: 2500`, `requireDiscreteInput: true` |
| C2 | **14G** | Minimum **5 s** between cycles for casino games **excluding slots and P2P poker** | `minCycleMs: 5000` on non-slot products |
| C3 | **14E** | The system **must not permit reducing the time until the result is presented** — turbo/quick-spin prohibited | `SPIN_OPTIONS_FAST` **disabled** in GB profile; note the reference SDK ships it enabled |
| C4 | **14F** | Must **not celebrate a return ≤ total stake** | `winTier` 0 and any `win ≤ stake` → no banner, no stinger, no coin loop |
| C5 | **14C** | No functionality that facilitates playing multiple games simultaneously | single-instance guard |
| C6 | **14A** | Must not encourage chasing losses, increasing stake, or continuing after the player indicated they wish to stop | no "double your bet?" prompts, no post-session re-engagement modal |
| C7 | autoplay | **Autoplay for slots is not permitted** | `autoplay: false` in GB profile |
| C8 | **14B** | No cancel-withdrawal option | platform-side |
| C9 | display | Time and spend elapsed must be displayable | session panel |

**Design consequence `[DERIVED]`:** the measured 10-tier `presentDuration` ladder tops out at
**32 000 ms** for MAX WIN, and the 2.5 s floor applies **between cycles**, not to presentation — so
the ladder is compliant. But **C3 makes turbo a per-jurisdiction feature, not a global one**, and **C4
makes the tier-0/tier-1 "zero" and "standard" rows load-bearing**: a 0.5× return must produce *no*
celebration in a GB build while still producing one elsewhere. Build both paths from day one; retrofitting
is a full pass through win presentation.

## 5.6 Feel checklist

| # | Gate |
|---:|---|
| F1 | A landing animation exists and plays for **every** symbol kind — not a generic fallback pulse |
| F2 | A win animation exists and plays for **every** paying symbol |
| F3 | Reel stops staggered with overshoot and settle — never linear, never simultaneous |
| F4 | Anticipation fires on the right condition, slows the remaining reels by **≥ 8.33×**, and has its own audio that resolves on the outcome |
| F5 | Win-tier ladder has **10** tiers and the top tier is reachable |
| F6 | Roll-up is non-linear and its audio tracks the displayed count |
| F7 | Multiplier has **≥ 4 distinct verbs** (increment / combine / apply / reset), each with scale punch, sound, and a colour tier |
| F8 | Multiplier apply has a travel path and an impact at the destination |
| F9 | Feature trigger has a freeze / flash / **silence** beat before the transition |
| F10 | Every symbol has 4 named clips — validator-checked |
| F11 | Turbo removes the settle rather than speeding it up |
| F12 | 12 symbols share one visual language: line weight, 12-token palette, light direction, optical fill inside the measured bands (high 94–100 %, low 77–90 %) |
| F13 | No symbol wanders inside its cell during a win clip (`updateAnchor` / `CropKeepPos`) |
| F14 | No dark rim on any cut-out symbol (colour bleed ≥ 4 px) |
| F15 | 100 spins with sound off — the game still reads. 100 with the screen off — the audio still reads |

## 5.7 Build and boundary gates

| # | Gate |
|---:|---|
| B1 | `git diff engine/` on the reskin branch is **empty** |
| B2 | `atlasValidator` green: **≥ 110 named region slots, 20 skeletons, 4 animations/symbol, 15 banner clips, 52 audio keys** |
| B3 | Zero unused theme regions (warn) |
| B4 | `theme.json` contains **0** millisecond values |
| B5 | Every texture is KTX2/Basis or ASTC; **0** raw PNG in the bundle except MSDF pages |
| B6 | Every Spine export is `.skel` binary; **0** `.json` skeletons |
| B7 | Font licence file present in `themes/<id>/font/` |
| B8 | `GENSPEC.md` archived: model + SHA-256, LoRA config, seed schedule, palette tokens, prompt set, dated copy of every generator's ToS |
| B9 | Total download **≤ 12 MB**; preload **≤ 1.5 MB** |
| B10 | Every string key present in every shipped locale |
| B11 | Jurisdiction profile explicitly set; GB profile builds with turbo and autoplay off |

---

# 6. Time budget for a 2–3 person team

Team shape: **1 engineer (FT), 1 artist/technical-artist (FT), 1 math+audio (half-time)** = 2.5 FTE.
All figures `[ESTIMATE]` unless the underlying asset count is `[MEASURED]`.

## 6.1 The industry baseline we are beating

`[OBSERVED]` [19][20][25]:

| Stage | Conventional | Source |
|---|---|---|
| Focused 2D symbol set | **6–8 weeks**, from **EUR 8 000** | [19] |
| Full 2D art package (symbols, bg, UI, animation, bonus screens) | **10–14 weeks**, **EUR 15 000–35 000** | [19] |
| 3D slot with character animation | **14–20+ weeks** | [19] |
| Base game art | 4–8 weeks | [20] |
| Win/idle/transition animation | 3–6 weeks, often parallel | [20] |
| Bonus game art | 2–5 weeks per bonus | [20] |
| Sound design | **2–4 weeks**, last production step | [20] |
| **Full single-slot art project** | **10–18 weeks** | [20] |
| Whole game, simple → complex | **3–6 months → 12+ months** | [25] |
| Whole game cost | **$10 000 → $200 000+** | [25] |
| Revision rounds at concept | 2 typical | [19] |

**That is the number to beat: 10–18 weeks of art alone, on a 100+ asset manifest.**

## 6.2 First game on a new engine (one-time cost)

| Stage | Person-hours | Owner | Notes |
|---|---:|---|---|
| Engine skeleton: loader, state machine, RGS transport | 60 | eng | |
| Math core + simulator sharing one module | 50 | math | RGS format §5.1 M14 |
| Reels, mask, symbol container, spin physics | 55 | eng | port the measured constants §1.2 |
| Timing pass with **placeholder coloured rectangles** | 30 | eng | must feel right as boxes |
| Anticipation + win presentation (10 tiers) | 45 | eng | |
| Procedural audio graph + event map + duck table | 45 | audio | one-time; reused by every theme |
| Theme token system + atlas validator + build pipeline | 40 | eng | **the reskin machine itself** |
| Screens: intro, paytable, rules, buy menu, autoplay, history | 45 | eng | |
| Responsive layout + safe areas + device tiers | 30 | eng | |
| Compliance profiles (§5.5) | 12 | eng | cheap now, expensive later |
| Art pipeline: gen → cut-out → pack → KTX2 scripts | 25 | TA | one-time |
| Spine rig template + 4-clip contract | 20 | TA | |
| First theme's art (§6.3) | 96 | TA | |
| QA harness: sim runner, Playwright scenarios, perf capture | 35 | eng | |
| Integration, bugfix, buffer (20 %) | 118 | all | |
| **Total** | **≈ 706 h** | | ≈ **9 elapsed weeks** at 2.5 FTE |

## 6.3 Nth reskin on the proven engine

| # | Stage | Hours | Owner | Runs parallel with |
|---:|---|---:|---|---|
| 1 | Theme brief → art direction lock (1 hero image, 12-token palette, `GENSPEC.md`) | **6** | TA | — |
| 2 | Math config: reuse core, retune weights/paytable to the target profile | **12** | math | 1, 3 |
| 3 | Symbol generation: LoRA train (~3 h) + 6 grid renders + selection | **14** | TA | 2 |
| 4 | Cut-out, despill, bleed, alpha-box check ×12 | **6** | TA | 2 |
| 5 | **Spine rigging, 12 symbols × 42–75 min** | **12** (range 8.4–15) | TA | 2, 6 |
| 6 | Background: 5 layers gen + cleanup + parallax tuning | **8** | TA | 5 |
| 7 | Frame, housing, glow, marquee, FS screens, big-win banner | **10** | TA | — |
| 8 | UI chrome: swap the ~40 % themed regions, tint the rest | **5** | TA | — |
| 9 | Fonts: licence, MSDF bake, tint ramp per tier | **2** | TA | — |
| 10 | Atlas pack + ASTC/Basis transcode + validator green | **4** | eng | — |
| 11 | Audio: 2 beds (source/licence) + ~30 synth token retune | **10** | audio | 3–9 |
| 12 | Strings + localisation keys | **3** | eng | — |
| 13 | Screens content: paytable, rules, buy copy | **5** | eng | — |
| 14 | Timing/feel pass on real art | **8** | eng | — |
| 15 | QA: §5.1–5.7 full pass + 10 M-spin sim + device matrix | **12** | all | — |
| 16 | Fix pass | **10** | all | — |
| | **Subtotal** | **127** | | |
| | **Buffer 20 %** | **25** | | |
| | **Total** | **≈ 152 person-hours** | | |

**Elapsed `[DERIVED]`:** 152 h at 2.5 FTE with the parallelism above ≈ **8–10 working days**.

**Against the measured industry baseline `[DERIVED]`:** art alone is quoted at 10–18 weeks [20]; this
pipeline puts *the whole game* at 1.6–2 weeks. Against a 3–6 month conventional build [25] at 2.5 FTE
(≈ 1 300–2 600 h), 152 h is an **8.5–17× reduction in person-hours**. That multiple only exists because
stages 1, 10, 11 and 14 are cheap, and they are only cheap because §2 (the boundary), §3.7
(rig-not-frames) and §4.3 (procedural audio) were paid for once in §6.2.

## 6.4 Critical path

| Rank | Path | Hours | Why it dominates |
|---:|---|---:|---|
| 1 | brief → symbol gen → cut-out → **rig** → atlas → timing pass → QA | **6 + 14 + 6 + 12 + 4 + 8 + 12 = 62 h** | rigging is serial per symbol and gates the timing pass |
| 2 | brief → math retune → sim → QA | 30 h | fully parallel |
| 3 | brief → background/frame/UI → atlas | 33 h | parallel |
| 4 | audio | 10 h | parallel |

**Shortening it `[DERIVED]`:** the only lever with real leverage is rigging throughput.
(a) Rig low-pay symbols with the 81-vertex PixiJS mesh deformer instead of Spine: −15 min each →
**−1.0 h**. (b) Build a **rig template per symbol class** so §3.7 step 3 becomes "retarget", not
"author": **−25 to −40 %** of 12 h → **−3 to −5 h**. Do (b).

## 6.5 What actually blows the schedule

| Cause | Typical overrun | Prevention |
|---|---:|---|
| Attempting frame-by-frame AI animation | **+40–120 h**, then abandoned | §3.6 — banned |
| Symbol set that doesn't cohere; re-generating one at a time | +20–40 h | §3.2 lever 3 — one grid, one latent |
| Art before math and timing are locked | +30–60 h re-tuning | order: math → boxes → timing → art |
| Boundary leak (per-theme code) | compounds on every future reskin | §2.2 CI gate |
| Missing atlas regions found at runtime | +8–20 h blind debugging | §2.4 build-time validator |
| Audio left to the end (industry default: it *is* the last step [20]) | +15 h, or ships with silent events | §5.3 A1/A2 |
| Discovering the texture budget at device-test time | +20 h re-export | §1.11 — budget in the build sheet from day 1 |
| Font licensing discovered at submission | days | §5.7 B7 |
| Compliance switches retrofitted | +25–50 h through win presentation | §5.5 from day one |

## 6.6 Tooling cost sheet

| Tool | Cost | Note | Tag |
|---|---:|---|---|
| Spine **Professional** | **$379** one-off | meshes/weights required — Essential ($69) is insufficient | `[MEASURED]` [12] |
| Spine **Enterprise** | **$2 499/yr + $379 per extra seat** | mandatory at ≥ **$500 000** annual revenue | `[MEASURED]` [12] |
| Real-ESRGAN | free / OSS | `x4plus`, `x4plus_anime_6B`, `realesr-general-x4v3` | `[MEASURED]` [16] |
| Topaz Gigapixel | **$29/mo or $149/yr**, subscription-only since Oct 2025 | tends to add realism to stylised art | `[MEASURED]` [16] |
| rembg / BiRefNet | free / OSS | 17 FPS @1024² FP16, ~3.5 GB VRAM on a 4090 | `[MEASURED]` [15] |
| PixiJS AssetPack, `audiosprite`, `msdf-bmfont-xml` | free / OSS | the whole build pipeline | `[MEASURED]` [8][9][11] |
| Text-to-SFX | **40 credits/s** of generated audio | 0.1–30 s per generation | `[MEASURED]` [14] |
| Stake Engine math-sdk / web-sdk | free / OSS | Python ≥ 3.12 + Rust for the optimiser | `[MEASURED]` [23] |

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "_meta": {
    "doc": "references/ux/02-production-pipeline-and-asset-generation.md",
    "primarySource": "StakeEngine/web-sdk apps/lines + apps/cluster (constants.ts, assets.ts, sound.ts, winLevelMap.ts, config.ts), 11 measured .atlas/.json page headers, sounds.json audiosprite map",
    "secondarySources": ["PixiJS AssetPack defaults", "msdf-bmfont-xml defaults", "rembg bg.py defaults", "audiosprite defaults", "Spine pricing", "UKGC RTS 14 (17 Jan 2025)", "ElevenLabs SFX API", "BiRefNet benchmarks", "Real-ESRGAN/Topaz", "Game-Ace slot art production spec"],
    "siblingDocs": ["references/feel/04-sound-design-and-audio-layering.md", "references/feel/05-animation-tech-spritesheets-spine-pixi.md"],
    "confidenceLegend": ["MEASURED", "OBSERVED", "DERIVED", "ESTIMATE"]
  },

  "geometry": {
    "symbolSizePx": 120,
    "symbolSizePxCluster": 80,
    "boardDimensions": [5, 3],
    "boardSizePx": [600, 360],
    "reelPadding": 0.53,
    "symbolTextureToCellRatio": 1.667,
    "symbolShipPxFor120Cell": 200,
    "highSymbolSizeXCell": 0.9,
    "lowSymbolSizeXCell": 0.9,
    "specialSymbolSizeXCell": 1.0,
    "multiplierBadgeSizeXCell": 0.3,
    "desktopCanvas": [1422, 800],
    "landscapeCanvas": [1600, 900],
    "portraitCanvas": [800, 1422],
    "desktopRatio": 1.7775,
    "landscapeRatio": 1.7778,
    "portraitRatio": 0.5627,
    "backgroundRatioLandscape": 2.039,
    "backgroundRatioPortrait": 0.5625,
    "backgroundRatioPortraitExact": "1242/2208",
    "backgroundOverscanPct": 14.7,
    "backgroundBleedPerSidePct": 7.35,
    "motionBlurVelocity": 31,
    "zIndexBackgroundBackdrop": -3,
    "zIndexBackgroundNormal": -2,
    "zIndexBackgroundFeature": -1,
    "devicePixelRatioClamp": 2,
    "spineAssetExportScale": 2,
    "touchTargetMinPx": 44,
    "spinButtonMinPx": 56
  },

  "measuredAtlasPages": [
    { "file": "symbols.webp",        "px": [1032, 1032], "regions": 81 },
    { "file": "symbols2.webp",       "px": [1969, 1222], "regions": 247 },
    { "file": "symbols3.webp",       "px": [1606, 1564], "regions": 31 },
    { "file": "big_wins.webp",       "px": [680, 1017],  "regions": 17 },
    { "file": "fs_screen.webp",      "px": [1744, 1243], "regions": 8 },
    { "file": "mm_bg.webp",          "px": [2028, 1439], "regions": 18 },
    { "file": "anticipation.webp",   "px": [1140, 1036], "regions": 19 },
    { "file": "reelhouse_glow.webp", "px": [1913, 977],  "regions": 3 },
    { "file": "transition.webp",     "px": [1219, 1042], "regions": 15 },
    { "file": "reels_frame.png",     "px": [1791, 1909], "regions": 8 },
    { "file": "symbolsStatic.webp",  "px": [386, 1645],  "regions": 17 }
  ],
  "textureTotals": {
    "pagesMeasured": 11,
    "pagesFullManifest": 26,
    "pagesPrescriptiveTarget": 20,
    "regionsMeasured": 469,
    "pixelsMeasured": 20134798,
    "meanPagePixels": 1830436,
    "meanPageEquivalentSquare": 1353,
    "rgba8888MiBMeasured11": 76.81,
    "astc6x6MiBMeasured11": 8.53,
    "etc2MiBMeasured11": 19.20,
    "pixelsExtrapolated26": 47591336,
    "rgba8888MiB26": 181.6,
    "astc6x6MiB26": 20.2,
    "etc2MiB26": 45.4,
    "budgetAndroidTextureCeilingMB": 100,
    "uncompressedOverrunFactor": 1.82,
    "astcHeadroomFactor": 4.95,
    "anyPageIsPowerOfTwo": false,
    "atlasFilter": "Linear,Linear",
    "atlasWrap": "ClampToEdge",
    "mipmaps": false,
    "pageFormat": "webp"
  },

  "symbolSourcePx": {
    "h1": [200,200], "h2": [200,199], "h3": [200,188], "h4": [190,194], "h5": [189,192],
    "l1": [200,175], "l2": [172,159], "l3": [166,171], "l4": [155,173],
    "w": [195,195], "s": [189,190], "explodedW": [188,159],
    "m1_2x": [182,190], "m1_4x": [182,190], "m2_5x": [200,193], "m2_7x": [200,193], "m3_10x": [200,192]
  },
  "symbolGeneratePx": { "highPay": 800, "lowPay": 680, "wild": 780, "scatter": 760, "gridSheet": [2048, 2730] },
  "downsampleRatio": 4,
  "downsampleFilter": "lanczos3",
  "opticalFillHighPct": [94, 100],
  "opticalFillLowPct": [77, 90],
  "multiplierArtTiers": 3,
  "multiplierValuesCovered": [2, 4, 5, 7, 10],

  "spinPhysics": {
    "reelSpinDelayMs": 145,
    "reelStopSpread5ReelMs": 580,
    "reelPreSpinSpeedNormal": 2,
    "reelPreSpinSpeedFast": 5,
    "reelSpinSpeedNormal": 3,
    "reelSpinSpeedFast": 5,
    "reelSpinSpeedBeforeBounce": 4,
    "reelBounceSizeMultiNormal": 0.30,
    "reelBounceSizeMultiFast": 0.05,
    "reelBounceBackSpeed": 0.15,
    "reelPaddingMultiplierNormal": 1.2,
    "reelPaddingMultiplierAnticipated": 10,
    "anticipationTravelRatio": 8.33,
    "symbolFallInSpeed": 3.5, "symbolFallInIntervalMs": 30,
    "symbolFallOutSpeed": 3.5, "symbolFallOutIntervalMs": 20,
    "symbolFallSpeedFast": 7, "symbolFallIntervalFastMs": 0,
    "pressToMotionMaxMs": 60,
    "symbolLandSettleMs": [180, 220],
    "symbolLandEase": "back.out(1.70158)",
    "backOutOvershootPct": 10.0,
    "backOutPeakAtPctOfDuration": 58.0,
    "minStaggerMs": 20,
    "sheetFps": 30, "animationSpeedFor30Fps": 0.5, "bannedSheetFps": 25,
    "tickerMaxFps": 59.99, "tickerMinFps": 30
  },

  "winTiers": {
    "count": 10,
    "aliases": ["zero","standard","small","nice","substantial","big","superwin","mega","epic","max"],
    "presentDurationMs": [0, 600, 1000, 1500, 2000, 6000, 18000, 20000, 26000, 32000],
    "bigTierStartsAtIndex": 6,
    "bigTierClipNames": ["intro", "idle", "outro"],
    "bigTierBgm": ["bgm_winlevel_big","bgm_winlevel_superwin","bgm_winlevel_mega","bgm_winlevel_epic","bgm_winlevel_max"],
    "bannerAtlasPx": [680, 1017],
    "bannerRegions": 17,
    "digitChangeRateMaxPerSec": 25,
    "rollupUsableMsBig": 4500
  },

  "mathReference": {
    "rtp": 0.97,
    "numReels": 5,
    "numRows": [3,3,3,3,3],
    "paylines": 20,
    "baseCost": 1.0,
    "buyBonusCost": 100.0,
    "maxWinX": 5000,
    "symbolPayouts5x": { "H1": 20, "W": 20, "H2": 15, "H3": 10, "H4": 8, "L1": 5, "L2": 3, "L3": 3, "L4": 2, "L5": 1 },
    "rgsFilesPerBetMode": 3,
    "rgsLookupColumns": ["simulation", "roundProbability", "payoutMultiplier"],
    "rgsLookupDtype": "uint64",
    "rgsLogicFormat": "jsonl.zst"
  },

  "backgroundLayers": [
    { "id": "bg_far",  "landscapePx": [2048,1024], "portraitPx": [1152,2048], "parallax": 0.00, "loopMs": 20000 },
    { "id": "bg_mid",  "px": [1024,1024], "parallax": 0.15, "loopMs": 12000 },
    { "id": "bg_near", "px": [1024,1024], "parallax": 0.35, "loopMs": 6000 },
    { "id": "mm_bg",         "measuredPx": [2028,1439], "regions": 18, "parallax": 0.50, "type": "spine" },
    { "id": "mm_bg_feature", "type": "spine", "parallax": 0.50 }
  ],
  "backgroundSafeMarginPct": 7,
  "backgroundIndustryBasePx": [1920, 1080],
  "backgroundIndustryPortraitPx": [1080, 1920],

  "marquee": {
    "chasePeriodMs": 1200, "chaseDutyPct": 35, "bulbRampOnMs": 90, "bulbRampOffMs": 180,
    "chasePeriodAnticipationMs": 420, "chaseDutyAnticipationPct": 60, "ease": "power2.inOut",
    "instancedLightRegions": 9
  },

  "fonts": {
    "fieldType": "msdf",
    "msdfFontSize": 42, "msdfTextureSize": [2048,2048], "msdfTexturePadding": 2, "msdfDistanceRange": 3,
    "msdfPot": false, "msdfSquare": false, "msdfBorder": 0,
    "displayGlyphs": 50, "displayPagePx": 512,
    "uiGlyphs": 220, "uiPagePx": 1024,
    "referenceBakedColourways": 4,
    "recommendedPages": 2,
    "counterMustUseBitmapText": true
  },

  "particles": {
    "textures": ["p_dot_soft:64","p_spark_streak:128x32","p_star4:128","p_smoke:256","p_shard:64","p_ring:256","p_coin:128"],
    "genericCount": 6, "themedCount": 1,
    "pagePx": 512, "pageFillPct": 67,
    "budgets": {
      "symbolWinSparkle": { "desktop": 40, "midMobile": 16, "budgetMobile": 8 },
      "coinShowerBigWin": { "desktop": 400, "midMobile": 140, "budgetMobile": 70 },
      "coinShowerMaxWin": { "desktop": 1200, "midMobile": 400, "budgetMobile": 180 },
      "reelStopDust":     { "desktop": 24, "midMobile": 10, "budgetMobile": 0 },
      "ambientMotes":     { "desktop": 120, "midMobile": 40, "budgetMobile": 0 },
      "hardCeiling":      { "desktop": 4000, "midMobile": 900, "budgetMobile": 400 }
    }
  },

  "assetPackTexturePacker": {
    "defaults": {
      "textureFormat": "png", "padding": 2, "fixedSize": false, "width": 1024, "height": 1024,
      "powerOfTwo": false, "allowTrim": true, "allowRotation": true, "alphaThreshold": 0.1,
      "scale": 1, "resolution": 1, "nameStyle": "relative", "removeFileExtension": false,
      "autodetectAnimations": true, "addFrameNames": false,
      "resolutions": { "default": 1, "low": 0.5 }, "fixedResolution": "default", "maximumTextureSize": 4096,
      "compressPng": { "quality": 90 }, "compressWebp": { "quality": 80, "alphaQuality": 80 },
      "compressAvif": false, "compressBc7": false, "compressAstc": false, "compressBasis": false, "compressEtc": false
    },
    "shipOverrides": {
      "textureFormat": "webp", "width": 2048, "height": 2048, "maximumTextureSize": 2048,
      "compressWebp": { "quality": 85, "alphaQuality": 90 },
      "compressAstc": true, "compressBasis": true,
      "allowTrimAnimationFrames": false,
      "trimModeStatic": "Trim", "trimModeAnimationFrames": "CropKeepPos",
      "updateAnchorRequiredForAnimClips": true
    },
    "colorBleedPx": 4, "bleedIterations": 2, "premultiplyAlpha": true,
    "anchorWalkPxOn200Symbol": 18, "anchorWalkPctOf120Cell": 15,
    "haloRimPxAt1to1": 1, "haloRimPctOfSymbolWidth": [0.5, 1.5]
  },

  "downloadBudget": {
    "totalTargetMB": 12,
    "preloadTargetKB": 1500,
    "bundle0BootKB": 250,
    "bundle1BaseMB": 8,
    "bundle2FeatureMB": 5,
    "preloadedAssetIds": ["loader","pressToContinueText","foregroundAnimation","foregroundFeatureAnimation","progressBar","sound"],
    "texturesKtx2Etc1sEstimateMB": 7.1,
    "texturesWebpQ85EstimateMB": [9, 15],
    "spineSkelTotalKB": [160, 600],
    "audioSampleSheetMiB": 3.554,
    "audioProceduralMB": 1.53,
    "firstInteractiveTargetSec": 3
  },

  "themeTokens": {
    "paletteTokens": 12, "winTierColorEntries": 10, "symbolTokenCount": 72,
    "particleTintTokens": 28, "backgroundTokens": 20, "frameTokens": 8,
    "uiRegionTokens": 42, "fontTokens": 13, "audioTokens": 32,
    "approxTotalTokens": 260,
    "millisecondValuesAllowedInTheme": 0,
    "perThemeCodeFiles": 0,
    "perThemeConfigFiles": 2,
    "perThemeBytesPctTarget": 85
  },

  "reskinBoundary": {
    "ciGate": "git diff --name-only origin/main...HEAD | grep -E '^engine/' && exit 1",
    "validatorChecks": ["atlasRegionSlots>=110","spineSkeletons==20","animationsPerSymbol==4","bannerClips==15","audioCueKeys==52","fontGlyphsDisplay>=50","fontGlyphsUi>=220"],
    "validatorRunsAt": "build",
    "knownReferenceDefect": "sounds.json has 52 sprites; SoundName union declares 51; tumble_win_5 orphaned",
    "texturePagesReplacedPerReskin": [20, 26],
    "spineSkeletonsPerTheme": 20,
    "audioFilesReplacedProcedural": 2,
    "audioFilesReplacedSample": 1,
    "stringKeysPerTheme": 120
  },

  "aiGeneration": {
    "usableRateHighPaySymbol": [4, 8],
    "usableRateLowPaySymbol": [8, 15],
    "usableRateWildScatter": [10, 20],
    "usableRateBackground": [2, 4],
    "usableRateFrame": 10,
    "samplesFor12SymbolSet": 72,
    "gridRendersFor12SymbolSet": 6,
    "gridLayout": [3, 4],
    "seedBase": 1337, "seedStridePerSymbol": 1000,
    "generatorDevice": "cpu", "recreateGeneratorPerCall": true,
    "loraDatasetImagesStyle": [20, 30],
    "loraDatasetImagesCharacter": [10, 30],
    "loraRankSdxl": [32, 64], "loraRankRecommended": 32, "loraAlphaEqualsRank": true,
    "loraInitWeights": "gaussian",
    "learningRate": 1e-4, "lrScheduler": "cosine", "lrWarmupSteps": 0,
    "trainResolution": 1024, "trainBatchSize": 1, "gradientAccumulationSteps": 4,
    "maxTrainSteps": [1500, 3000], "checkpointingSteps": 500, "mixedPrecision": "fp16", "maxGradNorm": 1,
    "referenceImagesSupportedModern": 14, "referenceImageMinPx": 1024, "referenceAngles": [3, 6],
    "paletteTokensK": 12, "paletteSnapDeltaE00": 4.0, "paletteColorSpace": "CIELAB",
    "controlnetConditioningScale": [0.55, 0.75],
    "silhouetteFillHighPct": 82, "silhouetteFillLowPct": 78,
    "fullDeterminismEnv": { "CUBLAS_WORKSPACE_CONFIG": ":16:8", "cudnn.benchmark": false, "tf32": false }
  },

  "cutout": {
    "chromaBackgroundHex": "#00FF00",
    "matteModelPrimary": "birefnet-general",
    "matteModelFallback": "isnet-general-use",
    "matteModelCelArt": "isnet-anime",
    "alphaMatting": true,
    "alphaMattingForegroundThreshold": 240,
    "alphaMattingBackgroundThreshold": 10,
    "alphaMattingErodeSize": 10,
    "birefnetNativeMaxPx": 2048,
    "birefnetFps1024Fp16Rtx4090": 17,
    "birefnetVramGB": 3.5,
    "rembgFineStrandLossPct": 40,
    "chokeErodePx": 1,
    "despillRule": "clamp key channel to max(other two) where alpha<1",
    "colorBleedPx": 4, "featherPx": 1, "premultiply": true
  },

  "upscaling": {
    "preferGenerateHighThenDownsample": true,
    "modelPainterly": "RealESRGAN_x4plus",
    "modelFlatCel": "RealESRGAN_x4plus_anime_6B",
    "modelNoisy": "realesr-general-x4v3",
    "outscaleResampler": "LANCZOS4",
    "tileDefault": 0, "tileForLargeBackgrounds": 512,
    "mandatoryPostDownsampleFactor": 2,
    "neverUpscale": ["alpha", "text", "9-slice UI", "fonts"],
    "topazCostPerYearUsd": 149, "topazCostPerMonthUsd": 29, "realEsrganCost": 0
  },

  "animationGeneration": {
    "frameByFrameVerdict": "FAILS",
    "framesNeededFullSet": 1440,
    "samplesAtOneInSix": 8640,
    "atlasMpxIfSheets": 14.4,
    "atlasPagesIfSheets": 8,
    "positionalDriftTolerancePctOfCell": 15,
    "positionalDriftTolerancePxOn200": 18,
    "rigRoute": "one generated image -> Spine skeleton",
    "partsPerSymbol": [6, 14],
    "measuredExplosionParts": 13,
    "measuredWildParts": 9,
    "bonesHighPay": [12, 24], "bonesLowPay": [6, 12],
    "bonesCapPerSymbol": 40, "bonesCapWholeGrid": 600, "boneBudgetSourceCeiling": 2000,
    "meshVertsLight": 20, "meshBonesPerVert": 2, "meshVertsCapV7": 100, "meshVertsCapV8": 250,
    "pixiMeshPlaneGrid": [8, 8], "pixiMeshPlaneVerts": 81,
    "rigMinutesPerSymbol": [42, 75], "rigHoursFor12": [8.4, 15.0],
    "exportFormat": "skel-binary",
    "clipNames": ["idle", "land", "win", "destroy"],
    "clipDurationsMs": { "idle": [2000, 5000], "land": [180, 260], "win": [800, 1200], "destroy": [250, 400] },
    "mixDurationsSec": { "idleToLand": 0.00, "landToIdle": 0.12, "idleToWin": 0.05, "winToIdle": 0.20, "anyToDestroy": 0.00 },
    "spineEssentialUsd": 69, "spineProfessionalUsd": 379,
    "spineEnterpriseUsdPerYear": 2499, "spineEnterpriseExtraSeatUsd": 379, "spineEnterpriseRevenueThresholdUsd": 500000
  },

  "audioManifest": {
    "spriteCount": 52,
    "declaredNameCount": 51,
    "orphanCues": ["tumble_win_5"],
    "containerLengthMs": 404989.61,
    "contentLengthMs": 329288.86,
    "packingEfficiencyPct": 81.3,
    "silenceOverheadSec": 75.70,
    "sampleRateHz": 44100,
    "channels": 1,
    "bitrateKbps": 128,
    "containerFormats": ["mp3", "ogg", "ac3", "m4a"],
    "audiospriteWholeSecondStarts": true,
    "audiospriteMinGapSec": 1,
    "durationsMs": {
      "bgm_main": 132452.83, "bgm_freespin": 69120.00,
      "bgm_winlevel_big": 8000, "bgm_winlevel_superwin": 8000, "bgm_winlevel_mega": 8000,
      "bgm_winlevel_epic": 8000, "bgm_winlevel_max": 8000,
      "jng_intro_fs": 2002.59,
      "sfx_anticipation": 7680.54, "sfx_anticipation_start": 1000.00,
      "sfx_bigwin_coinloop": 17125.01,
      "sfx_btn_general": 58.66, "sfx_btn_spin": 1005.58,
      "sfx_fs_respins": 4062.49,
      "sfx_multiplier_combine_a": 1208.84, "sfx_multiplier_combine_b": 1045.85,
      "sfx_multiplier_explosion_a": 769.27, "sfx_multiplier_explosion_b": 2046.64, "sfx_multiplier_explosion_c": 1202.27,
      "sfx_multiplier_landing": 999.48, "sfx_multiplier_reset": 584.42, "sfx_multiplier_up": 1499.25,
      "sfx_multiplier_update": 1607.82, "sfx_multiplier_win": 3791.68,
      "sfx_reel_stop_1": 243.63, "sfx_reel_stop_2": 246.67, "sfx_reel_stop_3": 240.98,
      "sfx_reel_stop_4": 241.97, "sfx_reel_stop_5": 239.89,
      "sfx_royals_landing": 1199.23, "sfx_scatter_reveal": 1487.37,
      "sfx_scatter_stop_1": 994.85, "sfx_scatter_stop_2": 1344.78, "sfx_scatter_stop_3": 1060.52,
      "sfx_scatter_stop_4": 996.15, "sfx_scatter_stop_5": 997.53,
      "sfx_scatter_win": 1992.97, "sfx_scatter_win_v2": 3670.34, "sfx_superfreespin": 6000.00,
      "sfx_symbols_landing": 1202.59, "sfx_wild_explode": 1401.22,
      "sfx_winlevel_end": 1998.91, "sfx_winlevel_nice": 1474.29, "sfx_winlevel_small": 1000.57,
      "sfx_winlevel_standard": 1250.00, "sfx_winlevel_substantial": 2490.32,
      "sfx_youwon_panel": 2996.69,
      "tumble_win_1": 996.24, "tumble_win_2": 1134.67, "tumble_win_3": 1134.83,
      "tumble_win_4": 998.82, "tumble_win_5": 989.61
    },
    "loopingCues": ["bgm_main","bgm_freespin","bgm_winlevel_big","bgm_winlevel_superwin","bgm_winlevel_mega","bgm_winlevel_epic","bgm_winlevel_max","sfx_bigwin_coinloop"],
    "reelStopSpanMs": 6.78,
    "peakTargetsDbfs": { "reelStop": -10.0, "symbolLand": -10.2, "stinger": [-10.7, -9.0], "musicBed": -12.6, "coinLoop": -19.4 },
    "loudestCueDbfs": -8.7, "quietestCueDbfs": -19.4
  },

  "audioSourcing": {
    "freesoundCC0Commercial": true,
    "freesoundCCBYCommercial": true, "freesoundCCBYRequiresAttribution": true,
    "freesoundCCBYNCCommercial": false,
    "sfxApiDurationSecMin": 0.1, "sfxApiDurationSecMax": 30,
    "sfxApiCreditsPerSecond": 40,
    "sfxApiOutputs": ["mp3", "wav_48khz_nonlooping"],
    "generateOK": ["impact","whoosh","riser","coin","metal"],
    "generateNotOK": ["seamless music loops",">30s beds","tempo/key-matched win beds","pitch ladder variants","sub-100ms UI clicks"],
    "postProcessHighPassHz": 40, "postProcessHighPassSlopeDbPerOct": 12,
    "fadeInMsMin": 2, "fadeOutMsMin": 8,
    "roundRobinLengthMatchToleranceMs": 7
  },

  "proceduralAudio": {
    "cuesReplaced": 50, "filesRemaining": 2,
    "sharedNoiseBufferSec": 2.0, "sharedNoiseBufferSamples44k1": 88200, "sharedNoiseBufferKB": 352.8,
    "uiClickOsc": "square", "uiClickHz": 1200, "uiClickAttackMs": 1, "uiClickDecayTauMs": 12, "uiClickTotalMs": 58.7,
    "betChangeSt": 0.6, "betChangeMs": 60,
    "reelStopF0Hz": 308.2, "reelStopBpQ": 3, "reelStopAttackMs": 2, "reelStopMinus20dbMs": 145, "reelStopTotalMs": 244,
    "reelStopLadderStPerReel5": 1.5, "reelStopLadderStPerReel7": 1.0, "reelStopLadderSpanSt": 6.0, "reelStopLadderCapSt": 9,
    "reelStopDetuneCents": 25, "uiRateJitterPct": 4, "genericRateJitter": [0.95, 1.05],
    "symbolLandMs": 1202, "symbolLandMinus20dbMs": 672,
    "scatterLandMs": [994.85, 1344.78, 1060.52, 996.15, 997.53], "scatterLandLadderSt": [0,0,1,2,3],
    "riserLpStartHz": 180, "riserLpEndHz": 9000, "riserLpQ": 0.8, "riserMs": 1400,
    "subSwellStartHz": 34, "subSwellEndHz": 48, "subSwellMs": 900, "subSwellLeadMs": 900,
    "sirenStartHz": 620, "sirenEndHz": 1240, "sirenSt": 11.98, "sirenPeriodMs": 300, "sirenYelpHz": 3.33,
    "sirenDetuneCents": 9, "sirenBpQ": 5,
    "anticipationBedStPerReel": 3, "anticipationBedCapSt": 12,
    "anticipationFadeInMs": 1000, "anticipationFadeOutMissMs": 220, "anticipationFadeOutHitMs": 60,
    "stingerArpIntervalsSt": [0, 4, 7], "stingerFmRatio": 3.5, "stingerFmIndexStart": 4, "stingerFmIndexEnd": 0.5,
    "stingerTimeToPeakMs": { "small": 3, "standard": 4, "nice": 8, "substantial": 18, "end": 7 },
    "coinLoopRateStart": 0.92, "coinLoopRateEnd": 1.35, "coinLoopEasingExp": 0.6, "coinLoopUpdateMs": 50,
    "multiplierApplyAttackMs": 11, "multiplierApplyTotalMs": 2047, "multiplierApplySubHz": 45,
    "tumbleLadderSt": [0, 7, 8, 11, 12], "tumbleLadderCapStep": 5,
    "coinPickupHz": [660, 880], "coinPickupToneMs": 50,
    "impactSawStartHz": 200, "impactSawEndHz": 50, "impactMs": 80,
    "explosionNoiseLpSweepMs": 500,
    "musicBaseSec": 132.5, "musicFeatureSec": 69.1, "musicCodec": "opus", "musicKbps": 64, "musicChannels": 1, "musicStreamed": true
  },

  "mixer": {
    "musicBusLinear": 0.45, "sfxBusLinear": 0.70, "featureBusLinear": 0.80, "uiBusLinear": 0.50, "masterBusLinear": 1.00,
    "limiter": { "thresholdDb": -6, "kneeDb": 3, "ratio": 20, "attackSec": 0.002, "releaseSec": 0.120 },
    "webAudioCompressorDefaults": { "thresholdDb": -24, "kneeDb": 30, "ratio": 12, "attackSec": 0.003, "releaseSec": 0.25 },
    "targetIntegratedLufs": -16, "consoleReferenceLufs": -23, "consoleRangeLufs": [-25, -20],
    "truePeakCeilingDbtp": -1, "targetLraLu": [8, 10],
    "latencyTargetMs": 30, "renderQuantumFrames": 128,
    "polyphonyCap": 12, "retriggerGuardMs": 35, "voicePool": 16,
    "biasAudioLate": true, "autoSuspend": false,
    "duckTableDb": [-1, -2, -3, -6, -9.1, -12],
    "preRevealMuteRampOutMs": 20, "preRevealHoldMs": 800, "preRevealHoldIqrMs": [515, 1439], "preRevealRampInMs": 100,
    "loopReleaseMinMs": 220
  },

  "compliance": {
    "standard": "UKGC RTS 14, in force 2025-01-17",
    "minCycleMsSlots": 2500,
    "minCycleMsOtherCasino": 5000,
    "requireDiscreteInputPerCycle": true,
    "turboAllowed": false,
    "autoplayAllowedSlots": false,
    "celebrateReturnLessOrEqualStake": false,
    "multiGameSimultaneous": false,
    "cancelWithdrawal": false,
    "clauses": { "14A": "no encouraging chase/increase/continue", "14B": "no cancel withdrawal", "14C": "no multi-game", "14D": "2.5s + discrete input", "14E": "no reducing time to result", "14F": "no celebrating <= stake", "14G": "5s non-slot casino" }
  },

  "qaGates": {
    "simSpins": 10000000,
    "rtpTolerancePp": 0.20, "buyRtpTolerancePp": 0.5, "bonusFreqTolerancePct": 5,
    "histogramBuckets": ["0x","0-1x","1-5x","5-20x","20-50x","50-100x","100-500x","500-1000x","1000x+"],
    "hitRateBands": { "low": [35,45], "medium": [25,35], "high": [20,28], "extreme": [12,20] },
    "avgWinPerHitBands": { "low": [0.6,0.9], "medium": [1.0,1.5], "high": [1.5,2.5], "extreme": [2.5,5.0] },
    "maxWinWithinXOfCap": [2, 3],
    "audioCueCoverageSpins": 10000, "audioCueCoverageRequiredPct": 100,
    "loudnessCaptureMinutes": 3,
    "resolutionsTested": [[1422,800],[1600,900],[800,1422],[1024,768],[2560,1080]],
    "refreshRatesTested": [60, 90, 120, 144],
    "decodedPcmCeilingMiB": 20,
    "drawCallsMax": 100, "drawCallsTypical": [21, 37],
    "frameBudgetMs60": 16.67, "jsBudgetMs": 6.0, "pixiBudgetMs": 3.5, "gpuBudgetMs": 5.5, "slackMs": 1.7,
    "spineSkeletonsMax": 18, "spineBonesMax": 600,
    "liveFiltersMidMobile": 1, "liveFiltersBudgetMobile": 0,
    "reelViewportMasks": 1, "dynamicTextPerFrame": 0,
    "soakMinutes": 30, "maxGcHitchMs": 50
  },

  "timeBudgetHours": {
    "firstGameTotal": 706,
    "firstGameElapsedWeeksAt2p5Fte": 9,
    "reskinSubtotal": 127, "reskinBufferPct": 20, "reskinTotal": 152,
    "reskinElapsedWorkingDays": [8, 10],
    "criticalPathHours": 62,
    "stages": {
      "briefAndArtDirectionLock": 6, "mathConfig": 12, "symbolGeneration": 14, "cutoutAndCleanup": 6,
      "spineRigging12": 12, "background5Layers": 8, "frameHousingScreens": 10, "uiChrome": 5,
      "fonts": 2, "atlasPackAndTranscode": 4, "audio": 10, "strings": 3, "screensContent": 5,
      "timingFeelPass": 8, "qaFullPass": 12, "fixPass": 10
    },
    "rigTemplateSavingPct": [25, 40],
    "industryBaseline": {
      "symbolSetWeeks": [6, 8], "symbolSetCostEur": 8000,
      "fullArtPackageWeeks": [10, 14], "fullArtPackageCostEur": [15000, 35000],
      "threeDSlotWeeks": [14, 20],
      "baseGameArtWeeks": [4, 8], "animationWeeks": [3, 6], "bonusArtWeeksPerBonus": [2, 5],
      "soundDesignWeeks": [2, 4],
      "fullSlotArtProjectWeeks": [10, 18],
      "wholeGameMonths": [3, 12], "wholeGameCostUsd": [10000, 200000],
      "assetsPerCommercialSlot": 100
    },
    "personHourReductionFactor": [8.5, 17]
  },

  "toolingCostUsd": {
    "spineProfessional": 379, "spineEnterprisePerYear": 2499, "spineEnterpriseExtraSeat": 379,
    "topazPerYear": 149, "realEsrgan": 0, "rembgBirefnet": 0,
    "assetPack": 0, "audiosprite": 0, "msdfBmfontXml": 0, "stakeEngineSdk": 0,
    "sfxCreditsPerSecond": 40
  }
}
```

---

## GAPS

Closed since the previous revision: rembg alpha-matting defaults (now `[MEASURED]` from `bg.py`),
`msdf-bmfont-xml` defaults (now `[MEASURED]`), real atlas page dimensions (11 pages now `[MEASURED]`),
text-to-SFX API envelope (now `[MEASURED]`), industry art timeline/cost baseline (now `[OBSERVED]` from
a published production spec).

Still open:

- **The 15 unmeasured atlas pages.** I read 11 of the 26 declared pages. `loader`, `multiframe`
  (globalMultiplier), `tumble_win`, `clusterpay`, `payFrame`, `progressBar`, `freeSpins`, `winSmall`,
  `coin`, `MM_pressanywhere`, `mm_bg_feature` and the 4 BMFont pages are still extrapolated from the
  1.83 Mpx mean. The 181.6 MiB / 20.2 MiB totals are therefore `[DERIVED]`, not measured. **Evidence:**
  fetch the remaining `.atlas` / `.json` headers and the 4 `.fnt` `common scaleW/scaleH` lines.
- **Actual on-disk byte sizes of those pages.** I have pixel dimensions but not the compressed WebP
  bytes, so the "9–15 MB WebP q85" download figure is an estimate. **Evidence:** `Content-Length` on each
  page URL, or a network-tab capture of the reference game booting.
- **Whether the reference's Spine skeletons are `.skel` or `.json`.** `assets.ts` references `.json`
  skeleton paths [2], which contradicts my own "always ship binary" rule. It may be a source-form repo
  that binarises at build. **Evidence:** check the built output of `pnpm build` in `apps/lines`, or the
  `spine-pixi` loader config.
- **Generation accept rates (1-in-4 to 1-in-20 per class).** Pure `[ESTIMATE]`. **Evidence:** log
  accept/reject counts across one real 12-symbol set — a 20-minute instrumentation job on the next reskin.
- **Whether a locked LoRA + grid render actually holds a 12-symbol set within ΔE00 ≤ 4.0.** Proposed,
  not validated. **Evidence:** generate one set, compute pairwise ΔE00 between each symbol's dominant
  5 colours before and after snapping.
- **Per-symbol rig time (42–75 min).** `[ESTIMATE]` assembled from step guesses; it is the critical path,
  so it is the most load-bearing estimate in §6. **Evidence:** time-box the first three symbols of the
  next reskin and record actuals.
- **ASTC 6×6 visual quality on slot art.** The 9× memory saving is arithmetic; whether 6×6 holds up on
  soft glows and gradient backgrounds is untested. **Evidence:** encode `big_wins` and a background page
  at ASTC 4×4, 5×5, 6×6 and compare at DPR 2 on a real handset.
- **Stake Engine approval guidelines.** The approval-guidelines page is a client-rendered SPA and
  returned only a loading shell, so no concrete platform limits (bundle size cap, thumbnail specs, RTP
  bounds, max-win ceiling) were read. **Evidence:** fetch the rendered page with a headless browser, or
  the platform's PDF submission checklist.
- **Non-UK jurisdiction profiles.** Only UKGC RTS 14 was read. MGA, Ontario (AGCO), Denmark and Sweden
  each have their own spin-speed / autoplay / celebration rules. **Evidence:** the corresponding
  technical standards documents; each becomes one row in `jurisdictionProfiles.ts`.
- **Where the reference's 145 ms stagger and 0.30 overshoot sit versus commercial 2021+ titles.** These
  are measured from an open reference SDK, not from a shipped Hacksaw/Nolimit/Pragmatic title.
  **Evidence:** the frame-by-frame corpus in `references/_corpus/measurements/` — cross-check the
  `reelSpinDelay` equivalent against PTS-measured stop deltas on those recordings.
- **Whether 20 pages is achievable, or whether real themes drift back to 26.** The reference ships 26;
  I prescribe 20 by merging FX pages. **Evidence:** pack a real theme against the §1.11 page list and
  count validator overflow and unused-region warnings.

---

## Sources

1. StakeEngine `web-sdk` — `apps/lines/src/game/constants.ts` and `apps/cluster/src/game/constants.ts`
   (`SYMBOL_SIZE` 120/80, `REEL_PADDING 0.53`, board 5×3 → 600×360, `BACKGROUND_RATIO 2039/1000`,
   `PORTRAIT_BACKGROUND_RATIO 1242/2208`, canvases 1422×800 / 1600×900 / 800×1422,
   `SPIN_OPTIONS_DEFAULT`/`_FAST`, `MOTION_BLUR_VELOCITY 31`, `zIndexes`, `SCATTER_LAND_SOUND_MAP`,
   cluster `symbolFallIn/Out` speeds and intervals) —
   https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/lines/src/game/constants.ts ·
   https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/cluster/src/game/constants.ts
2. StakeEngine `web-sdk` — `apps/lines/src/game/assets.ts` (20 Spine skeletons across 14 atlases at
   `scale: 2`, 8 sprite sets, 4 BMFont sets, `sounds.json`, `preload` flags) —
   https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/lines/src/game/assets.ts
3. StakeEngine `web-sdk` — `apps/lines/src/game/sound.ts` (51 declared `SoundName` values) —
   https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/lines/src/game/sound.ts
4. StakeEngine `web-sdk` — `apps/lines/src/game/winLevelMap.ts` (10 tiers, `presentDuration`
   0/600/1000/1500/2000/6000/18000/20000/26000/32000 ms, intro/idle/outro + BGM per big tier) —
   https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/lines/src/game/winLevelMap.ts
5. StakeEngine `web-sdk` — `apps/lines/src/game/config.ts` (`rtp 0.97`, 5 reels × 3 rows, 20 paylines,
   base cost 1.0 / buy cost 100.0, `max_win 5000`, full paytable) —
   https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/lines/src/game/config.ts
6. StakeEngine `web-sdk` — 11 measured page headers: `spines/symbols/symbols.atlas`,
   `spines/symbols2/symbols2.atlas`, `spines/symbols3/symbols3.atlas`, `spines/bigwin/big_wins.atlas`,
   `spines/fsIntro/fs_screen.atlas`, `spines/foregroundAnimation/mm_bg.atlas`,
   `spines/anticipation/anticipation.atlas`, `spines/reelhouse/reelhouse_glow.atlas`,
   `spines/transition/transition.atlas`, `sprites/reelsFrame/reels_frame.json`,
   `sprites/symbolsStatic/symbolsStatic.json` —
   https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/lines/static/assets/
7. StakeEngine `web-sdk` — `apps/lines/static/assets/audio/sounds.json` (52-sprite audiosprite map with
   per-cue start, duration and loop flag) —
   https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/lines/static/assets/audio/sounds.json
8. PixiJS AssetPack — TexturePacker pipe defaults (padding 2, width/height 1024, `powerOfTwo false`,
   `allowTrim/Rotation true`, `alphaThreshold 0.1`, `resolutions {default:1, low:0.5}`,
   `maximumTextureSize 4096`, compress defaults png q90 / webp q80 alphaQuality 80, all GPU formats off) —
   https://pixijs.io/assetpack/docs/guide/pipes/texture-packer/
9. `msdf-bmfont-xml` — CLI defaults (`--font-size 42`, `--texture-size [2048,2048]`,
   `--texture-padding 2`, `--distance-range 3`, `--field-type msdf`, `--pot false`, `--square false`,
   `--border 0`) — https://github.com/soimy/msdf-bmfont-xml
10. `rembg` — `bg.py` `remove()` signature defaults (`alpha_matting_foreground_threshold 240`,
    `alpha_matting_background_threshold 10`, `alpha_matting_erode_size 10`, `alpha_matting False`) —
    https://raw.githubusercontent.com/danielgatis/rembg/main/rembg/bg.py
11. `audiosprite` — defaults (bitrate 128 kbps, samplerate 44100, channels 1, whole-second sprite starts
    with ≥ 1 s gaps, exports mp3/ogg/ac3/m4a/caf, Howler-compatible JSON) —
    https://www.npmjs.com/package/audiosprite
12. Esoteric Software — Spine licence tiers (Essential $69, Professional $379, Enterprise $2 499 +$379
    per extra user, Enterprise mandatory at ≥ $500 000 annual revenue; meshes/weights/IK are Pro-only) —
    https://en.esotericsoftware.com/spine-purchase
13. UK Gambling Commission — RTS 14 Responsible product design (14A–14G; 2.5 s slot cycle, 5 s non-slot
    casino cycle, discrete input per cycle, no reducing time-to-result, no celebrating returns ≤ stake,
    no multi-game, autoplay prohibited for slots; in force 17 January 2025) —
    https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design
14. ElevenLabs — Sound Effects capability docs (`duration_seconds` 0.1–30 s, 40 credits/s when duration
    is specified, `prompt_influence`, loop flag, MP3 output / WAV 48 kHz for non-looping) —
    https://elevenlabs.io/docs/overview/capabilities/sound-effects
15. BiRefNet vs rembg vs U2Net production comparison (native input to 2048², ~40 % fine-strand loss on
    rembg, 17 FPS @1024² FP16 / ~3.5 GB VRAM on RTX 4090) —
    https://dev.to/om_prakash_3311f8a4576605/birefnet-vs-rembg-vs-u2net-which-background-removal-model-actually-works-in-production-4830
16. Real-ESRGAN vs Topaz Gigapixel comparisons (ESRGAN sharpens line art/cel shading; Topaz adds realism
    to stylised art; Topaz subscription-only since Oct 2025 at $29/mo or $149/yr; `--outscale` LANCZOS4,
    `--tile` default 0) — https://wavespeed.ai/blog/posts/real-esrgan-vs-topaz/ ·
    https://technosports.co.in/topaz-gigapixel-vs-esrgan-face-off/ · https://github.com/xinntao/Real-ESRGAN
17. LoRA training parameter surveys for SDXL/FLUX (10–30 images for character, 20–30 for style,
    1500–3000 steps, rank 32–64 with alpha = rank) —
    https://www.neura.market/directories/stable-diffusion/guides/sdxl-lora-training-best-settings-and-practical-workflow ·
    https://localaimaster.com/blog/image-lora-training-local-guide
18. Sprite Sheet Diffusion: Generate Game Character for Animation (arXiv 2412.03685) — states the
    consistency requirement across motion frames and that a dedicated motion module is needed for
    temporal continuity — https://arxiv.org/abs/2412.03685
19. Game-Ace — 10 types of slot assets (9–12 symbols at 256²–512² per state; 3-layer backgrounds at
    1920×1080 / 1080×1920; 3 UI states per control across 16:9/18:9/21:9; idle loops 2–5 s; transitions
    from a few hundred ms to ~2 s; sound 2–4 weeks as the last step; per-stage week ranges) —
    https://game-ace.com/blog/10-types-of-slot-assets-in-online-casino-gaming/
20. Game-Ace — slot game art production, deliverables and cost (100+ assets, 6–8 weeks symbol set from
    EUR 8 000, 10–14 weeks full 2D package at EUR 15 000–35 000, 14–20+ weeks for 3D, 2 revision rounds,
    UKGC 2.5 s minimum spin) — https://game-ace.com/blog/slot-game-art/
21. Web Audio procedural SFX recipes (coin 660→880 Hz at 50 ms each; impact saw 200→50 Hz over 80 ms;
    explosion white noise low-pass sweep over 500 ms; playback-rate jitter 0.95–1.05; four waveform
    types) — https://dinogame.gg/blog/how-to-add-sound-to-browser-game/
22. Game audio loudness references (Sony −23 LUFS with −25…−20 range; −16 LUFS for handheld/mobile;
    peak ≤ −1 dB) — https://designingsound.org/2013/02/20/different-loudness-ranges-for-console-and-mobile-games/ ·
    https://audiomediainternational.com/mobile-loudness-an-adaptive-approach/
23. Stake Engine Math SDK — required RGS data format (3 files per bet mode: `index.json`, lookup CSV
    with `simulation, roundProbability, payoutMultiplier` as uint64, `.jsonl.zst` game-logic file; third
    CSV column must exactly match the logic file) —
    https://stakeengine.github.io/math-sdk/rgs_docs/data_format/
24. Reference-image consistency in current generators (14+ native reference images, seed control and
    angle prompting; ≥ 1024² references at 3–6 angles) —
    https://blog.laozhang.ai/en/posts/nano-banana-pro-face-consistency-guide ·
    https://selfielabstudio.com/blog/nano-banana-pro-reference-sheet-tutorials-for-consistent-characters-20260226
25. Slot game development cost/timeline surveys (3–6 months simple to 12+ months complex;
    $10 000–$200 000+ per game) — https://symphony-solutions.com/insights/slot-game-development-guide ·
    https://www.1spin4win.com/blog/slot-game-development-process-and-market-trends
26. Sibling doc, this skill — `references/feel/04-sound-design-and-audio-layering.md` (per-cue peak/RMS/
    crest, 3.554 MiB Ogg → decoded PCM, reel-stop 308.2 Hz round-robins, rate↔semitone table,
    anticipation fades, coin-loop rate design, duck table, latency budget, Howler `end`-listener leak)
27. Sibling doc, this skill — `references/feel/05-animation-tech-spritesheets-spine-pixi.md` (fps divisor
    table, atlas geometry, trim/anchor bug, texture-memory arithmetic, ASTC/ETC2 tables, Spine-vs-sheet
    comparison, 2000-bone ceiling, `Mesh.BATCHABLE_SIZE`, PixiJS v8 notes, `back.out` overshoot maths,
    draw-call and frame budgets)
28. Hugging Face `diffusers` — Reproducibility (diffusion "generates a different output every time";
    `Generator` state is consumed and modified on use; CPU generator recommended; `randn_tensor()`;
    `enable_full_determinism()` sets `CUBLAS_WORKSPACE_CONFIG=:16:8`, `cudnn.benchmark=False`, disables
    TF32; reproducibility not guaranteed even with an identical seed) —
    https://huggingface.co/docs/diffusers/en/using-diffusers/reusing_seeds
29. Freesound licensing FAQ — CC0 (commercial use, no attribution), CC-BY (attribution required),
    CC-BY-NC (no commercial use) — https://freesound.org/help/faq/
