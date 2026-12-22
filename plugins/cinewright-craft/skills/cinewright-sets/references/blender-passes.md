---
title: Blender passes
slug: blender-passes
summary: Render a blockout's control passes in Blender: inverse depth or Mist over one range per shot (Mist won one blind H3 test), masks from the same render, line passes, no depth of field or motion blur.
tags: [sets, blockout, blender, depth, mask, previs, control]
last_checked: 2026-12-22
sources: ["Jason van Gumster, Blender All-in-One For Dummies, rendering in passes", "polywright bpy-recipes-scenes and bpy-recipes-physics, run on Blender 5.2.1, 2026-10-22", "https://developer.blender.org/docs/release_notes/5.3/compositor/"]
volatile_claims: ["Blender 5.3 compositor defaults and File Output naming"]
---

# Blender passes

## Rules

- Depth control: inverse depth, near white, one near and far range for the whole shot, or the control video pulses. polywright's `pw.py crowd` and `pw.py duel` render it; for a hand-built scene, a shader AOV that maps 1 / view depth over the shot's range does the same (polywright recipe `passes-one-render`).
- Mist is anti-aliased and normalised but maps plain distance, not 1/z, so near figures get fewer tones. If Mist is used, fix its start and depth to the shot's whole range, falloff linear, inverted so near is white, written as 16-bit PNG. One blind test on the local H3 graph (Fun ControlNet Union 2.0 at 0.6, end 0.4; a 73-frame crowd push-in, two seeds): the owner picked the Mist render over the inverse depth render on both seeds (L-007). Render both when the pass is cheap and keep the better take; one shot is not yet a rule for every model.
- Masks per character or team come from the same render: a shader AOV or Cryptomatte, no second render with swapped materials.
- Keep depth of field and motion blur off in every control pass. Write the lens, f-stop and focus distance into the camera record and let the prompt name them.
- Line control straight from geometry (Grease Pencil Line Art or Freestyle) is an option beside a Canny of a clay render; which one a video model's edge control prefers is untested.
- Set pieces (falling debris, banners, cloaks): bake rigid bodies and cloth headless, then render them through the same passes (polywright recipes `rigidbody-bake`, `cloth-bake`). Bake before rendering.
- Background crowds and dressing: scatter variants with Geometry Nodes rather than placing each one (`pw.py crowd --scatter` for standing figures).

## Numbers

- Render passes at the film's exact frame count and rate. One Cycles render can write inverse depth, masks, Mist and normals together.

## Vocabulary

- inverse depth, Mist pass, shader AOV, Cryptomatte, Line Art, File Output node.

## Pitfalls

- An unnamed File Output node writes `Unsaved<pass>.png` from an unsaved file. Blender 5.3 (2026-11-10) names files after the .blend file by default, and its new compositor tree starts without a Render Layers node. A script that worked in 5.2 must add that node itself and name every output.
- Two faces on the same plane flicker in clay, depth and edge passes. Delete one or move it.
- A range per frame instead of per shot: the depth video pulses as the camera moves.

## Verify

- Frames 1, middle and last of each pass side by side: near is white, the masks cover the right people, nothing flickers.

Related: see also [blockout-control](blockout-control.md), [master-plates](master-plates.md); crowds: entry crowd-blockout (cinewright-movement).
