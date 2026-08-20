# Scene composition and depth — the layer inventory

Diagnosis of the second half of the owner's complaint, after the symbol art was addressed in
`08-symbol-art-direction.md`: *"das ist es, aber irgendwas stört noch, kein Plan."*

**The answer: the scene has three layers where a commercial slot has eight or nine.** Everything
sits on one plane. That is what the eye reads as cheap, and it is why it cannot be named — no
single element is wrong, the *stack* is missing.

Source: a screenshot of our running Fruit Stacks build, compared against
`sugar-rush-1000_aufnahme_basegame.mov` @ 60 s and `gates-of-olympus-1000_aufnahme_basegame.mov` @ 95 s.
Tags: `[OBSERVED]` read off frames.

---

## 1. The layer inventory

| # | Layer | Sugar Rush | Gates | **Ours** |
|---|---|---|---|---|
| 1 | Far background / sky | pastel sky with clouds | sky, clouds, sunset | **flat purple→pink gradient** |
| 2 | Mid-ground scenery | candy landscape, hills, lollipops | Olympus columns, temple | **absent** |
| 3 | Foreground props | gumball machine, candy jar, sweets, cut off by the edge | Zeus figure standing beside the reels, partly overlapping | **absent** |
| 4 | Board backdrop | soft blue→pink gradient with its own light direction | dark purple with texture and inner shading | **flat dark purple, no gradient, no inner shadow** |
| 5 | Reel column separators | visible vertical bands, one per reel | visible vertical dividers | **absent — one undifferentiated field** |
| 6 | Symbol drop shadows | soft, down-right, every symbol | present | **absent** |
| 7 | Frame with dimensional lighting | frosted-cake frame, sculpted, lit from above | heavy ornate gold, bevelled | **thin flat rope, no lighting** |
| 8 | Frame ornaments breaking the silhouette | sprinkles, stars and candy overlapping in and out of the rectangle | gold ornaments at corners and centre | **absent — a perfect rounded rectangle** |
| 9 | Styled HUD chrome | full candy-machine control bar, dimensional buttons | ornate bar, sculpted buttons | **plain white text, plain circular button, bare +/−** |

`[OBSERVED]`

**Ours has layers 1, 4, 6-without-shadow and 9-unstyled. Four of nine, and three of those are flat.**

---

## 2. The five specific tells, ranked by effect per hour of work

### 2.1 The background is an empty gradient with bokeh circles

A purple-to-pink gradient with a handful of soft out-of-focus circles is the default output of every
"make me a background" prompt, and readers recognise it instantly. It carries no theme, no depth and
no light direction.

Sugar Rush puts a whole candyland behind and beside the reels, with **props that are cut off by the
screen edge** — that cropping is what sells depth, because it implies a world continuing past the
frame.

**Fix:** one mid-ground band and two or three foreground props, at least one of which is clipped by
the canvas edge. Blur the mid-ground slightly and darken it; keep the foreground sharp. That alone
produces the parallax read even with no motion.

### 2.2 The board is a flat fill

Our board interior is one uniform dark purple. No gradient, no inner shadow where the frame meets
it, no texture, no vignette.

**Fix, cheapest first:** an inner shadow along the top and left inside edges of the frame, a subtle
radial vignette darkening the corners, and a very slight vertical gradient. All three are renderer
work, no art needed.

### 2.3 There is no reel structure

Six columns of symbols sit on one continuous field. Both references show the reels as distinct
vertical bands. Without them the board reads as a grid of stickers rather than as machinery.

**Fix:** vertical separator bands at ~2–4% of cell width, slightly lighter or darker than the board,
with soft edges. Renderer work.

### 2.4 The frame is a perfect rounded rectangle

The rope frame closes a clean rounded rectangle and nothing breaks its silhouette. That reads as a
CSS `border-radius` box, because it is the same shape a CSS box makes.

Both references break the rectangle deliberately — Sugar Rush's frosting drips inward and its
sprinkles and star sit outside the line; Gates hangs ornaments over the corners.

**Fix:** three or four ornaments that overlap the frame edge, some inward over the board, some
outward over the background. Asymmetric. This is the single strongest "hand-made versus generated"
signal in the whole image.

### 2.5 The HUD is unstyled

`CREDIT` / `BET` in plain white, a flat circular spin button, bare `+` and `−`, and `START AND WIN`
as unstyled italic text floating in the lower band.

**Fix:** the control bar needs its own surface — a panel with its own material, buttons with
dimension, and the marquee text sitting *on* something rather than in the void.

---

## 3. What is already good — do not touch

- **The logo.** It has dimension, a consistent light direction and a proper outline treatment. It is
  the most finished element in the frame and it is the standard the rest should meet.
- **The buy button** has a material and a bevel. It works.
- **Symbol readability at size.** The set is legible and distinguishable at cell scale, which many
  builds fail. The problem with the symbols is the black contour and the missing shadow
  (`08-symbol-art-direction.md`), not the drawing.
- **Colour and saturation.** Measured against Pragmatic, ours is in range. Do not desaturate.

---

## 4. Order of work

1. **Symbol drop shadows** — renderer, no art, largest single gain (also `08` item 2)
2. **Board inner shadow + vignette** — renderer, no art
3. **Reel column separators** — renderer, no art
4. **Lift the symbol contours off black** — art edit, `08` item 1
5. **Frame ornaments breaking the silhouette** — art, 3–4 pieces
6. **Mid-ground and foreground scenery** — art, the largest job
7. **HUD chrome** — art plus layout

Items 1–3 ship today without an artist and will already change the read.

## BUILD PARAMETERS

```json
{
  "sceneLayers": [
    "farBackground", "midGroundScenery", "foregroundProps", "boardBackdrop",
    "reelSeparators", "symbolDropShadows", "frame", "frameOrnaments", "hudChrome"
  ],
  "ourLayersPresent": ["farBackground", "boardBackdrop", "frame", "hudChrome"],
  "ourLayersMissing": ["midGroundScenery", "foregroundProps", "reelSeparators", "symbolDropShadows", "frameOrnaments"],
  "rules": {
    "foregroundPropsClippedByCanvasEdge": true,
    "frameSilhouetteMustBeBroken": true,
    "frameOrnamentCount": [3, 4],
    "reelSeparatorWidthPctOfCell": [2, 4],
    "boardInnerShadow": "top and left inside edges",
    "boardVignette": "subtle radial corner darkening",
    "backgroundGradientAlone": "insufficient — reads as generated"
  }
}
```

## GAPS

- Drop-shadow offset, blur radius and opacity are not yet measured from a reference frame at known
  scale. Same gap as `08`.
- Reel separator width and contrast are `[ESTIMATE]`; measure from Gates, where the dividers are
  clearly visible.
- Vignette strength unmeasured.
- Only two references were used for the layer inventory. Extending across the ten Pragmatic clone
  specs would confirm whether nine layers is the house standard or these two titles' choice.
- No mobile-portrait frame of our build has been compared; the composition problem may differ there.
