---
title: LTX-2 model card
slug: ltx-2
summary: Lightricks LTX-2.5, open weights, free below 10 million USD of yearly revenue: joint audio, frames 8n+1, sizes multiple of 32, 24 fps, one flowing paragraph, cuts named in prose; hosted prices.
tags: [model-card, ltx, lightricks, local, open-weights, audio]
last_checked: 2026-12-22
sources: ["https://huggingface.co/Lightricks/LTX-2.5 (files)", "https://raw.githubusercontent.com/Lightricks/LTX-2/main/LICENSE-2_x (licence)", "https://docs.ltx.io/open-source-model/getting-started/system-requirements (VRAM)", "https://docs.ltx.io/open-source-model/usage-guides/prompting-guide (prompt rules)", "https://docs.ltx.io/open-source-model/usage-guides/text-to-video (stages)", "https://docs.ltx.io/models/ltx-2-5 (hosted length)", "https://docs.ltx.io/pricing (prices)"]
model: ltx2
vendor: Lightricks
version: "2.5"
status: current
volatile_claims: ["LTX-2.5 (2026-07-23) is current", "paid licence from 10 million USD of yearly revenue", "local maximum length unverified (hosted API: 20 s)", "two stages: base, then 2x upsampler and distilled refine", "hosted ids and prices"]
---

# LTX-2 model card

## Numbers

- `Lightricks/LTX-2.5`, 2026-07-23, still current.
- Licence (LTX-2.x Community License, amended 2026-11-11): commercial use is free while your whole group of companies earns under 10,000,000 USD a year; from there it needs a paid licence. Lightricks claims no rights in the films. You must say that the film is machine generated and leave the watermark and provenance functions on. A LoRA trained on it falls under the same licence, also for whoever you give it to.
- Frames 8n+1 (97 = 4 s at 24 fps); width and height multiples of 32; 24 fps (25, 30 allowed). Base 768x512, upscaled 2x. Joint audio. The maker's minimum is 32 GB of VRAM; the `int8-convrot` files need less and run in ComfyUI only.
- A start picture goes in at strength 0.7 in stage 1 and 1.0 in stage 2. The first-and-last-frame template has one stage: its clip stays at base size.
- Hosted: `ltx-2-5-fast` 6 to 20 s at 720p and 1080p, 6 to 10 s above; `ltx-2-5-pro` 6 to 10 s. USD per second at 720p, 1080p, 1440p, 4K: fast 0.09, 0.13, 0.19, 0.30; pro 0.12, 0.17, 0.25, 0.39. The local ceiling is unverified, so cards stop at 20 s.

## Rules

- Switch the template's Prompt Enhance off: it is on by default and rewrites the compiled prompt.
- One flowing paragraph, present tense, 4-8 sentences: shot, scene, action, people, camera, sound; cinewright puts people before their action so identity reads first.
- Camera relative to the subject: "pushes in", "circles around", "static frame".
- Dialogue in quotes with the manner: `She speaks quietly to herself, "He's late."` Write each pause as an action ("she pauses", "a beat of silence"); the model adds none.
- Several shots: one paragraph naming each cut ("A hard cut jumps to ..."), 2-4 shots. After a cut name people by the same visible marks and say what the sound does. From a start picture, ask for one unbroken take.
- Never paste a Kling or Seedance prompt: tags and shot lists do not carry over.
- Judge stage 1 before paying for stage 2: blocking, cuts, motion and sound timing are fixed there, stage 2 only adds detail (after Enochs, *Video Generation with AI*). Decode the stage-1 latent, run `qc measure` and the sheet on it, reroll there. Judge faces and texture on the final only.
- Depth, pose, paths, cast sheet, motion: [ltx-adapters](ltx-adapters.md). Picture made to a voice track: cinewright-voice, `picture-to-voice`.

## Notes

- LoRA training: to keep a text-to-video LoRA usable from a keyframe, add a `first_frame` condition with a `probability` (the docs use 0.5) under `training_strategy.video.conditions`. For video only, target the `attn1`/`attn2` patterns; the short names also catch the audio blocks (ltx-trainer configuration reference, 2026-11-01).

## Pitfalls

- Camera LoRAs fit LTX-2 19B only, not 2.5: write the move in words.

## Verify

- Re-check the version and your checkpoint's length limit.

## Compile

```json
{"model_id": "LTX-2.5", "durations_s": [1, 20], "frames": {"fps": 24, "step": 8, "offset": 1}, "aspect_ratios": ["16:9", "9:16", "1:1"], "resolutions": ["480p", "720p", "1080p"], "size_multiple": 32, "max_words": 200, "order": ["camera", "context", "subject", "action", "light", "style", "audio"], "dialogue": "{name} says{tone_clause}, \"{line}\"", "audio": "{sound}", "timestamp": "", "timestamp_next": "A hard cut jumps to", "sequence_join": " ", "max_reference_images": 0, "negative_prompt": "field", "negative_terms": "pc game, console game, video game, cartoon, childish, ugly", "seed": true, "param_names": {"duration": null, "aspect": null, "resolution": null, "negative": "negative_prompt", "frames": "num_frames", "fps": "frame_rate"}}
```
