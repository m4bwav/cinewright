---
title: MiniMax H3 model card
slug: minimax-h3
summary: MiniMax H3, local open weights: 4-15 s, 24 fps, joint audio, labelled fields, [Shot N] cuts, camera as type + amplitude + speed, no negative prompt.
tags: [model-card, minimax, local, audio]
last_checked: 2026-12-22
sources: ["https://huggingface.co/MiniMaxAI/MiniMax-H3", "https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md", "https://platform.minimax.io/docs/guides/local-deploy-h3.md", "field lessons 011, 014, 015 (local renders, 2026-09)", "https://huggingface.co/JOKER141/MiniMax-H3-Combat-Base-V2", "https://huggingface.co/RunningHubAI/rh-v1-weapon-combat-lora", "https://www.reddit.com/r/StableDiffusion/comments/1wtcitg/"]
model: minimax-h3
vendor: MiniMax
version: "H3 Base"
status: current
volatile_claims: ["4-15 s at 24 fps", "17k+5 frame grid", "open weights barred in the USA, EU, UK, South Korea without a permit"]
---

# MiniMax H3 model card

## Numbers

- HF `MiniMaxAI/MiniMax-H3`: `H3-Base-FL2VA` (first, last frame), `H3-Base-Ref2VA` (9 images, 3 videos, 3 audio).
- 4-15 s, 24 fps, joint stereo audio.
- Frames 17k+5 (209 = 8.7 s); sizes multiples of 32; 1344x768 native.
- The open weights and their output are barred in the USA, the EU, the UK and South Korea without a permit. That, hosted ids and speed LoRAs: [h3-variants](h3-variants.md).
- CFG-distilled, so no negative prompt.

## Rules

- Three labelled fields (`N/A` when empty); the compiler writes them.
- Shot 1 opens with the style; later shots `[Shot 2] At 00:05.000, the camera cuts to ...`.
- Camera as a sentence: type, `with small amplitude`, `at slow speed`; omit medium and normal.
- Dialogue: `the baker with a calm voice (S1) says: <d>[English] Hello.</d>`; then `(S2)`. Everyone else in the shot gets `while the lips of ... remain completely closed`.
- A speaker not in the shot: `says in an off-screen voiceover: <d>...</d>`, then the on-screen lips stay closed. A plain `says` gave the off-screen shout to the only face in frame (test, 2026-10-07).
- Invented names: `pronounce` in characters.json respells them inside `<d>` only (unverified on H3; test 4 s first).
- Each render restarts picture and sound. Bad opening: new seed, then a guide still at frame 0 (field lessons 011, 014, 015).
- Violence: the hosted service strips blood, the local weights do not. A stab lands when a still of the contact is pinned as a guide (field lesson 015).
- Fight LoRAs (2026-10, conflicting): Combat Base V2 (`prfight2`; add `prfin1` for heavy finishers) at 0.9 won a same-seed test on swords and axes; in a forum test it morphed a trident; Weapon Combat (`BUNNY`) at 0.7 did better. Use one, at its speed LoRA's step count.
- Timed beats: a card's `beats` compile to `Timeline: [0.0s-1.2s] ...` in place of the action. One hit per range kept the staging and the hits where prose lost both, 0.3-0.9 s off (field lesson, open test 2): order and rhythm, not frames.
- First/last frame: the end frame is forced; motion may overshoot and snap back.
- V2V >150 frames: windows 124/22. Ref2VA: [h3-reference-mode](h3-reference-mode.md). See [h3-long-takes](h3-long-takes.md), [h3-prompt-lint](h3-prompt-lint.md), [recast](recast.md).

## Compile

```json
{"model_id": "H3-Base-FL2VA", "durations_s": [4, 15.1], "frames": {"fps": 24, "step": 17, "offset": 5}, "aspect_ratios": ["16:9", "9:16"], "resolutions": ["480p", "608p", "768p"], "sizes": {"480p": {"16:9": "864x480", "9:16": "480x864"}, "608p": {"16:9": "1056x608", "9:16": "608x1056"}, "768p": {"16:9": "1344x768", "9:16": "768x1344"}}, "max_words": 300, "order": ["style", "camera", "subject", "move", "action", "context", "light", "dialogue"], "prefix": "[Shot 1]", "layout": "integrated_multimodal_description: {main}\n\noverall_soundscape: {sound}\n\nnon_diegetic_music: {music}", "move_style": "sentence", "move_suffix": " with small amplitude at slow speed", "dialogue": "{name}{voice_clause} ({speaker}) says{tone_clause}: <d>[English] {line}</d>{silent_clause}", "dialogue_offscreen": "{name}{voice_clause}, off screen, ({speaker}) says in an off-screen voiceover{tone_clause}: <d>[English] {line}</d>{silent_clause}", "dialogue_silent": " while the lips of {names} remain completely closed", "audio": "{sound}", "timestamp": "", "timestamp_next": "[Shot {n}] At {start_ms}, the camera cuts to", "sequence_head": ["style", "people", "context", "sun"], "sequence_block": ["camera", "move", "staging", "action", "key", "dialogue"], "sequence_join": " ", "max_reference_images": 9, "max_reference_videos": 3, "ref_tag": "<Picture {n}>", "beat_stamp": "[{t0}s-{t1}s]", "beats_lead": "Timeline:", "seed": true, "param_names": {"duration": null, "aspect": null, "resolution": null, "refs": "refs", "ref_videos": "ref_videos", "frames": "length"}}
```
