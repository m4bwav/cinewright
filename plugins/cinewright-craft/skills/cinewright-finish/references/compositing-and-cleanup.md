---
title: Compositing and cleanup
slug: compositing-and-cleanup
summary: Match every layer to the plate (light, color temperature, blacks, grain, motion blur, lens, focus, camera height), fix edges and spill, and paint out short AI artifacts.
tags: [finish, vfx, compositing, cleanup, paint, artifacts]
last_checked: 2026-12-22
sources: ["VES Handbook of Visual Effects, 3rd ed., 2020", "Ron Brinkmann, The Art and Science of Digital Compositing, 2nd ed., 2008", "ArtiFix, arXiv:2611.40165, 2026-11-29", "MTVEdit-Bench, arXiv:2612.20174, 2026-12-12"]
---

# Compositing and cleanup

## Rules

- Match list, checked for every added layer against the plate: light direction, color temperature, black level, highlight level, grain or noise, motion blur, lens distortion, depth of field, camera height and perspective.
- Blacks first: the darkest part of the layer equals the darkest part of the plate at the same depth. Wrong blacks are the most visible mismatch.
- Edges: soften a matte by the plate's own sharpness (1-2 px on a soft AI render); remove spill (green or blue light on the edge) before color matching.
- Grain last over the whole composite, so plates from different generations share one texture.
- Cleanup of AI artifacts: an extra finger, a melting background object, a flash of text. Paint out with a clean patch from a neighbouring frame (frame hold on a region), or crop the region out when the frame allows. Longer than about 12 frames or on a face: re-render (cinewright-qc).
- One bad region in a take that is right everywhere else: inpaint that region before you re-render the shot. In one study viewers ranked a local repair first both for removing the fault and for leaving the rest alone. Give the inpainter a cutout of the correct object, and grow the mask over its shadow and reflection.
- Every generative pass over a finished clip costs picture quality: brightness falls and artifacts grow from edit to edit. Collect the changes into one pass and start it from the master.
- An empty plate, or a soft matte without a green screen: entry finishing-models. A green-screen key, or a person or object taken out of a shot: entry mattes-and-removal.
- Identity faults (a scar on the wrong side) are not cleanup: re-render, unless one still frame is held.
- Matching card for a shot built from parts (plate plus character, start frame plus insert): write lens or field of view, camera height and tilt, key direction and softness, bounce colour from nearby surfaces, time of day once; every part's prompt carries the same values. A part made for another shot rarely marries.
- Join layers on a natural edge where tone changes anyway (a road meeting a curb, a wall corner, a horizon), not across an even surface.
- Whatever the subject touches (floor, chair, ground under the feet) is generated with the subject, not taken from the plate; a pasted contact gives floating or doubled shadows.
- Move or rotate a generated element in post only when its key is soft or still agrees with the plate's sun.
- Double exposure for motion the model will not give in one take: render the character's movement and the environment's movement as two takes from the same start frame, then blend them (opacity, screen or a soft matte) in post. Lock the camera in both; a move in either breaks the blend. Different from adding people per render pass, which failed (2026-10-25).
- Composite before the grade's look, after correct and balance of each plate (entry grade-order). Upscale after compositing.

## Vocabulary

- plate, matte, key, spill, roto, paint, garbage matte, premultiplied, edge blend, grain match, frame hold.

## Pitfalls

- A layer from a generation with a different lens look (wide vs long): perspective breaks even when color matches.
- Sharpening a composite: halos appear on every matte edge.

## Verify

- Contact sheet (`CINE qc sheet`) shows matched blacks and grain; a 2x crop of an edge shows no fringe.
