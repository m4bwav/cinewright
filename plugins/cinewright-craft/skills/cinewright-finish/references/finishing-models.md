---
title: Finishing models
slug: finishing-models
summary: Models that do one finishing job on a finished clip (matte, empty plate, HDR, night, detail, wider frame): the LTX-2.5 adapters and hosted versions, with limits, prices and licence.
tags: [finish, vfx, matte, clean-plate, hdr, upscale, ltx]
last_checked: 2026-12-22
sources: ["https://docs.ltx.io/open-source-model/vfx-post-production/overview", "https://huggingface.co/Lightricks (LTX-2.5-22b-IC-LoRA Alpha-Gen, Clean-Plate, SDR-To-HDR, Day-To-Night, Refine-Details; LTX-2.3 In-Outpainting)", "https://docs.ltx.io/pricing, 2026-12-22", "https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x", "https://docs.dev.runwayml.com/api (video_to_hdr)", "MTVEdit-Bench, arXiv:2612.20174, 2026-12-12"]
volatile_claims: ["LTX-2.5 adapter list, frame limits and hosted prices", "Runway Ruby keeps the source pixels when it makes HDR"]
---

# Finishing models

Read from the makers' pages; none run here yet. Try one shot before a scene.

## Rules

- Reach for one when a filter, a crop or a mask cannot do the job. Most of them draw every pixel again.
- Keep generative passes few and start each from the master, never from the last pass. Quality falls from edit to edit (darker picture, growing artifacts), even when the model is told to change nothing.
- The LTX-2.5 adapters run on the distilled model at strength 1.0. Pad, never stretch, to sides divisible by 32, and trim to 8k+1 frames.

| Job | Adapter | What to know |
|---|---|---|
| matte with soft edges | Alpha Gen 0.9 | empty prompt and no mask: it picks the subject itself; 1920x1088 and 145 frames at most, longer clips leak picture into the matte |
| empty plate | Clean Plate 1.0 | a moving camera is fine; describe the empty place, not "remove the man", and name what must go in the negative prompt; fails when the subject fills the frame |
| SDR to HDR | SDR To HDR 1.0 | no prompt; pass `--input-colorspace srgb_gamma` for ordinary files; writes ACEScg EXR frames and a 10-bit HLG file |
| day to night | Day To Night 0.9 | best at about 97 frames, 24 fps; lower the guidance if it comes out too dark |
| detail, up to 4K | Refine Details 1.0 | use its tiled graph at every size; it sharpens and does not reframe |
| wider frame, or a masked repair | LTX-2.3 In-Outpainting 0.9 | describe only the new area, or people double; for a repair, grow the mask over shadows and reflections |

- To choose what Alpha Gen cuts out, use the hosted version: rough masks on up to 5 frames point at the subject, and it returns a ProRes 4444 cutout.
- HDR from an SDR master: Runway's Ruby states that it keeps the source's own pixels and only extends light and colour, so try it first when nothing may move. A shot that must be HDR is better generated as HDR (Kling 4.0 at 1080p or 4K).
- Order stays the same: plates and mattes before the grade; detail, size and HDR last (entry upscale-and-interpolation).

## Numbers

- Hosted LTX prices per input second at 1080p: Alpha Gen 0.10 USD, Reframe 0.20, Upscale 0.08 (4K 0.30), Compositing 0.40, Shot Edit 0.17, SDR to HDR 0.20 until 2026-12-31 and 0.40 after. Runway Ruby: 0.20 USD a second up to 4 megapixels, clips up to 30 s.
- Licence: free while the company earns under 10,000,000 USD a year, and its watermark and provenance functions must stay on. The download page asks for contact details and says they may be used for marketing.

## Pitfalls

- No maker gives an identity figure. Compare a face crop before and after.

## Verify

- HDR, detail and upscale passes: lay the result over the input at the first, middle and last frame; every edge lines up.
- Matte: play the cutout over mid-grey, then over a bright colour; look at hair, gaps between limbs, and flicker.

Related: see also [mattes-and-removal](mattes-and-removal.md), [compositing-and-cleanup](compositing-and-cleanup.md), [upscale-and-interpolation](upscale-and-interpolation.md), [vertical-to-wide](vertical-to-wide.md).
