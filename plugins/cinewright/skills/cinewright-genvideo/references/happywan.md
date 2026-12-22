---
title: HappyWan model card
slug: happywan
summary: Alibaba HappyWan: 2-45 s, 480p to 1080p from $0.05 a second, 50 pictures, 10 videos and 10 audio clips as references, extends both ways; the prime version adds 4K and HDR.
tags: [model-card, happywan, wan, alibaba, hosted, audio, multi-shot, references, extend]
last_checked: 2026-12-22
sources: ["https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-api-reference (ids, length, sizes, references, prompt limit)", "https://www.alibabacloud.com/help/en/model-studio/happywan-guide (HDR, extension)", "https://www.alibabacloud.com/help/en/model-studio/model-pricing (prices)", "https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-prompt-guide (prompt rules)"]
model: happywan
vendor: Alibaba
version: "unnumbered, December 2026"
status: current
volatile_claims: ["IDs happywan, happywan-prime, happywan-prime-us", "2-45 s; 480P, 720P, 1080P, and 4K on prime only", "USD 0.05, 0.10, 0.20 per second (Singapore)", "hosted only, no open weights"]
---

# HappyWan model card

## Numbers

- `happywan`; `happywan-prime` is faster and adds 4K (10-bit) and HDR at 4K. Hosted only: the open Wan is still 2.2 (card `wan-2-2`).
- 2-45 s, whole seconds; -1, the default, lets the model choose. 480P, 720P, 1080P (default). 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 or `adaptive` (default). 24 fps.
- Sound on by default (`audio`), same price without it. No seed, no negative field. 25,000 characters.
- References: 50 pictures, 10 videos, 10 audio clips (45 s together per type), 70 in all. First and last frame cannot be mixed with references.
- USD per second in Singapore: 0.05, 0.10, 0.20 at 480P, 720P, 1080P. Prime 0.068, 0.14, 0.28, 0.51 at 4K, 0.59 in 4K HDR. Input video is billed too.
- Calls go to your workspace's own address; a result link lives 24 hours. `return_last_frame` gives a clean last picture for the next clip.

## Rules

- Order: one sentence of overview, what each reference is for, the setting and people with everything that holds throughout, then the shots.
- Number inputs in upload order (`@Image1`) and say what to keep and what to ignore from each.
- Shots: `Shot 1 (00:00-00:06):`, no gaps between ranges. Too little in a range and the model invents; too much and it speeds up speech or drops lines.
- Dialogue: speaker and manner right before the quoted line: `The girl says softly, "Come with me."` Sound effects in braces, `{a low rumble of thunder}`. Sighs and sobs in angle brackets inside the line, `"<sobbing> I'm fine."`
- Plain exclusions work: `No subtitles`, `No cuts`, `No background music`. The compiler writes the first and, without a `music` field, the last.
- Leave seconds without speech; crowded dialogue makes the acting rush.
- `reference_task_type` is `auto` unless you edit or extend. An edit needs `ratio` adaptive and `duration` -1. An extension runs forward, backward or both.
- A clay or grey blockout works as a camera and layout reference.

## Pitfalls

- The API wants `480P` in capitals; the settings file says `480p`.
- Without `duration` and `ratio` the model picks both.

## Verify

- Every quoted line is spoken once, by the right person. The length matches the card, since -1 is the default.

## Compile

```json
{"model_id": "happywan", "durations_s": [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45], "aspect_ratios": ["16:9", "9:16", "21:9", "4:3", "3:4", "1:1"], "resolutions": ["480p", "720p", "1080p"], "max_words": 1000, "max_chars": 25000, "order": ["style", "context", "subject", "light", "action", "camera", "audio"], "dialogue": "{name} says{tone_clause}, \"{line}\"", "audio": "{{{sound}}}", "layout": "{main} Music: {music}", "empty": "no background music.", "timestamp": "Shot {n} ({start}-{end}):", "sequence_head": ["style", "context", "people", "sun"], "sequence_block": ["staging", "action", "camera", "key", "audio"], "single_shot": "One continuous shot, no cuts.", "beat_stamp": "{t0}-{t1}s:", "max_reference_images": 50, "max_reference_videos": 10, "ref_tag": "@Image{n}", "negative_prompt": "inline", "negative_terms": "No subtitles.", "seed": false, "param_names": {"duration": "duration", "aspect": "ratio", "resolution": "resolution", "refs": "reference_image", "ref_videos": "reference_video"}, "usd_per_s": {"480p": 0.05, "720p": 0.1, "1080p": 0.2}}
```
