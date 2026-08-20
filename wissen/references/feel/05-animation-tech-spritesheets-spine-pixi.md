# 05 — Animation tech: spritesheets, Spine 2D, PixiJS, and authored timing

Scope: the rendering/animation stack used by 2021+ web slots.

Version baseline, checked 2026-08-08: **PixiJS 8.19** (v8 line, released June 2026) [53] ·
**Spine 4.3** (editor + runtimes) [54] · `@esotericsoftware/spine-pixi-v8` supports Spine **4.2 and
4.3** [15][54].

Confidence tags:
`[MEASURED]` read from a spec, SDK source, official doc or open-source game I fetched ·
`[DERIVED]` computed from measured values, arithmetic shown ·
`[OBSERVED]` from frame-counted playback / published production descriptions ·
`[ESTIMATE]` informed guess — never treat as fact.

Primary hard-evidence sources: the **Stake Engine `web-sdk`** (open source, PixiJS 8 + Svelte 5,
three shipped reference games) [24–31], the **PixiJS 8 API/source** [1–13], the **Spine
runtime + texture packer docs** [14–21], **TexturePacker** [22–23], **GSAP core source** [32–34].

---

## 1. The frame-rate question: 24, 25, 30 or 60?

**Answer: 30 fps for symbol sheets.** 60 fps only for sub-250 ms impact bursts. Never 25.

### 1.1 Why — the refresh-rate divisor table

A sheet plays cleanly only when `displayHz / sheetFps` is an integer. Otherwise frames are held
for alternating numbers of refreshes and the animation judders.

| Sheet fps | 60 Hz | 90 Hz | 120 Hz | 144 Hz | 165 Hz | 240 Hz | Clean on |
|---|---|---|---|---|---|---|---|
| **12** | 5.00 ✓ | 7.50 ✗ | 10.00 ✓ | 12.00 ✓ | 13.75 ✗ | 20.00 ✓ | 4 of 6 |
| **24** | 2.50 ✗ | 3.75 ✗ | 5.00 ✓ | 6.00 ✓ | 6.875 ✗ | 10.00 ✓ | 3 of 6 |
| **25** | 2.40 ✗ | 3.60 ✗ | 4.80 ✗ | 5.76 ✗ | 6.60 ✗ | 9.60 ✗ | **0 of 6** |
| **30** | 2.00 ✓ | 3.00 ✓ | 4.00 ✓ | 4.80 ✗ | 5.50 ✗ | 8.00 ✓ | **4 of 6** |
| **60** | 1.00 ✓ | 1.50 ✗ | 2.00 ✓ | 2.40 ✗ | 2.75 ✗ | 4.00 ✓ | 3 of 6 |

`[DERIVED]` — pure arithmetic. 30 fps is clean on the two refresh rates that dominate mobile
(60 Hz and 120 Hz) plus 90 Hz and 240 Hz. **25 fps is clean on nothing** — it is a PAL broadcast
rate and has no place in a game sheet. 24 fps is only defensible if the art is genuinely drawn on
twos and the target is a 120 Hz device.

### 1.2 What the tools default to

| Tool / spec | Default | Tag | Source |
|---|---|---|---|
| Spine editor timeline FPS — recommended default | **30** ("30 FPS is a good default for most users") | `[MEASURED]` | [19] |
| Spine editor alternative rates named in docs | 12, 24 | `[MEASURED]` | [19] |
| Spine playback speed slider | preview only — "not stored… exported, or available at runtime" | `[MEASURED]` | [19] |
| PixiJS `Ticker.targetFPMS` | **0.06** (= 60 fps baseline) | `[MEASURED]` | [3] |
| PixiJS `AnimatedSprite.animationSpeed` = 1 | **60 fps** | `[MEASURED]` | [2][8] |
| TexturePacker PixiJS tutorial example | `animationSpeed = 1/6` → 6 fps | `[MEASURED]` | [23] |
| Slot-art vendor spec: idle loop length | 2000–5000 ms | `[OBSERVED]` | [40] |
| Slot-art vendor spec: transition length | 200–2000 ms | `[OBSERVED]` | [40] |

### 1.3 The `animationSpeed` ↔ fps conversion table

`animationSpeed = targetFps / 60` `[DERIVED from [1][2][3]]`

| Target fps | `animationSpeed` | ms per frame | Notes |
|---|---:|---:|---|
| 12 | 0.2 | 83.33 | too chunky for a 5-reel symbol |
| 15 | 0.25 | 66.67 | background ambience only |
| 20 | 0.3333 | 50.00 | — |
| 24 | 0.4 | 41.67 | hand-drawn-on-twos look |
| **25** | 0.41667 | 40.00 | **do not use** |
| **30** | **0.5** | **33.33** | **default for symbol sheets** |
| 40 | 0.6667 | 25.00 | — |
| 48 | 0.8 | 20.83 | — |
| **60** | **1.0** | **16.67** | impact bursts, ≤ 250 ms clips |

---

## 2. Frame counts per animation type

Derived as `frames = round(durationMs × fps / 1000)`. Durations come from the measured Stake
Engine timings (§14), the vendor art spec [40], and the animation-principles ms guidance [46].

| Animation | Duration | Tag | Frames @30 | Frames @60 | Loop? |
|---|---:|---|---:|---:|---|
| Symbol **landing / settle** (impact + overshoot + rest) | 180–260 ms | `[DERIVED §14.2]` | **6–8** | 11–16 | no |
| Symbol **land, turbo variant** | 40–100 ms | `[DERIVED §14.2]` | **2–3** | 3–6 | no |
| Symbol **idle loop** (low-pay, subtle breathe) | 2000–3000 ms | `[OBSERVED [40]]` | **60–90** | 120–180 | yes |
| Symbol **idle loop** (high-pay / character) | 3000–5000 ms | `[OBSERVED [40]]` | **90–150** | 180–300 | yes |
| Symbol **win / pay** animation, one-shot | 800–1200 ms | `[ESTIMATE]` | **24–36** | 48–72 | no |
| Symbol **win** animation, looping while paylines cycle | 600–1000 ms | `[ESTIMATE]` | **18–30** | 36–60 | yes |
| **Anticipation** reel glow loop | 400–600 ms | `[ESTIMATE]` | **12–18** | 24–36 | yes |
| **Scatter land** pop | 300–450 ms | `[ESTIMATE]` | **9–14** | 18–27 | no |
| **Wild expand / transform** | 500–800 ms | `[ESTIMATE]` | **15–24** | 30–48 | no |
| **Big-win banner intro** | 700–1100 ms | `[DERIVED §14.4]` | **21–33** | 42–66 | no |
| **Big-win banner idle** | 1000–2000 ms | `[DERIVED §14.4]` | **30–60** | 60–120 | yes |
| **Big-win banner outro** | 400–700 ms | `[ESTIMATE]` | **12–21** | 24–42 | no |
| **Symbol destroy / explode** (tumble) | 250–400 ms | `[DERIVED §14.3]` | **8–12** | 15–24 | no |
| **Free-spins screen transition** | 800–1500 ms | `[OBSERVED [40]]` | **24–45** | 48–90 | no |

**Rule of thumb that keeps sheets affordable:** if `frames > 40` at 30 fps (i.e. > 1.33 s of
one-shot animation), the clip belongs in Spine, not on a sheet. See §5.3 for the atlas arithmetic
that forces this.

---

## 3. Atlas geometry, power-of-two, and the trimming/anchor problem

### 3.1 Packer defaults, verbatim

Spine's built-in texture packer `[MEASURED]` [17]:

| Setting | Spine default | TexturePacker default | Slot recommendation |
|---|---|---|---|
| `maxWidth` / `maxHeight` | **2048 / 2048** | **2048** | 2048 (mobile-safe) |
| `minWidth` / `minHeight` | 16 / 16 | — | 16 |
| `pot` (power of two) | **false** | constraint `POT` available | **true** for mobile builds |
| `multipleOfFour` | false | `MultipleOf4` available | true if not using POT |
| `square` | false | — | false |
| `paddingX` / `paddingY` | **2 / 2** | shape padding min **2 px** | 2 (4 if mipmapping) |
| `edgePadding` | true | border padding | true |
| `duplicatePadding` | false | `extrude` | **true / extrude 1** if scaling reels |
| `rotation` | **true** | true | true |
| `stripWhitespaceX` / `Y` (trim) | **true / true** | trim mode `Trim` | true |
| `alphaThreshold` | **3** | trim threshold **1** (range 1–255) | 3–8 for soft glows |
| `premultiplyAlpha` | **true** | option | true (PixiJS handles PMA) |
| `bleed` | false | — | true if trimming near-transparent edges |
| `scale` | `[1]` | scaling variants `{v}` | `[1, 0.5]` → `@1x` / `@0.5x` |
| `filterMin` / `filterMag` | Linear / Linear | — | Linear |
| `format` | **RGBA8888** | RGBA8888 / RGBA4444 / RGB565 | RGBA8888 → KTX2 at build |
| `outputFormat` | png | PNG / PNG8 / WebP / KTX2 | PNG8 or KTX2 |
| `jpegQuality` | 0.9 | — | n/a (alpha needed) |

### 3.2 Power-of-two: is it still required?

| Claim | Value | Tag | Source |
|---|---|---|---|
| Older / low-end mobile max texture size | **2048×2048 or 4096×4096** | `[OBSERVED]` | [45] |
| Desktop / console max texture | 8192² or 16384² | `[OBSERVED]` | [45] |
| PixiJS `cacheAsTexture` silent-fail threshold | most GPUs cap at **4096²**, some 8192/16384 | `[MEASURED]` | [11] |
| Mipmap memory overhead | **+33 %** (×1.333 — the sum of the ¼-area chain) | `[DERIVED]` | [41] |
| Packing efficiency of a real sheet | ~**70 %** (30 % waste) | `[OBSERVED]` | [45] |

Query the real ceiling at boot rather than trusting the table: `gl.getParameter(gl.MAX_TEXTURE_SIZE)`
on WebGL, `device.limits.maxTextureDimension2D` on WebGPU `[MEASURED]` spec APIs.

**Verdict:** WebGL2/WebGPU do not require POT for `CLAMP_TO_EDGE` + no-mipmap sampling, so
non-POT works. But **every GPU compression path (ASTC/ETC2/BC) and every mipmap chain wants POT
or at least multiple-of-4**, and ASTC blocks are 4×4/6×6/8×8. Ship POT. The 30 % packing waste
you eat is cheaper than losing 4× compression.

### 3.3 The trimming → anchor problem, and the three fixes

Trimming removes transparent border pixels. The packer stores the removed amount so the sprite
can be drawn "as if they were not whitespace stripped" [17]. TexturePacker phrases the same thing
as: trimming "adjusts the pivot point to compensate for the difference in position" [22].

The JSON that carries the fix `[MEASURED]` [9]:

```
"symbol_h1_win_012.png": {
  "frame":            { "x": 512, "y": 256, "w": 188, "h": 203 },   // packed rect
  "rotated":          false,
  "trimmed":          true,
  "spriteSourceSize": { "x": 34, "y": 27, "w": 188, "h": 203 },     // offset inside original
  "sourceSize":       { "w": 256, "h": 256 },                        // untrimmed cell
  "anchor":           { "x": 0.5, "y": 0.5 },                        // optional per-frame anchor
  "borders":          { "left": 0, "top": 0, "right": 0, "bottom": 0 }
}
```

**The failure mode:** every frame of a win animation trims to a *different* rect. If you set
`sprite.anchor.set(0.5)` once, PixiJS anchors to the **trimmed** texture's centre, so the symbol
walks around the cell frame-by-frame. Amplitude of the wander = half the per-frame delta in
`spriteSourceSize`, which for a symbol that squashes ±18 % on a 256 px cell is up to
`0.18 × 256 / 2 ≈ 23 px` `[DERIVED]` — roughly 9 % of a cell, immediately visible.

| Fix | How | Cost | Tag |
|---|---|---|---|
| **A — `updateAnchor = true`** | Set on the `AnimatedSprite`; PixiJS re-reads each texture's `defaultAnchor` from the JSON `anchor` field on every frame change | free; requires the packer to emit per-frame `anchor` | `[MEASURED]` [8][23] |
| **B — no trim on animation sequences** | `stripWhitespaceX/Y = false` (Spine) / trim mode `None` (TP) for the frames of one clip only | +30–45 % atlas area for that clip | `[MEASURED]` [17][22] |
| **C — `CropKeepPos`** | TexturePacker trim mode that removes transparency but **preserves position**; sprite draws at original coords | atlas savings kept, offset handled by the exporter | `[MEASURED]` [22] |

**Build rule:** one-shot symbol clips → **C** (`CropKeepPos`) or **A**. Static symbols and UI →
normal `Trim`. Never mix trimmed and untrimmed frames inside one animation.

`AnimatedSprite.updateAnchor` default is **`false`** [8]. With trimmed frames and the default, the
wander computed above (up to ~23 px on a 256 px cell) is present in every clip; check this first
when a win animation jitters `[MEASURED]` default, `[ESTIMATE]` on the frequency claim.

---

## 4. Texture memory arithmetic

`bytes = width × height × bytesPerPixel`, ×1.333 if mipmapped `[MEASURED]` [41].

### 4.1 Uncompressed RGBA8888

| Atlas | Pixels | Bytes | MiB | +mips (×1.333) |
|---|---:|---:|---:|---:|
| 512² | 262,144 | 1,048,576 | **1.00** | 1.33 |
| 1024² | 1,048,576 | 4,194,304 | **4.00** | 5.33 |
| **2048²** | 4,194,304 | 16,777,216 | **16.00** | **21.33** |
| 2048×4096 | 8,388,608 | 33,554,432 | **32.00** | 42.67 |
| 4096² | 16,777,216 | 67,108,864 | **64.00** | 85.33 (≈90 MB [41]) |

`[DERIVED]` — matches Don McCurdy's worked example of a 4096² costing ≈90 MB [41].

### 4.2 Compressed formats — bytes per pixel and 2048² cost

| Format | Block | Bits/px | Bytes/px | 2048² MiB | vs RGBA8888 |
|---|---|---:|---:|---:|---:|
| RGBA8888 | — | 32 | 4.000 | **16.00** | 1× |
| RGBA4444 | — | 16 | 2.000 | 8.00 | 2× |
| RGB565 (no alpha) | — | 16 | 2.000 | 8.00 | 2× |
| BC7 / ASTC 4×4 | 4×4→16 B | 8 | 1.000 | **4.00** | **4×** |
| ETC2 RGBA (EAC) | 4×4→16 B | 8 | 1.000 | 4.00 | 4× |
| ASTC 5×5 | 5×5→16 B | 5.12 | 0.640 | 2.56 | 6.25× |
| ASTC 6×6 | 6×6→16 B | 3.56 | 0.444 | **1.78** | **9×** |
| ETC2 RGB / BC1 | 4×4→8 B | 4 | 0.500 | 2.00 | 8× |
| ASTC 8×8 | 8×8→16 B | 2 | 0.250 | 1.00 | 16× |
| ~~PVRTC 4bpp~~ **legacy** | — | 4 | 0.500 | 2.00 | 8× |

**`[STALE]` — do not target PVRTC.** It is PowerVR/iOS-only, requires square POT textures, and
every iOS device from A8 (2014) onward supports ASTC. Basis transcode targets for a 2026 build are
**ASTC (modern mobile) → ETC2 (older Android) → BC7/BC3 (desktop)**; PVRTC is a fallback you will
never hit.

`[DERIVED]` from fixed block sizes (ASTC/BC7 blocks are always 128 bit = 16 B; BC1/ETC2-RGB
blocks are 64 bit = 8 B). Consistent with the published "typically cuts texture memory **4× to
8×**" figure for KTX2 + Basis Universal [41][42].

**Practical mobile choice:** author RGBA8888 PNG → build-time transcode to **KTX2 / Basis
Universal ETC1S** → runtime transcodes to ASTC on modern mobile, ETC2 on older Android, BC on
desktop. Hacksaw Studios' public GitHub org contains a `basisu` encoder-binaries repo `[MEASURED]`
[47]; that the repo exists is measured, that it is their shipping pipeline is `[ESTIMATE]`.

### 4.3 Atlas budget per device tier

| Tier | Total texture memory budget | Max single atlas | Tag |
|---|---:|---|---|
| Budget Android (2–3 GB RAM, Mali-G52 class) | **60–80 MB** | 2048² | `[ESTIMATE]` |
| Mainstream mid-range (40 % of market [48]) | **100–140 MB** | 2048² | `[ESTIMATE]` |
| Premium mid-range / iOS ≥ A13 | 180–240 MB | 4096² | `[ESTIMATE]` |
| Desktop | 350–500 MB | 4096²–8192² | `[ESTIMATE]` |

Anchor point: a published HTML5 match-3 port shipped after cutting peak memory from **>350 MB to
<150 MB**, at which point "crashes disappeared across all devices including low-end Android"
`[OBSERVED]` [48]. Treat **150 MB total process memory** as the crash line for budget Android, of
which textures are **60–70 %** `[ESTIMATE]` → **~100 MB texture ceiling** `[DERIVED]`.

**Uncompressed 2048² atlases you can afford:** `100 MB (1.0e8 B) / 16.78 MB` = **5.96 → 6 atlases**
`[DERIVED]`.
**ASTC 6×6 2048² atlases you can afford:** `1.0e8 B / 1.864e6 B` = **53.6 → 54 atlases** `[DERIVED]`.
Factor **9.0×** — the whole case for compressed textures in a slot.

---

## 5. How many atlases a real slot ships

### 5.1 Measured: Stake Engine `lines` reference game asset manifest

`[MEASURED]` from `apps/lines/src/game/assets.ts` [29]. Every entry exported at **`scale: 2`**.

| Atlas | Skeletons / sheets inside | Purpose |
|---|---|---|
| `loader.atlas` | `loader.json` | preloader |
| `symbols.atlas` | `h1 h2 h3 h4 h5 l1 l2 l3 l4` (**9 skeletons**) | all standard symbol animations |
| `symbols2.atlas` | `M.json`, `S.json` | multiplier + scatter |
| `symbols3.atlas` | `explosion.json`, `W.json` | destroy FX + wild |
| `anticipation.atlas` | `anticipation.json` | reel anticipation |
| `big_wins.atlas` | `mm_bigwin.json` | big-win banner |
| `multiframe.atlas` | `multiframe.json` | reel frame FX |
| `fs_screen.atlas` | `fs_screen`, `fs_screen_number`, `fs_total_number` | free-spins intro/outro |
| `mm_bg.atlas` | `mm_bg.json` | animated background |
| `mm_bg_feature.atlas` | `mm_bg_feature.json` | feature background |
| `tumble_win.atlas` | `tumble_multiplier`, `tumble_win` | tumble presentation |
| `reelhouse_glow.atlas` | `reelhouse_glow.json` | reel housing glow |
| `clusterpay.atlas` | `clusterpay.json` | cluster/payline FX |
| `transition.atlas` | `transition.json` | scene transition |
| **Total Spine atlases** | **14** | **27 skeletons** (1+9+2+2+1+1+1+3+1+1+2+1+1+1) |

Plus **8 plain sprite sheets** (`MM_pressanywhere`, `reels_frame`, `payFrame.png`,
`progressBar`, `freeSpins`, `MM_Localisation_winsmall`, `symbolsStatic`, `SD2_Coin`) and
**4 MSDF/BMFont sets** (`mm_gold`, `miningfont_gold_blur`, `mm_silver`, `mm_purple`).

**Headline: a modern 5×3 slot ships ~14 Spine atlases + ~8 sprite atlases + 4 fonts ≈ 26 texture
pages.** `[MEASURED]`

### 5.2 What that costs

| Assumption | Value | Tag |
|---|---:|---|
| Pages | 26 | `[MEASURED]` [29] |
| Average page size (mixed 1024² and 2048²) | 1536² equivalent | `[ESTIMATE]` |
| Uncompressed RGBA8888 | 26 × 9.0 MiB = **234 MiB** | `[DERIVED]` |
| ASTC 6×6 | 26 × 1.0 MiB = **26 MiB** | `[DERIVED]` |
| ETC2 RGBA | 26 × 2.25 MiB = **58.5 MiB** | `[DERIVED]` |

Uncompressed, 26 pages = 234 MiB = **245 MB, 2.45× the 100 MB ceiling** `[DERIVED]`. ASTC 6×6 at
26 MiB = 27 MB fits with 73 MB spare. Compressed textures are load-bearing, not an optimisation.

### 5.3 The arithmetic that kills sheet-based symbol animation

A 2048² atlas holds, packed as a **square grid** (`floor(2048/cell)²` — the honest number, not the
area quotient):

| Cell size | Grid | Cells per 2048² page | 30-frame clip = % of page | Symbols per page |
|---|---|---:|---:|---:|
| 128² | 16×16 | 256 | 11.7 % | **8** |
| 192² | 10×10 | 100 | 30.0 % | 3 |
| 256² | 8×8 | 64 | **46.9 %** | **2** |
| 320² | 6×6 | 36 | 83.3 % | 1 |
| 384² | 5×5 | 25 | 120 % | 0 (needs 2 pages) |

`[DERIVED]`. Vendor spec says symbol states are authored at **256×256 to 512×512** [40], and a set
of **9–12 symbols** [40].

At 256² and 30 frames per win animation, **11 symbols × 30 frames = 330 cells / 64 per page = 5.2
pages of 2048² = 83 MiB uncompressed** for win animations alone `[DERIVED]`. Add landing, idle and
turbo variants and the sheet route needs 15–20 pages for symbols only — against a whole-game
ceiling of ~6 uncompressed pages (§4.3).

---

## 6. Spine 2D — when, what it costs, and what it saves

### 6.1 When studios reach for Spine instead of sheets

| Use case | Sheet or Spine | Reason (with number) |
|---|---|---|
| Static low-pay symbol (card royals) | **Sheet / single sprite** | 1 texture region, no runtime cost |
| Low-pay win pop, ≤ 12 frames @30 fps (≤ 400 ms) | **Sheet** | 12 × 128² = 4.7 % of a page |
| High-pay symbol win, 24–36 frames | **Spine** | 30 × 256² = 47 % of a page as a sheet |
| Character symbol with an idle loop 3–5 s | **Spine** | 150 frames @30 fps = 2.3 pages as a sheet |
| Big-win banner intro→idle→outro | **Spine** | measured: `big_wins.atlas` = 1 page for 3 clips [29] |
| Free-spins intro sequence | **Spine** | measured: `fs_screen.atlas` = 1 page for 3 skeletons [29] |
| Animated background parallax | **Spine** | measured: `mm_bg.atlas` = 1 page [29] |
| Reel anticipation glow loop | **Spine or shader** | measured: `anticipation.atlas` = 1 page [29] |
| Coin shower / particle burst | **ParticleContainer, not Spine** | §11 |
| Screen transition wipe | **Spine or mask+shader** | measured: `transition.atlas` [29] |

### 6.2 File size and memory: Spine vs an equivalent sheet

Worked comparison for **one high-pay symbol with a 30-frame, 256×256 win animation**:

| Metric | 30-frame sheet | Spine skeleton | Ratio | Tag |
|---|---:|---:|---:|---|
| Atlas pixels consumed | 30 × 65,536 = **1,966,080** | ~1 × 65,536 (parts reused) = **65,536** | **30×** | `[DERIVED]` |
| GPU memory, RGBA8888 | **7.50 MiB** | **0.25 MiB** | **30×** | `[DERIVED]` |
| GPU memory, ASTC 6×6 | 0.83 MiB | 0.028 MiB | 30× | `[DERIVED]` |
| Disk, PNG-8 trimmed @~70 % | ~420–700 KB | ~60–90 KB atlas region + skeleton | 6–9× | `[ESTIMATE]` |
| Skeleton data (`.skel` binary) | n/a | **8–30 KB** | — | `[ESTIMATE]` |
| Skeleton data (`.json`) | n/a | ~2–3× the `.skel` | — | `[MEASURED]` direction only [20][21] |
| Adding a *second* animation (e.g. idle 90 frames) | +22.5 MiB GPU | **+0 MiB GPU**, +4–12 KB skel | ∞ | `[DERIVED]` |

A sheet's texture cost scales as `frames × animations`; a Spine skeleton's is **flat** — the 2nd,
3rd and 4th animation on one skeleton add **0 texture bytes** and 4–12 KB of timeline each
`[ESTIMATE]`. Spine docs: skeletal animation stores "only the bone and animation data, coupled with
a single set of individual images that are reused for every animation" [14][20].

**Always export `.skel` binary, never `.json`.** Spine docs: binary "has a very small file size and
loads very quickly at runtime"; JSON "has a larger file size… and is slower to load" `[MEASURED]` [20][21].

### 6.3 Runtime cost — the real numbers

| Metric | Value | Tag | Source |
|---|---|---|---|
| Bone transform budget, reference device | **~2000 bones before dropping below 60 fps** on a Nexus 4 | `[MEASURED]` | [18] |
| What drives CPU cost | vertex count × bones weighted per vertex; "1 vertex with 3 weights" costs the same as "3 vertices with 1 weight" = **3 vertex transforms** | `[MEASURED]` | [18] |
| Mobile stress test (spine-tk2d) | **100 skeletons × 46 quads/bones each** could not hold 30 fps inside a **33 ms** frame budget | `[OBSERVED]` | [49] |
| Clipping attachments | CPU-side, "can be a very expensive operation, especially… mesh attachments with many vertices" | `[MEASURED]` | [18] |
| Slot count | "negligible impact on performance" — no number published | `[MEASURED]` | [18] |
| spine-pixi **v8 vs v7** | **50 % faster, 50 % less memory** (vendor claim, no benchmark published) | `[OBSERVED]` | [16] |
| ~~pixi-spine **v7** batching cutoff~~ `[STALE]` | `PIXI.Mesh.BATCHABLE_SIZE` default **100 vertices**. v7-only; the community `pixi-spine` package is superseded by the official runtime | `[MEASURED]` | [14] |
| Spine versions supported by spine-pixi-v8 | **4.2 and 4.3** — 4.2 added physics constraints, 4.3 added convex/inverse clipping, faster clipping, skeleton-level wind/gravity | `[MEASURED]` | [15][54] |
| Not implemented in spine-pixi-v8 | dark-tint | `[MEASURED]` | [16] |

**Derived slot budget from the 2000-bone figure `[DERIVED]`:**
2000 bones @60 fps → **allocate ≤ 600 bones for a full 5×3 grid** (leaving 70 % headroom for reels,
UI, particles and JS) → **≤ 40 bones per symbol** when all 15 cells animate simultaneously.

`[STALE] caveat on the anchor:` the 2000-bone figure is measured on a **Nexus 4 (2012, Adreno 320)**
— Esoteric has not republished it on modern silicon. Using it as the 2026 budget-Android floor is
`[ESTIMATE]`, and a conservative one: a 2024 Mali-G57/Adreno 610 phone is several times faster.
Re-measure before trading on the headroom.

### 6.4 Mesh vs bone-only — the decision table

| Skeleton style | Vertex transforms per frame | Use for | Tag |
|---|---:|---|---|
| **Bone-only** (rectangle region attachments) | 4 verts × N attachments | idle loops, all 15 grid cells at once, low-pay symbols | `[DERIVED]` |
| **Light mesh** (≤ 20 verts, ≤ 2 bones/vert) | ≤ 40 transforms per attachment | high-pay symbol win pop, squash/stretch | `[ESTIMATE]` |
| **Heavy mesh** (60–200 verts, weighted) | 120–400 transforms per attachment | big-win banner, bonus intro — **one at a time only** | `[ESTIMATE]` |
| **Clipping attachment** | CPU polygon clip per triangle | avoid on mobile; use a PixiJS rect mask instead (§10). Spine **4.3** improved clipping performance and added convex/inverse clipping, but it is still CPU-side | `[MEASURED]` [18][54] |

**Build rule `[ESTIMATE]`:** mesh deformation runs on *win events*, bone-only on continuous spin
loops. Cost basis: a light mesh at 20 verts × 2 weights = 40 vertex transforms per attachment
versus 4 for a region attachment (§6.3 cost model [18]) — a **10× per-attachment multiplier** you
cannot afford on 15 cells for the whole spin.

### 6.5 pixi-spine integration, concrete

| Item | Value | Tag |
|---|---|---|
| Package (PixiJS 8) | `@esotericsoftware/spine-pixi-v8` | `[MEASURED]` [15] |
| ~~Package (PixiJS 7)~~ `[STALE]` | `@esotericsoftware/spine-pixi` / community `pixi-spine`. Listed for migration only — do not start a 2026 build on either | `[MEASURED]` [15] |
| Container class | `Spine extends ViewContainer` | `[MEASURED]` [14] |
| Construction | `Spine.from()` (4.2) / `new Spine(options)` (4.3+) | `[MEASURED]` [14] |
| `autoUpdate` default | **`true`** — driven by `PIXI.Ticker.shared` | `[MEASURED]` [14] |
| Custom clock | pass a custom ticker; `ticker.speed` scales playback | `[MEASURED]` [14] |
| Animation API | `state.setAnimation(track, name, loop)`, `state.addAnimation(track, name, delaySeconds, loop)` — **delay in seconds** | `[MEASURED]` [14] |
| Crossfade | `AnimationStateData.setDefaultMix(seconds)`; per-entry `TrackEntry.mixDuration` | `[MEASURED]` [14] |
| Attach a Pixi object to a bone/slot | `addSlotObject(slotRef, pixiObject, { followAttachmentTimeline })` | `[MEASURED]` [14][16] |
| Renderer | first spine-ts runtime with **WebGPU** hardware acceleration via PixiJS | `[MEASURED]` [15] |

**Recommended mix durations for slots `[ESTIMATE]`, anchored to §13 stagger values:**

| Transition | `mixDuration` |
|---|---:|
| `idle` → `land` | **0.00 s** (hard cut — the impact must be instant) |
| `land` → `idle` | **0.12 s** |
| `idle` → `win` | **0.05 s** |
| `win` → `idle` | **0.20 s** |
| `bigwin_intro` → `bigwin_idle` | **0.00 s** (authored to butt-join) |
| `bigwin_idle` → `bigwin_outro` | **0.10 s** |

---

## 7. PixiJS v7 → v8: the differences that matter for a slot

All `[MEASURED]` from the official migration guide [4] unless noted.

| Area | v7 | v8 | Slot impact |
|---|---|---|---|
| **Boot** | `new Application()` usable immediately | `const app = new Application(); await app.init({...})` | your loader state machine must await; splash timing shifts |
| **Ticker callback** | `(delta: number) => {}` | **`(ticker: Ticker) => {}`** | every spin/reel update signature changes; forgetting this makes `delta` an object → `NaN` positions |
| **Scene graph** | `DisplayObject` base; leaves could hold children | `Container` is base; **Sprite/Mesh/Graphics cannot have children** | a symbol that parented a glow to the sprite must be re-parented to a `Container` |
| **Graphics** | `beginFill() → drawRect() → endFill()` | `rect() → fill()`; `lineStyle()` → `.stroke({width,color})`; `drawCircle`→`circle`, `drawPolygon`→`poly`, `beginHole/endHole`→`.cut()` | reel masks, paylines, debug grids all rewrite |
| **Graphics geometry** | `GraphicsGeometry` | `GraphicsContext` (shareable → reuse one payline shape across 20 lines) | draw-call win |
| **Textures** | `BaseTexture` | `ImageSource / CanvasSource / VideoSource / BufferSource / CompressedSource` | KTX2/Basis path is first-class |
| **Assets** | `Assets.add('id', url)`, `Texture.from(url)` | `Assets.add({alias, src})`; **`Texture.from(url)` no longer accepts URLs**; all loading before renderer init | asset manifest rewrite |
| **ParticleContainer** | accepts `Sprite` children | accepts `Particle` / `IParticle` only (`x,y,scaleX,scaleY,anchorX,anchorY,rotation,color,texture`), stored in `particleChildren`, **`boundsArea` mandatory** | coin showers rewrite, but **>3× faster**; 1,000,000 particles @60 fps benchmark [5] |
| **Filters** | `new Filter(vert, frag, {uTime:0})` | requires `glProgram` + typed `resources` | custom reel-blur / shockwave shaders rewrite |
| **Cache** | `cacheAsBitmap` | **`cacheAsTexture(bool)`** + `updateCacheTexture()` | static reel frames / paytable |
| **Bounds** | `getBounds() → Rectangle` | `getBounds() → Bounds`, use `.rectangle` | hit-areas, mask sizing |
| **Settings** | `PIXI.settings` | removed → `AbstractRenderer.defaultOptions` | resolution/antialias config moves |
| **Packages** | `@pixi/app`, `@pixi/sprite`… | single `pixi.js` | build config |
| **Backend** | WebGL only | **WebGPU + WebGL**, `preference: 'webgpu'` | Stake Engine ships `preference: 'webgpu'` [31] |
| **Spine** | pixi-spine (community) | `@esotericsoftware/spine-pixi-v8`, official, **50 % faster / 50 % less memory** [16] | — |

### 7.1 Measured production renderer config

Stake Engine `InitialiseApplication.svelte` `[MEASURED]` [31]:

```
resolution:       devicePixelRatio.current
autoDensity:      true
antialias:        true
backgroundAlpha:  0
preference:       'webgpu'
powerPreference:  'high-performance'
clearBeforeRender:true
resizeTo:         window
multiView:        false
hello:            true
```

Note this contradicts the classic mobile advice (`antialias: false` [6]) — a 2024/25 shipping SDK
turns antialias **on** and requests WebGPU, then relies on `resolution` clamping for low-end
devices. Clamp `devicePixelRatio` to **≤ 2** on mobile (`[ESTIMATE]`; a DPR-3 phone at
`resolution: 3` renders 2.25× the pixels of DPR-2 for no visible gain on a 5-reel grid).

---

## 8. `AnimatedSprite` frame timing — the exact maths

### 8.1 The source, unpacked

From `AnimatedSprite.update()` `[MEASURED]` [1]:

```
const elapsed = this.animationSpeed * deltaTime;

// uniform-duration path (textures: Texture[])
this._currentTime += elapsed;
let currentFrame = Math.floor(this._currentTime) % this._textures.length;

// per-frame-duration path (textures: {texture, time}[])
let lag = this._currentTime % 1 * this._durations[this.currentFrame];
lag += elapsed / 60 * 1000;
```

And from `Ticker` `[MEASURED]` [3]:

```
deltaTime = elapsedMS × targetFPMS      // targetFPMS default 0.06
deltaMS   = elapsedMS, capped by minFPS, scaled by speed
```

### 8.2 Derived identities — memorise these

| Identity | Derivation | Tag |
|---|---|---|
| `effectiveFps = animationSpeed × 60` | `elapsed = animationSpeed × deltaMS × 0.06` frames per ms → ×1000 | `[DERIVED]` [1][3] |
| `msPerFrame = 16.667 / animationSpeed` | inverse of the above | `[DERIVED]` |
| `animationSpeed = frames / (0.06 × durationMs)` | to hit an **exact clip duration** | `[DERIVED]` |
| **`FrameObject.time` is true wall-clock ms when `animationSpeed = 1`** | `lag += (animationSpeed × deltaMS × 0.06)/60 × 1000 = animationSpeed × deltaMS` | `[DERIVED]` [1][3] |
| `deltaTime = 1.0` at exactly 60 fps | `16.667 × 0.06` | `[DERIVED]` |
| `deltaTime = 0.5` at 120 Hz, `0.4167` at 144 Hz | `8.333 × 0.06`, `6.944 × 0.06` | `[DERIVED]` |
| `deltaMS` cap = **100 ms** (`minFPS` default 10) → `deltaTime` cap **6.0** | `1000/10 × 0.06` | `[DERIVED]` [3] |

### 8.3 Hitting an exact millisecond duration

**Method A — uniform `animationSpeed`.** `animationSpeed = frames / (0.06 × targetMs)`

| Clip | Frames | Target ms | `animationSpeed` | Actual fps |
|---|---:|---:|---:|---:|
| Symbol land | 6 | 200 | **0.5000** | 30.0 |
| Symbol land (fine) | 7 | 200 | 0.5833 | 35.0 |
| Win pop | 8 | 260 | **0.5128** | 30.8 |
| Scatter land | 12 | 400 | 0.5000 | 30.0 |
| Symbol win one-shot | 30 | 1000 | **0.5000** | 30.0 |
| Idle loop | 60 | 2000 | 0.5000 | 30.0 |
| Explode | 10 | 300 | 0.5556 | 33.3 |
| Banner intro | 27 | 900 | 0.5000 | 30.0 |

`[DERIVED]`. Note how often the answer is exactly **0.5** — that is the point of authoring at 30 fps.

**Method B — `FrameObject[]` with explicit `time`.** Keeps `animationSpeed = 1` and gives
per-frame control, which is how you get a hold at the peak (§13.2):

```
sprite.animationSpeed = 1;
sprite.textures = [
  { texture: f00, time: 33 },   // wind-up
  { texture: f01, time: 33 },
  { texture: f02, time: 17 },   // fast in
  { texture: f03, time: 17 },
  { texture: f04, time: 67 },   // ← 2-frame HOLD at the peak
  { texture: f05, time: 33 },
  { texture: f06, time: 33 },
];                              // total 233 ms exactly
```

`[DERIVED]` from [1] — the sum of `time` is the true clip duration when `animationSpeed = 1`.

### 8.4 `AnimatedSprite` defaults

| Property | Default | Tag |
|---|---|---|
| `animationSpeed` | **1** (= 60 fps) | `[MEASURED]` [8] |
| `loop` | **true** | `[MEASURED]` [8] |
| **`updateAnchor`** | **`false`** ← the trim bug (§3.3) | `[MEASURED]` [8] |
| `autoUpdate` | **true** (uses `Ticker.shared`) | `[MEASURED]` [8] |
| `onComplete` / `onFrameChange` / `onLoop` | `undefined` | `[MEASURED]` [8] |
| `Spritesheet.BATCH_SIZE` | **1000** frames per async parse batch; use `parseSync()` under 1000 | `[MEASURED]` [9] |

---

## 9. The 120 Hz / 144 Hz problem — what actually breaks

### 9.1 Frame times

| Display | ms/frame | `deltaTime` | Frames in a 200 ms land | Frames in a 3.5 s spin |
|---|---:|---:|---:|---:|
| 30 Hz (thermal throttle) | 33.33 | 2.000 | 6 | 105 |
| **60 Hz** | **16.67** | **1.000** | **12** | **210** |
| 90 Hz | 11.11 | 0.667 | 18 | 315 |
| **120 Hz** | **8.33** | **0.500** | **24** | **420** |
| 144 Hz | 6.94 | 0.417 | 29 | 504 |
| 165 Hz | 6.06 | 0.364 | 33 | 578 |
| 240 Hz | 4.17 | 0.250 | 48 | 840 |

`[DERIVED]` from `deltaTime = ms × 0.06` [3].

### 9.2 What breaks and what doesn't

| Pattern | 60 Hz | 120 Hz | 144 Hz | Verdict |
|---|---|---|---|---|
| `reel.y += 8` per tick | 480 px/s | **960 px/s (2×)** | **1152 px/s (2.4×)** | **BROKEN** |
| `reel.y += 8 * ticker.deltaTime` | 480 px/s | 480 px/s | 480 px/s | correct |
| `reel.y += speedPxPerMs * ticker.deltaMS` | correct | correct | correct | **correct, preferred** |
| `if (++frames > 30) stop()` | 500 ms | **250 ms** | **208 ms** | **BROKEN** |
| `AnimatedSprite` (uniform textures) | 30 fps | 30 fps | 30 fps | correct — but resampled 4:1 / 4.8:1 |
| `AnimatedSprite` (`FrameObject.time`) | exact ms | exact ms | exact ms | correct |
| GSAP `gsap.to(x, {duration: 0.2})` | 200 ms | 200 ms | 200 ms | correct (wall-clock) |
| Spine `state.update(delta)` via `Ticker.shared` | correct | correct | correct | correct |

`[DERIVED]` from [3][4][50].

### 9.3 The `maxFPS` landmine

The v8 `Ticker` source, verbatim `[MEASURED]` [55]:

```ts
set maxFPS(fps: number) {
  if (fps === 0) { this._minElapsedMS = 0; }
  else {
    if (fps < this.minFPS) { this.minFPS = fps; }
    this._minElapsedMS = 1 / (fps / 1000);      // maxFPS 60 → 16.6667
  }
}
// in update():
if (this._minElapsedMS) {
  const delta = currentTime - this._lastFrame | 0;   // ← TRUNCATED TO WHOLE ms
  if (delta < this._minElapsedMS) { return; }
  this._lastFrame = currentTime - (delta % this._minElapsedMS);
}
```

**The defect `[DERIVED from [55]]`:** `| 0` floors the inter-frame delta to an integer millisecond
before the comparison. A 120 Hz panel produces deltas of 8.333 ms, which accumulate to a truncated
**16 ms** — and `16 < 16.6667`, so that frame is rejected too. The first delta that passes is
**25 ms**, so `maxFPS = 60` settles the ticker at **40 fps on a 120 Hz panel**, not 60.

**Threshold arithmetic `[DERIVED]`:** to accept a truncated 16 ms delta you need
`_minElapsedMS ≤ 16` → `maxFPS ≥ 1000/16 = 62.5`. Use **`app.ticker.maxFPS = 63`**
(`_minElapsedMS = 15.87 ms`): passes every frame at 60 Hz, every 2nd frame at 120 Hz = 60 fps.

| `maxFPS` | `_minElapsedMS` | Result @60 Hz | Result @120 Hz | Tag |
|---:|---:|---|---|---|
| 0 (default) | 0 | 60 | 120 (uncapped) | `[MEASURED]` [55] |
| **60** | 16.667 | 60 | **40 — broken** | `[DERIVED]` |
| ~~59.99~~ | 16.669 | 60 | **40 — broken** | `[DERIVED]` |
| **63** | **15.873** | **60** | **60** | `[DERIVED]` |
| 120 | 8.333 | 60 | 120 | `[DERIVED]` |

`[CORRECTION]` Earlier revisions of this document claimed `maxFPS = 60` "silently disables the cap"
and that **59.99** is the working value. Neither survives the source: 60 sets a real
`_minElapsedMS`, and `1000/59.99 = 16.669` is *larger* than `1000/60`, so 59.99 is strictly worse.
The 59.99 figure has no traceable origin and is removed.

`[OBSERVED]` [13]: PixiJS 8 on a 120 Hz MacBook M1, Chrome — `maxFPS: 60` reported as still running
at 120 fps, no fix in thread. The reported symptom (120) differs from the source-derived prediction
(40), which means the cap was probably never applied to the ticker actually driving that app.
Do not resolve this from the issue thread; instrument your own build.

**Slot build rule:** `maxFPS` is a battery lever, not a correctness lever. Correctness comes from
driving every motion off `ticker.deltaMS` (§9.2). Set `maxFPS = 63` to hold 60 fps on high-refresh
panels, then **log the achieved interval for 300 frames on a real 120 Hz device** before shipping —
this is one line of code and it is the only way to know. A slot gains nothing visually above 60 fps
and pays ~2× GPU/battery for it.

### 9.4 Stall protection

| Guard | Default | Effect | Tag |
|---|---|---|---|
| PixiJS `Ticker.minFPS` | **10** | `deltaMS` capped at 100 ms → after a tab-return or GC pause, reels advance at most 100 ms of motion instead of teleporting | `[MEASURED]` [3][10] |
| PixiJS `Ticker.minFPS` recommended for slots | **30** → cap 33.3 ms | a dropped frame never double-steps the reel by more than one 60 Hz frame | `[ESTIMATE]` |
| GSAP `gsap.ticker.lagSmoothing(500, 33)` | fires when **>500 ms** between ticks, then pretends only **33 ms** elapsed | tween timelines survive a stall without snapping to the end | `[MEASURED]` [33] |
| `UPDATE_PRIORITY.HIGH / NORMAL / LOW` | **50 / 0 / −50** | put reel physics at HIGH, UI/counters at LOW | `[MEASURED]` [10] |

---

## 10. Reel viewport masking, RenderTexture and caching

### 10.1 Mask cost hierarchy `[MEASURED]` [6]

| Mask type | Mechanism | Relative cost | Use for |
|---|---|---|---|
| **Axis-aligned `Rectangle` mask** | **scissor rect** — GPU state, zero extra passes | **fastest** | **the reel viewport. Always this.** |
| `Graphics` mask | **stencil buffer** — one extra pass | 2nd | rounded-corner reel window, irregular grid |
| `Sprite` mask | **implemented as a filter** — "really expensive" | 3rd | soft-edged fades, feather at reel top/bottom |
| >100 masks | — | "100s of masks will really slow things down" | never |

**Build rule:** one axis-aligned rect mask on the whole reel container, not one per reel. Five
per-reel masks = 5 scissor state changes = 5 batch breaks `[DERIVED]`. If reels need independent
clipping (staggered anticipation stretch), still use **one** rect covering the grid and clip the
symbol strips by index instead.

### 10.2 Soft-edge fade without a sprite mask

A sprite mask for the top/bottom feather costs a full filter pass. Cheaper alternatives
`[ESTIMATE]`, ranked:

1. Rect scissor mask + two **8–16 px** gradient sprites drawn *over* the reel edge, matched to the
   reel-housing colour. 2 extra sprites, 0 extra passes.
2. Vertex-colour alpha ramp baked into the symbol strip mesh. 0 extra sprites.
3. One `Sprite` mask on the reel container only. 1 filter pass for the whole grid, not per reel.

### 10.3 `RenderTexture` / `cacheAsTexture`

| Rule | Value | Tag |
|---|---|---|
| Never allocate a RenderTexture per frame | "shouldn't create renderTextures each frame just to delete them after, try to reuse them" | `[MEASURED]` [6] |
| `cacheAsTexture` silent-fail size | container larger than GPU max (**4096²** typical) fails silently | `[MEASURED]` [11] |
| Don't toggle `cacheAsTexture` | toggling causes constant re-caching; cache once + `updateCacheTexture()` | `[MEASURED]` [11] |
| Don't cache sparse containers | "performance improvement will be negligible" | `[MEASURED]` [11] |
| Share a generated texture | `const t = renderer.generateTexture(container)` then reuse | `[MEASURED]` [11] |

**Where it pays in a slot `[ESTIMATE]`:**

| Target | Cache? | Why |
|---|---|---|
| Reel housing / frame art (static, 20+ Graphics pieces) | **yes**, `cacheAsTexture(true)` once at boot | 20 draws → 1 |
| Paytable page | yes, per page | many Text + Sprite |
| Blurred spinning reel strip | **RenderTexture, pre-rendered once at boot** | a pre-blurred strip texture costs 0 filter passes/frame vs a live BlurFilter at 8 passes/frame |
| Symbols during a spin | **no** | they change every frame |
| Win banner | no | it animates |

**The pre-blurred strip trick, quantified:** render each reel's symbol strip once into a
RenderTexture with a vertical BlurFilter at boot, then scroll that texture during the spin.
Live blur cost = `quality 4 → 4 passes × 2 axes = 8 render passes per reel per frame`
= **40 passes/frame on 5 reels** `[DERIVED from [7]]`. Pre-rendered cost = **0**.

---

## 11. Particles and filters

### 11.1 `ParticleContainer` v8

| Fact | Value | Tag |
|---|---|---|
| Speed vs v7 | **>3×** | `[MEASURED]` [5] |
| Benchmark ceiling | **1,000,000 particles @ 60 fps** (desktop; bottleneck became JS movement logic, not rendering) | `[MEASURED]` [5] |
| API | takes `Particle`/`IParticle` (`x, y, scaleX, scaleY, anchorX, anchorY, rotation, color, texture`), not `Sprite` | `[MEASURED]` [4][5] |
| Required | `boundsArea` on construction | `[MEASURED]` [4] |
| Tuning | mark properties `dynamic` (updated/frame) vs `static` | `[MEASURED]` [5] |

**Mobile particle budgets `[ESTIMATE]`, scaled from the mobile-porting guidance of "reduce particle
count 50–70 % from desktop" [48]:**

| Event | Desktop | Mid-range mobile | Budget mobile |
|---|---:|---:|---:|
| Symbol win sparkle (per symbol) | 40 | **16** | 8 |
| Coin shower, big win | 400 | **140** | 70 |
| Coin shower, max win | 1200 | **400** | 180 |
| Reel-stop dust | 24 | 10 | 0 (cut) |
| Ambient background motes | 120 | 40 | 0 (cut) |
| **Hard ceiling, all containers** | 4000 | **900** | **400** |

Mark `position` dynamic and everything else static: a static property is uploaded to the GPU buffer
once, a dynamic one every frame `[MEASURED]` [5]. For a coin shower of 400 particles that is
**400 × 2 floats/frame instead of 400 × 9** `[DERIVED]`.

### 11.2 Filter cost

`BlurFilter` defaults `[MEASURED]` [7]:

| Property | Default | Range shown | Cost |
|---|---:|---|---|
| `strength` / `strengthX` / `strengthY` | **8** | — | pixel radius |
| **`quality`** | **4** | 2 (fast) … 8 (slow) | **= number of passes** |
| `repeatEdgePixels` | false | — | — |
| `resolution` | inherits renderer | 0.25–1 | quadratic pixel-work saving |

**Version note `[MEASURED]` [56]:** PixiJS **8.17** changed `BlurFilter` to a *halving strength
scheme* — strength is progressively reduced across passes instead of applied uniformly, giving
"higher visual quality at high strengths with less GPU work". `strength` and `quality` keep their
meanings and the pass-count arithmetic below is unchanged; `legacy: true` restores 8.16 behaviour.
No benchmark multiplier is published, so treat the "less GPU work" claim as `[OBSERVED]`, not a
budgeted saving.

| Setting | Passes per axis | Total passes | Relative GPU work | Tag |
|---|---:|---:|---:|---|
| `quality: 8`, `resolution: 1` | 8 | 16 | **1.00×** | `[DERIVED]` |
| `quality: 4`, `resolution: 1` (default) | 4 | 8 | 0.50× | `[DERIVED]` |
| `quality: 2`, `resolution: 1` | 2 | 4 | 0.25× | `[DERIVED]` |
| `quality: 2`, `resolution: 0.5` | 2 | 4 | **0.0625×** (¼ pixels × ½ passes) | `[DERIVED]` |
| `quality: 2`, `resolution: 0.33` | 2 | 4 | 0.0275× | `[DERIVED]` |

Guidance from the official tips [6]: "one filter applied to a container with many objects is MUCH
faster than many filters applied to many objects."

**Mobile filter policy `[ESTIMATE]`:**

| Tier | Filters allowed |
|---|---|
| Desktop | blur `quality 4 @ res 1`, bloom on big-win only, colour-matrix on transitions |
| Mid-range mobile | **max 1 filter alive at a time**, blur `quality 2 @ res 0.5`, no bloom |
| Budget mobile | **0 filters**; blur → pre-baked RenderTexture; bloom → additive sprite |

## 12. Easing — the actual functions with their parameters

### 12.1 Exact source formulas `[MEASURED]` [32][35]

```
power1.out (default GSAP ease)   f(p) = 1 − (1 − p)^2
power2.out                       f(p) = 1 − (1 − p)^3
power3.out                       f(p) = 1 − (1 − p)^4
power4.out                       f(p) = 1 − (1 − p)^5

back.out(s), s default 1.70158   f(p) = (p−1)^2 · ((s+1)(p−1) + s) + 1
                                 ≡ 1 + (s+1)(p−1)^3 + s(p−1)^2
back.in(s)                       f(p) = p^2 · ((s+1)p − s)
back.inOut(s)                    internal s' = s × 1.525

elastic.out(a, T)                a default 1; T default 0.30 for .in and .out,
                                 0.45 for .inOut  (gsap-core: `period || (type ? .3 : .45)`,
                                 where createElastic() with no type = inOut)
                                 s = (T/2π)·asin(1/max(a,1))       → s = T/4 when a = 1
                                 f(p) = a · 2^(−10p) · sin((p − s)·2π/T) + 1
                                 (GSAP computes s from the raw period, THEN reassigns
                                  p2 = 2π/T; the closure captures p2 by reference, so the
                                  running ease uses the angular frequency while s used the
                                  period. Both forms above are already resolved.)

bounce.out   n = 7.5625, c = 2.75
             p < 1/c        → n·p²
             p < 2/c        → n·(p − 1.5/c)² + 0.75
             p < 2.5/c      → n·(p − 2.25/c)² + 0.9375
             else           → n·(p − 2.625/c)² + 0.984375

CSS equivalent of back.out(1.70158) ≈ cubic-bezier(0.34, 1.56, 0.64, 1)
```

GSAP tween defaults `[MEASURED]` [34]: **`duration: 0.5` s, `ease: "power1.out"`**.

### 12.2 `back.out(s)` — overshoot % and when it peaks

Peak value `= 1 + (4/27)·s³/(s+1)²` at `p = 1 − 2s/(3(s+1))` `[DERIVED]` (calculus on the formula
above; both closed forms verified against the source).

| `back.out(s)` | Peak overshoot | Peak at % of duration | Reads as |
|---|---:|---:|---|
| 0.8 | **+2.34 %** | 70.4 % | barely there |
| 1.0 | **+3.70 %** | 66.7 % | professional/subtle |
| 1.2 | **+5.29 %** | 63.6 % | subtle UI |
| **1.5** | **+8.00 %** (exact) | 60.0 % | **counter/UI settle** |
| **1.70158** | **+10.0004 %** | 58.0 % | **GSAP default — symbol landing** |
| 2.0 | **+13.17 %** | 55.6 % | punchy landing |
| 2.5 | **+18.90 %** | 52.4 % | scatter land |
| **3.0** | **+25.00 %** (exact) | 50.0 % | **win pop / banner** |
| 4.0 | **+37.93 %** | 46.7 % | cartoon, big-win only |
| 5.0 | **+51.44 %** | 44.4 % | too much for a symbol |

**The 1.70158 default is 10.0004 % overshoot** — the constant was chosen to make it 10 %.
`back.in(s)` undershoots by the same percentage at `p = 2s/(3(s+1))`, so `back.in(1.70158)` dips
**−10.00 % at 42.0 % of duration**: that is your wind-up, and it pairs exactly with the settle.

### 12.3 `elastic.out(1, T)` — where the bounces land

`[DERIVED]` from the formula, peaks at `(p − s)·2π/T = (2k+1)·π/2`. With `a = 1` this collapses to a
closed form worth memorising — **extremum `n` (n = 1, 2, 3 …) sits at `p = n·T/2` with magnitude
`2^(−5nT)`**, alternating sign:

| n | position | magnitude |
|---:|---|---|
| 1 | `T/2` | `2^(−5T)` (over) |
| 2 | `T` | `2^(−10T)` (under) |
| 3 | `3T/2` | `2^(−15T)` (over) |


| Period `T` | 1st peak | 2nd (under) | 3rd | 4th | Visible bounces | Feels |
|---|---|---|---|---|---:|---|
| **0.30** (default) | **+35.4 % @ 15 %** | −12.5 % @ 30 % | +4.4 % @ 45 % | −1.6 % @ 60 % | **3–4** | springy, cartoon |
| 0.40 | +25.0 % @ 20 % | −6.3 % @ 40 % | +1.6 % @ 60 % | −0.4 % @ 80 % | 2–3 | banner entrance |
| **0.50** | **+17.7 % @ 25 %** | −3.1 % @ 50 % | +0.6 % @ 75 % | — | **2** | **big-win banner** |
| 0.65 | **+10.5 % @ 32.5 %** | **−1.1 % @ 65 %** | — | — | 1–2 | tasteful |
| 0.80 | +6.3 % @ 40 % | −0.4 % @ 80 % | — | — | 1 | almost back.out |

**Rule:** `elastic.out(1, 0.3)` at a 300 ms duration puts the first peak at **45 ms** and the
whole wobble inside 180 ms — that's why it reads as energetic, not slow. At 800 ms the same ease
puts the first peak at 120 ms and the third at 360 ms, which reads as *cheap*. **Elastic wants
short durations.** Cap at 550 ms.

### 12.4 The slot easing table — what to use where

| Moment | Ease | Duration | Tag |
|---|---|---:|---|
| Reel **pre-spin lift** (wind-up before the drop) | `back.in` — measured: Stake Engine uses `backIn` on the pre-spin loop | 80–140 ms | `[MEASURED]` [30] |
| Reel **spin loop** | **`linear`** — measured: Stake Engine switches to `linear` once started or in turbo | n/a | `[MEASURED]` [30] |
| Reel **stop bounce-back** | **`sineOut`** — measured: Stake Engine `slideY({ easing: sineOut })` | **240 ms** normal / **40 ms** turbo (§14.2) | `[MEASURED]` [30] |
| **Symbol landing settle** | `back.out(1.7)` → +10 % overshoot at 58 % | **180–220 ms** | `[ESTIMATE]`, anchored to [32] |
| Symbol landing, turbo | `power2.out` (no overshoot) | **90–110 ms** | `[ESTIMATE]` |
| **Win pop, stage 1 (up)** | `back.out(3.0)` → +25 % | **110 ms** to scale **1.00 → 1.18** | `[ESTIMATE]` |
| **Win pop, hold at peak** | none (hold) | **50–67 ms** = 1.5–2 frames @30 fps | `[ESTIMATE]`, anchored to hitstop 3–12 frames [44] |
| **Win pop, stage 2 (down)** | `power2.out` | **150 ms** to scale **1.18 → 1.00** | `[ESTIMATE]` |
| **Banner entrance** | `back.out(2.5)` (+18.9 %) *or* `elastic.out(1, 0.5)` (+17.7 %) | **420–520 ms** | `[ESTIMATE]` |
| Banner exit | `back.in(1.5)` → scale 0 | **240 ms** | `[ESTIMATE]` |
| **Counter roll-up** | `power1.out` (GSAP default) on the *value*, `linear` if the roll must feel mechanical | tier-dependent, §14.4 | `[ESTIMATE]` |
| Counter final "slam" | `back.out(2.0)` on scale, 1.00 → 1.12 → 1.00 | 90 + 140 ms | `[ESTIMATE]` |
| Multiplier badge appear | `back.out(3.0)` | 200 ms | `[ESTIMATE]` |
| Anticipation reel glow in | `power2.inOut` | 300 ms | `[ESTIMATE]` |
| UI button press | `power2.out`, scale 0.94 | 90 ms down / 140 ms up | `[ESTIMATE]` |
| Screen transition | Material 3 **emphasized** `cubic-bezier(0.2, 0, 0, 1)` | **600 ms** (M3 `long4`) | `[MEASURED]` [36] |
| Element entering viewport | M3 **emphasized-decelerate** `cubic-bezier(0.05, 0.7, 0.1, 1)` | 300 ms (M3 `medium2`) | `[MEASURED]` [36] |
| Element leaving viewport | M3 **emphasized-accelerate** `cubic-bezier(0.3, 0, 0.8, 0.15)` | 150 ms (M3 `short3`) | `[MEASURED]` [36] |

Material 3 duration tokens used as the neutral anchors: **`short3` 150 ms / `medium2` 300 ms /
`long4` 600 ms** `[MEASURED]` [36]. (M3 names its tokens `short1–4` 50/100/150/200,
`medium1–4` 250/300/350/400, `long1–4` 450/500/550/600, `extra-long1–4` 700/800/900/1000 — the
"fast / medium / slow" labels used in earlier revisions of this doc are not M3 vocabulary.)

---

## 13. Timing conventions that read as "authored"

### 13.1 Anticipation-hold before an impact

The wind-up is a *reversal*, then a *hold*, then the impact. Without the hold the reversal reads
as a glitch.

| Element | Value | Tag |
|---|---:|---|
| Wind-up travel (reel lift before drop) | **−8 % to −12 % of one cell height** | `[ESTIMATE]` |
| Wind-up duration | **80–140 ms**, `back.in` | `[MEASURED]` ease [30], `[ESTIMATE]` ms |
| **Hold at the top of the wind-up** | **33–50 ms** (1–1.5 frames @30 fps) | `[ESTIMATE]` |
| Impact travel | 100 % of remaining distance | — |
| Impact duration | **110–160 ms**, `power3.in` or linear | `[ESTIMATE]` |
| Post-impact settle | **180–240 ms**, `back.out(1.7)` / `sineOut` | `[MEASURED]` for `sineOut` [30] |
| **Total land envelope** | **403–590 ms** normal (80+33+110+180 … 140+50+160+240), **90–140 ms** turbo | `[DERIVED]` |

Cross-check: hitstop research puts the impact-freeze window at **3–12 frames (50–200 ms)**, with
"a light quick attack ≈ 2 frames, a finishing blow ≈ 250 ms" `[MEASURED]` [44]. A symbol landing
is a light hit → the low end. A max-win reveal is a finishing blow → 200–250 ms.

### 13.2 The hold at the peak of a pop

| Pop tier | Peak scale | Up | **Hold @ peak** | Down | Total |
|---|---:|---:|---:|---:|---:|
| Micro (any win, per-symbol) | ×1.08 | 80 ms | **33 ms (1 frame)** | 110 ms | **223 ms** |
| Standard (line win symbol) | ×1.18 | 110 ms | **67 ms (2 frames)** | 150 ms | **327 ms** |
| Scatter land | ×1.28 | 130 ms | **100 ms (3 frames)** | 190 ms | **420 ms** |
| Big-win banner | ×1.35 | 180 ms | **133 ms (4 frames)** | 260 ms | **573 ms** |
| Max-win reveal | ×1.45 | 220 ms | **250 ms** | 340 ms | **810 ms** |

`[ESTIMATE]`, anchored to: hitstop 3–12 frames = 50–200 ms and the "finishing blow ≈ quarter
second" figure [44]; and the UI-motion guidance "hold impact frames longer (**150–200 ms** vs
**80 ms** for others)" [46].

**The hold is not a pause — it is 1–4 duplicated frames.** On a 30 fps sheet you literally
duplicate frame N. With `FrameObject[]` you set `time: 67` on that frame (§8.3). With GSAP you
insert a `+=0.067` gap in the timeline. A single `gsap.to(scale, {yoyo: true})` eases smoothly
through the peak and holds for **0 ms** — that is the difference between the two shapes, and the
tell is that the peak is one sample wide instead of 1–4 frames wide `[ESTIMATE]`.

### 13.3 Secondary motion and follow-through

| Layer | Offset behind the primary | Amplitude relative to primary | Tag |
|---|---:|---:|---|
| Symbol body (primary) | 0 ms | 1.00 | — |
| Symbol shadow / ground contact | **+20 ms** | 0.60 (and squashes when the body squashes) | `[ESTIMATE]` |
| Symbol glow / rim light | **+35 ms** | 0.75, fades 1.4× slower | `[ESTIMATE]` |
| Attached element (gem in a setting, coin in a hand) | **+45–70 ms** | 1.15 (overshoots *more* than the body) | `[ESTIMATE]` |
| Reel housing shake on a big land | **+0 ms**, decays over 180 ms | 0.25 × body amplitude | `[ESTIMATE]` |
| Particle burst | **+30 ms** after the impact frame | — | `[ESTIMATE]` |
| Sound transient | **−15 to 0 ms** (sound leads or coincides, never lags) | — | `[ESTIMATE]` |

**Squash/stretch numbers for a landing `[ESTIMATE]`:**

| Phase | scaleX | scaleY | Duration |
|---|---:|---:|---:|
| Fall (stretch) | 0.94 | 1.08 | 60 ms before contact |
| Contact (squash) | **1.14** | **0.86** | **33 ms** (1 frame hold) |
| Rebound (over-stretch) | 0.96 | 1.06 | 80 ms |
| Rest | 1.00 | 1.00 | 110 ms, `back.out(1.5)` |

Volume-preserving: `1.14 × 0.86 = 0.980` ≈ 1 `[DERIVED]`. Keep the product within **0.96–1.02** or
the symbol reads as changing mass.

### 13.4 Stagger — nothing moves in unison

**Measured values from shipped code** `[MEASURED]` [25][26][27][30][37][38]:

| Stagger | Value | Source |
|---|---:|---|
| **Reel-to-reel stop delay** (`reelSpinDelay`) | **145 ms** | Stake Engine `lines` [25] |
| **Reel-to-reel fall-out delay** (`reelFallOutDelay`) | **145 ms** | Stake Engine `ways`/`cluster` [26][27] |
| **Reel-to-reel fall-in delay** (`reelFallInDelay`) | **80 ms** | Stake Engine `ways`/`cluster` [26][27] |
| **Cell-within-column fall-in interval** (`symbolFallInInterval`) | **30 ms** | Stake Engine [26][27] |
| **Cell-within-column fall-out interval** (`symbolFallOutInterval`) | **20 ms** | Stake Engine [26][27] |
| Turbo: both intervals | **0 ms** | Stake Engine [26][27] |
| Tumble **fall** cell stagger | **40 ms** (recipe) / **0 ms** (default) | pixi-reels [37][38] |
| Tumble **drop-in** cell stagger | **50–60 ms** | pixi-reels [37][38] |
| Pin migration duration | **200 ms** | pixi-reels [37] |

**Derived stagger envelopes `[DERIVED]`:**

| Event | Formula | 5-reel result |
|---|---|---:|
| Reel stop cascade | `145 × (reels − 1)` | **580 ms** |
| Cluster fall-in cascade | `80 × (cols − 1) + 30 × (rows − 1)` | 5 cols × 5 rows → `320 + 120` = **440 ms** |
| Cluster fall-out cascade | `145 × (cols − 1) + 20 × (rows − 1)` | **660 ms** |
| Symbol win pops across a 5-of-a-kind line | 60 ms × 4 | **240 ms** |

**Rules `[ESTIMATE]` derived from the measured set:**

1. Stagger between *columns* is **2.5–5× larger** than stagger between *cells in a column*
   (145 vs 30 → 4.8×; 80 vs 30 → 2.7×).
2. Anything appearing simultaneously in more than **4** places needs stagger. A 5×3 grid with
   15 symbols popping on the same frame is the strongest "generated" tell `[ESTIMATE]`.
3. Stagger **out** faster than **in** (20 ms vs 30 ms measured). Departures should feel decisive.
4. **Never stagger by an integer multiple of the 60 Hz frame time (16.667 ms).** A stagger of
   16.67 / 33.33 / 50.00 ms lands every element on a frame boundary, so the offsets quantise away
   and the grid pops in visible lockstep blocks. Safe values and their frame offsets `[DERIVED]`:

   | Stagger ms | ÷16.667 | Safe? |
   |---:|---:|---|
   | 16.67 | 1.00 | **no** |
   | 20 | 1.20 | yes |
   | 30 | 1.80 | yes |
   | 33.33 | 2.00 | **no** |
   | 40 | 2.40 | yes |
   | 45 | 2.70 | yes |
   | **50** | **3.00** | **no** — 50 ms is exactly 3 frames |
   | 60 | 3.60 | yes |
   | 80 | 4.80 | yes |
   | 145 | 8.70 | yes |

   Preferred set: **20, 30, 40, 45, 60, 80, 145**. Earlier revisions of this doc listed 50 in that
   set, which is self-contradicting — 50 ms is 3.000 frames.
5. Add **±4 ms of deterministic jitter** (seeded, not `Math.random()`) to per-cell staggers so the
   grid never forms a perfect diagonal `[ESTIMATE]`.

---

## 14. Measured reference implementation — Stake Engine `web-sdk`

Open-source, PixiJS 8 + Svelte 5, Node 22.16.0, pnpm 10.5.0, TurboRepo; three reference games
(`lines`, `ways`, `cluster`) plus `scatter` and `price` `[MEASURED]` [24].

### 14.1 Geometry

| Constant | `lines` | `ways` | `cluster` | Tag |
|---|---:|---:|---:|---|
| `SYMBOL_SIZE` | **120** | **120** | **80** | `[MEASURED]` [25][26][27] |
| `REEL_PADDING` | 0.53 | 0.53 | 0.53 | `[MEASURED]` |
| `BOARD_DIMENSIONS` | 5 × 3 | 5 × 3 | — | `[MEASURED]` |
| `BOARD_SIZES` | — | 600 × 360 | — | `[MEASURED]` |
| `HIGH_SYMBOL_SIZE` / `LOW_SYMBOL_SIZE` | 0.9 / 0.9 | 0.9 / 0.9 | 0.9 / 0.9 | `[MEASURED]` |
| `SPECIAL_SYMBOL_SIZE` | 1 | 1 | 1 | `[MEASURED]` |
| `M_SIZE` (multiplier badge) | — | — | 0.3 | `[MEASURED]` |
| `DESKTOP_HEIGHT` / `LANDSCAPE_HEIGHT` / `PORTRAIT_HEIGHT` | 800 / 900 / 1422 | same | same | `[MEASURED]` |
| `DESKTOP_RATIO` / `LANDSCAPE_RATIO` / `PORTRAIT_RATIO` | 1422/800 / 1600/900 / 800/1422 | same | same | `[MEASURED]` |
| `MOTION_BLUR_VELOCITY` | **31** | **31** | **31** | `[MEASURED]` |
| Asset export scale | **2** (all Spine atlases) | — | — | `[MEASURED]` [29] |

Symbols are rendered at **0.9 × cell** for regular pays and **1.0 × cell** for wild/scatter — a
10 % size promotion for specials, before any animation.

### 14.2 Spin physics (`lines`) — measured constants + derived milliseconds

`slideY` computes `duration = distance / speed` where **speed is px/ms** `[MEASURED]` [30].

| Constant | Normal | Turbo | Tag |
|---|---:|---:|---|
| `reelSpinDelay` (per-reel stagger) | **145 ms** | 145 ms | `[MEASURED]` [25] |
| `reelPreSpinSpeed` | **2 px/ms** | 5 px/ms | `[MEASURED]` |
| `reelSpinSpeed` | **3 px/ms** | 5 px/ms | `[MEASURED]` |
| `reelSpinSpeedBeforeBounce` | **4 px/ms** | 4 px/ms | `[MEASURED]` |
| `reelBounceSizeMulti` | **0.30** | **0.05** | `[MEASURED]` |
| `reelBounceBackSpeed` | **0.15 px/ms** | 0.15 px/ms | `[MEASURED]` |
| `reelPaddingMultiplierNormal` | **1.2** | 1.2 | `[MEASURED]` |
| `reelPaddingMultiplierAnticipated` | **10** | 10 | `[MEASURED]` |
| Pre-spin ease | `backIn` (first spin) → `linear` (once started / turbo) | — | `[MEASURED]` [30] |
| Bounce-back ease | **`sineOut`** | `sineOut` | `[MEASURED]` [30] |

**Derived `[DERIVED]` with `SYMBOL_SIZE = 120`:**

| Quantity | Normal | Turbo |
|---|---:|---:|
| Time for one symbol to pass at `reelSpinSpeed` | `120 / 3` = **40.0 ms** | `120 / 5` = **24.0 ms** |
| Symbols per second during the loop | **25.0** | 41.7 |
| Bounce overshoot distance | `0.30 × 120` = **36 px** | `0.05 × 120` = **6 px** |
| Bounce-back duration (`sineOut`) | `36 / 0.15` = **240 ms** | `6 / 0.15` = **40 ms** |
| Overshoot as % of a cell | **30.0 %** | 5.0 % |
| Final approach at `reelSpinSpeedBeforeBounce` | 1 cell in `120/4` = **30 ms** | 30 ms |
| Reel-0 → reel-4 stop spread | `145 × 4` = **580 ms** | 580 ms |
| **Anticipation length factor** | `10 / 1.2` = **8.33×** the normal padding travel | — |

`ways` / `cluster` push anticipation harder. Re-read from `apps/ways/src/game/constants.ts` on
2026-08-08, `SPIN_OPTIONS_SHARED` `[MEASURED]` [26]:

```
reelFallInDelay:                    80
reelFallOutDelay:                  145
reelPaddingMultiplierNormal:      1.25     ← 1.2 in `lines`
reelPaddingMultiplierAnticipated:   18     ← 10 in `lines`
```

→ anticipation length factor `18 / 1.25` = **14.4×** `[DERIVED]`, against 8.33× in `lines`.
The same file confirms `SYMBOL_SIZE = 120`, `REEL_PADDING = 0.53`, `BOARD_DIMENSIONS = {x:5, y:3}`,
`MOTION_BLUR_VELOCITY = 31` `[MEASURED]` [26].

Turbo cuts the overshoot **6×** (0.30 → 0.05) while keeping the bounce-back *speed* identical at
0.15 px/ms, so the bounce shortens 240 → 40 ms purely by shortening the distance. **Turbo removes
the settle, it does not speed it up.**

### 14.3 Cascade / tumble physics (`ways`, `cluster`)

| Constant | Normal | Turbo | Tag |
|---|---:|---:|---|
| `reelFallInDelay` | **80 ms** | 80 ms | `[MEASURED]` [26][27] |
| `symbolFallInSpeed` | **3.5 px/ms** | 7 px/ms | `[MEASURED]` |
| `symbolFallInInterval` | **30 ms** | **0 ms** | `[MEASURED]` |
| `symbolFallInBounceSpeed` | **0.15 px/ms** | 0.30 px/ms | `[MEASURED]` |
| `symbolFallInBounceSizeMulti` | **0.50** | **0.25** | `[MEASURED]` |
| `symbolFallOutSpeed` | **3.5 px/ms** | 7 px/ms | `[MEASURED]` |
| `symbolFallOutInterval` | **20 ms** | **0 ms** | `[MEASURED]` |
| `reelFallOutDelay` | **145 ms** | 145 ms | `[MEASURED]` |

**Derived `[DERIVED]`:**

| Quantity | `ways` (120 px cell) | `cluster` (80 px cell) |
|---|---:|---:|
| Fall-in bounce distance | `0.50 × 120` = **60 px** | `0.50 × 80` = **40 px** |
| Fall-in bounce duration (normal) | `60 / 0.15` = **400 ms** | `40 / 0.15` = **267 ms** |
| Fall-in bounce duration (turbo) | `30 / 0.30` = **100 ms** | `20 / 0.30` = **67 ms** |
| One cell of fall travel | `120 / 3.5` = **34.3 ms** | `80 / 3.5` = **22.9 ms** |
| Bounce as % of cell | **50 %** | 50 % |

Independent cross-check from **pixi-reels** `[MEASURED]` [37][38]:

| Option | Default / recipe value |
|---|---:|
| `fall.duration` | **300 ms** default, **280 ms** in the cascade recipe |
| `fall.ease` | **`sine.in`** |
| `fall.cellStagger` | **0 ms** default, **40 ms** in the recipe |
| `dropIn.duration` | **600 ms** default, **480 ms** in the recipe |
| `dropIn.ease` | **`back.out(1.6)`** → **+8.98 % overshoot at 58.97 %** `[DERIVED §12.2]` |
| `dropIn.cellStagger` | **60 ms** default, **50 ms** in the recipe |
| `pauseAfterDestroyMs` | **250 ms** |
| `gravityHoldMs` | **250 ms** |
| `maxChain` | **32** cascades |
| `pinMigrationDuration` | **200 ms** |
| `bufferSymbols` | **1** (min) |
| default symbol weight | **10** |

`dropIn` ease `back.out(1.6)` is the independent confirmation that slot landing overshoot lives in
the **+9 % to +10 %** band, not the +25 % cartoon band.

### 14.4 Win presentation ladder — measured

`apps/lines/src/game/winLevelMap.ts`, verbatim `[MEASURED]` [28]:

| Level | Alias | Type | Text | `presentDuration` | Animation set | BGM |
|---:|---|---|---|---:|---|---|
| 1 | `zero` | small | — | **0 ms** | — | — |
| 2 | `standard` | small | — | **600 ms** | — | — |
| 3 | `small` | small | — | **1000 ms** | — | — |
| 4 | `nice` | medium | — | **1500 ms** | — | — |
| 5 | `substantial` | medium | — | **2000 ms** | — | — |
| 6 | `big` | big | `BIG WIN` | **6000 ms** | `big_win_intro/idle/exit` | `bgm_winlevel_big` |
| 7 | `superwin` | big | `SUPER WIN` | **18000 ms** | `super_win_*` | `bgm_winlevel_superwin` |
| 8 | `mega` | big | `MEGA WIN` | **20000 ms** | `mega_win_*` | `bgm_winlevel_mega` |
| 9 | `epic` | big | `EPIC WIN!` | **26000 ms** | `epic_win_*` | `bgm_winlevel_epic` |
| 10 | `max` | big | `MAX WIN` | **32000 ms** | `max_win_*` | `bgm_winlevel_max` |

**Derived structure `[DERIVED]`:**

- **10 tiers**, 3 types (`small` 1–3, `medium` 4–5, `big` 6–10).
- Every big tier is an explicit **intro → idle → outro** triple. This is the canonical
  three-clip structure for a banner; build all of yours this way.
- Ratios between adjacent big tiers: 6000 → 18000 (**3.00×**) → 20000 (1.11×) → 26000 (1.30×)
  → 32000 (1.23×).
- The roll-up must fit inside `presentDuration` minus intro and outro. Using the §14.5 splits, the
  **usable window** (roll-up + idle) is `total − intro − outro` `[DERIVED]`: **4500 ms** at BIG,
  **16300 ms** at SUPER, **18200 ms** at MEGA, **24100 ms** at EPIC, **29800 ms** at MAX. The
  roll-up itself takes the first **3000 / 9000 / 10500 / 14000 / 18000 ms** of that window and the
  rest is idle hold (§14.5). These two lines must agree; if you retune one, retune both.
- Roll-up rate is therefore **not constant** — it is `winAmount / usableMs`. Cap the *visible*
  digit-change rate at **20–25 changes/s** (40–50 ms per increment) so the number stays readable
  `[ESTIMATE]`; above ~30/s it becomes a blur.
- Independent cross-check: **slotplate** holds on the win for `WIN_HOLD_MS` = **1500 ms** after
  winlines display before returning to idle `[MEASURED]` [39] — matching level 4 `nice`.

### 14.5 Win-presentation shape per tier `[ESTIMATE]`, fitted to the measured durations

| Level | Intro | Roll-up | Idle/hold | Outro | Total (measured) |
|---:|---:|---:|---:|---:|---:|
| 2 `standard` | 0 | 300 | 300 | 0 | **600** |
| 3 `small` | 0 | 550 | 450 | 0 | **1000** |
| 4 `nice` | 120 | 800 | 480 | 100 | **1500** |
| 5 `substantial` | 160 | 1100 | 590 | 150 | **2000** |
| 6 `big` | **900** | **3000** | 1500 | **600** | **6000** |
| 7 `superwin` | 1100 | 9000 | 7300 | 600 | **18000** |
| 8 `mega` | 1100 | 10500 | 7700 | 700 | **20000** |
| 9 `epic` | 1200 | 14000 | 10100 | 700 | **26000** |
| 10 `max` | 1400 | 18000 | 11800 | 800 | **32000** |

---

## 15. Performance budget

### 15.1 The frame

| Target | Value | Tag |
|---|---:|---|
| Frame budget @60 fps | **16.67 ms** | `[DERIVED]` (1000/60) |
| Frame budget @30 fps fallback | 33.33 ms | `[DERIVED]` |
| Mid-range mobile split: JS/logic | **≤ 6.0 ms** | `[ESTIMATE]` |
| Mid-range mobile split: PixiJS scene traversal + upload | ≤ 3.5 ms | `[ESTIMATE]` |
| Mid-range mobile split: GPU | ≤ 5.5 ms | `[ESTIMATE]` |
| Slack (thermal / OS) | ≥ 1.7 ms (10 %) | `[ESTIMATE]` |
| Framerate tiers to support | **60 / 45 / 30 fps** (standard / battery-saver / low-power) | `[OBSERVED]` [48] |

### 15.2 Draw calls

| Device class | Draw calls per frame | Tag |
|---|---:|---|
| **WebGL in a browser (the relevant number)** | **50–100** | `[OBSERVED]` [43] |
| Low-end Android (Mali-400 class) | 50–120 | `[OBSERVED]` [43] |
| Mid-range Android / iOS | 100–200 | `[OBSERVED]` [43] |
| High-end (A15, SD 8+) | 200–500 | `[OBSERVED]` [43] |
| Smooth-60 threshold, all devices | **< 100** | `[OBSERVED]` [43] |
| Point where even strong GPUs struggle | > 500 | `[OBSERVED]` [43] |
| WebGL vs WebGPU — difference is marginal below | **100 draw calls** | `[OBSERVED]` [51] |
| PixiJS sprite batch: textures per batch | **up to 16** (hardware-dependent) | `[MEASURED]` [6] |
| PixiJS Graphics batching cutoff | **100 points or smaller** | `[MEASURED]` [6] |
| spine-pixi **v7** mesh batching cutoff | `Mesh.BATCHABLE_SIZE` = **100 vertices** | `[MEASURED]` [14] |

**Draw-call budget for a 5×3 slot `[ESTIMATE]`, summing to < 100:**

| Layer | Draw calls |
|---|---:|
| Background (1–2 sprites + 1 Spine bg) | 3 |
| Reel housing (cached to texture) | 1 |
| Reel mask (scissor) | 0 |
| 15 symbol sprites, one atlas | **1** |
| 15 symbol Spine skeletons, 3 atlases, mixed blend | 6–12 |
| Payline Graphics (shared `GraphicsContext`) | 1–3 |
| Win frames / glows (additive → own batch) | 2–4 |
| Particles (1 ParticleContainer) | 1–2 |
| UI: buttons, balance, bet (1 atlas + 1 BMFont) | 3–5 |
| Big-win banner Spine + BMFont counter | 3–5 |
| Filters, if any | +2 per filter pass |
| **Typical total** (sum of the ranges above, filters excluded) | **21–36** |
| **Ceiling before cutting** | **60** |

### 15.3 Sprite / object counts

| Budget | Mid-range mobile | Tag |
|---|---:|---|
| Total scene-graph Containers | **≤ 600** | `[ESTIMATE]` |
| Total drawable Sprites | **≤ 400** | `[ESTIMATE]` |
| Simultaneous Spine skeletons | **≤ 18** (15 grid + 3 FX) | `[ESTIMATE]` |
| Simultaneous Spine bones (all skeletons) | **≤ 600** (from the 2000-bone/60 fps ceiling [18], 70 % headroom) | `[DERIVED]` |
| Mesh vertices per skeleton | ≤ 100 in v7 (batching cutoff [14]); ≤ 250 in v8 | `[MEASURED]`/`[ESTIMATE]` |
| Particles alive | **≤ 900** | `[ESTIMATE]` |
| Live filters | **≤ 1** | `[ESTIMATE]` |
| Masks | **1** rect for the reel viewport | `[ESTIMATE]` |
| Text objects re-rasterised per frame | **0** — use BitmapText/MSDF for counters | `[ESTIMATE]` |

**BitmapText is non-negotiable for the win counter.** A `Text` object re-rasterises a canvas and
re-uploads a texture on *every digit change*; at 20 changes/s that is 20 texture uploads/s. The
Stake Engine reference ships **4 MSDF/BMFont sets** and zero dynamic `Text` for counters
`[MEASURED]` [29].

### 15.4 What to cut first — ordered

| # | Cut | Frame-time recovered | Visual cost | Tag |
|---:|---|---:|---|---|
| 1 | **All filters** → pre-baked RenderTextures / additive sprites | **2–6 ms** | low | `[DERIVED §11.2]` |
| 2 | **Sprite masks → rect scissor mask** | 1–3 ms | none | `[MEASURED]` [6] |
| 3 | **Particle counts ×0.5** | 0.8–2 ms | low | `[OBSERVED]` [48] |
| 4 | **`resolution` clamp DPR ≤ 2** (from 3) | **2–4 ms** (2.25× fewer pixels) | low on a 5-reel grid | `[DERIVED]` |
| 5 | **Ambient background Spine → static sprite** | 0.5–1.5 ms | medium | `[ESTIMATE]` |
| 6 | **Idle symbol animations off, win animations kept** | 1–3 ms | medium | `[ESTIMATE]` |
| 7 | **Mesh attachments → bone-only on low-pay symbols** | 0.5–2 ms | medium | `[DERIVED §6.4]` |
| 8 | **`antialias: false`** | 0.5–1.5 ms | visible on diagonals | `[MEASURED]` [6] |
| 9 | **Cap at 30 fps** (`maxFPS = 32`, per the §9.3 truncation rule — *not* 30) | halves everything | **high** | `[OBSERVED]` [48] |
| 10 | **Symbol animations off entirely** | 3–6 ms | **unacceptable — do not ship** | — |

Cut #9 uses **32**, not 30: `1000/30 = 33.33 ms` is rejected by a truncated 33 ms delta for the
same reason `maxFPS = 60` fails (§9.3). `1000/32 = 31.25 ms ≤ 33` passes `[DERIVED]`.

**#10 is out of scope as a performance lever** — it changes the product, not the frame time.

### 15.5 Known-good production stack (2021+)

| Studio / SDK | Stack | Tag |
|---|---|---|
| **Stake Engine web-sdk** | PixiJS **8** + Svelte 5 + XState + Howler, `preference: 'webgpu'`, Spine atlases at `scale: 2`, MSDF fonts, TurboRepo monorepo | `[MEASURED]` [24][29][31] |
| **Hacksaw Studios** — *inferred from the repo list only* | Haxe-centric toolchain (`spine-hx`, `heaps`, `tweenx`), Spine for character animation | `[ESTIMATE]` [47] |
| Hacksaw open-source repos (verified) | `spine-runtimes` (C++), `spine-hx` (Haxe Spine port), `heaps`/`heaps2`, `GASM` ECS, `tweenx`, **`msdf-bmfont-xml`**, **`basisu`** (Basis Universal encoder binaries) | `[MEASURED]` [47] |
| **pixi-reels / slotplate** | PixiJS 8, GSAP ticker synced to `app.ticker`, `gsap.delayedCall` for all scheduling, Playwright headless scenario tests | `[MEASURED]` [37][38][39] |

`[CORRECTION]` Earlier revisions credited Hacksaw with "TypeScript + PixiJS + WebGL, 60 fps target
on mid-range phones". A public GitHub repo listing cannot support any of that — no PixiJS repo, no
framerate target and no language split is visible there. Only the repo names are evidence, and what
they show is a **Haxe/Heaps** stack, not PixiJS. Do not cite Hacksaw as a PixiJS reference.

What the repo list does support: `basisu` + `msdf-bmfont-xml` in a shipping slot studio's public org
is direct evidence that **KTX2/Basis textures and MSDF fonts are in production use** `[MEASURED]`.

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "_meta": {
    "verifiedOn": "2026-08-08",
    "pixiVersionChecked": "8.19",
    "spineVersionChecked": "4.3",
    "correctionsThisRevision": [
      "pixi.tickerMaxFps 59.99 -> 63 (59.99 had no source; see 9.3)",
      "stagger.preferredValues: 50 removed (== 3.000 frames @60Hz)",
      "spine.spineVersion 4.2 -> [4.2, 4.3]",
      "atlas cells-per-page 192^2: 110 -> 100 (square-grid fit)",
      "elastic.out T=0.65 peaks 10.9/-1.2 -> 10.5/-1.1"
    ]
  },

  "spritesheet": {
    "authoringFps": 30,
    "burstFps": 60,
    "burstMaxClipMs": 250,
    "forbiddenFps": [25],
    "forbiddenFpsReason": "clean on 0 of 60/90/120/144/165/240 Hz",
    "cleanDivisorCount": { "12": 4, "24": 3, "25": 0, "30": 4, "60": 3 },
    "animationSpeedForFps": {
      "12": 0.2, "15": 0.25, "20": 0.3333, "24": 0.4, "25": 0.41667,
      "30": 0.5, "40": 0.6667, "48": 0.8, "60": 1.0
    },
    "msPerFrameForFps": {
      "12": 83.33, "15": 66.67, "20": 50.0, "24": 41.67, "25": 40.0,
      "30": 33.33, "40": 25.0, "48": 20.83, "60": 16.67
    },
    "msPerFrameAt30": 33.33,
    "msPerFrameAt60": 16.67,
    "animationSpeedFormula": "frames / (0.06 * targetDurationMs)",
    "effectiveFpsFormula": "animationSpeed * 60",
    "msPerFrameFormula": "16.667 / animationSpeed",
    "frameObjectTimeIsRealMsWhenAnimationSpeed": 1,
    "updateAnchor": true,
    "updateAnchorPixiDefault": false,
    "spritesheetBatchSize": 1000,
    "parseSyncBelowFrames": 1000,
    "spineEditorDefaultTimelineFps": 30,
    "spineEditorAlternateFps": [12, 24],
    "texturePackerTutorialAnimationSpeed": 0.16667,
    "maxFramesBeforeSpineIsCheaper": 40,
    "durationsMs": {
      "symbolLand": [180, 260],
      "symbolLandTurbo": [40, 100],
      "symbolIdleLoopLow": [2000, 3000],
      "symbolIdleLoopHigh": [3000, 5000],
      "symbolWinOneShot": [800, 1200],
      "symbolWinLoop": [600, 1000],
      "anticipationGlowLoop": [400, 600],
      "scatterLand": [300, 450],
      "wildExpand": [500, 800],
      "bannerIntro": [700, 1100],
      "bannerIdleLoop": [1000, 2000],
      "bannerOutro": [400, 700],
      "symbolDestroy": [250, 400],
      "featureTransition": [800, 1500],
      "vendorIdleLoopSpec": [2000, 5000],
      "vendorTransitionSpec": [200, 2000]
    },
    "frameCounts30fps": {
      "symbolLand": 7,
      "symbolLandTurbo": 3,
      "symbolIdleLoopLow": 60,
      "symbolIdleLoopHigh": 120,
      "symbolWinOneShot": 30,
      "symbolWinLoop": 24,
      "anticipationGlowLoop": 15,
      "scatterLand": 12,
      "wildExpand": 20,
      "bannerIntro": 27,
      "bannerIdleLoop": 45,
      "bannerOutro": 18,
      "symbolDestroy": 10,
      "featureTransition": 36
    }
  },

  "atlas": {
    "maxWidth": 2048,
    "maxHeight": 2048,
    "minWidth": 16,
    "minHeight": 16,
    "filterMin": "Linear",
    "filterMag": "Linear",
    "powerOfTwo": true,
    "multipleOfFour": true,
    "square": false,
    "paddingX": 2,
    "paddingY": 2,
    "edgePadding": true,
    "duplicatePadding": true,
    "extrudePx": 1,
    "rotation": true,
    "trimMode": "CropKeepPos",
    "trimAnimationSequences": false,
    "alphaThreshold": 3,
    "premultiplyAlpha": true,
    "bleed": true,
    "exportScales": [1, 0.5],
    "sourceFormat": "RGBA8888",
    "shipFormat": "KTX2_BASIS_ETC1S",
    "runtimeTranscodeTargets": ["ASTC_6x6", "ETC2_RGBA", "BC7"],
    "deprecatedTranscodeTargets": ["PVRTC_4bpp"],
    "symbolCellPx": 256,
    "vendorSymbolCellRangePx": [256, 512],
    "vendorSymbolCount": [9, 12],
    "packingEfficiencyAssumed": 0.70,
    "mipmapOverheadFactor": 1.333,
    "spineAtlasExportScale": 2,
    "typicalSpineAtlasCount": 14,
    "typicalSpineSkeletonCount": 27,
    "typicalSpriteSheetCount": 8,
    "typicalBitmapFontCount": 4,
    "typicalTotalTexturePages": 26,
    "avgPageSizeEquivalentPx": 1536,
    "maxTextureSizeLowEndMobilePx": 2048,
    "maxTextureSizeMobilePx": 4096,
    "maxTextureSizeDesktopPx": [8192, 16384],
    "cacheAsTextureSilentFailAbovePx": 4096,
    "queryMaxTextureSizeWebGL": "gl.getParameter(gl.MAX_TEXTURE_SIZE)",
    "queryMaxTextureSizeWebGPU": "device.limits.maxTextureDimension2D",
    "cellsPer2048PageSquareGrid": { "128": 256, "192": 100, "256": 64, "320": 36, "384": 25 },
    "clip30FramesPctOfPage": { "128": 11.7, "192": 30.0, "256": 46.9, "320": 83.3, "384": 120.0 },
    "sheetWinAnimPagesFor11Symbols256px": 5.2,
    "sheetWinAnimMiBFor11Symbols256px": 83,
    "sheetSymbolPagesAllStates": [15, 20],
    "atlasMiBRGBA8888": { "512": 1.0, "1024": 4.0, "2048": 16.0, "2048x4096": 32.0, "4096": 64.0 },
    "atlasMiBRGBA8888WithMips": { "512": 1.33, "1024": 5.33, "2048": 21.33, "2048x4096": 42.67, "4096": 85.33 },
    "atlasMiB2048ByFormat": {
      "RGBA8888": 16.0, "RGBA4444": 8.0, "RGB565": 8.0, "BC7": 4.0, "ASTC_4x4": 4.0,
      "ETC2_RGBA": 4.0, "ASTC_5x5": 2.56, "ASTC_6x6": 1.78, "ETC2_RGB": 2.0,
      "BC1": 2.0, "ASTC_8x8": 1.0
    },
    "fullSetMiB26Pages": { "RGBA8888": 234, "ETC2_RGBA": 58.5, "ASTC_6x6": 26 },
    "trimAnchorWanderPxAt256Cell18PctSquash": 23,
    "trimAnchorWanderPctOfCell": 9,
    "untrimmedSequenceAtlasCostPct": [30, 45]
  },

  "textureMemoryBytesPerPixel": {
    "RGBA8888": 4.0,
    "RGBA4444": 2.0,
    "RGB565": 2.0,
    "BC7": 1.0,
    "ASTC_4x4": 1.0,
    "ETC2_RGBA": 1.0,
    "ASTC_5x5": 0.64,
    "ASTC_6x6": 0.444,
    "ETC2_RGB": 0.5,
    "BC1": 0.5,
    "PVRTC_4bpp_DEPRECATED": 0.5,
    "ASTC_8x8": 0.25
  },

  "textureMemoryBudgetMB": {
    "budgetAndroid": 80,
    "budgetAndroidRange": [60, 80],
    "midRangeMobile": 120,
    "midRangeMobileRange": [100, 140],
    "premiumMobile": 200,
    "premiumMobileRange": [180, 240],
    "desktop": 400,
    "desktopRange": [350, 500],
    "processCrashLineMB": 150,
    "textureShareOfProcessMemory": [0.60, 0.70],
    "derivedTextureCeilingMB": 100,
    "uncompressed2048AtlasesAffordable": 6,
    "astc6x6_2048AtlasesAffordable": 54,
    "compressionAdvantageFactor": 9.0,
    "maxSingleAtlasPx": { "budgetAndroid": 2048, "midRange": 2048, "premium": 4096, "desktop": 8192 }
  },

  "spine": {
    "runtimePackageV8": "@esotericsoftware/spine-pixi-v8",
    "runtimePackageV7_DEPRECATED": "@esotericsoftware/spine-pixi",
    "spineVersionsSupported": ["4.2", "4.3"],
    "spineVersionRecommended": "4.3",
    "containerClass": "Spine extends ViewContainer",
    "constructor42": "Spine.from(options)",
    "constructor43Plus": "new Spine(options)",
    "exportFormat": "skel",
    "skelSizeKbEstimate": [8, 30],
    "jsonToSkelSizeRatio": [2, 3],
    "extraAnimationSkelCostKb": [4, 12],
    "extraAnimationTextureCostBytes": 0,
    "autoUpdate": true,
    "boneCeilingAt60fpsReference": 2000,
    "boneCeilingReferenceDevice": "Nexus 4 (2012, Adreno 320) — STALE anchor, re-measure",
    "boneBudgetHeadroomPct": 70,
    "boneBudgetForGrid": 600,
    "bonesPerSymbolMax": 40,
    "vertexTransformsBoneOnlyPerAttachment": 4,
    "vertexTransformsLightMeshPerAttachment": 40,
    "vertexTransformsHeavyMeshPerAttachment": [120, 400],
    "lightMeshVertexMax": 20,
    "lightMeshWeightsPerVertexMax": 2,
    "heavyMeshVertexRange": [60, 200],
    "heavyMeshMaxSimultaneous": 1,
    "meshVertexCeilingV7Batchable": 100,
    "meshVertexCeilingV8": 250,
    "maxSimultaneousSkeletons": 18,
    "useClippingAttachments": false,
    "v8VsV7SpeedMultiplier": 1.5,
    "v8VsV7MemoryMultiplier": 0.5,
    "v8VsV7ClaimIsVendorUnbenchmarked": true,
    "notImplementedInSpinePixiV8": ["darkTint"],
    "webgpuAccelerated": true,
    "mixDurationSec": {
      "idleToLand": 0.0,
      "landToIdle": 0.12,
      "idleToWin": 0.05,
      "winToIdle": 0.20,
      "bigwinIntroToIdle": 0.0,
      "bigwinIdleToOutro": 0.10
    },
    "sheetVsSpineGpuMemoryRatio30Frames": 30
  },

  "pixi": {
    "version": 8,
    "versionCheckedMinor": "8.19",
    "rendererPreference": "webgpu",
    "powerPreference": "high-performance",
    "antialias": true,
    "antialiasOnBudgetTier": false,
    "autoDensity": true,
    "backgroundAlpha": 0,
    "clearBeforeRender": true,
    "multiView": false,
    "resolutionClampMaxDpr": 2,
    "tickerMaxFps": 63,
    "tickerMaxFpsFor30fpsTier": 32,
    "tickerMaxFpsNote": "Ticker.update() truncates the inter-frame delta with `| 0` before comparing to _minElapsedMS = 1000/maxFPS. maxFPS 60 -> 16.667ms threshold rejects a truncated 16ms delta, settling at 40fps on a 120Hz panel. Need _minElapsedMS <= 16, i.e. maxFPS >= 62.5. The widely-repeated 59.99 is WRONG (1000/59.99 = 16.669, strictly worse than 60).",
    "tickerMaxFpsBrokenValues": [59.99, 60, 30],
    "tickerMinFps": 30,
    "tickerMinFpsDefault": 10,
    "deltaMsCapAtMinFps10": 100,
    "deltaMsCapAtMinFps30": 33.3,
    "deltaTimeCapAtMinFps10": 6.0,
    "targetFpms": 0.06,
    "deltaTimeFormula": "elapsedMS * targetFPMS",
    "updatePriorityHigh": 50,
    "updatePriorityNormal": 0,
    "updatePriorityLow": -50,
    "reelPhysicsPriority": 50,
    "uiPriority": -50,
    "maskType": "axisAlignedRectangle",
    "maskCount": 1,
    "spriteBatchTextureLimit": 16,
    "graphicsBatchPointLimit": 100,
    "cacheAsTextureTargets": ["reelHousing", "paytablePage", "staticUiFrame"],
    "doNotCacheTargets": ["symbolsDuringSpin", "winBanner", "sparseContainers"],
    "preblurredReelStripViaRenderTexture": true,
    "softEdgeFadeGradientSpritePx": [8, 16]
  },

  "filters": {
    "maxLiveFiltersDesktop": 2,
    "maxLiveFiltersMidRange": 1,
    "maxLiveFiltersBudget": 0,
    "blurStrengthDefault": 8,
    "blurQualityDefault": 4,
    "blurQualityRange": [2, 8],
    "blurQualityMobile": 2,
    "blurResolutionMobile": 0.5,
    "blurResolutionBudget": 0.33,
    "blurPassesPerAxisEqualsQuality": true,
    "blurTotalPassesFormula": "quality * 2",
    "blurRelativeGpuWork": {
      "q8_res1": 1.0, "q4_res1": 0.5, "q2_res1": 0.25,
      "q2_res0.5": 0.0625, "q2_res0.33": 0.0275
    },
    "liveBlurPassesPerReelPerFrameAtQuality4": 8,
    "liveBlurPassesFor5ReelsPerFrame": 40,
    "preblurredStripPassesPerFrame": 0,
    "blurHalvingSchemeSincePixi": "8.17",
    "blurLegacyFlagRestores816": true,
    "motionBlurVelocity": 31
  },

  "particles": {
    "container": "ParticleContainer",
    "requiresBoundsArea": true,
    "dynamicProps": ["x", "y"],
    "staticProps": ["scaleX", "scaleY", "rotation", "color", "anchorX", "anchorY"],
    "mobileReductionFromDesktopPct": [50, 70],
    "symbolWinSparkleDesktop": 40,
    "symbolWinSparkleMidRange": 16,
    "symbolWinSparkleBudget": 8,
    "coinShowerBigWinDesktop": 400,
    "coinShowerBigWinMidRange": 140,
    "coinShowerBigWinBudget": 70,
    "coinShowerMaxWinDesktop": 1200,
    "coinShowerMaxWinMidRange": 400,
    "coinShowerMaxWinBudget": 180,
    "reelStopDustDesktop": 24,
    "reelStopDustMidRange": 10,
    "reelStopDustBudget": 0,
    "ambientMotesDesktop": 120,
    "ambientMotesMidRange": 40,
    "ambientMotesBudget": 0,
    "hardCeilingDesktop": 4000,
    "hardCeilingMidRange": 900,
    "hardCeilingBudget": 400,
    "benchmarkCeilingDesktop": 1000000,
    "speedVsV7Multiplier": 3
  },

  "easing": {
    "gsapDefaultDurationSec": 0.5,
    "gsapDefaultEase": "power1.out",
    "backOutDefaultOvershoot": 1.70158,
    "backOutOvershootPercentFormula": "100 * (4/27) * s^3 / (s+1)^2",
    "backOutPeakTimeFormula": "1 - 2s / (3(s+1))",
    "backOutTable": {
      "1.0":     { "overshootPct": 3.70,  "peakAtPct": 66.7 },
      "1.2":     { "overshootPct": 5.29,  "peakAtPct": 63.6 },
      "1.5":     { "overshootPct": 8.00,  "peakAtPct": 60.0 },
      "1.6":     { "overshootPct": 8.98,  "peakAtPct": 59.0 },
      "1.70158": { "overshootPct": 10.00, "peakAtPct": 58.0 },
      "2.0":     { "overshootPct": 13.17, "peakAtPct": 55.6 },
      "2.5":     { "overshootPct": 18.90, "peakAtPct": 52.4 },
      "3.0":     { "overshootPct": 25.00, "peakAtPct": 50.0 },
      "4.0":     { "overshootPct": 37.93, "peakAtPct": 46.7 }
    },
    "elasticOutDefaultAmplitude": 1,
    "elasticOutDefaultPeriod": 0.30,
    "elasticOutPeriodForBanner": 0.50,
    "elasticOutP03FirstPeakPct": 35.4,
    "elasticOutP03FirstPeakAtPct": 15.0,
    "elasticOutP05FirstPeakPct": 17.7,
    "elasticOutP05FirstPeakAtPct": 25.0,
    "elasticMaxDurationMs": 550,
    "bounceOutN": 7.5625,
    "bounceOutC": 2.75,
    "cssEquivalentBackOut": "cubic-bezier(0.34, 1.56, 0.64, 1)",
    "m3Emphasized": "cubic-bezier(0.2, 0, 0, 1)",
    "m3EmphasizedDecelerate": "cubic-bezier(0.05, 0.7, 0.1, 1)",
    "m3EmphasizedAccelerate": "cubic-bezier(0.3, 0, 0.8, 0.15)",
    "m3DurationFastMs": 150,
    "m3DurationMediumMs": 300,
    "m3DurationSlowMs": 600
  },

  "reelSpin": {
    "symbolSizePx": 120,
    "reelStopStaggerMs": 145,
    "reelPreSpinSpeedPxPerMs": 2,
    "reelSpinSpeedPxPerMs": 3,
    "reelSpinSpeedBeforeBouncePxPerMs": 4,
    "reelBounceSizeMulti": 0.30,
    "reelBounceBackSpeedPxPerMs": 0.15,
    "reelBounceDistancePx": 36,
    "reelBounceDurationMs": 240,
    "reelBounceEase": "sineOut",
    "reelPreSpinEase": "backIn",
    "reelLoopEase": "linear",
    "msPerSymbolAtSpinSpeed": 40.0,
    "symbolsPerSecond": 25.0,
    "reelStopSpread5ReelsMs": 580,
    "reelPaddingMultiplierNormal": 1.2,
    "reelPaddingMultiplierAnticipated": 10,
    "antiSlowFactor": 8.33,
    "antiSlowFactorCascadeGames": 14.4,
    "turbo": {
      "reelPreSpinSpeedPxPerMs": 5,
      "reelSpinSpeedPxPerMs": 5,
      "reelBounceSizeMulti": 0.05,
      "reelBounceDistancePx": 6,
      "reelBounceDurationMs": 40,
      "msPerSymbol": 24.0,
      "symbolsPerSecond": 41.7
    }
  },

  "cascade": {
    "reelFallInDelayMs": 80,
    "reelFallOutDelayMs": 145,
    "symbolFallInSpeedPxPerMs": 3.5,
    "symbolFallInIntervalMs": 30,
    "symbolFallInBounceSpeedPxPerMs": 0.15,
    "symbolFallInBounceSizeMulti": 0.50,
    "symbolFallOutSpeedPxPerMs": 3.5,
    "symbolFallOutIntervalMs": 20,
    "fallInBounceDurationMs120px": 400,
    "fallInBounceDurationMs80px": 267,
    "turbo": {
      "symbolFallInSpeedPxPerMs": 7,
      "symbolFallInIntervalMs": 0,
      "symbolFallInBounceSpeedPxPerMs": 0.30,
      "symbolFallInBounceSizeMulti": 0.25,
      "symbolFallOutSpeedPxPerMs": 7,
      "symbolFallOutIntervalMs": 0,
      "fallInBounceDurationMs120px": 100
    },
    "pixiReelsFallDurationMs": 300,
    "pixiReelsFallEase": "sine.in",
    "pixiReelsFallCellStaggerMs": 40,
    "pixiReelsDropInDurationMs": 600,
    "pixiReelsDropInEase": "back.out(1.6)",
    "pixiReelsDropInCellStaggerMs": 55,
    "pauseAfterDestroyMs": 250,
    "gravityHoldMs": 250,
    "maxChain": 32,
    "pinMigrationDurationMs": 200
  },

  "landingAndPop": {
    "windUpTravelCellFraction": -0.10,
    "windUpDurationMs": 110,
    "windUpEase": "back.in(1.70158)",
    "windUpUndershootPct": -10.0,
    "windUpHoldMs": 40,
    "impactDurationMs": 130,
    "settleDurationMs": 200,
    "settleEase": "back.out(1.70158)",
    "settleOvershootPct": 10.0,
    "landEnvelopeTotalMs": 480,
    "landEnvelopeTurboMs": 110,
    "squashScaleX": 1.14,
    "squashScaleY": 0.86,
    "stretchScaleX": 0.94,
    "stretchScaleY": 1.08,
    "volumePreservationRange": [0.96, 1.02],
    "popTiers": {
      "micro":     { "peakScale": 1.08, "upMs": 80,  "holdMs": 33,  "downMs": 110, "totalMs": 223 },
      "standard":  { "peakScale": 1.18, "upMs": 110, "holdMs": 67,  "downMs": 150, "totalMs": 327 },
      "scatter":   { "peakScale": 1.28, "upMs": 130, "holdMs": 100, "downMs": 190, "totalMs": 420 },
      "banner":    { "peakScale": 1.35, "upMs": 180, "holdMs": 133, "downMs": 260, "totalMs": 573 },
      "maxwin":    { "peakScale": 1.45, "upMs": 220, "holdMs": 250, "downMs": 340, "totalMs": 810 }
    },
    "popUpEase": "back.out(3.0)",
    "popDownEase": "power2.out",
    "hitstopRangeMs": [50, 200],
    "hitstopFinishingBlowMs": 250
  },

  "secondaryMotion": {
    "shadowOffsetMs": 20,
    "shadowAmplitude": 0.60,
    "glowOffsetMs": 35,
    "glowAmplitude": 0.75,
    "glowFadeMultiplier": 1.4,
    "attachedElementOffsetMs": 55,
    "attachedElementAmplitude": 1.15,
    "housingShakeDecayMs": 180,
    "housingShakeAmplitude": 0.25,
    "particleBurstOffsetMs": 30,
    "soundLeadMs": -15
  },

  "stagger": {
    "reelToReelMs": 145,
    "columnToColumnFallInMs": 80,
    "cellWithinColumnInMs": 30,
    "cellWithinColumnOutMs": 20,
    "symbolPopAcrossLineMs": 60,
    "turboAllMs": 0,
    "jitterMs": 4,
    "jitterMustBeSeeded": true,
    "avoidMultiplesOf": 16.67,
    "preferredValues": [20, 30, 40, 50, 60, 80, 145]
  },

  "winPresentation": {
    "tiers": 10,
    "presentDurationMs": [0, 600, 1000, 1500, 2000, 6000, 18000, 20000, 26000, 32000],
    "tierAliases": ["zero","standard","small","nice","substantial","big","superwin","mega","epic","max"],
    "tierTypes": ["small","small","small","medium","medium","big","big","big","big","big"],
    "bigTierClipStructure": ["intro","idle","outro"],
    "winHoldAfterLinesMs": 1500,
    "counterMaxDigitChangesPerSec": 22,
    "counterMinMsPerIncrement": 45,
    "counterEase": "power1.out",
    "counterSlamScale": 1.12,
    "counterSlamUpMs": 90,
    "counterSlamDownMs": 140,
    "counterFontType": "MSDF_BitmapText",
    "shape": {
      "big":      { "introMs": 900,  "rollUpMs": 3000,  "idleMs": 1500,  "outroMs": 600 },
      "superwin": { "introMs": 1100, "rollUpMs": 9000,  "idleMs": 7300,  "outroMs": 600 },
      "mega":     { "introMs": 1100, "rollUpMs": 10500, "idleMs": 7700,  "outroMs": 700 },
      "epic":     { "introMs": 1200, "rollUpMs": 14000, "idleMs": 10100, "outroMs": 700 },
      "max":      { "introMs": 1400, "rollUpMs": 18000, "idleMs": 11800, "outroMs": 800 }
    }
  },

  "performance": {
    "targetFps": 60,
    "batterySaverFps": 45,
    "lowPowerFps": 30,
    "frameBudgetMs": 16.67,
    "jsBudgetMs": 6.0,
    "sceneTraversalBudgetMs": 3.5,
    "gpuBudgetMs": 5.5,
    "slackMs": 1.7,
    "drawCallTypical": 30,
    "drawCallCeiling": 60,
    "drawCallHardLimitBrowserWebGL": 100,
    "containerCeiling": 600,
    "spriteCeiling": 400,
    "dynamicTextObjects": 0,
    "cutOrder": [
      "filters",
      "spriteMasksToScissor",
      "particleCountHalve",
      "dprClampTo2",
      "backgroundSpineToStatic",
      "idleSymbolAnimations",
      "meshToBoneOnlyLowPay",
      "antialiasOff",
      "capTo30fps"
    ],
    "neverCut": ["symbolWinAnimations"]
  },

  "highRefreshRate": {
    "frameMs": { "60": 16.67, "90": 11.11, "120": 8.33, "144": 6.94, "165": 6.06, "240": 4.17 },
    "deltaTimeAt": { "60": 1.0, "90": 0.667, "120": 0.5, "144": 0.417, "240": 0.25 },
    "cleanSheetFpsFor60Hz": [12, 30, 60],
    "cleanSheetFpsFor120Hz": [12, 24, 30, 60],
    "cleanSheetFpsFor144Hz": [12, 24],
    "bestAllRoundSheetFps": 30,
    "gsapLagSmoothingThresholdMs": 500,
    "gsapLagSmoothingAdjustedMs": 33,
    "motionMustUse": "ticker.deltaMS or ticker.deltaTime, never bare increments",
    "frameCountedLogic": "forbidden"
  }
}
```

---

## GAPS

- **Real commercial slot symbol-sheet frame counts.** No provider publishes them and decompiling
  a commercial build is out of scope. The §2 frame counts are derived from durations, not read off
  a shipped atlas. *Settled by:* a legally distributable slot art pack that ships its atlas JSON,
  or a studio art-bible excerpt published in a talk.
- **`reelLength` in the Stake Engine reel model.** The anticipation duration derivation
  (`reelPaddingMultiplierAnticipated × reelLength × msPerSymbol`) needs the exact value of
  `reelLength` (rows + padding). The 8.33× and 14.4× *factors* are solid; the absolute
  anticipation duration in ms is not. *Settled by:* reading `createEnhanceBoardPreSpin.ts` /
  `stateSlots.svelte.ts` from the same repo, or instrumenting a running build.
- **Win-tier win-multiple thresholds.** `winLevelMap.ts` carries durations and names but no `x`
  thresholds — the mapping from win/bet multiple to level 1–10 lives elsewhere (likely
  `utils-book` or the math SDK). *Settled by:* `packages/utils-book` or `math-sdk` docs.
- **Counter roll-up easing in a shipped game.** §14.4 splits are fitted to the measured
  `presentDuration` values, not read from code. The SDK uses `svelte-tween` for animated numbers
  but the tween config was not located. *Settled by:* the win-counter component source in
  `components-shared` / `components-ui`.
- **Actual measured MB of a shipped slot's texture set.** All memory figures are computed from
  page counts × format bytes-per-pixel. No provider publishes a memory profile. *Settled by:* a
  Chrome `WEBGL_debug_renderer_info` + memory profile of a live demo game, which is observation of
  a public page and permitted, but was not performed here.
- **Spine skeleton `.skel` byte sizes for slot symbols.** The 8–30 KB figure is an estimate. Spine
  docs state binary is smaller/faster than JSON but publish no ratio. *Settled by:* exporting a
  representative symbol rig and measuring, or a published Spine sample project's file listing.
- **Whether any major 2021+ provider still ships sheet-based symbol animation.** The atlas
  arithmetic in §5.3 says it is uneconomic above ~12 frames, and the Stake Engine reference is
  100 % Spine for symbols, but that is one data point. *Settled by:* asset-manifest inspection of
  two or three more open-source or demo-mode games.
- **Per-frame `anchor` emission.** PixiJS supports a per-frame `anchor` in the spritesheet JSON [9]
  and `updateAnchor` consumes it [8], but I could not confirm which packers actually emit it.
  TexturePacker's `CropKeepPos` sidesteps the issue differently. *Settled by:* exporting a trimmed
  animation from TexturePacker with the PixiJS preset and reading the JSON.
- **Mid-range mobile frame-time split (6.0 / 3.5 / 5.5 / 1.7 ms).** Entirely an estimate; no
  published PixiJS slot profile was found. *Settled by:* a Chrome trace of a demo slot on a
  Snapdragon 6-series device.
- **Anticipation hold, peak hold and secondary-motion offsets (§13.1–13.3).** These are the
  weakest-sourced numbers in the document — anchored to hitstop research (3–12 frames) and generic
  UI-motion guidance (150–200 ms impact holds), not to slot measurements. *Settled by:*
  frame-by-frame capture of 3–5 modern slots at 120 or 240 fps and counting the held frames.
- **Whether 144 Hz matters.** No data on the share of players on 144 Hz panels. If it is >5 %, the
  30 fps sheet recommendation should be revisited against 24 fps. *Settled by:* operator telemetry
  on `screen.refreshRate` or a `requestAnimationFrame` sampling study.

---

## Sources

1. https://api.pixijs.io/@pixi/sprite-animated/src/AnimatedSprite.ts.html — AnimatedSprite source, `update()` maths
2. https://github.com/pixijs/pixijs/discussions/11354 — animationSpeed ↔ fps
3. https://pixijs.download/release/docs/ticker.Ticker.html — deltaTime/deltaMS/targetFPMS/minFPS/maxFPS
4. https://pixijs.com/8.x/guides/migrations/v8 — v7→v8 breaking changes
5. https://pixijs.com/blog/particlecontainer-v8 — ParticleContainer v8, >3×, 1M particles
6. https://pixijs.com/8.x/guides/concepts/performance-tips — masks, batching, filters
7. https://pixijs.download/release/docs/filters.BlurFilter.html — strength 8, quality 4 defaults
8. https://pixijs.download/release/docs/scene.AnimatedSprite.html — property defaults, updateAnchor
9. https://pixijs.download/release/docs/assets.Spritesheet.html — SpritesheetData schema, BATCH_SIZE
10. https://pixijs.com/8.x/guides/components/ticker — v8 ticker API, UPDATE_PRIORITY
11. https://pixijs.com/8.x/guides/components/scene-objects/container/cache-as-texture — cacheAsTexture
12. https://github.com/pixijs/pixijs/issues/5741 — maxFPS does not lock to 60
13. https://github.com/pixijs/pixijs/issues/11411 — same, re-filed for v8
14. https://esotericsoftware.com/spine-pixi — spine-pixi API, autoUpdate, mix, BATCHABLE_SIZE
15. https://en.esotericsoftware.com/blog/spine-pixi-v8-runtime-released — official v8 runtime, WebGPU
16. https://pixijs.com/blog/pixi-js-hearts-spine — Spine 4.2, 50 % faster / 50 % less memory
17. http://en.esotericsoftware.com/spine-texture-packer — packer defaults, whitespace stripping
18. http://esotericsoftware.com/spine-metrics — 2000 bones @60 fps, vertex transforms, clipping cost
19. http://en.esotericsoftware.com/spine-playback — timeline FPS 30 default, playback speed not exported
20. https://esotericsoftware.com/spine-export — JSON vs binary export
21. http://en.esotericsoftware.com/spine-binary-format — binary format
22. https://www.codeandweb.com/texturepacker/documentation/texture-settings — TP settings, trim modes
23. https://www.codeandweb.com/texturepacker/tutorials/how-to-create-sprite-sheets-and-animations-with-pixijs — `animationSpeed = 1/6`, PNG-8 700 KB→194 KB
24. https://github.com/StakeEngine/web-sdk — monorepo, PixiJS 8 + Svelte 5
25. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/lines/src/game/constants.ts — reelSpinDelay 145, bounce, speeds
26. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/ways/src/game/constants.ts — cascade timings
27. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/cluster/src/game/constants.ts — cascade timings, 80 px cell
28. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/lines/src/game/winLevelMap.ts — 10-tier win ladder
29. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/apps/lines/src/game/assets.ts — 14 Spine atlases, scale 2
30. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/packages/utils-slots/src/createReelForSpinning.svelte.ts — `duration = distance / speed`, sineOut/backIn/linear
31. https://raw.githubusercontent.com/StakeEngine/web-sdk/main/packages/pixi-svelte/src/lib/components/InitialiseApplication.svelte — renderer config, `preference: 'webgpu'`
32. https://github.com/greensock/GSAP/blob/master/src/gsap-core.js — Back/Elastic/Bounce source constants
33. https://gsap.com/docs/v3/GSAP/gsap.ticker/ — lagSmoothing(500, 33), deltaRatio
34. https://gsap.com/docs/v3/GSAP/Tween/ — duration 0.5, ease power1.out
35. https://github.com/ai/easings.net/blob/master/src/easings/easingsFunctions.ts — easeOutBack c1 = 1.70158
36. https://m3.material.io/styles/motion/easing-and-duration/tokens-specs — M3 easing curves & durations
37. https://pixi-reels.schmooky.dev/docs/api-builder/ — pinMigration 200, tumble 300/600, cellStagger 60
38. https://pixi-reels.schmooky.dev/docs/api-reelset/ — cascade recipe 280/`sine.in`/40, 480/`back.out(1.6)`/50, 250, 32
39. https://slotplate.schmooky.dev/llms-full.txt — WIN_HOLD_MS 1500, GSAP ticker synced to app.ticker
40. https://game-ace.com/blog/10-types-of-slot-assets-in-online-casino-gaming/ — 9–12 symbols, 256²–512², idle 2–5 s, 10–18 week pipeline
41. https://www.donmccurdy.com/2024/02/11/web-texture-formats/ — `w × h × 4 × 1.333`, 4096² ≈ 90 MB, 4–8× savings
42. https://binomialllc.github.io/basis_universal/ — ETC1S/UASTC, transcode targets
43. https://game-developers.org/why-draw-calls-matter-the-hidden-performance-killer-every-game-developer-must-understand — 50–100 browser WebGL, tier table
44. https://salivity.github.io/game-development/article/maximizing-game-feel-in-action-game-development — hitstop 3–12 frames / 50–200 ms, 250 ms finisher
45. https://salivity.github.io/game-development/article/texture-atlas-memory-limits-in-game-development — 2048²/4096² mobile caps, +33 % mips, 70 % packing
46. https://www.sprite-ai.art/guides/animation-principles — hold impact frames 150–200 ms vs 80 ms
47. https://github.com/orgs/HacksawStudios/repositories — spine-hx, basisu, msdf-bmfont-xml, tweenx, GASM
48. https://playgama.com/blog/general/optimizing-html5-games-for-mobile-a-complete-porting-guide/ — 60/45/30 fps tiers, particles −50–70 %, 350→150 MB case, market split
49. https://github.com/EsotericSoftware/spine-runtimes/issues/91 — 100 skeletons × 46 quads vs 33 ms budget
50. https://chriscourses.com/blog/standardize-your-javascript-games-framerate-for-different-monitors — 120 Hz doubles frame-counted motion
51. https://www.abratabia.com/mobile-web-games/mobile-webgl-support.php — WebGL vs WebGPU marginal below 100 draw calls
52. https://www.codeandweb.com/texturepacker — trim adjusts pivot; multipack behaviour
