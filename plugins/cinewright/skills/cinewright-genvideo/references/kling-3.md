---
title: Kling 3.0 model card
slug: kling-3
summary: Kuaishou Kling 3.0 (kling-v3), the generation before 4.0: 3-15 s, 720p-4k, three aspects, sound on request, up to 6 shots, 3 elements, Name (tone): line; has Motion Control.
tags: [model-card, kling, kuaishou, hosted, audio, multi-shot, motion-control]
last_checked: 2026-12-22
sources: ["https://kling.ai/document-api/guides/capability-map/video.md (ids, length, sizes)", "https://kling.ai/document-api/pricing/base/video.md (prices)", "https://kling.ai/document-api/api/video/3-0-omni/text-to-video.md (sound, shots, prompt limit)", "https://kling.ai/document-api/api/video/3-0-omni/image-to-video.md (frames, elements)", "https://kling.ai/quickstart/klingai-video-3-model-user-guide (dialogue form)"]
model: kling-3
vendor: Kuaishou
version: "3.0"
status: current
volatile_claims: ["IDs kling-v3, kling-v3-omni, kling-3.0-turbo", "3-15 s whole seconds; 4k on v3 and omni only", "audio off by default in the API", "USD with sound 0.126, 0.168, 0.42 per second"]
---

# Kling 3.0 model card

Use [kling-4](kling-4.md) unless you need Motion Control (only 3.0 and 2.6 have it) or a cheaper 4K.

## Numbers

- Released 2026-02-06. `kling-v3`, `kling-v3-omni`, `kling-3.0-turbo` (Turbo: 720p and 1080p, first frame only, no elements, sound always).
- 3-15 s in whole seconds, 5 by default. 720p (default), 1080p, 4k. 16:9, 9:16, 1:1.
- Audio: `settings.audio` `native` or `off`, default off: set `native` for dialogue.
- Elements: up to 3, each from 2-4 images or a video (can carry a voice), named `@Name` in the prompt.
- First frame, optional last frame. No seed, no negative field. Prompt 3,072 characters, 2,500 advised.
- USD per second with sound: 0.126 at 720p, 0.168 at 1080p, 0.42 at 4k. Silent: 0.084, 0.112, 0.42. Motion Control: 0.126 and 0.168. Turbo: 0.112 and 0.14.

## Rules

- Order in the guide's examples: setting and ambience, people, camera, then speaker-tagged dialogue.
- Dialogue: `Mom (softly, in a surprised tone): Wow, I didn't expect this.` Tone and language inside the parentheses, colon, no quotes. A voice bound to an element needs no tone.
- Shots: the API reads `shot 1, 5, words; shot 2, 4, words;`: number, seconds, up to 512 characters, at most 6 shots, lengths adding up to the total, with `settings.multi_shot` true. The compiler writes `Shot 1, ...` and lists the lengths under `multi_shot`: move them into the prompt by hand.
- Element names must not contain each other (`@Ann` and `@Anna` clash).

## Pitfalls

- Audio default off: a dialogue card rendered with defaults comes back silent.

## Verify

- Re-check the volatile claims and the USD price before a paid render.

## Compile

```json
{"model_id": "kling-v3", "durations_s": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], "aspect_ratios": ["16:9", "9:16", "1:1"], "resolutions": ["720p", "1080p", "4k"], "max_words": 400, "max_chars": 2500, "order": ["context", "subject", "action", "camera", "light", "style", "audio"], "dialogue": "{name}{tone_paren}: {line}", "audio": "{sound}", "timestamp": "Shot {n},", "shot_lengths": "multi_shot", "max_reference_images": 3, "ref_tag": "@{name}", "ref_replaces_name": true, "negative_prompt": "none", "seed": false, "param_names": {"duration": "duration", "aspect": "aspect_ratio", "refs": "elements"}, "usd_per_s": {"720p": 0.126, "1080p": 0.168, "4k": 0.42}}
```
