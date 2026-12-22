---
title: LTX-2.5 adapters
slug: ltx-adapters
summary: Which LTX-2.5 adapter steers a shot while it is generated (depth, edges, pose, drawn paths, a cast sheet, borrowed motion), what to feed it, and which ones still need LTX-2.3.
tags: [ltx, adapter, ic-lora, control, local]
last_checked: 2026-12-22
sources: ["https://docs.ltx.io/open-source-model/integration-tools/ic-lo-ra-adapters", "https://docs.ltx.io/open-source-model/usage-guides/ic-lo-ra", "https://docs.ltx.io/open-source-model/feature-guides/structural-control/union-control", "https://docs.ltx.io/open-source-model/feature-guides/structural-control/motion-control", "https://docs.ltx.io/open-source-model/reference/workflow-asset-compatibility", "https://docs.ltx.io/open-source-model/usage-guides/lo-ra"]
volatile_claims: ["which adapters run on LTX-2.5 and which only on 2.3", "Union Control and Motion Control for 2.5 load a 2.3 file"]
---

# LTX-2.5 adapters

Read from the maker's pages; none run here. An adapter (the maker says IC-LoRA) takes a second input beside the prompt. Pick by what you already have.

| You have | Adapter | What to know |
|---|---|---|
| a clip whose structure must stay | Union Control | depth for places, edges for buildings and products, pose for bodies; size, length and frame rate follow the clip |
| a still and a path in mind | Motion Control | draw 3 or 4 points per track on the opening frame, several tracks at once; one stage, so no 2x upscale |
| a cast, props and a place | Ingredients | one sheet on black, sent as a still video; the prompt has two parts: `Reference sheet: <panels> / Generated video: <action>` |
| a driving clip and a still with the look | Motion Transfer | add a caption of the motion; 2.5 files only |
| a grey playblast | Layout to Render | entry layout-to-render (cinewright-sets) |
| a finished clip that needs a matte, an empty plate, night, HDR, detail or a wider frame | Alpha Gen, Clean Plate, Day to Night, SDR to HDR, Refine Details, In-Outpainting | entry finishing-models (cinewright-finish) |
| damaged footage | Deblur, Decompression, Colorization, Restore | feed the clip as it is; some want a trigger word first, such as `DEBLUR` or `COLORIZE` |
| a place that needs rain, a river, splashes | Water Simulation | trigger `ADD WATER` |

## Rules

- Load exactly the file that the workflow names. The 2.5 workflows for Union Control, Motion Control and In-Outpainting use a 2.3 adapter on purpose; for every other 2.3 adapter, its card alone does not promise that it works on 2.5.
- Prompt the look and the subject, never the structure the second input already gives: "a knight in silver armor walks through a misty forest", not the steps.
- Strength 1.0 follows the control closely, 0.5 to 0.8 leaves room. A mask can limit it to a region or to the first seconds (`attention_mask`).
- A plain style LoRA has no slot in the templates: put one `LoraLoaderModelOnly` after the shared model output and feed both stages from it. Beside a control adapter start at 0.5 to 0.8.
- Only on LTX-2.3: Dub-It (new lip-synced words in an existing clip, one speaker), Relight (new sun direction), Foley (sound for a silent clip).

## Pitfalls

- Sudden turns in a drawn path look unnatural. Keep it a path that the object could travel.
- Depth says little when everything stands at the same distance; edges pick up noise on fur and leaves; pose fails in close-ups and when bodies cover each other.

## Verify

- Look at the control clip first (depth, edges, skeleton or `tracks_preview`): an error there is in the shot too. Then play the result beside it.

Related: [ltx-2](ltx-2.md) for sizes, prompt form and licence.
