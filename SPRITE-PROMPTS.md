# Sprite prompts for Nano Banana (Gemini)

Prompts for a matching sprite set: one image per card in the sprite studio (press **S** on the title screen).

## How to work

1. Open Gemini with image generation (Nano Banana), and do **everything in one chat**: Gemini then keeps the style
   consistent. Start with the style prompt below; Gemini replies with the first sprite.
2. Then send the sprite prompts one by one. If a sprite drifts from the style, attach an earlier good result and
   add: *"Match the style of the attached image exactly."*
3. Download each result and drag it onto its card in the sprite studio. The studio removes the flat background,
   crops and scales the image. Tiles (the last five) are used as-is, so they must fill the whole square.
4. Happy with everything? Click **PNG opslaan** on each card and put the files in `assets/`, so the sprites also
   work on another laptop.

Why the magenta background: Gemini can't make real transparency (it fakes a checkerboard, which the studio can't
remove cleanly). A flat magenta background is removed perfectly, and magenta doesn't occur in the colour scheme.

For Eline and Jim you can attach a photo of them (they're seen from behind, so only hair and clothes matter).
Add: *"Base the hair colour, hairstyle and outfit on the attached photo."*

## 1. Style prompt (send first)

```
I'm making a retro arcade game for a baby shower, like Frogger: parents push a stroller across a
chaotic Dutch living room and a bathtub to put five babies to bed. I need a set of game sprites,
one sprite per image. Every sprite must follow these rules:

- 16-bit pixel art, like a SNES game: chunky, clearly visible pixels, bold dark outlines,
  simple shading, no gradients, no anti-aliasing, no text.
- It must read clearly when shrunk to 48x48 pixels: big simple shapes, strong silhouette.
- Colour scheme of a baby room in blue and yellow: soft blues, sunny yellows, warm wood and
  skin tones, dark navy outlines. No pink.
- Light, satirical humour about the chaos of new parenthood.
- One single object, centred, filling about 80% of the image, on a completely flat, solid
  magenta background (#FF00FF). No shadow on the ground, no checkerboard, no border, no scenery.

Confirm with the first sprite: a yellow rubber duck seen from the side, facing right,
floating (no water drawn).
```

That first sprite is the **Badeendje** (`duck`).

## 2. Sprite prompts

Send these one by one in the same chat. Each starts with "Next sprite, same style and rules".

### Players (from behind, walking up the screen, together with the stroller)

**Eline** (`eline`)
```
Next sprite, same style and rules. Eline, a young mother, seen from BEHIND as she walks away from
the camera, pushing a blue baby stroller that is in front of her (so the stroller is further
from the camera, above her in the image, partly hidden by her). Blond hair, cool street look:
oversized jacket, wide trousers, chunky sneakers. She and the stroller together form one compact,
roughly square sprite. Slightly top-down view, like an old Zelda game. Compact chibi
proportions: big head, short body and legs, so the whole figure plus stroller is about as wide as
it is tall. No text or logos on the clothes.
```

**Jim** (`jim`)
```
Next sprite, same style and rules. Jim, a young father, seen from BEHIND as he walks away from
the camera, pushing a blue baby stroller that is in front of him (so the stroller is further from
the camera, above him in the image, partly hidden by him). Slim, neat street look: short dark hair,
tidy jacket, slim trousers, clean white sneakers. He and the stroller together form one compact,
roughly square sprite. Slightly top-down view, like an old Zelda game. Same stroller as Eline's.
Compact chibi proportions: big head, short body and legs, so the whole figure plus stroller is
about as wide as it is tall. No text or logos on the clothes.
```

### Obstacles in the living room

**Poepluier** (`diaper`)
```
Next sprite, same style and rules. A used diaper lying on the floor, open, clearly full of poop,
with green stink lines rising from it. Funny, not disgusting. Square sprite.
```

**Robotstofzuiger** (`vacuum`)
```
Next sprite, same style and rules. A round robot vacuum cleaner seen from directly above: dark grey
disc, a glowing blue sensor in the middle, two small side brushes at the front. It should look
smug and self-satisfied. Square sprite.
```

**Bakfiets** (`bakfiets`)
```
Next sprite, same style and rules. A Dutch cargo bike (bakfiets) seen from the side, riding to the
RIGHT: the wooden cargo box is at the front (right side) with a toddler in a helmet sitting in it,
and an adult riding it, wearing a helmet and a rain jacket. Clearly electric (small battery pack).
The sprite is twice as wide as it is tall (2:1).
```

### The relatives (seen from the front, walking)

**Oma** (`oma`)
```
Next sprite, same style and rules. A Dutch grandmother walking towards the camera, full body, seen
from the front: grey curly hair, cardigan, handbag, a "I know better" expression, holding a
knitted baby hat. Square sprite.
```

**Opa** (`opa`)
```
Next sprite, same style and rules. A Dutch grandfather walking towards the camera, full body, seen
from the front: bald with grey sides, glasses, sweater over a collared shirt, holding a cup of
coffee, mouth open mid-story. Square sprite.
```

**Tante** (`tante`)
```
Next sprite, same style and rules. An aunt walking towards the camera, full body, seen from the
front: trendy outfit, sunglasses on her head, holding her phone up to take a photo. Square sprite.
```

**Oom** (`oom`)
```
Next sprite, same style and rules. An uncle walking towards the camera, full body, seen from the
front: a bit chubby, beard, loud shirt, a beer in one hand, laughing at his own joke. Square sprite.
```

### Rafts in the bath

**Voedingskussen** (`pillow`)
```
Next sprite, same style and rules. A long nursing pillow floating flat, seen from slightly above,
yellow with small blue stars. The sprite is three times as wide as it is tall (3:1); the pillow
fills the full width.
```

**Badspons** (`sponge`)
```
Next sprite, same style and rules. A big yellow bath sponge with holes, floating, seen from
slightly above, a little foam on top. The sprite is twice as wide as it is tall (2:1).
```

### Goals and bonuses

**Leeg wiegje** (`crib`)
```
Next sprite, same style and rules. An empty wooden baby crib seen from the front: bars, a blue
mattress, a small mobile above it. Square sprite.
```

**Wiegje met baby** (`crib_full`)
```
Next sprite, same style and rules. The exact same crib as the previous sprite, now with a baby
sleeping peacefully inside under a blue blanket, a small "Z" above it. Square sprite.
```

**Koffie** (`coffee`)
```
Next sprite, same style and rules. A big mug of coffee with steam, the mug says nothing (no text),
slightly chipped. Square sprite.
```

**Speen** (`pacifier`)
```
Next sprite, same style and rules. A baby pacifier (dummy), blue and yellow, with a little sparkle.
Square sprite.
```

**Flesje** (`bottle`)
```
Next sprite, same style and rules. A baby bottle with milk, blue cap, standing upright. Small and
simple: it's used as a life icon. Square sprite.
```

### Tiles (fill the whole square, no magenta)

For tiles, the background rule does NOT apply. Send this once first:

```
Now some background tiles, same pixel art style. For tiles the magenta-background rule does not
apply: each tile fills the ENTIRE square edge to edge, is seen from directly above, has no objects
on it, and must tile seamlessly when repeated in a grid (left edge matches right edge, top matches
bottom). Keep them calm and low-contrast so the sprites on top stay readable.
```

**Vloertegel** (`floor`)
```
Tile: warm wooden floorboards, two or three planks running horizontally.
```

**Speelkleed** (`rug`)
```
Tile: a soft play mat, yellow and light blue squares.
```

**Badwater** (`water`)
```
Tile: bath water, light blue with a few small white bubbles and ripples.
```

**Behang** (`wall`)
```
Tile: baby room wallpaper, pale yellow with thin blue vertical stripes and a tiny star.
```

**Deurmat** (`mat`)
```
Tile: a green coir doormat with a coarse woven texture.
```
