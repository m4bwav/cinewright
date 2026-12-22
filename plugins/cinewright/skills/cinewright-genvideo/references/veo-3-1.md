---
title: Veo 3.1 model card
slug: veo-3-1
summary: Google Veo 3.1 on Google Cloud only: 4/6/8 s, 720p-4k, 16:9 or 9:16, 24 fps, audio, 3 asset refs (8 s), timestamp blocks, $0.40/s; the Gemini API shut its previews down on 2026-10-22.
tags: [model-card, veo, google, hosted, audio]
last_checked: 2026-12-22
sources: ["https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate (ids, length, sizes, quota)", "https://cloud.google.com/model-garden/pricing (prices)", "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions (retirement)", "https://aistudio.google.com/docs/deprecations (shutdown of the previews)", "https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1 (prompt rules)"]
model: veo
vendor: Google
version: "3.1"
status: current
volatile_claims: ["Google Cloud IDs retire 2027-05-04 or later", "no Veo in the Gemini API since 2026-10-22, replacement gemini-omni-1.2-flash", "fixed quota or provisioned throughput, no pay-as-you-go listed", "3 asset refs, 8 s only", "$0.40/s with audio, $0.20 without (720p, 1080p)"]
---

# Veo 3.1 model card

## Numbers

- Google Cloud (the former Vertex AI), GA since 2025-11-17: `veo-3.1-generate-001`, and `veo-3.1-fast-generate-001` without 4k. The model page lists fixed quota (50 requests a minute, us-central1) and provisioned throughput, not pay-as-you-go: check your access before you plan on it.
- With a Gemini API key only, use `omni` ([gemini-omni](gemini-omni.md)): the Veo previews there are shut down.
- 4, 6 or 8 s; refs, 1080p and 4k force 8 s. 720p (default), 1080p, 4k. 16:9 or 9:16. 24 fps.
- Prompt cap 1,024 tokens; cinewright warns past 250 words (its own default).
- Up to 3 `asset` refs (one person or product each); no `style` refs.
- First and last frame: `image` plus `lastFrame`. Extend: +7 s per call.
- `seed` uint32: repeatable, not deterministic. $0.40/s with audio ($0.60 at 4k), $0.20 without ($0.40 at 4k). Fast with audio: $0.10 at 720p, $0.12 at 1080p and, though the model page lists no 4k for it, $0.30 at 4k.

## Rules

- Order: cinematography, subject, action, context, style; audio in its own sentences.
- Dialogue: `The detective says: Your story has holes.` (colon, no quotes). Ambience `Ambient noise: ...`, effects `SFX: ...`.
- Several shots in one 8 s generation: `[00:00-00:02] ...` blocks (`compile --sequence`).
- Exclusions go in `negativePrompt` (Vertex) as nouns, never "no X"; in the prompt, describe what is there.

## Pitfalls

- Burnt-in subtitles: no documented fix; colon dialogue and `subtitles, captions` in `negativePrompt` (unverified).
- Extend loses the voice unless speech is in the last second.

## Notes

- 2026-12-22: model page and shutdown table read again; the page names English as the only prompt language. Prices read on the Google Cloud price page.
- 2026-10-03: Veo keeps extend and last frame. Guides differ on dialogue quotes; the colon form stays.

## Compile

```json
{"model_id": "veo-3.1-generate-001", "durations_s": [4, 6, 8], "aspect_ratios": ["16:9", "9:16"], "resolutions": ["720p", "1080p", "4k"], "resolution_duration_s": {"1080p": 8, "4k": 8}, "max_words": 250, "order": ["camera", "subject", "action", "context", "light", "style", "audio"], "dialogue": "{name} says{tone_clause}: {line}", "audio": "Ambient noise: {sound}", "timestamp": "[{start}-{end}]", "max_reference_images": 3, "reference_duration_s": 8, "negative_prompt": "field", "negative_terms": "subtitles, captions, on-screen text", "seed": true, "usd_per_s": {"720p": 0.4, "1080p": 0.4, "4k": 0.6}}
```
