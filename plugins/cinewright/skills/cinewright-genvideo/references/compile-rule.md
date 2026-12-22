---
title: The compile rule
slug: compile-rule
summary: How a shot card and the bibles become one model's prompt: what goes in, in what order, what is pasted verbatim, and how durations and limits are handled.
tags: [compile, prompts, shot-card, models]
last_checked: 2026-12-22
sources: ["https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1", "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide"]
---

# The compile rule

## Rules

- A card is generator-neutral. The model card's Compile block decides order, dialogue and audio syntax, durations, sizes and limits. `cine.py compile` applies it; never hand-write a prompt for a card that exists.
- Pasted verbatim, never paraphrased: identity strings, wardrobe for the scene, prop descriptions from `bibles/props.json`, location description, the look string, screen-direction and eyeline phrases. The compiler stops if an identity string or a held prop's description is not in the output word for word.
- One shot size, one angle, one move, one action per prompt. Moves get a speed ("slow").
- Durations snap up to the nearest length the model offers; trim the extra in the edit. Some settings force a length (refs, high resolutions): the settings file shows the result.
- Over the word guide: shorten the action or the location, never the identity string.
- Several cards of one scene that fit one generation: `--sequence` writes the people, place, sun and look once, then one timestamp block per card.
- Timed segments in one prompt: segment 1 is a static anchor (who, where, look, light). Each later beat names only what changes (the action, the move, the line). Restating the person or place in a later beat invites the model to redraw them. Idea after kijai's ComfyUI-PromptRelay (no licence; own words).
- The settings file holds the model's parameters (duration, aspect, resolution, seed, refs, negative terms). Keep it with the prompt; a take record points to both.
- Card fields that become sentences: `enters` and `exits` ("enters the frame on the left"), `position_end` ("ends on the right of the frame"), `eyeline_end` ("turns, looking toward frame left") and `camera.settle` ("the camera holds, then pushes in, then holds").
- Visual structure fields that become sentences: the scene's `space` (one sentence of staging words, in the context), the card's `line` ("strong diagonal lines cut across the frame") and `attention.start` ("her face is in the upper left of the frame"), both after the camera words.
- Light fields that become words: a short-side key gets "on the far side of the face"; `light.atmosphere` becomes "the rain is backlit, lit from behind so it shows"; a `light.motivation` naming fire, flames or a torch adds "the firelight flickers and the shadows jump"; `light.tone: hide` keeps the face in shadow with only its outline lit.

## Pitfalls

- A style bible format the model does not offer stops the compile. Change the bible, or pick another model.
- A model card past its `last_checked` plus the skill's interval may be wrong: re-check its volatile claims first.

## Notes

- 2026-12-22: 14 model keys, listed in the skill's Step 2. Models without sound drop dialogue and sound with a warning; local models get frame counts and sizes on their grid.
- Newer models add music, subtitles and cuts nobody asked for. So with Kling 4.0, Muse, PixVerse and HappyWan the compiler asks for one continuous shot when the generation holds one card. With those four and Seedance an empty `music` field is written as "no music". All but Muse also get a sentence against subtitles.
