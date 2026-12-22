---
title: One long generation (20 to 60 s)
slug: long-generations
summary: Using one 20-60 s generation: longest take per model, when to split, how to repair a weak second half, extend a clip and join the parts. About 10 s is still the best length.
tags: [long-take, multi-shot, extend, repair, dialogue, hosted]
last_checked: 2026-12-22
sources: ["https://dev.meta.ai/docs/skills/muse-video-2-guide.md", "https://dev.meta.ai/docs/cookbook/keep-characters-on-model.md", "https://kling.ai/document-api/guides/capability-map/video.md", "https://docs.platform.pixverse.ai/text-to-video-13016634e0.md", "https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-api-reference", "https://docs.byteplus.com/en/docs/modelark/seedance-2-6"]
---

# One long generation (20 to 60 s)

The working rules are Meta's published practice for Muse Video 2. No other vendor has published such a test: start from the same rules there and note what differs. For chains on local H3 see [h3-long-takes](h3-long-takes.md).

## Numbers

| Longest single generation, 2026-12 | Models |
|---|---|
| 60 s | PixVerse V7 |
| 45 s | HappyWan, Kling 4.5 Preview |
| 30 s | Kling 4.0, Seedance 2.5 and 2.6, Muse Video 2 |
| 20 s | Kling 4.0 Flash, LTX-2.5 |
| 15 s | MiniMax H3, SANA-Video, Kling 3.0, Gemini Omni (30 s with extensions) |
| 10 s or less | Runway Gen-4.5, Luma Ray 3.2, Veo 3.1, Wan 2.2 |

- About 10 s gives the best picture and follows the prompt best.

## Rules

- Choose by content:

| You need | Do this |
|---|---|
| up to 12 s | one take |
| 13-29 s without dialogue | one take; cutting it into pieces tends to look worse |
| 13-29 s with dialogue, or about 30 s | one take, review, repair the second half if needed |
| more than 30 s | an opening of 20-30 s, then extensions of 8-10 s |

- A long take suits one action with few beats. With a detailed script it drops shots, adds cuts and changes the order: split that into pieces of about 10 s that end on a cut.
- Write `one continuous shot, no cuts` and count the cuts. From about 20 s a jump cut can slip in.
- Fast cutting: at 1.5 s a shot, about 16 shots in one request at most.
- `--sequence` fills a generation up to the model's maximum. On a 30-60 s model name the cards of one piece (`--card 1A --card 1B`), or the whole scene lands in one request.
- At the start of each shot name every held prop and what has changed.

Repair the end and keep the beginning:

1. Cut at a pause in the sound: a breath, a gap between sentences.
2. Generate only the rest, as an extension of the part you keep, with the same words and the same sheets. Two takes if the budget allows.
3. Keep the repair only if it is clearly better: no jump or replay at the join, no cut-off sentence, no step in loudness.

Extend a clip:

- Send the previous clip itself. Its last frame is one still picture; the clip carries sound, faces and place.
- Send the character sheets with every extension. For a person who returns later add a sharp frame from their last scene.
- Start with `Continue seamlessly` or `Hard cut to`, and call the old clip "the previous video".
- Few long extensions beat many short ones: each handover dulls the sound and shifts the colour.
- Plan ahead: what a later scene needs must already be in the first clip.

## Pitfalls

- Music rarely survives a join. Ask for none and lay one track under the finished cut.
- A new speaker can inherit the last one's voice. Strip the sound from the previous clip before you send it.

## Verify

- Watch the second half on its own: every line spoken once, hands still holding what they held, dark scenes still dark.
- At each join: same colour standard, same aspect, a crossfade of about 10 ms in the sound.
