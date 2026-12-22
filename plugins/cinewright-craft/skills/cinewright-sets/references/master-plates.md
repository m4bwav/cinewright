---
title: Master plates
slug: master-plates
summary: One wide establishing plate per set and time of day, made first and passed as a reference in every shot there; a 3D world or 360 pano is the stronger source when reverses matter.
tags: [sets, plates, references, establishing, 3d, panorama]
last_checked: 2026-12-22
sources: ["https://higgsfield.ai/blog/consistent-characters-locations", "https://docs.worldlabs.ai/discontinuation.md", "https://docs.atlas.worldlabs.ai", "https://docs.dev.runwayml.com/assets/inputs.md", "https://github.com/Tencent-Hunyuan/HY-World-2.0", "https://flick.art/blog/blender-ai-filmmaking", "Set field test, 2026-10-15: blockout painted through Canny control; reddit.com/r/StableDiffusion/comments/1wwyva2 (grid reference, 2026-10-03)", "r/StableDiffusion 1xlp0kg, H3 Continuity Studio (MIT), 2026-11"]
volatile_claims: ["reference images per call for each model", "Marble closes 2027-01-08 and Atlas replaces it", "HY-World 2.0 is the newest open-weight 3D world model"]
---

# Master plates

## Rules

- Generate the widest plate first and match every closer plate to it. It fixes the geography: where the windows are, which way the light falls, which landmarks show.
- One master per time of day. Day and night versions of a set are two plates, made from the same plan and the same words with only the light line changed.
- Make plates at the renderer's frame (16:9 for most video models), at the image model's native size, never upscaled from a small render. No people, no readable text.
- Pass the set's plate in every shot at that set, alongside the character references. A location left out of one call is reinvented in that clip.
- On a model that takes reference video (H3 Ref2VA, up to 3): returning to a set after a cut away, also pass a short clip (about 1 s) of the approved establishing render, labelled with the details to keep. At a cut inside a scene the outgoing clip can go whole. Never pass a clip with someone speaking: H3 copies its lip movement onto the new shot; pass its last frames as a still instead (H3 Continuity Studio, MIT; one curated demo, unmeasured here). `cine.py compile` finds such returns: set the location's `establishing_clip` and it is passed as `ref_videos`; without it compile names the approved take.
- Name plates `refs/sets/<id>/<id>_<wall-or-view>_<time>.png` and list the passed ones in the location's `refs`.
- When reverses and moves matter more than speed, build a 3D source first and render plates from it:
  1. a box blockout in Blender (plain boxes, a camera, stand-ins) rendered as depth for a depth-guided image model, or
  2. a generated world (hosted World Labs Atlas, or HY-World 2.0 with open weights) exported as splats or a mesh, or
  3. a 360 equirectangular pano cropped to perspective views by yaw, pitch and field of view; local recipes, seam gate and timings in [panoramas.md](panoramas.md).

- From a blockout, paint with an image model's edge control (Canny of a flat clay render), strong enough that the far hero object keeps its planned size; give the prompt only materials, palette and light, plus the objects of that view. Pass all the passed plates as one grid image when the video model has few reference slots (one maker held a room this way where separate references did not; anecdotal).

## Numbers

- Reference images per call (makers' pages, 2026-12-22): Veo 3.1 3, Omni 1.2 Flash 6, MiniMax H3 9, Kling 4.0 10, WAN 3.0 10, Seedance 2.6 30. The set plate takes one; characters take the rest. For stills, MiniMax H3 Image takes 16 (entry layout-to-render).
- Atlas (hosted): `images2PosedRGBD` finds camera and depth for photos, `atlasGenerate` renders new cameras from them, `atlasChisel` paints a blockout's depth. Its older product Marble closes on 2027-01-08; save worlds made there first.
- One field account: a box blockout as depth landed an angle that took 7-8 tries from image references alone.
- Field test (one room, six views, 2026-10-15): Canny at 0.95 kept a throne 28 m away at its planned size, 0.8 pulled it close and huge; depth at 0.7 and 0.9 washed the plates milky white. The grid: 20 overlapping photos in one 4x5 image held a room; 62 photos of two rooms failed.

## Pitfalls

- Locking a background image raises consistency and lowers angle freedom: a plate pins the view it shows. Make the plate for the view the shot needs.
- A 3D world model invents the parts its input never showed; check it against the plan like any plate.
- A blockout put into filmed or generated footage needs the plate's camera: Blender's tracker solves it from eight or more good markers, then three floor markers set the ground and a known distance sets the scale (after van Gumster, *Blender All-in-One For Dummies*). Untested headless; `pw.py match` covers a still.
