---
title: PixVerse V7 model card
slug: pixverse-v7
summary: PixVerse V7: 3-60 s in one generation, 480p to 2K, eight aspects, a seed, sound behind a switch, 30 pictures, 5 videos and 5 audio clips as references; 1080p at $0.142 a second.
tags: [model-card, pixverse, hosted, audio, multi-shot, references, seed]
last_checked: 2026-12-22
sources: ["https://docs.platform.pixverse.ai/text-to-video-13016634e0.md (length, sizes, seed, sound)", "https://docs.platform.pixverse.ai/reference-to-video-fusion-43051214e0.md (references)", "https://docs.platform.pixverse.ai/pixverse-api-pricing-2394995m0.md (prices)", "https://docs.platform.pixverse.ai/first-and-last-frame-video-43051213e0.md (V7 not listed)", "https://docs.dev.runwayml.com/guides/models.md (2,048 bytes)", "https://pixverse.ai/en/blog/pixverse-v7-prompt-guide (date, prompt rules)", "https://runware.ai/docs/models/pixverse-v7/guides/dialogue-and-audio (dialogue)"]
model: pixverse
vendor: PixVerse
version: "7"
status: current
volatile_claims: ["ID v7; 3-60 s; 480p, 720p, 1080p, 2k", "USD 0.036, 0.071, 0.142, 0.267 per second", "no last frame and no extension on V7"]
---

# PixVerse V7 model card

## Numbers

- Guide dated 2026-12-13. API `model: v7`. 3-60 s, whole seconds.
- 480p, 720p, 1080p, `2k` (write it lower case). 16:9, 9:16, 4:3, 3:4, 1:1, 2:3, 3:2, 21:9. Seed 0 to 2147483647.
- Sound: set `generate_audio_switch: true`, at the same price. PixVerse promises sound only with it, and the settings file cannot carry it: add it by hand.
- Start frame, but no end frame and no extension. References: 30 pictures, 5 videos, 5 audio clips (3-30 s each, 30 s together per type); audio alone is allowed.
- USD per second: 0.036 at 480p, 0.071 at 720p, 0.142 at 1080p, 0.267 at 2K. Seconds of input video are billed too.
- Prompt limit: PixVerse states none for V7. Runway, which resells it, allows 2,048 bytes, and the compiler warns there.
- PixVerse's overview page says 1-60 s and no request from audio alone. The endpoint pages, followed here, say otherwise.

## Rules

- Order: format and idea in one sentence, which reference decides what, people and props that stay the same, the events by time, the camera's route, sound, what to leave out.
- Time ranges must add up to the length: `0-3 s: Start low outside the doorway.` They guide, they do not cut to the frame.
- For one take write `exactly one uninterrupted camera take`, time the phases of that one move, and give the camera a route it could really travel.
- A reference is called by its `ref_name`, letter for letter, and a space must follow the name: `@image1 `. The compiler leaves that space.
- One reference per person and per thing. If a face drifts, cut the cast first.
- Several speakers: give each a place in the frame, a look and a quoted line, in speaking order. Say that whoever is not speaking listens with closed lips.
- Say what happens after the line, so that the seconds left have an action.
- Replacing something in a clip: name what may change, then what must survive.

## Pitfalls

- A beat that comes early or late: give it a visible wind-up and less to do in the ranges around it.
- "Dynamic camera" says nothing. Write height, side, distance and where it ends.

## Verify

- `ffprobe` shows an audio stream. If not, the switch was off.
- Check timed beats and lettering at playback size.

## Compile

```json
{"model_id": "v7", "durations_s": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60], "aspect_ratios": ["16:9", "9:16", "4:3", "3:4", "1:1", "2:3", "3:2", "21:9"], "resolutions": ["480p", "720p", "1080p", "2k"], "max_words": 330, "max_chars": 2048, "order": ["style", "subject", "context", "light", "action", "camera", "audio"], "dialogue": "{name} says{tone_clause}: \"{line}\"", "audio": "Audio: {sound}", "layout": "{main} Music: {music}", "empty": "no background music.", "timestamp": "{start_s}-{end_s} s:", "single_shot": "Exactly one uninterrupted camera take.", "beat_stamp": "{t0}-{t1} s:", "max_reference_images": 30, "max_reference_videos": 5, "ref_tag": "@image{n} ", "negative_prompt": "inline", "negative_terms": "No subtitles.", "seed": true, "param_names": {"duration": "duration", "aspect": "aspect_ratio", "resolution": "quality", "refs": "image_references", "ref_videos": "video_references"}, "usd_per_s": {"480p": 0.036, "720p": 0.071, "1080p": 0.142, "2k": 0.267}}
```
