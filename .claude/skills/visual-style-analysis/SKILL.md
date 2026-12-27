---
name: visual-style-analysis
description: Analyse a reference image and turn it into a Visual Style Bible, write image or video prompts in the workspace's approved look, or check whether a generated image matches the master reference. Use whenever a reference image is supplied, a prompt for a still or clip is needed, or the user says the style is off.
---

# Visual style analysis

Read `workspace/APPROVALS.md` and `workspace/style-bible/VISUAL_STYLE_BIBLE.md` first. View the master
image itself in `workspace/references/master/`. If it is missing, ask the owner to attach it again.

## New reference

1. Save the original untouched. Make a second crop without interface elements for use as tool input.
2. Zoom into the face, fabric, light source and background before describing them.
3. Sample colours with Pillow over small areas; do not estimate hex values by eye.
4. Describe rendering, proportions, face, hair, materials, light, palette, lens, framing, environment.
5. Mark each claim **[seen]** or **[inferred]**. A still cannot prove how something moves.
6. Separate *style* (reusable) from *subject* (someone else's character: not reusable).
7. Save as a new version with status DRAFT and present it for approval. Never edit an approved one.

## Writing a prompt

Use the templates in section 9 of the bible. Paste the style block and the character's fixed
description unchanged; vary only shot, action, emotion and place. State which attached image is for
style and which is for identity. For image-to-video, describe motion only.

## Checking a result

Open it beside the master, score it with section 11, and name the defect precisely ("shadows are grey,
should be red-brown"). Change one part of the prompt per retry. After two failed retries, change the
approach (other reference crop, other tool) rather than spending more on the same prompt.
