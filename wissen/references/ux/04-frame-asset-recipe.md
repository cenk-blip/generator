# Frame asset recipe — the procedure that works

Worked out over ~10 generations for Fruit Stacks. The frame that shipped came from **one** good
generation plus three lines of ffmpeg. Follow this and skip the nine failures.

**Core principle: generate the look, compute the geometry.** Image models render material, style and
composition well and cannot follow proportion instructions at all. Do not fight that.

---

## 0. Get the target ratio from the build, never from the grid dimensions

**A 5×5 grid does not mean a 1:1 opening.** Vice Heat is 5×5 and its grid measures **1.0897**,
because the cells are not square. Assuming 1:1 cost a full re-run of every frame. `[MEASURED]`

Ask for, or measure, the actual grid rectangle before generating anything, and state it as
width × height in pixels (Vice Heat: 3270 × 3001). The number of reels and rows tells you nothing
about the aspect ratio.

Known targets:

| Game | Grid | Opening ratio |
|---|---|---|
| Fruit Stacks | 6×5 | **1.31** |
| Vice Heat | 5×5 | **1.0897** |

## 1. The generation

Model `nano_banana_pro`, `resolution: "4k"`, `aspect_ratio: "5:4"`, `count: 1`.

Reference: **the game's own symbol sheet** as `medias[{role:"image"}]`, with the prompt opening
`Use the reference image only for ART STYLE — bold outline weight, glossy specular highlights,
saturated colour, shading method. Ignore its layout.`

That sentence matters. Without "ignore its layout" the model copies geometry from the reference.

### The prompt that produced the shipped frame

```
Use the reference image only for ART STYLE — bold outline weight, glossy specular
highlights, saturated colour, shading method. Ignore its layout and proportions entirely.

Draw a rectangular wooden border made of weathered honey and turquoise painted crate
slats with knotted rope along the outer edge and small brass nail heads.

PROPORTIONS — this is the whole point of the image:
- The wooden strip is EXTREMELY THIN, about one fortieth of the image width.
- The green opening inside it is ENORMOUS and fills almost the entire picture.
- Imagine a green screen with a pencil-thin wooden edging around the very outside.
  The green must dominate overwhelmingly.
- The strip is equally thin on all four sides.
- The green opening is 1.31 times as wide as it is tall.

SMALL corner decorations sitting on the strip: a little cluster of cherries top left,
a halved orange top right, a slim grape vine down the right side, a small leafy sprig
bottom left. Each is only a little larger than the strip is thick.

LIGHTING: warm sun from the upper left, top edge bright, bottom edge deep amber shadow.

Everything except the thin border and its small decorations is plain solid flat pure
green hex 00FF00, empty, nothing drawn on it. Keep red, pink and purple fruit clear of
the green edges.

Crisp clean edges, high detail, no text. Do not draw a thick chunky picture frame.
```

**The proportion paragraph will be ignored.** Leave it in anyway — it costs nothing and the
"extremely thin" framing does seem to keep the design restrained even though the number does not
land. Everything else in the prompt lands reliably.

## 2. What the model will get wrong, every time

| | Asked | Delivered |
|---|---|---|
| Border thickness | 1/40 of image width (2.5 %) | **16.4 % of opening width** |
| Opening ratio | 1.31 | 1.365–1.47 |
| Outside area | pure green | **white** |
| Inside area | pure flat green | greenish with a muddy patch in the middle |

`[MEASURED]` across seven attempts. The 16.4 % figure did not move by more than 0.1 pp regardless of
wording, noun choice, area framing, or whether a reference image was attached.

**Do not try to fix any of these with a prompt.** One failed attempt cost a border of 907 px instead
of 570 and pushed the ratio from 1.365 to 1.473 — asking for "thicker on the sides" made everything
thicker.

## 3. Post-processing — three deterministic steps

### 3.1 Flatten the key colour, both sides

Flood fill from the centre and from all four corners. **Never a colour rule** — a rule like "replace
all green" destroys the leaves and vine that are part of the frame. Flood fill stops at the wood, so
attached foliage is never reached.

Match predicates that worked:

```
interior : g > 90  && g > r + 35 && g > b + 35     // catches the muddy centre
exterior : r > 195 && g > 195   && b > 195         // the white the model leaves outside
```

Both filled to `#00FF00`. Implementation: `LockBits` + scanline stack fill via `Add-Type`. Runs in
1.5 s on 17 M pixels; `GetPixel` per pixel would take minutes.

Result on the shipped frame: 8.78 M interior + 3.73 M exterior pixels flattened, 4.39 M frame pixels
untouched.

### 3.2 First, remove the ornament class you cannot contain

**Try this before any post-processing.** If one kind of ornament keeps invading the opening, the
cheapest fix is not a better prompt or a smarter cut — it is dropping that ornament from the design.

On Fruit Stacks the invader was always **leaves**. Broad ivy leaves are 200–500 px across, so any
overhang covers a meaningful part of an outer reel. The vine stems and curling tendrils are 15–25 px
and overhang harmlessly — at that width a tendril crossing the opening reads as a nice detail, not
as an obstruction. The owner's call, and it was the right one: *"mach doch lieber alle blätter weg
und lass die ranken, dann ist nicht wild."*

```
DECORATION — there are NO LEAVES anywhere, not a single one. The wood is decorated
only with slim leafless vine stems and delicate curling tendrils: thin green lines
that wind along the planks, loop around the rope and coil into small spirals. Thin,
elegant and sparse, like fine wire. Deep green with a lighter green highlight along
each stem and a dark green outline. They stay close to the wood.
```

Result: opening 97.3 % clear, and the remaining 2.7 % is thin tendril that belongs there. Generated,
not cut. `[MEASURED]`

**The trap this opens.** Removing the leaves while a reference frame is attached made the model
reinterpret the whole object as a **wooden sign board** and fill the entire middle with planks. The
decoration was carrying the "this is a frame" signal; take it away and the prior collapses to the
nearest neighbour. Fix by declaring the opening as a physical hole, in its own paragraph, before the
decoration paragraph:

```
THE MIDDLE IS A HOLE. You look straight through the frame. The middle is one single
large empty rectangle of plain solid flat magenta hex F60BF3 — no planks, no boards,
no wood, no texture, nothing drawn on it at all. The wood forms only a narrow band
around the outside of the picture, exactly as narrow as in the reference image.
Do not fill the middle with planks.
```

That combination — hole-first, then leafless decoration — landed on the first attempt.

**Generalise it:** when an instruction fails four times, stop rewording and ask which design element
is generating the conflict. Removing it is usually free, because the element you cannot control is
rarely the one carrying the theme.

### 3.2b Cut the ornaments that hang into the opening

The model will drape foliage across the opening no matter how the prompt is worded. Four separate
attempts — "not so deep", "confined to the rails", "leaves point outward", and finally an
explicit *every leaf sits on the wood, only leafless tendrils may cross* — each reduced the
intrusion and none eliminated it. `[MEASURED]` On the last attempt the opening width still varied
between 3161 and 3496 px depending on the row, i.e. up to ~300 px of leaf hanging over the outer
reels.

If §3.2 is not available — the theme genuinely needs the wide ornament — cut it deterministically
instead. **Thickness is the discriminator**: leaves are 200–500 px wide,
tendrils 15–25 px. So "remove leaves, keep tendrils" becomes a morphological rule.

1. `key` = exact key colour. `green` = `g > r+8 && g > b+12`. `woodRaw` = `r > g+6` (brown, rope,
   gold) `|| (b > 150 && b > g-10 && r < g+40)` (turquoise planks, white speculars).
2. `woodBarrier` = `woodRaw` **and thick** — ≥ 60 % of a 31×31 box is `woodRaw`. Compute with an
   integral image, not a per-pixel disc scan.
3. `R` = bounding box of the key region flood-filled from the image centre. This is the opening
   rectangle; the rails lie outside it by construction.
4. `O` = flood from the centre, clipped to `R`, blocked only by `woodBarrier`. `O` is the opening
   plus everything hanging into it.
5. `thickGreen` = `green` and ≥ 72 % of a 41×41 box is `green`.
6. For each connected component of `O ∧ ¬key`: drop it if it contains a `thickGreen` pixel, keep it
   otherwise. Leaves go, tendrils stay.
7. Sweep up enclosed leftovers — components inside `R` that never touch `R`'s border (white
   speculars orphaned inside a removed leaf).

Result on Fruit Stacks: 10 leaf groups / 719 788 px removed, 134 tendril fragments kept, 5 orphans
swept. The opening became a perfect rectangle. `[MEASURED]`

**Two traps, both of which produced a silent zero-components result:**

- Defining wood as "not green" makes the anti-aliased ring around every leaf — a green→key blend —
  count as wood, walling each leaf off so the flood never reaches it.
- Even an explicit wood *colour* rule does this, because the ring blended toward magenta reads as
  reddish (`137,107,83`) and satisfies `r > g+6`. **Only the thickness test fixes it.** A 1–3 px
  ring is never thick; a rail always is.

If a cut ever returns 0 components, count `¬key` pixels inside `R` first. Non-zero there means the
barrier is walling things off, not that the opening is clean.

### 3.2c Set border thickness and ratio in one step — the 9-slice

**Use this instead of §3.3 whenever the border is too thick, which is always.** Measured border
widths: 16.4 % on the 5:4 Fruit Stacks frames, **22–26 % on the 1:1 Vice Heat frames**. The 1:1
aspect makes the prior worse, not better. `[MEASURED]`

Prompting cannot fix it and cropping destroys ornaments. The 9-slice fixes thickness *and* ratio at
once, with zero distortion:

1. Measure the opening and the outer edge (median edges, §3.5).
2. Scale the **whole image uniformly** until the rail reaches the target thickness. Uniform means
   round stays round and corners stay square — this is the step that makes the border thin.
3. Grow the opening back to the target size by **repeating only uniform rail sections** along their
   own length. A column counts as uniform when it is near-identical to its neighbour in *both* the
   top and bottom rails; a row likewise in both side rails. Threshold: mean channel difference
   below 2.0. Distribute the missing length evenly across all uniform positions so ornament spacing
   stays regular.
4. Re-measure.

Ornaments, screws, meters, brackets and corner pieces come through untouched, because they are
never uniform and so are never repeated.

Implementation: `tools/FrameSlice9.cs`.

```powershell
Add-Type -Path "<skill>\tools\FrameSlice9.cs" -ReferencedAssemblies System.Drawing
[FrameSlice9]::Go("in.png", "out.png", 3270, 3001, 190)   # Breite, Hoehe, Randstaerke in px
```

Vice Heat, all seven frames: opening exactly 3270 × 3001 = 1.0896 (0.006 % off), border 190 px
= 5.8 %, from sources that arrived at 22–26 %. `[MEASURED]`

**The one limitation:** a rail with ornament along its entire length has few uniform positions and
the stretch concentrates in the gaps. On the Vice Heat gold frame the top rail carried an engraved
relief across its whole width, leaving 12 uniform columns; the middle of that rail came out
flatter than the source. Fix it in the prompt — put continuous relief only at the rail *ends* and
leave the middle plain — rather than in post.

### 3.3 Correct the opening ratio by splicing, not scaling

Scaling the whole image distorts the ornaments — a 4 % vertical stretch makes a round orange
visibly oval.

First choice: find a horizontal band where **both** side rails are plain wood, and stretch only
that band. Scan every 5 % of height and record where the inner edge sits.

```bash
ffmpeg -i frame_clean.png -filter_complex \
"[0:v]crop=W:Y1:0:0[t];\
 [0:v]crop=W:MID:0:Y1,scale=W:NEWMID:flags=lanczos[m];\
 [0:v]crop=W:BOT:0:Y2[b];\
 [t][m][b]vstack=inputs=3[o]" -map "[o]" out.png
```

First shipped frame: image 4608×3712, opening 3468×2540 (1.365), needed +107 px. Band 1856→2153
(297 px) stretched to 404 px → opening 3468×2647 = **1.3102**, every ornament pixel-identical.

**When no clean band exists** — a frame with foliage running the full length of both rails has
none; on the v10 frame the longest green-free run was under 50 px in both axes — use the
**opening-band stretch** instead. Cut at the opening's own top and bottom edge and scale only the
middle:

- top band `y 0 .. mny` unchanged (top rail pixel-perfect)
- middle band `y mny .. mxy+1` scaled to the target height
- bottom band `y mxy+1 .. H` unchanged (bottom rail pixel-perfect)

The distortion lands only on the side rails, and only at the ratio delta — 4 % on v10. Leaves, wood
grain and rope survive 4 % invisibly; the risk is round elements, and the side rails carry only
nail heads. Never do this on a whole image that contains round ornaments.

v10: 4608×3712, opening 3481×2554 (1.363). Middle band 2555 → 2658 rows. Result 4608×3815, opening
3481×2657 = **1.3101**, 0.01 % off. `[MEASURED]`

### 3.4 Re-snap the key colour after any resample

`lanczos` softens the opening edge, so the flood fill creeps into the fringe and the measured
opening comes out 24 px too wide with a rectangularity of 98.8 %. Snap every pixel within
±10/±10/±12 of the key back to the exact value before measuring.

### 3.5 Verify — flood fill and medians, never a single scan line

**This is the step that has gone wrong most often.** A single-row or single-column scan calibrates
on whichever row happens to be least obstructed and reports a ratio that is 4 % off. It shipped a
wrong frame once.

```csharp
// Flood fill from the image centre; the bounding box of the interior key region is the opening.
Stack<int> s = new Stack<int>(); s.Push((H/2)*W + (W/2));
while (s.Count > 0) { ... if (!(r==KR && g==KG && b==KB)) continue;
  update mnx,mxx,mny,mxy; push 4 neighbours; }
```

Then cross-check with **median edges**: for 2000 rows around the centre record the first non-key
pixel scanning left and right from the centre; same for columns; take the medians. Report the
median rect as the answer and the p90/p10 rect as the safe inner rect.

- Bbox and median agreeing → the opening is clean.
- Bbox wider than median → a few leak points in a soft edge, trust the median.
- Also report **rectangularity** = key pixels ÷ bbox area. Below ~99.5 % means something still
  hangs into the opening.

v10 final: median 3481×2657 = 1.3101 (0.01 % off), p90 3478×2637 = 1.3189. The p90/median gap comes
from the top rail's inner edge wandering ~19 px, which is the drawn wood, not an error.

## 4. Key colour choice

Pick the hue furthest from every important subject colour, per theme, never globally.

| Frame palette | Key colour |
|---|---|
| Warm — fruit, fire, wood, skin | green `#00FF00` |
| Green-dominant — foliage, vines, jungle | **dark blue `#0A1482`** |
| Mixed | furthest hue from every subject |

Magenta `#F60BF3` is a poor default: it sits beside red, pink and purple, and it ate the cherry
ornaments on the first Fruit Stacks frame. It is also worse than dark blue for foliage frames
because its anti-aliased ring reads as *warm*, which collides with wood and rope in every
colour-based mask (see §3.2).

Generate on magenta if the model handles it best, then flood-fill to the real key as step one.

See `03-ai-asset-generation-findings.md` §1.

## BUILD PARAMETERS

```json
{
  "model": "nano_banana_pro",
  "resolution": "4k",
  "aspectRatio": "5:4",
  "count": 1,
  "styleReference": "the game's own symbol sheet, with 'ignore its layout' stated",
  "keyColour": { "warmPalette": "#00FF00", "greenPalette": "#F60BF3" },
  "expectedDefects": {
    "borderThicknessPctOfOpening": 16.4,
    "openingRatioDelivered": [1.365, 1.47],
    "outsideArea": "white, not the key colour",
    "insideArea": "non-uniform, muddy patch in the centre"
  },
  "postProcess": ["flattenKey", "despill", "cutIntrudingFoliage", "spliceForRatio", "snapKey", "verify"],
  "floodFillMatch": {
    "interior": "g>90 && g>r+35 && g>b+35",
    "exterior": "r>195 && g>195 && b>195"
  },
  "foliageCut": {
    "green": "g>r+8 && g>b+12",
    "woodRaw": "r>g+6 || (b>150 && b>g-10 && r<g+40)",
    "woodBarrier": "woodRaw && >=60% of a 31x31 box is woodRaw",
    "thickGreen": "green && >=72% of a 41x41 box is green",
    "rule": "drop each component of (openingRegion AND NOT key) that contains a thickGreen pixel"
  },
  "verify": {
    "method": "floodFillBboxFromCentre + medianEdges",
    "forbidden": "single row or column scan",
    "rectangularityFloor": 0.995
  },
  "shipped": {
    "v1": { "image": [4608, 3819], "opening": [3468, 2647], "ratio": 1.3102 },
    "v10": { "image": [4608, 3815], "opening": [3481, 2657], "ratio": 1.3101,
             "key": "#0A1482", "spliceMethod": "openingBandStretch", "distortionPct": 4.0 },
    "gridTargetRatio": 1.31
  }
}
```

## GAPS

- Whether another model can hit a thin border is untested. Recraft and GPT Image are worth one
  attempt each before treating 16.4 % as universal.
- The foliage cut leaves a straight edge where a leaf crossed the opening line. It reads as the
  frame occluding the leaf and looked right on v10, but it has not been checked on a frame whose
  ornaments cross at a shallow angle.
- The opening-band stretch is unproven above ~5 %. Beyond that the side-rail distortion should
  start to show.
- Both splice routes still assume the ratio delta is small. A frame delivered at 1.47 would need
  ~12 %, which neither method absorbs cleanly.
