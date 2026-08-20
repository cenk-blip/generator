# AI asset generation — what actually works, learned the hard way

Findings from generating the Fruit Stacks background and frame. Roughly twenty generations, most of
them wrong. Each rule below cost real attempts, so treat them as settled rather than re-deriving them.

Tags: `[MEASURED]` verified with numbers · `[OBSERVED]` repeated across attempts.

---

## 1. The chroma key colour must match the palette, not the habit

`HIGGSFIELD_PROMPTS.md` fixes magenta `#F60BF3` for every asset. **That is wrong for warm themes.**

Magenta sits directly beside red, pink and purple on the wheel. On a fruit theme — cherries, grapes,
strawberries, hearts — the key eats the edges and the despill drains the saturation. It visibly
destroyed the cherry ornaments in the first composited frame. `[OBSERVED]`

| Theme palette | Key colour |
|---|---|
| Warm — fruit, fire, blood, skin, wood | **green `#00FF00`** |
| Green-dominant — jungle, forest, foliage frames | **dark blue `#0A1482`** |
| Mixed | pick the hue furthest from every important subject colour |

Decide per theme, never globally.

Magenta was the original house default and is the wrong one. Besides eating red and pink subjects,
its anti-aliased boundary blends *warm* — a leaf edge against magenta lands around `137,107,83`,
which is indistinguishable from wood in any colour-based mask, and it silently broke two separate
post-processing passes before the cause was found. Dark blue blends cold and stays clear of
foliage, wood, rope and gold alike. `[MEASURED]`

If a model produces its cleanest fill on magenta, generate on magenta and flood-fill to the real
key as the first post-processing step.

## 2. Image models cannot follow proportion instructions

The single most expensive finding. Asking for a thin border produced **16.4 % of opening width every
single time**, across seven attempts: `[MEASURED]`

| Attempt | Instruction | Result |
|---|---|---|
| 1 | "narrow, like a phone bezel" | 16.4 % |
| 2 | "one twentieth of image width" | 16.4 % |
| 3 | "one fortieth, ONE SINGLE PLANK thick" | 16.4 % |
| 4 | area rule: "green covers 90 % of the image" | 16.4 % |
| 5 | noun swapped to "rope garland" | 16.4 % |
| 6 | frame reference image removed | 16.5 % |

The number did not move by more than 0.1 pp. That is not prompt sensitivity — it is a **fixed
internal scale for the concept "frame"**. Adjectives, fractions, physical comparisons, area
percentages and noun substitution all failed.

**Consequences:**
- Do not spend attempts on proportions. One try, then measure and move on.
- For anything where exact geometry matters, generate the **pieces** (a plank, a corner, a vine)
  and assemble as a 9-slice. A model asked for a plank draws a plank; the frame prior never fires.
- A 9-slice also solves multi-resolution: one set fits every opening size.

## 2b. The same limit applies to "keep this out of that area"

Not just sizes — **spatial containment instructions fail the same way**. Four attempts to keep vines
off the reel opening: `[MEASURED]`

| Attempt | Instruction | Result |
|---|---|---|
| 1 | "vines must not hang deep into the grid" | leaves up to ~500 px inside |
| 2 | "keep all leafy vines confined to the wooden rails themselves" | ~300 px inside |
| 3 | + "leaves oriented outward and along the rails" | ~300 px inside |
| 4 | "EVERY LEAF sits on the wood; only leafless tendrils may cross" | ~250 px inside |

Each wording helped a little and none closed it. The model has a strong prior for *decorated frame*
that overrides negative-space instructions, exactly as it overrides proportion instructions.

**Rule: never spend more than one generation on containment.** After that, stop rewording — change
the design instead.

### What actually solved it: delete the uncontainable element

The invading element was the broad ivy leaf. Removing leaves from the design entirely and keeping
only slim leafless stems and curling tendrils solved it in one generation — tendrils are 15–25 px
wide, so their overhang is a detail rather than an obstruction. Opening came out 97.3 % clear,
generated, nothing cut. `[MEASURED]`

**The principle: the element you cannot control is rarely the one carrying the theme.** Four
attempts to contain the leaves, versus one to remove them. When an instruction fails repeatedly,
ask which design element is producing the conflict before asking for better words.

**The prior is load-bearing, though.** Deleting the leaves while a reference frame was attached made
the model reinterpret the object as a *wooden sign board* and fill the whole middle with planks. The
decoration had been carrying the "this is a frame" signal. Restore it by declaring the opening as a
physical hole — its own paragraph, before the decoration, naming what must not appear there
("no planks, no boards, no wood"). Expect this whenever you strip an object down.

If the theme truly needs the wide ornament, cut it in post — it is a morphological operation, not an
art problem. Recipe in `04-frame-asset-recipe.md` §3.2b.

Corollary worth remembering: **thickness is usually the discriminator you need.** "Leaf vs tendril",
"rail vs ornament", "structure vs anti-aliasing" are all separable by asking whether an N×N box
around a pixel is mostly the same class. Integral image, one pass, no per-pixel disc scan.

## 3. Reference images control style, not geometry

Tested directly by removing the frame reference and regenerating: border thickness moved from 16.4 %
to 16.5 %, opening ratio from 1.42 to 1.365. `[MEASURED]`

So a reference image is the right tool for **look** — outline weight, shading method, palette,
highlight treatment — and useless for **layout**. Feed references for style, state geometry in text,
and expect the text to be approximate.

## 4. Style transfer beats style description, decisively

Six attempts to describe the art style in words all missed: painterly storybook, dark graphic neon,
glossy 3D, animated-feature painting, coloring book, over-rendered. Each was a correction of the
previous overcorrection. `[OBSERVED]`

What worked immediately: **uploading the game's own symbol sheet as a reference image.**

The lesson generalises — the target style already exists in the project's own assets. Use them
instead of adjectives. Only reach for words when nothing in the style exists yet.

## 5. "Flat, no gradients" produces a coloring book

Writing `flat solid color fills, no gradients, no texture` to avoid painterliness produced exactly
what it describes: a children's colouring book. `[OBSERVED]`

Modern casual game art is **bold outline AND rich internal shading**. Both, not either.

```
bold dark outline AND rich smooth gradient shading inside, glossy volume,
strong white specular highlights, luminous mid tones, warm rim light on
every silhouette, absolutely not flat
```

## 6. Scene beats mood

Prompts built from adjectives — "bright, glossy, saturated, cinematic, premium" — returned generic
output every time. Prompts built from **placement** returned usable scenes on the first try.
`[OBSERVED]`

Write position by position: `LEFT FOREGROUND: … RIGHT FOREGROUND: … UPPER CORNERS: … CENTER
BACKGROUND: … GROUND: …`. Name the characters. Name the objects. State what is in each region.

And state the empty zone explicitly and in capitals, because the reels go there:
`THE ENTIRE WIDE MIDDLE OF THE IMAGE IS EMPTY SKY WITH NO OBJECTS.`

## 7. There is no "Nolimit style" or "Hacksaw style"

Measured across three of their own titles: `[OBSERVED]`

| Game | Studio | Medium |
|---|---|---|
| Punk Rocker | Nolimit City | screen-print zine, ink linework, torn paper, grain |
| Bushido Ways | Nolimit City | painterly brush illustration, muted, atmospheric |
| Motor Ways | Paperclip | minimal flat vector, soft rounded, almost no outline |

Same tier, three unrelated media. **Asking for "the Hacksaw look" is meaningless.**

What every one of them does share: **background, frame and symbols are drawn in the same medium.**
Bushido's background is painted because its symbols are painted. That coherence is what reads as
professional — not any particular style.

So the rule is: **match the background to your own symbols.** Not to a studio.

## 8. Model notes

| Model | Notes |
|---|---|
| `recraft_v4_1` | true `background_color` param — exact flat key colour, no despill guessing. Has a `vector` mode that outputs real SVG. Max useful output ~2688×1536 |
| `flux_kontext` | takes `image_references`. **Rewrites the prompt** (`enhance_prompt: true`) — the params echo shows different text than what was sent. Output only 1392×752, too small |
| `nano_banana_pro` | 4K (5504×3072 at 16:9), takes multiple `image` references including prior job ids. Best of the three for final assets |

Passing a prior generation's `job_id` as a reference chains assets so a frame inherits the
background's palette and lighting.

## GAPS

- Only three models tested for the proportion limit. Whether any model can draw a genuinely thin
  frame is unknown — worth one attempt each on Recraft and GPT Image before concluding it is
  universal.
- The 9-slice route is recommended but untested here.
- No measurement of whether `enhance_prompt` can be disabled on Flux Kontext.
