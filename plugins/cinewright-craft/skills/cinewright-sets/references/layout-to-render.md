---
title: Layout to render
slug: layout-to-render
summary: Turn a grey clay render or playblast into the finished shot: the layout clip holds camera and placement, a frame painted from its first frame holds the look, then check it against the clay.
tags: [sets, blockout, clay, playblast, layout, ltx, control]
last_checked: 2026-12-22
sources: ["https://docs.ltx.io/open-source-model/vfx-post-production/layout-to-render", "https://huggingface.co/Lightricks/LTX-2.5-22b-IC-LoRA-Layout-To-Render", "https://docs.ltx.io/pricing, 2026-12-22", "ClayBench, arXiv:2611.40848, 2026-11-30", "https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x", "https://docs.atlas.worldlabs.ai/depth-guided-generation", "https://huggingface.co/MiniMaxAI/MiniMax-H3-Image (card and LICENSE)", "https://huggingface.co/akhaliq/MiniMax-H3-Image-Fun-Controlnet-Union-2.0"]
volatile_claims: ["LTX-2.5 Layout to Render is the open model trained on clay playblasts", "hosted Layout to Render costs 0.15 to 0.30 USD per output second", "MiniMax H3 Image: 16 reference pictures, licence excludes four markets"]
---

# Layout to render

Read from the maker's pages and one benchmark; not yet run here.

## Rules

- Use it when the camera path and the blocking are already right in 3D and must survive. When only a depth, pose or edge control is at hand, use entry blockout-control.
- Route: LTX-2.5 with the Layout to Render adapter. It is trained on grey clay renders and blocky playblasts of simple shapes, so no depth or edge pass is needed.
  1. Render the layout from Blender: planned camera, 24 fps, plain grey, every moving part moving. Sides divisible by 64 (1920x1088 is the maker's known good size), length 8k+1 frames (73, 97, 121).
  2. Give the layout's first frame to an image model with the set plate and the character references, and paint the finished look onto it. Check that picture against the plan (entry set-check) before any video.
  3. The layout clip is the guide video at strength 1.0; the painted picture is the first frame. Never send the grey frame as the picture.
  4. Prompt one or two sentences of the finished shot. Leave out "clay", "3D" and the tool's name: they pull the look back to the blockout.
  5. If the look drifts late in the shot, add a painted middle or last frame made the same way.
- Compare the render with the clay before it counts as a take, moving parts first. On ClayBench three video models lost 29 to 45% of the checks their clay had passed, mostly the ones about motion.
- Clay beats starting from a still alone at every difficulty in that test. Which form works best (coarse clay, detailed clay, depth with each object labelled) changed with the model and the kind of shot, so try two on one shot before rendering a scene.

## Numbers

- Two stages: 960x544 with 8 steps, then 1920x1088 with 3 steps; CFG 1. The ComfyUI graph is `LTX-2.5_ICLoRA_Layout_To_Render_Two_Stage_Distilled.json` and its clip is silent.
- Hosted: `POST /v2/video-layout-to-render`, 0.15, 0.20 or 0.30 USD per output second for a short side up to 720, 1080 or 1920 pixels.
- Licence: free while the company earns under 10,000,000 USD a year. The download page asks to share contact details and says they may be used for marketing.
- Painting the grey frame: MiniMax H3 Image (open weights, 2026-11-16) takes up to 16 reference pictures in one call, so the frame, the set plate, the props and the characters fit together; its card shows a grey 3D render turned into a film still. 4 to 20 megapixels, 6 steps, ComfyUI 0.45.0 or newer. Its licence does not cover using it, or showing the results, in the EU, the UK, South Korea or the USA: ask MiniMax first. The ControlNet made for H3 video does not steer it (one outside test). Not tried here.
- For plates instead of motion, World Labs Atlas (`atlasChisel`, hosted) paints a blockout's depth at chosen 1280x720 cameras, and the views agree with each other (entry master-plates).

## Pitfalls

- The length is cut down to 8k+1: a 72-frame clip comes back as 65 frames and loses its last beat. Render 73.
- This holds for a model trained on clay. H3 given RGB drafts kept their colours and drifted (entry blockout-control).

## Verify

- Frames 1, middle and last of render and clay side by side: same camera, same places. Then step through each moving object once.

Related: builds on [blockout-control](blockout-control.md); see also [blender-passes](blender-passes.md), [master-plates](master-plates.md).
