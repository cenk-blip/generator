# Background layer asset spec — how to build a scene that reads as depth

Companion to `09-scene-composition-and-depth.md`, which diagnosed the missing layers. This document
specifies the assets that fill them, and the generation prompts that produce them.

Written against the owner's established Higgsfield pipeline
(`GENERATOR PREVIEW/design/fruit-stacks/HIGGSFIELD_PROMPTS.md`) and its hard rules:

1. Never `casino` / `slot` / `game` / `asset` in a prompt
2. Design only — no dimensions, no framing percentages, no render or engine words
3. One locked style line, repeated verbatim in every prompt, for consistency
4. Anything that needs transparency is generated on magenta `#F60BF3` for chroma keying, and
   nothing may touch the magenta edge

---

## 0. One amendment to the locked style line

The current line is:

```
hand-drawn illustration, bold clean outlines, smooth cel shading, rich saturated colors,
soft painterly highlights
```

`08-symbol-art-direction.md` measured that our symbol contours reach the absolute black floor
(Y=16) while Pragmatic never goes below Y≈38. `bold clean outlines` is not the problem — Winna
Trillion is outlined too and it ships. The problem is that the model defaults to **neutral black**.

**Amended line — use this everywhere from now on:**

```
hand-drawn illustration, bold clean outlines in a deep saturated tone of the object's own color
never pure black, smooth cel shading, rich saturated colors, soft painterly highlights
```

A cherry gets a deep crimson edge, a lemon a dark amber edge. Same boldness, no dead black.

---

## 1. The layer stack

Nine layers, back to front. Depth comes from three things applied consistently: **atmospheric
perspective** (things further away are lighter, bluer, less saturated, less contrasty),
**sharpness falloff**, and **occlusion** (near things overlap far things).

| # | Layer | Transparency | Scale mode | Atmospheric treatment |
|---|---|---|---|---|
| 1 | Sky / far background | opaque, full bleed | COVER | lowest contrast and saturation, lightest values |
| 2 | Mid-ground scenery | magenta key | COVER, anchored bottom | ~60% saturation of foreground, shifted toward the sky hue, softly blurred |
| 3 | Foreground prop — left | magenta key | anchored bottom-left, **clipped by the canvas edge** | full saturation, sharp, darkest values |
| 4 | Foreground prop — right | magenta key | anchored bottom-right, **clipped by the canvas edge** | full saturation, sharp, darkest values |
| 5 | Board backdrop | opaque | fits the frame window | own gradient + inner shadow + vignette — renderer, no art |
| 6 | Reel separators | — | per reel | renderer, no art |
| 7 | Frame | magenta key, magenta inner window | fits the board | lit from above |
| 8 | Frame ornaments (3–4 pieces) | magenta key | anchored to frame edges, **overlapping in and out** | full saturation, sharp |
| 9 | HUD chrome | magenta key | bottom band | own material |

**The two rules that actually create the effect:**

> Foreground props **must be cut off by the canvas edge**. The cropping is what implies a world
> continuing past the frame. A prop that fits entirely inside the canvas reads as a sticker.

> Frame ornaments **must break the frame's silhouette** — some overlapping inward over the board,
> some outward over the background. A closed rounded rectangle reads as a CSS box because that is
> the shape a CSS box makes.

---

## 2. Generation prompts — Fruit Stacks

All follow the amended style line. Layer 1 needs no magenta (it is full-bleed opaque). Layers 2, 3,
4, 8 are keyed, so they carry the magenta clause.

### Layer 1 — sky / far background

```
hand-drawn illustration of a warm dusk sky over a distant orchard horizon, soft violet and rose
light with pale golden clouds low on the horizon, hazy and calm, very low contrast, the centre of
the scene stays quiet and uncluttered, bold clean outlines in a deep saturated tone of the object's
own color never pure black, smooth cel shading, rich saturated colors, soft painterly highlights
```

Note `the centre of the scene stays quiet` — the board covers the middle, and detail there is wasted
and competes.

### Layer 2 — mid-ground scenery

```
hand-drawn illustration of a row of distant orchard trees heavy with glowing citrus, rolling hills
behind them, seen from far away so the colors are pale and cool and the shapes are simple, soft
haze between the trees, the upper area is plain solid magenta hex F60BF3, bold clean outlines in a
deep saturated tone of the object's own color never pure black, smooth cel shading, rich saturated
colors, soft painterly highlights
```

`seen from far away so the colors are pale and cool` is doing the atmospheric-perspective work.

### Layer 3 — foreground prop, left

```
hand-drawn illustration of a tall wooden crate stacked with oranges and lemons, a few fruits
spilling onto the ground beside it, seen up close so it is large and detailed, warm evening light
from the upper right, everything around it is plain solid magenta hex F60BF3, bold clean outlines
in a deep saturated tone of the object's own color never pure black, smooth cel shading, rich
saturated colors, soft painterly highlights
```

### Layer 4 — foreground prop, right

```
hand-drawn illustration of a leaning fruit basket overflowing with cherries and grapes with big
green leaves arching over it, seen up close so it is large and detailed, warm evening light from
the upper left, everything around it is plain solid magenta hex F60BF3, bold clean outlines in a
deep saturated tone of the object's own color never pure black, smooth cel shading, rich saturated
colors, soft painterly highlights
```

Note the light direction is mirrored between left and right props so both are lit *toward* the
centre. That single detail makes a set of props read as one scene.

### Layer 8 — frame ornaments, four pieces

```
hand-drawn illustration of a small cluster of cherries and two green leaves on a short curling
vine, arranged so it could hang over the corner of something, everything around it is plain solid
magenta hex F60BF3, bold clean outlines in a deep saturated tone of the object's own color never
pure black, smooth cel shading, rich saturated colors, soft painterly highlights
```

```
hand-drawn illustration of a single large orange slice with two leaves tucked behind it,
everything around it is plain solid magenta hex F60BF3, bold clean outlines in a deep saturated
tone of the object's own color never pure black, smooth cel shading, rich saturated colors, soft
painterly highlights
```

```
hand-drawn illustration of a curling grape vine with a few purple grapes and broad leaves trailing
along it, long and thin, everything around it is plain solid magenta hex F60BF3, bold clean
outlines in a deep saturated tone of the object's own color never pure black, smooth cel shading,
rich saturated colors, soft painterly highlights
```

```
hand-drawn illustration of a pair of green leaves with a small yellow blossom between them,
everything around it is plain solid magenta hex F60BF3, bold clean outlines in a deep saturated
tone of the object's own color never pure black, smooth cel shading, rich saturated colors, soft
painterly highlights
```

---

## 3. Renderer work — no art needed

These three ship without touching a generator and produce the largest share of the gain.

**Symbol drop shadow.** Soft, offset down and right, on every symbol. Parameters unmeasured — see
gaps — start at offset ≈ 4% of cell size, blur ≈ 6% of cell, opacity ≈ 0.35, then tune against a
Pragmatic frame.

**Board inner shadow and vignette.** A dark inner shadow along the top and left inside edges of the
frame window, plus a subtle radial darkening toward the corners.

**Reel separators.** Vertical bands at 2–4% of cell width between reels, softly edged, slightly
lighter or darker than the board.

---

## 4. Compositing checklist

- [ ] Every keyed layer despilled — no magenta fringe on any edge
- [ ] Nothing in a keyed layer touches the magenta boundary
- [ ] Mid-ground desaturated and lightened relative to foreground; foreground sharp and full-saturation
- [ ] Both foreground props clipped by the canvas edge
- [ ] Prop lighting directions point toward the centre
- [ ] At least two ornaments overlap the frame inward, at least one outward
- [ ] Frame silhouette is broken in at least three places
- [ ] Board backdrop has its own gradient, inner shadow and vignette
- [ ] Reel separators visible but not loud
- [ ] Every symbol casts a shadow
- [ ] No symbol contour reaches Y=16 — verify with `signalstats`

## GAPS

- Drop-shadow offset, blur and opacity are `[ESTIMATE]`. Measure from a Pragmatic frame at known
  cell size and replace.
- Vignette strength and inner-shadow depth unmeasured.
- Reel separator contrast unmeasured — Gates shows them clearly and should be the source.
- The layer count of nine comes from two reference titles. Whether it is a house standard across
  Pragmatic is unverified.
- These prompts are untested. Expect two or three attempts per layer, and expect the mid-ground to
  be the hardest — models resist "make it pale and low contrast" and tend to return a hero image.
