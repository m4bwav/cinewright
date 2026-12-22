---
title: Muse Video 2 model card
slug: muse-video-2
summary: Meta Muse Video 2.0: 4-30 s at 720p with sound always, 20 pictures, 5 videos and 5 voice clips as references, continues a clip; first on two video boards in December 2026.
tags: [model-card, muse, meta, hosted, audio, multi-shot, references, extend]
last_checked: 2026-12-22
sources: ["https://dev.meta.ai/docs/muse-video.md (id, length, sizes, references, refusals)", "https://dev.meta.ai/docs/api-reference/videos/schemas.md (prompt limit)", "https://dev.meta.ai/docs/pricing-rate-limits.md (price)", "https://dev.meta.ai/docs/skills/muse-video-2-guide.md (practice)", "https://dev.meta.ai/docs/cookbook/keep-characters-on-model.md (sheets)", "https://docs.dev.runwayml.com/changelog.md (date)"]
model: muse
vendor: Meta
version: "2.0"
status: current
volatile_claims: ["ID muse-video-2.0; 4-30 s; 720p only", "USD 0.08 per second of output, and per second of input video", "first on the text-to-video boards of Artificial Analysis and Arena, read 2026-12-22"]
---

# Muse Video 2 model card

## Numbers

- On sale since 2026-12-16 (Runway's change log; Meta's pages give no date). `muse-video-2.0`, `POST /v1/videos` at `https://api.meta.ai/v1`.
- 4-30 s, whole seconds, 10 by default, or `auto`. 720p only. 16:9, 9:16, 1:1, 4:3, 3:4, 21:9. 24 fps. Sound is always made.
- References: 20 pictures, 5 videos (4 s or more each, 30 s together, exact output size, 24 fps), 5 audio clips. `previous_video` continues a clip.
- No seed, no negative field. Prompt up to 32,000 characters.
- USD 0.08 per second of output and per second of video you send in.
- Famous people and studio characters are refused. A finished video is kept 30 days.

## Rules

- Say what each input is for. A person at first mention: `Maya from @Image1`, then the name alone. Tags are case-sensitive and count per type. End a long prompt with a `References:` list.
- Send a sheet, not one photo: front, side, back, and the face close when it matters. Pictures beat words when the two disagree.
- A place picture needs its job said: `The whole scene takes place in @Image4`. Else it turns up as a poster on a wall.
- About 10 s gives the best quality and follows the prompt best. For longer takes, repairs and extensions: entry `long-generations`.
- Several shots: `Shot by shot:` and a numbered list. Name every held prop, and at each shot what has changed.
- A voice: name speaker, sample and exact line together: `Maya from @Image1 speaks with the voice of @Audio1 and says, "Welcome back."` 10-12 s of one clean speaker, and no adjectives for the voice. To copy a finished line as it is: cinewright-voice, `picture-to-voice`.
- Characters may talk unasked: in a card without dialogue put `no speech` in `sound`. The compiler writes `no music` for a card without `music`; it is sometimes ignored, so lay the real track in the mix.
- A dark or high-contrast look gets extra fill light. Lock it with a key frame from an image model.
- Editing: `restyle @Video1, do not continue it`, one plain change. Stacked "keep everything 100%" wording can return the clip unchanged.

## Pitfalls

- Above about 12 people faces change; from about 15 people go missing or double. Keep to 10 or fewer different references when details matter.
- Production notes in the prompt ("title goes here") are drawn into the film.
- Two similar voices in one clip blend. One speaker per clip.
- 720p is the ceiling: for a larger master use another model or upscale in the finish.

## Verify

- Count cuts, people and spoken lines against the card. On a clip of 20 s or more watch the second half on its own.

## Compile

```json
{"model_id": "muse-video-2.0", "durations_s": [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30], "aspect_ratios": ["16:9", "9:16", "1:1", "4:3", "3:4", "21:9"], "resolutions": ["720p"], "max_words": 700, "max_chars": 32000, "order": ["style", "subject", "context", "camera", "action", "light", "audio"], "dialogue": "{name} says{tone_clause}, \"{line}\"", "audio": "Natural sounds: {sound}", "layout": "{main} Music: {music}", "empty": "no music.", "timestamp": "Shot by shot:\n1.", "timestamp_next": "{n}.", "sequence_head": ["style", "people", "context", "sun"], "single_shot": "One continuous shot, no cuts.", "max_reference_images": 20, "max_reference_videos": 5, "ref_tag": "from @Image{n}", "negative_prompt": "none", "seed": false, "param_names": {"duration": "duration", "aspect": "ratio", "refs": "reference_images", "ref_videos": "reference_videos"}, "usd_per_s": {"720p": 0.08}}
```
