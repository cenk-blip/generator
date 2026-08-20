# Render pipeline smoothness — diagnosis of the choppy/laggy symptom

Target: `C:\Users\noski\Downloads\GENERATOR PREVIEW\` — PixiJS `^8.6.6`, GSAP `^3.12.5`, `pixi-filters ^6.1.5`, React 19, Vite 5 (`package.json:12-27`).
Comparison build: `C:\Users\noski\Desktop\SLOT 1\` — PixiJS 7.4.2 loaded from `vendor/pixi.min.js` (`SLOT 1/index.html:25,29`).

Symptom under investigation (owner, verbatim): *"die spritesheet settings sind nie clean genug, abgehackt, timing laggy, es ist einfach weird, spin nicht ultra clean"*.

---

## Verdict in three sentences

The reel does not judder because of bad timing values — it judders because the reel's roll speed is derived from the **math strip length** (`speed = len * 1.5`, `Reel.ts:149`), and Vice's strips are 42 / 652 / 2577 entries long, so the same code rolls the board at 1.05, 16, and **64 cell-heights per frame** depending on whether you are in base, free spins, or an ante/bought spin — past ~1 cell/frame the reel is aliasing noise, not motion, and every one of those frames forces a full rebuild of all 35 visible cells (`Reel.ts:103-106` → `AnimatedSymbol.setSymbol:478` → `drawStaticTile:1099`, ~15 Graphics path ops + Sprite destroy/create + an idle-sheet Sprite+mask+tween churn per cell).

The spritesheets stutter for an unrelated and equally concrete reason: `sliceSheetHD` (`PixiApp.ts:1773-1796`) gives **every single animation frame its own `<canvas>`, its own `TextureSource`, and its own mip chain** — so a 48-frame win sheet is 48 separate GPU textures that are uploaded and mip-generated lazily, one per frame, exactly while the animation is playing, and forever after cost one texture bind (one broken batch) per frame.

On top of those two, the renderer is configured for maximum fill cost with no warmup: `resolution` is pinned to exactly `2` regardless of DPR against a fractionally-sized CSS box, `antialias: true` on top of that 2× supersample, `Filter.defaultOptions.resolution = 'inherit'` so the per-reel spin blur runs at 2× with no `filterArea`, and there is **no `renderer.prepare` / texture warmup anywhere in the codebase** — the first play of anything is also its first GPU upload.

---

## Findings, ranked by how much judder each one causes

### F1 — Reel roll speed is a function of the math strip length; at Vice's strip sizes the reel moves 16–64 cells per frame

**What the code does.**

`Reel.ts:149`
```ts
const speed = len * 1.5 * this.speedMul; // positions per second — reel spin speed
```
`len` is `strip.length` (`Reel.ts:60`), i.e. the *math* reel strip.

Vice's actual strip lengths (`src/data/math_vice_heat.json`, read via `mathProfiles.ts:45-49`):

| mode | strip length | `speed` (pos/s) | px/s at `CELL_HEIGHT`=116 | cells per 60 Hz frame |
|---|---|---|---|---|
| base | 42 | 63 | 7,308 | **1.05** |
| free spins (`fsReelStrips`) | 652 | 978 | 113,448 | **16.3** |
| ante / bought (`custom.anteBet.reelStrips`) | 2577 | 3,865 | 448,340 | **64.4** |

`CELL_HEIGHT = SYMBOL_HEIGHT + SYMBOL_GAP` = 110 + 6 = 116 (`symbolMetrics.ts:33`, values documented at `symbolMetrics.ts:20-30`).

**Why it judders.** Anything above ~0.5 cell of displacement per frame stops being motion and becomes strobing. At 16 cells/frame the symbols on screen are uncorrelated between frames; at 64 cells/frame they are pure noise. There is nothing a blur filter can do about that — it is temporal aliasing, and it reads exactly as "abgehackt / nicht ultra clean". It also means the *base* game (1.05 cells/frame) is right on the edge: it advances almost exactly one cell per 60 Hz frame, so the reel is a slideshow of discrete cell positions rather than a continuous scroll, and the fractional part beats against the refresh rate. On a 120/144 Hz monitor the base game's per-frame step becomes 0.52 / 0.44 cells — different *look*, same code.

**Second-order effect (this is the expensive one).** `Reel.updateFrame` (`Reel.ts:98-111`) calls `updateSymbolContent` whenever the integer position changes:
```ts
const intPos = Math.floor(pos);
if (intPos !== this.lastIntPos) {
  this.lastIntPos = intPos;
  this.updateSymbolContent(intPos);   // → setSymbol on ALL 7 cells
}
```
At 1.05 steps/frame (base) that fires essentially **every frame**; at 16 and 64 steps/frame it fires every frame and every cell gets a genuinely different symbol id. `setSymbol` is not cheap — see F2.

**Fix.** Decouple visual roll speed from strip length. Roll speed is a *feel* constant in cells per second; convert to strip positions only for the modulo bookkeeping.

```ts
// Reel.ts — replace line 149
/** Visual roll speed in CELL HEIGHTS per second. Independent of strip length.
 *  8-11 cells/s is the readable band (a 60Hz frame then moves 0.13-0.18 of a
 *  cell, well inside the eye's fusion threshold with the motion blur on). */
const ROLL_CELLS_PER_SEC = 9.5;

startSpin() {
  // ...
  const speed = ROLL_CELLS_PER_SEC * this.speedMul; // positions/sec == cells/sec
  const totalDistance = speed * 600;                // 10 min of roll; killed by stopOn
  const duration = totalDistance / speed;           // == 600
  // ...
}
```
and in `stopOn` (`Reel.ts:223`) stop scaling the pre-roll by `len`:
```ts
// BEFORE: const target = currentPos - (((currentPos - stop) % len + len) % len) - len * 2;
const EXTRA_CELLS = 6;   // how far past the target the reel keeps rolling, in CELLS
const target = currentPos - (((currentPos - stop) % len + len) % len) - EXTRA_CELLS;
```
With `len = 2577` the current line asks the deceleration to cover up to **7,731 positions in 0.82 s**; with the fix it covers at most `len-1`… no — it still covers up to `len-1` for the modulo term. Clamp that too:

```ts
// Land on the nearest congruent stop, never a whole extra strip.
const mod = ((currentPos - stop) % len + len) % len;
// Only ever roll through at most MAX_DECEL_CELLS cells during the brake.
const MAX_DECEL_CELLS = 14;
const cellsToTarget = mod > MAX_DECEL_CELLS ? mod % MAX_DECEL_CELLS || MAX_DECEL_CELLS : mod;
// keep congruence: step back by whole strips until the distance is short
const target = currentPos - (mod - Math.floor((mod - cellsToTarget) / len) * len) - EXTRA_CELLS;
```
(Simplest correct form: land on `stop` mod `len` but choose the *representative* that is 6–20 cells below `currentPos`, not `mod + 2·len` below it.)

---

### F2 — The brake opens 5–7× faster than the roll it is braking (documented in the codebase, never fixed)

**What the code does.** `Reel.ts:258-268` decelerates with `ease: 'power2.out'` (GSAP `power2` = cubic) over `decelDuration = max(0.1, baseDuration - 0.18)`, with `baseDuration = durationOverride ?? 1.4` (`Reel.ts:232`) and `ReelSet` passing `this.stopDecel = 1.0` (`ReelSet.ts:2075`, `ReelSet.ts:3862`). So `decelDuration = 0.82 s`.

The distance is `mod + 2·len` (`Reel.ts:223`). For Vice base (`len = 42`) that is 84–125 positions. A cubic ease-out opens at `v0 = 3·D/T`:

- `v0 = 3 × 84 / 0.82 = 307 pos/s` minimum, `3 × 125 / 0.82 = 457 pos/s` maximum
- against a constant roll of **63 pos/s**

**The reel accelerates 5–7× at the exact frame it is supposed to start slowing down.** For free spins (`len = 652`) the numbers are `D = 1304-1955`, `v0 = 4,770-7,150 pos/s` against a 978 pos/s roll. For ante (`len = 2577`), `D = 5154-7730`, `v0 = 18,900-28,300 pos/s`.

This is already written down in the repo: `ReelSet.ts:2069-2074`
> *"Reel.stopOn targets currentPos − mod − len\*2 … so the brake OPENS at v0 = 3·D/T. At T=1.0s that is 720-1080 pos/s against a 180 pos/s roll — the reel visibly ACCELERATES at the exact frame it is meant to start slowing."*

The mitigation applied was to lengthen `T` for sushi only (`1.35`) and leave everyone else at `1.0`, because `Reel.ts` is "frozen". Lengthening `T` cannot fix a velocity discontinuity; only matching `v0` to the roll speed can.

**Why it judders.** A velocity step at the hand-off is the single most visible artifact in a reel stop. The eye tracks the rolling symbols; the instant the brake opens the tracked object jumps out from under the smooth-pursuit and lands back — that is the "weird" the owner is describing at every stop.

**Fix.** Make the deceleration *C1-continuous* with the roll: pick the distance from the roll velocity instead of from `len`. For a cubic ease-out, `v0 = 3D/T`, so to open at exactly the roll speed `v_roll`:

```ts
// Reel.ts — inside startDecel()
const vRoll = ROLL_CELLS_PER_SEC * this.speedMul; // cells/sec, the live roll speed
const T = decelDuration;
// Cubic ease-out opens at 3D/T. Choosing D = vRoll*T/3 makes the brake open at
// EXACTLY the roll speed → zero velocity step at the hand-off.
const D = (vRoll * T) / 3;

// Land on the representative of `stop` that sits D cells below currentPos.
const mod = ((currentPos - stop) % len + len) % len;
let target = currentPos - mod;              // nearest congruent stop below
while (currentPos - target < D) target -= len;   // step back whole strips if needed
// If one strip is longer than D (len 652 / 2577) do NOT step back — instead
// pre-roll at constant speed until the remaining distance equals D:
const preRollCells = (currentPos - target) - D;
```
Concretely, restructure the stop as **constant-speed pre-roll → brake**, with the brake distance fixed by `v_roll` and `T`, and the *pre-roll* absorbing whatever distance the modulo demands:

```ts
const D = (vRoll * T) / 3;                       // brake distance, cells
const mod = ((currentPos - stop) % len + len) % len;
let dist = mod;
while (dist < D + 2) dist += len;                // ensure room for the brake
const brakeStart = currentPos - (dist - D);      // where the brake begins
const preRollDur = (dist - D) / vRoll;           // seconds at constant speed

const tl = gsap.timeline({ onComplete: /* …unchanged… */ });
tl.to(proxy, { pos: brakeStart, duration: preRollDur, ease: 'none',
               onUpdate: () => { this._stripOffset = proxy.pos; this.updateFrame(proxy.pos); } }, 0);
tl.to(proxy, { pos: currentPos - dist - 0.2, duration: T, ease: 'power2.out',
               onUpdate: () => { this._stripOffset = proxy.pos; this.updateFrame(proxy.pos); } });
tl.to(proxy, { pos: currentPos - dist, duration: 0.18, ease: 'back.out(2.5)',
               onUpdate: () => { this._stripOffset = proxy.pos; this.updateFrame(proxy.pos); } });
```

---

### F3 — Every animation frame of every spritesheet is its own GPU texture, with its own lazily-generated mip chain

**What the code does.** `PixiApp.ts:1773-1796`:
```ts
private async sliceSheetHD(url: string, cols: number, rows: number, count: number): Promise<Texture[]> {
  const img = await /* …load… */;
  const fw = img.naturalWidth / cols, fh = img.naturalHeight / rows;
  const frames: Texture[] = [];
  for (let i = 0; i < count; i++) {
    const c = document.createElement('canvas');        // ← one CANVAS per frame
    c.width  = Math.max(1, Math.round(fw));
    c.height = Math.max(1, Math.round(fh));
    const g = c.getContext('2d')!;
    g.drawImage(img, (i % cols) * fw, Math.floor(i / cols) * fh, fw, fh, 0, 0, c.width, c.height);
    const tex = Texture.from(c);                       // ← one TextureSource per frame
    tex.source.autoGenerateMipmaps = true;             // ← one mip chain per frame
    tex.source.style.maxAnisotropy = 8;
    tex.source.update();
    frames.push(tex);
  }
  return frames;
}
```
This is the loader for **all three per-symbol sheet types**: `setSymbolWinSheet` (`PixiApp.ts:1801-1812`), `setSymbolLandSheet` (`PixiApp.ts:1816-1827`), `setSymbolIdleSheet` (`PixiApp.ts:1832-1844`).

Playback then swaps `spr.texture` per frame:
- win sheet: `AnimatedSymbol.ts:703` — `spr.texture = sheet.frames[Math.round(proxy.f) % sheet.frames.length]`
- idle sheet: `AnimatedSymbol.ts:763`
- land sheet: `AnimatedSymbol.ts:839`

**Why it judders.**
1. **Lazy upload mid-animation.** Nothing pre-uploads these. The first time frame *k* is displayed, WebGL does `texImage2D` for a ~450×450 RGBA texture **plus** `glGenerateMipmap` (because `autoGenerateMipmaps = true`), on the main thread, inside the render call. A 48-frame sheet therefore hitches 48 times during its first playthrough — one hitch per frame, which is precisely "die spritesheet settings sind nie clean genug, abgehackt".
2. **Permanent batch breakage.** Because each frame is a distinct `TextureSource`, every frame advance changes the texture bind. Five winning cells playing five different sheets = five texture binds that cannot batch with anything, every frame, forever.
3. **Memory pressure → GC pauses.** Each `<canvas>` keeps its own backing store alive in system RAM. `scatteridle.webp` alone is 0.91 MB compressed; decoded and re-sliced into per-frame canvases at, say, 8×6 = 48 frames of 450² RGBA, that is ~39 MB of canvas backing store **plus** ~52 MB of VRAM with mips, for one symbol's idle loop. The theme directory holds 39 MB of art including `koffer_win.webp` (1792×1792), `prem_b_win.webp`, `car_win.webp`, `scatterwin.webp`, `wild_grow_sheet.webp`. Every one of those goes through `sliceSheetHD`.

The stated justification (`PixiApp.ts:1767-1772`) is that shared-source atlas frames cannot mipmap because of neighbour bleed. That is true, and the fix for it is **padding**, not one texture per frame.

**Fix.** Build ONE padded atlas texture, mip it once, and slice sub-rectangles from it. Pad each frame by `2^mipLevels` pixels of edge-clamped bleed so mip generation never samples a neighbour.

```ts
/** Slice a sheet into frames that share ONE mipped source. Each frame is copied
 *  into a padded cell whose border repeats the edge pixels, so mip level N never
 *  samples across a frame boundary. One upload, one mip chain, one texture bind. */
private async sliceSheetAtlas(
  url: string, cols: number, rows: number, count: number, pad = 8,
): Promise<{ frames: Texture[]; source: TextureSource }> {
  const img = await new Promise<HTMLImageElement>((res, rej) => {
    const i = new Image(); i.crossOrigin = 'anonymous';
    i.onload = () => res(i); i.onerror = () => rej(new Error('image load failed: ' + url));
    i.src = url;
  });
  const fw = Math.round(img.naturalWidth / cols);
  const fh = Math.round(img.naturalHeight / rows);
  const cw = fw + pad * 2, ch = fh + pad * 2;

  // Keep the atlas square-ish and power-of-two-friendly for the mip chain.
  const atlasCols = Math.ceil(Math.sqrt(count));
  const atlasRows = Math.ceil(count / atlasCols);
  const c = document.createElement('canvas');
  c.width = atlasCols * cw;
  c.height = atlasRows * ch;
  const g = c.getContext('2d')!;
  g.imageSmoothingEnabled = false;

  const rects: Rectangle[] = [];
  for (let i = 0; i < count; i++) {
    const sx = (i % cols) * fw, sy = Math.floor(i / cols) * fh;
    const dx = (i % atlasCols) * cw + pad, dy = Math.floor(i / atlasCols) * ch + pad;
    // Edge bleed: draw the frame 9 times, offset, so the pad ring repeats edges.
    for (let ox = -1; ox <= 1; ox++) {
      for (let oy = -1; oy <= 1; oy++) {
        g.drawImage(img, sx, sy, fw, fh, dx + ox * pad, dy + oy * pad, fw, fh);
      }
    }
    g.drawImage(img, sx, sy, fw, fh, dx, dy, fw, fh); // real frame last, on top
    rects.push(new Rectangle(dx, dy, fw, fh));
  }

  const base = Texture.from(c);
  base.source.autoGenerateMipmaps = true;
  base.source.style.maxAnisotropy = 8;
  base.source.update();

  const frames = rects.map(frame => new Texture({ source: base.source, frame }));
  return { frames, source: base.source };
}
```
Then warm it before it can ever be needed — see F6.

---

### F4 — The reel scroll rebuilds every visible cell from scratch on every integer strip step

**What the code does.** `Reel.ts:81-91` → `AnimatedSymbol.setSymbol` (`AnimatedSymbol.ts:478-499`) → `applyMode` (`:504-529`) → `applyCellArt` (`:353-375`) + `enableStaticMode` (`:1087-1097`) → `drawStaticTile` (`:1099-1257`) → `syncIdleSheet` (`:721-765`).

Per cell, per integer step, the code does all of:

| step | file:line | cost |
|---|---|---|
| `resetVisuals()` + tween kill | `AnimatedSymbol.ts:482` | GSAP map lookups |
| `applyCellArt()` — **destroys and re-creates the mat Sprite** when the symbol crosses in/out of `NO_CELL_ART_SYMBOLS` (the scatter) | `AnimatedSymbol.ts:359, 362-367` | Sprite alloc + `destroy()` + display-list splice |
| `enableSpriteMode` — **destroys and re-creates an `AnimatedSprite`** when the symbol has an atlas | `AnimatedSymbol.ts:1072-1084` | AnimatedSprite alloc + destroy |
| `drawStaticTile` — `g.clear()` then ~15 `roundRect`/`fill`/`stroke` calls | `AnimatedSymbol.ts:1117, 1142-1173` | full `GraphicsContext` rebuild → geometry rebuild → GPU buffer re-upload |
| text path (only when no icon texture) — writes `.text`, `.style.fill`, `.style.fontSize`, `.style.dropShadow` | `AnimatedSymbol.ts:1238-1246` | forces Pixi Text re-rasterization: canvas measure + draw + **texture upload** |
| `syncIdleSheet()` — `stopIdleSheet()` (destroy Sprite + mask + kill tween) then `new Sprite` + `new Sprite` (mask) + `gsap.to(…, {repeat:-1})` | `AnimatedSymbol.ts:734-764, 767-775` | 2 Sprite allocs + a mask (stencil push/pop, breaks batching) + a GSAP tween, created and destroyed repeatedly |
| `this.zIndex = …` then `parent.sortableChildren = true` | `AnimatedSymbol.ts:497-498` | marks the parent `sortDirty` → `Array.sort` of the 7 children on the next render |

Multiply by 7 cells × 5 reels = **35 cells rebuilt per integer step**, and F1 establishes that an integer step happens on essentially every frame.

**Why it judders.** This is not a steady cost — it is a *bursty* one. Some steps churn a scatter's idle sheet (2 Sprite allocs + 2 destroys + a tween), some destroy an `AnimatedSprite`, most rebuild a `GraphicsContext`. The variance shows up as random long frames, which is exactly the "timing laggy" the owner reports, and the allocation rate feeds a minor-GC every few hundred milliseconds.

**Fix.** Bake each symbol's static tile into a `RenderTexture` **once**, and make `setSymbol` a texture assignment. Nothing in the tile changes during a spin.

```ts
// symbolTileCache.ts
import { Container, Graphics, RenderTexture, Sprite, Texture, type Renderer } from 'pixi.js';
import { SYMBOL_HEIGHT, SYMBOL_WIDTH } from './symbolMetrics';

const cache = new Map<string, Texture>();

/** Bake one symbol's complete static tile (pocket + gem + icon + shadow) into a
 *  single texture. Called ONCE per (symbolId, themeRevision) at boot / theme
 *  change — never during a spin. */
export function bakeSymbolTile(
  renderer: Renderer, key: string, draw: (into: Container) => void,
): Texture {
  const hit = cache.get(key);
  if (hit) return hit;
  const holder = new Container();
  draw(holder);
  const rt = RenderTexture.create({
    width: SYMBOL_WIDTH, height: SYMBOL_HEIGHT,
    resolution: renderer.resolution,            // match the render target, no resample
    antialias: false,
  });
  renderer.render({ container: holder, target: rt });
  holder.destroy({ children: true });
  cache.set(key, rt);
  return rt;
}

export function invalidateSymbolTiles(): void {
  for (const t of cache.values()) t.destroy(true);
  cache.clear();
}
```
```ts
// AnimatedSymbol.ts — setSymbol becomes O(1) with zero allocation
private tileSprite: Sprite;          // created once in the constructor

setSymbol(id: SymbolIdType) {
  if (id === this.symbolId && this.hasRendered) return;
  this.symbolId = id;
  this.hasRendered = true;
  // Static tile: ONE texture swap. No Graphics rebuild, no Sprite churn,
  // no Text re-raster, no idle-sheet teardown.
  this.tileSprite.texture = symbolTileTexture(id);
  // zIndex is CONSTANT per symbol id — precompute it, never touch sortDirty
  // during a roll (see F9).
}

/** Idle sheets are wired ONLY on the settled board, never mid-roll. */
onReelSettled(): void {
  this.syncIdleSheet();
}
```
and in `Reel.ts`, gate the expensive path on whether the reel is rolling:
```ts
private updateFrame(pos: number) {
  const intPos = Math.floor(pos);
  const fractional = pos - intPos;
  const bufferAbove = Math.floor(BUFFER_SYMBOLS / 2);
  if (intPos !== this.lastIntPos) {
    this.lastIntPos = intPos;
    this.updateSymbolContent(intPos);   // now just 7 texture swaps
  }
  for (let i = 0; i < this.cells.length; i++) {
    this.cells[i].y = (i - bufferAbove - fractional) * CELL_HEIGHT;
  }
}
```

---

### F5 — Filter churn: the spin blur is attached/detached every spin, has no `filterArea`, and runs at 2× resolution

**What the code does.**
- `Reel.ts:133-136` — on every `startSpin()`: lazily construct `new BlurFilter({ strength: 0, quality: 2 })`, then `this.container.filters = [this.spinBlur]`.
- `Reel.ts:245` — on stop: `this.container.filters = []`.
- `Reel.ts:295` (`snapTo`), `Reel.ts:361` (`dispose`) — same detach.
- `PixiApp.ts:359` — `Filter.defaultOptions.resolution = 'inherit'`, so the blur's render target inherits the app's `resolution: 2`.
- **`filterArea` is never set anywhere in the codebase** (grep for `filterArea` across `src/`: zero hits).

**Why it judders.**
1. **First-spin shader compile.** The `BlurFilter` is constructed on the first `startSpin()`, and its shader program is compiled and linked by the driver on the first frame it is applied. `glLinkProgram` on a cold driver cache is routinely 20–200 ms. That is a stall at the exact frame the reels start moving — the first spin of a session always feels worst.
2. **No `filterArea` → per-frame bounds walk + per-frame render-target resize.** With `filters` set and `filterArea` unset, Pixi computes the container's bounds every frame to size the filter render target. The container holds 7 `AnimatedSymbol`s, each with a `Graphics`, an `inner` `Container`, up to 4 `Sprite`s, 2 `Text` objects and possibly a mask. That whole subtree is walked every frame, and because the cells are *moving*, the bounds change every frame, so the filter render target is re-acquired from the texture pool every frame.
3. **2× resolution on the blur.** With `resolution: 'inherit'` on a `resolution: 2` renderer, the blur render target is 4× the pixel count. `quality: 2` means two passes. Times five reels. The blur exists to *hide* detail — it is the one thing in the scene that has no business rendering at 2×.

**Fix.** Construct and warm the filter at boot, keep a fixed `filterArea`, render the blur at resolution 1.

```ts
// Reel.ts — constructor, not startSpin()
this.spinBlur = new BlurFilter({ strength: 0, quality: 2, resolution: 1 });
// The reel window never changes size during a roll. Give the filter a FIXED
// area so Pixi stops measuring the moving subtree every frame.
const totalH = (this.visibleRows + BUFFER_SYMBOLS) * CELL_HEIGHT;
this.spinBlur.padding = SPIN_BLUR * 2;
this.container.filterArea = new Rectangle(
  -SYMBOL_WIDTH * 0.1, -CELL_HEIGHT * (BUFFER_SYMBOLS / 2) - SPIN_BLUR * 2,
  SYMBOL_WIDTH * 1.2, totalH + SPIN_BLUR * 4,
);
```
```ts
// PixiApp.init() — warm the shader ONCE, off-screen, before the first spin.
private async warmShaders(): Promise<void> {
  const probe = new Container();
  const s = new Sprite(Texture.WHITE);
  s.width = s.height = 8;
  probe.addChild(s);
  probe.filters = [new BlurFilter({ strength: 9, quality: 2, resolution: 1 })];
  const rt = RenderTexture.create({ width: 16, height: 16 });
  this.app.renderer.render({ container: probe, target: rt });
  rt.destroy(true);
  probe.destroy({ children: true });
}
```
Keep the attach/detach on spin start/stop (a permanently attached zero-strength filter costs a full render-target round-trip every idle frame, which is worse) — but now the attach is free because the program is already linked and the area is fixed.

---

### F6 — No texture warmup anywhere; assets load lazily *during* gameplay, one of them from inside `onResize`

**What the code does.**
- Grep for `renderer.prepare`, `prepare.upload`, `Prepare` across `src/`: **zero hits**. There is no upload pass anywhere.
- `PixiApp.ts:641` — `Assets.load<Texture>('/theme/vice/symbol_block_dead.png')` is fired from inside **`onResize()`** (`PixiApp.ts:605`), which is bound to `renderer.on('resize')` (`PixiApp.ts:602`) and to a `ResizeObserver` in `GameCanvas.tsx:76`.
- `config/multiArt.ts:60-79` — multiplier art `x2.webp`, `x3.webp` … is loaded **on demand**, and on arrival does `tex.source.autoGenerateMipmaps = true; tex.source.update();` — a mip generation whose timing is dictated by network latency, i.e. it can land in the middle of a spin.
- `ReelSet.ts:2648`, `ReelSet.ts:4326`, `ReelSet.ts:5440`, `PixiApp.ts:4118-4119`, `PixiApp.ts:4376` — the same lazy-load-at-feature-time pattern for plaques, award art, tier textures.
- The theme is 39 MB of art (`public/theme/vice/`), including `fsbg_sheet.webp` (4.97 MB) and `bg_sheet2.webp` (4.60 MB), which the WebP headers report as **6400 × 6592** — ~169 MB each as RGBA in VRAM.

**Why it judders.** A texture's first *draw* is its first *upload*. An upload is a synchronous `texImage2D` inside the render call; for a 6400×6592 source it is not a hitch, it is a freeze. For the per-frame sheet textures of F3 it is 48 small freezes in a row. And an `Assets.load` resolving mid-spin runs its `.then` — including `source.update()` — on the microtask queue between two rAF callbacks, i.e. inside the frame budget.

**Fix.** A single explicit warmup pass after `init`, before the boot screen is dismissed.

```ts
/** Force every texture the game can show in the first 30 seconds onto the GPU
 *  BEFORE the player can trigger anything. Renders each source once into a 1×1
 *  scratch target — that is what makes WebGL do texImage2D + generateMipmap. */
private async warmTextures(sources: TextureSource[]): Promise<void> {
  const rt = RenderTexture.create({ width: 4, height: 4 });
  const holder = new Container();
  const probe = new Sprite();
  probe.width = probe.height = 1;
  holder.addChild(probe);
  for (const src of sources) {
    probe.texture = new Texture({ source: src });
    this.app.renderer.render({ container: holder, target: rt });
    // Yield so a 200-texture warmup does not block the boot screen's own frames.
    await new Promise<void>(r => requestAnimationFrame(() => r()));
  }
  rt.destroy(true);
  holder.destroy({ children: true });
}
```
Feed it from a manifest that lists every symbol tile, every sheet atlas source, every background frame source, and every multiplier art value the math can produce. And move the `symbol_block_dead.png` load out of `onResize` into that manifest.

---

### F7 — Two independent animation clocks with no enforced ordering, plus a third one on `visibilitychange`

**What the code does.**
- Pixi's own ticker: `new Application()` (`PixiApp.ts:294`) + `app.init({...})` (`PixiApp.ts:330`) — no `sharedTicker`, no `autoStart: false`, no `maxFPS`/`minFPS`. Pixi 8's `TickerPlugin` therefore creates a dedicated `Ticker` with its own `requestAnimationFrame` loop that calls `renderer.render()`.
- GSAP's own ticker: GSAP starts its own `requestAnimationFrame` loop on module init. **Every visual in this game is GSAP-driven** — reel scroll (`Reel.ts:153`), reel stop (`Reel.ts:237`), spritesheet frame advance (`AnimatedSymbol.ts:697, 758, 834`), every `onUpdate` redraw in `PixiApp.ts` and `ReelSet.ts`.
- Pixi-ticker consumers: exactly two — `PixiApp.ts:1385` (animated background) and `WinCelebration.ts:560` (marquee pulse + trauma shake + coin rain).
- `studio/visibilityTicker.ts:11-27` installs a third clock: when the tab is hidden it sets `gsap.ticker.lagSmoothing(0)` and drives GSAP from `setInterval(…, 1000/60)` (`:16-17`); on return it restores `lagSmoothing(500, 33)` (`:22`). Note `onChange()` is called immediately at `:26`, and on a visible tab it takes the `else if (fallback !== undefined)` branch, which is false — so **`lagSmoothing` is never explicitly configured for the visible case** and stays at GSAP's default.

**Why it judders.**
- Two rAF callbacks per frame means the *order* of "GSAP mutates the scene" and "Pixi renders the scene" is decided by which loop registered its rAF first — which depends on module evaluation order and on whether either loop was ever stopped and restarted. If Pixi's render runs first, every GSAP-driven pixel is one frame stale. That is a constant one-frame latency, not judder — but it becomes judder the moment the order flips mid-session (e.g. after `visibilityTicker` swaps GSAP onto `setInterval` and back).
- The `setInterval`/rAF swap is a genuine discontinuity: while hidden, GSAP advances on a 60 Hz interval that drifts against nothing, while Pixi's rAF is throttled by the browser. On return, GSAP resumes rAF with a fresh baseline. Any spin in flight crosses that seam.
- `lagSmoothing(500, 33)` (the default) clamps GSAP's delta to 33 ms only after a frame exceeds 500 ms. Between 16.7 ms and 500 ms, GSAP faithfully advances by the real elapsed time — which is correct for durations and *wrong* for perceived smoothness when frames are irregular: a 50 ms frame moves the reel 3× as far as a 16.7 ms frame, so a single long frame produces a visible jump rather than a soft stretch.

**Fix.** One clock. Drive GSAP *from* the Pixi ticker so mutation and render are guaranteed adjacent and share a timestamp.

```ts
// PixiApp.init(), immediately after this.app.init({...})
import { gsap } from 'gsap';
import { Ticker, UPDATE_PRIORITY } from 'pixi.js';

// ONE CLOCK. GSAP stops running its own rAF; Pixi's ticker ticks it at HIGH
// priority, so every GSAP mutation for frame N lands before the render of
// frame N — never one frame late, never split across two rAF callbacks.
gsap.ticker.remove(gsap.ticker.tick as never);   // detach GSAP's internal rAF driver
gsap.ticker.lagSmoothing(0);                     // Pixi already clamps via maxElapsedMS
this.app.ticker.add(() => { gsap.ticker.tick(); }, undefined, UPDATE_PRIORITY.HIGH);
// Pixi clamps a long frame to 100ms by default; tighten it so one stalled frame
// cannot teleport the reel.
this.app.ticker.maxFPS = 0;          // never throttle: render on every vsync
Ticker.shared.maxElapsedMS = 50;     // and never integrate more than ~3 frames at once
```
The canonical GSAP form for detaching its rAF is:
```ts
gsap.ticker.sleep();                 // stops GSAP's rAF loop entirely
// …and then drive it manually:
this.app.ticker.add(() => gsap.ticker.tick(), undefined, UPDATE_PRIORITY.HIGH);
```
Then delete `studio/visibilityTicker.ts` — with a single clock, a hidden tab simply stops, which is the correct behaviour for a slot.

---

### F8 — Renderer resolution is pinned to exactly 2 regardless of DPR, against a fractionally-sized CSS box, with MSAA on top

**What the code does.** `PixiApp.ts:343-344`:
```ts
resolution: Math.max(2, Math.min(window.devicePixelRatio ?? 1, 2)),
autoDensity: true,
```
`Math.max(2, Math.min(dpr, 2))` evaluates to **exactly 2 for every possible `dpr`** — 1, 1.25, 1.5, 2, 3 all produce 2. The `devicePixelRatio` read is decorative.

And `antialias: true` (`PixiApp.ts:334`) on top of that 2× supersample.

The CSS box the canvas fills (`GameCanvas.tsx:147-197`):
```
mx-auto w-full max-w-[960px] p-6      →  content width ≤ 912 px
aspectRatio: 1470 / 979               →  height = width / 1.5015…
maxHeight: 60vh
canvas className="absolute inset-0 w-full h-full"
```
A 912 px-wide box is 607.39 px tall. Neither dimension is guaranteed integral, and `maxHeight: 60vh` makes it depend on viewport height.

`PixiApp.resize()` (`PixiApp.ts:5089-5097`) passes `parent.clientWidth` / `parent.clientHeight` — **integers**, because `clientWidth`/`clientHeight` are rounded — into `renderer.resize(w, h)`. So the backing store is `2 × round(cssSize)` while the element's actual laid-out size is fractional. `autoDensity: true` then writes `canvas.style.width/height` from the *rounded* value, so the canvas element is a slightly different size than its container, and the browser composites a 2×-sized backing store into whatever device-pixel rectangle the element actually occupies.

**What the older build does instead** — `SLOT 1/src/main.js:68-84`:
```js
screenEl.style.width  = Math.floor(w) + "px";     // INTEGER css size
screenEl.style.height = Math.floor(h) + "px";
const dpr = window.devicePixelRatio || 1;
const res = Math.max(1, Math.min(4, (w * dpr) / C.DESIGN_W));   // EXACT device pixels
app.renderer.resolution = res;
app.renderer.resize(C.DESIGN_W, C.DESIGN_H);      // fixed design-space backbuffer
```
That is a 1:1 backing-pixel-to-device-pixel mapping with an integral CSS box — no resample stage at all. This is the build the owner says feels better.

**Why it judders / looks unclean.** On a Windows 11 machine at 125 % or 150 % scaling (`dpr` 1.25 / 1.5 — the default on most gaming laptops and 4K desktops), a 2× backing store must be resampled by a non-integer factor (2 → 1.25 is 0.625; 2 → 1.5 is 0.75) into the compositor's surface, every frame. A reel scrolling at sub-pixel offsets through a 0.625× resample produces edges that shimmer and crawl differently every frame — visually indistinguishable from judder, and exactly "nie clean genug". `antialias: true` adds an MSAA resolve to the same frame for zero benefit, since 2× supersampling already antialiases.

**Fix.**
```ts
// PixiApp.init()
await this.app.init({
  canvas,
  resizeTo: canvas.parentElement ?? canvas,
  background: CANVAS_THEME.modes.dark.rendererBg,
  // 2x supersampling ALREADY antialiases. MSAA on top is a second resolve pass
  // for no visual gain — and it forces every filter render target to be
  // multisampled too.
  antialias: false,
  // Render at the DISPLAY's real device-pixel density (capped for fill rate).
  // A backing store that is an exact integer multiple of the device pixels is
  // the only configuration with no per-frame resample.
  resolution: Math.min(window.devicePixelRatio || 1, 2),
  autoDensity: true,
});
```
```ts
// PixiApp.resize() — snap the CSS box to whole DEVICE pixels before resizing.
public resize(): void {
  if (!this._ready) return;
  const parent = this.app.canvas.parentElement;
  if (!parent) return;
  const dpr = this.app.renderer.resolution;
  const r = parent.getBoundingClientRect();
  // Floor to a whole device pixel so backing store and composited surface line up.
  const w = Math.floor(r.width  * dpr) / dpr;
  const h = Math.floor(r.height * dpr) / dpr;
  if (w <= 0 || h <= 0) return;
  this.app.renderer.resize(w, h);
}
```
And re-check `devicePixelRatio` on `matchMedia('(resolution: 1dppx)')` change so dragging the window to a second monitor updates the resolution instead of leaving a stale one.

---

### F9 — `sortableChildren` is turned on and `zIndex` is written on every symbol change

**What the code does.**
- `AnimatedSymbol.ts:497-498`:
```ts
this.zIndex = id === 1 ? 10 : 0;
if (this.parent && !this.parent.sortableChildren) this.parent.sortableChildren = true;
```
- `ReelSet.ts:3942` — `this.clipContainer.sortableChildren = true;` (never set back to `false`).
- `ReelSet.ts:3953` — `reel.container.zIndex = has ? 5 : 0;`

**Why it judders.** Writing `zIndex` sets the parent's `sortDirty`. With `sortableChildren = true`, the parent re-sorts its children array on the next render. Because `setSymbol` writes `zIndex` unconditionally (`:497`) on every integer strip step (F1/F4), the reel container re-sorts its 7 children **every frame of every spin**, and `clipContainer` re-sorts its 5 reels on top. `Array.prototype.sort` allocates. It is not the biggest cost here, but it is pure waste on the hottest path.

**Fix.** `zIndex` per symbol id is a constant; write it only when it actually changes, and hoist the container flag out of the hot path.

```ts
// AnimatedSymbol.ts
private static zFor(id: SymbolIdType): number { return id === 1 ? 10 : 0; }

setSymbol(id: SymbolIdType) {
  if (id === this.symbolId && this.hasRendered) return;
  this.symbolId = id;
  this.hasRendered = true;
  const z = AnimatedSymbol.zFor(id);
  if (this.zIndex !== z) this.zIndex = z;   // only dirty the parent on a REAL change
  // … tile swap …
}
```
```ts
// Reel.ts — constructor, once
this.container.sortableChildren = true;
```
Better still: give the scatter its own always-on-top container per reel and drop `sortableChildren` entirely.

---

### F10 — Two full-screen background sprites are alpha-blended every frame at 2× resolution

**What the code does.** `PixiApp.ts:1368-1384`:
```ts
this.bgAnimAccum += this.app.ticker.deltaMS / 1000;
const spf = 1 / fps;
while (this.bgAnimAccum >= spf) { this.bgAnimIdx = (this.bgAnimIdx + 1) % total; this.bgAnimAccum -= spf; }
const idx = this.bgAnimIdx % total;
this.bgSprite.texture = frames[idx];
if (this.bgSpriteB) {
  this.bgSpriteB.texture = frames[(idx + 1) % total];
  this.bgSpriteB.alpha = Math.min(1, this.bgAnimAccum / spf);   // ← never 0, never removed
}
```
The frame advance itself is **correct** — a real millisecond accumulator (this is the good pattern; contrast F12). The problem is the cross-fade: `bgSpriteB` is always visible at a partial alpha, so the renderer draws the full-screen background **twice**, blended, every frame, at `resolution: 2`.

**Why it judders.** On a 912×607 CSS box at resolution 2 the framebuffer is 1824×1214 = 2.2 Mpx. Two full-screen blended draws = 4.4 Mpx of fill before the reels, the reel backdrop blur (`PixiApp.ts:546`, `BlurFilter({strength:18, quality:3})`), the frosted copy (`PixiApp.ts:2399`, `BlurFilter({strength:16, quality:3})`), and five reel blurs land on top. On a machine whose GPU is simultaneously running a game, this is the difference between hitting vsync and missing it.

**Fix.** Skip the second draw when it contributes nothing, and drop the cross-fade entirely if the source sheet is already dense enough in time.
```ts
if (this.bgSpriteB) {
  const a = this.bgAnimAccum / spf;
  // Below 1/255 the blend is invisible; above 254/255 the base sprite is hidden.
  if (a < 0.004) { this.bgSpriteB.visible = false; }
  else { this.bgSpriteB.visible = true; this.bgSpriteB.texture = frames[(idx + 1) % total]; this.bgSpriteB.alpha = Math.min(1, a); }
}
```
and consider `this.bgSprite.texture.source.style.scaleMode = 'linear'` with the bg rendered into a half-resolution `RenderTexture` — a blurred/animated background does not need 2×.

---

### F11 — Spritesheet tweens are off by one frame, so the first and last frame of every loop get half the display time

**What the code does.** Win sheet, `AnimatedSymbol.ts:696-703`:
```ts
const proxy = { f: 0 };
this.winSheetTween = gsap.to(proxy, {
  f: sheet.frames.length - 1,                    // ← N-1
  duration: sheet.frames.length / sheet.fps,     // ← N/fps
  ease: 'none',
  repeat: sheet.once ? Math.max(0, (sheet.plays ?? 1) - 1) : -1,
  onUpdate: () => { spr.texture = sheet.frames[Math.round(proxy.f) % sheet.frames.length]; },
});
```
Land sheet, `AnimatedSymbol.ts:833-839` — identical shape.

Idle sheet, `AnimatedSymbol.ts:757-764` — **correct**: `f: proxy.f + sheet.frames.length` over `frames.length / fps`.

**Why it judders.** Two separate defects in the win/land form:
1. **Rate.** `N-1` units of `f` are traversed in `N/fps` seconds, so the effective playback rate is `fps × (N-1)/N`. For a 12-frame sheet that is 8.3 % slow; for a 48-frame sheet, 2.1 % slow. Minor, but it means the authored fps is never the played fps.
2. **Half-width end buckets.** `Math.round(f)` maps `f ∈ [k-0.5, k+0.5)` to frame `k`. With `f` spanning `[0, N-1]`, frame `0` occupies only `[0, 0.5)` and frame `N-1` only `[N-1.5, N-1]` — **half the dwell time of every interior frame**. On a looping win sheet (`repeat: -1`) that means every single loop wraps with a visible double-speed blip: frame N-1 flashes for half a frame interval, then frame 0 flashes for half a frame interval, then normal speed resumes. That is a periodic stutter at exactly the loop period, and it is present on every looping win animation in the game.

**Fix.** Tween a full `N` units and floor, so every frame gets an equal, full-width bucket.
```ts
const proxy = { f: 0 };
this.winSheetTween = gsap.to(proxy, {
  f: sheet.frames.length,                        // N, not N-1
  duration: sheet.frames.length / sheet.fps,     // N/fps  →  exactly `fps` frames/sec
  ease: 'none',
  repeat: sheet.once ? Math.max(0, (sheet.plays ?? 1) - 1) : -1,
  onUpdate: () => {
    // floor, not round: every frame owns [k, k+1) — equal dwell, no half buckets.
    const idx = Math.min(sheet.frames.length - 1, Math.floor(proxy.f)) % sheet.frames.length;
    const tex = sheet.frames[idx];
    if (spr.texture !== tex) spr.texture = tex;   // skip the setter on repeat frames
  },
});
```
For a one-shot that must *hold* the last pose, clamp instead of modulo (as written above with `Math.min`).

---

### F12 — `AnimatedSprite.animationSpeed` is hardcoded to 0.25 (= 15 fps) regardless of the atlas's authored fps

**What the code does.** `AnimatedSymbol.ts:1077-1084`:
```ts
this.sprite = new AnimatedSprite(initialClip);
this.sprite.anchor.set(0.5);
this.sprite.width = SYMBOL_WIDTH;
this.sprite.height = SYMBOL_HEIGHT;
this.sprite.loop = true;
this.sprite.animationSpeed = 0.25;    // ← 0.25 frames per 1/60 s == 15 fps, always
this.sprite.play();
```
Contrast `WinCelebration.ts:457`, which does it correctly: `burst.animationSpeed = this.burstFps / 60;`.

**Why it judders.** Pixi 8's `AnimatedSprite` advances by `animationSpeed * ticker.deltaTime`, and `deltaTime = deltaMS × 0.06`, so the *rate* is real-time correct — this is **not** frame-count playback. The problem is the value: 15 fps against a 60 Hz display holds each frame for exactly 4 refreshes (clean); against 120 Hz, 8 refreshes (clean); against **144 Hz, 9.6 refreshes**, so frames alternate 9 / 10 / 10 / 9 refreshes. That 1-refresh beat is visible as judder on exactly the high-refresh monitor a gaming machine has. And it ignores whatever fps the atlas was authored at.

**Fix.** Read the fps from the atlas config and set it explicitly.
```ts
const clipFps = SYMBOL_ANIMATIONS[this.symbolId]?.fps ?? 24;
this.sprite.animationSpeed = clipFps / 60;   // Pixi normalises deltaTime to 60fps units
```
Author sheets at a divisor of the *lowest* refresh you support — 20 fps or 30 fps divide cleanly into 60, 120 and 240; 15 fps does not divide 144.

---

### F13 — `onResize` is heavy, does asset loading and game-config mutation, and is reachable from three independent observers

**What the code does.**
- `PixiApp.ts:601-602` — `this.onResize(); this.app.renderer.on('resize', () => this.onResize());`
- `PixiApp.ts:330-332` — `app.init({ resizeTo: canvas.parentElement ?? canvas })`, which installs Pixi's *own* `ResizeObserver`.
- `GameCanvas.tsx:76-77` — a **second** `ResizeObserver` on the same parent calling `pixiApp.resize()` → `renderer.resize()` → fires the `'resize'` event → `onResize()`.
- `GameCanvas.tsx:131-138` — a **third** `ResizeObserver` on `previewRootRef` whose callback calls `setStageW(...)`, a React state update that re-renders the subtree and rescales the control bar via `transform: scale(...)` (`GameCanvas.tsx:230`).
- `onResize()` itself (`PixiApp.ts:605-644+`) calls `setDeadSymbolId(...)`, mutates `this.reelSet.expandStyle`, and **kicks off an `Assets.load`** at `PixiApp.ts:641`.

**Why it judders.** A `ResizeObserver` callback that triggers a layout change is a feedback loop candidate; `setStageW` inside one is exactly that shape. Every trip through `renderer.resize()` reallocates the framebuffer and every attached render target. Doing that even occasionally during a spin is a guaranteed dropped frame.

**Fix.** One observer, debounced to the next animation frame, and no side effects beyond geometry.
```ts
// GameCanvas.tsx — replace both observers with one rAF-coalesced observer.
let pending = 0;
const ro = new ResizeObserver(() => {
  if (pending) return;
  pending = requestAnimationFrame(() => { pending = 0; pixiApp.resize(); });
});
```
```ts
// PixiApp — drop `resizeTo` from init() so Pixi does not install a second observer.
await this.app.init({ canvas, /* no resizeTo */ ... });
```
and split `onResize` into `relayout()` (pure geometry, safe to call per frame) and `onThemeOrModeChanged()` (asset loads, dead-symbol registration, `expandStyle`) — the latter called from the places that actually change mode, never from a resize.

---

## Ruled out

**H3 — delta time. RULED OUT.** The reel scroll does not integrate a per-tick constant. `Reel.ts:153-161` tweens a proxy with GSAP:
```ts
this.spinTween = gsap.to(proxy, {
  pos: proxy.pos - totalDistance, duration, ease: 'none',
  onUpdate: () => { this._stripOffset = proxy.pos; this.updateFrame(proxy.pos); },
});
```
GSAP advances by real elapsed milliseconds, so the position is a function of wall-clock time, not of frame count. The same is true of the deceleration (`Reel.ts:258-277`) and of every spritesheet tween. The `WinCelebration` coin rain (`WinCelebration.ts:527-534`) and the animated background (`PixiApp.ts:1375-1377`) both use explicit millisecond accumulators — the correct pattern is already present in the codebase in two places.

**H4 — subpixel positioning / rounding. RULED OUT.** Grep for `roundPixels` across all of `src/`: **zero hits** — it is not set on the renderer, not on any sprite, not on any container. Reel cell positions are pure floats: `Reel.ts:109`
```ts
this.cells[i].y = (i - bufferAbove - fractional) * CELL_HEIGHT;
```
The many `Math.round` calls found in `ReelSet.ts` (`:195, 199, 2618, 2645, 2751-2763, 4801, 5379…`) are all on *sizes*, *font sizes* and *colour channels*, never on an animating position. This one is done right, and rounding it would *introduce* judder, not remove it.

**H1 (first half) — frame-count-driven playback. RULED OUT as a rate error.** All three custom sheet players are GSAP tweens over a millisecond `duration` (`AnimatedSymbol.ts:697-703, 758-764, 834-839`), and Pixi 8's `AnimatedSprite` advances by `ticker.deltaTime` which is derived from `deltaMS`. Real playback duration is therefore refresh-rate-independent. The residual defects are the off-by-one bucket widths (F11) and the hardcoded 15 fps (F12), not frame-count integration.

**H9 (atlas fragmentation for the *board*) — PARTLY RULED OUT.** The background and dancer sheets are sliced as sub-rectangles of one shared source (`PixiApp.ts:1345`, `:1524`, `:1655`, `:1724`) — `new Texture({ source: sheet.source, frame: new Rectangle(...) })`. Those are correct: one source, one bind, many frames. It is only `sliceSheetHD` (the per-symbol win/land/idle path, F3) that fragments.

**Per-frame allocation inside the scroll integrator itself — RULED OUT.** `Reel.updateFrame` (`Reel.ts:98-111`) allocates nothing: no Points, no arrays, no closures. The allocation problem is one level up, in `setSymbol` (F4).

---

## Cannot tell from the code — what to measure at runtime, and how

1. **Actual frame-time distribution and where the long frames land.** The code tells us what is expensive; it cannot tell us the p99. Needed: a frame-time histogram with markers for spin-start, brake-start, land, win-sheet-start.
2. **Whether GSAP's rAF is registered before or after Pixi's ticker rAF in this build.** This is decided at runtime by module evaluation order and cannot be read off the source. It determines whether every GSAP-driven pixel is one frame stale. Measure by logging a monotonically increasing counter from both callbacks for 60 frames.
3. **The real `devicePixelRatio` on the owner's machine.** F8's severity is 0 at DPR 1 and 2, and maximal at DPR 1.25 / 1.5. One `console.log(devicePixelRatio)` settles it.
4. **The real frame counts and pixel dimensions of the per-symbol sheets.** `setSymbolWinSheet(symbolId, url, cols, rows, count, fps)` is called from the theme wiring, not from the files read here; `cols`/`rows`/`count` are supplied by the caller. Needed to compute the exact VRAM and upload cost of F3.
5. **Whether the `ResizeObserver` → `setStageW` → `transform: scale()` chain in `GameCanvas.tsx:131-138` actually re-triggers itself.** A feedback loop here would show as a periodic long frame; a one-shot would not.
6. **Draw-call count for a settled board and for a rolling board.** The masks (`AnimatedSymbol.ts:664, 751`, `ReelSet.ts:392, 1813, 3145, 4385`, `PixiApp.ts:530`) each force a stencil push/pop that breaks batching, and F3 forces one bind per animated frame — but the actual number depends on how many cells carry sheets in a given round.
7. **Whether the 6400×6592 background sheets (`bg_sheet2.webp`, `fsbg_sheet.webp`) are ever both resident.** ~169 MB of VRAM each. If both are live, the driver may be evicting textures, which presents as random multi-frame stalls.
8. **GC pause frequency and duration.** F3's per-frame canvases and F4's per-step Sprite churn predict frequent minor GCs; only a heap-timeline recording proves it.

---

## The correct patterns, as reference code

### Time-based spritesheet playback (no GSAP dependency, no bucket-width error)

```ts
/** A spritesheet clip driven by real elapsed milliseconds, with equal dwell time
 *  for every frame and no allocation per tick. Advance it from the ONE clock. */
export class SheetClip {
  private acc = 0;
  private idx = 0;
  private readonly spf: number;

  constructor(
    private readonly sprite: Sprite,
    private readonly frames: readonly Texture[],
    fps: number,
    private readonly loop = true,
  ) {
    this.spf = 1 / Math.max(1, fps);
    this.sprite.texture = frames[0];
  }

  /** @param dtMs elapsed milliseconds since the previous advance. */
  advance(dtMs: number): boolean {
    // Clamp: one stalled frame must not fast-forward the whole clip.
    this.acc += Math.min(dtMs, 100) / 1000;
    let changed = false;
    while (this.acc >= this.spf) {
      this.acc -= this.spf;
      this.idx++;
      changed = true;
    }
    if (!changed) return !this.finished;
    if (this.idx >= this.frames.length) {
      if (!this.loop) { this.idx = this.frames.length - 1; this.finished = true; }
      else this.idx %= this.frames.length;
    }
    const tex = this.frames[this.idx];
    if (this.sprite.texture !== tex) this.sprite.texture = tex;
    return !this.finished;
  }

  finished = false;
  reset(): void { this.acc = 0; this.idx = 0; this.finished = false; this.sprite.texture = this.frames[0]; }
}
```

### A single shared clock

```ts
import { gsap } from 'gsap';
import { Application, Ticker, UPDATE_PRIORITY } from 'pixi.js';

export function installSingleClock(app: Application): () => void {
  // GSAP stops driving itself. From here on there is exactly ONE rAF in the
  // process, owned by Pixi, and GSAP's tweens mutate the scene immediately
  // before the render that shows them.
  gsap.ticker.sleep();
  gsap.ticker.lagSmoothing(0);

  const clips = new Set<SheetClip>();
  const drive = (t: Ticker) => {
    gsap.ticker.tick();                  // 1. GSAP tweens mutate the scene
    const dt = t.deltaMS;
    for (const c of clips) c.advance(dt); // 2. sheet clips advance
  };
  app.ticker.add(drive, undefined, UPDATE_PRIORITY.HIGH);
  Ticker.shared.maxElapsedMS = 50;       // never integrate more than ~3 frames at once

  return () => { app.ticker.remove(drive); gsap.ticker.wake(); };
}
```

### Delta-time reel integration (no tween library in the hot path)

```ts
type Phase = 'idle' | 'rolling' | 'braking' | 'settling';

export class ReelScroller {
  private pos = 0;            // strip position, float
  private phase: Phase = 'idle';
  private vRoll = 9.5;        // CELLS per second — a feel constant, never derived from strip length
  private brakeT = 0;         // elapsed seconds inside the brake
  private brakeDur = 0;
  private brakeFrom = 0;
  private brakeTo = 0;

  startRoll(speedMul = 1): void {
    this.vRoll = 9.5 * speedMul;
    this.phase = 'rolling';
  }

  /** Schedule the stop. The brake distance is chosen so the brake OPENS at
   *  exactly the roll velocity — zero velocity step at the hand-off. */
  stopOn(stop: number, len: number, brakeDur = 0.82): void {
    const D = (this.vRoll * brakeDur) / 3;          // cubic ease-out: v0 = 3D/T
    const mod = ((this.pos - stop) % len + len) % len;
    let dist = mod;
    while (dist < D + 2) dist += len;               // room for the brake, still congruent
    this.brakeFrom = this.pos - (dist - D);         // constant-speed pre-roll ends here
    this.brakeTo = this.pos - dist;
    this.brakeDur = brakeDur;
    this.brakeT = 0;
    this.pendingStop = stop;
  }
  private pendingStop: number | null = null;

  /** @param dtMs real elapsed milliseconds. Returns the new strip position. */
  update(dtMs: number): number {
    const dt = Math.min(dtMs, 50) / 1000;           // clamp a stalled frame
    if (this.phase === 'rolling') {
      this.pos -= this.vRoll * dt;
      if (this.pendingStop !== null && this.pos <= this.brakeFrom) {
        this.pos = this.brakeFrom;
        this.phase = 'braking';
      }
    } else if (this.phase === 'braking') {
      this.brakeT = Math.min(this.brakeDur, this.brakeT + dt);
      const u = this.brakeT / this.brakeDur;
      const e = 1 - Math.pow(1 - u, 3);             // power2.out == cubic out
      this.pos = this.brakeFrom + (this.brakeTo - this.brakeFrom) * e;
      if (this.brakeT >= this.brakeDur) { this.pos = this.brakeTo; this.phase = 'settling'; }
    }
    return this.pos;
  }
}
```

### Texture warmup

```ts
/** Every source the first 30 seconds of play can touch, forced onto the GPU
 *  before the boot screen lifts. Yields a frame between uploads so the boot
 *  animation keeps running. */
export async function warmup(renderer: Renderer, sources: readonly TextureSource[]): Promise<void> {
  const target = RenderTexture.create({ width: 4, height: 4 });
  const holder = new Container();
  const probe = new Sprite();
  probe.width = probe.height = 1;
  holder.addChild(probe);
  for (const source of sources) {
    probe.texture = new Texture({ source });
    renderer.render({ container: holder, target });
    await new Promise<void>(r => requestAnimationFrame(() => r()));
  }
  probe.texture = Texture.EMPTY;
  target.destroy(true);
  holder.destroy({ children: true });
}

/** Force every shader variant the game uses to LINK before it is needed. */
export function warmShaders(renderer: Renderer, filters: readonly Filter[]): void {
  const target = RenderTexture.create({ width: 16, height: 16 });
  const holder = new Container();
  const s = new Sprite(Texture.WHITE);
  s.width = s.height = 8;
  holder.addChild(s);
  for (const f of filters) {
    holder.filters = [f];
    renderer.render({ container: holder, target });
  }
  holder.filters = [];
  target.destroy(true);
  holder.destroy({ children: true });
}
```

### Filter handling

```ts
export class SpinBlur {
  private readonly filter: BlurFilter;

  constructor(private readonly target: Container, windowRect: Rectangle) {
    // Built ONCE, at construction. Resolution 1: the whole point of this filter
    // is to destroy detail — supersampling it is pure waste.
    this.filter = new BlurFilter({ strength: 0, quality: 2, resolution: 1 });
    this.filter.strengthX = 0;
    this.filter.padding = 24;
    // FIXED area. Without this Pixi re-measures the moving subtree every frame
    // and re-acquires the render target as the bounds change.
    this.target.filterArea = windowRect;
  }

  /** Attach only while rolling — a zero-strength attached filter still costs a
   *  full render-target round trip on every idle frame. */
  attach(strengthY: number): void {
    this.filter.strengthY = strengthY;
    if (this.target.filters !== this.filterArr) this.target.filters = this.filterArr;
  }
  private readonly filterArr: Filter[] = [];   // filled in ctor: [this.filter]

  setStrength(y: number): void { this.filter.strengthY = y; }
  detach(): void { this.target.filters = []; }
  get warmupFilter(): Filter { return this.filter; }   // hand to warmShaders() at boot
}
```

### Object pooling for the board

```ts
/** Cells are built once and never destroyed. A symbol change is ONE texture
 *  assignment; nothing is allocated, nothing enters or leaves the display list. */
export class CellPool {
  private readonly tiles = new Map<number, Texture>();   // symbolId → baked tile

  constructor(renderer: Renderer, symbolIds: readonly number[], draw: (id: number, into: Container) => void) {
    for (const id of symbolIds) {
      const holder = new Container();
      draw(id, holder);
      const rt = RenderTexture.create({
        width: SYMBOL_WIDTH, height: SYMBOL_HEIGHT,
        resolution: renderer.resolution, antialias: false,
      });
      renderer.render({ container: holder, target: rt });
      holder.destroy({ children: true });
      this.tiles.set(id, rt);
    }
  }

  tile(id: number): Texture { return this.tiles.get(id) ?? Texture.EMPTY; }

  dispose(): void { for (const t of this.tiles.values()) t.destroy(true); this.tiles.clear(); }
}

export class PooledCell extends Container {
  private readonly tileSprite = new Sprite();
  private readonly sheetSprite = new Sprite();   // reused for win/land/idle clips
  private id = -1;

  constructor(private readonly pool: CellPool) {
    super();
    this.tileSprite.eventMode = 'none';
    this.sheetSprite.anchor.set(0.5);
    this.sheetSprite.visible = false;
    this.sheetSprite.eventMode = 'none';
    this.sheetSprite.position.set(SYMBOL_WIDTH / 2, SYMBOL_HEIGHT / 2);
    this.addChild(this.tileSprite, this.sheetSprite);
  }

  setSymbol(id: number): void {
    if (id === this.id) return;
    this.id = id;
    this.tileSprite.texture = this.pool.tile(id);   // the ENTIRE cost of a symbol change
  }

  /** Sheets are wired only on a SETTLED board — never during a roll. */
  playClip(frames: readonly Texture[], fps: number, loop: boolean): SheetClip {
    this.sheetSprite.visible = true;
    this.tileSprite.visible = false;
    return new SheetClip(this.sheetSprite, frames, fps, loop);
  }

  stopClip(): void { this.sheetSprite.visible = false; this.tileSprite.visible = true; }
}
```

---

## A runtime instrumentation plan

All of this is read-only and costs under 0.05 ms/frame. Drop it in as one module, gate it behind `?perf=1`.

```ts
// perf.ts — attach with installPerf(app) after PixiApp.init().
import { Application, Ticker, UPDATE_PRIORITY } from 'pixi.js';

interface Mark { t: number; label: string; }

export function installPerf(app: Application) {
  const N = 1800;                       // 30 s at 60 Hz
  const frameMs = new Float32Array(N);  // preallocated — the probe must not allocate
  const drawCalls = new Uint16Array(N);
  const heapMb = new Float32Array(N);
  const marks: Mark[] = [];
  let i = 0, last = performance.now();

  // 1. FRAME TIME. Measured at the LOWEST priority so it lands after the render.
  app.ticker.add(() => {
    const now = performance.now();
    frameMs[i % N] = now - last;
    last = now;
    // 2. DRAW CALLS. Pixi 8 exposes the batcher's per-frame draw count.
    const b = (app.renderer as unknown as { renderPipes?: { batch?: { _batcher?: { _batchIndex?: number } } } })
      .renderPipes?.batch?._batcher;
    drawCalls[i % N] = b?._batchIndex ?? 0;
    // 3. HEAP (Chrome only). A sawtooth here == GC; correlate its teeth with
    //    the frameMs spikes to prove or disprove the GC hypothesis.
    const mem = (performance as unknown as { memory?: { usedJSHeapSize: number } }).memory;
    heapMb[i % N] = mem ? mem.usedJSHeapSize / 1048576 : 0;
    i++;
  }, undefined, UPDATE_PRIORITY.UTILITY);

  // 4. CLOCK ORDER. Which rAF runs first, GSAP's or Pixi's? Log 60 frames once.
  //    If gsapSeq < pixiSeq the scene is fresh; if not, every GSAP pixel is
  //    one frame stale.
  let seq = 0, gsapSeq = -1, pixiSeq = -1, order = 0;
  gsap.ticker.add(() => { if (order < 60) { gsapSeq = seq++; } });
  app.ticker.add(() => {
    if (order < 60) { pixiSeq = seq++; order++;
      if (order === 60) console.log('[perf] clock order — gsap:', gsapSeq, 'pixi:', pixiSeq,
        gsapSeq < pixiSeq ? '(OK: mutate→render)' : '(BAD: render→mutate, 1 frame stale)'); }
  }, undefined, UPDATE_PRIORITY.HIGH);

  // 5. TEXTURE UPLOADS. Patch the GL context once and count texImage2D /
  //    texSubImage2D / generateMipmap. An upload during a spin is a bug.
  const gl = (app.renderer as unknown as { gl?: WebGL2RenderingContext }).gl;
  let uploads = 0, mips = 0;
  if (gl) {
    const tex2d = gl.texImage2D.bind(gl);
    (gl as WebGL2RenderingContext).texImage2D = ((...a: never[]) => { uploads++; return (tex2d as never as (...x: never[]) => unknown)(...a); }) as never;
    const genMip = gl.generateMipmap.bind(gl);
    gl.generateMipmap = ((t: number) => { mips++; return genMip(t); }) as never;
  }

  // 6. PHASE MARKERS. Call perf.mark('spin:start') etc. from Reel.startSpin,
  //    Reel.stopOn's startDecel, the timeline onComplete, and startWinSheet.
  const mark = (label: string) => { marks.push({ t: performance.now(), label }); };

  // 7. REPORT. p50/p95/p99 + every frame over 20ms with the nearest marker.
  const report = () => {
    const n = Math.min(i, N);
    const sorted = Array.from(frameMs.subarray(0, n)).sort((a, b) => a - b);
    const q = (p: number) => sorted[Math.floor(p * (n - 1))].toFixed(2);
    console.table({
      'p50 ms': q(0.50), 'p95 ms': q(0.95), 'p99 ms': q(0.99), 'max ms': q(1),
      'frames > 20ms': sorted.filter(v => v > 20).length,
      'frames > 33ms': sorted.filter(v => v > 33).length,
      'draw calls p95': Array.from(drawCalls.subarray(0, n)).sort((a, b) => a - b)[Math.floor(0.95 * (n - 1))],
      'heap Δ MB': (Math.max(...heapMb.subarray(0, n)) - Math.min(...heapMb.subarray(0, n))).toFixed(1),
      'texture uploads': uploads, 'mipmap builds': mips,
    });
    console.log('[perf] markers', marks);
  };

  (window as unknown as Record<string, unknown>).perf = { mark, report, frameMs, drawCalls, heapMb, marks };
  return { mark, report };
}
```

**How to run it, and what a pass looks like.**

| test | procedure | pass criterion |
|---|---|---|
| Idle board | load, do nothing, 30 s, `perf.report()` | p99 ≤ 18 ms; **0** texture uploads after boot; heap Δ < 5 MB |
| Base spin ×20 | autospin 20 base spins | p99 ≤ 20 ms; **0** uploads; **0** mipmap builds; draw calls p95 stable within ±10 % of idle |
| Free spins entry | trigger FS, watch the transition | no frame > 33 ms; uploads = 0 (proves F6's warmup worked) |
| First win sheet | force a win on a sheet-carrying symbol, first time in the session | no frame > 20 ms — this is the direct test of F3 |
| Ante / bought spin | buy the feature | per-frame reel displacement < 0.4 cells (log `Math.abs(pos - prevPos)` from `updateFrame`) — this is the direct test of F1 |
| Brake continuity | log `pos` every frame across the hand-off; diff it | `|v_brake_open − v_roll| / v_roll < 0.15` — the direct test of F2 |
| 144 Hz | run the whole suite on a 144 Hz display | same p99 in *milliseconds*; spin duration identical to the 60 Hz run within 2 % |
| DPR sweep | Windows display scaling 100 % → 125 % → 150 % → 200 %, reload each | backing store dimensions are integer multiples of the composited device-pixel size at every setting (F8) |

Add one always-on assertion in dev, because it catches the whole F1 class automatically:
```ts
// Reel.updateFrame — dev only
if (import.meta.env.DEV) {
  const step = Math.abs(pos - this._lastPos);
  if (step > 0.5) console.warn(`[reel] ${step.toFixed(2)} cells in one frame — aliasing, not motion`);
  this._lastPos = pos;
}
```

---

## BUILD PARAMETERS (machine-readable json)

```json
{
  "schema": "slot-forge/render-pipeline-smoothness/1",
  "subject": "C:\\Users\\noski\\Downloads\\GENERATOR PREVIEW",
  "stack": {
    "pixi": "^8.6.6",
    "pixi_filters": "^6.1.5",
    "gsap": "^3.12.5",
    "react": "^19.0.0",
    "vite": "^5.4.11",
    "comparison_build": { "path": "C:\\Users\\noski\\Desktop\\SLOT 1", "pixi": "7.4.2" }
  },
  "renderer": {
    "resolution_current": "Math.max(2, Math.min(dpr, 2)) === 2 always",
    "resolution_target": "Math.min(devicePixelRatio, 2)",
    "autoDensity": true,
    "antialias_current": true,
    "antialias_target": false,
    "roundPixels": "unset (correct — keep unset)",
    "filter_default_resolution_current": "inherit",
    "filter_default_resolution_target": 1,
    "css_box_integral": false,
    "css_box_target": "floor to whole device pixels in PixiApp.resize()"
  },
  "clock": {
    "independent_raf_loops_current": 2,
    "independent_raf_loops_target": 1,
    "driver_target": "app.ticker at UPDATE_PRIORITY.HIGH calls gsap.ticker.tick()",
    "gsap_lagSmoothing_current": "default (500, 33); never explicitly set for the visible case",
    "gsap_lagSmoothing_target": 0,
    "ticker_maxElapsedMS_current": 100,
    "ticker_maxElapsedMS_target": 50,
    "setInterval_fallback_current": "studio/visibilityTicker.ts:17",
    "setInterval_fallback_target": "removed"
  },
  "reel_motion": {
    "speed_formula_current": "stripLength * 1.5 positions/sec",
    "speed_formula_target": "ROLL_CELLS_PER_SEC (constant), 8-11",
    "strip_lengths_vice": { "base": 42, "free_spins": 652, "ante": 2577 },
    "cells_per_frame_at_60hz_current": { "base": 1.05, "free_spins": 16.3, "ante": 64.4 },
    "cells_per_frame_target_max": 0.4,
    "cell_pitch_px": 116,
    "brake_ease": "power2.out (cubic)",
    "brake_duration_s": 0.82,
    "brake_open_velocity_ratio_current": { "base": "4.9-7.3x", "free_spins": "4.9-7.3x", "ante": "4.9-7.3x" },
    "brake_open_velocity_ratio_target": 1.0,
    "brake_distance_target": "D = v_roll * T / 3",
    "pre_roll": "constant speed, absorbs the modulo distance"
  },
  "spritesheets": {
    "loader_current": "PixiApp.sliceSheetHD — one canvas + one TextureSource + one mip chain PER FRAME",
    "loader_target": "one padded atlas source, sub-rectangle Textures, pad >= 8px edge bleed",
    "playback_driver": "GSAP tween on a proxy (time-based — correct)",
    "frame_index_current": "Math.round(f), f in [0, N-1] over N/fps  → half-width end buckets, rate = fps*(N-1)/N",
    "frame_index_target": "Math.floor(f), f in [0, N] over N/fps",
    "animatedsprite_speed_current": 0.25,
    "animatedsprite_speed_target": "clipFps / 60",
    "authoring_fps_recommended": [20, 30],
    "authoring_fps_avoid": [15, 25, 45]
  },
  "warmup": {
    "renderer_prepare_calls_found": 0,
    "shader_warmup_found": false,
    "texture_warmup_found": false,
    "required": ["all symbol tile textures", "all sheet atlas sources", "all background frame sources", "all multiplier art values", "BlurFilter", "OutlineFilter"],
    "lazy_loads_during_gameplay": [
      "PixiApp.ts:641 (inside onResize)",
      "config/multiArt.ts:60-79 (on demand, does source.update())",
      "ReelSet.ts:2648", "ReelSet.ts:4326", "ReelSet.ts:5440",
      "PixiApp.ts:4118-4119", "PixiApp.ts:4376"
    ]
  },
  "filters": {
    "runtime_toggles_per_spin": 2,
    "filterArea_set_anywhere": false,
    "spin_blur": { "strength": 9, "quality": 2, "resolution_effective": 2, "resolution_target": 1 },
    "reel_backdrop_blur": { "strength": 18, "quality": 3, "site": "PixiApp.ts:546" },
    "frosted_bg_blur": { "strength": 16, "quality": 3, "site": "PixiApp.ts:2399" },
    "outline_per_winning_cell": "AnimatedSymbol.ts:866-869"
  },
  "display_list": {
    "cells_rebuilt_per_integer_step": 35,
    "integer_steps_per_second_base": 63,
    "per_step_work": ["Graphics.clear + ~15 path ops", "Sprite destroy/create (mat)", "AnimatedSprite destroy/create (atlas symbols)", "idle-sheet Sprite+mask+tween create/destroy", "zIndex write -> sortDirty"],
    "target_per_step_work": ["one texture assignment per cell"],
    "sortableChildren_sites": ["AnimatedSymbol.ts:498", "ReelSet.ts:3942"],
    "mask_sites": ["AnimatedSymbol.ts:664", "AnimatedSymbol.ts:751", "ReelSet.ts:392", "ReelSet.ts:1813", "ReelSet.ts:3145", "ReelSet.ts:4385", "PixiApp.ts:530", "effects/StickyWildShine.ts:185", "effects/tease/universalAnticipation.ts:147"]
  },
  "assets": {
    "theme_dir_mb": 39,
    "largest_sources": [
      { "file": "fsbg_sheet.webp", "mb": 4.97, "px": "6400x6592", "vram_rgba_mb": 169 },
      { "file": "bg_sheet2.webp", "mb": 4.60, "px": "6400x6592", "vram_rgba_mb": 169 },
      { "file": "frame_win_flash_1.webp", "mb": 1.63, "px": "2064x3468" },
      { "file": "koffer_win.webp", "mb": 0.90, "px": "1792x1792" },
      { "file": "scatteridle.webp", "mb": 0.91 }
    ]
  },
  "resize": {
    "observers_on_the_same_element": 3,
    "sites": ["PixiApp.ts:330 resizeTo (Pixi internal RO)", "GameCanvas.tsx:76", "GameCanvas.tsx:134 (React setState in RO callback)"],
    "onResize_side_effects": ["setDeadSymbolId", "expandStyle mutation", "Assets.load at PixiApp.ts:641"],
    "target": "one rAF-coalesced observer; geometry only"
  },
  "acceptance": {
    "p99_frame_ms_idle": 18,
    "p99_frame_ms_spinning": 20,
    "frames_over_33ms_per_100_spins": 0,
    "texture_uploads_after_boot": 0,
    "mipmap_builds_after_boot": 0,
    "max_cells_per_frame": 0.4,
    "brake_velocity_step_ratio": 0.15,
    "spin_duration_delta_60hz_vs_144hz_pct": 2
  },
  "fix_order": [
    "F1 reel speed decoupled from strip length",
    "F3 one atlas source per sheet + F6 warmup",
    "F4 baked symbol tiles / pooled cells",
    "F2 C1-continuous brake",
    "F7 single clock",
    "F8 resolution and antialias",
    "F5 filterArea + resolution 1 + shader warmup",
    "F11 frame bucket off-by-one",
    "F12 animationSpeed from atlas fps",
    "F9 zIndex/sortableChildren",
    "F10 background second draw",
    "F13 one resize observer"
  ]
}
```

---

## GAPS

1. **Sheet geometry is caller-supplied.** `setSymbolWinSheet(symbolId, url, cols, rows, count, fps)` (`PixiApp.ts:1801`) receives `cols`/`rows`/`count`/`fps` from the theme-wiring layer, which was not in the read set. Exact frame counts and per-frame pixel dimensions — and therefore the exact VRAM and upload cost of F3 — are unknown. `config/viceAssets.ts` and `config/viceVisualDefaults.ts` are the likely homes.
2. **No runtime numbers.** No profiling was run (explicitly out of scope: the machine is in use). Every performance claim here is a cost *derivation* from the code, not a measurement. The instrumentation plan above exists to convert them into measurements.
3. **`devicePixelRatio` on the owner's machine is unknown**, and F8's severity swings from zero to severe on that one value.
4. **rAF registration order is unknown** and cannot be derived from source (F7, point 2 of "cannot tell").
5. **`ReelSet.ts` was sampled, not read whole** (291 KB). The spin orchestration (`startSpin:581`, `stopOnStops:1979`), the sticky/tumble paths and `elevateScatterCells:3941` were read; the cluster/tumble constructs (`playFruitDropOut:3959`, `playFruitDropIn:3989`, the sushi paths) and the win-presentation section were only skimmed. Additional per-frame `Graphics.clear()`-and-redraw `onUpdate`s almost certainly exist there — `ReelSet.ts:1910`, `ReelSet.ts:4420`, `PixiApp.ts:2112/2145/4895/6265` are the visible ones, and each rebuilds a `GraphicsContext` every frame for the duration of its tween.
6. **`PixiApp.ts` was sampled, not read whole** (334 KB). The free-spins transition, the bonus-buy path and the intro sequence were not examined; the same lazy-`Assets.load` pattern found at `:641`, `:4118`, `:4376` is likely present there too, at moments where a hitch is most visible.
7. **The comparison build's reel scroller was not located.** `SLOT 1/src/grid.js` holds the symbol/cell rendering (canvas-2D-generated textures at `:12-65`, `:680`), but the reel scroll integration itself lives elsewhere in that build (`core.js` or `engine.js`, neither read). Only its renderer configuration (`main.js:68-84`) was compared — and that comparison is the basis for F8.
8. **Audio was out of scope.** `howler ^2.2.4` is in the dependency list; a Web Audio decode on the main thread at spin-start would present identically to a render hitch. Worth ruling out during instrumentation.
