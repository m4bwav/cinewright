---
title: Seedance 2.5 and 2.6 model card
slug: seedance-2-5
summary: ByteDance Seedance 2.5 and 2.6 on BytePlus ModelArk: 4-30 s, up to 4K, audio, 30 pictures, 10 videos and 10 audio clips as @Image 1, edits and extends, 480p drafts on 2.5, no seed.
tags: [model-card, seedance, bytedance, hosted, audio, multi-shot, references, extend]
last_checked: 2026-12-22
sources: ["https://docs.byteplus.com/en/docs/modelark/seedance-2-6 (references, drafts, faces, edits)", "https://docs.byteplus.com/en/docs/ModelArk/1330310 (ids, length, sizes)", "https://docs.byteplus.com/en/docs/ModelArk/1544106 (prices)", "https://docs.byteplus.com/en/docs/modelark/seedance-2-5-prompt-guide (prompt rules)"]
model: seedance
vendor: ByteDance
version: "2.5 and 2.6"
status: current
volatile_claims: ["IDs dreamina-seedance-2-5-260628 and dreamina-seedance-2-6-261215", "USD per second, 16:9, no input video: 2.5 at 0.103, 0.231, 0.569, 0.914; 2.6 at 0.253, 0.622, 1.011", "2.6 flash listed with a price, not callable on 2026-12-22", "no seed on 2.x"]
---

# Seedance 2.5 and 2.6 model card

## Numbers

| Id | Length and size | Pictures, videos, audio | USD per second |
|---|---|---|---|
| `dreamina-seedance-2-5-260628` (compiled) | 4-30 s; 480p, 720p, 1080p, 4K; draft mode | 30, 10, 10 | 0.103, 0.231, 0.569, 0.914 |
| `dreamina-seedance-2-6-261215` | 4-30 s; 720p, 1080p, 4K | 30, 10, 10 | 0.253, 0.622, 1.011 |
| `dreamina-seedance-2-5-flash-261115` | 4-30 s; 480p, 720p | 10, 5, 5 | 0.07, 0.15 |
| `dreamina-seedance-2-0-260128` | 4-15 s; 480p to 4K | 9, 3, 3 | 0.07, 0.15, 0.37, 0.78 |

- For 2.6 change `model` in the settings file. No board had tested 2.6 on 2026-12-22, and it has no 480p.
- Draft mode (2.5): a 480p draft, then the final at 1080p or 4K from its id within 14 days.
- Prices are for 16:9 without input video; input video raises them. `duration` -1 lets the model choose. 16:9, 4:3, 1:1, 3:4, 9:16, 21:9, `adaptive`. 24 fps. `generate_audio` is on by default. No seed, no negative field.
- Uploads with real human faces are refused. Use earlier outputs of your own account, the platform's digital characters, or authorised assets.

## Rules

- Order: subject, action, place, style, camera or cuts, sound.
- References: `Girl @Image 1 pushes the door open` (space before the number). Say what to take from each and what not. A voice: `Image 1 depicts John and uses the voice timbre from Audio 1.`
- Shots: `Shot 1:` lines, or ranges in whole seconds without gaps. A second is the smallest unit, so timed beats are not compiled.
- Marks: `{}` for dialogue, `<>` for sound effects, `()` for music. Name the language before a line that is not Chinese; the compiler writes `in English`, change it for another language.
- `No subtitles` and `No BGM` work as plain sentences.
- A long take can be asked for by name: `one-shot`, `long take`.
- A first or last frame set by `role` locks the aspect ratio and excludes other references. Named in the prompt (`Image 1 is the first frame`) it goes with other references but is matched loosely.
- Editing: `ratio` adaptive, `duration` -1, a source of 4-30 s, and a plain verb (add, remove, replace). Extending: `ratio` adaptive, mov in and out.
- A clay-model video works as a motion and camera reference.
- An edit that keeps missing a look: `kb show worked-examples`.

## Pitfalls

- Tone notes after a line can bring up subtitles; so does a reference video that has them. Put the manner before the line.
- More than about 8 people from pictures, or 5 from videos, gets unstable.

## Verify

- Every line is spoken once, in the right language. Re-check the price before a paid render.

## Compile

```json
{"model_id": "dreamina-seedance-2-5-260628", "durations_s": [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30], "aspect_ratios": ["16:9", "4:3", "1:1", "3:4", "9:16", "21:9"], "resolutions": ["480p", "720p", "1080p", "4k"], "max_words": 1000, "order": ["subject", "action", "context", "light", "style", "camera", "audio"], "dialogue": "{name} says{tone_clause} in English {{{line}}}", "audio": "<{sound}>", "layout": "{main} Music ({music})", "empty": "none, no BGM", "timestamp": "Shot {n}:", "max_reference_images": 30, "max_reference_videos": 10, "ref_tag": "@Image {n}", "negative_prompt": "inline", "negative_terms": "Avoid generating any text, subtitles or watermark.", "seed": false, "param_names": {"duration": "duration", "aspect": "ratio", "refs": "reference_images", "ref_videos": "reference_videos"}, "usd_per_s": {"480p": 0.103, "720p": 0.231, "1080p": 0.569, "4k": 0.914}}
```
