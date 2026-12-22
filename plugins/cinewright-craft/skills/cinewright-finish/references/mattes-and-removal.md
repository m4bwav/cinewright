---
title: Keys, cut-outs and removals
slug: mattes-and-removal
summary: Open tools that cut a subject out of a clip or take one out of it: a green-screen keyer, background removers, a person remover, and a layer editor that fills the holes, with limits and licences.
tags: [finish, vfx, key, green-screen, matte, roto, removal, inpaint]
last_checked: 2026-12-22
sources: ["https://github.com/nikopueringer/CorridorKey2.0", "https://huggingface.co/PramaLLC/BEN3", "https://github.com/ZhengPeng7/BiRefNet-V2", "https://huggingface.co/akatz-ai/MiniMax-H3-Person-Remover-LoRA", "https://huggingface.co/VoidEclipseAI/MiniMax-H3-ReFrame-VideoInpainting-LoRA", "VES Handbook of Visual Effects, 3rd ed., 2020"]
volatile_claims: ["CorridorKey 2.0 is free, also for paid work; companies above 20 million USD a year buy seats", "MiniMax H3 add-ons are not licensed for users in the EU, the UK, South Korea or the USA"]
---

# Keys, cut-outs and removals

Read from the makers' pages; none run here yet. Try one shot before a scene.

## Rules

- Plan the cut-out on the shot card. A subject rendered in front of flat, even green or blue can be keyed, and a key keeps the hair, motion blur and glass that a later cut-out has to guess.
- Green or blue screen: CorridorKey 2.0. It works at the clip's own size, looks at neighbouring frames, and writes a matte and a clean foreground, as video or EXR. With more than one possible subject, give it a matte of the first frame (`--hint_first_frame`); without a hint it picks one itself. It ignores colour tags: convert log or HDR footage first.
- No green screen: the order in entry crowd-multiplication stands (alpha generation, tracked masks, MatAnyone 2 for soft edges); LTX-2.5 Alpha Gen is in entry finishing-models. BEN3 and BiRefNet-V2 cut every frame alone: good for stills, plates and that first-frame hint, but look for flicker on a clip.
- Taking a person out: first the cheap ways, a clean patch from a neighbouring frame or a crop (entry compositing-and-cleanup). Then LTX-2.5 Clean Plate, which redraws the place from your words, or the Person Remover LoRA for MiniMax H3, which follows a tracked mask and a clean first frame you make in an image editor. Use one unbroken shot of about 5 s, 24 fps, sides divisible by 32. Its maker calls it experimental: background, shadows and camera move can change.
- Moving, scaling or deleting things in a shot, or a new aspect ratio: ReFrameVideo, an editor that turns subjects into layers and has H3 fill the grey gaps, at 768p. A clean first frame keeps the background steady. Use it on a still or gently moving camera; in strong moves it gets depth and overlaps wrong, and it can put a new person into a person-shaped hole.
- Both H3 tools draw the whole picture again. Lay the original back over everything outside the mask, and put the original sound back.

## Numbers

- CorridorKey 2.0 (2026-10-13): an NVIDIA card with 4 GB up to 1440p or 6 GB for 4K. More memory gives longer windows and a steadier edge.
- ReFrameVideo: 4 to 5 minutes for 5 s on a 24 GB card, with a 6-step speed-up LoRA.
- Licences. CorridorKey: free, also for paid work; not to be sold or offered as a paid service; companies above 20 million USD a year buy seats. BEN3: MIT (the maker sells a better version). BiRefNet-V2: MIT, with Meta's DINOv3 licence for its backbone. RMBG-3.0: non-commercial.
- The H3 add-ons carry MiniMax H3's licence: without a permit from MiniMax they may not be used, nor the result shown, in the EU, the UK, South Korea or the USA (cinewright-genvideo, entry h3-variants).

## Verify

- Key or cut-out: play it over mid-grey, then over a bright colour; look at hair, gaps between limbs, green rims and flicker.
- Removal: step through the frames where the person stood. No ghost, no new person, no leftover shadow or reflection, and the same grain as beside it.

Related: see also [finishing-models](finishing-models.md), [compositing-and-cleanup](compositing-and-cleanup.md), [crowd-multiplication](crowd-multiplication.md), [vertical-to-wide](vertical-to-wide.md).
