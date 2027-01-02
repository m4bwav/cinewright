---
title: Sound layers and stems
slug: sound-layers
summary: Build every scene from the same six layers (dialogue, foley, hard effects, ambience, room tone, music), keep them on separate tracks, and deliver dialogue, music and effects stems beside the mix.
tags: [sound, layers, stems, foley, ambience, dme]
last_checked: 2027-01-02
sources: ["David Sonnenschein, Sound Design, 2001", "Tomlinson Holman, Sound for Film and Television, 3rd ed., 2010", "Walter Murch, Suddenly Something Clicked, 2025", "Jay Rose, Producing Great Sound for Film and Video, 4th ed., 2014, ch. 17"]
---

# Sound layers and stems

## Rules

- Six layers, one or more tracks each, in this priority for the mix: dialogue, hard effects (sounds tied to a visible event: a door, a match strike), foley (body sounds re-performed: steps, cloth, hand on an object), ambience (the place: rain, wind, a crowd), room tone (the quiet of the room), music.
- Dialogue is the anchor: everything else is set against it, and it stays intelligible over every other layer.
- Every visible contact gets a sound: a hand on a prop, a step, a door. Missing foley is what makes generated video feel weightless.
- Ambience and room tone run under the whole scene, across every cut, so changes in generated noise floors never show.
- Silence is a layer too: drop ambience before a turn and the cut lands harder (Chion's terms, entry chion-terms).
- Write the plan in `sound/plan.md`: per shot, the layers present and what each sound is. Effects that sell the story (the match lighting) are named in the shot card's `sound` field too.
- A scene can hold all six layers, but any five seconds should let the viewer follow only two or three (Murch's rule of two and a half; his judgment from mixes, not a measurement). To bring a layer in, take another out, and return it when the line ends. Above that limit the mix turns to noise, so go over only on purpose, for a climax.
- Layers count by kind, not by track. Many copies of one similar sound (a field of crickets, a crowd of steps) stay one layer.
- Spread the moment across speech, effects and music. Two sounds from the same part of that range block each other sooner than two from different parts.
- Tag each layer in `sound/plan.md` by where it sits on that range: speech (read for meaning), middle (a footstep, a door: sound with a shape), music (felt, not read). Where the two loudest layers at one moment carry the same tag, flag it: lower one, move it, or swap it for a sound of another kind. Book rule, unverified.
- Plan density across the whole film, not one level throughout: mark where it thins and where it peaks, and let a sparse stretch come before each peak so the peak reads. Book rule, unverified.
- One or two walkers need steps in sync. With three or more, get the pace and the surface right and stop syncing each step.
- A cue that only works when it is hardly audible: switch it off first and play the moment. Not missed: leave it out. Missed: bring it back loud enough to do its work (Rose; book rule, unverified).
- Stems: deliver D (dialogue), M (music) and E (effects, with foley and ambience) as separate files, each the length of the cut, which sum to the full mix. A dubbed or re-edited version needs them.
- Reduced sound: for a quiet or inward sequence keep one real source (a clock, wind, a tap) and drop the rest; a single sound carries more than a full bed. Book rule, unverified (after Tarkovsky).

## Numbers

- Sample rate 48 kHz, 24-bit for production and delivery of film and video sound (Holman 2010). Stems sum to the mix within 0.5 dB.

## Vocabulary

- D/M/E stems, M&E (music and effects, no dialogue), hard effect, foley, ambience (atmos, BG), room tone, walla (crowd murmur without words), sweetener.

## Pitfalls

- Putting music on every second: it flattens the scene and covers dialogue; leave room.
- Using a model's audio as the only layer: it changes texture at every generation seam (entry generated-audio).

## Verify

- `sound/plan.md` marks the two or three layers that lead each moment of a dense passage, and any overload is deliberate.
- `sound/plan.md` tags each layer speech, middle or music, no moment has its two loudest layers on one tag without a reason, and a film-level density line shows the thin and dense stretches.
- `sound/plan.md` lists the six layers per scene; the mix project has them on separate tracks; stems exist beside the mix.
