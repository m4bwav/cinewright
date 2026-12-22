---
title: Kling 4.0 model card
slug: kling-4
summary: Kuaishou Kling 4.0: 3-30 s in one take or several shots, 720p to 4K and HDR, sound always on, 10 pictures, 5 videos, 7 elements, 3 voices; with 4.0 Flash and 4.5 Preview.
tags: [model-card, kling, kuaishou, hosted, audio, multi-shot, references, hdr]
last_checked: 2026-12-22
sources: ["https://kling.ai/document-api/api/video/4-0/video-omni.md (length, sizes, HDR, prompt limit, references)", "https://kling.ai/document-api/guides/capability-map/video.md (ids; Flash and 4.5 Preview limits)", "https://kling.ai/document-api/pricing/base/video.md (prices)", "https://kling.ai/document-api/updates/api.md (dates)", "https://kling.ai/document-api/api/usage-guide/kling-4-0.md (stereo, shot-splitting)", "https://kling.ai/document-api/api/usage-guide/kling-4-0-prompt-guide.md (prompt rules)"]
model: kling
vendor: Kuaishou
version: "4.0"
status: current
volatile_claims: ["IDs kling-4.0, kling-4.0-flash, kling-4.5-preview (beta)", "3-30 s, 4K and HDR on 4.0 only", "USD 0.157, 0.235, 0.549 per second without input video", "video extension announced, not out"]
---

# Kling 4.0 model card

## Numbers

- API since 2026-10-28. Paths `/text-to-video/kling-4.0`, `/image-to-video/kling-4.0` (first, middle, last frame) and `/omni-video/kling-4.0`, the only one that takes reference pictures, videos, elements and voices.
- 3-30 s, whole seconds, 10 by default, 24 fps. 720p, 1080p (default), 4K; 10-bit HDR at 1080p and 4K (`settings.dynamic_range`).
- Stereo sound is always made. No seed, no negative field. 26,000 English characters.
- References: 10 pictures, 5 videos (3-30 s each, 30 s together), 7 elements (3 of them from video), 3 voices; 15 in all.
- USD per second: 0.157 at 720p, 0.235 at 1080p, 0.549 at 4K; HDR adds 0.047 or 0.078. With a video in the input the rate is 0.094, 0.141, 0.329, but the input counts too: twice the output length, or input plus output when the input is longer.

| Also sold | Use it for | Limits |
|---|---|---|
| `kling-4.0-flash` | cheap tries with references | 3-20 s, 720p, USD 0.094, first frame only, no voices |
| `kling-4.5-preview`, beta | 30-45 s from text or first and last frame | 480p at 0.066, 1080p at 0.246, no references; a 480p draft becomes 1080p within 14 days |

## Rules

- Order: what each input is for, place and look, the events in time, then sound.
- Give every input a role and say what must not carry over: `@Image1 defines the scene. Preserve its layout and light.` The model guesses the role of an input you leave unnamed.
- Kling cuts by itself (smart shot-splitting is on and cannot be switched off). A single card is compiled with `One continuous shot, no cuts.`
- Several shots: one time range each, `0-4s:`, with picture, action, feeling and camera in it.
- Dialogue: the manner first, then the line in quotes, in the language to be spoken: `Maren says quietly: "Last one."` One speaker at a time; say that the others listen.
- Kling adds subtitles and music unless told not to. The compiler writes `No subtitles.` and, for a card without `music`, `no background music`.
- To change a clip write `Edit @Video1`. `Reference @Video1` makes a new clip that borrows from it.
- A returning voice: bind it to the character's element, or pass it as a voice (5-30 s of one clean speaker).

## Pitfalls

- Mood words ("premium feel") get guessed at. Name the light, the material and the action you would see.
- A storyboard picture can bleed grid lines and captions into the film: ask for finished frames.
- Music and effects cannot be uploaded; describe them.

## Verify

- Count the cuts in a one-take card. Before a paid render re-check the price.

## Compile

```json
{"model_id": "kling-4.0", "durations_s": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30], "aspect_ratios": ["16:9", "9:16", "1:1", "21:9", "4:3", "3:4"], "resolutions": ["720p", "1080p", "4k"], "max_words": 1000, "max_chars": 26000, "order": ["subject", "context", "style", "light", "camera", "action", "audio"], "dialogue": "{name} says{tone_clause}: \"{line}\"", "audio": "{sound}", "layout": "{main} Music: {music}", "empty": "no background music.", "timestamp": "{start_s}-{end_s}s:", "single_shot": "One continuous shot, no cuts.", "beat_stamp": "{t0}-{t1} seconds:", "beats_lead": "Beats:", "max_reference_images": 10, "max_reference_videos": 5, "ref_tag": "@Image{n}", "negative_prompt": "inline", "negative_terms": "No subtitles.", "seed": false, "param_names": {"duration": "duration", "aspect": "aspect_ratio", "refs": "refer_image", "ref_videos": "feature_video"}, "usd_per_s": {"720p": 0.157, "1080p": 0.235, "4k": 0.549}}
```
