# Visual Style Bible, v1 (DRAFT until approved in APPROVALS.md)

Source: `workspace/references/master/master_v1_*`. One still frame.
**[seen]** is visible in the frame. **[inferred]** is a production decision that one still cannot
prove (motion, full body, other places); the owner should confirm it.

## 1. The style in one paragraph

Stylised 3D animated-feature look, semi-realistic: adult proportions and believable fabric and
light, with a simplified, appealing face. Warm late-afternoon sun through a tall window, creamy
overexposed glass, brown shadows, shallow depth of field, intimate vertical framing. Everyday
people in an everyday place, lit like cinema.

## 2. Character design [seen]

| Feature | Rule |
|---|---|
| Head | Slightly enlarged, not childlike. About 1/5 to 1/5.5 of body height [inferred] |
| Face | Long tapered oval, defined jaw, narrow soft chin, smooth planes |
| Eyes | Moderately enlarged, almond-round, dark brown iris, one small sharp catchlight, warm off-white sclera. Never giant doll eyes |
| Brows | Thick, dark, almost rectangular; they carry most of the acting |
| Nose | Long straight bridge, rounded tip, reddened by scattered light |
| Mouth | Wide and elastic; teeth as one clean band with little separation |
| Ears | Simplified, glowing red-orange when backlit |
| Skin | Warm olive-tan, smooth, no visible pores, strong subsurface scattering, blush on nose, cheeks and ears |
| Facial hair | Soft short stubble as a gradient along jaw and moustache, not separate hairs |
| Hair | Grouped into large glossy clumps, clear silhouette, a few loose flyaway strands catching light |
| Body | Natural adult build, relaxed posture, oversized clothes simplifying the silhouette |
| Clothes | Contemporary casual: heavy hoodie, loose trousers, chunky knit. One signature accessory |

Every new character is original. Vary face shape, nose, hair, age and build. Keep the *rendering*
rules above, not the reference man's combination of centre-parted hair, stubble, grey hoodie and
black-and-red headphones.

## 3. Lighting and rendering

- Key [seen]: warm, low sun from the window side (frame left), broad and soft on faces, with
  streaks of direct light across the clothes.
- Fill [seen]: weak warm bounce from the walls. Shadows are red-brown, never grey or blue.
- Rim [seen]: thin pale edge on hair, ear and shoulder.
- Window [seen]: near-white cream with soft bloom; exterior detail lost.
- Contrast [seen]: dark hair and trousers go close to black; mid-tones stay soft.
- Render [inferred]: path-traced look, soft global illumination, clean, no grain or outlines.
- Night or interior variants [inferred]: keep one warm motivated source and brown shadows.

## 4. Camera and composition

- 9:16 vertical [seen]. Over-the-shoulder shot with a dark, soft foreground figure filling the left
  quarter; the subject sits right of centre, eyes in the upper quarter.
- Medium shot, head to thigh, near eye level [seen]. Lens feel 50-85 mm [inferred].
- Shallow depth of field [seen]: subject sharp, foreground and back wall soft.
- Grammar [inferred]: over-the-shoulder for dialogue, close-up for the punchline, one wide shot to
  set the place. Slow push-in, light handheld drift, or locked. One camera move per shot.
- Safe area: keep faces and captions out of the bottom 25% and right 15%, where app buttons sit.

## 5. Materials and textures [seen]

| Material | Look |
|---|---|
| Hoodie | Thick matte brushed cotton, broad soft folds, visible double seams, metal-tipped cords |
| Knit | Chunky ribbed wool, clear vertical ribs, soft fuzzy edge |
| Trousers | Matte black, large simple folds |
| Headphones | Satin black plastic and soft leather, small red accent, soft highlights |
| Hair | Satin, warm highlight bands |
| Walls | Painted plaster, almost flat; painted wood window frame |

## 6. Colour palette

Sampled from the JPEG, so approximate.

| Role | Hex |
|---|---|
| Window light | `#FDFBF5` |
| Window glow / frame | `#FAEEE3` / `#E4C4B5` |
| Wall lit / shaded | `#A07557` / `#8A6049` |
| Skin lit / mid / shadow | `#EAAB85` / `#E19873` / `#A95B43` |
| Stubble | `#77422F` |
| Hair | `#1D100B` |
| Hoodie in sun / in shade | `#836858` / `#483F3D` |
| Knit in sun | `#B78E77` |
| Black fabric | `#0A0907` |

Balance: about 60% cream-to-brown environment, 30% neutral clothing, 10% black. One small saturated
accent per character (here, red). No cool cast.

## 7. Environments

- Seen: a bright corridor or hall that reads as a school or campus, tall gridded windows, plain
  plaster walls, a noticeboard far behind.
- For Tunisian stories [inferred]: café terrace, lycée corridor, faculty hall, family salon, old
  apartment stairwell, neighbourhood grocer, louage station. Real, lived-in, uncluttered, one large
  window or doorway as the light source. Get the owner's agreement on each location.
- Background detail stays simple and soft. No readable text: generators garble it (the bag in the
  reference shows this). Add real text in the edit.

## 8. Animation principles [inferred: approve or change]

- Restrained feature-film acting. Brows and eyes lead, head follows, body last.
- Pose, hold, change. Small overshoot and settle. Blinks on thought changes.
- Hands stay simple: pockets, bag strap, cup, phone.
- Secondary motion: loose strands, hoodie cords, fabric.
- One action and one emotion per clip, 4-8 seconds.
- Comedy comes from timing and a held look, not rubbery distortion.

## 9. Reusable prompts

Replace `[...]`. Attach the clean master crop as a **style** reference and the character sheet as the
**identity** reference, and say which is which.

**STYLE BLOCK** (paste unchanged at the end of every image prompt)

```
Stylised semi-realistic 3D animated feature film still. Adult proportions, slightly enlarged head,
smooth simplified facial planes, moderately large dark almond eyes with one small catchlight, thick
expressive brows, warm skin with strong subsurface scattering and soft blush on nose and ears. Hair
in large glossy clumps with a few loose strands. Matte heavy cotton and ribbed knit with soft folds.
Low warm afternoon sun from a tall window at frame left, cream-white blown-out glass with gentle
bloom, thin pale rim light, red-brown shadows. Cream, tan and brown palette with neutral clothing.
50-85mm lens feel, shallow depth of field, clean render, vertical 9:16.
```

**SCENE STILL**

```
[SHOT SIZE and ANGLE] of [CHARACTER NAME: fixed description from the character bible],
[one action], [one emotion shown in brows, eyes and mouth], in [PLACE].
[Foreground element, soft]. [Background, soft and simple].
Use image 1 only for rendering style, light and colour. Use image 2 for the character's identity.
Do not copy the person, clothes or setting of image 1.
[STYLE BLOCK]
```

**CHARACTER SHEET**

```
Character turnaround sheet of one original character: [fixed description]. Same person three times,
full body: front view, 3/4 view, side profile. Neutral relaxed pose, neutral expression, identical
face, hair, clothing and proportions. Plain warm beige background, even soft light, no text.
[STYLE BLOCK without the window, sun and lens sentences; aspect ratio 16:9]
```

**IMAGE TO VIDEO** (the still already holds the style: describe motion only)

```
[CHARACTER] [one action, beginning to end]. [Expression change]. Subtle blink, small natural head
movement, loose hair and hoodie cords move slightly. Camera: [locked / slow push-in / slight
handheld drift]. Lighting, face, clothing and background stay exactly the same. One continuous shot.
Sound: quiet [place] ambience only.
```

**TEXT TO VIDEO** (only for shots without a recurring character)

```
[Shot size] of [place or object], [one motion]. Camera: [one move]. [STYLE BLOCK]
```

## 10. Negative prompts

For tools with a negative field (such as Wan). Elsewhere, describe the wanted result instead.

```
photorealistic, live action, real photo, anime, 2D, flat shading, cel outline, clay, plastic toy skin,
chibi, giant doll eyes, visible pores, cold blue light, grey shadows, neon, HDR, harsh flash,
oversharpened, film grain, extra fingers, fused hands, asymmetrical eyes, crooked teeth, changing face,
changing clothes, flicker, morphing, warped background, text, letters, subtitles, logo, watermark
```

## 11. Style check, before accepting any image

Score each 0-2: face simplification, skin glow, hair clumps, fabric, light direction, warm shadows,
palette, depth of field, framing, identity against the sheet. Accept at 17/20 or more with no zero.
Compare side by side with the master, not from memory. The threshold is a starting point to tune.
