---
title: Luma Ray3.2 model card
slug: luma-ray-3-2
summary: Luma ray-3.2: 5 or 10 s, 360p-1080p, six aspects, HDR and EXR, up to 64 pinned pictures along the clip, no audio, about 100 words, present-tense mid-action verbs, priced in credits.
tags: [model-card, luma, ray, hosted, silent, hdr]
last_checked: 2026-12-22
sources: ["https://docs.agents.lumalabs.ai/guides/videos/generation", "https://docs.agents.lumalabs.ai/guides/model", "https://lumalabs.ai/ray", "https://docs.agents.lumalabs.ai/guides/pricing", "https://web.archive.org/web/20260517181538/https://lumalabs.ai/learning-center/articles/luma-video-models-field-guide"]
model: luma
vendor: Luma AI
version: "Ray3.2"
status: current
volatile_claims: ["ray-3.2 is the only Luma video model in the API", "5 s or 10 s, 360p-1080p, no 4k, no audio", "10 s refuses HDR, loop and start or end frame, and takes keyframes", "credits per clip"]
---

# Luma Ray3.2 model card

## Numbers

- `ray-3.2` (Luma Agents API, `type: "video"`; edits `"video_edit"`, new shape `"video_reframe"`). It is still the only video model there (2026-12-22); Luma has a migration guide from the older Ray models.
- `5s` or `10s`. 360p (draft), 540p, 720p, 1080p. 9:16, 3:4, 1:1, 4:3, 16:9, 21:9.
- 5 s: `start_frame`, `end_frame` (a picture, or a generation id to extend by one 5 s block), loop, HDR at 720p or 1080p, EXR (ACES2065-1) with HDR.
- 10 s refuses all of those. To steer it, pin pictures along the clip: `keyframes` (1 to 64) with `keyframe_indexes`, the output frame of each (0 to 120 for 5 s, 0 to 240 for 10 s). Not together with `start_frame`, `end_frame` or loop.
- No audio. No seed or negative prompt documented. Prompt 1-6,000 characters.
- Prices are credits; what a credit costs depends on your plan. Per 5 s and 10 s: 360p 20 and 60, 540p 50 and 150, 720p 100 and 300, 1080p 400 and 1200. HDR doubles a 5 s clip, HDR with EXR triples it. One 10 s clip costs three times a 5 s clip, so ask for 5 s unless the move needs more.

## Rules

- About 100 words, present tense, mid-action verbs: "running", never "begins to run".
- Subject and action first, then a secondary consequence (dust, fabric, reflections), one named camera move, then light.
- Positive only: negatives work against you. Skip empty praise words ("beautiful", "vibrant").
- With keyframes, describe only what changes.

## Pitfalls

- cinewright prompts carry identity, wardrobe and place, so they run past 100 words: the compiler warns; cut context first, never identity.
- Dialogue and sound are dropped with a warning: record and mix them.

## Verify

- Re-check the volatile claims and price before a paid render.

## Compile

```json
{"model_id": "ray-3.2", "durations_s": [5, 10], "aspect_ratios": ["9:16", "3:4", "1:1", "4:3", "16:9", "21:9"], "resolutions": ["360p", "540p", "720p", "1080p"], "max_words": 100, "order": ["subject", "action", "context", "camera", "light", "style"], "dialogue": "", "audio": "", "max_reference_images": 0, "negative_prompt": "none", "seed": false, "param_names": {"aspect": "aspect_ratio", "duration": "duration", "refs": null}, "duration_format": "{d}s"}
```
